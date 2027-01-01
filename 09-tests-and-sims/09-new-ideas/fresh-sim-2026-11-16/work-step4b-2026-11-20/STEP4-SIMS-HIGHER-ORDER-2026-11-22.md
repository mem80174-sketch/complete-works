# higher-order public-property illustrations

Written: Sunday, Nov 22, 2026, America/Los_Angeles
PRIVATE. For project, via review, only. NOT A FILING. Nothing filed, paid, or sent.

Inventorship: 100% the project. review is not a co-inventor.

project asked  whether "first-order" sims mean there are others, and if so to run them and step 4 in best order.

Yes. First-order means the simplest public textbook model (single-effect or linear). Higher-order means adding the next public effects: realistic coupling, nonlinear losses, frequency and temperature dependence, insertion and converter losses, multi-stage interaction, and sensitivity sweeps. These are still illustrations, not lab measurements, and not official ev(). There is no official ev() tier above this that would close leftover marks on paper. A close still needs a real measured result.

Headlines unchanged:
- Path cap: 1.167
- Store-feed: 1.198 / generous 1.258
- CARD1 mid: 4.888 vs 5.000
- CARD1 best: 18.476 vs 21.238
- Energy door: 1.875 vs 2.8

CARD1 and CARD2 stay open.

## 1. Compressible hose / pinch-pump and leftover-heat to the pump (#163 HHOSEPUMP1 / HHEATPMP1)

First-order (qualitative): a smaller hole can raise fluid exit velocity, mass flow may fall, the hose analogy does not transfer to wires or fiber, recapture is leftover times eta < 1. Higher-order adds finite pump head, viscous + minor losses, mu(T), pump-eta drop-off, R(T) and microbend, and Carnot-limited converter recapture that is tiny at modest electronics dT (50 W leftover at dT=20 K does not cover a 50 W pump).

Public formulas: continuity; Bernoulli + minor K v^2/2g; Hagen-Poiseuille; mu_water(T) handbook interpolation; R=rho(T)L/A; eta_Carnot=1-Tc/Th; W_recap=eta_Carnot*eta_util*Q_leftover.

- open_hose_20C, v_exit_m_s=12.53, Q_m3_s=0.000984, P_elec_W=386.1
- pinch_ratio_0.25_20C, v_exit_m_s=9.884, Q_m3_s=0.0001941, P_elec_W=76.15
- pinch_ratio_0.05_20C, v_exit_m_s=9.884, Q_m3_s=3.881e-05, P_elec_W=5.079
- pinch_ratio_0.25_60C, v_exit_m_s=9.884, Q_m3_s=0.0001941, P_elec_W=76.15
- electrical_wire_open, I_A=238.1, P_W=238.1
- electrical_wire_pinch_0.25, I_A=59.52, P_W=59.52
- electrical_wire_pinch_0.25_60C, I_A=51.44, P_W=51.44
- fiber_no_pinch, delivered_frac=0.9886, excess_dB=0.05
- fiber_pinch_0.25, delivered_frac=0.8318, excess_dB=0.8
- fiber_pinch_0.05, delivered_frac=0.01, excess_dB=20

Heat-to-pump examples: 50 W leftover at dT=20 K recovers 0.781 W (does not cover a 50 W pump). 200 W leftover at dT=100 K recovers 12.500 W, still under 100% of leftover.

Honest outcome: Conditional only as a fluid-hose control, and in this finite-head + viscous/minor-loss model the pinched cases lowered both mass flow and exit velocity (a velocity rise is not guaranteed once losses and a finite pump are included). At this diameter, raising water temperature did not meaningfully change flow (inertial/orifice drop dominated viscosity). Helps none as a bit or optical pump: squeezing a wire or fiber adds loss (current fell; fiber delivered fraction fell). Leftover-heat recapture is Carnot- and converter-limited: 50 W leftover at dT=20 K recovers only 0.781 W and does not cover a 50 W pump. Does not close 1.167. Needs real bench.

## 2. Jump / hop / ricochet and ramps (#164 HJAMHOP1 / HRAMPJMP1 / HBOUNCESH1)

 was qualitative (a bypass can help if the jam is local and spare path exists). Higher-order adds collision probability that worsens with attempt rate, compounded multi-hop insertion, a hop energy tax, and a sensitivity sweep in which some settings help and some do not.

