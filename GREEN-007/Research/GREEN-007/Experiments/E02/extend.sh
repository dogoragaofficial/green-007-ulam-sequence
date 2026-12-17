#!/usr/bin/env bash
# Run from E02. The second argument is optional for replays away from E01.
set -euo pipefail
out=${1:?supply a new relative output directory}
old=${2:-}
mkdir "$out"
export LC_ALL=C TZ=Europe/Stockholm TMPDIR="$PWD/$out"
set -C
exec > "$out/extend.log" 2>&1
set -x
date -Iseconds
sha256sum -c Protocol.sha256
grep -E '  (generate|convolution)\.cpp$' E01-SHA256SUMS | sha256sum -c -
sha256sum whole.log extend.sh E01-SHA256SUMS generate.cpp convolution.cpp
uname -smr
cat /etc/os-release
lscpu | grep -E '^Model name|^Architecture|^CPU\(s\)|^Flags:'
bash --version
g++ --version
ldd --version
python3 -VV
sha256sum --version
g++ -std=c++20 -O3 -march=native -Wall -Wextra -Wpedantic generate.cpp -o "$out/generate"
g++ -std=c++20 -O3 -Wall -Wextra -Wpedantic convolution.cpp -o "$out/check"
date -Iseconds
time nice -n 10 "$out/generate" 33554431 > "$out/terms.tsv"
date -Iseconds
sha256sum "$out/terms.tsv"
wc -lc "$out/terms.tsv"
# E01 includes header and both seeds. Assert that the first extension row is new.
head -n 1241891 "$out/terms.tsv" | sha256sum > "$out/prefix.sha256"
cat "$out/prefix.sha256"
test "$(cut -d' ' -f1 "$out/prefix.sha256")" = "$(grep -F '  run01/terms.tsv' E01-SHA256SUMS | cut -d' ' -f1)"
awk 'NR==1241891 {print "old last", $0; if($1!=16777196)exit 1} NR==1241892 {print "new first", $0; if($1<16777216)exit 1; ok=1; exit} END{if(!ok)exit 1}' "$out/terms.tsv"
if test -n "$old"; then
    test "$(wc -l < "$old")" -eq 1241891
    cmp -n "$(wc -c < "$old")" "$old" "$out/terms.tsv"
    echo "E01 raw bytes matched"
fi
date -Iseconds
time nice -n 10 "$out/check" 33554431 "$out/terms.tsv"
sha256sum -c Protocol.sha256
date -Iseconds
echo 'EXTENSION AND CONVOLUTION PASS'
