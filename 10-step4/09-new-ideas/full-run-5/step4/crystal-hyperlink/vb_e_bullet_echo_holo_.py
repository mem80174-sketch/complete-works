"""VIRTUAL-BENCH part E: SOUND BULLET (granular-chain nonlinear acoustic lens, Spadoni & Daraio 2010), ECHO-GAIN (reverberant box, TR focusing in a chaotic cavity), HOLO-HITMAP (designed vs measured field, injected fake hit), optical holographic interferometry numbers."""
import json, math, os, sys
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).parent))
import evo_lib_t4460u as E
VB = Path("PUBLIC-SONG/virtual-bench"); SEED = 44630; rng = np.random.default_rng(SEED)
C, RHO = 343.2, 1.204
def wnew(p, b):
    fd = os.open(str(p), os.O_WRONLY|os.O_CREAT|os.O_TRUNC, 0o600); os.write(fd, b.encode); os.close(fd)
def png(fig, name): fig.savefig(VB/name, dpi=125, bbox_inches="tight"); plt.close(fig); os.chmod(VB/name, 0o600)
R = dict(credit="the project, with the AI assistant review (Project-tooling Bot)", seed=SEED)
# ---------------- SOUND BULLET ----------------
Ey, nu, Rb, rho_s = 200e9, 0.3, 4.76e-3, 7800.0
mb = rho_s*4/3*math.pi*Rb**3; Ah = Ey*math.sqrt(2*Rb)/(3*(1-nu**2)) / 2**0.5  # identical spheres: A = E sqrt(2R)/(3(1-nu^2)) with effective radius R/2
NBALL = 21; v_strike = 0.3
def chain(F0, Tend=1.2e-3):
    d0 = (F0/Ah)**(2/3) if F0 > 0 else 0.0
    def rhs(t, y):
        u, v = y[:NBALL+1], y[NBALL+1:]
        dl = np.maximum(d0 + u[:-1] - u[1:], 0); F = Ah*dl**1.5
        a = np.zeros(NBALL+1); a[:-1] -= F; a[1:] += F
        a[-1] -= F0 if F0 > 0 else 0; a[0] += F0 if F0 > 0 else 0  # static precompression held at both ends (end wall replaced by load)
        a[0] = a[0]  # striker
        return np.concatenate([v, a/mb])
    y0 = np.zeros(2*(NBALL+1)); y0[NBALL+1] = v_strike
    s = solve_ivp(rhs, (0, Tend), y0, max_step=2e-7, rtol=1e-7, atol=1e-12, t_eval=np.linspace(0, Tend, 6001))
    return s.t, s.y[2*NBALL+1]
F0s = [0.0, 2.0, 5.0, 10.0, 20.0, 40.0]; arr = {}
for F0 in F0s:
    t, v_end = chain(F0); arr[F0] = (t, v_end)
t_arr = {F0: float(arr[F0][0][np.argmax(arr[F0][1])]) for F0 in F0s}
vpk = {F0: float(np.max(arr[F0][1])) for F0 in F0s}
# focusing: 21 chains on a line, delays from precompression; focus at 0.10 m in air
xs = np.linspace(-0.05, 0.05, 21); Ff = 0.10; need = (np.sqrt(Ff**2+xs**2)-Ff)/C   # outer chains fire earlier
tt = np.array([t_arr[f] for f in F0s]); order = np.argsort(tt)
F0_needed = np.interp(tt.max-need, tt[order], np.array(F0s)[order])
achieved = np.interp(F0_needed, F0s, tt); err = (tt.max-achieved) - need
tg = arr[0.0][0]; dtg = tg[1]-tg[0]
def chain_acc(F0):
    t, v = chain(F0) if F0 not in arr else arr[F0]; return t, np.gradient(v, t)
S_face = math.pi*(Rb*0.3)**2  # effective radiating contact patch ASSUMED (30% of ball radius)
CACHE = {}
def chain_c(F0):
    if F0 not in CACHE: CACHE[F0] = chain(F0)
    return CACHE[F0]
