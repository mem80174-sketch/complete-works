import json,sys,csv
sys.path.insert(0,'/workspace/legal/09-new-ideas/run-pick5-/scratch'); from docgen import topdf
R='/workspace/legal/09-new-ideas/run-pick5-/matrix/'
fl=['water','dielectric (fluorinated class)','oil (mineral-oil class)']; mats=['Al','Cu']; tiers=['C','M','P']
LIC=['Sell','License','Rent']; TER=['US only','US + allies','Global']
Hn=4; sh=10+1   # 10 plain shapes + hybrid
per=Hn*sh
rows=[(f,m,t) for f in fl for m in mats for t in tiers]
tot_modes=len(rows)*per
assert tot_modes==792
cells=tot_modes*len(LIC); variants=cells*len(TER)
md=['# OFFERING MATRIX — fin block modes x sell / license / rent x territory (no prices)\n',
'Sat Nov 28, 2026 (Pacific time). CONTENT ONLY: nothing offered, sent or filed. **C < M < P** (C least, P best, by pump class: C 2 kPa, M 10 kPa, P 50 kPa, ASSUMED). Each cell = **%d modes** (4 fin heights x 10 plain shapes + hybrid); every mode stays separately selectable.\n'%per,
'| Fluid | Metal | Tier | '+' | '.join('%s: %s'%(l,t) for l in LIC for t in TER)+' |','|---|---|---|'+'---|'*9]
for f,m,t in rows: md.append('| %s | %s | %s | '%(f.split(' (')[0],m,t)+' | '.join('%d'%per for _ in range(9))+' |')
md.append('\n**Totals.** %d fin modes x 3 licence kinds = **%d offerings**; x 3 territory variants = %d variants (territory is a variant, not a separate offering). Plus **576 build option cells** (4 builds x tier x L x fin height x fluid x metal, `FLOW-LENGTH-BUILDS-.csv`) that carry the real flow lengths.\n'%(tot_modes,cells,variants))
md.append('**Licence kinds.** *Sell* = the buyer owns the unit; *License* = the right to make or use the design under terms; *Rent* = the unit stays owned and is supplied for a period. **Territory.** US only; US + allies; Global (ASSUMED groupings, counsel to refine).\n')
md.append('**Not in this matrix (named only):** every sealed, secret, military or nuclear item; the Syldrun control layer; any item PPA-21 still HELD. Global and allied offerings are subject to export rules that counsel (counsel, intake Dec 7) must confirm. The hybrid is an option mode with no measured benefit at 2 kPa and above. All performance is model-only until bench tests B1 to B15.\n')
open(R+'OFFERING-MATRIX-.md','w').write('\n'.join(md))
topdf(R+'OFFERING-MATRIX-.md',landscape=True,css_extra='body{font-size:8.5px;margin:6px}td,th{font-size:7px;padding:1px 3px}h1{font-size:12px}p{margin:3px 0}')
with open(R+'OFFERING-MATRIX-.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['fluid','metal','tier','licence','territory','modes'])
    for (a,b,c) in rows:
        for l in LIC:
            for t in TER: w.writerow([a.split(' (')[0],b,c,l,t,per])
json.dump({'modes':tot_modes,'offerings':cells,'variants':variants,'per_cell':per,'rows':len(rows)},open(R+'matrix-stats.json','w'))
print(tot_modes,cells,variants)
