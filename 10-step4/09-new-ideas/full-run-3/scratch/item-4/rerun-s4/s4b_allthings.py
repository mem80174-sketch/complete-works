#!/usr/bin/env python3
"""MAX STEP 4 (, ): apply ALL of the things as knobs to (A) the prism home test, (B) P2 thermal max
(B1 chip thermal stack around the spreader; B2 PPA-2 cold-store max), (C) the pocket store-up / speed-burst concept,
and (D) every AI system and other applicable thing. Exhaustive over knob sets, worst/mid/best. Real physics (Snell, Fresnel,
Cauchy dispersion, spreading resistance, convection, latent heat). PUBLIC vs the marked. optional-engineering options coded C1..C5 only."""
import json, math, os, itertools, importlib.util
W = os.path.dirname(os.path.abspath(__file__)); os.chdir(W); CS = ["worst", "mid", "best"]
spec = importlib.util.spec_from_file_location("bw", "s4b_bwlevers.py"); bw = importlib.util.module_from_spec(spec); spec.loader.exec_module(bw)

# ---------------- A. prism home test (free ray-optics sim) ----------------
MAT = {"BK7 glass prism (PUBLIC)": (1.5046, 0.00420), "acrylic prism (PUBLIC)": (1.4800, 0.00450), "water in a clear thin-wall box (the liquid-core idea as a prism)": (1.3247, 0.00310)}
SHAPE = {"right 45-90-45 (TIR face)": (45.0, 90.0), "equilateral 60 (the triangle)": (60.0, 60.0), "the V (30 apex)": (30.0, 30.0), "the square / cube": (0.0, 90.0)}
BACK = {"air": 1.000, "water": 1.333, "oil": 1.47, "the TS-M01 paste (BN in organic matrix)": 1.48, "the TS-M02-style air-gap spacer (tape shim)": 1.000}
LIGHT = {"red pointer 650 nm (class 2)": [0.650], "green pointer 532 nm (class 2)": [0.532], "red + green pointers": [0.650, 0.532], "phone white LED + slit": [0.45, 0.55, 0.65]}
ENCL = ["none", "C1 (sealed)"]; DIST = [0.5, 1.0, 2.0]
def n_of(m, lam): A, B = MAT[m]; return A + B / lam ** 2
def fresnel_R(n1, n2, th):  # unpolarised power reflectance, incidence angle th (rad) inside n1
    s = n1 / n2 * math.sin(th)
    if s >= 1: return 1.0
    tt = math.asin(s); ci, ct = math.cos(th), math.cos(tt)
    rs = ((n1 * ci - n2 * ct) / (n1 * ci + n2 * ct)) ** 2; rp = ((n1 * ct - n2 * ci) / (n1 * ct + n2 * ci)) ** 2
    return 0.5 * (rs + rp)
