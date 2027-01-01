
import json
o={}
L,W,D=50,20,6; V=L*W*D; A=L*W; sw=1025; ice=980
ins_m3=14.10/(16*0.092903*0.0254)
surf=2*A+2*(L+W)*D
ins=surf*0.2*ins_m3
barge=36000/(400*0.092903)*A
o['barge_equivalent_usd']=barge; o['insulation_all_faces_usd']=ins
for name,rho,price in (('foamglass',115,200),('eps',22,52/0.764555)):
    f=(ice-sw*0.7)/(ice-rho); m=V*(1-f)*ice
    fib=0.14*m/1000*165
    fr=0.86*m*(334+4.19*5+2.1*16)/3600/3*0.0862
    tot=f*V*price+ins+fib+fr
    o[name]={'fiber_t':0.14*m/1000,'fiber_usd':fib,'freeze_usd':fr,'total_usd':tot,'usd_m2':tot/A,'budget_left_usd':barge-tot}
# 8 thermosyphons: conduction through ice from a tube
import math
# cylinder in infinite medium, steady radial
r1=0.05; r2=math.sqrt(A/8/math.pi)
kice=2.2
q=2*math.pi*kice*D*8/math.log(r2/r1)  # 8 K difference
o['eight_thermosyphons_kW_at_8K']=8*q/1000
o['thermosyphon_spacing_radius_m']=r2
# annual leak all faces
U=0.024/0.2
F=[-12,-12,-11,4,23,36,42,40,34,21,6,-6]; C=[(x-32)*5/9 for x in F]
days=[31,28,31,30,31,30,31,31,30,31,30,31]
draft=0.7*D; Aw=A+2*(L+W)*draft; Aa=A+2*(L+W)*(D-draft)
tot=sum(U*(Aw*14.2+Aa*(c+16))*d*24/1000 for c,d in zip(C,days))
o['annual_leak_all_insulated_kWh']=tot
o['chiller_usd_per_year_cop3']=tot/3*0.0862
print(json.dumps(o,indent=1))
