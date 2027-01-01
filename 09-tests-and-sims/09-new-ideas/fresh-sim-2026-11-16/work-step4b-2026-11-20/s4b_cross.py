#!/usr/bin/env python3
"""STEP 4b CROSS-APPLICATION (project , , , , ).
 PART 1  shape sweep: every logged shape x every part (rocket nozzle / throat / chamber / hull / frame / fins / shield ..., AI-stack parts, ALL quantum parts, BAs vessel, nuclear parts [private]) x rigid / non-rigid x curved / angled, worst / middle / best, with a weight-sensitivity check.
 PART 2  mass-trade knob for the stacked ship: keep as weight savings OR spend on payload (fuel, food, equipment) OR local reinforcement only where needed; best mix per mission.
 PART 3  all-vs-all screen: every invention, material, concept and trade secret against every application/part (both directions), cross-domain transfer, sensitivity, list of skipped pairs with reasons.
HONEST LIMITS: parts 1 and 3 are SCREENS on tabulated first-order attributes (A, public engineering rules of thumb), not physics loops; they show where a pairing is worth a bespoke sim. Full physics loops exist only where the main combine / rocket / BAs / counter / nuclear sims already hook in; no new physics loop was run for the all-vs-all pairs.
PRIVACY: results that use a trade-secret item go only to /workspace/legal/trade-secrets-private; anything on a nuclear part goes only to /workspace/legal/nuclear-private (conceptual: heat, power, cooling, materials, shapes, structure); government-flagged topics are NAMED for the lawyer and NOT modelled."""
import os, sys, json, math, random, itertools, collections
import numpy as np
W = os.path.dirname(os.path.abspath(__file__)); NUC = "/workspace/legal/nuclear-private/step4-nuclear-2026-11-20"; TSD = "/workspace/legal/trade-secrets-private"
CS = ("worst", "mid", "best")
# ======================================================================= PART 1: shapes
ATTR = ["stress", "stiff", "drag", "heat", "flow", "fatigue", "packing", "build", "light"]
# (curvature class, [stress, stiff-per-mass, supersonic drag, heat handling, flow smoothness, fatigue life, packing, ease of build]) 0..1 higher is better; light is derived
SH = {"sphere": ("curved", [.95, .85, .30, .85, .90, .90, .60, .70]), "egg (ovoid)": ("curved", [.90, .85, .45, .80, .85, .85, .70, .65]), "pinecone (spiral scales, golden angle)": ("mixed", [.75, .80, .55, .70, .60, .75, .75, .45]),
      "umbrella canopy": ("curved", [.60, .50, .20, .95, .70, .60, .90, .50]), "bullet / reverse cone": ("curved", [.80, .70, .70, .70, .80, .80, .60, .80]), "diamond / double cone (sharp)": ("angled", [.50, .70, .90, .35, .50, .50, .60, .80]),
      "snake / serpentine": ("curved", [.70, .50, .50, .60, .90, .80, .80, .60]), "tree / vein": ("curved", [.75, .65, .50, .80, .90, .85, .70, .30]), "helix": ("curved", [.80, .70, .55, .70, .85, .85, .65, .50]),
      "web / root lattice": ("mixed", [.70, .80, .50, .75, .70, .80, .70, .40]), "honeycomb (hex cells)": ("angled", [.65, .95, .50, .60, .50, .80, .90, .60]), "nautilus chambered shell": ("curved", [.85, .85, .50, .75, .70, .85, .70, .40]),
      "bamboo node tube": ("mixed", [.75, .80, .55, .70, .80, .80, .80, .70]), "cylinder": ("mixed", [.70, .60, .60, .60, .80, .70, .80, .95]), "cone 15 deg": ("angled", [.60, .60, .80, .50, .70, .60, .70, .90]), "ogive": ("curved", [.75, .65, .85, .60, .80, .70, .65, .70]),
      "wedge / flat sharp plate": ("angled", [.40, .50, .90, .20, .40, .40, .70, .90]), "truss / isogrid (triangulated)": ("angled", [.60, .98, .60, .50, .20, .60, .80, .70]), "box / cube": ("angled", [.35, .50, .30, .40, .40, .40, .95, .90]), "bell contour (parabolic)": ("curved", [.80, .60, .70, .75, .95, .80, .50, .50])}
