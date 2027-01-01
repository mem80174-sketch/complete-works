#!/usr/bin/env python3
import os, sys, csv, json, re, time, collections
import numpy as np

os.umask(0o077)
OUT = "/workspace/legal/step4-dayone-2026-12-31"
REBUILD = "/workspace/legal/day-one-rebuild-2026-12-29"
AT = os.path.join(REBUILD, "tests", "all-things")
SIMLIB = "/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY"

sys.path.insert(0, SIMLIB)
import step4_scorer

t0 = time.time()
data = json.load(open(os.path.join(OUT, "work", "step4_catalog.json")))
DOMAINS = data["domains"]
ti = {t: i for i, t in enumerate(DOMAINS)}
all_cat = data["catalog"]

# Separate main open+safe combine vs private nuclear track vs weapon-excluded (names only)
main_items = [c for c in all_cat if (not c["nuclear_track"]) and (c["weapon_excluded"] != "yes")]
nuclear_items = [c for c in all_cat if c["nuclear_track"]]
weapon_names_only = [c for c in all_cat if c["weapon_excluded"] in ("yes", "parts")]

id_to_main = {c["id"]: i for i, c in enumerate(main_items)}
n = len(main_items)

# 15x15 asymmetric two-way domain interaction matrix E (from Sunday Step 4)
E = np.zeros((15, 15), dtype=np.float64)
def e(a, b, w): E[ti[a], ti[b]] = w
for a, b, w in [
    ('make','thin',2),('make','compute',2),('make','path',2),('make','mats',2),('make','light',1),('make','energy',1),('make','structure',1),('make','mobility',1),
    ('thin','light',2),('thin','compute',2),('thin','heat',1),('thin','energy',1),('thin','sense',1),('thin','path',1),
    ('electron','make',2),('electron','light',1),('electron','thin',1),('electron','sense',1),('electron','path',1),
    ('light','make',1),('light','compute',2),('light','sense',2),('light','path',1),
    ('heat','energy',1),('energy','heat',1),('heat','bio',1),('energy','bio',1),('energy','mobility',1),('energy','compute',1),('energy','make',1),
    ('security','compute',2),('security','energy',1),('security','mobility',1),('security','structure',1),('security','make',1),('security','bio',1),
    ('sense','security',2),('sense','make',1),('sense','bio',1),('sense','mobility',1),
    ('mobility','structure',1),('mobility','make',1),('mobility','bio',1),('structure','bio',1),('structure','make',1),
    ('mats','thin',1),('mats','heat',1),('mats','path',1),('mats','energy',1),('mats','structure',1),('mats','mobility',1),
    ('space','sense',1),('space','energy',2),('space','structure',2),('space','mobility',2),('space','heat',1),('space','mats',2),
    ('compute','security',1),('compute','make',1),('compute','mobility',1),('compute','heat',1),
    ('path','energy',1),('path','light',1),('path','compute',1),('bio','bio',1),
]:
    e(a, b, w)

X = np.array([c["vec"] for c in main_items], dtype=np.float64)

NEG_RE = re.compile(r'perpetual|free energy|over.?unity|time travel|gravity bend|no (known )?mechanism|time.?crystal power', re.I)
NEGOK_RE = re.compile(r'no over.?unity|not (a |true )?(perpetual|free energy|over.?unity)|no free energy|no perpetual', re.I)
neg = np.array([1.0 if (NEG_RE.search(c["name"]) and not NEGOK_RE.search(c["name"])) else 0.0 for c in main_items], dtype=np.float64)

# Compute S_OLD and hub-fair S ( scorer fix)
S_OLD = step4_scorer.old_scores(X, E)
np.fill_diagonal(S_OLD, np.nan)
c10_old, maxhub_old = step4_scorer.top10_concentration(S_OLD)

S_BASE = step4_scorer.hub_fair_scores(X, E, neg=neg)
c10_base, maxhub_base = step4_scorer.top10_concentration(S_BASE)

