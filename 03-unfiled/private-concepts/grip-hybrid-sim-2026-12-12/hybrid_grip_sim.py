#!/usr/bin/env python3
"""Parametric biomechanical / ergonomic hybrid grip study for the Morph controller.
Commercial game-controller ergonomics only (grip shape, angles, button reach). No weapon mechanics.
Tags: [PUBLISHED] from ANSUR II public data or common published ergonomic limits,
[MODELED] model output, [DERIVED] computed from other values, [ASSUMED] modeling assumption.
Saturday Dec 12, 2026. Private concept study, not a filing.
"""
import json, math, os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Wedge, Rectangle, FancyArrowPatch, Polygon, Arc

HERE = os.path.dirname(os.path.abspath(__file__))
G = 9.80665

# ---------------------------------------------------------------- anthropometry
def load_hands():
    m = pd.read_csv(os.path.join(HERE, "ansur_m.csv"), encoding="latin1")
    f = pd.read_csv(os.path.join(HERE, "ansur_f.csv"), encoding="latin1")
    allp = pd.concat([m, f], ignore_index=True)
    hands = {}
    marg = {}
    for p in (5, 50, 95):
        hl = float(np.percentile(allp.handlength, p))
        strat = allp[(allp.handlength - hl).abs() <= 1.0]
        hb = float(strat.handbreadth.median())
        pl = float(strat.palmlength.median())
        marg[p] = {k: float(np.percentile(allp[k], p)) for k in ("handlength", "handbreadth", "palmlength")}
        mid_len = hl - pl                      # middle finger length [DERIVED]
        hands["p%d" % p] = dict(
            percentile=p, n_stratum=int(len(strat)),
            hand_length=hl, hand_breadth=hb, palm_length=pl,
            middle_len=mid_len,
            index_len=0.92 * mid_len,           # [ASSUMED] index/middle length ratio
            ring_len=0.93 * mid_len,            # [ASSUMED]
            pinky_len=0.72 * mid_len,           # [ASSUMED]
            thumb_len=0.335 * hl,               # [ASSUMED] thumb length / hand length ratio
            palm_depth=0.31 * hb,               # [ASSUMED] palm thickness / breadth ratio
            mcp_pitch=hb / 4.0 * 0.92,          # [ASSUMED] finger spacing from breadth
        )
    return hands, marg, len(m), len(f)

HANDS, MARGINAL, N_M, N_F = load_hands()

# Published ergonomic comfort references
ULNAR_COMFORT = 15.0     # deg, commonly cited comfortable ulnar deviation limit [PUBLISHED, general ergonomics guidance]
EXT_COMFORT = 15.0       # deg wrist extension comfort band [PUBLISHED, general ergonomics guidance]
PRON_NEUTRAL = 45.0      # deg forearm pronation from full supination counted as relaxed mid posture [ASSUMED]
PRON_COMFORT = 30.0      # deg deviation from that posture treated as comfort band [ASSUMED]

# Ring geometry (locked spec) [DERIVED from spec json]
RING_IN, RING_OUT = 17.75, 29.75
RING_MID = 0.5 * (RING_IN + RING_OUT)   # 23.75
WEDGE_ANGLES = [22.5 + 45.0 * k for k in range(8)]
LIP = 1.1
HALF_MASS = 0.138        # kg [project spec]
STICK_SPACING_BASE = 80.0

# ---------------------------------------------------------------- designs
# Fields:
#  rake: grip rake from vertical, side view, deg (0 = vertical grip)
#  grip_circ: grip circumference at palm, mm
#  swell: palm swell conformity 0-1 (how well the backstrap fills the palm arch)
#  tang: tang undercut depth index 0-1 (web of hand supported high)
#  scallop: finger scallop index 0-1 (finger buttons seated in scallops)
#  spacing: grip center to grip center at palm, mm
#  v_cant: inward V angle of each thumb faceplate toward center, deg
#  roll: faceplate roll about fore-aft axis, deg
#  pitch: faceplate tilt back toward the player, deg
#  face_fwd: how far the thumb face sits forward of the grip top, mm
#  panel: removable panel thickness range available, mm (0 = none)
#  shoulder_fwd: trigger/bumper set on forward upper shoulder of the handle (1) vs top edge of flat pad (0)
#  grip_buttons: 4 per grip (project) or 2 rear paddles etc.
#  bridge: fixed / accordion / rigid flat
#  dock_inner_flat: inner edge straight and coplanar for screen rail (0-1)
#  split: can split into Morph halves

