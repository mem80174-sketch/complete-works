""" max-improve sims for #378 (plug-in memory stick) and #379 exhaust-heat lane.
Every input is tagged: quote (public source), derived, ASSUMED, or the (from prior runs). Sim-only results are labelled sim."""
import json, math
out = {}
# ---------------- #378 ----------------
PJ_TOWER = 3.47            # pJ/bit, the Gen-1 tower (2 towers, 4.61 TB/s at 128 W) -> derived, sims_ Q55 / 
PHY = {'best': 4.4, 'mid': 11.6, 'worst': 27.7}   # pJ/bit DDR-class interface: Kossel ESSCIRC 2014 (TX 4.4); CICC 2011 bi-modal 11.6 / 27.7 mW/Gbps (quote)
RCD = 0.542                # W, DDR5 register/clock driver, US 10,401,899 B2 (quote)
SERDES = 11.4              # pJ/bit PCIe 5.0 transceiver incl. PLL, Bichan CICC 2020 (quote)
DUTY = {'no Syldrun': 1.0, 'Syldrun 0.7': 0.7, 'Syldrun 0.5': 0.5}   # ASSUMED duty, same as full run
SLOT = {'DIMM': 5.9, 'E3.S 1T': 25.0, 'E3.S 2T': 40.0, 'E3.L 2T': 70.0, 'AIC x16': 75.0}  # W (derived/quote, full run)
LINK = {'DDR5-5600': 44.8, 'DDR5-8000': 64.0, 'PCIe5 x8': 31.5, 'PCIe5 x16': 63.0}  # GB/s (derived)
def W(gbs, pj): return gbs * 8 * pj / 1000.0  # GB/s * 8 = Gb/s ; Gb/s * pJ/bit = mW -> /1000 W
A = {}
for sp in ('DDR5-5600', 'DDR5-8000'):
    for case, pj in PHY.items:
        tower, phy = W(LINK[sp], PJ_TOWER), W(LINK[sp], pj)
        for dn, d in DUTY.items:
            tot = d * (tower + phy) + RCD
            A[f'{sp}|{case}|{dn}'] = dict(tower_W=round(tower, 2), phy_W=round(phy, 2), rcd_W=RCD, total_W=round(tot, 2), x_of_DIMM_5p9W=round(tot / SLOT['DIMM'], 2))
B = {}
for key, link, slots in (('x8', 'PCIe5 x8', ('E3.S 1T', 'E3.S 2T')), ('x16', 'PCIe5 x16', ('E3.L 2T', 'AIC x16'))):
    tower, ser = W(LINK[link], PJ_TOWER), 2 * W(LINK[link], SERDES)  # both directions loaded
    for dn, d in DUTY.items:
        dyn = d * (tower + ser)
        B[f'{key}|{dn}'] = dict(tower_W=round(tower, 2), serdes_both_dir_W=round(ser, 2), load_W=round(dyn, 2),
                                headroom_for_controller_core_W={s: round(SLOT[s] - dyn, 1) for s in slots})
out['378'] = dict(A=A, B=B, C='public DDR5 stick unchanged; the towers on the CPU/GPU package (already modelled, fits as-is)',
                  anchor='Micron CZ120 CXL module (E3.S 2T, PCIe5 x8): 27 W typical 128 GB / 31 W 256 GB, whole module incl. DRAM and controller (vendor page) -> shows a CXL controller + memory fit a 40 W 2T slot today',
                  limit='Bandwidth: AT LIMIT - each path is capped by its slot link (44.8/64 GB/s DIMM, 31.5 GB/s x8, 63 GB/s x16); Syldrun cannot exceed the link. Power: fits on B and the x16 card with wide headroom; DIMM path A at DDR5-5600 is 1.01x at mid without Syldrun (borderline) and 0.73x with Syldrun 0.7; worst-case interface energy needs Syldrun 0.5 to reach 1.04x; DDR5-8000 needs Syldrun (1.40x without, 1.01x at 0.7, 0.75x at 0.5). Height of towers under 31.25 mm and capacity per stick are NOT modelled (needs sim/bench).')