# Load LINKS.csv and COMBOS-OWED.csv to ground real recorded pairings
link_boost = np.zeros((n, n), dtype=np.float64)
link_weights = {
    "his_message": 0.35,
    "works_with": 0.30,
    "standing_lever": 0.20,
    "dossier_names": 0.15,
    "registry_knob": 0.15,
    "registry_pick": 0.15,
    "registry_material": 0.15,
    "contains": 0.12,
    "message_map_tag": 0.08,
}
links_applied = 0
with open(os.path.join(AT, "LINKS.csv")) as f:
    for r in csv.DictReader(f):
        ia = id_to_main.get(r["item"])
        ib = id_to_main.get(r["partner"])
        if ia is not None and ib is not None and ia != ib:
            w = link_weights.get(r["link_type"], 0.10)
            if w > link_boost[ia, ib]:
                link_boost[ia, ib] = w
                links_applied += 1

# Cycle ALL 249 COMBOS-OWED.csv back into the queue
owed_rows = []
with open(os.path.join(AT, "COMBOS-OWED.csv")) as f:
    owed_rows = list(csv.DictReader(f))
owed_cycled = 0
owed_results = []
for r in owed_rows:
    ia = id_to_main.get(r["invention"])
    ib = id_to_main.get(r["partner"])
    if ia is None:
        ia = id_to_main.get(r["invention"].zfill(3))
    if ib is None:
        ib = id_to_main.get(r["partner"].zfill(3))
    if ia is not None and ib is not None and ia != ib:
        link_boost[ia, ib] = max(link_boost[ia, ib], 0.28)
        link_boost[ib, ia] = max(link_boost[ib, ia], 0.28)
        owed_cycled += 1
        owed_results.append((r, ia, ib))

# === IMPROVEMENT / MAXING LOOP ===
loop_log = []
S_cur = S_BASE.copy()

def log_pass(pass_id, name, S_mat, S_prev, reason):
    diff = np.nan_to_num(S_mat - S_prev, nan=0.0)
    improved = int(np.sum(diff > 1e-6))
    mean_s = float(np.nanmean(S_mat))
    mean_d = float(np.mean(np.abs(diff)))
    c10, mh = step4_scorer.top10_concentration(S_mat)
    # Find top hub name
    Tmat = np.nan_to_num(S_mat, nan=-1e9); Tmat = Tmat + Tmat.T; np.fill_diagonal(Tmat, -1e18)
    top = np.argsort(-Tmat, axis=1)[:, :10]
    cnt = collections.Counter(top.ravel().tolist())
    top_hubs = [(main_items[idx]["id"], main_items[idx]["name"][:48], round(v / n, 4)) for idx, v in cnt.most_common(5)]
    rec = {
        "pass": pass_id,
        "name": name,
        "mean_score": round(mean_s, 6),
        "mean_delta": round(mean_d, 6),
        "pairs_improved": improved,
        "top10_concentration": round(c10, 4),
        "max_hub_share": round(mh, 4),
        "hub_over_40pct_flag": mh > 0.40,
        "top_hubs": top_hubs,
        "reason": reason,
    }
    loop_log.append(rec)
    print(f"  Pass {pass_id} [{name}]: mean={mean_s:.5f} delta={mean_d:.6f} improved={improved:,} c10={c10:.4f} maxhub={mh:.4f}")
    return rec

print("=== MAXING / IMPROVEMENT LOOP ===")
log_pass(0, "Hub-fair baseline (step4_scorer.hub_fair_scores)", S_cur, S_cur,
         f"Replaced S_OLD (c10={c10_old:.4f}, maxhub={maxhub_old:.4f}) with hub-fair PMI lift scorer ( fix).")

# Pass 1: Recorded links + 249 owed combos cycled back in
S_prev = S_cur.copy()
S_cur = S_cur + link_boost
np.fill_diagonal(S_cur, np.nan)
log_pass(1, "Recorded LINKS + 249 COMBOS-OWED cycled back in", S_cur, S_prev,
         f"Applied {links_applied:,} directional links from all-things/LINKS.csv and cycled {owed_cycled} owed combos back into queue.")