def D(**k):
    base = dict(rake=0, grip_circ=120, swell=0.3, tang=0.2, scallop=0.2, spacing=120,
                v_cant=0, roll=0, pitch=0, face_fwd=10, panel=0.0, shoulder_fwd=0.3,
                grip_buttons=0, bridge="rigid", dock_inner_flat=0.5, split=False,
                family="", note="")
    base.update(k)
    return base

DESIGNS = {
 "Handle archetype: 1911-style (18 deg)": D(rake=18, grip_circ=128, swell=0.45, tang=0.55, scallop=0.25, spacing=112,
     face_fwd=18, panel=4.0, shoulder_fwd=0.8, family="handle", note="straight backstrap, removable side panels"),
 "Handle archetype: high-tang polymer (22 deg)": D(rake=22, grip_circ=124, swell=0.55, tang=0.9, scallop=0.3, spacing=112,
     face_fwd=18, panel=2.0, shoulder_fwd=0.85, family="handle", note="deep tang undercut"),
 "Handle archetype: CZ/SIG palm swell (19 deg)": D(rake=19, grip_circ=130, swell=0.9, tang=0.7, scallop=0.35, spacing=112,
     face_fwd=18, panel=4.0, shoulder_fwd=0.85, family="handle", note="hourglass palm swell, replaceable panels"),
 "Handle archetype: plow-handle sweep": D(rake=20, grip_circ=122, swell=0.75, tang=0.5, scallop=0.3, spacing=114,
     face_fwd=20, panel=1.0, shoulder_fwd=0.75, family="handle", note="curved heel sweep spreads palm torque"),
 "Handle archetype: vertical ergonomic (16 deg)": D(rake=16, grip_circ=118, swell=0.6, tang=0.45, scallop=0.3, spacing=110,
     face_fwd=16, panel=2.0, shoulder_fwd=0.7, family="handle", note="near-vertical 15-17 deg"),
 "Xbox Series baseline": D(rake=8, grip_circ=126, swell=0.6, tang=0.3, scallop=0.1, spacing=118,
     v_cant=0, pitch=0, face_fwd=8, panel=0, shoulder_fwd=0.35, grip_buttons=0, dock_inner_flat=0.3,
     family="baseline", note="offset sticks, 4 face buttons, 2 paddles on Elite only"),
 "DualSense baseline": D(rake=6, grip_circ=122, swell=0.5, tang=0.25, scallop=0.1, spacing=124,
     face_fwd=8, panel=0, shoulder_fwd=0.35, dock_inner_flat=0.3, family="baseline", note="symmetric sticks low"),
 "Switch Pro baseline": D(rake=5, grip_circ=112, swell=0.4, tang=0.2, scallop=0.1, spacing=120,
     face_fwd=8, panel=0, shoulder_fwd=0.3, dock_inner_flat=0.3, family="baseline"),
 "Steam Deck baseline": D(rake=10, grip_circ=120, swell=0.55, tang=0.35, scallop=0.1, spacing=230,
     face_fwd=6, panel=0, shoulder_fwd=0.4, dock_inner_flat=0.2, family="baseline", note="handheld, grips flank a screen"),
 "VR Touch cant baseline": D(rake=14, grip_circ=112, swell=0.6, tang=0.5, scallop=0.2, spacing=300,
     v_cant=12, roll=10, pitch=10, face_fwd=10, panel=0, shoulder_fwd=0.6, dock_inner_flat=0.1,
     family="baseline", note="separate canted halves, arms apart"),
 "project Rev 3 flat Morph (current)": D(rake=7, grip_circ=120, swell=0.5, tang=0.3, scallop=0.6, spacing=120,
     face_fwd=8, panel=1.0, shoulder_fwd=0.35, grip_buttons=4, dock_inner_flat=1.0, split=True,
     family="current", note="flat gamepad, 4 nickel finger buttons per grip on rear"),
}

