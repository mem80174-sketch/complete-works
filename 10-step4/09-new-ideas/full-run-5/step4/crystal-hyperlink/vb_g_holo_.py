"""HOLO-HITMAP: designed 40 kHz hologram at the dark port vs simulated measurement; hit map with error map from controls; injected HYPOTHETICAL fake hit; MDE; optical DHI numbers."""
import json, math, os, sys
from pathlib import Path
import numpy as np
from scipy import stats
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).parent))
import evo_lib_t4460u as E
VB = Path("PUBLIC-SONG/virtual-bench"); SEED = 44640; rng = np.random.default_rng(SEED)
H = 0.06
def layout:
    P, N = [], []
    for side in (+1, -1):
        for th_deg, nr in ((7, 6), (21, 12), (35, 18)):
            th = math.radians(th_deg)
            for k in range(nr):
                az = 2*math.pi*(k+0.5*(side < 0))/nr
                p = H*np.array([math.sin(th)*math.cos(az), math.sin(th)*math.sin(az), side*math.cos(th)]); P.append(p); N.append(-p/H)
    return np.array(P), np.array(N)
P, N = layout; NS = len(P); f = 40e3; k = 2*math.pi*f/E.C_A
ng = 41; g1 = np.linspace(-0.012, 0.012, ng); G = np.stack(np.meshgrid(g1, g1, [0.0]), -1).reshape(-1, 3)
foci = np.array([[0.006, 0, 0], [-0.006, 0, 0], [0, 0.006, 0], [0, -0.006, 0]])
ph = np.angle(np.exp(-1j*k*np.linalg.norm(foci[:, None, :]-P[None], axis=2)).sum(0)); amp0 = np.full(NS, E.A_ELEM)
design = np.abs(E.field(P, N, amp0, ph, G, f)[0])
def measure(drift_deg=1.0, mic_noise=0.005):
    phe = ph + np.radians(drift_deg)*rng.standard_normal(NS)
    m = np.abs(E.field(P, N, amp0, phe, G, f)[0]); return m*(1+mic_noise*rng.standard_normal(m.shape))
ctrl = np.array([measure for _ in range(12)]); ref = ctrl.mean(0); err = ctrl.std(0, ddof=1)
def hitmap(m): return (m-ref)/np.maximum(err, 1e-9)
spot = np.exp(-((G[:, 0]-0.003)**2+(G[:, 1]+0.003)**2)/(2*0.0015**2)); ic = int(np.argmax(spot))
def inject(m, eps): return m*(1+eps*spot)
npx = G.shape[0]; thr_px = float(stats.norm.isf((1-(1-2*stats.norm.sf(5))**(1/npx))/2))
rows = []
for eps in (0.005, 0.01, 0.02, 0.04, 0.08, 0.16):
    hits = sum(abs(hitmap(inject(measure, eps))[ic]) > thr_px for _ in range(20)); rows.append(dict(eps_fractional=eps, detect_frac=hits/20))
fake = inject(measure, 0.08); hm = hitmap(fake); hm0 = hitmap(measure)
R = dict(credit="the project, with the AI assistant review (Project-tooling Bot)", seed=SEED,
  pattern="4-focus hologram at the dark-port plane, 72-element 40 kHz array (backpropagation phases; EVOLVE phase solver can refine)",
  refs=["Melde, Mark, Qiu & Fischer, Nature 537, 518 (2016)", "Maynard, Williams & Lee, J. Acoust. Soc. Am. 78, 1395 (1985) (nearfield acoustic holography)", "Powell & Stetson, J. Opt. Soc. Am. 55, 1593 (1965) (time-average holographic interferometry)"],
  readout="MEMS mic XY scan (ultrasonic-capable part) 0.5% amplitude noise per point ASSUMED; element phase drift 1 deg rms between runs ASSUMED; error map = sd over 12 control runs; oil-lever and PIV maps are the independent second channels",
  candidate_threshold=dict(per_pixel_sigma=thr_px, n_pixels=int(npx), rule="pixel |hit| above the Sidak-corrected global 5-sigma threshold, same location in >= 2 independent channels, absent in controls"),
  null_map_max_abs_sigma=float(np.max(np.abs(hm0))), mde=rows, mde_eps=next((r["eps_fractional"] for r in rows if r["detect_frac"] >= 0.8), None),
  vb_link="A VIRTUAL-BENCH term that changes the local field by a fraction eps at a spot (e.g. T3 extra loss at the still point, T1 extra force) shows up as a localized hit; mde_eps is the smallest such fractional change caught.",
  optical_DHI=dict(laser_nm=650, phase_noise_rad=0.05, height_sensitivity_nm=650*0.05/(4*math.pi), time_average_first_dark_fringe_nm=2.405*650/(4*math.pi),
      isolation="Optical path must stay stable to < ~65 nm (lambda/10) per 10-20 ms frame: sand box or inner-tube-isolated slab, covered tray; HVAC and footsteps otherwise wash out fringes.",
      bom="650 nm laser diode (~$8), webcam with lens removed (~$25), 25 mm beamsplitter cube (~$15), 2 mirrors (~$10): ~$58"))
fig, axs = plt.subplots(1, 4, figsize=(18, 4))
for a, M_, t_ in zip(axs, (design, fake, hm0, hm), ("designed |p| (Pa)", "simulated measured, 8% fake hit", "hit map: control (sigma)", "hit map: injected fake hit (sigma)")):
    hmode = "hit" in t_ and "map" in t_
    im = a.imshow(M_.reshape(ng, ng), extent=[-12, 12, -12, 12], origin="lower", cmap="RdBu_r" if hmode else "inferno", vmin=-10 if hmode else None, vmax=10 if hmode else None)
    a.set_title(t_, fontsize=9); a.set_xlabel("mm"); plt.colorbar(im, ax=a, fraction=0.046)
fig.savefig(VB/"HOLO-HITMAP-.png", dpi=125, bbox_inches="tight"); os.chmod(VB/"HOLO-HITMAP-.png", 0o600)
fd = os.open(str(VB/"VB-G-HOLO-HITMAP-RESULTS-.json"), os.O_WRONLY|os.O_CREAT|os.O_TRUNC, 0o600); os.write(fd, json.dumps(R, indent=1, default=float).encode); os.close(fd)
print(rows, R["null_map_max_abs_sigma"], thr_px, R["optical_DHI"]["height_sensitivity_nm"])
