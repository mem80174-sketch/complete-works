"""EVOLVE-SEARCH runs: (A) 72-element 40/41 kHz array phases + vortex charge for core trap stiffness, (B) stimulus schedule vs VIRTUAL-BENCH contrasts under drift, (C) VOLLEY multi-focus holograms (phase solver)."""
import json, math, os, sys, itertools
from pathlib import Path
import numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).parent))
import evo_lib_t4460u as E
EV = Path("PUBLIC-SONG/evolve")
def wnew(p, b):
    fd = os.open(str(p), os.O_WRONLY|os.O_CREAT|os.O_TRUNC, 0o600); os.write(fd, b.encode); os.close(fd)
def png(fig, name): fig.savefig(EV/name, dpi=125, bbox_inches="tight"); plt.close(fig); os.chmod(EV/name, 0o600)
H = 0.06
def layout:
    P, N, side_l, az_l = [], [], [], []
    for side in (+1, -1):
        for th_deg, nr in ((7, 6), (21, 12), (35, 18)):
            th = math.radians(th_deg)
            for k in range(nr):
                az = 2*math.pi*(k+0.5*(side < 0))/nr
                p = H*np.array([math.sin(th)*math.cos(az), math.sin(th)*math.sin(az), side*math.cos(th)])
                P.append(p); N.append(-p/H); side_l.append(side); az_l.append(az)
    return np.array(P), np.array(N), np.array(side_l), np.array(az_l)
P, N, SIDE, AZ = layout; NS = len(P)
m_drop = E.RHO_P*4/3*math.pi*(0.25e-3)**3; W = m_drop*9.81
out = dict(credit="the project, with the AI assistant review (Project-tooling Bot)", elements=NS, element_amp_Pa_m=E.A_ELEM, droplet_diameter_mm=0.5,
           bom="72 x 10 mm 40 kHz transducers (TinyLev class, Marzo, Barnes & Drinkwater, Rev. Sci. Instrum. 88, 085105, 2017) driven by an Arduino + dual H-bridge; phase control per element needs a multi-channel driver (Ultraino class: Marzo, Corkett & Drinkwater, IEEE TUFFC 65, 102, 2018). Fixed-phase two-group drive costs ~$60-90; per-element phase boards add ~$60-120 (still inside the $300 BOM only if the oil/smoke parts are shared).")
def evalK(phase, f):
    amp = np.full(NS, E.A_ELEM*E.tresp(f))
    K, F = E.stiffness(P, N, amp, phase, f)
    return K, F
def obj_factory(f):
    def obj(ph):
        K, F = evalK(ph, f)
        off = np.abs(F).max/max(K.min, 1e-12) if K.min > 0 else 1.0
        return K.min - (1e3*K.min*max(0, off-1e-4) if K.min > 0 else 0) if K.min > 0 else K.min
    return obj
hands = {"antiphase_top_bottom (still point at core)": np.where(SIDE > 0, 0.0, math.pi),
         "in_phase (TinyLev default; core is a pressure antinode)": np.zeros(NS),
         "vortex_l1_both_sides": AZ.copy, "counter_twisted_l+1/-1 (double helix)": np.where(SIDE > 0, AZ, -AZ)}
res_hand = {}
for nm, ph in hands.items:
    for f in (40e3, 41e3):
        K, F = evalK(ph, f); res_hand["%s @ %g kHz" % (nm, f/1e3)] = dict(K_N_per_m=K.tolist, K_min=float(K.min), net_force_over_weight=float(np.abs(F).max/W))
out["A_hand_designs"] = res_hand
hand_best = res_hand["antiphase_top_bottom (still point at core) @ 40 kHz"]["K_min"]
runs = []
for f in (40e3, 41e3):
    for init_nm, l in (("antiphase", 0), ("vortex_l1", 1), ("vortex_l2", 2)):
        for seed in (4460, 4461):
            x0 = np.where(SIDE > 0, 0.0, math.pi) + l*AZ
            (fb, xb), hist = E.es(obj_factory(f), x0, 0.3, 120, 24, seed)
            K, F = evalK(xb, f)
            runs.append(dict(f_kHz=f/1e3, init=init_nm, seed=seed, K=K.tolist, K_min=float(K.min), gain_vs_hand=float(K.min/hand_best), offset_mm=float(np.abs(F).max/max(K.min, 1e-12)*1e3), hist=[float(h) for h in hist[::10]]))
            print("A", f, init_nm, seed, K, flush=True)
