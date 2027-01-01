"""Drive run.sh and job.sh with every outside command stubbed: nothing here can reach AWS.

The ssh stub runs commands in a local directory that plays the instance, so job.sh and rsync really run."""
import http.server
import json
import os
import shutil
import subprocess
import threading
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
STUB = """#!/bin/bash
name=$(basename "$0")
echo "$name $*" >>"$LOG"
take() { local n; n=$(cat "$1" 2>/dev/null || echo 0); (( n > 0 )) && echo $((n - 1)) >"$1"; }
case "$name $*" in
  *"output -raw public_ip"*) echo 192.0.2.1 ;;
  *"output -raw security_group_id"*) echo sg-1 ;;
  "terraform "*destroy*) if take "$T/destroy_failures"; then exit 1; fi ;;
  "curl "*checkip*) if [[ -n "${MOVES:-}" && -d "$INSTANCE/work/started" ]]; then echo 192.0.2.3; else echo 192.0.2.2; fi ;;
  "curl "*) exec /usr/bin/curl "$@" ;;
  "ssh-keygen "*) touch "${@: -1}" "${@: -1}.pub" ;;
  "ssh "*" -N "*) exec sleep 30 ;;
  "ssh "*)
    # macOS rsync calls `ssh ubuntu@host`, GNU rsync calls `ssh -l ubuntu host`.
    while [[ "$1" != ubuntu@* && "$1" != 192.0.2.* ]]; do shift || exit 1; done; shift
    if [[ -d "$INSTANCE/work/started" ]] && take "$T/drops"; then exit 255; fi
    if [[ -n "${NO_UPLOAD:-}" && "$*" = rsync* ]]; then exit 1; fi
    cd "$INSTANCE" && HOME="$INSTANCE" exec bash -c "$*" ;;
  "docker inspect"*Image*) echo image ;;
  "docker inspect"*) echo running ;;
  "docker run -d"*) while [[ "$1" != --served-model-name ]]; do shift; done; echo "$2" >"$T/serving" ;;
  "sudo "* | "setsid "*) exec "$@" ;;
esac
"""


@pytest.fixture
def drive(tmp_path):
    instance, bin_dir, log, serving = (tmp_path / x for x in ("instance", "bin", "log", "serving"))
    instance.mkdir(), bin_dir.mkdir(), (tmp_path / "data").mkdir()
    serving.write_text("org/ref")
    broken = set()

    class VLLM(http.server.BaseHTTPRequestHandler):
        def log_message(self, *a): pass

        def reply(self, body):
            self.send_response(200)
            self.end_headers()
            self.wfile.write(body.encode())

        def do_GET(self):
            self.reply(json.dumps({"id": serving.read_text().strip()}))

        def do_POST(self):
            ask = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            if (ask["model"], ask["max_tokens"]) in broken:
                return self.reply("")  # a stream that ends early
            self.reply('data: {"choices": [{"delta": {"content": "hi"}}], "usage": {"completion_tokens": 1}}\ndata: [DONE]\n')

    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), VLLM)
    threading.Thread(target=server.serve_forever, daemon=True).start()

    shutil.copytree(ROOT / "infra/aws", tmp_path / "infra/aws",
                    ignore=shutil.ignore_patterns("*.tfvars*", ".terraform*", "*.tfstate*"))
    shutil.copytree(ROOT / "harness", tmp_path / "harness", ignore=shutil.ignore_patterns("__pycache__"))
    for tool in "terraform aws ssh ssh-keygen curl uv caffeinate sudo docker setsid systemctl".split():
        (bin_dir / tool).write_text(STUB)
        (bin_dir / tool).chmod(0o755)
    for name in ("base", "lora"):
        (tmp_path / "m" / name).mkdir(parents=True)
        for f in ("config.json", "model.safetensors"):
            (tmp_path / "m" / name / f).touch()
    for name in "ab":
        (tmp_path / f"data/{name}.jsonl").write_text("".join(json.dumps(
            {"id": str(i), "category": "c", "messages": [{"role": "user", "content": "x"}], "scorer": {"type": "t"}}) + "\n" for i in range(3)))

    def run(drops=0, destroy_failures=0, fail=(), **extra):
        (tmp_path / "drops").write_text(str(drops))
        (tmp_path / "destroy_failures").write_text(str(destroy_failures))
        broken.update(fail)
        env = {"PATH": f"{bin_dir}:{os.environ['PATH']}", "HOME": str(tmp_path), "T": str(tmp_path), "LOG": str(log),
               "INSTANCE": str(instance), "POLL_SECONDS": "0.1", "RETRY_SECONDS": "0", "JOB_PORT": str(server.server_port),
               "CONFIRM_SPEND": "yes", "INSTANCE_TYPE": "g6e.xlarge", "MODEL": "org/ref", "MODEL_REVISION": "a" * 40,
               "SUITES": "data/a.jsonl data/b.jsonl:512", "LOAD_SUITE": "data/a.jsonl", "LEVELS": "1 2", "COUNT": "4",
               "LOCAL_MODELS": "base=m/base lora=m/lora", "LOCAL_REVISION": "b" * 40, **extra}
        got = subprocess.run(["bash", "infra/aws/run.sh"], cwd=tmp_path, env=env, capture_output=True, text=True, timeout=25)
        return got, log.read_text().splitlines() if log.exists() else []

    yield run
    server.shutdown()


