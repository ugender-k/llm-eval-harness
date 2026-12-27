#!/bin/bash
# Runs once as root at first boot. main.tf prepends MODEL, MODEL_REVISION, PRECISION, MAX_MODEL_LEN and MAX_HOURS.
set -euo pipefail

# The shutdown timer comes before anything that can fail or hang. Power-off terminates the instance.
cat >/etc/systemd/system/harness-stop.service <<'UNIT'
[Unit]
Description=Power off the evaluation instance
[Service]
Type=oneshot
ExecStart=/usr/bin/systemctl poweroff
UNIT
cat >/etc/systemd/system/harness-stop.timer <<UNIT
[Unit]
Description=Hard limit on how long this instance can exist
[Timer]
OnBootSec=${MAX_HOURS:-2}h
Unit=harness-stop.service
[Install]
WantedBy=timers.target
UNIT
systemctl daemon-reload
systemctl enable --now harness-stop.timer

# Fail here, with a clear log line, if the AMI is not GPU-ready.
nvidia-smi
docker --version

# No restart policy: a crash must stay visible to run.sh rather than loop while the meter runs.
# Text only: Gemma 4's largest video item (2,496 tokens) exceeds vLLM's default batch limit on this GPU (2,048).
# The image's entrypoint is already `vllm serve`. The port is published on the instance's loopback only.
docker run -d --name vllm --gpus all --ipc=host -p 127.0.0.1:8000:8000 \
  vllm/vllm-openai:v0.31.0 "$MODEL" --revision "$MODEL_REVISION" --dtype "$PRECISION" \
  --max-model-len "$MAX_MODEL_LEN" --language-model-only --host 0.0.0.0 --port 8000
