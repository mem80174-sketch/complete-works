import json,re,os
import split_t3650u as SP
import docs2
gen=SP.gen
S=json.load(open('summary3.json')); BN=json.load(open('bun3.json'))
docs2.S=S; docs2.BN=BN; docs2.BYID.update(SP.BYID)
_of=docs2.flags
def flags(k):
    f=[x for x in _of(k) if not x.startswith('**Export check')]
    if k=='H': return ['**HELD — NOT TO BE FILED.** Every item here waits for counsel (counsel) to finish an export-control and secrecy-order (35 USC 181) review, per project : "".']+[x for x in f if not x.startswith('#320')]
    f.append('**Export / secrecy-order screen done ():** space power beaming, space platforms, launch and return, qubit / trapped-ion, rocket / propulsion and shield-type entries were moved to the held PN-8H (JX-PPA-036). None remain in this packet.')
    return f
docs2.flags=flags
res={}
import sys
ONLY=sys.argv[1:] or ['A','BC','D','X1','X2','H']
prev=json.load(open('final_packets3.json'))
res.update(prev)
for k in ONLY:
    SP.BUILDING[0]=k
    res[k]=docs2.packet(k)
if 'H' in ONLY:
  d=S['H']['dir']
  for f in os.listdir(d):
      if 'filing-card' in f: os.remove(os.path.join(d,f))
  rows=SP.HOLD_ROWS; held=json.load(open('held_.json'))['ids']
  rd=open(f'{d}/README.md').read()
  rd=rd.replace('Draft packet for project. **Nothing filed, sent, or paid.**','**HELD DRAFT — NOT TO BE FILED** until counsel finishes the export / secrecy-order review. Nothing filed, sent, or paid. No filing card is provided on purpose.')
  rd+='\n## Why each item is held ()\n\n| Item | Moved from | Reason |\n|---|---|---|\n'+''.join(f'| #{n} {gen.trimw(gen.short_title(gen.rows[str(n)]["name"]),70)} | {v[0]} | {v[1]} |\n' for n,v in rows.items())
  rd+='\n| Numeral (new) | ID | Moved from (old numeral) | Version | Reason |\n|---|---|---|---|---|\n'+''.join(f'| {a} | {b} | {c} ({d_}) | {t.replace("|","/")} | {w} |\n' for a,b,c,d_,w,t in held)
  rd+='\nThe three HelioMesh optional claims (#322/#369, #375, #323) moved here from PN-8BC with their chat approval () kept on record.\n'
  open(f'{d}/README.md','w').write(rd)
  open(f'{d}/HELD-DO-NOT-FILE.txt','w').write('PN-8H (JX-PPA-036) is HELD. Do not file, upload or send. Counsel export / secrecy-order review first (project ).\n')
json.dump(res,open('final_packets3.json','w'),indent=1)
for k,v in res.items(): print(k,v['code'],v['total'],v['fee'],v['n'],v['claims'])
