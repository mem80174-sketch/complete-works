#!/usr/bin/env python3
""" packing / stability / load-share sweep of #258 HSTACKCUP1.

Public sphere-pack geometry only (not claimable standing alone).
the use (Syldrun-spaced path-carrier cups, charge assist, half-pipe
ricochet / hop / drop-in) remains the. No official ev or leftover
headlines are invented or moved. Operational fills stay needs_sim.
"""
from __future__ import annotations

import json
import math
from datetime import datetime
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20")
CARDS = Path("/workspace/cards")
FONT_REG = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

# Official leftover headlines (the-only; must stay unchanged).
OFFICIAL = {
    "ev_mid_edge_ach_eff": 1.609,
    "stack_excluding_H1": 1.969,
    "path_cap": 1.167,
    "store_feed_tough": 1.198,
    "store_feed_generous": 1.258,
    "energy_door": 1.875,
    "energy_pass_bar": 2.8,
    "CARD1_mid": [4.888, 5.000],
    "CARD1_best": [18.476, 21.238],
    "solid_state_238_of_32": 29.792,
    "electronics_cap": 32,
    "cable_cap": 20,
}

PHI_FCC = math.pi / math.sqrt(18)  # Kepler / FCC / HCP  pi/sqrt(18) = pi*sqrt(2)/6
PHI_SC = math.pi / 6.0  # simple cubic, direct column/square stack, no nest


def cup_geometry(n: int, r: float = 1.0) -> dict:
    """Regular n-gon of mutually touching equal spheres of radius r."""
    R = r / math.sin(math.pi / n)  # circumradius of support centers
    disc = (2.0 * r) ** 2 - R * R
    if disc < -1e-12:
        kind = "falls_through"
        h = None
    elif abs(disc) < 1e-12:
        kind = "coplanar_center"
        h = 0.0
    else:
        kind = "raised_cup"
        h = math.sqrt(disc)
    hole_margin = 2.0 * r - R  # >0: same-size rider cannot pass in-plane
    nest = None if h is None else (h - r)  # rider-bottom vs support-center plane
    return {
        "n": n,
        "support_circumradius_over_r": R / r,
        "kind": kind,
        "center_height_over_r": None if h is None else h / r,
        "hole_margin_over_r": hole_margin / r,
        "nest_rider_bottom_over_r": None if nest is None else nest / r,
        "ideal_load_share_each": 1.0 / n,
        "redundancy_if_one_leaves": n - 1,
        "still_a_cup_if_one_leaves": (n - 1) >= 3 and cup_geometry_kind(n - 1) == "raised_cup",
    }


def cup_geometry_kind(n: int) -> str:
    return cup_geometry(n)["kind"]


def square_pyramid_count(base_n: int) -> int:
    """Sum of squares 1^2 .. base_n^2 = n(n+1)(2n+1)/6."""
    n = base_n
    return n * (n + 1) * (2 * n + 1) // 6


def tetrahedral_count(n: int) -> int:
    """Triangular / tetrahedral number n(n+1)(n+2)/6."""
    return n * (n + 1) * (n + 2) // 6


def pack_box_square_fcc(W: float, L: float, H: float, D: float = 1.0, gap: float = 0.0) -> dict:
    """FCC viewed on (100): square layers nested in the cups. Centers stay
    >= D/2 from each wall of a W x L x H box. Pitch p = D*(1+gap).
    """
    p = D * (1.0 + gap)
    r = D / 2.0
    if W < D or L < D or H < D:
        return {"count": 0, "layers": 0, "per_layer": [], "pitch": p, "gap": gap}
    z_pitch = p / math.sqrt(2.0)
    xs0 = []
    x = r
    while x <= W - r + 1e-12:
        xs0.append(x)
        x += p
    ys0 = []
    y = r
    while y <= L - r + 1e-12:
        ys0.append(y)
        y += p
    layers = []
    k = 0
    while True:
        z = r + k * z_pitch
        if z > H - r + 1e-12:
            break
        off = (p / 2.0) if (k % 2) else 0.0
        xs = [x + off for x in xs0 if  r - 1e-12 <= x + off <= W - r + 1e-12]
        ys = [y + off for y in ys0 if  r - 1e-12 <= y + off <= L - r + 1e-12]
        n = len(xs) * len(ys)
        layers.append({"k": k, "z": z, "nx": len(xs), "ny": len(ys), "n": n})
        k += 1
        if k > 200:
            break
    count = sum(L["n"] for L in layers)
    vol = W * L * H
    sphere_vol = count * (4.0 / 3.0 * math.pi * (r ** 3))
    return {
        "formation": "square_cup_FCC100",
        "count": count,
        "layers": len(layers),
        "per_layer": layers,
        "pitch": p,
        "z_pitch": z_pitch,
        "gap": gap,
        "box": [W, L, H],
        "packing_frac_in_box": (sphere_vol / vol) if vol else 0.0,
    }


def pack_box_hcp(W: float, L: float, H: float, D: float = 1.0, gap: float = 0.0) -> dict:
    """HCP / triangular layers (3-cup). ABAB. Pitch p = D*(1+gap)."""
    p = D * (1.0 + gap)
    r = D / 2.0
    if W < D or L < D or H < D:
        return {"count": 0, "layers": 0, "per_layer": [], "pitch": p, "gap": gap}
    y_pitch = p * math.sqrt(3.0) / 2.0
    z_pitch = p * math.sqrt(6.0) / 3.0  # = p * sqrt(2/3)
    # in-plane rows along L (y), columns along W (x)
    layers = []
    k = 0
    while True:
        z = r + k * z_pitch
        if z > H - r + 1e-12:
            break
        # AB in-plane offset plus ABAB height offset into the other hollow
        layer_parity = k % 2
        ys = []
        y = r
        j = 0
        while y <= L - r + 1e-12:
            ys.append((j, y))
            y += y_pitch
            j += 1
        row_counts = []
        n = 0
        for j, y in ys:
            x0 = r + ((j % 2) * (p / 2.0)) + (layer_parity * (p / 2.0))
            # keep the second-layer offset from walking out of the box
            xs = []
            x = x0
            # also allow starting earlier if offset pushed first x past a valid slot
            # search from a leftmost candidate
            x = r if x0 < r else x0
            # snap to the same lattice: find first x >= r on the offset lattice
            # lattice is x0 + m*p, choose smallest >= r and <= W-r
            # rebuild:
            # base origin
            origin = ((j % 2) * (p / 2.0)) + (layer_parity * (p / 2.0))
            m = 0
            xs = []
            while True:
                x = r + origin + m * p
                # if origin already in [0, p), r+origin may be fine
                if x < r - 1e-12:
                    m += 1
                    continue
                if x > W - r + 1e-12:
                    break
                xs.append(x)
                m += 1
                if m > 500:
                    break
            row_counts.append(len(xs))
            n += len(xs)
        layers.append({"k": k, "z": z, "rows": len(ys), "row_counts": row_counts, "n": n})
        k += 1
        if k > 200:
            break
    count = sum(L["n"] for L in layers)
    vol = W * L * H
    sphere_vol = count * (4.0 / 3.0 * math.pi * (r ** 3))
    return {
        "formation": "triangle_cup_HCP",
        "count": count,
        "layers": len(layers),
        "per_layer": layers,
        "pitch": p,
        "z_pitch": z_pitch,
        "gap": gap,
        "box": [W, L, H],
        "packing_frac_in_box": (sphere_vol / vol) if vol else 0.0,
    }