def prism_eval(cs, m, sh, back, light, encl, d):
    err = {"worst": 3.0, "mid": 1.0, "best": 0.3}[cs]; amb = {"worst": 0.30, "mid": 0.12, "best": 0.05}[cs]
    if encl != "none": amb *= 0.15
    apex, face = SHAPE[sh]
    # TIR demo: beam hits the back face at 45 deg inside for the right prism (+- alignment error)
    tir = None
    if sh.startswith("right"):
        n = n_of(m, light and LIGHT[light][0]); worst_c = 0.0
        ok = True; contrasts = []
        for e in (-err, 0, err):
            th = math.radians(45 + e)
            Ra = fresnel_R(n, BACK["air"] if back != "the TS-M02-style air-gap spacer (tape shim)" else 1.0, th)
            Rm = fresnel_R(n, BACK[back], th) if back not in ("air", "the TS-M02-style air-gap spacer (tape shim)") else Ra
            contrasts.append(Ra - Rm)
        c = min(contrasts) if back not in ("air", "the TS-M02-style air-gap spacer (tape shim)") else 0.0
        tir = dict(air_reflect=round(fresnel_R(n, 1.0, math.radians(45 - err)), 3), contrast=round(c, 3), visible=c - amb > 0.2)
    # dispersion at minimum deviation: D = 2 asin(n sin(A/2)) - A
    disp = None
    if apex > 0 and len(LIGHT[light]) > 1:
        devs = []
        for lam in LIGHT[light]:
            n = n_of(m, lam); x = n * math.sin(math.radians(apex / 2))
            if x >= 1: devs = None; break
            devs.append(2 * math.asin(x) - math.radians(apex))
        if devs:
            sep_mm = (max(devs) - min(devs)) * d * 1000; blur = (1.5 + 1.0 * d) if "pointer" in light else (3.0 + 2.0 * d)
            disp = dict(sep_mm=round(sep_mm, 2), blur_mm=round(blur, 2), resolved=sep_mm > blur * (1 + amb * 3))
    cost = 0.0 if m.startswith("water") else 1.0  # 0 = free household; 1 = small purchase (needs the OK)
    score = (2.0 if tir and tir["visible"] else 0) + (2.0 if disp and disp["resolved"] else 0) + (0.5 if cost == 0 else 0) - (0.3 if back == "the TS-M01 paste (BN in organic matrix)" else 0)  # paste is messy
    return dict(m=m, sh=sh, back=back, light=light, encl=encl, d=d, tir=tir, disp=disp, cost=cost, score=round(score, 2))
def A_run:
    out = {}
    for cs in CS:
        rows = [prism_eval(cs, *k) for k in itertools.product(MAT, SHAPE, BACK, LIGHT, ENCL, DIST)]
        rows.sort(key=lambda r: (-r["score"], r["cost"], r["d"]))
        best_tir = max((r for r in rows if r["tir"]), key=lambda r: (r["tir"]["visible"], r["tir"]["contrast"], -r["cost"]))
        best_disp = max((r for r in rows if r["disp"]), key=lambda r: (r["disp"]["resolved"], r["disp"]["sep_mm"] / r["disp"]["blur_mm"], -r["cost"]))
        free_rows = [r for r in rows if r["cost"] == 0]
        out[cs] = dict(n=len(rows), best=rows[0], best_tir=best_tir, best_disp=best_disp, best_free=free_rows[0], both_in_one_setup=any(r["tir"] and r["tir"]["visible"] and r["disp"] and r["disp"]["resolved"] for r in rows))
    # physics checks
    chk = {m: dict(n_589=round(n_of(m, 0.589), 4), crit_air_deg=round(math.degrees(math.asin(1 / n_of(m, 0.589))), 2), crit_water_deg=(round(math.degrees(math.asin(1.333 / n_of(m, 0.589))), 2) if n_of(m, 0.589) > 1.333 else None)) for m in MAT}
    return dict(cases=out, physics=chk)

# ---------------- B1. P2 thermal max: full chip thermal stack ----------------
SPR = {"copper (PUBLIC)": ("copper", None), "BAs natural (PUBLIC material)": ("BAs-nat", None), "enriched c-BN (PUBLIC, small crystals)": ("cBN-iso", None), "CVD diamond (PUBLIC)": ("diamond", None), "better-boron 2500 TARGET (UNPROVEN)": ("TARGET", None)}
TIM = {"standard paste (PUBLIC)": {"worst": 4, "mid": 8, "best": 12}, "the TS-M01 aligned paste": {"worst": 5, "mid": 20, "best": 60}, "liquid metal (PUBLIC)": {"worst": 20, "mid": 40, "best": 70}, "indium foil (PUBLIC)": {"worst": 50, "mid": 80, "best": 86}}
COOL = {"forced air + fins (PUBLIC)": {"worst": 100, "mid": 150, "best": 250}, "compressed-air jets": {"worst": 300, "mid": 600, "best": 1000},
        "the facility / loop cold plate": {"worst": 8e3, "mid": 1.5e4, "best": 3e4}, "the direct holes (jet impingement)": {"worst": 1.5e4, "mid": 3e4, "best": 6e4},
        "the direct holes + aimable full-sphere nozzles": {"worst": 2e4, "mid": 4e4, "best": 8e4}, "the flash / vacuum spray (open loop, mass cost)": {"worst": 4e4, "mid": 1e5, "best": 2e5}}
