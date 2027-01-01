import json,re,collections
from content import SEAL_RX
L=json.load(open('../ledger-final2.json'))
the=re.compile(r'the|adopted|step4b registry|coreconv|energyconv the|picked|PICK',re.I)
NOTHIS=re.compile(r'PUBLIC|sealed|optional',re.I)
FAM={
 'C':r'spider|helio|satell|orbit|space|sun ring|water tunnel|tunnel|desal|brackish|canal|ocean|sea\b|seawater|raft|swim|climber|inchworm|airship|carrier|drone|cleanup|garbage|geotherm|volcan|burrow|dig|rescue|starship|ferry|depot|fuel|oxygen|decontam|hive|spidey|amphib|subsea|gecko|leg|claw|tail|crab|mantis|lobster|ant\b|tsunami|bycatch|neuston|river|beam',
 'B':r'steam|riser|battery|grid|freez|ice|building|apartment|heat pump|hypocaust|roman|tire|wheel|vehicle|trailer|drive shaft|engine|oil|pump-free|pump|flush|latch backup|material|mats|superfluid|supersolid|lard|animal|making|mold|cast|bond|stretch|alloy|thin|dense|aging|wind|hvac|fan|vortex',
 'A':r'.',
}
def clean(s):
    s=re.split(r'\s\|\s',s)[0]
    s=re.sub(r'\s+[a-z0-9 /\-]{0,80}$', lambda m: m.group(0) if '(' in m.group(0) else '', s) if re.search(r'\)\s+[a-z ]+$',s) else s
    return s.strip
def pick:
    out=collections.defaultdict(list); sealed=[]; hold=[]
    for e in L:
        if e['kind']!='VERSION' or e['status']!='GAP': continue
        if not the.search(e.get('label','')+' '+e['id']) or NOTHIS.search(e.get('label','')): continue
        nm=e['name']
        if re.search(SEAL_RX,nm,re.I): sealed.append(e); continue
        if re.match(r'HHUR',e['id']) or re.search(r'hurricane',nm,re.I): hold.append(e); continue
        for b in 'CBA':
            if re.search(FAM[b],nm,re.I): out[b].append(e); e['bundle']='PN-8'+b.replace('A','A').replace('B','B'); break
    for b in out: out[b].sort(key=lambda e:-e['weight'])
    return out,sealed,hold
if __name__=='__main__':
    o,s,h=pick; print({k:len(v) for k,v in o.items},len(s),len(h))
    for e in o['A'][:8]: print(e['id'],clean(e['name'])[:120])
