#  FULL RUN copy (from the *_.py chain; that chain is NOT changed). Outputs only in full-run-/.
#  FULL RUN: NEW copy of place_.py (that file is NOT changed); outputs in step4/combine-/ and *- files.
"""Placement chosen by test ()  FULL RUN (NEW copy of place_.py): for each new knob, the master rows where it ranks highest (two-way score, percentile within the row)."""
import sys as _gs; _gs.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); import guard_t4298u  #  full write guard
import json
F = json.load(open('combine-/ROWS-VS-NEW-.json')); D = json.load(open('combine-/IDDESC-.json'))
SEAL = {30, 43, 296, 297, 298, 299, 303, 304} | set(range(306, 316))
out = {}
knobs = sorted({k for v in F.values() if v for k in v})
for k in knobs:
    sc = [(v[k][1], v[k][0], r) for r, v in F.items() if v and int(r[3:]) not in SEAL]
    sc.sort(reverse=True)
    out[k] = {'rows_top10pct': sum(1 for p, s, r in sc if p >= 0.9), 'rows_nonzero': sum(1 for p, s, r in sc if s > 0),
              'best_rows': [(r, s, p, D.get(r, ['?'])[0][:70]) for p, s, r in sc[:8]]}
json.dump(out, open('combine-/PLACEMENT-.json', 'w'), indent=1, ensure_ascii=False)
for k, v in out.items():
    print(k, v['rows_top10pct'], v['rows_nonzero']); [print('   ', x) for x in v['best_rows'][:6]]
