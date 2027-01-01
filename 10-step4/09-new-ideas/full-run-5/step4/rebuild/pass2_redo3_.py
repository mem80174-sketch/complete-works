""" REDO3 (task 4c, ): redo2 matched value-3 literals within 3 lines but excluded literals claimed by exact rows, and picked list-replication
literals that IndexError when walked. Redo3: candidates = every value-equal literal of the same file within 4 lines (no exclusion); the one-to-one best-reproducing
match is kept (same test). Writes PASS2-<tag>redo3.json (O_EXCL) + CKPT-pass2-<tag>redo3.jsonl. Original redo2 text follows.
: pass 2 for the one sim whose redo said 'moved' only because three recorded inputs were 'not found again' (gpu_p_hard_: the literal 3 on
sims_improve_.py lines 130 / 133 was recorded; this process numbers those multi-line literals on lines 131 / 132). Fix: when no input has the exact line+value,
the candidates are the inputs of the same file with the same value within 3 lines that no exact row claims; the row must still REPRODUCE its crossovers and walk ends
there (same test). Checkpoint CKPT-pass2-<tag>redo2.jsonl; writes PASS2-<tag>redo2.json (O_EXCL). finalize reads it after redo."""
import sys,os,json,types,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
tag=sys.argv[1]; sys.argv=[sys.argv[0]]
H=os.path.dirname(os.path.abspath(__file__))+'/'
src=open(H+'pass2_.py').read()
old="            if not cands: bad.append('input not found again: '+row['site']); continue"
new=("""            if not cands:
                _f,_l=row['site'].rsplit(' line ',1); _l=int(_l)
                _exact={(r2['site'],repr(r2['recorded_value'])) for r2 in r['rows']}
                cands=[i for i,s_ in enumerate(tgt.sites) if tgt.where(s_).rsplit(' line ',1)[0]==_f and s_[3]==row['recorded_value'] and abs(int(tgt.where(s_).rsplit(' line ',1)[1])-_l)<=4]
                if cands: bad_note.append('matched by value within 4 lines: '+row['site'])
            if not cands: bad.append('input not found again: '+row['site']); continue""")
assert old in src; src=src.replace(old,new).replace("        r=raw[sid]; bad=[]; n=0","        r=raw[sid]; bad=[]; n=0; bad_note=[]")
src=src.replace("out[sid]={'pass2':'unchanged' if not bad else 'moved','pass2_reruns':n,'pass2_differences':bad[:20]}","out[sid]={'pass2':'unchanged' if not bad else 'moved','pass2_reruns':n,'pass2_differences':bad[:20],'site_notes':bad_note}")
assert 'site_notes' in src
P2=types.ModuleType('P2b'); P2.__file__=H+'pass2_.py'; exec(compile(src,H+'pass2_.py(redo2)','exec'),P2.__dict__)
RB=P2.RB; raw=json.load(open(H+'REBUILD-RAW-%s.json'%tag)); redo=json.load(open(H+'PASS2-%sredo2.json'%tag))
todo=[k for k,v in redo.items() if v['pass2']!='unchanged']
groups=collections.defaultdict(list)
for sid,v in raw.items():
    if 'rows' in v: groups[RB.script_of(sid) or sid].append(sid)
jobs=[(sids,{s:raw[s] for s in sids}) for sids in groups.values() if any(s in todo for s in sids)]
CK=H+'CKPT-pass2-%sredo3.jsonl'%tag; res={}
for j in jobs:
    jk,r=P2._w(j); res.update(r)
    fd=os.open(CK,os.O_WRONLY|os.O_CREAT|os.O_APPEND,0o600); os.write(fd,(json.dumps({'job':jk,'r':r},default=str)+'\n').encode()); os.fsync(fd); os.close(fd)
    print('done',j[0],collections.Counter(v['pass2'] for v in r.values()),[v.get('site_notes') for v in r.values()],[v.get('pass2_differences') for v in r.values()],flush=True)
res={k:v for k,v in res.items() if k in todo}
fd2=os.open(H+'PASS2-%sredo3.json'%tag,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd2,json.dumps(res,default=str,indent=0).encode()); os.close(fd2)
print('redo3 written',collections.Counter(v['pass2'] for v in res.values()))
