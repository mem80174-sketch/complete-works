#!/bin/bash
cd /workspace/legal/competitive/extropic-src/full
for p in 20260081600 20250284562 20250284948 20250373202 20260127244 20250284999 20250284949 20250390737 20250165761 20250284867 20250238670 20250238675; do
  f=US${p}A1.pdf
  pdfinfo $f >/dev/null 2>&1 && continue
  for try in 1 2 3; do
    curl -s -m 1500 -o $f.part -A 'Mozilla/5.0' "https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/$p"
    if pdfinfo $f.part >/dev/null 2>&1; then mv $f.part $f; echo "$p OK3" >> dl3.log; break; fi
  done
  pdfinfo $f >/dev/null 2>&1 || echo "$p FAIL3" >> dl3.log
done
echo ALLDONE3 >> dl3.log