PW = {  # weights over [stress, stiff, drag, heat, flow, fatigue, packing, build, light]
 "rocket nozzle bell": ("rocket", [.15, .10, 0, .20, .25, .10, .05, .05, .10]), "rocket nozzle skirt (extendable)": ("rocket", [.10, .10, 0, .25, 0, .10, .20, 0, .25]), "rocket throat": ("rocket", [.25, 0, 0, .35, .20, .15, 0, .05, 0]),
 "rocket combustion chamber": ("rocket", [.30, 0, 0, .25, .15, .15, 0, .05, .10]), "rocket hull (outside)": ("rocket", [.10, .20, .20, .20, 0, 0, .05, .05, .20]), "tank dome (inside)": ("rocket", [.40, 0, 0, 0, 0, .10, .10, .10, .30]),
 "interstage / joint": ("rocket", [.30, .30, 0, 0, 0, .20, 0, .10, .10]), "fins / flaps": ("rocket", [0, .20, .20, .30, 0, .10, .10, 0, .10]), "heat shield / tiles": ("rocket", [0, 0, .05, .45, 0, .10, .10, .10, .20]),
 "internal frame / bulkhead": ("rocket", [0, .40, 0, 0, 0, .10, .10, .10, .30]), "engine plumbing / piping": ("rocket", [.15, 0, 0, 0, .45, .20, .10, 0, .10]),
 "AI tower pillar": ("ai", [.20, 0, 0, .35, 0, .20, .20, 0, .05]), "AI base plate": ("ai", [0, .30, 0, .40, 0, .20, 0, .10, 0]), "AI cold-plate channels": ("ai", [0, 0, 0, .35, .40, .10, .05, .10, 0]), "AI rack frame": ("ai", [0, .40, 0, 0, 0, 0, .20, .20, .20]),
 "quantum cryostat shell": ("quantum", [.30, .20, 0, 0, 0, 0, .20, .10, .20]), "quantum cryo cooling path (thermal anchors)": ("quantum", [0, 0, 0, .30, .30, .20, .10, .10, 0]), "quantum shielding (magnetic / IR)": ("quantum", [.15, .15, 0, 0, 0, 0, .25, .20, .25]),
 "quantum couplers / waveguides": ("quantum", [.10, 0, 0, 0, .30, .20, .20, .20, 0]), "quantum control wiring (flex lines)": ("quantum", [0, 0, 0, 0, .20, .40, .30, .10, 0]), "quantum stacking / nested frame": ("quantum", [0, .30, 0, 0, 0, 0, .30, .20, .20]),
 "quantum support struts (low heat leak)": ("quantum", [.20, .30, 0, 0, 0, .20, 0, 0, .30]), "BAs growth vessel wall": ("bas", [.30, 0, 0, .25, .20, .15, 0, .10, 0]),
 "NUCLEAR heat-exchanger tube (conceptual)": ("nuclear", [.20, 0, 0, .30, .25, .20, 0, .05, 0]), "NUCLEAR shield layers (conceptual)": ("nuclear", [.20, .10, 0, 0, 0, 0, .20, .20, .30]), "NUCLEAR structure frame (conceptual)": ("nuclear", [.25, .35, 0, 0, 0, .10, 0, .10, .20]),
 "NUCLEAR radiator panel (conceptual)": ("nuclear", [0, 0, 0, .40, 0, .10, .15, .05, .30]), "NUCLEAR steam lines (conceptual)": ("nuclear", [.25, 0, 0, .10, .35, .25, 0, .05, 0]), "NUCLEAR thermal-store tank (conceptual)": ("nuclear", [.30, 0, 0, .10, 0, 0, .25, .20, .15])}
