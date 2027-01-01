"""Sec 23.15 sim: can any tiered model step up +512 bits using the gated-laser in-stack reduction at 10 % bursty activity? Same combo, >=15 % margin, C<M<P kept vs unchanged neighbours."""
import json, maxw as MW, rebalance as RB
fam=json.load(open("rebalance_results.json"))["family"]
I=0.5*0.9*0.95; d=min(1,1.15*0.1/(1-I)); SH=1-(1-I)*d; OPT=10**(-0.7)*0.15
out={}
for k,x in fam.items():
    g,t,i=k.split("|"); w=x["bits"]+512
    y=MW.ev(t,w,RB.CF[x["combo"]],MW.E[g],stacks=60)
    S=y["instack"]-y["laser_W"]*OPT*SH; m=100*(1-S/y["ceiling"])
    c,mm,p=(fam[f"{g}|{q}|{i}"] for q in "CMP"); nb={"C":c,"M":mm,"P":p}
    tb=y["TBs"]; okord={"C":w<mm["bits"] and tb<mm["TBs"],"M":c["bits"]<w<p["bits"] and c["TBs"]<tb<p["TBs"],"P":w>mm["bits"] and tb>mm["TBs"]}[t]
    ok=m>=15 and y["link"]=="feasible" and okord
    out[k]=dict(model=f'{g} {t} {x["tier"]} {x["bits"]}->{w}',combo=x["combo"],TBs=tb,instack_gated=round(S,1),ceiling=y["ceiling"],margin_gated=round(m,1),margin_ungated=y["margin_pct"],order_ok=okord,step_up_ok=ok)
    print(out[k])
json.dump(dict(assumption="10 pct bursty activity gating; in-stack light reduced by {:.3f}".format(SH),rows=out),open("stepup_results.json","w"),indent=1,default=lambda o:o.item())
