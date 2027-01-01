"""Blind first-principles physics predictions locked BEFORE loading published measurements."""
import sys, os, json, hashlib, datetime, math
import numpy as np

sys.path.insert(0, "/workspace/legal/day-one-rebuild-2026-12-29/tests/t03/common")
import engine_model as em

work = "/workspace/legal/day-one-rebuild-2026-12-29/tests/t03-review-b"
G0 = 9.80665

def bartz_throat_q(Pc_Pa, cstar, Dt, Tc, gamma, cp, mu=9.5e-5, Pr=0.72, Tw=900.0):
    """Standard Bartz (1957) peak rocket throat heat flux (MW/m2)."""
    r_curv = 0.75 * Dt
    sigma = 1.0 / (
        (0.5 * (Tw / Tc) * (1.0 + 0.5 * (gamma - 1.0)) + 0.5) ** 0.68
        * (1.0 + 0.5 * (gamma - 1.0)) ** 0.12
    )
    hg = (
        (0.026 / (Dt ** 0.2))
        * ((mu ** 0.2 * cp) / (Pr ** 0.6))
        * ((Pc_Pa / cstar) ** 0.8)
        * ((Dt / r_curv) ** 0.1)
        * sigma
    )
    Taw = Tc * (1.0 + (Pr ** (1.0 / 3.0)) * 0.5 * (gamma - 1.0)) / (1.0 + 0.5 * (gamma - 1.0))
    return hg * (Taw - Tw) / 1e6

def predict_engine(fuel, of, Pc_bar, eps_sl, eps_vac, F_ref_N, is_vac_ref=False, eta=0.965):
    Pc = Pc_bar * 1e5
    p_sl = em.propellant(fuel=fuel, pc=Pc, eps=eps_sl, of=of)
    p_vac = em.propellant(fuel=fuel, pc=Pc, eps=eps_vac, of=of)
    isp_sl = em.isp(p_sl, pa=101325.0, eta=eta)
    isp_vac = em.isp(p_vac, pa=0.0, eta=eta)
    isp_ref = isp_vac if is_vac_ref else isp_sl
    mdot = F_ref_N / (isp_ref * G0)
    cstar = p_sl["cstar"]
    At = mdot * cstar / Pc
    Dt = math.sqrt(4.0 * At / math.pi)
    De_sl = Dt * math.sqrt(eps_sl)
    De_vac = Dt * math.sqrt(eps_vac)
    q_throat = bartz_throat_q(Pc, cstar, Dt, p_sl["Tc"], p_sl["gamma"], p_sl["cp"])
    return {
        "Isp_SL_s": round(isp_sl, 2),
        "Isp_vac_s": round(isp_vac, 2),
        "cstar_m_s": round(cstar, 1),
        "Tc_K": round(p_sl["Tc"], 1),
        "Dt_m": round(Dt, 4),
        "De_SL_m": round(De_sl, 3),
        "De_vac_m": round(De_vac, 3),
        "q_throat_MW_m2": round(q_throat, 1),
        "mdot_kg_s": round(mdot, 1),
    }

# 1. Raptor 3 class methalox (Pc=350 bar, O/F=3.6, eps_sl=35, eps_vac=80, F_SL=280 tf)
raptor3_pred = predict_engine("methane", 3.6, 350.0, 35.0, 80.0, 280.0 * 9806.65, is_vac_ref=False)

# 2. RS-25 class hydrolox (Pc=206.4 bar, O/F=6.0, eps=69, F_vac=2279 kN)
rs25_pred = predict_engine("hydrogen", 6.0, 206.4, 69.0, 69.0, 2279e3, is_vac_ref=True)

# 3. Starship Block 3 reusable LEO & Mars refueled payload (Tsiolkovsky from first principles)
def starship_leo_payload(m_b_prop=3400.0, m_b_dry=200.0, m_b_res=280.0, isp_b=335.0,
                         m_s_prop=1500.0, m_s_dry=100.0, m_s_res=35.0, isp_s=368.0, dv_tot=9150.0):
    def residual(mp):
        m_s0 = m_s_dry + m_s_prop + mp
        m_s1 = m_s_dry + m_s_res + mp
        dv_s = isp_s * G0 * math.log(m_s0 / m_s1)
        m_b0 = m_b_dry + m_b_prop + m_s0
        m_b1 = m_b_dry + m_b_res + m_s0
        dv_b = isp_b * G0 * math.log(m_b0 / m_b1)
        return (dv_b + dv_s) - dv_tot
    lo, hi = 0.0, 400.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if residual(mid) > 0: lo = mid
        else: hi = mid
    return round(0.5 * (lo + hi), 1)

def starship_mars_payload(m_s_prop=1500.0, m_s_dry=100.0, isp_s=370.0, dv_mars=4350.0):
    ratio = math.exp(dv_mars / (isp_s * G0))
    return round(m_s_prop / (ratio - 1.0) - m_s_dry, 1)

# 4. Ground combined-cycle gas turbine (Brayton PR=23.8, TIT=1873 K + 3-pressure Rankine HRSG)
pr, gam_air, T1, T3, eta_c, eta_t = 23.8, 1.37, 288.15, 1873.15, 0.89, 0.91
T2 = T1 + (T1 * (pr ** ((gam_air - 1.0) / gam_air)) - T1) / eta_c
T4 = T3 - eta_t * (T3 - T3 / (pr ** ((gam_air - 1.0) / gam_air)))
w_net_gt = (T3 - T4) - (T2 - T1)
q_in_gt = T3 - T2
eta_gt = w_net_gt / q_in_gt
eta_ccgt = (w_net_gt + 0.82 * 0.39 * max(0.0, T4 - 370.0)) / q_in_gt

preds = {
    "locked_at_local": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S %Z"),
    "note": "Blind first-principles predictions locked BEFORE loading published benchmark values.",
    "raptor3_class": raptor3_pred,
    "rs25_class": rs25_pred,
    "starship_block3_leo_reusable_t": starship_leo_payload(),
    "starship_mars_refueled_t": starship_mars_payload(),
    "ground_ccgt_lhv_efficiency": round(eta_ccgt, 4),
    "ground_gt_simple_efficiency": round(eta_gt, 4),
}

pred_path = f"{work}/PREDICTIONS-LOCKED.json"
raw_bytes = json.dumps(preds, indent=2).encode("utf-8")
with open(pred_path, "wb") as f:
    f.write(raw_bytes)
sha = hashlib.sha256(raw_bytes).hexdigest()
with open(f"{work}/LOCK.txt", "w") as f:
    f.write(f"PREDICTIONS-LOCKED.json locked BEFORE comparing with published measurements.\n")
    f.write(f"Timestamp: {preds['locked_at_local']}\n")
    f.write(f"SHA-256: {sha}\n")
    f.write(f"Bytes: {len(raw_bytes)}\n")
print("LOCKED:", sha)
print(json.dumps(preds, indent=2))
