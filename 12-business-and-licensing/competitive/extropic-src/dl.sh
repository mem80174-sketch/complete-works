#!/bin/bash
cd /workspace/legal/competitive/extropic-src
for p in 20250165761 20250238667 20250238670 20250238675 20250284867 20250284562 20250284947 20250284948 20250284949 20250284959 20250284998 20250284999 20250373202 20250390640 20250390737 20250390751 20260031794 20260031800 20260039303 20260044167 20260081600 20260081601 20260127244 20250284924 20250217434 20250217558; do
  f=US${p}A1.pdf
  if pdfinfo $f >/dev/null 2>&1; then pdftotext -layout $f US${p}A1.txt; continue; fi
  for try in 1 2 3 4; do
    curl -s -m 900 -o $f -A 'Mozilla/5.0' "https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/$p"
    if pdfinfo $f >/dev/null 2>&1; then break; fi
  done
  pdftotext -layout $f US${p}A1.txt 2>/dev/null
  echo "$p $(pdfinfo $f 2>/dev/null | grep Pages) txt=$(wc -c < US${p}A1.txt 2>/dev/null)" >> dl.log
done
echo ALLDONE >> dl.log
