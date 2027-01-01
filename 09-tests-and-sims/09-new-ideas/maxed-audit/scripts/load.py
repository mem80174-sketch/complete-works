import csv,json,re,collections
B='/workspace/legal/09-new-ideas/'
led={int(x['row']):x for x in csv.DictReader(open(B+'chain-coverage-/CHAIN-LEDGER-.csv')) if x['kind']=='ROW'}
master={int(k):v for k,v in json.load(open('/tmp/master_rows.json')).items()}
heat={r['row']:r for r in json.load(open(B+'run-fullrun-/step4/HEAT-ALL-ROWS-.json'))['rows']}
reg=json.load(open(B+'run-fullrun-/step4/REGISTRY-RERUN-.json'))
tiers=json.load(open(B+'run-fullrun-/step4/TIERS-ALL-ITEMS-.json'))
def rows_of(v):
    out=set()
    for s in v.get('serves',[]) or []:
        s=re.sub(r'(?i)picks?\s*(#?\d+[ ,/&]*)+','',str(s))
        for n in re.findall(r'#(\d+)',str(s)): out.add(int(n))
        for n in re.findall(r'INV0*(\d+)\b',str(s)): out.add(int(n))
    return {n for n in out if 1<=n<=381}
sims=collections.defaultdict(list)
for k,v in reg.items():
    for n in rows_of(v): sims[n].append((k,(v.get('verdict') or '')))
# gap list destinations
gl=open(B+'chain-coverage-/GAP-LIST-.md').read().split('## Version gaps')[0]
dest={}
for m in re.finditer(r'^\| (\d+) (.*?) \| (GAP|GENERAL|[A-Z-]+) \| (.*?) \|$',gl,re.M):
    dest[int(m.group(1))]=(m.group(3),m.group(4).strip())
# q20 table
q20={}
for l in open(B+'run-fullrun-/Q20-TABLE-.md'):
    m=re.match(r'^\| #(\d+) \| (.*?) \| (.*?) \| (.*?) \| (.*?) \| (.*?) \|$',l)
    if m: q20[int(m.group(1))]=m.groups()[1:]
