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
#           SKIP_MODEL=yes: only load-test MODEL. For a later session that adds LOCAL_MODELS: timings compare
#           only within one session.
# The tests run on the instance (job.sh), so a dropped connection or a sleeping Mac only delays the copy of the results.
# Only ungated models are supported, so no Hugging Face token exists anywhere in this path.
set -euo pipefail
umask 077
cd "$(dirname "$0")/../.."

project=llm-eval-harness
vars=infra/aws/run.auto.tfvars.json # git-ignored. Exists exactly while resources may exist.
port=18000
work="" tunnel="" started=""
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
  local rc=$? left try asked=no destroyed=no clean=no
  trap - EXIT
  trap '' INT TERM HUP
  set +e
  [[ -n "$tunnel" ]] && kill "$tunnel" 2>/dev/null
  [[ -n "$started" ]] && fetch # whatever finished is lost with the disk
  echo "Destroying everything in $REGION..."
  for ((try = 1; try <= 20; try++)); do # the connection that broke the run may still be down
    if tf destroy -auto-approve -input=false; then destroyed=yes; break; fi
    echo "Destroy attempt $try failed." >&2
    sleep "${RETRY_SECONDS:-30}"
  done
  if [[ "$destroyed" = yes ]]; then
    for _ in 1 2 3 4 5 6; do
      asked=no
      if left=$(leftovers); then
        asked=yes
        if [[ -z "${left//[[:space:]]/}" ]]; then clean=yes; break; fi
      fi
      sleep "${POLL_SECONDS:-10}" # a root volume can outlive its instance by a few seconds
    done
    [[ "$asked" = no ]] && echo "UNCONFIRMED: destroy succeeded but AWS could not be queried." >&2
    [[ "$clean" = no && "$asked" = yes ]] && echo "STILL PRESENT: $left" >&2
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
# Relative paths: they are recreated on the instance.
for spec in $SUITES $LOAD_SUITE; do check SUITES "$spec" '^[A-Za-z0-9][A-Za-z0-9._/-]*(:[1-9][0-9]*)?$'; done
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
for tool in terraform aws ssh rsync ssh-keygen curl uv python3; do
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
group=$(tf output -raw security_group_id)
limit=$((SECONDS + ${MAX_HOURS:-2} * 3600)) # by then the instance has terminated itself

ssh_opts=(-i "$work/key" -o IdentitiesOnly=yes -o BatchMode=yes -o ConnectTimeout=10 -o ServerAliveInterval=15
  -o StrictHostKeyChecking=accept-new -o UserKnownHostsFile="$work/known_hosts")
# shellcheck disable=SC2029 # client-side expansion is intended
remote() { ssh "${ssh_opts[@]}" "ubuntu@$ip" "$@"; }
copy() { rsync -e "ssh ${ssh_opts[*]}" --partial "$@"; }
fetch() { mkdir -p "$OUT" && copy -rt "ubuntu@$ip:work/out/" "$OUT/"; }

# The Mac may have changed network. Adds a rule through the API: another apply could replace the instance.
allow_me() {
  local now
  now=$(curl --max-time 10 -4fsS https://checkip.amazonaws.com) || return 1
  [[ "$now" != "$address" ]] || return 0
  aws ec2 authorize-security-group-ingress --region "$REGION" --group-id "$group" --protocol tcp --port 22 \
    --cidr "$now/32" >/dev/null && address="$now"
}

# Waits out a lost connection, but stops if the command keeps failing on a working one.
persist() {
  local failures=0
  until "$@"; do
    until remote true; do
      (( SECONDS < limit )) || return 1
      allow_me || true
      sleep "${POLL_SECONDS:-10}"
    done
    failures=$((failures + 1))
    (( failures < 10 )) || return 1
  done
}

echo "Waiting for the shutdown timer..."
deadline=$((SECONDS + 600))
until remote systemctl is-active --quiet harness-stop.timer; do
  (( SECONDS < deadline )) || die "The shutdown timer never became active. Refusing to continue without it."
  allow_me || true
  sleep "${POLL_SECONDS:-10}"
done

# The instance downloads the first model meanwhile, so uploading adds little paid time.
echo "Uploading..."
MAX_MODEL_LEN="${MAX_MODEL_LEN:-4096}" MAX_TOKENS="${MAX_TOKENS:-256}" CONCURRENCY="${CONCURRENCY:-1}" COUNT="${COUNT:-100}"
LEVELS="${LEVELS:-1 2 4 8}" READY_MINUTES="${READY_MINUTES:-40}" HOURLY_USD="${HOURLY_USD:-}" SKIP_MODEL="${SKIP_MODEL:-}"
PRECISION_LABEL="${PRECISION_LABEL:-$PRECISION}" LOCAL_REVISION="${LOCAL_REVISION:-}"
declare -p MODEL MODEL_REVISION LABEL PRECISION_LABEL INSTANCE_TYPE SUITES LOAD_SUITE LOCAL_MODELS LOCAL_REVISION PACK \
  SKIP_MODEL MAX_MODEL_LEN MAX_TOKENS CONCURRENCY COUNT LEVELS READY_MINUTES HOURLY_USD >"$work/job.env"
persist remote 'mkdir -p work models pack &&
  { command -v rsync || { sudo apt-get -q update && sudo apt-get install -yq rsync; }; } >/dev/null' || die "The instance has no rsync."
files=(harness/*.py infra/aws/job.sh "$LOAD_SUITE")
for spec in $SUITES; do files+=("${spec%%:*}"); done
persist copy -zR "${files[@]}" "ubuntu@$ip:work/" || die "Uploading the harness failed."
persist copy "$work/job.env" "ubuntu@$ip:work/" || die "Uploading the settings failed."
if [[ -n "$PACK" ]]; then
  persist copy -rtz "$PACK/" "ubuntu@$ip:pack/" || die "Uploading the pack failed."
elif [[ -n "$LOCAL_MODELS" ]]; then
  persist copy -rtL "${dirs[@]}" "ubuntu@$ip:models/" || die "Uploading the local models failed."
fi

# mkdir makes a repeat harmless: the connection can drop after the job started but before ssh reported it.
# shellcheck disable=SC2016 # $? belongs to the instance
persist remote 'cd work && mkdir -p out && if mkdir started 2>/dev/null; then
  : >out/job.log; setsid nohup bash -c "bash infra/aws/job.sh >out/job.log 2>&1; echo \$? >status" >/dev/null 2>&1 </dev/null & fi' ||
  die "Starting the tests failed."
started=yes
echo "The tests are running on the instance."

seen=0
while :; do
  if state=$(remote 'cat work/status 2>/dev/null; true') && fetch; then
    lines=$(wc -l <"$OUT/job.log")
    (( lines <= seen )) || sed -n "$((seen + 1)),${lines}p" "$OUT/job.log"
    seen=$lines
    [[ -z "$state" ]] || break # read before fetch, so everything has been copied
  else
    echo "$(date +%T) No connection. The tests carry on without it." >&2
    allow_me || true
  fi
  (( SECONDS < limit )) || die "Time limit reached before the tests finished."
  # Only for infra/monitoring. The tests do not use it.
  if ! { [[ -n "$tunnel" ]] && kill -0 "$tunnel" 2>/dev/null; }; then
    ssh "${ssh_opts[@]}" -o ExitOnForwardFailure=yes -N -L "127.0.0.1:$port:127.0.0.1:8000" "ubuntu@$ip" 2>/dev/null &
    tunnel=$!
  fi
  sleep "${POLL_SECONDS:-20}"
done
[[ "$state" = 0 ]] || die "The tests did not all succeed: see $OUT/job.log"
