#!/usr/bin/env python3
"""Step-4b physics check (, , ).
Task 1: feasibility screen of better-than-BAs boron candidates (PUBLIC literature values, cited ranges).
Task 2: 'assume the better boron' pass -- ASSUMES AN UNPROVEN MATERIAL (size of the prize only).
Task 3: broad 'what else can be better' + testability with the stuff ().
No making/growth method appears in this file. Nuclear is not modeled here (pointer to nuclear-private only).
"""
from __future__ import annotations
import json, math, os
W = os.path.dirname(os.path.abspath(__file__))
CS = ["worst", "mid", "best"]

# ---------------- TASK 1: candidates (room-temperature k, W/m-K) -----------------
# src tags are PUBLIC literature (see md report reference list R1..R10).
CAND = [
 dict(id="BAs-nat", name="BAs, natural boron (baseline)", k_meas="1000-1320 (best crystals); poor crystals 200-500", k_theory_4ph="1260-1400", k_theory_3ph_only="2200-2330",
      band={"worst": 250, "mid": 900, "best": 1320}, n_T={"worst": 2.0, "mid": 1.6, "best": 1.4},
      stable="yes (decomposes to B12As2 above ~900-1000 C; arsenic toxicity)", make="known lab route (PUBLIC: chemical vapour transport, mm-scale crystals); the method is private",
      verdict="baseline", src="R1,R2,R3,R4"),
 dict(id="BAs-iso", name="BAs, isotope-enriched (10B or 11B)", k_meas="1420 (10B), 1500 (11B) measured 2025", k_theory_4ph="~1450-1600 (+12-16% vs natural)", k_theory_3ph_only="~3000 (old, overestimate)",
      band={"worst": 1300, "mid": 1450, "best": 1550}, n_T={"worst": 2.0, "mid": 1.8, "best": 1.6},
      stable="same as BAs", make="known (PUBLIC: same lab route with enriched boron feedstock)",
      verdict="a", src="R4,R5,R6",
      honest="The often-quoted '>2000' was a 3-phonon-only prediction. Four-phonon physics caps it near ~1500; that is now measured. Gain over best natural BAs is only ~8-13%."),
 dict(id="cBN-nat", name="cubic BN, natural boron", k_meas="850-880", k_theory_4ph="~850-900", k_theory_3ph_only="~900+",
      band={"worst": 300, "mid": 800, "best": 880}, n_T={"worst": 1.6, "mid": 1.4, "best": 1.3},
      stable="yes, very stable (oxidation-resistant to ~1200 C); metastable vs h-BN at ambient but kinetically locked", make="known (PUBLIC: high-pressure high-temperature growth; sub-mm to mm crystals)",
      verdict="c", src="R6"),
 dict(id="cBN-iso", name="cubic BN, isotope-enriched (~99% 10B or 11B)", k_meas="1600-1660 measured (Science 2020)", k_theory_4ph="~1700-2000 for ideal crystal", k_theory_3ph_only=">2000",
      band={"worst": 1200, "mid": 1600, "best": 1900}, n_T={"worst": 1.6, "mid": 1.4, "best": 1.3},
      stable="yes (best high-temperature stability of the boron set)", make="known but facility-only (PUBLIC: HPHT growth with enriched boron; crystals ~0.2 mm faces, not wafers)",
      verdict="a", src="R6,R7",
      honest="This is the real-world best boron compound today: it already sits at the mid target (~1500). Not new, not the. Size/cost (HPHT, small crystals) is the barrier, not physics."),
 dict(id="BP", name="boron phosphide (natural / enriched)", k_meas="460-490 natural; 540-600 enriched", k_theory_4ph="~500-600", k_theory_3ph_only="~600",
      band={"worst": 300, "mid": 500, "best": 600}, n_T={"worst": 1.6, "mid": 1.4, "best": 1.3},
      stable="yes (refractory, ~3000 C melt)", make="known (PUBLIC: flux growth)", verdict="c", src="R8,R9"),
 dict(id="BSb", name="boron antimonide", k_meas="none reliable", k_theory_4ph="well below BAs (heavier Sb, weaker bonds)", k_theory_3ph_only="below BAs",
      band={"worst": 50, "mid": 200, "best": 450}, n_T={"worst": 1.6, "mid": 1.4, "best": 1.3},
      stable="marginal / hard to form", make="not established", verdict="c", src="R3 (trend)"),
 dict(id="hBN", name="hexagonal BN (bulk, in-plane; enriched)", k_meas="~400-585 in-plane; ~5-30 through-plane", k_theory_4ph="in-plane ~550-600 enriched", k_theory_3ph_only="",
      band={"worst": 200, "mid": 400, "best": 585}, n_T={"worst": 1.4, "mid": 1.2, "best": 1.0},
      stable="yes", make="known, commodity powder/sheets", verdict="c", src="R10",
      honest="Good in-plane, poor through-plane; useful as a filler (the TS-M01), not as an isotropic spreader that beats BAs."),
 dict(id="B4C", name="boron carbide / B12-icosahedral boron (B4C, B6O, B12As2)", k_meas="~30-90", k_theory_4ph="low (complex cells, many optical branches)", k_theory_3ph_only="",
      band={"worst": 20, "mid": 40, "best": 90}, n_T={"worst": 1.0, "mid": 0.8, "best": 0.6},
      stable="yes", make="known, commodity", verdict="c", src="general phonon physics"),
 dict(id="alloy", name="alloyed / heavily doped BAs (B-P, B-Sb, dopants)", k_meas="drops with alloying", k_theory_4ph="drops (mass + strain disorder scatters phonons)", k_theory_3ph_only="",
      band={"worst": 80, "mid": 400, "best": 900}, n_T={"worst": 1.2, "mid": 1.0, "best": 1.0},
      stable="yes", make="known class", verdict="c", src="R5 (isotope/defect trend)", honest="Disorder always lowers lattice k; never a route to beat pure BAs on heat."),
 dict(id="nano", name="nanostructured boron compounds (wires, superlattices, nanograins)", k_meas="lower than bulk", k_theory_4ph="lower than bulk (BAs mean free paths ~0.5-2 um are cut)", k_theory_3ph_only="",
      band={"worst": 20, "mid": 150, "best": 600}, n_T={"worst": 0.8, "mid": 0.6, "best": 0.6},
      stable="yes", make="known class", verdict="c", src="R11", honest="Boundaries cut the long-path phonons that carry BAs's heat. Good for thermoelectrics, bad for spreaders."),
 dict(id="BAs-dia", name="BAs + diamond composite / laminate", k_meas="not demonstrated as a bulk spreader", k_theory_4ph="bounded between components; interfaces cut it", k_theory_3ph_only="",
      band={"worst": 500, "mid": 1100, "best": 1700}, n_T={"worst": 1.6, "mid": 1.4, "best": 1.3},
      stable="yes (below ~900 C)", make="diamond composites known (PUBLIC: diamond-Cu, diamond-Al, CVD diamond); BAs-diamond bonding not established", verdict="b", src="effective-medium bound; R12",
      honest="Can only beat BAs if diamond is a large fraction, so diamond does the work. Interface resistance per BAs/diamond boundary eats the gain in thin parts."),
 dict(id="BCN", name="theoretical ordered B-C-N / B-C-X ternaries (BC2N-type)", k_meas="none (ordered high-k form not made; disordered/nanocrystalline BC2N is low-k)", k_theory_4ph="up to ~2100 predicted (PRB 103, L041203, 2021)", k_theory_3ph_only="",
      band={"worst": 100, "mid": 900, "best": 2100}, n_T={"worst": 1.6, "mid": 1.4, "best": 1.3},
      stable="metastable; needs HPHT; ordering not achieved", make="none known for the ordered high-k phase", verdict="b", src="R13",
      honest="The only boron-containing structures predicted (with 4-phonon) above enriched c-BN. The heat is carried by C-C bonds, i.e. it is diamond-like, and nobody has made the ordered crystal."),
 dict(id="diamond", name="diamond (reference; NOT boron)", k_meas="~2000-2200 natural single crystal; ~3300 12C-enriched; CVD poly 1000-2000", k_theory_4ph="~2200-3300", k_theory_3ph_only="",
      band={"worst": 1000, "mid": 1800, "best": 2200}, n_T={"worst": 1.4, "mid": 1.3, "best": 1.2},
      stable="yes (oxidises in air above ~600-700 C)", make="known, commercial CVD wafers/plates", verdict="reference", src="R12"),
 dict(id="TARGET", name="modeled 'better-boron' target (prior run)", k_meas="none", k_theory_4ph="see verdict", k_theory_3ph_only="",
      band={"worst": 800, "mid": 1500, "best": 2500}, n_T={"worst": 1.8, "mid": 1.5, "best": 1.3},
      stable="unknown", make="none", verdict="split", src="model"),
]

