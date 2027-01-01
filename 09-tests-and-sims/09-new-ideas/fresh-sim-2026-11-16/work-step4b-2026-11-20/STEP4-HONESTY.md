# Honesty — + + + 

As of | America/Los_Angeles. Illustration only. Not official ev. No headline moved. CARD1 and CARD2 stay open (softcheck: both adjust_keep). Syldrun is a control layer only and cannot invent path capacity or exceed u = 1. 100% the project. review is not a co-inventor. Nothing filed, paid, or sent.

Leftovers unchanged: path cap 1.167; store-feed 1.198 / generous 1.258; CARD1 mid 4.888 vs 5.000; CARD1 best 18.476 vs 21.238; energy door 1.875 vs 2.8. CARD2 still carries the pre-existing path-capped adopted result 1.167 (not introduced or moved this run).

## — #168 HJAMIMM1 

Logged typo-accurately, including "there'd". Unique row #168, not a fold into #164 HJAMHOP1, HLOOKAHD1, #117 HREUSE1, HRECYCUNIT1, #148 HTHROTL1, or #108 cul-de-sacs.

First-order public inputs: C_main=1.0, C_alt=0.40, lambda=1.15, C_drain=0.25, B=1.0, recycle tax 0.08.

- No action: useful 1.00, u_main=1.
- Immediate divert with a real spare: useful 1.15.
- Immediate divert with no spare: useful 1.00 (no help).
- Dump-as-drop: useful 1.00 (road can unclog; dumped work is not delivered).
- Dump-to-buffer with drain: useful 1.15, limited by buffer room and later drain (store-feed leftover still applies).
- Dump to a full buffer: useful 1.00.
- Recycle onto a spare loop: useful 1.138 after the 0.08 tax.
- Recycle onto the same jammed path: useful 1.00, and it can reload the jam.

Higher-order (80 steps, action tax 0.05): settled divert T is 1.1425 at both delay 0 and delay 8 for a persistent jam; the delay still costs onset slots (full-horizon about 1.128 vs 1.1425). Dump-as-drop stays 1.00. Dump-to-buffer and recycle-to-spare both 1.1425 when room/drain or a spare exist. Recycle-to-same stays 1.00. An overflow-only false-positive policy did not cut T in this illustration. Fraction of the first-order option set that beat no-action is 3/7 ≈ 0.429. No option invents capacity or closes 1.167.

## — #169 HPREEMPT1, #170 HLANESH1, plus folds 

