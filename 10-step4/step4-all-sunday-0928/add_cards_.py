import json,numpy as np,re
M=json.load(open('catalog-meta-PRIVATE.json')); z=np.load('catalog-arrays.npz'); R=json.load(open('message-map-PRIVATE.json'))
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
def tagvec(t):
    s=t.lower(); return np.array([1.0 if re.search(TAG[k],s) else 0.0 for k in TAG])
X=[z['X']]; add=[]
for r in R:
    tid='' if '' in r['message_id'] else ('' if '' in r['message_id'] else None)
    if not tid: continue
    k='MSG-'+tid+'-CARD'
    if k in M['ids']:
        r['items']=[M['ids'].index(k)]
    else:
        M['ids'].append(k); M['desc'].append(r['txt']); M['origin'].append(r['message_id']+' '+r['date'])
        M['new_kind'].append('words-log message knob (card answer added per )'); M['new_priv'].append(bool(r['private']))
        add.append(tagvec(r['txt'] + (' silicon solar cell material' if tid=='' else '')))
        r['items']=[len(M['ids'])-1]
    r['cls']='idea/instruction'; r['how']='added as its own message knob (card answer, added per  "Yes add all")'
    print(tid, k, r['items'])
if add:
    X=np.vstack([z['X']]+add)
else: X=z['X']
np.savez('catalog-arrays.npz', X=X, ispriv=np.concatenate([z['ispriv'],np.zeros(len(add),bool)]), ispub=np.concatenate([z['ispub'],np.zeros(len(add),bool)]), neg0=z['neg0'])
json.dump(M,open('catalog-meta-PRIVATE.json','w')); json.dump(R,open('message-map-PRIVATE.json','w'))
print('catalog',len(M['ids']))
