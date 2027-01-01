import os,json,datetime
from zoneinfo import ZoneInfo
PT=ZoneInfo('America/Los_Angeles')
D='/home/box/sand-data/agents/b567aaf5-ed93-4f3e-8af5-c11023c07b09/attachments'
new=json.load(open('new-msgs.json'))
def ep(t): return datetime.datetime.strptime(t.replace(' PT',''),'%Y-%m-%d %H:%M:%S').replace(tzinfo=PT).timestamp()
# include  and earlier few from words file for context
rows=[json.loads(l) for l in open('../../WORDS-COMPLETE.jsonl')]
prev=[(r['id'],ep(r['time_pt'])) for r in rows if r['kind']=='message' and r['time_pt']>='2026-12-29 00']
msgs=prev+[(o['id'],ep(o['time_pt'])) for o in new]
start=ep('2026-12-28 20:00:00 PT')
for f in sorted(os.listdir(D), key=lambda f: os.stat(D+'/'+f).st_mtime):
    st=os.stat(D+'/'+f)
    if st.st_mtime < start: continue
    best=min(msgs,key=lambda m: abs(m[1]-st.st_mtime))
    print(datetime.datetime.fromtimestamp(st.st_mtime,PT).strftime('%m-%d %H:%M:%S'), oct(st.st_mode&0o777), f[:12], f.rsplit('.',1)[-1], st.st_size, 'nearest', best[0], round(st.st_mtime-best[1],1),'s')
