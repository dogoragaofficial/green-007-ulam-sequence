#!/usr/bin/env bash
set -euo pipefail
out=${1:?pass analysis directory}
export LC_ALL=C TZ=Europe/Stockholm TMPDIR="$PWD/$out"
set -C
exec > "$out/phase.log" 2>&1
set -x
date -Iseconds
sha256sum phase.sh phasecheck.py "$out/terms.tsv"
python3 -B phasecheck.py "$out"
cat "$out/bands.tsv"
date -Iseconds
