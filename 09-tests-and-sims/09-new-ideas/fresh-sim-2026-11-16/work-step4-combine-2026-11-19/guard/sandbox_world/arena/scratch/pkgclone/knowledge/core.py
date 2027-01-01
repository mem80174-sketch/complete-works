"""constants, units, formulas, elements, weights, materials. Standard library only."""
import math
from . import data
PI = math.pi; PHI = (1 + math.sqrt(5)) / 2; E = math.e
# ---- constants (CODATA 2022, graded G2 against scipy.constants at build time)
def const(name):
    c = data("constants")[name]; return c["value"]
def const_unc(name): return data("constants")[name]["unc"]
K_B = lambda: const("Boltzmann constant"); H = lambda: const("Planck constant"); C = lambda: const("speed of light in vacuum")
SIGMA_SB = lambda: const("Stefan-Boltzmann constant"); N_A = lambda: const("Avogadro constant"); G_0 = lambda: const("standard acceleration of gravity")
# ---- units: factor to SI
UNITS = {  # (dimension, factor to SI unit, source = exact definition)
 "m": ("length", 1.0), "cm": ("length", 1e-2), "mm": ("length", 1e-3), "um": ("length", 1e-6), "nm": ("length", 1e-9), "km": ("length", 1e3), "in": ("length", 0.0254), "ft": ("length", 0.3048), "mi": ("length", 1609.344),
 "kg": ("mass", 1.0), "g": ("mass", 1e-3), "lb": ("mass", 0.45359237),
 "s": ("time", 1.0), "ms": ("time", 1e-3), "us": ("time", 1e-6), "ns": ("time", 1e-9), "min": ("time", 60.0), "h": ("time", 3600.0), "day": ("time", 86400.0),
 "Pa": ("pressure", 1.0), "kPa": ("pressure", 1e3), "MPa": ("pressure", 1e6), "GPa": ("pressure", 1e9), "bar": ("pressure", 1e5), "atm": ("pressure", 101325.0), "psi": ("pressure", 6894.757293168361), "torr": ("pressure", 101325.0 / 760),
 "J": ("energy", 1.0), "kJ": ("energy", 1e3), "Wh": ("energy", 3600.0), "kWh": ("energy", 3.6e6), "cal": ("energy", 4.184), "kcal": ("energy", 4184.0), "BTU": ("energy", 1055.05585262), "eV": ("energy", 1.602176634e-19),
 "W": ("power", 1.0), "kW": ("power", 1e3), "MW": ("power", 1e6), "hp": ("power", 745.6998715822702),
 "N": ("force", 1.0), "lbf": ("force", 4.4482216152605), "L": ("volume", 1e-3), "m3": ("volume", 1.0), "gal": ("volume", 3.785411784e-3),
 "m2": ("area", 1.0), "mm2": ("area", 1e-6), "cm2": ("area", 1e-4),
 "Gbit": ("information", 1e9), "GB": ("information", 8e9), "GiB": ("information", 8 * 2 ** 30), "TB": ("information", 8e12), "bit": ("information", 1.0), "B": ("information", 8.0), "KiB": ("information", 8 * 1024.0), "MiB": ("information", 8 * 2 ** 20),
}
def convert(v, a, b):
    if a in ("C", "K", "F") or b in ("C", "K", "F"):
        k = {"K": v, "C": v + 273.15, "F": (v - 32) * 5 / 9 + 273.15}[a]
        return {"K": k, "C": k - 273.15, "F": (k - 273.15) * 9 / 5 + 32}[b]
    da, fa = UNITS[a]; db, fb = UNITS[b]
    if da != db: raise ValueError(f"dimension mismatch {a} ({da}) vs {b} ({db})")
    return v * fa / fb
