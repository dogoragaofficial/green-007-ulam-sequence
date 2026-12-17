#!/usr/bin/env bash
set -euo pipefail
out=${1:?pass extracted directory}
export LC_ALL=C TZ=Europe/Stockholm
set -C
exec > "$out/compare.log" 2>&1
set -x
date -Iseconds
sha256sum compare.sh compare.py "$out/first.tsv" "$out/near.tsv"
time python3 -B compare.py "$out"
date -Iseconds