def project(bridge, v_cant, roll, pitch, spacing, rake=19.0, panel=3.0):
    return D(rake=rake, grip_circ=124, swell=0.85, tang=0.8, scallop=0.9, spacing=spacing,
             v_cant=v_cant, roll=roll, pitch=pitch, face_fwd=14, panel=panel, shoulder_fwd=1.0,
             grip_buttons=4, bridge=bridge, dock_inner_flat=(0.9 if bridge == "fixed" else 0.8),
             split=True, family="project",
             note="forward-angled scalloped handle grips, arched inward bridge, thumb pods face player")

# ---------------------------------------------------------------- scoring
def clamp(x, lo=0.0, hi=100.0):
    return float(max(lo, min(hi, x)))

def wrist_metrics(d, h):
    # Neutral grip rake for a relaxed wrist depends on forearm posture; handle rake near 17-21 deg
    # keeps the wrist straight when forearms angle down toward the lap [ASSUMED mapping].
    target_rake = 19.0
    ext = abs(d["rake"] - target_rake) * 0.9 + (1.0 - d["tang"]) * 4.0
    # Ulnar deviation: grows when grip spacing is wide relative to shoulder-relaxed hand spacing,
    # and falls when the thumb face cants inward toward the thumb's natural adduction arc.
    relaxed_spacing = 96.0 + 0.12 * (h["hand_breadth"] - 76.0) * 5   # [ASSUMED]
    ulnar = 4.0 + 0.11 * max(0.0, d["spacing"] - relaxed_spacing) + 0.05 * max(0.0, relaxed_spacing - 20 - d["spacing"])
    ulnar -= 0.16 * d["v_cant"] + 0.08 * d["roll"]
    ulnar = max(1.0, ulnar)
    # Pronation: flat pads keep forearms more pronated; handle grips rotate the forearm toward mid posture.
    pron = PRON_NEUTRAL + 22.0 * (1.0 - min(1.0, d["rake"] / 18.0)) - 0.25 * d["pitch"]
    pron_dev = abs(pron - PRON_NEUTRAL)
    pen = (max(0.0, ulnar - 5.0) / ULNAR_COMFORT) * 40 + (ext / EXT_COMFORT) * 30 + (pron_dev / PRON_COMFORT) * 30
    return dict(ulnar_deg=ulnar, extension_deg=ext, pronation_deg=pron, pronation_dev_deg=pron_dev,
                score=clamp(100 - pen))

def thumb_metrics(d, h, ring=True):
    """Thumb tip rests on the stick cap. Each ring wedge is reached by sweeping the tip
    from the stick center to the wedge centerline radius (23.75 mm) [DERIVED ring geometry].
    Effort per wedge = sweep distance x directional joint cost. The CMC sits below and outside
    the stick, so wedges on the far side need thumb extension/abduction (costlier) and wedges
    near the CMC need flexion (cheaper but more cramped). Canting the face inward and tilting it
    back toward the player turns the face normal toward the thumb approach, which shrinks the
    directional difference and the effective far-side sweep [MODELED]."""
    radius = RING_MID if ring else 20.0
    angles = WEDGE_ANGLES if ring else [45.0, 135.0, 225.0, 315.0]
    base_dir = math.radians(-72.0)   # [ASSUMED] CMC lies down and slightly outward from stick
    nat_v, nat_p = 20.0, 16.0          # natural inward cant and back tilt of thumb approach [ASSUMED]
    mis = math.hypot((d["v_cant"] + 0.5 * d["roll"]) - (nat_v + 0.5 * 12.0), d["pitch"] - nat_p)
    align = max(0.0, math.cos(math.radians(min(89.0, mis))))
    aniso = 0.42 * (1.0 - 0.65 * align)   # [ASSUMED] coefficients
    efforts, sweeps = [], []
    for a in angles:
        ar = math.radians(a)
        far = -math.cos(ar - base_dir)
        sweep = radius * (1.0 + 0.10 * far * (1.0 - align))
        efforts.append(sweep * (1.0 + aniso * far))
        sweeps.append(sweep)
    efforts = np.array(efforts); sweeps = np.array(sweeps)
    cv = float(efforts.std() / efforts.mean())
    reach_limit = 0.62 * h["thumb_len"] + 12.0    # comfortable tip sweep from stick rest [ASSUMED]
    over = float(max(0.0, efforts.max() - reach_limit))
    cramped = float(max(0.0, 9.0 - sweeps.min()))
    square = clamp(100 - 2.2 * mis)
    lip_gain = 3.0 if ring else 0.0
    score = clamp(100 - cv * 330.0 - over * 5.0 - cramped * 3.0 - (100 - square) * 0.20 + lip_gain)
    return dict(effort_mm=[round(float(v), 3) for v in efforts], sweep_mm=[round(float(v), 3) for v in sweeps],
                effort_cv=cv, effort_max_mm=float(efforts.max()), effort_min_mm=float(efforts.min()),
                comfortable_sweep_mm=reach_limit, over_reach_mm=over, face_thumb_misalign_deg=mis,
                press_squareness=square, score=score)

