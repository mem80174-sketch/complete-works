"""DEEP-DIG part B: all 44 residual arrays, frozen tests per DEEP-DIG-PREREG-.json."""
import json, math, os, sys, gc, time
from pathlib import Path
import numpy as np
from scipy import signal, stats
sys.path.insert(0, str(Path(__file__).parent))
import dd_b_lib_t4460u as B
D = Path("PUBLIC-SONG/deep-dig"); RES = Path("PUBLIC-SONG/residuals")
PHI = (1+5**0.5)/2
files = sorted(RES.glob("RESIDUAL-*.npy"))
names = [f.name.replace("RESIDUAL-", "").replace("-.npy", "") for f in files]
def fold_all(f, lo=40, hi=4000):
    out = []
    while f < lo: f *= 2
    while f > hi: f /= 2
    g = f
    while g >= lo: out.append(g); g /= 2
    g = f*2
    while g <= hi: out.append(g); g *= 2
    return sorted(set(round(v, 6) for v in out))
targets = {}
for h in (41, 18, 7, 9, 13):
    targets["the%d" % h] = [float(h)] + fold_all(h)
targets["schumann"] = [7.83, 14.3, 20.8, 27.3, 33.8] + fold_all(7.83)
targets["tempo"] = [1.58208*k for k in range(1, 21)]
targets["golden"] = [55*PHI**k for k in range(0, 9) if 55*PHI**k < 20000]
targets["fibonacci"] = [55, 89, 144, 233, 377, 610, 987, 1597]
orb = dict(Mercury=87.969, Venus=224.701, Earth=365.256, Mars=686.98, Jupiter=4332.59, Saturn=10759.22, Uranus=30688.5, Neptune=60182.0)
targets["orbits"] = sorted(set(sum([fold_all(1/(P*86400.0)) for P in orb.values], [])))
alltargets = sorted(set(round(v, 6) for v in sum(targets.values, [])))
cyc_targets = [1.0, 0.25, 1/27.0] + [1.58208*k for k in range(1, 11)]
rows = []; t0 = time.time
n_bins_total = 0
for f, nm in zip(files, names):
    x = np.load(f); n = len(x)
    row = dict(name=nm, n=n, rms_LSB=float(np.sqrt(np.mean(x**2))/B.LSB), frac_exact_zero=float(np.mean(x == 0)))
    nz = x[x != 0] / B.LSB
    sub = nz[:: max(1, len(nz)//200000)]
    row["ks_uniform_p"] = float(stats.kstest(sub, "uniform", args=(-0.5, 1.0)).pvalue) if len(sub) > 10 else None
    row["flatness"] = B.flatness(x)
    oc, of = B.old_count(x); row["old_stat_count"] = oc
    row["old_stat_count_below_100Hz"] = int(np.sum(of < 100))
    oc2, _ = B.old_count(x[44100:-44100]); row["old_stat_count_without_first_last_1s"] = oc2
    fr, F, p = B.mt_ftest(x)
    fb, xn, pb = B.bh_line_p(x)
    n_bins_total += len(p)
    i = int(np.argmin(p[2:]))+2; j = int(np.argmin(pb[2:]))+2
    row["mt_min_p"] = float(p[i]); row["mt_min_p_f"] = float(fr[i])
    row["bh_min_p"] = float(pb[j]); row["bh_min_p_f"] = float(fb[j])
    # agreement: best joint bin (max of the two p within +-2 bins), minimize
    pbm = np.minimum.reduce([np.roll(pb, s) for s in (-2, -1, 0, 1, 2)])
    joint = np.maximum(p, pbm); k = int(np.argmin(joint[2:]))+2
    row["joint_min_p"] = float(joint[k]); row["joint_min_p_f"] = float(fr[k])
    # targeted
    df = fr[1]-fr[0]; tp = []
    for ft in alltargets:
        ii = int(round(ft/df)); lo, hi = max(1, ii-1), ii+2
        tp.append(float(np.min(np.maximum(p[lo:hi], pbm[lo:hi]))))
    row["target_min_joint_p"] = float(min(tp)); row["target_min_f"] = float(alltargets[int(np.argmin(tp))])
    # envelope / cyclostationary
    fe, Pe, e, fs = B.envelope_spectrum(x)
    Pn = Pe / (np.median(Pe[1:])/math.log(2)); pe = np.exp(-Pn)
    ce = []
    for c in cyc_targets:
        ii = int(round(c/(fe[1]-fe[0]))); ce.append(float(np.min(pe[max(1, ii-1):ii+2])))
    row["env_cycle_min_p"] = float(min(ce)); row["env_cycle_min_f"] = float(cyc_targets[int(np.argmin(ce))])
    ie = int(np.argmin(pe[1:]))+1; row["env_global_min_p"] = float(pe[ie]); row["env_global_min_f"] = float(fe[ie])
    row["env_n_bins"] = len(pe)
    # complexity on a middle segment vs FT and IAAFT surrogates
    seg = x[n//2: n//2+4000]
    rng = np.random.default_rng(abs(hash(nm)) % 2**32)
    hf = B.higuchi(seg); se = B.sampen(seg)
    hs = [B.higuchi(B.phase_rand(seg, rng)) for _ in range(19)] + [B.higuchi(B.iaaft(seg, rng)) for _ in range(19)]
    ss = [B.sampen(B.iaaft(seg, rng)) for _ in range(19)]
    row["higuchi"] = hf; row["higuchi_surr_mean"] = float(np.mean(hs)); row["higuchi_surr_sd"] = float(np.std(hs))
    row["higuchi_rank_p_two_sided"] = float((1+np.sum(np.abs(np.array(hs)-np.mean(hs)) >= abs(hf-np.mean(hs))))/(1+len(hs)))
    row["sampen"] = se; row["sampen_surr_mean"] = float(np.mean(ss)); row["sampen_surr_sd"] = float(np.std(ss))
    row["sampen_rank_p_two_sided"] = float((1+np.sum(np.abs(np.array(ss)-np.mean(ss)) >= abs(se-np.mean(ss))))/(1+len(ss)))
    rows.append(row)
    print(nm, round(time.time-t0), row["joint_min_p"], row["old_stat_count"], flush=True)
    del x, F, p, xn, pb, pbm, joint; gc.collect
out = dict(rows=rows, n_bins_total=n_bins_total, targets=targets, n_targets=len(alltargets), cyc_targets=cyc_targets)
p = D / "DD-PART-B-PER-ARRAY-.json"
if not p.exists:
    fd = os.open(p, os.O_WRONLY|os.O_CREAT|os.O_EXCL, 0o600); os.write(fd, json.dumps(out, indent=1).encode); os.close(fd)
print("done", round(time.time-t0))
