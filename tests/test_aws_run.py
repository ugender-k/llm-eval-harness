"""Drive run.sh with every outside command stubbed: nothing here can reach AWS."""
import os
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STUB = """#!/bin/bash
name=$(basename "$0")
echo "$name $*" >>"$LOG"
case "$name $*" in
  *"output -raw public_ip"*) echo 192.0.2.1 ;;
  "curl "*checkip*) echo 192.0.2.2 ;;
  "curl "*v1/models*) echo '"org/ref" "base" "lora"' ;;
  "ssh-keygen "*) touch "${@: -1}" "${@: -1}.pub" ;;
  "ssh "*" -N "*) exec sleep 30 ;;
  "scp "*) exit "${SCP_EXIT:-0}" ;;
  "uv "*harness.run*) while [[ $1 != --label ]]; do shift; done; mkdir -p "runs/aws/$2" ;;
esac
"""


def drive(tmp_path, **extra):
    (tmp_path / "infra").mkdir()
    shutil.copytree(ROOT / "infra/aws", tmp_path / "infra/aws", ignore=shutil.ignore_patterns("*.tfvars*", ".terraform", "*.tfstate*"))
    bin_dir, log = tmp_path / "bin", tmp_path / "log"
    bin_dir.mkdir()
    for tool in "terraform aws ssh scp ssh-keygen curl uv caffeinate".split():
        (bin_dir / tool).write_text(STUB)
        (bin_dir / tool).chmod(0o755)
    for name in ("base", "lora"):
        (tmp_path / "m" / name).mkdir(parents=True)
        for f in ("config.json", "model.safetensors"):
            (tmp_path / "m" / name / f).touch()
    env = {"PATH": f"{bin_dir}:{os.environ['PATH']}", "HOME": str(tmp_path), "LOG": str(log), "POLL_SECONDS": "0",
           "CONFIRM_SPEND": "yes", "INSTANCE_TYPE": "g6e.xlarge", "MODEL": "org/ref", "MODEL_REVISION": "a" * 40,
           "SUITES": "a.jsonl b.jsonl:512", "LOCAL_MODELS": "base=m/base lora=m/lora", "LOCAL_REVISION": "b" * 40, **extra}
    got = subprocess.run(["bash", "infra/aws/run.sh"], cwd=tmp_path, env=env, capture_output=True, text=True, timeout=60)
    return got, log.read_text().splitlines() if log.exists() else []


def test_models_run_in_turn_then_everything_is_destroyed(tmp_path):
    got, log = drive(tmp_path)
    assert got.returncode == 0, got.stderr
    steps = [x for x in log if any(k in x for k in ("scp ", "harness.run", "harness.load --", "docker run", "destroy"))]
    kinds = ["scp" if x.startswith("scp") else "destroy" if "destroy" in x else "swap" if "docker run" in x
             else x.split("harness.")[1].split()[0] + ":" + x.split("--label ")[1].split()[0] for x in steps]
    assert kinds == ["scp"] + ["run:reference"] * 2 + ["load:reference", "swap"] + ["run:base"] * 2 + ["load:base", "swap"] + \
        ["run:lora"] * 2 + ["load:lora", "destroy"]
    limits = [(x.split("--suite ")[1], x.split("--max-tokens ")[1].split()[0]) for x in steps if "harness.run" in x]
    assert limits == [("a.jsonl", "256"), ("b.jsonl", "512")] * 3
    assert not (tmp_path / "infra/aws/run.auto.tfvars.json").exists()


def test_failed_upload_stops_the_run_and_still_destroys(tmp_path):
    got, log = drive(tmp_path, SCP_EXIT="1")
    assert got.returncode != 0 and "Uploading the local models failed" in got.stderr
    assert not any("harness.run" in x for x in log)
    assert any("destroy" in x for x in log)


def test_bad_local_model_fails_before_anything_is_created(tmp_path):
    for bad in ("base=m/missing", "ba;se=m/base", "m/base/config.json"):
        shutil.rmtree(tmp_path / "t", ignore_errors=True)
        (tmp_path / "t").mkdir()
        got, log = drive(tmp_path / "t", LOCAL_MODELS=bad)
        assert got.returncode != 0
        assert not any("apply" in x for x in log)


def test_pack_is_rebuilt_before_the_local_models_run_and_the_first_model_is_skipped(tmp_path):
    (tmp_path / "pack").mkdir()
    (tmp_path / "pack/manifest.json").write_text('{\n "models": {\n  "base": {\n  },\n  "lora": {\n  }\n }\n}')
    got, log = drive(tmp_path, PACK="pack", SKIP_MODEL="yes", LOCAL_MODELS="base=base lora=lora")
    assert got.returncode == 0, got.stderr
    at = [next(i for i, x in enumerate(log) if k in x) for k in ("scp ", "pack.py build", "name base", "harness.run", "destroy")]
    assert at == sorted(at) and " pack ubuntu@" in log[at[0]]
    assert not any("--label reference" in x for x in log)
    (tmp_path / "t").mkdir()
    got, log = drive(tmp_path / "t", PACK=str(tmp_path / "pack"), LOCAL_MODELS="other=other")
    assert got.returncode != 0 and not any("apply" in x for x in log)
