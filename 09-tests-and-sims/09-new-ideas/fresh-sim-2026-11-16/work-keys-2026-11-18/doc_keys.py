# -*- coding: utf-8 -*-
"""Builds KEYS-LOCKS-CLOCKS-2026-11-18.md (content + sims + checks + choices for the third pass)."""
import sys, json, subprocess, os
from pathlib import Path
WK=Path(__file__).resolve.parent; FS=WK.parent; WR=FS/"work-redo-2026-11-18"
sys.path.insert(0,str(WK)); sys.path.insert(0,str(WR))
import c_keys as K
O=json.load(open(WK/"results/keys_sim.json")); CK=json.load(open(WK/"results/checks_keys.json")); PD=json.load(open(WK/"results/pump_eta_pkg_diff.json"))
SENS={e:json.load(open(WK/f"sens_eta_{e}/results/media_stack.json"))["classes"] for e in ("0.5","0.25")}; BASE=json.load(open(WR/"results/media_stack.json"))["classes"]
TS=subprocess.run(["date","+%-I:%M %p"],capture_output=True,text=True).stdout.strip+" PT 18 Nov 2026"
def T(h,rows):
    s="| "+" | ".join(h)+" |\n|"+"|".join("---" for _ in h)+"|\n"
    for r in rows: s+="| "+" | ".join(str(x).replace("|","/") for x in r)+" |\n"
    return s+"\n"