ENC = {"box case": 3.0, "the egg / tight shell": 0.0}  # coolant inlet rise C
BLT = {"worst": 50e-6, "mid": 30e-6, "best": 15e-6}
def b1_eval(d, cs, spr, tim, cool, enc):
    k_t = TIM[tim][cs]; R_tim = BLT[cs] / (k_t * math.pi * d["a"] ** 2) * 0.5 + BLT[cs] / (k_t * math.pi * d["b"] ** 2)
    h = COOL[cool][cs]; A_sink = math.pi * d["b"] ** 2 * {"forced": 20, "compr": 8, "the f": 3, "the d": 2, "the h": 2}.get(cool[:5], 1.5 if "flash" in cool else 2)
    R_cool = 1 / (h * A_sink); Tc = d["Tc"] + ENC[enc]
    cid = SPR[spr][0]
    if cid == "copper": k = 400.0; Ri = 0.0
    else:
        c = next(x for x in bw_phys.CAND if x["id"] == cid); k = None; Ri = bw_phys.R_INT[cs] / (math.pi * d["a"] ** 2)
    T = 330.0
    for _ in range(60):
        kk = k if k else max(bw_phys.k_at(c, cs, min(T, 600.0)), 20.0)
        Rc = (1 - d["a"] / d["b"]) ** 1.5 / (math.sqrt(math.pi) * kk * d["a"]); R1 = d["t"] / (kk * math.pi * d["b"] ** 2)
        Tn = Tc + d["P"] * (R_tim + Rc + R1 + Ri + R_cool) + 273.15; T = 0.5 * T + 0.5 * min(Tn, 900.0)
    return round(T - 273.15, 1)
spec2 = importlib.util.spec_from_file_location("ph", "s4b_physics_check.py"); bw_phys = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(bw_phys)
def B1_run:
    out = {}
    for d in bw_phys.INV:
        out[d["inv"]] = {}
        for cs in CS:
            rows = [(s, t, c, e, b1_eval(d, cs, s, t, c, e)) for s, t, c, e in itertools.product(SPR, TIM, COOL, ENC)]
            proven = [r for r in rows if "UNPROVEN" not in r[0]]; ground = [r for r in proven if "open loop" not in r[2]]
            base = b1_eval(d, cs, "copper (PUBLIC)", "standard paste (PUBLIC)", "the facility / loop cold plate", "box case")
            bp = min(proven, key=lambda r: r[4]); bg = min(ground, key=lambda r: r[4]); bu = min(rows, key=lambda r: r[4])
            out[d["inv"]][cs] = dict(baseline_C=base, best_ground=dict(combo=bg[:4], Tj=bg[4]), best_any_proven=dict(combo=bp[:4], Tj=bp[4]), best_incl_unproven=dict(combo=bu[:4], Tj=bu[4]), combos=len(rows))
    return out

# ---------------- B2. P2 = PPA-2 Pykrete-X cold store max (alternative reading) ----------------
STORE = {"plain ice (PUBLIC)": (334, 917, 0.0), "the fibre-ice TS-M06 (5 vol% fibre)": (334 * 0.95, 930, 0.0), "the fibre-ice TS-M06 (14 vol% sawdust, pykrete)": (334 * 0.86, 980, 0.0),
         "dry ice (PUBLIC; sublimation, vented)": (571, 1560, -78.5), "cold paraffin PCM ~6 C in the TS-M05 scaffold": (230 * 0.9, 770, 6.0)}
