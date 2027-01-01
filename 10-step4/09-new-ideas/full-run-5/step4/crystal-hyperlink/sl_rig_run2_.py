import json, math, os, time, sys
from pathlib import Path
import numpy as np
from scipy import signal, stats
sys.path.insert(0, str(Path(__file__).parent))
from sl_rig_sim2_t4460u import *
t0 = time.time()
rng = np.random.default_rng(91983)
x = load_mono("PUBLIC-SONG/PUBLIC-COMPOSE-EQUATION-.wav")
NR = 40
E_S = band_env(x); E_I = band_env(-x); E_Z = np.zeros_like(E_S)
res = {"what": "Science-layer rig simulation (reduced models). A simulation of known physics cannot show new physics.", "credit": CREDIT,
       "prereg_sha256": open(SL/"SCIENCE-LAYER-PREREG.sha256").read().split()[0],
       "env_S_equals_env_I_exactly": bool(np.array_equal(E_S, E_I))}
def run_cond(E_list, seed):
    r = np.random.default_rng(seed); out = []
    for E in E_list:
        out.append(walkers(E, 1, r))
    return np.concatenate(out)
# S and I: one envelope, many walker initial conditions; C: new scramble per run
trS = walkers(E_S, NR, np.random.default_rng(1), gamma=0.05); DS = metric_D(trS)
trI = walkers(E_I, NR, np.random.default_rng(2), gamma=0.05); DI = metric_D(trI)
trZ = walkers(E_Z, NR, np.random.default_rng(4), gamma=0.05); DZ = metric_D(trZ)
EC = [band_env(scramble(x, np.random.default_rng(100+k))) for k in range(NR)]
trC = np.concatenate([walkers(E, 1, np.random.default_rng(300+k), gamma=0.05) for k, E in enumerate(EC)]); DC = metric_D(trC)
print("walkers done", round(time.time()-t0), flush=True)
p1 = perm_p(DS, DC, rng); p2 = perm_p(DS, DI, rng); pz = perm_p(DS, DZ, rng)
sd = float(np.sqrt((DS.var(ddof=1)+DC.var(ddof=1))/2))
res["H1_primary"] = dict(D_S_mean=float(DS.mean()), D_C_mean=float(DC.mean()), D_Z_mean=float(DZ.mean()), sd_per_run=sd,
                         effect_S_minus_C=float(DS.mean()-DC.mean()), cohen_d=float((DS.mean()-DC.mean())/sd), perm_p=p1,
                         S_vs_silence_perm_p=pz, n_runs_each=NR, steps_per_run=N_STEPS)
res["H2_forward_inverse"] = dict(D_I_mean=float(DI.mean()), effect=float(DS.mean()-DI.mean()), perm_p=p2,
                                 note="In the model the song couples through band energy, which is identical for x and -x, so forward and inverse differ only by walker initial conditions (different seeds). Expected null.")
# radial histogram vs J0^2 (Harris et al. 2013 corral statistics analog)
r_all = np.linalg.norm(trZ.reshape(-1, 2), axis=1)
hb = np.linspace(0, R_OUT, 61); h, _ = np.histogram(r_all, hb); rc = 0.5*(hb[1:]+hb[:-1])
dens = h/(2*np.pi*rc*np.diff(hb)); dens /= dens.mean()
j0 = special.j0(KF*rc)**2
res["walker_radial_vs_J0sq_corr"] = float(np.corrcoef(dens, j0)[0, 1])
# injection: extra dent potential eps added to S
inj = []
for eps in (0.0, 0.05, 0.1, 0.2, 0.4, 0.8):
    tr = walkers(E_S, NR, np.random.default_rng(7), gamma=0.05, eps_inject=eps); D = metric_D(tr)
    inj.append(dict(eps=eps, D_mean=float(D.mean()), D_sd=float(D.std(ddof=1))))
base = inj[0]["D_mean"]
za = stats.norm.isf(0.0125/2); zb = stats.norm.isf(0.2); z5 = stats.norm.isf(7.2e-8)
for row in inj:
    dlt = row["D_mean"]-base; row["delta"] = dlt
    row["runs_per_arm_80pct_alpha_0.0125"] = (float(2*((za+zb)*sd/abs(dlt))**2) if abs(dlt) > 1e-12 else None)
    row["runs_per_arm_80pct_5sigma"] = (float(2*((z5+zb)*sd/abs(dlt))**2) if abs(dlt) > 1e-12 else None)
res["injection_recovery"] = inj
mde_n40 = (za+zb)*sd*math.sqrt(2/NR)
res["MDE_in_D_units_at_40_runs_alpha_0.0125"] = float(mde_n40)
obs = abs(DS.mean()-DC.mean())
res["runs_needed_for_observed_S_minus_C_at_80pct"] = (float(2*((za+zb)*sd/obs)**2) if obs > 0 else None)
# plain mic comparison (assumption-labeled)
res["mic_comparison"] = dict(assumption="A contact mic measures the drive band energy directly with ~1% per-1 s frame noise (40 dB SNR); an injected dent perturbation of relative size eps changes the mode-1 amplitude by ~eps*0.1 (geometric overlap of the dent with mode 1), so mic MDE_eps ~ 2.8*0.01/sqrt(60)/0.1.",
                             mic_MDE_eps=float(2.8*0.01/math.sqrt(60)/0.1))
