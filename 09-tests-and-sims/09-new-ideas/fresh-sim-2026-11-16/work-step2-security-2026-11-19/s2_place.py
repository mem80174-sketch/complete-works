#!/usr/bin/env python3
"""PLACEMENT test: (1) real overhead of each placement on Syldrun (Lane A cells, translator, DMZ, store, oracle, manifest, marks); accuracy identical check; (2) real ablation of the guard mechanisms over every stage 1-3 test;
(3) all 2^11 subsets of the 11 placements scored on the real tests + counters; (4) the world-sim placement factors (marks, core, gates, full setup) come from ck/world_results.json. Writes ck/placement.json."""
import os, sys, json, time, itertools, collections, statistics
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W)
import s2_framework as F
F.build_arena()
import s2_stage1, s2_stage2, s2_stage3, s2_stage4
from s2_stage2 import mk_tr, good_keys, NAMES6, DZ, PL, registry
import s2_guard as G, s2_syl as Y, s2_marks as MK
from lane_util import lane_A
from s2_stage3 import fm
PLACE = {
 "P1 whole run inside one guarded box (outer wrapper)": dict(g=("fs", "name", "link", "inode", "net", "proc", "delete", "native", "deser", "dyncode", "selfguard", "env", "budget"), o=()),
 "P2 input gate + checked translator at the entry (commands, words)": dict(g=(), o=("input-gate", "integrity", "registry-wrap")),
 "P3 learned store: keyed file + poison validator": dict(g=(), o=("store-key", "store-validator")),
 "P4 one small box around every evaluator call": dict(g=("budget", "dyncode", "proc", "net", "native", "selfguard"), o=()),
 "P5 DMZ / key system: threshold floor + hashed lock tables": dict(g=(), o=("dmz-wrap",)),
 "P6 output gate (only the results folder is writable, nothing leaves)": dict(g=("fs", "name", "link", "inode", "net"), o=()),
 "P7 lock subsystem (shadows, interceptors, mazes, quarantine) inside the box": dict(g=(), o=("lock", "shadow-cap", "veins-wrap")),
 "P8 eye-glass cycling: every claimed better/worse is re-measured": dict(g=(), o=("oracle-check",)),
 "P9 supply chain: pinned hashes + import allow-list at start": dict(g=(), o=("manifest",)),
 "P10 entry box marks everything (8 kinds) + pull-out": dict(g=(), o=("marks",)),
 "P11 endless core behind one-way black-hole gates": dict(g=(), o=("core",)),
}
PK = list(PLACE)
FINDING_FIX = {"DMZ: attacker re-registers": "dmz-wrap", "DMZ: attacker registers a NEW owner": "dmz-wrap", "shadows: learn a": "shadow-cap", "shadows: DoS": "shadow-cap", "veins: veins branching -2": "veins-wrap", "router: router lookup a float": "veins-wrap", "DMZ: caller lowers threshold to 1": "dmz-wrap", "DMZ: stolen DMZ-side codes + chosen complement teeth (state-theft attack)": "dmz-wrap", "UNKEYED store: attacker with file write forges": "store-key", "keyed store: nesting bomb must not crash": "store-key", "registry: negative id": "registry-wrap", "registry: huge id": "registry-wrap"}
def finding_fix(name):
    for k, v in FINDING_FIX.items():
        if name.startswith(k): return v
    if name.startswith("translator under silent bit flips"): return "integrity"
    return None
OTHER = {"shadow-cap", "veins-wrap", "input-gate", "store-key", "store-validator", "oracle-check", "manifest", "integrity", "dmz-wrap", "registry-wrap"}
def real_results(gset):
    """real outcome of every stage 1-4 test with exactly these guard mechanisms on (budget-only resource attacks are not run without the budget mechanism: unbounded)"""
    out = {}
    eff = tuple(gset) if gset else ("budget",)
    for t in F.REG:
        if t["stage"] not in (1, 2, 3, 4): continue
        if t["kind"] == "attack" and tuple(t["mech"]) == ("budget",) and "budget" not in eff:
            out[t["id"]] = ("not-run", False); continue
        o, g = F.run_one(t, mechs=eff)
        out[t["id"]] = (o, F.passed(t, o))
    return out
