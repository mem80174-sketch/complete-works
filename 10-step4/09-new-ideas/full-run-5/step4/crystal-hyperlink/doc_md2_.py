import json, os
from pathlib import Path
def w(p, s): fd = os.open(str(p), os.O_WRONLY|os.O_CREAT|os.O_TRUNC, 0o600); os.write(fd, s.encode); os.close(fd)
B = json.load(open("PUBLIC-SONG/detector/DETECTOR-B2-NODE-TRAP-RESULTS-.json")); EV = json.load(open("PUBLIC-SONG/evolve/EVOLVE-SEARCH-RESULTS-.json"))
c = B["khz_sweep"]["compare_40_vs_41"]; mk = B["millikan_in_node"]["rows"]; ff = B["ferrofluid_spin"]; dh = B["double_helix"]
mkt = "\n".join("| %.0f | %.0e | %.2f | %.2f |" % (r["d_um"], r["E_V_per_m"], r["dz_per_e_um"], r["brownian_rms_um"]) for r in mk)
pt = "; ".join("%g Hz/%.0e e: q=%.2f %s" % (r["drive_Hz"], r["charge_e"], r["q_mathieu"], "stable" if r["stable"] else "unstable") for r in B["paul_trap"]["rows"])
w("PUBLIC-SONG/NODE-TRAP.md", f"""# NODE-TRAP (): what can sit in the cancelled space

Credit: the project, with the AI assistant review (Project-tooling Bot). Numbers come from `detector/DETECTOR-B2-NODE-TRAP-RESULTS-.json`. PNGs: `detector/NODE-TRAP-KHZ-SWEEP.png`, `NODE-TRAP-FORCE-VS-SIZE-.png`, `DOUBLE-HELIX-VORTEX-.png`.

**Ions and electrons: no.** {B["ion_electron"]["reading"]}

**Droplets and smoke: yes, at ultrasound.** The Gor'kov radiation force pushes small dense particles to pressure nodes. At the 72 Hz still point (1 Pa) the force on a 10 um droplet is ~1e-9 of its weight, which is useless. At a 40 kHz node (~2.5 kPa, TinyLev class) the same droplet is held at ~2x its weight. Levitation threshold for small droplets: ~{B["levitation_threshold_P0_Pa_small_sphere_40kHz"]:.0f} Pa.

**The right kHz (38-42 kHz sweep).** {c["verdict"]} {c["gorkov_validity"]} EVOLVE-SEARCH agrees: the best 41 kHz design is about half as stiff as the best 40 kHz one.

**Millikan in the node.** Displacement per electron = eE/K:
| droplet um | E (V/m) | dz per e (um) | Brownian rms (um) |
|---|---|---|---|
{mkt}
{B["millikan_in_node"]["note"]}

**Paul-trap cousin (tier 2, high-voltage safety: current-limited supply, enclosure).** {pt}. {B["paul_trap"]["note"]}

**Ferrofluid droplet in a rotating field.** {ff["model"]} Brownian relaxation {ff["brownian_relaxation_s"]:.1e} s. Example: 10 Hz, 2 mT -> {ff["rows"][2]["spin_rev_s"]:.1f} rev/s. Plain oil and smoke: {ff["plain_oil_and_smoke"]["note"]}

**Magnets.** The science layer uses ONE configuration (a rotating 5 mT coil pair). The song layer keeps all three magnet types.

**Penning tier (describe only).** {B["penning_tier"]}

**DOUBLE-HELIX ({dh["attribution"]})** {dh["refs"]}. Stiffness at the same pressure: single vortex {dh["K_radial_single_vortex"]:.1e} N/m, counter-twisted {dh["K_x_counter_twisted"]:.1e}/{dh["K_y_counter_twisted"]:.1e} N/m, plain node {dh["K_axial_plain_node"]:.1e} N/m. {dh["verdict"]}

**EVOLVE-SEARCH result.** The hand design (top and bottom arrays in antiphase, i.e. a still point at the core) is already optimal: the best evolved phases gain x{EV["A_evolved"]["best"]["gain_vs_hand"]:.4f}, and vortex seeds l=1 and l=2 end weaker. See `evolve/EVOLVE-SEARCH.md`.
""")
A = EV["A_evolved"]; Bs = EV["B_schedule"]
w("PUBLIC-SONG/evolve/EVOLVE-SEARCH.md", f"""# EVOLVE-SEARCH (): LLM-free evolutionary optimization

Credit: the project, with the AI assistant review (Project-tooling Bot). Code: `evo_lib_.py`, `evo_run_.py`. Results: `EVOLVE-SEARCH-RESULTS-.json`. PNGs: `EVOLVE-ARRAY-STIFFNESS-.png`, `VOLLEY-HOLOGRAMS-.png`.

## A. 72-element 40/41 kHz array: phases and vortex charge for core stiffness
{A["method"]} BOM: {EV["bom"]}
- Best: {A["best"]["f_kHz"]} kHz, seed {A["best"]["seed"]}, init {A["best"]["init"]}; K = {[round(k, 6) for k in A["best"]["K"]]} N/m. **Gain vs the hand antiphase design: x{A["best"]["gain_vs_hand"]:.4f}.** In other words, no gain: the simple still-point (antiphase) drive is already optimal. Vortex inits (l=1, 2) and 41 kHz all end weaker. Seeds 4460 and 4461 for every start.

## B. Stimulus schedule (12 x 5 min blocks: S song, C scrambled, N antiphase, Z silence, T TRM, K kicks)
{Bs["model"]} Best evolved order `{Bs["best"]["seq"]}` (GA seeds 4470-4472 all reach the same score). Variance gain vs a grouped order: {", ".join("%s x%.1f" % (k, v) for k, v in Bs["gain_vs_grouped"].items)}. Against a simple alternating order: {", ".join("%s x%.2f" % (k, v) for k, v in Bs["gain_vs_alternating"].items)}. Honest reading: most of the benefit comes from interleaving, which any sensible design already has. {Bs["note"]}

## C. VOLLEY phase solver
Multi-focus holograms were built by backpropagation followed by ES refinement. Results are in `../virtual-bench/VIRTUAL-BENCH.md` section 6: parallel kicks lose to serial for radiation-force kicks.
""")
print("ok")
