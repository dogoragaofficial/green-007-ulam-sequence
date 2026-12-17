#!/bin/bash
set -euo pipefail
export LC_ALL=C TZ=Europe/Stockholm
out=$1
mkdir "$out"
exec > "$out/rows.log" 2>&1
set -x
date -Iseconds
g++ --version
src=../../../Architect/GapForcing01
data=../../Gap02/Extend/run01/terms.tsv
sha256sum "$data" "$src"/{scan.tsv,audit.json,classes.json,boundary.json,audit.py,GapForcing.md} audit_rows.cpp check.sh
g++ -std=c++20 -Wall -Wextra -Wpedantic -O3 -march=native audit_rows.cpp -o "$out/check"
time "$out/check" "$data" "$src/scan.tsv"
date -Iseconds
