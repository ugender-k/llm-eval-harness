#!/usr/bin/env bash
# Create a GPU instance, evaluate and load-test one or more models on it in turn, destroy it. COSTS MONEY.
#
#   CONFIRM_SPEND=yes INSTANCE_TYPE=... MODEL=org/name MODEL_REVISION=<40-char commit> bash infra/aws/run.sh
#   bash infra/aws/run.sh destroy     # finish a teardown that failed
#
# Optional: REGION AVAILABILITY_ZONE PRECISION PRECISION_LABEL MAX_MODEL_LEN MAX_HOURS HOURLY_USD LABEL
#           SUITES LOAD_SUITE LEVELS COUNT MAX_TOKENS CONCURRENCY READY_MINUTES OUT
#           SUITES entries may set their own token limit: "data/a.jsonl data/b.jsonl:512". Others use MAX_TOKENS.
#           LOCAL_MODELS="label=dir label=dir": local checkpoints to upload and run after MODEL, on the same GPU.
#           LOCAL_REVISION: the base commit those checkpoints were built from.
#           PACK=dir: made by pack.py. Upload this instead and rebuild LOCAL_MODELS on the instance, checked by hash.
#           SKIP_MODEL=yes: start MODEL but do not evaluate it. For a later session that only adds LOCAL_MODELS.
# Only ungated models are supported, so no Hugging Face token exists anywhere in this path.
set -euo pipefail
umask 077
cd "$(dirname "$0")/../.."

project=llm-eval-harness
vars=infra/aws/run.auto.tfvars.json # git-ignored. Exists exactly while resources may exist.
port=18000
work="" tunnel="" upload=""
tf() { terraform -chdir=infra/aws "$@"; }
die() { echo "$*" >&2; exit 1; }

# Prints ids of anything still tagged. Fails if any query fails: an error is not an empty answer.
leftovers() {
  local tag="Name=tag:Project,Values=$project"
  aws ec2 describe-instances --region "$REGION" --output text --query 'Reservations[].Instances[].InstanceId' \
    --filters "$tag" Name=instance-state-name,Values=pending,running,shutting-down,stopping,stopped &&
    aws ec2 describe-volumes --region "$REGION" --output text --query 'Volumes[].VolumeId' --filters "$tag" &&
    aws ec2 describe-security-groups --region "$REGION" --output text --query 'SecurityGroups[].GroupId' --filters "$tag" &&
    aws ec2 describe-key-pairs --region "$REGION" --output text --query 'KeyPairs[].KeyPairId' --filters "$tag"
}

teardown() {
  local rc=$? left clean=no
  trap - EXIT
  trap '' INT TERM HUP
  set +e
  [[ -n "$tunnel" ]] && kill "$tunnel" 2>/dev/null
  [[ -n "$upload" ]] && kill "$upload" 2>/dev/null
  echo "Destroying everything in $REGION..."
  if tf destroy -auto-approve -input=false; then
    for _ in 1 2 3 4 5 6; do
      if ! left=$(leftovers); then
        echo "UNCONFIRMED: destroy succeeded but AWS could not be queried." >&2
        break
      fi
      if [[ -z "${left//[[:space:]]/}" ]]; then clean=yes; break; fi
      sleep "${POLL_SECONDS:-10}" # a root volume can outlive its instance by a few seconds
    done
    [[ "$clean" = no && -n "$left" ]] && echo "STILL PRESENT: $left" >&2
  else
    echo "DESTROY FAILED." >&2
  fi
  if [[ "$clean" = yes ]]; then
    rm -f "$vars"
    [[ -n "$work" ]] && rm -rf "$work"
    echo "Confirmed: nothing tagged $project is left in $REGION."
    exit "$rc"
  fi
  echo "Resources may still be billing. Run: bash infra/aws/run.sh destroy" >&2
  echo "Then check the EC2 console in $REGION. SSH key kept in: ${work:-none}" >&2
  exit 1
}

if [[ "${1:-}" = destroy ]]; then
  [[ -f "$vars" ]] || die "No unfinished run recorded in $vars."
  REGION=$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["region"])' "$vars")
  teardown
fi

[[ "${CONFIRM_SPEND:-}" = yes ]] || die "This creates billable AWS resources. Set CONFIRM_SPEND=yes to proceed."
: "${INSTANCE_TYPE:?choose a GPU instance type}" "${MODEL:?choose an ungated model id}"
: "${MODEL_REVISION:?pin the full commit hash}"
REGION="${REGION:-ap-south-1}" PRECISION="${PRECISION:-bfloat16}" LABEL="${LABEL:-reference}"
SUITES="${SUITES:-data/quality.jsonl data/adversarial.jsonl}"
LOAD_SUITE="${LOAD_SUITE:-data/quality.jsonl}"
OUT="${OUT:-runs/aws}" # apart from the Mac's runs/, which uses the same labels
LOCAL_MODELS="${LOCAL_MODELS:-}" PACK="${PACK:-}"

