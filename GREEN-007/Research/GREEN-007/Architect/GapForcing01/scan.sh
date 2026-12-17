#!/bin/bash
set -eu
sha256sum ../../Lead/Gap02/Extend/run01/terms.tsv
echo 'f22cf2f57902b7cc1894dd04e4d7e88fd33ba54a0ea927ddf2b0d8676da7ecb2  ../../Lead/Gap02/Extend/run01/terms.tsv' | sha256sum --check
g++ --version
g++ -std=c++20 -fopenmp -O3 -march=native scan.cpp -o scan
time ./scan
