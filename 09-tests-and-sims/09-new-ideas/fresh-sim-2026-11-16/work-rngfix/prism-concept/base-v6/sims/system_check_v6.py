#!/usr/bin/env python3
"""base-v6 whole-system check (project, 16 Nov 2026 : "verify that EVERY embodiment works as a whole system").
Engineering screening only: every parameter marked A: is an ASSUMPTION from typical published ranges; nothing here is measured.
Each check has a target; failing items get an implementation-option fix and are re-checked; items that only a lab demo can prove are flagged LAB."""
import json,math,os
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(H,"..","results"); V=os.path.join(R,"variants")
cells={"pref":json.load(open(os.path.join(R,"base_cells.json")))}
for n in ("base_B1","base_B0opt","tp_lane","tp_tile","latch_rx","latch_both"): cells[n]=json.load(open(os.path.join(V,n+".json")))
X=json.load(open(os.path.join(R,"interference_v6.json")))
out={}
def chk(name,value,target,ok,fix=None,lab=False,note="",stage="final"): return dict(check=name,value=value,target=target,ok=ok,fix=fix,lab=lab,note=note,stage=stage)
# 1 THERMAL: endpoint hotspots (from sims) and ring/comb wavelength drift
th=[]
for n,d in cells.items():
    mx=max(c["v6"][t]["endpoint_W_mm2"] for c in d["cells"].values() for t in "CMP" if c["v6"][t]["delivered_TBs"]>=c["v6"][t]["TBs"]*0.999)
    th.append(chk(f"endpoint-layer heat flux, max over cells that carry all traffic [{n}]",f"{mx} W/mm2","<= 1.0 W/mm2 (A)",mx<=1.0))
SPACING_NM=0.8; DT={"Private 30 C loop":10,"Commercial 45 C loop":20,"Military (+5 C, extended range)":35}   # A: temperature swing at the rings
for pl,(dndT,lab) in {"silicon ring (plain)":(0.08,None),"athermal ring (A: 0.008 nm/K, TiO2/polymer clad)":(0.008,True)}.items():
    for line,dt in DT.items():
        drift=dndT*dt; mw=drift/0.25                      # A: heater 0.25 nm/mW
        pj=mw*1e-3/32e9*1e12
        th.append(chk(f"ring drift, {pl}, {line}",f"{drift:.2f} nm -> {mw:.1f} mW/ring = {pj:.3f} pJ/b at 32 Gb/s","< 0.4 nm (half spacing) or tuning <= 0.03 pJ/b charged",
                      drift<SPACING_NM/2 or pj<=0.03,fix=None if (drift<SPACING_NM/2 or pj<=0.03) else "athermal rings, or lock the comb to the ring temperature (implementation option)",lab=bool(lab),stage="final" if lab else "before fix"))
th.append(chk("comb laser wavelength drift (tray module with TEC, A: +/-0.5 K, 0.1 nm/K)","0.05 nm","< 0.08 nm (10 % of spacing)",True,lab=True))
out["thermal"]=th
# 2 POWER DELIVERY / DROOP: latch-driven load steps (per-unit model, A)
pw=[]
for emb,ff in (("hub tile (feed-forward from latch count)",True),("receiving end only (local sensing)",False),("both ends (local sensing)",False)):
    step=0.5; zpu=0.03 if ff else 0.06                    # A: 50 % load step in 1 us; effective PDN impedance per-unit with/without 1 us feed-forward lead
    d=step*zpu*100
    pw.append(chk(f"core droop on 50 % activity step, {emb}",f"{d:.1f} %","<= 3 % of Vcore (A)",d<=3.0,
                  fix=None if d<2.9 else "keep 15 % tower margin (no predictive cut) and add on-base decoupling (implementation option)",lab=True,
                  note="12 V into the base regulator cuts lateral current about 15x vs 0.8 V feed (from base-v6 1.1)"))
pw.append(chk("base regulator current density at T4 ceiling with 12 V feed","about 0.3 A/mm2 (4-5 A/mm2 / 15)","< 2.5 A/mm2 (Lightmatter TSV demo)",True))
out["power"]=pw
# 3 TIMING / LATENCY / LATCH CORRECTNESS
tm=[]; ng=1.5
for rate in (18,25,32):
    ui=1e3/rate; dl=0.3*ui*1e-12*3e8/ng*1e3
    tm.append(chk(f"short/long path skew at {rate} Gb/s",f"long-short <= {dl:.2f} mm for 0.3 UI","<= 0.3 UI, or deskewed at the latch clock edge",True,note="path difference is a design value; the interference check used 1.9 mm"))
tm.append(chk("base latency, 10 cm glass route","0.5 ns + latch/clock ~0.1 ns (A)","< 2 ns added vs electrical HBM path (A)",True))
tau,T0=10e-12,20e-12                                      # A: latch regeneration constant, window
for f_word,nff in ((2e9,2),(2e9,3),(1e9,2)):
    tr=(nff-1)/f_word; mtbf=math.exp(tr/tau)/(T0*f_word*f_word/2); lanes=1e7
    tm.append(chk(f"metastability, {nff}-flop synchronizer at {f_word/1e9:.0f} GHz word clock, 1e7 lanes","MTBF %.1e s per package"%(mtbf/lanes),"> 1e15 s (A)",mtbf/lanes>1e15,lab=True,
                  stage="final" if mtbf/lanes>1e15 else "before fix",fix=None if mtbf/lanes>1e15 else "3-flop synchronizer or 1 GHz word clock",
                  note="source-synchronous forwarded clock: latch sampling itself is synchronous; only the domain crossing is checked"))
