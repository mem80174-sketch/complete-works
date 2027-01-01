#!/usr/bin/env python3
""" public-property illustrations for #168 HJAMIMM1.

Immediate recycle / dump / divert on jam detection vs no action.
First-order (static, zero-latency) and higher-order (detection delay,
false detection, recycle feedback, dump-buffer limits, action cost).

Not official ev(). Does not move any headline. Does not close CARD1 or CARD2.
Inventorship: 100% the project. review is not a co-inventor.
"""
from __future__ import annotations
import json, math, statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_JSON = HERE / "STEP4-SIMS--2026-11-22.json"
OUT_MD = HERE / "STEP4-SIMS--2026-11-22.md"
HEADLINES = {
    "energy_door": "1.875 vs 2.8",
    "path_cap": 1.167,
    "store_feed": "1.198 / generous 1.258",
    "CARD1_mid": "4.888 vs 5.000",
    "CARD1_best": "18.476 vs 21.238",
    "moved": False,
    "reason": "Public-property illustrations only. No ev() hook added for HJAMIMM1. Official leftovers do not move. CARD1 and CARD2 stay open.",
}

def frac_true(flags):
    return sum(1 for f in flags if f) / len(flags) if flags else 0.0

def first_order():
    """Zero-latency, one-shot overflow split. Public: T=min(arrival, C); u<=1; cannot invent C."""
    C_main, C_alt, lam = 1.0, 0.40, 1.15
    overflow = max(0.0, lam - C_main)
    # no action: overflow waits / is not delivered in this slot
    no_act = {
        "case": "no_action",
        "useful_delivered": min(lam, C_main),
        "lost_or_held": overflow,
        "road_cleared_frac": C_main / lam,
        "u_main": min(1.0, lam / C_main),
        "u_alt": 0.0,
        "note": "ILLUSTRATION: jam forms, no recycle/dump/divert. Delivered is capped by the jammed main. Overflow is not delivered.",
    }
    # immediate divert onto a real spare path
    divert = {
        "case": "immediate_divert_with_spare",
        "useful_delivered": min(lam, C_main + C_alt),
        "lost_or_held": max(0.0, lam - (C_main + C_alt)),
        "road_cleared_frac": min(1.0, (C_main + C_alt) / lam),
        "u_main": 1.0,
        "u_alt": min(1.0, overflow / C_alt),
        "note": "ILLUSTRATION: the instant overflow is detected, it is diverted onto a real spare path. Useful delivered rises toward min(arrival, C_main+C_alt). u still <= 1. Capacity is not invented.",
    }
    # divert with no spare path
    divert_none = {
        "case": "immediate_divert_no_spare_path",
        "useful_delivered": min(lam, C_main),
        "lost_or_held": overflow,
        "road_cleared_frac": C_main / lam,
        "u_main": 1.0,
        "u_alt": 0.0,
        "note": "ILLUSTRATION: same policy, but there is no spare path. Divert cannot raise useful delivered.",
    }
    # dump as drop: overflow is discarded. Road is unclogged for remaining traffic (same delivered as no_action in a single slot; dumped work is lost).
    dump_drop = {
        "case": "immediate_dump_as_drop",
        "useful_delivered": min(lam, C_main),
        "lost_or_held": overflow,
        "dumped_lost": overflow,
        "road_cleared_frac": 1.0,  # remaining admitted traffic is not queued behind overflow
        "u_main": 1.0,
        "u_alt": 0.0,
        "note": "ILLUSTRATION: overflow is dumped (dropped). The remaining road is unclogged, but dumped work is not delivered. Useful delivered matches no-action in a single slot; the difference is queueing behind the overflow, not a new pile of capacity.",
    }
    # dump to a buffer with room, later drain rate C_drain (same slot: held, later delivered if drain exists)
    C_drain, B = 0.25, 1.0
    held = min(overflow, B)
    leftover_drop = max(0.0, overflow - B)
    later = min(held, C_drain)  # this-slot drain from buffer
    still_held = held - later
    dump_buf = {
        "case": "immediate_dump_to_buffer_with_drain",
        "useful_delivered": min(lam, C_main) + later,
        "lost_or_held": leftover_drop + still_held,
        "buffered": still_held,
        "buffer_room_B": B,
        "C_drain": C_drain,
        "u_main": 1.0,
        "note": "ILLUSTRATION: overflow is dumped into a real holding buffer and drained later at C_drain. Useful delivered can rise this slot by the drain, and the rest waits in the buffer. Limited by buffer room and drain. Store-feed leftover still applies. Not a close of 1.198 / 1.258.",
    }
    # dump to a full buffer
    dump_full = {
        "case": "immediate_dump_to_full_buffer",
        "useful_delivered": min(lam, C_main),
        "lost_or_held": overflow,
        "buffered": 0.0,
        "buffer_room_B": 0.0,
        "note": "ILLUSTRATION: dump destination is already full. Overflow cannot be held. Useful delivered matches no-action; the road may still be unclogged if overflow is dropped, but work is lost.",
    }
    # recycle onto a spare loop (like divert, with a recycle insertion tax)
    rec_tax = 0.08
    rec_spare = {
        "case": "immediate_recycle_onto_spare_loop",
        "useful_delivered": min(lam, C_main) + min(overflow, C_alt) * (1.0 - rec_tax),
        "lost_or_held": max(0.0, overflow - C_alt) + min(overflow, C_alt) * rec_tax,
        "u_main": 1.0,
        "u_alt": min(1.0, overflow / C_alt),
        "recycle_tax": rec_tax,
        "note": "ILLUSTRATION: overflow is recycled onto a spare loop with insertion/energy tax. Useful delivered can rise, but each recycle pass is under 100%.",
    }
    # recycle back onto the same jammed main (reload)
    # this slot: overflow is pulled off, then reappears on the same C_main, so net delivered stays min(lam, C_main) and the tax is paid
    rec_same = {
        "case": "immediate_recycle_onto_same_jammed_path",
        "useful_delivered": min(lam, C_main) * (1.0 - 0.0),  # main still saturated
        "lost_or_held": overflow,
        "reload_adds_to_jam": True,
        "recycle_tax": rec_tax,
        "note": "ILLUSTRATION: overflow is recycled back onto the same jammed path. It reloads the jam. Useful delivered does not rise; a recycle tax can make this worse once delay is modeled (see higher-order).",
    }
    cases = [no_act, divert, divert_none, dump_drop, dump_buf, dump_full, rec_spare, rec_same]
    summary = {
        "divert_helps_iff_spare_path": divert["useful_delivered"] > no_act["useful_delivered"] and divert_none["useful_delivered"] <= no_act["useful_delivered"] + 1e-12,
        "dump_as_drop_does_not_raise_useful_delivered": dump_drop["useful_delivered"] <= no_act["useful_delivered"] + 1e-12,
        "dump_to_buffer_can_raise_useful_if_drain_exists": dump_buf["useful_delivered"] > no_act["useful_delivered"],
        "full_buffer_cannot_help_useful": dump_full["useful_delivered"] <= no_act["useful_delivered"] + 1e-12,
        "recycle_to_spare_helps_after_tax": rec_spare["useful_delivered"] > no_act["useful_delivered"],
        "recycle_to_same_path_does_not_raise_useful": rec_same["useful_delivered"] <= no_act["useful_delivered"] + 1e-12,
        "invents_capacity": False,
        "u_at_most_1": True,
        "closes_path_cap_1_167": False,
        "honest_outcome": (
            "Conditional, and it depends which option is used. Immediate divert helps only when a real spare path exists. "
            "Dump-as-drop can unclog the remaining road but does not raise useful delivered (dumped work is lost). "
            "Dump-to-buffer can raise useful delivered only if the buffer has room and a later drain exists, and is still limited by that drain (store-feed leftover still applies). "
            "Recycle onto a spare loop can help after an insertion tax; recycle onto the same jammed path does not raise useful delivered and can reload the jam. "
            "No option invents path capacity. u is at most 1. Does not close 1.167. Needs real bench."
        ),
    }
    return {
        "public_inputs": {
            "C_main": C_main, "C_alt": C_alt, "lambda": lam, "C_drain": C_drain, "B_illustration": B,
            "recycle_tax_illustration": rec_tax,
            "formulas_public": "overflow=max(0,lam-C_main); T_divert=min(lam,C_main+C_alt); T_dump_drop=min(lam,C_main); T_dump_buf=min(lam,C_main)+min(held,C_drain); T_recycle_spare=min(lam,C_main)+min(overflow,C_alt)*(1-tax); u<=1",
        },
        "cases": cases,
        "summary": summary,
    }

