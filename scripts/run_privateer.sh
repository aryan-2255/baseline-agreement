#!/bin/sh
# Run the Privateer github-repo plugin on the 14 repositories.
# Usage: scripts/run_privateer.sh <github-repo binary> <catalog> <out dir>
# Example: scripts/run_privateer.sh ./github-repo osps-baseline-2026-02 data/privateer/pinned-2026-02
# The GitHub token comes from the GitHub CLI and is only passed as an env var.
set -e
bin=$1
catalog=$2
out=$(mkdir -p "$3" && cd "$3" && pwd)
cfg=$(mktemp)
sed -e "s#OUT_DIR#$out#" -e "s#CATALOG#$catalog#" "$(dirname "$0")/privateer-config.yml" > "$cfg"
export PVTR_VARS_TOKEN="$(gh auth token)"
for s in $(grep -E '^  [a-z0-9-]+__' "$cfg" | tr -d ' :'); do
  if "$bin" debug --service "$s" --config "$cfg" -o gemara > "$out/$s.log" 2>&1; then
    echo "$s ok"
  else
    echo "$s failed, see $out/$s.log"
  fi
done
rm -f "$cfg"