def pack_box_simple_cubic(W, L, H, D=1.0, gap=0.0) -> dict:
    """Direct column / stacked square grid, no nest (PUBLIC, worse density)."""
    p = D * (1.0 + gap)
    r = D / 2.0
    if min(W, L, H) < D:
        return {"count": 0, "layers": 0, "per_layer": [], "pitch": p, "gap": gap}
    def line(length):
        xs = []
        x = r
        while x <= length - r + 1e-12:
            xs.append(x)
            x += p
        return xs
    xs, ys, zs = line(W), line(L), line(H)
    layers = [{"k": k, "z": z, "nx": len(xs), "ny": len(ys), "n": len(xs) * len(ys)} for k, z in enumerate(zs)]
    count = len(xs) * len(ys) * len(zs)
    vol = W * L * H
    sphere_vol = count * (4.0 / 3.0 * math.pi * (r ** 3))
    return {
        "formation": "column_or_simple_cubic",
        "count": count,
        "layers": len(zs),
        "per_layer": layers,
        "pitch": p,
        "z_pitch": p,
        "gap": gap,
        "box": [W, L, H],
        "packing_frac_in_box": (sphere_vol / vol) if vol else 0.0,
    }


def pack_box_brick_2d_then_stack(W, L, H, D=1.0, gap=0.0) -> dict:
    """Staggered / brick in-plane (hex rows) stacked as simple layers (no 3D nest).
    Worse than HCP; included because requested for staggered/brick.
    """
    p = D * (1.0 + gap)
    r = D / 2.0
    if min(W, L, H) < D:
        return {"count": 0, "layers": 0, "gap": gap}
    y_pitch = p * math.sqrt(3.0) / 2.0
    zs = []
    z = r
    while z <= H - r + 1e-12:
        zs.append(z)
        z += p  # no nest
    layers = []
    for k, z in enumerate(zs):
        n = 0
        y = r
        j = 0
        row_counts = []
        while y <= L - r + 1e-12:
            origin = (j % 2) * (p / 2.0)
            m = 0
            c = 0
            while True:
                x = r + origin + m * p
                if x < r - 1e-12:
                    m += 1
                    continue
                if x > W - r + 1e-12:
                    break
                c += 1
                m += 1
                if m > 500:
                    break
            row_counts.append(c)
            n += c
            y += y_pitch
            j += 1
        layers.append({"k": k, "z": z, "n": n, "row_counts": row_counts})
    count = sum(L["n"] for L in layers)
    vol = W * L * H
    sphere_vol = count * (4.0 / 3.0 * math.pi * (r ** 3))
    return {
        "formation": "staggered_brick_unnested_layers",
        "count": count,
        "layers": len(zs),
        "per_layer": layers,
        "pitch": p,
        "z_pitch": p,
        "gap": gap,
        "box": [W, L, H],
        "packing_frac_in_box": (sphere_vol / vol) if vol else 0.0,
    }


def sides_above_isolated(n_support: int) -> dict:
    """A lone cup: exactly one rider above if n is a raised cup; zero more
    above that rider (one body is not a cup). Sides: zero without a wall or
    neighboring group.
    """
    g = cup_geometry(n_support)
    above = 1 if g["kind"] == "raised_cup" else (1 if g["kind"] == "coplanar_center" else 0)
    # coplanar n=6 holds a same-level center, not an 'on top' stack
    if g["kind"] == "coplanar_center":
        above = 0
        same_level_center = 1
    else:
        same_level_center = 0
    return {
        "supports": n_support,
        "on_top": above,
        "second_stack_on_the_single_top": 0,
        "sides_without_wall_or_neighbor": 0,
        "same_level_center": same_level_center,
        "kind": g["kind"],
        "note": "A second layer above the single rider needs neighboring cups so the top-layer carriers themselves form a new cup.",
    }