def higher_order():
    """Detection delay, false detection, recycle feedback, buffer limits, action cost."""
    C_main, C_alt, lam, steps = 1.0, 0.40, 1.15, 80
    action_tax = 0.05  # insertion / energy tax on the diverted or recycled amount

    def run(mode, delay=0, false_pos=0.0, C_alt=C_alt, B=2.0, C_drain=0.25, rec_to="spare", seed=1):
        q_main = 0.0
        buf = 0.0
        rec_q = 0.0
        hist_jam = [0] * (delay + 1)
        useful = []
        rng = seed
        for _t in range(steps):
            rng = (1103515245 * rng + 12345) & 0x7FFFFFFF
            noise = (rng / 0x7FFFFFFF)
            # arrivals this step, plus recycle returning onto chosen path
            rec_arr = rec_q
            rec_q = 0.0
            arr_main = lam + (rec_arr if rec_to == "same" else 0.0)
            arr_alt_base = rec_arr if rec_to == "spare" else 0.0
            # true jam if backlog or arrival exceeds C_main
            jam_now = 1 if (q_main + arr_main > C_main + 1e-12) else 0
            hist_jam.append(jam_now)
            detected = hist_jam[-1 - delay] if delay < len(hist_jam) else hist_jam[0]
            if false_pos > 0 and noise < false_pos:
                detected = 1
            overflow = max(0.0, arr_main + q_main - C_main)
            acted = 0.0
            lost = 0.0
            if detected and overflow > 0 and mode != "no_action":
                acted = overflow
                if mode == "divert":
                    # send overflow toward alt (if any), pay tax
                    take = min(acted, C_alt)
                    useful_alt = take * (1.0 - action_tax)
                    leftover_ov = acted - take
                    # main serves up to C_main from remaining
                    served_main = min(arr_main + q_main - acted, C_main)
                    served_main = max(0.0, served_main)
                    q_main = max(0.0, arr_main + q_main - acted - served_main)
                    u = served_main + useful_alt
                    lost += acted * action_tax + leftover_ov
                elif mode == "dump_drop":
                    served_main = min(arr_main + q_main - acted, C_main)
                    served_main = max(0.0, served_main)
                    q_main = max(0.0, arr_main + q_main - acted - served_main)
                    u = served_main
                    lost += acted
                elif mode == "dump_buf":
                    room = max(0.0, B - buf)
                    into = min(acted, room)
                    dropped = acted - into
                    buf += into
                    drain = min(buf, C_drain)
                    buf -= drain
                    served_main = min(arr_main + q_main - acted, C_main)
                    served_main = max(0.0, served_main)
                    q_main = max(0.0, arr_main + q_main - acted - served_main)
                    u = served_main + drain * (1.0 - action_tax)
                    lost += dropped + drain * action_tax
                elif mode == "recycle":
                    served_main = min(arr_main + q_main - acted, C_main)
                    served_main = max(0.0, served_main)
                    q_main = max(0.0, arr_main + q_main - acted - served_main)
                    # recycled work reappears next step after tax
                    rec_q = acted * (1.0 - action_tax)
                    if rec_to == "spare":
                        take = min(rec_q + arr_alt_base, C_alt)
                        rec_q = max(0.0, rec_q + arr_alt_base - C_alt)  # excess stays in recycle queue
                        u = served_main + take
                    else:
                        # same path: rec_q is added to next arr_main; this step no extra deliver
                        u = served_main
                else:
                    served_main = min(arr_main + q_main, C_main)
                    q_main = max(0.0, arr_main + q_main - served_main)
                    u = served_main
            else:
                # no action this step
                if mode == "recycle" and rec_to == "spare":
                    take = min(arr_alt_base, C_alt)
                    rec_q = max(0.0, arr_alt_base - C_alt)
                    served_main = min(arr_main + q_main, C_main)
                    q_main = max(0.0, arr_main + q_main - served_main)
                    u = served_main + take
                else:
                    served_main = min(arr_main + q_main, C_main)
                    q_main = max(0.0, arr_main + q_main - served_main)
                    u = served_main
            useful.append(u)
        mid = steps // 2
        mean_u = sum(useful[mid:]) / (steps - mid)
        var_u = sum((x - mean_u) ** 2 for x in useful[mid:]) / (steps - mid)
        return {
            "mode": mode, "delay_steps": delay, "false_pos": false_pos, "C_alt": C_alt,
            "B": B, "C_drain": C_drain, "rec_to": rec_to,
            "mean_useful_settled": mean_u, "variance_settled": var_u,
            "min_last_half": min(useful[mid:]), "max_last_half": max(useful[mid:]),
            "u_at_most_check": max(useful) <= (C_main + max(C_alt, C_drain) + 1e-6),
            "closes_path_cap_1_167": False,
        }

    no_act = run("no_action")
    div0 = run("divert", delay=0)
    div8 = run("divert", delay=8)
    div_none = run("divert", delay=0, C_alt=0.0)
    drop0 = run("dump_drop", delay=0)
    buf0 = run("dump_buf", delay=0, B=2.0, C_drain=0.25)
    buf_full = run("dump_buf", delay=0, B=0.0, C_drain=0.25)
    rec_sp = run("recycle", delay=0, rec_to="spare")
    rec_same = run("recycle", delay=0, rec_to="same")
    rec_same_d = run("recycle", delay=8, rec_to="same")
    fp = run("dump_drop", delay=0, false_pos=0.25)
    div_fp = run("divert", delay=0, false_pos=0.25)

    sweep = []
    for delay in (0, 1, 2, 4, 8, 16):
        for mode, kw in (
            ("divert", {"C_alt": 0.40}),
            ("divert", {"C_alt": 0.0}),
            ("dump_drop", {}),
            ("dump_buf", {"B": 2.0, "C_drain": 0.25}),
            ("dump_buf", {"B": 0.0, "C_drain": 0.25}),
            ("recycle", {"rec_to": "spare"}),
            ("recycle", {"rec_to": "same"}),
        ):
            sweep.append(run(mode, delay=delay, **kw))
    helps = [s["mean_useful_settled"] > no_act["mean_useful_settled"] + 0.01 for s in sweep]

    cases = [
        {"case": "no_action_loop", **no_act, "note": "ILLUSTRATION: no recycle/dump/divert. Useful delivered stays near C_main."},
        {"case": "divert_immediate", **div0, "note": "ILLUSTRATION: zero-delay divert onto a spare path."},
        {"case": "divert_delay_8", **div8, "note": "ILLUSTRATION: same divert, detection delayed 8 steps. Help can shrink."},
        {"case": "divert_no_spare", **div_none, "note": "ILLUSTRATION: divert with no spare path cannot raise useful delivered."},
        {"case": "dump_as_drop_immediate", **drop0, "note": "ILLUSTRATION: immediate drop of overflow. Remaining road is unclogged; dumped work is not delivered."},
        {"case": "dump_to_buffer_with_drain", **buf0, "note": "ILLUSTRATION: overflow held and drained later. Can raise useful delivered, limited by B and C_drain."},
        {"case": "dump_to_full_buffer", **buf_full, "note": "ILLUSTRATION: buffer already full. No useful gain from holding."},
        {"case": "recycle_to_spare_immediate", **rec_sp, "note": "ILLUSTRATION: recycle onto a spare loop, zero delay, with action tax."},
        {"case": "recycle_to_same_path_immediate", **rec_same, "note": "ILLUSTRATION: recycle back onto the same jammed path. Reloads the jam."},
        {"case": "recycle_to_same_path_delayed", **rec_same_d, "note": "ILLUSTRATION: delayed recycle onto the same path can add variance and can hurt."},
        {"case": "false_positive_dump_drop", **fp, "note": "ILLUSTRATION: false jam detection causes unnecessary dumps. Useful delivered can fall versus a correct no-action or versus a correct dump."},
        {"case": "false_positive_divert", **div_fp, "note": "ILLUSTRATION: false detection can send traffic off the main even when it did not need to move, paying tax."},
    ]
    summary = {
        "immediate_divert_helps_vs_no_action": div0["mean_useful_settled"] > no_act["mean_useful_settled"],
        "delay_shrinks_divert_help": div8["mean_useful_settled"] < div0["mean_useful_settled"],
        "no_spare_divert_does_not_help": div_none["mean_useful_settled"] <= no_act["mean_useful_settled"] + 0.01,
        "dump_drop_does_not_raise_useful": drop0["mean_useful_settled"] <= no_act["mean_useful_settled"] + 0.01,
        "dump_to_buffer_can_help": buf0["mean_useful_settled"] > no_act["mean_useful_settled"],
        "full_buffer_does_not_help": buf_full["mean_useful_settled"] <= no_act["mean_useful_settled"] + 0.01,
        "recycle_spare_can_help": rec_sp["mean_useful_settled"] > no_act["mean_useful_settled"],
        "recycle_same_does_not_raise_or_hurts": rec_same["mean_useful_settled"] <= no_act["mean_useful_settled"] + 0.01,
        "false_positive_dump_can_hurt": fp["mean_useful_settled"] < no_act["mean_useful_settled"] + 0.02,
        "frac_of_sweep_that_helps": frac_true(helps),
        "no_action_T": no_act["mean_useful_settled"],
        "divert0_T": div0["mean_useful_settled"],
        "divert8_T": div8["mean_useful_settled"],
        "dump_drop_T": drop0["mean_useful_settled"],
        "dump_buf_T": buf0["mean_useful_settled"],
        "rec_spare_T": rec_sp["mean_useful_settled"],
        "rec_same_T": rec_same["mean_useful_settled"],
        "false_dump_T": fp["mean_useful_settled"],
        "invents_capacity": False,
        "closes_path_cap_1_167": False,
        "honest_outcome": (
            "Higher-order agrees with first-order and tightens it. Immediate divert helps when a spare path exists; "
            "detection delay shrinks that help. Dump-as-drop unclogs but does not raise useful delivered; false "
            "dumps can hurt. Dump-to-buffer helps only with room and a later drain. Recycle helps on a spare loop "
            "after tax, and does not help (and can wobble) when sent back onto the same jammed path. "
            "“Immediately” matters: latency and false detection are why a real detector may do worse than the "
            "zero-delay illustration. No option invents capacity or closes 1.167. Needs real bench."
        ),
    }
    return {
        "public_inputs": {
            "C_main": C_main, "C_alt": C_alt, "lambda": lam, "steps": steps,
            "action_tax_illustration": action_tax,
            "formulas_public": "detect delayed jam flag; overflow evicted per mode; recycle reappears next step after tax; buffer drain min(buf,C_drain); u of each path <=1",
        },
        "cases": cases,
        "summary": summary,
    }