# Everything that can fail for free fails here, before anything is billed. Terraform would reject the first few
# only after the trap is armed, and destroy would then be refused for the same bad value.
check() { [[ "$2" =~ $3 ]] || die "Bad $1: '$2'"; }
check MODEL "$MODEL" '^[A-Za-z0-9._-]+/[A-Za-z0-9._-]+$'
check MODEL_REVISION "$MODEL_REVISION" '^[0-9a-f]{40}$'
check PRECISION "$PRECISION" '^(bfloat16|float16|auto)$'
check MAX_HOURS "${MAX_HOURS:-2}" '^[1-8]$'
check HOURLY_USD "${HOURLY_USD:-1}" '^[0-9]*[1-9][0-9]*(\.[0-9]+)?$|^[0-9]*\.[0-9]*[1-9][0-9]*$'
check LEVELS "${LEVELS:-1}" '^[1-9][0-9]*( [1-9][0-9]*)*$'
for name in MAX_MODEL_LEN COUNT MAX_TOKENS CONCURRENCY READY_MINUTES; do
  check "$name" "${!name:-1}" '^[1-9][0-9]*$'
done
for spec in $SUITES; do [[ "$spec" != *:* ]] || check SUITES "${spec##*:}" '^[1-9][0-9]*$'; done
dirs=()
for spec in $LOCAL_MODELS; do
  dir="${spec#*=}"
  # Both names reach a remote shell, so they may hold no quoting characters.
  check LOCAL_MODELS "${spec%%=*}=$(basename "$dir")" '^[A-Za-z0-9._-]+=[A-Za-z0-9._-]+$'
  if [[ -n "$PACK" ]]; then
    grep -q "^  \"$(basename "$dir")\": {" "$PACK/manifest.json" || die "Not in $PACK: $(basename "$dir")"
  else
    [[ -f "$dir/config.json" && -f "$dir/model.safetensors" ]] || die "Not a model directory: $dir"
    dirs+=("$dir")
  fi
done
[[ -z "$LOCAL_MODELS" ]] || : "${LOCAL_REVISION:?name the base commit of LOCAL_MODELS}"
for tool in terraform aws ssh scp ssh-keygen curl uv python3; do
  command -v "$tool" >/dev/null || die "Missing tool: $tool"
done
[[ ! -e "$vars" ]] || die "An earlier run was not confirmed destroyed. Run: bash infra/aws/run.sh destroy"
# shellcheck disable=SC2086 # SUITES is a space-separated list
uv run python -c 'import sys, harness.load; [harness.load.load_cases(p.split(":")[0]) for p in sys.argv[1:]]' $SUITES "$LOAD_SUITE"
aws sts get-caller-identity >/dev/null
address=$(curl --max-time 10 -4fsS https://checkip.amazonaws.com)
tf init -input=false

work=$(mktemp -d)
ssh-keygen -q -t ed25519 -N '' -C "$project" -f "$work/key"

# Armed before apply: a half-failed apply can leave a running instance.
trap teardown EXIT
trap 'exit 130' INT
trap 'exit 143' TERM
trap 'exit 129' HUP
python3 - "$vars" "$work/key.pub" "$address/32" "$REGION" "$INSTANCE_TYPE" "$MODEL" "$MODEL_REVISION" "$PRECISION" \
  "${AVAILABILITY_ZONE:-}" "${MAX_MODEL_LEN:-4096}" "${MAX_HOURS:-2}" <<'PY'
import json, sys
path, key, *rest = sys.argv[1:]
names = "client_cidr region instance_type model model_revision precision availability_zone max_model_len max_hours".split()
values = dict(zip(names, rest), public_key=open(key).read().strip())
values["availability_zone"] = values["availability_zone"] or None
values["max_model_len"], values["max_hours"] = int(values["max_model_len"]), int(values["max_hours"])
json.dump(values, open(path, "w"), indent=2)
PY
# A sleeping laptop would pause the run and its teardown.
if command -v caffeinate >/dev/null; then caffeinate -i -w $$ & fi

tf apply -auto-approve -input=false
ip=$(tf output -raw public_ip)

ssh_opts=(-i "$work/key" -o IdentitiesOnly=yes -o BatchMode=yes -o ConnectTimeout=10 -o ServerAliveInterval=15
  -o StrictHostKeyChecking=accept-new -o UserKnownHostsFile="$work/known_hosts" -o ExitOnForwardFailure=yes)
# shellcheck disable=SC2029 # client-side expansion is intended
remote() { ssh "${ssh_opts[@]}" "ubuntu@$ip" "$@"; }

echo "Waiting for the shutdown timer..."
deadline=$((SECONDS + 600))
until remote systemctl is-active --quiet harness-stop.timer; do
  (( SECONDS < deadline )) || die "The shutdown timer never became active. Refusing to continue without it."
  sleep "${POLL_SECONDS:-10}"
done

# Not through remote(): backgrounding a function would make $! a subshell, and killing it would orphan ssh.
ssh "${ssh_opts[@]}" -N -L "127.0.0.1:$port:127.0.0.1:8000" "ubuntu@$ip" &
tunnel=$!
url="http://127.0.0.1:$port"

# Uploads overlap the reference's own download, so they add as little paid time as possible.
if [[ -n "$LOCAL_MODELS" ]]; then
  remote mkdir -p models
  if [[ -n "$PACK" ]]; then
    scp "${ssh_opts[@]}" -qrC "$PACK" "ubuntu@$ip:pack" &
  else
    scp "${ssh_opts[@]}" -qr "${dirs[@]}" "ubuntu@$ip:models/" &
  fi
  upload=$!
fi

wait_ready() { # served model name
  echo "Waiting for vLLM to load $1..."
  local status deadline=$((SECONDS + ${READY_MINUTES:-40} * 60))
  until [[ "$(curl --max-time 5 -fsS "$url/v1/models" 2>/dev/null)" == *"\"$1\""* ]]; do
    kill -0 "$tunnel" 2>/dev/null || die "The SSH tunnel died. Is local port $port in use?"
    status=$(remote "sudo docker inspect -f '{{.State.Status}}' vllm 2>/dev/null || cloud-init status" || true)
    case "$status" in
      *exited* | *dead* | *error*)
        remote 'sudo tail -n 20 /var/log/cloud-init-output.log; sudo docker logs --tail 60 vllm' || true
        die "vLLM failed to start: $status" ;;
    esac
    (( SECONDS < deadline )) || die "vLLM was not ready in time."
    sleep "${POLL_SECONDS:-10}"
  done
}