def pressure_at(pt, focused=True):
    tgrid = np.arange(0, 1.6e-3, dtg); p = np.zeros_like(tgrid)
    for i, x in enumerate(xs):
        F0 = round(float(F0_needed[i]), 4) if focused else 0.0
        t, v = chain_c(F0) if focused else arr[0.0]
        a = np.gradient(v, t); rr = math.hypot(pt[0]-x, pt[1])
        p += RHO*S_face*np.interp(tgrid - rr/C, t, a, left=0, right=0)/(2*math.pi*rr)
    return tgrid, p
tg_f, p_f = pressure_at((0.0, Ff), True); tg_u, p_u = pressure_at((0.0, Ff), False)
R["sound_bullet"] = dict(ref="Spadoni & Daraio, 'Generation and control of sound bullets with a nonlinear acoustic lens', PNAS 107, 7230 (2010)",
    chain=dict(balls=NBALL, ball_diameter_mm=2*Rb*1e3, ball_mass_g=mb*1e3, striker_speed_m_s=v_strike, striker_energy_J=0.5*mb*v_strike**2),
    arrival_time_vs_precompression_s=t_arr, end_ball_peak_velocity_m_s=vpk,
    focus=dict(F_m=Ff, n_chains=21, precompression_N=F0_needed.tolist, timing_error_us=(err*1e6).tolist,
               peak_focal_pressure_Pa_focused=float(np.max(np.abs(p_f))), peak_unfocused_Pa=float(np.max(np.abs(p_u))), focal_gain=float(np.max(np.abs(p_f))/max(np.max(np.abs(p_u)), 1e-30))),
    honest="In air the ball-to-air impedance mismatch is huge, so the radiated pulse is weak (Pa-level, short). Spadoni & Daraio demonstrated the lens in water. In air it is a sharp, aimed, tunable TIMING kick, useful for impulse-response timing at the dark port, not a strong force; the 40 kHz array gives a far stronger radiation-force kick on droplets.",
    bom="21 x 9.5 mm chrome-steel balls x 21 chains (~450 balls; bulk packs ~$25-40), acrylic tubes or 3D-printed guides (~$15), M3 screws + springs for precompression (~$10), solenoid striker (~$8)")
fig, axs = plt.subplots(1, 3, figsize=(15, 4))
for F0 in F0s: axs[0].plot(arr[F0][0]*1e3, arr[F0][1], label="F0=%g N" % F0, lw=1)
axs[0].set_xlabel("ms"); axs[0].set_ylabel("end-ball velocity (m/s)"); axs[0].legend(fontsize=7); axs[0].set_title("solitary pulse vs precompression (Hertz chain)")
axs[1].plot(tg_f*1e3, p_f, label="focused (tuned precompression)"); axs[1].plot(tg_u*1e3, p_u, label="all chains equal", alpha=.7); axs[1].set_xlabel("ms"); axs[1].set_ylabel("Pa at focus"); axs[1].legend(fontsize=8); axs[1].set_title("sound bullet at the dark port (10 cm)")
xm = np.linspace(-0.04, 0.04, 33); zm = np.linspace(0.05, 0.16, 23); M = np.zeros((len(zm), len(xm)))
for i, z in enumerate(zm):
    for j, x in enumerate(xm):
        M[i, j] = np.max(np.abs(pressure_at((x, z), True)[1]))
axs[2].imshow(M, extent=[xm[0]*1e3, xm[-1]*1e3, zm[0]*1e3, zm[-1]*1e3], origin="lower", aspect="auto", cmap="magma"); axs[2].set_xlabel("x mm"); axs[2].set_ylabel("z mm"); axs[2].set_title("peak |p| map")
png(fig, "SOUND-BULLET-FOCUS-.png")
# ---------------- ECHO-GAIN ----------------
V, S = 0.5*0.4*0.4, 2*(0.5*0.4+0.5*0.4+0.4*0.4); mfp = 4*V/S
eg = []
for alpha in (0.02, 0.05, 0.1, 0.3, 0.9):
    T60 = 0.161*V/(S*alpha); passes = C*T60/mfp
    gain_energy = 16*math.pi*0.1**2/(S*alpha)
    eg.append(dict(alpha=alpha, T60_s=T60, passes_in_T60=passes, reverberant_over_direct_energy_at_10cm=gain_energy, amplitude_gain_dB=10*math.log10(1+gain_energy)))