COVER = {"none": 10.0, "PIR foam 5 cm (PUBLIC)": 0.022 / 0.05, "the TS-M07 natural-fill + aerogel 5 cm": 0.016 / 0.05, "vacuum insulation panel 2.5 cm (PUBLIC)": 0.005 / 0.025}
def B2_run:
    out = {}
    for cs in CS:
        dT = {"worst": 35, "mid": 25, "best": 15}[cs]; A = 0.6  # m2 surface of a 50 L module
        rows = []
        amb = {"worst": 35, "mid": 25, "best": 15}[cs]; bridge = {"worst": 1.0, "mid": 0.5, "best": 0.2}[cs]  # W/K thermal bridges (lid, seams)
        for (s, (L, rho, Ts)), (c, U) in itertools.product(STORE.items, COVER.items):
            m = rho * 0.05; E = m * L * 1000.0; P_leak = (U * A + bridge) * (amb - Ts)
            rows.append(dict(store=s, cover=c, kJ_per_kg=round(L, 1), kJ_per_L=round(L * rho / 1000, 1), hold_h=round(E / P_leak / 3600, 1)))
        out[cs] = dict(best_hold=max(rows, key=lambda r: r["hold_h"]), best_per_kg=max(rows, key=lambda r: r["kJ_per_kg"]), n=len(rows))
    return out

# ---------------- C. pocket store-up / speed-burst (the concept) on the optical link + store ----------------
PCM = {"paraffin pocket (PUBLIC PCM, 200 kJ/kg)": 200e3, "the TS-M05 scaffold paraffin (x0.9 latent, fast charge)": 180e3, "pocket option C2 (sealed)": 180e3}
def C_run:
    out = {}
    for cs in CS:
        # sustained mid configuration from the bandwidth study (the + public)
        lv = frozenset(bw.the + bw.PUB) - {"P4", "S3"}
        sus = bw.best_over(cs, lv)
        res = []
        for pcm, L in PCM.items:
            for m_g in (5, 10, 20, 40):
                for burst_x in (1.5, 2.0, 3.0):
                    keep = (bw.B[cs]["pcap"], bw.B[cs]["mem_cap"])
                    bw.B[cs]["pcap"] *= burst_x; bw.B[cs]["mem_cap"] *= burst_x
                    try: bur = bw.best_over(cs, lv, **bw.SMALL)
                    finally: bw.B[cs]["pcap"], bw.B[cs]["mem_cap"] = keep
                    extra_W = (burst_x - 1) * (keep[0] * 1.43 * 1.15 + keep[1])  # extra link + store power during burst
                    eff = 0.9 if "C2" in pcm else 0.75  # share of the extra heat the pocket actually absorbs
                    t_s = m_g / 1000.0 * L * eff / extra_W
                    recharge_s = t_s * (burst_x - 1) / {"worst": 0.2, "mid": 0.4, "best": 0.6}[cs]  # spare cooling share re-freezes the pocket
                    duty = t_s / (t_s + recharge_s); spare = {"worst": 0.2, "mid": 0.4, "best": 0.6}[cs]
                    avg = duty * bur["ach"] + (1 - duty) * sus["ach"] * (1 - spare)
                    res.append(dict(pocket=pcm, grams=m_g, burst_x=burst_x, burst_TBps=bur["ach"], seconds=round(t_s, 1), recharge_s=round(recharge_s, 1), duty=round(duty, 3), cycle_average_TBps=round(avg, 3)))
        best = max(res, key=lambda r: (r["burst_TBps"] > 5.6, r["seconds"] * (r["burst_TBps"] > 2.8), r["burst_TBps"]))
        out[cs] = dict(sustained_TBps=sus["ach"], best=best, beats_2p8=[r for r in res if r["burst_TBps"] > 2.8][:1], n=len(res),
                       average_note="average power cannot exceed the cooling; the average bandwidth over a full burst + recharge cycle stays at the sustained figure or below")
    return out