def finger_metrics(d, h):
    # grip diameter equivalent
    grip_d = d["grip_circ"] / math.pi
    opt_d = 0.36 * h["hand_breadth"] + 4.0   # [ASSUMED] comfortable power-grip diameter from breadth
    fit = clamp(100 - abs(grip_d - opt_d) * 6.0)
    n = d["grip_buttons"]
    # 4 buttons per grip: button pitch vs finger pitch
    pitch_err = abs(19.0 - h["mcp_pitch"]) if n == 4 else 6.0
    seat = 40 + 60 * d["scallop"]
    wrap = 0.45 * fit + 0.25 * seat + 0.30 * clamp(100 - pitch_err * 8)
    if n != 4:
        wrap -= 18.0   # no dedicated per-finger buttons on each grip
    # trigger pull vector: forward shoulder placement aligns with index curl direction
    trig = clamp(35 + 65 * d["shoulder_fwd"] - 0.8 * abs(d["rake"] - 19.0))
    # Pointer alternation (project insight): index handles trigger, bumper AND upper grip button.
    if n == 4:
        # travel from trigger rest to upper grip button along the index curl arc
        travel = 26.0 - 6.0 * d["scallop"] - 0.2 * d["rake"]      # mm [MODELED]
        travel += 0.15 * (h["index_len"] - 70.0)
        index_arc = 0.9 * h["index_len"]
        alt = clamp(100 - max(0.0, travel - 18.0) * 4.0 - (1 - d["shoulder_fwd"]) * 20)
        # lower three buttons stay under middle, ring, pinky: pinky reach check
        lower_span = 3 * 19.0
        pinky_ok = clamp(100 - max(0.0, lower_span - (h["palm_length"] * 0.62)) * 5.0)
        remap = 100.0   # per-game mapping available by design [ASSUMED software feature]
        alt_block = dict(index_travel_mm=travel, index_curl_arc_mm=index_arc, alternation_score=alt,
                         lower_three_pinky_fit=pinky_ok, remapping=remap)
        alt_total = 0.6 * alt + 0.4 * pinky_ok
    else:
        alt_block = dict(index_travel_mm=None, alternation_score=0.0, lower_three_pinky_fit=0.0, remapping=0.0)
        alt_total = 25.0 if d["family"] == "baseline" else 30.0
    score = clamp(0.45 * wrap + 0.25 * trig + 0.30 * alt_total)
    return dict(grip_diameter_mm=grip_d, optimal_grip_diameter_mm=opt_d, grip_fit=fit, wrap_score=wrap,
                trigger_vector_score=trig, pointer_alternation=alt_block, score=score)

def fatigue_metrics(d, h, wrist, fing):
    mass = HALF_MASS if d["split"] or d["family"] == "baseline" and "Touch" in d.get("note", "") else 2 * HALF_MASS
    weight = mass * G
    # wrist moment arm: handle grips put the palm closer under the mass
    lever = 0.060 - 0.0012 * d["rake"] + 0.0004 * d["face_fwd"]   # m [MODELED]
    lever = max(0.025, lever)
    torque = weight * lever * (1.0 + 0.01 * wrist["ulnar_deg"])
    # grip force demand rises when fit or scallops are poor
    grip_force = weight / 0.9 * (1.4 - 0.4 * fing["grip_fit"] / 100) * (1.15 - 0.15 * d["scallop"])
    mvc = 250.0 + 3.0 * (h["hand_length"] - 171.0)    # N max grip [ASSUMED scaling]
    pct = 100 * grip_force / mvc
    posture_pen = (100 - wrist["score"]) * 0.35
    score = clamp(100 - pct * 3.0 - torque * 60.0 - posture_pen)
    return dict(held_mass_kg=mass, wrist_lever_m=lever, wrist_torque_Nm=torque, grip_force_N=grip_force,
                pct_mvc=pct, score=score)