def build_report -> dict:
    cups = {n: cup_geometry(n) for n in range(3, 11)}
    pyramids = []
    for n in range(2, 9):
        # n=2 square base is exactly the 4-carry-1 (4+1=5)
        pyramids.append({
            "base_n": n,
            "square_pyramid_total": square_pyramid_count(n),
            "base_count": n * n,
            "on_top_all_upper_layers": square_pyramid_count(n) - n * n,
            "first_layer_on_top": (n - 1) * (n - 1),
            "layers": n,
        })
    tetras = []
    for n in range(2, 9):
        # n=2 tetra is 4 (a tetrahedron of 4, or 3+1 cup)
        tetras.append({
            "n": n,
            "tetrahedral_total": tetrahedral_count(n),
            "base_triangle": n * (n + 1) // 2,
            "on_top_all_upper_layers": tetrahedral_count(n) - n * (n + 1) // 2,
            "layers": n,
        })

    # Standard comparison box: 6D x 10D x 6D path window (ASSUMPTION: a
    # mid-size illustrative window, not a measured path; counts scale with
    # any W,L,H. Real path width/height are OPEN / needs_sim.)
    BOXES = [
        {"id": "narrow_low", "W": 3, "L": 8, "H": 3},
        {"id": "mid_window", "W": 4, "L": 10, "H": 4},
        {"id": "wide_tall", "W": 6, "L": 10, "H": 6},
        {"id": "illustrative_6x10x6", "W": 6, "L": 10, "H": 6},
    ]
    GAPS = {
        "best": 0.0,     # geometric ceiling, over-capped, still <1 fill of volume
        "mid": 0.10,     # ASSUMPTION A5: 10% extra pitch for Syldrun 'just enough space'
        "worst": 0.20,   # ASSUMPTION A5w: 20% extra pitch + compared vs vacancies below
    }
    box_table = []
    for box in BOXES:
        rec = {"box": box, "runs": {}}
        for run, gap in GAPS.items:
            rec["runs"][run] = {
                "square_fcc": pack_box_square_fcc(box["W"], box["L"], box["H"], gap=gap),
                "hcp": pack_box_hcp(box["W"], box["L"], box["H"], gap=gap),
                "simple_cubic": pack_box_simple_cubic(box["W"], box["L"], box["H"], gap=gap),
                "brick_unnested": pack_box_brick_2d_then_stack(box["W"], box["L"], box["H"], gap=gap),
            }
        box_table.append(rec)

    # How many layers fit vs height (infinite width/length ignored; just z).
    layer_vs_H = []
    for Hd in range(2, 11):
        layer_vs_H.append({
            "H_over_D": Hd,
            "square_fcc_layers_gap0": pack_box_square_fcc(20, 20, Hd, gap=0.0)["layers"],
            "hcp_layers_gap0": pack_box_hcp(20, 20, Hd, gap=0.0)["layers"],
            "simple_cubic_layers_gap0": pack_box_simple_cubic(20, 20, Hd, gap=0.0)["layers"],
            "square_fcc_layers_gap010": pack_box_square_fcc(20, 20, Hd, gap=0.10)["layers"],
            "square_fcc_layers_gap020": pack_box_square_fcc(20, 20, Hd, gap=0.20)["layers"],
        })

    # Mid-window headline counts for the report
    mid_box = next(b for b in box_table if b["box"]["id"] == "mid_window")
    wide_box = next(b for b in box_table if b["box"]["id"] == "wide_tall")

    def slim(p):
        return {
            "count": p["count"],
            "layers": p["layers"],
            "packing_frac_in_box": round(p["packing_frac_in_box"], 6),
            "layer_counts": [L["n"] for L in p.get("per_layer", [])],
        }

    mid_summary = {
        run: {form: slim(mid_box["runs"][run][form]) for form in mid_box["runs"][run]}
        for run in mid_box["runs"]
    }
    wide_summary = {
        run: {form: slim(wide_box["runs"][run][form]) for form in wide_box["runs"][run]}
        for run in wide_box["runs"]
    }

    # Worst also applies a vacancy factor: one in four supporters leaves and
    # is not immediately replaced. That is a SCENARIO, not a measured rate.
    # Counter (): a top carrier drops in and reforms the cup.
    # Worst count shown two ways: (geometry with 20% gap) and (that times 0.75
    # occupancy if 1/4 seats are empty). Occupancy 0.75 is the implied
    # arithmetic of 'one of four leaves', not a field measurement.
    for label, summary in (("mid_window", mid_summary), ("wide_tall", wide_summary)):
        for form in list(summary["worst"]):
            c = summary["worst"][form]["count"]
            summary["worst"][form]["vacant_1_of_4_count_assumption"] = int(math.floor(c * 0.75))
            summary["worst"][form]["vacancy_note"] = (
                "floor(count*0.75) is the arithmetic of one-in-four supporters gone, "
                "not a measured leave rate.  drop-in is the counter."
            )

    # Sides: a straight wall + 2 carriers can nest a third in the groove
    # (PUBLIC two-sphere + plane nest). A half-pipe has two banks.
    # Number of side columns along a bank is OPEN (needs pipe radius).
    sides = {
        "isolated_4_cup": sides_above_isolated(4),
        "isolated_3_cup": sides_above_isolated(3),
        "isolated_5_cup": sides_above_isolated(5),
        "isolated_6_ring": sides_above_isolated(6),
        "wall_half_cup_PUBLIC": (
            "A rigid wall plus two packed carriers can nest a third in the groove "
            "(public two-sphere + plane geometry). A closed half-pipe has two banks, "
            "so at most two wall-backed side columns per cross-section, plus any "
            "further carriers stacked up the bank. The exact side count needs the "
            "pipe radius and the carrier diameter (OPEN / needs_sim)."
        ),
        "ceiling": (
            "A closed ceiling can pin a top layer (the #257 / ). It does not "
            "add a new geometric cup by itself."
        ),
    }

    # Scoring (qualitative + exact geometry). Not ev.
    ranking = {
        "best_group_size": 4,
        "best_formation": (
            "The group of 4 as the cup unit, tiled in a square-cup nest that is "
            "the (100) view of FCC — same 74.05% ceiling as HCP / FCC (111). "
            "Fill the path window as a packed block. A lone 4-cup carries exactly "
            "one on top and cannot add a second stack on that single rider."
        ),
        "why_4": [
            "The owner already chose it (: four cars, open cup / bowl in the middle).",
            "Only n=3,4,5 make a raised same-size cup; n=6 is coplanar; n>=7 falls through.",
            "n=4 still makes a 3-cup if one supporter leaves (redundancy). n=3 does not, unless a wall stands in.",
            "n=4 tiles the plane and stacks to the public densest equal-sphere packing (FCC).",
            "n=5 is a valid but shallower cup and does not tile the plane.",
        ],
        "runners_up": [
            {
                "rank": 2,
                "name": "3-cup tetrahedral / HCP or FCC(111) hex layers",
                "why": "Same 74.05% density ceiling, tighter hole, but no leftover cup if one supporter leaves unless a wall replaces it.",
            },
            {
                "rank": 3,
                "name": "Square pyramid of 4-cups (finite tapered group, base 3 or 4)",
                "why": "Stable taper, exact integer stacks (base 3 = 14 total, 5 above the 9; base 4 = 30 total, 14 above the 16). Fewer carriers per footprint than a filled rectangular block, better if the group hops as a unit.",
            },
            {
                "rank": 4,
                "name": "5-cup pentagonal nest",
                "why": "Still a raised cup, more load share (1/5 each), but shallower, closer to falling through, and pentagons do not tile the plane.",
            },
        ],
        "checked_and_worse_or_not_a_top_stack": [
            "n=6 hexagon around a center: coplanar pack, not 'cars on top'.",
            "n>=7 ring: hole too wide, same-size rider falls through.",
            "Single column (1-on-1): no cup, laterally unstable (Earnshaw if only charge; no geometry lock).",
            "Simple cubic / directly stacked square or unnested brick layers: packing ceiling pi/6 ≈ 0.5236, worse than 0.7405, weaker nest.",
            "Isolated 4+1 only: 1 above, 0 sides, 0 second stack.",
        ],
        "public_label": "PUBLIC: equal-sphere cups, FCC, HCP, pyramids, hex, square, triangle, ring, column, brick, simple cubic. the: the path-carrier / Syldrun / charge-assist / half-pipe ricochet-hop-drop-in use of those packings (#258 and pulled rows). Optional-derived preference for a filled FCC block vs a free pyramid is a numbered choice, not a new unique row.",
        "choice_1": (
            "CHOICE 1 (optional analysis, not a new invention row): prefer a "
            "path-window-filling FCC / square-cup block of the 4-groups when the "
            "goal is count per footprint and volume."
        ),
        "choice_2": (
            "CHOICE 2 (optional analysis, not a new invention row): prefer a "
            "finite square pyramid (base 3 = 14 or base 4 = 30) when the group "
            "must hop or drop as a unit and a taper is more stable at the edges."
        ),
    }

    ev_check = {"official": OFFICIAL, "moved": False, "note": "This sweep is packing / stability / load-share geometry. It does not score ev and does not move official leftovers."}

    return {
        "id": "STEP4-STACK-CUP-FORMATION-SWEEP--2026-11-23",
        "as_of": ", America/Los_Angeles",
        "tag": "",
        "inventorship": "100% the project. review is not a co-inventor.",
        "nothing_filed": True,
        "no_drawings_or_claims_changes": True,
        "unique_row_primary": 258,
        "knob": "HSTACKCUP1",
        "public_knob": "PSTACKCUP1",
        "build_identification": {
            "primary": "#258 / HSTACKCUP1 (stacked-cup packing of path carriers)",
            "why": " 'grp of 4 to carry one' and 'cars on top' match  four cars sitting in the open cup / bowl in the middle of a packed group.",
            "quotes": [
                {
                    "tag": "",
                    "when": ", America/Los_Angeles",
                    "text": ".",
                },
                {
                    "tag": "",
                    "when": ", America/Los_Angeles",
                    "text": ".",
                },
                {
                    "tag": "",
                    "when": ", America/Los_Angeles",
                    "text": ".",
                },
                {
                    "tag": "",
                    "when": ", America/Los_Angeles",
                    "text": ".",
                },
                {
                    "tag": "",
                    "when": ", America/Los_Angeles",
                    "text": "",
                },
            ],
            "related_not_the_referent": [
                "#148 /  is the earlier cars-on-path throttle metaphor (walk / bike / car through traffic), not the 4-carry-1 cup.",
                "#259 / – puts no-fade fuel especially on top-layer carriers — application of the top layer, not a second cup mechanism.",
                "#260 / – is the store-feed dock / moving-window load of already-logged stacked-cup groups.",
                " is Syldrun traffic-lane coordination, not the cup.",
            ],
            "ambiguity": "Not ambiguous on the 4-carry-1 cup. The packing sweep is applied to #258 and cross-applied to the related rows above. It is not a second unique row.",
        },
        "assumptions": {
            "A1": "Carriers are treated as equal-size spheres (or compact bodies of the same bounding diameter). Real path-carrier shape is OPEN / needs_sim.",
            "A2": "Ideal even load share is 1/n of one rider per supporter. Contact stiffness and real weight are OPEN / needs_sim. These are path carriers, not a claim about stacking highway automobiles.",
            "A3": "Charge / maglev assist is not relied on for the official hold. Prior illustration (not official ev): air-breakdown electrostatic pressure is far below a 1000 kg class weight. Earnshaw: passive charge or maglev alone is not stable. The cup is a geometry hold while the lower group stays packed.",
            "A4": "Worst vacancy scenario: one of four supporters leaves and is not immediately replaced (arithmetic occupancy 0.75). That is not a measured leave rate.  drop-in is the counter.",
            "A5": "Mid gap = 10% extra pitch; worst gap = 20% extra pitch. These are labeled working assumptions for 'just enough space', not measured Syldrun gaps.",
            "A6": "Real path width, height, and half-pipe radius are OPEN / needs_sim. Box counts are for illustrative windows in units of carrier diameter D, and scale with any later measured W, L, H.",
            "A7": "Best run is the geometric packing ceiling (over-capped). It is not a promised operating fill and is always less than a 100% volume fill (FCC/HCP ceiling is 74.05% for equal spheres).",
        },
        "cup_geometry_equal_spheres": cups,
        "isolated_group": {str(n): sides_above_isolated(n) for n in range(3, 8)},
        "square_pyramids": pyramids,
        "tetrahedral_pyramids": tetras,
        "phi_fcc_hcp": PHI_FCC,
        "phi_simple_cubic": PHI_SC,
        "phi_with_gap": {
            "best_g0": PHI_FCC,
            "mid_g010": PHI_FCC / ((1.10) ** 3),
            "worst_g020": PHI_FCC / ((1.20) ** 3),
        },
        "layers_vs_height_over_D": layer_vs_H,
        "illustrative_boxes": {
            "note": "W, L, H in units of carrier diameter D. Mid window is 4D x 10D x 4D. Wide/tall is 6D x 10D x 6D.",
            "mid_window_4x10x4": mid_summary,
            "wide_tall_6x10x6": wide_summary,
        },
        "sides": sides,
        "losses_and_his_counters": [
            {"loss": "One lower carrier leaves and the cup opens", "worst": "Rider can fall or jam if no refill", "mid": "Syldrun holds spacing; a top carrier drop-in () reforms a 3- or 4-cup", "best": "Drop-in is already in place before the gap opens; walls also back the cup", "counter": " top-down replace; Syldrun timing (control only, invents no force)"},
            {"loss": "Packing too tight jams jumps or path flow", "worst": "Solid jam, no hop-off", "mid": "10% extra pitch (A5) plus reserved empty seats for maneuvers", "best": "Syldrun 'just enough space' () with timed hops ()", "counter": "The Syldrun spacing; hop / ricochet / drop-off; #164 / #257"},
            {"loss": "Charge or maglev assist fades or is weak", "worst": "Treat assist as ~0; only geometry holds, and only while packed", "mid": "Geometry cup + walls / ceiling do the hold; assist is optional leftover", "best": "Assist may reduce contact load but is still stored energy, never new energy", "counter": "Do not rely on #251 /  for the official hold; recapture leftover if used"},
            {"loss": "Earnshaw / no lateral lock", "worst": "A column or a loose group drifts or stacks tip", "mid": "Cup nest + half-pipe walls", "best": "Closed path (walls and ceiling) plus packed nest", "counter": " half-pipe walls and ceiling; #177 / #257"},
            {"loss": "Missed group-to-group hop or ricochet", "worst": "Spends stored energy and can drop a carrier", "mid": "Timed hops, some misses counted", "best": "Syldrun timing with walls as backstops, still not 100%", "counter": " / ; leftover recapture; no over-unity"},
            {"loss": "Path height or width smaller than assumed boxes", "worst": "Only the isolated 4+1 fits (1 on top, 0 sides, 0 second stack)", "mid": "Counts must be recomputed from a measured window (A6)", "best": "A tall / wide window fills toward the FCC / HCP ceiling", "counter": "OPEN: measure the path cross-section; do not invent W or H"},
        ],
        "ranking": ranking,
        "step4_apply": {
            "new_unique_row": False,
            "logged_as": "Packing / formation / size sweep of already-logged #258, cross-applied, not a second mechanism.",
            "rows_affected": [
                "#258 HSTACKCUP1 (primary)",
                "#251 HIONCV1 (electron add / knockoff lift assist; not the official hold)",
                "#224 HCAPSULE1 (carriers / capsules)",
                "#257 HCAPDEGJ1 (jumps, pins to wall or ceiling)",
                "#177 HHPPIPE1 (half-pipe walls)",
                "#164 HJAMHOP1 (hop-a-long)",
                "#148 path / throttle cars-on-path metaphor",
                "#170 HLANESH1 (lanes)",
                "#76 / #194 / #196 artillery family (timed with hops / ricochets)",
                "#259 no-fade fuel especially on top-layer carriers",
                "#260 store-feed dock of stacked-cup groups",
                "HSYLCTL1 Syldrun control only, invents no capacity",
            ],
            "leftovers": "Unchanged. Path cap 1.167, store-feed 1.198 / 1.258, energy door 1.875 vs 2.8, CARD1 mid 4.888 vs 5.000 and best 18.476 vs 21.238, ev 1.609, stack 1.969, #238 29.792 of 32. Caps 32 and 20 respected. CARD1, CARD2, SYL-S1, SYL-S2 stay open. This sweep does not close a leftover door.",
            "ev_check": ev_check,
            "C_M_P": "Commercial / Private packing of path carriers. No new military row. Standing dual-use flag on the Syldrun security stack is unchanged and is not expanded by this packing study.",
        },
        "lawyer_flags": [
            "No claims or drawings were changed this run. If the owner later wants to claim a specific packed arrangement of path carriers (as distinct from public sphere packing), a provisional supplement may be needed later — not drafted here.",
            "These are path carriers, not a design for stacking highway automobiles. Do not read the results as a road-vehicle stacking safety case.",
            "No new destructive or remote-payload issue. Standing counsel flags on #142 and on military / dual-use of the security stack are unchanged.",
        ],
        "headline_numbers_his_only": True,
        "needs_sim_open": [
            "Real carrier shape, mass, and stiffness",
            "Measured path width, height, and half-pipe radius",
            "Measured Syldrun operating gap",
            "Leave rate of lower-group members and drop-in success rate",
            "Hop / ricochet success rate (do not invent a catch or hit rate)",
            "Any ev or leftover-door close (none claimed)",
        ],
    }


