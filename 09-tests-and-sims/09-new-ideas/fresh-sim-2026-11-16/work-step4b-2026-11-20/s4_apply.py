#!/usr/bin/env python3
"""STEP 4 (a): the security idea's CONCEPT (: critical parts get their own separate, isolated resources with backups) applied to hardware and items.
Analytic (expected-value) version of the step-2 resource Monte Carlo (s2_resources.py): same assumption tables (A), same eight resources, same options R0..R7, but expected mission availability instead of a threat-hold escape.
avail = 1 - sum_r p_r*scale_r(design) * E[downtime_r] / T ; E[downtime] depends on isolation (shared = failures also come from neighbours: blast) and backups (failover gap, common-cause chain, long repair when exhausted).
Cost: power/area overhead = OVH * sum_r SHARE_r*(iso + 0.6*backups). Everything here is a stand-in (A); worst / mid / best use the step-2 tables."""
import os, sys, math
W2 = "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step2-security-2026-11-19"; sys.path.insert(0, W2)
import s2_resources as RS
RES = RS.RES; P = RS.P; RHO = RS.RHO; GAP = RS.GAP; SHARE = RS.SHARE; BLAST = RS.BLAST
T_MISSION = 200.0; D_LONG = 30.0; OVH = 0.03
SEC = {"R0": RS.mk(), "R1": RS.mk(iso=["compute"]), "R2": RS.mk(iso=["compute"], k=1, backup_on=["compute"]), "R3": RS.mk(iso=RES), "R4": RS.mk(iso=RES, k=1), "R5": RS.mk(iso=RES, k=2), "R6": RS.mk(iso=RES, k=3), "R7": RS.mk(iso=[], k=1)}
SECN = list(SEC)
SEC_LABEL = {"R0": "everything shared, no backups (plain)", "R1": "compute separate only", "R2": "compute separate + 1 backup", "R3": "all 8 separate, no backups", "R4": "all separate + 1 backup each (card C6 answer)",
             "R5": "all separate + 2 backups each", "R6": "all separate + 3 backups each", "R7": "all shared but 1 backup each"}
def down_given_fail(r, iso, k, case):
    rho = RHO[case][r] if iso else max(RHO[case][r], 0.6)
    d = D_LONG
    for _ in range(k): d = GAP[r] + rho * d
    return d
def avail(pscale, secname, case):
    """pscale: dict resource -> multiplier on the failure probability (design dependent). returns (availability, power overhead)"""
    cfg = SEC[secname]; loss = 0.0
    for r in RES:
        iso, k = cfg[r]; p = min(0.95, P[case][r] * pscale.get(r, 1.0) * (1.0 + (0.0 if iso else BLAST[r])))
        loss += p * down_given_fail(r, iso, k, case) / T_MISSION
    ovh = OVH * RS.cost(cfg)
    return max(0.0, 1.0 - loss), ovh
def pscale_ai(f):
    """design features of the AI-stack combine config f (dict with mem, m, fz, xchip, brains, core, qubit, qp, ql, pyk, msg) -> failure-probability multipliers (A)"""
    m = f.get("m", 1); opt = f.get("mem", "HBM") != "HBM"; cold = bool(f.get("qubit", 0)) or f.get("ql", 0) > 0 or f.get("qp", 0) > 0
    return {"memory": (1 + 0.12 * (m - 1)) * (1.25 if opt else 1.0), "storage": 1 + 0.05 * (m - 1),
            "cooling": (1 + 0.2 * f.get("fz", 0) / 20.0) * (1.4 if cold else 1.0) * (0.9 if f.get("pyk", 0) else 1.0),
            "data-path": {"A": 1.0, "B": 1.1, "C": 1.15, "D": 1.25, "DH": 1.25, "DP": 1.25, "DHP": 1.25, "DP-flat": 1.25}.get(f.get("msg", "A"), 1.0) * (1.1 if f.get("xchip", 0) else 1.0),
            "control": 1 + 0.15 * f.get("brains", 0) + 0.1 * f.get("core", 0), "compute": 1 + 0.1 * f.get("xchip", 0)}
# domain tables for the non-combine items: critical-resource weights (which resources matter most for that device) as multipliers on p (A)
DOMAINS = {
 "CPU": dict(compute=1.2, memory=1.0, power=1.2, cooling=1.2, **{"data-path": 1.0}, keys=1.5, control=1.2),
 "GPU": dict(compute=1.3, memory=1.2, power=1.4, cooling=1.5, **{"data-path": 1.2}, control=1.0),
 "HBM": dict(memory=1.6, cooling=1.5, **{"data-path": 1.3}, power=1.0, storage=1.0),
 "optical-memory": dict(memory=1.4, **{"data-path": 1.5}, power=1.2, cooling=1.0, keys=1.0),
 "racks": dict(power=1.8, cooling=1.8, **{"data-path": 1.3}, control=1.4, storage=1.0),
 "cooling": dict(cooling=2.0, power=1.4, control=1.5, **{"data-path": 0.8}),
 "materials": dict(cooling=1.5, storage=0.5, control=0.5, power=0.5, compute=0.3, memory=0.3, keys=0.3, **{"data-path": 0.5}),
 "qubits": dict(cooling=2.0, power=1.3, keys=1.5, control=1.8, compute=1.2, **{"data-path": 1.2}),
 "PPA-1 Starhitch/Lifehaven": dict(power=1.5, cooling=1.0, control=1.5, storage=1.0, **{"data-path": 0.8}, compute=0.6),
 "PPA-2 Pykrete-X ice module": dict(cooling=1.6, power=1.0, control=0.8, storage=1.2, compute=0.2, memory=0.2, keys=0.3, **{"data-path": 0.3}),
 "PPA-3 Pykrete hull": dict(cooling=0.8, power=0.4, control=0.6, storage=0.6, compute=0.2, memory=0.2, keys=0.2, **{"data-path": 0.2}),
 "PPA-4 Wellspring campus": dict(power=2.0, cooling=1.5, storage=1.5, control=1.4, **{"data-path": 1.0}, keys=1.0, compute=0.8),
 "PPA-5 Sunreach orbital": dict(power=1.6, cooling=1.8, keys=1.5, **{"data-path": 1.5}, control=1.6, compute=1.0, memory=1.0),
 "PPA-6 Swiftforge fab": dict(power=1.5, control=1.6, storage=1.2, cooling=1.0, **{"data-path": 1.0}, compute=0.6, memory=0.6, keys=0.8)}
def best_for(pscale, case, score=1.0, power=1.0, obj="speed"):
    """best option for a domain under objective speed (score*avail) or energy (score*avail/(power*(1+ovh)))"""
    out = {}
    for n in SECN:
        a, o = avail(pscale, n, case); out[n] = dict(avail=a, ovh=o, speed=score * a, energy=score * a / (power * (1 + o)))
    b = max(SECN, key=lambda n: out[n][obj]); return b, out
if __name__ == "__main__":
    for c in ("worst", "mid", "best"):
        print(c, {n: tuple(round(x, 4) for x in avail(pscale_ai(dict(mem="HBM", m=1, msg="A")), n, c)) for n in SECN})
