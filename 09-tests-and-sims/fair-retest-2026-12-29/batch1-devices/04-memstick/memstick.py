import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W=lambda gbs,pj: gbs*8*pj/1000
R={'validation_W':W(44.8,3.47)}
hbm=248/(4.8e12*8)*1e12
R['hbm3e_pJ_per_bit']=hbm
eff=0.90  # power conversion efficiency applied to the stick's added rails
RCD=0.542
out={}
for name,gbs,base in (('DDR5-5600_vs_5.9W',44.8,5.9),('DDR5-8000_vs_10W',64.0,10.0)):
  for phy in (4.4,11.6,27.7):
    for tow in (3.47,hbm):
      tot=(W(gbs,tow)+W(gbs,phy))/eff+RCD
      out[f'{name}_phy{phy}_tower{tow:.2f}']=dict(W=tot,ratio=tot/base)
    be=((base-RCD)*eff-W(gbs,phy))/(gbs*8/1000)
    out[f'{name}_phy{phy}_breakeven_tower_pJ']=be
R['pathA']=out
# path B: CXL x8. Baseline Micron CZ120 27 W typical. Controller core unknown.
ser=2*W(31.5,11.4)
R['pathB']=dict(serdes_W=ser,tower_W_at_3p47=W(31.5,3.47),tower_W_at_hbm=W(31.5,hbm),baseline_W=27,
  controller_budget_to_match_27W=(27-(ser+W(31.5,hbm))/eff))
# idle gating: compare at equal delivered bandwidth. Gating idle parts saves idle power only.
R['note']='At equal delivered bandwidth, gating idle towers cannot reduce the energy per transferred bit.'
json.dump(R,open('results.json','w'),indent=1); print(json.dumps(R,indent=1))