ALLOWC = {"rocket nozzle bell": ["bell contour (parabolic)", "cone 15 deg", "ogive", "bullet / reverse cone", "diamond / double cone (sharp)", "umbrella canopy", "cylinder", "wedge / flat sharp plate"],
 "rocket nozzle skirt (extendable)": ["bell contour (parabolic)", "cone 15 deg", "ogive", "umbrella canopy", "diamond / double cone (sharp)", "bullet / reverse cone", "honeycomb (hex cells)"],
 "rocket throat": ["bell contour (parabolic)", "ogive", "cylinder", "cone 15 deg", "bullet / reverse cone", "diamond / double cone (sharp)", "wedge / flat sharp plate", "nautilus chambered shell"],
 "rocket combustion chamber": ["sphere", "egg (ovoid)", "cylinder", "bullet / reverse cone", "nautilus chambered shell", "bamboo node tube", "box / cube", "cone 15 deg", "ogive", "helix", "honeycomb (hex cells)"],
 "rocket hull (outside)": ["egg (ovoid)", "bullet / reverse cone", "ogive", "cone 15 deg", "cylinder", "diamond / double cone (sharp)", "bamboo node tube", "sphere", "nautilus chambered shell", "pinecone (spiral scales, golden angle)", "box / cube"],
 "tank dome (inside)": ["sphere", "egg (ovoid)", "ogive", "cone 15 deg", "cylinder", "box / cube", "nautilus chambered shell"],
 "fins / flaps": ["wedge / flat sharp plate", "diamond / double cone (sharp)", "umbrella canopy", "cone 15 deg", "ogive", "egg (ovoid)", "honeycomb (hex cells)", "truss / isogrid (triangulated)"],
 "heat shield / tiles": ["umbrella canopy", "sphere", "cone 15 deg", "bullet / reverse cone", "egg (ovoid)", "honeycomb (hex cells)", "wedge / flat sharp plate", "pinecone (spiral scales, golden angle)", "box / cube"],
 "engine plumbing / piping": ["snake / serpentine", "helix", "tree / vein", "web / root lattice", "cylinder", "bamboo node tube", "box / cube"], "AI cold-plate channels": ["snake / serpentine", "helix", "tree / vein", "web / root lattice", "cylinder", "box / cube", "honeycomb (hex cells)"],
 "quantum cryo cooling path (thermal anchors)": ["snake / serpentine", "helix", "tree / vein", "web / root lattice", "cylinder", "box / cube", "sphere"], "quantum couplers / waveguides": ["snake / serpentine", "helix", "cylinder", "box / cube", "bell contour (parabolic)", "ogive", "cone 15 deg", "sphere"],
 "quantum control wiring (flex lines)": ["snake / serpentine", "helix", "tree / vein", "web / root lattice", "cylinder"], "NUCLEAR heat-exchanger tube (conceptual)": ["snake / serpentine", "helix", "tree / vein", "web / root lattice", "cylinder", "bamboo node tube", "box / cube", "honeycomb (hex cells)"],
 "NUCLEAR steam lines (conceptual)": ["snake / serpentine", "helix", "tree / vein", "cylinder", "bamboo node tube", "box / cube"], "NUCLEAR radiator panel (conceptual)": ["umbrella canopy", "wedge / flat sharp plate", "honeycomb (hex cells)", "tree / vein", "web / root lattice", "box / cube", "cylinder", "cone 15 deg", "pinecone (spiral scales, golden angle)"]}
def shapes_for(part): return ALLOWC.get(part, list(SH))
CASEF = {"worst": dict(build_curved=.75, nonrigid_fat=.8), "mid": dict(build_curved=.90, nonrigid_fat=1.0), "best": dict(build_curved=1.0, nonrigid_fat=1.15)}
def attrs(shape, rigid, case):
    cls, a = SH[shape]; s, st, dr, ht, fl, fa, pk, bd = a; cf = CASEF[case]
    if cls in ("curved",): bd = bd * cf["build_curved"]
    light = 0.5 * st + 0.5 * s
    if not rigid: s *= 0.80; st *= 0.45; fa = min(1.0, fa * 1.3 * cf["nonrigid_fat"]); pk = min(1.0, pk * 1.4); bd *= 0.9; ht = min(1.0, ht * 1.05); light = min(1.0, light + 0.25)
    return [s, st, dr, ht, fl, fa, pk, bd, light]
def score(part, shape, rigid, case, w=None):
    w = np.array(PW[part][1] if w is None else w); return float(np.dot(w / w.sum(), attrs(shape, rigid, case)))