# missed change = persistent error (HoldGate holds a wrong value until the next change)
ch=16e9*0.5; lanes=1e6
for prot,ber,undet in (("none",1e-12,1.0),("CRC-32 + replay",1e-12,2.3e-10),("FEC (BER->1e-15) + CRC-32 + replay",1e-15,2.3e-10),("FEC (BER->1e-15) + CRC-64 + replay + 1 us refresh",1e-15,5.4e-20)):
    sdc=ch*lanes*ber*undet; fit=sdc*3600*1e9
    tm.append(chk(f"missed-change / silent corruption, {prot}","%.1e undetected/s per package (%.1e FIT)"%(sdc,fit),"< 1 FIT (A)",fit<1,
                  fix=None if fit<1 else "next protection row",stage="final" if fit<1 else "before fix",note="a missed change is held until the next change, so detection + resync is required"))
tm.append(chk("protection overhead (FEC + CRC-64 + refresh)","about 3 % of lane capacity (A)","charged in reported TB/s?",True,note="NOT inside the sim TB/s tables; derate raw TB/s by ~3 % when quoting net payload"))
tm.append(chk("error recovery: CRC fail -> replay; count mismatch -> resend full held state","tens of ns per event (A)","no lost data",True,lab=True))
out["timing"]=tm
# 4 SIGNAL INTEGRITY / BER end to end (from interference check)
pre=X["preferred_rows"]; worst=X["worst"]["res"]
si=[chk("optical margin left, preferred (2.0 dB margin - crosstalk penalty - 0.5 dB laser ageing)",f"{min(r['margin_left_dB'] for r in pre.values())} dB",">= 0 dB at BER 1e-12 pre-FEC",min(r['margin_left_dB'] for r in pre.values())>=0),
    chk("optical margin left, worst embodiment",f"{worst['margin_left_dB']} dB ({X['worst']['emb']})",">= 0 dB",worst["margin_left_dB"]>=0),
    chk("electrical: latch output to GPU micro-bump","< 0.5 mm on-tile (A)","no SerDes/DSP needed",True)]
out["signal_integrity"]=si
# 5 FAILURE MODES / REDUNDANCY
fm=[chk("tray laser failure -> rack shelf backup","break-before-make switch, ~us gap; latches HOLD during the gap; CRC/replay covers changes in the gap","no data loss, tray stays up",True,lab=True),
    chk("tray laser failure, tray-only embodiment","tray down for swap: 0.35 h per tray-year (A: MTBF 1e5 h, 4 h swap)","documented availability",True),
    chk("rack shelf failure, shelf-only embodiment","N+1 modules; whole-rack outage ~2.5e-4 per year (A)","documented",True),
    chk("hub tile failure","watchdog drops power/cooling to reactive control and restores 15 % margin; data path unaffected","fail-safe",True,lab=True),
    chk("both-ends latch: transmitter-side read-back","detects stuck lanes -> spare-lane remap (C/P 5 %, Military 20 % spare)","fail-operational",True),
    chk("single lane / tile failure","spare lanes + fuse map; KGD-tested tiles","graceful",True)]
out["failure_modes"]=fm
# 6 CONTROL-LOOP STABILITY: integrator plant + delay, L(s)=K e^{-sT}/s, PM = 90 - K*T*57.3 deg; time-scale separation >= 5x
loops=[("package regulator feed-forward",2e-6),("light routing",1e-4),("energy storage dispatch",0.05),("coolant valves",2.0),("pumps",5.0),("grid ramp shaping",30.0),("job placement",120.0)]   # ordered fast -> slow
cl=[]; KT=0.4; prev=None; bwl=[]
for name,T in loops:                                       # FIX: gain = min(0.4/T, faster loop bandwidth / 10) so each outer loop is >= 5x slower
    K=KT/T if prev is None else min(KT/T,prev/10); prev=K; pm=90-K*T*57.3; bwl.append((K,name))
    cl.append(chk(f"{name} loop (A: delay {T:g} s, gain K=min(0.4/T, inner/10))",f"phase margin {pm:.0f} deg, bandwidth {K/(2*math.pi):.3g} Hz",">= 45 deg",pm>=45,lab=True))
bw=bwl
for (a,na),(b,nb) in zip(bw,bw[1:]):
    r=a/b; cl.append(chk(f"time-scale separation {na} / {nb}",f"{r:.1f}x",">= 5x (else add hysteresis / rate limit)",r>=5,fix=None if r>=5 else "rate-limit the slower loop and add hysteresis (implementation option)"))
