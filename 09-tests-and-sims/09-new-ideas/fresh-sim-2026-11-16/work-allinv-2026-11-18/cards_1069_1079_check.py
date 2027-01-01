#!/usr/bin/env python3
"""Modeled worst/middle/best checks for -. All figures are modeled."""
from __future__ import annotations
import json, math, random, sys, time
from fractions import Fraction as Fr
from pathlib import Path
sys.path.insert(0, "/workspace/legal/10-software-code")
from swstack.translator import overflow as O
from swstack import layers as L
from swstack.memory import (
    Memory, CloudBank, CloudDenied, BrainPool, ObserverBrain, ObserverDenied,
    compare_threeway, vendor_compare_branch, compare_and_jump, FALLBACK_LATENCY, LOCAL_LATENCY,
)
from swstack.common import TodoDesign

random.seed(1079)
CASES = ("worst", "middle", "best")
out = {"modeled": True}

def card1:
    widths = {
        "best": [(64, 16), (1_000_000, 16)],
        "middle": [(100, 16), (48, 18)],
        "worst": [(1_000_001, 16), (1_000_001, 7), (1_000_003, 13)],
    }
    rows = {}
    for case, pairs in widths.items:
        rec = []
        for v, s in pairs:
            item = {"value_width": v, "slot_width": s}
            for name, reading in (("lcd_lcm", O.READING_LCD_LCM), ("common_divisor", O.READING_COMMON_DIVISOR)):
                t0 = time.perf_counter
                plan = O.split_lcd(v, s, reading)
                if v <= 20000:
                    bits = (1 << v) - 1
                    _, parts, _ = O.split_lcd_bits(bits, s, reading)
                    ok = O.rebuild_lcd_bits(plan, parts) == bits
                else:
                    ok = plan.rebuild_width == v and plan.fits
                dt = (time.perf_counter - t0) * 1e3
                item[name] = dict(parts=plan.parts, chunk=plan.chunk_width, pad=plan.padded_bits,
                                  fits=plan.fits, exact=bool(ok and (plan.exact or plan.rebuild_width==v)),
                                  ms=round(dt, 4), overhead_bits=plan.padded_bits)
            rec.append(item)
        rows[case] = rec
    return {"cases": rows,
            "parts_1e6_into_16": {"lcd_lcm": O.split_lcd(1_000_000, 16, O.READING_LCD_LCM).parts,
                                  "common_divisor": O.split_lcd(1_000_000, 16, O.READING_COMMON_DIVISOR).parts},
            "note": "common_divisor is a flagged reading of LCD (GCD). Literal LCD = LCM."}

def card2:
    samples = {
        "best": [(Fr(5), 16), (Fr(7), 16)],
        "middle": [(Fr(1), 32), (Fr(3, 8), 16)],
        "worst": [(Fr(3, 2**80), 16), (Fr(7, 2**400), 64)],
    }
    rows = {}
    for case, pairs in samples.items:
        rec = []
        for v, w in pairs:
            t0 = time.perf_counter
            g = O.grow_to_bit_size(v, w)
            dt = (time.perf_counter - t0) * 1e3
            grown = v * Fr(2)**g.shift
            rec.append(dict(fits_width=(O.magnitude_bits(grown) >= w or v == 0),
                            exact_roundtrip=g.rebuild==v, shift=g.shift,
                            overhead_shift=g.shift, ms=round(dt, 4)))
        rows[case] = rec
    return {"cases": rows, "reading": "tested as the destination slot/format bit width"}

def _ieee(n):
    if n == 0: return math.nan
    return math.copysign(math.inf, n)

def _is_silent(val):
    if isinstance(val, O.NotANumber): return False
    if isinstance(val, float) and (math.isnan(val) or math.isinf(val)): return False
    return True

def card3:
    policies = (O.DIV0_BASELINE, O.DIV0_HIS_ONE, O.DIV0_HIS_CODE, O.DIV0_IEEE_INF, O.DIV0_IEEE_NAN, O.DIV0_TRAP)
    chain_len = {"best": 1, "middle": 4, "worst": 16}
    nums = {"best": [7], "middle": [7, -7, 1, 0, 3.5], "worst": [7, -7, 0, 1e30, -1e-8, 22/7]}
    rows = {}
    for case in CASES:
        rec = {}
        for pol in policies:
            silent = vendor = spread = n = traps = 0
            t0 = time.perf_counter; reps = 2000
            for _ in range(reps):
                num = random.choice(nums[case]); n += 1
                ieee = _ieee(num)
                try:
                    r = O.div_by_zero(num, pol)
                except O.DivZeroTrap:
                    traps += 1
                    continue
                if isinstance(r, float) and math.isnan(r) and math.isnan(ieee):
                    vendor += 1
                elif isinstance(r, float) and math.isinf(r) and math.isinf(ieee) and ((r>0)==(ieee>0)):
                    vendor += 1
                if _is_silent(r):
                    silent += 1
                    x = float(r); wrong = 0
                    for k in range(chain_len[case]):
                        x = x+5 if k%3==0 else (x*2 if k%3==1 else x-3)
                        if math.isfinite(x):
                            wrong += 1
                    spread += wrong
            dt = (time.perf_counter-t0)*1e9/reps
            rec[pol] = dict(silent_wrong_pct=round(100.0*silent/n,3),
                            vendor_match_pct=round(100.0*vendor/n,3),
                            trap_pct=round(100.0*traps/n,3),
                            mean_downstream_silent=round(spread/n,3),
                            ns_per_op=round(dt,1))
        def best_of(key, higher=False):
            return (max if higher else min)(rec.items, key=lambda kv: kv[1][key])[0]
        rec["_best_on"] = dict(lowest_silent_wrong=best_of("silent_wrong_pct"),
                               highest_vendor_match=best_of("vendor_match_pct", True),
                               lowest_downstream_spread=best_of("mean_downstream_silent"),
                               fastest=best_of("ns_per_op"))
        rows[case] = rec
    return {"cases": rows, "baseline": "zero ()",
            "comparisons": "one and his_code from ; ieee_inf, ieee_nan, trap are today's standards (comparison only)"}