def k_at(c, case, T):  # temperature-derated k (lattice k ~ T^-n above ~300 K)
    return c["band"][case] * (300.0 / T) ** c["n_T"][case]

def task1:
    bas = next(c for c in CAND if c["id"] == "BAs-nat")
    rows = []
    for c in CAND:
        r = dict(id=c["id"], name=c["name"], verdict=c["verdict"], k_meas=c["k_meas"], k_theory_4ph=c["k_theory_4ph"],
                 stable=c["stable"], make=c["make"], src=c["src"], honest=c.get("honest", ""), band=c["band"], vs_bas={}, k_85C={})
        for cs in CS:
            r["vs_bas"][cs] = round(c["band"][cs] / bas["band"][cs], 2)
            r["k_85C"][cs] = round(k_at(c, cs, 358.0))
        rows.append(r)
    target_verdict = {
        "mid_1500_reachable": True,
        "mid_1500_by": "already reached by PUBLIC isotope-enriched c-BN (1600-1660 measured) and essentially by enriched 11BAs (~1500 measured). Not a new material and not the.",
        "best_2500_reachable_by_boron_compound": False,
        "best_2500_why": "No boron compound has been measured or credibly predicted (with 4-phonon scattering) at 2500 W/m-K at room temperature. Highest boron-containing prediction is ~2100 for an ordered B-C-N crystal that has never been made, and its heat is carried by carbon-carbon bonds. Physics ceiling for 3D bulk crystals is diamond (~2200 natural, ~3300 isotope-pure). Beating diamond needs lighter atoms and stiffer bonds than C-C; B-N, B-P, B-As bonds are all weaker.",
        "best_2500_by_anything": "only isotope-enriched diamond (not boron), or diamond-dominated composites",
        "at_chip_temperature": "all of these lose 20-35% of k between 25 C and 85 C (lattice k falls as T^-1.3 to T^-2); BAs falls the fastest (measured ~T^-1.4 to T^-2).",
        "physics_vs_making": "Passing a physics check means the crystal can conduct that well IF it is made near-perfect. It does not mean any given method makes it. Defects, grain boundaries, impurities and size usually drop real k far below the ideal.",
    }
    return dict(rows=rows, target=target_verdict)

