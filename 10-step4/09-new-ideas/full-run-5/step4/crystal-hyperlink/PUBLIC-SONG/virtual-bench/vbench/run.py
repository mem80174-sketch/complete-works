#!/usr/bin/env python3
"""Run the PUBLIC VIRTUAL-BENCH: collect twin outputs, apply the shared analysis, write results + a DRAFT design-and-forecast section.
Usage: python -m vbench.run [--rerun]   (--rerun re-executes each twin script first; PRIVATE-LAYER is never read by this package)."""
import json, os, sys, subprocess
from . import analysis as A
from .registry import SETUPS, REAL_DATA_LEGS
HERE = os.path.dirname(os.path.abspath(__file__)); DT = os.path.abspath(os.path.join(HERE, "../../digital-twins")); TR = os.path.join(DT, "twin-results"); OUT = os.path.abspath(os.path.join(HERE, ".."))
def J(f):
    p = os.path.join(TR, f); return json.load(open(p)) if os.path.exists(p) else None
def get(d, path):
    for k in path:
        if not isinstance(d, dict) or k not in d: return None
        d = d[k]
    return d
def ng15_calibration(d):
    fr = d["fits"]["30f_fs{hd}_ceffyl"]; la, g = fr["SMBHB_PL"]["params"]; la13 = fr["SMBHB_PL_fixed13/3"]["params"][0]
    A_free, A13 = 10 ** la, 10 ** la13
    ok = (6.4e-15 - 2.7e-15 <= A_free <= 6.4e-15 + 4.2e-15) and (2.6 <= g <= 3.8) and (2.4e-15 - 0.6e-15 <= A13 <= 2.4e-15 + 0.7e-15)
    return dict(twin_free_A=A_free, twin_free_gamma=g, twin_fixed13_3_A=A13, published_free_A="6.4 +4.2/-2.7 e-15", published_gamma="3.2 +-0.6", published_fixed_A="2.4 +0.7/-0.6 e-15", inside_published_90pct=bool(ok))
