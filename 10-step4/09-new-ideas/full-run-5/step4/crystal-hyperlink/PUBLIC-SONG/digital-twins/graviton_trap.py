#!/usr/bin/env python3
"""GRAVITON-TRAP (the term; HYPOTHESIS) + SPLIT-TIMING (the term; HYPOTHESIS). All twins DEMO-ONLY.
Route 1: stimulated single-graviton absorption (Tobar, Manikandan, Beitel & Pikovski 2024 Nat. Commun. 15 7229): Gamma = v_s^2 M h^2/(4 l^2 pi^3 hbar);
         paper example: 1800 kg Al bar, h = 5e-22 -> Gamma ~ 1 Hz (verified). Not a proof of quantisation (paper's own caveat).
Route 2: gravity-mediated entanglement (Bose et al. 2017 PRL 119 240401; Marletto & Vedral 2017 PRL 119 240402) - linked to CLOCK-ENTANGLE.
Route 3: levitated / trapped short-range force searches (Moore & Geraci 2021 QST 6 014008).
Hidden-family term: Yukawa V = -G m1 m2/r (1 + alpha e^{-r/lambda}); for Route 1 a partner coupling adds a rate factor (1+eps)^2.
SPLIT-TIMING: blind random schedule of deliberate decoherence on partner A; channels on partner B (kick, heating, radiation count, clock phase)
in split vs matched no-split windows. Standard QM (no-signalling): no change on B. Context: Diosi 1987; Penrose 1996; Donadi et al. 2021 Nat. Phys. 17 74
(online 2020): R0 > 0.54e-10 m (95%); CSL: Carlesso et al. 2016 PRD 94 124036 (LISA Pathfinder); Helou et al. 2017 PRD 95 084054: lambda <= (2.96+-0.12)e-8 /s;
Vinante et al. 2017 PRL 119 110401 (unexplained excess force noise, not a claim). Constants FM where marked."""
import json, os, hashlib, secrets
import numpy as np
from scipy.stats import ttest_ind
HERE = os.path.dirname(os.path.abspath(__file__)); TR = os.path.join(HERE, "twin-results")
KEYDIR = os.path.abspath(os.path.join(HERE, "../../PRIVATE-LAYER/twin-salt-keys")); KEY = os.path.join(KEYDIR, "GRAVITON-TRAP-SALT-KEY-.json")
HBAR = 1.054571817e-34; G = 6.674e-11; VS_AL = 6420.0  # FM
def route1():
    M, h, gam = 1800.0, 5e-22, 1.0
    l = VS_AL * h * np.sqrt(M / (4 * np.pi ** 3 * HBAR * gam))
    # coincidence twin (CHOSEN): event window 0.1 s with Gamma tau; background jump rate 1e-3 /s; N events
    tau, rb = 0.1, 1e-3; p_sig = 1 - np.exp(-gam * tau); p_bg = 1 - np.exp(-rb * tau)
    rows = []
    for N in [10, 30, 100]:
        exp_s, exp_b = N * p_sig, N * p_bg; z = exp_s / np.sqrt(exp_b + 1e-12)
        rows.append(dict(N_events=N, expected_signal_jumps=exp_s, expected_background_jumps=exp_b))
    eps_rows = []
    for eps in [0.1, 0.3]:
        eps_rows.append(dict(eps=eps, rate_factor=(1 + eps) ** 2))
    return dict(implied_bar_length_m_for_paper_example=float(l), assumptions="v_s(Al)=6420 m/s FM; window 0.1 s and background 1e-3/s CHOSEN", per_event_jump_prob=p_sig,
                bg_prob=p_bg, coincidence=rows, hidden_partner=eps_rows,
                state_of_art="ground-state-cooled massive resonators far below 1800 kg (FM: microgram-scale bulk acoustic resonators); gap is many orders in mass (no verified number)")