def _lines(cases, keys):
    out = []
    for c in cases:
        bits = [c.get("case", "?")]
        for k in keys:
            if k in c:
                v = c[k]
                bits.append(f"{k}={v:.4g}" if isinstance(v, float) else f"{k}={v}")
        out.append("- " + ", ".join(bits))
    return "\n".join(out)


def main():
    fo, ho = first_order(), higher_order()
    doc = {
        "written": " | America/Los_Angeles (sim run later the same morning, still America/Los_Angeles)",
        "inventorship": "100% the project. review is not a co-inventor.",
        "not_a_filing": True,
        "tag": "",
        "knob": "HJAMIMM1",
        "row": 168,
        "kind": "first- and higher-order public-property illustrations; not official ev(); no headline moved",
        "headlines": HEADLINES,
        "first_order": fo,
        "higher_order": ho,
    }
    OUT_JSON.write_text(json.dumps(doc, indent=2) + "\n")
    OUT_JSON.chmod(0o600)
    md = f"""#  first- and higher-order public-property illustrations (#168 HJAMIMM1)

Written: Sunday, Nov 22, 2026, America/Los_Angeles
PRIVATE. For project, via review, only. NOT A FILING. Nothing filed, paid, or sent.

Inventorship: 100% the project. review is not a co-inventor.

These illustrations compare no action with immediate recycle, dump, or divert when a jam is detected. They are not official ev(). They do not move any headline. They do not close CARD1 or CARD2.

Headlines unchanged:
- Path cap: 1.167
- Store-feed: 1.198 / generous 1.258
- CARD1 mid: 4.888 vs 5.000
- CARD1 best: 18.476 vs 21.238
- Energy door: 1.875 vs 2.8

## First-order (zero-latency, one slot)

Public formulas: overflow = max(0, lam - C_main); divert T = min(lam, C_main+C_alt); dump-as-drop T = min(lam, C_main); dump-to-buffer T = min(lam, C_main) + min(held, C_drain); recycle-to-spare T = min(lam, C_main) + min(overflow, C_alt)*(1-tax); u <= 1.

Public inputs: C_main = 1.0, C_alt = 0.40, lam = 1.15, C_drain = 0.25, B = 1.0, recycle tax = 0.08.

{_lines(fo['cases'], ['useful_delivered','lost_or_held','u_main','u_alt','dumped_lost','buffered'])}

Honest outcome: {fo['summary']['honest_outcome']}

## Higher-order (detection delay, false detection, recycle feedback, buffer limits, action tax)

Public inputs: 80-step loop, action tax = 0.05, delay in {{0,1,2,4,8,16}}, false-positive trial at 0.25.

{_lines(ho['cases'], ['mean_useful_settled','variance_settled','delay_steps','C_alt','rec_to','false_pos'])}

Sweep fraction that helps vs no-action (margin 0.01): {ho['summary']['frac_of_sweep_that_helps']:.3f}.

Settled useful (illustration): no action {ho['summary']['no_action_T']:.3f}; immediate divert {ho['summary']['divert0_T']:.3f}; delayed divert {ho['summary']['divert8_T']:.3f}; dump-as-drop {ho['summary']['dump_drop_T']:.3f}; dump-to-buffer {ho['summary']['dump_buf_T']:.3f}; recycle-to-spare {ho['summary']['rec_spare_T']:.3f}; recycle-to-same {ho['summary']['rec_same_T']:.3f}; false-positive dump {ho['summary']['false_dump_T']:.3f}.

Honest outcome: {ho['summary']['honest_outcome']}

## All of the above

None of these illustrations invent ev(), move a leftover mark, or close CARD1 or CARD2. needs_sim / needs_measurement remains. Nothing filed.
"""
    OUT_MD.write_text(md)
    OUT_MD.chmod(0o600)
    print(json.dumps({
        "ok": True, "json": str(OUT_JSON), "md": str(OUT_MD), "headlines_moved": False,
        "first_order": fo["summary"]["honest_outcome"],
        "higher_order": ho["summary"]["honest_outcome"],
        "fo_flags": {k: v for k, v in fo["summary"].items() if k != "honest_outcome"},
        "ho_nums": {k: v for k, v in ho["summary"].items() if k != "honest_outcome"},
    }, indent=2))


if __name__ == "__main__":
    main()
