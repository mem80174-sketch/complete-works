
import json
o={}
L,W,D=50,20,6; V=L*W*D; A=L*W
sw=1025; ice=980
o['plain_reserve_pct']=100*(1-ice/sw)
ba=10*40*0.092903
o['barge_usd_m2']=36000/ba
o['barge_deckload_kg_m2']=36000*0.4536/ba
ins_m3=14.10/(16*0.092903*0.0254)
o['polyiso_usd_m3']=ins_m3
Asb=2*(L+W)*D+A
ins=Asb*0.2*ins_m3
o['insulation_usd']=ins
target=sw*0.7
for name,rho,price in (('foamglass',115,200),('eps',22,52/0.764555)):
    f=(ice-target)/(ice-rho)
    vol=f*V
    o[name]={'fraction':f,'m3':vol,'cells_usd':vol*price,'lower_bound_usd_m2':(vol*price+ins)/A}
o['module_max_payload_kg_m2']=0.3*sw*D
# payload with 1 m freeboard
o['module_payload_1m_freeboard_kg_m2']=(sw*(D-1)-target*D)
F=[-12,-12,-11,4,23,36,42,40,34,21,6,-6]
C=[(x-32)*5/9 for x in F]
days=[31,28,31,30,31,30,31,31,30,31,30,31]
o['months_below_m16']=sum(c<-16 for c in C)
o['months_below_m10']=sum(c<-10 for c in C)
U=0.024/0.2
# wetted area at 70% draft
draft=0.7*D
Aw=A+2*(L+W)*draft
Adry=2*(L+W)*(D-draft)
leak=0; passive=0
for c,d in zip(C,days):
    q=U*(Aw*(-1.8+16)+Adry*(c+16))
    if c>-16: leak+=q*d*24/1000
    else: passive+=q*d*24/1000
o['insulated_leak_kW_avg']=U*(Aw*14.2)/1000
o['warm_month_leak_kWh']=leak
o['cold_month_leak_kWh']=passive
# deck uninsulated: surface convection h=10 W/m2K
deck=sum(10*A*(c+16)*d*24/1000 for c,d in zip(C,days) if c>-16)
o['bare_deck_warm_kWh']=deck
o['insulated_deck_warm_kWh']=sum(U*A*(c+16)*d*24/1000 for c,d in zip(C,days) if c>-16)
m=V*(1-o['eps']['fraction'])*ice
o['ride_through_days_5K_insulated']=m*2100*5/(U*Aw*14.2)/86400
o['freeze_MWh_thermal']=m*(334+4.19*5+2.1*16)/3.6e6
print(json.dumps(o,indent=1))