# ---------------- D. apply to all AI and anything applicable ----------------
def D_run(B1):
    sus = {cs: bw.best_over(cs, frozenset(bw.the + bw.PUB) - {"P4", "S3"})["ach"] for cs in CS}
    comp_head = {"worst": 1.2, "mid": 1.8, "best": 3.0}  # roofline: how far compute can follow extra bandwidth
    rows = []
    for cs in CS:
        g = min(sus[cs] / 2.8, comp_head[cs])
        rows.append(("LLM inference accelerator, memory-bound decoding (tokens/s ~ bandwidth / bytes per token, PUBLIC roofline)", cs, f"x{g:.2f} tokens/s vs HBM4-class", "the optical store + pillar light-in + public optical levers"))
    for cs, cut in zip(CS, (32.7, 52.8, 65.9)):
        rows.append(("AI GPU / training node outside-energy (earlier step-4 combine, AI16 GPU line)", cs, f"-{cut}% outside energy (model)", "the DC distribution, slow-down recovery, boost-only-when-worth-it, pendulum exchange"))
    for cs in CS:
        g = B1["GPU die"][cs]; dT = g["baseline_C"] - g["best_ground"]["Tj"]
        rows.append(("AI datacenter rack / GPU board thermal (from B1, GPU die, closed-loop picks)", cs, f"die {dT:.1f} C cooler ({g['baseline_C']} -> {g['best_ground']['Tj']} C)", "the direct holes + aimable nozzles, egg/tight enclosure; PUBLIC diamond spreader + indium TIM"))
    for cs, (g, xs) in zip(CS, ((5, 1.3), (10, 1.6), (20, 2.0))):
        t = g / 1000 * 180e3 * 0.75 / ((xs - 1) * 4.0)
        rows.append(("phone / edge AI burst (pocket store-up / speed-burst, 4 W SoC)", cs, f"{xs}x speed for ~{t:.0f} s per {g} g pocket, then recharge", "the pockets + TS-M05 scaffold"))
    for cs, a in zip(CS, (0.0, 0.05, 0.12)):
        rows.append(("robot / vehicle onboard AI (Optimus-class, Lifehaven): sustained compute in a sealed hot body", cs, f"+{a*100:.0f}% sustained compute availability (ASSUMED share, not derived)", "the cooling family, pockets, energy scheduling"))
    for cs, v in zip(CS, ("design only", "kill + dead-man + duress across all AI (designed)", "same + C3 (sealed)")):
        rows.append(("AI safety / containment (Syldrun and all the AI)", cs, v, "the kill switch, dead-man, duress codes 1/4/7, Syldrun stack"))
    for cs, v in zip(CS, ("design only (architecture)", "rooms specified: archive + library + storage as isolated I/O staging/quarantine", "same + hold/scan/organize before move")):
        rows.append(("Syldrun self-contained ARCHIVE, LIBRARY, and STORAGE ROOMS (HALSR1, )", cs, v, "dedicated rooms inside the AI's SELF-CONTAINED areas for staging/handling downloads and uploads; also the retention place for inventorship backups/saves/logs (HIPRES1). Architecture/containment, not a TB/s number."))
    for cs, v in zip(CS, ("design only (process)", "route+log every AI-generated/improved output to project; no silent auto-adopt", "same + secure provenance-stamped hand-off; integrity-checked access-controlled backups/saves/logs in the rooms")):
        rows.append(("Syldrun inventorship-preservation + secure hand-off (HIPRES1, /)", cs, v, "standing command: surface machine output to project for review and human inventive input, log what/when/source, deliver correctly and securely with the provenance+timestamp+source, retain backups in contained rooms. Process safeguard, not a TB/s number. Also relevant to ref-item-2. Nothing filed."))
    for cs, v in zip(CS, ("design only (process)", "hint-free numbered cards/options, not finished inventions; project solves/decides", "same; mirrors the sealed-suggestion/card process already used with the owner")):
        rows.append(("Syldrun cards-and-solve pattern (HCARDS1, )", cs, v, "whenever Syldrun/the contained AI would generate or improve something, present hint-free cards / numbered choices to project; selection open/shapes; inventorship stays 100% the. Tied to HIPRES1 + HALSR1. Process rule, not a TB/s number. Nothing filed."))
    for cs, v in zip(CS, ("design only (architecture)", "view-only observers; cannot be touched/tampered with; temp secure connections to contained brains in temp isolated spaces, to update them", "one or as many as needed to oversee teleports from all clean rooms; optional coverage of the already-handled bad-things path")):
        rows.append(("Syldrun view-only OBSERVERS (HOBS1, )", cs, v, "view-only observers oversee teleports (data moves) from all clean rooms and make temporary secure connections to contained AIs held in temporary isolated spaces in order to update them. Architecture/containment-process, not a TB/s number. Nothing filed."))
    for cs, v in zip(CS, ("x1.0", "x1.3", "x2")):
        rows.append(("network switches / HPC (co-packaged optics class; OVERLAP flag B4)", cs, f"{v} optical I/O per watt (ASSUMED from the bandwidth study energy ratio, not derived)", "the pillar light-in + public CPO directions"))
    for cs in CS:
        g = B1["power electronics hot spot (vehicle / Lifehaven / rocket avionics, GaN-class)"][cs]; dT = g["baseline_C"] - g["best_ground"]["Tj"]
        rows.append(("power electronics (EV / vehicle / rocket avionics), from B1", cs, f"hot spot {dT:.1f} C cooler ({g['baseline_C']} -> {g['best_ground']['Tj']} C)", "the direct holes / nozzles + PUBLIC spreaders and TIM"))
    return dict(rows=rows, sustained_TBps=sus)

