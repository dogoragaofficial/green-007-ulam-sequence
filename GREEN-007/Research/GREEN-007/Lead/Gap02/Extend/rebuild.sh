#!/usr/bin/env bash
# Execute from this script's directory. One argument names a fresh directory.
set -euo pipefail
export LC_ALL=C TZ=Europe/Stockholm
out=$1
E=../../../Experiments/E02
src=$E/run/terms.tsv
mkdir "$out"
exec >"$out/log.txt" 2>&1
set -x
date -Iseconds
uname -smr
g++ --version
sha256sum ../Protocol.md forward.cpp rebuild.sh "$E/convolution.cpp"
echo "72e11af23e53542025c1229a9dcf057c24004f426fd7c987443e5f695b450959  $src" | sha256sum -c -
g++ -std=c++20 -O3 -march=native -Wall -Wextra -Wpedantic forward.cpp -o "$out/forward"
g++ -std=c++20 -O3 -march=native -Wall -Wextra -Wpedantic "$E/convolution.cpp" -o "$out/verify"
"$out/forward" 18 "$src" > "$out/small.tsv"
awk 'NR == 1 || $1 < 524288 {print; next} {exit}' "$src" | cmp - "$out/small.tsv"
"$out/verify" 524287 "$out/small.tsv"
date -Iseconds
time nice -n 8 "$out/forward" 25 "$src" > "$out/terms.tsv"
date -Iseconds
sha256sum "$out/terms.tsv"
wc -lc "$out/terms.tsv"
cmp -n "$(wc -c < "$src")" "$src" "$out/terms.tsv"
echo 'E02 PREFIX PASS'
time nice -n 8 "$out/verify" 67108863 "$out/terms.tsv"
date -Iseconds
echo 'FULL VALIDATION PASS'