# ---------------- TASK 2: assume-better-boron upside ------------------------------
# Spreader model (PUBLIC textbook): T_j = T_cool + P*(R_fixed + R_1D + R_constriction)
# R_constriction ~ (1 - a/b)^1.5 / (sqrt(pi)*k*a) ; R_1D = t/(k*pi*b^2). Interfaces of a new crystal added as R_int.
INV = [
 dict(inv="HBM / prism optical-memory stack (TwinPath, HoldGate) hot spot", P=15, a=1.5e-3, b=6e-3, t=0.5e-3, Rf=0.9, Tc=40),
 dict(inv="CPU / core die", P=250, a=8e-3, b=20e-3, t=1.0e-3, Rf=0.09, Tc=35),
 dict(inv="GPU die", P=700, a=14e-3, b=30e-3, t=1.5e-3, Rf=0.04, Tc=35),
 dict(inv="base / package board tray", P=1000, a=25e-3, b=60e-3, t=2.0e-3, Rf=0.03, Tc=35),
 dict(inv="power electronics hot spot (vehicle / Lifehaven / rocket avionics, GaN-class)", P=10, a=0.75e-3, b=5e-3, t=0.3e-3, Rf=1.5, Tc=45),
]
R_INT = {"worst": 2e-6, "mid": 1e-6, "best": 2e-7}  # m^2K/W extra bond (die-attach + boundary) for a bonded crystal vs a standard copper lid; PUBLIC-typical range

def tj(d, k, case, crystal):
    a, b, t = d["a"], d["b"], d["t"]
    Rc = (1 - a / b) ** 1.5 / (math.sqrt(math.pi) * k * a)
    R1 = t / (k * math.pi * b * b)
    Ri = (R_INT[case] / (math.pi * a * a)) if crystal else 0.0  # across the die-side contact
    return d["Tc"] + d["P"] * (d["Rf"] + Rc + R1 + Ri)

def solve(d, cid, case):
    if cid == "copper":
        return tj(d, 400.0, case, False)
    c = next(x for x in CAND if x["id"] == cid)
    T = 330.0
    for _ in range(60):
        Tn = tj(d, max(k_at(c, case, min(T, 600.0)), 20.0), case, True) + 273.15
        T = 0.5 * T + 0.5 * min(Tn, 900.0)
    return T - 273.15