def sweep(rng):
    out = {}
    for part, (dom, w) in PW.items():
        out[part] = {"domain": dom}
        for case in CS:
            rows = [(score(part, s, r, case), s, r, SH[s][0]) for s in shapes_for(part) for r in (True, False)]; rows.sort(reverse=True)
            _c = [x for x in rows if x[3] == "curved"] or rows; _a = [x for x in rows if x[3] == "angled"] or [(0.0, "none allowed", True, "angled")]
            bc = max(_c, key=lambda x: x[0]); ba = max(_a, key=lambda x: x[0]); br = max((x for x in rows if x[2]), key=lambda x: x[0]); bn = max((x for x in rows if not x[2]), key=lambda x: x[0]); allowed = len(shapes_for(part))
            wins = collections.Counter(); wr = collections.Counter()
            for _ in range(300):
                ww = np.array(w, float) * np.exp(rng.normal(0, 0.5, len(w))); ww = ww / ww.sum()
                rr = [(score(part, s, r, case, ww), SH[s][0], r) for s in shapes_for(part) for r in (True, False)]; top = max(rr); wins[top[1]] += 1; wr["rigid" if top[2] else "non-rigid"] += 1
            out[part][case] = dict(n_shapes_allowed=allowed, best=dict(score=rows[0][0], shape=rows[0][1], rigid=rows[0][2], cls=rows[0][3]), best_curved=dict(score=bc[0], shape=bc[1], rigid=bc[2]), best_angled=dict(score=ba[0], shape=ba[1], rigid=ba[2]), best_rigid=dict(score=br[0], shape=br[1]), best_nonrigid=dict(score=bn[0], shape=bn[1]),
                                   curved_beats_angled=bc[0] > ba[0], curved_margin=bc[0] - ba[0], share_curved_wins_under_weight_noise=wins["curved"] / 300, share_angled_wins=wins["angled"] / 300, share_mixed_wins=wins["mixed"] / 300, share_nonrigid_wins=wr["non-rigid"] / 300)
    return out
# ======================================================================= PART 2: mass trade
MIS = {"LEO cargo": (.35, 1.0, .5), "crewed long mission (food, safety)": (.20, .9, .9), "reusable, return-heavy": (.30, .5, 1.0), "tanker / lunar / Mars (fuel)": (.30, 1.2, .6)}    # value per unit of saved mass: as weight savings, as payload, as reinforcement
def mass_trade(saved_frac):
    res = {}
    for m, (a_s, a_p, a_r) in MIS.items():
        best = None
        for s10 in range(11):
            for p10 in range(11 - s10):
                s, p, r = s10 / 10, p10 / 10, 1 - s10 / 10 - p10 / 10
                crit = 0.15; prot = 1 - math.exp(-r * saved_frac / (crit * 0.5 * 0.12))         # reinforcement placed only on the critical 15% of structure; mass needed to double it ~ 0.5 x its mass (A)
                v = a_s * s + a_p * p + a_r * prot * 1.0
                if best is None or v > best[0]: best = (v, s, p, r, prot)
        res[m] = dict(value=best[0], keep_as_savings=best[1], spend_on_payload=best[2], spend_on_local_reinforcement=best[3], risk_protection=best[4])
    return res
