#!/usr/bin/env bash
set -euo pipefail
out=${1:?pass extension output directory}
export LC_ALL=C TZ=Europe/Stockholm TMPDIR="$PWD/$out"
set -C
exec > "$out/analysis.log" 2>&1
set -x
date -Iseconds
sha256sum -c Protocol.sha256
sha256sum analyse.sh selftest.py reselect.cpp score.py audit.py provenance.json whole.log "$out/terms.tsv"
python3 -B selftest.py
g++ -std=c++20 -O2 -Wall -Wextra -Wpedantic reselect.cpp -o "$out/reselect"
nice -n 10 "$out/reselect" "$out/terms.tsv" > "$out/selection.tsv" 2> "$out/recount.log"
cat "$out/recount.log"
python3 -B score.py "$out"
python3 -B audit.py "$out" > "$out/audit.log" 2>&1
cat "$out/audit.log"
sha256sum "$out/selection.tsv" "$out/summary.json" "$out/components.tsv" "$out/triples.tsv"
date -Iseconds
echo 'ANALYSIS PASS'