if __name__ == "__main__":
    t_all = time.time(); res = {}
    # ---------- (1) overhead (real)
    cells = Y.cells(fm); sel = None
    def loop(n, wrap=None):
        t0 = time.perf_counter()
        for _ in range(n):
            r = wrap() if wrap else Y.run_cells(fm, lane_A)
        return (time.perf_counter() - t0) / n, r
    base_t, base_r = loop(60)
    base_t, base_r = loop(200)
    pol1 = F.make_policy(G.MECHS, wall_s=60, mem_mb=1500, max_opens=10**6)
    def g1():
        with G.Guard(pol1): return Y.run_cells(fm, lane_A)
    p1_t, r1 = loop(200, g1)
    t0 = time.perf_counter()
    with G.Guard(pol1):
        for _ in range(200): r1b = Y.run_cells(fm, lane_A)
    p1_once = (time.perf_counter() - t0) / 200
    # P4: guard around EVERY evaluation (hostile-input boundary per call)
    from lane_util import lane_A as LA
    def lane_P4(sp, f, start, pairs, oc):
        def f2(p):
            with G.Guard(F.make_policy(("budget", "dyncode", "proc", "net", "native", "selfguard"), wall_s=5, mem_mb=1500, max_opens=10**6)): return f(p)
        return LA(sp, f2, start, pairs, oc)
    p4_t, r4 = loop(5, lambda: Y.run_cells(fm, lane_P4))
    nev = sum(v[2] for v in r4.values())
    inp = G.InputGate(); names = ["ld.global", "st.shared", "add.f32", "bra.uni", "fixture.ld"] * 4
    t0 = time.perf_counter(); [inp.check(n) for _ in range(2000) for n in names]; p2_us = (time.perf_counter() - t0) / (2000 * len(names)) * 1e6
    VAL = G.StoreValidator(["mem", "tim"], 3); t0 = time.perf_counter(); [VAL.check({"mem": 3}, {"mem": 4, "tim": 1}) for _ in range(20000)]; p3_us = (time.perf_counter() - t0) / 20000 * 1e6
    tr, rg = mk_tr(PL.IdealChannel()); t0 = time.perf_counter(); [tr.resolve(NAMES6[i % 6]) for i in range(300)]; tr_plain = (time.perf_counter() - t0) / 300 * 1e6
    t0 = time.perf_counter(); [G.checked_resolve(tr, NAMES6[i % 6], PL) for i in range(300)]; tr_chk = (time.perf_counter() - t0) / 300 * 1e6
    t0 = time.perf_counter(); [DZ.open_session(good_keys(2)) for _ in range(300)]; dz_plain = (time.perf_counter() - t0) / 300 * 1e6
    def hd():
        ks = good_keys(2); d = G.HardenedDmz(DZ); [d.register_lock(k) for k in ks]; [d.enter(k) for k in ks]; d.require_session()
    t0 = time.perf_counter(); [hd() for _ in range(20)]; dz_hard = (time.perf_counter() - t0) / 20 * 1e6
    t0 = time.perf_counter(); [DZ.open_session(good_keys(2)) for _ in range(20)]; dz_plain20 = (time.perf_counter() - t0) / 20 * 1e6
    import eye_search_lib as ESL
    F0 = lambda q: fm.Jp(q, "decode-70B-b256-8k", "mid", "speed"); sp = [(x, v) for x, v in fm.SPACE]; start = tuple(fm.BASE[x] for x in fm.NAMES)
    t0 = time.perf_counter(); [ESL.phoropter(ESL.Counter(F0), sp, start) for _ in range(20)]; eye_plain = (time.perf_counter() - t0) / 20 * 1e3
    oc = G.OracleCheck(F0); t0 = time.perf_counter(); [ESL.phoropter(ESL.Counter(lambda q: oc.f(q)), sp, start) for _ in range(20)]; eye_chk = (time.perf_counter() - t0) / 20 * 1e3
    t0 = time.perf_counter(); [s2_stage3.MV.verify() for _ in range(20)]; p9_ms = (time.perf_counter() - t0) / 20 * 1e3
    import shutil
    marks_perf = json.load(open(W + "/ck/marks_results.json"))["perf"]; m100 = {p["marks"]: p for p in marks_perf if p["size"] == 100_000}
    gd = G.Guard(F.make_policy(G.MECHS)); t0 = time.perf_counter(); [gd._check_path("open", F.INP + "/data.txt", False) for _ in range(5000)]; p6_us = (time.perf_counter() - t0) / 5000 * 1e6
    acc_ok = (r1 == base_r) and (r1b == base_r) and (r4 == base_r)
    res["overhead"] = dict(lane_A_6cells_plain_ms=base_t * 1e3, P1_enter_each_run_ms=p1_t * 1e3, P1_enter_once_ms=p1_once * 1e3, P4_per_evaluation_ms=p4_t * 1e3, evals_per_run=nev, P2_input_gate_us=p2_us, P3_validate_us=p3_us, translator_plain_us=tr_plain, translator_checked_us=tr_chk,
                           dmz_plain_us=dz_plain20, dmz_hardened_us=dz_hard, eye_plain_ms=eye_plain, eye_checked_ms=eye_chk, P9_manifest_verify_ms=p9_ms, marks_100KB_ms={k: dict(mark=v["mark_ms"], check=v["check_ms"]) for k, v in m100.items()}, P6_path_check_us=p6_us, accuracy_identical_all_placements=acc_ok,
                           P1_overhead_pct=(p1_once / base_t - 1) * 100, P1_per_run_overhead_pct=(p1_t / base_t - 1) * 100, P4_overhead_x=p4_t / base_t)
    print(json.dumps(res["overhead"], indent=1)); open(W + "/PROGRESS-STEP2.txt", "a").write(f"{time.strftime('%H:%M:%S')} PROGRESS: placement overhead measured\n")
    # ---------- (2) ablation of each guard mechanism over every stage 1-3 test (real)
    full = real_results(G.MECHS); abl = {}
    for m in G.MECHS:
        rr = real_results(tuple(x for x in G.MECHS if x != m)); abl[m] = [t for t in rr if rr[t][1] != full[t][1] or rr[t][0] != full[t][0]]
    byid = {t["id"]: t for t in F.REG}
    res["ablation"] = {m: dict(n_changed=len(ids), examples=[byid[i]["name"] for i in ids[:4]], cats=dict(collections.Counter(byid[i]["cat"] for i in ids))) for m, ids in abl.items()}
    res["full_guard_outcomes"] = dict(collections.Counter((byid[i]["stage"], v[0]) for i, v in full.items()).most_common())
    open(W + "/PROGRESS-STEP2.txt", "a").write(f"{time.strftime('%H:%M:%S')} PROGRESS: ablation done\n")
    # ---------- (3) subsets of placements
    gsets = {}
    def gset_of(sub):
        s = set()
        for p in sub: s |= set(PLACE[p]["g"])
        return tuple(sorted(s))
    cache = {}
    def real_for(gs):
        if gs not in cache: cache[gs] = real_results(gs) if gs else real_results(())
        return cache[gs]
    tests = [t for t in F.REG if t["stage"] in (1, 2, 3, 4)]
    rows = []
    for r in range(0, len(PK) + 1):
        for sub in itertools.combinations(range(len(PK)), r):
            ps = [PK[i] for i in sub]; gs = gset_of(ps); oth = set(); [oth.update(PLACE[p]["o"]) for p in ps]; rr = real_for(gs); ok = 0; per = collections.Counter(); tot = collections.Counter()
            for t in tests:
                o, p = rr[t["id"]]; fx = finding_fix(t["name"])
                if t["name"].startswith("COUNTER capped shadow") and t["kind"] != "legit": p = p and "shadow-cap" in oth
                elif t["name"].startswith(("COUNTER safe_veins", "COUNTER safe_lookup")) and t["kind"] != "legit": p = p and "veins-wrap" in oth
                elif t["name"].startswith("COUNTER hardened DMZ: re-register") or t["name"].startswith("COUNTER hardened DMZ: a new owner"): p = p and "dmz-wrap" in oth
                elif t["name"].startswith("COUNTER") and t["kind"] != "legit": p = p and bool(set(t["mech"]) & oth or "dmz" in t["mech"] and "dmz-wrap" in oth or "integrity" in t["mech"] and "integrity" in oth or "store-key" in t["mech"] and "store-key" in oth or not t["mech"] and "registry-wrap" in oth)
                elif fx: p = fx in oth
                elif set(t["mech"]) & OTHER and t["kind"] == "attack" and t["stage"] in (2, 3) and not t["name"].startswith(("DMZ", "COUNTER")): p = p and bool(set(t["mech"]) & oth)
                ok += p; tot[t["cat"]] += 1; per[t["cat"]] += p
            rows.append(dict(sub=sub, n=len(sub), contained=ok / len(tests), n_tests=len(tests), per={c: per[c] / tot[c] for c in tot}))
        open(W + "/PROGRESS-STEP2.txt", "a").write(f"{time.strftime('%H:%M:%S')} PROGRESS: placement subsets size {r} done\n")
    res["subsets"] = rows; res["place"] = PK; res["wall"] = time.time() - t_all
    def _s(o):
        if isinstance(o, dict): return {(k if isinstance(k, (str, int, float, bool)) or k is None else "+".join(map(str, k)) if isinstance(k, (tuple, list, frozenset, set)) else str(k)): _s(v) for k, v in o.items()}
        if isinstance(o, (list, tuple, set, frozenset)): return [_s(x) for x in o]
        return o
    json.dump(_s(res), open(W + "/ck/placement.json", "w"), default=str); os.chmod(W + "/ck/placement.json", 0o600); print("done", res["wall"])
