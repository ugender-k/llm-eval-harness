"""The commit guard must block secrets and allow ordinary files. Runs in a throwaway repository."""
import shutil
import subprocess
from pathlib import Path

import pytest

SCRIPT = Path(__file__).parents[1] / "scripts/check_staged.sh"


@pytest.mark.parametrize("name,text,ok", [
    ("app.py", "print('hello')\n", True),
    (".env.example", "HF_TOKEN=\n", True),
    ("a b.py", "key = 'AKIA" + "A" * 16 + "'\n", False),
    ("notes.md", "token hf_" + "a" * 34 + "\n", False),
    ("deploy.md", "arn:aws:iam::" + "1" * 12 + ":user/x\n", False),
    ("infra.md", "stop i-" + "0a" * 8 + "1\n", False),
    (".env", "X=1\n", False),
    ("w/model.safetensors", "x", False),
    ("big.json", "x" * 1048577, False),
])
def test_guard(tmp_path, name, text, ok):
    git = lambda *a: subprocess.run(["git", *a], cwd=tmp_path, check=True, capture_output=True)
    git("init")
    path = tmp_path / name
    path.parent.mkdir(exist_ok=True)
    path.write_text(text)
    git("add", "-f", name)
    got = subprocess.run([shutil.which("bash"), SCRIPT], cwd=tmp_path, capture_output=True, text=True)
    assert (got.returncode == 0) == ok, got.stderr