def _font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, font, width):
    words = text.split
    lines, cur = [], ""
    for w in words:
        trial = w if not cur else cur + " " + w
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


# green = most important → red = least
C_BG = (12, 14, 16)
C_GREEN = (46, 204, 113)      # most important
C_GREEN_DK = (20, 90, 50)
C_LIME = (160, 230, 80)
C_YELLOW = (241, 196, 15)
C_ORANGE = (230, 126, 34)
C_RED = (231, 76, 60)         # least important
C_MUTED = (180, 184, 190)
C_WHITE = (245, 246, 247)
C_LINE = (40, 48, 52)


def draw_card(pages_spec, paths):
    """pages_spec: list of {title, blocks:[{color, size, bold, text, gap}]}"""
    W = 1080
    M = 48
    out_paths = []
    for i, page in enumerate(pages_spec, 1):
        # measure height
        img = Image.new("RGB", (W, 200), C_BG)
        d = ImageDraw.Draw(img)
        y = 0
        # dummy measure pass with a tall canvas later
        # compute:
        y = 36
        fb = _font(FONT_BOLD, 36)
        fr = _font(FONT_REG, 28)
        # title can wrap
        for line in wrap(d, page["title"], fb, W - 2 * M):
            y += 44
        y += 40  # subtitle
        y += 18  # rule
        for blk in page["blocks"]:
            font = _font(FONT_BOLD if blk.get("bold") else FONT_REG, blk["size"])
            lines = wrap(d, blk["text"], font, W - 2 * M)
            lh = int(blk["size"] * 1.28)
            y += len(lines) * lh + blk.get("gap", 14)
        y += 8 + 12 + 40 + 80  # footer rule + 28px line + pad
        H = y + 80
        img = Image.new("RGB", (W, H), C_BG)
        d = ImageDraw.Draw(img)
        y = 36
        # header bar
        d.rectangle([0, 0, W, 8], fill=C_GREEN)
        title_f = _font(FONT_BOLD, 36)
        sub_f = _font(FONT_REG, 28)
        for line in wrap(d, page["title"], title_f, W - 2 * M):
            d.text((M, y), line, font=title_f, fill=C_GREEN)
            y += 44
        d.text((M, y), page.get("sub", f"  ·  card {i} of {len(pages_spec)}  ·  "), font=sub_f, fill=C_MUTED)
        y += 40
        d.line([M, y, W - M, y], fill=C_LINE, width=2)
        y += 18
        for blk in page["blocks"]:
            font = _font(FONT_BOLD if blk.get("bold") else FONT_REG, blk["size"])
            lines = wrap(d, blk["text"], font, W - 2 * M)
            lh = int(blk["size"] * 1.28)
            for line in lines:
                d.text((M, y), line, font=font, fill=blk["color"])
                y += lh
            y += blk.get("gap", 14)
        # footer
        y += 8
        d.line([M, y, W - M, y], fill=C_LINE, width=2)
        y += 12
        foot = _font(FONT_REG, 28)
        d.text((M, y), "100% the project  ·  nothing filed  ·  no claims changed", font=foot, fill=C_MUTED)
        # crop with room for 28px glyph descent plus pad
        final_h = y + 80
        img = img.crop((0, 0, W, final_h))
        path = paths[i - 1]
        img.save(path, "PNG", optimize=True)
        path.chmod(0o600)
        out_paths.append(str(path))
        print("wrote", path, img.size)
    return out_paths