Logged typo-accurately, including "it'd" and "it know". Folds: HSYLTIM1 / HSYLIMP1 / HSYLCTL1 (timing), HTRFSGN1 / HLOOKAHD1 (lights and signs / what's ahead), HTHROTL1 (throttle), HHELI1 into HCAM1 / HCAMPATH1 (helicopters to always monitor), HFAMAPP1 / HSYLCTL1 (apply to everything). Not a duplicate of HOPENLANE1 or HLANEASN1.

Public two-lane illustration: C each=50, C total=100, arrivals 80 and 35 (offered 115), priority share 8%, 200 slots. u = useful_per_slot / 100, capped at 1. 6 of 14 compared cases helped vs baseline (0.429). Max u in the suite 0.8826. No case exceeded u=1.

- Baseline: useful/slot 81.0000, u=0.8100, priority and ordinary delivery both 0.7043, end-queue 6800 all on the overloaded lane.
- Timing / lights / signs (friction 0.08 -> 0.03): u=0.8350 (helps). Raises u toward 1, not past 1.
- Global throttle: u=0.7643 (hurts). It also cuts the already-spare lane.
- Smart throttle (meter only the overloaded lane): u stays 0.8100 (does not raise useful) but end-queue falls to 3800. Rejected entry is counted against delivery.
- Same-lane preemption: u=0.7850 (hurts total). Priority delivery rises to 1.0000; ordinary falls to 0.6550, plus a switching tax. End-queue grows to 7300.
- Move-out-of-the-way preemption (borrow leftover on the spare lane for priority): same totals as same-lane preemption at this 8% priority share, because the priority class already fit in the same-lane remaining cap.
- Lane-shift delay 8: u=0.8236 (helps). Opened-lane slots 0 — it rebalances a little and does not fully clear a lane under persistent 80-vs-35 imbalance.
- Lane-shift delay 8 + monitor tax: u=0.8189 (helps vs baseline, slightly below delay-8 alone because of the sensing tax).
- Lane-shift delay 1 + monitor: u=0.8826 (best first-order in this suite). Still almost never a fully open lane (opened-lane slots 0).
- Combined first-order (timing + smart throttle + preemption + delay-1 shift + monitor): u=0.8821, priority delivery 0.8696, ordinary 0.7581, end-queue 1794, opened-lane slots 1.
- Higher-order no-control baseline (congestion derate): u=0.3919.
- Higher-order combined (derate + recovery + the package): u=0.0988 (hurts vs even the derated baseline). Shift + preemption recovery + throttle can fight itself once both lanes congest.
- Apply-all on a second path: same u=0.8821 as the combined first-order package. It copies the rules; it does not invent capacity on either path.
- Force everyone to one side and leave a lane empty: u=0.4200, opened-lane slots 200. The open lane is real, and total useful falls sharply because one lane of capacity is withheld.
- Force everyone to one side and reserve the open lane for priority: u=0.4230, priority delivery 1.0000, ordinary delivery 0.3129, opened-lane slots 200. Priority is cleared; ordinary and total useful fall.

Honest read: control can raise utilization toward 1 when a real spare exists and the shift or timing is timely, and it can trade ordinary delivery for priority delivery. It cannot invent C. Holding a lane open by packing everyone onto the other side costs total throughput. A clumsier higher-order combo can be worse than doing nothing under congestion derate.

## — #171 HSPRCOIL1 

Logged typo-accurately. Unique cross-system row; spring-pinch stays under already-logged #163 HHOSEPUMP1 and is not a second copy of that row. Related, not duplicates: #23 magnets/induction, #84 / HPEND1, #161 HMAGLEV1.

- Spring first-order: E_in=1.0000 J, eta=0.92, E_out=0.9200 J, lost=0.0800 J. Not over-unity.
- Spring higher-order: eta=0.85, E_out=0.8500 J. Still under 100%.
- Spring-pinch (public r^4): Q_pinch/Q_open=0.003906. A pinch lowers volume flow (same direction as the  #163 higher-order pass). Metering or actuation, not invented capacity.
- Inductive coil: E_stored=0.0200 J, I^2R loss over the 0.02 s cycle=0.0400 J, return eta=0.3333. Does not create power.
- Helical / coiled path: delay ratio 8, T_straight=0.9333, T_coil=0.5754. Adds delay and loss. Does not invent capacity. Can be useful as a delay, at that loss cost.
- Damper: useful return 0, amplitude ratio after 1 s=0.1353. Helps kill vibration. Adds no energy.
- Elastic buffer with a later drain: no buffer served 7600, B=200 served 7800 (helps). With no later drain: both serve 10000, u=1.0000 (buffer does not raise useful; it only holds 200 at the end). A buffer helps a burst only if a later drain exists.

## — #172 HMAGSLIDE1 / HTILTLN1 

Logged typo-accurately. Unique actuation row for #170 lane-shift, not a fold-away into #161 HMAGLEV1 (levitation / floating support). Road-tilt is folded here as HTILTLN1. "Magnetic charge pull" is read as a magnetic or electrostatic pull on a responsive carrier, not as a monopole claim.

- Charged macro token (q=1e-6 C, m=0.01 kg, E=1e4 V/m): a=1.0000 m/s^2, t to slide 3 m=2.4495 s, practical in 5 s=yes. Drive energy about 7.8384 J (I^2R for the hold). Lorentz at v=10 m/s, B=0.5 T: a=0.0005 m/s^2, t=109.5445 s, not practical in 5 s at these token parameters (a stronger gradient or a more responsive body would be required).
- Charged ion: very large a, t about 1.1e-5 s, responds. This does not transfer to a photon.
- Ferromagnetic token (example gradient force 0.005 N): a=0.5000 m/s^2, t=3.4641 s, practical in 5 s if that gradient is real.
- Neutral bit / uncharged packet: F=0, does not slide.
- Photon / light path: an ordinary magnetic or electrostatic pull does not slide it, and a tilted road does not make light roll downhill. Radiation pressure is a different, tiny public effect and is not this mechanism.
- Earnshaw: a static field cannot stably trap a charge or dipole by itself. A brief timed nudge can still displace a responsive carrier in passing. Not a free stable hover.
- Road tilt 8 deg: a=g sin theta=1.3648 m/s^2, massive token t=2.0967 s (practical in 5 s), energy to raise the example deck about 2047.2 J. Photons do not slide.

Traffic outcome, same combined control:
- When the carrier actually responds (charged / magnetic / massive with tilt): u=0.8821, useful/slot 88.21, shift events 141, helps vs no actuation and vs the baseline, u<=1.
- Neutral bit or photon (no slide): u=0.8052, useful/slot 80.515, shift events 0, slightly below the baseline because the rest of the package still pays preemption and monitor taxes without the shift benefit.

Actuation assists a lane-shift only when the carrier responds and a real opened or spare lane has capacity. Control still cannot invent C or exceed u=1.