# ======================================================================= PART 3: all-vs-all
E = ["hs", "hst", "ins", "cp", "pr", "mc", "st", "dc", "sh", "sc", "se", "ol", "fl", "cm", "lf", "cc"]
def e(**k): return k
# (id, name, home, kind, secret?, effects)
IT = [("I01", "prism light-bit link (no wires)", "ai", "invention", 0, e(ol=.9, cp=.3, cm=.4, sc=.3)), ("I02", "TwinPath 0/1 split paths", "ai", "invention", 0, e(ol=.4, pr=.2, cm=.2)), ("I03", "storage-at-top latch / linked latches", "ai", "invention", 0, e(lf=.4, cm=.2, sc=.3)),
 ("I04", "pulsed / change-only operation", "ai", "invention", 0, e(pr=.6, cp=.4, lf=.3, sc=.2)), ("I05", "pulsing + conduit pumps", "ai", "invention", 0, e(fl=.6, pr=.4, cp=.3)), ("I06", "copper / base heat-spread tower", "ai", "invention", 0, e(hs=.8, cp=.4)),
 ("I07", "heat store / PCM battery", "power", "invention", 0, e(hst=.9, pr=.2)), ("I08", "insulation covers (aerogel / vacuum / foil)", "power", "invention", 0, e(ins=.9, hst=.3)), ("I09", "radiator surface / film", "power", "invention", 0, e(cp=.8, mc=.2)),
 ("I10", "coated tree / vein channels", "rocket", "invention", 0, e(hs=.7, fl=.8, cp=.6)), ("I11", "helix / web channels", "rocket", "invention", 0, e(fl=.6, hs=.5, st=.3)), ("I12", "heat-to-power cycle", "power", "invention", 0, e(pr=.9, cp=.3)),
 ("I13", "heat-driven cooling (absorption)", "power", "invention", 0, e(cp=.8, pr=.3)), ("I14", "thermosiphon / gravity flow", "power", "invention", 0, e(fl=.5, cp=.4, cc=.4)), ("I15", "sound / ultrasound assist", "ai", "invention", 0, e(fl=.3, hs=.2, sc=.2)),
 ("I16", "magnets (magnetocaloric, MHD, shield)", "power", "invention", 0, e(cp=.4, fl=.4, sh=.5)), ("I17", "magnetic / superconducting shield", "quantum", "invention", 0, e(sh=.9)), ("I18", "superconductor wire", "power", "invention", 0, e(pr=.6, mc=.3, cm=.3)),
 ("I19", "AC/DC + pendulum self-run recovery", "power", "invention", 0, e(pr=.5, lf=.2, cc=.3)), ("I20", "reverse loop / slow-down recovery", "power", "invention", 0, e(pr=.5, cp=.3)), ("I21", "lock stack (keys, locks, clocks, gears)", "security", "invention", 0, e(se=.9, sc=.3)),
 ("I22", "Syldrun brains, filters, shadows, clouds", "security", "invention", 0, e(se=.9, sc=.6)), ("I23", "translator / matcher", "security", "invention", 0, e(se=.5, sc=.3, ol=.2)), ("I24", "observer learning brains", "security", "invention", 0, e(sc=.6, se=.3)),
 ("I25", "fibre sensing, report on change", "power", "invention", 0, e(sc=.8, pr=.2)), ("I26", "umbrella deployable shield / aerobrake", "rocket", "invention", 0, e(hs=.4, cm=.6, mc=.3, ins=.3)), ("I27", "bullet / reverse-cone shape", "rocket", "invention", 0, e(dc=.6, st=.4)),
 ("I28", "stacked egg / pinecone / nature shapes", "rocket", "invention", 0, e(st=.6, mc=.5, cm=.5, lf=.3)), ("I29", "curved shapes", "rocket", "invention", 0, e(st=.4, lf=.4, fl=.4)), ("I30", "angled / truss shapes", "rocket", "invention", 0, e(st=.5, mc=.4)),
 ("I31", "rigid / non-rigid (inflatable, flexible)", "rocket", "invention", 0, e(cm=.6, mc=.5, lf=.3)), ("I32", "disposable shed jacket", "rocket", "invention", 0, e(ins=.5, dc=.3, lf=.3)), ("I33", "counter-agent burst cooling", "rocket", "invention", 0, e(cp=.6, lf=.5)),
 ("I34", "extendable fins", "rocket", "invention", 0, e(cp=.4, dc=.1)), ("I35", "angled vents / film / transpiration", "rocket", "invention", 0, e(cp=.6, hs=.3, lf=.3)), ("I36", "suction / boundary-layer control", "rocket", "invention", 0, e(cp=.3, dc=.3)),
 ("I37", "ceramic base / LTCC / AlN", "ai", "invention", 0, e(ins=.3, hs=.3, st=.4, lf=.3)), ("I38", "games / mazes / puzzle pieces (lock layers)", "security", "invention", 0, e(se=.4, sc=.2)), ("I39", "quantum linked holders / secure links", "quantum", "invention", 0, e(se=.5, ol=.5, sc=.3)),
 ("I40", "cold stage / freezer tech", "quantum", "invention", 0, e(cp=.7)), ("I41", "scale down to parts / up to equipment", "ai", "invention", 0, e(cm=.5)), ("I42", "fallback variants (US / allies / world)", "ai", "invention", 0, e(lf=.3, cc=.2)),
 ("M01", "BAs as spreader material (public material)", "ai", "material", 0, e(hs=.95, cp=.4)), ("M02", "[REDACTED media B] / sodium-acetate PCM store", "power", "material", 0, e(hst=.8)), ("M03", "radiative-cooling film", "power", "material", 0, e(cp=.7)), ("M04", "Cu-diamond / diamond-like spreader", "ai", "material", 0, e(hs=.9)),
 ("M05", "aerographite / graphene aerogel", "power", "material", 0, e(ins=.7, mc=.6, hs=.3)), ("M06", "carbon-fibre composite", "rocket", "material", 0, e(st=.8, mc=.8)), ("M07", "iron-based superconductor", "power", "material", 0, e(pr=.5, mc=.3)), ("M08", "pykrete / ice composite", "power", "material", 0, e(hst=.7, ins=.4, st=.3, cc=.6)),
 ("M09", "natural / animal materials (down, fats, shell powder)", "power", "material", 0, e(ins=.6, cc=.6)), ("M10", "boron (shield material, public)", "nuclear", "material", 0, e(sh=.8)), ("M11", "superfluids / supersolids", "quantum", "material", 0, e(fl=.6, cp=.7)),
 ("S01", "BAs growth / making method", "bas", "SECRET", 1, e(cc=.5, lf=.3, hs=.4)), ("S02", "TS-M01 aligned BN / graphite pastes", "ai", "SECRET", 1, e(hs=.8)), ("S03", "TS-M02 prism-face spacer", "ai", "SECRET", 1, e(ol=.4, hs=.3)), ("S04", "TS-M03 coolant + light hollow core", "ai", "SECRET", 1, e(cp=.6, ol=.5)),
 ("S05", "TS-M04 MR-fluid flood-gate plug", "ai", "SECRET", 1, e(fl=.5, sh=.2, sc=.3)), ("S06", "TS-M06 fibre in fibre-ice / PCM", "power", "SECRET", 1, e(hst=.6, sc=.5, st=.2)), ("S07", "TS-M07 aerogel with natural-fibre covers", "power", "SECRET", 1, e(ins=.9, mc=.3)), ("S08", "TS-M08 fusible-alloy switch paste", "ai", "SECRET", 1, e(hs=.6, lf=.5)),
 ("S09", "TS-M09 / TS-M10 recipes", "ai", "SECRET", 1, e(hs=.5, ins=.4)), ("S10", "[REDACTED media A] liquid-metal paste", "ai", "SECRET", 1, e(hs=.8, fl=.3)), ("S11", "boron-seeded BAs method", "bas", "SECRET", 1, e(sh=.6, hs=.4)), ("S12", "multi-chamber + recapture + ported-mold methods", "bas", "SECRET", 1, e(cc=.4, lf=.2))]
