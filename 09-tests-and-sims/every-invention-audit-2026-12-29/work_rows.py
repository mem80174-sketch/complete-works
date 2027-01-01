
import json,sys
best=json.load(open('/workspace/legal/every-invention-audit-2026-12-29/work_master1.json'))
w=int(sys.argv[1])
for n in sys.argv[2:]:
    i,c=best[n]
    print(f'#{n} L{i}: '+' || '.join(c[:4])[:w]); print()
