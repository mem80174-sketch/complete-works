#!/usr/bin/env python3
"""Rev 6 Upside-Down Hex Diamond console, drawer-free pure Tier-C thermal sweep.
Private concept screening, modeled only (lumped network, not CFD, not prototype data).
Reuses the Rev 5 script and the Rev 4 shared physics unchanged (imported, never edited) so Rev 5 reproduces first.
Tags: [PUBLISHED] [MODELED] [DERIVED] [ASSUMED]. No claim text.
Change vs Rev 5: the underneath screen drawer / charging tray bay (13.0 mm for the 8 in drawer in Rev 5) is removed;
the companion screen + charging pad ship in a separate matching case in the retail box.
"""
import sys, os, json, math
sys.dont_write_bytecode = True
sys.path.insert(0, "/workspace/legal/private-concepts/rev5-hex-diamond-sim-2026-12-12")
import run_rev5_hex_diamond_sweep as r5
fs = r5.fs
from scipy.optimize import brentq
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
REV5_JSON = "/workspace/legal/private-concepts/rev5-hex-diamond-sim-2026-12-12/rev5_hex_diamond_results.json"
MODES = [("whisper", 30.0, 1.0), ("performance", 33.5, 1.0), ("overclock_boost", 37.0, 1.2)]
DRAWER_T_REV5 = r5.drawer(r5.SCREENS["alt_8in_190x125x9"])["T"]          # 13.0 mm [DERIVED from Rev 5 script]
DRAWER_AREA_REV5 = r5.drawer(r5.SCREENS["alt_8in_190x125x9"])["area_m2"]
L_REF = 56.74                                                              # Rev 5 fin height mm
FIN_PITCH_MM = 2.0 / fs.BETA * 1000.0                                      # 5.0 mm from area density 400 m2/m3 [DERIVED]
FIN_T_MM = FIN_PITCH_MM - fs.S_GAP * 1000.0                                # 1.5 mm = pitch - 3.5 mm channel gap [DERIVED]
K_AL, K_CU = 205.0, 385.0                                                  # W/mK commercial 6063 Al / Cu [PUBLISHED typical]
ETA_CAL_CAP = 0.98

def eta_t(L_mm, h, k):
    """Straight fin, base at the vapor chamber, adiabatic tip: eta = tanh(mL)/(mL), m = sqrt(2h/(k t)) [PUBLISHED]."""
    m = math.sqrt(2.0 * h / (k * FIN_T_MM / 1000.0)); x = m * L_mm / 1000.0
    return math.tanh(x) / x, x

def marginal(L_mm, h, k):
    """d(eta*L)/dL = sech^2(mL): share of each added mm that still works as full fin surface [DERIVED]."""
    _, x = eta_t(L_mm, h, k); return 1.0 / math.cosh(x) ** 2

def eta_for(model, L_mm, h):
    if model == "R5law": return fs.ETA_FIN
    if model == "CAL": return min(ETA_CAL_CAP, fs.ETA_FIN * eta_t(L_mm, h, K_AL)[0] / eta_t(L_REF, h, K_AL)[0])
    if model == "ABS_Al": return eta_t(L_mm, h, K_AL)[0]
    if model == "ABS_Cu": return eta_t(L_mm, h, K_CU)[0]
    raise KeyError(model)
MODELS = ["R5law", "CAL", "ABS_Al", "ABS_Cu"]

def pack(g, H, fin_h):
    L = r5.layouts(wall=True)["G"]
    gf = fs.geom("bipyramid", r5.profile(g), H)
    cart = r5.best_cart_z(g, "universal_60x45x8")
    a_base_in = g["a_base"] - fs.WALL_T
    return dict(top_fan=r5.top_fan_fit(g), cartridge_universal=cart, io_G=r5.io_check(g, L),
                rear_fan_facet_edge_at_58mm=r5.facet_edge_at(58.0, g), rear_fan_needs_mm=128.0,
                rear_fan_margin_mm=r5.facet_edge_at(58.0, g) - 128.0,
                chin_facet_edge_at_26mm=r5.facet_edge_at(26.0, g), chin_needs_mm=140.0 + 20.0,
                chin_margin_mm=r5.facet_edge_at(26.0, g) - 160.0,
                ring_to_wall_gap_base_mm=a_base_in - fs.RING_OUT,
                usable_L=gf["usable_L"], tip_mass_deg=gf["tip_mass_deg"], envelope_L=g["envelope_L"],
                fin_h_mm=fin_h, F2F_waist=g["F2F_waist"], footprint_base_cm2=g["footprint_base_cm2"],
                packaging_pass=bool(r5.top_fan_fit(g)["margin_mm"] >= 0 and not cart.get("no_fit") and gf["tip_mass_deg"] >= 70.0
                                    and r5.facet_edge_at(58.0, g) >= 128.0 and r5.facet_edge_at(26.0, g) >= 160.0))