def task2:
    out = []
    for d in INV:
        r = dict(inv=d["inv"], cases={})
        for cs in CS:
            cu, bas, tgt, cbn, dia = (solve(d, x, cs) for x in ["copper", "BAs-nat", "TARGET", "cBN-iso", "diamond"])
            r["cases"][cs] = dict(Tj_copper=round(cu, 1), Tj_BAs=round(bas, 1), Tj_TARGET=round(tgt, 1), Tj_enriched_cBN_real=round(cbn, 1), Tj_diamond=round(dia, 1),
                                  upside_TARGET_vs_BAs_C=round(bas - tgt, 1), upside_TARGET_vs_copper_C=round(cu - tgt, 1), upside_real_cBN_vs_BAs_C=round(bas - cbn, 1))
        out.append(r)
    qual = [
     dict(inv="racks (40 kW)", note="air/liquid loop limited; spreader k is a few % of the rack thermal budget. Upside worst/mid/best ~0 / ~1 / ~3 C at the board, ~0 at the rack inlet/outlet."),
     dict(inv="qubits / quantum parts (cryogenic)", note="at 4 K and below, heat flow is limited by boundaries and Kapitza resistance, not by room-temperature k. Upside worst/mid/best ~0 / ~0 / small. A better room-temperature k does not transfer to millikelvin."),
     dict(inv="rocket / vehicle / heat shield", note="above ~900-1000 C BAs decomposes and the target is unknown; c-BN survives longer. Lateral hot-spot smoothing scales as 1/(k*t), but radiation/ablation dominate the shield. Upside worst/mid/best ~0 / small (hot-spot smoothing only below ~800 C) / moderate for avionics boxes (see power-electronics row)."),
     dict(inv="cooling family (pockets, direct holes, aimable nozzles, compressed air, vacuum/flash)", note="these move heat out of the case; a better spreader only evens the hot spot they aim at. Upside is the same as the die rows above, not additive to the nozzle gains."),
     dict(inv="Syldrun (software)", note="no material lever; n/a."),
     dict(inv="nuclear (private)", note="conceptual pointer only, kept in nuclear-private; not modeled here."),
    ]
    return dict(rows=out, qualitative=qual, label="ASSUMES AN UNPROVEN MATERIAL: size of the prize IF it is ever real, not proof.")