def make_cards(R: dict) -> list:
    mid = R["illustrative_boxes"]["mid_window_4x10x4"]
    wide = R["illustrative_boxes"]["wide_tall_6x10x6"]
    phi = R["phi_with_gap"]
    layers = {row["H_over_D"]: row for row in R["layers_vs_height_over_D"]}

    def ccount(box_run, form, run):
        d = box_run[run][form]
        return d["count"], d["layers"], d["layer_counts"]

    # mid window square fcc
    w_c, w_l, w_lc = ccount(mid, "square_fcc", "worst")
    m_c, m_l, m_lc = ccount(mid, "square_fcc", "mid")
    b_c, b_l, b_lc = ccount(mid, "square_fcc", "best")
    w_v = mid["worst"]["square_fcc"]["vacant_1_of_4_count_assumption"]
    # wide
    ww_c, ww_l, ww_lc = ccount(wide, "square_fcc", "worst")
    wm_c, wm_l, wm_lc = ccount(wide, "square_fcc", "mid")
    wb_c, wb_l, wb_lc = ccount(wide, "square_fcc", "best")
    ww_v = wide["worst"]["square_fcc"]["vacant_1_of_4_count_assumption"]
    # mid hcp for comparison
    h_b = mid["best"]["hcp"]["count"]
    h_m = mid["mid"]["hcp"]["count"]
    h_w = mid["worst"]["hcp"]["count"]
    sc_b = mid["best"]["simple_cubic"]["count"]

    p1 = {
        "title": "Cars on top — packing results",
        "blocks": [
            {"color": C_GREEN, "size": 32, "bold": True, "text": "Build: #258 HSTACKCUP1 (path carriers, not highway cars). Not ambiguous.", "gap": 10},
            {"color": C_WHITE, "size": 28, "bold": False, "text": "The words, : “.”  () asks how many more stacks, sides, and above, and the best group size and formation, applied to all of step4.", "gap": 16},
            {"color": C_GREEN, "size": 32, "bold": True, "text": "Best group: 4. Best formation: the 4-cup, tiled as a square nest (FCC 100) — same 74.05% ceiling as hex / HCP.", "gap": 10},
            {"color": C_LIME, "size": 28, "bold": False, "text": "A lone group of 4 carries exactly 1 on top, 0 on the sides, and 0 second stacks on that single rider. More above requires neighboring cups so the top layer forms a new cup. Sides need a wall or a neighbor (half-pipe can back two banks). Path width and height are not measured (OPEN).", "gap": 16},
            {"color": C_GREEN, "size": 32, "bold": True, "text": "Worst / mid / best — isolated 4-cup", "gap": 8},
            {"color": C_RED, "size": 28, "bold": False, "text": "Worst: 1 on top if the 4 stay packed; 0 if one lower leaves and is not replaced. 0 sides. 0 second stack.", "gap": 6},
            {"color": C_YELLOW, "size": 28, "bold": False, "text": "Mid: 1 on top; 0–2 wall-backed side sitters if a half-pipe is present (count needs pipe radius). Drop-in () reforms the cup if one lower leaves.", "gap": 6},
            {"color": C_GREEN, "size": 28, "bold": False, "text": "Best (over-capped geometry): still 1 on top for a lone 4; further layers only once groups are tiled. Charge assist is not counted as extra seats.", "gap": 16},
            {"color": C_GREEN, "size": 32, "bold": True, "text": "Tiled fill of an illustrative path window (units of carrier diameter D — not a measured path)", "gap": 8},
            {"color": C_WHITE, "size": 28, "bold": False, "text": f"Window 4D × 10D × 4D, 4-cup FCC. Best (0% extra gap): {b_c} carriers in {b_l} layers {b_lc}. Mid (10% gap, assumption): {m_c} in {m_l} layers {m_lc}. Worst (20% gap): {w_c} in {w_l} layers {w_lc}; if 1 of 4 seats is also empty (arithmetic, not a measured rate): {w_v}.", "gap": 10},
            {"color": C_WHITE, "size": 28, "bold": False, "text": f"Window 6D × 10D × 6D, 4-cup FCC. Best: {wb_c} in {wb_l} layers {wb_lc}. Mid: {wm_c} in {wm_l} layers {wm_lc}. Worst: {ww_c} in {ww_l} layers {ww_lc}; with 1-of-4 empty: {ww_v}.", "gap": 10},
            {"color": C_YELLOW, "size": 28, "bold": False, "text": f"Equal-sphere density ceiling (PUBLIC): best 74.05% (FCC/HCP). Mid with 10% gap: {phi['mid_g010']*100:.2f}%. Worst with 20% gap: {phi['worst_g020']*100:.2f}%. Direct column / simple cubic ceiling is only 52.36%. Volume fill is never 100%.", "gap": 16},
            {"color": C_GREEN, "size": 32, "bold": True, "text": "Top 3 runners-up", "gap": 8},
            {"color": C_LIME, "size": 28, "bold": True, "text": "1) 3-cup tetrahedral / hex HCP or FCC(111) — same 74.05% ceiling, tighter hole, no leftover cup if one supporter leaves unless a wall stands in.", "gap": 8},
            {"color": C_YELLOW, "size": 28, "bold": True, "text": "2) Square pyramid of the 4-cups (finite taper): base 3 = 14 total (5 above the 9); base 4 = 30 total (14 above the 16). Better as a hopping unit, fewer per footprint than a filled block.", "gap": 8},
            {"color": C_ORANGE, "size": 28, "bold": True, "text": "3) 5-cup pentagonal nest — still a raised cup, load share 1/5, but shallower, closer to falling through, and it does not tile the plane.", "gap": 16},
            {"color": C_RED, "size": 28, "bold": False, "text": "Checked and worse or not an on-top stack: 6-around is coplanar (not on top); 7+ rings fall through; a 1-on-1 column has no cup; unnested brick or simple cubic is a lower 52% ceiling; a lone 4+1 cannot add a second stack.", "gap": 8},
        ],
    }

    p2 = {
        "title": "Sides, stacks, losses, step4",
        "blocks": [
            {"color": C_GREEN, "size": 32, "bold": True, "text": "How many stacks above, by path height (4-cup FCC, 0 gap, large floor)", "gap": 8},
            {"color": C_WHITE, "size": 28, "bold": False, "text": "Height 2D: {0} layers (base + little or no extra). 3D: {1}. 4D: {2}. 6D: {3}. 8D: {4}. 10D: {5}. Mid 10% gap cuts a layer in some heights. Real height is OPEN.".format(
                layers[2]["square_fcc_layers_gap0"],
                layers[3]["square_fcc_layers_gap0"],
                layers[4]["square_fcc_layers_gap0"],
                layers[6]["square_fcc_layers_gap0"],
                layers[8]["square_fcc_layers_gap0"],
                layers[10]["square_fcc_layers_gap0"],
            ), "gap": 10},
            {"color": C_YELLOW, "size": 28, "bold": False, "text": f"Same heights for 3-cup HCP (slightly taller layer pitch): 2D={layers[2]['hcp_layers_gap0']}, 3D={layers[3]['hcp_layers_gap0']}, 4D={layers[4]['hcp_layers_gap0']}, 6D={layers[6]['hcp_layers_gap0']}, 8D={layers[8]['hcp_layers_gap0']}, 10D={layers[10]['hcp_layers_gap0']}.", "gap": 16},
            {"color": C_GREEN, "size": 32, "bold": True, "text": "Load share and stability (equal-sphere cups)", "gap": 8},
            {"color": C_WHITE, "size": 28, "bold": False, "text": "3-cup: each supporter takes 1/3 of the rider; tightest hole; not still a cup if one leaves. 4-cup: 1/4 each; still a 3-cup if one leaves. 5-cup: 1/5 each; shallower; one leave still leaves a 4-cup, but 5 does not tile. 6 is coplanar. 7+ falls through.", "gap": 16},
            {"color": C_GREEN, "size": 32, "bold": True, "text": "Losses and the counters (worst / mid / best)", "gap": 8},
            {"color": C_ORANGE, "size": 28, "bold": False, "text": "Lower car leaves: worst the cup opens; mid/best a top car drops in () and Syldrun keeps spacing. Tight jam: the “just enough space,” hops, and ricochets (, ). Weak charge / maglev: do not rely on it; geometry and walls hold; assist is leftover stored energy, never new energy (Earnshaw). Missed hop: count the miss, recapture leftover, not 100%. Unknown path size: recompute from a measured window; do not invent W or H.", "gap": 16},
            {"color": C_GREEN, "size": 32, "bold": True, "text": "Applied against all of step4 — no new unique row", "gap": 8},
            {"color": C_WHITE, "size": 28, "bold": False, "text": "Primary #258. Pulled, not duplicated: #251, #224, #257, #177, #164, #148, #170, #76/#194/#196, #259, #260, HSYLCTL1 (control only). Official leftovers unchanged: path 1.167, store-feed 1.198 / 1.258, energy door 1.875 vs 2.8, CARD1 mid 4.888 vs 5.000 and best 18.476 vs 21.238, ev 1.609, stack 1.969, #238 29.792 of 32. Caps 32 and 20 respected. CARD1, CARD2, SYL-S1, SYL-S2 stay open.", "gap": 16},
            {"color": C_YELLOW, "size": 28, "bold": False, "text": "CHOICE 1 (analysis, not a new row): fill the path window with an FCC block of the 4-cups when the goal is count per volume. CHOICE 2: use a finite square pyramid (14 or 30) when the group hops as a unit. Public packings are PUBLIC. Only the use is claimable.", "gap": 16},
            {"color": C_ORANGE, "size": 28, "bold": True, "text": "Lawyer flags (no draft this run): a provisional supplement may later be needed if required to claim a specific packed arrangement as distinct from public sphere packing — not drafted. These are path carriers, not stacked highway cars. No new destructive-payload issue. Standing security-stack dual-use flag is unchanged. No drawings or claims files were changed.", "gap": 10},
            {"color": C_RED, "size": 28, "bold": False, "text": "Open / needs_sim: real carrier shape and mass; measured path width, height, and pipe radius; measured Syldrun gap; leave rate and drop-in success; hop success (no invented catch rate); any ev close (none claimed). Content and checks only. Nothing filed.", "gap": 8},
        ],
    }

    paths = [
        CARDS / "STACK-CUP-FORMATION--01.png",
        CARDS / "STACK-CUP-FORMATION--02.png",
    ]
    return draw_card([p1, p2], paths)


