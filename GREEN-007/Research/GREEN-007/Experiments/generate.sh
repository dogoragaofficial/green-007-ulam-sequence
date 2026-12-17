#!/usr/bin/env bash
# Run from the directory containing this script. Use a fresh output directory.
set -euo pipefail
out=${1:?pass a fresh directory name}
mkdir "$out"
export LC_ALL=C TZ=Europe/Stockholm TMPDIR="$PWD/$out"
exec > "$out/generation.log" 2>&1
set -x
date -Iseconds
uname -smr
cat /etc/os-release
lscpu | grep -E '^Model name|^Architecture|^CPU\(s\)|^Flags:'
bash --version
g++ --version
ldd --version
python3 -VV
sha256sum generate.cpp generate.sh
g++ -std=c++20 -O3 -march=native -Wall -Wextra -Wpedantic generate.cpp -o "$out/generate"
"$out/generate" 16777215 > "$out/terms.tsv"
sha256sum "$out/terms.tsv"
wc -l "$out/terms.tsv"
date -Iseconds
