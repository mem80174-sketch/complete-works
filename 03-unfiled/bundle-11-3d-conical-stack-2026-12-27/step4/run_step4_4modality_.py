#!/usr/bin/env python3
"""Private All-vs-All Step 4 Combine (INCLUDING Secrets, Sealed, Trade-Secret, Nuclear & Control-Layer Inventory)
for Bundle 10 -:
  - 4-Modality Physical Telemetry (Heat, Energy-Frequency, EM Waves, Multi-Color WDM Laser/Optical)
    compared against known-device archives, signed kernel libraries, and temperature-normalized baseline logs
    for both NCC (Part VI) and SSC (Part VII)
  - Bidirectional Power-of-2 / Squared-Count Exponent-Jump Scaling + HoldGate Residual Alignment ()

STRICTLY PRIVATE OUTPUTS (mode 600):
  /workspace/legal/bundle-11-3d-conical-stack-2026-12-27/STEP4-4MODALITY-TELEMETRY-MAXLOOPS-PRIVATE.md
  /workspace/legal/bundle-11-3d-conical-stack-2026-12-27/STEP4-4MODALITY-TELEMETRY-MAXLOOPS-PRIVATE.json
"""
import os, sys, re, json, collections, datetime
os.umask(0o077)
import numpy as np

RUN = "/workspace/legal/bundle-11-3d-conical-stack-2026-12-27"
R = os.path.join(RUN, "step4")
G = "/workspace/legal/"

# Load the  corpus builder up to the item-classification stage by reading and adapting cleanly
base_src = open(os.path.join(R, "run_step4_crystal_wrap_.py"), encoding="utf-8").read
cut_marker = "ALL = items + pubitems"
if cut_marker not in base_src:
    # Find where ids = [x[0] for x in ALL] or ALL is built
    m = re.search(r"^ALLs*=", base_src, flags=re.M)
    assert m, "Could not find ALL= in run_step4_crystal_wrap_.py"
    pre = base_src[:m.start]
else:
    pre = base_src[:base_src.index(cut_marker)]

ns = {"__file__": __file__}
exec(pre, ns)
items = ns["items"]
pubitems = ns["pubitems"]
SEALROWS = ns["SEALROWS"]
TSROWS = ns["TSROWS"]
NEWK_B10 = ns["NEWK_B10"]
NEWK_PART5 = ns["NEWK_PART5"]
NEWK_PART6 = ns["NEWK_PART6"]
NEWK_3TIER = ns["NEWK_3TIER"]
NEWK_WRAP = ns["NEWK_WRAP"]
_ex = {x[0] for x in items}

NEWK_T9068U = [
    ("B10_TEMPCLOUD_UNDO", "Ephemeral temp-cloud / shadow-sandbox ingress isolation with staged commit verification, atomic undo/rollback, and compromised-key revocation keeping live core untouched ()", "the"),
    ("B10_4MOD_HEAT_ENERGY_FREQ", "Physical telemetry verification comparing live heat/thermal integration (ms-to-s) and energy-frequency power-rail switching harmonic spectra (ns-to-us) against known-device archives, signed kernel libraries, and temperature-normalized baseline logs to catch wrong-sized bit payloads, hidden compute, and spoofed devices (-)", "the"),
    ("B10_4MOD_EM_WDM_OPTICAL", "Near-field/RF electromagnetic wave emission signature verification and multi-color multi-wavelength WDM laser optical tap power and color-bin parity telemetry compared against known-device and signed-kernel archives to catch optical tapping, color-lane spoofing, rogue RF transmitters, and unauthorized payload transitions (-)", "the"),
    ("B10_4MOD_NCC_CLOSED_LOOP", "NCC civilian 4-modality physical telemetry runtime layer catching silent data corruption, stuck lanes, and voltage or cooling drift mid-run for fast Multi-CUDA failover while feeding closed-loop thermal and energy-frequency signals to steer kernels around hotspots and select copper vs multi-color WDM optical vs compact-mantissa lanes (-)", "the"),
    ("P7_SSC_4MOD_BASELINE_GUARD", "Standalone Part VII SSC Syldrun Security CUDA 4-modality heat, energy-frequency, EM wave, and multi-color WDM laser optical baseline guard cross-checking known-device archives and signed kernel logs to trigger temp-cloud quarantine, atomic undo rollback, and hardware path-cut neutralization (-)", "the"),
    ("B10_SQUARED_EXP_JUMP", "Bidirectional power-of-2 and squared-count exponent-jump scaling using 2^k coarse-step and repeated-squaring scale counters paired with HoldGate cross-scale residual alignment for rapid large-magnitude number jumps and exact aligned cross-scale arithmetic without hardware division ()", "the"),
]

for k, d, own in NEWK_T9068U:
    if k not in _ex:
        items.append((k, d, own, True)); _ex.add(k)

ALL = items + pubitems
n = len(ALL)
ids = [x[0] for x in ALL]
ix = {k: i for i, k in enumerate(ids)}

