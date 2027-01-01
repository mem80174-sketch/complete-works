#!/usr/bin/env python3
"""Public-property illustrations for : the  store-feed levers
applied to CARD1 (The Path) as well as CARD2 (store-feed).

Illustration only. Not official ev(). No headline move. No card close.
Control cannot invent capacity or exceed u = 1.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_JSON = HERE / "STEP4-SIMS--2026-11-22.json"
OUT_MD = HERE / "STEP4-SIMS--2026-11-22.md"

HONESTY_FIXED = {
    "illustration_only": True,
    "official_ev": False,
    "headline_moved": False,
    "cards_remain_open": True,
    "control_cannot_invent_capacity": True,
    "u_at_most_1": True,
    "each_pass_under_100_percent": True,
    "leftovers_unchanged": {
        "path_cap": 1.167,
        "store_feed": 1.198,
        "store_feed_generous": 1.258,
        "CARD1_mid": "4.888 vs 5.000",
        "CARD1_best": "18.476 vs 21.238",
        "energy_door": "1.875 vs 2.8",
    },
}

SLOTS = 200


def clip_u(useful_per_slot: float, C: float) -> float:
    return min(useful_per_slot / C, 1.0) if C > 0 else 0.0


def run_slots(arrivals, serve_fn, C: float, start_q: float = 0.0) -> dict:
    q = start_q
    served = 0.0
    offered = 0.0
    wasted = 0.0
    for t, arr in enumerate(arrivals):
        offered += arr
        q += arr
        take, waste = serve_fn(t, q, C)
        take = min(take, q)
        q -= take
        served += take
        wasted += waste
    return {
        "offered": offered,
        "served": served,
        "useful_per_slot": served / SLOTS,
        "u": clip_u(served / SLOTS, C),
        "end_queue": q,
        "wasted": wasted,
        "C": C,
        "u_exceeds_1": clip_u(served / SLOTS, C) > 1.0 + 1e-12,
    }


def persistent(lam: float) -> list[float]:
    return [lam] * SLOTS


def bursty(high: float, low: float, period: int = 10, on: int = 5) -> list[float]:
    out = []
    for t in range(SLOTS):
        out.append(high if (t % period) < on else low)
    return out


def door_suite(name: str, C: float, lam: float) -> dict:
    """First-order plus a higher-order derate on one leftover door."""
    base_arr = persistent(lam)
    burst_arr = bursty(lam * 1.25, lam * 0.70, period=10, on=5)

    def cap_serve(_t, q, cap):
        return min(q, cap), 0.0

    baseline = run_slots(base_arr, cap_serve, C)
    burst_base = run_slots(burst_arr, cap_serve, C)

    # 1. Parallel servers/ports: N=2 real extra equal channels, split tax 0.08
    C_par = 2 * C * (1.0 - 0.08)
    parallel = run_slots(base_arr, cap_serve, C_par)
    # Honesty: official leftover already describes the current door. This is
    # "if two real ports were added" and does not move the official mark.
    parallel["C_effective_if_two_real_ports"] = C_par
    parallel["u_vs_old_C"] = min((parallel["useful_per_slot"]) / C, 1.0)  # can look >1 vs old door
    parallel["u_vs_new_C"] = clip_u(parallel["useful_per_slot"], C_par)
    parallel["note"] = (
        "If two real equal ports existed, useful can rise toward min(demand, 2C minus split tax). "
        "u versus the new combined cap is still <= 1. This is not a measured ev() close of the official leftover."
    )

    # 2. Staggering / pipelining: 4 stages, each cap C, fill 4 slots, then throughput = C
    # Persistent overload: after fill, useful stays C (same as baseline useful per slot
    # once busy). On bursty traffic, pipeline occupancy can raise average useful toward C
    # by absorbing the high slots into later stages? First-order honest model:
    # pipeline does not raise the bottleneck stage rate. Throughput = min(C, lam)
    # after fill; the first (N-1) slots deliver less (fill). So on persistent load,
    # a 4-stage pipe is slightly worse over a finite horizon (fill tax).
    N = 4

    def pipe_serve(t, q, cap):
        if t < N - 1:
            # filling: first stages occupy but exit service is not yet at cap
            # deliver a fraction t/(N-1) of cap
            return min(q, cap * (t / (N - 1)) if N > 1 else cap), 0.0
        return min(q, cap), 0.0

    pipe_persist = run_slots(base_arr, pipe_serve, C)
    pipe_burst = run_slots(burst_arr, pipe_serve, C)
    # higher-order: stall / hazard tax 6% after fill
    def pipe_ho(t, q, cap):
        frac = 1.0 if t >= N - 1 else (t / (N - 1) if N > 1 else 1.0)
        return min(q, cap * frac * (0.94 if t >= N - 1 else 1.0)), 0.0

    pipe_ho_p = run_slots(base_arr, pipe_ho, C)

    # 3. Thicker / shorter: cut insertion loss, not a new C
    # baseline delivery is already modeled as raw C. Add an insertion-loss
    # layer so baseline_with_loss < C, then thicker/shorter recover some of it.
    loss_base = 0.15
    loss_thick = 0.08
    loss_short = 0.15 * 0.5  # half length, same alpha
    loss_both = 0.08 * 0.5
    lat_base = 1.0
    lat_short = 0.5

    def loss_serve(loss):
        def fn(_t, q, cap):
            return min(q, cap * (1.0 - loss)), 0.0
        return fn

    thick = {
        "baseline_with_insertion_loss": run_slots(base_arr, loss_serve(loss_base), C),
        "thicker": run_slots(base_arr, loss_serve(loss_thick), C),
        "shorter": run_slots(base_arr, loss_serve(loss_short), C),
        "thicker_and_shorter": run_slots(base_arr, loss_serve(loss_both), C),
        "latency_ratio_shorter": lat_short / lat_base,
        "note": "Thicker or shorter can cut insertion loss and (for shorter) latency. They do not invent a new door. Useful stays <= C.",
    }

    # 4. Direct conveyor bypass: spare path C_byp = 0.40 * C, tax 0.05 of the diverted flow
    C_byp = 0.40 * C
    tax = 0.05

    def bypass_serve(_t, q, cap):
        main = min(q, cap)
        leftover = q - main
        extra = min(leftover, C_byp) * (1.0 - tax)
        return main + extra, leftover - min(leftover, C_byp)

    def no_spare(_t, q, cap):
        return min(q, cap), max(0.0, q - cap)

    bypass = run_slots(base_arr, bypass_serve, C)
    bypass_no_spare = run_slots(base_arr, no_spare, C)
    bypass["helps_vs_no_spare"] = bypass["useful_per_slot"] > bypass_no_spare["useful_per_slot"] + 1e-12
    bypass["no_spare"] = bypass_no_spare
    bypass["note"] = "A bypass helps overflow only if a real spare path exists. It does not invent C on the main door."

    # 5. Side-extender: (a) real added side C = 0.25*C  (b) buffer only B=1.0*C, no added C
    C_side = 0.25 * C

    def side_cap(_t, q, cap):
        return min(q, cap + C_side), 0.0

    side_real = run_slots(base_arr, side_cap, C)
    side_real["C_effective"] = C + C_side
    side_real["u_vs_new_C"] = clip_u(side_real["useful_per_slot"], C + C_side)
    # buffer only on persistent load vs bursty
    def buf_run(arr, B):
        q = 0.0
        served = 0.0
        offered = 0.0
        dropped = 0.0
        for arr_i in arr:
            offered += arr_i
            q += arr_i
            take = min(q, C)
            q -= take
            served += take
            if q > B:
                dropped += q - B
                q = B
        return {
            "offered": offered,
            "served": served,
            "useful_per_slot": served / SLOTS,
            "u": clip_u(served / SLOTS, C),
            "end_buffer": q,
            "dropped": dropped,
            "B": B,
        }

    side_buf_persist = {"no_buffer": buf_run(base_arr, 0.0), "B_eq_C": buf_run(base_arr, C)}
    side_buf_burst = {"no_buffer": buf_run(burst_arr, 0.0), "B_eq_C": buf_run(burst_arr, C)}
    side = {
        "real_added_side_capacity": side_real,
        "buffer_only_persistent": side_buf_persist,
        "buffer_only_bursty": side_buf_burst,
        "buffer_helps_persistent": side_buf_persist["B_eq_C"]["served"] > side_buf_persist["no_buffer"]["served"] + 1e-12,
        "buffer_helps_bursty": side_buf_burst["B_eq_C"]["served"] > side_buf_burst["no_buffer"]["served"] + 1e-12,
        "note": "A side-extender helps a persistent overload only if it is real added service capacity. As a buffer only, it helps a burst when a later drain exists, and does not raise useful under a lasting overload (u still <= 1).",
    }

    # 6. Bit tagging / indexing: cut mis-delivery, pay tag overhead
    mis0, mis1 = 0.08, 0.02
    ovh = 0.05  # 5% of C used for tags

    def tag_serve(mis, overhead):
        def fn(_t, q, cap):
            delivered = min(q, cap * (1.0 - overhead)) * (1.0 - mis)
            return delivered, min(q, cap * (1.0 - overhead)) * mis
        return fn

    tags_off = run_slots(base_arr, tag_serve(mis0, 0.0), C)
    tags_on = run_slots(base_arr, tag_serve(mis1, ovh), C)
    # higher-order: heavier tags 12% overhead, same mis cut
    tags_heavy = run_slots(base_arr, tag_serve(mis1, 0.12), C)
    tags = {
        "no_tags": tags_off,
        "tags": tags_on,
        "heavy_tags_ho": tags_heavy,
        "helps": tags_on["useful_per_slot"] > tags_off["useful_per_slot"] + 1e-12,
        "heavy_helps": tags_heavy["useful_per_slot"] > tags_off["useful_per_slot"] + 1e-12,
        "note": "Tags can raise useful delivered by cutting mis-routes, after a capacity overhead. If the overhead is larger than the error saving, tags can hurt.",
    }

    # 7. Prefetch / wake-ahead on bursty demand
    # Predict next-slot demand with hit_rate; prefetch min(slack, predicted) into a small hold.
    def prefetch_run(arr, hit_rate: float, degree: float):
        q = 0.0
        hold = 0.0
        served = 0.0
        wasted = 0.0
        offered = 0.0
        for t, arr_i in enumerate(arr):
            offered += arr_i
            # wake-ahead from hold first
            use_hold = min(hold, arr_i)
            hold -= use_hold
            immediate = arr_i - use_hold
            q += immediate
            take = min(q, C)
            q -= take
            served += take + use_hold
            # if use_hold was already offered, don't double-count offered
            # prefetch into hold using leftover cap, if the next slot is correctly predicted
            slack = max(0.0, C - take)
            will_need = arr[t + 1] if t + 1 < len(arr) else 0.0
            if slack > 0 and will_need > 0:
                want = min(slack, degree * C, will_need)
                if hit_rate >= 1.0 or (hit_rate > 0 and (t % 10) / 10.0 < hit_rate):
                    hold += want
                    # prefetch consumes slack this slot (already not used for useful
                    # this slot). On a miss we would waste it:
                else:
                    wasted += want  # miss: capacity spent waking the wrong thing
        return {
            "offered": offered,
            "served": served,
            "useful_per_slot": served / SLOTS,
            "u": clip_u(served / SLOTS, C),
            "end_queue": q,
            "end_hold": hold,
            "wasted_miss": wasted,
            "hit_rate": hit_rate,
        }

    pre_off = run_slots(burst_arr, cap_serve, C)
    pre_good = prefetch_run(burst_arr, 0.80, 0.30)
    pre_bad = prefetch_run(burst_arr, 0.20, 0.30)
    # Under-capacity bursty trace (mean < C) so low slots actually have slack.
    under_arr = bursty(1.10, 0.50, period=10, on=5)  # mean 0.80
    pre_under_off = run_slots(under_arr, cap_serve, C)
    pre_under_good = prefetch_run(under_arr, 0.80, 0.30)
    pre_under_bad = prefetch_run(under_arr, 0.20, 0.30)
    prefetch = {
        "no_prefetch_bursty": pre_off,
        "prefetch_hit80": pre_good,
        "prefetch_hit20": pre_bad,
        "good_helps": pre_good["useful_per_slot"] > pre_off["useful_per_slot"] + 1e-12,
        "bad_helps": pre_bad["useful_per_slot"] > pre_off["useful_per_slot"] + 1e-12,
        "underload_bursty_no_prefetch": pre_under_off,
        "underload_prefetch_hit80": pre_under_good,
        "underload_prefetch_hit20": pre_under_bad,
        "underload_good_helps": pre_under_good["useful_per_slot"] > pre_under_off["useful_per_slot"] + 1e-12,
        "underload_bad_helps": pre_under_bad["useful_per_slot"] > pre_under_off["useful_per_slot"] + 1e-12,
        "note": "When mean demand already exceeds C, low slots are eaten by the backlog and there is no slack to prefetch into, so prefetch does not raise useful (already u=1). When mean demand is below C and arrivals are bursty, prefetch can fill idle slots if the prediction is right, and can waste service if it is wrong. It cannot exceed C.",
    }

    # 8. Banked many-windows: 4 banks of C/4. Balanced vs imbalanced arrivals.
    n_banks = 4
    c_bank = C / n_banks

    def banks_run(share, conflict_tax=0.0):
        # share = list of 4 fractions of arrival
        qs = [0.0] * n_banks
        served = 0.0
        offered = 0.0
        for _ in range(SLOTS):
            for i, sh in enumerate(share):
                inc = lam * sh
                offered += inc
                qs[i] += inc
                cap_i = c_bank * (1.0 - conflict_tax)
                take = min(qs[i], cap_i)
                qs[i] -= take
                served += take
        return {
            "offered": offered,
            "served": served,
            "useful_per_slot": served / SLOTS,
            "u": clip_u(served / SLOTS, C),
            "end_queues": qs,
            "share": share,
            "conflict_tax": conflict_tax,
        }

    even = [0.25] * 4
    uneven = [0.55, 0.25, 0.15, 0.05]
    banks = {
        "one_window_baseline": baseline,
        "four_banks_balanced": banks_run(even, 0.0),
        "four_banks_imbalanced": banks_run(uneven, 0.0),
        "four_banks_imbalanced_plus_conflict_ho": banks_run(uneven, 0.10),
        "note": "Banking four windows at C/4 does not invent capacity beyond C. When load is balanced it matches the one-window cap. Imbalance leaves some windows idle while another overflows. Conflicts add a further tax.",
    }

    # helpers vs baseline useful
    def helps(res, base=baseline):
        return res["useful_per_slot"] > base["useful_per_slot"] + 1e-12

    out = {
        "door": name,
        "C": C,
        "lambda_persistent": lam,
        "baseline_persistent": baseline,
        "baseline_bursty": burst_base,
        "parallel_ports_if_two_real": parallel,
        "pipeline_persistent": pipe_persist,
        "pipeline_bursty": pipe_burst,
        "pipeline_higher_order_stall": pipe_ho_p,
        "thicker_shorter": thick,
        "bypass": bypass,
        "side_extender": side,
        "tagging": tags,
        "prefetch": prefetch,
        "banked_windows": banks,
        "helps_vs_persistent_baseline": {
            "parallel_ports_if_two_real": helps(parallel),
            "pipeline_persistent": helps(pipe_persist),
            "thicker": helps(thick["thicker"], thick["baseline_with_insertion_loss"]),
            "shorter": helps(thick["shorter"], thick["baseline_with_insertion_loss"]),
            "thicker_and_shorter": helps(thick["thicker_and_shorter"], thick["baseline_with_insertion_loss"]),
            "bypass_with_spare": helps(bypass),
            "bypass_no_spare": helps(bypass_no_spare),
            "side_extender_real_added_C": helps(side_real),
            "side_extender_buffer_only_persistent": side["buffer_helps_persistent"],
            "tags": tags["helps"],
            "heavy_tags_ho": tags["heavy_helps"],
        },
        "helps_vs_bursty_baseline": {
            "pipeline_bursty": pipe_burst["useful_per_slot"] > burst_base["useful_per_slot"] + 1e-12,
            "side_extender_buffer_only_bursty": side["buffer_helps_bursty"],
            "prefetch_hit80": prefetch["good_helps"],
            "prefetch_hit20": prefetch["bad_helps"],
            "underload_prefetch_hit80": prefetch["underload_good_helps"],
            "underload_prefetch_hit20": prefetch["underload_bad_helps"],
        },
    }
    return out


def coupled(C_feed: float, C_path: float, lam: float) -> dict:
    """Store-feed then path, series. Useful is what exits the path.

    A lever on one door helps the system only if that door was limiting
    and the other door can accept the extra flow.
    """
    def series2(C_f, C_p, arrivals):
        qf, qp = 0.0, 0.0
        served = 0.0
        offered = 0.0
        for arr in arrivals:
            offered += arr
            qf += arr
            take_f = min(qf, C_f)
            qf -= take_f
            qp += take_f
            take_p = min(qp, C_p)
            qp -= take_p
            served += take_p
        return {
            "offered": offered,
            "served": served,
            "useful_per_slot": served / SLOTS,
            "u_feed": clip_u((offered - qf) / SLOTS, C_f),
            "u_path": clip_u(served / SLOTS, C_p),
            "end_feed_q": qf,
            "end_path_q": qp,
            "C_feed": C_f,
            "C_path": C_p,
        }

    arr = persistent(lam)
    base = series2(C_feed, C_path, arr)
    # widen feed only (two real feed ports)
    feed_only = series2(2 * C_feed * 0.92, C_path, arr)
    # widen path only
    path_only = series2(C_feed, 2 * C_path * 0.92, arr)
    # widen both
    both = series2(2 * C_feed * 0.92, 2 * C_path * 0.92, arr)
    # bypass on path only (path C stays, plus 0.40 spare)
    # modeled as C_path_eff = C_path + 0.40*C_path*0.95
    path_byp = series2(C_feed, C_path + 0.40 * C_path * 0.95, arr)
    # thicker/shorter on path only (cut 15% path loss)
    # baseline with path loss 15%
    base_loss = series2(C_feed, C_path * 0.85, arr)
    path_short = series2(C_feed, C_path * 0.96, arr)  # both thicker+shorter leftover loss ~4%

    def h(a, b):
        return a["useful_per_slot"] > b["useful_per_slot"] + 1e-12

    return {
        "lambda": lam,
        "baseline_no_extra_loss": base,
        "widen_feed_only": feed_only,
        "widen_path_only": path_only,
        "widen_both": both,
        "path_bypass_spare": path_byp,
        "baseline_path_insertion_loss_15pct": base_loss,
        "path_thicker_shorter_loss_4pct": path_short,
        "helps": {
            "widen_feed_only_vs_base": h(feed_only, base),
            "widen_path_only_vs_base": h(path_only, base),
            "widen_both_vs_base": h(both, base),
            "path_bypass_vs_base": h(path_byp, base),
            "path_thicker_shorter_vs_loss_base": h(path_short, base_loss),
        },
        "note": (
            "In series, useful is limited by the tighter door. Widening only the already-looser door does not raise exit useful. "
            "Widening both, or cutting loss on the tight hop, can raise useful, still with each door u <= 1, and this is not an official ev() close."
        ),
    }


def rnd(x, n=6):
    if isinstance(x, float):
        return round(x, n)
    if isinstance(x, dict):
        return {k: rnd(v, n) for k, v in x.items()}
    if isinstance(x, list):
        return [rnd(v, n) for v in x]
    return x


def main() -> None:
    path = door_suite("CARD1_path", C=1.0, lam=1.15)
    feed = door_suite("CARD2_store_feed", C=1.0, lam=1.20)
    hook = coupled(C_feed=1.0, C_path=1.0, lam=1.20)
    doc = {
        "title": "Public-property illustrations for  ( levers on CARD1 and CARD2)",
        "as_of_PT": " | America/Los_Angeles",
        "honesty": HONESTY_FIXED,
        "inventorship": "100% the project. review is not a co-inventor.",
        "": "Use this one card1 also",
        "_on_masters_at_log_time": False,
        "CARD1_path": rnd(path),
        "CARD2_store_feed": rnd(feed),
        "coupled_store_feed_into_path": rnd(hook),
    }
    OUT_JSON.write_text(json.dumps(doc, indent=2) + "\n")
    OUT_JSON.chmod(0o600)

    def ups(res):
        return f"useful/slot {res['useful_per_slot']:.4f}, u={res['u']:.4f}, end_q={res.get('end_queue', res.get('end_buffer', 'n/a'))}"

    md = []
    md.append("# Public-property illustrations —  (store-feed levers on CARD1 and CARD2)")
    md.append("")
    md.append("Illustration only. Not official ev(). No headline moved. CARD1 and CARD2 stay open.")
    md.append(" verbatim: \"Use this one card1 also\". Apply the  store-feed levers to The Path as well, not only to CARD2.")
    md.append(" was not present on the words master at log time; no  verbatim is invented here.")
    md.append("100% the project. review is not a co-inventor. Nothing filed.")
    md.append("")
    md.append("Leftovers unchanged: path cap 1.167; store-feed 1.198 / generous 1.258; CARD1 mid 4.888 vs 5.000; CARD1 best 18.476 vs 21.238; energy door 1.875 vs 2.8.")
    md.append("")
    md.append("Setup: each door is normalized to C=1. Path persistent demand λ=1.15. Store-feed persistent demand λ=1.20. Horizon 200 slots. Bursty trace alternates 5 high / 5 low slots. u = useful_per_slot / C, capped at 1 versus the modeled cap.")
    md.append("")

    for title, suite, lam in (
        ("CARD1 — The Path (C=1, λ=1.15)", path, 1.15),
        ("CARD2 — store-feed door (C=1, λ=1.20)", feed, 1.20),
    ):
        md.append(f"## {title}")
        md.append("")
        b = suite["baseline_persistent"]
        bb = suite["baseline_bursty"]
        md.append(f"- Baseline persistent: {ups(b)}.")
        md.append(f"- Baseline bursty: {ups(bb)}.")
        p = suite["parallel_ports_if_two_real"]
        md.append(
            f"- Parallel servers/ports (if two real ports, 8% split tax): useful/slot {p['useful_per_slot']:.4f}, "
            f"u vs new combined cap={p['u_vs_new_C']:.4f}, u vs old single-door C={p['u_vs_old_C']:.4f}. "
            f"Helps vs baseline useful: {suite['helps_vs_persistent_baseline']['parallel_ports_if_two_real']}. {p['note']}"
        )
        md.append(
            f"- Pipeline/stagger 4 stages, persistent: {ups(suite['pipeline_persistent'])}, helps={suite['helps_vs_persistent_baseline']['pipeline_persistent']}. "
            f"Bursty: {ups(suite['pipeline_bursty'])}, helps vs bursty baseline={suite['helps_vs_bursty_baseline']['pipeline_bursty']}. "
            f"Higher-order stall tax: {ups(suite['pipeline_higher_order_stall'])}. A pipeline does not raise the bottleneck stage rate; fill and stalls can lower a finite-horizon mean."
        )
        th = suite["thicker_shorter"]
        md.append(
            f"- Insertion-loss baseline (15%): {ups(th['baseline_with_insertion_loss'])}. "
            f"Thicker (8%): {ups(th['thicker'])}, helps={suite['helps_vs_persistent_baseline']['thicker']}. "
            f"Shorter (half length): {ups(th['shorter'])}, helps={suite['helps_vs_persistent_baseline']['shorter']}, latency ratio={th['latency_ratio_shorter']:.2f}. "
            f"Thicker and shorter: {ups(th['thicker_and_shorter'])}, helps={suite['helps_vs_persistent_baseline']['thicker_and_shorter']}. {th['note']}"
        )
        by = suite["bypass"]
        md.append(
            f"- Direct conveyor bypass with a real spare (0.40 C, 5% tax): {ups(by)}, helps={suite['helps_vs_persistent_baseline']['bypass_with_spare']}. "
            f"No spare: {ups(by['no_spare'])}, helps={suite['helps_vs_persistent_baseline']['bypass_no_spare']}. {by['note']}"
        )
        side = suite["side_extender"]
        sr = side["real_added_side_capacity"]
        md.append(
            f"- Side-extender as real added C=0.25: useful/slot {sr['useful_per_slot']:.4f}, u vs old C={sr['u']:.4f}, u vs new C={sr['u_vs_new_C']:.4f}, helps={suite['helps_vs_persistent_baseline']['side_extender_real_added_C']}. "
            f"Buffer-only persistent: no buffer served {side['buffer_only_persistent']['no_buffer']['served']:.1f}, B=C served {side['buffer_only_persistent']['B_eq_C']['served']:.1f}, helps={side['buffer_helps_persistent']}. "
            f"Buffer-only bursty: no buffer {side['buffer_only_bursty']['no_buffer']['served']:.1f}, B=C {side['buffer_only_bursty']['B_eq_C']['served']:.1f}, helps={side['buffer_helps_bursty']}. {side['note']}"
        )
        tg = suite["tagging"]
        md.append(
            f"- Tags off (8% mis-delivery): {ups(tg['no_tags'])}. Tags on (2% mis, 5% overhead): {ups(tg['tags'])}, helps={tg['helps']}. "
            f"Heavy tags (12% overhead, higher-order): {ups(tg['heavy_tags_ho'])}, helps={tg['heavy_helps']}. {tg['note']}"
        )
        pr = suite["prefetch"]
        md.append(
            f"- Overload bursty (mean > C): no prefetch {ups(pr['no_prefetch_bursty'])}; hit 80% useful/slot {pr['prefetch_hit80']['useful_per_slot']:.4f} helps={pr['good_helps']}; hit 20% useful/slot {pr['prefetch_hit20']['useful_per_slot']:.4f} helps={pr['bad_helps']}. "
            f"Underload bursty (mean 0.80 < C): no prefetch useful/slot {pr['underload_bursty_no_prefetch']['useful_per_slot']:.4f}; hit 80% {pr['underload_prefetch_hit80']['useful_per_slot']:.4f} helps={pr['underload_good_helps']}; hit 20% {pr['underload_prefetch_hit20']['useful_per_slot']:.4f} waste={pr['underload_prefetch_hit20']['wasted_miss']:.2f} helps={pr['underload_bad_helps']}. {pr['note']}"
        )
        bk = suite["banked_windows"]
        md.append(
            f"- One window: {ups(bk['one_window_baseline'])}. Four balanced banks: {ups(bk['four_banks_balanced'])}. "
            f"Four imbalanced banks (55/25/15/5): {ups(bk['four_banks_imbalanced'])}. "
            f"Imbalance plus 10% conflict tax: {ups(bk['four_banks_imbalanced_plus_conflict_ho'])}. {bk['note']}"
        )
        md.append("")

    md.append("## Coupled store-feed into path (series, λ=1.20, each door C=1)")
    md.append("")
    h = hook
    md.append(f"- Baseline: useful/slot {h['baseline_no_extra_loss']['useful_per_slot']:.4f}, u_feed={h['baseline_no_extra_loss']['u_feed']:.4f}, u_path={h['baseline_no_extra_loss']['u_path']:.4f}.")
    md.append(f"- Widen feed only (two real feed ports): useful/slot {h['widen_feed_only']['useful_per_slot']:.4f}, helps={h['helps']['widen_feed_only_vs_base']}.")
    md.append(f"- Widen path only (two real path ports): useful/slot {h['widen_path_only']['useful_per_slot']:.4f}, helps={h['helps']['widen_path_only_vs_base']}.")
    md.append(f"- Widen both: useful/slot {h['widen_both']['useful_per_slot']:.4f}, helps={h['helps']['widen_both_vs_base']}.")
    md.append(f"- Path bypass spare only: useful/slot {h['path_bypass_spare']['useful_per_slot']:.4f}, helps={h['helps']['path_bypass_vs_base']}.")
    md.append(
        f"- Path insertion-loss 15% baseline: useful/slot {h['baseline_path_insertion_loss_15pct']['useful_per_slot']:.4f}. "
        f"Thicker+shorter path (4% loss): useful/slot {h['path_thicker_shorter_loss_4pct']['useful_per_slot']:.4f}, helps={h['helps']['path_thicker_shorter_vs_loss_base']}."
    )
    md.append("")
    md.append(h["note"])
    md.append("")
    md.append("These illustrations do not move leftover marks and are not ev().")
    OUT_MD.write_text("\n".join(md) + "\n")
    OUT_MD.chmod(0o600)
    print("WROTE", OUT_JSON, OUT_MD)
    print("PATH baseline", path["baseline_persistent"]["useful_per_slot"], "FEED", feed["baseline_persistent"]["useful_per_slot"])
    print("PATH helps", path["helps_vs_persistent_baseline"], path["helps_vs_bursty_baseline"])
    print("FEED helps", feed["helps_vs_persistent_baseline"], feed["helps_vs_bursty_baseline"])
    print("COUPLED", hook["helps"], "base", hook["baseline_no_extra_loss"]["useful_per_slot"], "both", hook["widen_both"]["useful_per_slot"])


if __name__ == "__main__":
    main()
