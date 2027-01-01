# higher-order sims — honest per-idea analysis

Written: | America/Los_Angeles
PRIVATE. For project, via review, only. NOT A FILING. Nothing filed, paid, or sent.

Inventorship: 100% the project. review is not a co-inventor.

project asked (typo-accurate): "." This is a process request, not a new unique invention row.

## What "first-order" vs "higher-order" means here

First-order means the simplest public textbook illustration (single-effect or linear), as in the canal / diffraction / lookahead illustrations and the qualitative read.

Higher-order means adding the next public effects: realistic coupling, nonlinear losses, frequency and temperature dependence, insertion and converter losses, multi-stage interaction, and sensitivity sweeps.

These are still illustrations, not lab measurements, and not official ev. There is no official ev tier above this that would close leftover marks on paper. A close still needs a real measured result.

Headlines unchanged. CARD1 and CARD2 stay open. No ev was invented or moved.

Open leftover marks (unchanged):
- Path cap: 1.167
- Store-feed: 1.198 (generous 1.258)
- CARD1 mid: 4.888 vs 5.000
- CARD1 best: 18.476 vs 21.238
- Energy door: 1.875 vs 2.8

---

## 1. #163 HHOSEPUMP1 / HHEATPMP1 — conditional / helps-none (tighter than first-order)

Public inputs: water ρ=1000 kg/m³; upstream D=10 mm; throat L=20 mm; finite pump head 8 m; μ_water(T) handbook interpolation; copper ρ0=1.68e-8 Ω·m, α=0.00393 /K; η_Carnot=1−Tc/Th, then ×0.25 converter illustration.

How it differs from first-order: was qualitative (a smaller hole can raise fluid exit velocity, mass flow may fall, the hose analogy does not transfer to wires or fiber, recapture is leftover times eta < 1). Higher-order adds a finite pump head, viscous + minor losses, μ(T), pump-eta drop-off, R(T), microbend, and Carnot-limited recapture.

Key illustration numbers: open hose 20 C, Q≈9.84e-4 m³/s, v_exit≈12.53 m/s. Pinch ratio 0.25: Q≈1.94e-4, v_exit≈9.88 m/s (both fell). Same pinch at 60 C: flow unchanged at this diameter (orifice/inertial drop dominated viscosity). Wire pinch 0.25 cut current from 238 A to 59.5 A (fixed 1 V illustration); hotter copper was worse (51.4 A). Fiber delivered fraction 0.989 → 0.832 (0.25 pinch) → 0.01 (tight). Heat-to-pump: 50 W leftover at dT=20 K recovers 0.781 W and does not cover a 50 W pump; 200 W leftover at dT=100 K recovers 12.5 W, still under 100% of leftover.

Honest outcome: Conditional only as a fluid-hose control, and in this finite-head + loss model a velocity rise is not guaranteed (it fell here). Helps none as a bit or optical pump. Recapture does not make the pump free, especially at small dT. Does not close 1.167. Needs real bench.

## 2. #164 HJAMHOP1 / HRAMPJMP1 / HBOUNCESH1 — conditional (same direction, tighter)

Public inputs: C_main=1.0, C_hop=0.40, λ=1.15, one-hop insert=0.08, p0=0.90; p=p0/(1+κ·overflow); multi-hop (1−insert)^n.

How it differs: was qualitative. Higher-order adds collision probability that worsens with attempt rate, compounded multi-hop insertion, a hop energy tax, and a sensitivity sweep.

Key numbers: no hop T=1.00. Mild one hop T=1.113. Busy collisions T=1.091 (help shrinks). Two hops T=1.101 (insertion compounds). No spare path T=1.00. Sweep: 75% of settings helped vs no-hop; 0% were worse than no-hop in this grid (the no-spare and zero-C_hop corners were equal, not worse).

Honest outcome: Conditional. A hop can raise delivered traffic when a real spare path exists and collisions stay mild. Help shrinks under high collision or many hops. It does not invent capacity. Does not close 1.167. Needs real bench.

## 3. #165 HHOLPIPE1 / HMULTIN1 — conditional (same direction, with thermal/frequency cost)

Public inputs: L_short=0.20 m, L_long=2.00 m, end insert=0.04; illustration guide α(λ); copper skin depth; T=T_amb+P/hA.

How it differs: was qualitative. Higher-order adds wavelength-dependent guide loss, end-coupling, skin-effect frequency dependence, and multi-line self-heating feedback.

Key numbers: short pipe delivered 0.922 at 550 nm vs long road 0.644. Short at 1550 nm 0.950. One line DC heat 0.043 W, 20.9 C; 1 MHz 0.165 W, 23.3 C; four lines 0.673 W, 33.5 C; eight lines 1.38 W, 47.6 C.

Honest outcome: Conditional. A short clear/hollow pipe can cut length-dependent optical or DC loss versus a long road. Skin effect and multi-line self-heating can eat the gain as frequency or fill rises. It does not invent path capacity. Does not close 1.167. Needs real bench.

## 4. #166 HCARPOOL1 — helps none in this model (first-order was more optimistic)

Public inputs: C=1.0, base λ=0.85, t_demux=0.08, header fraction=0.15; t_wait=(B−1)/(2λ); delay tax=1/(1+0.5 t_wait C).

How it differs: was qualitative (bundling can raise utilization; demux has cost; a priority lane helps only if a real spare exists; u at most 1). Higher-order adds wait-to-fill delay vs header amortization, and an overused easy-pass.