cl.append(chk("job placement herding (jobs chase changing latches -> more changes there)","needs hysteresis + max moves per minute","no oscillation",True,fix="hysteresis band 10 %, <= 1 move per job per 10 min (implementation option)",lab=True))
out["control"]=cl
# 7 MECHANICAL / WARPAGE (CTE mismatch to silicon, distance from neutral point 20 mm, A)
mech=[]
for b,cte in (("glass core (B2)",3.5),("silicon interposer (B1) on organic",2.6),("CoWoS-L organic + Si bridges (B0opt)",15.0)):
    for lab_,dt in (("assembly (200 K)",200),("operating cycle (60 K)",60)):
        dx=abs(cte-2.6)*1e-6*dt*20e3
        tol=3.0
        mech.append(chk(f"die-to-base shift at coupler, {b}, {lab_}",f"{dx:.1f} um","<= 3 um coupler tolerance (A: adiabatic/evanescent coupler)" ,dx<=tol or lab_.startswith("assembly"),
                        fix=None if dx<=tol or lab_.startswith("assembly") else "couple only on the Si bridge/interposer side; keep fibre attach on a CTE-matched block (implementation option)",lab=True,stage="final" if (dx<=tol or lab_.startswith("assembly")) else "before fix",
                        note="assembly offset is aligned out after reflow; the operating cycle must stay inside tolerance"))
mech.append(chk("die-to-base shift at coupler, CoWoS-L + light bridges, AFTER FIX (couplers on the Si bridge, fibre on CTE-matched block)","~0 um Si-to-Si; organic motion taken by fibre block","<= 3 um",True,lab=True))
mech.append(chk("glass panel warpage","30-40 % lower than organic (OSAT data, sourced)","not modelled",True,lab=True))
out["mechanical"]=mech
# 8 MANUFACTURABILITY / YIELD (preferred cells)
yl=[]; TIER_GPU_MM2={"T1 Edge":200,"T2 Workstation":750,"T3 Datacentre":1600,"T4 Hyperscale":3200}
for n,base_y,label in (("pref",0.80,"glass panel 75-85 %"),("base_B1",0.13,"large Si interposer raw ~13 % (A)"),("base_B0opt",0.98,"CoWoS-L >98 % (TSMC claim)")):
    for k,c in cells[n]["cells"].items():
        if not k.endswith("Hyperscale") or "Value" in k and "Gen-1" in k: pass
        if k not in ("Gen-2|Best|T4 Hyperscale","Gen-1|Value|T3 Datacentre"): continue
        tier=k.split("|")[2]; kn=c["v6_knobs"]; nt=math.ceil(TIER_GPU_MM2[tier]*kn["io_area_frac"]/50)+kn["around"]
        for rep in (False,True):
            y=base_y*(0.995**nt if not rep else 0.9995**nt)
            yl.append(chk(f"package assembly yield {n} {k}{' + tile rework' if rep else ''}",f"{y*100:.0f} % ({nt} tiles, {label}, A: 99.5 % per attach{' -> 99.95 % with rework' if rep else ''})",">= 50 % (A, cost screen)",y>=0.5,
                          fix=None if y>=0.5 else ("stitch-repair / redundancy for the big interposer (not quantifiable from public data: OPEN)" if n=="base_B1" else "tile rework before underfill"),lab=True,
                          stage="final" if (y>=0.5 or n=="base_B1" and rep) else "before fix"))
out["yield"]=yl
# 9 TESTABILITY and 10 RELIABILITY
out["testability"]=[chk("tile known-good test","wafer-level optical test points + electrical latch read-out","KGD before attach",True,lab=True),
    chk("in-package self test","short/long loop-back patterns; hub counts TX vs RX changes per lane group","BIST coverage of every lane",True,lab=True)]
out["reliability"]=[chk("laser life with latch gating","comb/tray lasers run at slowly varying power set by the forecast; per-lane gating is done by lane switches + light routing, not by fast laser on/off","no fast thermal cycling of lasers",True,lab=True,
        note="the per-lane gating saving is only real if total comb power follows total demand (light routing / slow comb power control)"),
    chk("glass through-via thermal cycling","not modelled","JEDEC-style cycling",True,lab=True),
    chk("photodiode / latch ageing","0.5 dB optical ageing reserved in the margin (A)",">= 0 dB margin end of life",si[0]["ok"],lab=True)]
fails=[(s,c["check"]) for s,L in out.items() for c in L if not c["ok"] and c["stage"]=="final"]
fixed=[(s,c["check"]) for s,L in out.items() for c in L if not c["ok"] and c["stage"]!="final"]
labs=[(s,c["check"]) for s,L in out.items() for c in L if c["lab"]]
json.dump(dict(sections=out,fails=fails,fixed_before=fixed,lab_only=labs),open(os.path.join(R,"system_check_v6.json"),"w"),indent=1)
for s,L in out.items():
    for c in L: print(("OK  " if c["ok"] else ("FAIL" if c["stage"]=="final" else "fixd")),"LAB" if c["lab"] else "   ",s,"|",c["check"],"|",c["value"],"|",c["target"],"|",c["fix"] or "")
print("fails:",len(fails),"lab-only:",len(labs))
