"""Pluggable hooks from the VSMS first-pass sims into ultra_combine.py (next loop). NOT run in a loop yet.
attach(C): C = the imported ultra_combine module (argv set by the caller). Adds, to the combine's option lists, WITHOUT touching any file:
  tower variant  'S1 acoustic assist (ultrasonic) + the parts'  (hook tower_gain_frac from SND-1: scaled from the W1-C tower variant, whose tower gain is +7/+12/+16%)
  message path   'DH' = path D plus air-core (hollow-core) light path (hook msg_prop_saving from VAC-2)
  tower variant  'S1-flat' = zero-gain copy (neutral control: must equal the saved tower exactly)
Not wired (no hook in the combine model; numbers in ck/vsms_results.json): chiller_cop_mult (SND-2, MAG-1: both below 1, so they would only ever lose against the 0.55-of-Carnot chiller), insul_k (VAC-1: used through ck/vsms_items.json in the group-2 items).
Items-level plug: vsms_items.py injects pseudo-materials vip_w / vip_m / vip_b into models2.MAT at run time (flagship / group-2 side).
Everything created here is an estimate (A)."""
import json
import vsms
S1="S1 acoustic assist (ultrasonic) + the parts"; S1F="S1-flat (zero-gain control)"; REF="W1-C 50 um + the parts"; WGAIN={"worst":0.07,"mid":0.12,"best":0.16}
def attach(C, with_flat=True):
    g1={c:vsms.RES["SND-1"]["fn"](c)["effects"]["tower_gain_frac"] for c in C.CK}
    sv={c:vsms.RES["VAC-2"]["fn"](c)["effects"]["msg_prop_saving"] for c in C.CK}
    for var,scale in [(S1,lambda c:g1[c]/WGAIN[c])]+([(S1F,lambda c:0.0)] if with_flat else []):
        if var in C.TOW: continue
        for t in ("Gen-1|today","Gen-1|near","Gen-1|ceiling","Gen-2|near","Gen-2|ceiling"):
            for c in C.CK:
                for L in "CMP":
                    r=C.RAT[(REF,t,L,c)]; s=scale(c)
                    C.RAT[(var,t,L,c)]=tuple(1+(x-1)*s if x>0 else 0.0 for x in r)
        om=dict(C.HIS0["om"])
        for (t,L,tune,c),val in C.HIS0["om"].items: r=C.RAT[(var,t,L,c)]; om[(t,L,tune,c)]=(val[0]*r[1],val[1]*r[0],val[2])
        C.HISD[var]=dict(C.HIS0,om=om); C.TOW.append(var)
    if "DH" not in C.MSG:
        C.MSG.append("DH"); C.MSG_KW["DH"]=C.MSG_KW["D"]
        _a=C.amult
        def amult2(m,c): return _a("D",c)*(1-sv[c]) if m=="DH" else _a(m,c)
        C.amult=amult2
    return dict(tower_gain=g1,msg_saving=sv)