def run_case(spec):
    """spec: key, F2F, H, bay (mm of the underside bay left), drawer_area (m2 removed from foot spreader), modes, full."""
    key, F2F, H, bay, darea = spec["key"], spec["F2F"], spec["H"], spec["bay"], spec["drawer_area"]
    modes = [m for m in MODES if m[0] in spec.get("modes", ["whisper", "performance", "overclock_boost"])]
    L = r5.layouts(wall=True)
    g = r5.geometry(F2F, H, 50.0, 8.0, True)
    fin = r5.set_fin(H, bay); bp = r5.profile(g)
    il = r5.liner_IL(g, 0.65); fp = r5.foot_pad(g, darea)
    rec = dict(key=key, F2F=F2F, H=H, bay_left_mm=bay, reclaimed_mm=DRAWER_T_REV5 - bay, drawer_area_m2=darea, fin=fin,
               liner_IL_dB=il, foot=fp, modes={})
    for m, ceil, rmax in modes:
        s = r5.optimize(L["G"], bp, ceil, rmax, liner_il=il, step=0.1, foot_gap=fp)
        if s is None: rec["modes"][m] = None; continue
        th0 = fs.thermal("bipyramid", bp, H, s["Q"], 1.0)
        h_true = th0["h_plain"] * th0["E_total"]
        per = {}
        for mod in MODELS:
            fs.ETA_FIN = 0.85
            eta = eta_for(mod, fin["fin_h_mm"], h_true)
            fs.ETA_FIN = eta
            out = r5.summarize(s, bp, H, L["G"], fp)
            th = fs.thermal("bipyramid", bp, H, s["Q"], 1.0)
            out.update(eta_f_used=eta, ntu=th["ntu"], eps=th["eps"], h_eff_W_m2K=th["h_eff"], h_true_W_m2K=h_true,
                       E_total=th["E_total"], dT_air_per_W=th["dT_air"], dT_junction_per_W=th["dT_junction"])
            per[mod] = out
        fs.ETA_FIN = 0.85
        e_al, x_al = eta_t(fin["fin_h_mm"], h_true, K_AL); e_cu, x_cu = eta_t(fin["fin_h_mm"], h_true, K_CU)
        rec["modes"][m] = dict(models=per, fin_physics=dict(h_true_W_m2K=h_true, eta_tanh_Al=e_al, mL_Al=x_al, marginal_Al=marginal(fin["fin_h_mm"], h_true, K_AL),
                                                            eta_tanh_Cu=e_cu, mL_Cu=x_cu, marginal_Cu=marginal(fin["fin_h_mm"], h_true, K_CU),
                                                            eta_tanh_Al_at_Rev5_height=eta_t(L_REF, h_true, K_AL)[0], A_face_m2=fs.A_FACE, fin_area_m2=fs.FIN_AREA))
    rec["packaging"] = pack(g, H, fin["fin_h_mm"])
    return rec

def drawerfree(key, F2F, H, bay=0.0, darea=0.0, modes=None):
    return dict(key=key, F2F=F2F, H=H, bay=bay, drawer_area=darea, modes=modes or ["whisper", "performance", "overclock_boost"])

def whisper_W(F2F, H, model):
    r = run_case(drawerfree("b", F2F, H, modes=["whisper"]))
    w = r["modes"]["whisper"]
    return 0.0 if w is None else w["models"][model]["P_max_W_at_Tj95"]   # 0.0 W = no feasible fan solution at that geometry (guard)

def bisect_axis(axis, lo, hi, target, model):
    f = (lambda x: whisper_W(318.6973485926734, x, model) - target) if axis == "H" else (lambda x: whisper_W(x, 150.0, model) - target)
    flo, fhi = f(lo), f(hi)
    if flo > 0: return dict(axis=axis, model=model, note="already above target at lower bound", lo=lo, W_lo=flo + target)
    if fhi < 0: return dict(axis=axis, model=model, note="below target at upper bound", hi=hi, W_hi=fhi + target)
    x = brentq(f, lo, hi, xtol=0.01)
    return dict(axis=axis, model=model, crossing_mm=x, W_at_crossing=f(x) + target)

def bis_task(a):
    return bisect_axis(*a)