# TR focusing in a chaotic cavity, random-mode model (Draeger & Fink 1997): focal contrast vs reverberation time
def tr_contrast(T60, band=(2000, 6000), nmodes_per_Hz=None, fs=48000, dur=0.4):
    nd = 4*math.pi*V*((band[0]+band[1])/2)**2/C**3  # modal density (modes/Hz)
    fm = rng.uniform(*band, int(nd*(band[1]-band[0])))
    tau = T60/6.91; t = np.arange(int(dur*fs))/fs
    a, b, c2 = rng.standard_normal((3, len(fm)))
    env = np.exp(-t/tau)
    def h(c_):
        return (np.sin(2*np.pi*np.outer(t, fm[:4000]))@(a[:4000]*c_[:4000]))*env
    hA = h(b); hB = h(c2)
    focus = np.dot(hA, hA); off = np.dot(hA, hB)
    return dict(T60_s=T60, modes_in_band=len(fm), contrast_peak_over_offtarget=float(focus/abs(off)) if off != 0 else None)
trc = [tr_contrast(r["T60_s"]) for r in eg[:4]]
inner = [dict(f_Hz=f, foam_alpha_5cm=a_, reflection_leak_reduction_dB=-10*math.log10(1/(1-a_))) for f, a_ in ((72, 0.05), (500, 0.4), (2000, 0.9), (5000, 0.95), (40000, 0.99))]
R["echo_gain"] = dict(box=dict(V_m3=V, S_m2=S, mean_free_path_m=mfp), rows=eg, tr_chaotic_cavity=trc, inner_foam=inner,
    refs=["Draeger & Fink, PRL 79, 407 (1997): one-channel time-reversal focusing in a chaotic cavity", "LIGO arm cavities: Fabry-Perot storage multiplies the effective arm length by ~hundreds (Abbott et al., PRL 116, 061102 (2016))", "Sabine T60 = 0.161 V/(S alpha)"],
    honest="Echo-on multiplies passes (~Q) and interaction time but also multiplies the reverberant field at the dark port, which the antiphase pair does not cancel the same way: the null gets WORSE unless the inner foam box isolates it. Foam does almost nothing at 72 Hz (alpha ~0.05), helps at kHz and at 40 kHz. So: echo-on suits the 40 kHz tier and the kHz smoke/streaming channel, not the 72 Hz still point.",
    scaling_rule="Prereg: a real interaction-type effect must scale with passes/T60 as predicted below; leaks scale with reverberant amplitude (sqrt(T60)); flukes do not scale.",
    predicted_scaling={"T1_note_locked_force": "independent of T60 if it is a direct force on droplets; ~sqrt(T60) if it rides on local pressure", "T2_non_reciprocal": "~ passes (T60): asymmetry accumulates per pass",
                       "T3_still_point_damping": "changes T60 itself: 1/T60 shifts by eps x (still-point loss share); measurable as T60 vs control", "T4_B_acoustic_coupling": "independent of T60 (magnetic)", "T5_yukawa": "independent", "T6_timing_locked_streaming": "~ T60 (streaming ~ energy density ~ |v|^2)",
                       "leaks": "~ sqrt(T60) (reverberant amplitude)", "room/thermal noise": "independent", "flukes": "no systematic scaling"},
    bom="12 mm plywood or 5 mm acrylic box 50x40x40 cm (~$35-50, glossy paint for high Q), 5 cm acoustic foam panels for the inner box (~$20 for 12 tiles), hinged lid with foam/no-foam inserts for T60 levels")
wnew(VB/"VB-E-BULLET-ECHO-RESULTS-.json", json.dumps(R, indent=1, default=float))
print(json.dumps(R["sound_bullet"]["focus"], default=float)[:700]); print(R["sound_bullet"]["arrival_time_vs_precompression_s"])
print([(r["alpha"], round(r["T60_s"],3), round(r["passes_in_T60"],1), round(r["amplitude_gain_dB"],1)) for r in R["echo_gain"]["rows"]]); print(R["echo_gain"]["tr_chaotic_cavity"])