# ---- formulas (SI)
def r_cond(L, k, A): return L / (k * A)                       # K/W
def q_conv(h, A, dT): return h * A * dT
def q_rad(eps, A, T1, T2): return eps * SIGMA_SB() * A * (T1 ** 4 - T2 ** 4)
def reynolds(rho, v, D, mu): return rho * v * D / mu
def prandtl(cp, mu, k): return cp * mu / k
def nusselt_dittus_boelter(Re, Pr, heating=True): return 0.023 * Re ** 0.8 * Pr ** (0.4 if heating else 0.3)
def h_from_nu(Nu, k, D): return Nu * k / D
def poiseuille_dp(mu, L, Q, r): return 8 * mu * L * Q / (PI * r ** 4)
def murray_parent_radius(children): return sum(r ** 3 for r in children) ** (1 / 3)
def murray_split_radius(r_parent, n): return r_parent / n ** (1 / 3)
def photon_energy(lam): return H() * C() / lam
def snell(n1, th1, n2): return math.asin(n1 * math.sin(th1) / n2)
def carnot(Tc, Th): return 1 - Tc / Th
def thermal_stress(E_, alpha, dT, nu=0.0): return E_ * alpha * dT / (1 - nu)
def wiedemann_franz_k(sigma, T): return 2.44e-8 * sigma * T      # Lorenz number 2.44e-8 W Ohm K^-2
def ideal_gas_p(n, T, V): return n * const("molar gas constant") * T / V
def de_broglie(m, v): return H() / (m * v)
def sound_speed_ideal(gamma, T, M): return math.sqrt(gamma * const("molar gas constant") * T / M)
def shannon_capacity(B, snr): return B * math.log2(1 + snr)
def power_cmos(C_, V, f, a=1.0): return a * C_ * V * V * f
def ohm_power(I, R): return I * I * R
def fourier_flux(k, dT, L): return k * dT / L
def lumped_tau(rho, V, cp, h, A): return rho * V * cp / (h * A)
def quantum_particle_in_box(n, m, L): return n * n * PI ** 2 * const("reduced Planck constant") ** 2 / (2 * m * L * L)
def amdahl(p, n): return 1 / ((1 - p) + p / n)
def roofline(peak_flops, bw, intensity): return min(peak_flops, bw * intensity)
# ---- elements and weights
def element(sym): return data("elements")[sym]
def atomic_weight(sym, grade_min="G2"):
    a = element(sym)["atomic_weight"]
    if grade_min == "G2" and a["grade"] != "G2": raise ValueError(f"{sym}: atomic weight not verified (grade {a['grade']})")
    if a["kind"] == "interval": return 0.5 * (a["lo"] + a["hi"])
    return a["value"]
def atomic_weight_range(sym):
    a = element(sym)["atomic_weight"]
    return (a["lo"], a["hi"]) if a["kind"] == "interval" else (a["value"], a["value"])
def molar_mass(formula):
    import re
    tot = 0.0
    for sym, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula): tot += atomic_weight(sym) * (int(n) if n else 1)
    return tot
HEAT_RANGES = {   # W/(m K) at ~300 K, words -> (lo, hi); G1 textbook classes cross-checked below against the materials table
 "insulator": (0.01, 1.0), "glass-like": (1.0, 2.0), "poor-ceramic": (2.0, 20.0), "ceramic": (20.0, 200.0), "metal": (50.0, 430.0), "excellent": (430.0, 2500.0)}
def heat_word(k):
    return [w for w, (a, b) in HEAT_RANGES.items() if a <= k <= b]
def weight_of(kind, value=None, symbol=None):
    """W1 'weights': a weight can be an exact number or a range/word. kind: golden|pi|element|heat"""
    if kind == "golden": return PHI
    if kind == "pi": return PI
    if kind == "element": return atomic_weight_range(symbol)
    if kind == "heat": return heat_word(value)
    raise KeyError(kind)
# ---- materials (grade-checked)
def material(name, prop, allow_unverified=False):
    m = data("materials")[f"{name}.{prop}"]
    if m["grade"] != "G2" and not allow_unverified: raise ValueError(f"{name}.{prop} grade {m['grade']}")
    return m["sims_value"], m
def fluid(name): return data("fluids")[name]
