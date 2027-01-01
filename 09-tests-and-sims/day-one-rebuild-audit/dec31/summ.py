import csv,glob
for f in sorted(glob.glob('/workspace/legal/day-one-rebuild-2026-12-29/tests/*/SUMMARY.csv')):
    rows=list(csv.DictReader(open(f)))
    print('==', f.split('/tests/')[1], len(rows))
    for r in rows:
        vals=list(r.values())
        print('  ', ' | '.join((v or '').replace('\n',' ')[:110] for v in vals[:6]))
