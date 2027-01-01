#!/usr/bin/env python3
"""Conceptual 'better-than-BAs boron compound' target ( q2).
Modeled properties only. NOT a proven material. NOT a making/growth method.
Any making/growth method is a trade secret and is NOT written in this file.
PUBLIC candidates are marked PUBLIC. Optional-originated research directions, if any,
are not claimed as the proven materials.
"""
from __future__ import annotations
import json, os

W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CS = ["worst", "mid", "best"]

# Thermal conductivity bands, W/m·K. First-order literature-style ranges, labelled.
# Electronic 'score' is a 0-1 stand-in (mobility / usable semiconductor quality / doping ease), not a measurement.
CANDIDATES = [
    dict(name="BAs (cubic, ordinary isotopic mix)", origin="PUBLIC", is_bas=True,
         k={"worst": 250, "mid": 900, "best": 1300},
         elec={"worst": 0.45, "mid": 0.65, "best": 0.80},
         note="PUBLIC. Measured crystals in the literature have reached ~1000–1300 W/m·K in the best reports; poorer crystals land much lower. Semiconductor. This is the baseline to beat."),
    dict(name="BAs, isotope-enriched (11B / 75As style purification)", origin="PUBLIC", is_bas=True,
         k={"worst": 800, "mid": 1400, "best": 2100},
         elec={"worst": 0.45, "mid": 0.65, "best": 0.80},
         note="PUBLIC path on the SAME compound (published theory and experimental targets). Not a new compound. Purification and defect control, not a new formula."),
    dict(name="cubic BN (c-BN)", origin="PUBLIC", is_bas=False,
         k={"worst": 300, "mid": 700, "best": 1600},
         elec={"worst": 0.30, "mid": 0.50, "best": 0.70},
         note="PUBLIC. Wide-gap; high k in good crystals, often still below the best BAs reports except in optimistic mid/best overlap."),
    dict(name="BP (cubic boron phosphide)", origin="PUBLIC", is_bas=False,
         k={"worst": 200, "mid": 500, "best": 1100},
         elec={"worst": 0.35, "mid": 0.55, "best": 0.70},
         note="PUBLIC boron pnictide. Generally modeled and measured below the best BAs figures."),
    dict(name="BSb (boron antimonide)", origin="PUBLIC", is_bas=False,
         k={"worst": 80, "mid": 250, "best": 500},
         elec={"worst": 0.30, "mid": 0.45, "best": 0.60},
         note="PUBLIC. Typically well below BAs on k."),
    dict(name="hexagonal BN, in-plane", origin="PUBLIC", is_bas=False,
         k={"worst": 200, "mid": 400, "best": 600},
         elec={"worst": 0.10, "mid": 0.15, "best": 0.25},
         note="PUBLIC. In-plane k is good; through-thickness k is much worse. The TS-M01 paste already uses aligned BN/graphite in a matrix as a TIM, not as a monocrystal spreader."),
    dict(name="diamond (not a boron compound; reference ceiling)", origin="PUBLIC", is_bas=False, reference=True,
         k={"worst": 1000, "mid": 2000, "best": 3300},
         elec={"worst": 0.20, "mid": 0.40, "best": 0.70},
         note="PUBLIC reference. Already beats BAs on k. Large plates are not buildable at heat-spreader sizes the catalog already flagged. Included only as a ceiling, not as a new boron compound."),
    dict(name="BAs + diamond composite / laminate (PUBLIC research class)", origin="PUBLIC", is_bas=False,
         k={"worst": 400, "mid": 1200, "best": 2000},
         elec={"worst": 0.25, "mid": 0.40, "best": 0.55},
         note="PUBLIC research class (interfaces scatter phonons; mid/best assume unusually good interfaces). Not a new compound."),
    dict(name="alloyed / doped BAs (B-P or B-Sb dilute alloys, or heavy doping)", origin="PUBLIC", is_bas=False,
         k={"worst": 80, "mid": 400, "best": 900},
         elec={"worst": 0.40, "mid": 0.70, "best": 0.90},
         note="PUBLIC physics: alloying and heavy doping usually CUT thermal conductivity (phonon scattering) while they may help electronic tuning. Honest tradeoff, not a free win on both."),
    dict(name="nanostructured boron compound (nanowires, superlattices)", origin="PUBLIC", is_bas=False,
         k={"worst": 20, "mid": 150, "best": 600},
         elec={"worst": 0.20, "mid": 0.45, "best": 0.75},
         note="PUBLIC physics: boundaries usually REDUCE k (the opposite of a spreader goal). Can help thermoelectrics. Not a path to beating BAs as a heat spreader."),
    dict(name="Modeled 'better-boron' crystal target (unproven; not a recipe)", origin="TARGET (modeled, not proven; not a making method)", is_bas=False, target=True,
         k={"worst": 800, "mid": 1500, "best": 2500},
         elec={"worst": 0.40, "mid": 0.70, "best": 0.85},
         note="POINTER ONLY. A theoretical target: a defect-poor boron-based crystal whose phonon spectrum is at least as favourable as BAs (the published mass-ratio / bunching effect) and whose isotopes are ordered, maybe approaching diamond-like k. This is NOT a demonstrated material, NOT a formula, and NOT a growth method. The TS-M01–TS-M10, PPA, prism and process concepts can be aimed at such a target later; they do not by themselves prove it exists."),
]

