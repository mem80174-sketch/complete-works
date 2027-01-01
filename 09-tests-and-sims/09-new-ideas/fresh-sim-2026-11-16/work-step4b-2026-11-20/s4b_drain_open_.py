#!/usr/bin/env python3
""": drain-and-open servicing vs the prior aisle / 2-level derate,
and an honest (non-quantified) read of the anti-throttle speed-up claim.

Same warehouse baseline as  / . Geometry estimates only.
No invented ev, no invented speedup percent, no over-unity, no headline movement.
"""
from __future__ import annotations

import json
import math
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

PT = ZoneInfo("America/Los_Angeles")
W = Path(__file__).resolve.parent

# Same warehouse / rack numbers as s4b_warehouse_capacity_.py
USABLE_FLOOR_M2 = 11185.526015999998
USABLE_CLEAR_M = 10.0584
USABLE_VOL_M3 = 112508.4948793344
RACK_W, RACK_D, RACK_H = 0.6, 1.07, 2.0
RACK_VOL = RACK_W * RACK_D * RACK_H  # 1.284
RACK_FOOT = RACK_W * RACK_D  # 0.642
LEVELS_GEOM_MAX = 5  # floor(10.0584 / 2.00)
LEVELS_PRIOR_REALISTIC = 2
AISLE_M = 1.20
BASELINE_UNITS = 11163
GEOM_MAX_UNITS = 87110
PRIOR_REALISTIC_UNITS = 16720
ETA_FCC = math.pi / (3.0 * math.sqrt(2.0))
# Official hex-aisle 1-high count from 
HEX_HORIZ = 0.9941949813052968
HEX_ROW = 0.7456462359789725
ALLOC_HEX_M2 = HEX_HORIZ * (HEX_ROW + AISLE_M / 2.0)
N_HEX_AISLE_1HIGH = math.floor(USABLE_FLOOR_M2 / ALLOC_HEX_M2)  # 8360


def now_pt -> str:
    return datetime.now(PT).strftime("%A, %b %-d, %Y, %-I:%M %p PT") + " | America/Los_Angeles"


def n_units(floor_keep: float, levels: int) -> int:
    return math.floor(USABLE_FLOOR_M2 * floor_keep / RACK_FOOT) * levels


def extract_lane_keep(rows_per_block: int) -> float:
    """One 1.20 m extract lane at the end of a block of packed cabinet-depth rows.

    This is a geometry model of module-extract access after a zone is drained,
    not a measured building takeoff. Standing per-row aisles are gone.
    """
    packed = rows_per_block * RACK_D
    return packed / (packed + AISLE_M)