# ---------------- TASK 3: what else can be better + testability () -----------
# test classes: T0 free software sim on the box; T1 home / household-scale; T2 free-or-cheap shared access (library/makerspace/community college);
#               T3 facility needed (university or paid lab) -> paper-only for the owner now; T4 hazardous/regulated -> never at home, paper-only
T3ROWS = [
 dict(item="TS-M01 aligned BN/graphite paste (the TIM)", now="best commercial pastes ~8-17; liquid metal 20-80; indium foil ~86 W/m-K (PUBLIC)", target={"worst": 5, "mid": 20, "best": 60}, status="modeled", make="yes (mixing + alignment; recipe private)", test="T1/T2", how="comparative two-block steady-state test (heater, two metal blocks, thermometers) vs a store paste; alignment check under a phone microscope", owner="the combo (public parts)"),
 dict(item="TS-M08 fusible-alloy switch paste", now="low-melt alloy TIMs exist (PUBLIC)", target={"worst": 3, "mid": 6, "best": 9.3}, status="modeled (x hot/cold switching ratio)", make="yes (recipe private)", test="T1", how="hot-plate cycle with a kitchen thermometer: cold vs hot heat flow ratio; check for leaking/shorting after 50 cycles", owner="the", safety="use only lead-free, cadmium-free bismuth-tin alloys; never gallium alloys on aluminium"),
 dict(item="TS-M06 fibre-reinforced ice / PCM (pykrete principle)", now="pykrete and graphite-PCM composites published", target={"worst": 5, "mid": 20, "best": 57}, status="modeled (x along-fibre conduction)", make="yes", test="T1", how="home freezer: plain ice vs fibre-ice bars, melt time and crack test; sodium-acetate hand-warmer PCM with fibres", owner="the combo"),
 dict(item="TS-M05 PCM in scaffolds", now="copper/graphite-foam PCM published", target={"worst": 2, "mid": 4, "best": 8}, status="modeled (x charge-rate)", make="yes", test="T1", how="wax in steel wool / copper mesh vs plain wax, melt-time race on a warm plate", owner="trade-secret recipes (public class)"),
 dict(item="TS-M04 magnet-closed flood-gate plug (MR / ferro fluid)", now="MR/ferrofluid valves published", target={"worst": 500, "mid": 2000, "best": 3000}, status="modeled (kPa held)", make="yes", test="T1/T2", how="oil + fine iron powder, small magnets, a 1 mm slot in a printed part, water-column or syringe pressure test", owner="the combo"),
 dict(item="TS-M02 TIR-safe spacer behind a prism face", now="low-index coatings known optics", target={"worst": 0, "mid": 1, "best": 1}, status="physics finding (pass/fail)", make="spacer coating needs a coater (T3); TIR break test is T1", test="T1 (demo) / T3 (coating)", how="cheap glass prism + low-power laser pointer: show paste/liquid on the back face kills the bounce, air keeps it", owner="the use", safety="Class 2 (<1 mW) pointer only, never at eyes"),
 dict(item="TS-M03 liquid-core coolant + light guide (hollow core)", now="liquid-core waveguides known (Teflon AF)", target={"worst": 1.0, "mid": 0.56, "best": 0.3}, status="modeled (dB/mm loss)", make="yes (PUBLIC tubing)", test="T1 qualitative / T3 quantitative", how="water in clear FEP/PTFE tube + laser pointer shows guiding; loss numbers need an optical power meter", owner="the combo"),
 dict(item="TS-M07 natural-fill + aerogel covers", now="aerogel blankets k ~0.015 (PUBLIC)", target={"worst": 0.03, "mid": 0.02, "best": 0.015}, status="modeled", make="yes", test="T1 (natural fills) / T2 (aerogel sample)", how="two ice cubes or warm water jars, wrapped vs unwrapped, time to melt/cool", owner="trade-secret recipes"),
 dict(item="TS-M09 gas mixes for gaps / sealed cases", now="He/Ar fills known", target={"worst": 1.0, "mid": 1.5, "best": 3}, status="modeled (x gap conductance)", make="needs gas cylinders", test="T3", how="paper-only for now", owner="trade-secret"),
 dict(item="TS-M10 powder / gel damping mounts", now="damping gels known", target={"worst": 1.2, "mid": 2, "best": 4}, status="modeled (x damping)", make="yes", test="T1", how="phone accelerometer app on a mount filled vs empty, tap test", owner="trade-secret"),
 dict(item="direct holes, aimable 360+ nozzles, compressed air, lighter carrier substances", now="jet impingement / spray cooling PUBLIC", target={"worst": 1.2, "mid": 1.8, "best": 3}, status="modeled (x local h vs vents)", make="yes (printed nozzles)", test="T1/T2", how="library/makerspace 3D-printed nozzle set, hair-dryer-heated metal plate, canned air or small fan, kitchen/IR thermometer; holes vs vents race", owner="the"),
 dict(item="enclosure shapes (egg/ovoid, tight shell)", now="box cases", target={"worst": 1.05, "mid": 1.3, "best": 1.6}, status="modeled (x vs box)", make="yes", test="T1/T2", how="printed or cardboard shells of equal volume around a warm bulb/resistor, thermometer at the same point", owner="the use of public shapes"),
 dict(item="heat spreader (BAs -> enriched c-BN / enriched BAs)", now="diamond CVD 1000-2000; BAs 1000-1320; enriched c-BN 1600-1660 (PUBLIC)", target={"worst": 1300, "mid": 1500, "best": 1660}, status="PROVEN in labs (public), not the", make="facility-only (HPHT / sealed-tube growth)", test="T3/T4", how="paper-only; arsenic chemistry is never a home test", owner="PUBLIC", safety="arsenic is toxic; BAs growth is lab-only"),
 dict(item="prism / TwinPath split-path optics", now="beam splitters, photonic switches PUBLIC", target={"worst": 1, "mid": 1, "best": 1}, status="demo pass/fail", make="demo yes; integrated photonic version no", test="T1 (tabletop demo) / T3 (chip)", how="glass prism or beam splitter + laser pointer: show one beam into a 0 path and a 1 path; the on-chip version needs a photonics foundry", owner="the"),
 dict(item="HoldGate optical latch / memory timing", now="HBM4 >2.8 TB/s per stack; UCIe <2 ns", target={"worst": 4, "mid": 3, "best": 1.5}, status="modeled (ns latch)", make="no (needs photonics fab)", test="T0 (logic/timing sim) / T3 (silicon)", how="free software timing simulation on the box (no upload anywhere)", owner="the"),
 dict(item="chip-to-chip interconnect (TwinPath links vs UCIe/HBM4)", now="UCIe, HBM4 published", target={"worst": 0.9, "mid": 1.0, "best": 1.3}, status="modeled (x vs public)", make="no", test="T0 / T3", how="free link-budget and queue sims on the box; measured numbers need a board", owner="the"),
 dict(item="CPU/GPU/rack architecture", now="published GPUs/CPUs", target={"worst": 0.95, "mid": 1.05, "best": 1.3}, status="modeled", make="no", test="T0", how="free open-source architecture simulators run privately on the box", owner="the"),
 dict(item="qubits / quantum parts", now="published devices", target={"worst": 1, "mid": 1, "best": 1}, status="paper", make="no", test="T3", how="paper-only; public cloud quantum computers would expose the idea, so not without the OK", owner="the"),
 dict(item="rocket heat-shield coupons", now="PICA, C-C, tiles (PUBLIC)", target={"worst": 1.0, "mid": 1.1, "best": 1.3}, status="modeled", make="coupons yes", test="T2 crude / T3 real", how="crude torch-on-coupon back-face temperature screen only with adult fire safety; real validation is arc-jet (facility)", owner="the use", safety="outdoor, fire extinguisher, no sealed containers"),
 dict(item="Syldrun owner kill switch + test/confirm mode", now="public techniques", target={"worst": 1, "mid": 1, "best": 1}, status="software", make="yes", test="T0", how="throwaway copy on the box reports 'kill fired' instead of wiping", owner="the direction"),
 dict(item="better-boron target 2500", now="none", target={"worst": 0, "mid": 0, "best": 0}, status="physics says unlikely for any boron compound", make="none", test="T3/T4", how="paper-only", owner="pointer"),
 dict(item="nuclear items", now="-", target={"worst": 0, "mid": 0, "best": 0}, status="conceptual only", make="-", test="T4", how="never tested; private folder only", owner="private"),
]

