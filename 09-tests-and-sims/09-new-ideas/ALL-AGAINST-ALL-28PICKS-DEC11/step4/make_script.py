#!/usr/bin/env python3
# Build combine_28picks.py from the R3 combine (R3 file read only, not changed).
import re, json, os
R3='/workspace/legal/09-new-ideas/SUPER-COMBINE-DEC10-R2/R3/'
N='/workspace/legal/09-new-ideas/ALL-AGAINST-ALL-28PICKS-DEC11/'
s=open(R3+'step4/combine.py').read()
s=s.replace("RUN='/workspace/legal/09-new-ideas/SUPER-COMBINE-DEC10-R2/R3/'","RUN='%s'; R3='%s'"%(N,R3))
s=s.replace("sys.path[:0]=[ROOT+'STEP4-SIM-LIBRARY',RUN+'step4']","sys.path[:0]=[ROOT+'STEP4-SIM-LIBRARY']")
assert 'import audit_words as A\n' in s; s=s.replace('import audit_words as A\n','# audit_words import removed (not used here; it opens the words master)\n')
assert not re.search(r'\bA\.',s)
s=s.replace("json.load(open(RUN+'sims/SIMS.json'))","json.load(open(R3+'sims/SIMS.json'))").replace("json.load(open(RUN+'scratch/claims.json'))","json.load(open(R3+'scratch/claims.json'))")
# move the PL list ahead of scoring and add PICK + UPD items
i=s.index("PL=[('CH1-P01'"); j=s.index('PLS=',i); PLblock=s[i:j]
SPECSEC=r'''
import re as _re
for _id,_pk,_host,_what,_sort,_meth,_sims in PL: ITEMS.append(('PICK:'+_id,_host+' '+_what+' '+_meth,'pick'))
for _k,_v in P.items():
    if not _v.get('spec'): continue
    _t=open(ROOT+_v['spec']).read(); _m=_re.search(r'^### 6\.\d+ Results of the Dec 10-11, 2026 runs.*?(?=^### |^## )',_t,_re.M|_re.S)
    if _m: ITEMS.append(('UPD:'+_k,_m.group(0)[:6000],'update'))
'''
k=s.index('X=np.array')
s=s[:k]+PLblock+SPECSEC+'\n'+s[k:]
# extra top lists for picks and updates
s=s.replace("# leftover recheck rules","for _it in ITEMS:\n    if _it[2] in ('pick','update'): PT[_it[0]]={'vs_packets':topfor(_it[0],6,{'packet','candidate','chaos','pick','update'}),'vs_filed':topfor(_it[0],4,{'filed'}),'vs_rows':topfor(_it[0],6,{'row'}),'vs_leftovers':topfor(_it[0],4,{'leftover'})}\n# leftover recheck rules",1)
s=s.replace("json.dump(OUT,open(RUN+'step4/COMBINE.json','w'),indent=1,default=str)","OUT['kinds_count']=dict(collections.Counter(k for _,_,k in ITEMS))\njson.dump(OUT,open(RUN+'step4/COMBINE.json','w'),indent=1,default=str)")
open(N+'step4/combine_28picks.py','w').write('"""ALL-AGAINST-ALL Dec 11, 2026 re-run with the 28 picked chaotic-path placements and the Dec 10-11 update sections, adapted from R3/step4/combine.py."""\n'+s)
# packets.json repointed
P=json.load(open(R3+'step4/packets.json'))
P['PN-9C']['spec']='packet-JX-PPA-039-PN-9C/src/PN-9C-spec-v5-dec11.md'; P['386']['spec']='ppa-386-lanes-draft/src/PPA-386-spec-v8-dec11.md'; P['386']['num']='9500-9613'
for kk,d,r in (('V','JX-PPA-051','11100-11299'),('T','JX-PPA-052','11300-11399'),('C','JX-PPA-053','11400-11499'),('F7','JX-PPA-054','11500-11799'),('F8','JX-PPA-055','11800-12099')): P[kk]['docket']=d; P[kk]['num']=r
json.dump(P,open(N+'step4/packets.json','w'),indent=1)
print('ok', len(PLblock))

