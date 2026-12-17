#!/usr/bin/env bash
set -euo pipefail
out=${1:?pass checked directory}
export LC_ALL=C TZ=Europe/Stockholm TMPDIR="$PWD/$out"
set -C
exec > "$out/analysis.log" 2>&1
set -x
date -Iseconds
sha256sum paths.py analyse.sh "$out/terms.tsv" "$out/small-paths.tsv"
python3 -B paths.py "$out"
date -Iseconds