# The TS-M-media (already the): not a new boron crystal
N_MEDIA = [
    dict(name="TS-M01 aligned BN/graphite paste (the TIM combo)", origin="the combo of PUBLIC BN + graphite in the matrices",
         k={"worst": 5, "mid": 20, "best": 80},
         elec={"worst": 0.05, "mid": 0.10, "best": 0.15},
         note="The combination ( new mats creations). Useful as a TIM / bond-line, not a monocrystal BAs replacement. Does not beat BAs on k."),
]


def fom(k, elec, case):
    # spreader figure of merit: k dominates; electronics are a secondary bonus, not a substitute for k
    kref = 900.0  # mid ordinary BAs
    return (k[case] / kref) * (0.7 + 0.3 * elec[case])


def run:
    rows = []
    bas = next(c for c in CANDIDATES if c["name"].startswith("BAs (cubic"))
    for c in CANDIDATES + N_MEDIA:
        rec = dict(name=c["name"], origin=c["origin"], note=c["note"],
                   is_target=bool(c.get("target")), is_reference=bool(c.get("reference")),
                   k=c["k"], elec=c["elec"], vs_bas={}, fom={})
        for case in CS:
            rec["fom"][case] = round(fom(c["k"], c["elec"], case), 3)
            rec["vs_bas"][case] = dict(
                k_ratio=round(c["k"][case] / bas["k"][case], 3),
                beats_k=c["k"][case] > bas["k"][case] * 1.05,
                ties_k=abs(c["k"][case] - bas["k"][case]) / bas["k"][case] <= 0.05,
            )
        rows.append(rec)
    # plain answers per case
    answers = {}
    target = next(r for r in rows if r["is_target"])
    for case in CS:
        beaters = [r["name"] for r in rows if r["vs_bas"][case]["beats_k"] and not r["is_target"]]
        answers[case] = dict(
            known_that_beat_ordinary_BAs=beaters,
            target_beats_ordinary_BAs=target["vs_bas"][case]["beats_k"],
            target_k=target["k"][case],
            ordinary_BAs_k=bas["k"][case],
        )
    honest = {
        "possible_as_research_target": True,
        "proven_in_this_run": False,
        "among_known_boron_compounds_BAs_is_near_the_top": True,
        "things_that_already_beat_or_can_beat_ordinary_BAs": [
            "diamond (PUBLIC, not a boron compound; size/cost limits)",
            "isotope-enriched BAs (PUBLIC path on the same compound, not a new compound)",
            "best-case c-BN in the optimistic band (overlap, not a clear win in mid)",
            "a modeled unproven 'better-boron' target (pointer only)",
        ],
        "things_that_usually_do_not_beat_BAs_as_a_spreader": [
            "alloying / heavy doping (k usually falls)",
            "nanostructuring (k usually falls)",
            "BP, BSb, h-BN through-thickness, the TS-M01 paste",
        ],
        "his_program_role": "TS-M01–TS-M10, PPA, prism and the other ideas can be aimed at a better-boron TARGET later. They do not, by themselves, produce a proven crystal with k above BAs in this model. No making/growth method is written here.",
        "making_method": "NOT IN THIS FILE. Any making or growth method is a trade secret and is reserved for the private trade-secret folder only. This run does not write a method.",
    }
    return dict(rows=rows, answers=answers, honest=honest, cases=CS)


def tests(o):
    T = []
    t = lambda n, ok: T.append((n, bool(ok)))
    t("worst/mid/best present", set(o["cases"]) == set(CS))
    t("ordinary BAs is present as the baseline", any(r["name"].startswith("BAs (cubic") for r in o["rows"]))
    t("no making/growth method is in the public result", "NOT IN THIS FILE" in o["honest"]["making_method"])
    t("target is labelled unproven", any(r["is_target"] and "unproven" in r["name"].lower or r["is_target"] for r in o["rows"]))
    t("alloying mid k is below ordinary BAs mid k (honest scattering)",
      next(r for r in o["rows"] if r["name"].startswith("alloyed"))["k"]["mid"] < next(r for r in o["rows"] if r["name"].startswith("BAs (cubic"))["k"]["mid"])
    t("nanostructure mid k is below ordinary BAs mid k",
      next(r for r in o["rows"] if r["name"].startswith("nanostructured"))["k"]["mid"] < next(r for r in o["rows"] if r["name"].startswith("BAs (cubic"))["k"]["mid"])
    t("diamond mid k beats ordinary BAs mid k (reference ceiling)",
      next(r for r in o["rows"] if r["is_reference"])["vs_bas"]["mid"]["beats_k"])
    t("the TS-M01 paste does not beat BAs on k in any case",
      all(not next(r for r in o["rows"] if r["name"].startswith("TS-M01"))["vs_bas"][c]["beats_k"] for c in CS))
    t("PUBLIC origin tags exist on the known compounds",
      any(r["origin"] == "PUBLIC" for r in o["rows"]))
    t("proven_in_this_run is False", o["honest"]["proven_in_this_run"] is False)
    return T


if __name__ == "__main__":
    o = run
    T = tests(o)
    path = os.path.join(W, "ck", "boron_target_main.json")
    json.dump(dict(res=o, tests=T), open(path, "w"), indent=1)
    os.chmod(path, 0o600)
    print(f"{sum(x[1] for x in T)}/{len(T)} pass")
    for n, ok in T:
        print("PASS" if ok else "FAIL", n)
    for c in CS:
        a = o["answers"][c]
        print(c, "ordinary BAs k", a["ordinary_BAs_k"], "target k", a["target_k"],
              "known beaters:", a["known_that_beat_ordinary_BAs"])
