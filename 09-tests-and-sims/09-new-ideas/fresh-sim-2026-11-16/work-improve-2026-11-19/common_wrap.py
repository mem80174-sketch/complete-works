# COMMON side-wall options (19 Nov steering: commons allowed): ultra-thin vapor-chamber side wall (contact-limited) and Cu 25 + PGS 25 laminate. Writes ck/common_wrap.json
import sys, json
sys.path.insert(0,"/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-redo-2026-11-18")
import mlib, graphite_test as GT
G=GT.G; M=GT.M; C=GT.CASES; A=GT.A_mm2; out={}
for case,c in C.items():
    g_vc=1/(1/(A/c["Rc"])+1/40.0)             # VC sheet itself ~40 W/K along 0.66 mm path (A: k_eff ~ 5,000 W/mK x 0.3 mm x 44 mm / 0.66 mm, minus wick)
    k25,_=GT.kt(25); gs=(k25*c["kf"]*25e-6+400*25e-6)*GT.P_mm/GT.L_eff_mm; g_lam=1/(1/(A/(c["Rc"]+25/(2*400)))+1/gs)
    r={}
    for nm,g in (("vapor-chamber side wall ~300 um",g_vc),("Cu 25 + graphite 25 laminate (55 um)",g_lam)):
        r[nm]=dict(g=round(g,2),**{cl:round(M.ceiling(dict(G["cool"](cl,"square"),g_side=g)),1) for cl in ("C1","C2","C3")})
    out[case]=r; print(case,r)
json.dump(out,open("ck/common_wrap.json","w"),indent=1)