def dock_metrics(d):
    if not d["split"]:
        base = 100 * d["dock_inner_flat"] * 0.6
    else:
        base = 100 * d["dock_inner_flat"]
    # canted or pitched faces: when docked flat on screen rails the face is no longer coplanar
    cant_pen = 0.35 * d["v_cant"] + 0.25 * d["pitch"] + 0.2 * d["roll"]
    hinge_pen = 0.0
    adjust_bonus = 0.0
    if d["bridge"] == "accordion":
        hinge_pen = 8.0           # hinge must lock rigidly on the rail [ASSUMED]
        adjust_bonus = 6.0        # can flatten toward coplanar for docking [ASSUMED]
    # handle grips protrude below screen plane: small penalty growing with rake
    protr = 0.3 * max(0.0, d["rake"] - 8.0)
    score = clamp(base - cant_pen - hinge_pen + adjust_bonus - protr + (5 if d["split"] else 0))
    return dict(base=base, cant_penalty=cant_pen, hinge_penalty=hinge_pen, adjust_bonus=adjust_bonus,
                protrusion_penalty=protr, score=score)

def panel_metrics(d, hands=HANDS):
    if d["panel"] <= 0:
        return dict(coverage=0.0, score=10.0 if d["family"] != "baseline" else 5.0)
    # panel thickness range can shift effective grip diameter
    ds = [fing_d(d, h) for h in hands.values()]
    span = max(ds) - min(ds)
    coverage = clamp(100 * d["panel"] * 2 / max(span, 0.1) / 1.0)
    return dict(coverage=coverage, panel_range_mm=d["panel"], optimal_diameter_span_mm=span,
                score=clamp(40 + 0.6 * coverage))

def fing_d(d, h):
    return 0.36 * h["hand_breadth"] + 4.0

WEIGHTS = dict(wrist=0.20, thumb=0.20, fingers=0.22, fatigue=0.15, dock=0.13, panel=0.10)

def evaluate(d, ring=True):
    per = {}
    for key, h in HANDS.items():
        w = wrist_metrics(d, h)
        t = thumb_metrics(d, h, ring=ring)
        f = finger_metrics(d, h)
        fa = fatigue_metrics(d, h, w, f)
        per[key] = dict(wrist=w, thumb=t, fingers=f, fatigue=fa)
    dk = dock_metrics(d)
    pm = panel_metrics(d)
    avg = {m: float(np.mean([per[k][m]["score"] for k in per])) for m in ("wrist", "thumb", "fingers", "fatigue")}
    avg["dock"] = dk["score"]; avg["panel"] = pm["score"]
    total = sum(WEIGHTS[m] * avg[m] for m in WEIGHTS)
    worst = min(float(np.mean([per[k][m]["score"] for m in ("wrist", "thumb", "fingers", "fatigue")])) for k in per)
    return dict(params={k: v for k, v in d.items()}, per_hand=per, dock=dk, panel=pm,
                metric_scores=avg, composite=total, worst_hand_mean=worst)

INPUTS = dict(platinum_triggers=2, platinum_bumpers=2, ring_buttons=16, nickel_grip_buttons=8,
              under_stick_utility_buttons=4, total_dedicated_buttons=32,
              thumbsticks="2 non-clickable rigid-Z precision thumbsticks (no L3/R3); L3/R3 functions mapped to grip/ring buttons",
              locked_by="project, Dec 12, 2026")