def phase(m, d, dx, tau, alpha=0.0, lam=1.0):
    V = lambda r: -G * m * m / r * (1 + alpha * np.exp(-r / lam))
    return (-(V(d - dx) - V(d))) * tau / HBAR   # nearest-branch pair relative to centre pair (FM layout)
def route2():
    rows = []
    for m, d, dx, tau in [(1e-14, 450e-6, 250e-6, 2.5), (1e-14, 200e-6, 100e-6, 1.0)]:
        rows.append(dict(m_kg=m, d_m=d, dx_m=dx, tau_s=tau, phase_rad_gravity=float(phase(m, d, dx, tau)),
                         phase_with_alpha1_lambda100um=float(phase(m, d, dx, tau, 1.0, 100e-6))))
    return dict(rows=rows, note="Bose et al. 2017 scale: ~1e-14 kg masses, few-hundred-um separations, seconds (FM layout); CLOCK-ENTANGLE computed 0.21-4.1 rad for its settings",
                state_of_art="largest matter-wave interference ~2.5e4 Da (Fein et al. 2019 Nat. Phys., FM) vs 1e-14 kg = %.1e Da" % (1e-14 / 1.66054e-27))
def yuk_force(m1, m2, r, alpha, lam): return G * m1 * m2 / r ** 2 * alpha * (1 + r / lam) * np.exp(-r / lam)
def route3(rng):
    # demo: 1 ng sphere (FM levitated scale) at 10-30 um from a 1 mg attractor element (CHOSEN), force noise 1e-17 N per point (CHOSEN)
    m1, m2 = 1e-12, 1e-6; r = np.linspace(10e-6, 30e-6, 40); sig = 1e-17
    out = []
    for lam in [5e-6, 10e-6, 30e-6]:
        base = yuk_force(m1, m2, r, 1.0, lam); a95 = 1.96 * sig / np.sqrt((base ** 2).sum())
        out.append(dict(lambda_m=lam, alpha_95_demo=float(a95)))
    return dict(demo_rows=out, assumptions="masses, distances and noise CHOSEN; demo only",
                published="Eot-Wash Lee et al. 2020 PRL 124 101101 (|alpha|=1 excluded above ~38.6 um, FM); levitated Blakemore et al. 2021 PRD 104 L061101 (FM)")
def split_timing(rng, inj_amp=0.0, n_win=200, sched=None):
    # partner B channels per window: kick (N(0,1)), heating (N(0,1)), counts Poisson(5), clock phase N(0,1); split windows on A (blind schedule)
    sched = sched if sched is not None else rng.random(n_win) < 0.5
    ch = dict(kick=rng.standard_normal(n_win), heating=rng.standard_normal(n_win), counts=rng.poisson(5, n_win).astype(float), clock=rng.standard_normal(n_win))
    for k in ch: ch[k] = ch[k] + inj_amp * sched * (np.sqrt(5) if k == "counts" else 1)
    return sched, ch
def split_stat(sched, ch, rng, nperm=300):
    best = 0; ps = {}
    for k, v in ch.items():
        ps[k] = float(ttest_ind(v[sched], v[~sched], equal_var=False).pvalue)   # Welch t (permutation floor 1/(nperm+1) was above the Sidak threshold in v1)
    return ps
