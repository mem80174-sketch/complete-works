#!/usr/bin/env python3
"""Stage 1: independent recomputation of Sections 19 and 21 numbers (engineering estimates only)."""
import math, json
def relE(db, ref=3.6): return 10**((db-ref)/10)
out = {}
# ---- Section 21 ----
rates = {"C":16,"P":18,"M":17}; widths=[8192,12288,16384]
doc21 = {"C-8192":(16.384,8.5,142.4,1.00),"C-12288":(24.576,12.1,213.5,1.25),"C-16384":(32.768,15.6,284.7,1.50),
 "P-8192":(18.432,9.4,160.2,1.23),"P-12288":(27.648,13.4,240.2,1.54),"P-16384":(36.864,17.4,320.3,1.85),
 "M-8192":(17.408,9.9,169.7,1.31),"M-12288":(26.112,14.1,254.6,1.63),"M-16384":(34.816,18.4,339.4,1.94)}
docCB = {"C-8192":271.3,"C-12288":406.9,"C-16384":542.5,"P-8192":305.2,"P-12288":457.8,"P-16384":610.3,"M-8192":323.4,"M-12288":485.1,"M-16384":646.8}
rows=[]
for t in "CPM":
    for w in widths:
        vid=f"{t}-{w}"; r=rates[t]; tbs=w*r/8000; tbps=w*r/1000
        bf_db = 6.0+(0.5 if t=="M" else 0); cb_db=8.8+(0.5 if t=="M" else 0)
        eb, ec = relE(bf_db), relE(cb_db)
        pbf = 10*(tbs/2)*eb; pcb=10*(tbs/2)*ec
        ins_bf = 0.05*pbf+1.4; ins_cb=0.05*pcb+1.4
        ch = tbps*1000/200                    # 200 Gb/s lambda-channels (active)
        sh32 = math.ceil(math.ceil(ch)/32); sh224 = math.ceil(math.ceil(tbps*1000/224)/32)
        sh_tot = math.ceil(sh32*1.2) if t=="M" else sh32
        d=doc21[vid]
        rows.append(dict(id=vid,bits=w,rate=r,TBs=round(tbs,3),Tbps=round(tbps,1),relE_BF=round(eb,3),relE_CB=round(ec,3),
            laser_BF=round(pbf,1),laser_CB=round(pcb,1),instack_BF=round(ins_bf,1),instack_CB=round(ins_cb,1),
            lambda_channels=math.ceil(ch),shafts_32l_active=sh32,shafts_incl_spares=sh_tot,shafts_224G=sh224,
            doc_TBs=d[0],doc_instack=d[1],doc_laser=d[2],doc_cost=d[3],doc_laser_CB=docCB[vid],
            ok_TBs=abs(d[0]-tbs)<0.0006, ok_laser=abs(d[2]-pbf)<0.15, ok_instack=abs(d[1]-ins_bf)<0.06, ok_CB=abs(docCB[vid]-pcb)<0.6,
            vs_HBM4E=round(tbs/4.096,2)))
out["sec21"]=rows
# ---- Section 19 (after values only; 'before' depends on Section 18 layer counts) ----
s19=[("C-2000",2000,8,3.6,1.9,None),("C-2250",2250,8,4.6,2.1,None),("C-2500",2500,8,5.8,2.4,None),("C-2750",2750,8,5.8,2.5,None),("C-3000",3000,8,5.8,2.6,None),
     ("P-2000",2000,11,8.8,3.7,None),("P-2250",2250,11,8.8,4.0,None),("P-2500",2500,11,8.8,4.2,None),("P-2750",2750,11,8.8,4.5,None),("P-3000",3000,11,8.8,4.8,None),
     ("M-2000",2000,10,6.3,2.6,None),("M-2250",2250,10,6.3,2.7,None),("M-2500",2500,10,6.3,2.9,None),("M-2750",2750,10,6.3,3.0,None),("M-3000",3000,10,6.3,3.1,None)]
r19=[]
for vid,w,r,db,doc_after,_ in s19:
    tbs=w*r/8000; e=relE(db); p=10*(tbs/2)*e; after=0.05*p+1.4
    r19.append(dict(id=vid,TBs=round(tbs,3),relE=round(e,2),laser=round(p,1),instack_after=round(after,2),doc_after=doc_after,ok=abs(after-doc_after)<0.06,
                    before_if_sec19_rules=round(0.9*p+(0.5 if vid[0]=="C" else (2.5 if vid[0]=="P" else 0.9))+1.0,1)))
out["sec19"]=r19
# other checks
out["checks"]={
 "HBM4E_TBs":2048*16/8000,"anchor_W_5pJ_16Tbps_D8":5e-12*16e12/8,
 "BF_db_sum":0.2*16+0.8+2.0,"CB_db_sum":0.3*16+1.0+3.0,"CB_over_BF":relE(8.8)/relE(6.0),
 "farm8_P16384_BF":8*10*(36.864/2)*relE(6.0),"farm8_P16384_CB":8*10*(36.864/2)*relE(8.8),
 "P16384_at20G_BF":10*(40.96/2)*relE(6.0),"P16384_at20G_CB":10*(40.96/2)*relE(8.8),
 "top_light_8p8dB":10**(-0.88),"top_light_6p0dB":10**(-0.6),
 "full_duty_engine_W_P16384":5e-12*294.912e12,
 "SiN_1p5mm_loss_dB":0.15*0.157, "skew_1p5mm_SiN_ps":1.5e-3*2.0/299792458*1e12,
 "cost_M_over_C":[1.31/1.00,1.63/1.25,1.94/1.50],"cost_P_over_C":[1.23,1.54/1.25,1.85/1.5]}
json.dump(out,open("math_check.json","w"),indent=1)
for r in rows: print(r["id"],r["TBs"],r["laser_BF"],r["instack_BF"],r["laser_CB"],r["instack_CB"],r["lambda_channels"],r["shafts_32l_active"],r["shafts_incl_spares"],r["shafts_224G"],r["ok_TBs"],r["ok_laser"],r["ok_instack"],r["ok_CB"])
for r in r19: print(r)
print(json.dumps(out["checks"],indent=0))