# ---------------- #379 exhaust lane ----------------
def carnot(th, tc): return 1 - (tc + 273.15) / (th + 273.15)
def te(th, zt, tc): m = math.sqrt(1 + zt); return carnot(th, tc) * (m - 1) / (m + (tc + 273.15) / (th + 273.15))
TH = dict(worst=250.0, mid=400.0, best=600.0); ZT = dict(worst=0.5, mid=1.0, best=1.5); FIX = dict(worst=50.0, mid=20.0, best=5.0); Q = 40000.0
U = dict(worst=0.5, mid=0.7, best=0.85); TC2 = 80.0
L = {}
for c in TH:
    e1 = te(TH[c], ZT[c], 25); e2 = te(TH[c], ZT[c], TC2)
    L[c] = dict(T_hot_C=TH[c], ZT=ZT[c], carnot_pct=round(100 * carnot(TH[c], 25), 2),
                C_skin_electric_pct=round(100 * (e1 * Q - FIX[c]) / Q, 3),
                M_cascade_use_pct=round(100 * (e2 + U[c] * (1 - e2)) - 100 * FIX[c] / Q, 1),
                M_cascade_work_eq_pct=round(100 * (e2 + U[c] * (1 - e2) * carnot(TC2, 25)) - 100 * FIX[c] / Q, 2))
assert abs(L['mid']['C_skin_electric_pct'] - 12.375) < 0.01
# P: ion-conducting ceramic reversible split cell kept conductive by exhaust heat ( "use that very heat ... Plus in reverse").
# Reverse (recharge) direction: share of the splitting energy that heat can pay = (dH - dG)/dH for H2O(g) -> H2 + 1/2 O2 (NIST-JANAF H-064, quote).
J = {}
for line in open('../sources/NIST-JANAF-H-064-water-gas.txt'):
    p = line.split
    try: J[float(p[0])] = (float(p[5]), float(p[6]))
    except Exception: pass
def share(Tk):
    ks = sorted(J); lo = max(k for k in ks if k <= Tk); hi = min(k for k in ks if k >= Tk)
    f = 0 if hi == lo else (Tk - lo) / (hi - lo)
    dH = J[lo][0] + f * (J[hi][0] - J[lo][0]); dG = J[lo][1] + f * (J[hi][1] - J[lo][1])
    return round(100 * (dH - dG) / dH, 1), round(-dG / 96.485 / 2, 3)
OPS = dict(worst='below public ion-ceramic range (proton ceramics ~400-600 C, SOFC/SOEC ~600-1000 C): P mode off, falls back to M',
           mid='low end of proton-ceramic range: P mode possible only if the cell conducts at 400 C (bench)', best='inside both ranges')
for c in TH:
    s, v = share(TH[c] + 273.15)
    L[c].update(P_heat_share_of_recharge_pct=s, P_reversible_voltage_V=v, P_note=OPS[c])
out['379'] = dict(lane=L, limit='AT LIMIT for electricity: Carnot 55.71% at mid (43.0/55.7/65.9% worst/mid/best); a TE skin reaches 5.3/12.4/19.9% and the cascade 11.2/19.9/28.4% work-equivalent. Heat USE reaches 51.8/73.0/87.6% only because leftover heat is used as heat (share ASSUMED). The ion-ceramic P mode does not turn heat into power; it lets exhaust heat keep the cell conductive and, in reverse, pay up to 14.3% (400 C) / 19.2% (600 C) of the splitting energy as heat instead of electricity (thermodynamic ceiling, JANAF). Further gains need bench data (real ZT, real heat demand, real cell losses).')
json.dump(out, open('../outputs/maximprove_.json', 'w'), indent=1)
for k in ('DDR5-5600|mid|no Syldrun', 'DDR5-5600|mid|Syldrun 0.7', 'DDR5-5600|worst|no Syldrun', 'DDR5-5600|worst|Syldrun 0.5', 'DDR5-5600|best|no Syldrun', 'DDR5-8000|mid|no Syldrun', 'DDR5-8000|mid|Syldrun 0.7', 'DDR5-8000|mid|Syldrun 0.5'): print(k, A[k])
for k in B: print(k, B[k])
for c in L: print(c, L[c])
