#!/usr/bin/env python3
"""FINAL COMBINE model (19 Nov 2026) = the COMBINE-AI-SI roofline model (work-combine-2026-11-19/cmb_model.py, source text patched, nothing there changed) + the gaps found in AUDIT-MISSED:
 tim  += "TS-M01"   the new-media idea TS-M01 (field-aligned dielectric flakes in the organic matrices; the-only recipes; per-case R from the 771-candidate re-screen, ck/newmedia_his.json)
 base  ceramic / metal package base families (the registry: AlN, alumina, SiC, Si3N4, LTCC, fused-silica/glass core, hybrids of the; optional-comparison adds Cu-Mo, Al-SiC, Cu-diamond)
 pyk   pykrete (fibre-ice) buffer on the rack loop (the 13 Nov question): lowers the rejection temperature by a few K (A)
 qp    the quantum parts inside the AI/SI stack, bit mask: 1 linked holders (/; route failure falls by the link2 race ratio), 2 photon source+selectors, 4 quantum-memory analog, 8 sensing (2,4,8: no throughput mapping exists in the words; cost only)
 ql    quantum tech beyond qubits (the 18 Nov 12:39 AM): 1 secure link (key distribution, throughput x0.998, 0.8 kW), 2 timing (0.1 kW); no throughput gain claimed, security value is outside J
All new numbers are assumptions (A), declared in the report; worst/mid/best as before."""
import os, sys, json
H = "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16"; CMB = H + "/work-combine-2026-11-19"; FIN = H + "/work-final-2026-11-19"
sys.path.insert(0, CMB); sys.path.insert(0, H + "/work-race-g1-2026-11-19")
src = open(CMB + "/cmb_model.py").read
def rep(a, b, n=1):
    global src
    assert src.count(a) >= 1, a
    src = src.replace(a, b, n)
MODE = os.environ.get("FM_MODE", "the")
_T = ["public", "saved", "tuned", "blend", "hispaste", "U1", "TS-M01", "TS-M08"]   # the + derived-from-the ([REDACTED media A] paste = saved/tuned; TS-M01..TS-M10 new media: TS-M01 aligned flakes, TS-M08 switching paste); comparison mode differs only in the bases
TIMS = {"the": _T, "asst": _T}[MODE]
rep('("tim", ["public", "saved", "tuned", "blend"])', '("tim", %r)' % (TIMS,))
rep('("qubit", [0, 1])]', '("qubit", [0, 1]), ("base", list(BASES)), ("pyk", [0, 1]), ("qp", list(range(16))), ("ql", [0, 1, 2, 3])]')
rep('brains=0, core=0, qubit=0)', 'brains=0, core=0, qubit=0, base="cu", pyk=0, qp=0, ql=0)')
rep('the = load_his', '''the = load_his
_nm = json.load(open(FIN + "/ck/newmedia_his.json")); BASES = dict(BASEDEF_HIS)
for _c in CASES: the["tim"][("TS-M01", _c)] = _nm["N1_best_all"][_c]["R_case"]; the["tim"][("hispaste", _c)] = _nm["hispaste_R"][_c]; the["tim"][("U1", _c)] = 1.0 / json.load(open(FIN + "/ck/diamond_his.json"))["results"]["U1|" + _c]["truth"]; the["tim"][("TS-M08", _c)] = 15.74 * {"worst": 1.656, "mid": 1.0, "best": 0.676}[_c]
LINKG = json.load(open(FIN + "/ck/linkg.json"))''')
src = src.replace('H = "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16"; G1', 'G1', 1) if False else src
rep('R_route = rt_succ', "R_route = (1 - (1 - rt_succ) / LINKG[case]) if (cfg['qp'] & 1) else rt_succ")
rep('extra = QUBIT_KW if cfg["qubit"] else 0.0', 'extra = (QUBIT_KW if cfg["qubit"] else 0.0) + 1e3 * (0.2 * bool(cfg["qp"] & 1) + 0.5 * bool(cfg["qp"] & 2) + 0.4 * bool(cfg["qp"] & 4) + 0.3 * bool(cfg["qp"] & 8) + 0.8 * bool(cfg["ql"] & 1) + 0.1 * bool(cfg["ql"] & 2))')
rep('Tj = Tin + Pdie * Rconv + Pdie / AREA * Rtim', 'Tj = Tin + Pdie * (Rconv + BASES[cfg["base"]][0]) + Pdie / AREA * Rtim')
rep('        f_th = 1 + pc["slope"] * (85.0 - Tj)', '        if Tj > 110.0: return dict(tps=1e-9, R=1e-9, J=0.0, P=Ptot / 1e3, Tj=Tj, f=0.0, ept=1e9)\n        f_th = 1 + pc["slope"] * (85.0 - Tj)')
rep('R = R_route * xacc', 'R = R_route * xacc * (1 + RELLOSS[case] * (BASES["cu"][1] - BASES[cfg["base"]][1]))')
rep('Trej = pc["amb"] + 10.0', 'Trej = pc["amb"] + 10.0 - (PYK[case] if cfg["pyk"] else 0.0)')
rep('tps = ntok / t * (1 + xg)', 'tps = ntok / t * (1 + xg) * (0.998 if cfg["ql"] & 1 else 1.0)')
rep('return int(cfg["mem"] != "HBM")', 'return int(cfg["base"] != "cu") + int(cfg["pyk"]) + int(cfg["qp"] > 0) + int(cfg["ql"] > 0) + int(cfg["mem"] != "HBM")')
rep('+ int(cfg["tim"] != "public")', '+ int(cfg["tim"] != "public")')
pre = '''
PYK = {"worst": 1.0, "mid": 3.0, "best": 5.0}                       # K lower rejection temperature from a fibre-ice buffer on the loop (A)
RELLOSS = {"worst": 0.03, "mid": 0.015, "best": 0.005}              # package reliability gain per unit of CTE-mismatch share removed versus a copper base (copper = reference, public baseline unchanged) (A)
def _b(k, cte): return (1.875 / k - 1.875 / 400.0 * 1.0, abs(cte - 2.6) / 14.4)   # (extra K/W of a 3 mm base over the 1,600 mm2 die vs copper, CTE-mismatch share)
BASEDEF_HIS = {"cu": _b(400, 17), "aln": _b(170, 4.5), "al2o3": _b(30, 7.2), "sic": _b(150, 4.0), "si3n4": _b(90, 3.0), "ltcc": _b(3, 6.0), "silica-glass-core": _b(1.4, 0.55),
               "aln+cu-inserts": _b(0.3 * 400 + 0.7 * 170, 0.3 * 17 + 0.7 * 4.5), "sic+cu-inserts": _b(0.3 * 400 + 0.7 * 150, 0.3 * 17 + 0.7 * 4.0)}
BASEDEF_ASST = {"cumo": _b(200, 7.0), "alsic": _b(190, 7.5)}
BASEDEF_HIS["cudia"] = _b(500, 6.0)   # Cu-diamond spreader: part of the cooling stack (the idea, adopted 12 Nov 11:36 PM)
'''
src = pre + src
if MODE == "asst": src = src.replace("BASES = dict(BASEDEF_HIS)", "BASES = dict(BASEDEF_HIS, **BASEDEF_ASST)")
src = src.replace('H = "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16"; G1', 'G1', 1) if False else src
src = src.replace("H = \"/workspace", "H = \"/workspace", 1)
g = globals.copy; g["__name__"] = "fm_inner"; g["__file__"] = CMB + "/cmb_model.py"; exec(compile(src, "fm_inner.py", "exec"), g)
globals.update({k: v for k, v in g.items if not k.startswith("__")})
