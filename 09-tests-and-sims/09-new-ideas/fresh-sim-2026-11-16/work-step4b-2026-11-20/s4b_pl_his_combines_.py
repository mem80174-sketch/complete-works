#!/usr/bin/env python3
""" focused combines: public-lever cards with the already-modeled optical memory.

This is NOT the full step-4 max. Do not call s4b_ready_to_max.py --run.
It reuses ev / best_over from s4b_bwlevers.py, worst/middle/best, and
does not invent numeric effects for unquantified knobs (HS1, HS2, HD1A–HD1K)
or apply optional design options.

Honesty:
- Public-lever effects are modeled from published-direction figures already
  in s4b_bwlevers.py (solid as model of those public figures).
- The optical-memory inputs (loss, packing / lane counts, store hardware)
  are unmeasured. Outputs are modeled estimates with a range:
  "if it performs like X, result is Y." Model only — not proof. Lab tests
  still pin down X. No perpetual-motion claim. No new invention.
"""
from __future__ import annotations

import copy
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve.parent
sys.path.insert(0, str(HERE))
import s4b_bwlevers as bw  # noqa: E402

CS = ["worst", "mid", "best"]
HBM4 = bw.HBM4
HIS_Q = ["H1", "H2", "H3", "H4", "H5", "H6", "H7"]  # quantified only
# PL card -> model lever
PL = {
    "PL1": "P8",
    "PL2": "P1",
    "PL3": "P3",
    "PL4": "P4",
    "PL5": "P5",
    "PL6": "P6",
    "PL7": "P7",
    "PL8": "P9",
    "PL9": "P12",
    "PL10": "P13",
}
# D-family engineering levers already in the model
D_MAP = {
    "D2": ("P11", "higher link power budget"),
    "D4": (("P12", "P13"), "optical-store capacity and energy (generic levers on the store)"),
}

# The-store / coupling / packing fields that are unmeasured hardware of the
HIS_STORE_KEYS = ("banks", "width", "fGHz", "e_store", "mem_cap")
HIS_LOSS_KEYS = ("base_loss",)
HIS_PACK_KEYS = ("pitch_area", "dens_area")


def slim(x):
    if not x or not x.get("closes"):
        return dict(closes=False, reason=(x or {}).get("reason", "no close"), ach=None)
    keep = ("closes", "ach", "eff", "link_read", "feed", "feed_raw", "E", "E_parts",
            "lanes", "guides", "power_W", "limiter", "T", "xt_pen_dB", "margin_dB",
            "rate", "lam", "geom", "die")
    return {k: x[k] for k in keep if k in x}


def run_set(label, levers, note=""):
    lv = frozenset(levers)
    out = {"label": label, "levers": list(levers), "note": note, "cases": {}}
    for cs in CS:
        out["cases"][cs] = slim(bw.best_over(cs, lv))
    return out


def apply_his_inputs(his_cs: str):
    """Overwrite only unmeasured the-related fields from case his_cs.

    Public-direction fields stay at whatever is currently in B (typically mid
    when this is used for the mid-public + the-range sweep).
    """
    src = bw.B[his_cs]
    for k in HIS_STORE_KEYS + HIS_LOSS_KEYS + HIS_PACK_KEYS:
        bw.B["mid"][k] = src[k]
        # keep worst/best copies consistent only if we evaluate mid with patched mid
    # the geometry coupling and area fraction from that case's style:
    # use mid geometry as the base, then shift coupling loss and area by the
    # delta between mid and his_cs for the same named the pillar shapes.
    # Simpler and honest: swap the-shape coupling / area / density factor
    # from a staged typography: we keep shape names, but set cl to the
    # mid-shape cl plus (cl_his_cs_equivalent). The GEOM table is not
    # per-case; coupling is a single number per shape. For the range we
    # scale the-shape coupling toward worse/better using the mid->case
    # base_loss ratio is already applied via base_loss. Additionally shift
    # the-shape coupling by the mid-to-case difference in a representative
    # the shape ('the pillars, many small square').
    mid_cl = 2.4  # mid table value for many-small-square
    # Per-shape couplings already encoded; we offset all *the* shapes by
    # (base_loss delta is separate). For coupling, use explicit offsets
    # taken from the model's own case spread of a typical coupler:
    # we do not invent new couplings; we apply a case offset equal to
    # mid square cl minus a mapped case cl. Worst/best tables do not
    # separately list per-shape cl, so we use a documented offset from
    # mid base_loss vs case? That's double counting.
    # Honest approach: do NOT invent per-shape case couplings. The
    # standing worst/mid/best already moves base_loss (11.0 / 8.5 / 6.0).
    # For the mid-public + the-range sweep, vary store + base_loss +
    # area packing only — all already in B. Leave GEOM couplings at the
    # single table values (unmeasured, one number per shape).
    return