def classify_item(item_id, desc):
    u = item_id.upper
    dl = desc.lower
    reasons = []
    if u.startswith("P7_") or "syldrun" in dl or "hsylctl" in u.lower:
        reasons.append("SYLDRUN")
    if "NUC" in u or "nuclear" in dl or "fission" in dl or "fusion" in dl or "reactor" in dl or "isotop" in dl:
        reasons.append("NUCLEAR/SENSITIVE")
    if "SECRET" in u or "SEAL" in u or item_id in {f"INV{r:03d}" for r in (SEALROWS | TSROWS)}:
        reasons.append("SECRET/SEALED/TS")
    if reasons:
        return "PRIVATE_SECRET", "+".join(reasons)
    return "CIVILIAN_SAFE", "CIVILIAN"

item_class = {}
item_reason = {}
for k, d, *_ in ALL:
    c, r = classify_item(k, d)
    item_class[k] = c
    item_reason[k] = r

priv_count = sum(1 for c in item_class.values if c == "PRIVATE_SECRET")
civ_count = n - priv_count

sys.path.insert(0, G + "09-new-ideas/run-all-/step4")
from tagfix_t3247u import F as _F47
ALL_TAGGED = [(x[0], x[1] + " | tag-fix : " + _F47[x[0]]) + tuple(x[2:]) if x[0] in _F47 else x for x in ALL]

src = open(G + "09-new-ideas/supermax-step4-/run.py", encoding="utf-8").read
blk = src[src.index("TAG={"):src.index("pairs_total=n*(n-1)")]
sns = {"np": np, "re": re, "ALL": ALL_TAGGED, "n": n}
exec(blk, sns)
X, E, neg = sns["X"], sns["E"], sns["neg"]

sys.path.insert(0, G + "09-new-ideas/STEP4-SIM-LIBRARY")
import step4_scorer, step4_loader
S_OLD = sns["S"]
S = step4_scorer.hub_fair_scores(X, E, neg)
TW = 0.5 * (S + S.T); np.fill_diagonal(TW, -1e9)
conc_old, max_share_old = step4_scorer.top10_concentration(S_OLD)
conc_new, max_share_new = step4_scorer.top10_concentration(S)
top10_idx = np.argpartition(-TW, 10, axis=1)[:, :10]
hc = collections.Counter(top10_idx.ravel)
top_hubs = [(ids[i], round(c / n, 4), item_class[ids[i]]) for i, c in hc.most_common(12)]

words_base = step4_loader.load
dec27_supp = os.path.join(RUN, "backups", "DEC27-BUNDLE10-WORDS-SUPPLEMENT-PRIVATE.txt")
b11_supp = os.path.join(RUN, "DEC27-BUNDLE11-WORDS-SUPPLEMENT-PRIVATE.txt")
dec27_msgs = set(re.findall(r"t\d+u", open(dec27_supp, encoding="utf-8").read)) | set("t" + m for m in re.findall(r"\[t(\d+u)", open(b11_supp, encoding="utf-8").read))
messages_total = len(words_base) + len(dec27_msgs)

PARTS = {
    "I": ["B10_HG_CARRY", "B10_3D_CUBE", "B10_HYB_OPT_SI"],
    "II": ["B10_CER_HEX"],
    "III": ["B10_OVF_LANE"],
    "IV": ["B10_SANDWICH_SUB1", "B10_INROAD_SWITCH", "B10_INV_PATH_BAL", "B10_COLLATZ_FOLD", "B10_EVERY_LANE_SUB1", "B10_PRIME_MOBIUS_PACK"],
    "V": [k for k, _, _ in NEWK_PART5],
    "VI": [k for k, _, _ in NEWK_PART6] + ["P6_SUBLEVEL_UNDERLANE", "B10_NEGEXP_SCALE", "B10_TAPER_ROOT_VEIN", "B10_UNEQUAL_DIRECT_EXIT", "B10_FLASHPOINT_EXIT"] + [k for k, _, _ in NEWK_3TIER] + [k for k, _, _ in NEWK_WRAP if not k.startswith("P7_")] + ["B10_TEMPCLOUD_UNDO"],
    "VII": ["P7_SYL_MULTICUDA_FALLBACK", "P7_SYL_CONTROL_LAYER", "P7_SYL_BIDIR_TRACE_CLONES", "P7_SSC_MULTIKEY_STREAMS"],
}