best = max(runs, key=lambda r: r["K_min"])
out["A_evolved"] = dict(runs=runs, best=best, gain_db_stiffness=10*math.log10(best["gain_vs_hand"]) if best["gain_vs_hand"] > 0 else None,
    gravity_sag_mm_best=W/best["K"][2]*1e3 if best["K"][2] > 0 else None,
    method="(mu,lambda)-ES, 72 phases, lambda=24, 120 generations, inits antiphase/l=1/l=2, seeds 4460-4461, f in {40, 41} kHz with the Q=20 transducer response. Objective: min(Kx,Ky,Kz) of the Gor'kov potential at the core, penalized if the net force moves the equilibrium >0.1 mm.")
fig, ax = plt.subplots(figsize=(7, 4))
for r in runs: ax.plot(np.arange(len(r["hist"]))*10, r["hist"], label="%g kHz %s s%d" % (r["f_kHz"], r["init"], r["seed"]), lw=1)
ax.axhline(hand_best, c="k", ls="--", label="hand: antiphase 40 kHz"); ax.set_xlabel("generation"); ax.set_ylabel("min trap stiffness (N/m)"); ax.legend(fontsize=6); ax.set_title("EVOLVE-SEARCH (A): array phases for core trap stiffness")
png(fig, "EVOLVE-ARRAY-STIFFNESS-.png")
# ---------- (B) stimulus schedule ----------
TYPES = ["S", "C", "N", "Z", "T", "K"]; NB = 12; sw = 1.0; srw = 0.5
CON = {"T1_T6_song_locked (S-C)": ("S", "C"), "T3_still_point (N-S)": ("N", "S"), "FDT_kick (K-Z)": ("K", "Z"), "T2_nonreciprocal (T-S)": ("T", "S")}
idx = np.arange(NB); Cov = sw**2*np.eye(NB) + srw**2*np.minimum.outer(idx+1, idx+1)
Ci = np.linalg.inv(Cov)
def score(seq):
    X = np.zeros((NB, len(TYPES)+1)); X[:, -1] = idx/NB
    for b, t in enumerate(seq): X[b, TYPES.index(t)] = 1
    M = X.T@Ci@X
    try: Mi = np.linalg.inv(M)
    except np.linalg.LinAlgError: return -1e9, {}
    v = {}
    for nm, (a, b) in CON.items:
        c = np.zeros(len(TYPES)+1); c[TYPES.index(a)] = 1; c[TYPES.index(b)] = -1; v[nm] = float(c@Mi@c)
    return -sum(math.log(x) for x in v.values), v
