#!/bin/bash
# Runs on the instance, detached from SSH, so a dropped connection cannot spoil a test. run.sh uploads it with job.env.
# Writes results to out/, which run.sh copies back as they appear. One failed model does not stop the next.
set -uo pipefail
cd "$(dirname "$0")/../.." || exit 1
# shellcheck disable=SC1091 # written by run.sh
source ./job.env
url="http://127.0.0.1:${JOB_PORT:-8000}"

wait_ready() { # served model name
  echo "Waiting for vLLM to load $1..."
  local status deadline=$((SECONDS + READY_MINUTES * 60))
  until [[ "$(curl --max-time 5 -fsS "$url/v1/models" 2>/dev/null)" == *"\"$1\""* ]]; do
    status=$(sudo docker inspect -f '{{.State.Status}}' vllm 2>/dev/null || cloud-init status)
    case "$status" in
      *exited* | *dead* | *error*)
        sudo tail -n 20 /var/log/cloud-init-output.log
        sudo docker logs --tail 60 vllm
        echo "vLLM failed to start: $status"
        return 1 ;;
    esac
    (( SECONDS < deadline )) || { echo "vLLM was not ready in time."; return 1; }
    sleep "${POLL_SECONDS:-10}"
  done
}

evaluate() { # label, served model name, revision, precision label, suites
  local common=(--label "$1" --model "$2" --precision "$4" --backend vllm --hardware "AWS $INSTANCE_TYPE"
    --url "$url" --out out) suite limit name bad=0
  for suite in $5; do
    limit="$MAX_TOKENS" name=$(basename "${suite%%:*}" .jsonl)
    [[ "$suite" != *:* ]] || limit="${suite##*:}"
    python3 -m harness.run "${common[@]}" --revision "$3" --max-tokens "$limit" --concurrency "$CONCURRENCY" \
      --suite "${suite%%:*}" || bad=1
    # harness.run accepts a partly failed suite. Here that means something went wrong. Quotes inside outputs are escaped.
    if grep -q '", "error": ' "out/$1/$name.jsonl"; then echo "FAILED REQUESTS: $1/$name"; bad=1; fi
  done
  # The quality run has just sent these prompts, so without isolation every load request would hit the prefix cache.
  # shellcheck disable=SC2086 # LEVELS is a space-separated list
  python3 -m harness.load "${common[@]}" --max-tokens "$MAX_TOKENS" --suite "$LOAD_SUITE" --levels $LEVELS --count "$COUNT" \
    --isolate-cache ${HOURLY_USD:+--hourly-usd "$HOURLY_USD"} || bad=1
  # The server's own histograms: a check on the client's timings.
  curl --max-time 30 -fsS "$url/metrics" >"out/$1/vllm-metrics.txt" || bad=1
  return "$bad"
}

python3 -c 'import sys; assert sys.version_info >= (3, 11), sys.version' || exit 1
wait_ready "$MODEL" || exit 1
if [[ -n "$PACK" ]]; then
  echo "Rebuilding the local models..."
  # The versions that made the pack: another one may quantise differently, and the hash check would then fail.
  sudo docker run --rm -v "$HOME:/h" -w /h/pack python:3.12-slim sh -c \
    'pip -q install --root-user-action=ignore mlx[cpu]==0.33.0 mlx-lm==0.32.2 && python pack.py build /h/models' ||
    { echo "Rebuilding the local models failed."; exit 1; }
fi

failed=""
# SKIP_MODEL still runs the load test: timings compare only within one session.
first="$SUITES"
[[ "$SKIP_MODEL" != yes ]] || first=""
# shellcheck disable=SC2153 # LABEL comes from job.env
evaluate "$LABEL" "$MODEL" "$MODEL_REVISION" "$PRECISION_LABEL" "$first" || failed+=" $LABEL"

image=$(sudo docker inspect -f '{{.Config.Image}}' vllm) || exit 1
for spec in $LOCAL_MODELS; do
  label="${spec%%=*}" name=$(basename "${spec#*=}")
  # Same image and flags as bootstrap.sh, so only the weights differ.
  sudo docker rm -f vllm >/dev/null
  if sudo docker run -d --name vllm --gpus all --ipc=host -p 127.0.0.1:8000:8000 -v "$HOME/models/$name:/model:ro" \
    "$image" /model --served-model-name "$label" --dtype bfloat16 --max-model-len "$MAX_MODEL_LEN" \
    --host 0.0.0.0 --port 8000 >/dev/null && wait_ready "$label" &&
    evaluate "$label" "$label" "$LOCAL_REVISION" bfloat16 "$SUITES"; then
    echo "Finished $label"
  else
    failed+=" $label"
  fi
done
[[ -z "$failed" ]] || { echo "FAILED:$failed"; exit 1; }