# (id, name, domain, needs)
TG = [("T01", "rocket nozzle bell", "rocket", e(fl=.25, cp=.25, hs=.2, st=.1, lf=.1, mc=.1)), ("T02", "rocket nozzle skirt", "rocket", e(cp=.3, mc=.3, cm=.2, lf=.2)), ("T03", "rocket throat", "rocket", e(hs=.35, cp=.25, st=.15, lf=.25)), ("T04", "rocket combustion chamber", "rocket", e(hs=.3, cp=.25, st=.2, lf=.15, fl=.1)),
 ("T05", "rocket hull", "rocket", e(dc=.2, ins=.2, st=.2, mc=.3, cm=.1)), ("T06", "tank dome", "rocket", e(st=.4, mc=.4, cc=.2)), ("T07", "heat shield", "rocket", e(ins=.3, cp=.3, hs=.2, lf=.2)), ("T08", "fins / flaps", "rocket", e(cp=.3, hs=.2, dc=.2, mc=.2, lf=.1)),
 ("T09", "internal frame", "rocket", e(st=.5, mc=.4, cc=.1)), ("T10", "engine plumbing", "rocket", e(fl=.5, lf=.3, mc=.1, cc=.1)), ("T11", "turbopump", "rocket", e(pr=.3, fl=.3, mc=.2, lf=.2)),
 ("T12", "AI tower pillar", "ai", e(hs=.5, cp=.2, lf=.2, cm=.1)), ("T13", "AI base plate", "ai", e(hs=.5, st=.2, lf=.2, cc=.1)), ("T14", "AI cold plate", "ai", e(fl=.35, cp=.35, hs=.2, cc=.1)), ("T15", "HBM / optical interconnect", "ai", e(ol=.5, pr=.2, cm=.2, lf=.1)),
 ("T16", "rack power and cooling", "ai", e(pr=.3, cp=.3, hst=.2, cc=.2)), ("T17", "data-centre site", "power", e(pr=.3, cp=.3, hst=.2, ins=.1, cc=.1)), ("T18", "chip security gate", "security", e(se=.5, sc=.3, lf=.2)),
 ("T19", "quantum cryostat shell", "quantum", e(ins=.35, st=.2, mc=.2, cm=.25)), ("T20", "quantum cryo cooling path", "quantum", e(cp=.4, fl=.3, hs=.2, lf=.1)), ("T21", "quantum shielding", "quantum", e(sh=.6, mc=.2, cm=.2)), ("T22", "quantum couplers / waveguides", "quantum", e(ol=.4, sc=.2, lf=.2, cm=.2)),
 ("T23", "quantum control wiring", "quantum", e(lf=.3, cm=.3, mc=.2, sc=.2)), ("T24", "quantum stacking / nested frame", "quantum", e(cm=.4, st=.3, mc=.3)), ("T25", "quantum readout / timing", "quantum", e(sc=.5, ol=.3, se=.2)), ("T26", "quantum cold-stage supports", "quantum", e(ins=.3, st=.3, mc=.2, lf=.2)),
 ("T27", "BAs growth vessel", "bas", e(hs=.3, lf=.3, cc=.3, fl=.1)), ("T28", "BAs recapture / flow", "bas", e(fl=.4, cc=.4, lf=.2)), ("T29", "BAs seed-crystal growth", "bas", e(lf=.3, hs=.2, cc=.5)),
 ("T30", "heat-storage buffer", "power", e(hst=.5, ins=.3, pr=.2)), ("T31", "site cooling plant", "power", e(cp=.5, pr=.3, cc=.2)), ("T32", "radiator panel", "power", e(cp=.6, mc=.3, lf=.1)), ("T33", "battery / power pack", "power", e(pr=.4, hst=.3, mc=.2, cc=.1)),
 ("T34", "landing legs", "rocket", e(st=.5, mc=.3, lf=.2)), ("T35", "Syldrun gate", "security", e(se=.6, sc=.4)), ("T36", "sensors / self-diagnostics", "security", e(sc=.6, lf=.2, se=.2)),
 ("N01", "NUCLEAR site steam / absorption cooling", "nuclear", e(cp=.4, pr=.3, fl=.2, cc=.1)), ("N02", "NUCLEAR thermal store", "nuclear", e(hst=.5, ins=.3, cc=.2)), ("N03", "NUCLEAR fibre sensing", "nuclear", e(sc=.6, lf=.2, cc=.2)), ("N04", "NUCLEAR heat-to-power plant", "nuclear", e(pr=.5, hs=.2, mc=.2, cc=.1)),
 ("N05", "NUCLEAR shielding mass", "nuclear", e(sh=.6, mc=.3, cm=.1)), ("N06", "NUCLEAR wall heat flux (generic)", "nuclear", e(hs=.4, cp=.3, lf=.3)), ("N07", "NUCLEAR structure frame", "nuclear", e(st=.4, mc=.3, lf=.3)), ("N08", "NUCLEAR heat-rejection radiator", "nuclear", e(cp=.5, mc=.3, lf=.2)), ("N09", "NUCLEAR steam / coolant lines", "nuclear", e(fl=.4, lf=.3, st=.2, cc=.1))]
