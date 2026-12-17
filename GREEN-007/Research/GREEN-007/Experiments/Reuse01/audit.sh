#!/usr/bin/env bash
set -euo pipefail
out=${1:?pass comparison directory}
terms=${2:-../../Lead/Gap02/Extend/run01/terms.tsv}
scan=${3:-../../Architect/GapForcing01/scan.tsv}
export LC_ALL=C TZ=Europe/Stockholm
set -C
exec > "$out/audit.log" 2>&1
set -x
date -Iseconds
sha256sum audit.py audit.sh "$terms" "$scan"
time python3 -B audit.py "$out" "$terms" "$scan"
date -Iseconds