NEWS = [k for k, _, _ in NEWK_T9068U if k != "B10_TEMPCLOUD_UNDO"]
results = {}
for NEW in NEWS:
    iN = ix[NEW]
    by_part = {}
    for p, ks in PARTS.items:
        rows = [{"partner": k, "score": round(float(TW[iN, ix[k]]), 4), "class": item_class[k]} for k in ks if k in ix and k != NEW]
        rows.sort(key=lambda r: -r["score"])
        by_part[p] = rows[:6]
    cross = [{"partner": k, "score": round(float(TW[iN, ix[k]]), 4)} for k in NEWS + ["B10_TEMPCLOUD_UNDO", "B10_NEGEXP_SCALE", "B10_CRYSTAL_WRAP_RACK", "B10_PATHCUT_NEUTRALIZE"] if k != NEW and k in ix]
    cross.sort(key=lambda r: -r["score"])
    row = TW[iN]
    order = np.argsort(-row)
    civ, priv = [], []
    for j in order:
        if j == iN: continue
        kb = ids[j]
        e = {"partner": kb, "score": round(float(row[j]), 4), "class": item_class[kb], "category": item_reason[kb], "desc": ALL[j][1][:145]}
        if item_class[kb] == "CIVILIAN_SAFE":
            if len(civ) < 10: civ.append(e)
        else:
            if len(priv) < 8: priv.append(e)
        if len(civ) >= 10 and len(priv) >= 8: break
    hs = round(float(TW[iN, ix["HSYLCTL1"]]), 4) if "HSYLCTL1" in ix else None
    results[NEW] = {"by_part": by_part, "cross_new": cross, "top_civilian_partners": civ, "top_private_partners_PRIVATE": priv, "HSYLCTL1_private": hs}

res = {
    "generated_at": datetime.datetime.now.strftime("%Y-%m-%d %H:%M:%S PT"),
    "scope": "Max-loop Step 4 all-vs-all including secrets for 4-modality physical telemetry (heat, energy-frequency, EM, multi-color WDM laser/optical) + bidirectional power-of-2 squared-count exponent-jump scaling (-), PRIVATE",
    "total_items": n, "civilian_items": civ_count, "private_secret_items": priv_count,
    "pairs_evaluated": n * (n - 1), "messages_checked": messages_total,
    "top10_concentration_old": round(float(conc_old), 4), "top10_concentration_new": round(float(conc_new), 4),
    "max_hub_share_old": round(float(max_share_old), 4), "max_hub_share_new": round(float(max_share_new), 4),
    "top_hubs": top_hubs, "hsylctl1_present": "HSYLCTL1" in ix, "results": results,
}
out_json = os.path.join(RUN, "STEP4-4MODALITY-TELEMETRY-MAXLOOPS-PRIVATE.json")
json.dump(res, open(out_json, "w"), indent=1); os.chmod(out_json, 0o600)

md = [
    "# PRIVATE STEP 4 ALL-VS-ALL (INCLUDING SECRETS): 4-MODALITY TELEMETRY + SQUARED-COUNT EXPONENT-JUMP SCALING (-)",
    f"Generated {res['generated_at']}. STRICTLY PRIVATE (mode 600). DO NOT UPLOAD TO USPTO.",
    f"Items {n} ({civ_count} civilian + {priv_count} private/secret) | directed pairs {n*(n-1):,} | messages {messages_total}",
    f"Hub-fair scorer: top10_concentration {conc_old:.4f} -> {conc_new:.4f} | max_hub_share {max_share_old:.4f} -> {max_share_new:.4f} | HSYLCTL1 present: {res['hsylctl1_present']}",
    "Top hubs: " + ", ".join(f"{h[0]} {h[1]} ({h[2]})" for h in top_hubs),
    "",
]
for NEW in NEWS:
    R_ = results[NEW]
    md.append(f"## {NEW}")
    md.append("Cross-new top: " + ", ".join(f"{x['partner']} {x['score']}" for x in R_["cross_new"][:6]))
    for p in ["I", "II", "III", "IV", "V", "VI", "VII"]:
        if R_["by_part"][p]:
            md.append(f"- Part {p}: " + "; ".join(f"{x['partner']} {x['score']}" for x in R_["by_part"][p][:4]))
    md.append("- Top Civilian Corpus Partners: " + "; ".join(f"{x['partner']} ({x['score']})" for x in R_["top_civilian_partners"][:6]))
    md.append(f"- Top Private/Secret Partners [KEEP PRIVATE]: " + "; ".join(f"{x['partner']} ({x['score']}, {x['category']})" for x in R_["top_private_partners_PRIVATE"][:4]) + f" | HSYLCTL1={R_['HSYLCTL1_private']}")
    md.append("")

out_md = os.path.join(RUN, "STEP4-4MODALITY-TELEMETRY-MAXLOOPS-PRIVATE.md")
open(out_md, "w").write("\n".join(md)); os.chmod(out_md, 0o600)

print(f"STEP4 DONE: items={n} (civ={civ_count}, priv={priv_count}), pairs={n*(n-1):,}, top10_conc={conc_old:.4f}->{conc_new:.4f}, max_hub={max_share_new:.4f}")
for NEW in NEWS:
    R_ = results[NEW]
    top_civ = ", ".join(f"{x['partner']}={x['score']}" for x in R_["top_civilian_partners"][:4])
    top_p6 = ", ".join(f"{x['partner']}={x['score']}" for x in R_["by_part"]["VI"][:3])
    print(f"  {NEW}: PartVI=[{top_p6}] | TopCiv=[{top_civ}]")
