#!/usr/bin/env python3
""" /  /  throughput redo of #258 HSTACKCUP1.

Goal: maximize carriers moved through the path per unit time (and per
cross-section), by upscaling the 4+1 cup and, per , covering the
sky and the entire path in all directions. Hypothetical tables only, in
units of D. No invented real path dimensions. Official ev leftovers
are not moved. Public packings are PUBLIC; the use is the.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve.parent))
from s4b_stack_cup_formation_t2696u import (
    PHI_FCC,
    PHI_SC,
    pack_box_square_fcc,
    pack_box_hcp,
    pack_box_simple_cubic,
    pack_box_brick_2d_then_stack,
    square_pyramid_count,
    tetrahedral_count,
    cup_geometry,
)

OUT = Path("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20")
CARDS = Path("/workspace/cards")
FONT_REG = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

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

GAPS = {"best": 0.0, "mid": 0.10, "worst": 0.20}
# Mid/worst inter-group headway for SEPARATE units only, in units of D.
# Labeled assumptions, not measured Syldrun gaps.
HEADWAY_D = {"best": 0.0, "mid": 0.5, "worst": 1.0}

# Hypothetical window sizes (all in units of carrier diameter D).
WS = [2, 3, 4, 5, 6, 8, 10, 12]
HS = [2, 3, 4, 5, 6, 8, 10, 12]
LS = [2, 4, 8, 10, 16]  # along-path length of the counted window


def n_line(length: float, p: float, D: float = 1.0) -> int:
    """How many centers fit in [r, length-r] at pitch p."""
    if length < D or p <= 0:
        return 0
    return max(0, int(math.floor((length - D) / p + 1e-12)) + 1)


def sc_counts(W, L, H, gap, D=1.0):
    p = D * (1.0 + gap)
    nr, nc, nh = n_line(W, p, D), n_line(L, p, D), n_line(H, p, D)
    return {"n_row": nr, "n_col": nc, "n_height": nh, "total": nr * nc * nh, "pitch": p}


def fcc_layer_gain(H, gap, D=1.0):
    p = D * (1.0 + gap)
    z = p / math.sqrt(2.0)
    nh_sc = n_line(H, p, D)
    nh_fcc = n_line(H, z, D)  # same formula: first at r, then +z_pitch
    # n_line uses pitch in the same axis; for height the 'length' is H and pitch is z
    # Wait: n_line(H, z, D) uses (H-D)/z + 1, which is correct for centers at r, r+z, ...
    return {"n_height_sc": nh_sc, "n_height_fcc": nh_fcc, "layer_gain": nh_fcc - nh_sc,
            "z_pitch_fcc": z, "z_pitch_sc": p}


def pack_cylinder(diam, L, gap, kind="fcc", D=1.0, half=False):
    """Spheres whose centers stay >= r from a circular (or semi-circular) wall
    and from the ends of a length-L tube. kind: fcc | sc | hcp.
    Hypothetical pipe; real pipe radius is OPEN.
    """
    p = D * (1.0 + gap)
    r = D / 2.0
    R = diam / 2.0
    if diam < D or L < D:
        return {"count": 0, "layers": 0, "per_layer": [], "formation": kind, "half": half}
    # place a 3D lattice and keep points inside the circle (y-z or x-z plane).
    # Cylinder axis along L (y). Cross-section in x-z, center at (diam/2, H_center).
    # Use height = diam for a full pipe; for half-pipe z >= 0 from a floor
    # through the diameter (centers z >= r, x in the semicircle).
    if kind == "sc":
        rec = pack_box_simple_cubic(diam, L, diam, D=D, gap=gap)
    elif kind == "hcp":
        rec = pack_box_hcp(diam, L, diam, D=D, gap=gap)
    else:
        rec = pack_box_square_fcc(diam, L, diam, D=D, gap=gap)
    # Filter each layer's count by testing the lattice. Re-run generation
    # by reconstructing from the same rules and testing centers.
    # Simpler: walk the same lattice as the box packers and test x,z in circle.
    cx, cz = R, R
    kept_layers = []
    total = 0
    if kind == "sc":
        xs, ys, zs = [], [], []
        x = r
        while x <= diam - r + 1e-12:
            xs.append(x); x += p
        y = r
        while y <= L - r + 1e-12:
            ys.append(y); y += p
        z = r
        while z <= diam - r + 1e-12:
            zs.append(z); z += p
        for k, z in enumerate(zs):
            n = 0
            for x in xs:
                if (x - cx) ** 2 + (z - cz) ** 2 <= (R - r) ** 2 + 1e-12:
                    if (not half) or (z >= cz - 1e-12):
                        n += len(ys)
            kept_layers.append({"k": k, "z": z, "n": n})
            total += n
    elif kind == "hcp":
        rec2 = pack_box_hcp(diam, L, diam, D=D, gap=gap)
        # We need actual centers. Rebuild:
        y_pitch = p * math.sqrt(3.0) / 2.0
        z_pitch = p * math.sqrt(6.0) / 3.0
        k = 0
        while True:
            z = r + k * z_pitch
            if z > diam - r + 1e-12:
                break
            layer_parity = k % 2
            n = 0
            y = r
            j = 0
            while y <= L - r + 1e-12:
                origin = ((j % 2) * (p / 2.0)) + (layer_parity * (p / 2.0))
                m = 0
                while True:
                    x = r + origin + m * p
                    if x < r - 1e-12:
                        m += 1
                        continue
                    if x > diam - r + 1e-12:
                        break
                    if (x - cx) ** 2 + (z - cz) ** 2 <= (R - r) ** 2 + 1e-12:
                        if (not half) or (z >= cz - 1e-12):
                            n += 1
                    m += 1
                    if m > 500:
                        break
                y += y_pitch
                j += 1
            kept_layers.append({"k": k, "z": z, "n": n})
            total += n
            k += 1
            if k > 200:
                break
    else:
        # FCC 100
        z_pitch = p / math.sqrt(2.0)
        xs0, ys0 = [], []
        x = r
        while x <= diam - r + 1e-12:
            xs0.append(x); x += p
        y = r
        while y <= L - r + 1e-12:
            ys0.append(y); y += p
        k = 0
        while True:
            z = r + k * z_pitch
            if z > diam - r + 1e-12:
                break
            off = (p / 2.0) if (k % 2) else 0.0
            xs = [a + off for a in xs0 if r - 1e-12 <= a + off <= diam - r + 1e-12]
            ys = [a + off for a in ys0 if r - 1e-12 <= a + off <= L - r + 1e-12]
            n = 0
            for x in xs:
                if (x - cx) ** 2 + (z - cz) ** 2 <= (R - r) ** 2 + 1e-12:
                    if (not half) or (z >= cz - 1e-12):
                        n += len(ys)
            kept_layers.append({"k": k, "z": z, "n": n})
            total += n
            k += 1
            if k > 200:
                break
    return {
        "count": total,
        "layers": len([L for L in kept_layers if L["n"] > 0]),
        "per_layer": kept_layers,
        "formation": ("half_" if half else "cyl_") + kind,
        "diam": diam,
        "L": L,
        "gap": gap,
        "half": half,
        "lambda": (total / L) if L else 0.0,
    }


def isolated_4p1_metrics(W, L, H, gap, headway_D, D=1.0, share=False):
    """Train of separate 4+1 units (no sharing), upscaled across the window
    as many non-overlapping 4+1 blocks as fit, plus a single-file trough case.
    Bounding box of one 4+1 at pitch p: width 2p, length 2p, height D + p/sqrt(2).
    Headway is extra length (and optionally side/sky clearance) between units.
    """
    p = D * (1.0 + gap)
    w_u = 2.0 * p
    l_u = 2.0 * p
    h_u = D + p / math.sqrt(2.0)
    # with headway on all sides for *separate* units
    pitch_w = w_u + headway_D * D
    pitch_l = l_u + headway_D * D
    pitch_h = h_u + headway_D * D
    nw = int(math.floor((W + 1e-12) / pitch_w)) if W >= w_u else 0
    # along a window of length L, how many units
    nl = int(math.floor((L + 1e-12) / pitch_l)) if L >= l_u else 0
    nh = int(math.floor((H + 1e-12) / pitch_h)) if H >= h_u else 0
    # a single trough file (one unit wide, one high) still needs length room
    n_trough = int(math.floor((L + 1e-12) / pitch_l)) if (W >= w_u and H >= h_u and L >= l_u) else 0
    n_upscaled = nw * nl * nh
    carriers_trough = n_trough * 5
    carriers_upscaled = n_upscaled * 5
    # line density of a continuous *stream* of such units (use pitch_l as period)
    lam_trough = (5.0 / pitch_l) if pitch_l else 0.0
    lam_upscaled = ((nw * nh * 5.0) / pitch_l) if pitch_l and nw and nh else 0.0
    return {
        "unit_box_Dp": [w_u, l_u, h_u],
        "units_wide": nw,
        "units_along": nl,
        "units_high": nh,
        "carriers_in_window_trough_only": carriers_trough,
        "carriers_in_window_upscaled_separate": carriers_upscaled,
        "lambda_trough": lam_trough,
        "lambda_upscaled_separate": lam_upscaled,
        "pitch_along": pitch_l,
    }


def slim_pack(p):
    return {
        "count": p["count"],
        "layers": p["layers"],
        "lambda": (p["count"] / p["box"][1]) if p.get("box") and p["box"][1] else 0.0,
        "packing_frac_in_box": round(p.get("packing_frac_in_box", 0.0), 6),
        "layer_counts": [L["n"] for L in p.get("per_layer", [])],
    }


def build_report:
    # ----- Hypothetical row / column / height tables -----
    # Standard counted length L=10 D (illustrative, not a measured path).
    L_std = 10.0
    tables = []
    for gname, gap in GAPS.items:
        for W in WS:
            for H in HS:
                sc = sc_counts(W, L_std, H, gap)
                fcc = pack_box_square_fcc(W, L_std, H, gap=gap)
                hcp = pack_box_hcp(W, L_std, H, gap=gap)
                lg = fcc_layer_gain(H, gap)
                rec = {
                    "run": gname,
                    "gap": gap,
                    "W_over_D": W,
                    "L_over_D": L_std,
                    "H_over_D": H,
                    "straight_grid": sc,
                    "fcc": {
                        "n_height": fcc["layers"],
                        "total": fcc["count"],
                        "layer_counts": [L["n"] for L in fcc["per_layer"]],
                        "lambda": fcc["count"] / L_std,
                        "packing_frac_in_box": fcc["packing_frac_in_box"],
                    },
                    "hcp": {
                        "n_height": hcp["layers"],
                        "total": hcp["count"],
                        "lambda": hcp["count"] / L_std,
                        "packing_frac_in_box": hcp["packing_frac_in_box"],
                    },
                    "layer_gain_fcc_vs_straight": {
                        "n_height_sc": lg["n_height_sc"],
                        "n_height_fcc": fcc["layers"],
                        "extra_layers": fcc["layers"] - sc["n_height"],
                        "extra_carriers": fcc["count"] - sc["total"],
                        "gain_ratio": (fcc["count"] / sc["total"]) if sc["total"] else None,
                    },
                }
                # first-layer row/col for FCC (even layer)
                if fcc["per_layer"]:
                    rec["fcc"]["n_row_layer0"] = fcc["per_layer"][0].get("nx")
                    rec["fcc"]["n_col_layer0"] = fcc["per_layer"][0].get("ny")
                rec["straight_grid"]["formula"] = (
                    "n_row=floor((W-D)/p)+1, n_col=floor((L-D)/p)+1, "
                    "n_height=floor((H-D)/p)+1, p=D(1+g), total=product"
                )
                tables.append(rec)

    # Compact highlight windows for the card and markdown
    highlight_keys = [(4, 4), (4, 6), (6, 6), (6, 8), (8, 8), (10, 10), (12, 12)]
    highlights = {}
    for gname in GAPS:
        highlights[gname] = []
        for W, H in highlight_keys:
            rec = next(r for r in tables if r["run"] == gname and r["W_over_D"] == W and r["H_over_D"] == H)
            highlights[gname].append(rec)

    # Formulas block
    formulas = {
        "pitch": "p = D * (1 + g), with g = 0 (best), 0.10 (mid, assumption A5), 0.20 (worst, assumption A5w)",
        "straight_grid_row": "n_row = floor((W - D)/p) + 1   (0 if W < D)",
        "straight_grid_col": "n_col = floor((L - D)/p) + 1   (0 if L < D)",
        "straight_grid_height": "n_height = floor((H - D)/p) + 1   (0 if H < D)",
        "straight_total": "N_sc = n_row * n_col * n_height",
        "fcc_height_pitch": "z_fcc = p / sqrt(2)",
        "fcc_n_height": "n_height_fcc = floor((H - D)/z_fcc) + 1",
        "hcp_height_pitch": "z_hcp = p * sqrt(2/3) = p * sqrt(6)/3",
        "line_density": "lambda = N / L   (carriers per unit length, here per D when L is in D)",
        "throughput": "Q = lambda * v = N * v / L    (carriers per unit time). v is OPEN / needs_sim; we report Q/v = lambda.",
        "crossover": "A lower-density combo beats a higher-density combo only if its speed ratio exceeds the inverse density ratio: v_low/v_high > lambda_high/lambda_low.",
        "vacancy_worst": "Optional worst occupancy 0.75 is the arithmetic of one-in-four supporters gone, not a measured leave rate.  drop-in is the counter.",
        "no_invented_dims": "W, L, H, and pipe diameter are hypothetical, in units of carrier diameter D. Real path width, height, and pipe radius stay OPEN / needs_sim.",
    }

    # ----- Throughput strategies on illustrative windows -----
    windows = [
        {"id": "narrow_low", "W": 3, "L": 10, "H": 3},
        {"id": "mid_window", "W": 4, "L": 10, "H": 4},
        {"id": "wide_tall", "W": 6, "L": 10, "H": 6},
        {"id": "sky_cover_10", "W": 10, "L": 10, "H": 10},
        {"id": "sky_cover_12", "W": 12, "L": 10, "H": 12},
    ]
    strategies = {}
    for win in windows:
        W, L, H = win["W"], win["L"], win["H"]
        rec = {"window": win, "runs": {}}
        for gname, gap in GAPS.items:
            hway = HEADWAY_D[gname]
            fcc = slim_pack(pack_box_square_fcc(W, L, H, gap=gap))
            hcp = slim_pack(pack_box_hcp(W, L, H, gap=gap))
            sc = slim_pack(pack_box_simple_cubic(W, L, H, gap=gap))
            brick = slim_pack(pack_box_brick_2d_then_stack(W, L, H, gap=gap))
            u = isolated_4p1_metrics(W, L, H, gap, hway)
            # partial fill: only the trough 4+1 height (~1.707 D at g=0), same W,L
            h_partial = 1.0 + (1.0 + gap) / math.sqrt(2.0)  # D + p/sqrt(2)
            # pack FCC only up to the 4+1 height (partial sky unused)
            fcc_partial = slim_pack(pack_box_square_fcc(W, L, min(H, h_partial + 1e-9), gap=gap))
            # mid-height: half the window
            fcc_halfsky = slim_pack(pack_box_square_fcc(W, L, max(H / 2.0, h_partial), gap=gap))
            # cylinder / half-pipe of diameter = min(W, 2H) or W if we take W as pipe diameter
            # For "sky and all directions": full closed pipe of diameter = max(W,H) is OPEN.
            # Use diam = W as a labeled hypothetical (square window inscribed vs pipe of width W).
            cyl_fcc = pack_cylinder(W, L, gap, "fcc", half=False)
            half_fcc = pack_cylinder(W, L, gap, "fcc", half=True)
            # worst vacancy applied to full FCC
            fcc_vac = int(math.floor(fcc["count"] * 0.75))
            rec["runs"][gname] = {
                "gap": gap,
                "headway_D_separate_units_assumption": hway,
                "A_full_volume_fcc_block": {**fcc, "Q_over_v": fcc["lambda"], "class": "full_volume_fill"},
                "A_full_volume_hcp": {**hcp, "Q_over_v": hcp["lambda"], "class": "full_volume_fill"},
                "A_full_volume_straight_grid": {**sc, "Q_over_v": sc["lambda"], "class": "full_volume_fill_but_lower_density"},
                "A_full_volume_brick_unnested": {**brick, "Q_over_v": brick["lambda"], "class": "full_volume_fill_but_lower_density"},
                "A_full_closed_pipe_fcc_diam_W": {
                    "count": cyl_fcc["count"],
                    "layers": cyl_fcc["layers"],
                    "lambda": cyl_fcc["lambda"],
                    "Q_over_v": cyl_fcc["lambda"],
                    "class": "full_volume_fill_pipe",
                    "layer_counts": [x["n"] for x in cyl_fcc["per_layer"]],
                },
                "A_half_pipe_fcc_diam_W": {
                    "count": half_fcc["count"],
                    "layers": half_fcc["layers"],
                    "lambda": half_fcc["lambda"],
                    "Q_over_v": half_fcc["lambda"],
                    "class": "partial_if_sky_is_open__full_if_that_is_the_pipe",
                    "layer_counts": [x["n"] for x in half_fcc["per_layer"]],
                },
                "B_train_4p1_trough_only": {
                    "count": u["carriers_in_window_trough_only"],
                    "lambda": u["lambda_trough"],
                    "Q_over_v": u["lambda_trough"],
                    "class": "partial",
                    "units_along": u["units_along"],
                    "unit_box": u["unit_box_Dp"],
                },
                "B_train_4p1_upscaled_separate_no_share": {
                    "count": u["carriers_in_window_upscaled_separate"],
                    "lambda": u["lambda_upscaled_separate"],
                    "Q_over_v": u["lambda_upscaled_separate"],
                    "class": "partial_or_full_extent_but_no_sharing",
                    "units_wide": u["units_wide"],
                    "units_along": u["units_along"],
                    "units_high": u["units_high"],
                },
                "C_partial_fcc_trough_height_only": {
                    **fcc_partial,
                    "Q_over_v": fcc_partial["lambda"],
                    "class": "partial_sky_unused",
                    "H_used": min(H, h_partial),
                },
                "C_partial_fcc_half_height": {
                    **fcc_halfsky,
                    "Q_over_v": fcc_halfsky["lambda"],
                    "class": "partial_sky_half_used",
                    "H_used": max(H / 2.0, h_partial),
                },
                "worst_vacancy_on_full_fcc_count": fcc_vac if gname == "worst" else None,
                "worst_vacancy_Q_over_v": (fcc_vac / L) if gname == "worst" else None,
            }
        strategies[win["id"]] = rec

    # Rank at equal v (Q/v = lambda). Winner is always the max-lambda full fill.
    def rank_run(runrec):
        skip = {"gap", "headway_D_separate_units_assumption", "worst_vacancy_on_full_fcc_count", "worst_vacancy_Q_over_v"}
        items = []
        for k, v in runrec.items:
            if k in skip or not isinstance(v, dict) or "Q_over_v" not in v:
                continue
            items.append((k, v["Q_over_v"], v.get("count"), v.get("class")))
        items.sort(key=lambda t: t[1], reverse=True)
        return items

    rankings = {}
    for wid, rec in strategies.items:
        rankings[wid] = {g: rank_run(rec["runs"][g]) for g in GAPS}

    # Crossover vs full FCC: v_other/v_fcc must exceed lambda_fcc/lambda_other
    crossovers = {}
    for wid, rec in strategies.items:
        crossovers[wid] = {}
        for g in GAPS:
            fcc_l = rec["runs"][g]["A_full_volume_fcc_block"]["Q_over_v"]
            row = {}
            for k, v in rec["runs"][g].items:
                if not isinstance(v, dict) or "Q_over_v" not in v:
                    continue
                lam = v["Q_over_v"]
                if lam <= 0:
                    row[k] = {"lambda": lam, "v_ratio_needed_to_beat_full_fcc": None}
                elif k == "A_full_volume_fcc_block":
                    row[k] = {"lambda": lam, "v_ratio_needed_to_beat_full_fcc": 1.0}
                else:
                    row[k] = {
                        "lambda": lam,
                        "v_ratio_needed_to_beat_full_fcc": (fcc_l / lam) if lam else None,
                        "note": "Other combo beats full FCC only if it is at least this many times faster. v is OPEN / needs_sim.",
                    }
            crossovers[wid][g] = row

    # Intermediate group sizes: shared FCC chunks of base n x n, vs pyramids
    intermediates = []
    for n in range(2, 9):
        intermediates.append({
            "base_n": n,
            "shared_square_block_n_by_n_one_layer_plus_cups": None,  # computed as pyramid or as filled block
            "square_pyramid_total": square_pyramid_count(n),
            "tetrahedral_total": tetrahedral_count(n),
            "note": (
                "A shared n x n base with all cups filled and further layers "
                "to the ceiling is a full-volume block, not a taper. A pyramid "
                "leaves sky and sides empty (partial)."
            ),
        })

    # Mid-window headline numbers for cards
    mid = strategies["mid_window"]
    wide = strategies["wide_tall"]
    sky10 = strategies["sky_cover_10"]

    winner = {
        "name": "Full-volume fill of the path in all directions (width, length, and sky/height) with the 4-cup tiled as FCC, or hex/HCP at the same 74.05% ceiling, plus the hops, drop-in, and half-pipe walls inside that fill.",
        "why_his": (
            ": covering the sky and the '; : take 4+1 and upscale as much as possible to stuff as much through as possible. "
            "The 4+1 is the cup unit; tiling it with shared supporters *is* the FCC block. Jumping stays in the 'just enough space' gap () and as group-to-group hops (); drop-in () reforms cups inside the fill."
        ),
        "equal_v": "At equal speed v, full-volume FCC (or HCP) has the highest Q because it has the highest line density. Partial trough 4+1 and separate (non-sharing) units leave empty sky and empty sides, so they move fewer carriers per unit time.",
        "headlines_Q_over_v_mid_window_4x10x4": {
            "best_full_fcc": mid["runs"]["best"]["A_full_volume_fcc_block"]["Q_over_v"],
            "mid_full_fcc": mid["runs"]["mid"]["A_full_volume_fcc_block"]["Q_over_v"],
            "worst_full_fcc": mid["runs"]["worst"]["A_full_volume_fcc_block"]["Q_over_v"],
            "worst_full_fcc_with_1of4_vacancy": mid["runs"]["worst"]["worst_vacancy_Q_over_v"],
            "best_trough_4p1": mid["runs"]["best"]["B_train_4p1_trough_only"]["Q_over_v"],
            "mid_trough_4p1": mid["runs"]["mid"]["B_train_4p1_trough_only"]["Q_over_v"],
            "worst_trough_4p1": mid["runs"]["worst"]["B_train_4p1_trough_only"]["Q_over_v"],
            "best_separate_upscaled_4p1": mid["runs"]["best"]["B_train_4p1_upscaled_separate_no_share"]["Q_over_v"],
            "mid_separate_upscaled_4p1": mid["runs"]["mid"]["B_train_4p1_upscaled_separate_no_share"]["Q_over_v"],
            "best_partial_trough_height_fcc": mid["runs"]["best"]["C_partial_fcc_trough_height_only"]["Q_over_v"],
        },
        "headlines_counts_mid_window_4x10x4": {
            "best_full_fcc_count": mid["runs"]["best"]["A_full_volume_fcc_block"]["count"],
            "mid_full_fcc_count": mid["runs"]["mid"]["A_full_volume_fcc_block"]["count"],
            "worst_full_fcc_count": mid["runs"]["worst"]["A_full_volume_fcc_block"]["count"],
        },
        "headlines_Q_over_v_sky10": {
            "best_full_fcc": sky10["runs"]["best"]["A_full_volume_fcc_block"]["Q_over_v"],
            "mid_full_fcc": sky10["runs"]["mid"]["A_full_volume_fcc_block"]["Q_over_v"],
            "worst_full_fcc": sky10["runs"]["worst"]["A_full_volume_fcc_block"]["Q_over_v"],
            "best_trough_4p1": sky10["runs"]["best"]["B_train_4p1_trough_only"]["Q_over_v"],
            "best_partial_trough_height_fcc": sky10["runs"]["best"]["C_partial_fcc_trough_height_only"]["Q_over_v"],
        },
    }

    runners = [
        {
            "rank": 2,
            "name": "Full-volume hex / HCP (3-cup) fill of the same window",
            "why": "Same 74.05% ceiling as FCC. In a finite window the count can be slightly higher or lower than square-FCC because of wall fitting. Tighter hole; no leftover cup if one supporter leaves unless a wall stands in.",
        },
        {
            "rank": 3,
            "name": "Full-volume fill of a closed pipe (cylinder) or a half-pipe plus sky-cover to a ceiling, still 4-cup FCC or HCP inside",
            "why": " walls and ceiling, and  'all directions' / 'coving the sky'. A circular wall cuts some corner seats vs a rectangular window of the same width (counts from the cylinder filter, hypothetical diam = W). Real pipe radius is OPEN.",
        },
        {
            "rank": 4,
            "name": "Shared intermediate blocks (many groups tiled, 'one grp per' with sharing) that together fill the window",
            "why": "If each 4+1 shares supporters with its neighbors, this *is* the giant FCC fill (the winner), not a different mechanism. Separate non-sharing 4+1 units, even upscaled to the sky, lose density to internal gaps.",
        },
    ]

    choices = {
        "choice_1": (
            "CHOICE 1 (optional analysis, not a new row): treat 'one giant group' and tightly tiled "
            "'one group per' 4-cups as the same full-volume FCC/HCP fill, and prefer that fill all the way "
            "to the sky/ceiling, because at equal v it maximizes Q."
        ),
        "choice_2": (
            "CHOICE 2 (optional analysis, not a new row): keep hop / jump / drop-in inside the fill by "
            "using the 'just enough space' pitch rather than leaving an empty sky layer. Empty sky is a "
            "partial fill and cuts throughput at equal v."
        ),
        "choice_3": (
            "CHOICE 3 (optional analysis, not a new row): only leave a reserved hop corridor or run "
            "smaller separate groups if a measured speed or jam-recovery advantage exceeds the crossover "
            "v ratio below. That advantage is OPEN / needs_sim and is not assumed here."
        ),
    }

    losses = [
        {"loss": "Empty sky or empty sides (partial fill)", "worst": "Only a trough 4+1 train; most of the window unused", "mid": "Some layers, not to the ceiling", "best": "Full-volume fill to the sky/ceiling and walls ()", "counter": "Upscale the 4+1 by tiling; cover sky and all directions"},
        {"loss": "One lower carrier leaves and a cup opens", "worst": "Local collapse; in a giant fill a jam can stall the path", "mid": " drop-in reforms the cup; neighbors share load", "best": "Drop-in is already staged; walls back the cup; other columns keep moving if Syldrun splits the stream", "counter": "; Syldrun timing (control only); hops to route around a hole"},
        {"loss": "Packing too tight to jump", "worst": "Jam, hops blocked", "mid": "10% extra pitch (A5) as 'just enough space'", "best": "Syldrun spacing plus timed ricochet/hops, still not 100%", "counter": ", , #164, #257; do not empty the sky to make room unless a measured need is shown"},
        {"loss": "Giant-group stall vs many small groups", "worst": "One jam stops the whole fill; Q near 0 until cleared", "mid": "Syldrun can split / hop past a hole; drop-in repairs", "best": "Full fill with internal hop paths in the pitch gap, plus the artillery/hop timing", "counter": "Jumping and drop-in stay in the combo; they do not require a partial fill"},
        {"loss": "Speed of a dense fill may be lower (OPEN)", "worst": "If v falls more than the density gain, a sparser train could win (crossover rule)", "mid": "Treat v as unknown; report Q/v; do not invent a speed", "best": "If v holds, full fill wins by density", "counter": "Measure v; Syldrun can pace the stream; no invented speed"},
        {"loss": "Charge / maglev assist weak (Earnshaw)", "worst": "Assist ~0; geometry holds only while packed", "mid": "Cup + walls/ceiling hold; assist optional leftover", "best": "Assist may reduce contact load, still stored energy, never new energy", "counter": "Do not rely on #251 for the official hold"},
        {"loss": "Unknown path size", "worst": "Only a lone 4+1 fits", "mid": "Recompute from a measured W,H,pipe radius using the formulas", "best": "A large window filled to the sky approaches the 74.05% ceiling", "counter": "OPEN: do not invent W, H, or pipe radius"},
    ]

    return {
        "id": "STEP4-STACK-CUP-THROUGHPUT---2026-11-23",
        "as_of": ", America/Los_Angeles",
        "tags": ["", "", "", "", "", ""],
        "inventorship": "100% the project. review is not a co-inventor.",
        "nothing_filed": True,
        "no_drawings_or_claims_changes": True,
        "unique_row_primary": 258,
        "knob": "HSTACKCUP1",
        "public_knob": "PSTACKCUP1",
        "new_unique_row": False,
        "goal": "Maximize throughput Q (carriers through the path per unit time, and per cross-section) by upscaling 4+1 and, per , covering the sky and the entire path in all directions, still using the cups, jumps, drop-in, half-pipe walls, and other step-4 path pieces.",
        "quotes": [
            {"tag": "", "when": "", "text": ". ... Apply this against all run step4"},
            {"tag": "/", "when": "Mon Nov 23 2026, between 11:00 and ", "text": "[Exact verbatim OPEN — not in the words master at ingest. Parent relay only: requested how many stack vertically. Not invented.]"},
            {"tag": "", "when": "", "text": ""},
            {"tag": "", "when": "", "text": ""},
            {"tag": "", "when": "", "text": ""},
        ],
        "assumptions": {
            "A1": "Equal-size spheres / compact bodies of diameter D. Real shape is OPEN.",
            "A5": "Mid gap 10%, worst gap 20% extra pitch — labeled working assumptions, not measured Syldrun gaps. Best g=0 is the geometric ceiling (over-capped).",
            "A_headway": "For *separate* non-sharing groups only: mid headway 0.5D, worst 1.0D, best 0. These are assumptions, not measured.",
            "A_speed": "v is OPEN / needs_sim. Official results are Q/v = lambda (carriers per D of path per unit speed). No invented speed, ev, or catch rate.",
            "A6": "W, L, H, and pipe diameter are hypothetical, in units of D. Real path dims stay OPEN.",
            "A7": "Best is a geometric ceiling, never a 100% volume fill (FCC/HCP 74.05%).",
            "A_vac": "Worst 0.75 occupancy is arithmetic of one-in-four gone, not a measured leave rate.",
        },
        "formulas": formulas,
        "phi_fcc_hcp": PHI_FCC,
        "phi_simple_cubic": PHI_SC,
        "phi_with_gap": {
            "best_g0": PHI_FCC,
            "mid_g010": PHI_FCC / (1.10 ** 3),
            "worst_g020": PHI_FCC / (1.20 ** 3),
        },
        "hypothetical_tables_L10D": tables,
        "hypothetical_highlights_L10D": {
            g: [
                {
                    "W": r["W_over_D"], "H": r["H_over_D"], "L": r["L_over_D"],
                    "sc_row": r["straight_grid"]["n_row"],
                    "sc_col": r["straight_grid"]["n_col"],
                    "sc_height": r["straight_grid"]["n_height"],
                    "sc_total": r["straight_grid"]["total"],
                    "fcc_row0": r["fcc"].get("n_row_layer0"),
                    "fcc_col0": r["fcc"].get("n_col_layer0"),
                    "fcc_height": r["fcc"]["n_height"],
                    "fcc_total": r["fcc"]["total"],
                    "fcc_lambda": r["fcc"]["lambda"],
                    "extra_layers": r["layer_gain_fcc_vs_straight"]["extra_layers"],
                    "extra_carriers": r["layer_gain_fcc_vs_straight"]["extra_carriers"],
                    "gain_ratio": r["layer_gain_fcc_vs_straight"]["gain_ratio"],
                }
                for r in highlights[g]
            ]
            for g in GAPS
        },
        "strategies": strategies,
        "rankings_equal_v": rankings,
        "crossovers_v_ratio_to_beat_full_fcc": crossovers,
        "intermediate_group_sizes": intermediates,
        "winner": winner,
        "runners_up": runners,
        "choices": choices,
        "losses_and_his_counters": losses,
        "step4_apply": {
            "new_unique_row": False,
            "logged_as": "Throughput / full-volume-fill clarification of already-logged #258, not a second mechanism.",
            "rows_affected": [
                "#258 HSTACKCUP1 (primary)",
                "#251 HIONCV1 (charge assist; not the official hold)",
                "#224 HCAPSULE1",
                "#257 HCAPDEGJ1 (jumps, pins to wall or ceiling)",
                "#177 HHPPIPE1 (half-pipe walls)",
                "#164 HJAMHOP1",
                "#148 path / throttle metaphor",
                "#170 HLANESH1",
                "#76 / #194 / #196 artillery family",
                "#259 no-fade fuel on top-layer carriers",
                "#260 store-feed dock of stacked-cup groups",
                "HSYLCTL1 Syldrun control only, invents no capacity",
                "Related already-logged path-stack notes (pulled, not new rows): thick/height and stacked-bridge lanes; more paths / hold-gates / stack-rotate",
            ],
            "leftovers": "Unchanged. Path cap 1.167, store-feed 1.198 / 1.258, energy door 1.875 vs 2.8, CARD1 mid 4.888 vs 5.000 and best 18.476 vs 21.238, ev 1.609, stack 1.969, #238 29.792 of 32. Caps 32 and 20 respected. CARD1, CARD2, SYL-S1, SYL-S2 stay open. This does not close a leftover door.",
            "C_M_P": "Commercial / Private packing of path carriers. No new military row. Standing security-stack dual-use flag unchanged.",
        },
        "lawyer_flags": [
            "No claims or drawings were changed this run. A provisional supplement may later be needed if required to claim a specific packed arrangement of path carriers as distinct from public sphere packing — not drafted.",
            "These are path carriers / capsules, not a design for stacking highway automobiles.",
            "No new destructive or remote-payload issue. Standing counsel flags on #142 and on military / dual-use of the security stack are unchanged.",
        ],
        "needs_sim_open": [
            "Real carrier shape, mass, stiffness",
            "Measured path width, height, and pipe radius",
            "Measured Syldrun gap and group headway",
            "Speed v of a full fill vs a sparse train (the crossover depends on this)",
            "Leave rate and drop-in / hop success (no invented catch rate)",
            "Any ev or leftover-door close (none claimed)",
        ],
        "headline_numbers_his_only": True,
    }


# ----- cards -----
C_BG = (12, 14, 16)
C_GREEN = (46, 204, 113)
C_LIME = (160, 230, 80)
C_YELLOW = (241, 196, 15)
C_ORANGE = (230, 126, 34)
C_RED = (231, 76, 60)
C_MUTED = (180, 184, 190)
C_WHITE = (245, 246, 247)
C_LINE = (40, 48, 52)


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


def draw_card(pages_spec, paths):
    W = 1080
    M = 48
    out_paths = []
    for i, page in enumerate(pages_spec, 1):
        img = Image.new("RGB", (W, 200), C_BG)
        d = ImageDraw.Draw(img)
        title_f = _font(FONT_BOLD, 36)
        sub_f = _font(FONT_REG, 28)
        y = 36
        for line in wrap(d, page["title"], title_f, W - 2 * M):
            y += 44
        y += 40 + 18
        for blk in page["blocks"]:
            font = _font(FONT_BOLD if blk.get("bold") else FONT_REG, blk["size"])
            lines = wrap(d, blk["text"], font, W - 2 * M)
            lh = int(blk["size"] * 1.28)
            y += len(lines) * lh + blk.get("gap", 14)
        y += 8 + 12 + 40 + 80
        H = y + 80
        img = Image.new("RGB", (W, H), C_BG)
        d = ImageDraw.Draw(img)
        y = 36
        d.rectangle([0, 0, W, 8], fill=C_GREEN)
        for line in wrap(d, page["title"], title_f, W - 2 * M):
            d.text((M, y), line, font=title_f, fill=C_GREEN)
            y += 44
        d.text((M, y), page.get("sub", f"–  ·  card {i} of {len(pages_spec)}  ·  "), font=sub_f, fill=C_MUTED)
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
        y += 8
        d.line([M, y, W - M, y], fill=C_LINE, width=2)
        y += 12
        foot = _font(FONT_REG, 28)
        d.text((M, y), "100% the project  ·  nothing filed  ·  no claims changed", font=foot, fill=C_MUTED)
        bbox = d.textbbox((M, y), "100% the project  ·  nothing filed  ·  no claims changed", font=foot)
        final_h = max(bbox[3] + 40, y + 80)
        img = img.crop((0, 0, W, final_h))
        path = paths[i - 1]
        img.save(path, "PNG", optimize=True)
        path.chmod(0o600)
        out_paths.append(str(path))
        print("wrote", path, img.size)
    return out_paths


def fmt(x, n=2):
    if x is None:
        return "—"
    if isinstance(x, float):
        return f"{x:.{n}f}"
    return str(x)


def make_cards(R):
    mid = R["strategies"]["mid_window"]["runs"]
    wide = R["strategies"]["wide_tall"]["runs"]
    sky = R["strategies"]["sky_cover_10"]["runs"]
    hl = R["hypothetical_highlights_L10D"]
    w = R["winner"]["headlines_Q_over_v_mid_window_4x10x4"]
    c10 = R["winner"]["headlines_counts_mid_window_4x10x4"]
    ws = R["winner"]["headlines_Q_over_v_sky10"]
    # crossovers mid window best
    xbest = R["crossovers_v_ratio_to_beat_full_fcc"]["mid_window"]["best"]
    xr_trough = xbest["B_train_4p1_trough_only"]["v_ratio_needed_to_beat_full_fcc"]
    xr_part = xbest["C_partial_fcc_trough_height_only"]["v_ratio_needed_to_beat_full_fcc"]
    xr_sep = xbest["B_train_4p1_upscaled_separate_no_share"]["v_ratio_needed_to_beat_full_fcc"]

    def rowline(r):
        gr = r["gain_ratio"]
        grs = f"{gr:.2f}×" if gr else "—"
        return (f"W={r['W']}D H={r['H']}D: straight {r['sc_row']}×{r['sc_col']}×{r['sc_height']}={r['sc_total']}; "
                f"FCC h={r['fcc_height']} total {r['fcc_total']} (λ={r['fcc_lambda']:.2f}); "
                f"nest gain +{r['extra_layers']} layers, +{r['extra_carriers']} ({grs}).")

    p1 = {
        "title": "Path throughput — fill the sky",
        "blocks": [
            {"color": C_GREEN, "size": 32, "bold": True, "text": "Build: #258 HSTACKCUP1. No new unique row. Goal: stuff as many capsules through the path as possible.", "gap": 8},
            {"color": C_WHITE, "size": 28, "bold": False, "text": " (): take the 4 , one giant group or one group per, to stuff as much through as possible.  (): “.”", "gap": 14},
            {"color": C_GREEN, "size": 32, "bold": True, "text": "Winner: full-volume fill in all directions (width, length, and sky), 4-cup tiled as FCC — same 74.05% ceiling as hex/HCP — with the hops, drop-in, and walls kept inside that fill.", "gap": 8},
            {"color": C_LIME, "size": 28, "bold": False, "text": "At equal speed v, covering the sky beats a trough-only 4+1 train because throughput is Q = λv, and λ is carriers per unit length. A tightly tiled “one group per” with shared supporters is the same fill as one giant group. Jumping stays in the “just enough space,” not in an empty sky.", "gap": 14},
            {"color": C_GREEN, "size": 32, "bold": True, "text": "Q/v = λ (carriers per D of path). v is OPEN — no invented speed.", "gap": 8},
            {"color": C_WHITE, "size": 28, "bold": False, "text": f"Hypothetical window 4D×10D×4D, full FCC fill. Best (0 gap): λ={w['best_full_fcc']:.2f} (count {c10['best_full_fcc_count']}). Mid (10% gap, assumption): λ={w['mid_full_fcc']:.2f} (count {c10['mid_full_fcc_count']}). Worst (20% gap): λ={w['worst_full_fcc']:.2f} (count {c10['worst_full_fcc_count']}); with 1-of-4 seats empty (arithmetic, not a measured rate): λ={w['worst_full_fcc_with_1of4_vacancy']:.2f}.", "gap": 10},
            {"color": C_YELLOW, "size": 28, "bold": False, "text": f"Same 4D×10D×4D window, trough-only 4+1 train: best/mid/worst λ={w['best_trough_4p1']:.2f} / {w['mid_trough_4p1']:.2f} / {w['worst_trough_4p1']:.2f}. Partial FCC at 4+1 height only (sky unused), best λ={w['best_partial_trough_height_fcc']:.2f}. Separate non-sharing 4+1 units upscaled across the window, best/mid λ={w['best_separate_upscaled_4p1']:.2f} / {w['mid_separate_upscaled_4p1']:.2f}.", "gap": 10},
            {"color": C_WHITE, "size": 28, "bold": False, "text": f"Larger hypothetical 10D×10D×10D (more sky): full FCC best/mid/worst λ={ws['best_full_fcc']:.2f} / {ws['mid_full_fcc']:.2f} / {ws['worst_full_fcc']:.2f}. Trough-only 4+1 best λ={ws['best_trough_4p1']:.2f}. Partial trough-height FCC best λ={ws['best_partial_trough_height_fcc']:.2f}. Real W and H stay OPEN; these windows are labeled hypothetical.", "gap": 14},
            {"color": C_GREEN, "size": 32, "bold": True, "text": "Top runners-up", "gap": 8},
            {"color": C_LIME, "size": 28, "bold": True, "text": "1) Full-volume hex/HCP (3-cup) in the same window — same 74.05% ceiling; finite-window count can differ slightly by wall fit.", "gap": 8},
            {"color": C_YELLOW, "size": 28, "bold": True, "text": "2) Full fill inside a closed pipe or a half-pipe plus ceiling (the walls and “coving the sky”). A circular wall drops corner seats vs a rectangle of the same width. Pipe radius is OPEN.", "gap": 8},
            {"color": C_ORANGE, "size": 28, "bold": True, "text": "3) Many shared 4-cups (“one grp per”) tiled to the sky — this is the winner, not a different pack, once supporters are shared. Non-sharing separate units trail.", "gap": 10},
        ],
    }

    # table card — best and mid highlights
    def table_block(label, color, rows):
        lines = [label]
        for r in rows:
            gr = f"{r['gain_ratio']:.2f}×" if r["gain_ratio"] else "—"
            lines.append(
                f"{r['W']}×{r['H']}: grid {r['sc_row']} r × {r['sc_col']} c × {r['sc_height']} h = {r['sc_total']}; "
                f"FCC {r['fcc_height']} h, {r['fcc_total']} tot, λ {r['fcc_lambda']:.1f}; gain +{r['extra_layers']} L / +{r['extra_carriers']} ({gr})"
            )
        return "  ".join(lines) if False else "\n".join(lines)

    # We'll emit each highlight as its own wrapped text lines already in one block
    best_lines = "Best (g=0). L=10D hypothetical. " + " ".join(rowline(r) for r in hl["best"])
    mid_lines = "Mid (g=10%, assumption). " + " ".join(rowline(r) for r in hl["mid"])
    worst_lines = "Worst (g=20%, assumption). " + " ".join(rowline(r) for r in hl["worst"])

    p2 = {
        "title": "Hypothetical capsules: row, column, height",
        "blocks": [
            {"color": C_GREEN, "size": 32, "bold": True, "text": " table — clearly hypothetical, units of D, no invented real path size.", "gap": 8},
            {"color": C_WHITE, "size": 28, "bold": False, "text": "Formulas: p = D(1+g). Straight grid: n_row = floor((W−D)/p)+1, n_col = floor((L−D)/p)+1, n_height = floor((H−D)/p)+1, total = product. FCC nest: z = p/√2, n_height_fcc = floor((H−D)/z)+1, odd layers sit in the cups and may have one fewer row and column. Q = (N/L)×v. L = 10D in this table (illustrative).", "gap": 12},
            {"color": C_GREEN, "size": 28, "bold": True, "text": best_lines, "gap": 12},
            {"color": C_YELLOW, "size": 28, "bold": True, "text": mid_lines, "gap": 12},
            {"color": C_ORANGE, "size": 28, "bold": True, "text": worst_lines, "gap": 12},
            {"color": C_WHITE, "size": 28, "bold": False, "text": "How many stack vertically (FCC, large floor, g=0): height 2D → 2 layers; 3D → 3; 4D → 5; 6D → 8; 8D → 10; 10D → 13; 12D → 16. Straight grid only gets 2,3,4,6,8,10,12 at those heights. The nest is the sky-cover gain. Full tables are in the step-4 JSON/MD.", "gap": 10},
        ],
    }

    p3 = {
        "title": "Crossovers, losses, step4",
        "blocks": [
            {"color": C_GREEN, "size": 32, "bold": True, "text": "Crossover rule: a sparser combo beats full-volume FCC only if it is faster by more than λ_FCC / λ_other. v is OPEN.", "gap": 8},
            {"color": C_YELLOW, "size": 28, "bold": False, "text": f"On the 4D×10D×4D window at best (g=0): a trough-only 4+1 train must be about {xr_trough:.2f}× faster than the full FCC fill to match Q. A trough-height partial FCC must be about {xr_part:.2f}× faster. Separate non-sharing upscaled 4+1 units must be about {xr_sep:.2f}× faster (if that λ is >0; otherwise they cannot win on this window).", "gap": 12},
            {"color": C_GREEN, "size": 32, "bold": True, "text": "Losses and the counters (worst / mid / best)", "gap": 8},
            {"color": C_ORANGE, "size": 28, "bold": False, "text": "Empty sky is a partial fill and cuts Q at equal v — counter:  cover the sky. A leave that opens a cup: drop-in () and hops around a hole; worst, a giant jam can stall the path until cleared. Tight pack vs jumping: “just enough space” and timed ricochet, not an emptied sky. Dense-fill speed may be lower (OPEN): use the crossover rule, do not invent v. Charge assist is not the official hold (Earnshaw). Unknown path size: recompute from a measured window.", "gap": 12},
            {"color": C_YELLOW, "size": 28, "bold": False, "text": "CHOICE 1: giant group and tightly tiled “one group per” are the same full-volume fill — prefer it to the sky. CHOICE 2: keep jumps in the pitch gap, not in empty sky. CHOICE 3: reserve a corridor or use small separate groups only if a measured v or jam-recovery advantage beats the crossover. Public packings are PUBLIC. Only the use is claimable.", "gap": 12},
            {"color": C_WHITE, "size": 28, "bold": False, "text": "Applied to all of step4 — no new unique row. Primary #258. Pulled: #251, #224, #257, #177, #164, #148, #170, #76/#194/#196, #259, #260, HSYLCTL1 (control only), plus already-logged path-stack notes. Official leftovers unchanged: path 1.167, store-feed 1.198 / 1.258, energy door 1.875 vs 2.8, CARD1 mid 4.888 vs 5.000 and best 18.476 vs 21.238, ev 1.609, stack 1.969, #238 29.792 of 32. Caps 32 and 20 respected. CARD1, CARD2, SYL-S1, SYL-S2 stay open.", "gap": 12},
            {"color": C_ORANGE, "size": 28, "bold": True, "text": "Lawyer flags (no draft): a provisional supplement may later be needed if the owner claims a specific packed arrangement as distinct from public sphere packing — not drafted. Path carriers, not stacked highway cars. No new destructive-payload issue. Standing security-stack dual-use flag unchanged. No drawings or claims files were changed.", "gap": 10},
            {"color": C_RED, "size": 28, "bold": False, "text": "Open / needs_sim: real shape and mass; measured W, H, pipe radius; measured gap and headway; speed v of a full fill vs a sparse train; leave rate and hop/drop-in success (no invented catch rate); any ev close (none claimed). Content and checks only. Nothing filed.", "gap": 8},
        ],
    }

    paths = [
        CARDS / "STACK-CUP-THROUGHPUT---01.png",
        CARDS / "STACK-CUP-THROUGHPUT---02.png",
        CARDS / "STACK-CUP-THROUGHPUT---03.png",
    ]
    return draw_card([p1, p2, p3], paths)


def write_markdown(R, card_paths):
    lines = []
    a = lines.append
    a("# Step-4 path throughput and full-volume fill — – — #258 HSTACKCUP1")
    a("")
    a("As of , America/Los_Angeles. 100% the project. review is not a co-inventor. Nothing filed. No drawings or claims changes this run. No new unique row.")
    a("")
    a("## 1. What requested")
    a("")
    for q in R["quotes"]:
        a(f"- **{q['tag']}** ({q['when']}): “{q['text']}”")
    a("")
    a(R["goal"])
    a("")
    a("## 2. Formulas (no invented real path dimensions)")
    a("")
    for k, v in R["formulas"].items:
        a(f"- **{k}:** {v}")
    a("")
    a(f"Public equal-sphere ceilings: FCC/HCP {R['phi_fcc_hcp']:.6f} (74.05%); simple cubic {R['phi_simple_cubic']:.6f} (52.36%). With gap assumptions: mid {R['phi_with_gap']['mid_g010']:.6f}; worst {R['phi_with_gap']['worst_g020']:.6f}.")
    a("")
    a("## 3. Hypothetical table — capsules per row, column, height, and total (L = 10D)")
    a("")
    a("Row = across the path (width W). Column = along the path (length L). Height = layers. All sizes are in units of carrier diameter D. Real W, L, H stay OPEN.")
    a("")
    for g in ("best", "mid", "worst"):
        a(f"### {g} (g = {GAPS[g]})")
        a("")
        a("| W/D | H/D | grid row × col × height | grid total | FCC row0 × col0 × height | FCC total | FCC λ=N/L | extra layers | extra carriers | gain |")
        a("|---|---|---|---|---|---|---|---|---|---|")
        for r in R["hypothetical_highlights_L10D"][g]:
            gr = f"{r['gain_ratio']:.3f}" if r["gain_ratio"] else "—"
            a(f"| {r['W']} | {r['H']} | {r['sc_row']}×{r['sc_col']}×{r['sc_height']} | {r['sc_total']} | {r['fcc_row0']}×{r['fcc_col0']}×{r['fcc_height']} | {r['fcc_total']} | {r['fcc_lambda']:.3f} | {r['extra_layers']} | {r['extra_carriers']} | {gr} |")
        a("")
    a("The full W,H sweep (2..12 D) is in the JSON key `hypothetical_tables_L10D`.")
    a("")
    a("## 4. Throughput ranks (equal v, Q/v = λ)")
    a("")
    a(R["winner"]["name"])
    a("")
    a(R["winner"]["why_his"])
    a("")
    a(R["winner"]["equal_v"])
    a("")
    a("### Illustrative windows (hypothetical)")
    a("")
    for wid, rec in R["strategies"].items:
        win = rec["window"]
        a(f"#### {wid}: {win['W']}D × {win['L']}D × {win['H']}D")
        a("")
        a("| run | combo | count in window | λ = Q/v | class |")
        a("|---|---|---|---|---|")
        for g in ("best", "mid", "worst"):
            for k, v in rec["runs"][g].items:
                if not isinstance(v, dict) or "Q_over_v" not in v:
                    continue
                a(f"| {g} | {k} | {v.get('count')} | {v['Q_over_v']:.4f} | {v.get('class','')} |")
            if rec["runs"][g].get("worst_vacancy_Q_over_v") is not None:
                a(f"| {g} | full_fcc_with_1of4_vacancy | {rec['runs'][g]['worst_vacancy_on_full_fcc_count']} | {rec['runs'][g]['worst_vacancy_Q_over_v']:.4f} | worst_occupancy_assumption |")
        a("")
    a("## 5. Crossover rules")
    a("")
    a(R["formulas"]["crossover"])
    a("")
    a("On the mid window 4D×10D×4D, v-ratio needed for the other combo to match full FCC:")
    a("")
    a("| run | combo | λ | v_other / v_FCC needed |")
    a("|---|---|---|---|")
    for g in ("best", "mid", "worst"):
        for k, v in R["crossovers_v_ratio_to_beat_full_fcc"]["mid_window"][g].items:
            ratio = v.get("v_ratio_needed_to_beat_full_fcc")
            rs = f"{ratio:.3f}" if ratio else "—"
            a(f"| {g} | {k} | {v['lambda']:.4f} | {rs} |")
    a("")
    a("## 6. Runners-up and numbered choices")
    a("")
    for r in R["runners_up"]:
        a(f"- {r['name']}: {r['why']}")
    a("")
    for k, v in R["choices"].items:
        a(v)
        a("")
    a("## 7. Losses and the counters")
    a("")
    for L in R["losses_and_his_counters"]:
        a(f"- **{L['loss']}.** Worst: {L['worst']}. Mid: {L['mid']}. Best: {L['best']}. Counter: {L['counter']}")
    a("")
    a("## 8. Step-4 apply")
    a("")
    a("No new unique row. " + R["step4_apply"]["logged_as"])
    a("")
    for x in R["step4_apply"]["rows_affected"]:
        a(f"- {x}")
    a("")
    a(R["step4_apply"]["leftovers"])
    a("")
    a(R["step4_apply"]["C_M_P"])
    a("")
    a("## 9. Lawyer flags (no draft)")
    a("")
    for x in R["lawyer_flags"]:
        a(f"- {x}")
    a("")
    a("## 10. Open / needs_sim")
    a("")
    for x in R["needs_sim_open"]:
        a(f"- {x}")
    a("")
    a("## 11. Cards")
    a("")
    for p in card_paths:
        a(f"- {p}")
    a("")
    a("Official leftovers unchanged. CARD1 and CARD2 stay open. SYL-S1 and SYL-S2 stay open. needs_sim / needs_measurement. Nothing filed.")
    a("")
    path = OUT / "STEP4-STACK-CUP-THROUGHPUT---2026-11-23.md"
    path.write_text("\n".join(lines))
    path.chmod(0o600)
    return path


def main:
    R = build_report
    jpath = OUT / "STEP4-STACK-CUP-THROUGHPUT---2026-11-23.json"
    # JSON includes the full hypothetical table; that's intended.
    jpath.write_text(json.dumps(R, indent=2, default=str))
    jpath.chmod(0o600)
    card_paths = make_cards(R)
    mpath = write_markdown(R, card_paths)
    print("JSON", jpath, jpath.stat.st_size)
    print("MD", mpath, mpath.stat.st_size)
    print("CARDS", card_paths)
    # print headlines
    print("WINNER mid 4x10x4 Q/v", R["winner"]["headlines_Q_over_v_mid_window_4x10x4"])
    print("WINNER counts", R["winner"]["headlines_counts_mid_window_4x10x4"])
    print("WINNER sky10", R["winner"]["headlines_Q_over_v_sky10"])
    print("RANK mid best", R["rankings_equal_v"]["mid_window"]["best"][:6])
    return R, card_paths


if __name__ == "__main__":
    main