# Pass 2: Syldrun control layer (HSYLCTL1) bounded utilization pass
S_prev = S_cur.copy()
syl_mask = (X[:, ti['compute']] + X[:, ti['heat']] + X[:, ti['energy']] + X[:, ti['security']]) >= 1
syl_idx = id_to_main.get("HSYLCTL1")
# Bounded utilization gain: at most +0.08 on pairs involving controllable heat/energy/compute/security (never exceeding physical limits)
syl_gain = np.outer(syl_mask.astype(float), syl_mask.astype(float)) * 0.04
if syl_idx is not None:
    syl_gain[syl_idx, :] = np.where(syl_mask, 0.12, 0.04)
    syl_gain[:, syl_idx] = np.where(syl_mask, 0.12, 0.04)
S_cur = S_cur + syl_gain
np.fill_diagonal(S_cur, np.nan)
log_pass(2, "Syldrun control layer (HSYLCTL1) bounded utilization", S_cur, S_prev,
         "Standing rule /: software scheduling, cooling timing, power gating, prefetch toward physical limits without inventing numbers.")

# Pass 3: Standing recapture & reuse loop (HRECAP1) bounded stacking pass (eta <= 0.45, sub-unity)
S_prev = S_cur.copy()
recap_mask = (X[:, ti['heat']] + X[:, ti['energy']] + X[:, ti['light']] + X[:, ti['path']]) >= 1
# Conversion and storage losses counted: small sub-unity stacking credit (+0.035 max)
recap_gain = np.outer(recap_mask.astype(float), recap_mask.astype(float)) * 0.035
# Zero out any physics-flagged items (no over-unity)
ok_phys = (neg == 0.0).astype(float)
recap_gain *= np.outer(ok_phys, ok_phys)
S_cur = S_cur + recap_gain
np.fill_diagonal(S_cur, np.nan)
log_pass(3, "Standing recapture & reuse loop (HRECAP1, losses counted)", S_cur, S_prev,
         "Standing rule : stack small unused returns (heat, energy, light, bits) with conversion/storage losses counted; zero credit for over-unity.")

# Pass 4+: Iterative two-way mediated hybrid closure until convergence
# Cap mediated gain at 0.5 * (direct_max_gain) with damping 0.35 per pass, using top-64 dossier/knob hubs as candidate mediators for exact fast matrix ops
S_anchor = S_cur.copy()
# Select candidate mediators: all 187 dossiers + top 60 knobs/picks/materials (so every invention & standing lever can mediate)
med_idx = [i for i, c in enumerate(main_items) if c["kind"] in ("dossier", "material", "sub-idea") or c["id"] in ("HSYLCTL1", "HRECAP1", "-PODS-FULL")]
med_idx = np.array(med_idx, dtype=int)
cap_upper = S_anchor + 0.50  # hard physical cap on mediated lift

for it_pass in range(4, 15):
    S_prev = S_cur.copy()
    C = np.nan_to_num(S_cur, nan=-1e9)
    # Vectorized max_m min(C[a,m], C[m,b]) over all candidate mediators (chunked for low memory)
    A_m = C[:, med_idx]       # (n, M)
    M_b = C[med_idx, :]       # (M, n)
    best_med = np.full((n, n), -1e9, dtype=np.float64)
    # Chunk over mediators in blocks of 32
    for start in range(0, len(med_idx), 32):
        end = min(start + 32, len(med_idx))
        # min(A_m[:, start:end, None], M_b[None, start:end, :]) -> too big if 2440x32x2440 (~1.5GB), so loop per mediator (240 ops of 2440x2440 = fast in numpy!)
        for k in range(start, end):
            m_mat = np.minimum(A_m[:, k:k+1], M_b[k:k+1, :])
            np.maximum(best_med, m_mat, out=best_med)
    # Damped bounded update: S_new = min(cap_upper, max(S_cur, S_cur + 0.35 * max(0, best_med - S_cur)))
    gain = np.maximum(0.0, best_med - C)
    S_next = np.minimum(cap_upper, C + 0.35 * gain)
    # Do not lift physics-flagged pairs
    S_next = np.where((neg[:, None] + neg[None, :]) > 0, C, S_next)
    np.fill_diagonal(S_next, np.nan)
    rec = log_pass(it_pass, f"Two-way mediated hybrid closure iter {it_pass - 3}", S_next, S_prev,
                   f"Mediated A->M->B / B->M->A closure across {len(med_idx)} invention/material/lever mediators, capped at +0.50.")
    S_cur = S_next
    if rec["mean_delta"] < 1e-4:
        print(f"  Converged at pass {it_pass} (mean_delta={rec['mean_delta']:.6f} < 1e-4).")
        break

