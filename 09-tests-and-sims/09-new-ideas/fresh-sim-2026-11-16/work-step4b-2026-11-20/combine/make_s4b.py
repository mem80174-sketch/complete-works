# builds s4b_combine.py from s4_combine.py: ADD-ONS AS REAL SEARCH KNOBS ( prism/optical,  materials,  heat to power / heat as light,  coated channels,  pulsing / conduit)
s=open("s4_combine.py").read
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
rep('../PROGRESS-STEP4.txt','../PROGRESS-STEP4B.txt')
rep('g["the"]=HISD[tw];','g["the"]=(_hdo(tw) if OPTON[0] else HISD[tw]);')
ADD = r'''
# ================= STEP 4b: add-ons as search knobs =================
sys.path.insert(0,os.path.abspath(".."))
import s4_stack_opt as SO, copy
OPTON=[False]
DN="AI-stack combine flagship"; KN=SO.KN; KI={n:i for i,n in enumerate(KN)}
GROUPS={"prism":["optical_data","pulsed_data","pulsed_laser_magnet"],"mats":["radiative_control","heat_store"],"h2p":["heat_conversion","heat_driven_cooling","hydrogen_store"],
        "chan":["coated_channels","thermosiphon","conduit_fluid","pulsed_flow"],"aux":["ultrasound","ion_wind","pulsed_power","staged_levels"]}
# optical_data is carried by the MODEL (memory energy per bit) when the memory is optical; calibrate the multiplier so the rack power falls by the flow-model optical saving on a reference optical config
def _calib:
    ref=None
    for k,v in json.load(open("ck/combine_f1_r11.json"))["rows"].items:
        b=v["mid"]["best"]
        if b[0]!="HBM": ref=dict(zip(NAMES,b)); break
    mult={}
    for c in M.CASES:
        sv=SO.SV[(DN,c)]; s_opt=sv["base"]["optical_data"]
        cfg=dict(ref); tw=cfg.pop("tower"); cfg.pop("msg")
        g["the"]=HISD[tw]; P0=M.evaluate(cfg,"decode-70B-b256-8k",c)["P"]
        lo,hi=1.0,40.0
        for _ in range(40):
            md=(lo+hi)/2; om=dict(HISD[tw]["om"])
            for (t_,L_,tu,cc),val in HISD[tw]["om"].items:
                if cc==c: om[(t_,L_,tu,cc)]=(val[0]*md,)+tuple(val[1:])
            g["the"]=dict(HISD[tw],om=om); P1=M.evaluate(cfg,"decode-70B-b256-8k",c)["P"]
            if P1/P0>1-s_opt: lo=md
            else: hi=md
        mult[c]=(lo+hi)/2
    g["the"]=HIS0; return mult
OPTM=_calib
HISDO={}
def _hdo(tw):
    v=HISDO.get(tw)
    if v is None:
        om=dict(HISD[tw]["om"])
        for (t_,L_,tu,cc),val in HISD[tw]["om"].items: om[(t_,L_,tu,cc)]=(val[0]*OPTM[cc],)+tuple(val[1:])
        v=HISDO[tw]=dict(HISD[tw],om=om)
    return v
_AF={}
def addon_best(c,fz,memopt,prism):
    """best subset of the 13 non-optical add-ons (prism group members pulsed_data / pulsed_laser_magnet only when prism on); multiplier on outside energy relative to flow only. optical_data is in the model (memopt+prism)."""
    key=(c,fz,memopt,prism); v=_AF.get(key)
    if v is not None: return v
    sv=copy.deepcopy(SO.SV[(DN,c)]); sv["base"]["optical_data"]=0.0
    sh=max(0.0,1.0-fz/30.0)                                                  # colder coolant (freezer offset) leaves less temperature lift to recover
    sv["base"]["heat_conversion"]*=sh; sv["base"]["heat_driven_cooling"]*=sh
    avail=[n for n in KN if n!="optical_data" and (prism or n not in GROUPS["prism"])]
    best=(2.0,None)
    import itertools as it
    for mask in range(1<<len(avail)):
        on=[False]*len(KN)
        for j,n in enumerate(avail):
            if mask>>j&1: on[KI[n]]=True
        f=SO.factor(sv,on)
        if f<best[0]-1e-12: best=(f,[n for j,n in enumerate(avail) if mask>>j&1])
    v=_AF[key]=best; return v
_CH=[None]
'''
rep('SENV=os.environ.get("S4_SEC","on")', ADD+'SENV=os.environ.get("S4_SEC","on")')
# ev_s4 stores the optical-on variant
rep('''    r=dict(r); cfg=dict(zip(NAMES,p)); r["feat"]=cfg; r["case"]=c; return r''','''    r=dict(r); cfg=dict(zip(NAMES,p)); r["feat"]=cfg; r["case"]=c
    if cfg["mem"]!="HBM":
        OPTON[0]=True
        try: r["alt"]=_ev_inner(p,wl,c,mmax)
        finally: OPTON[0]=False
    return r''')
old=s[s.index("def _sec_vals(r,o,base):"):s.index("def obj(r,o,base):\n    if r is None: return -1.0\n    return _sec_vals")]
new='''def _sec_vals(r,o,base):
    f=r["feat"]; c=r["case"]; ps=_pscale(f); best=(-1.0,None,None,None)
    memopt=f["mem"]!="HBM"; fz=f.get("fz",0)
    for prism in ((0,1) if memopt else (0,1)):
        rx=r["alt"] if (prism and memopt and r.get("alt") is not None) else r
        if rx is None: continue
        af,sub=addon_best(c,fz,int(memopt),prism)
        for n in (S4.SECN if SENV=="on" else ["R0"]):
            a,ov=_av(ps,n,c); J=rx["J"]*a; Pw=rx["P"]*(1+ov)*af
            if o=="speed": v=J
            elif o=="energy": v=J/Pw
            else:
                rr=base["risk"]/r["risk"]
                v=(J/base["J"]*rr)**0.5 if o=="equal" else rr*1e3+J/base["J"]
            if v>best[0]: best=(v,n,(a,ov),dict(prism=prism,sub=sub,af=af,rx=rx))
    _CH[0]=best[3]
    return best[:3]
'''
s=s.replace(old,new)
rep('bv,bn,(ba,bo)=_sec_vals(rb,o,base);','bv,bn,(ba,bo)=_sec_vals(rb,o,base); _chv=_CH[0]; rb0=rb; rb=dict(_chv["rx"],P=_chv["rx"]["P"]*_chv["af"],feat=rb["feat"],case=c);')
rep('        out[c]=dict(sec=bn,','        out[c]=dict(addon_prism=_chv["prism"],addon_subset=_chv["sub"],addon_factor=_chv["af"],sec=bn,')
rep('for _ in range(10)]','for _ in range(int(os.environ.get("NRAND","10")))]')
open("s4b_combine.py","w").write(s)
print("ok")
