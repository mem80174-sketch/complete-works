import json,sys,csv
sys.path.insert(0,'/workspace/legal/09-new-ideas/run-pick5-/scratch'); from docgen import topdf
R='/workspace/legal/09-new-ideas/run-pick5-/matrix/'
fl=['water','dielectric (fluorinated class)','oil (mineral-oil class)']; mats=['Al','Cu']; tiers=['C','M','P']
LIC=['Sell','License','Rent']; CC=['Commercial','Government']; TER=['US only','US + allies','Global']
per=44; rows=[(f,m,t) for f in fl for m in mats for t in tiers]
tot_modes=len(rows)*per; assert tot_modes==792
cells=tot_modes*len(LIC)*len(CC); variants=cells*len(TER); twin=28*3*len(LIC)*len(CC)
md=['# OFFERING MATRIX v2 — fin-block modes x sell / license / rent x customer class (commercial, government) x territory (no prices)\n',
'Sat Nov 28, 2026 (Pacific time). CONTENT ONLY: nothing offered, sent or filed. **C < M < P** (C least, P best, by pump class: C 2 kPa, M 10 kPa, P 50 kPa, ASSUMED). **Government is a customer class, not a tier**: the tier is the performance class set by the pump, and a government buyer takes C, M or P like anyone else. Each cell = **%d modes** (4 fin heights x 10 plain shapes + hybrid); every mode stays separately selectable.\n'%per,
'| Fluid | Metal | Tier | '+' | '.join('%s / %s'%(l,c[:4]+'.') for l in LIC for c in CC)+' |','|---|---|---|'+'---|'*6]
for f,m,t in rows: md.append('| %s | %s | %s | '%(f.split(' (')[0],m,t)+' | '.join('%d'%per for _ in range(6))+' |')
md.append('\n**Totals.** %d fin modes x 3 licence kinds x 2 customer classes = **%d offerings**; x 3 territory variants (US only, US + allies, Global) = **%d variants** (territory is a variant, not a separate offering). Compare : 2,376 offerings and 7,128 variants without the customer class. Civilian twins: 28 systems x 3 tiers x 3 licence kinds x 2 customer classes = %d offerings.\n'%(tot_modes,cells,variants,twin))
md.append('**Customer class.** *Commercial* = business or consumer buyer; *Government* = public-sector buyer. Government buys on its own procurement terms; export rules and any government-licence rights (none arise unless federal funds were used; none were) are for counsel (counsel, intake Dec 7).\n')
md.append('**Licence kinds.** *Sell* = the buyer owns the unit; *License* = the right to make or use the design under terms; *Rent* = the unit stays owned and is supplied for a period. **Territory.** US only; US + allies; Global (ASSUMED groupings, counsel to refine).\n')
md.append('**Not in this matrix (named only):** every sealed, secret, military or nuclear item (53 category-B and 3 civilian nuclear items stay sealed for the lawyer); the Syldrun control layer. The hybrid is an option mode with no model gain above about 1 kPa.')
open(R+'OFFERING-MATRIX-.md','w').write('\n'.join(md))
topdf(R+'OFFERING-MATRIX-.md',landscape=True,css_extra='body{font-size:8.5px;margin:6px}td,th{font-size:7px;padding:1px 3px}h1{font-size:12px}p{margin:3px 0}')
with open(R+'OFFERING-MATRIX-.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['fluid','metal','tier','licence','customer_class','territory','modes'])
    for (a,b,c) in rows:
        for l in LIC:
            for cc in CC:
                for t in TER: w.writerow([a.split(' (')[0],b,c,l,cc,t,per])
json.dump({'modes':tot_modes,'offerings':cells,'variants':variants,'per_cell':per,'rows':len(rows),'twin_offerings':twin},open(R+'matrix-stats.json','w'))
print(tot_modes,cells,variants,twin)
