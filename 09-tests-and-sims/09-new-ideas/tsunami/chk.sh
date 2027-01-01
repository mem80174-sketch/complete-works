cd /workspace/legal
for d in ppa-17-packet-2026-11-24 ppa-18-packet-2026-11-24 10-filing-packet; do (cd $d && r=$(sha256sum -c SHA256SUMS.txt 2>&1); echo "$d: $(echo "$r"|grep -c ': OK$') OK, $(echo "$r"|grep -vc ': OK$') not-OK"); done
r=$(sha256sum -c 09-new-ideas/supermax-step4-/PROTECTED-TREE-SHA256-BEFORE.txt 2>&1); echo "tree: $(echo "$r"|grep -c ': OK$') OK / $(wc -l < 09-new-ideas/supermax-step4-/PROTECTED-TREE-SHA256-BEFORE.txt)"
md5sum 09-new-ideas/fresh-sim-2026-11-16/claims/CLAIMS-DRAFT-v{9,10,11}.md