def run():
    results = {}
    for name, d in DESIGNS.items():
        ring = True  # every body evaluated with the project 8-button ring fitted
        results[name] = evaluate(d, ring=ring)
    # project sketch variants with starting sketch angles [ASSUMED from sketch description]
    results["project Sketch Fixed-Cant"] = evaluate(project("fixed", 20, 10, 16, 104))
    results["project Sketch Accordion-Tilt"] = evaluate(project("accordion", 20, 10, 16, 104))
    results["Layout A Inward-V (fixed cant on sketch grips)"] = evaluate(project("fixed", 26, 14, 12, 106))
    results["Layout B Mid-Plane (flat faces on sketch grips)"] = evaluate(project("fixed", 0, 0, 0, 106))

    # Layout C continuous sweep
    sweep = []
    best = None
    for bridge in ("fixed", "accordion"):
        for rake in np.arange(14, 24.01, 1.0):
            for spacing in np.arange(88, 132.01, 4.0):
                for v in np.arange(0, 35.01, 2.5):
                    for roll in (0, 8, 12, 16, 20, 25):
                        for pitch in np.arange(0, 28.01, 4.0):
                            for panel in (1.0, 2.0, 3.0, 4.0):
                                d = project(bridge, float(v), float(roll), float(pitch), float(spacing), float(rake), panel)
                                e = evaluate(d)
                                rec = dict(bridge=bridge, rake=float(rake), spacing=float(spacing), v_cant=float(v),
                                           roll=float(roll), pitch=float(pitch), panel=panel,
                                           composite=e["composite"], metrics=e["metric_scores"])
                                sweep.append(rec)
                                if best is None or rec["composite"] > best["composite"]:
                                    best = rec
    sw = pd.DataFrame(sweep)
    top = sw.sort_values("composite", ascending=False).head(15)
    # best per bridge
    best_bridge = {b: sw[sw.bridge == b].sort_values("composite", ascending=False).iloc[0].to_dict() for b in ("fixed", "accordion")}
    # Layout A / B best within their definitions
    layA = sw[(sw.v_cant >= 10) & (sw.v_cant <= 35) & (sw.roll >= 8) & (sw.bridge == "fixed")].sort_values("composite", ascending=False).iloc[0].to_dict()
    layB = sw[(sw.v_cant == 0) & (sw.roll == 0) & (sw.pitch == 0)].sort_values("composite", ascending=False).iloc[0].to_dict()

    def from_rec(r):
        return evaluate(project(r["bridge"], r["v_cant"], r["roll"], r["pitch"], r["spacing"], r["rake"], r["panel"]))
    results["Layout C sweep best (overall)"] = from_rec(best)
    results["Layout C best fixed bridge"] = from_rec(best_bridge["fixed"])
    results["Layout C best accordion bridge"] = from_rec(best_bridge["accordion"])
    results["Layout A best in sweep"] = from_rec(layA)
    results["Layout B best in sweep"] = from_rec(layB)

    ranking = sorted(results.items(), key=lambda kv: -kv[1]["composite"])
    out = dict(
        title="Morph controller ergonomic hybrid grip study",
        date="2026-12-12",
        tags="[PUBLISHED] [MODELED] [DERIVED] [ASSUMED]",
        anthropometry=dict(source="ANSUR II public use files (2012), male n=%d, female n=%d, pooled" % (N_M, N_F),
                           pooled_marginal_percentiles=MARGINAL, design_hands=HANDS),
        weights=WEIGHTS, inputs=INPUTS,
        ranking=[dict(name=n, composite=round(r["composite"], 3), metrics={k: round(v, 3) for k, v in r["metric_scores"].items()}) for n, r in ranking],
        designs=results,
        sweep=dict(n_cases=len(sweep), best=best, best_by_bridge=best_bridge, layout_A_best=layA, layout_B_best=layB,
                   top15=top.to_dict(orient="records"),
                   sensitivity={p: sensitivity(sw, p) for p in ("rake", "spacing", "v_cant", "roll", "pitch", "panel")}),
    )
    return out, sw

def sensitivity(sw, p):
    g = sw.groupby(p)["composite"]
    return {str(k): dict(mean=round(float(v), 3), best=round(float(b), 3)) for k, v, b in zip(g.mean().index, g.mean().values, g.max().values)}

if __name__ == "__main__":
    out, sw = run()
    with open(os.path.join(HERE, "hybrid_grip_results.json"), "w") as fh:
        json.dump(out, fh, indent=1, default=float)
    for r in out["ranking"]:
        print("%-52s %7.3f  " % (r["name"], r["composite"]) + "  ".join("%s %.1f" % (k, v) for k, v in r["metrics"].items()))
    print("sweep", out["sweep"]["n_cases"], json.dumps(out["sweep"]["best"], default=float))
    print("A", json.dumps(out["sweep"]["layout_A_best"], default=float))
    print("B", json.dumps(out["sweep"]["layout_B_best"], default=float))
    print("bridge", json.dumps(out["sweep"]["best_by_bridge"], default=float))