def results(tmp_path):
    out = tmp_path / "runs/aws"
    return {x.name: sorted(f.name for f in x.iterdir()) for x in out.iterdir() if x.is_dir()} if out.exists() else {}


FULL = ["a.jsonl", "a.meta.json", "b.jsonl", "b.meta.json", "load.json", "vllm-metrics.txt"]


def count(log, *words):
    return sum(all(w in x for w in words) for x in log)


def test_every_model_runs_on_the_instance_and_results_come_back(drive, tmp_path):
    got, log = drive()
    assert got.returncode == 0, got.stderr
    assert results(tmp_path) == {"reference": FULL, "base": FULL, "lora": FULL}
    for label, model in (("reference", "org/ref"), ("lora", "lora")):
        meta = json.loads((tmp_path / f"runs/aws/{label}/b.meta.json").read_text())
        assert (meta["model"], meta["max_tokens"], meta["hardware"]) == (model, 512, "AWS g6e.xlarge")
    assert json.loads((tmp_path / "runs/aws/base/a.meta.json").read_text())["max_tokens"] == 256
    assert "Finished lora" in got.stdout
    assert count(log, "terraform", "destroy") == 1
    assert not (tmp_path / "infra/aws/run.auto.tfvars.json").exists()


def test_lost_connection_and_new_address_do_not_disturb_the_tests(drive, tmp_path):
    got, log = drive(drops=6, destroy_failures=3, MOVES="yes")
    assert got.returncode == 0, got.stderr
    assert "No connection" in got.stderr
    assert results(tmp_path) == {"reference": FULL, "base": FULL, "lora": FULL}
    assert all("error" not in json.loads(x) for x in (tmp_path / "runs/aws/base/a.jsonl").read_text().splitlines())
    assert count(log, "docker run -d", "--served-model-name base") == 2  # once through sudo, once itself
    assert count(log, "authorize-security-group-ingress", "192.0.2.3/32", "sg-1") == 1
    assert count(log, "terraform", "apply") == 1 and count(log, "terraform", "destroy") == 4


def test_one_failed_model_is_reported_and_the_next_still_runs(drive, tmp_path):
    got, log = drive(fail=[("base", 512)])
    assert got.returncode != 0 and "did not all succeed" in got.stderr
    assert "FAILED REQUESTS: base/b" in got.stdout and "FAILED: base" in got.stdout
    assert results(tmp_path)["lora"] == FULL
    assert count(log, "terraform", "destroy") == 1


def test_time_limit_ends_an_unreachable_run_and_destroys(drive, tmp_path):
    script = tmp_path / "infra/aws/run.sh"
    script.write_text(script.read_text().replace("* 3600))", "* 3))"))
    got, log = drive(drops=10**6, MAX_HOURS="1")
    assert got.returncode != 0 and "Time limit reached" in got.stderr
    assert count(log, "terraform", "destroy") == 1


def test_failed_upload_stops_the_run_and_still_destroys(drive, tmp_path):
    got, log = drive(NO_UPLOAD="yes")
    assert got.returncode != 0 and "Uploading the harness failed" in got.stderr
    assert not results(tmp_path) and count(log, "terraform", "destroy") == 1


def test_bad_input_fails_before_anything_is_created(drive):
    for bad in ({"LOCAL_MODELS": "base=m/missing"}, {"LOCAL_MODELS": "ba;se=m/base"}, {"LOCAL_MODELS": "m/base/config.json"},
                {"SUITES": "/data/a.jsonl"}, {"SUITES": "data/a.jsonl:0"}):
        got, log = drive(**bad)
        assert got.returncode != 0 and not count(log, "apply")


def test_pack_is_rebuilt_first_and_a_skipped_model_is_only_load_tested(drive, tmp_path):
    (tmp_path / "pack").mkdir()
    (tmp_path / "pack/manifest.json").write_text('{\n "models": {\n  "base": {\n  },\n  "lora": {\n  }\n }\n}')
    got, log = drive(PACK="pack", LOCAL_MODELS="other=other")
    assert got.returncode != 0 and not count(log, "apply")
    got, log = drive(PACK="pack", SKIP_MODEL="yes", LOCAL_MODELS="base=base lora=lora")
    assert got.returncode == 0, got.stderr
    at = [next(i for i, x in enumerate(log) if k in x) for k in ("pack.py build", "name base", "destroy")]
    assert at == sorted(at) and (tmp_path / "instance/pack/manifest.json").exists()
    assert results(tmp_path) == {"reference": ["load.json", "vllm-metrics.txt"], "base": FULL, "lora": FULL}
