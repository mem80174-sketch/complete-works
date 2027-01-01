#!/bin/bash
cd /workspace/legal/competitive/extropic-src/full
get() { p=$1; f=US${p}A1.pdf
  pdfinfo $f >/dev/null 2>&1 && return
  for try in 1 2 3 4 5 6; do
    curl -s -m 1500 -o $f.part -A 'Mozilla/5.0' "https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/$p"
    if pdfinfo $f.part >/dev/null 2>&1; then mv $f.part $f; pdftotext -layout $f US${p}A1.txt; echo "$p OK $(pdfinfo $f | grep Pages) txt=$(wc -c < US${p}A1.txt)" >> dl2.log; return; fi
  done
  echo "$p FAIL" >> dl2.log
}
for p in 20260031794 20260081600 20260081601 20260044167 20260039303 20260031800 20250284562 20250165761 20250238667 20250238670 20250238675 20250284867 20250284947 20250284948 20250284949 20250284959 20250284998 20250284999 20250373202 20250390640 20250390737 20250390751 20260127244 20250284924 20250217434 20250217558; do get $p & done
wait
echo ALLDONE >> dl2.log
