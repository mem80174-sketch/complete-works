""" tasks 4c/4d/4b: SERVING-REBUILD--tl3.json (new; tl2 untouched).
4d: the 3 empty-signature sims are a pointer (q384 store: 'No figure invented; needs salt property data and a bench'), a rule check (q385 no-mil gate:
'gate on' text) and a pointer (q386 lane crosscheck: 'see combine'). They compute no number, so they have nothing to walk; they are classed
'n/a: no computed result (pointer / rule check)' and no longer block their group's P-stop. Nothing was invented for them (no the words or PUBLIC figure
fills the salt storage value in the record). The 14 group mates that met the P-stop per sim become route b.
4b: deepfake sim walked further with a disk row-file (CKPT-deepfake.jsonl). 4c: gpu_p_hard redo3 result recorded as is."""
import json,os,sys
H=os.path.dirname(os.path.abspath(__file__))+'/'; ROOT=os.path.abspath(H+'../../')+'/'
s=json.load(open(ROOT+'SERVING-REBUILD--tl2.json')); p=json.load(open(ROOT+'SERVING-REBUILD--tl2-PSTOP-CHECK.json'))
df=[json.loads(l) for l in open(H+'deepfake-memmap-/CKPT-deepfake.jsonl')]
r3=json.load(open(H+'PASS2-pass1credo3.json'))
sims=s['sims']; changed={}
for sid,v in p['sims'].items:
    cl=v['classification']
    if cl.startswith('P-stop met per sim'):
        sims[sid]=dict(sims[sid],route='b',route_note='tl3: P-stop met per sim (%s); the group stop was blocked only by members with no computed result'%cl); changed[sid]='b'
    elif cl.startswith('no computed result'):
        sims[sid]=dict(sims[sid],route='n/a: no computed result (pointer / rule check) - nothing to walk',route_note='tl3: '+cl); changed[sid]='n/a'
    elif 'deepfake' in sid:
        seq=[(d['nF'],(d['worst'],d['mid'],d['best'])) for d in df if d['nF']>=32768]
        sims[sid]=dict(sims[sid],route_note='tl3: walked further on disk: %s; P-stop needs 10 unchanged doublings after 32768 (to ~33.5M features, ~1.07 TB per matrix) - beyond this box (80 GB free disk)'%json.dumps(seq))
        changed[sid]='not done (machine end)'
g=r3.get('gpu_p_hard_')
if g: sims['gpu_p_hard_']=dict(sims['gpu_p_hard_'],route_note='tl3: redo3 (any value-3 literal within 4 lines) still re-runs IndexError at 3072 where the record says unchanged: the recorded literal is not re-located by line+value in this process; checker artifact, result itself unaffected'); changed['gpu_p_hard_']='not done (checker)'
import collections
cnt=collections.Counter('b' if v.get('route')=='b' else ('n/a' if str(v.get('route','')).startswith('n/a') else 'not done') for v in sims.values)
s['run']=' tl3'; s['counts']=dict(cnt); s['tl3_changes']=changed
fd=os.open(ROOT+'SERVING-REBUILD--tl3.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
with os.fdopen(fd,'w') as f: json.dump(s,f,indent=1,default=str)
print(dict(cnt),changed)
