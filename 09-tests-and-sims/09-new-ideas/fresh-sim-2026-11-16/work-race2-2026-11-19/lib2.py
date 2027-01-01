"""Group-2 race library (19 Nov 2026): the registry (341 materials) + race-2 additions (superconductors, supermetals, unconventional) marked added=True.
All property values are handbook-range stand-ins (A), not lab data. Additions that win go to the sealed file as numbered choices (named by number only in reports)."""
import os, sys, math, json, random
H = "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16"; RHERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H + "/work-pool-2026-11-18"); sys.path.insert(0, H + "/work-race-2026-11-18")
_cwd = os.getcwd
from common import *            # work-pool common (chdirs around itself)
import mats_extra as XM, screen as S
os.chdir(_cwd)
from race_common import Evaluator, coord_descent, bayes_opt
XM.add_all; MAT = dict(C.MATS)
CASES = ("worst", "middle", "best")
CASE = {"worst": dict(perf=0.8, cost=1.3, hot=45, cold=-30, load=1.2, drift=1.8, disrupt=14),
        "middle": dict(perf=1.0, cost=1.0, hot=30, cold=-10, load=1.0, drift=1.3, disrupt=6),
        "best": dict(perf=1.1, cost=0.85, hot=20, cold=5, load=0.9, drift=1.1, disrupt=2)}
# ---- additions: id: (name, cats, form, k, cp, rho, Tlo, Thi, cost, safety, extra)   k W/mK, cp kJ/kgK, rho g/cc, cost $/kg
ADD = {
 "ti64": ("Titanium Ti-6Al-4V", ("MET",), "solid", 6.7, 0.53, 4.43, -250, 600, 25, 1, dict(E=114, sy=880, cte=8.6)),
 "in718": ("Inconel 718", ("MET",), "solid", 11.4, 0.44, 8.19, -250, 700, 40, 1, dict(E=200, sy=1030, cte=13)),
 "ta": ("Tantalum", ("MET",), "solid", 57, 0.14, 16.7, -250, 1500, 300, 1, dict(E=186, sy=170, cte=6.3)),
 "re": ("Rhenium", ("MET",), "solid", 48, 0.14, 21.0, -250, 1800, 3000, 1, dict(E=463, sy=290, cte=6.2)),
 "cumo": ("Copper-molybdenum", ("MET", "COM"), "solid", 200, 0.30, 9.9, -250, 600, 150, 1, dict(E=270, sy=250, cte=7.0)),
 "alsic": ("Aluminium-silicon carbide", ("MET", "CER", "COM"), "solid", 200, 0.80, 3.0, -250, 400, 40, 1, dict(E=200, sy=300, cte=8.0)),
 "cudia": ("Copper-diamond composite", ("MET", "CAR", "COM"), "solid", 500, 0.40, 5.9, -250, 500, 1500, 1, dict(E=450, sy=250, cte=6.0)),
 "bmg": ("Bulk metallic glass (Zr-based)", ("MET",), "solid", 5, 0.40, 6.1, -200, 350, 100, 1, dict(E=95, sy=1800, cte=10)),
 "hea": ("High-entropy alloy CrMnFeCoNi", ("MET",), "solid", 12, 0.46, 7.9, -269, 800, 60, 1, dict(E=200, sy=400, cte=12)),
 "maraging": ("Maraging steel 300", ("MET",), "solid", 25, 0.46, 8.0, -100, 450, 8, 1, dict(E=190, sy=1900, cte=10)),
 "cucrzr": ("Copper-chromium-zirconium", ("MET",), "solid", 320, 0.38, 8.9, -250, 500, 14, 1, dict(E=130, sy=450, cte=17)),
 "glidcop": ("Dispersion-strengthened copper", ("MET",), "solid", 360, 0.39, 8.8, -250, 900, 25, 1, dict(E=130, sy=400, cte=16.6)),
 "hbn": ("Hexagonal boron nitride sheet", ("CER",), "solid", 400, 0.8, 2.1, -250, 900, 800, 1, dict(E=270, sy=100, cte=-2.7)),
 "bas": ("Boron arsenide (lab crystal)", ("CER",), "solid", 1000, 0.5, 5.2, -250, 800, 50000, 3, dict(E=250, sy=100, cte=4.0)),
 "mxene": ("MXene film", ("CER", "CAR"), "solid", 50, 0.5, 3.8, -200, 300, 20000, 1, dict(E=330, sy=100, cte=8.0)),
 "aerographite": ("Aerographite / graphene aerogel", ("CAR",), "foam", 0.012, 0.7, 0.01, -200, 400, 3000, 1, {}),
 "ilemim": ("Ionic liquid EMIM-BF4", ("ORG-O",), "liquid", 0.2, 1.3, 1.29, -10, 300, 400, 2, dict(mu=38.0)),
 "ln2": ("Liquid nitrogen (cryo)", ("GAS",), "liquid", 0.14, 2.0, 0.81, -210, -196, 0.3, 1, dict(mu=0.16)),
 "radfilm": ("Radiative-cooling metamaterial film", ("POL", "COM"), "solid", 0.2, 1.2, 1.0, -100, 120, 150, 1, dict(alpha=0.04, eps=0.95)),
 "vo2": ("VO2 thermochromic surface", ("CER", "COM"), "solid", 4, 0.7, 4.6, -100, 300, 600, 1, dict(alpha=0.35, eps=0.6)),
 "gd": ("Gadolinium (magnetocaloric)", ("MET",), "solid", 11, 0.24, 7.9, -200, 300, 3000, 2, dict(E=55, sy=100, cte=9)),
}
def _mk(i, d):
    n, cats, form, k, cp, rho, tlo, thi, cost, saf, ex = d
    m = dict(id=i, name=n, cats=cats, form=form, k=k, cp=cp, rho=rho, Tlo=tlo, Thi=thi, cost=cost, supply="global", safety=saf, diel="N" if "MET" in cats else "Y", vac=2, src="A:race2-added", added=True, note="race-2 library addition")
    m.update(ex); return m
