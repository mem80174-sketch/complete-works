"""Short time-stepped circuit simulation checking the analytic sizing."""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hybrid import *
H = os.path.dirname(os.path.abspath(__file__))

def sim_active(bk, fk, d, m):
    b, f = BATT[bk], FAST[fk]; eta = P["conv_eta"]
    T, avg = stats(d)
    nc = m["nc"]; C = f["C"]*nc; Rc = f["R"]/nc
    v = f["Vmax"]; vmin_seen = v; loss = 0.0
    dt = T/4000
    nper = 3
    for k in range(nper):
        loss = 0.0; vmin_seen = v
        for t, pw in d["seg"]:
            n = max(1, int(round(t/dt))); h = t/n
            for _ in range(n):
                x = pw-m["Pb"]
                Pf = x/eta if x > 0 else x*eta
                # solve Pf = (v - I Rc) I
                disc = v*v-4*Rc*Pf
                I = (v-math.sqrt(disc))/(2*Rc)
                vt = v-I*Rc
                vmin_seen = min(vmin_seen, vt)
                loss += I*I*Rc*h
                v -= I*h/C
    return dict(v_end=v, v_min=vmin_seen, v_limit=f["Vmin"], cap_loss_sim=loss/T, cap_loss_analytic=m["cap_loss"])

def sim_passive(bk, fk, d, m):
    b, f = BATT[bk], FAST[fk]
    k = b["V"]/(f["Vmax"]*0.95)
    Rb = b["R"]/m["nb"]; Rc = f["R"]*k*k/m["nc"]; C = f["C"]*m["nc"]/(k*k)
    T, avg = stats(d); tau = (Rb+Rc)*C
    v = 0.0; dt = min(T/2000, tau/20)
    nper = int(min(300, 8*tau/T+3))
    for p in range(nper):
        lb = 0.0; pk = 0.0
        for t, pw in d["seg"]:
            n = max(1, int(t/dt)); h = t/n; I = pw/b["V"]
            for _ in range(n):
                Ic = (v+I*Rb)/(Rb+Rc); Ib = I-Ic
                lb += Ib*Ib*Rb*h; pk = max(pk, abs(Ib)*b["V"]); v -= Ic*h/C
    return dict(batt_loss_sim=lb/T, batt_loss_analytic=m["batt_loss"], peak_cut_sim=1-pk/max(abs(p) for _, p in d["seg"]), peak_cut_analytic=m["peak_cut"])

out = {}
for r, tp in ((3, 1.0), (10, 1.0), (10, 0.1), (5, 10.0)):
    d = pulse_duty("chk", 1000, r, tp)
    m = active("LFP_E", "SC3000", d)
    out[f"active r{r} t{tp}"] = sim_active("LFP_E", "SC3000", d, m)
    mp = passive("NMC_E", "SC3000", d, ratio=0.2)
    out[f"passive r{r} t{tp}"] = sim_passive("NMC_E", "SC3000", d, mp)
# known case: 3000 F cell stored energy
out["known_BCAP3000_Wh"] = 0.5*3000*2.7**2/3600
json.dump(out, open(os.path.join(H, "circuit_check.json"), "w"), indent=1)
for k, v in out.items(): print(k, v)
