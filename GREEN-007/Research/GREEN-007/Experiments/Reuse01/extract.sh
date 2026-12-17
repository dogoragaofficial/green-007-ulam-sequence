#!/usr/bin/env bash
set -euo pipefail
out=${1:?pass a fresh directory name}
terms=${2:-../../Lead/Gap02/Extend/run01/terms.tsv}
scan=${3:-../../Architect/GapForcing01/scan.tsv}
mkdir "$out"
export LC_ALL=C TZ=Europe/Stockholm TMPDIR="$PWD/$out"
set -C
exec > "$out/extraction.log" 2>&1
set -x
date -Iseconds
uname -smr
cat /etc/os-release
g++ --version
python3 -VV
bash --version
sha256sum --version
sha256sum Protocol.md extract.sh extract.cpp inputs.sha256
test "$(sha256sum "$terms" | cut -d' ' -f1)" = "$(sed -n '1s/ .*//p' inputs.sha256)"
test "$(sha256sum "$scan" | cut -d' ' -f1)" = "$(sed -n '2s/ .*//p' inputs.sha256)"
g++ -std=c++20 -Wall -Wextra -Wpedantic -O3 extract.cpp -o "$out/extract"
time "$out/extract" "$terms" "$scan" "$out"
sha256sum "$out/first.tsv" "$out/near.tsv"
date -Iseconds