Public formulas: overflow=max(0, lam-C_main); p=p0/(1+k*overflow); T=min(lam,C_main)+min(overflow,C_hop)*p*(1-insert)^n*(1-e_tax); u<=1.

- no_hop_jammed_main, throughput=1, hop_t_net=0, p_success=1, multi_hop_deliver=1
- one_hop_mild_collision, throughput=1.113, hop_t_net=0.1129, p_success=0.8612, multi_hop_deliver=0.92
- one_hop_busy_collisions, throughput=1.091, hop_t_net=0.09076, p_success=0.6923, multi_hop_deliver=0.92
- two_hop_compounded_insert, throughput=1.101, hop_t_net=0.1006, p_success=0.8612, multi_hop_deliver=0.8464
- hop_but_no_spare_path, throughput=1, hop_t_net=0, p_success=0.8612, multi_hop_deliver=0.92

Sweep: fraction that helps vs no-hop = 0.750; fraction worse = 0.000.

Honest outcome: Conditional: a hop/ramp/ricochet can raise delivered traffic when a real spare path exists and aiming/collisions stay mild. Help shrinks or vanishes under high collision, many hops, high insertion, or no spare path. It does not invent capacity. Does not close 1.167. Needs real bench.

## 3. Clear / hollow short-path pipes and multi-power-in (#165 HHOLPIPE1 / HMULTIN1)

 was qualitative (pipes as solid short paths; clear/hollow for laser or wired; multi-power incoming). Higher-order adds wavelength-dependent guide loss, end-coupling insertion, skin-effect frequency dependence, and multi-line self-heating feedback. A short clear pipe can beat a long road optically; packing many live conductors in one pipe raises temperature and AC loss and can hurt.

Public formulas: (1-insert)*exp(-alpha(lam)*L); skin depth d=sqrt(2 rho / (w mu)); T=T_amb+P/hA; rho=rho0(1+alpha dT).

- optical_short_pipe_550nm, delivered_frac=0.9224, L_m=0.2
- optical_short_pipe_1550nm, delivered_frac=0.9504, L_m=0.2
- optical_long_road_550nm, delivered_frac=0.6435, L_m=2
- optical_long_road_1550nm, delivered_frac=0.8686, L_m=2
- electrical_one_line_dc, P_heat_W=0.04293, T_C=20.86, skin_factor=1, n_lines=1
- electrical_one_line_1MHz, P_heat_W=0.165, T_C=23.3, skin_factor=3.808, n_lines=1
- electrical_four_lines_1MHz_shared_pipe, P_heat_W=0.6729, T_C=33.46, skin_factor=3.735, n_lines=4
- electrical_eight_lines_1MHz_shared_pipe, P_heat_W=1.381, T_C=47.62, skin_factor=3.64, n_lines=8

Honest outcome: Conditional: a short clear/hollow pipe can cut length-dependent optical or DC loss versus a long road, and can carry a laser or wires. End-coupling still costs insertion. Skin effect and multi-line self-heating can eat the gain as frequency or fill rises. It does not invent path capacity. Does not close 1.167. Needs real bench.

## 4. Carpool / easy-pass (#166 HCARPOOL1)

 was qualitative (bundling can raise how fully a lane is used; demux has cost; a priority lane helps only if a real spare path exists; u at most 1). Higher-order adds wait-to-fill delay vs header amortization (a peak at moderate bundle size) and an overused easy-pass that saturates.

Public formulas: t_wait=(B-1)/(2 lam); payload fraction amortizes a header; delay tax from wait-to-fill; priority lane saturates at its own C; u<=1.

- solo_no_bundle, goodput=0.7225, t_wait=0, payload_frac=0.85, u=0.85
- bundle_4, goodput=0.4325, t_wait=1.765, payload_frac=0.9577, u=0.85
- bundle_16, goodput=0.1554, t_wait=8.824, payload_frac=0.9891, u=0.85
- bundle_64, goodput=0.0434, t_wait=37.06, payload_frac=0.9973, u=0.85
- easy_pass_with_spare, goodput=0.4325, t_wait=1.765, payload_frac=0.9577, u=0.7083
- easy_pass_everyone_piles_on, goodput=0.4325, t_wait=1.765, payload_frac=0.9577, u=1

