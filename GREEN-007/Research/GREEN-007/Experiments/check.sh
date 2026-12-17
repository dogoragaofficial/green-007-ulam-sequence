#!/usr/bin/env bash
set -euo pipefail
out=${1:?pass existing generation directory}
export LC_ALL=C TZ=Europe/Stockholm TMPDIR="$PWD/$out"
set -C
exec > "$out/check.log" 2>&1
set -x
date -Iseconds
sha256sum small.py check.sh convolution.cpp "$out/terms.tsv"
python3 -B small.py "$out"
g++ -std=c++20 -O3 -Wall -Wextra -Wpedantic convolution.cpp -o "$out/convolution"
"$out/convolution" 16777215 "$out/terms.tsv"
date -Iseconds
