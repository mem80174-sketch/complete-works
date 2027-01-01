#!/bin/bash
cd /workspace/legal/competitive/extropic-src/full
mkdir -p ocr
while ! grep -q ALLDONE dl2.log; do sleep 10; done
for f in US*A1.pdf; do
  p=${f%.pdf}
  [ -s ocr/$p.txt ] && continue
  mkdir -p ocr/$p
  pdftoppm -r 150 -gray -png $f ocr/$p/pg
  /workspace/ocrvenv/bin/python ocrpage.py ocr/$p ocr/$p.txt
  echo "$p ocr $(wc -c < ocr/$p.txt)" >> ocr/ocr.log
done
echo OCRDONE >> ocr/ocr.log