def tests(A, B1, B2, C, D):
    T = []; t = lambda n, ok: T.append((n, bool(ok)))
    t("BK7 critical angle in air ~41.1 deg (Snell)", abs(A["physics"]["BK7 glass prism (PUBLIC)"]["crit_air_deg"] - 41.1) < 0.6)
    t("water prism vs water back: critical angle > 80 deg, so no TIR at 45", (A["physics"]["water in a clear thin-wall box (the liquid-core idea as a prism)"]["crit_water_deg"] or 90) > 80)
    t("worst/mid/best present (A, C)", set(A["cases"]) == set(CS) and set(C) == set(CS))
    t("best ground thermal pick never worse than baseline", all(v[c]["best_ground"]["Tj"] <= v[c]["baseline_C"] + 1e-9 for v in B1.values for c in CS))
    t("unproven target never labelled as the ground pick", all("UNPROVEN" not in v[c]["best_ground"]["combo"][0] for v in B1.values for c in CS))
    t("dry ice best per kg (latent+sensible)", "dry ice" in B2["mid"]["best_per_kg"]["store"])
    t("burst duty < 1 (no free sustained gain)", all(C[c]["best"]["duty"] < 1 for c in CS))
    t("cycle-average bandwidth not above sustained (+2% rounding)", all(C[c]["best"]["cycle_average_TBps"] <= C[c]["sustained_TBps"] * 1.02 for c in CS))
    t("D rows cover all cases", len(D["rows"]) >= 21)
    return T

if __name__ == "__main__":
    A = A_run; B1 = B1_run; B2 = B2_run; C = C_run; D = D_run(B1); T = tests(A, B1, B2, C, D)
    json.dump(dict(A=A, B1=B1, B2=B2, C=C, D=D, tests=T), open("ck/allthings_main.json", "w"), indent=1, default=str)
    print(f"tests {sum(ok for _, ok in T)}/{len(T)}"); [print("FAIL", n) for n, ok in T if not ok]
    for cs in CS:
        a = A["cases"][cs]; print("A", cs, a["best"]["m"][:10], a["best"]["sh"][:10], a["best"]["back"][:12], a["best"]["light"][:12], a["best"]["encl"], a["best"]["d"], a["best"]["score"], "both", a["both_in_one_setup"], "tir", a["best_tir"]["tir"], a["best_tir"]["m"][:8], "disp", a["best_disp"]["disp"], a["best_disp"]["m"][:8], a["best_disp"]["sh"][:10], a["best_disp"]["light"][:10])
    for inv, v in B1.items: print("B1", inv[:20], {c: (v[c]["baseline_C"], v[c]["best_ground"]["Tj"], v[c]["best_ground"]["combo"], v[c]["best_any_proven"]["Tj"], v[c]["best_incl_unproven"]["Tj"]) for c in ["mid"]})
    print("B2", {c: B2[c]["best_hold"] for c in CS})
    print("C", {c: (C[c]["sustained_TBps"], C[c]["best"]) for c in CS})