def restore_B(snapshot):
    for cs in CS:
        bw.B[cs] = copy.deepcopy(snapshot[cs])


def his_range_sweep(levers, tag):
    """Mid public-direction settings; the unmeasured inputs at worst/mid/best."""
    snap = {cs: copy.deepcopy(bw.B[cs]) for cs in CS}
    mid_pub = copy.deepcopy(bw.B["mid"])
    rows = {}
    try:
        for his_cs in CS:
            bw.B["mid"] = copy.deepcopy(mid_pub)
            for k in HIS_STORE_KEYS + HIS_LOSS_KEYS + HIS_PACK_KEYS:
                bw.B["mid"][k] = snap[his_cs][k]
            rows[his_cs] = slim(bw.best_over("mid", frozenset(levers)))
            rows[his_cs]["his_inputs_like"] = his_cs
            rows[his_cs]["if_performs_like"] = (
                f"if the optical-memory loss, packing, and store hardware "
                f"perform like the model's {his_cs} assumptions"
            )
    finally:
        restore_B(snap)
    return {"tag": tag, "levers": list(levers), "public_settings": "mid", "his_input_cases": rows}


def main:
    results = {
        "title": " focused PL + the optical-memory combines",
        "as_of": "2026-11-20 ",
        "not_full_step4": True,
        "model_not_proof": True,
        "hbm4_public_tb_s": HBM4,
        "his_quantified_knobs": HIS_Q,
        "unquantified_excluded": [
            "HS1", "HS2",
            "HD1A", "HD1B", "HD1C", "HD1D", "HD1E", "HD1F", "HD1G", "HD1H",
            "HD1I", "HD1J", "HD1K",
        ],
        "sealed_excluded": ["S1", "S2", "S3", "S4", "S5"],
        "honesty": {
            "public_levers": "Modeled from published-direction figures already in s4b_bwlevers.py (solid as a model of those public figures, not a lab measurement of the hardware).",
            "his_optical_memory": "Loss, lane packing, and store hardware are unmeasured. Every number below is a modeled estimate with a range: if it performs like X, result is Y. Lab tests still pin down X.",
            "no_invented_effects": "HS1/HS2 and HD1A–HD1K stay needs_sim with no numeric effect. optional design options are not applied.",
            "no_perpetual_motion": True,
            "not_auto_applied": "Public-lever cards are still waiting on the answers. These combines are modeled explores, not applied choices, and are not added to FUTURE_MAX_DEFAULT.",
        },
        "combines": [],
        "his_input_ranges_at_mid_public": [],
    }

    # Core reference stacks
    results["combines"].append(run_set("baseline", [], "No extra levers."))
    results["combines"].append(run_set("PL1_P8_only", ["P8"], "Public wide-and-slow, no SerDes, alone."))
    results["combines"].append(run_set(
        "his_optical_memory_H1H7", HIS_Q,
        "The already-modeled quantified optical-memory stack only (H1–H7). Unmeasured inputs use the model's worst/mid/best cases.",
    ))
    results["combines"].append(run_set(
        "his_H1H7_plus_PL1_P8", HIS_Q + ["P8"],
        "MAIN combine: the quantified optical-memory stack + public wide-and-slow no-SerDes (PL1/P8).",
    ))

    # Each other public-lever card: alone and with the stack
    for code, lever in PL.items:
        if code == "PL1":
            continue
        results["combines"].append(run_set(f"{code}_{lever}_only", [lever], f"{code} public/generic lever alone."))
        results["combines"].append(run_set(
            f"his_H1H7_plus_{code}_{lever}", HIS_Q + [lever],
            f"The quantified optical-memory stack + {code} ({lever}).",
        ))

    # D-family relevant
    results["combines"].append(run_set("D2_P11_only", ["P11"], "D2 higher link power budget, alone."))
    results["combines"].append(run_set("his_H1H7_plus_D2_P11", HIS_Q + ["P11"], "The stack + D2/P11."))
    results["combines"].append(run_set(
        "D4_P12_P13_only", ["P12", "P13"],
        "D4 generic store-capacity and store-energy levers on the store, without other H knobs.",
    ))
    results["combines"].append(run_set(
        "his_H1H7_plus_D4_P12_P13", HIS_Q + ["P12", "P13"],
        "The stack + D4 (more banks and lower store energy, generic on the store).",
    ))

    # Multi-lever mid-gate combines (standing physics: P8 + store energy + store capacity + a power lever)
    results["combines"].append(run_set("his_H1H7_plus_PL1_P13", HIS_Q + ["P8", "P13"], "The stack + PL1 + lower store energy."))
    results["combines"].append(run_set("his_H1H7_plus_PL1_P12", HIS_Q + ["P8", "P12"], "The stack + PL1 + more store banks."))
    results["combines"].append(run_set("his_H1H7_plus_PL1_D4", HIS_Q + ["P8", "P12", "P13"], "The stack + PL1 + D4 store levers."))
    results["combines"].append(run_set("his_H1H7_plus_PL1_PL6", HIS_Q + ["P8", "P6"], "The stack + PL1 + public comb-laser / wall-plug efficiency."))
    results["combines"].append(run_set("his_H1H7_plus_PL1_D2", HIS_Q + ["P8", "P11"], "The stack + PL1 + D2 higher link budget."))
    results["combines"].append(run_set(
        "his_H1H7_plus_PL1_PL6_D4", HIS_Q + ["P8", "P6", "P12", "P13"],
        "The stack + PL1 + PL6 + D4. One mid-clearing pattern (wide-and-slow + lower store energy + more capacity + a power lever).",
    ))
    results["combines"].append(run_set(
        "his_H1H7_plus_PL1_D2_D4", HIS_Q + ["P8", "P11", "P12", "P13"],
        "The stack + PL1 + D2 + D4. Same mid-clearing pattern with the bigger link budget as the power lever.",
    ))
    results["combines"].append(run_set(
        "generic_on_his_store_PL1_PL6_D4", ["P8", "P6", "P12", "P13"],
        "Public/generic mid-clearing set applied to the store model, without H1–H7. Comparison only; the store itself is still the.",
    ))
    results["combines"].append(run_set(
        "generic_on_his_store_PL1_D2_D4", ["P8", "P11", "P12", "P13"],
        "Public/generic mid-clearing set with higher link budget, without H1–H7. Comparison only.",
    ))

    # The-input ranges at mid public settings (the "if it performs like X" range)
    for levers, tag in (
        (HIS_Q, "his_H1H7_his_input_range"),
        (HIS_Q + ["P8"], "his_H1H7_plus_PL1_his_input_range"),
        (HIS_Q + ["P8", "P12", "P13"], "his_H1H7_plus_PL1_D4_his_input_range"),
        (HIS_Q + ["P8", "P6", "P12", "P13"], "his_H1H7_plus_PL1_PL6_D4_his_input_range"),
        (HIS_Q + ["P8", "P11", "P12", "P13"], "his_H1H7_plus_PL1_D2_D4_his_input_range"),
    ):
        results["his_input_ranges_at_mid_public"].append(his_range_sweep(levers, tag))

    out_json = HERE / "ck" / "pl_his_combines_.json"
    out_json.parent.mkdir(mode=0o700, exist_ok=True)
    out_json.write_text(json.dumps(results, indent=2, ensure_ascii=False) + "\n")
    os.chmod(out_json, 0o600)
    print(f"wrote {out_json}")
    # brief stdout table
    def ach(block, cs):
        c = block["cases"][cs]
        return c.get("ach") if c.get("closes") else f"fail:{c.get('reason')}"
    print(f"{'combine':<42} {'worst':>8} {'mid':>8} {'best':>8}  mid limiter")
    for b in results["combines"]:
        mid = b["cases"]["mid"]
        lim = mid.get("limiter", "") if mid.get("closes") else mid.get("reason", "")
        print(f"{b['label']:<42} {str(ach(b,'worst')):>8} {str(ach(b,'mid')):>8} {str(ach(b,'best')):>8}  {lim}")
    print("\nHis-input ranges (mid public settings):")
    for r in results["his_input_ranges_at_mid_public"]:
        bits = []
        for cs in CS:
            row = r["his_input_cases"][cs]
            bits.append(f"{cs}={row.get('ach') if row.get('closes') else row.get('reason')}")
        print(f"  {r['tag']}: " + ", ".join(bits))
    return results


if __name__ == "__main__":
    main