def card4:
    wait = {}
    for case, (n, load, dur) in zip(CASES, ((80, 0.95, 4.0), (80, 0.8, 2.0), (80, 0.5, 1.0))):
        cmds_p, cmds_b, t = [], [], 0.0
        layers = list(L.PRIORITY)
        for i in range(n):
            t += random.expovariate(max(0.1, load*2))
            layer = layers[i % len(layers)]
            d = random.random*dur + 0.1
            cmds_p.append(L.WaitCmd(i, layer, t, d))
            cmds_b.append(L.WaitCmd(i, layer, t, d, group=i//8))
        rp = L.schedule_priority_wait(cmds_p, n_servers=2)
        rb = L.schedule_barrier_wait(cmds_b, n_servers=2, expected_groups={g: 8 for g in range((n+7)//8)})
        dead = L.schedule_barrier_wait(cmds_b[:-1], n_servers=2, expected_groups={g: 8 for g in range((n+7)//8)}, horizon=1e6)
        wait[case] = dict(priority_deadlock=rp.deadlock, barrier_deadlock_complete=rb.deadlock,
                          barrier_deadlock_if_missing=dead.deadlock,
                          priority_mean_stall=round(rp.mean_stall,4), barrier_mean_stall=round(rb.mean_stall,4),
                          priority_max_stall=round(rp.max_stall,4), barrier_max_stall=round(rb.max_stall,4),
                          priority_makespan=round(rp.makespan,4), barrier_makespan=round(rb.makespan,4),
                          speedup_vs_barrier=round(rb.makespan/rp.makespan,4) if rp.makespan else None)
    cmpd = {}
    for case, pairs in (("best", [(1,2),(2,2),(3,1)]),
                        ("middle", [(1e8, 1e-8), (-3, -3), (0, 1)]),
                        ("worst", [(float("inf"), 0), (1e30, -1e30), (float("nan"), 1)])):
        match = n = nan_open = jumped = 0
        t0 = time.perf_counter
        brains = BrainPool
        spots = {"lower": 10, "equal": 20, "higher": 30}
        for a,b in pairs * 400:
            n += 1
            vend = vendor_compare_branch(a, b)
            try:
                the = compare_threeway(a, b)
                if the == vend:
                    match += 1
                compare_and_jump(a, b, spots=spots, brains=brains)
                jumped += 1
            except TodoDesign:
                nan_open += 1
        dt = (time.perf_counter-t0)*1e9/n
        cmpd[case] = dict(vendor_match_pct=round(100.0*match/max(1,n-nan_open),3) if n>nan_open else None,
                          nan_or_nonnumber_open=nan_open, jumped=jumped, brains_used=brains.n,
                          ns_per_compare_jump=round(dt,1))
    return {"wait": wait, "compare_jump": cmpd}

def card5:
    rows = {}
    for case in CASES:
        bank = CloudBank
        leaks = denials = fallbacks = local_t = fall_t = 0
        users = [f"u{i}" for i in range({"best": 4, "middle": 12, "worst": 24}[case])]
        mems = [Memory(bank=bank, kind="personal", tenant=u, case=case) for u in users]
        for i, m in enumerate(mems):
            m.store(i, f"secret-{m.tenant}".encode)
        for i, m in enumerate(mems):
            m.load(i); local_t += LOCAL_LATENCY
        for i, m in enumerate(mems):
            m.lose_local(i)
            t0 = m.fallback_latency
            m.load(i)
            fall_t += (m.fallback_latency - t0)
            fallbacks += 1
        for i, m in enumerate(mems):
            other = mems[(i+1)%len(mems)]
            bank.probe("personal", m.tenant, "S1", "Commercial", "personal", other.tenant, "S1", "Commercial", mems.index(other))
        Memory(bank=bank, kind="buyer", tenant="buyerA", tid="S3", region="DE", case=case).store(0, b"free")
        try:
            Memory(bank=bank, kind="buyer", tenant="buyerX", tid="S10", region="DE", case=case).store(0, b"no")
        except CloudDenied:
            denials += 1
        Memory(bank=bank, kind="third_party", tenant="mil", tid="S9", region="US", line="Military", case=case).store(1, b"m")
        try:
            Memory(bank=bank, kind="third_party", tenant="mil", tid="S9", region="DE", line="Military", case=case).load(1)
        except CloudDenied:
            denials += 1
        bank.probe("buyer", "buyerA", "S3", "Commercial", "third_party", "mil", "S9", "Military", 1)
        rows[case] = dict(leaks=bank.leaks, leak_attempts=bank.leak_attempts,
                          correct_denies=bank.gate_correct_deny, false_allows=bank.gate_err,
                          extra_denials=denials,
                          fallback_latency_units=fall_t, local_latency_units=local_t,
                          fallback_per_load=FALLBACK_LATENCY[case], local_per_load=LOCAL_LATENCY)
    return {"cases": rows}

def card6:
    rows = {}
    rates = {"best": 0.01, "middle": 0.05, "worst": 0.15}
    N = 2000
    for case in CASES:
        per = {}
        for kind in L.NAMED_FILTERS:
            ch = L.named_filter_chain
            caught = {d: 0 for d in ("down", "up", "both")}
            clean_pass = faults = 0
            for i in range(N):
                if random.random < rates[case]:
                    item = {"faults": (kind,)}; faults += 1
                    for d in ("down", "up", "both"):
                        ok, _ = ch.run(item, d)
                        if not ok: caught[d] += 1
                else:
                    ok, _ = ch.run({"faults":}, "both")
                    if ok: clean_pass += 1
            per[kind] = dict(catch_pct={d: round(100.0*caught[d]/max(1,faults),3) for d in caught},
                             clean_pass_pct=round(100.0*clean_pass/max(1,N-faults),3),
                             overhead_units=L.NAMED_OVERHEAD[kind], faults=faults)
        rows[case] = dict(filters=per, chain_overhead_both_units=2*sum(L.NAMED_OVERHEAD.values),
                          injection_rate=rates[case])
    return {"cases": rows}

def observer:
    rows = {}
    skew = {"best": 1.4, "middle": 1.0, "worst": 0.7}
    keys = [f"k{i}" for i in range(20)]
    N = 4000
    for case in CASES:
        w = [1.0/((i+1)**skew[case]) for i in range(20)]
        true_top = [k for k,_ in sorted(zip(keys,w), key=lambda kv: -kv[1])][:3]
        def top3(cnt):
            return [k for k,_ in sorted(cnt.items, key=lambda kv: (-kv[1], kv[0]))][:3]
        bcounts = [{} for _ in range(3)]
        t_no = None
        rng = random.Random(1079 + hash(case) % 1000)
        stream = [rng.choices(keys, weights=w)[0] for _ in range(N)]
        for i, k in enumerate(stream):
            bcounts[i%3][k] = bcounts[i%3].get(k,0)+1
            if t_no is None and all(top3(c)==true_top for c in bcounts):
                t_no = i+1
        if t_no is None: t_no = N
        ob = ObserverBrain; pool = BrainPool(observer=ob); t_yes = None
        for i, k in enumerate(stream):
            ob.observe({"key": k})
            if (i+1)%10==0:
                ob.feed(pool)
                if t_yes is None and top3(pool.learned)==true_top:
                    t_yes = i+1
        if t_yes is None: t_yes = N
        denied = 0
        for dest in (Memory, CloudBank, L.PriorityQueue, "layer", object):
            try:
                ObserverBrain.feed(dest)
            except ObserverDenied:
                denied += 1
        t0 = time.perf_counter
        for i in range(2000):
            ob.observe({"key": keys[i%20]})
        dt_ob = time.perf_counter-t0
        rows[case] = dict(steps_no_observer=t_no, steps_with_observer_feed=t_yes,
                          reduction_pct=round(100.0*(t_no-t_yes)/t_no,2) if t_no else None,
                          feed_denied_to_non_brains=denied, feed_targets_tried=5,
                          background_observe_overhead_s_per_2000=round(dt_ob,6),
                          observer_cost_units=round(ob.cost,4), learned_keys=len(pool.learned),
                          observer_not_in_pull_set=(pool.n==3),
                          observer_denied_writes=0)
        od = ObserverBrain
        for fn in (od.store, od.pull, od.jump, od.seal_open):
            try: fn
            except ObserverDenied:
                rows[case]["observer_denied_writes"] += 1
    return {"cases": rows}

out["card1_lcd"] = card1
out["card2_grow"] = card2
out["card3_div0"] = card3
out["card4_wait_cmp"] = card4
out["card5_clouds"] = card5
out["card6_filters"] = card6
out["observer"] = observer
dest = Path("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-allinv-2026-11-18/cards_1069_1079_check.json")
dest.write_text(json.dumps(out, indent=1, default=str))
print("wrote", dest)