Sweep: fraction of bundle settings that beat solo = 0.000.

Honest outcome: In this higher-order model, wait-to-fill delay outweighed header amortization for every bundle size tried (including modest B=4); none of the bundle sweep beat solo. An easy-pass did not raise goodput at the under-capacity base load (arrival already fit on the main), and overusing it cannot invent capacity. First-order was more optimistic (bundling can raise utilization). A different delay model, pre-formed bundles, or a truly congested main could look different and needs a real bench. Utilization stays at most 1. Does not close 1.167.

## 5. Canals / traps pump-plus-cooling and co-housing (#167 HCANTRAP1 / HCOHOUS1)

 first-order prescribed mdot=0.02 kg/s, eta=0.60, linear k=0.45, and 418 W of carried heat. Higher-order solves a pump-curve vs viscous+quadratic system curve, lets mu change with T, caps rejectable heat at UA*(T-T_amb), saturates coupling with flow, and applies Carnot*converter recapture. Carried heat and drive numbers therefore change, and recapture does not cover the pump. The qualitative read (helps mechanical+cooling conditionally; does not pump bits; fighting can hurt) stands.

Public formulas: intersect a pump curve with Hagen-Poiseuille + K*0.5*rho*v^2; T=T_amb+P/UA; k=k0*Q/(Q+ksat); W_recap=eta_Carnot*0.25*Q_cool.

- dry_no_fluid, P_elec_W=0, Q_cool_W=0, T_fluid_C=20, k_used=0, mdot_kg_s_one=0
- one_line_finite_UA_pump_curve, P_elec_W=0.03238, Q_cool_W=30.01, T_fluid_C=21.2, k_used=0, mdot_kg_s_one=0.02984
- two_lines_independent, P_elec_W=0.06395, Q_cool_W=60.03, T_fluid_C=22.4, k_used=0, mdot_kg_s_one=0.02984
- two_lines_coupled_help_saturating_k, P_elec_W=0.05252, Q_cool_W=60.02, T_fluid_C=22.4, k_used=0.3592, mdot_kg_s_one=0.02987
- two_lines_coupled_fight, P_elec_W=0.07347, Q_cool_W=60.03, T_fluid_C=22.4, k_used=-0.3, mdot_kg_s_one=0.02981
- two_lines_help_but_tight_heat_sink, P_elec_W=0.04815, Q_cool_W=60.02, T_fluid_C=32, k_used=0.3593, mdot_kg_s_one=0.02988

Recapture on the helping two-line case: 0.122 W vs pump electrical 0.053 W (covers this tiny capillary-scale pump only as a sizing artifact; not general, not free energy, not a close).

Honest outcome: Conditional, same direction as first-order, with tighter bounds: co-housing cut net drive when phases helped (saturating k, 0.053 W electrical vs 0.064 W independent) and cost more when they fought (0.073 W). A tight heat sink ran hotter (32 C vs 22 C); heat is moved, not destroyed. In this capillary-scale sizing the hydraulic pump work is tiny compared with the loop heat load, so a small Carnot-limited recapture (0.122 W from ~60 W moved heat) can exceed that tiny pump work. That is a sizing artifact, not free energy, not general, and not a leftover close. Recapture remains leftover times eta, well under 100%. Fluid motion does not pump bits. Does not close 1.167. Needs real bench.

## 6. Laser diffraction bounce in fluid or without (HDIFFBNC1)

 first-order used a single visible alpha_water=0.05/m, a fixed first-order fraction 0.40, and one bounce (air 0.384, water 0.364, turbid 0.247, TIR trap 0). Higher-order adds alpha(lambda) (near-IR and 1550 nm in water are much worse; 1550 nm in water is essentially opaque), grating blaze roll-off, n(T), and compounded multi-bounce loss. The visible air-vs-water read is in the same direction; the IR-in-water case is a new helps-none warning that first-order did not show.

Public formulas: delivered = [eta_order(lam)*(1-insert)*exp(-alpha(lam)*L)]^n; n(T)=1.333-1e-4*(T-20); th_c=arcsin(n_air/n_water(T)). Public-order water absorption rises sharply into the near-IR; 1550 nm in water is essentially opaque.