def main -> None:
    n_1high_no_aisle = math.floor(USABLE_FLOOR_M2 / RACK_FOOT)  # 17422

    # --- drain-and-open cases (space-filling tiles, same basis as 87,110 / 16,720) ---
    cases = {
        "prior_realistic_fixed_aisles_2_levels": {
            "units": PRIOR_REALISTIC_UNITS,
            "levels": 2,
            "assumption": "Official  /  realistic: hex plan with 1.20 m standing aisles retained, only 2 serviceable walk-in levels. This is the comparison baseline.",
        },
        "aisles_removed_still_2_levels": {
            "units": n_units(1.0, 2),
            "levels": 2,
            "assumption": "Standing per-row aisles removed, but height still capped at 2 levels. Shows aisle-only relief if drain-and-open is not allowed to use more of the clear height.",
        },
        "conservative_3_levels_extract_lane_every_8_rows": {
            "units": n_units(extract_lane_keep(8), 3),
            "levels": 3,
            "floor_keep": extract_lane_keep(8),
            "assumption": "Drain-and-open plus module extract: no standing per-row aisles; one 1.20 m extract lane per 8 packed rows (cabinet depth 1.07 m); 3 of 5 geometric levels used. Conservative on height because a deep 5-high drain may be operationally heavy. The 8-row block is a stated geometry model, not a measured layout.",
        },
        "mid_4_levels_extract_lane_every_12_rows": {
            "units": n_units(extract_lane_keep(12), 4),
            "levels": 4,
            "floor_keep": extract_lane_keep(12),
            "assumption": "Drain-and-open plus module extract: one 1.20 m extract lane per 12 packed rows; 4 of 5 geometric levels. Stated geometry model, not a measured layout.",
        },
        "upper_5_levels_extract_lane_every_20_rows": {
            "units": n_units(extract_lane_keep(20), 5),
            "levels": 5,
            "floor_keep": extract_lane_keep(20),
            "assumption": "Drain-and-open plus module extract or top-lift: one 1.20 m extract lane per 20 packed rows; all 5 geometric levels. Still not the bare geometry max, because some extract path remains. Stated geometry model, not a measured layout.",
        },
        "geometry_max_no_interior_aisles_5_levels": {
            "units": GEOM_MAX_UNITS,
            "levels": 5,
            "assumption": " /  geometry max: tessellated equal-area tiles, 5 levels, no interior aisles, on the already fire-aisle-trimmed usable floor. Drain-and-open can approach this if residual extract / plumbing floor is absorbed in the already-deducted 10% dock / office / MEP and no extra interior path is reserved. It is not automatically the new realistic number.",
        },
    }

    # Official revised realistic RANGE: conservative 3-level 8-row-block through upper 5-level 20-row-block.
    range_lo = cases["conservative_3_levels_extract_lane_every_8_rows"]["units"]
    range_hi = cases["upper_5_levels_extract_lane_every_20_rows"]["units"]

    remaining_limits = {
        "why_not_automatically_geometry_max": [
            "Residual module-extract or service-bay floor still takes some plan area unless it is absorbed in the already-deducted 10% dock / office / MEP (optimistic).",
            "Drain-refill plumbing, pumps, valves, and reservoirs occupy volume and tie to #146 / #151. A measured takeoff was not given, so a plumbing-volume percent is not invented; it is a downward pressure on the range and stays partly needs_sim.",
            "Warehouse fire / egress code may still require interior circulation beyond the already-deducted 10 ft perimeter fire aisle. That increment is site- and code-dependent and stays needs_sim.",
            "Opening each capsule needs lids, seals, or removable shells. That hardware may slightly increase housing volume versus a sealed cell. Amount stays needs_sim without a capsule design.",
        ],
        "time_and_complexity": {
            "what": "Drain, open, service, reseal, refill, leak-check, and restart has a real time and complexity cost. That cost does not by itself reduce the installed unit count, but it is why availability and service labor are a tradeoff against the higher installed density.",
            "drain_time_form": "Drain time for a zone is roughly coolant volume in that zone divided by pump volume-flow (t = V/Q), plus fill, purge, and leak-check. Without a named zone size and pump rate, a minute-count is not invented and stays needs_sim.",
            "zoned_drain": "Draining a module or cassette, not the whole warehouse, is the honest way to keep service domains small. That is a design choice, not a computed time.",
        },
        "does_drain_and_open_relax_the_prior_derate": True,
        "how": "Yes. The prior ~16,720 figure assumed standing 1.20 m aisles and only 2 walk-in serviceable levels so people could reach live, still-filled equipment. If service is drain-then-open, those standing per-row aisles and walk-in mezzanines are no longer required for routine access, so installed capacity can move up toward the geometry max. Remaining extract / plumbing / egress / time costs keep it from automatically equaling 87,110.",
    }

    # Sphere parallel (rack-equivalent 1.284 m3 at FCC), same floor-keep / level cases
    def sph_units(floor_keep: float, levels: int) -> int:
        vol = USABLE_FLOOR_M2 * floor_keep * (levels * RACK_H)
        return math.floor(vol * ETA_FCC / RACK_VOL)

    sphere_parallel = {
        "note": "Equal-sphere FCC rack-equivalent packing on the same warehouse, for comparison only. Official capacity line stays on the space-filling-tile basis used for 11,163 / 87,110 / 16,720.",
        "prior_same_aisles_2_levels": 16531,
        "fcc_geometry_max_full_usable_volume": math.floor(USABLE_VOL_M3 * ETA_FCC / RACK_VOL),
        "conservative_3_levels_extract_lane_every_8_rows": sph_units(extract_lane_keep(8), 3),
        "mid_4_levels_extract_lane_every_12_rows": sph_units(extract_lane_keep(12), 4),
        "upper_5_levels_extract_lane_every_20_rows": sph_units(extract_lane_keep(20), 5),
        "solid_fraction": ETA_FCC,
    }

    speed = {
        "claim_in_his_words": "",
        "qualitative_benefit_real": True,
        "why": (
            "Immersion or liquid cooling all over can reduce or avoid air-cooling thermal throttling, "
            "which can let thermally limited units hold higher sustained clocks or throughput. "
            "That mechanism is a recognized public effect, applied here inside the drainable capsule / packed-volume system "
            "together with the other on-record levers (#146 plumbing, #151 cooling-first flow, #152 / #153 geometry, Syldrun as control)."
        ),
        "public_standing_alone": "Thermal-throttling reduction from liquid or immersion cooling is PUBLIC and not the invention.",
        "quantitative_gain": "needs_sim",
        "no_invented_percent": True,
        "no_new_energy": True,
        "no_over_unity": True,
        "why_no_number": (
            "A clock or throughput percent depends on TDP, thermal resistance, the prior cooling path, the throttle curve, and the workload. "
            "None of those were specified, so a percent is not invented."
        ),
        "headline_effect": "no_move",
        "not_an_energy_door_or_card_close": True,
    }

    headlines = {
        "leftover": 1.167,
        "store_feed": 1.198,
        "generous": 1.258,
        "energy": 1.875,
        "energy_bar": 2.8,
        "card1_mid": 4.888,
        "card1_best": 18.476,
        "unchanged": True,
        "cards_still_open": ["CARD1", "CARD2", "SYL-S1", "SYL-S2"],
    }

    headline_line = {
        "text": (
            f"{BASELINE_UNITS} units baseline → {GEOM_MAX_UNITS} units geometry max "
            f"(space-filling tiles, 5 levels, no aisles) → prior realistic ~{PRIOR_REALISTIC_UNITS} "
            f"(fixed 1.20 m aisles, 2 serviceable levels). "
            f"Revised realistic under drain-and-open: about {range_lo:,}–{range_hi:,} units "
            f"(conservative: 3 levels and one 1.20 m extract lane per 8 packed rows; "
            f"upper: 5 levels and one extract lane per 20 packed rows). "
            f"That range sits above ~{PRIOR_REALISTIC_UNITS} and still below the {GEOM_MAX_UNITS} geometry max. "
            "Geometry estimate with stated assumptions, not a measured ev."
        ),
        "baseline_units": BASELINE_UNITS,
        "geometry_max_units": GEOM_MAX_UNITS,
        "prior_realistic_units": PRIOR_REALISTIC_UNITS,
        "revised_realistic_range_units": [range_lo, range_hi],
        "revised_vs_prior_ratio": [range_lo / PRIOR_REALISTIC_UNITS, range_hi / PRIOR_REALISTIC_UNITS],
        "revised_vs_geom_max_fraction": [range_lo / GEOM_MAX_UNITS, range_hi / GEOM_MAX_UNITS],
    }

    # also record extract-lane keeps for transparency
    lane_keeps = {f"rows_{n}": extract_lane_keep(n) for n in (8, 12, 20)}

    out = {
        "written": now_pt,
        "private": True,
        "filing": False,
        "source": " drain-and-open servicing and anti-throttle speed-up, folded into #154 / HSPHERE1, on the  warehouse baseline",
        "inventorship": "100% the project for the novel combo. Public immersion / liquid cooling, drain-and-refill serviceable immersion tanks, and thermal-throttling reduction standing alone are not the.",
        "extract_lane_floor_keep": lane_keeps,
        "cases": cases,
        "remaining_limits": remaining_limits,
        "headline_capacity_line": headline_line,
        "sphere_parallel": sphere_parallel,
        "speed": speed,
        "headlines": headlines,
        "no_over_unity": True,
        "no_invented_ev": True,
        "no_invented_speedup_percent": True,
        "label": "geometry / serviceability estimate plus a qualitative speed read; not a full-system measured ev; headlines unchanged",
    }

    json_path = W / "STEP4-DRAIN-OPEN-CAPACITY-.json"
    md_path = W / "STEP4-DRAIN-OPEN-CAPACITY-.md"
    json_path.write_text(json.dumps(out, indent=2) + "\n")
    json_path.chmod(0o600)

    c = cases
    md = f"""# Step-4 drain-and-open capacity and speed read — 

Written: {out['written']}. PRIVATE. For project only. NOT A FILING.

Folded into #154 / HSPHERE1, not a new unique row. Same warehouse baseline as  /  (150,000 sq ft, 36 ft clear). This is a geometry / serviceability estimate with stated assumptions, not a full-system measured ev. Adopted headlines are unchanged. CARD1, CARD2, SYL-S1, and SYL-S2 stay open. The sealed energy-door card is not answered here. No invented speedup percent. No over-unity.

: to service a unit, drain the fluid  part sits in, to maximize space; and additional full-coverage cooling alongside related levers should even speed things up.

Public standing alone, and not the: drain-and-refill serviceable immersion tanks, and thermal-throttling reduction from liquid or immersion cooling. The added combo is per-component drainable / openable variable-size capsules with fluid-conductivity transfer, plus drain-and-open servicing that can relax the packing-density / serviceability tradeoff, tied to #146–#153 and Syldrun.

## Does drain-and-open raise the realistic capacity?

Yes. The prior ~{PRIOR_REALISTIC_UNITS} realistic figure assumed standing 1.20 m aisles and only 2 walk-in serviceable levels so people could reach live, still-filled equipment. If service is drain-then-open, those standing per-row aisles and walk-in mezzanines are no longer required for routine access, so installed unit capacity can move up toward the {GEOM_MAX_UNITS} geometry max.

It does not automatically equal {GEOM_MAX_UNITS}. Residual module-extract or service-bay floor, drain-refill plumbing volume (ties to #146 / #151), possible extra fire-egress circulation, and capsule-opening hardware still take some space. Drain / open / refill also has a real time and complexity cost (t ≈ V/Q for a zone, plus fill and leak-check). A minute-count is not invented and stays needs_sim.

## Warehouse capacity, space-filling tiles (same basis as 11,163 / 87,110 / 16,720)

**{BASELINE_UNITS} units baseline → {GEOM_MAX_UNITS} units geometry max → prior realistic ~{PRIOR_REALISTIC_UNITS} (fixed aisles, 2 levels) → revised realistic under drain-and-open about {range_lo:,}–{range_hi:,} units.**

| Case | Levels | Floor kept | Units |
|---|---:|---:|---:|
| Prior realistic (fixed 1.20 m aisles) | 2 | hex-aisle plan | {PRIOR_REALISTIC_UNITS} |
| Aisles removed, height still capped at 2 | 2 | 1.000 | {c['aisles_removed_still_2_levels']['units']} |
| Conservative drain-and-open: 1.20 m extract lane per 8 packed rows | 3 | {extract_lane_keep(8):.4f} | {c['conservative_3_levels_extract_lane_every_8_rows']['units']} |
| Mid: extract lane per 12 packed rows | 4 | {extract_lane_keep(12):.4f} | {c['mid_4_levels_extract_lane_every_12_rows']['units']} |
| Upper: extract lane per 20 packed rows | 5 | {extract_lane_keep(20):.4f} | {c['upper_5_levels_extract_lane_every_20_rows']['units']} |
| Geometry max (no interior aisles) | 5 | 1.000 | {GEOM_MAX_UNITS} |

The extract-lane cases are stated geometry models (one 1.20 m lane at the end of a packed row-block, after a zone is drained), not a measured plumbing or code takeoff. The revised range {range_lo:,}–{range_hi:,} is about {range_lo/PRIOR_REALISTIC_UNITS:.2f}×–{range_hi/PRIOR_REALISTIC_UNITS:.2f}× the prior realistic figure, and about {range_lo/GEOM_MAX_UNITS:.0%}–{range_hi/GEOM_MAX_UNITS:.0%} of the geometry max.

Equal-sphere FCC rack-equivalent parallel (not the official line): prior same-aisle 2-level {sphere_parallel['prior_same_aisles_2_levels']}; conservative / mid / upper {sphere_parallel['conservative_3_levels_extract_lane_every_8_rows']} / {sphere_parallel['mid_4_levels_extract_lane_every_12_rows']} / {sphere_parallel['upper_5_levels_extract_lane_every_20_rows']}; FCC geometry max {sphere_parallel['fcc_geometry_max_full_usable_volume']}.

## Honest read of the speed-up claim

The extra cooling all over can reduce thermal throttling, and that can let thermally limited units hold higher sustained clocks or throughput. That mechanism is real and is a recognized public effect, applied here inside the capsule system together with the other on-record levers. It is not new energy and not over-unity.

Any specific percent clock or throughput gain stays needs_sim. A number would need TDP, thermal resistance, the prior cooling path, the throttle curve, and the workload — none of which were specified, so no percent is invented. This does not move leftover 1.167, store-feed 1.198 (generous 1.258), energy door 1.875 vs 2.8, or CARD1 mid 4.888 / best 18.476.

## Inventorship and process

Inventorship of the novel combo is 100% the project. Nothing filed.
"""
    md_path.write_text(md)
    md_path.chmod(0o600)
    print("wrote", json_path)
    print("wrote", md_path)
    print("RANGE", range_lo, range_hi)
    print("HEADLINE", headline_line["text"])
    for k, v in cases.items:
        print(k, v["units"], "keep", v.get("floor_keep"))
    print("lane keeps", lane_keeps)
    print("sphere", sphere_parallel)


if __name__ == "__main__":
    main
