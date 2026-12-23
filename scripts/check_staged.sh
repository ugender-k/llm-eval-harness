#!/usr/bin/env bash
# Block a commit that stages secrets, private files, weights or oversized files.
# Reads the index, not the working tree, so it checks exactly what would be committed.
set -uo pipefail
cd "$(git rev-parse --show-toplevel)" || exit 1
bad=0
fail() { echo "BLOCKED $1: $2" >&2; bad=1; }

names='(^|/)(\.env($|\.)|__pycache__/|\.venv/|venv/|node_modules/|runs/|private/|\.cache/|\.terraform/|credentials|id_(rsa|ed25519))|\.(pem|key|safetensors|gguf|bin|pt|pth|npz|tfstate|tfvars|tfplan|docx|pdf|zip)$'
secrets='(AKIA|ASIA)[0-9A-Z]{16}|hf_[A-Za-z0-9]{30,}|sk-(ant-)?[A-Za-z0-9_-]{20,}|gh[pousr]_[A-Za-z0-9]{36}|github_pat_[A-Za-z0-9_]{40,}|xox[abprs]-[A-Za-z0-9-]{10,}|-----BEGIN [A-Z ]*PRIVATE KEY|aws_secret_access_key[[:space:]]*[=:][[:space:]]*[A-Za-z0-9/+]{40}'
# Account-specific identifiers: ARNs with an account id, instance ids, home paths, personal mail.
private='arn:aws[a-z-]*:[a-z0-9-]*:[a-z0-9-]*:[0-9]{12}|(^|[^a-z0-9])i-[0-9a-f]{17}|/Users/[a-z]+/|[A-Za-z0-9._%+-]+@gmail\.com'

while IFS= read -r -d '' f; do
  if [[ "$f" != .env.example ]] && grep -qE "$names" <<<"$f"; then fail "file name" "$f"; continue; fi
  size=$(git cat-file -s ":$f")
  (( size > 1048576 )) && fail "over 1 MiB" "$f"
  # This script and its test contain the patterns themselves.
  [[ "$f" == scripts/check_staged.sh || "$f" == tests/test_check_staged.py ]] && continue
  # Print line numbers only: echoing a match would leak the secret into logs.
  hit=$(git show ":$f" | grep -anE -e "$secrets" | cut -d: -f1 | paste -sd, -)
  [[ -n "$hit" ]] && fail "possible secret" "$f line $hit"
  hit=$(git show ":$f" | grep -anE -e "$private" | cut -d: -f1 | paste -sd, -)
  [[ -n "$hit" ]] && fail "private identifier" "$f line $hit"
done < <(git diff --cached --name-only -z --diff-filter=ACMR)
exit $bad