NIT = [("NS01", "nuclear baseload / process-heat supply (site level)", "nuclear", "nuclear-source", 0, e(pr=.8, hst=.3, cc=.5)), ("NS02", "plant waste-heat streams (low-grade heat)", "nuclear", "nuclear-source", 0, e(hst=.4, pr=.4, cp=.3)), ("NS03", "layered neutron / gamma shielding materials and stacking", "nuclear", "nuclear-source", 0, e(sh=.9, mc=.2)),
 ("NS04", "radiation-hardening practice (parts, margins, scrubbing)", "nuclear", "nuclear-source", 0, e(lf=.7, sc=.2)), ("NS05", "high-heat-flux materials and liquid-metal / heat-pipe coolants", "nuclear", "nuclear-source", 0, e(hs=.8, cp=.7, fl=.5)), ("NS06", "passive natural-circulation safety cooling", "nuclear", "nuclear-source", 0, e(fl=.6, cp=.5, lf=.4)),
 ("NS07", "compact heat-to-power conversion (Brayton / Stirling class)", "nuclear", "nuclear-source", 0, e(pr=.8, mc=.3)), ("NS08", "long-life isotope-style heat / power sources (generic)", "nuclear", "nuclear-source", 0, e(pr=.3, sc=.4, lf=.6)), ("NS09", "continuous monitoring and inspection culture", "nuclear", "nuclear-source", 0, e(sc=.7, lf=.3)), ("NS10", "molten-salt / high-temperature thermal storage", "nuclear", "nuclear-source", 0, e(hst=.9, ins=.2))]
