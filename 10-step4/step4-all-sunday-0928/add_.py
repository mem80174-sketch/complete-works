import json, re, numpy as np, os
os.umask(0o077)
M=json.load(open('catalog-meta-PRIVATE.json')); z=np.load('catalog-arrays.npz')
R=json.load(open('message-map-PRIVATE.json'))
ids=M['ids']
assert ids[-1]=='SOLVE-17-NUC-DECAY-PATH-FAIL'
assert not any(k in ids for k in ['MSG-','MSG-','MSG-','NUC-ITEM17-project-ANSWER-'])
assert R[-1]['message_id']==''
TAG={'make':r'mold|cast|print|fab|making|manufactur|lithograph|etch|weld|fus(e|ing)|forge|assembl|factory|build',
 'thin':r'thin|small|tiny|micro|nano|film|layer|coat|pinhole|stretch',
 'light':r'light|laser|prism|optic|photon|colou?r|pixel|phosphor|fps',
 'electron':r'electron|beam|charge|\bion|plasma|polar|magnet|coil|field|crt|deflect|trap',
 'heat':r'heat|cool|therm|refreeze|radiat|\bice\b|pykrete',
 'energy':r'power|energy|store|battery|cube|charger|pocket|fuel|solar|convert',
 'compute':r'core|cpu|gpu|hbm|chip|compute|serdes|adc|dac|memory|rack|cuda|code|software|agent|pr\b|skill',
 'security':r'syldrun|kill|secur|lock|\bkey|bait|observer|stamp|quarantine|bubble|shadow|marked|undo|asks? (first|before)|reproduc|control layer',
 'sense':r'sens|detect|measur|radar|sonar|probe|\bmap|scan|echo|warn',
 'bio':r'food|farm|crop|plant|greenhouse|hungry|water|cell|gene|bio',
 'mobility':r'vehicle|truck|\bcar\b|trailer|drive|autonom|robot|ship|carrier|spider|arm|leg|omni|wheel',
 'structure':r'building|tower|factory|container|frame|hull|module|campus|hexag|chassis|stone|clamp',
 'mats':r'\bmat|material|metal|alloy|ceramic|polymer|gel|foam|crystal|glass|supercond|stretch',
 'space':r'space|orbit|mars|satellite|deep',
 'path':r'path|cable|channel|pipe|hose|lane|route|link|superlink|h-tree|shield'}
T=list(TAG)
def tagvec(t):
    s=t.lower; return np.array([1.0 if re.search(TAG[k],s) else 0.0 for k in T])
# check tag rule reproduces existing sunday items
bad=[k for i,k in enumerate(ids) if i>=M['n_base'] and not np.array_equal(tagvec(M['desc'][i]), z['X'][i])]
print('non-base items whose stored tags differ from plain tagvec:',len(bad), bad[:10])
W='/workspace/legal/WORDS-MASTER.txt'
txt=open(W,encoding='utf-8').read
def msg(mid):
    m=re.search(r'\['+mid+r'\][^\n]*\n(.*?)(?=\n\n\[|\Z)', txt, re.S)
    return m.group(1).strip
msgs={k:msg(k) for k in ['','','','']}
for k,v in msgs.items: print(k, repr(v[:80]))
assert msgs['']==""
CORR=' project  (): "." Items 1-17 are recorded as project\'s and solved.'
new=[
 ('MSG-', msgs[''], ' 2026-12-20 11:09 PT', False, 'words-log message knob'),
 ('MSG-', msgs[''], ' 2026-12-20 11:11 PT', False, 'words-log message knob'),
 ('MSG-', msgs[''], ' 2026-12-20 11:13 PT', False, 'words-log message knob'),
]
ANS=('project\'s own answer to item 17 (, ), private nuclear track, linked to SOLVE-17-NUC-DECAY-PATH-FAIL. '
     'Item 17 on the list: "How should the separate nuclear system keep removing decay heat if one cooling path fails?" '
     'project, verbatim: "' + msgs[''] + '" '
     'Recorded as project\'s own answer; items 1-17 are the and solved (). No optional solution is added or on record.')
new.append(('NUC-ITEM17-project-ANSWER-', ANS, ' 2026-12-20 11:18 PT', True, 'sunday the item ( project own item 17 answer, private nuclear)'))
n0=len(ids)
Xn=[]
for k,d,o,p,kind in new:
    M['ids'].append(k); M['desc'].append(d); M['origin'].append(o); M['new_priv'].append(p); M['new_kind'].append(kind)
    Xn.append(tagvec(d))
idx={k:i for i,k in enumerate(M['ids'])}
# link SOLVE-17 to the answer
i17=idx['SOLVE-17-NUC-DECAY-PATH-FAIL']
M['desc'][i17]=M['desc'][i17]+' Linked to project\'s own item 17 answer, NUC-ITEM17-project-ANSWER- (, ), kept in the wording.'
seq=R[-1]['seq']
solve_idx=[idx[k] for k in ids if k.startswith('SOLVE-')] + [idx[k] for k in ['SUN-SA-USES-7814','SUN-SC3-PILOT-SAFETY-7817','SUN-SM-SUNRING-USES-7819','SEAL-SF6-NUC-STORM-7822','SUN-HM-CLOUDS-7823']]
rows=[
 dict(message_id='', date='2026-12-20 11:09 PT', cls='idea/instruction', how='added as its own message knob MSG- (project: the 17 are likely irrelevant or mostly not needing the involvement; the owner licenses; Step 4 comprises all the things and words)', items=[idx['MSG-']], private=False, txt=msgs['']),
 dict(message_id='', date='2026-12-20 11:11 PT', cls='idea/instruction', how='added as its own message knob MSG- (project: it needs Step 4 to see if the owner makes anything)', items=[idx['MSG-']], private=False, txt=msgs['']),
 dict(message_id='', date='2026-12-20 11:13 PT', cls='idea/instruction', how='added as its own message knob MSG-; cited by the 17 solving-list items, which record items 1-17 as project\'s and solved', items=[idx['MSG-']]+sorted(set(solve_idx)), private=False, txt=msgs['']),
 dict(message_id='', date='2026-12-20 11:18 PT', cls='idea/instruction', how='added as project\'s own private nuclear knob NUC-ITEM17-project-ANSWER- (the item 17 answer, verbatim), linked to SOLVE-17-NUC-DECAY-PATH-FAIL', items=[idx['NUC-ITEM17-project-ANSWER-'], i17], private=True, txt=msgs['']),
]
for r in rows:
    seq+=1; r['seq']=seq; R.append(r)
X=np.vstack([z['X'], np.vstack(Xn)])
np.savez('catalog-arrays.npz', X=X, ispriv=np.concatenate([z['ispriv'], np.array([n[3] for n in new],bool)]), ispub=np.concatenate([z['ispub'], np.zeros(len(new),bool)]), neg0=z['neg0'])
json.dump(M, open('catalog-meta-PRIVATE.json','w'))
json.dump(R, open('message-map-PRIVATE.json','w'))
for k,d,o,p,kind in new: print(k, idx[k], tagvec(d).astype(int).tolist)
print('catalog', len(M['ids']), 'messages', len(R), 'last', R[-1]['message_id'])