def main():
    R5 = json.load(open(REV5_JSON))
    hold = R5["final_candidates"]["R5_hold_318p7x150_8in"]["layouts"]["G"]
    ref = {m: dict(P=hold[m]["P_max_W_at_Tj95"], total_CFM=hold[m]["total_CFM"], top_CFM=hold[m]["top_CFM"]) for m in ("whisper", "performance", "overclock_boost")}
    F = 318.6973485926734
    specs = []
    # Variant A decomposition: Rev 5 reproduction, fin-only, fin + full foot pad, split of the reclaimed 13.0 mm
    specs.append(drawerfree("A0_rev5_repro", F, 150.0, bay=DRAWER_T_REV5, darea=DRAWER_AREA_REV5))
    specs.append(drawerfree("A1_fin_only_foot_pad_unchanged", F, 150.0, bay=0.0, darea=DRAWER_AREA_REV5))
    specs.append(drawerfree("A2_full_reclaim_full_foot_pad", F, 150.0, bay=0.0, darea=0.0))
    for b in (9.75, 6.5, 3.25):
        specs.append(drawerfree("Asplit_bay_left_%.2f" % b, F, 150.0, bay=b, darea=0.0, modes=["whisper"]))
    specs.append(drawerfree("Asplit_bay_left_13.00_foot_only", F, 150.0, bay=DRAWER_T_REV5, darea=0.0, modes=["whisper"]))
    # Variant B
    for H in (115.0, 120.0, 125.0, 130.0, 135.0, 140.0, 145.0, 150.0):
        specs.append(drawerfree("B_H%d" % H, F, H))
    # Variant C
    for ff in (280.0, 290.0, 300.0, 310.0):
        specs.append(drawerfree("C_F%d" % ff, ff, 150.0))
    with Pool(8) as p:
        res = p.map(run_case, specs, chunksize=1)
        bis = p.map(bis_task, [("H", 90.0, 150.0, ref["whisper"]["P"], "R5law"), ("H", 90.0, 150.0, ref["whisper"]["P"], "CAL"),
                               ("F2F", 240.0, 318.6973485926734, ref["whisper"]["P"], "R5law"), ("F2F", 240.0, 318.6973485926734, ref["whisper"]["P"], "CAL")])
    cases = {r["key"]: r for r in res}
    # eta vs fin height table at A2 whisper h
    h_w = cases["A2_full_reclaim_full_foot_pad"]["modes"]["whisper"]["fin_physics"]["h_true_W_m2K"]
    etatab = [dict(L_mm=L, eta_Al=eta_t(L, h_w, K_AL)[0], mL_Al=eta_t(L, h_w, K_AL)[1], marginal_Al=marginal(L, h_w, K_AL),
                   eta_Cu=eta_t(L, h_w, K_CU)[0], marginal_Cu=marginal(L, h_w, K_CU), effective_height_Al_mm=eta_t(L, h_w, K_AL)[0] * L)
              for L in (36.74, 43.74, 49.74, 53.74, 56.74, 60.0, 63.24, 65.0, 69.74, 71.74, 75.0, 80.0, 90.0, 100.0)]
    out = dict(meta=dict(title="Rev 6 Hex Diamond drawer-free pure Tier-C sweep", date="2026-12-12", tier="C-tier public-safe consumer gaming hardware only",
                         basis="Rev 5 script imported unchanged; Layout G, ripple matting alpha 0.65, cooled foot pad, Tj 95 C, 25 C ambient; optimizer step 0.1 (same as Rev 5 stage 2)",
                         drawer_bay_reclaimed_mm=DRAWER_T_REV5, drawer_area_m2_rev5=DRAWER_AREA_REV5, rev5_fin_h_mm=L_REF,
                         fin_pitch_mm=FIN_PITCH_MM, fin_thickness_mm=FIN_T_MM, k_Al=K_AL, k_Cu=K_CU,
                         eta_models=dict(R5law="Rev 5 script constant eta_f = 0.85 at every fin height (no tanh in the Rev 5 script)",
                                         CAL="0.85 x tanh(mL)/(mL) at fin height divided by the same at 56.74 mm, same h, Al k=205 (reproduces Rev 5 exactly; taller fins pay the tanh penalty)",
                                         ABS_Al="absolute tanh(mL)/(mL), aluminum fins k=205", ABS_Cu="absolute tanh(mL)/(mL), copper fins k=385"),
                         stack_note="z_fin0 = feet 6.0 + bay + plate 3.0 + pcb 1.6 + pad 1.0 + vc 4.0; Rev 5 bay = drawer 13.0 mm, Rev 6 bay = 0; z_fin1 = H - 64.66 fixed",
                         plenum_note="Rev 5 lumped model has no explicit lower-plenum loss term; plenum gain shows up only as lower fin impedance (bigger A_FACE) and the larger cooled foot spreader. Extra empty lower-plenum height is not credited."),
               rev5_reference=ref, cases=cases, bisections=bis, eta_vs_fin_height_whisper_h=etatab)
    with open(os.path.join(HERE, "rev6_drawerfree_results.json"), "w") as f:
        json.dump(out, f, indent=1, default=float)
    os.chmod(os.path.join(HERE, "rev6_drawerfree_results.json"), 0o600)
    print("WROTE results")

if __name__ == "__main__":
    main()