GOV = ["reactor core design", "fuel and enrichment", "weapons effects", "weapons-relevant isotopes and materials", "reprocessing", "plant control and safety systems", "criticality and materials accounting"]      # named for the lawyer, never modelled
XF = {"worst": 0.6, "mid": 0.8, "best": 1.0}                                                       # cross-domain transfer factor: a win outside the item's home domain needs adaptation (A)
THR = 0.30
def pair_score(it, tg, case, rng=None, noise=0.0):
    ef = it[5]; nd = tg[3]; tot = sum(nd.values())
    s = sum(nd[k] / tot * ef.get(k, 0.0) * (math.exp(rng.normal(0, noise)) if noise else 1.0) for k in nd)
    return s * (1.0 if it[2] == tg[2] else XF[case])
def screen(rng, items=None):
    rows = []; skipped = collections.Counter(); skip_list = []
    for it in (items or IT):
        for tg in TG:
            soft = it[2] == "security" and tg[2] not in ("security", "ai")
            sc = {c: pair_score(it, tg, c) for c in CS}
            if max(sc.values()) < 0.05: skipped["no shared effect (score < 0.05)"] += 1; skip_list.append((it[0], tg[0], "no shared effect")); continue
            if soft and sc["mid"] < 0.15: skipped["software / security item vs physical target"] += 1; skip_list.append((it[0], tg[0], "software/security item vs physical target")); continue
            home = it[2] == tg[2]
            rob = 0.0
            if sc["mid"] >= THR:
                rob = float(np.mean([sum(tg[3][k] / sum(tg[3].values()) * it[5].get(k, 0.0) * math.exp(rng.normal(0, 0.4)) for k in tg[3]) * (1.0 if home else XF["mid"]) >= THR for _ in range(200)]))
            rows.append(dict(item=it[0], item_name=it[1], kind=it[3], secret=bool(it[4]), target=tg[0], target_name=tg[1], domain=tg[2], home=home, worst=sc["worst"], mid=sc["mid"], best=sc["best"], robust=rob, plausible=sc["mid"] >= THR and rob >= 0.7))
    return rows, skipped, skip_list
def main():
    rng = np.random.default_rng(11); sw = sweep(rng); out = {}
    st = json.load(open(W + "/ck/stacked_shapes_results.json")); sav = {}
    for c in CS:
        best = max([d for d in st[c]["stacked_best"].values() if isinstance(d, dict)], key=lambda d: d["payload_gain_pct"]); base = 0.12; sav[c] = max(0.0, base - float(best["struct_frac"])) if "struct_frac" in best else 0.0
    mt = {c: dict(saved_structure_fraction_of_entry_mass=sav[c], missions=mass_trade(sav[c])) for c in CS}
    rows, skipped, skip_list = screen(rng)
    return sw, mt, rows, skipped, skip_list
if __name__ == "__main__":
    sw, mt, rows, skipped, skip_list = main(); print(len(rows), skipped, sum(r["plausible"] for r in rows)); json.dump(dict(sweep={k: v for k, v in sw.items() if not k.startswith("NUCLEAR")}, mass_trade=mt), open(W + "/ck/cross_shapes_mass.json", "w"), indent=1, default=float)
    cross = [r for r in rows if r["plausible"] and not r["home"]]; print("cross-domain plausible", len(cross))
    for r in sorted(cross, key=lambda r: -r["mid"])[:12]: print(r["item"], r["item_name"][:34], "->", r["target"], r["target_name"][:28], round(r["worst"], 2), round(r["mid"], 2), round(r["best"], 2), r["robust"])
    cw = sum(1 for p, d in sw.items() for c in CS if d[c]["curved_beats_angled"]); tot = len(sw) * 3; print("curved beats angled", cw, "of", tot)
    for p, d in sw.items():
        for c in ("mid",): print(p[:40], d[c]["best"]["shape"][:24], d[c]["best"]["rigid"], "curved>angled", d[c]["curved_beats_angled"], round(d[c]["share_curved_wins_under_weight_noise"], 2))
    print(json.dumps({c: {m: (round(v["spend_on_payload"], 1), round(v["keep_as_savings"], 1), round(v["spend_on_local_reinforcement"], 1)) for m, v in mt[c]["missions"].items()} for c in CS}), {c: round(mt[c]["saved_structure_fraction_of_entry_mass"], 4) for c in CS})