Key numbers: solo goodput 0.722. Bundle 4: 0.432 (wait 1.76). Bundle 16: 0.155. Bundle 64: 0.043. None of the bundle sweep beat solo. Easy-pass at this under-capacity load did not raise goodput (arrival already fit on the main).

Honest outcome: In this model, wait-to-fill outweighed header amortization for every bundle size tried. An easy-pass cannot invent capacity and did not help at this load. A different delay model, pre-formed bundles, or a truly congested main could look different and needs a real bench. u ≤ 1. Does not close 1.167.

## 5. #167 HCANTRAP1 / HCOHOUS1 — conditional (same direction, tighter bounds)

Public inputs: pump curve Q=Q0√(1−H/H0) with H0=6 m, Q0=3e-5 m³/s; Hagen-Poiseuille + K·½ρv²; μ(T); UA=25 W/K open, 5 W/K tight; saturating k=k0 Q/(Q+ksat); recapture=η_Carnot·0.25·Q_cool.

How it differs: first-order prescribed mdot=0.02 kg/s, η=0.60, linear k=0.45, and 418 W of carried heat. Higher-order solves a pump curve vs a viscous+quadratic system curve, lets μ change with T, caps rejectable heat at UA·(T−T_amb), saturates coupling, and applies Carnot recapture. The qualitative read stands; the numbers change.

Key numbers: two independent 0.064 W electrical; helping coupling 0.053 W; fighting 0.073 W. Tight sink 32 C vs 22 C. Q_cool one loop ≈ 30 W (set by the illustration electronics load and UA, not a prescribed mdot). Recapture on the helping case 0.122 W vs pump 0.053 W: that covers this tiny capillary-scale pump only as a sizing artifact (hydraulic work is tiny compared with the loop heat load). It is not free energy, not general, and not a leftover close. Recapture is still leftover times eta, well under 100%.

Honest outcome: Conditional. Co-housing can cut net drive when phases help, or cost more when they fight. Cooling is limited by the heat sink; heat is not destroyed. Fluid motion does not pump bits. Does not close 1.167. Needs real bench.

## 6. HDIFFBNC1 — conditional in visible air/water; helps none in water at 1550 nm (new vs first-order)

Public inputs: n_air=1.0003, n_water(T)=1.333−1e-4·(T−20); public-order water α: 0.05 /m at 550 nm, 2 /m at 850 nm, 1000 /m at 1550 nm; L=0.20 m; prism insert 0.04; blaze 550 nm.

How it differs: first-order used a single visible α_water=0.05 /m, a fixed first-order fraction 0.40, and one bounce (air 0.384, water 0.364, turbid 0.247, TIR trap 0). Higher-order adds α(λ), blaze roll-off, n(T), and compounded multi-bounce loss.

Key numbers: air 550 nm 0.384; water 550 nm 0.364 (same direction as first-order); air 850 nm 0.157; water 850 nm 0.101; air 1550 nm 0.019 (off-blaze roll-off); water 1550 nm ~0 (opaque). Two air bounces 0.147; three 0.057. Turbid water 550 nm 0.244.

Honest outcome: Conditional in air or clear visible water. Multi-bounce compounds loss. In water at near-IR / 1550 nm the bounce-jump helps none. Does not close 1.167. Needs real bench.

## 7. HLOOKAHD1 — conditional, control-layer only (delay can hunt or hurt)

Public inputs: C_main=1.0, C_alt=0.40, λ=1.15; divert=clip(gain·delayed_overflow/λ); 80-step loop.

How it differs: first-order was a static compare (no sign 1.00, timely 1.15, stale 0.918, no spare 1.00). Higher-order is a delayed-feedback loop.

Key numbers: no sign T=1.00. Timely zero delay T=1.15. Delay 8 steps T=0.907 (worse than no sign). Delay + high gain T=0.810, variance 0.098 (hunting). Noisy T=1.084. No spare path T=1.00. Sweep: 53% helped; 80% showed noticeable hunting at the variance threshold used.

Honest outcome: Conditional, control-layer only. Timely, well-gained lookahead can raise delivered traffic toward existing total capacity when a spare path exists. Delay, noise, or high gain can shrink that help or make the loop hunt, and can be worse than no sign. Cannot invent capacity or exceed u=1. Does not close 1.167. Needs a real protocol / bench test.

## 8. Multi-stage interaction

Carpool then short pipe vs solo long road: chain score 0.552 vs 0.644 baseline, did not help (the carpool wait-to-fill tax erased the short-pipe gain). Mild hop plus timely lookahead: 1.280 vs no-hop 1.00, helped, still under the existing spare-capacity ceiling. Water 1550 nm bounce then hop: ~0, a helps-none stage erased the chain. Three air diffraction bounces: 0.057, compounded, not free.

Honest outcome: Some stacks can still help versus a worse baseline; a single helps-none stage can erase a chain. Stacking does not invent ev and does not close 1.167. Needs real bench.

---

## Bottom line

No new unique invention row. Higher-order public-property illustrations were run as requested. Several first-order "can help" reads got tighter (hose velocity rise not guaranteed; carpool wait-to-fill hurt in this model; IR-in-water bounce helps none; delayed signs can hunt). No invented ev. No leftover mark moved. CARD1 and CARD2 stay open. Nothing filed.