def box(lines): return "> **Simple version**\n"+"\n".join("> "+l for l in lines)+"\n\n"
def g(x,n=3): return f"{x:.{n}g}"
W146=(" 😄💛")
CH=lambda n: " ".join(n.split)
def build:
    X1=O["X1_by_pattern"]; vb=O["X1_vs_copper_bar"]; npass=sum(c["ok"] for c in CK)
    o=f"# KEYS, LOCKS AND CLOCKS: overlapping rotating parts — {TS} — PRIVATE\n\n"
    o+=box([
     "Locks and clocks give us real tricks: stepping, aligning, a steady beat, and passing something from one turning part to the next.",
     "Rotating parts are good for slow jobs: setup, routing, pumping coolant, moving heat, and a slow reference clock.",
     "They cannot do per-bit switching or a GHz core clock. The best mechanical window is about 45 ns (about 4,500 bits at 100 Gb/s), and the event ceiling is about 1.9e8 per second.",
     f"Passing heat from overlapping rotors beats a plain copper bar only for big, slow, solid-copper pockets (best {vb['best']['gain_vs_cu_bar']:.1f}x at 0.3 m, 1 rpm). Pumps and heat wheels are the useful uses.",
     f"{npass} of {len(CK)} new checks pass. Nothing is filed, sent or paid. Every pick below is a CHOICE until you pick it."])
    o+="## 1. What you asked (, 18 Nov 2026, verbatim) and where each part went\n\n"
    o+="> "+W146+"\n\n"
    o+=T(["Your words","Done in"],[
     ["\"rerun all key and lock principles\"","Section 2 (10 lock principles)"],
     ["\"clocks like Swiss and grandfather principles\"","Section 3 (12 clock principles: Swiss lever, balance wheel, hairspring, anchor and grandfather pendulum, regulator, tourbillon and more)"],
     ["\"\"","Sections 5 to 7 (overlap geometry; heat, light, coolant and energy passing)"],
     ["\" ... or stationary\"","Section 5.2 and the triangle and spinning-carrier rows in 6.1"],
     ["\"all patterns shapes sizes etc.\"","13 patterns, 9 sizes (0.1 mm to 1 m), 6 speeds, 6 media, 2 rotor materials, lobes 1 to 24"],
     ["\"\"","Section 9 here; the redo is in `REDO-ALL-INVENTIONS-2026-11-18.md` (Pass 3 addendum) and in the final report"],
     ["\"reports and questions\"","`FULL-REPORT-FINAL-2026-11-18.pdf`, `MORNING-SUMMARY-2026-11-18.md`, `CPU-OPEN-PROBLEMS-2026-11-18.md`"]])
    o+="Basis marks: W = your words, D = your drafts, P = your pick, A = assumption or published range. Every mapping below is optional-found, so it is a CHOICE (KC1 to KC12) until you pick it. Counsel decides inventorship.\n\n"
    o+="## 2. Lock-and-key principles\n\n"
    o+=T(["ID","Lock","How it works","Idea that carries over","The parts","Role","Basis"],[[x[0],x[1],x[2],x[3],x[6],x[7],x[8]] for x in K.LOCKS])
    o+="The closest lock to your overlapping-keys idea is the **disc-detainer** (L04): rotating notched discs that must line up to open a channel.\n\n"
    o+="## 3. Clock and watch principles\n\n"
    o+=T(["ID","Clock idea","How it works","Idea that carries over","The parts","Basis"],[[x[0],x[1],x[2],x[3],x[6],x[8] if len(x)>8 else "W146"] for x in K.CLOCKS])
    o+="## 4. Mapping to your components (all CHOICES)\n\n"
    o+=T(["ID","Your component or problem","Principles","Mapping","Honest limit"],[[m[0],m[1],m[2],m[3],m[4]] for m in K.MAPS])
    o+=f"{K.QNOTE}\n\n"
    o+="**Your earlier words these tie to:** (1) 17 Nov , the eye-doctor machine that cycles lenses, strengths and openings (cycler, rotating lens wheel); (2) 17 Nov , \"\" and \"\"; (3) 17 Nov , the freed fan space; (4) 17 Nov 1:25 to , spinning parts and magnets.\n\n"
    o+="### 4.1 Existing art (so nothing here is claimed as new)\n\n"+T(["Art","Status"],[[a,b] for a,b in K.ART])
    o+="## 5. Overlap geometry\n\n"
    o+="Two rotors of radius r with centres d apart overlap in a lens: area = 2r² acos(d/2r) − (d/2)√(4r² − d²). The overlap is where a pocket of heat or coolant, or a light beam, can pass from one rotor to the next.\n\n"
    o+=T(["Pattern","Rotors","Overlap pairs","Meshes in one plane?","Longest chain (hops)","Lens share of one rotor at r = 0.6 d","at r = 0.7 d"],[[r["pattern"].replace("_"," "),r["n"],r["edges"],"yes" if r["meshable"] else "no (odd ring locks up)",r["max_hops"],r["lens_frac_r0.6"],r["lens_frac_r0.7"]] for r in O["X0_geometry"]])
    o+="### 5.1 Meshing\nSpur-gear style neighbours must turn opposite ways, so only even rings, lines and grids can mesh in one plane. Triangles, pentagons and hex-plus-centre lock up. Fix (KC1): put the rotors at different heights so they overlap in plan without touching, or use a planetary layout with a sun gear.\n\n"
    o+="### 5.2 Three rotors in a triangle, and the triangle spinning\n"
    tr=O["X0_triple"]
    o+="All three discs share one region only if r is larger than d/√3 = 0.577 d:\n\n"+T(["r / d","Triple-overlap area / d²","Exists?"],[[t["r_over_d"],t["triple_area_over_d2"],"yes" if t["exists"] else "no"] for t in tr])
    o+=f"Spinning the whole triangle (a carrier, tourbillon style, KC10) makes the three rotors orbit as well as turn. It adds a conveyor effect: heat in a pocket is carried round and set down at the other side. In the sim the spinning triangle gave the same best gain as the plain triangle ({X1['triangle_spinning_carrier']['max_gain']:.2f}x vs held still), because a triangle has only 3 pairs and one hop. The best chain was the nested 3-in-6 ({X1['nested_3_in_6']['max_gain']:.2f}x, 3 hops). Stationary triangles pass nothing by rotation.\n\n"
    o+="## 6. Sims\n\n"
    o+=f"Seeds fixed; method in `work-keys-2026-11-18/keys_sim.py`. Rows: heat chain {O['X1_n']:,}; aperture {len(O['X2_aperture'])}; pumps {len(O['X3_pump'])}.\n\n"
    o+="### 6.1 X1 Heat passing (hand-over chain, gap 10 µm, 20 K across the chain)\n"
    o+="Each setup is compared with the same geometry held still, and with a plain solid copper bar of the same cross-section and path. Rotors: copper or silicon. Media in the lens gap or pocket: water, oil, liquid metal, sodium-acetate PCM, gas, a solid copper pocket.\n\n"
    o+=T(["Pattern","Best gain vs held still","Best heat (W at 20 K)"],[[p.replace("_"," "),f"{v['max_gain']:.2f}x",f"{v['max_Q20_W']:.0f}"] for p,v in X1.items])
    bm=O["X1_by_medium"]; bb=vb["by_medium"]
    o+=T(["Medium","Best gain vs held still","Best gain vs copper bar"],[[m,f"{bm[m]['max_gain']:.2f}x",f"{bb[m]:.2f}x"] for m in bm])
    sz=O["X1_by_size"]; bs=vb["by_size"]
    o+=T(["Rotor diameter","Best gain vs held still","Best gain vs copper bar","Best heat (W at 20 K)"],[[f"{float(k)*1000:g} mm",f"{sz[k]['max_gain']:.2f}x",f"{bs[k]:.2f}x",f"{sz[k]['max_Q20_W']:.1f}"] for k in sz])
    o+=f"![k1](work-keys-2026-11-18/charts/k1_gain_vs_size.png)\n\n![k2](work-keys-2026-11-18/charts/k2_patterns.png)\n\n"
    o+=f"**Finding.** Rotation beats a plain copper bar in {vb['frac_rows_beating_cu_bar']*100:.1f}% of rows, nearly all of them solid copper pockets carried slowly at 0.03 to 0.3 m. With water, oil, gas, PCM or liquid metal in the gap the gain is 1.0 to 1.1x: the hand-over across a 10 µm gap is small next to conduction through the rotor. Against a copper bar the gain below 3 mm is under 2x. Small spinning parts do not move meaningful heat. The honest uses are fluid pumping, heat wheels, and slow conveyors at large size.\n\n"
    o+="### 6.2 X1b Heat wheel (rotary regenerator, air to air)\n"
    hw=O["X1_heat_wheel_best_each_D"]
    o+=T(["Wheel diameter","Best rpm","Model effectiveness","Heat moved at 20 K (W)","Fan power (W)","Pressure drop (Pa)"],[[f"{float(k)*1000:g} mm",v["rpm"],v["eps"],f"{v['Q_per_20K']:.2f}",f"{v['fan_W']:.3f}",v["dp_Pa"]] for k,v in hw.items])
    o+="The model gives the upper limit for a fine matrix (hydraulic diameter 0.5 mm, laminar). Real wheels reach 0.70 to 0.85 (published, A) because of leakage, carry-over and axial conduction, so multiply by about 0.85 for planning. A heat wheel needs gas on both sides, so it does not work in vacuum (Moon, orbit); there use a liquid or solid-pocket carrier. A 0.3 m wheel at 20 rpm moves about 350 W per 20 K for about 3 W of fan: this is the case for KC2 in the freed fan volume (W247). The rpm column uses the Kays-London matrix-capacity factor with fix F9 (below Cr* = 1 the factor falls linearly, A).\n\n![k6](work-keys-2026-11-18/charts/k6_heatwheel.png)\n\n"
    o+="### 6.3 X2 Aperture alignment (laser or bit gating by overlapping rotating apertures)\n"
    o+=f"Two rotors, k apertures each, turn so that apertures line up in turn. Window = time the overlap is above half. {O['X2_n_useful']} useful rows (0 < duty < 0.9).\n\n"
    bv=O["X2_by_variant"]
    o+=T(["Variant","Most windows per second","Shortest window","Highest duty"],[[v,f"{x['max_windows_per_s']:.3g}",f"{x['shortest_window_s']*1e9:.0f} ns",f"{x['max_duty']:.2f}"] for v,x in bv.items])
    o+=f"The shortest window is {O['X2_shortest_window_s']*1e9:.0f} ns, which is {O['X2_min_bit_times_per_window']:,.0f} bit times at 100 Gb/s (10 ps per bit). So an aperture stack is a burst or time-slot gate and a slow router. It cannot gate single bits. Top rate is {O['X2_max_windows_per_s']/1e6:.2f} million windows per second.\n\n![k3](work-keys-2026-11-18/charts/k3_aperture.png)\n\n"
    o+="### 6.4 X3 Gear and planetary pumps (coolant)\n"
    nd=O["X3_need_per_cavity"]
    o+=T(["Coolant","Hydraulic power needed per tower (W)","Pressure (kPa)","Flow needed (mL/s)"],[[k,v["pump_W"],v["dp_Pa"]/1e3,f"{v['Q_mL_s']:.1f}"] for k,v in nd.items])
    wr=[r for r in O["X3_pump"] if r["medium"]=="water" and r["dp"]==2e5 and r["Q_mL_s"]>=43.3 and r["eta_v"]>0.9]
    rows=[]
    for gp in (3e-6,1e-5,3e-5):
        c=sorted([r for r in wr if r["gap"]==gp],key=lambda r:(r["D"],r["rpm"]))
        if c: r=c[0]; rows.append([f"{gp*1e6:g} µm",f"{r['D']*1000:g} mm, {r['z']} teeth, {r['rpm']:.0f} rpm",f"{r['Q_mL_s']:.0f}",f"{r['eta_v']:.2f}",f"{r['P_hyd_W']:.1f}",f"{r['P_shaft_W']:.1f}",f"{r['eta_total']:.2f}"])
    o+="Smallest water gear pump that meets the 43 mL/s need at 200 kPa:\n\n"+T(["Gap","Pump","Flow (mL/s)","Volumetric eff.","Hydraulic W","Shaft W","Total eff."],rows)
    o+="A gear pump big enough for one tower's flow is about 10 to 20 mm and 10,000 to 30,000 rpm, which is well under the tip-speed limit but needs real bearings (section 6.6). Planetary or multi-rotor versions multiply flow only when the pattern can mesh: "+", ".join(f"{p['pattern'].replace('_',' ')} ×{p['flow_multiple']}" for p in O["X3_patterns"] if p["flow_multiple"])+". Odd rings give no extra pumping in one plane.\n\n"
    o+="**Pump-efficiency sensitivity (fold-in).** The earlier media model capped pump power at 10 W per tower as hydraulic power. A real gear pump is 0.5 to 0.85 efficient (this sim), and a small one can be 0.25. Rerunning the media model with the cap scaled:\n\n"
    rows=[]
    for a,b,c in zip(BASE,SENS["0.5"],SENS["0.25"]):
        if abs(a["W"]-b["W"])>1e-9 or abs(a["W"]-c["W"])>1e-9: rows.append([a["name"],f"{a['W']:.0f}",f"{b['W']:.0f}",f"{c['W']:.0f}"])
    o+=T(["Class","W per tower (cap = 10 W hydraulic)","pump eff 0.5","pump eff 0.25"],rows)
    o+="Package runs repeated at 0.25: "+"; ".join(f"{r['key']} {r['cool']} {r['shape'].replace('hollow_rect4_c20','hollow')} {r['base']:.0f}→{r['sens']:.0f} TB/s ({(r['sens']/r['base']-1)*100:.0f}%)" for r in PD)+". Nothing else moved. MA, MC and every non-water-cavity class are unchanged. The base results are kept; this is a disclosed sensitivity (the near-term water class may be 15 to 18% lower).\n\n![k7](work-keys-2026-11-18/charts/k7_pump_eta.png)\n\n"
    o+="### 6.5 X4 Energy passing, magnets and momentum\n"
    en=O["X4_energy"]
    o+=T(["Rotor diameter (mm)","rpm","Magnetic-gear torque (N·m)","Power passed (W)","Flywheel energy (J)"],[[r["D"]*1000,f"{r['rpm']:g}",f"{r['torque_Nm']:.3g}",f"{r['power_W']:.3g}",f"{r['flywheel_J']:.3g}"] for r in en if r["rpm"] in (100,1000,10000) and r["D"] in (3e-3,3e-2,1e-1,1.0)])
    o+="Magnetic-gear coupling uses 50 to 150 kN·m per m³ (published, A) with 10% of the rotor volume engaged (A). Power passes between overlapped rotors without contact. Small rotors (≤ 3 mm) pass microwatts to milliwatts. Counter-rotating pairs have zero net angular momentum; odd rings do not (KC7, useful in space and under shock).\n\n"
    o+="### 6.6 X5 Limits: speed, bearing life, drag, thermal mismatch\n"
    L=O["X5_limits"]["rpm_life_15y"]
    o+=T(["Bearing type","Continuous rpm for 15 years"],[[k,f"{v:,.1f}"] for k,v in L.items])
    o+="Tip speed limit (stress limit, safety factor 3): silicon 378 m/s, steel 207, aluminium 192, copper 96. Event rate ceiling is independent of rotor size: about 1.9e8 events per second at 1 µm features, 1.9e6 at 100 µm. Drag of a 30 mm disc at 3000 rpm in a 10 µm gap: water 1.4 W, PAO oil 30 W, gas 0.03 W. Rubbing MEMS bearings last only about 13 rpm-years; contactless or flexure supports are needed for kilo-rpm. A silicon rotor in an aluminium housing shifts the gap by 15 µm over 50 K at 30 mm, more than a 10 µm gap, so use Invar or match materials.\n\n![k4](work-keys-2026-11-18/charts/k4_bearing_life.png)\n\n![k5](work-keys-2026-11-18/charts/k5_ceiling.png)\n\n"
    o+="### 6.7 X6 Clocks\n"
    C6=O["X6_clocks"]
    o+=T(["Place","Seconds-pendulum length (m)","Period of a 0.994 m pendulum (s)"],[[p,C6["pendulum_L_for_1s_m"][p] if C6["pendulum_L_for_1s_m"][p] is not None else "none (no gravity)",C6["pendulum_period_for_0.994m_s"][p] if C6["pendulum_period_for_0.994m_s"][p] is not None else "none"] for p in C6["pendulum_L_for_1s_m"]])
    o+=T(["Balance wheel diameter","Beat (Hz)"],[[f"{b['D_m']*1000:g} mm",b["f_Hz"]] for b in C6["balance_f_vs_size"]])
    o+=f"The balance wheel does not depend on gravity, so it is the one to use on the Moon, Mars and in orbit; the grandfather pendulum fails in zero g and needs 0.16 m on the Moon. A mechanical train cannot reach GHz: ceiling {C6['gigahertz_gap']['ceiling_Hz']:.2g} Hz against a 1 GHz target (short by {C6['gigahertz_gap']['shortfall_x']:.1f}x even at 1 µm features, and wear stops it far earlier). **Core-clock problem (P4):** a mechanical or MEMS beat (Hz to MHz) can be a slow reference with electronics multiplying up; it cannot be the core beat.\n\n"
    o+="### 6.8 X7 Where it can run (18 places)\n"
    o+=T(["Place","g (m/s²)","Gap shift, Al housing (µm)","Gap shift, Invar housing (µm)","Notes"],[[p["name"][:60],p["g"],p["mismatch_Al_housing_um"],p["mismatch_invar_housing_um"],"; ".join(p["notes"]) if p["notes"] else "-"] for p in O["X7_places"]])
    o+="![k8](work-keys-2026-11-18/charts/k8_mismatch.png)\n\n"
    o+="## 7. Best setups from this pass (all CHOICES)\n\n"
    o+=T(["#","Setup","Why","Limits"],[
     ["B1","Disc-detainer aperture stack as slow burst or time-slot gate and cycler step, stepped by a detent wheel (KC4, KC6)","Windows 45 ns to ms, up to 0.8 million per second; routes laser light and sets cycles","Not per-bit; wear; alignment"],
     ["B2","Gear pump for coolant with a remontoire-style buffer; planetary version for flow multiples (KC3)","A 10 to 20 mm water gear pump meets one tower's flow at 0.6 to 0.8 efficiency","Known art; needs bearings, filtering, seals"],
     ["B3","Heat wheel in the freed fan volume (KC2)","About 350 W per 20 K at 0.3 m and 20 rpm for about 3 W of fan (model upper limit; plan with ×0.85)","Gas both sides; none in vacuum; seals; known art"],
     ["B4","Nested rotary thermal conveyor with copper pockets at 0.1 to 0.3 m","95 to 360 W per 20 K, 3.6 to 3.8x a plain copper bar","A heat pipe or loop is simpler; slow; low priority"],
     ["B5","Balance-wheel or MEMS regulator as a slow reference (KC5)","Gravity-independent; Hz to MHz; electronics multiply it","Cannot be the core clock"],
     ["B6","Counter-rotating pairs (KC7) and contactless bearings (KC9)","Zero net momentum; 1e12 to 1e13 revolutions life","Cost and complexity"]])
    o+="Not useful: per-bit gating, a mechanical core clock, micro-size rotors as heat movers (under 2x), odd rings meshed in one plane.\n\n"
    o+=f"## 8. Checks ({sum(c['ok'] for c in CK)} of {len(CK)} pass)\n\n"
    o+=T(["ID","Check","Result","Detail"],[[c["id"],c["title"],"PASS" if c["ok"] else "FAIL",c["detail"]] for c in CK])
    o+="### 8.1 Problems found and fixed during this pass\n\n"
    o+=T(["Fix","What was wrong","What changed"],[
     ["F9","Heat-wheel matrix factor 1 − 1/(9 Cr*^1.93) is only valid for Cr* ≥ 1; it gave negative effectiveness at low rpm (check K14 failed)","Below Cr* = 1 the factor falls linearly to zero (A). Results at the best rpm are unchanged (Cr* was 58 to 97)"],
     ["F10","Aperture timing used a beat that was not a whole number of turns, so window rates were wrong (up to 1.5x)","Time span is now three whole turns of the slower rotor. Added a second variant (same-sense rotation, crossing at relative speed)"],
     ["F11","Aperture summary counted rows that never closed (duty about 1) and gave a false 12-billion-bit window","Summary uses only rows with 0 < duty < 0.9"],
     ["F12","Heat chain was only compared with a held-still silicon or copper set, which flatters rotation","Added a plain copper bar baseline"],
     ["F13","Pump-efficiency sensitivity first used a water anchor that moved with the cap, which made dielectric classes look better at a lower cap","Anchor held at the base cap; reran media, rank and package stage 1"],
     ["F14","Mapping coverage: C01, C07, C11, L03 had no component","Added KM15 to KM17"]])
    o+="## 9. Fold-in\nThe results were folded into the inventions, media, places and question files. See the Pass 3 addendum in `REDO-ALL-INVENTIONS-2026-11-18.md`, the rotary and pump section appended to `HEATING-COOLING-MEDIA-2026-11-18.md`, and the final report.\n\n"
    o+="## 10. Choices (none adopted)\n\n"+T(["ID","Choice","Maps to"],[[c[0],c[1],c[2]] for c in K.CHOICES_KEYS])
    o+="## 11. Risk flags\n- Honest physics: mechanical parts are slow; no per-bit switching; no core clock.\n- Wear and bearing life (13 to 127 rpm-years for rubbing parts); vacuum needs dry film or contactless bearings; dust jams 10 µm gaps; thermal mismatch can exceed the gap.\n- Existing art is wide (gear pumps, heat wheels, rotary joints, MEMS motors, escapements, magnetic gears); nothing here is claimed as new. Counsel decides what is claimable.\n- Hazard fluids (ammonia, propane) from the media pass still need review.\n- Values marked A are assumptions or published ranges.\n- Military use stays generic and held for counsel; trade secrets stay under NDA; nuclear stays separate; no claims touched; nothing filed, sent or paid.\n"
    return o
if __name__=="__main__":
    open(FS/"KEYS-LOCKS-CLOCKS-2026-11-18.md","w").write(build); print("ok",(FS/"KEYS-LOCKS-CLOCKS-2026-11-18.md").stat.st_size)
