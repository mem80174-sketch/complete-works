#!/usr/bin/env python3
"""Lock FINAL: the staged lock () battery results already raced (C6b, every part from the quotes: provenance sweep section 3 = clean) + the vanishing-ink principle ( / ) as a key-store layer.
Ink effect (A): the key store can be read only the share of time it is armed (ink_check.json: key_store_capture_at_random_time), so key-theft and side-channel success scale by that share; allowed only if the lock's re-key cadence
is not faster than the ink can arm/erase. Writes ck/lock_final.json."""
import sys, json, itertools
import numpy as np
W = "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16"; sys.path.insert(0, W + "/work-c6-2026-11-19"); sys.path.insert(0, W + "/work-race-g1-2026-11-19")
import lock_battery as L
rows = json.load(open(W + "/work-c6-2026-11-19/lock_race.json"))["rows"]; ink = json.load(open(W + "/work-match-2026-11-18/ink_check.json"))
CAD = {"none": None, "slow": 1e7, "fast": 1e3}      # volleys between re-keys that the lock asks for (A)
out = {}; ia = {a: i for i, a in enumerate(L.ATK)}
for prof, cs in rows.items:
    for case, r in cs.items:
        best = tuple(r["truth"]["best"]); q, det, fp, ns = L.probs(best, case); q = np.array(q)
        ph = lambda qq: 0.5 * qq.max + 0.5 * qq.mean
        e = dict(prof=prof, case=case, A_J=r["A"]["J"], B_J=r["B"]["J"], truth_J=r["truth"]["J"], best=r["truth"]["best"], hold=1 - q.mean, worst_class=L.ATK[int(q.argmax)], p_worst=float(q.max), detect=float(np.mean(det)), fp=fp, ns=ns, ink={})
        base_q = np.array(L.probs(L.BASE, case)[0]); e["his_existing_lock_hold"] = 1 - base_q.mean; e["his_existing_lock_worst"] = float(base_q.max)
        for nm, d in ink.items:
            x = d[case]; cap = x["key_store_capture_at_random_time"]; q2 = q.copy
            for a in ("insider / key theft", "side-channel / timing"): q2[ia[a]] *= cap
            ok = True if CAD[best[1]] is None else x["volleys_between_rekey"] <= CAD[best[1]]
            e["ink"][nm.split(" (")[0]] = dict(hold=1 - q2.mean, worst_class=L.ATK[int(q2.argmax)], p_worst=float(q2.max), cadence_ok=bool(ok), readable_share=cap, leak_share_if_key_store_leaks=x["leak_share_if_key_store_leaks"], pJ=x["energy_pJ_per_volley"])
        out[f"{prof}|{case}"] = e
json.dump(out, open("ck/lock_final.json", "w"), indent=1)
for k, e in out.items: print(k, "A %.3f B %.3f truth %.3f hold %.4f (existing lock %.4f) worst %s %.3f | ink best hold %.4f" % (e["A_J"], e["B_J"], e["truth_J"], e["hold"], e["his_existing_lock_hold"], e["worst_class"], e["p_worst"], max(v["hold"] for v in e["ink"].values)))