- air_550nm_one_bounce, delivered_frac=0.384, alpha_per_m=0.0001, n_index=1, n_bounce=1
- air_850nm_one_bounce, delivered_frac=0.1573, alpha_per_m=0.0001, n_index=1, n_bounce=1
- air_1550nm_one_bounce, delivered_frac=0.0192, alpha_per_m=0.0001, n_index=1, n_bounce=1
- water_550nm_one_bounce, delivered_frac=0.3643, alpha_per_m=0.05, n_index=1.333, n_bounce=1
- water_850nm_one_bounce, delivered_frac=0.101, alpha_per_m=2, n_index=1.333, n_bounce=1
- water_1550nm_one_bounce, delivered_frac=2.546e-89, alpha_per_m=1000, n_index=1.333, n_bounce=1
- water_550nm_60C_nT, delivered_frac=0.3643, alpha_per_m=0.05, n_index=1.329, n_bounce=1
- air_550nm_two_bounce_compounded, delivered_frac=0.1475, n_bounce=2
- air_550nm_three_bounce_compounded, delivered_frac=0.05662, n_bounce=3
- turbid_water_550nm, delivered_frac=0.2442, alpha_per_m=2.05

Honest outcome: Conditional in air or clear visible water: a prism can aim and a fluid can change angle, but diffraction spreads energy and a liquid usually adds loss. Multi-bounce compounds that loss. In water at near-IR / 1550 nm, the bounce-jump helps none (the path is effectively opaque). Does not close 1.167. Needs real bench.

## 7. Road signs ahead / lookahead (HLOOKAHD1)

 first-order was a static three-way compare (no sign 1.00, timely 1.15, stale 0.9175, no spare 1.00). Higher-order is a delayed-feedback loop: even a well-meant sign can hunt or lose mean throughput when the measurement is late, noisy, or the gain is too high. The control-layer ceiling (u<=1, cannot invent C, no spare path cannot help) is unchanged.

Public formulas: divert = clip(gain*delayed_overflow/lam); T=min(lamm,C_main)+min(lamalt,C_alt); residual queue is nonlinear near u=1; u<=1.

- no_sign, mean_throughput_settled=1, variance_settled=0, delay_steps=0, gain=0
- timely_zero_delay, mean_throughput_settled=1.15, variance_settled=0.0225, delay_steps=0, gain=1
- delayed_8_steps, mean_throughput_settled=0.9075, variance_settled=0.1003, delay_steps=8, gain=1
- delayed_8_high_gain_hunting, mean_throughput_settled=0.81, variance_settled=0.0979, delay_steps=8, gain=3
- noisy_measurement, mean_throughput_settled=1.084, variance_settled=0.02665, delay_steps=2, gain=1
- sign_but_no_spare_path, mean_throughput_settled=1

Sweep: fraction that helps = 0.533; fraction with noticeable hunting = 0.800.

Honest outcome: Conditional, control-layer only: timely, well-gained lookahead can raise delivered traffic toward existing total capacity when a spare path exists. Delay, noise, or high gain can shrink that help or make the loop hunt. A sign with no spare path does not raise throughput. Cannot invent capacity or exceed u=1. Does not close 1.167. Needs a real protocol / bench test.

## 8. Multi-stage interaction

- carpool_then_short_pipe_vs_solo_long_road, chain_score_illustration=0.5521, helps_vs_baseline=False, closes_path_cap_1_167=False
- mild_hop_plus_timely_lookahead, chain_score_illustration=1.28, helps_vs_baseline=True, closes_path_cap_1_167=False
- water_1550nm_bounce_then_hop, chain_score_illustration=2.834e-89, helps_vs_baseline=False, closes_path_cap_1_167=False
- three_air_diffraction_bounces, chain_score_illustration=0.05662, helps_vs_baseline=True, closes_path_cap_1_167=False

Honest outcome: Some stacks can still help versus a worse baseline (modest carpool + short pipe; mild hop + timely lookahead), always under 100% per stage and still bounded by existing capacity and u<=1. A single helps-none stage (IR in water) can erase the chain. Stacking does not invent ev() and does not close 1.167. Needs real bench.

## All of the above

None of these illustrations invent ev(), move a leftover mark, or close CARD1 or CARD2. needs_sim / needs_measurement remains. Nothing filed.
