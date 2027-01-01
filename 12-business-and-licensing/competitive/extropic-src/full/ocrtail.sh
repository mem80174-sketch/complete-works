#!/bin/bash
cd /workspace/legal/competitive/extropic-src/full
mkdir -p ocrc
worker(){ for f in "$@"; do p=${f%.pdf}; [ -s ocrc/$p.txt ] && continue; /workspace/ocrvenv/bin/python ocrtail.py $f >> ocrc/tail.log 2>&1; done; }
files=(US*A1.pdf)
w0=(); w1=(); w2=(); w3=()
i=0
for f in "${files[@]}"; do case $((i%4)) in 0) w0+=($f);; 1) w1+=($f);; 2) w2+=($f);; 3) w3+=($f);; esac; i=$((i+1)); done
worker "${w0[@]}" &
worker "${w1[@]}" &
worker "${w2[@]}" &
worker "${w3[@]}" &
wait
echo TAILDONE >> ocrc/tail.log