def task3:
    return dict(rows=T3ROWS)

def tests(o):
    T = []; t = lambda n, ok: T.append((n, bool(ok)))
    rows = {r["id"]: r for r in o["t1"]["rows"]}
    t("enriched c-BN mid beats natural BAs mid (public measured)", rows["cBN-iso"]["band"]["mid"] > rows["BAs-nat"]["band"]["mid"])
    t("enriched BAs best is ~1500, not >2000", rows["BAs-iso"]["band"]["best"] < 1700)
    t("no boron candidate band reaches 2500", all(r["band"]["best"] < 2500 for i, r in rows.items if i not in ("TARGET",)))
    t("alloy and nano mid below BAs mid", rows["alloy"]["band"]["mid"] < rows["BAs-nat"]["band"]["mid"] and rows["nano"]["band"]["mid"] < rows["BAs-nat"]["band"]["mid"])
    t("k at 85 C below k at 25 C for all", all(r["k_85C"][c] <= r["band"][c] for r in rows.values for c in CS))
    t("target best 2500 judged not reachable by boron", o["t1"]["target"]["best_2500_reachable_by_boron_compound"] is False)
    t("worst/mid/best present in every task-2 row", all(set(r["cases"]) == set(CS) for r in o["t2"]["rows"]))
    t("task-2 upside nonnegative vs BAs in mid/best", all(r["cases"][c]["upside_TARGET_vs_BAs_C"] >= -0.05 for r in o["t2"]["rows"] for c in ("mid", "best")))
    t("task-2 labelled unproven", "UNPROVEN" in o["t2"]["label"])
    t("every task-3 row has a test class", all(r.get("test") for r in o["t3"]["rows"]))
    t("no recipe words in public output", not any(w in json.dumps(o).lower for w in ["ampoule temperature", "ratio of", "wt% ", "growth temperature"]))
    return T

if __name__ == "__main__":
    o = dict(t1=task1, t2=task2, t3=task3)
    T = tests(o)
    json.dump(dict(res=o, tests=T), open(os.path.join(W, "ck", "physics_check_main.json"), "w"), indent=1)
    print(f"tests {sum(ok for _, ok in T)}/{len(T)}")
    for n, ok in T:
        if not ok: print("FAIL", n)
    for r in o["t2"]["rows"]:
        print(r["inv"][:40], {c: (r["cases"][c]["Tj_copper"], r["cases"][c]["Tj_BAs"], r["cases"][c]["Tj_TARGET"], r["cases"][c]["Tj_enriched_cBN_real"], r["cases"][c]["Tj_diamond"]) for c in CS})
