"""Pluggable hooks from the V2 sims into ultra_combine.py (next loop). attach2(C) AFTER vsms_plugin.attach(C):
  msg path 'DP'  = path D with a pulsed (gated) laser   (hook msg_kw_mult from PUL-1: scales the path-D power adder)
  msg path 'DHP' = path D + air-core light path + pulsed laser (DH from VSMS plus DP)
  msg path 'DP-flat' = zero-effect control (multiplier 1): must equal path D exactly
search method: phoropter(F, sp, start, pairs=True) = pairwise better/worse cycling of lens wheels (EYE-1); same call signature as eye_search.phoropter.
No other V2 sim has a combine knob (NAT, PUL-2, CHIP, EYE-2 are 'none'): they are registered in SIM-REGISTRY.md and re-run by the audit.
Estimates (A)."""
import v2sims, vsms
from eye_search_lib import phoropter
def attach2(C, with_flat=True):
    mult={c:v2sims.RES["PUL-1"]["fn"](c)["effects"]["msg_kw_mult"] for c in C.CK}
    if "DP" in C.MSG: return mult
    kw=dict(C.MSG_KW)
    for name,base,flat in [x for x in (("DP","D",False),("DP-flat","D",True),("DHP","DH" if "DH" in C.MSG else "D",False)) if with_flat or x[0]!="DP-flat"]:
        C.MSG.append(name); C.MSG_KW[name]=kw["D"]
    _a=C.amult; _ev=C.ev
    def amult3(m,c):
        if m in("DP","DP-flat"): return _a("D",c)
        if m=="DHP": return _a("DH",c) if "DH" in C.MSG else _a("D",c)
        return _a(m,c)
    C.amult=amult3
    def ev3(p,wl,c,mmax,*a,**k):
        ms=p[C.IDX["msg"]]
        if ms in("DP","DHP"):
            r=_ev(p,wl,c,mmax,*a,**k)
            if r is None: return r
            r=dict(r); r["P"]=r["P"]-C.MSG_KW[ms]*(1-mult[c]); return r       # remove the pulsed share of the adder
        return _ev(p,wl,c,mmax,*a,**k)
    C.ev=ev3
    return mult