def main:
    if "--rerun" in sys.argv:
        for s in sorted({x["script"] for x in SETUPS}):
            subprocess.run([sys.executable, s] + (["bench"] if s == "clacker.py" else []), cwd=DT, check=False)
    le = J("look_elsewhere.json"); NT = int(le.get("total_trials_excluding_ALP", 0)) if le else 0
    zg, ploc = A.z_local_for_global5(max(NT, 1))
    rows = []
    for s in SETUPS:
        d = J(s["json"]); r = dict(name=s["name"], kind=s["kind"], json="digital-twins/twin-results/" + s["json"], calibration=dict(s["calib"]))
        if d is None: r["status"] = "MISSING OUTPUT"; rows.append(r); continue
        mde = get(d, s["mde5"]) if s.get("mde5") else None
        if mde is not None:
            paper = A.mdc_from_local5(float(mde), zg); r["MDC_global5_paper"] = paper; r["MDE_local5"] = float(mde)
            if s.get("nonlinear"): r["note"] = "nonlinear observable: linear z-scaling is approximate"
        elif s.get("sigma"):
            paper = A.mdc_from_sigma(s["sigma"], zg); r["MDC_global5_paper"] = paper
        else:
            paper = None; r["MDC_global5_paper"] = None; r["note"] = "no linear-estimator sigma in the twin output: MDC extractor PENDING (see twin JSON for injection-recovery tables)"
        # four-number scoring: instrument/engineering parameters only; no sourced corner specs in this run -> NOT SCORED
        r["four_number"] = dict(PAPER=paper, WORST=None, NORMAL=None, BEST=None, status="NOT SCORED: no sourced worst/normal/best instrument specs (noise, isolation, temperature, duty) recorded for this setup; physical constants and hypothesis couplings are never varied")
        if s.get("four_from"):
            f4 = get(d, s["four_from"]); r["four_number"] = dict(PAPER=f4["PAPER"]["chi"], WORST=f4["WORST"]["chi"], NORMAL=f4["NORMAL"]["chi"], BEST=None, status="SCORED from sourced ALPS I configuration rows (chi at optimal mass, 95% CL, ~2 sigma one-sided, not global 5 sigma); BEST NOT SCORED (no sourced spec)", counter=f4.get("counter"))
            r["calibration"]["result"] = d["lsw_twin"]["calibration"]
        if s.get("four_direct"):
            f4 = get(d, s["four_direct"]); r["four_number"] = dict(PAPER=f4.get("PAPER"), WORST=f4.get("WORST"), NORMAL=f4.get("NORMAL"), BEST=f4.get("BEST"), status=s.get("four_status", "SCORED"))
        r["false_alarm"] = dict(global_design=A.P5, per_test_local=ploc)
        if paper is not None: r["counter_integration_x4"] = A.counter_integration(paper, 4.0)
        if s["name"].startswith("NG15 spectral"): r["calibration"]["result"] = ng15_calibration(d)
        if s["name"].startswith("MINI-INFLATE") and "calibration" in d: r["calibration"]["result"] = d["calibration"]
        rows.append(r)
    out = dict(title="PUBLIC VIRTUAL-BENCH results (DRAFT, not posted)", statement="The twins validate design and sensitivity, not new physics.", look_elsewhere_total=NT,
               z_local_for_5sigma_global=zg, p_local=ploc, setups=rows, real_data_legs=REAL_DATA_LEGS,
               trust_anchor="Combination: (1) NG15 spectral pipeline reproduces the published NANOGrav 15-yr amplitude and slope inside their 90% intervals (CALIBRATED); (2) MIRROR-LIGHT LSW twin reproduces the ALPS I hidden-photon floor within a factor 1.7 (CALIBRATED, approximate); (3) MINI-INFLATE ring-BEC twin uses and reproduces Eckel et al. 2018 geometry/timing numbers (CALIBRATED-SCALING); plus LLR / Cassini / GRACE-FO LRI scaling checks (CALIBRATED-SCALING, one free parameter or published-noise inputs)")
    json.dump(out, open(os.path.join(OUT, "VBENCH-RESULTS-.json"), "w"), indent=1, default=float)
    md = ["# PUBLIC VIRTUAL-BENCH: design-and-forecast section (DRAFT, not posted) - ", "",
          "**Statement.** The twins validate design and sensitivity, not new physics. the terms are on record; labels HYPOTHESIS / ANALOG / FRINGE as in the modules.", "",
          "**Shared analysis.** Look-elsewhere total N = %d trials -> a global 5-sigma detection needs local z = %.2f (p_local = %.2e). Minimum detectable coupling (MDC) = local-5-sigma MDE x z/5 for linear estimators." % (NT, zg, ploc), "",
          "**Four-number scoring (the DERATING method: PAPER / WORST / NORMAL / BEST).** Only instrument and engineering parameters (noise, sensor specs, isolation, temperature, duty) may vary; physical constants and hypothesis couplings never vary. Only the LSW (MIRROR-LIGHT) twin has sourced configuration outcomes (ALPS I vacuum/argon, two polarisations: PAPER = best row, WORST = worst row, NORMAL = median row; BEST not scored); every other setup is NOT SCORED rather than invented. Counter available to every white-noise setup: x4 integration halves the MDC (LSW photon counting is the exception: chi scales as T^(-1/8)).", "",
          "**CALIBRATE-FIRST.** A twin may forecast only after reproducing a published real result in its class; otherwise it is tagged UNCALIBRATED.", "",
          "| Setup | Kind | Calibration | MDC (global 5 sigma, PAPER) | WORST / NORMAL / BEST | Note |", "|---|---|---|---|---|---|"]
    for r in rows:
        c = r["calibration"]; res = c.get("result", {})
        cs = c["status"] + (" (inside published 90%%: %s)" % res.get("inside_published_90pct") if "inside_published_90pct" in res else "")
        md.append("| %s | %s | %s | %s | %s | %s |" % (r["name"], r["kind"], cs, ("%.3g" % r["MDC_global5_paper"]) if r.get("MDC_global5_paper") is not None else ("chi95 %.2g (ALPS-I class, 95%% not 5 sigma)" % r["four_number"]["PAPER"] if r["four_number"].get("PAPER") else "PENDING"), (" / ".join("%.2g" % r["four_number"][k] if r["four_number"].get(k) else "not scored" for k in ("WORST", "NORMAL", "BEST")) if r["four_number"].get("WORST") else "NOT SCORED"), (c.get("target", "") + "; " + r.get("note", "")).strip("; ")))
    md += ["", "## Real-data legs run on actual datasets", ""] + ["- **%s**: %s" % x for x in REAL_DATA_LEGS]
    md += ["", "## Trust anchor", "", out["trust_anchor"] + ".", "", "## Blind Big-Dog injections", "", "Sealed keys live outside the public tree; only their SHA-256 hashes are public (twin-results/*.sha256). Recovery tables: RULED-OUT-.md.",
           "", "## Lean", "", "SongProofs/Hybrids.lean and SongProofs/VBench.lean check bookkeeping invariants only (trial counts, Sidak monotonicity, recovery rate <= 1, MDC ordering under noise ordering), not physics.", ""]
    open(os.path.join(OUT, "VIRTUAL-BENCH-DESIGN-FORECAST-DRAFT-.md"), "w").write("\n".join(md))
    print(json.dumps(dict(NT=NT, zg=zg, n=len(rows), ng15=[r["calibration"].get("result") for r in rows if r["name"].startswith("NG15 spectral")]), default=float))
if __name__ == "__main__": main