def write_markdown(R: dict, card_paths: list) -> Path:
    mid = R["illustrative_boxes"]["mid_window_4x10x4"]
    wide = R["illustrative_boxes"]["wide_tall_6x10x6"]
    phi = R["phi_with_gap"]
    lines = []
    a = lines.append
    a("# Step-4 packing sweep —  — #258 HSTACKCUP1")
    a("")
    a("As of , America/Los_Angeles. 100% the project. review is not a co-inventor. Nothing filed. No drawings or claims changes this run.")
    a("")
    a("## 1. Which build")
    a("")
    a("Primary: unique row **#258 / HSTACKCUP1** (stacked-cup packing of path carriers). Not ambiguous. ’s “grp of 4 to carry one” and “the cars on top” match the  words.")
    a("")
    for q in R["build_identification"]["quotes"]:
        a(f"- **{q['tag']}** ({q['when']}): “{q['text']}”")
    a("")
    a("Related, not the referent of the 4-carry-1 cup:")
    a("")
    for x in R["build_identification"]["related_not_the_referent"]:
        a(f"- {x}")
    a("")
    a("This is a packing / formation / size sweep of already-logged #258, cross-applied, not a second unique row.")
    a("")
    a("## 2. Public geometry (not claimable standing alone)")
    a("")
    a("Equal-size spheres, mutually touching supports in a regular n-gon. Only n = 3, 4, 5 form a raised same-size cup. n = 6 is coplanar. n ≥ 7 falls through.")
    a("")
    a("| n | kind | height / r | hole margin / r | load share | still a cup if one leaves |")
    a("|---|---|---|---|---|---|")
    for n, g in R["cup_geometry_equal_spheres"].items:
        h = "—" if g["center_height_over_r"] is None else f"{g['center_height_over_r']:.4f}"
        a(f"| {n} | {g['kind']} | {h} | {g['hole_margin_over_r']:.4f} | 1/{n} | {g['still_a_cup_if_one_leaves']} |")
    a("")
    a(f"FCC / HCP volume ceiling (PUBLIC, Kepler): {R['phi_fcc_hcp']:.6f} (74.05%). Simple cubic / unnested column: {R['phi_simple_cubic']:.6f} (52.36%). With labeled gap assumptions: mid 10% → {phi['mid_g010']:.6f}; worst 20% → {phi['worst_g020']:.6f}.")
    a("")
    a("Square 4-cup nesting in 3D is the (100) view of FCC, so it reaches the same densest-known equal-sphere ceiling as hex / HCP layers.")
    a("")
    a("## 3. Isolated group, pyramids, sides")
    a("")
    a("A lone group of 4 carries exactly 1 on top, 0 on the sides without a wall or neighbor, and 0 second stacks on that single rider. A second layer above needs neighboring cups.")
    a("")
    a("Square pyramids (sum of squares):")
    a("")
    a("| base n | base count | on top (all upper layers) | total |")
    a("|---|---|---|---|")
    for p in R["square_pyramids"]:
        a(f"| {p['base_n']} | {p['base_count']} | {p['on_top_all_upper_layers']} | {p['square_pyramid_total']} |")
    a("")
    a("Tetrahedral / triangular pyramids:")
    a("")
    a("| n | base triangle | on top | total |")
    a("|---|---|---|---|")
    for p in R["tetrahedral_pyramids"]:
        a(f"| {p['n']} | {p['base_triangle']} | {p['on_top_all_upper_layers']} | {p['tetrahedral_total']} |")
    a("")
    a(R["sides"]["wall_half_cup_PUBLIC"])
    a("")
    a(R["sides"]["ceiling"])
    a("")
    a("## 4. Illustrative path windows (W, L, H in units of D; not a measured path)")
    a("")
    a("Assumptions A1–A7 are in the JSON. Mid gap 10% and worst gap 20% are working assumptions, not measured Syldrun gaps. Worst also shows floor(count×0.75) as the arithmetic of one-in-four supporters gone, not a measured leave rate.")
    a("")
    for label, box in (("mid window 4D × 10D × 4D", mid), ("wide/tall 6D × 10D × 6D", wide)):
        a(f"### {label}")
        a("")
        a("| run | formation | count | layers | packing frac in box | 1-of-4 vacant (worst only) |")
        a("|---|---|---|---|---|---|")
        for run in ("worst", "mid", "best"):
            for form, d in box[run].items:
                vac = d.get("vacant_1_of_4_count_assumption", "—")
                a(f"| {run} | {form} | {d['count']} | {d['layers']} | {d['packing_frac_in_box']:.4f} | {vac} |")
        a("")
    a("Layers vs height (large floor, 4-cup FCC and 3-cup HCP, 0 gap):")
    a("")
    a("| H / D | FCC layers | HCP layers | simple-cubic layers | FCC layers @ 10% gap | FCC layers @ 20% gap |")
    a("|---|---|---|---|---|---|")
    for row in R["layers_vs_height_over_D"]:
        a(f"| {row['H_over_D']} | {row['square_fcc_layers_gap0']} | {row['hcp_layers_gap0']} | {row['simple_cubic_layers_gap0']} | {row['square_fcc_layers_gap010']} | {row['square_fcc_layers_gap020']} |")
    a("")
    a("## 5. Ranking")
    a("")
    a(f"**Best group size:** {R['ranking']['best_group_size']}.")
    a("")
    a(R["ranking"]["best_formation"])
    a("")
    a("Why 4:")
    a("")
    for x in R["ranking"]["why_4"]:
        a(f"- {x}")
    a("")
    a("Runners-up:")
    a("")
    for r in R["ranking"]["runners_up"]:
        a(f"- **#{r['rank']-1 if r['rank']>1 else r['rank']} {r['name']}:** {r['why']}" if False else f"- {r['name']}: {r['why']}")
    a("")
    a("Checked and worse or not an on-top stack:")
    a("")
    for x in R["ranking"]["checked_and_worse_or_not_a_top_stack"]:
        a(f"- {x}")
    a("")
    a(R["ranking"]["public_label"])
    a("")
    a(R["ranking"]["choice_1"])
    a("")
    a(R["ranking"]["choice_2"])
    a("")
    a("## 6. Losses and the counters")
    a("")
    for L in R["losses_and_his_counters"]:
        a(f"- **{L['loss']}.** Worst: {L['worst']}. Mid: {L['mid']}. Best: {L['best']}. Counter: {L['counter']}")
    a("")
    a("## 7. Step-4 apply")
    a("")
    a("No new unique row. " + R["step4_apply"]["logged_as"])
    a("")
    a("Rows affected / pulled:")
    a("")
    for x in R["step4_apply"]["rows_affected"]:
        a(f"- {x}")
    a("")
    a(R["step4_apply"]["leftovers"])
    a("")
    a(R["step4_apply"]["C_M_P"])
    a("")
    a("## 8. Lawyer flags (no draft)")
    a("")
    for x in R["lawyer_flags"]:
        a(f"- {x}")
    a("")
    a("## 9. Open / needs_sim")
    a("")
    for x in R["needs_sim_open"]:
        a(f"- {x}")
    a("")
    a("## 10. Cards")
    a("")
    for p in card_paths:
        a(f"- {p}")
    a("")
    a("Official leftovers unchanged. CARD1 and CARD2 stay open. SYL-S1 and SYL-S2 stay open. needs_sim / needs_measurement. Nothing filed.")
    a("")
    path = OUT / "STEP4-STACK-CUP-FORMATION-SWEEP--2026-11-23.md"
    path.write_text("\n".join(lines))
    path.chmod(0o600)
    return path


def main:
    R = build_report
    # drop bulky per-layer arrays from the written JSON's box table? already slim in illustrative_boxes.
    # Keep cups etc. Don't include raw mid_box per_layer of unslimmed boxes — already slim.
    jpath = OUT / "STEP4-STACK-CUP-FORMATION-SWEEP--2026-11-23.json"
    jpath.write_text(json.dumps(R, indent=2, default=str))
    jpath.chmod(0o600)
    card_paths = make_cards(R)
    mpath = write_markdown(R, card_paths)
    print("JSON", jpath)
    print("MD", mpath)
    print("CARDS", card_paths)
    return R, card_paths


if __name__ == "__main__":
    main