# H3 smoke: Rayleigh streaming vs convection vs Brownian
rho, c, P0, gam = 1.2, 343.0, 101325.0, 1.4
a_tray = 4.0*9.81; om = 2*math.pi*80; U0v = a_tray/om
Us = 3*U0v**2/(16*c)
kT = 1.380649e-23*293; eta = 1.81e-5; d_p = 0.3e-6; Cc = 1.55
Dbr = kT*Cc/(3*math.pi*eta*d_p)
B = Cc/(3*math.pi*eta*d_p); qe = 1.602176634e-19
v_es = 1*qe*2000.0*B
res["H3_smoke_scales"] = dict(tray_surface_velocity_m_s=U0v, rayleigh_streaming_m_s=Us, brownian_rms_1s_m=math.sqrt(2*Dbr),
                              electrostatic_drift_m_s_1e_2kVm=v_es, convective_draft_m_s_typical="1e-3 to 1e-2 (room drafts); 0.1-1 near a fire",
                              note="Rayleigh streaming above a tray at ~4 g, 80 Hz is micrometres per second; room drafts are mm/s to cm/s. Smoke divergence S vs C is expected to be swamped unless drafts are suppressed (closed box).")
# simulate H3: lateral spread over 1.5 s transit, streaming pattern scaled by band energy
def smoke_metric(E, r_, n_p=400):
    s = []
    for n in range(0, N_STEPS, 50):
        xs = r_.uniform(-R_OUT, R_OUT, n_p)
        u = Us*sum((E[m, n]/(E.mean()+1e-12))*np.sin(2*z*xs/R_OUT) for m, z in enumerate(J0Z))
        dx = u*1.5 + r_.normal(0, 3e-3, n_p)*1.5 + r_.normal(0, math.sqrt(2*Dbr*1.5), n_p)
        s.append(np.std(dx))
    return float(np.mean(s))
r3 = np.random.default_rng(33)
SmS = np.array([smoke_metric(E_S, r3) for _ in range(NR)]); SmC = np.array([smoke_metric(E, r3) for E in EC])
res["H3_smoke_divergence"] = dict(S_mean=float(SmS.mean()), C_mean=float(SmC.mean()), perm_p=perm_p(SmS, SmC, rng),
                                  streaming_to_draft_ratio=float(Us/3e-3))
# H4 surface-mode coherence drive -> contact mic (linear transfer + noise)
def coh(xd, r_):
    hop = SR*20; xd = xd[:hop]
    sos = signal.butter(2, [40, 160], btype="band", fs=SR, output="sos")
    mic = signal.sosfilt(sos, xd) + r_.normal(0, 0.01*np.std(xd)+1e-9, len(xd))
    f, C = signal.coherence(xd, mic, fs=SR, nperseg=4096); return float(C[(f > 40) & (f < 160)].mean())
r4 = np.random.default_rng(44)
CoS = np.array([coh(x[k*4410:], r4) for k in range(NR)]); CoC = np.array([coh(scramble(x, np.random.default_rng(100+k)), r4) for k in range(NR)])
res["H4_surface_coherence"] = dict(S_mean=float(CoS.mean()), C_mean=float(CoC.mean()), perm_p=perm_p(CoS, CoC, rng))
ps = sorted([("H1", p1), ("H2", p2), ("H3", res["H3_smoke_divergence"]["perm_p"]), ("H4", res["H4_surface_coherence"]["perm_p"])], key=lambda t: t[1])
holm = []; m = 4
for i, (h_, p) in enumerate(ps):
    holm.append(dict(h=h_, p=p, holm_threshold=0.05/(m-i), reject=bool(p < 0.05/(m-i))))
    if p >= 0.05/(m-i): break
res["holm"] = holm
res["science_layer_trials"] = dict(n_tests=4, family_alpha=0.05, sidak_5sigma_per_test=1-(1-2.87e-7)**(1/4))
res["runtime_s"] = round(time.time()-t0)
np.save(SL/"sim_traj_Z.tmp.npy", trZ[:4]); np.save(SL/"sim_traj_S.tmp.npy", trS[:4])
np.save(SL/"sim_r_S.tmp.npy", np.linalg.norm(trS.reshape(-1, 2), axis=1)[::5]); np.save(SL/"sim_r_C.tmp.npy", np.linalg.norm(trC.reshape(-1, 2), axis=1)[::5])
p = SL/"SCIENCE-LAYER-SIM-RESULTS-.json"
if not p.exists():
    fd = os.open(p, os.O_WRONLY|os.O_CREAT|os.O_EXCL, 0o600); os.write(fd, json.dumps(res, indent=1).encode()); os.close(fd)
print(json.dumps(res, indent=1))