def main():
    rng = np.random.default_rng(20261205)
    r1, r2, r3 = route1(), route2(), route3(rng)
    # SPLIT-TIMING null & injections (Sidak over 4 channels x 3 window sets: split, DRIVE-RESPONSE windows, COSMIC-PUSH windows)
    NT = 12; thr = 1 - (1 - 0.01) ** (1 / NT)
    fp = 0
    for _ in range(40):
        s, c = split_timing(rng); fp += min(split_stat(s, c, rng).values()) < thr
    inj = []
    for a in [0.2, 0.4, 0.6]:
        hits = 0
        for _ in range(15):
            s, c = split_timing(rng, a); hits += min(split_stat(s, c, rng).values()) < thr
        inj.append(dict(remote_shift_in_sd=a, recovered=int(hits), of=15))
    # blind H13 (SPLIT-TIMING remote effect)
    sr = np.random.default_rng(int.from_bytes(secrets.token_bytes(4), "little")); key = []; mocks = []
    for i in range(12):
        injd = bool(sr.random() < 0.5); a = float(sr.uniform(0.4, 0.7)) if injd else 0.0
        s, c = split_timing(sr, a); mocks.append(dict(sched=s.tolist(), ch={k: v.tolist() for k, v in c.items()})); key.append(dict(i=i, injected=injd, amp=a))
    os.makedirs(KEYDIR, exist_ok=True); kb = json.dumps(dict(H13=key)).encode(); open(KEY, "wb").write(kb); os.chmod(KEY, 0o600); hsh = hashlib.sha256(kb).hexdigest(); del key
    open(os.path.join(TR, "GRAVITON-TRAP-SALT-KEY.sha256"), "w").write(hsh + "\n")
    ar = np.random.default_rng(3)
    calls = [bool(min(split_stat(np.array(m["sched"]), {k: np.array(v) for k, v in m["ch"].items()}, ar).values()) < thr) for m in mocks]
    json.dump(dict(rule="min Welch-t p over 4 channels < Sidak(0.01, %d trials) = %.2e (frozen)" % (NT, thr), calls=calls), open(os.path.join(TR, "graviton-trap-salt-analysis.json"), "w"))
    kb2 = open(KEY, "rb").read(); assert hashlib.sha256(kb2).hexdigest() == hsh; key = json.loads(kb2)["H13"]
    ub = dict(H13=dict(label="SPLIT-TIMING remote shift on partner B (bench twin)", injected=sum(k["injected"] for k in key), recovered=sum(k["injected"] and c for k, c in zip(key, calls)),
                       false_flags=sum((not k["injected"]) and c for k, c in zip(key, calls)), nulls=sum(not k["injected"] for k in key)), key_sha256=hsh)
    json.dump(ub, open(os.path.join(TR, "graviton-trap-salt-unsealed.json"), "w"), indent=1)
    out = dict(module="GRAVITON-TRAP + SPLIT-TIMING (HYPOTHESIS; the terms; twins DEMO-ONLY)", route1_stimulated_absorption=r1, route2_gravity_entanglement=r2, route3_short_range_force=r3,
               split_timing=dict(design="blind random split schedule on A (sealed key); channels on B: kick, heating, radiation counts, clock phase; matched no-split windows; Welch t-tests (v1 permutation test had a p-floor above the Sidak threshold: v1 blind result void); window sets: split, DRIVE-RESPONSE drive windows, COSMIC-PUSH event windows",
                                 prediction_standard_QM="no change on B (no-signalling); local back-action on A (measurement heating/recoil) is expected and must be calibrated, not counted",
                                 null_false_positive_rate=fp / 40, injections=inj, sidak_threshold=thr,
                                 context="Diosi 1987 / Penrose 1996 collapse; Donadi et al. 2021 Nat Phys 17 74: R0 > 0.54e-10 m (95%), parameter-free DP excluded; CSL lambda <= (2.96+-0.12)e-8 /s (Helou et al. 2017, LISA Pathfinder); Carlesso et al. 2016"),
               blind=ub, hybrids=["GRAVITON-TRAP + SHADOW-GRAVITON", "SPLIT-TIMING + DRIVE-RESPONSE", "SPLIT-TIMING + COSMIC-PUSH", "GRAVITON-TRAP route2 + CLOCK-ENTANGLE"],
               look_elsewhere=dict(GRAVITON_TRAP=3 * 2 + 12, note="3 routes x (gravity, hidden-family) + SPLIT-TIMING 4 channels x 3 window sets"))
    json.dump(out, open(os.path.join(TR, "graviton_trap.json"), "w"), indent=1)
    print(json.dumps(dict(r1=r1, r2=r2, r3=r3["demo_rows"], fp=fp / 40, inj=inj, blind=ub), indent=0))
main()
