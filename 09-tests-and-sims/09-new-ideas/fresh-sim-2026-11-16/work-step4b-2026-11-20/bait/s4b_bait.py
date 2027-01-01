#!/usr/bin/env python3
"""BAIT / demo design knob (, , , , ). A Syldrun (and/or AI) sample released as bait to draw interested parties to the owner.
Knobs: demo tier (D0 public challenge, D1 public-methods sample, D2 hosted black box, D3 NDA screening), scope (Syldrun only / Syldrun + other AI),
content source (public-only / includes the), filing state (none / on record). HARD GATE (design rule): nothing released before a filing is on record, and a PUBLIC
tier may contain only free public things. Stand-in scores, worst / mid / best: lure value (interest drawn), exposure of unfiled or filed-but-unpublished detail, and
claim risk. Not legal advice; whether publishing affects a filing is for counsel."""
import json, os, itertools
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); CS = ["worst", "mid", "best"]
TIER = {"D0": dict(lure=0.35, expo_pub=0.00, expo_his=0.60, public=True), "D1": dict(lure=0.50, expo_pub=0.02, expo_his=0.70, public=True),
        "D2": dict(lure=0.70, expo_pub=0.05, expo_his=0.45, public=True), "D3": dict(lure=0.85, expo_pub=0.00, expo_his=0.15, public=False)}
CASE = {"worst": dict(lure_f=0.6, leak_f=1.5, drift=0.15), "mid": dict(lure_f=1.0, leak_f=1.0, drift=0.07), "best": dict(lure_f=1.3, leak_f=0.6, drift=0.02)}
def evaluate(c, tier, scope, source, filed, cleanroom):
    t, k = TIER[tier], CASE[c]
    if tier in ("D2", "D3") and source == "public-only": return dict(allowed=False, lure=0.0, exposure=0.0, claim_risk=0.0, good=0.0, why="n/a: D2 / D3 run the real stack, so they cannot be public-only")
    gate = filed and (source == "public-only" or not t["public"])          # design rule
    if not gate: return dict(allowed=False, lure=0.0, exposure=0.0, claim_risk=0.0, good=0.0, why="blocked: " + ("no filing on record" if not filed else "public tier may use only free public things"))
    lure = min(1, t["lure"] * k["lure_f"] * (1.15 if scope == "syldrun+ai" else 1.0))
    drift = k["drift"] * (0.3 if cleanroom else 1.0) * (1.6 if scope == "syldrun+ai" else 1.0)   # chance the material slips into a 'public-only' build
    expo = min(1, (t["expo_pub"] if source == "public-only" else t["expo_his"]) * k["leak_f"] + (drift * 0.5 if t["public"] and source == "public-only" else 0))
    risk = expo * (0.4 if filed else 1.0)                     # filed reduces (does not remove) the harm of exposure; unpublished filings still need care
    return dict(allowed=True, lure=lure, exposure=expo, claim_risk=risk, good=lure - 2.0 * risk - (0.03 if cleanroom else 0), why="allowed")
def run:
    out = {}
    for c in CS:
        rows = {}
        for tier, scope, source, filed, cr in itertools.product(TIER, ("syldrun", "syldrun+ai"), ("public-only", "includes-the"), (False, True), (False, True)):
            rows[f"{tier}|{scope}|{source}|{'filed' if filed else 'unfiled'}|{'cleanroom' if cr else 'no-review'}"] = evaluate(c, tier, scope, source, filed, cr)
        ok = {k: v for k, v in rows.items if v["allowed"]}; best = max(ok, key=lambda k: ok[k]["good"])
        pub = {k: v for k, v in ok.items if k.split("|")[0] in ("D0", "D1")}; bestpub = max(pub, key=lambda k: pub[k]["good"])
        out[c] = dict(rows=rows, best_allowed=best, best_public=bestpub, n_blocked=sum(not v["allowed"] for v in rows.values), n=len(rows))
    return out
def tests(o):
    T = []; t = lambda n, ok: T.append((n, bool(ok)))
    t("nothing is allowed without a filing on record", all(not v["allowed"] for c in CS for k, v in o[c]["rows"].items if "|unfiled|" in k))
    t("public tiers that include the material are always blocked", all(not v["allowed"] for c in CS for k, v in o[c]["rows"].items if k.split("|")[0] in ("D0", "D1", "D2") and "includes-the" in k))
    t("D3 (NDA) needs a filing too", all(not v["allowed"] for c in CS for k, v in o[c]["rows"].items if k.startswith("D3") and "unfiled" in k))
    t("clean-room review never raises exposure", all(o[c]["rows"][k.replace("no-review", "cleanroom")]["exposure"] <= v["exposure"] + 1e-12 for c in CS for k, v in o[c]["rows"].items if "no-review" in k and v["allowed"]))
    t("worst / mid / best present", set(o) == set(CS))
    t("best public bait uses public-only material, after filing", all("public-only" in o[c]["best_public"] and "|filed|" in o[c]["best_public"] for c in CS))
    return T
if __name__ == "__main__":
    o = run; T = tests(o); json.dump(dict(res=o, tests=T), open(W + "/ck/bait_main.json", "w"), indent=1)
    print(f"{sum(x[1] for x in T)}/{len(T)} tests pass"); [print("PASS" if x[1] else "FAIL", x[0]) for x in T]
    for c in CS:
        r = o[c]; print(c, "best allowed:", r["best_allowed"], {k: round(v, 3) for k, v in r["rows"][r["best_allowed"]].items if isinstance(v, float)}, "| best public:", r["best_public"], {k: round(v, 3) for k, v in r["rows"][r["best_public"]].items if isinstance(v, float)}, "blocked", r["n_blocked"], "/", r["n"])
