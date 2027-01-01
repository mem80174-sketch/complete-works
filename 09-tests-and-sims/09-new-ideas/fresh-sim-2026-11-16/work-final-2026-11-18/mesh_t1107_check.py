#!/usr/bin/env python3
""": ''. Key count n (1..6) per case and profile; security trade-off; Military/Private floor of 3.
Model (A, stand-ins): each key is independently compromised or failed with chance pc (worst 1e-2, middle 1e-3, best 1e-4); a session passes when t = default_threshold(n) keys mesh."""
import sys, json
sys.path.insert(0, "/workspace/legal/10-software-code")
from swstack.translator import dmz as D
CASES = {"worst": 1e-2, "middle": 1e-3, "best": 1e-4}
def run():
    out = dict(modeled=True, profiles={})
    for prof in D.KEY_PROFILES:
        pol = D.MeshKeyPolicy(prof); rows = {}
        for cs, pc in CASES.items():
            tab = pol.table(pc); sc = {t["n"]: t["score"] for t in tab}
            free = max(range(1, 7), key=lambda n: (sc[n], -n)); pick = pol.choose(pc)
            rows[cs] = dict(pc=pc, pick=pick, unrestricted_best=free, floor=pol.floor, floor_holds=pol.floor_holds(pc),
                            gain_vs_fixed3_pct=round(100 * (sc[pick] / sc[3] - 1), 4), gain_vs_fixed2_pct=round(100 * (sc[pick] / sc[2] - 1), 4),
                            unrestricted_gain_vs_fixed3_pct=round(100 * (sc[free] / sc[3] - 1), 4),
                            table=[{k: (round(v, 12) if isinstance(v, float) else v) for k, v in t.items()} for t in tab])
        out["profiles"][prof] = rows
    return out
if __name__ == "__main__":
    a = run(); b = run(); a["rerun_identical"] = (a == b)
    # live session check: real DMZ sessions for n = 1..6 (pass with good keys, deny with a stranger in the majority)
    live = {}
    base = [7, 9, 11]
    for n in range(1, 7):
        ks = [D.make_key("k0", base)] + [D.make_key(f"k{i}", [255 - x for x in base]) for i in range(1, n)]
        good = D.open_session(ks, allow_single=(n == 1)).session_ok()
        bad = [D.make_key(f"b{i}", [1, 2, 3]) for i in range(n)]
        try: D.open_session(bad, allow_single=(n == 1)); denied = False
        except D.DmzDenied: denied = True
        live[n] = dict(threshold=D.default_threshold(n), good_session=good, strangers_denied=denied)
    a["live_sessions"] = live
    json.dump(a, open("mesh__check.json", "w"), indent=1)
    for prof, rows in a["profiles"].items():
        for cs, r in rows.items(): print(prof, cs, "pick", r["pick"], "free", r["unrestricted_best"], "floor holds", r["floor_holds"], "gain vs 3: %.2f%% vs 2: %.2f%%" % (r["gain_vs_fixed3_pct"], r["gain_vs_fixed2_pct"]))
    print(live); print("rerun identical", a["rerun_identical"])
    t = a["profiles"]["Commercial"]["worst"]["table"]
    for x in t: print({k: (round(v, 6) if isinstance(v, float) else v) for k, v in x.items()})