evaluate() { # label, served model name, revision, precision label
  local common=(--label "$1" --model "$2" --precision "$4" --backend vllm --hardware "AWS $INSTANCE_TYPE"
    --url "$url" --out "$OUT") suite limit
  for suite in $SUITES; do
    limit="${MAX_TOKENS:-256}"
    [[ "$suite" != *:* ]] || limit="${suite##*:}"
    uv run python -m harness.run "${common[@]}" --revision "$3" --max-tokens "$limit" --concurrency "${CONCURRENCY:-1}" \
      --suite "${suite%%:*}"
  done
  # The quality run has just sent these prompts, so without isolation every load request would hit the prefix cache.
  # shellcheck disable=SC2086
  uv run python -m harness.load "${common[@]}" --max-tokens "${MAX_TOKENS:-256}" --suite "$LOAD_SUITE" --levels ${LEVELS:-1 2 4 8} --count "${COUNT:-100}" \
    --isolate-cache ${HOURLY_USD:+--hourly-usd "$HOURLY_USD"}
  # Server-side histograms: a check on client timings, which include the SSH tunnel and the internet path.
  curl --max-time 30 -fsS "$url/metrics" >"$OUT/$1/vllm-metrics.txt"
}

wait_ready "$MODEL"
if [[ -n "$upload" ]]; then
  echo "Waiting for uploads: they share the network with the timings..."
  wait "$upload" || die "Uploading the local models failed."
  upload=""
fi
if [[ -n "$PACK" ]]; then
  echo "Rebuilding the local models..."
  # The versions that made the pack: another one may quantise differently, and the hash check would then fail.
  remote "sudo docker run --rm -v \$HOME:/h -w /h/pack python:3.12-slim sh -c \
    'pip -q install --root-user-action=ignore mlx[cpu]==0.33.0 mlx-lm==0.32.2 && python pack.py build /h/models'" ||
    die "Rebuilding the local models failed."
fi
[[ "${SKIP_MODEL:-}" = yes ]] || evaluate "$LABEL" "$MODEL" "$MODEL_REVISION" "${PRECISION_LABEL:-$PRECISION}"

for spec in $LOCAL_MODELS; do
  label="${spec%%=*}" name=$(basename "${spec#*=}")
  # Same image and flags as bootstrap.sh, so only the weights differ.
  remote "set -e; image=\$(sudo docker inspect -f '{{.Config.Image}}' vllm); sudo docker rm -f vllm >/dev/null
    sudo docker run -d --name vllm --gpus all --ipc=host -p 127.0.0.1:8000:8000 -v \$HOME/models/$name:/model:ro \
      \$image /model --served-model-name $label --dtype bfloat16 --max-model-len ${MAX_MODEL_LEN:-4096} \
      --host 0.0.0.0 --port 8000 >/dev/null"
  wait_ready "$label"
  evaluate "$label" "$label" "$LOCAL_REVISION" bfloat16
done