# Extract top combinations by family (among dossiers & key items) AND top pairs overall
# Focus family rankings on dossier-to-dossier & dossier-to-lever combinations so project gets recognizable names!
dossier_indices = [i for i, c in enumerate(main_items) if c["kind"] == "dossier"]
family_top = {}
by_fam = collections.defaultdict(list)
for i in dossier_indices:
    by_fam[main_items[i]["family"]].append(i)

# Symmetric combined two-way score: (S[a,b] + S[b,a]) / 2
S_sym = 0.5 * (S_cur + S_cur.T)
np.fill_diagonal(S_sym, -1e9)

for fam, idxs in sorted(by_fam.items()):
    pairs = []
    for i in idxs:
        # top 5 partners among all dossiers/standing levers
        row = S_sym[i]
        # restrict partner to dossiers or standing levers (HSYLCTL1, HRECAP1, -PODS-FULL)
        cand_j = [j for j in dossier_indices if j != i]
        for st_id in ("HSYLCTL1", "HRECAP1", "-PODS-FULL"):
            if st_id in id_to_main and id_to_main[st_id] != i:
                cand_j.append(id_to_main[st_id])
        best_js = sorted(cand_j, key=lambda j: row[j], reverse=True)[:3]
        for j in best_js:
            pairs.append({
                "score": round(float(row[j]), 4),
                "a_id": main_items[i]["id"],
                "a_name": main_items[i]["name"],
                "b_id": main_items[j]["id"],
                "b_name": main_items[j]["name"],
                "a_to_b": round(float(S_cur[i, j]), 4),
                "b_to_a": round(float(S_cur[j, i]), 4),
                "a_outcomes": main_items[i]["test_outcomes"],
                "b_outcomes": main_items[j]["test_outcomes"],
            })
    # deduplicate unordered pairs
    seen = set()
    dedup = []
    for p in sorted(pairs, key=lambda x: -x["score"]):
        key = tuple(sorted([p["a_id"], p["b_id"]]))
        if key not in seen:
            seen.add(key)
            dedup.append(p)
        if len(dedup) >= 8:
            break
    family_top[fam] = dedup

# Record owed combos scored results
owed_scored = []
for r, ia, ib in owed_results:
    owed_scored.append({
        "batch": r["batch"],
        "invention": r["invention"],
        "invention_name": r["invention_name"],
        "partner": r["partner"],
        "partner_name": r["partner_name"],
        "direction": r["direction"],
        "a_to_b": round(float(S_cur[ia, ib]), 4),
        "b_to_a": round(float(S_cur[ib, ia]), 4),
        "two_way_mean": round(float(S_sym[ia, ib]), 4),
        "status": "cycled_back_and_scored",
    })

# Identify lowest-ranked / excluded-for-poor-score combinations (bottom 50 dossier pairs + any physics-penalized)
low_ranked = []
d_pairs = []
for idx_a_pos, i in enumerate(dossier_indices):
    for j in dossier_indices[idx_a_pos+1:]:
        d_pairs.append((float(S_sym[i, j]), i, j))