hand_seq = list("SSCCNNZZTTKK"); hs, hv = score(hand_seq)
alt_seq = list("SCNZTKKTZNCS"); as_, av = score(alt_seq)
def ga(seed, gens=400, pop=60):
    rng = np.random.default_rng(seed); popl = [list(rng.permutation(hand_seq)) for _ in range(pop)]
    for g in range(gens):
        sc = [score(s)[0] for s in popl]; order = np.argsort(sc)[::-1]; elite = [popl[i] for i in order[:pop//4]]
        new = [e[:] for e in elite]
        while len(new) < pop:
            c = elite[rng.integers(len(elite))][:]
            for _ in range(rng.integers(1, 3)):
                i, j = rng.integers(NB, size=2); c[i], c[j] = c[j], c[i]
            new.append(c)
        popl = new
    b = max(popl, key=lambda s: score(s)[0]); return b, score(b)
gres = []
for seed in (4470, 4471, 4472):
    b, (s, v) = ga(seed); gres.append(dict(seed=seed, seq="".join(b), score=s, var=v)); print("B", seed, "".join(b), s, flush=True)
bestB = max(gres, key=lambda r: r["score"])
out["B_schedule"] = dict(model="12 blocks x 5 min; each block mean = type effect + random-walk drift (step 0.5 of white sd) + linear trend; GLS variance of each contrast; objective -sum log var (D-type).",
    hand_grouped=dict(seq="".join(hand_seq), score=hs, var=hv), hand_alternating=dict(seq="".join(alt_seq), score=as_, var=av), ga_runs=gres, best=bestB,
    gain_vs_grouped={k: hv[k]/bestB["var"][k] for k in hv}, gain_vs_alternating={k: av[k]/bestB["var"][k] for k in av},
    note="Gain = variance ratio (hand/evolved) per contrast = equivalent factor in run time. Randomization: the evolved order is a template; the prereg randomizes among the top-10 equivalent sequences with a logged seed so the order is not hand-picked.")
# ---------- (C) VOLLEY: multi-focus holograms in the dark-port plane ----------
f = 40e3; k = 2*math.pi*f/E.C_A
grid = np.stack(np.meshgrid(np.linspace(-0.015, 0.015, 41), np.linspace(-0.015, 0.015, 41), [0.0]), -1).reshape(-1, 3)
def holo(foci, seed):
    amp = np.full(NS, E.A_ELEM)
    d = np.linalg.norm(foci[:, None, :]-P[None], axis=2)
    ph0 = np.angle(np.exp(-1j*k*d).sum(0))  # backpropagation (conjugate sum) init
    def obj(ph):
        p, _ = E.field(P, N, amp, ph, foci, f); a = np.abs(p)**2; return a.min + 0.2*a.mean
    (fb, ph), _ = E.es(obj, ph0, 0.2, 60, 16, seed)
    pf, _ = E.field(P, N, amp, ph, foci, f); pg, _ = E.field(P, N, amp, ph, grid, f)
    far = np.min(np.linalg.norm(grid[:, None, :]-foci[None], axis=2), 1) > 4e-3
    return np.abs(pf)**2, np.abs(pg)**2, far, ph
vol = []; maps = {}
rng = np.random.default_rng(4480)
for K in (1, 2, 4, 8, 16):
    ang = np.linspace(0, 2*np.pi, K, endpoint=False); rad = 0.0 if K == 1 else 0.008
    foci = np.stack([rad*np.cos(ang), rad*np.sin(ang), np.zeros(K)], 1)
    pf, pg, far, ph = holo(foci, 4480+K)
    vol.append(dict(K=K, per_focus_p2_mean=float(pf.mean), per_focus_p2_min=float(pf.min), crosstalk_ratio=float(pg[far].mean/pf.mean), seed=4480+K)); maps[K] = pg
    print("C", K, vol[-1], flush=True)
p1 = vol[0]["per_focus_p2_mean"]
for v in vol:
    Kf = v["K"]; ratio = v["per_focus_p2_mean"]/p1
    v["force_per_focus_vs_single"] = ratio
    v["SNR_per_time_parallel_over_serial"] = ratio*math.sqrt(Kf)   # parallel: force ratio x sqrt(T); serial: full force x sqrt(T/K)
    v["time_to_equal_SNR_serial_over_parallel"] = (ratio*math.sqrt(Kf))**2
out["C_volley"] = dict(rows=vol, refs="Melde, Mark, Qiu & Fischer, Nature 537, 518 (2016) (acoustic holograms); Marzo et al., Nat. Commun. 6, 8661 (2015) (holographic acoustic elements)",
    model="Radiation-force kick ~ |p|^2 at a focus. Serial: one focus with full power, dwell T/K per point. Parallel: K foci at once, each with |p_K|^2. Kick-response SNR per unit time ratio = (|p_K|^2/|p_1|^2) x sqrt(K). Parallel wins only if this exceeds 1.",
    passive_note="Thermal (hiss) mapping needs no kicks: the camera already reads every droplet/surface point in parallel; parallelism there is free.")
fig, axs = plt.subplots(1, 3, figsize=(14, 4.2))
for a, Kf in zip(axs, (1, 4, 16)):
    a.imshow(maps[Kf].reshape(41, 41), extent=[-15, 15, -15, 15], origin="lower", cmap="inferno"); a.set_title("VOLLEY K=%d foci |p|^2" % Kf); a.set_xlabel("mm")
png(fig, "VOLLEY-HOLOGRAMS-.png")
wnew(EV/"EVOLVE-SEARCH-RESULTS-.json", json.dumps(out, indent=1, default=float))
print(json.dumps(dict(best=best, gainB=out["B_schedule"]["gain_vs_grouped"], gainB_alt=out["B_schedule"]["gain_vs_alternating"]), indent=1, default=float))