for i, d in ADD.items: MAT[i] = _mk(i, d)
# superconductors / normal conductors: Tc K, Jc0 A/mm2 (4.2 K, engineering stand-in), kleak W/mK, cost $/kA-m, name
SC = {"nbti": (9.2, 2500, 150, 1.0), "nb3sn": (18.0, 4000, 120, 5.0), "mgb2": (39.0, 1500, 40, 2.0), "rebco": (92.0, 6000, 15, 30.0), "bscco": (110.0, 2500, 20, 40.0), "nb": (9.2, 800, 54, 3.0), "fesc": (55.0, 500, 30, 10.0)}
SC_NAMES = {"nbti": "NbTi", "nb3sn": "Nb3Sn", "mgb2": "MgB2", "rebco": "REBCO tape", "bscco": "BSCCO-2223", "nb": "Niobium", "fesc": "Iron-based SC wire", "cu": "OFHC copper (normal)", "al": "6N aluminium (normal)"}
_scr = {}
def verdict(i, cls):
    if i not in _scr:
        v, why, p = S.screen(MAT[i]); _scr[i] = v
    return _scr[i][cls]
def pool(forms=None, cats=None, cls="PKG", exclude=, maxsafety=3, extra=):
    out = []
    for i, m in MAT.items:
        if i in exclude: continue
        if forms and m["form"] not in forms: continue
        if cats and not (set(cats) & set(m["cats"])): continue
        if m["safety"] > maxsafety: continue
        try:
            if verdict(i, cls) == "excl" and i not in extra: continue
        except Exception: continue
        out.append(i)
    for i in extra:
        if i not in out and i in MAT: out.append(i)
    return sorted(out)
def mu_of(m): return (m.get("mu") or (0.02 if m["form"] == "gas" else 1.0)) * 1e-3     # Pa s
SIG = 5.670374e-8
def clip(x, lo=0.0): return x if x > lo else lo

SC_ASST = set(SC) - set if os.environ.get('HISONLY') == '1' else set   # the 7 conductor types were optional-added (sealed G2-1); the-only M7 keeps only cu and al