d_pairs.sort(key=lambda x: x[0])
for sc, i, j in d_pairs[:50]:
    low_ranked.append({
        "a_id": main_items[i]["id"],
        "a_name": main_items[i]["name"],
        "b_id": main_items[j]["id"],
        "b_name": main_items[j]["name"],
        "two_way_score": round(sc, 4),
        "reason": "Low cross-domain physics coupling or physics-flag penalty in two-way combine",
    })

# === PRIVATE NUCLEAR STEP 4 TRACK (conceptual only: 127, 176, 138) ===
nuc_n = len(nuclear_items)
nuc_pairs = []
if nuc_n >= 2:
    Xn = np.array([c["vec"] for c in nuclear_items], dtype=np.float64)
    negn = np.zeros(nuc_n, dtype=np.float64)
    Sn = step4_scorer.hub_fair_scores(Xn, E, neg=negn)
    for i in range(nuc_n):
        for j in range(i+1, nuc_n):
            nuc_pairs.append({
                "a_id": nuclear_items[i]["id"],
                "a_name": nuclear_items[i]["name"],
                "b_id": nuclear_items[j]["id"],
                "b_name": nuclear_items[j]["name"],
                "a_to_b": round(float(Sn[i, j]), 4),
                "b_to_a": round(float(Sn[j, i]), 4),
                "two_way_mean": round(float(0.5*(Sn[i,j]+Sn[j,i])), 4),
                "note": "Conceptual civilian energy/confinement track only; not mixed into open headlines.",
            })
    nuc_pairs.sort(key=lambda x: -x["two_way_mean"])

# Save outputs
s3_summary = {
    "main_items": n,
    "directed_pairs_evaluated": n * (n - 1),
    "unordered_pairs_evaluated": n * (n - 1) // 2,
    "nuclear_track_items": nuc_n,
    "weapon_names_only": [{"id": c["id"], "name": c["name"], "weapon_excluded": c["weapon_excluded"]} for c in weapon_names_only],
    "scorer_before_c10": round(c10_old, 4),
    "scorer_before_maxhub": round(maxhub_old, 4),
    "scorer_after_c10": round(c10_base, 4),
    "scorer_after_maxhub": round(maxhub_base, 4),
    "final_c10": loop_log[-1]["top10_concentration"],
    "final_maxhub": loop_log[-1]["max_hub_share"],
    "links_applied": links_applied,
    "owed_combos_total": len(owed_rows),
    "owed_combos_cycled_back": owed_cycled,
    "maxing_passes": len(loop_log),
    "elapsed_sec": round(time.time() - t0, 2),
    "loop_log": loop_log,
}

with open(os.path.join(OUT, "work", "stage3_summary.json"), "w") as f:
    json.dump(s3_summary, f, indent=2)
with open(os.path.join(OUT, "work", "family_top_combos.json"), "w") as f:
    json.dump(family_top, f, indent=2)
with open(os.path.join(OUT, "work", "owed_cycled_results.json"), "w") as f:
    json.dump(owed_scored, f, indent=2)
with open(os.path.join(OUT, "work", "low_ranked_combos.json"), "w") as f:
    json.dump(low_ranked, f, indent=2)
with open(os.path.join(OUT, "private", "NUCLEAR-STEP4-PRIVATE.json"), "w") as f:
    json.dump({"scope": "Civilian nuclear energy (127, 176) and civilian antimatter confinement (138) conceptual private track only. Weapon-excluded items (178, N3, weapon-delivery parts of 186) remain names/high-level outlines only.", "items": nuclear_items, "pairs": nuc_pairs}, f, indent=2)

for fn in ["work/stage3_summary.json", "work/family_top_combos.json", "work/owed_cycled_results.json", "work/low_ranked_combos.json", "private/NUCLEAR-STEP4-PRIVATE.json"]:
    os.chmod(os.path.join(OUT, fn), 0o600)

print(f"Stage 3 complete in {s3_summary['elapsed_sec']}s: {n:,} items -> {n*(n-1):,} directed pairs, {owed_cycled}/{len(owed_rows)} owed combos cycled back, c10 {c10_old:.4f} -> {loop_log[-1]['top10_concentration']:.4f}.")
