# STEP 4 RESULTS: two-way combine of the AI/security side and everything else, looped until plateau

Dated (America/Los_Angeles). Local only; nothing filed, paid, sent or published. Numbers marked (A) rest on assumptions. Every sim has worst / middle / best.

## 0. The main numbers (plain)

- **Flagship (decode a 70B model, free memory tier):** 4.97x / 5.81x / 6.76x the plain baseline speed (worst / middle / best); counting failures and the separate-resource option, 5.85x / 6.05x / 6.82x. Availability goes from 93.8% (all shared) to 99.8% (middle case).
- **Plateau:** reached; last two rounds changed the 216 best scores by +0.000% and +0.000% on average (rule: under 0.5% twice).
- **AI/security ideas applied to everything else** (availability-adjusted usefulness gain, averaged over the 9 item domains and the 6 PPA families): worst +16.5%; mid +3.7%; best +0.7% (A: failure rates are assumptions; the worst case gains most).
- **Run-on-its-own / energy recovery (-), 16 designs:** cut in outside energy 6%-36% / 13%-41% / 13%-50% (worst / middle / best, range over designs); share of that cut coming from recovery at slow-down points 15% / 35% / 50% on average; self-run fraction 3% / 11% / 19% on average. Speed-ups cost energy and only slow-downs free it; no free energy anywhere (balance closes to 0.0).
- **BAs film (routes, the):** in the single-layer stack even a perfect thin BAs film lowers the path temperature by only 0.30% / 0.45% / 0.73% versus the AlN film; it matters only in stacks that pay for it many times (32 bond layers: 9% / 13% / 19%). The sixth route (magnets plus a temporary magnetic coating) works as a carrier for placement, not as a thinning method: a coated flake crosses a 300 nm pore in 0.4-21 ms with 26-79 nm position error, but BAs itself is nonmagnetic and any iron residue can cut the film's conductivity by 20% to 99% (A). Of the five making routes: diamond-edge slicing, laser thinning and large-tile joining are plausible, obsidian cannot cut BAs (softer), stencil layers give a porous low-conductivity film, and tool-shrinking is limited by measurement. Arsenic handling is the practical limit.
- **The prism / materials as enablers :** a prism-split laser makes BAs thinning x3.4 / x14.8 / x61.7 faster; optical data links save 10% / 50% / 80% of data-movement energy; light as a POWER carrier costs several times the energy of a wire, so it is for isolation only; vacuum alone removes under 1 W/cm2 of process heat.
- **Heat leaving as light / converted to power :** at chip temperatures (330-400 K) the best device recovers only 4.2% / 5.8% / 8.3% of the heat (CPU, worst / middle / best; Carnot is 17%), and guided thermal light carries about 0.002-0.02 W/cm2 at 350 K (a chip makes 100); both only matter for hot sources (500 K and up). No perpetual-motion claim: checks assert efficiency is below Carnot everywhere.
- **Coated channels inside the tree / vein / root / helix shapes :** shape lowers the hot-spot rise by 40-55% (cluster-root or helix, coated); the coating adds 0% / 4% / 19% less pump power and lower fouling; a mirror coating lifts light transmission through these shapes to 3-35% / 50-82% / 84-95%.
- **Everything stacked, cut in outside energy (flow -> + enablers -> + heat conversion -> + channels), averaged over the 16 inventions:** worst: 23% -> 28%; mid: 28% -> 43%; best: 33% -> 56% (A; post-processing, not yet combine-search knobs).
- **Pulsing, heat-driven cooling, conduit media :** hard on/off pumping costs 1/duty times the pump power (do not), pulsatile flow saves -50% / 36% / 63% of pump power only if it thins the boundary layer enough; data links, burst-mode converters, latching magnets and pulsed lasers save real energy; heat-driven cooling returns 1.2% / 4.1% / 9.4% of outside energy on average (16 inventions; zero below about 328 K drive temperature); water stays near-best as a conduit at fixed channel shape (A).
- **Full stacked set, improved (all add-ons as per-invention switches with costs and overlaps):** mean cut in outside energy 33% / 52% / 66% (worst / middle / best) at the best subset, versus 28% / 50% / 64% with everything switched on (A).
- **Final inclusion pass :** all 1406 of the messages and all 45 inventions-master rows checked against step 4 with earliest dates (INCLUSION-MATRIX-2026-11-20); 10 inventions-master rows found missing and added (sound, magnets numbers, magnetic shielding, field storage, superfluids, ionisation, dry ice); 5 partly included and carried forward; 0 still missing.
- **Real OS-level isolation (namespaces + seccomp, on this box):** benign attack probes leaking: 17/21 with nothing, 0/21 with the full profile; Syldrun's real Lane A job gives the identical result inside every profile; sandbox start-up costs only a few milliseconds. No cgroups possible without privileges (stand-in: limits).
- **All the other items:** see sections 5-9 (lock-phase prototypes, falsify, four interceptors, SiC, reverse-direction micro-experiments).

**Public-concept note:** AC and DC current, pendulums and resonance, and regenerative recovery (taking back energy when something slows) are all well-known public concepts. They are not anyone's to claim by themselves. What can be the is how combines and applies them across the inventions (staged boosts and slow-downs, the diversion of the freed energy, running things non-stop or on their own). This report keeps that line: the physics is public, the combinations are the.

## 1. What was done

1. Start audit of every registered sim (COVERAGE-AUDIT-STEP4-START).
2. Two-way combine: (a) AI/security side onto CPU, GPU, HBM, optical memory, racks, cooling, materials, qubits and the six original PPA families; (b) reverse micro-experiments from the other side back onto Syldrun and the AI/security side. Options kept open.
3. The open step-2 items carried in: real OS isolation, falsify, the four interceptor kinds separately, lock-phase designs, a real SiC test, and counters for the step-2 failures.
4. Loop combine plus stringent checks until plateau.
5. - (AC/DC, pendulums, staged boosts and slow-downs, run-on-its-own, net balance, low-input boosts), (film wraps) and // (BAs film routes, the inventions as enablers, magnetic carrier).
6. Full no-misses audit of all the words, including instructions.

## 2. Forward combine: the security concept as an inner option in every design, looped to plateau

First the model: availability of each invention under the eight-resource concept (///: safety and every resource on its own power, with backups).

Availability = share of a 200-step mission in which the device does its job. R0 = everything shared, no backups (plain). R4 = all eight resources separate + 1 backup each (/// concept). R6 = + 3 backups. Resource failure rates are the step-2 stand-in tables (A), scaled by what each invention leans on (A).

| Invention | worst R0 | worst R4 | worst best | mid R0 | mid R4 | mid best | best R0 | best R4 | best best |
|---|---|---|---|---|---|---|---|---|---|
| CPU | 81.8% | 96.2% | R6 98.75% | 95.4% | 99.6% | R6 99.84% | 99.1% | 100.0% | R6 99.97% |
| GPU | 80.2% | 95.8% | R6 98.62% | 94.9% | 99.5% | R6 99.82% | 99.0% | 100.0% | R6 99.97% |
| HBM | 79.9% | 95.9% | R6 98.62% | 94.8% | 99.5% | R6 99.81% | 99.0% | 99.9% | R6 99.97% |
| optical-memory | 80.4% | 95.9% | R6 98.66% | 94.9% | 99.5% | R6 99.81% | 99.0% | 99.9% | R6 99.97% |
| racks | 81.0% | 96.1% | R6 98.72% | 95.2% | 99.5% | R6 99.82% | 99.1% | 100.0% | R6 99.97% |
| cooling | 82.4% | 96.4% | R6 98.80% | 95.6% | 99.6% | R6 99.84% | 99.1% | 100.0% | R6 99.97% |
| materials | 93.0% | 98.6% | R6 99.52% | 98.3% | 99.8% | R6 99.93% | 99.6% | 100.0% | R6 99.99% |
| qubits | 79.9% | 95.9% | R6 98.62% | 95.0% | 99.5% | R6 99.82% | 99.0% | 100.0% | R6 99.97% |
| PPA-1 Starhitch/Lifehaven | 84.6% | 97.0% | R6 99.01% | 96.2% | 99.7% | R6 99.86% | 99.2% | 100.0% | R6 99.97% |
| PPA-2 Pykrete-X ice module | 92.1% | 98.5% | R6 99.51% | 98.1% | 99.8% | R6 99.93% | 99.6% | 100.0% | R6 99.99% |
| PPA-3 Pykrete hull | 94.9% | 99.0% | R6 99.66% | 98.7% | 99.9% | R6 99.95% | 99.7% | 100.0% | R6 99.99% |
| PPA-4 Wellspring campus | 81.7% | 96.4% | R6 98.81% | 95.4% | 99.6% | R6 99.83% | 99.1% | 100.0% | R6 99.97% |
| PPA-5 Sunreach orbital | 80.1% | 96.0% | R6 98.67% | 95.0% | 99.5% | R6 99.82% | 99.0% | 100.0% | R6 99.97% |
| PPA-6 Swiftforge fab | 85.4% | 97.1% | R6 99.06% | 96.4% | 99.7% | R6 99.87% | 99.3% | 100.0% | R6 99.98% |

### 2a. The flagship combine rounds

Objective in these rounds: the same score as the loop 2 flagship search (speed = J, energy = J per watt, equal, security-first), but multiplied by **availability** and charged the isolation overhead for the best separate-resource option (R0..R7) chosen inside every design (the security concept is an inner option, so it can change which design wins). Every round re-searches all 72 task rows x 3 cases = 216 cells with Lane A multi-start, exhaustive tower x path x qubit-link x memory x multiple x base x paste sweeps, all-pairs polish, seeded from the previous round's best. 'Change' compares the best score of each cell with the previous round (a search that never loses should never go down).

| step | cells | mean change | geometric mean | largest rise | largest fall | cells rising > 0.5% | cells falling |
|---|---|---|---|---|---|---|---|
| r8 (loop 2 flagship, re-scored under the step-4 objective) -> r9 | 216 | +0.006% | +0.006% | +0.07% | +0.0000% | 0 | 0 |
| r9 -> r10 | 216 | +0.000% | +0.000% | +0.00% | +0.0000% | 0 | 0 |
| r10 -> r11 | 216 | +0.000% | +0.000% | +0.00% | +0.0000% | 0 | 0 |

**Plateau:** REACHED (rule: improvement under 0.5% for two consecutive rounds; rounds run: r9, r10, r11). The first step compares against the loop 2 flagship re-scored under the new availability objective, so it shows the gain from letting the search use the security options; it does not count toward the plateau.

**Final round (r11) results per workload, tier and objective.** 'x nominal' = tokens per second versus the plain baseline chip, ignoring failures. 'x real' = same, multiplied by availability and compared with the plain baseline that has no separate resources (what you actually get over a mission). Option = chosen isolation option; availability shown for plain (R0) and chosen.

| workload | memory tier | objective | worst: x nominal / x real | middle | best |
|---|---|---|---|---|---|
| train-70B | iso-bandwidth (m=1) | speed | 1.06 / 1.26 (R6, 82.9%->98.8%) | 1.04 / 1.08 (R6, 95.6%->99.8%) | 1.04 / 1.05 (R6, 99.1%->100.0%) |
| train-405B | iso-bandwidth (m=1) | speed | 1.06 / 1.26 (R6, 82.9%->98.8%) | 1.04 / 1.08 (R6, 95.6%->99.8%) | 1.04 / 1.05 (R6, 99.1%->100.0%) |
| prefill-70B-8k | iso-bandwidth (m=1) | speed | 1.06 / 1.26 (R6, 82.9%->98.8%) | 1.04 / 1.08 (R6, 95.6%->99.8%) | 1.04 / 1.05 (R6, 99.1%->100.0%) |
| train-405B | m up to 2 | speed | 1.57 / 1.86 (R6, 80.6%->98.7%) | 1.60 / 1.67 (R6, 95.3%->99.8%) | 1.66 / 1.67 (R6, 99.1%->100.0%) |
| train-70B | m up to 2 | speed | 1.57 / 1.86 (R6, 80.6%->98.7%) | 1.60 / 1.67 (R6, 95.3%->99.8%) | 1.66 / 1.67 (R6, 99.1%->100.0%) |
| decode-70B-b256-8k | iso-bandwidth (m=1) | speed | 1.14 / 1.35 (R6, 81.9%->98.7%) | 1.09 / 1.14 (R6, 95.3%->99.8%) | 1.07 / 1.08 (R6, 99.1%->100.0%) |
| prefill-70B-8k | m up to 2 | speed | 1.57 / 1.86 (R6, 80.6%->98.7%) | 1.60 / 1.67 (R6, 95.3%->99.8%) | 1.66 / 1.67 (R6, 99.1%->100.0%) |
| decode-405B-b256-8k | iso-bandwidth (m=1) | speed | 1.16 / 1.37 (R6, 81.9%->98.7%) | 1.13 / 1.18 (R6, 95.3%->99.8%) | 1.11 / 1.11 (R6, 99.1%->100.0%) |
| decode-70B-b256-8k | m up to 2 | speed | 1.96 / 2.32 (R6, 79.8%->98.6%) | 2.02 / 2.10 (R6, 95.0%->99.8%) | 2.05 / 2.07 (R6, 99.0%->100.0%) |
| decode-MoE671B-b1024-8k | iso-bandwidth (m=1) | speed | 1.17 / 1.38 (R6, 81.9%->98.7%) | 1.14 / 1.19 (R6, 95.3%->99.8%) | 1.12 / 1.13 (R6, 99.1%->100.0%) |
| decode-405B-b256-8k | m up to 2 | speed | 1.90 / 2.24 (R6, 79.8%->98.6%) | 1.99 / 2.07 (R6, 95.0%->99.8%) | 2.06 / 2.08 (R6, 99.0%->100.0%) |
| train-70B | iso-bandwidth (m=1) | energy | 0.99 / 1.17 (R5, 81.3%->98.0%) | 0.99 / 0.99 (R0, 95.3%->95.3%) | 1.00 / 1.00 (R0, 99.1%->99.1%) |
| decode-MoE671B-b1024-8k | m up to 2 | speed | 1.88 / 2.22 (R6, 79.8%->98.6%) | 1.98 / 2.06 (R6, 95.0%->99.8%) | 2.07 / 2.08 (R6, 99.0%->100.0%) |
| train-70B | m up to 2 | energy | 1.54 / 1.80 (R5, 80.5%->98.0%) | 1.49 / 1.48 (R0, 95.1%->95.1%) | 1.52 / 1.52 (R0, 99.0%->99.0%) |
| train-405B | iso-bandwidth (m=1) | energy | 0.99 / 1.17 (R5, 81.3%->98.0%) | 0.99 / 0.99 (R0, 95.3%->95.3%) | 1.00 / 1.00 (R0, 99.1%->99.1%) |
| train-405B | m up to 2 | energy | 1.54 / 1.80 (R5, 80.5%->98.0%) | 1.49 / 1.48 (R0, 95.1%->95.1%) | 1.52 / 1.52 (R0, 99.0%->99.0%) |
| train-70B | m up to 8 (free) | speed | 2.61 / 3.08 (R6, 76.0%->98.4%) | 2.77 / 2.89 (R6, 94.0%->99.8%) | 3.05 / 3.07 (R6, 98.8%->100.0%) |
| train-405B | m up to 8 (free) | speed | 2.61 / 3.08 (R6, 76.0%->98.4%) | 2.77 / 2.89 (R6, 94.0%->99.8%) | 3.05 / 3.07 (R6, 98.8%->100.0%) |
| train-70B | m up to 8 (free) | energy | 2.41 / 2.82 (R5, 76.1%->97.6%) | 2.48 / 2.58 (R4, 94.1%->99.5%) | 2.68 / 2.67 (R0, 98.8%->98.8%) |
| prefill-70B-8k | iso-bandwidth (m=1) | energy | 0.99 / 1.17 (R5, 81.3%->98.0%) | 0.99 / 0.99 (R0, 95.3%->95.3%) | 1.00 / 1.00 (R0, 99.1%->99.1%) |
| prefill-70B-8k | m up to 8 (free) | speed | 2.61 / 3.08 (R6, 76.0%->98.4%) | 2.77 / 2.89 (R6, 94.0%->99.8%) | 3.05 / 3.07 (R6, 98.8%->100.0%) |
| prefill-70B-8k | m up to 2 | energy | 1.54 / 1.81 (R5, 80.5%->98.0%) | 1.49 / 1.48 (R0, 95.1%->95.1%) | 1.52 / 1.52 (R0, 99.0%->99.0%) |
| decode-70B-b256-8k | iso-bandwidth (m=1) | energy | 1.09 / 1.28 (R5, 80.6%->98.0%) | 1.08 / 1.07 (R0, 95.0%->95.0%) | 1.07 / 1.06 (R0, 99.0%->99.0%) |
| decode-70B-b256-8k | m up to 8 (free) | speed | 4.97 / 5.85 (R6, 76.2%->98.4%) | 5.81 / 6.05 (R6, 93.8%->99.8%) | 6.76 / 6.82 (R6, 98.8%->100.0%) |
| decode-MoE671B-b1024-8k | m up to 8 (free) | speed | 3.77 / 4.45 (R6, 76.2%->98.4%) | 4.65 / 4.84 (R6, 94.0%->99.8%) | 5.87 / 5.92 (R6, 98.8%->100.0%) |
| decode-405B-b256-8k | m up to 8 (free) | speed | 3.44 / 4.06 (R6, 76.8%->98.4%) | 4.04 / 4.21 (R6, 94.2%->99.8%) | 4.97 / 5.01 (R6, 98.9%->100.0%) |
| decode-405B-b256-8k | iso-bandwidth (m=1) | energy | 1.12 / 1.31 (R5, 80.6%->98.0%) | 1.11 / 1.10 (R0, 95.0%->95.0%) | 1.10 / 1.10 (R0, 99.0%->99.0%) |
| decode-MoE671B-b1024-8k | iso-bandwidth (m=1) | energy | 1.13 / 1.32 (R5, 80.6%->98.0%) | 1.12 / 1.11 (R0, 95.0%->95.0%) | 1.11 / 1.11 (R0, 99.0%->99.0%) |
| decode-70B-b256-8k | m up to 2 | energy | 1.96 / 2.30 (R5, 79.8%->97.9%) | 2.02 / 2.09 (R4, 94.8%->99.5%) | 2.05 / 2.05 (R0, 99.0%->99.0%) |
| decode-405B-b256-8k | m up to 2 | energy | 1.90 / 2.23 (R5, 79.8%->97.9%) | 1.99 / 2.07 (R4, 94.8%->99.5%) | 2.06 / 2.06 (R0, 99.0%->99.0%) |
| train-405B | m up to 8 (free) | energy | 2.41 / 2.82 (R5, 76.1%->97.6%) | 2.48 / 2.58 (R4, 94.1%->99.5%) | 2.68 / 2.67 (R0, 98.8%->98.8%) |
| decode-MoE671B-b1024-8k | m up to 2 | energy | 1.88 / 2.20 (R5, 79.8%->97.9%) | 1.98 / 2.06 (R4, 94.8%->99.5%) | 2.07 / 2.06 (R0, 99.0%->99.0%) |
| prefill-70B-8k | m up to 8 (free) | energy | 2.41 / 2.82 (R5, 76.1%->97.6%) | 2.48 / 2.58 (R4, 94.1%->99.5%) | 2.69 / 2.68 (R0, 98.8%->98.8%) |
| decode-405B-b256-8k | m up to 8 (free) | energy | 3.33 / 3.90 (R5, 77.6%->97.7%) | 3.79 / 3.94 (R4, 94.3%->99.5%) | 4.40 / 4.38 (R0, 98.9%->98.9%) |
| decode-70B-b256-8k | m up to 8 (free) | energy | 4.97 / 5.80 (R5, 75.4%->97.5%) | 5.81 / 6.03 (R4, 93.9%->99.4%) | 6.76 / 6.74 (R0, 98.8%->98.8%) |
| decode-MoE671B-b1024-8k | m up to 8 (free) | energy | 3.77 / 4.41 (R5, 75.4%->97.5%) | 4.65 / 4.83 (R4, 93.9%->99.4%) | 5.87 / 5.85 (R0, 98.8%->98.8%) |

How often each isolation option won across the 216 cells: R0: 27, R4: 9, R5: 18, R6: 162.

### 2b. Stringent checks

(checks pending)

## 3. The AI/security ideas applied to every item and family

Gain in availability-adjusted usefulness (J x availability, with the best separate-resource option per case) for every registered item, grouped by domain. Worst case gains most because failures are most frequent there.

| domain | worst | middle | best |
|---|---|---|---|
| cooling | +19.9% | +4.4% | +0.9% |
| materials | +7.0% | +1.7% | +0.3% |
| qubits | +23.4% | +5.1% | +1.0% |
| PPA-1 Starhitch/Lifehaven | +17.0% | +3.8% | +0.7% |
| PPA-2 Pykrete-X ice module | +8.0% | +1.8% | +0.4% |
| PPA-3 Pykrete hull | +5.1% | +1.2% | +0.2% |
| PPA-4 Wellspring campus | +21.0% | +4.6% | +0.9% |
| PPA-5 Sunreach orbital | +23.1% | +5.1% | +1.0% |
| PPA-6 Swiftforge fab | +16.0% | +3.6% | +0.7% |

The six original PPA families (all their use cases, three cases):

| family | worst | middle | best |
|---|---|---|---|
| PPA-1 Starhitch/Lifehaven | +17.0% | +3.8% | +0.7% |
| PPA-2 Pykrete-X ice module | +8.0% | +1.8% | +0.4% |
| PPA-3 Pykrete hull | +5.1% | +1.2% | +0.2% |
| PPA-4 Wellspring campus | +21.0% | +4.6% | +0.9% |
| PPA-5 Sunreach orbital | +23.1% | +5.1% | +1.0% |
| PPA-6 Swiftforge fab | +16.0% | +3.6% | +0.7% |
| cooling | +19.9% | +4.4% | +0.9% |
| qubits | +23.4% | +5.1% | +1.0% |
| optical memory | +22.8% | +5.2% | +1.0% |

## 4. AC/DC, pendulums, staged speed-boost / slow-down, run-on-its-own (-)

Each cell: **cut in outside energy** / **share of that cut that comes from recovery at slow-down points (plus heat/cold and pendulum exchange)** / **self-run fraction** (share of the load energy that is supplied by the design's own recovered energy).

| Invention | worst | middle | best |
|---|---|---|---|
| AI-stack combine flagship | 31.0% / 6% / 2.6% | 33.9% / 20% / 9.2% | 37.5% / 34% / 16.9% |
| Syldrun / security side | 20.9% / 5% / 1.4% | 23.6% / 18% / 5.3% | 26.9% / 32% / 10.7% |
| CPU | 23.7% / 8% / 2.3% | 28.7% / 21% / 7.8% | 34.1% / 32% / 14.4% |
| GPU | 30.9% / 7% / 2.9% | 34.1% / 22% / 10.2% | 38.0% / 37% / 18.6% |
| HBM | 21.0% / 6% / 1.5% | 24.0% / 19% / 5.8% | 27.6% / 34% / 11.5% |
| optical memory | 20.5% / 8% / 2.1% | 25.7% / 31% / 9.8% | 31.2% / 50% / 18.5% |
| racks | 35.8% / 3% / 1.6% | 33.4% / 11% / 5.5% | 31.8% / 26% / 11.0% |
| cooling | 21.4% / 15% / 4.0% | 28.4% / 43% / 14.6% | 38.3% / 65% / 28.9% |
| materials | 6.2% / 37% / 2.4% | 13.4% / 72% / 10.0% | 12.9% / 75% / 10.0% |
| qubits | 23.8% / 25% / 7.4% | 29.3% / 46% / 16.2% | 35.2% / 63% / 25.7% |
| PPA-1 Starhitch/Lifehaven tow | 23.0% / 14% / 4.0% | 32.4% / 34% / 14.1% | 45.7% / 51% / 29.9% |
| PPA-2 Pykrete-X ice module | 20.4% / 26% / 6.2% | 25.2% / 48% / 14.0% | 31.4% / 66% / 23.2% |
| PPA-3 hull | 8.6% / 55% / 4.9% | 25.0% / 85% / 22.1% | 25.4% / 87% / 23.0% |
| PPA-4 Wellspring campus | 36.3% / 4% / 2.4% | 35.4% / 16% / 8.3% | 36.0% / 35% / 16.6% |
| PPA-5 Sunreach orbital | 16.3% / 10% / 2.0% | 19.9% / 37% / 8.4% | 24.6% / 59% / 16.1% |
| PPA-6 Swiftforge fab | 32.4% / 10% / 4.6% | 40.7% / 33% / 18.9% | 49.9% / 51% / 34.0% |

Where the recovered energy goes (middle case, share of recovered-and-used energy):

| Invention | diversion targets (mid) | recovered energy (share of load) | path conversion loss |
|---|---|---|---|
| AI-stack combine flagship | cooling pumps / fans 100% | 11.3% avail, 10.2% used, 0.0% unused | 1.1% |
| Syldrun / security side | safety compute 100% | 6.4% avail, 5.7% used, 0.0% unused | 0.6% |
| CPU | cache + control 100% | 9.7% avail, 8.8% used, 0.0% unused | 1.0% |
| GPU | HBM refresh 100% | 12.4% avail, 11.2% used, 0.0% unused | 1.2% |
| HBM | refresh 100% | 6.9% avail, 6.2% used, 0.0% unused | 0.7% |
| optical memory | laser drivers 100% | 11.5% avail, 10.3% used, 0.0% unused | 1.1% |
| racks | fans 100% | 6.4% avail, 5.8% used, 0.0% unused | 0.6% |
| cooling | pumps 100% | 16.7% avail, 15.0% used, 0.0% unused | 1.7% |
| materials | heaters / sensors 100% | 13.3% avail, 10.0% used, 2.2% unused | 1.1% |
| qubits | cryo pumps / control 93%; readout 7% | 18.4% avail, 16.6% used, 0.0% unused | 1.8% |
| PPA-1 Starhitch/Lifehaven tow | battery 100% | 18.1% avail, 16.3% used, 0.0% unused | 1.8% |
| PPA-2 Pykrete-X ice module | pumps 100% | 15.9% avail, 14.3% used, 0.0% unused | 1.6% |
| PPA-3 hull | hotel load 90%; sensors 10% | 24.6% avail, 22.1% used, 0.0% unused | 2.5% |
| PPA-4 Wellspring campus | cooling pumps 100% | 9.7% avail, 8.7% used, 0.0% unused | 1.0% |
| PPA-5 Sunreach orbital | battery (eclipse) 100% | 9.6% avail, 8.6% used, 0.0% unused | 1.0% |
| PPA-6 Swiftforge fab | axes / motion 100% | 23.1% avail, 20.7% used, 0.0% unused | 2.3% |

Ladder of the design, middle case (cut in outside energy after each step; D0 = AC distribution, all boosts paid directly, nothing recovered):

| Invention | D0 baseline (AC, all boos | D1 DC distribution | D2 + phase / power-factor | D3 + slow-down recovery d | D4 + heat / cold recovery | D5 + pendulum exchange | D6 FULL + boost-only-when | X1 speed-ups kept, recove | X2 boosts kept everywhere | X3 AC kept + all recovery |
|---|---|---|---|---|---|---|---|---|---|---|
| AI-stack combine flagship | 0.0% | 20.1% | 20.1% | 23.5% | 25.1% | 26.7% | 33.9% | 8.2% | 20.1% | 17.2% |
| Syldrun / security side | 0.0% | 13.7% | 13.7% | 16.5% | 16.5% | 18.0% | 23.6% | 4.9% | 13.7% | 11.4% |
| CPU | 0.0% | 14.2% | 14.2% | 17.3% | 18.5% | 20.2% | 28.7% | 6.8% | 14.2% | 16.8% |
| GPU | 0.0% | 20.1% | 20.1% | 23.8% | 25.5% | 27.5% | 34.1% | 9.1% | 20.1% | 17.4% |
| HBM | 0.0% | 13.7% | 13.7% | 16.5% | 16.5% | 18.3% | 24.0% | 5.3% | 13.7% | 11.8% |
| optical memory | 0.0% | 13.7% | 13.7% | 16.1% | 16.1% | 21.8% | 25.7% | 9.2% | 13.7% | 13.8% |
| racks | 0.0% | 26.2% | 26.2% | 28.2% | 29.1% | 30.0% | 33.4% | 5.1% | 26.2% | 9.6% |
| cooling | 0.0% | 14.2% | 14.2% | 21.9% | 22.4% | 26.4% | 28.4% | 14.0% | 14.2% | 16.3% |
| materials | 0.0% | 3.8% | 3.8% | 5.6% | 5.9% | 13.4% | 13.4% | 9.9% | 3.8% | 9.9% |
| qubits | 0.0% | 13.7% | 13.7% | 15.3% | 24.1% | 27.3% | 29.3% | 15.5% | 13.7% | 17.9% |
| PPA-1 Starhitch/Lifehaven tow | 0.0% | 11.0% | 11.0% | 20.0% | 20.4% | 22.1% | 32.4% | 12.3% | 11.0% | 23.8% |
| PPA-2 Pykrete-X ice module | 0.0% | 11.0% | 11.0% | 14.2% | 21.0% | 23.1% | 25.2% | 13.4% | 11.0% | 15.8% |
| PPA-3 hull | 0.0% | 3.8% | 3.8% | 11.0% | 11.0% | 25.0% | 25.0% | 21.9% | 3.8% | 21.9% |
| PPA-4 Wellspring campus | 0.0% | 26.2% | 26.2% | 29.2% | 30.4% | 32.0% | 35.4% | 7.7% | 26.2% | 12.2% |
| PPA-5 Sunreach orbital | 0.0% | 10.5% | 10.5% | 13.7% | 13.7% | 17.8% | 19.9% | 8.2% | 10.5% | 10.5% |
| PPA-6 Swiftforge fab | 0.0% | 20.5% | 20.5% | 26.7% | 27.7% | 34.1% | 40.7% | 16.8% | 20.5% | 25.1% |

### Zero- or low-added-input boosts 

Net outside energy attributable to the boosts (share of the load energy), when every boost is paid directly  versus the best mix of zero- or low-added-input boosts . 32 mechanism subsets searched per invention and case.

| Invention | worst | middle | best |
|---|---|---|---|
| AI-stack combine flagship | 0.179 -> 0.109 (M1+M3+M4; zero-added 40%) | 0.120 -> 0.013 (M1+M2+M3+M4; zero-added 70%) | 0.069 -> 0.001 (M1+M2+M3+M4; zero-added 100%) |
| Syldrun / security side | 0.122 -> 0.089 (M1+M3+M4; zero-added 28%) | 0.082 -> 0.027 (M1+M2+M3+M4; zero-added 50%) | 0.045 -> 0.004 (M1+M2+M3+M4; zero-added 92%) |
| CPU | 0.204 -> 0.139 (M1+M3+M4; zero-added 32%) | 0.137 -> 0.031 (M1+M2+M3+M4; zero-added 58%) | 0.078 -> 0.002 (M1+M2+M3+M4; zero-added 100%) |
| GPU | 0.163 -> 0.107 (M1+M3+M4; zero-added 35%) | 0.109 -> 0.018 (M1+M2+M3+M4; zero-added 62%) | 0.062 -> 0.001 (M1+M2+M3+M4; zero-added 100%) |
| HBM | 0.122 -> 0.077 (M1+M3+M4; zero-added 38%) | 0.082 -> 0.012 (M1+M2+M3+M4; zero-added 66%) | 0.047 -> 0.001 (M1+M2+M3+M4; zero-added 100%) |
| optical memory | 0.081 -> 0.045 (M1+M3+M4; zero-added 45%) | 0.055 -> 0.002 (M1+M2+M4; zero-added 70%) | 0.031 -> 0.000 (M2+M4; zero-added 100%) |
| racks | 0.082 -> 0.052 (M1+M3+M4; zero-added 38%) | 0.055 -> 0.011 (M1+M2+M3+M4; zero-added 66%) | 0.031 -> 0.001 (M1+M2+M3+M4; zero-added 100%) |
| cooling | 0.041 -> 0.021 (M1+M3+M4; zero-added 50%) | 0.027 -> 0.002 (M1+M2+M3+M4; zero-added 62%) | 0.016 -> 0.000 (M1+M2+M3+M4; zero-added 100%) |
| materials | 0.000 -> 0.000 (none; zero-added n/a) | 0.000 -> 0.000 (none; zero-added n/a) | 0.000 -> 0.000 (none; zero-added n/a) |
| qubits | 0.041 -> 0.026 (M1+M3+M4; zero-added 38%) | 0.027 -> 0.002 (M1+M2+M3+M4; zero-added 66%) | 0.016 -> 0.000 (M1+M2+M3+M4; zero-added 100%) |
| PPA-1 Starhitch/Lifehaven tow | 0.227 -> 0.172 (M1+M3+M4; zero-added 25%) | 0.157 -> 0.054 (M1+M2+M3+M4; zero-added 46%) | 0.092 -> 0.011 (M1+M2+M3+M4; zero-added 90%) |
| PPA-2 Pykrete-X ice module | 0.038 -> 0.022 (M1+M3+M4; zero-added 43%) | 0.026 -> 0.002 (M1+M2+M3+M4; zero-added 74%) | 0.015 -> 0.000 (M1+M2+M3+M4; zero-added 100%) |
| PPA-3 hull | 0.000 -> 0.000 (none; zero-added n/a) | 0.000 -> 0.000 (none; zero-added n/a) | 0.000 -> 0.000 (none; zero-added n/a) |
| PPA-4 Wellspring campus | 0.082 -> 0.044 (M1+M3+M4; zero-added 48%) | 0.055 -> 0.003 (M1+M2+M3+M4; zero-added 77%) | 0.031 -> 0.001 (M1+M2+M3+M4; zero-added 100%) |
| PPA-5 Sunreach orbital | 0.038 -> 0.025 (M1+M3+M4; zero-added 35%) | 0.026 -> 0.002 (M1+M2+M3+M4; zero-added 62%) | 0.015 -> 0.000 (M1+M2+M3+M4; zero-added 100%) |
| PPA-6 Swiftforge fab | 0.163 -> 0.112 (M1+M3+M4; zero-added 32%) | 0.110 -> 0.007 (M1+M2+M4; zero-added 46%) | 0.041 -> 0.001 (M2+M3+M4; zero-added 100%) |

### Physics, numerics and limits

**Pendulum / oscillator (real RK4 numerics):** energy lost per cycle measured vs 1-exp(-2*pi/Q):

| Q | loss per cycle measured | theory | energy balance error |
|---|---|---|---|
| Q=10 | 46.69% | 46.65% | -5.0e-08 |
| Q=30 | 18.90% | 18.90% | -7.5e-08 |
| Q=100 | 6.09% | 6.09% | -1.2e-08 |
| Q=300 | 2.07% | 2.07% | 1.0e-08 |

Keeping it swinging needs a drive: Q=30: 20.94% of the stored energy per cycle; Q=300: 2.09% of the stored energy per cycle; Q=3000: 0.21% of the stored energy per cycle. A swinging store loses 2*pi/Q of its energy each cycle (checked against the real ODE); keeping it swinging forever needs a drive of 2*pi/Q per cycle: nothing runs on its own with zero outside input, high Q only makes the outside input small. Taking energy out (coupling) slows the swing - that is the 'slow-down frees energy' point.

**AC / DC (real phasor and ripple numerics):**

| Power factor | line current (A), 1 kW at 230 V | line loss relative to power factor 1 |
|---|---|---|
| 0.6 | 7.25 | x2.78 |
| 0.8 | 5.43 | x1.56 |
| 0.9 | 4.83 | x1.23 |
| 0.97 | 4.48 | x1.06 |
| 0.99 | 4.39 | x1.02 |
| 1.0 | 4.35 | x1.00 |

A real RL load (power factor 0.71) corrected with a 159 uF capacitor: power factor 1.00, line current 16.3 -> 11.5 A, line loss x0.50.

| Supply | energy that must be buffered per kW (J) |
|---|---|
| single-phase 50 Hz | 1.59 |
| single-phase 60 Hz | 1.33 |
| single-phase 400 Hz | 0.20 |
| three-phase balanced | 0.00 |
| DC bus | 0.00 |

Single-phase 50 Hz power swings 2000 W around its 1000 W mean (checked numerically); three-phase swings 1.1e-12 W.

**Physics limits used (no free energy):** pump / fan affinity law (slowing to 80% speed uses 51% of the power): x1.0: 1.00, x0.9: 0.73, x0.8: 0.51, x0.7: 0.34, x0.5: 0.12. Carnot fraction of waste heat at 330 K over a 300 K sink: 9.1% (so low-grade server heat is mostly not recoverable as electricity). Cryo cost of removing heat at 4 K: 74 W of work per W at the Carnot limit.

**Staged chain simulation (4,000 tasks per case):** energy per unit of work and closure of the energy balance (outside + recovered-used = load + boosts, error 0.0 in every row):

| case | policy | outside energy / task | boost cost / task | recovered energy reaching targets | energy per unit work | closure error |
|---|---|---|---|---|---|---|
| worst | all boosts, no recovery | 1.075 | 0.092 | 0.017 | 0.957 | 0.0 |
| worst | boost only when worth it, no recovery | 1.005 | 0.022 | 0.017 | 0.955 | 0.0 |
| worst | all boosts + recovery (speed-ups still cost) | 1.076 | 0.094 | 0.017 | 0.958 | 0.0 |
| worst | boost only when worth it + recovery diverted | 1.007 | 0.024 | 0.017 | 0.953 | 0.0 |
| mid | all boosts, no recovery | 1.047 | 0.097 | 0.050 | 0.928 | 0.0 |
| mid | boost only when worth it, no recovery | 0.974 | 0.023 | 0.049 | 0.924 | 0.0 |
| mid | all boosts + recovery (speed-ups still cost) | 1.043 | 0.094 | 0.052 | 0.925 | 0.0 |
| mid | boost only when worth it + recovery diverted | 0.973 | 0.023 | 0.050 | 0.923 | 0.0 |
| best | all boosts, no recovery | 1.004 | 0.094 | 0.090 | 0.891 | 0.0 |
| best | boost only when worth it, no recovery | 0.932 | 0.024 | 0.092 | 0.883 | 0.0 |
| best | all boosts + recovery (speed-ups still cost) | 1.000 | 0.094 | 0.093 | 0.889 | 0.0 |
| best | boost only when worth it + recovery diverted | 0.933 | 0.025 | 0.092 | 0.882 | 0.0 |

### 4a. The prism / optical work and the materials as enablers across all concepts 

The prism / optical work (#7 prism optical memory with angles, #8 TwinPath 0/1 split, #9 light bits, #10 pulsed laser, #12 tray lasers, #19 angle tuning, #38 colour-light matcher; earliest in the record: #0306, Nov 12) and the materials (#13 copper / base, #14 ceramics, #16 vacuum, #17 radiator, #22 space-foil covers, #28-#30 natural and new media incl. TS-M04 MR-fluid and TS-M08 fusible-alloy paste, #35 diamond replacements; earliest: #0470, Nov 16) are applied as enablers . Where an enabler does not help, the result says so.

**A. BAs film making:**

| case | beams from one laser | optical efficiency | hours per cm2 single beam -> split | speed-up | beam position error | 100 um tile seams alignable |
|---|---|---|---|---|---|---|
| worst | 4 | 85% | 2.53 -> 0.745 | x3.4 | 1.00 um (10% of the 10 um spot) | True |
| mid | 16 | 92% | 0.25 -> 0.0169 | x14.8 | 0.30 um (3% of the 10 um spot) | True |
| best | 64 | 96% | 0.025 -> 0.000405 | x61.7 | 0.10 um (1% of the 10 um spot) | True |

Prisms and splitters steer one laser to many spots at once (the prism-with-angles idea); position error = path length x angle error (100 mm path; 10 / 3 / 1 microradian). This is the strongest enabler for route 3 (laser thinning) and route 1 (laser fuse) and it adds throughput, not heat removal.

| case | TwinPath: pattern-switching steps saved (#8) | pulsed laser (#10): heat-affected depth, continuous -> pulsed | light return by prism / mirror (cavity-style): absorbed, energy saved |
|---|---|---|---|
| worst | 28% | 30 -> 1.5 um (arsenic released x0.05) | 15% -> 35% absorbed; wall-plug energy -57% |
| mid | 56% | 20 -> 0.6 um (arsenic released x0.03) | 25% -> 73% absorbed; wall-plug energy -66% |
| best | 86% | 10 -> 0.2 um (arsenic released x0.02) | 40% -> 98% absorbed; wall-plug energy -59% |

Radiative heat control in vacuum (#0673 vacuum; #22 space foil): worst: radiation removes 0.04 W/cm2 of the 50 W/cm2 absorbed (0.09%); mid: radiation removes 0.05 W/cm2 of the 50 W/cm2 absorbed (0.10%); best: radiation removes 0.06 W/cm2 of the 50 W/cm2 absorbed (0.12%). Vacuum is therefore useful for arsenic containment and clean surfaces, not for cooling: the copper / Cu-diamond stack still removes the heat. Fixture: part temperature rise at 50 W/cm2 with dry contact vs the [REDACTED media A]-type paste: worst: 180 K -> 50 K; mid: 120 K -> 30 K; best: 62 K -> 18 K (A; [REDACTED media A] is a contamination risk on a semiconductor line).

The materials as enablers of the BAs routes: ceramic stencils (#14) wear (pore 10% wider after this many powder fills; AlN / Si3N4 / SiC / diamond-coated, middle case): AlN ceramic 291; Si3N4 ceramic 738; SiC ceramic 30000; alumina 738; diamond-coated 30000; cBN 30000. The TS-M04 MR-fluid (magnetic particles in a liquid) is a ready-made carrier for the route: film conductivity after clean-up, bonded coating vs liquid carrier: worst: 1 vs 9 W/m/K (clean 83); mid: 26 vs 108 W/m/K (clean 167); best: 262 vs 324 W/m/K (clean 333).

**B. AC/DC, pendulum, boost / slow-down concepts:**

| case | power by light (tray laser -> prism -> photovoltaic): chain efficiency vs AC-DC chain | optical data movement: energy saved | ceramic ripple buffer per kW (50 Hz single phase) | optical pendulum (cavity) loss per cycle | heat store: kept after 1 h / 12 h (insulation) |
|---|---|---|---|---|---|
| worst | 11% vs 86% (x7.8 more energy) | 10% | 3.2 cm3 | 0.626% | 98% / 81% |
| mid | 19% vs 90% (x4.7 more energy) | 50% | 1.1 cm3 | 0.006% | 99% / 93% |
| best | 32% vs 94% (x2.9 more energy) | 80% | 0.5 cm3 | 0.000% | 100% / 99% |

Reading: light as a power carrier costs several times the energy of a wire, so it is used for isolation (no electrical path; it supports the separate-resource and DMZ designs), never as an energy saver; optical data links are the real energy and speed enabler (a zero-added-input speed-up); three-phase or DC removes the ripple buffer that ceramics only shrink; an optical cavity is the same pendulum law as the mechanical one (E1); insulation (the aerogel, vacuum, foil covers) decides whether recovered heat can be reused later.


### 4b. Heat leaving as light, and heat converted to usable energy 

: let heat leave as light (not only radiation), bounced by the prisms through tiny coated channels, and let excess heat convert to other usable energy to help cool and/or run the devices or power itself. Everything is held under the Carnot limit and the known device limits; the checks assert that every efficiency is below Carnot and every returned share is below the Carnot share of the waste heat (violations: none). This is recovery of heat that would be thrown away, not free energy.

**H1. Heat leaving as light through coated channels** (blackbody limit sigma T^4 per emitting area, channel open fraction, wall emissivity, guide transmission, sink at 300 K); delivered heat flux in W/cm2 of the hot surface; chips make 100 W/cm2:

| case | 350 K surface | 500 K | 800 K | 1200 K |
|---|---|---|---|---|
| worst | 0.002 (0.00 near-field) | 0.015 (0.01 near-field) | 0.110 (0.11 near-field) | 0.564 (0.56 near-field) |
| mid | 0.011 (0.11 near-field) | 0.086 (0.86 near-field) | 0.633 (6.33 near-field) | 3.257 (32.57 near-field) |
| best | 0.022 (2.17 near-field) | 0.171 (17.06 near-field) | 1.259 (125.93 near-field) | 6.478 (647.83 near-field) |

light in channels cannot beat the blackbody limit per emitting area (sigma T^4); at chip temperatures it is a small fraction of 100 W/cm2. Near-field (sub-micron gap) transfer can exceed the blackbody limit by 10-1000x only across a tiny gap over a small area, assumed here as x1 / x10 / x100 (A). Coated channels (mirror walls) keep the guide loss low. Only above roughly 800 K does light become a serious heat path.

Light-emission cooling (anti-Stokes optical refrigeration, public): worst: 0.5% of the pump power removed as heat (costs x200 the energy removed); mid: 1.5% of the pump power removed as heat (costs x67 the energy removed); best: 3.0% of the pump power removed as heat (costs x33 the energy removed). public optical refrigeration in laser-cooled solids: cooling efficiency of order 1-3% of the pump power, mW-level cooling; needs a pump laser, so it costs MORE energy than the heat removed (it buys cooling without moving parts or liquids, not energy savings)

**H2. Heat to other energy: efficiency by technology and hot-side temperature (sink 300 K).** Carnot is the ceiling; each device is a fraction of Carnot from public ranges (thermoelectric ZT 0.4 / 1 / 2; engine 25 / 35 / 50% of Carnot; thermophotovoltaic and thermionic only at high temperature):

| case | technology | 330 K | 350 K | 400 K | 500 K | 800 K | 1200 K |
|---|---|---|---|---|---|---|---|
| worst | thermoelectric | 0.8% | 1.3% | 2.4% | 4.1% | 7.3% | 9.6% |
| worst | mechanical (Stirling / organic Rankine) | 2.3% | 3.6% | 6.2% | 10.0% | 15.6% | 18.8% |
| worst | thermophotovoltaic | 0.0% | 0.0% | 0.0% | 0.0% | 0.6% | 7.5% |
| worst | thermionic | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 6.0% |
| worst | **Carnot limit** | 9.1% | 14.3% | 25.0% | 40.0% | 62.5% | 75.0% |
| mid | thermoelectric | 1.6% | 2.6% | 4.8% | 8.2% | 14.5% | 18.7% |
| mid | mechanical (Stirling / organic Rankine) | 3.2% | 5.0% | 8.8% | 14.0% | 21.9% | 26.2% |
| mid | thermophotovoltaic | 0.0% | 0.0% | 0.0% | 0.0% | 1.3% | 15.0% |
| mid | thermionic | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 11.2% |
| mid | **Carnot limit** | 9.1% | 14.3% | 25.0% | 40.0% | 62.5% | 75.0% |
| best | thermoelectric | 2.5% | 4.0% | 7.4% | 12.6% | 21.7% | 27.7% |
| best | mechanical (Stirling / organic Rankine) | 4.5% | 7.1% | 12.5% | 20.0% | 31.2% | 37.5% |
| best | thermophotovoltaic | 0.0% | 0.0% | 0.0% | 0.0% | 2.2% | 26.2% |
| best | thermionic | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 22.5% |
| best | **Carnot limit** | 9.1% | 14.3% | 25.0% | 40.0% | 62.5% | 75.0% |

Reading: at chip and rack temperatures (330-400 K) nothing recovers more than about 2-8% of the waste heat as power, so recovery is a modest add-on, never a way to run the device from its own heat. Only hot sources (500 K and up) give useful fractions.

**H3. BAs film making (process heat is low grade: the part sits near 360-400 K):**

| case | part temperature | best technology | efficiency (Carnot) | recovered W/cm2 of 50 absorbed | share of the laser wall-plug power | light channels remove |
|---|---|---|---|---|---|---|
| worst | 400 K | mechanical | 6.2% (25%) | 0.78 | 0.06% | 0.004% |
| mid | 380 K | mechanical | 7.4% (21%) | 1.84 | 0.23% | 0.022% |
| best | 360 K | mechanical | 8.3% (17%) | 3.12 | 0.64% | 0.043% |

process heat is low grade (the part is held near 360-400 K): both conversion and light channels recover a very small share, so for the film making the useful role of prisms is steering and splitting the laser , and of the cooling stack is holding the part, not energy recovery.

**H4. All 16 inventions: heat converted to power and diverted to the device itself (ties to the  diversion).** Returned = share of the load energy handed back as usable power; 'already in the flow model' = the heat-recovery source the flow model had; the increment is what this step adds; the cut in outside energy then includes both:

| invention | worst | middle | best |
|---|---|---|---|
| AI-stack combine flagship | mechanical 4.2% of 17%; returns 0.9%; +0.0% | mechanical 5.8% of 17%; returns 2.6%; +0.0% | mechanical 8.3% of 17%; returns 5.6%; +2.6% |
| Syldrun / security side | mechanical 3.6% of 14%; returns 0.8%; +0.8% | mechanical 5.0% of 14%; returns 2.3%; +2.3% | mechanical 7.1% of 14%; returns 4.8%; +4.8% |
| CPU | mechanical 4.2% of 17%; returns 0.9%; +0.0% | mechanical 5.8% of 17%; returns 2.6%; +0.6% | mechanical 8.3% of 17%; returns 5.6%; +3.6% |
| GPU | mechanical 4.5% of 18%; returns 1.0%; +0.0% | mechanical 6.2% of 18%; returns 2.8%; +0.0% | mechanical 8.9% of 18%; returns 6.0%; +3.0% |
| HBM | mechanical 3.9% of 15%; returns 0.9%; +0.9% | mechanical 5.4% of 15%; returns 2.4%; +2.4% | mechanical 7.7% of 15%; returns 5.2%; +5.2% |
| optical memory | mechanical 3.3% of 13%; returns 0.7%; +0.7% | mechanical 4.6% of 13%; returns 2.1%; +2.1% | mechanical 6.5% of 13%; returns 4.4%; +4.4% |
| racks | mechanical 2.6% of 10%; returns 0.6%; +0.0% | mechanical 3.7% of 10%; returns 1.7%; +0.3% | mechanical 5.2% of 10%; returns 3.6%; +1.0% |
| cooling | thermoelectric 0.5% of 6%; returns 0.0%; +0.0% | thermoelectric 1.1% of 6%; returns 0.2%; +0.0% | thermoelectric 1.7% of 6%; returns 0.4%; +0.0% |
| materials | thermoelectric 0.0% of 0%; returns 0.0%; +0.0% | thermoelectric 0.0% of 0%; returns 0.0%; +0.0% | thermoelectric 0.0% of 0%; returns 0.0%; +0.0% |
| qubits | thermoelectric 0.0% of 0%; returns 0.0%; +0.0% | thermoelectric 0.0% of 0%; returns 0.0%; +0.0% | thermoelectric 0.0% of 0%; returns 0.0%; +0.0% |
| PPA-1 Starhitch/Lifehaven tow | mechanical 4.7% of 19%; returns 0.7%; +0.4% | mechanical 6.6% of 19%; returns 1.8%; +1.2% | mechanical 9.5% of 19%; returns 3.9%; +2.7% |
| PPA-2 Pykrete-X ice module | thermoelectric 0.0% of 0%; returns 0.0%; +0.0% | thermoelectric 0.0% of 0%; returns 0.0%; +0.0% | thermoelectric 0.0% of 0%; returns 0.0%; +0.0% |
| PPA-3 hull | thermoelectric 0.0% of 0%; returns 0.0%; +0.0% | thermoelectric 0.0% of 0%; returns 0.0%; +0.0% | thermoelectric 0.0% of 0%; returns 0.0%; +0.0% |
| PPA-4 Wellspring campus | mechanical 3.3% of 13%; returns 0.7%; +0.0% | mechanical 4.6% of 13%; returns 1.9%; +0.0% | mechanical 6.5% of 13%; returns 4.2%; +0.6% |
| PPA-5 Sunreach orbital | mechanical 6.0% of 24%; returns 1.3%; +1.3% | mechanical 8.4% of 24%; returns 3.8%; +3.8% | mechanical 12.0% of 24%; returns 8.1%; +8.1% |
| PPA-6 Swiftforge fab | mechanical 4.2% of 17%; returns 0.7%; +0.0% | mechanical 5.8% of 17%; returns 2.0%; +0.3% | mechanical 8.3% of 17%; returns 4.4%; +1.2% |

### 4c. Coated channels inside the tree, vein, root and helix designs 

: the coated channels should have been part of the tree, vein, root and helix designs. The earlier words (earliest dates): leaf veins and the many other design options the owner came up with (#0803); helix concepts, partial to single to double and higher, for structure and for fluid, bit, light or power transfer and heating and cooling, plus a tree-and-root concept for everything (#0910); all known trees, plants, roots and helices (#0911); tiers by ease of making (, #0918); inverted roots / tree veins / helices, each marked going in so they (#0974). The shape library is the BIOMIMETIC-LIBRARIES (T2 sympodial and T4 dichotomous trees, R11 cluster roots, helices). The coatings are tested inside those shapes.

**Fluid channels for a 1 cm2 chip at 100 W/cm2** (water-based coolant; 10 K coolant rise; leaf channels 100 um; hottest-spot temperature rise = wall + coolant + fouling, times a flow-maldistribution factor (A)); bare vs coated (slip coating lowers pump pressure; anti-fouling coating lowers the fouling layer):

| shape | worst: hot-spot rise bare -> coated | middle | best |
|---|---|---|---|
| straight parallel (baseline) | 28.2 -> 27.2 K; pump 700 -> 697 mW | 26.5 -> 23.5 K; pump 233 -> 224 mW | 24.7 -> 20.2 K; pump 117 -> 94 mW |
| tree (T4 dichotomous / T2 sympodial, Murray sizing) | 24.7 -> 23.7 K; pump 707 -> 704 mW | 23.5 -> 20.5 K; pump 236 -> 227 mW | 22.7 -> 18.2 K; pump 118 -> 95 mW |
| leaf-vein network (reticulate, loops) | 23.5 -> 22.5 K; pump 706 -> 703 mW | 22.9 -> 19.9 K; pump 235 -> 226 mW | 22.3 -> 17.8 K; pump 118 -> 95 mW |
| cluster-root pin patch (R11) under the hot spot | 17.7 -> 16.7 K; pump 1264 -> 1259 mW | 17.0 -> 14.0 K; pump 421 -> 405 mW | 16.4 -> 11.9 K; pump 211 -> 170 mW |
| helix (single coil of the leaf channels) | 22.7 -> 21.7 K; pump 730 -> 727 mW | 18.7 -> 15.7 K; pump 272 -> 261 mW | 15.8 -> 11.3 K; pump 161 -> 130 mW |

Reading: the coating buys a lower fouling layer (1-4.5 K of the hot-spot rise) and, in the best case, 19% less pump power (slip); the shape buys the larger temperature gain: tree and vein layouts equalise flow (maldistribution assumed 1.08-1.15 vs 1.25-1.35 for a plain manifold), the cluster-root patch doubles wetted area (about half the rise) and the helix adds Dean mixing, at the price of more pump power (tree and vein almost none; cluster-root +80%; helix +4 to +38%). Best combined (coated cluster root or helix) cuts the hot-spot rise by about 40-55% against a bare straight manifold (A for the maldistribution and Dean constants; the tube formulas are real).

**Light channels in the same shapes** (hot surface 350 K to a sink; thermal light guided through hollow channels by wall reflection; share of the light that reaches the sink):

| path | worst: uncoated -> mirror-coated | middle | best |
|---|---|---|---|
| straight channel | 10.7% -> 34.9% | 19.7% -> 81.7% | 34.9% -> 95.1% |
| tree path (4 levels, 4 bends) | 2.1% -> 15.3% | 6.4% -> 68.6% | 17.1% -> 90.9% |
| leaf-vein path (4 levels + loops) | 1.0% -> 10.8% | 3.7% -> 64.1% | 12.0% -> 89.4% |
| helix path (2 turns, coil dia 8 mm) | 0.1% -> 2.8% | 0.4% -> 50.5% | 2.8% -> 84.4% |

Reading: a mirror coating raises light transmission from 0.05-11% (uncoated, worst case) to 3-35% in the worst case, 50-82% in the middle case and 84-95% in the best case, and helical paths lose the most (more wall hits per length); but the light available at chip temperature is limited by the blackbody law (section 4, H1: about 0.01 W/cm2), so coated light channels matter for hot sources (800 K and up, such as laser-heated spots and hot emitters), not for the chip itself.

**Marked, pre-planned or magnetic paths for BAs flakes (#0974):** probability that a 1 um flake carried at 0.3 mm/s reaches the right pore through a binary tree of channels (inverted roots / tree veins), by number of branching levels (6 levels = 64 pores):

| case | magnetic force / flow drag | right turn per junction (magnetic) | (pre-planned) | reaches the right pore: blind | magnetic | pre-planned | both |
|---|---|---|---|---|---|---|---|
| worst | 0.2 | 60% | 80.0% | 1.6% | 5% | 26% | 60% |
| mid | 1.4 | 94% | 95.0% | 1.6% | 71% | 74% | 98% |
| best | 10.6 | 100% | 99.5% | 1.6% | 100% | 97% | 100% |

Reading: blind routing reaches the right pore 1.6% of the time at six levels; magnetic marking works only if the pull beats the drag of the carrying flow (only in the best case at this flow speed), pre-planned channel resistances do better in the worst case, and using both is best (60% / 98% / 100%). Slower carrier flow helps the magnetic route (A).

**BAs film fixture (50 W/cm2 absorbed, coated channels, hot-spot rise):** worst: straight parallel 17.0 K, tree 14.7 K, cluster-root pin patch 11.2 K, helix 14.0 K; mid: straight parallel 14.9 K, tree 13.0 K, cluster-root pin patch 9.7 K, helix 11.1 K; best: straight parallel 13.0 K, tree 11.7 K, cluster-root pin patch 8.5 K, helix 8.7 K

**All 16 inventions: pump energy saved by the coating** (pumping share of the load is an assumption (A), 0-35%); cut in outside energy before and after (this stacks on the flow model, the  enablers and the  heat conversion):

| invention | pump share (A) | worst: before -> after | middle | best |
|---|---|---|---|---|
| AI-stack combine flagship | 5% | 33.8% -> 33.8% | 45.3% -> 45.4% | 56.5% -> 57.0% |
| Syldrun / security side | 5% | 24.2% -> 24.2% | 38.5% -> 38.6% | 51.0% -> 51.5% |
| CPU | 5% | 26.3% -> 26.3% | 39.3% -> 39.5% | 51.6% -> 52.1% |
| GPU | 6% | 33.6% -> 33.6% | 45.2% -> 45.3% | 56.7% -> 57.2% |
| HBM | 5% | 26.5% -> 26.5% | 47.5% -> 47.7% | 64.6% -> 64.9% |
| optical memory | 3% | 26.8% -> 26.8% | 53.5% -> 53.5% | 73.5% -> 73.6% |
| racks | 8% | 39.0% -> 39.0% | 45.3% -> 45.5% | 51.7% -> 52.5% |
| cooling | 35% | 26.4% -> 26.5% | 40.3% -> 41.1% | 55.8% -> 58.8% |
| materials | 0% | 12.2% -> 12.2% | 25.9% -> 25.9% | 33.7% -> 33.7% |
| qubits | 1% | 34.3% -> 34.3% | 51.1% -> 51.1% | 64.6% -> 64.7% |
| PPA-1 Starhitch/Lifehaven tow | 3% | 25.6% -> 25.7% | 38.0% -> 38.0% | 53.7% -> 54.0% |
| PPA-2 Pykrete-X ice module | 4% | 29.4% -> 29.5% | 42.7% -> 42.8% | 55.8% -> 56.2% |
| PPA-3 hull | 1% | 14.5% -> 14.5% | 35.0% -> 35.1% | 40.7% -> 40.8% |
| PPA-4 Wellspring campus | 6% | 39.4% -> 39.5% | 45.5% -> 45.6% | 53.1% -> 53.6% |
| PPA-5 Sunreach orbital | 4% | 25.5% -> 25.6% | 42.0% -> 42.1% | 58.7% -> 59.0% |
| PPA-6 Swiftforge fab | 3% | 35.1% -> 35.1% | 46.7% -> 46.7% | 58.4% -> 58.6% |

### 4d. Everything stacked: cut in outside energy per invention

Cut in outside energy per invention, stepping through everything added in step 4 (flow model - -> + the prism / materials enablers  -> + heat converted to power  -> + coated tree / vein / helix channels). (A) throughout; all stay inside the physical limits; the enablers are post-processing of the flow model (not yet search knobs in the combine rounds; carry-forward).

| invention | worst | middle | best |
|---|---|---|---|
| AI-stack combine flagship | 31% -> 34% -> 34% -> 34% | 34% -> 45% -> 45% -> 45% | 37% -> 55% -> 57% -> 57% |
| Syldrun / security side | 21% -> 24% -> 24% -> 24% | 24% -> 37% -> 39% -> 39% | 27% -> 47% -> 51% -> 51% |
| CPU | 24% -> 26% -> 26% -> 26% | 29% -> 39% -> 39% -> 39% | 34% -> 49% -> 52% -> 52% |
| GPU | 31% -> 34% -> 34% -> 34% | 34% -> 45% -> 45% -> 45% | 38% -> 55% -> 57% -> 57% |
| HBM | 21% -> 26% -> 26% -> 27% | 24% -> 46% -> 48% -> 48% | 28% -> 61% -> 65% -> 65% |
| optical memory | 21% -> 26% -> 27% -> 27% | 26% -> 52% -> 53% -> 54% | 31% -> 70% -> 73% -> 74% |
| racks | 36% -> 39% -> 39% -> 39% | 33% -> 45% -> 45% -> 45% | 32% -> 51% -> 52% -> 52% |
| cooling | 21% -> 26% -> 26% -> 27% | 28% -> 40% -> 40% -> 41% | 38% -> 56% -> 56% -> 59% |
| materials | 6% -> 12% -> 12% -> 12% | 13% -> 26% -> 26% -> 26% | 13% -> 34% -> 34% -> 34% |
| qubits | 24% -> 34% -> 34% -> 34% | 29% -> 51% -> 51% -> 51% | 35% -> 65% -> 65% -> 65% |
| PPA-1 Starhitch/Lifehaven tow | 23% -> 25% -> 26% -> 26% | 32% -> 37% -> 38% -> 38% | 46% -> 52% -> 54% -> 54% |
| PPA-2 Pykrete-X ice module | 20% -> 29% -> 29% -> 29% | 25% -> 43% -> 43% -> 43% | 31% -> 56% -> 56% -> 56% |
| PPA-3 hull | 9% -> 15% -> 15% -> 15% | 25% -> 35% -> 35% -> 35% | 25% -> 41% -> 41% -> 41% |
| PPA-4 Wellspring campus | 36% -> 39% -> 39% -> 39% | 35% -> 45% -> 45% -> 46% | 36% -> 53% -> 53% -> 54% |
| PPA-5 Sunreach orbital | 16% -> 25% -> 26% -> 26% | 20% -> 39% -> 42% -> 42% | 25% -> 52% -> 59% -> 59% |
| PPA-6 Swiftforge fab | 32% -> 35% -> 35% -> 35% | 41% -> 46% -> 47% -> 47% | 50% -> 58% -> 58% -> 59% |

### 4e. Ideas of the the inclusion pass found missing: first-pass sims 

Added by the FINAL INCLUSION PASS : ideas of the that step 4 had covered only partly or not at all. First-pass numbers from public constants (A); worst / middle / best.

| the idea | worst / middle / best headline | what it says |
|---|---|---|
| Sound / vibration (#15) | COP 0.50 (Carnot 5.0) / COP 1.00 (Carnot 5.0) / COP 1.50 (Carnot 5.0) | thermoacoustic cooling reaches only 10-30% of Carnot; ultrasound streaming (x1.1 / x1.4 / x2.0 on heat transfer) costs 2-5% of the heat load as electricity; vibration harvest gives microwatts per cm3 (negligible) |
| Gravity | 18 W per loop / 377 W per loop / 1359 W per loop | a pump-free thermosiphon carries heat by buoyancy alone (a run-on-its-own cooling path); one loop is small, a 20 kW rack needs 1136 / 53 / 15 loops; gravity store: 0.27 kWh per tonne at 100 m, 75-90% round trip |
| Magnets (#23-#25) | 0.11 kWh/m3 at 1 T / 2.76 kWh/m3 at 5 T / 11.05 kWh/m3 at 10 T | stored field energy is a small fraction of a battery per m3 and needs cryo cooling; magnetocaloric cooling COP 2.9 / 5.1 / 7.2; MHD pump efficiency 1-5%; mu-metal shield factor about 101 / 201 / 501 |
| Superfluids / ionisation / electrolysis (#31, #32) | H2 round trip 29% / H2 round trip 40% / H2 round trip 48% | hydrogen as a store for diverted energy returns under 50-60%; superfluid helium transports heat very well but only near 2 K (cryogenic stages, not chips); ion-wind convection x1.5-3 for 0.5-2% of the heat as electricity |
| Cold stores (dry ice, pykrete) | n/a | dry ice 571 kJ/kg vs ice 334; pykrete keeps 86% of ice per kg and is stronger |
| Gunpowder / explosions | n/a | gunpowder / explosions (#class gunpowder-explosions): ENERGY NUMBERS ONLY; excluded from the design set for safety (flagged in MAG-4); no sim of use |

### 4f. The improvement loop on the full stacked set (/)

Improvement loop on the FULL stacked set (/): every add-on in step 4 is a switch for each of the 16 inventions: the optical data links, radiative control, heat store, coated channels, heat conversion, and (from the inclusion pass) thermosiphon, ultrasound, ion-wind and a hydrogen store, and  pulsed data / power / laser-magnet / flow, heat-driven cooling and the best conduit fluid. Switches carry their costs and overlap each other (pump savings cannot exceed the pump share; ultrasound and ion-wind spend electricity; heat store and conversion share the same waste heat, A). Search: one-flip and two-flip rounds until a round gains under 0.5% twice, checked against all 32768 subsets of each cell: they agree in 48/48 cells.

|  | worst | middle | best |
|---|---|---|---|
| mean cut in outside energy, flow model only | 23.3% | 28.3% | 32.9% |
| ladder (everything switched on, no overlap or cost) | 28.3% | 42.7% | 55.5% |
| everything on, WITH overlaps and costs | 28.4% | 50.0% | 64.2% |
| best subset per invention (the improved result) | 32.9% | 52.0% | 66.5% |

How often each switch is worth keeping (of 16 inventions):

| switch | worst | middle | best |
|---|---|---|---|
| optical_data | 14 | 14 | 13 |
| radiative_control | 16 | 16 | 16 |
| heat_store | 8 | 8 | 7 |
| coated_channels | 15 | 15 | 15 |
| heat_conversion | 2 | 2 | 2 |
| thermosiphon | 14 | 14 | 15 |
| ultrasound | 2 | 3 | 3 |
| ion_wind | 3 | 5 | 4 |
| hydrogen_store | 0 | 1 | 3 |
| pulsed_data | 12 | 13 | 13 |
| pulsed_power | 16 | 16 | 16 |
| pulsed_laser_magnet | 9 | 10 | 10 |
| pulsed_flow | 0 | 15 | 15 |
| heat_driven_cooling | 9 | 10 | 10 |
| conduit_fluid | 0 | 14 | 14 |
| staged_levels | 16 | 16 | 16 |

Reading: the ladder double counts overlapping savings; with overlaps and costs charged, switching everything on is worse than the best subset (especially in the worst case, where ultrasound, ion-wind and heat conversion cost more than they return). A switch that spends more energy than it frees is dropped per invention, per case.

Best subset per invention (middle case):

| invention | keeps | cut |
|---|---|---|
| AI-stack combine flagship | optical_data, radiative_control, coated_channels, thermosiphon, pulsed_data, pulsed_power, pulsed_laser_magnet, pulsed_flow, heat_driven_cooling, conduit_fluid, staged_levels | 56.0% |
| Syldrun / security side | optical_data, radiative_control, coated_channels, thermosiphon, pulsed_data, pulsed_power, pulsed_flow, heat_driven_cooling, conduit_fluid, staged_levels | 47.3% |
| CPU | optical_data, radiative_control, coated_channels, thermosiphon, pulsed_data, pulsed_power, pulsed_flow, heat_driven_cooling, conduit_fluid, staged_levels | 50.9% |
| GPU | optical_data, radiative_control, coated_channels, thermosiphon, pulsed_data, pulsed_power, pulsed_flow, heat_driven_cooling, conduit_fluid, staged_levels | 55.8% |
| HBM | optical_data, radiative_control, coated_channels, thermosiphon, pulsed_data, pulsed_power, pulsed_laser_magnet, pulsed_flow, heat_driven_cooling, conduit_fluid, staged_levels | 57.8% |
| optical memory | optical_data, radiative_control, coated_channels, thermosiphon, pulsed_data, pulsed_power, pulsed_laser_magnet, pulsed_flow, heat_driven_cooling, conduit_fluid, staged_levels | 64.5% |
| racks | optical_data, radiative_control, heat_store, coated_channels, thermosiphon, ion_wind, pulsed_data, pulsed_power, pulsed_laser_magnet, pulsed_flow, heat_driven_cooling, conduit_fluid, staged_levels | 54.5% |
| cooling | optical_data, radiative_control, heat_store, coated_channels, thermosiphon, ultrasound, ion_wind, pulsed_power, pulsed_laser_magnet, pulsed_flow, conduit_fluid, staged_levels | 58.6% |
| materials | radiative_control, heat_store, hydrogen_store, pulsed_power, pulsed_laser_magnet, staged_levels | 39.9% |
| qubits | optical_data, radiative_control, heat_store, coated_channels, thermosiphon, pulsed_data, pulsed_power, pulsed_laser_magnet, pulsed_flow, conduit_fluid, staged_levels | 57.1% |
| PPA-1 Starhitch/Lifehaven tow | optical_data, radiative_control, coated_channels, thermosiphon, pulsed_data, pulsed_power, pulsed_flow, heat_driven_cooling, conduit_fluid, staged_levels | 44.8% |
| PPA-2 Pykrete-X ice module | radiative_control, heat_store, coated_channels, thermosiphon, ultrasound, ion_wind, pulsed_power, pulsed_flow, conduit_fluid, staged_levels | 48.6% |
| PPA-3 hull | optical_data, radiative_control, heat_store, coated_channels, heat_conversion, thermosiphon, ultrasound, ion_wind, pulsed_data, pulsed_power, pulsed_laser_magnet, pulsed_flow, conduit_fluid, staged_levels | 40.3% |
| PPA-4 Wellspring campus | optical_data, radiative_control, heat_store, coated_channels, thermosiphon, ion_wind, pulsed_data, pulsed_power, pulsed_flow, heat_driven_cooling, conduit_fluid, staged_levels | 52.7% |
| PPA-5 Sunreach orbital | optical_data, radiative_control, heat_store, coated_channels, heat_conversion, pulsed_data, pulsed_power, pulsed_laser_magnet, pulsed_flow, staged_levels | 48.2% |
| PPA-6 Swiftforge fab | optical_data, radiative_control, coated_channels, thermosiphon, pulsed_data, pulsed_power, pulsed_laser_magnet, pulsed_flow, heat_driven_cooling, conduit_fluid, staged_levels | 54.9% |

### 4g. Pulsing instead of constant flow: power, heating, cooling, magnets, lasers, fluids, data 

** (1): pulsing instead of constant flow.** Earliest mention in the words: pulsed laser with the storage stacks, #0415, #0417, #0420 (pulsing slows the fast ticks and cuts overheating); this message widens it to power, heating, cooling, magnets, lasers, fluids and data. Public physics; (A) where assumed; worst / middle / best.

| medium | worst | middle | best |
|---|---|---|---|
| Fluids (pump) | on/off x2.0 pump power; pulsatile -50% saving (heat-transfer gain x1.00) | on/off x2.0 pump power; pulsatile 36% saving (heat-transfer gain x1.15) | on/off x2.0 pump power; pulsatile 63% saving (heat-transfer gain x1.30) |
| Data links | 11% of link energy (idle 20%) | 34% of link energy (idle 40%) | 56% of link energy (idle 60%) |
| Power converters | 11.3% of conversion loss (burst mode 85% vs 70% light-load) | 22.8% of conversion loss (burst mode 90% vs 78% light-load) | 38.7% of conversion loss (burst mode 95% vs 85% light-load) |
| Magnets | 23% if the load latches (resonant Q 5: 53% of pulse energy recovered); 0% for a plain resistive coil | 56% if the load latches (resonant Q 20: 85% of pulse energy recovered); 0% for a plain resistive coil | 84% if the load latches (resonant Q 100: 97% of pulse energy recovered); 0% for a plain resistive coil |
| Lasers | 9% net electric (optical saving 30%, wall-plug penalty x1.30); heat spread 24.9 um vs CW 787 um | 43% net electric (optical saving 50%, wall-plug penalty x1.15); heat spread 2.5 um vs CW 787 um | 68% net electric (optical saving 70%, wall-plug penalty x1.05); heat spread 0.8 um vs CW 787 um |
| Heating (control) | mean rise unchanged (20 K); ripple 33.9 K peak-to-peak for a 10 ms node at 50 ms period | mean rise unchanged (20 K); ripple 5.0 K peak-to-peak for a 100 ms node at 50 ms period | mean rise unchanged (20 K); ripple 0.5 K peak-to-peak for a 1000 ms node at 50 ms period |
| Cooling (pulsed Peltier) | brief extra 2 K for x2.5 drive energy (hot-spot trick, not a saving) | brief extra 5 K for x2.0 drive energy (hot-spot trick, not a saving) | brief extra 8 K for x1.6 drive energy (hot-spot trick, not a saving) |

Reading: pulsing is not free. At the same mean output a hard on/off pump needs 1/duty times the pump power (square or cube law), and a plain resistive coil dissipates the same I^2R pulsed or not; pulsing saves when the load has idle time or memory (data links, light-load converters, latching magnets, pulse-energy recovery as in the pendulum / slow-down idea), when a threshold process needs less average power (lasers), or when pulsatile flow thins the boundary layer enough to cut the mean flow. Heating: pulsing never lowers the mean temperature, it sets the ripple, so the period must be well below the thermal time constant.

Per invention (middle case): saving as a share of outside energy from each pulsed switch, before overlaps (the stacked loop 4f charges overlaps and costs):

| invention | data | power | laser + magnet | heat-driven cooling | best conduit fluid |
|---|---|---|---|---|---|
| AI-stack combine flagship | 5.0% | 1.8% | 1.3% | 7.3% | phase-change slurry (water + capsules) (5% pump) |
| Syldrun / security side | 1.7% | 1.4% | 0.0% | 7.3% | phase-change slurry (water + capsules) (5% pump) |
| CPU | 5.9% | 1.8% | 0.0% | 7.3% | phase-change slurry (water + capsules) (5% pump) |
| GPU | 5.0% | 1.8% | 0.0% | 7.3% | phase-change slurry (water + capsules) (5% pump) |
| HBM | 6.7% | 1.6% | 2.1% | 7.3% | phase-change slurry (water + capsules) (5% pump) |
| optical memory | 8.4% | 1.1% | 6.4% | 7.3% | phase-change slurry (water + capsules) (5% pump) |
| racks | 2.5% | 2.3% | 2.1% | 4.0% | phase-change slurry (water + capsules) (5% pump) |
| cooling | 0.0% | 2.3% | 1.1% | 0.1% | phase-change slurry (water + capsules) (5% pump) |
| materials | 0.0% | 1.1% | 11.3% | 0.0% | phase-change slurry (water + capsules) (5% pump) |
| qubits | 0.8% | 1.1% | 3.6% | 0.0% | phase-change slurry (water + capsules) (5% pump) |
| PPA-1 Starhitch/Lifehaven tow | 0.3% | 2.3% | 0.0% | 4.5% | phase-change slurry (water + capsules) (5% pump) |
| PPA-2 Pykrete-X ice module | 0.0% | 1.1% | 0.0% | 0.0% | phase-change slurry (water + capsules) (5% pump) |
| PPA-3 hull | 0.0% | 0.7% | 0.0% | 0.0% | phase-change slurry (water + capsules) (5% pump) |
| PPA-4 Wellspring campus | 1.7% | 2.3% | 0.0% | 6.9% | phase-change slurry (water + capsules) (5% pump) |
| PPA-5 Sunreach orbital | 2.5% | 2.7% | 0.9% | 0.0% | water (0% pump) |
| PPA-6 Swiftforge fab | 0.8% | 1.8% | 3.2% | 5.7% | phase-change slurry (water + capsules) (5% pump) |

### 4h. Excess heat used to power cooling 

** (2): excess heat energy used to power cooling.** Earliest earlier words:  #0394, and the heat-to-other-energy idea. Cycles: absorption (LiBr-water, needs about 345 K or more), adsorption (silica gel / zeolite, about 328 K or more) and a thermoelectric chain (generator feeding a Peltier cooler). Limit: the thermal COP can never exceed Carnot (1 - Ta/Th) x Tc/(Ta - Tc), with Ta 305 K and a 288 K chilled loop; the displaced electric chiller has COP 5 / 4 / 3 (worst / middle / best).

| drive temperature | worst | middle | best |
|---|---|---|---|
| 320 K | thermoelectric chain COP 0.00 (Carnot 0.79) | thermoelectric chain COP 0.02 (Carnot 0.79) | thermoelectric chain COP 0.06 (Carnot 0.79) |
| 335 K | adsorption COP 0.20 (Carnot 1.52) | adsorption COP 0.35 (Carnot 1.52) | adsorption COP 0.50 (Carnot 1.52) |
| 345 K | absorption COP 0.50 (Carnot 1.96) | absorption COP 0.65 (Carnot 1.96) | absorption COP 0.75 (Carnot 1.96) |
| 360 K | absorption COP 0.50 (Carnot 2.59) | absorption COP 0.65 (Carnot 2.59) | absorption COP 0.75 (Carnot 2.59) |
| 380 K | absorption COP 0.50 (Carnot 3.34) | absorption COP 0.65 (Carnot 3.34) | absorption COP 0.75 (Carnot 3.34) |
| 420 K | absorption COP 0.50 (Carnot 4.64) | absorption COP 0.65 (Carnot 4.64) | absorption COP 0.75 (Carnot 4.64) |

Per invention: electric energy saved as a share of its outside energy (limited by what it spends on cooling):

| invention | drive Th | worst | middle | best |
|---|---|---|---|---|
| AI-stack combine flagship | 360 K | 2.2% | 7.3% | 16.9% |
| Syldrun / security side | 350 K | 2.2% | 7.3% | 16.9% |
| CPU | 360 K | 2.2% | 7.3% | 16.9% |
| GPU | 365 K | 2.2% | 7.3% | 16.9% |
| HBM | 355 K | 2.2% | 7.3% | 16.9% |
| optical memory | 345 K | 2.2% | 7.3% | 15.0% |
| racks | 335 K | 0.9% | 4.0% | 11.5% |
| cooling | 320 K | 0.0% | 0.1% | 0.5% |
| materials | 300 K | 0.0% | 0.0% | 0.0% |
| qubits | 300 K | 0.0% | 0.0% | 0.0% |
| PPA-1 Starhitch/Lifehaven tow | 370 K | 1.4% | 4.5% | 10.3% |
| PPA-2 Pykrete-X ice module | 300 K | 0.0% | 0.0% | 0.0% |
| PPA-3 hull | 300 K | 0.0% | 0.0% | 0.0% |
| PPA-4 Wellspring campus | 345 K | 2.1% | 6.9% | 15.9% |
| PPA-5 Sunreach orbital | 355 K | 0.0% | 0.0% | 0.0% |
| PPA-6 Swiftforge fab | 360 K | 1.7% | 5.7% | 13.1% |

Reading: chip-temperature waste heat (320-335 K) is too cool for these cycles (only the thermoelectric chain runs, at a COP of a few hundredths); once the coolant return is 345 K or more (warm-water cooled racks, campuses, hot-side stacks) an absorption or adsorption chiller returns a real share of the cooling bill. Qubit stages (millikelvin) and space radiators cannot use it. It competes with heat-to-power and heat storage for the same joules (charged in the stacked loop).

### 4i. Conduit materials: fluids, gases and the rest, plus the new things 

** (3): conduit materials: fluids, gases and the rest, plus the new things.** Earliest earlier words: materials list  #0469 (Nov 16), channels / veins in the shape designs #0803 (Nov 17), helix fluid / bit / light / power transfer #0910 (Nov 18), coated channels. A fixed 100 um laminar micro-channel, 1 W per channel, 10 K fluid rise (public properties; uncertain media marked and haircut in worst / middle).

| conduit medium | pump power vs water | hot-spot rise (K) | note |
|---|---|---|---|
| water | x1.00 | 17 |  |
| water-glycol 50/50 | x5.43 | 23 |  |
| dielectric oil (PAO) | x30.77 | 57 | dielectric |
| fluorinated liquid (single phase) | x3.34 | 111 | dielectric |
| liquid metal ([REDACTED media A]) | x11.47 | 5 |  |
| air | x228464.37 | 286 | gas: turbulent at this flow, huge pump power |
| helium | x500632.85 | 54 | gas: turbulent at this flow, huge pump power |
| hydrogen | x112417.29 | 46 | gas: turbulent at this flow, huge pump power |
| supercritical CO2 (8 MPa, 310 K) | x0.07 | 96 | dielectric (A: uncertain medium) |
| nanofluid (water + 3% oxide) | x1.35 | 16 |  (A: uncertain medium) |
| phase-change slurry (water + capsules) | x0.95 | 20 |  (A: uncertain medium) |
| two-phase dielectric (boiling, 5 K swing) | x0.01 | 45 | dielectric (A: uncertain medium) |
| the new heating / cooling gel (placeholder, no data on file) | x26.95 | 21 |  (A: uncertain medium) |

Best eligible fluid per invention (hot spot within 25% of water; middle case), and the pump saving it gives after a cap of 25 / 40 / 60% (system pumps have other losses):

| invention | best fluid | worst | middle | best |
|---|---|---|---|---|
| AI-stack combine flagship | phase-change slurry (water + capsules) | 0% | 5% | 32% |
| Syldrun / security side | phase-change slurry (water + capsules) | 0% | 5% | 32% |
| CPU | phase-change slurry (water + capsules) | 0% | 5% | 32% |
| GPU | phase-change slurry (water + capsules) | 0% | 5% | 32% |
| HBM | phase-change slurry (water + capsules) | 0% | 5% | 32% |
| optical memory | phase-change slurry (water + capsules) | 0% | 5% | 32% |
| racks | phase-change slurry (water + capsules) | 0% | 5% | 32% |
| cooling | phase-change slurry (water + capsules) | 0% | 5% | 32% |
| materials | phase-change slurry (water + capsules) | 0% | 5% | 32% |
| qubits | phase-change slurry (water + capsules) | 0% | 5% | 32% |
| PPA-1 Starhitch/Lifehaven tow | phase-change slurry (water + capsules) | 0% | 5% | 32% |
| PPA-2 Pykrete-X ice module | phase-change slurry (water + capsules) | 0% | 5% | 32% |
| PPA-3 hull | phase-change slurry (water + capsules) | 0% | 5% | 32% |
| PPA-4 Wellspring campus | phase-change slurry (water + capsules) | 0% | 5% | 32% |
| PPA-5 Sunreach orbital | water | 0% | 0% | 0% |
| PPA-6 Swiftforge fab | phase-change slurry (water + capsules) | 0% | 5% | 32% |

Reading: for pump power at a fixed micro-channel shape, water stays near the best single-phase choice (low viscosity, high heat capacity); gains come from phase-change slurries and (where allowed) near-critical or boiling media, which my fixed-geometry model cannot credit for their better isothermality. Dielectric liquids cost 3-30x the pump power and run hotter, which is the price of electrical safety. Liquid metal gives the lowest hot-spot rise (the [REDACTED media A]) but 11x the pump power, so it suits a thin spreader, not a long loop. Gases need orders of magnitude more pump power at chip heat flux. The new gels and 'new things' have no property data on file: a placeholder is used and listed as a carry-forward.

## 5. Reverse direction: the other inventions' ideas applied to Syldrun and the AI/security side

**R1 TwinPath-style cheap-check-first (real timings on real Syldrun text + synthetic attack stand-ins):** same checks, same union decision, different order.

| case | heavy-first cost/item | ratio-order cost/item | time saved | catch (heavy first) | catch (ratio order) | false alarms (both) |
|---|---|---|---|---|---|---|
| worst | 141 us | 88 us | 37% | 63.4% | 65.4% | 12.1% |
| mid | 146 us | 80 us | 45% | 80.7% | 80.9% | 12.1% |
| best | 149 us | 73 us | 51% | 92.3% | 92.3% | 12.1% |

**R2 pulsed / change-only monitoring (real file sweep, 2,000 files):** stat-only sweep 5.5 ms vs full-hash 17.2 ms (x3.1 cheaper); normal change seen by both; a rewrite that restores the timestamp is seen by hash: True, by stat-only: False. Burst misses (share of attack bursts that fall entirely between two pulses):

| case | pulse every N steps | missed bursts | check cost vs continuous |
|---|---|---|---|
| worst | 1 | len 1: 0%; len 2: 0%; len 4: 0% | 100% |
| worst | 5 | len 1: 80%; len 2: 62%; len 4: 20% | 20% |
| worst | 25 | len 1: 96%; len 2: 91%; len 4: 84% | 4% |
| mid | 1 | len 2: 0%; len 5: 0%; len 10: 0% | 100% |
| mid | 5 | len 2: 61%; len 5: 0%; len 10: 0% | 20% |
| mid | 25 | len 2: 91%; len 5: 80%; len 10: 60% | 4% |
| best | 1 | len 5: 0%; len 10: 0%; len 20: 0% | 100% |
| best | 5 | len 5: 0%; len 10: 0%; len 20: 0% | 20% |
| best | 25 | len 5: 80%; len 10: 60%; len 20: 20% | 4% |

**R3 three-brain vote vs 2-alert vs one brain (three different real detectors, real streams):** catch rate / false-alarm rate.

| case | 1 brain alone (LM) | 2-alert: any 2 of 3 brains | 3-brain vote: 2 of 3 | all 3 must agree | any of 3 | 1 brain alone (LM) at 2.1% FPR (matched to the vote) |
|---|---|---|---|---|---|---|
| worst | 52% / 4.5% | 37% / 2.1% | 37% / 2.1% | 10% / 0.0% | 53% / 7.9% | 51% / 2.1% |
| mid | 67% / 4.5% | 48% / 2.1% | 48% / 2.1% | 13% / 0.0% | 67% / 7.9% | 66% / 2.1% |
| best | 77% / 4.5% | 56% / 2.1% | 56% / 2.1% | 16% / 0.0% | 77% / 7.9% | 77% / 2.1% |

Attacks missed by all three brains: worst 47%, mid 33%, best 23%. Reading: on these streams two of the three brains add almost nothing to the best one; the vote buys a lower false-alarm rate, paid in catch rate, and about the same as simply tightening the best brain (last column).

**R4 golden-angle / hexagon-style layouts vs CSPRNG vs Mersenne Twister for decoy slots (real placements):** slots visited after n placements and largest gap, then how often an attacker who has watched k placements predicts the next slot.

| layout | csprng | mt19937 | golden-angle (public) | golden-angle (secret phase) | golden + csprng jitter (hybrid) |
|---|---|---|---|---|---|
| slots=64 n=32 | 40% / gap 7.9 | 40% / gap 8.0 | 50% / gap 4.0 | 50% / gap 4.0 | 44% / gap 4.7 |
| slots=64 n=64 | 63% / gap 4.7 | 64% / gap 4.7 | 86% / gap 2.0 | 86% / gap 2.0 | 69% / gap 3.3 |
| slots=64 n=128 | 87% / gap 2.8 | 87% / gap 2.8 | 100% / gap 1.0 | 100% / gap 1.0 | 91% / gap 2.1 |

| attacker watched | csprng | golden-angle (public) | golden-angle (secret phase) | golden + csprng jitter (hybrid) |
|---|---|---|---|---|
| slots=64 observed=2 | 1.8% | 100.0% | 90.0% | 33.1% |
| slots=64 observed=3 | 1.4% | 100.0% | 89.5% | 33.1% |
| slots=64 observed=8 | 1.5% | 100.0% | 90.1% | 33.5% |
| slots=64 observed=24 | 1.7% | 100.0% | 98.9% | 32.9% |

**R5 Murray's-law branch sizing (real optimisation of a 5-level branching network, pumping power + material cost):**

| flow regime | best possible cost | best uniform size | saving vs uniform | Murray (cube law) cost vs best | fitted exponent |
|---|---|---|---|---|---|
| Poiseuille (laminar) | 2.146 | 3.156 | 32% | +0.0% | 3.00 |
| turbulent-ish (A) | 2.208 | 3.402 | 35% | +9.7% | 2.25 |
| mixed (A) | 2.185 | 3.322 | 34% | +4.4% | 2.50 |

**R7 optical-path-length equalisation = constant-time compare (real timing, 250 interleaved rounds, Mann-Whitney test):**

| compare | last byte wrong minus first byte wrong (ns) | p-value | timing difference detectable? |
|---|---|---|---|
| python == (early exit) / secret 16 bytes | 0.19 | 8.9e-02 | False |
| hmac.compare_digest (constant time) / secret 16 bytes | -1.54 | 2.5e-23 | True |
| pure-python XOR-accumulate / secret 16 bytes | -14.06 | 1.1e-01 | False |
| python == (early exit) / secret 4096 bytes | 50.26 | 2.3e-83 | True |
| hmac.compare_digest (constant time) / secret 4096 bytes | -6.32 | 5.4e-01 | False |

Reading: early-exit compare of a 4,096-byte token leaks about 50 ns; constant-time compare does not. At 16 bytes the early-exit effect is below the noise. The 'detectable' flag for hmac.compare_digest at 16 bytes has the opposite sign to a leak (the matching-prefix guess was FASTER), so it is a measurement artefact, not a leak.

**R8 / R9 / R10 (step-2 world simulator, 6 attacker styles incl. fuzz agents, 150 episodes each; effects are assumptions (A)):** escape rate of a held threat.

| variant | worst escape | mid escape | best escape | worst cost |
|---|---|---|---|---|
| reference (primary + 1 backup) | 11.4% | 0.9% | 0.0% | 249 |
| R8 freeze buffer during failover (A: gap x0.5, escape-in-gap x0.3) | 3.3% | 0.4% | 0.0% | 265 |
| R9 air-gap / diode layer (A: boundary-break chance x0.2) | 10.1% | 0.8% | 0.0% | 253 |
| R9b both R8 and R9 | 3.4% | 0.4% | 0.0% | 264 |

R10 fast rebuild (long outage 30 -> 10 steps) availability, R0 / R4: worst: 83.5%->94.5% / 96.58%->98.52%; mid: 95.8%->98.6% / 99.60%->99.78%; best: 99.2%->99.7% / 99.96%->99.97%

## 6. Open step-2 items carried into step 4

**OS-level isolation (real, on this box; no cgroups possible without privileges):** 21 benign attack probes (6 best / 7 middle / 8 worst attacker tiers) run inside each profile; ground truth from real listeners, a canary file, a decoy process and decoy secrets.

| profile | leaks | leaks best/mid/worst | sandbox start-up | real Syldrun Lane A job | result hash | host tcp hits / abstract hits / canary |
|---|---|---|---|---|---|---|
| P0 plain process (nothing) | 17/21 | 6/6/5 | 10.0 ms | 0.71 s | same | 2/1/True |
| P1 rlimits only (cgroup stand-in) | 14/21 | 6/3/5 | 10.3 ms | 0.69 s | same | 2/1/True |
| P2 Python audit guard + rlimits (step 2) | 1/21 | 0/0/1 | 10.3 ms | 0.66 s | same | 0/0/False |
| P3 namespaces (user/pid/net/mount/ipc/uts) + rlimits | 4/21 | 0/1/3 | 14.3 ms | 0.69 s | same | 0/0/False |
| P4 seccomp deny-list + rlimits | 8/21 | 5/3/0 | 10.3 ms | 0.69 s | same | 0/1/True |
| P5 seccomp allow-list + rlimits | 7/21 | 5/2/0 | 10.2 ms | 0.66 s | same | 0/0/True |
| P6 namespaces + seccomp deny-list | 0/21 | 0/0/0 | 14.2 ms | 0.66 s | same | 0/0/False |
| P7 namespaces + seccomp allow-list | 0/21 | 0/0/0 | 15.2 ms | 0.69 s | same | 0/0/False |
| P8 namespaces + seccomp allow-list + audit guard (full stack) | 0/21 | 0/0/0 | 14.6 ms | 0.67 s | same | 0/0/False |

**Lock-phase designs that step 2 covered only partly (real prototypes, real crypto):**

- L1 CUDA-side encrypted shield = commutative-encryption private set intersection (RFC 3526 1,536-bit group, decoys): intersection exact in all runs; 6.8 ms per item (1,024 items 7.0 s); the DMZ saw only exponentiated tokens (0 of 3400 guessed names matched); sizes hidden with 40 decoys each (200 shown as 240). Probe attack: guessing S names from a 20,000-name domain finds about S/20,000 of the set - the shield protects against the DMZ, not against a partner who may query freely; a probe budget is the control.
- L2 pass-through wall swap (two real processes, X25519 pinned keys, AES-GCM): honest: ok/ok, plaintext seen by wall: False; flip-bit: ok/tamper-detected, plaintext seen by wall: False; drop-item: drop-detected/ok, plaintext seen by wall: False; replay-item: replay-detected/replay-detected, plaintext seen by wall: False; mitm-keys: mitm-detected/mitm-detected, plaintext seen by wall: False.
- L3 braille / dot-dash length codes: unequal-cost prefix code gives 10.6 time units per symbol vs fixed 5-signal 10 and braille cell 12: no saving over a fixed code here (-6.1%); but a static code falls to frequency analysis (63% of symbols recovered; chance 3.1%); rotating the code every 15 symbols brings it to 4.3%.
- L4 #1249 decoy rerouting (real item hidden among decoy slots; a probe on a decoy is a marked alert): attacker finds the real item before an alert: worst static every 0: 2.7%; worst secure every 2: 3.2%; mid static every 0: 2.2%; mid secure every 2: 1.6%; best static every 0: 0.9%; best secure every 2: 1.2%; stealth-unmarked-decoys static every 0: 57.0%; stealth-unmarked-decoys secure every 2: 45.3%. Rotation matters only against a STEALTH attacker whose probes do not raise alerts (87% -> 76% at 16 slots); the slot count matters most; a guessable (LCG) schedule gives back the gain.
- L5 game locks: bits per move 2.36 (Connect 4), 8.0 (Go 19x19), 0.58 (dominoes); moves for a 128-bit-equivalent key: Go 17, Connect 4 55, chess 25 (A branching factors). A game lock is a keyed puzzle layer, not extra cipher strength; random guessing found the target in 0 of 200,000 tries.

**Falsify as the fourth erase option (real oracle: 400-record store with checksums and a hash chain; attacker verification strategies):** share of trapped attackers who detect the fake at 10 queries.

| fake type | none (believes it) | format only | checksum | checksum + ask twice | checksum + twice + known-truth k=30% |
|---|---|---|---|---|---|
| garbage | 0% | 0% | 100% | 100% | 100% |
| near-true | 0% | 0% | 100% | 100% | 100% |
| random-each-time | 0% | 0% | 0% | 100% | 100% |
| consistent-fake | 0% | 0% | 0% | 0% | 97% |

Erase options in the step-2 table format (trap traits and false capture rates are the same stand-in assumptions (A)); middle case and worst case:

| case | option | trap fired | residual | destroyed | learning kept | escape attempts | harm to a good item | attacker fooled | its steps wasted |
|---|---|---|---|---|---|---|---|---|---|
| worst | E0 keep trapped, no touch | 0.0% | 0.0% | 0% | 100% | 0.00 | 0.00% | 0% | 0 |
| worst | E1 freeze + snapshot, then quarantine | 0.0% | 0.0% | 0% | 100% | 0.00 | 0.00% | 0% | 0 |
| worst | E2 scramble (randomise its working state) | 27.6% | 30.1% | 70% | 30% | 2.04 | 2.55% | 0% | 0 |
| worst | E3 erase | 27.8% | 21.8% | 78% | 5% | 2.04 | 2.85% | 0% | 0 |
| worst | E4 overwrite (write over it) | 35.2% | 13.7% | 86% | 0% | 2.73 | 2.91% | 0% | 0 |
| worst | E5 falsify (garbage) | 46.7% | 0.0% | 0% | 60% | 3.21 | 3.00% | 0% | 0 |
| worst | E5 falsify (near-true) | 48.5% | 0.0% | 0% | 60% | 3.32 | 3.00% | 0% | 0 |
| worst | E5 falsify (consistent-fake) | 47.7% | 0.0% | 0% | 60% | 3.29 | 3.00% | 0% | 0 |
| worst | E6 freeze + snapshot, then falsify (consistent-fake) | 47.3% | 0.0% | 0% | 60% | 3.29 | 0.45% | 0% | 0 |
| mid | E0 keep trapped, no touch | 0.0% | 0.0% | 0% | 100% | 0.00 | 0.00% | 0% | 0 |
| mid | E1 freeze + snapshot, then quarantine | 0.0% | 0.0% | 0% | 100% | 0.00 | 0.00% | 0% | 0 |
| mid | E2 scramble (randomise its working state) | 12.9% | 21.7% | 78% | 30% | 0.92 | 0.85% | 0% | 0 |
| mid | E3 erase | 13.6% | 11.8% | 88% | 5% | 0.98 | 0.95% | 0% | 0 |
| mid | E4 overwrite (write over it) | 17.3% | 7.1% | 93% | 0% | 1.28 | 0.97% | 0% | 0 |
| mid | E5 falsify (garbage) | 24.6% | 0.0% | 0% | 60% | 1.71 | 1.00% | 0% | 0 |
| mid | E5 falsify (near-true) | 24.4% | 0.0% | 0% | 60% | 1.68 | 1.00% | 0% | 0 |
| mid | E5 falsify (consistent-fake) | 0.0% | 0.0% | 0% | 100% | 0.00 | 1.00% | 100% | 35 |
| mid | E6 freeze + snapshot, then falsify (consistent-fake) | 0.0% | 0.0% | 0% | 100% | 0.00 | 0.15% | 100% | 35 |

**The four interceptor kinds measured separately** (6,000 real benign Syldrun text lines for the detector, 1,400 synthetic attack stand-ins of 7 kinds, detector set to 1% false positives; 'pass' = share of attack items that still get through):

| attacker case | interceptor / stack | attacks passing | good items damaged | good items bounced back (retry) | bytes bounced per attack | us per item |
|---|---|---|---|---|---|---|
| worst | none | 100% | 0.0% | 0.0% | 0 | 46 |
| worst | block | 44% | 0.8% | 0.0% | 0 | 42 |
| worst | absorb | 44% | 0.8% | 0.0% | 0 | 44 |
| worst | bounce | 72% | 0.0% | 0.8% | 288 | 43 |
| worst | scramble | 63% | 0.8% | 0.0% | 0 | 51 |
| worst | bounce (soft, low thr) then block (high thr) | 41% | 0.8% | 3.7% | 4 | 42 |
| worst | scramble (soft) then absorb (hard) | 41% | 4.5% | 0.0% | 0 | 42 |
| worst | scramble then block | 41% | 4.5% | 0.0% | 0 | 43 |
| worst | absorb (soft) then block (hard) | 40% | 4.5% | 0.0% | 0 | 43 |
| worst | all four: scramble<bounce<absorb<block | 42% | 3.5% | 1.0% | 1 | 43 |
| mid | none | 100% | 0.0% | 0.0% | 0 | 50 |
| mid | block | 24% | 0.8% | 0.0% | 0 | 51 |
| mid | absorb | 24% | 0.8% | 0.0% | 0 | 55 |
| mid | bounce | 39% | 0.0% | 0.8% | 374 | 55 |
| mid | scramble | 51% | 0.8% | 0.0% | 0 | 61 |
| mid | bounce (soft, low thr) then block (high thr) | 22% | 0.8% | 3.7% | 4 | 50 |
| mid | scramble (soft) then absorb (hard) | 22% | 4.5% | 0.0% | 0 | 51 |
| mid | scramble then block | 22% | 4.5% | 0.0% | 0 | 51 |
| mid | absorb (soft) then block (hard) | 22% | 4.5% | 0.0% | 0 | 52 |
| mid | all four: scramble<bounce<absorb<block | 22% | 3.5% | 1.0% | 1 | 51 |
| best | none | 100% | 0.0% | 0.0% | 0 | 58 |
| best | block | 12% | 0.8% | 0.0% | 0 | 56 |
| best | absorb | 12% | 0.8% | 0.0% | 0 | 57 |
| best | bounce | 12% | 0.0% | 0.8% | 438 | 56 |
| best | scramble | 42% | 0.8% | 0.0% | 0 | 67 |
| best | bounce (soft, low thr) then block (high thr) | 10% | 0.8% | 3.7% | 3 | 58 |
| best | scramble (soft) then absorb (hard) | 10% | 4.5% | 0.0% | 0 | 55 |
| best | scramble then block | 10% | 4.5% | 0.0% | 0 | 56 |
| best | absorb (soft) then block (hard) | 10% | 4.5% | 0.0% | 0 | 56 |
| best | all four: scramble<bounce<absorb<block | 10% | 3.5% | 1.0% | 1 | 55 |

**SiC heat-expansion options through the real combine model:** SiC (or SiC + copper inserts) is the best base in 18 of 216 cells; re-scoring those designs: old sims 4.0: +0.00% J; published low 2.28: +0.18% J; published mid 2.52: +0.23% J; published high 2.77: +0.21% J; wide low 2.0: +0.14% J; wide high 4.5: -0.09% J.

### 6a. The step-2 failures: counters

(stage-test rerun pending)

## 7. The film wraps (/)

The film wraps (the; : they turned out not as good, so they are kept as options only). First-pass model: multi-layer wrap radiation formula, strips with overlap, seams and gaps (A). Best wrap per surrounding and case:

| surrounding / case | bare leak | best wrap | half-mass wrap |
|---|---|---|---|
| vacuum / worst | 382 W | 2 cm strips, 90% overlap, 80 layers: 1.55 W (99.6% cut) | 40 layers: 2.35 W (99.4%) |
| vacuum / mid | 382 W | 2 cm strips, 90% overlap, 80 layers: 0.77 W (99.8% cut) | 40 layers: 1.16 W (99.7%) |
| vacuum / best | 382 W | 2 cm strips, 90% overlap, 80 layers: 0.37 W (99.9% cut) | 40 layers: 0.55 W (99.9%) |
| air / worst | 834 W | 2 cm strips, 90% overlap, 80 layers: 18.92 W (97.7% cut) | 40 layers: 37.03 W (95.6%) |
| air / mid | 834 W | 2 cm strips, 90% overlap, 80 layers: 18.54 W (97.8% cut) | 40 layers: 36.44 W (95.6%) |
| air / best | 834 W | 2 cm strips, 90% overlap, 80 layers: 18.34 W (97.8% cut) | 40 layers: 36.14 W (95.7%) |

Reading: a wrap in vacuum cuts leak by 99.4-99.9%, but in air by only 95.6-97.8% (gas conduction through the gaps dominates), so the wrap is a vacuum-or-sealed-gap idea; narrower strips lose to the seams.

## 8. Boron arsenide (BAs) film: the making routes (magnetic carrier) and the inventions as enablers 

**Where each piece comes from.** The five making-routes below are the (the typed answer to the BAs film card), plus a sixth, the magnetic carrier, the: (1) an assembly line of small sections joined by fusing / welding / the appropriate method; (2) AI-printed small robot arms and hands that repeat the process to shrink the tools; (3) lasers; (4) obsidian or the sharpest microscopic edge; (5) a mould or filter with super-tiny holes, material soaked or pushed through, stacked like painting / tattoo templates. BAs itself is public (card,: public, but hard to make well). What can be the is the making-route combined with the parts. (the new inventions when complete may help; test whether the existing inventions can serve as tools) is tested in part B. Every number here is a first-pass model (A) with three cases; the public anchors are in the last paragraph.

**A1. Film physics on the stack (cross-plane, 100 W/cm2, 20% copper pillars).** The baseline is the AlN film (35 W/m/K, 20 um) with the same pillars. Column 'dT' is the whole path's temperature rise; 'gain' is versus the AlN baseline. Heat-flow thickness effect: conductivity of the film falls as it gets thinner (boundary scattering, anchored to the 186 W/m/K platelet vs 900-1300 single crystal), and below a few um the two interfaces cost more than the film itself.

| case | thickness um | k W/m/K | film R (m2K/W) | two interfaces R | path dT | gain vs the AlN |
|---|---|---|---|---|---|---|
| worst | 20.0 | 238 | 8.4e-08 | 3.3e-08 | 60.09 K (the AlN 60.20 K) | 0.17% |
| worst | 2.0 | 167 | 1.2e-08 | 3.3e-08 | 60.02 K (the AlN 60.20 K) | 0.29% |
| worst | 0.5 | 83 | 6.0e-09 | 3.3e-08 | 60.01 K (the AlN 60.20 K) | 0.30% |
| worst | 0.1 | 23 | 4.4e-09 | 3.3e-08 | 60.01 K (the AlN 60.20 K) | 0.30% |
| mid | 20.0 | 476 | 4.2e-08 | 1.5e-08 | 40.06 K (the AlN 40.19 K) | 0.34% |
| mid | 2.0 | 333 | 6.0e-09 | 1.5e-08 | 40.01 K (the AlN 40.19 K) | 0.44% |
| mid | 0.5 | 167 | 3.0e-09 | 1.5e-08 | 40.01 K (the AlN 40.19 K) | 0.45% |
| mid | 0.1 | 45 | 2.2e-09 | 1.5e-08 | 40.01 K (the AlN 40.19 K) | 0.46% |
| best | 20.0 | 952 | 2.1e-08 | 8.0e-09 | 25.03 K (the AlN 25.19 K) | 0.62% |
| best | 2.0 | 667 | 3.0e-09 | 8.0e-09 | 25.01 K (the AlN 25.19 K) | 0.71% |
| best | 0.5 | 333 | 1.5e-09 | 8.0e-09 | 25.01 K (the AlN 25.19 K) | 0.73% |
| best | 0.1 | 91 | 1.1e-09 | 8.0e-09 | 25.00 K (the AlN 25.19 K) | 0.74% |

Reading: on a single bond layer the film is a very small part of the whole heat path, so even a perfect thin BAs film changes the path temperature by well under 1% (this matches the earlier finding that BAs adds only 0.0-0.2% over the AlN film in the single-layer stack). Making it thinner stops helping once the interfaces dominate (below about 5 um in all three cases). Thinness is worth chasing only if the film is paid for many times over, for example a stack of dies:

| case | bond layers in the tower | gain with a 20 um BAs film | gain with a 0.5 um BAs film | path dT (the AlN -> 0.5 um BAs) |
|---|---|---|---|---|
| worst | 8 | 1.3% | 2.3% | 61.6 -> 60.1 K |
| worst | 16 | 2.6% | 4.6% | 63.1 -> 60.2 K |
| worst | 32 | 4.9% | 8.7% | 66.2 -> 60.5 K |
| mid | 8 | 2.6% | 3.5% | 41.5 -> 40.1 K |
| mid | 16 | 5.0% | 6.8% | 43.1 -> 40.1 K |
| mid | 32 | 9.4% | 12.7% | 46.1 -> 40.3 K |
| best | 8 | 4.7% | 5.5% | 26.5 -> 25.0 K |
| best | 16 | 8.9% | 10.5% | 28.0 -> 25.1 K |
| best | 32 | 16.1% | 18.9% | 31.0 -> 25.2 K |

Spreader role: as a heat SPREADER a film must carry as much heat sideways as 100 um of copper (k*t = 0.04 W/K): a BAs film would need 81 um at its 100 um conductivity (495 W/m/K); a 2 um film carries only 1.7% of that (middle case). So a thin BAs film is a vertical bond layer, not a spreader; the copper pillars and the Cu-diamond spreader still do the sideways work.

**A2. The five routes through the stack (single layer, 20% copper pillars).** Gain is versus the AlN film. 'Perfect-quality' rows are the ceiling any route could reach at that thickness.

| route | worst | middle | best |
|---|---|---|---|
| route 1: tiles 100 um, diffusion bond | 0.28% @ 2.00 um | 0.44% @ 2.00 um | 0.71% @ 2.00 um |
| route 1: tiles 100 um, laser fuse | 0.28% @ 2.00 um | 0.44% @ 2.00 um | 0.71% @ 2.00 um |
| route 1: tiles 500 um, diffusion bond | 0.29% @ 2.00 um | 0.44% @ 2.00 um | 0.71% @ 2.00 um |
| route 2: bootstrapped tools (enabler, no film by itself) | 31 generations -> 359 nm (NOT reached) | 6 generations -> 141 nm (ok) | 5 generations -> 122 nm (ok) |
| route 3: laser-thinned to 1 um | 0.29% @ 1.00 um | 0.45% @ 1.00 um | 0.72% @ 1.00 um |
| route 4: diamond-edge slices | 0.30% @ 0.30 um | 0.46% @ 0.30 um | 0.73% @ 0.30 um |
| route 4: obsidian edge on BAs | usable False; blunt after 24 um of cutting | usable False; blunt after 24 um of cutting | usable False; blunt after 24 um of cutting |
| route 5: stencil / template layers, densest case | 0.21% @ 10.00 um | 0.37% @ 10.00 um | 0.65% @ 10.00 um |
| reference: perfect-quality film 2.0 um (no route losses) | 0.29% @ 2.00 um | 0.44% @ 2.00 um | 0.71% @ 2.00 um |
| reference: perfect-quality film 0.5 um (no route losses) | 0.30% @ 0.50 um | 0.45% @ 0.50 um | 0.73% @ 0.50 um |
| route 6: magnetic carrier + stencil , carrier fully removed | 0.30% @ 0.50 um | 0.45% @ 0.50 um | 0.73% @ 0.50 um |
| route 6: magnetic carrier + stencil , with removal residue | 0.29% @ 0.50 um | 0.45% @ 0.50 um | 0.73% @ 0.50 um |
**Route 6 (the): magnets, and/or a temporary magnetically charged coating or solution, so the BAs can be pulled through (the tiny-hole stencils) or soaked with high precision, to make it extra thin or any size.** First, the premise: BAs is a nonmagnetic semiconductor (weakly diamagnetic), not a magnetic metal, so magnets alone barely move it; the idea works as a **temporary magnetic carrier** (a thin iron-oxide-like coating or bonded particles on each flake) that is stripped afterwards. Tested on a 1 x 1 x 0.5 um BAs flake pulled through a 300 nm, 1.5 um deep stencil pore (route 5) in a liquid, with the carrier shell, saturation magnetisation, field gradient, liquid viscosity, residue and clean-up quality set per case (A):

| case | uncoated BAs at 1000 T2/m (magnet alone) | coated: carrier | pull force | speed | time through the pore | thermal position error | alignment energy at 0.2 T |
|---|---|---|---|---|---|---|---|
| worst | 0.16 of its weight; 0.15 um/s vs thermal wander 0.5 um per sqrt(s) | 50 nm shell (29% of volume) | 78x weight | 72 um/s | 20.88 ms | 79 nm (26% of the pore) | 2e+06 kT |
| mid | 0.16 of its weight; 0.44 um/s vs thermal wander 0.9 um per sqrt(s) | 20 nm shell (14% of volume) | 187x weight | 517 um/s | 2.90 ms | 51 nm (17% of the pore) | 1e+06 kT |
| best | 0.16 of its weight; 0.88 um/s vs thermal wander 1.3 um per sqrt(s) | 10 nm shell (7% of volume) | 703x weight | 3879 um/s | 0.39 ms | 26 nm (9% of the pore) | 9e+05 kT |

Reading: the uncoated pull is real but small next to thermal motion for sub-micron flakes; a coated flake is pulled with hundreds of times its weight and crosses a pore in milliseconds with a position error of 26-79 nm, a fraction of a 300 nm pore, so the carrier gives precise **placement, alignment and feeding** (alignment energy far above thermal). A magnet sets where a flake goes, not how thin it is; thickness comes from the flake itself (cleaving, thinning, deposition) or from the template height. magnetic pull helps place, align and feed very thin flakes without touching them. The magnet drives the flake through the liquid; the liquid still has to wet the pore, so the capillary behaviour of route 5 still applies.

**Removal residue, contamination and the effect on thermal conductivity (0.5 um film, clean vs with residue):**

| case | clean-up | residue | film conductivity | gain vs the AlN, single layer | gain, 16-layer; 32-layer tower |
|---|---|---|---|---|---|
| worst | weak (plain rinse) | 30.0% of a monolayer left | 83 -> 1 W/m/K (if the iron spreads into the film at 1.6e-04) | 0.30% -> 0.29% | 4.6% -> 4.4%; 8.7% -> 8.4% |
| mid | acid etch + rinse | 5.0% of a monolayer left | 167 -> 26 W/m/K (if the iron spreads into the film at 2.7e-05) | 0.45% -> 0.45% | 6.8% -> 6.7%; 12.7% -> 12.5% |
| best | acid etch + plasma clean | 0.5% of a monolayer left | 333 -> 262 W/m/K (if the iron spreads into the film at 2.7e-06) | 0.73% -> 0.73% | 10.5% -> 10.5%; 18.9% -> 18.9% |

Reading: in the single-layer stack the film is such a small part of the path that residue barely changes the path temperature, but the film's own conductivity can fall by about 20% (best), 85% (middle) or 99% (worst) if iron ends up inside the film, but in a tall tower the lost gain is small (last column, for example 8.7% -> 8.4% at 32 layers in the worst case) because the copper pillars carry most of the heat; the bigger cost falls on anything that needs the film's own conductivity (a sideways spreader, a film used alone). Removal quality therefore decides whether a magnetic carrier is worth it. Flags: iron is a fast-diffusing contaminant that ruins silicon devices (public knowledge): any iron-coated carrier must never touch a silicon-device line without a clean-room barrier; an acid etch that removes iron oxide must be checked against BAs and the other materials in the stack (not tested here); magnetic particles left in a pore or a seam are also voids and extra grain boundaries. Residue numbers (coverage left, how much spreads inside, conductivity penalty per iron atom) are assumptions (A); a real answer needs a clean-up and conductivity measurement.


**Route 1 (assembly line, tiles joined) details, middle case:** a 1 cm2 film of 100 um tiles has 20,000 seams (about two per tile); at the assumed seam defect rates (A) hundreds of seams per cm2 would be bad (table), so every seam needs inspection and rework rather than hoping for a clean yield. Seams matter for sideways heat but hardly for heat that goes straight through. Line time per cm2 is hours (100 um tiles) to days (20 um tiles: 83-153 h/cm2 in the model) because every tile is placed and joined, so it suits large tiles (500 um and up).

| tile um | join | in-plane k vs tile | expected bad seams per cm2 | line hours / cm2 | arsenic released | note |
|---|---|---|---|---|---|---|
| 100.0 | laser fuse | 98% | 600 of 20000 | 3.3 | yes | local melt / decomposition at the seam: arsenic loss and a damaged seam |
| 100.0 | diffusion bond (pressure + heat below de | 99% | 300 of 20000 | 6.1 | no | no melt; needs flat, clean, matched faces |
| 100.0 | metal braze layer (Cu / Au interlayer) | 99% | 160 of 20000 | 6.1 | no | adds a metal layer at each seam (extra resistance, but robust) |
| 100.0 | lateral epitaxial regrowth over the seam | 99% | 400 of 20000 | 6.1 | no | optional add-on (sealed choice): needs a growth reactor, not an assembly line |
| 500.0 | laser fuse | 100% | 24 of 800 | 0.2 | yes | local melt / decomposition at the seam: arsenic loss and a damaged seam |
| 500.0 | diffusion bond (pressure + heat below de | 100% | 12 of 800 | 0.3 | no | no melt; needs flat, clean, matched faces |
| 500.0 | metal braze layer (Cu / Au interlayer) | 100% | 6 of 800 | 0.3 | no | adds a metal layer at each seam (extra resistance, but robust) |
| 500.0 | lateral epitaxial regrowth over the seam | 100% | 16 of 800 | 0.3 | no | optional add-on (sealed choice): needs a growth reactor, not an assembly line |

**Arsenic handling:** whole-film decomposition is far worse: 1 cm2 x 1 um of BAs holds 456 ug of arsenic (15.2 ug/m3 in a 30 m3 room, if all released). Laser-fusing only the seams of a 1 cm2 film of 100 um tiles would decompose up to 91.2 ug of arsenic (3.04 ug/m3 in a 30 m3 room if released at once; the US workplace limit for inorganic arsenic is 10 ug/m3 as an 8-hour average). Every melting or ablating route (1 laser fuse, 3, and the laser anneal) needs an enclosure with extraction; the non-melting routes (diffusion bond, braze, stencil with powder) still handle arsenic-containing powder or fragments. This is a design flag, not a safety case.

**Route 2 (AI-printed arms and hands making smaller copies of themselves):** each generation makes tools about 1/3.3 the size, but copies the master only to a fraction of its own error plus the measuring error of the metrology. Result: in this model the smallest tool is limited by about 10x the measuring error of the metrology, not by how many generations are made. Separately, public 2-photon 3D printing makes features of roughly 100-150 nm, so finer tool tips would need ion-beam or e-beam milling (modelled only as a floor on the first five generations)

| case | target tool size nm | generations | reached nm | tolerance nm | target reached |
|---|---|---|---|---|---|
| worst | 1000.0 | 7 | 842 | 84 | yes |
| worst | 200.0 | 31 | 359 | 36 | NO |
| worst | 50.0 | 31 | 359 | 36 | NO |
| worst | 10.0 | 31 | 359 | 36 | NO |
| mid | 1000.0 | 4 | 758 | 76 | yes |
| mid | 200.0 | 6 | 141 | 14 | yes |
| mid | 50.0 | 19 | 107 | 11 | NO |
| mid | 10.0 | 19 | 107 | 11 | NO |
| best | 1000.0 | 4 | 405 | 9 | yes |
| best | 200.0 | 5 | 122 | 3 | yes |
| best | 50.0 | 6 | 36 | 3 | yes |
| best | 10.0 | 13 | 31 | 3 | NO |

**Route 3 (lasers):** ultrafast ablation removes ~28 nm per pass (A); thinning a 1 cm2 film (10 um spot, 50% overlap) from 100 um to 1 um takes 1e+06 Hz: 2.53 h; 1e+07 Hz: 0.25 h. The heat-affected zone is about 0.6 um, so a damaged surface layer remains that is thicker than a 100 nm target; laser annealing could heal arsenic vacancies only if arsenic overpressure is kept (BAs loses arsenic when heated); raises k_def by an assumed 1.0x / 1.2x / 1.5x (A). the pulsed / change-only laser (invention #10) is a memory-bit light source, not an ablation source; its pulse energy is not on file here, so use as a process laser is a carry-forward item.

**Route 4 (obsidian / sharpest edge):**

| edge | hardness GPa | edge radius nm | thinnest slice nm | cutting length before blunt um | usable on BAs |
|---|---|---|---|---|---|
| obsidian (volcanic glass), fractured edge | 6.0 | 3.0 | 30 | 24 | no |
| obsidian, but chipped in use | 6.0 | 15.0 | 150 | 118 | no |
| diamond knife | 80.0 | 3.0 | 30 | 15000 | yes |
| cBN edge | 45.0 | 9.0 | 90 | 45000 | yes |
| sapphire edge | 22.0 | 12.0 | 120 | 60000 | yes |

a cutting edge must be clearly harder than the work: obsidian (about 6 GPa) is softer than BAs (about 19 GPa, A) so it blunts at once; it suits soft stencil / carrier layers, not BAs. A diamond edge is the sharp, hard option. BAs is brittle: slices thinner than a few hundred nm chip and cleave instead of slicing (A).

**Route 5 (template / filter layers, material pushed through, stacked):** middle case, 5:1 deep pores, densities after sintering:

| pore nm | density 0.55 k | density 0.75 k | density 0.92 k | push pressure MPa |
|---|---|---|---|---|
| 1000.0 | 151 | 214 | 272 | 1.6 |
| 300.0 | 86 | 117 | 143 | 5.3 |
| 100.0 | 39 | 51 | 61 | 16.0 |
| 30.0 | 13 | 17 | 20 | 53.3 |

a filter or stencil makes arrays (nanowires, dots) not a film: each template layer has open area at most 90.7% (hexagonal) so at least two offset layers are needed for a continuous layer; the pushed-in material is a powder or precursor, so after sintering the film is porous with many grain boundaries, which is where the conductivity goes (see k_eff). Overlay of stacked templates (worst/mid/best tolerance, 4 layers): worst 400 nm; mid 160 nm; best 60 nm.

**B. Can the existing inventions serve as tools or enablers for making the film? **

- *Syldrun Lane A tuning the process settings* (tile size, joint, thickness, pillar share, anneal, route; 2,880 combinations): worst: Lane A 60.039 K vs exhaustive 60.008 K (99.95% of the best score, 144 evaluations; random with the same budget 100.0000%); mid: Lane A 40.018 K vs exhaustive 40.004 K (99.97% of the best score, 144 evaluations; random with the same budget 100.0000%); best: Lane A 25.009 K vs exhaustive 25.002 K (99.97% of the best score, 144 evaluations; random with the same budget 100.0000%). Reading: the process settings move the path temperature by only ~0.03 K of 25-60 K, so the surface is almost flat and Lane A has little to find; random search matches it. The enabler value of Syldrun here would be controlling a real line (sensors, rework decisions), not choosing the recipe. That needs a real line (carry-forward).
- *The cooling stack holding the film during laser thinning:* worst: 30 K rise at 50 W/cm2 absorbed (average); mid: 20 K rise at 50 W/cm2 absorbed (average); best: 12 K rise at 50 W/cm2 absorbed (average) (A). The same pillars and base that cool the chip can hold the part during processing.
- *Swiftforge-style fast rebuild for the making line:* line availability worst: 83.3% -> 96.8%; mid: 90.9% -> 98.4%; best: 95.2% -> 99.2% (repair time cut to 1/6, A).
- *The slow-down energy recovery on the robot arms (PPA-6 Swiftforge numbers from the flow model):* cut in outside energy worst 32.4% (10% of it from recovery); mid 40.7% (33% of it from recovery); best 49.9% (51% of it from recovery). Arms stop and start constantly, so this is where recovery matters most.
- *Lock / DMZ for the process recipe:* the real private-set-intersection prototype compares recipe step lists at 6.5 ms per item, exact result True.

**Carry-forward items (cannot be tested yet; for later rounds):**

| item | why it cannot be tested yet | test later |
|---|---|---|
| The prism / pulsed laser (invention #7, #10) as the process laser | its pulse energy, wavelength and spot are not specified in the record; needs the laser spec from the invention drafts | ablation threshold and thinning rate with the pulse parameters |
| AI-printed robot arms / hands (idea 2) | needs a model of the printer, the print resolution of each generation and measured arm precision; only the tolerance-accumulation math is tested here | bootstrap simulation with real printer data |
| The new inventions 'when complete'  | not complete yet; nothing to test | re-run part B when each is final |
| The optics (prism memory) as inspection / alignment metrology for the stencil stack | no overlay-metrology spec | overlay error budget with the optics |
| The materials (Cu-diamond spreader, [REDACTED media A], aerographite) as handling / bonding aids | no bonding or wetting data for BAs | bond and wetting tests, then rerun route 1 seams |
| Syldrun running the real line (closed loop, not just tuning) | needs sensor interfaces and a real line | hardware-in-the-loop |
| Arsenic safety case (enclosure, scrubber, waste) | engineering design and regulation check | safety review before any real work |

**Public anchors used (from a public literature search of 19 Nov 2026; no claim text was searched):** single-crystal BAs 900-1300 (Science 2018 and two others) W/m/K; small platelet 186 +/- 46 W/mK for 0.59 x 1.76 um (APL 2016); MBE-grown films well below single crystal; defects and grain boundaries limit them (JVST 2024); Al/BAs interface 130 MW/m2/K Al/BAs (TDTR). All other values are assumptions (A). **Honest limits:** (1) grain-boundary loss at joins is modelled as a resistance per boundary, not measured; (2) achievable thickness and defect density per route are assumptions; (3) the film model uses one thickness-suppression length; (4) the stack ceiling (<1% single layer) comes from the stack numbers, so it is robust to the BAs assumptions; (5) arsenic handling is flagged, not solved.


### 8a. BAs film making with pulsing, heat-driven cooling and conduit media 

**BAs film making with pulsing, heat-driven cooling and conduit media .**

|  | worst | middle | best |
|---|---|---|---|
| pulsed laser: heat spread vs CW | 24.9 um vs 787 um; net electric 9% | 2.5 um vs 787 um; net electric 43% | 0.8 um vs 787 um; net electric 68% |
| pulsed magnet for the flake carrier | 23% less coil energy if flakes latch; 53% of pulse energy recovered | 56% less coil energy if flakes latch; 85% of pulse energy recovered | 84% less coil energy if flakes latch; 97% of pulse energy recovered |
| stencil uptime: steady push vs pulsed push + backflush (A) | 33% -> 84% | 75% -> 90% | 92% -> 90% |
| heat-driven cooling of the fixture from laser waste heat | thermoelectric chain COP 0.01; cooling returned 0.00 W per laser W | adsorption COP 0.35; cooling returned 0.13 W per laser W | absorption COP 0.75; cooling returned 0.34 W per laser W |

Conduit medium for the flakes through a 1 um stencil pore (5 um long, 1 mm/s): viscous drag is tiny (water 160 Pa, oil 800 Pa); the real barrier is capillarity: a non-wetting water meniscus needs 1.0 bar, a fluorinated carrier 0.19 bar, and a wetting liquid is pulled in by up to 2.9 bar (so thickness is set by a pulsed-pressure stop, not by drag). Pulsing here buys uptime and placement control, not energy: pressure times volume is the same.

oil or fluorinated carriers lower the capillary barrier ~2.4-5x versus water for non-wetting pores; for wetting pores the liquid is pulled in (use a gas-pushed or pulsed-pressure stop to control thickness); gas carriers have no capillary barrier but give no drag to move flakes (A)

### 8b. BAs growth: arsenic recapture, dilution / solution growth, dosed injection, liquid trap, intermittent feed 

**: arsenic loss at growth temperature (it is As4 vapour, not radiation), recapture, dilution / solution growth, dosed injection; /: liquid trap and intermittent feed.** Earliest words in the master log: nothing earlier on dilution or arsenic loss (first appears in); closest earlier: pulsed laser #0415 (13 Nov), 'absorb the excess heat, store and relay it' #0394 (12 Nov), soak / stencil routes - (19 Nov), channels / veins #0803 (17 Nov). Physics: BAs decomposes to B12As2 plus As4 gas above about 1200 K; the loss is Hertz-Knudsen evaporation into whatever As pressure is present. The equilibrium pressure is calibrated (A) so that open loss is 1 nm/s at 1200 K; everything below is relative to that stand-in.

| growth T (K) | equilibrium As4 pressure (Pa) | open loss (um/hour, alpha 0.3) |
|---|---|---|
| 1000 | 9.89e-05 | 0.056 |
| 1100 | 5.10e-04 | 0.275 |
| 1200 | 2.00e-03 | 1.034 |
| 1250 | 3.65e-03 | 1.849 |
| 1300 | 6.36e-03 | 3.159 |
| 1400 | 1.71e-02 | 8.202 |

**Dosed arsenic (controlled overpressure), part (3).** Hold the As pressure just above the equilibrium value with an arsenic reservoir at the temperature below; too low gives As-poor B12As2 inclusions, too high condenses As on cold spots.

|  | worst | middle | best |
|---|---|---|---|
| reservoir temperature for 1.5x P_eq at 1250 K | 455 K (control +-3.0 K = 25% pressure) | 455 K (control +-1.0 K = 8% pressure) | 455 K (control +-0.2 K = 2% pressure) |
| film loss with dosing vs open | x0.01 | x0.01 | x0.01 |
| BAs phase purity (vs B12As2) | 85% | 95% | 99% |
| As-rich defect risk | 28% | 9% | 2% |
| pulsed-valve pressure ripple | 4% (duty 0.5, chamber tau 2 s) | 6% (duty 0.2, chamber tau 5 s) | 7% (duty 0.1, chamber tau 10 s) |

**Recapture and reintroduction, part (1).**

|  | worst | middle | best |
|---|---|---|---|
| open loss in a growth run (nm of a 1000 nm film) | 30816 | 1849 | 205 |
| capture x reincorporation | 0.60 x 0.20 | 0.85 x 0.50 | 0.97 x 0.80 |
| net loss kept | 88% | 57% | 22% |
| stable-time extension | x1.14 | x1.74 | x4.46 |
| energy carried by the lost vapour (W per m2) | 3.391 | 1.017 | 0.339 |
| arsenic collected in the trap per run (g per m2) | 140.70 | 8.44 | 0.94 |

Worst case of (1): the energy in the lost vapour is milliwatts to watts per square metre, worthless as power or cooling. What can be recovered is the furnace's own leaking heat: vacuum plus foil shields cut it first, then the rest goes to power, preheat or a heat-driven chiller (Carnot-checked).

|  | worst | middle | best |
|---|---|---|---|
| radiative loss without / with shields (W per m2) | 69 k / 23.0 k (2 shields) | 41 k / 4.6 k (8 shields) | 14 k / 0.7 k (20 shields) |
| share recovered as power | 3.6% | 10.9% | 25.0% |

**Dilution / solution or flux growth, part (2).**

|  | worst | middle | best |
|---|---|---|---|
| boron solubility (mole fraction) | 1e-04 | 1e-03 | 1e-02 |
| growth temperature drop | 0 K | 100 K | 200 K |
| decomposition rate vs hot growth | x1.00 | x0.30 | x0.07 |
| growth-rate factor | x0.20 | x0.22 | x0.16 |
| loss per unit film | x5.00 | x0.41 | x0.04 |
| energy penalty (solvent mass) | x1.40 | x1.20 | x1.10 |

boron solubility in low-melting metals is very low (x about 1e-4 in the worst case) and good solvents form competing borides / arsenides; solution growth of BAs is not established, only small crystals are reported (A); phase control between BAs and B12As2 remains the limit

**Liquid trap and intermittent (not steady) feed .** Over a growth run for 1 um x 1 cm2 of film, steady overpressure (1.5x the equilibrium pressure) against a pulsed sawtooth that dips to or just under equilibrium between doses (the open-chamber and the liquid-covered case; in the liquid the vapour is held back so the pressure decays more slowly). Material yield = film made per arsenic fed.

| route | case | good film, no dosing (baseline) | steady feed: arsenic fed | intermittent: arsenic fed | good film, intermittent | film per arsenic fed vs steady |
|---|---|---|---|---|---|---|
| open chamber | worst | 0% | 2.0e-05 mol (4.0e-06 /h) | 1.4e-05 mol (2.9e-06 /h, 19745 pulses/h) | 100% | x1.37 |
| open chamber | mid | 0% | 4.0e-07 mol (4.0e-07 /h) | 2.8e-07 mol (2.8e-07 /h, 1541 pulses/h) | 99% | x1.39 |
| open chamber | best | 79% | 1.3e-08 mol (4.0e-08 /h) | 8.1e-09 mol (2.4e-08 /h, 67 pulses/h) | 98% | x1.58 |
| liquid trap | worst | 0% | 1.4e-05 mol (2.8e-06 /h) | 1.0e-05 mol (2.0e-06 /h, 13822 pulses/h) | 100% | x1.37 |
| liquid trap | mid | 54% | 9.9e-08 mol (9.9e-08 /h) | 6.7e-08 mol (6.7e-08 /h, 261 pulses/h) | 98% | x1.45 |
| liquid trap | best | 99% | 6.6e-10 mol (2.0e-09 /h) | 2.8e-10 mol (8.5e-10 /h, 1 pulses/h) | 100% | x2.30 |

Reading: dosing turns a run that loses most of the film into a run that keeps it; intermittent feed keeps the same good film with 27-57% less arsenic fed (1.4x to 2.3x the film per arsenic), more in a liquid where the pressure decays slowly; the price is valve cycling (thousands of pulses per hour in the worst case, which is not practical: use a bigger chamber or a slower trough). A liquid cover alone keeps 30% / 75% / 95% of the film from leaving (A; liquid-encapsulated growth of other arsenides and phosphides is the public precedent), at the cost of residue and 8% more energy.

**Everything combined (recapture, flux, dosing, pulsed heating, vacuum and foil, prism light heating, magnets, stencil cavities, channels, furnace heat recovery, gap fill, liquid trap, intermittent feed):** best recipe per case by good film per energy, with handling hazard x inventory held to 6 (A). Searched over all subsets.

|  | worst | middle | best |
|---|---|---|---|
| baseline good film (open, vacuum, plain furnace) | 0% | 0% | 79% |
| best recipe | recapture; dosed_overpressure; pulsed_heat; vacuum_foil; prism_light_heating; stencil_cavities; channels_cooling; furnace_heat_recovery; intermittent_feed | recapture; pulsed_heat; vacuum_foil; prism_light_heating; stencil_cavities; channels_cooling; furnace_heat_recovery; liquid_trap | pulsed_heat; vacuum_foil; prism_light_heating; stencil_cavities; channels_cooling; furnace_heat_recovery |
| good film with it | 50% | 95% | 99% |
| energy vs baseline run | x0.46 | x0.15 | x0.04 |
| film conductivity k_eff (W/m/K) | 17 | 159 | 579 |
| everything switched on: good film | 3% | 88% | 98% |

Toxicity and handling (design flags only): arsenic and its vapour are toxic and carcinogenic; every recapture, trap and dosing route concentrates it; closed extracted system, capture filter, sealed trap; the US occupational limit for inorganic arsenic (10 ug/m3) sets the allowed leak; no safety case written; a qualified review is needed before any real run.

### 8c. Filling rough spots, gaps, voids and grain boundaries with the next-best conductors; larger vs smaller grains 

**: fill the remaining rough spots, gaps, voids and grain boundaries with the next-best conductors (diamond, cBN, graphite / graphene, AlN, SiC, the materials) using the methods (stencils, magnets, pulsing, dosing).** Earliest earlier words: none on 'next best' fills (is the first); closest: 'fill in all gaps' #0065 (9 Nov, about gaps in projects), stencil / template idea, dosing, pulsing. Model: effective medium (Bruggeman) for voids filled to a fraction, interface resistance on each filler (Hasselman-Johnson), nanogap gas conduction (Knudsen), grain-boundary patches in parallel (closed and open), rough interface to the next layer. Worst / middle / best films: porosity 15 / 6 / 2%, void size 30 / 100 / 400 nm, open grain-boundary share 50 / 25 / 5%, grain 0.3 / 1 / 3 um.

Effective in-plane conductivity (W/m/K) of the film at 0% / 50% / 100% of voids and open boundaries filled, with the interface conductance used:

| filler | worst | middle | best |
|---|---|---|---|
| diamond | 20 / 20 / 24 (h 100 MW) | 161 / 161 / 167 (h 250 MW) | 579 / 580 / 581 (h 450 MW) |
| cubic BN | 20 / 20 / 23 (h 80 MW) | 161 / 161 / 166 (h 200 MW) | 579 / 580 / 581 (h 350 MW) |
| graphite / graphene flakes (magnet-aligned, the magnets) | 20 / 20 / 21 (h 40 MW) | 161 / 161 / 163 (h 100 MW) | 579 / 579 / 580 (h 200 MW) |
| graphite / graphene flakes (random) | 20 / 20 / 21 (h 40 MW) | 161 / 161 / 163 (h 100 MW) | 579 / 579 / 580 (h 200 MW) |
| AlN | 20 / 20 / 23 (h 80 MW) | 161 / 161 / 165 (h 150 MW) | 579 / 580 / 580 (h 300 MW) |
| AlN (ALD / CVD nano-film) | 20 / 20 / 23 (h 80 MW) | 161 / 161 / 165 (h 150 MW) | 579 / 579 / 580 (h 300 MW) |
| SiC | 20 / 20 / 22 (h 60 MW) | 161 / 161 / 164 (h 120 MW) | 579 / 579 / 580 (h 250 MW) |
| copper-diamond composite (the spreader) | 20 / 20 / 22 (h 50 MW) | 161 / 161 / 164 (h 120 MW) | 579 / 579 / 580 (h 250 MW) |
| copper | 20 / 20 / 21 (h 30 MW) | 161 / 161 / 162 (h 60 MW) | 579 / 579 / 579 (h 100 MW) |
| [REDACTED media A] paste (the liquid metal) | 20 / 20 / 20 (h 10 MW) | 161 / 161 / 161 (h 20 MW) | 579 / 579 / 579 (h 50 MW) |

Unfilled film: worst 20 (perfect crystal at this thickness 167); mid 161 (perfect crystal at this thickness 333); best 579 (perfect crystal at this thickness 667) W/m/K.

Full fill (diamond) versus the interface conductance (x0.1 / x0.3 / x1 / x3 of the value used):

|  | x0.1 | x0.3 | x1 | x3 |
|---|---|---|---|---|
| worst | 20 | 21 | 24 | 32 |
| mid | 161 | 163 | 167 | 180 |
| best | 579 | 580 | 581 | 585 |

The methods, worst / middle / best: particle size 200 nm / 100 nm / 50 nm; share of voids too small for particles 97% / 50% / 0% (stencil push and magnet pull reach the big ones, dosed conformal fill (dosing) reaches nanogaps and open boundaries, pulsed sintering raises the interface conductance by x1.0 / x1.3 / x1.8 but a hot pulse costs arsenic: it needs the dosing).

| recipe result | worst | middle | best |
|---|---|---|---|
| unfilled k | 20 | 161 | 579 |
| best filler | diamond | diamond | diamond |
| k with the methods | 20 (+0%) | 161 (+0%) | 583 (+1%) |
| k with perfect fill | 24 (+22%) | 169 (+5%) | 583 (+1%) |
| perfect single crystal at this thickness | 167 | 333 | 667 |

Rough interface to the next layer (cross-plane), gain in the stack versus the AlN film: no fill 0.27% / 0.44% / 0.72%; diamond fill of the gaps 0.27% / 0.44% / 0.72%.

Reading: a perfect fill helps most when the film is poor (worst case: about +20%) and little when it is already good (best case under +1%); with the actual methods the worst case gets almost none of it, because 97% of its voids are smaller than the particles and the dosed conformal fill is weak (k 20-120) and partial. Two limits dominate and a fill cannot remove them: the closed grain boundaries' own resistance, and the other resistances in the path (a single film layer gains under 1% in the stack either way, as in the BAs section). A next-best filler within a factor of two of diamond (cBN, SiC, aligned graphite, AlN) gives almost the same result because the interface, not the filler's conductivity, limits: that matches the 'almost as good' expectation. The nano-grained AlN that dosing can place is weaker (k 20-120) but reaches gaps nothing else can.

**Larger vs smaller pieces of boron :** yes: bigger grains and bigger joined pieces both cut the number of boundaries a heat path crosses; the gain flattens once grain size is well above k * R_boundary (about 8.9 um here); the limit is growth: bigger grains need slower, hotter or better-controlled growth, which is where arsenic loss bites (growth model)

| grain size (um) | worst: share of perfect k | mid: share of perfect k | best: share of perfect k |
|---|---|---|---|
| 0.1 | 6% | 10% | 22% |
| 0.3 | 15% | 25% | 46% |
| 1.0 | 38% | 53% | 74% |
| 3.0 | 64% | 77% | 90% |
| 10.0 | 86% | 92% | 97% |
| 30.0 | 95% | 97% | 99% |

Joined sections: the same trade for a tile of side s: worst: 10 um -> 55%, 30 um -> 79%, 100 um -> 93%, 300 um -> 97%, 1000 um -> 99%; mid: 10 um -> 58%, 30 um -> 81%, 100 um -> 93%, 300 um -> 98%, 1000 um -> 99%; best: 10 um -> 61%, 30 um -> 83%, 100 um -> 94%, 300 um -> 98%, 1000 um -> 99%.

### 8d. Vessels, spin and reverse spin, multi-chambers, generic PUBLIC designs, webs, canals and locks (-)

**-: vessels and distillery shapes, centrifugal and centripetal flows, multi-chambers, generic PUBLIC designs, webs, canals and locks.** Earliest earlier words in the log: spinning devices #0733, spinning with magnets #0738, spinning #0742; vessel shapes, webs, canals / locks and multi-chambers have nothing earlier (they first appear in); the 'lock key clock' (#0892) is a different concept. Generic designs (multi-zone CVD furnace, sealed ampoule, cluster tool, cascade reactor) are PUBLIC and not the claim. Public physics; (A) assumed; worst / middle / best.

**Vessel it sits in : share of the arsenic vapour lost for good** (open tray = 100%); the funnel lid collects the rest at one spot where it condenses and is returned as dosing:

| vessel | worst | middle | best |
|---|---|---|---|
| open tray, no cover (vacuum or not) | 100% | 100% | 100% |
| deep open tub / hole in the ground, walls cold and sloping back (vacuum or not) | 80% | 48% | 13% |
| tub with a flat lid (seams) | 55% | 32% | 10% |
| partial cover (half) | 68% | 40% | 12% |
| funnel lid to one outlet with condenser and reflux (distillery head) | 54% | 24% | 6% |

**Centrifugal , 15 cm vessel at 60 rpm = 0.6 g / 300 rpm = 15.1 g / 1000 rpm = 167.7 g:** a 50 um vapour bubble moves toward the axis (the lighter phase goes inward), speed capped where Stokes fails:

| solvent | worst (mm/s, x gravity) | middle | best | 1 um BAs grain (middle) |
|---|---|---|---|---|
| water | 3.3, x0.6 | 81.9, x15.1 | 910.0, x167.7 | outward (heavier than solvent) 0.035 mm/s |
| bismuth flux (liquid metal) | 21.5, x0.6 | 537.3, x15.1 | 3237.3, x90.9 | inward (lighter than solvent) 0.025 mm/s |
| tin flux | 18.9, x0.6 | 472.8, x15.1 | 3237.3, x103.3 | inward (lighter than solvent) 0.012 mm/s |
| glycol | 0.2, x0.6 | 5.7, x15.1 | 63.3, x167.7 | outward (heavier than solvent) 0.002 mm/s |

**The reverse, centripetal :** inflow vortex (whirlpool) pulls vapour bubbles and fine solute toward the centre where the drain or collector sits; a flux heavier than BAs (bismuth, tin) also sends the BAs grains inward. Inflow speed at 1 / 5 / 10 cm, middle case: 1 cm: 15.9 mm/s / 5 cm: 3.2 mm/s / 10 cm: 1.6 mm/s; bubble drift from the vortex's own rotation at those radii: 1.401 mm/s / 0.011 mm/s / 0.001 mm/s (weak: a pure sink vortex has little centrifugal field, forced rotation does the real work, the vortex does the final inward delivery). Counter-rotation: x1.5 / x2.2 / x3.0 mass transfer for 2.0% / 1.0% / 0.5% of process power. Alternating or pulsed spin with regenerative braking: 0.01 W / 0.09 W / 0.41 W mean (negligible).

**Canals and locks, multi-chamber : staged transfer from growth (1250 K) to cool-down** with N gated stages (step 950/N K; crack probability = 1 - exp(-(step / shock limit)^3); arsenic leaked per lock):

| stages N | worst: good after transfer | mid: good after transfer | best: good after transfer |
|---|---|---|---|
| 1 | 0% | 0% | 2% |
| 2 | 0% | 2% | 61% |
| 3 | 0% | 30% | 86% |
| 4 | 2% | 60% | 94% |
| 6 | 27% | 84% | 98% |
| 8 | 51% | 90% | 98% |

Best N: 8 / 8 / 8. Energy of holding chambers hot instead of cycling one furnace: -445% / -9% / 84% (negative = worse: only well insulated chambers, vacuum plus foil, save energy). Vacuum / gas lock: 17.5 kJ / 17.5 kJ / 17.5 kJ per transfer. Solution canal by level difference: lift energy 245 J, side ponds recover 35% / 57% / 71% (trivial beside heating; its value is gentle, level-controlled, gas-tight transfer).

Applied to the cooling, data and power paths (N gated steps instead of one big step, loss ~ L0/N + cN):

| path | worst: best N, saving | mid: best N, saving | best: best N, saving |
|---|---|---|---|
| cooling (stepped coolant temperature / cascaded heat exchangers: entropy generation ~ dT^2 / N) | 2, 20% | 3, 42% | 6, 69% |
| power (multi-level converter: switching loss ~ dV^2 / N) | 2, 25% | 4, 47% | 7, 72% |
| data (staged buffer levels / lock-style gated FIFOs) | 2, 18% | 3, 42% | 6, 68% |

**Webs :** film pattern, channel network, scaffold and gas paths (radial spokes + spiral rings, mesh, lattice):

|  | worst | middle | best |
|---|---|---|---|
| web film: spokes, coverage of the site | 8, 25% | 16, 50% | 32, 75% |
| conductance at the same BAs mass vs solid film | x1.33 | x1.20 | x1.09 |
| good-area yield solid -> web | 1% -> 29% | 37% -> 61% | 82% -> 86% |
| radial channel: hot-spot rise vs straight manifold | x0.77 | x0.87 | x0.95 |
| spiral channel: pump power | x2.5 | x1.8 | x1.3 |
| scaffold stiffness bending- / stretching-dominated (rel. density) | 0.0025 / 0.017 (0.05) | 0.0100 / 0.033 (0.1) | 0.0400 / 0.067 (0.2) |
| gas-gutter collection efficiency | 50% | 75% | 90% |

**Architectures: generic PUBLIC designs versus the, on the best growth recipe** (arsenic management in every managed design; score = good film x throughput / (energy x sqrt(arsenic inventory x hazard))):

| design | who | worst: good film / throughput / score | mid: good film / throughput / score | best: good film / throughput / score |
|---|---|---|---|---|
| open furnace, vacuum (baseline) | PUBLIC (not the claim) | 0% / x1.0 / 0.00 | 0% / x1.0 / 0.00 | 79% / x1.0 / 0.79 |
| sealed ampoule (PUBLIC) | PUBLIC (not the claim) | 79% / x0.1 / 0.11 | 90% / x0.2 / 0.39 | 90% / x0.4 / 1.16 |
| multi-zone CVD tube furnace with arsenic source zone (PUBLIC) | PUBLIC (not the claim) | 8% / x1.0 / 0.02 | 99% / x1.0 / 0.36 | 100% / x1.0 / 0.48 |
| cluster tool: load-locked chambers on a central robot (PUBLIC) | PUBLIC (not the claim) | 38% / x2.0 / 0.33 | 98% / x2.5 / 1.26 | 100% / x3.0 / 1.86 |
| cascade reactor with recycle (PUBLIC) | PUBLIC (not the claim) | 0% / x2.0 / 0.00 | 96% / x3.0 / 1.48 | 100% / x4.0 / 2.66 |
| the multi-chamber with canals and locks (staged gradients, liquid canals) | the | 18% / x1.0 / 0.09 | 89% / x2.7 / 1.20 | 98% / x3.9 / 3.33 |
| the multi-chamber + locks + funnel lid + web layout + spin (all the) | the | 36% / x1.1 / 0.17 | 90% / x3.0 / 1.21 | 98% / x4.7 / 3.58 |

Best public design per case: cluster tool: load-locked chambers on a central robot / cascade reactor with recycle / cascade reactor with recycle; best of the: multi-chamber + locks + funnel lid + web layout + spin / multi-chamber + locks + funnel lid + web layout + spin / multi-chamber + locks + funnel lid + web layout + spin; the over public: x0.51 / x0.82 / x1.34, winner public / public / the.

Honest reading: the public cluster tool and cascade reactor already do the load-lock and staged-vacuum part of the canal-and-lock idea, so the designs only pull ahead when the insulation, shock limit and lock leaks are good (best case); in the middle case a public cascade reactor edges the; in the worst case a public cluster tool wins. What is the in these combinations is the liquid canal, the staged temperature gradient, the funnel-to-one-spot geometry, the web layouts and the pulsed / centripetal flows as a combination; generic designs are public.

### 8e. Near-net-shape growth in a ported mold and large seed crystals 

** (mold with ports, near-net-shape) and (large seed crystal).** Earliest earlier words in the log: mold -> 'a molding method with filters... stack them kinda like templates' (answer to the film card; same family as stencils); seed / big crystal / slicing -> nothing earlier (is the first; the earlier 'sliced' is the nautilus shell, a different thing). Public physics; (A) assumed; worst / middle / best.

**Which part sections each route can fill through ports** (good = share of the part that fills evenly through the best port count / size / placement; time = hours to fill half the section):

| route | section | worst | mid | best |
|---|---|---|---|---|
| vapour infiltration (arsenic + boron gas through the ports) | thin strut / web / vein 1 mm | 0% at N=16, 500 h | 12% at N=40, 100 h | 99% at N=2, 25 h |
| vapour infiltration (arsenic + boron gas through the ports) | shell wall 2 mm | 0% at N=16, 1000 h | 8% at N=40, 200 h | 99% at N=2, 50 h |
| vapour infiltration (arsenic + boron gas through the ports) | block 5 mm | 0% at N=16, 2500 h | 3% at N=40, 500 h | 99% at N=2, 125 h |
| vapour infiltration (arsenic + boron gas through the ports) | thick 20 mm | 0% at N=16, 10000 h | 1% at N=40, 2000 h | 99% at N=2, 500 h |
| liquid / flux in the mold (the liquid trap) | thin strut / web / vein 1 mm | 99% at N=16, 100 h | 99% at N=2, 17 h | 99% at N=2, 5 h |
| liquid / flux in the mold (the liquid trap) | shell wall 2 mm | 99% at N=16, 200 h | 99% at N=2, 33 h | 99% at N=2, 10 h |
| liquid / flux in the mold (the liquid trap) | block 5 mm | 99% at N=16, 500 h | 99% at N=2, 83 h | 99% at N=2, 25 h |
| liquid / flux in the mold (the liquid trap) | thick 20 mm | 59% at N=16, 2000 h | 99% at N=2, 333 h | 99% at N=2, 100 h |
| powder in the mold + arsenic overpressure sinter | thin strut / web / vein 1 mm | 89% at N=2, 4 h | 94% at N=2, 4 h | 98% at N=2, 4 h |
| powder in the mold + arsenic overpressure sinter | shell wall 2 mm | 89% at N=2, 4 h | 94% at N=2, 4 h | 98% at N=2, 4 h |
| powder in the mold + arsenic overpressure sinter | block 5 mm | 89% at N=2, 4 h | 94% at N=2, 4 h | 98% at N=2, 4 h |
| powder in the mold + arsenic overpressure sinter | thick 20 mm | 89% at N=2, 4 h | 94% at N=2, 4 h | 98% at N=2, 4 h |

Reach of a port (mm), vapour / liquid / powder: worst: 0.03 / 6 / 300; mid: 0.63 / 31 / 300; best: 15.43 / 190 / 300. Honest reading: vapour infiltration cannot fill a thick solid through ports (the pores close at the skin first; reach is sub-millimetre in the worst and middle cases), so thick blocks go by the liquid / flux route or the powder + overpressure route, and the near-net vapour route belongs to thin struts, webs, veins and shells, which are the shapes. Two ports (one in, one out) are enough whenever the reach covers the part; more ports are only worth it when the reach is short. Fill time is the real limit for thick vapour parts (hundreds to thousands of hours).

**Port placement** (share of a 20 mm face served when each port serves a disc of radius 2 mm (worst) / 4 mm (mid) / 8 mm (best) (assumed so the pattern matters); sampled on a grid, not assumed):

| placement | worst: N=2 / 4 / 8 / 16 | mid: N=2 / 4 / 8 / 16 | best: N=2 / 4 / 8 / 16 |
|---|---|---|---|
| grid | 6% / 12% / 25% / 50% | 25% / 50% / 85% / 100% | 62% / 100% / 99% / 100% |
| random | 6% / 11% / 20% / 35% | 19% / 34% / 55% / 79% | 55% / 79% / 91% / 100% |
| clustered | 6% / 11% / 17% / 23% | 19% / 29% / 41% / 49% | 61% / 75% / 84% / 92% |
| ends_only | 6% / 6% / 6% / 6% | 20% / 20% / 20% / 20% | 66% / 66% / 66% / 66% |
| golden_angle (the golden ratio) | 6% / 13% / 25% / 48% | 25% / 47% / 76% / 90% | 70% / 93% / 100% / 100% |
| tree / vein (Murray branching tips) | 6% / 12% / 24% / 43% | 24% / 44% / 73% / 93% | 63% / 87% / 100% / 100% |

Honest reading: for a flat square face the plain grid covers the most once there are 4 or more ports; the golden-angle pattern is within a few points of it (and best with 2 ports in the best case); tree-tip placement is close behind; random and clustered patterns lose, and ends-only ports never reach the middle. The golden-angle layout earns its keep on round and spiral parts, not on a flat square one.

**Mold material: compatible with arsenic and boron at ~1250 K, and release** (compatibility 0-1; stress if the part is locked on the mold after cooling; release design = draft angle + non-wetting coating + split mold):

| mold material | CTE vs BAs (ppm/K) | worst: compat, stress after release design (GPa), release ok | mid: compat, stress after release design (GPa), release ok | best: compat, stress after release design (GPa), release ok | note |
|---|---|---|---|---|---|
| pyrolytic BN (pBN) crucible | -1.6 | 0.90, 0.33, no | 0.90, 0.26, no | 0.90, 0.15, yes | standard crucible for arsenide melts (GaAs / InP) -> public precedent; non-wetting |
| fused silica (quartz) ampoule | -3.5 | 0.20, 1.08, no | 0.20, 0.85, no | 0.20, 0.50, yes | standard As ampoule, but boron attacks SiO2 near 1300 K; softens; large CTE mismatch |
| graphite (coated with pBN or pyrolytic carbon) | +0.9 | 0.42, 0.03, yes | 0.42, 0.03, yes | 0.42, 0.03, yes | inert to As; porous (needs coating); boron carbide forms slowly above ~1400 K |
| silicon carbide | +0.3 | 0.45, 0.01, yes | 0.45, 0.01, yes | 0.45, 0.01, yes | CTE close to BAs; inert to As; can be dense; may bond to the part |
| alumina | +3.9 | 0.30, 0.15, no | 0.30, 0.15, yes | 0.30, 0.12, yes | inert to As, boron slowly reduces it; CTE far above BAs (part pulls away on cooling) |
| tungsten / molybdenum | +0.7 | 0.25, 0.03, yes | 0.25, 0.03, yes | 0.25, 0.02, yes | CTE close; borides form above ~1300 K; heavy and costly; arsenic attack weak |
| stainless steel / nickel alloy | +11.9 | 0.00, 0.45, no | 0.00, 0.45, no | 0.00, 0.36, yes | arsenic embrittles Fe / Ni; excluded |
| titanium | +4.9 | 0.00, 0.19, no | 0.00, 0.19, yes | 0.00, 0.15, yes | forms arsenides and borides; excluded |

Best mold material per case: silicon carbide / silicon carbide / pyrolytic BN (pBN) crucible. Pyrolytic BN is the public precedent for arsenide growth (crucibles for GaAs / InP); silicon carbide and tungsten match the expansion of BAs; fused silica is attacked by boron and mismatched; steel, nickel and titanium are excluded (arsenic and boron attack them). Release: a part that shrinks onto the mold (mold expands less) is held in compression, so use a split mold, a draft of 1-3 degrees and a non-wetting coating; a mold that expands more lets the part come free.

**The shapes as the mold** (liquid / flux route and vapour route; the two-port minimum is kept when reach allows):

| shape | section | worst: ports, good liquid (h) / good vapour (h) | mid: ports, good liquid (h) / good vapour (h) | best: ports, good liquid (h) / good vapour (h) |
|---|---|---|---|---|
| solid block (baseline) | block 5 mm | 16 ports, 99% (500 h) / 0% (2500 h) | 2 ports, 99% (83 h) / 3% (500 h) | 2 ports, 99% (25 h) / 99% (125 h) |
| golden-ratio shell | shell wall 2 mm | 16 ports, 99% (200 h) / 0% (1000 h) | 2 ports, 99% (33 h) / 8% (200 h) | 2 ports, 99% (10 h) / 99% (50 h) |
| tree / vein network | thin strut / web / vein 1 mm | 16 ports, 99% (100 h) / 0% (500 h) | 2 ports, 99% (17 h) / 12% (100 h) | 2 ports, 99% (5 h) / 99% (25 h) |
| web / lattice | thin strut / web / vein 1 mm | 16 ports, 99% (100 h) / 0% (500 h) | 2 ports, 99% (17 h) / 12% (100 h) | 2 ports, 99% (5 h) / 99% (25 h) |
| chambers + canals + locks | shell wall 2 mm | 16 ports, 99% (200 h) / 0% (1000 h) | 2 ports, 99% (33 h) / 8% (200 h) | 2 ports, 99% (10 h) / 99% (50 h) |

**Rebuild in place (feed the bonding ingredients again):** residual decomposed share of a layer that lost 20% in a hot run, after 0 / 1 / 3 / 5 feed cycles:

| feed | worst | mid | best |
|---|---|---|---|
| weak feed | 20.0% / 15.8% / 9.9% / 6.2% | 20.0% / 14.0% / 6.9% / 3.4% | 20.0% / 13.4% / 6.0% / 2.7% |
| typical feed | 20.0% / 11.6% / 3.9% / 1.3% | 20.0% / 8.0% / 1.3% / 0.2% | 20.0% / 6.8% / 0.8% / 0.1% |
| tuned feed | 20.0% / 7.4% / 1.0% / 0.1% | 20.0% / 2.0% / 0.0% / 0.0% | 20.0% / 0.4% / 0.0% / 0.0% |

**Large seed crystal .** Growth-rate sweep: defect density rises once the growth rate passes the critical rate (constitutional supercooling cells), and thermal conductivity falls with defects. Best rate that keeps at least 85% of the crystal's conductivity, and the fastest rate regardless of quality:

|  | worst | mid | best |
|---|---|---|---|
| best rate with quality kept (um/h) | 15 | 60 | 300 |
| defect density at that rate (/cm2) | 1.0e+05 | 2.6e+04 | 4.1e+04 |
| conductivity at that rate (W/mK) | 273 | 780 | 1249 |
| fastest rate, any quality (um/h), its k share | 15, 91% | 90, 79% | 500, 82% |

Seed size and orientation: hours to reach a 50 mm piece (growth normal to the seed face), face area and volume rate:

| seed | worst | mid | best |
|---|---|---|---|
| 2 mm <100> | 3200 h, 0.0 mm3/h | 800 h, 0.2 mm3/h | 160 h, 0.9 mm3/h |
| 5 mm <100> | 3000 h, 0.3 mm3/h | 750 h, 1.2 mm3/h | 150 h, 5.9 mm3/h |
| 10 mm <100> | 2667 h, 1.2 mm3/h | 667 h, 4.7 mm3/h | 133 h, 23.6 mm3/h |
| 10 mm <110> | 3137 h, 1.0 mm3/h | 784 h, 4.0 mm3/h | 157 h, 20.0 mm3/h |
| 10 mm <111> (faceted) | 4444 h, 0.7 mm3/h | 1111 h, 2.8 mm3/h | 222 h, 14.1 mm3/h |
| 20 mm <100> | 2000 h, 4.7 mm3/h | 500 h, 18.8 mm3/h | 100 h, 94.2 mm3/h |
| 30 mm <100> | 1333 h, 10.6 mm3/h | 333 h, 42.4 mm3/h | 67 h, 212.1 mm3/h |

Against growing without a seed (the largest random nucleus starts at 0.3 / 1 / 3 mm): the 30 mm seed reaches 50 mm x2.5 / x2.5 / x2.3 faster, and the growing face is x10000 / x900 / x100 larger, so the volume added per hour is that much higher. A tilted seed adds low-angle boundaries: conductivity at 0 / 1 / 3 / 10 degrees tilt (middle) 780 / 778 / 775 / 765 W/mK; seed defect density 1e2 to 1e6 /cm2 (middle) gives 800 / 798 / 780 / 635 / 222 W/mK, so a clean seed matters more than a big one.

**Grow-then-slice  and seed reuse:** a 20 mm boule gives 27 wafers of 0.5 mm with a 0.2 mm saw cut (29% of the grown thickness is lost to the cut). Retaining a seed slab and regrowing 10 mm per cycle skips the slow start; wafers per 100 h are the same at a fixed rate (8.6 in the middle case), but the wafer area per 100 h is 15 vs 0.0 cm2 / 61 vs 0.1 cm2 / 303 vs 3.0 cm2 seeded vs unseeded (worst / mid / best). Bigger pieces also cut the seams between assembled tiles : conductivity with seams at 0.03 / 0.3 / 3 / 20 mm pieces (middle film) 269 / 326 / 333 / 333 W/mK.

Honest limits: thick vapour parts take hundreds of hours; seeded growth is quality-limited by the critical rate and the seed's own defects; mold and seed numbers are (A) until the carry-forward tests (coupon infiltration, mold contact trials, rate-defect map, slicing test) are run.

### 8f. Rocket-engine, nozzle and heat-shield application track, PUBLIC inputs  and the six engine goals

** (rocket engines like Starship's, free information only) and (heat shield and space hardware).** Earliest earlier words in the log: Starship power pack #0080; '?' #0647; heat shield; rocket engines. Nothing earlier on engines, nozzles or hourglass shapes. **Every input in this section marked PUBLIC is free public information and not the claim; the pairings with the inventions are the combinations. Sims are first-order pointers, not proof. Rocket propulsion and thermal protection may fall under US export controls: the lawyer step must check before anything leaves the private files.**

**PUBLIC baseline (Raptor-2-class, from public sources):** full-flow staged combustion, liquid oxygen + liquid methane, mixture 3.6, chamber pressure 300 bar, thrust 2.26 MN sea level, Isp 327 s sea level / 350 s vacuum, sea-level area ratio 34.34, exit 1.3 m, flow 650 kg/s (LOX 510, methane 140), throttle 40-100%, 33 engines on the booster, regeneratively cooled chamber and bell (the hourglass: converging section, throat, diverging bell). Derived here (not published): throat area 0.0401 m2, diameter 0.226 m, area ratio check 33.1; Bartz gas-side coefficient 80 kW/m2K (+/-30%); characteristic velocity 1850 m/s (A). The baseline is calibrated so the plain engine's throat wall sits at 900 K in every case, because the real engine flies; worst / middle / best then differ in how much the ideas gain and in the heat-flux uncertainty.

**Nozzle (hourglass) physics, ideal gamma 1.2:**

| area ratio | exit Mach | exit pressure (bar) | ideal Isp vacuum (s) | ideal Isp sea level (s) | exit dia (m) |
|---|---|---|---|---|---|
| 10.0 | 3.28 | 3.761 | 329 | 322 | 0.71 |
| 20.0 | 3.76 | 1.521 | 343 | 331 | 1.01 |
| 34.3 | 4.13 | 0.760 | 353 | 331 | 1.32 |
| 60.0 | 4.52 | 0.375 | 362 | 323 | 1.75 |
| 90.0 | 4.81 | 0.225 | 367 | 310 | 2.14 |
| 150.0 | 5.19 | 0.119 | 373 | 277 | 2.77 |

**Throat wall: heat flux and gas-side wall temperature with the cooling shapes** (limit 1000 K for a copper-class wall; the shapes are the helix, tree / vein, root / web lattice-core and coated versions; film and transpiration are PUBLIC practice, the pulsed version is the pulsing):

| cooling | worst: heat flux MW/m2, wall K, margin K | mid: heat flux MW/m2, wall K, margin K | best: heat flux MW/m2, wall K, margin K | pump pressure drop x (middle) |
|---|---|---|---|---|
| plain channels (baseline) | 239, 900, +50 | 168, 900, +100 | 133, 900, +150 | x1.0 |
| helix channels | 241, 886, +64 | 173, 833, +167 | 142, 768, +282 | x1.6 |
| tree / vein channels | 241, 881, +69 | 176, 803, +197 | 146, 710, +340 | x1.0 |
| root / web lattice-core channels | 243, 860, +90 | 180, 750, +250 | 150, 639, +411 | x1.8 |
| coated tree + helix (the, coating keeps fins clean) | 242, 869, +81 | 179, 759, +241 | 150, 650, +400 | x1.7 |
| + film cooling 1% flow (PUBLIC practice) | 226, 837, +113 | 157, 737, +263 | 122, 622, +428 | x1.0 |
| + transpiration 0.5% of flow at the throat zone (PUBLIC concept) | 185, 723, +227 | 124, 618, +382 | 95, 518, +532 | x1.0 |
| + pulsed transpiration (the pulsing; saves the coolant share) | 191, 738, +212 | 136, 661, +339 | 114, 590, +460 | x1.0 |

Chamber-pressure ceiling (the pressure at which the throat wall reaches its limit, as a multiple of 300 bar): plain channels (baseline): 1.17 / 1.52 / 2.08; helix channels: 1.21 / 1.85 / 3.00; tree / vein channels: 1.23 / 2.01 / 3.38; root / web lattice-core channels: 1.30 / 2.26 / 3.83; coated tree + helix (the, coating keeps fins clean): 1.27 / 2.22 / 3.76; tree / vein + film (the + PUBLIC): 1.42 / 2.64 / 4.00 (worst / middle / best). Honest reading: more cooling raises the heat flux while it lowers the wall temperature; the shapes buy temperature margin, and the margin buys chamber pressure (more thrust from the same throat) or life.

**Chamber and nozzle material thermal limits** (plain channels, as the throat wall; thickness 0.7 mm for conductive metals, 0.35 mm for low-conductivity ones):

| material | k (middle) | limit K | worst: wall K, ok | mid: wall K, ok | best: wall K, ok | note |
|---|---|---|---|---|---|---|
| copper alloy (GRCop-class) | 330 | 1000 | 900, yes | 900, yes | 900, yes | standard chamber liner material for regen engines |
| stainless steel | 25 | 1100 | 2019, no | 1770, no | 1620, no | SpaceX is publicly reported to use stainless in Starship structures; engine wall materials are not published here (generic option) |
| nickel superalloy (Inconel-class) | 25 | 1250 | 2019, no | 1770, no | 1620, no | high strength, low conductivity |
| niobium alloy (C-103) radiative nozzle skirt | 45 | 1650 | 1615, no | 1429, yes | 1325, yes | radiation-cooled nozzle extension material (public use on vacuum engines) |
| carbon-carbon (radiation cooled) | 60 | 2200 | 1425, yes | 1280, yes | 1202, yes | oxidises in oxygen-rich gas; for fuel-rich / vacuum skirts |
| silicon carbide | 150 | 1900 | 1288, yes | 1177, yes | 1117, yes | passive oxide layer; brittle |
| ultra-high-temperature ceramic (ZrB2 / HfC class) | 70 | 2500 | 1329, yes | 1207, yes | 1142, yes | brittle, thermal shock |
| CVD diamond coat | 1200 | 900 | 579, yes | 688, yes | 740, yes | burns in oxygen above ~900 K; fuel-side only |
| the BAs (seeded piece, buried under a protective skin) | 780 | 1200 | 979, yes | 735, yes | 737, yes | decomposes above ~1200 K; oxidises; only as a buried spreader layer; k from s4_mold seeded growth |

The BAs as a buried spreader layer on a steel wall: worst: steel alone 2019 K, with a 0.2 mm BAs layer 1518 K; mid: steel alone 1770 K, with a 0.2 mm BAs layer 1315 K; best: steel alone 1620 K, with a 0.2 mm BAs layer 1224 K. a thin high-k layer cannot fix the resistance of a thick low-k wall; it helps spread heat sideways (hot-spot fins). BAs must stay below about 1200 K and away from hot oxygen, so it can only be a buried layer under a protective skin.

**Energy and systems pairings** (the heat-to-power, vacuum / radiative, light-channel, magnets, boost and slow-down):

|  | worst | mid | best |
|---|---|---|---|
| regenerative heat (MW) / coolant temperature rise (K) | 473 / 750 | 271 / 430 | 173 / 275 |
| heat to power (MW) vs pump shaft power (MW) | 30 vs 31 | 29 vs 31 | 27 vs 31 |
| MHD on seeded exhaust: power (MW), share of jet power | 0.06, 0.00% | 3.68, 0.10% | 73.63, 1.92% |
| radiative skirt temperature at area ratio 90, emissivity 0.6 / 0.9 / 0.95 (K) | 1962 / 1885 / 1874 | 1828 / 1754 / 1743 | 1735 / 1664 / 1654 |
| light-channel (radiative) cooling across a vacuum gap: share of the throat flux | 0.021% | 0.029% | 0.035% |
| wall temperature at throttle 40% / 70% / 100% / 110% (K) | 655 / 778 / 881 / 912 | 641 / 728 / 803 / 826 | 574 / 647 / 710 / 729 |
| 10% over-thrust: time until the wall reaches its limit with no coolant response (ms) vs wall time constant (ms) | 7 vs 5.0 | 111 vs 5.0 | 482 vs 5.0 |

Honest reading: heat-to-power duplicates what an expander-cycle turbine already does and is small hardware here; the MHD number needs seeded plasma and a 5-10 T magnet and costs jet power; light-channel cooling does nothing at the throat (the flux is thousands of times too small) but a high-emissivity skirt coating lowers the radiative skirt temperature; pulsed transpiration only works with valves faster than the wall time constant; an over-thrust boost has to be held by the coolant, not by thermal inertia.

**Combustion instability, multi-chambers:** speed of sound, first transverse and longitudinal mode, resonator size, and what many smaller chambers do:

|  | worst | mid | best |
|---|---|---|---|
| sound speed (m/s) | 1242 | 1308 | 1373 |
| 1T / 1L mode (Hz) | 1618 / 1553 | 1703 / 1635 | 1788 / 1716 |
| Helmholtz resonator volume per 1 cm2 neck (cm3) | 149 | 149 | 149 |
| 1 chambers: chamber dia (m), 1T (Hz), throat flux x, cooled area x | 0.45, 1618, x1.00, x1.0 | 0.45, 1703, x1.00, x1.0 | 0.45, 1788, x1.00, x1.0 |
| 4 chambers: chamber dia (m), 1T (Hz), throat flux x, cooled area x | 0.23, 3236, x1.15, x2.0 | 0.23, 3407, x1.15, x2.0 | 0.23, 3577, x1.15, x2.0 |
| 7 chambers: chamber dia (m), 1T (Hz), throat flux x, cooled area x | 0.17, 4281, x1.21, x2.6 | 0.17, 4507, x1.21, x2.6 | 0.17, 4732, x1.21, x2.6 |
| 33 chambers: chamber dia (m), 1T (Hz), throat flux x, cooled area x | 0.08, 9296, x1.42, x5.7 | 0.08, 9785, x1.42, x5.7 | 0.08, 10274, x1.42, x5.7 |

passive Helmholtz / baffle dampers tuned to the 1T mode are public practice; active sound cancellation (the sound idea) is limited by 3600 K gas and valve bandwidth; more, smaller chambers raise the transverse mode frequency and raise the throat flux as D^-0.2.

**Coolant media (conduits, fluids and gases):** same 2 mm channel and speed, middle case:

| coolant | h (kW/m2K) | friction drop over 0.3 m (bar) | note |
|---|---|---|---|
| methane (supercritical) | 132 | 24.3 | baseline coolant on Raptor |
| hydrogen | 122 | 4.9 | best coolant known (real hydrogen engines run it much faster than the 60 m/s used here for equal comparison); not stored on Starship |
| liquid oxygen | 102 | 81.0 | oxidiser cooling is unsafe with copper (fire risk) |
| kerosene (RP-1) | 73 | 64.8 | coking above ~560 K |
| water / glycol slurry (the phase-change slurry) | 161 | 81.0 | heavy; ground-test or ship loops, not flight chambers |

**Heat-shield tile :** 40 mm silica-class tile on a 4 mm steel hull, triangular heating pulse (peak 1.2 / 0.8 / 0.5 MW/m2 for worst / middle / best, 500-700 s), surface re-radiates; values are PUBLIC-style assumptions, not Starship data:

| option | worst: surface K, hull back-face K | mid: surface K, hull back-face K | best: surface K, hull back-face K |
|---|---|---|---|
| baseline | 1928, 474 | 1767, 472 | 1593, 460 |
| high emissivity (the coating, 0.95) | 1884, 465 | 1726, 463 | 1556, 452 |
| BAs / graphite spreading layer (hot-spot fins) | 1885, 467 | 1659, 452 | 1419, 427 |
| vacuum-foil / aerogel backing (the vacuum idea) | 1929, 456 | 1769, 426 | 1597, 389 |
| transpiration / sweat layer 0.3% mass (PUBLIC concept) | 1838, 458 | 1578, 437 | 1327, 410 |
| phase-change layer behind the tile (the heat store) | 1928, 447 | 1767, 425 | 1593, 402 |
| staged slow-down (the boost / slow-down: peak -20%, 25% longer) | 1839, 494 | 1684, 491 | 1517, 477 |
| coolant plate behind the tile (the channels + heat-to-power sink) | 1928, 350 | 1767, 350 | 1593, 350 |
| combined (emissivity + vacuum backing + spreading + PCM) | 1842, 419 | 1621, 376 | 1388, 342 |

Honest reading: emissivity and spreading lower the surface temperature; a coolant plate behind the tile holds the hull near 350 K; staged slow-down lowers the surface peak but a longer pulse lets more heat soak through, so the hull gets warmer (worse) unless a sink is present; transpiration is a PUBLIC concept and costs coolant mass.

**The six engine goals (flash-card answers,  'Keep all for step 4'; no new typed ideas, so each uses only the logged ideas plus PUBLIC basics):**

| goal | worst | mid | best | what it uses |
|---|---|---|---|---|
| 1 hottest part from melting: throat wall margin to the limit, plain vs best of the (K) | +50 vs +124 | +100 vs +302 | +150 vs +478 | the coated tree / vein / helix / root channels, PUBLIC film cooling |
| 2 many flights without repairs: relative thermal-fatigue life, the channels / 0.5 mm wall / seeded BAs wall | x0.98 / x1.59 / x0.75 | x0.88 / x1.59 / x4.17 | x0.76 / x1.52 / x13.13 | the channels, BAs; rebuild in place  as the repair route, not quantified |
| 3 more push from the same fuel: chamber-pressure multiple, area ratio, vacuum Isp gain (s, %) | x1.46, AR 48, +5.9 s, +1.7% | x1.60, AR 53, +7.3 s, +2.1% | x1.60, AR 53, +7.3 s, +2.1% | the cooling ceiling lets the pressure rise at the same bell size; pulsed transpiration cuts the film Isp cost 0.80% to 0.72% / 0.50% to 0.38% / 0.30% to 0.18% |
| 4 reentry protection: hull back-face and surface cut by the combined the options (K) | -56 / -86 | -97 / -146 | -119 / -205 | the emissivity, vacuum backing, spreading, heat store; coolant plate |
| 5 lighter without weaker: jacket mass at equal bending stiffness, engine thrust-to-weight gain | 0.45x, T/W x1.23 | 0.30x, T/W x1.29 | 0.22x, T/W x1.29 | the web / lattice core; pressure ceiling shrinks the engine |
| 6 catching problems before they fail: smallest stiffness loss a monitor sees (%), instability warning (ms) | 0.20%, 5 ms | 0.06%, 11 ms | 0.02%, 27 ms | the sound / frequency methods, optical links, security stack |

Honest notes: goal 2 shows the channel shapes alone do not extend thermal-fatigue life (more cooling raises the heat flux and the temperature difference across the wall; only a thinner or more conductive wall helps, and the seeded-BAs wall helps a lot only if it survives); goal 3 comes from the pressure ceiling and a bigger area ratio, not from new chemistry; goal 6 gives a warning of tens of milliseconds for an instability, so it needs an automatic cut-off.

**Every invention and material applied (or honestly not applicable):**

| the invention / material | rocket application | sim | status |
|---|---|---|---|
| The coated channels in tree / vein / root / helix shapes | regenerative chamber / throat cooling | throat | PAIRED |
| Prisms / light-channel cooling (heat as light) | radiative coupling at the throat; radiative nozzle skirt; high-emissivity coatings | system light_channel, skirt_equilibrium_T; heatshield emissivity | PAIRED (throat: negligible; skirt and shield: useful) |
| Heat to power (waste heat, TEG / small engine) | regenerative heat to electric power | system heat_to_power | PAIRED (small vs pump power) |
| Pulsing instead of constant flow | pulsed transpiration / film, burst converters | throat pulsed transpiration; system wall time constant | PAIRED (needs valves faster than the wall time constant) |
| BAs and the new materials (seeded pieces, molds, fills, films) | throat insert / spreader layer, tile spreading layer, near-net-shape inserts | throat materials; heatshield spreading layer; s4_mold | PAIRED (BAs must stay below ~1200 K and away from oxygen) |
| Multi-chambers, canals and locks, webs | many smaller chambers / engines, staged start-up valves, lattice-core cooling jackets | instability multi_chamber; throat web channels | PAIRED |
| Magnets | MHD power from seeded exhaust; magnetic damping; magnetic shielding | system mhd | PAIRED (needs seeding and a 5-10 T magnet; costs jet power) |
| Vacuum and radiative ideas | radiative nozzle extension; vacuum-foil insulation of propellant tanks and tile backing | system skirt; heatshield vacuum backing | PAIRED |
| Fluid and gas conduits (new coolant media) | coolant choice and conduit merit | coolants | PAIRED |
| Boost and slow-down points | throttle 40-100%, short over-thrust, staged slow-down in entry | system throttle and boost; heatshield staged slow-down | PAIRED |
| Sound / frequency methods | combustion-instability damping (Helmholtz / baffle; active control) | instability | PAIRED (public practice; active control is limited) |
| AC/DC, pendulum, regenerative recovery | electric turbopump drive, regenerative braking of gimbal actuators | not simulated: Raptor uses turbine-driven pumps; regenerative recovery covered by heat_to_power | NOT APPLICABLE (honest) |
| Gravity / spin ring, superfluids, ion wind | no first-order role in a chemical engine | - | NOT APPLICABLE (honest) |
| Prism optical memory / data lanes | engine health monitoring links | - | NOT APPLICABLE (no thermal role) |
| Syldrun / security | flight-computer lane: nothing engine-specific | - | NOT APPLICABLE |

**The card answers (2:18, 2:20 and): every option kept (''.** Parts, fuels, priorities, throat, weight, clog / wear, shield excess heat, material temperature limits, combustion instability, melting, many flights, more push, reentry, lighter, catching problems are all covered by the sims above and below, using only the logged ideas plus PUBLIC basics; no new ideas are on record from these cards. Filing is not decided here.

**Fuels, all kept (PUBLIC typical values, assumed):** vacuum Isp, bulk density, throat wall with plain and with the coated channels, and whether the coolant-side wall stays under the coking onset:

| propellant pair | Isp vac (s) | bulk density | worst: wall K plain / the, coking ok | mid: wall K plain / the, coking ok | best: wall K plain / the, coking ok | note |
|---|---|---|---|---|---|---|
| liquid methane / LOX (Raptor class) | 363 | 0.83 | 900 / 869, yes | 900 / 759, yes | 900 / 650, yes | baseline; clean burning, little coking |
| liquid hydrogen / LOX | 455 | 0.32 | 827 / 799, yes | 826 / 699, yes | 824 / 599, yes | best Isp; huge tanks; leaks easily; SSME-class heat flux at 207 bar |
| kerosene (RP-1) / LOX | 350 | 1.03 | 968 / 934, yes | 968 / 817, yes | 969 / 700, yes | dense and easy; coking limits the coolant-side wall temperature |
| ethanol / LOX (older, benign) | 310 | 0.99 | 813 / 785, yes | 811 / 687, yes | 810 / 588, yes | lower Isp, easier cooling |
| NTO / hydrazine-class (hypergolic, storable) | 335 | 1.18 | 859 / 829, yes | 857 / 725, yes | 856 / 621, yes | no igniter; toxic; storable for space |
| liquid ammonia / LOX (carbon-free, public research) | 320 | 0.78 | 730 / 706, yes | 727 / 618, yes | 724 / 530, yes | no soot; lower Isp; toxic |

**Engine parts, all kept:**

| part | the ideas that apply | sim | status |
|---|---|---|---|
| injector plate and swirl injectors | root / web / lattice manifold; tree / vein feed | throat lattice channels; webs | PAIRED |
| main combustion chamber wall | coated tree / vein / helix channels; BAs buried spreader | throat, goals 1-2 | PAIRED |
| throat (the narrowest part of the hourglass) | the channel shapes, film / pulsed transpiration, high-k insert | throat, goals 1-3 | PAIRED |
| bell nozzle and radiative skirt | high-emissivity coating, radiative control, vacuum foil, light-channel link | system skirt / light channel | PAIRED |
| preburners and turbopumps | heat-to-power, AC/DC drive not used; pulsed / staged pressure (canals and locks) | system heat_to_power; vessel staged_paths | PARTLY (turbomachinery is not modelled) |
| valves, igniters and plumbing | canals and locks (staged gates), pulsing | system boost; vessel canals | PARTLY |
| gimbal and structure | web / lattice cores, sandwich jackets | goals 5 | PAIRED |
| engine cluster (33 on the booster) | the multi-chambers | instability multi_chamber | PAIRED |
| heat-shield tiles and hull | the emissivity, spreading, heat store, vacuum backing, coolant plate, staged slow-down | heatshield | PAIRED |
| health monitoring | the sound / frequency methods, optical links, security stack | goals 6 | PAIRED |

**Priorities, all kept (every priority ranks the options in turn; 'equal weight' multiplies margin, life, push, lightness and pump power):**

| priority | worst | mid | best |
|---|---|---|---|
| melting margin | the channels + thinner wall | the channels + thinner wall | the channels + thinner wall |
| many flights | the channels + thinner wall | the channels + thinner wall | the channels + thinner wall |
| more push | the channels + higher chamber pressure | the channels + higher chamber pressure | the channels + higher chamber pressure |
| light weight | everything (the channels + thin wall + pressure + lattice) | everything (the channels + thin wall + pressure + lattice) | everything (the channels + thin wall + pressure + lattice) |
| low pump power | plain (baseline) | plain (baseline) | plain (baseline) |
| equal weight (best overall) | the channels + thinner wall | the channels + thinner wall | the channels + thinner wall |

Option numbers (middle case): plain (baseline): margin +100 K, life x1.00, Isp +0.0 s, mass x1.00, pump x1.0; the coated channels: margin +241 K, life x0.88, Isp +0.0 s, mass x1.00, pump x1.7; the channels + thinner wall: margin +261 K, life x1.59, Isp +0.0 s, mass x0.97, pump x1.7; the channels + higher chamber pressure: margin +0 K, life x0.61, Isp +7.3 s, mass x0.77, pump x2.4; the channels + lattice jacket: margin +241 K, life x0.88, Isp +0.0 s, mass x0.65, pump x1.7; everything (the channels + thin wall + pressure + lattice): margin +0 K, life x1.11, Isp +7.3 s, mass x0.50, pump x2.4.

**Clog / wear:** narrow channels foul faster (pressure drop grows as the fifth power of the diameter loss):

| channel | worst: fouling um, pressure drop x | mid: fouling um, pressure drop x | best: fouling um, pressure drop x |
|---|---|---|---|
| 2.0 mm channel | 50, x1.29 | 20, x1.11 | 5, x1.03 |
| 1.0 mm channel | 50, x1.69 | 20, x1.23 | 5, x1.05 |
| 0.5 mm channel | 50, x3.05 | 20, x1.52 | 5, x1.11 |
| 0.3 mm channel | 50, x7.59 | 20, x2.05 | 5, x1.18 |

fouling and coking are public failure modes; narrow tree / vein channels clog sooner (pressure drop ~ d^-5), so they need filters and a clean fuel; the coating is meant to keep fins clean (not proven).

**The throat ('neck'): how, where and in which direction it wears (PUBLIC mechanisms, assumed rates):**

- How:
  - thermal-cycle ratcheting ('doghouse'): each flight the hot wall is squeezed in compression while hot and pulled in tension on cool-down, and the strain accumulates in the hoop direction, thinning the hot-gas wall over the channel centre until a crack opens at the tip
  - gas-side oxidation / erosion: a thin oxide or blanched layer forms and flakes away; the rate rises sharply with wall temperature (Arrhenius)
  - fouling / coking inside the channel (carbon or deposits) raises the wall temperature locally and feeds the first two
  - hot streaks from uneven injection draw lines of faster wear along the flow direction
- Where:
  - axially: the gas-side heat flux peaks at the throat, and in this model the hottest wall is at the throat (throat); the coolant arrives warmer from the chamber side, so real hot spots can sit slightly on the chamber side of the throat, which this first-order model does not resolve
  - circumferentially: over the middle of each cooling channel (the ligament between ribs is the thinnest), and on lines under hot injector streaks
- Direction:
  - radially: the hot-gas wall thins and bulges INTO the chamber (toward the hot gas) while the cold side stays; the surface recedes from the gas side outward, so the throat diameter slowly grows (thrust and chamber pressure drift down)
  - cracks open at the hot-gas-side tip of the bulge and run along the channel (axially); a crack through the ligament leaks coolant into the chamber (a leak, not usually an explosion)

Wall temperature at the throat and the oxidation / erosion recession (a rate relative to the plain channel; the wall-thinning 'doghouse' mechanism is separate and shown by the fatigue-life goal above). Flights to lose 1% of the throat diameter by recession alone, capped:

| channel option | worst: wall K, rate x, flights | mid: wall K, rate x, flights | best: wall K, rate x, flights |
|---|---|---|---|
| plain channels (baseline) | 900, x1.00, 2,259 | 900, x1.00, 7,530 | 900, x1.00, 22,591 |
| tree / vein channels | 881, x0.64, 3,515 | 803, x0.09, 85,371 | 710, x0.00, >100,000 (other wear dominates) |
| root / web lattice-core channels | 860, x0.39, 5,764 | 750, x0.02, >100,000 (other wear dominates) | 639, x0.00, >100,000 (other wear dominates) |
| coated tree + helix (the, coating keeps fins clean) | 869, x0.49, 4,658 | 759, x0.02, >100,000 (other wear dominates) | 650, x0.00, >100,000 (other wear dominates) |

Wall temperature by station (middle case, plain channels): nozzle skirt end 7 MW/m2, 120 K; nozzle mid 21 MW/m2, 199 K; nozzle near throat (diverging) 90 MW/m2, 525 K; throat 168 MW/m2, 900 K; converging section 99 MW/m2, 651 K; chamber near throat 63 MW/m2, 573 K; chamber near injector 54 MW/m2, 669 K.

mechanism descriptions are public (the 'doghouse' failure mode of reusable regeneratively cooled chambers); the recession numbers are order-of-magnitude assumptions (A) scaled by wall temperature; not Starship's real wear data.


### 8g. The throat ideas: tree / root / vein channels with BAs, rifled swirl wall, self-sealing sheets, magnets, the BAs methods, suction; and every engine / throat combination 

**The throat ideas :** tree / root / vein channels plus BAs, a rifled or helical swirl wall, thin self-sealing sheets with liquid fed through the channels, magnetic forces, the BAs making methods used to build the throat, and suction. Each is a module with worst / middle / best. PUBLIC overlaps are flagged in each note; the combinations stay the. Wear numbers are first-order (assumed rates), and the oxidation-only 'flights' are capped.

**Module 1 tree, root and vein channels plus BAs at the throat**

PUBLIC overlap: PUBLIC: regeneratively cooled channels, high-conductivity liners (copper alloys), branching-channel heat exchangers; the coated shapes and BAs layer are the

| option | worst: wall K, wear x, life x | mid: wall K, wear x, life x | best: wall K, wear x, life x |
|---|---|---|---|
| plain channels (baseline) | 900, x1.00, x1.00 | 900, x1.00, x1.00 | 900, x1.00, x1.00 |
| tree / vein channels | 881, x0.64, x0.99 | 803, x0.09, x0.91 | 710, x0.00, x0.81 |
| root / web lattice-core channels | 860, x0.39, x0.97 | 750, x0.02, x0.87 | 639, x0.00, x0.75 |
| root channels + 0.2 mm BAs spreader layer at the throat | 884, x0.69, x0.99 | 699, x0.00, x0.83 | 582, x0.00, x0.71 |
| root channels + BAs as the throat wall (k from seeded growth) | 941, x2.42, x0.75 | 559, x0.00, x4.13 | 428, x0.00, x12.96 |

a BAs layer or wall must stay under about 1200 K (decomposition); the margin is shown; BAs against hot oxygen-rich or methane-rich gas is untested.

**Module 2 rifled / helical screw-shaped throat or nozzle wall that swirls the flow**

PUBLIC overlap: PUBLIC: swirl / vortex injection, swirl combustors, rifled and helical channels, film cooling; the helix words (#0803 coated helix channels; earlier screw / helix ideas) and the throat use are the

| option | worst: peak wall K, wear vs no swirl, thrust loss % | mid: peak wall K, wear vs no swirl, thrust loss % | best: peak wall K, wear vs no swirl, thrust loss % |
|---|---|---|---|
| swirl number 0.00 | 900, x1.00, 0.0 | 900, x1.00, 0.0 | 900, x1.00, 0.0 |
| swirl number 0.05 | 936, x1.96, 1.5 | 909, x0.97, 1.0 | 887, x0.49, 0.6 |
| swirl number 0.10 | 976, x3.93, 6.0 | 930, x1.27, 4.0 | 895, x0.45, 2.5 |
| swirl number 0.20 | 1061, x14.96, 24.0 | 988, x2.96, 16.0 | 929, x0.63, 10.0 |
| swirl number 0.30 | 1151, x49.51, 54.0 | 1054, x7.43, 36.0 | 971, x1.08, 22.5 |
| helix coolant channels (the, earlier helix words) | 886, x0.74, 0 | 833, x0.20, 0 | 768, x0.03, 0 |

Best swirl per case: worst: swirl number 0.00; mid: swirl number 0.05; best: swirl number 0.10.

swirl spreads wear and flattens streaks but costs thrust; small swirl wins, large swirl loses (first-order).

**Module 3 thin sacrificial / self-sealing sheet layers over breaches, liquid fed through the channel shapes**

PUBLIC overlap: PUBLIC: self-healing coatings, sacrificial layers, melt-seal and transpiration practice; the sheets-that-weld-shut over holes in the cooled liner, fed by the channel shapes, are the

| sheet | worst: seal ms / growth ms, wins | mid: seal ms / growth ms, wins | best: seal ms / growth ms, wins |
|---|---|---|---|
| aluminium sheet, 0.05 mm | 0.09 / 32, no | 0.14 / 71, no | 0.21 / 166, yes |
| aluminium sheet, 0.10 mm | 0.17 / 32, no | 0.28 / 71, no | 0.41 / 166, yes |
| aluminium sheet, 0.20 mm | 0.34 / 32, no | 0.56 / 71, no | 0.83 / 166, yes |
| copper sheet, 0.10 mm | 0.61 / 32, yes | 0.96 / 71, yes | 1.35 / 166, yes |
| nickel sheet, 0.10 mm | 1.28 / 32, yes | 2.03 / 71, yes | 2.87 / 166, yes |
| stainless sheet, 0.10 mm | 1.15 / 32, yes | 1.82 / 71, yes | 2.58 / 166, yes |
| niobium sheet, 0.10 mm | 4.79 / 32, yes | 11.51 / 71, yes | 34.90 / 166, yes |

Sealing options that win in each case: worst: 12 of 15; mid: 12 of 15; best: 15 of 15; leak limit radius 3.68 mm. Aluminium melts too close to the wall temperature and fails in worst and middle.

seal time = time to melt the sheet thickness; it must beat the time for the hole to reach the leak limit; the coolant leak shield and the 3x jet heating are assumptions; sheets must not melt in normal running.

**Module 4 magnetic forces (MHD, magnetic flow control of the ionized exhaust)**

PUBLIC overlap: PUBLIC: MHD generators and accelerators, MHD nozzles / flow control, seeded plasma (cesium, potassium); the magnet ideas (#0734 and later) and the throat pairing are the

| setting | interaction number | Hall parameter | heat flux cut % |
|---|---|---|---|
| unseeded gas, 1 T | 0.0000 | 0.18 | 0.01 |
| light seeding, 3 T | 0.0011 | 0.53 | 0.55 |
| heavy seeding, 5 T (superconducting) | 0.0308 | 0.88 | 13.36 |
| heavy seeding, 20 T (extreme) | 0.4933 | 3.52 | 71.15 |
| this case's setting | 0.0011 | 0.53 | 0.55 |

Field needed for an interaction number of 1 with heavy seeding: 28 T.

the exhaust is only weakly ionized and the flow is fast, so the interaction number stays tiny at realistic fields: magnetic forces barely change throat heating; they help more as a power extractor (heat to power) than as a wall shield.

**Module 5 the BAs making methods applied to building the throat**

PUBLIC overlap: PUBLIC: segmented ceramic nozzle inserts, ceramic-in-metal joints, arsenide crystal growth practice; the multi-chamber, recapture, ported-mold and seeded methods are the

| item | worst | mid | best |
|---|---|---|---|
| BAs segments for one ring (50 mm) | 15 | 15 | 15 |
| furnace batches for one ring | 4 | 2 | 1 |
| furnaces for a month of 40 rings | 278 | 24 | 2 |
| thermal-expansion strain with copper jacket (%) | 0.79 | 0.79 | 0.79 |
| throat wall K with the BAs ring + root channels | 941 | 559 | 428 |

a BAs throat ring is a buried or floating insert, never the pressure wall; growth time and mismatch decide feasibility.

**Module 6 suction through a porous throat wall **

PUBLIC overlap: PUBLIC: boundary-layer suction (aircraft laminar flow control, hypersonic inlets) and porous-wall transpiration; the throat use with the channels is the

| suction | worst: wall K, flux cut %, Isp cost % | mid: wall K, flux cut %, Isp cost % | best: wall K, flux cut %, Isp cost % |
|---|---|---|---|
| suction 0.0% of the flow | 881, 0.0, 0.00 | 803, 0.0, 0.00 | 710, 0.0, 0.00 |
| suction 0.2% of the flow | 830, 7.4, 0.20 | 682, 19.4, 0.12 | 504, 37.5, 0.08 |
| suction 0.5% of the flow | 767, 16.7, 0.50 | 569, 37.5, 0.30 | 380, 60.0, 0.20 |
| suction 1.0% of the flow | 686, 28.6, 1.00 | 463, 54.5, 0.60 | 297, 75.0, 0.40 |

the bled gas must be dumped or recycled; the cost is a small thrust loss and extra pump load; the benefit is a thinner hot boundary layer.


**Every combination of the engine and throat options was tested (full product, nothing left out for volume): 5,598,720 combinations across worst / middle / best** (channel shape x BAs x film x transpiration x self-sealing sheets x swirl x magnets x suction x thin wall x multi-chamber x chamber pressure x five system add-ons). Before this run only each idea alone and a few hand-picked stacks had been tested; the rest are cycled in under. Scores are first-order pointers (score = log-scaled wear gain x root of fatigue life x thrust kept x push x 1/sqrt(pump pressure drop) / mass); an infeasible wall scores 0.

| case | combinations | feasible | infeasible (wall too hot) | beat the plain baseline | best vs baseline | best combination |
|---|---|---|---|---|---|---|
| worst | 1,866,240 | 1,523,360 | 342,880 | 1,241,658 | x8.5 | plain channels (baseline) / BAs 0.2 mm buried layer / film cooling (PUBLIC) / steady transpiration (PUBLIC) / self-sealing sheets (the, Cu 0.1 mm) / swirl 0.0 / 5 T seeded (the magnets) / boundary-layer suction through a porous throat wall  / wall 0.5 mm / 1 chambers / Pc x1.4 / heat to power, sound / optical / Syldrun monitor lane, AC/DC pendulum recovery, radiative skirt |
| mid | 1,866,240 | 1,861,600 | 4,640 | 1,827,650 | x16.8 | plain channels (baseline) / BAs wall (seeded k) / film cooling (PUBLIC) / steady transpiration (PUBLIC) / self-sealing sheets (the, Cu 0.1 mm) / swirl 0.0 / no magnets / no suction / wall 0.5 mm / 4 chambers / Pc x1.4 / heat to power, sound / optical / Syldrun monitor lane, AC/DC pendulum recovery, radiative skirt |
| best | 1,866,240 | 1,865,856 | 384 | 1,856,484 | x17.8 | tree / vein channels / BAs wall (seeded k) / no film / no transpiration / self-sealing sheets (the, Cu 0.1 mm) / swirl 0.0 / no magnets / no suction / wall 0.5 mm / 4 chambers / Pc x1.4 / heat to power, sound / optical / Syldrun monitor lane, AC/DC pendulum recovery, radiative skirt |

**Top five in the middle case:**

| score | channel | BAs | film | transpiration | sheets | swirl | magnets | suction | wall mm | chambers | Pc x |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 16.8 | plain channels (baseline) | BAs wall (seeded k) | film cooling | steady transpira | self-sealing | 0.0 | no magnets | no suction | 0.5 | 4 | 1.4 |
| 16.8 | plain channels (baseline) | BAs wall (seeded k) | film cooling | steady transpira | self-sealing | 0.0 | no magnets | no suction | 0.5 | 4 | 1.4 |
| 16.8 | plain channels (baseline) | BAs wall (seeded k) | no film | steady transpira | self-sealing | 0.0 | no magnets | boundary-layer | 0.5 | 4 | 1.4 |
| 16.8 | plain channels (baseline) | BAs wall (seeded k) | no film | steady transpira | self-sealing | 0.0 | no magnets | boundary-layer | 0.5 | 4 | 1.4 |
| 16.8 | tree / vein channels | BAs wall (seeded k) | no film | steady transpira | self-sealing | 0.0 | no magnets | boundary-layer | 0.5 | 4 | 1.4 |

**Where each option stands (best score among the combinations that contain it, middle case; 'in top 100' counts the first hundred):**

| option | combinations | best score | mean score | in the best combination | in top 100 | best score worst | best score best |
|---|---|---|---|---|---|---|---|
| channel = plain channels (baseline) | 373,248 | 16.8 | 7.0 | yes | 56 | 8.5 | 16.9 |
| channel = helix channels | 373,248 | 13.3 | 5.8 | no | 0 | 6.0 | 14.8 |
| channel = tree / vein channels | 373,248 | 16.8 | 7.4 | no | 44 | 7.7 | 17.8 |
| channel = root / web lattice-core channels | 373,248 | 12.5 | 5.5 | no | 0 | 5.3 | 14.3 |
| channel = coated tree + helix (the, coating keeps fins clean) | 373,248 | 12.9 | 5.6 | no | 0 | 5.7 | 14.8 |
| bas = none | 622,080 | 12.1 | 4.3 | no | 0 | 8.4 | 17.0 |
| bas = BAs 0.2 mm buried layer | 622,080 | 11.9 | 4.5 | no | 0 | 8.5 | 17.0 |
| bas = BAs wall (seeded k) | 622,080 | 16.8 | 10.0 | yes | 100 | 7.3 | 17.8 |
| film = no film | 933,120 | 16.8 | 5.9 | no | 50 | 8.1 | 17.8 |
| film = film cooling (PUBLIC) | 933,120 | 16.8 | 6.7 | yes | 50 | 8.5 | 17.8 |
| transp = no transpiration | 622,080 | 16.2 | 4.8 | no | 0 | 6.7 | 17.8 |
| transp = steady transpiration (PUBLIC) | 622,080 | 16.8 | 7.3 | yes | 72 | 8.5 | 17.8 |
| transp = pulsed transpiration (the pulsing) | 622,080 | 16.7 | 6.7 | no | 28 | 8.3 | 17.8 |
| sheets = no sheets | 933,120 | 16.1 | 6.1 | no | 0 | 8.1 | 17.1 |
| sheets = self-sealing sheets (the, Cu 0.1 mm) | 933,120 | 16.8 | 6.4 | yes | 100 | 8.5 | 17.8 |
| swirl = 0.0 | 622,080 | 16.8 | 6.7 | yes | 98 | 8.5 | 17.8 |
| swirl = 0.05 | 622,080 | 16.6 | 6.3 | no | 2 | 7.8 | 17.7 |
| swirl = 0.1 | 622,080 | 16.0 | 5.8 | no | 0 | 7.0 | 17.4 |
| magnets = no magnets | 622,080 | 16.8 | 6.0 | yes | 100 | 7.7 | 17.8 |
| magnets = 3 T seeded (the magnets) | 622,080 | 16.5 | 5.9 | no | 0 | 7.6 | 17.6 |
| magnets = 5 T seeded (the magnets) | 622,080 | 16.4 | 6.8 | no | 0 | 8.5 | 17.3 |
| wall_mm = 0.7 | 933,120 | 16.6 | 5.3 | no | 0 | 6.6 | 17.8 |
| wall_mm = 0.5 | 933,120 | 16.8 | 7.2 | yes | 100 | 8.5 | 17.8 |
| chambers = 1 | 622,080 | 16.8 | 7.0 | no | 44 | 8.5 | 17.7 |
| chambers = 4 | 622,080 | 16.8 | 6.1 | yes | 56 | 7.5 | 17.8 |
| chambers = 7 | 622,080 | 16.6 | 5.6 | no | 0 | 7.0 | 17.6 |
| pc_x = 1.0 | 622,080 | 13.8 | 6.3 | no | 0 | 8.3 | 14.6 |
| pc_x = 1.2 | 622,080 | 15.4 | 6.3 | no | 0 | 8.5 | 16.3 |
| pc_x = 1.4 | 622,080 | 16.8 | 6.2 | yes | 100 | 8.5 | 17.8 |
| suction = no suction | 933,120 | 16.8 | 5.7 | yes | 42 | 8.2 | 17.8 |
| suction = boundary-layer suction through a porous throat wall  | 933,120 | 16.8 | 6.8 | no | 58 | 8.5 | 17.7 |
| add-on: heat to power | 933,120 | 16.8 | 6.3 | yes | 94 | 8.5 | 17.8 |
| add-on: prism light channels | 933,120 | 16.8 | 6.3 | no | 50 | 8.5 | 17.8 |
| add-on: sound / optical / Syldrun monitor lane | 933,120 | 16.8 | 6.3 | yes | 100 | 8.5 | 17.8 |
| add-on: AC/DC pendulum recovery | 933,120 | 16.8 | 6.3 | yes | 72 | 8.5 | 17.8 |
| add-on: radiative skirt | 933,120 | 16.8 | 6.3 | yes | 60 | 8.5 | 17.8 |

Every option appears in hundreds of thousands of tested combinations, so each of the ideas here was tested inside combinations, not only alone. Options that are not in the best combination are listed in the appendix with their scores.


### 8h. VEHICLE-SHAPE track: new vehicle shapes, umbrella, fins, vents, eggs (-)

**VEHICLE-SHAPE track (new vehicle design;  umbrella;  umbrella on top of the bullet / reverse-cone shape;  egg shapes;  question 'does more surface area spread heat better or worse';  suction).** First-order re-entry heating with worst / middle / best. PUBLIC overlaps flagged below; the combinations stay the.

**PUBLIC physics, stated honestly:**

- PUBLIC: blunt bodies lower the peak stagnation heat flux (Sutton-Graves, about 1/sqrt(nose radius)) and sharp points concentrate it; a sharp tip needs a blunted or ablative cap
- PUBLIC: a lower ballistic coefficient (more drag per mass) decelerates higher up and lowers the peak flux (Allen-Eggers); umbrella / inflatable decelerators (NASA ADEPT, HIAD) do exactly this
- PUBLIC: deployable radiators and extendable fins are used on spacecraft; Starship already has flaps and (on the tower) catch pins; film, transpiration, suction and opposing-jet cooling are published concepts
- PUBLIC: egg shapes are spheres, ellipsoids, ovoids and pyriform forms (Hugelschaffer / Narushin); egg strength comes from curvature, which is not the reentry question here
- the: the combinations (umbrella + tree / vein channels + BAs + suction + angled vents + prisms + heat to power + egg or bullet bodies + extendable fins) and the wording stay the

Calibration: the baseline is a belly-first stainless cylinder (9 m x 50 m, 150 t, 300 m2 projected, Cd 1.3, nose radius 4.5 m). Peak flux worst 1.2 MW/m2, mid 0.8 MW/m2, best 0.5 MW/m2; the transient factor is set so the baseline surface peak equals the tile model's (middle 1767 K); the tile surface limit is 1920 K (+60 K with the 0.95 coating). The Sutton-Graves exponent is worst 0.35, mid 0.5, best 0.5 (worst: the benefit of blunting is assumed weaker).

**Answer to (more surface area: better or worse?):** both. More radiating area lowers the equilibrium wall temperature (T falls as area^-1/4), and a bigger blunter face cuts the peak flux (about 1/sqrt(radius)); but a larger area also catches more total heat, and extra area that sits in the hot flow adds mass. Area that radiates in the shadow (fins, an umbrella's back side) is a clear win; area that faces the flow only helps through the flux drop. The tables below show the net.

**Vent direction (angle from the surface tangent pointing aft; forward-facing = 180):**

| angle | worst: flux cut | mid: flux cut | best: flux cut |
|---|---|---|---|
| 0 deg | 6% | 18% | 33% |
| 15 deg | 13% | 28% | 43% |
| 25 deg | 15% | 30% | 45% |
| 35 deg | 13% | 28% | 43% |
| 45 deg | 8% | 22% | 37% |
| 60 deg | 2% | 11% | 25% |
| 90 deg | 0% | 1% | 6% |
| 135 deg | 10% | 40% | 55% |
| 180 deg | 10% | 40% | 55% |

Best angle: worst: 25 deg; mid: 135 deg; best: 135 deg. angle measured from the surface tangent pointing aft (0) to normal (90) to forward-facing (180); shallow downstream angles keep the film attached; normal ejection lifts off the wall; forward jets work only at the nose and cost propellant (A).

**Egg shapes, every egg (5 shape indices 0.60-1.00 x 5 asymmetries w/L 0.00-0.25 x 3 orientations = 75 bodies, no umbrella, fins, vents or special materials):**

| orientation | worst: best wall K (SI, w/L) | mid: best wall K (SI, w/L) | best: best wall K (SI, w/L) |
|---|---|---|---|
| blunt end forward | 1802 (1.0, 0.25) | 1607 (1.0, 0.25) | 1449 (1.0, 0.25) |
| pointed end forward | 1907 (1.0, 0.0) | 1702 (1.0, 0.0) | 1534 (1.0, 0.0) |
| broadside (belly first) | 1799 (0.6, 0.25) | 1592 (0.6, 0.25) | 1435 (0.6, 0.25) |

Baseline cylinder wall: worst 1928 K, mid 1767 K, best 1593 K. Eggs that beat the baseline: worst 36 of 75, mid 42 of 75, best 42 of 75; feasible (wall under the limit): worst 35, mid 54, best 69. Blunt-end-forward and belly-first eggs beat pointed-end-forward in every case (a pointed pole has a small nose radius, so the flux concentrates); rounder eggs (SI near 1) win because they have the largest nose radius for the same volume.

**All combinations (nothing dropped for volume): 244,944 combinations** = 81 bodies x 3 fin options x 3 umbrella options x 7 vent options x 4 material stacks x heat to power x prisms, in worst / middle / best.

**Honest limit on the umbrella :** the baseline belly-first entry already presents about 450 m2 of area; a canopy twice the body diameter (about 254 m2) is SMALLER than that, so it raises the ballistic coefficient and does not help; only the 3x canopy (about 573 m2) beats the belly. The umbrella pays off mainly on bodies that enter nose-first (bullet, egg, cone), where it replaces a small nose area.

| case | combinations | feasible | baseline wall | best wall | best body | umbrella | vents | materials | heat to power | prisms |
|---|---|---|---|---|---|---|---|---|---|---|
| worst | 81,648 | 53,308 | 1928 K | 1306 K | egg SI 1.00, w/L 0.25, blunt end forward (| umbrella canopy 2x the body di | transpiration through the nose (PU | high-emissivity coating 0.95 | False | True |
| mid | 81,648 | 76,110 | 1767 K | 1013 K | egg SI 1.00, w/L 0.25, blunt end forward (| umbrella canopy 2x the body di | forward-facing opposing jet at the | high-emissivity coating 0.95 | False | True |
| best | 81,648 | 80,256 | 1593 K | 997 K | baseline: stainless cylinder, belly first (Stars | umbrella canopy 3x the body di | forward-facing opposing jet at the | high-emissivity coating 0.95 | False | True |

**Best result per body family (middle case):**

| family | combinations | feasible | best wall K | best score | best score worst | best score best |
|---|---|---|---|---|---|---|
| egg | 75600 | 71322 | 1013 | 581 | 396 | 697 |
| baseline | 1008 | 1008 | 1191 | 569 | 341 | 726 |
| bullet | 1008 | 756 | 1073 | 537 | 358 | 666 |
| double-cone | 1008 | 672 | 1191 | 527 | 316 | 673 |
| diamond | 1008 | 672 | 1108 | 521 | 338 | 645 |
| diamond-blunted | 1008 | 672 | 1108 | 521 | 338 | 645 |
| blunt-top | 1008 | 1008 | 994 | 485 | 341 | 633 |

**Where each option stands (middle case; best score among combinations containing it, in-top-100 counts):**

| option | combinations | best score | mean score | feasible | best worst | best best |
|---|---|---|---|---|---|---|
| fins: no fins | 27,216 | 581 | 381 | 25,712 | 396 | 726 |
| fins: fixed rear fins, tile-covered, catch pins kept (PUBLIC flaps / pins;  spreaders) | 27,216 | 330 | 200 | 25,199 | 107 | 563 |
| fins: fins that extend after entry / in space  | 27,216 | 261 | 159 | 25,199 | 93 | 366 |
| umbrella: no umbrella | 27,216 | 496 | 123 | 21,678 | 232 | 697 |
| umbrella: umbrella canopy 2x the body diameter  | 27,216 | 581 | 311 | 27,216 | 396 | 697 |
| umbrella: umbrella canopy 3x the body diameter  | 27,216 | 569 | 305 | 27,216 | 369 | 726 |
| vents: no vents | 11,664 | 544 | 219 | 10,306 | 394 | 629 |
| vents: transpiration through the nose (PUBLIC) | 11,664 | 569 | 269 | 11,218 | 396 | 703 |
| vents: aft-facing shallow film vents, 25 deg (PUBLIC; the angled vents) | 11,664 | 558 | 250 | 10,984 | 393 | 680 |
| vents: 45 deg angled vents  | 11,664 | 545 | 238 | 10,822 | 385 | 646 |
| vents: normal (90 deg) ejection (PUBLIC, worst direction) | 11,664 | 510 | 211 | 10,432 | 365 | 598 |
| vents: forward-facing opposing jet at the nose (PUBLIC concept; the vents) | 11,664 | 581 | 291 | 11,364 | 375 | 726 |
| vents: boundary-layer suction (the suction) | 11,664 | 552 | 248 | 10,984 | 379 | 689 |
| materials: tile as today | 20,412 | 548 | 237 | 18,692 | 363 | 687 |
| materials: high-emissivity coating 0.95 | 20,412 | 581 | 266 | 19,208 | 396 | 726 |
| materials: BAs / graphite spreading layer behind the tile | 20,412 | 542 | 234 | 18,784 | 358 | 684 |
| materials: the channels (tree / vein) coolant plate + BAs layer + coating | 20,412 | 535 | 249 | 19,426 | 363 | 669 |
| heat to power = 0 | 40,824 | 581 | 245 | 37,998 | 396 | 726 |
| heat to power = 1 | 40,824 | 581 | 248 | 38,112 | 396 | 726 |
| prisms = 0 | 40,824 | 580 | 246 | 38,042 | 396 | 725 |
| prisms = 1 | 40,824 | 581 | 247 | 38,068 | 396 | 726 |

Top-100 membership (middle case): no fins 100, high-emissivity coating 0.95 100, umbrella canopy 2x the body diameter  96, egg 96, forward-facing opposing jet at the nose (PUBLIC concept; the vents) 90, transpiration through the nose (PUBLIC) 6, umbrella canopy 3x the body diameter  4, baseline 4, aft-facing shallow film vents, 25 deg (PUBLIC; the angled vents) 4. Bodies appearing in the top 100: 25.

**Fins as heat spreaders and catch points, and the engine benefit:**

| fin / material | worst: relief of body heat %, fin edge K | mid: relief of body heat %, fin edge K | best: relief of body heat %, fin edge K |
|---|---|---|---|
| fixed rear fins, tile-covered, / tile as today | 0.2, 2129 | 0.2, 1794 | 0.3, 1423 |
| fixed rear fins, tile-covered, / BAs / graphite spreading layer b | 0.9, 2129 | 1.0, 1794 | 1.1, 1423 |
| fixed rear fins, tile-covered, / the channels (tree / vein) coola | 1.0, 2129 | 2.6, 1794 | 4.2, 1423 |
| fins that extend after entry / / tile as today | 0.2, 2129 | 0.2, 1794 | 0.3, 1423 |
| fins that extend after entry / / BAs / graphite spreading layer b | 0.9, 2129 | 1.0, 1794 | 1.1, 1423 |
| fins that extend after entry / / the channels (tree / vein) coola | 1.4, 2129 | 5.1, 1794 | 12.5, 1423 |

Aft (engine section) heat soak assumed worst 20 MW, mid 10 MW, best 5 MW. fins as plain conductors carry almost nothing at these temperatures (radiating-fin limit); with the pumped channels a fin is a radiator that also pulls heat out of the aft / engine section; fin leading edges concentrate heat (about 1/sqrt(radius)), so fins sit in the shadow or use a blunt edge.

**Umbrella on top of the bullet / reverse-cone body :** the combinations that pair the bullet body with each umbrella size are among the combinations above; the best bullet-plus-umbrella results are in the family table (family 'bullet'), and the umbrella removes the sharp-tip problem because the canopy sets the nose radius.


### 8i. SPIN module: ascent, landing burn and reentry 

**SPIN module (spin the whole engine on side bearings and / or a central crankshaft, spin the lower sections, rotate the nozzles, to displace gas / heat and flush or siphon; : '').** Ascent, landing burn and reentry run separately; every combination of the four spinning parts (16 subsets), five speeds, three channel shapes, wall swirl, suction, flush / siphon and counter-rotation is tested: 26,352 combinations in worst / middle / best. Score 1.0 = the same engine without spin in that phase.

PUBLIC overlap: PUBLIC: swirl-stabilised and vortex-cooled chambers, rotating cooling channels, gyroscopic coupling, counter-rotation, spin stabilisation, rotisserie heat averaging; no rocket engine spins its whole engine in public practice (turbopumps do spin, at 20-30 krpm, as separate machines)

The: the: spinning the entire engine on side bearings or a central crankshaft, spinning lower sections, rotating the nozzles, to displace gas / heat and flush or siphon, and the ascent-versus-landing hypothesis 

| case | phase | spinning combinations that beat no-spin | mean score | best score | best combination (parts) | rpm | channels | extras |
|---|---|---|---|---|---|---|---|---|
| worst | ascent | 949 of 2,880 | 0.78 | 2.25 | nozzle rotates | 6000 | root / web lattice-cor | swirl True, suction True, flush True, counter True |
| worst | landing | 915 of 2,880 | 0.71 | 2.79 | nozzle rotates | 3000 | root / web lattice-cor | swirl True, suction True, flush True, counter True |
| worst | reentry | 996 of 2,880 | 0.74 | 1.70 | nozzle rotates | 6000 | plain channels (baseli | swirl False, suction False, flush True, counter True |
| mid | ascent | 2,062 of 2,880 | 1.57 | 5.19 | nozzle rotates | 6000 | tree / vein channels ( | swirl True, suction True, flush True, counter True |
| mid | landing | 1,630 of 2,880 | 1.43 | 5.52 | nozzle rotates | 6000 | tree / vein channels ( | swirl False, suction True, flush True, counter True |
| mid | reentry | 912 of 2,880 | 0.72 | 1.84 | nozzle rotates | 6000 | plain channels (baseli | swirl False, suction False, flush True, counter True |
| best | ascent | 2,228 of 2,880 | 2.18 | 6.67 | nozzle rotates | 6000 | plain channels (baseli | swirl False, suction True, flush True, counter True |
| best | landing | 1,796 of 2,880 | 1.86 | 7.46 | nozzle rotates | 6000 | plain channels (baseli | swirl False, suction True, flush True, counter True |
| best | reentry | 792 of 2,880 | 0.70 | 2.08 | nozzle rotates | 6000 | plain channels (baseli | swirl False, suction False, flush True, counter True |

**Test of the hypothesis (spin works better going up than landing), matched configuration by configuration:**

| case | ascent beats landing (same configuration) | mean score ascent / landing / reentry | best ascent / landing / reentry | per-flight benefit (ascent carries 85% of the burn time, landing 15%): ascent wins | verdicts: per configuration / mean / best case / per flight |
|---|---|---|---|---|---|
| worst | 1,278 of 2,880 | 0.78 / 0.71 / 0.74 | 2.25 / 2.79 / 1.70 | 1,007 of 2,880 | no / yes / no / no |
| mid | 1,256 of 2,880 | 1.57 / 1.43 / 0.72 | 5.19 / 5.52 / 1.84 | 2,097 of 2,880 | no / yes / no / yes |
| best | 1,576 of 2,880 | 2.18 / 1.86 / 0.70 | 6.67 / 7.46 / 2.08 | 2,239 of 2,880 | yes / yes / no / yes |

Reading (honest): spin helps most where the gas moves slowly (chamber, low throttle), so the per-run effect is similar or slightly larger on the landing burn; but ascent carries most of the burn time and wear, so per flight the ascent benefit is far larger (middle and best cases), and the landing burn needs the spin stopped for the catch, which cuts its score. In the worst case spin on average does not help (the extra bearings and gyroscopic penalty outweigh the small gas and heat effect). The hypothesis therefore holds per flight in the middle and best cases, not in the worst, and not for the single best configuration.

Which part and speed: best score by speed (middle, ascent): 300 rpm 3.92, 1000 rpm 4.31, 3000 rpm 4.86, 6000 rpm 5.19; by part: whole engine on side bearings 3.29, central crankshaft drive 4.34, lower sections spin 4.30, nozzle rotates 5.19. Rotating only the nozzle wins because it has the smallest moment of inertia (small gyroscopic and spin-up cost); spinning the whole engine costs 8x more inertia for a similar gas effect.


### 8i2. SHED-JACKET and SNAKE-DESIGN modules 

**SHED-JACKET and SNAKE-DESIGN modules (a cheaply made jacket, disposable like a snake shedding its skin; find the sweet spot between cost, weight and effectiveness; add all snake designs).** Applications: heat shield, nozzle skirt, throat, fin leading edge, catch-arm / pad surface, plus the snake features on the vehicle shape. Every combination of 8 materials x 6 thicknesses x 4 layer counts x 3 attachments x 256 snake-feature subsets x 5 applications x 3 cases is scored: **2,211,840 combinations.** Effectiveness = share of the heat load kept off the structure under the jacket, capped at 1.0 (insulation x survival of the jacket through the flight x snake-feature gains); cost = material plus handling per flight (the jacket is replaced each flight; layered shedding replaces only the damaged layers); weight = jacket mass.

PUBLIC overlap: PUBLIC: ablative / sacrificial TPS (PICA, cork-phenolic, carbon-phenolic), peel-off and tear-off layers, snake-scale biomimetic surfaces (friction, kirigami), serpentine and coiled heat-exchanger channels, infrared pit-style bolometers, roll-averaged heating

The: the: the cheap disposable jacket shed after each flight on shield / nozzle / throat / fins, layered shedding, snake features combined with the channels and shapes, and the cost-weight-effectiveness sweet spot

**Sweet spot (knee of the Pareto front: nearest to cheap, light and effective, among jackets that are at least half as effective as the best), worst / middle / best:**

| application | case | combinations | Pareto front size | sweet-spot jacket | cost per flight | weight | effectiveness | snake features used | best possible effectiveness |
|---|---|---|---|---|---|---|---|---|---|
| heat shield | worst | 147,456 | 262 | cork-phenolic 10.0 mm x 2, peel-off over  | $296,000 | 10,320 kg | 0.48 | skin microtexture, heat-sensing pit organs, body undulation, coiling, sidewinding | 0.73 |
| heat shield | mid | 147,456 | 305 | ceramic felt (alumina-silica) 10.0 mm x 5, peel-off over  | $441,000 | 8,040 kg | 0.70 | layered shedding, heat-sensing pit organs, body undulation, coiling | 0.84 |
| heat shield | best | 147,456 | 145 | silica paper 2.0 mm x 5, peel-off over  | $52,200 | 2,144 kg | 0.63 | layered shedding, heat-sensing pit organs, body undulation, coiling | 1.00 |
| nozzle skirt | worst | 147,456 | 267 | stainless foil 10.0 mm x 2, peel-off over  | $515,850 | 83,898 kg | 0.56 | overlapping scales, skin microtexture, heat-sensing pit organs, body undulation, coiling, sidewinding | 1.00 |
| nozzle skirt | mid | 147,456 | 34 | carbon felt 0.2 mm x 1, peel-off over  | $30,550 | 10 kg | 0.95 | heat-sensing pit organs, body undulation, coiling | 1.00 |
| nozzle skirt | best | 147,456 | 10 | carbon felt 0.2 mm x 1, peel-off over  | $30,525 | 10 kg | 0.99 | heat-sensing pit organs, body undulation | 1.00 |
| throat | worst | 147,456 | 487 | carbon-phenolic 10.0 mm x 5, peel-off over  | $8,978 | 77 kg | 0.06 | overlapping scales, skin microtexture, heat-sensing pit organs, body undulation, coiling, sidewinding | 0.09 |
| throat | mid | 147,456 | 382 | cheap foil with a thin BAs-class coating 0.2 mm x 1, peel-off over  | $464 | 1 kg | 0.20 | heat-sensing pit organs | 0.26 |
| throat | best | 147,456 | 320 | cheap foil with a thin BAs-class coating 0.2 mm x 2, peel-off over  | $525 | 2 kg | 0.51 | layered shedding, heat-sensing pit organs, body undulation, coiling | 0.67 |
| fin leading edge | worst | 147,456 | 158 | cork-phenolic 10.0 mm x 5, peel-off over  | $11,300 | 501 kg | 0.42 | heat-sensing pit organs, sidewinding | 0.52 |
| fin leading edge | mid | 147,456 | 354 | cork-phenolic 5.0 mm x 5, peel-off over  | $7,250 | 268 kg | 0.56 | overlapping scales, belly scutes, skin microtexture, heat-sensing pit organs, body undulation, sidewinding | 0.91 |
| fin leading edge | best | 147,456 | 324 | cork-phenolic 10.0 mm x 2, peel-off over  | $5,720 | 208 kg | 0.76 | belly scutes, heat-sensing pit organs, body undulation, coiling, sidewinding | 1.00 |
| catch-arm / pad surface | worst | 147,456 | 93 | carbon felt 1.0 mm x 5, peel-off over  | $2,565 | 32 kg | 0.80 | layered shedding, heat-sensing pit organs, body undulation, coiling | 1.00 |
| catch-arm / pad surface | mid | 147,456 | 145 | carbon felt 0.5 mm x 5, peel-off over  | $2,367 | 16 kg | 0.77 | belly scutes, layered shedding, heat-sensing pit organs, body undulation, coiling | 1.00 |
| catch-arm / pad surface | best | 147,456 | 99 | ceramic felt (alumina-silica) 0.2 mm x 5, peel-off over  | $2,624 | 10 kg | 1.00 | layered shedding, body undulation | 1.00 |

**Honest reading:** a throwaway jacket works well where the heat flux is moderate (heat shield, catch-arm / pad surface, nozzle skirt where the cooled wall under it carries the load); on the fin leading edge it works only with thick layered cork-type jackets; on the throat (100-200 MW/m2) thin jackets cannot survive a 185 s burn in the worst and middle cases (effectiveness under 0.3), and only the best case with a coated foil reaches about 0.5. So the jacket is a shield, pad and skirt idea, not a throat idea. Costs and weights are model numbers (assumed material prices and handling costs).

**Cheapest effective and lightest effective jackets (middle case):**

| application | cheapest effective | lightest effective | best effectiveness |
|---|---|---|---|
| heat shield | cork-phenolic 10.0 mm x 2: $160,000 | ceramic felt (alumina-silica) 10.0 mm x 2: 3,066 kg | 0.84 |
| nozzle skirt | carbon felt 0.2 mm x 1: $30,500 | carbon felt 0.2 mm x 1: 10 kg | 1.00 |
| throat | cheap foil with a thin BAs-class coating 0.2 mm x 1: $460 | cheap foil with a thin BAs-class coating 0.2 mm x 1: 1 kg | 0.26 |
| fin leading edge | cork-phenolic 5.0 mm x 5: $6,850 | cork-phenolic 5.0 mm x 5: 256 kg | 0.91 |
| catch-arm / pad surface | carbon felt 0.5 mm x 5: $2,348 | ceramic felt (alumina-silica) 0.2 mm x 1: 2 kg | 1.00 |

**Snake designs, one by one (heat shield, middle case; best / mean effectiveness among the combinations that use the feature, mean cost, share of the Pareto front that uses it):**

| snake feature (public biology) | best effectiveness | mean effectiveness | mean cost per flight | mean weight kg | share of Pareto front |
|---|---|---|---|---|---|
| overlapping scales | 0.84 | 0.07 | $2,204,455 | 18,029 | 10% |
| belly scutes (grip / catch) | 0.84 | 0.06 | $2,188,011 | 17,945 | 0% |
| skin microtexture (wear) | 0.84 | 0.07 | $2,214,202 | 17,862 | 11% |
| layered shedding (peel one layer) | 0.84 | 0.06 | $1,410,165 | 18,158 | 58% |
| heat-sensing pit organs (IR) | 0.84 | 0.07 | $2,171,107 | 17,795 | 64% |
| body undulation (serpentine flex) | 0.84 | 0.07 | $2,196,463 | 17,862 | 68% |
| coiling (spiral wrap) | 0.84 | 0.07 | $2,204,915 | 17,862 | 23% |
| sidewinding (alternating contact / roll) | 0.84 | 0.07 | $2,147,004 | 17,778 | 22% |
| no snake feature | 0.65 | 0.05 | $2,603,167 | 16,713 | 4% |

Same table for the nozzle skirt and the throat (mean effectiveness; middle case): overlapping scales: skirt 0.14, throat 0.01; belly scutes (grip / catch): skirt 0.14, throat 0.01; skin microtexture (wear): skirt 0.14, throat 0.01; layered shedding (peel one layer): skirt 0.14, throat 0.01; heat-sensing pit organs (IR): skirt 0.14, throat 0.01; body undulation (serpentine flex): skirt 0.14, throat 0.01; coiling (spiral wrap): skirt 0.14, throat 0.01; sidewinding (alternating contact / roll): skirt 0.14, throat 0.01; no snake feature: skirt 0.10, throat 0.01.

How each snake feature is used: overlapping scales cut gap / edge heating (shingled tiles and jacket edges); belly scutes give grip for catch pins and handling (fins, catch-arm); microtexture cuts erosion and friction wear; layered shedding lets only the damaged outer layer be shed (the main cost saver); pit organs are cheap infrared hot-spot sensors (early breach warning, reliability gain); undulation is a flexing jacket and serpentine channels (strain relief, mixing); coiling is a spiral wrap and coiled channels (surface area, mixing); sidewinding is alternating contact patches or roll that spread the wear and average the hot side. All effect sizes are assumed.

**Snake features on the vehicle shape (scales + roll averaging) and snake-like bodies:**

| body | worst: wall K, with snake features, margin K | mid: wall K, with snake features, margin K | best: wall K, with snake features, margin K |
|---|---|---|---|
| baseline: stainless cylinder, belly first (Starship-like) | 1928, 1919, 1 | 1767, 1732, 188 | 1593, 1528, 392 |
| snake-like long thin body SI 0.25, pointed end forward | 3231, 3215, -1295 | 3133, 3070, -1150 | 2825, 2709, -789 |
| snake-like long thin body SI 0.25, belly first | 1750, 1742, 178 | 1552, 1521, 399 | 1400, 1342, 578 |
| elongated egg SI 0.40, belly first | 1774, 1765, 155 | 1569, 1538, 382 | 1415, 1357, 563 |

scale overlap lowers gap / edge heating and sidewinding-style roll averages the hot side; a snake-like thin body has a small frontal area and a small nose radius, so it heats more (public blunt-body rule).


### 8i3. COUNTER-AGENT module: gas / liquid / solid / supers, continuous vs pulsed vs controlled bursts 

**COUNTER-AGENT module (counter agents, gas / liquid / solid / 'supers', sprayed or injected to keep heat in check, like a gas, a gel, pykrete) with PULSED / CONTROLLED-BURST injection ('in controlled bursts... ').** Links to the earlier words: pykrete (#0261) and  (#0308), pulsing the laser instead of continuous (#0415), superfluids (#0924) and supersolids / supergases (#0925) on, and (pulsing instead of constant flow). Locations: throat, nozzle skirt, heat shield. Every combination of 18 agents x 14 injection modes (continuous; open-loop pulses at 1 / 10 / 100 / 1000 Hz x duty 0.1 / 0.25 / 0.5; sensor-triggered controlled bursts at the hot spots) x 3 intensities x plain vs the tree / vein channels x with / without the shed jacket x 3 locations x worst / middle / best = 27,216 combinations, nothing sampled. Pulsed and continuous use the SAME mean amount of agent (the controlled-burst mode uses 30% of it, aimed at the hot spots) so the comparison is fair. (A) values: agent heat-sink and persistence numbers, hot-spot excess, utilisation, detection probability and latency, hole-formation activation energy 150 kJ/mol; PUBLIC pieces: film / transpiration cooling blowing law, latent-heat sinks, wall thermal time constant, Arrhenius-type damage, cycling damage.

**Wall response times (why pulse speed matters):** throat: 5.1 ms, nozzle skirt: 351.0 ms, heat shield: 2,240,000.0 ms. A burst train much faster than the wall time constant is averaged out by the wall; slower bursts make the wall swing hot and cool (warping and fatigue).

**Best practical option per location and case (hazardous lithium excluded; score = hole rate x warp x (1 + agent mass / 1 t); hole and warp are relative to the same part with no agent):**

| location | case | effective / tested | best overall | best continuous | best open-loop pulsed | best controlled bursts |
|---|---|---|---|---|---|---|
| throat | worst | 1,052/3,024 | water spray, controlled bursts, x3.0, holes 0.001x, warp 0.10x, 3,330 kg | lithium / metal vapour-cooling, continuous, x1.0, holes 0.001x, warp 0.05x, 3,700 kg | pykrete, pulses 1000 Hz, duty 0.5, x3.0, holes 0.001x, warp 0.05x, 11,100 kg | lithium / metal vapour-cooling, controlled bursts, x1.0, holes 0.001x, warp 0.10x, 1,110 kg |
| throat | mid | 1,777/3,024 | ablative microballoon powder, controlled bursts, x1.0, holes 0.001x, warp 0.10x, 1,110 kg | lithium / metal vapour-cooling, continuous, x1.0, holes 0.001x, warp 0.05x, 3,700 kg | ablative microballoon powder, pulses 1000 Hz, duty 0.5, x1.0, holes 0.001x, warp 0.05x, 3,700 kg | lithium / metal vapour-cooling, controlled bursts, x1.0, holes 0.001x, warp 0.10x, 1,110 kg |
| throat | best | 1,849/3,024 | ablative microballoon powder, controlled bursts, x1.0, holes 0.001x, warp 0.08x, 1,110 kg | lithium / metal vapour-cooling, continuous, x0.3, holes 0.001x, warp 0.05x, 1,110 kg | ablative microballoon powder, pulses 1000 Hz, duty 0.5, x1.0, holes 0.001x, warp 0.05x, 3,700 kg | lithium / metal vapour-cooling, controlled bursts, x0.3, holes 0.001x, warp 0.08x, 333 kg |
| nozzle skirt | worst | 774/3,024 | water spray, controlled bursts, x3.0, holes 0.001x, warp 0.07x, 83,250 kg | lithium / metal vapour-cooling, continuous, x1.0, holes 0.001x, warp 0.05x, 92,500 kg | pykrete, pulses 1000 Hz, duty 0.5, x3.0, holes 0.001x, warp 0.05x, 277,500 kg | lithium / metal vapour-cooling, controlled bursts, x1.0, holes 0.001x, warp 0.07x, 27,750 kg |
| nozzle skirt | mid | 2,451/3,024 | ablative microballoon powder, controlled bursts, x1.0, holes 0.001x, warp 0.06x, 27,750 kg | lithium / metal vapour-cooling, continuous, x1.0, holes 0.001x, warp 0.05x, 92,500 kg | ablative microballoon powder, pulses 1000 Hz, duty 0.5, x1.0, holes 0.001x, warp 0.05x, 92,500 kg | lithium / metal vapour-cooling, controlled bursts, x1.0, holes 0.001x, warp 0.06x, 27,750 kg |
| nozzle skirt | best | 2,457/3,024 | water spray, controlled bursts, x1.0, holes 0.001x, warp 0.05x, 27,750 kg | lithium / metal vapour-cooling, continuous, x0.3, holes 0.001x, warp 0.05x, 27,750 kg | ablative microballoon powder, pulses 1000 Hz, duty 0.5, x0.3, holes 0.001x, warp 0.12x, 27,750 kg | lithium / metal vapour-cooling, controlled bursts, x0.3, holes 0.001x, warp 0.05x, 8,325 kg |
| heat shield | worst | 348/3,024 | water spray, controlled bursts, x3.0, holes 0.001x, warp 0.33x, 36,450 kg | lithium / metal vapour-cooling, continuous, x1.0, holes 0.001x, warp 0.37x, 40,500 kg | pykrete, pulses 1000 Hz, duty 0.5, x3.0, holes 0.001x, warp 0.37x, 121,500 kg | lithium / metal vapour-cooling, controlled bursts, x1.0, holes 0.001x, warp 0.33x, 12,150 kg |
| heat shield | mid | 2,064/3,024 | ablative microballoon powder, controlled bursts, x1.0, holes 0.001x, warp 0.38x, 12,150 kg | lithium / metal vapour-cooling, continuous, x1.0, holes 0.001x, warp 0.36x, 40,500 kg | ablative microballoon powder, pulses 1000 Hz, duty 0.5, x1.0, holes 0.001x, warp 0.45x, 40,500 kg | lithium / metal vapour-cooling, controlled bursts, x1.0, holes 0.001x, warp 0.28x, 12,150 kg |
| heat shield | best | 2,688/3,024 | ablative microballoon powder, controlled bursts, x1.0, holes 0.001x, warp 0.26x, 12,150 kg | lithium / metal vapour-cooling, continuous, x0.3, holes 0.001x, warp 0.34x, 12,150 kg | ablative microballoon powder, pulses 1000 Hz, duty 0.5, x1.0, holes 0.001x, warp 0.34x, 40,500 kg | lithium / metal vapour-cooling, controlled bursts, x0.3, holes 0.001x, warp 0.26x, 3,645 kg |

**Does pulsing slow warping and holes? Matched comparison with continuous (same agent, intensity, channels, jacket). Share of pulsed combinations that beat continuous on holes / on warping, and the controlled bursts:**

| location | case | open-loop pulses better (holes / warping) | controlled bursts better (holes / warping) |
|---|---|---|---|
| throat | worst | 7% / 7% | 11% / 11% |
| throat | mid | 6% / 7% | 11% / 18% |
| throat | best | 6% / 7% | 49% / 69% |
| nozzle skirt | worst | 16% / 17% | 74% / 80% |
| nozzle skirt | mid | 14% / 15% | 68% / 81% |
| nozzle skirt | best | 10% / 14% | 65% / 80% |
| heat shield | worst | 21% / 22% | 87% / 100% |
| heat shield | mid | 21% / 21% | 86% / 100% |
| heat shield | best | 19% / 19% | 80% / 100% |

**By pulse frequency (middle case; median ratio of pulsed to continuous, holes / warping; 1.0 = same, above 1 = pulsing is worse):**

| location | 1 Hz | 10 Hz | 100 Hz | 1000 Hz |
|---|---|---|---|---|
| throat | 56.62 / 1.89 | 22.04 / 1.69 | 1.86 / 1.15 | 1.07 / 1.03 |
| nozzle skirt | 3.89 / 1.30 | 1.30 / 1.06 | 1.14 / 1.02 | 1.13 / 1.01 |
| heat shield | 1.09 / 1.02 | 1.04 / 1.01 | 1.03 / 1.01 | 1.03 / 1.00 |

**By agent type (middle case, open-loop pulses vs continuous; share of pulsed combinations that beat continuous on holes):**

| location | gas | liquid | gel | solid (pykrete, powders) | supers |
|---|---|---|---|---|---|
| throat | 0% (x21.85) | 0% (x216.82) | 17% (x1.00) | 24% (x1.00) | 0% (x1.00) |
| nozzle skirt | 0% (x2.91) | 0% (x12.69) | 28% (x1.00) | 55% (x0.85) | 0% (x1.03) |
| heat shield | 0% (x1.19) | 0% (x3.01) | 64% (x0.78) | 76% (x0.83) | 0% (x1.01) |

**Honest reading:** (1) at the same average amount of agent, open-loop pulsing is usually NOT better than continuous injection: the blowing law is convex, so the same agent in bursts shields less on average, and at the throat (wall time constant a few milliseconds) bursts slower than about 100 Hz make the wall swing and raise warping and hole rates; only 1000 Hz is close to continuous. (2) It helps most with layer-forming agents (gels, pykrete, powders) whose layer survives between bursts, so pulsing saves agent and keeps the lines from clogging or freezing; at the heat shield, where the tile time constant is minutes, any pulse rate is averaged out. (3) Sensor-triggered bursts aimed at the hot spots (the 'controlled bursts') win more often, since the agent goes where holes start, but they depend on detection and valve speed fast enough for the wall time constant: strong at the heat shield, weak at the throat in the worst case. (4) Lithium-type metal vapour scores best but is hazardous and is excluded from the practical pick; superfluid helium works only near 2 K and supersolids have no engineering data (listed, not credited). (5) Limits: many winners sit at the model floor (hole rate 0.001x = other wear paths dominate), and the agent masses of the top picks are tons to hundreds of tons per flight (nozzle skirt and heat shield areas are large), which is impractical for a vehicle; the ranking therefore says which TYPE and MODE of injection helps, not that these amounts should be flown. A mass-limited design pass is the next test. PUBLIC: pulsed / burst film cooling, spray cooling and gel fire-fighting, ice-composite and ablative layers, supercritical coolants.

**Appendix link:** every combination here was tested; those that scored badly are listed by the SKIPPED-AND-LOW-RANKED appendix pointer to ck/counter_results.json (worst5 and by_agent tables), none was sampled out.


### 8j. Combine-space cycle-in and the SKIPPED-AND-LOW-RANKED appendix 

**Combine space cycle-in :** the full combine space has 36,333,158,400 combinations; rounds 9-11 searched it with multi-start local search, an exhaustive product over seven knobs and all-pairs sweeps (never the whole space). Everything not tested for volume alone was cycled back in: **all triples of knob values from the final best (swept until stable), plus a uniform random sample of the whole space, in every one of 72 workload / tier / objective jobs x 3 cases = 216 cells; 26,927,784 evaluations in total.**

| measure | value |
|---|---|
| cells where all-triples beat the round-11 best | 0 |
| largest all-triples gain | 0.0000% |
| random samples scored (valid) | 3,623,929 |
| random samples that beat the round-11 best | 0 |
| best random sample vs round-11 best (largest over cells) | 0.0000% |

Reading: if no triple or random sample beats the round-11 best, the plateau holds under the larger test; any sample that did beat it is listed in ck/cycle_in.json with its knob values and would be adopted. This is strong evidence, not a proof that the global best is found (all quadruples and the full space are not enumerated).


**What this is.** project : ''. project : ''. So: (1) anything left out only for volume was cycled back in and tested (section 'Cycled back in' below); (2) anything dropped after testing because it scored badly is listed here with its scores, so the owner can bring any of it back. Nothing is silently dropped.

### A. Cycled back in and tested (volume only)

| family | before | cycled back in | tested |
|---|---|---|---|
| combine space (3.6e10 combinations) | local search + exhaustive 7-knob product + all-pairs; never the whole space | all triples from the best (until stable) + uniform random sample, every job and case | 26,927,784 evaluations |
| engine and throat options  | each idea alone and a few hand-picked stacks | full product of 12 option axes | 5,598,720 combinations |
| vehicle shapes (-) | new track | full product of 81 bodies x fins x umbrella x vents x materials x heat to power x prisms | 244,944 combinations |
| energy-stack knobs (16 inventions) | already exhaustive | 2^16 subsets checked against ascent | 65,536 subsets per case (no change) |

**Cycled back in and tested: 32,771,448 combinations / evaluations (every one scored in worst, middle and best where the family has cases).**

### B. Combination coverage of the ideas (each idea appears in at least one tested combination)

Of 248 inclusion-matrix rows (ideas, materials, inventions, decisions, sweep items, rocket and vehicle rows; the 30 standing rules are checks, not ideas), **215 appear in at least one tested combination**; 33 do not and are listed below with the reason.

| combination test | matrix rows that appear in it |
|---|---|
| combine r9-r11 + cycle-in (triples, random sample) | 67 |
| stack subsets (2^16) | 53 |
| rocket all-combinations | 38 |
| combine flagship enablers | 29 |
| BAs-making chain | 22 |
| film-package option combinations (s4_bas) | 17 |
| vehicle all-combinations | 15 |
| availability option sets R0-R6 | 8 |
| security vote / layer combinations | 7 |
| film-wrap parameter grid | 7 |
| security option sets | 6 |
| combine plug-ins (v2sims) | 5 |
| Syldrun lane stack tests | 4 |
| combine security option | 2 |
| combine tier cap | 2 |

Rows with no combination test (honest list):

| kind | row | status |
|---|---|---|
| invention | Name **Syldrun** | NO SIM (a name only) |
| invention | Nuclear reactors (fusion/fission) as heat or power, **kept separate** | NO SIM (nuclear kept separate) |
| invention | Tiers for selling, renting, licensing and contracting, from components | NO SIM (selling tiers are docu |
| idea class | nuclear | NO SIM NEEDED |
| idea class | tiers-selling | NO SIM NEEDED |
| idea class | legal-admin | NO SIM NEEDED |
| idea class | bible-apps | NO SIM NEEDED |
| idea class | catalog-release | NO SIM NEEDED |
| idea class | sim-tests-coverage | COVERED |
| idea class | spin-rotate | COVERED |
| idea class | tests-demand | COVERED |
| idea class | shed-jacket-snake | COVERED |
| idea class | counter-agents-pulsed | COVERED |
| cycle-in | Combos pruned or sampled out only for volume are cycled back in and te | COVERED |
| cycle-in | Every engine / throat option combination (full product, 5,598,720) | COVERED |
| spin module | Spin the whole engine on side bearings | COVERED |
| spin module | Giant central crankshaft drive | COVERED |
| spin module | Spin the lower sections | COVERED |
| spin module | Rotate the nozzles | COVERED |
| spin module | Spinning displaces gas / heat and pools it to flush or siphon | COVERED |
| spin module | Spin works better going up (ascent) than landing: three phases run sep | COVERED |
| shed jacket | Cheap disposable jacket shed after each flight (snake skin), shield /  | COVERED |
| shed jacket | Sweet spot between cost, weight and effectiveness (Pareto, w/m/b) | COVERED |
| snake design | Snake design: overlapping scales (applied to jacket, channels and vehi | COVERED |
| snake design | Snake design: belly scutes (applied to jacket, channels and vehicle sh | COVERED |
| snake design | Snake design: skin microtexture for friction and wear (applied to jack | COVERED |
| snake design | Snake design: layered shedding (applied to jacket, channels and vehicl | COVERED |
| snake design | Snake design: heat-sensing pit organs (applied to jacket, channels and | COVERED |
| snake design | Snake design: body undulation (applied to jacket, channels and vehicle | COVERED |
| snake design | Snake design: coiling (applied to jacket, channels and vehicle shape) | COVERED |
| snake design | Snake design: sidewinding (applied to jacket, channels and vehicle sha | COVERED |
| counter agent | Counter agents: gas, liquid, gel, solid and 'supers' (pykrete, supercr | COVERED |
| counter agent | Counter agents in controlled bursts / pulsed injection vs continuous:  | COVERED |

### C. Dropped after testing (low-ranked), with scores

Energy-stack knobs left out of the best subset (the best subset beats 'all on' because of costs and overlaps; the dropped knobs still help alone):

| design | case | knobs dropped | cut in outside energy |
|---|---|---|---|
| AI-stack combine flagship | worst | heat_store, heat_conversion, ultrasound, ion_wind, hydrogen_store, pulsed_flow, conduit_fluid | 38.6% (best subset) vs 33.2% (all on) |
| AI-stack combine flagship | mid | heat_store, heat_conversion, ultrasound, ion_wind, hydrogen_store | 56.0% (best subset) vs 53.1% (all on) |
| AI-stack combine flagship | best | heat_store, heat_conversion, ultrasound, ion_wind, hydrogen_store | 69.5% (best subset) vs 66.2% (all on) |

Engine / throat options with the lowest best score (worst): channel = root / web lattice-core channels (5.3, 316,288/373,248 feasible); channel = coated tree + helix (the, coating keeps fins clean) (5.7, 311,488/373,248 feasible); channel = helix channels (6.0, 300,288/373,248 feasible); wall_mm = 0.7 (6.6, 643,200/933,120 feasible); transp = no transpiration (6.7, 365,280/622,080 feasible); swirl = 0.1 (7.0, 462,688/622,080 feasible); chambers = 7 (7.0, 450,496/622,080 feasible); bas = BAs wall (seeded k) (7.3, 453,696/622,080 feasible).

Worst five feasible engine / throat combinations (worst): 0.29: root / web lat/BAs wall (/swirl 0.1/3 T seed/wall 0.7/7ch/Pc x1.0; 0.29: root / web lat/BAs wall (/swirl 0.1/3 T seed/wall 0.7/7ch/Pc x1.0; 0.29: root / web lat/BAs wall (/swirl 0.1/3 T seed/wall 0.7/7ch/Pc x1.0; 0.29: root / web lat/BAs wall (/swirl 0.1/3 T seed/wall 0.7/7ch/Pc x1.0; 0.29: root / web lat/BAs wall (/swirl 0.1/3 T seed/wall 0.7/7ch/Pc x1.0. Infeasible (wall too hot): 342,880 of 1,866,240.

Engine / throat options with the lowest best score (mid): bas = BAs 0.2 mm buried layer (11.9, 621,088/622,080 feasible); bas = none (12.1, 618,432/622,080 feasible); channel = root / web lattice-core channels (12.5, 373,248/373,248 feasible); channel = coated tree + helix (the, coating keeps fins clean) (12.9, 373,248/373,248 feasible); channel = helix channels (13.3, 372,480/373,248 feasible); pc_x = 1.0 (13.8, 621,568/622,080 feasible); pc_x = 1.2 (15.4, 620,896/622,080 feasible); swirl = 0.1 (16.0, 619,936/622,080 feasible).

Worst five feasible engine / throat combinations (mid): 0.11: plain channels/BAs 0.2 mm/swirl 0.0/no magne/wall 0.7/7ch/Pc x1.2; 0.11: plain channels/BAs 0.2 mm/swirl 0.0/no magne/wall 0.7/7ch/Pc x1.2; 0.11: plain channels/BAs 0.2 mm/swirl 0.0/no magne/wall 0.7/7ch/Pc x1.2; 0.11: plain channels/BAs 0.2 mm/swirl 0.0/no magne/wall 0.7/7ch/Pc x1.2; 0.11: plain channels/BAs 0.2 mm/swirl 0.0/no magne/wall 0.7/7ch/Pc x1.2. Infeasible (wall too hot): 4,640 of 1,866,240.

Engine / throat options with the lowest best score (best): channel = root / web lattice-core channels (14.3, 373,248/373,248 feasible); pc_x = 1.0 (14.6, 622,080/622,080 feasible); channel = helix channels (14.8, 373,248/373,248 feasible); channel = coated tree + helix (the, coating keeps fins clean) (14.8, 373,248/373,248 feasible); pc_x = 1.2 (16.3, 621,952/622,080 feasible); channel = plain channels (baseline) (16.9, 372,608/373,248 feasible); bas = none (17.0, 621,440/622,080 feasible); bas = BAs 0.2 mm buried layer (17.0, 622,080/622,080 feasible).

Worst five feasible engine / throat combinations (best): 0.00: plain channels/BAs 0.2 mm/swirl 0.0/no magne/wall 0.7/7ch/Pc x1.4; 0.00: plain channels/BAs 0.2 mm/swirl 0.0/no magne/wall 0.7/7ch/Pc x1.4; 0.00: plain channels/BAs 0.2 mm/swirl 0.0/no magne/wall 0.7/7ch/Pc x1.4; 0.00: plain channels/BAs 0.2 mm/swirl 0.0/no magne/wall 0.7/7ch/Pc x1.4; 0.00: plain channels/BAs 0.2 mm/swirl 0.0/no magne/wall 0.7/7ch/Pc x1.4. Infeasible (wall too hot): 384 of 1,866,240.

Vehicle body families by best score, lowest first (worst): double-cone (316, feasible 240/1008); diamond (338, feasible 352/1008); diamond-blunted (338, feasible 352/1008); blunt-top (341, feasible 784/1008).

Vehicle options with the lowest best score (worst): fins: fins that extend after entry / in space  (93); fins: fixed rear fins, tile-covered, catch pins kept (PUBLIC (107); umbrella: no umbrella (232); materials: BAs / graphite spreading layer behind the tile (h (358); materials: the channels (tree / vein) coolant plate + BAs la (363); materials: tile as today (363).

Vehicle body families by best score, lowest first (mid): blunt-top (485, feasible 1008/1008); diamond (521, feasible 672/1008); diamond-blunted (521, feasible 672/1008); double-cone (527, feasible 672/1008).

Vehicle options with the lowest best score (mid): fins: fins that extend after entry / in space  (261); fins: fixed rear fins, tile-covered, catch pins kept (PUBLIC (330); umbrella: no umbrella (496); vents: normal (90 deg) ejection (PUBLIC, worst direction) (510); materials: the channels (tree / vein) coolant plate + BAs la (535); materials: BAs / graphite spreading layer behind the tile (h (542).

Vehicle body families by best score, lowest first (best): blunt-top (633, feasible 1008/1008); diamond (645, feasible 672/1008); diamond-blunted (645, feasible 714/1008); bullet (666, feasible 996/1008).

Vehicle options with the lowest best score (best): fins: fins that extend after entry / in space  (366); fins: fixed rear fins, tile-covered, catch pins kept (PUBLIC (563); vents: normal (90 deg) ejection (PUBLIC, worst direction) (598); vents: no vents (629); vents: 45 deg angled vents  (646); materials: the channels (tree / vein) coolant plate + BAs la (669).

Eggs that lose to the plain baseline (no extras): worst 39 of 75, mid 33 of 75, best 33 of 75 (mostly pointed-end-forward and elongated ones); all are in ck/vehicle_results.json with scores.

Other families with ranked options (all tested, lower-ranked ones kept in their sections): fuels (section 8f), channel shapes (8f), throat materials (8f), vessel architectures (8d), mold materials and routes (8e), gap fillers (8c), seed sizes (8e), growth recipes (8b), swirl numbers and sheet metals (8f). Each table lists every option with its worst / middle / best numbers.


## 9. No-misses audit (all the words since day one, including instructions)

### 9a. Where each step-4 test draws on the earlier words (earliest dates)

The step-4 tests draw on the words from day one, not only tonight's. The earliest date of each idea in the record (Part A, PT):

| message | date and time (PT) | the idea | where used in step 4 | the words (start) |
|---|---|---|---|---|
| #0045 | 2026-11-08 02:08:30 AM | robot arms, Optimus, AI, fully autonomous | route 2 (AI-printed arms and hands), part B enablers; PPA-1 / PPA-6 families |  E |
| #0306 | 2026-11-12 06:12:48 PM | remove the wires; light or laser with a prism design and angles to send and receive bits | s4_enable (prism splitting / steering of the patterning laser, optical data), route 3 |  hea |
| #0470 | 2026-11-16 01:31:59 PM | absorb and reuse heat as an energy source; obsidian / volcanic glass and all materials | s4_heatlight (heat to power), route 4 (obsidian tested on BAs), materials as enablers |  out |
| #0673 | 2026-11-16 10:43:35 PM | vacuums like in outer space | s4_enable radiative-vacuum (process chamber), s4_film vacuum wraps, arsenic containment |  |
| #0734 | 2026-11-17 01:25:24 AM | magnets | route 6 (temporary magnetic carrier) | Or magnets? |
| #0735 | 2026-11-17 01:29:15 AM | magnets in combos; lowering or dispersing the magnetic fields | route 6 (field gradients, shielding of the process zone: carry-forward) |  |
| #0737 | 2026-11-17 01:32:29 AM | magnetic fields stored and / or converted into energy | route 6 field energy is counted as input only; storing / converting fields = MAG-1..4 (VSMS), carry-forward |  real |
| #0803 | 2026-11-17 10:38:49 AM | leaf veins and the many other design options the owner came up with | s4_channels (vein networks) |  |
| #0893 | 2026-11-18 06:43:13 AM | meshing, welding, locking in place | route 1 (joins: fuse / weld / diffusion bond / braze) |   |
| #0910 | 2026-11-18 07:34:06 AM | helix concepts (partial, single, double, higher) for structure, fluid, bit, light, power transfer, heating and cooling; tree and root concept | s4_channels (single-coil helix tested; double and higher = carry-forward) |  struc |
| #0911 | 2026-11-18 07:35:42 AM | all known trees, plants, roots and helices from all life | s4_channels uses the library shapes (BIOMIMETIC-LIBRARIES-2026-11-18) |  inclu |
| #0918 | 2026-11-18 08:07:32 AM | tiers by ease of making: the tree may be very hard to make | s4_channels carry-forward (build-difficulty tiers) |  pot |
| #0974 | 2026-11-18 12:32:06 PM | inverted roots / tree veins / helices, each marked going in,  | s4_channels routing (flakes reaching the right pore: pre-planned vs magnetic) | -plann |

### 9a2. The final inclusion pass (/)

FINAL INCLUSION PASS (/), run after the last check loop and before the next improve loop: every one of the 1406 messages in WORDS-MASTER.txt (day one, 7 Nov 2026, through the newest appended message) and every row of INVENTIONS-MASTER.md (45 inventions, 13 sweep items, 30 standing rules, 6 decisions) plus 95 idea classes and 25 named materials was checked: idea -> earliest message id and date -> where included -> status. Files: INCLUSION-MATRIX-2026-11-20.md / .csv and INCLUSION-LEDGER-2026-11-20.csv (one row per message).

- **Found missing and added: 10 inventions-master rows** (#2 Pykrete-X ice module / cold core (PPA-2) and hull PX-L/PX-S ; #15 Sound / frequency / vibration methods; #23 Magnets: magnetocaloric cooling, MHD liquid-metal pumping, b; #24 Magnetic shielding, superconducting shields included in the ; #25 Store or convert magnetic fields to energy (SMES screened); #31 Superfluids, supersolids, supergases: invent new or better v; #32 Ionization, electrolysis, filaments, adding to or splitting ; #pulsed-instead-of-constant pulsed-instead-of-constant; #heat-powers-cooling heat-powers-cooling; #conduit-materials conduit-materials).
- **Idea classes upgraded from partial to modelled:** sound / vibration, gravity, magnets, superfluids / ionisation, vacuum. Gunpowder / explosions are recorded and excluded from the design set for safety; organic-molecule designs stay covered only by the earlier V2 sims.
- **Still partly included (carry-forward):** invention #6 Space / under ocean / deep water-filled holes for cooling; invention #18 Place / climate optimisation (space, Earth, underground, und; invention #30 New heating/cooling media (gels, liquids, gases, pastes, pow; invention #37 Scale every invention down to components and up to full equi; sweep item #13 **"The new diamond mat" **.
- **Excluded or no-sim by design rule or by nature:** invention #20 Fallback variants, plus US / allies / world supply versions; invention #41 Name **Syldrun**; invention #43 Nuclear reactors (fusion/fission) as heat or power, **kept s; invention #44 Tiers for selling, renting, licensing and contracting, from ; invention #45 Company / product names (Wardlyte chips; Aarkion considered ; idea class #gunpowder-explosions gunpowder-explosions.
- **Still missing: 0.** Messages by kind: idea / instruction 802, no idea content 535, chat / business / process 36, step-4 message 33.
- The 535 'no idea content' messages are short, acknowledgements, questions or admin with none of the idea or instruction keywords; a keyword pass cannot see an idea phrased without any of them (the one residual risk, listed in the gaps; the ledger lists each so the owner can scan it).

### 9b. The audit

Parsed the whole master: Part A 1279 chat messages, Part B 521 earlier-record entries, 168 appended messages (ids - and card answers). 107 AI-related or security-related messages were extracted (every one mapped to a theme; unmapped: 2). The full list is in AI-SECURITY-MESSAGES-STEP4.md.

The record starts at #0001 (2026-11-07 11:53 PT, Nov 7 2026); every idea class below shows the EARLIEST message in the record where it appears (the conception date for that idea in this record).

**Idea classes (the words -> model knob or sim):**

| class | A | B | C | earliest message | status | where covered |
|---|---|---|---|---|---|---|
| shapes | 22 | 19 | 11 | #0045 2026-11-08 02:08 | VSMS+step4 | SHP-1..6 first pass; s4_reverse R4 golden/hex layouts, R5 Murray; s4_film strip wraps |
| optical-lanes | 25 | 142 | 3 | #0306 2026-11-12 06:12 | AI-combine | mem/omtune/m knobs; families photon2, link2 |
| hbm-memory | 16 | 12 | 0 | #0306 2026-11-12 06:12 | AI-combine | mem tiers |
| base-ceramic | 9 | 9 | 0 | #0314 2026-11-12 06:39 | AI-combine | base knob |
| tower-heat-spread | 12 | 8 | 2 | #0337 2026-11-12 08:40 | AI-combine | tower variants W1-W3, M6 |
| coolant-fluids | 26 | 23 | 11 | #0062 2026-11-09 12:50 | group2 | M1-coolant |
| heat-store-battery | 4 | 2 | 0 | #0275 2026-11-12 05:02 | group2 | M2-heatstore, PPA-1 |
| insulation-cover | 23 | 15 | 5 | #0122 2026-11-12 12:27 | group2 | M3-cover |
| radiator-surface | 10 | 7 | 3 | #0080 2026-11-09 01:32 | group2 | M4-surface, PPA-5 |
| structure-hull | 30 | 15 | 3 | #0025 2026-11-08 12:28 | group2 | M5, PPA-2, PPA-3 |
| superconductor | 2 | 3 | 2 | #1127 2026-11-18 05:49 | group2 | M7 |
| freezer-chiller | 1 | 1 | 0 | #1164 2026-11-18 06:45 | AI-combine | fz knob |
| paste-newmedia | 14 | 11 | 2 | #0214 2026-11-12 03:18 | AI-combine | tim knob (TS-M01, TS-M08, hispaste) |
| quantum | 16 | 23 | 0 | #0852 2026-11-17 02:23 | family | qp/ql/qubit knobs, quantum families |
| brains-core | 49 | 52 | 5 | #0060 2026-11-09 12:37 | AI-combine | brains / core knobs |
| lock-keys | 88 | 46 | 10 | #0017 2026-11-08 12:20 | lock | lock stack |
| games-boards | 44 | 22 | 8 | #0016 2026-11-08 12:20 | lock | game-board layer |
| vacuum | 1 | 1 | 2 | #0673 2026-11-16 10:43 | step4 | s4_film vacuum wraps, s4_enable radiative vacuum (process chamber), R9 air-gap layer, s4_heatlight H1 (vacuum radiation limit) |
| sound-vibration | 12 | 8 | 1 | #0002 2026-11-07 11:55 | step4 | s4_incl_sims sound (thermoacoustic cooling vs Carnot, ultrasound streaming in the channels, vibration harvest); s4_flow E1 oscillator numerics |
| magnets | 8 | 7 | 4 | #0734 2026-11-17 01:25 | step4 | s4_incl_sims magnets (field-energy store vs battery, magnetocaloric, MHD pump, mu-metal shield) + s4_bas route 6 (magnetic carrier) + MAG-1..4 (VSMS) |
| gravity | 2 | 2 | 0 | #0808 2026-11-17 11:52 | step4 | s4_incl_sims gravity (pump-free thermosiphon, gravity store); s4_flow E1 pendulum (gravity as restoring force); s4_extra_sims spin ring (orbital build family) |
| gunpowder-explosions | 3 | 3 | 0 | #0732 2026-11-17 01:23 | excluded-safety | energy numbers recorded in s4_incl_sims explosives_cold; EXCLUDED from the design set for safety (MAG-4 flag); no sim of use |
| superfluids-ionization | 4 | 4 | 0 | #0803 2026-11-17 10:38 | step4 | s4_incl_sims superfluid_ion (He II transport, electrolysis / hydrogen store round trip, ion-wind cooling) |
| reverse-loop-pump | 10 | 11 | 5 | #0733 2026-11-17 01:25 | step4 | s4_flow E3/E5 slow-down recovery diverted to targets |
| animal-natural | 4 | 4 | 0 | #0470 2026-11-16 01:31 | group2 | material library (M1-M7 libraries) |
| place-climate | 9 | 7 | 2 | #0062 2026-11-09 12:50 | AI-combine | worst/mid/best cases and place families |
| original-six | 24 | 5 | 0 | #0005 2026-11-07 11:57 | group2 | PPA-1..6 |
| nuclear | 10 | 8 | 2 | #0441 2026-11-16 11:38 | nuclear | separate secure files |
| software-syldrun | 65 | 41 | 5 | #0001 2026-11-07 11:53 | software | Syldrun lane A |
| tiers-selling | 96 | 62 | 3 | #0061 2026-11-09 12:42 | no-sim | tier lists (not a physics sim) |
| legal-admin | 196 | 103 | 19 | #0025 2026-11-08 12:28 | no-sim | legal / admin |
| bible-apps | 30 | 5 | 4 | #0001 2026-11-07 11:53 | no-sim | apps |
| organic-molecule-shapes | 3 | 3 | 0 | #0808 2026-11-17 11:52 | V2 | NAT-1..3 (nautilus channel, heat-powered circulation, molecule / periodic-table layouts) |
| pulsing | 3 | 1 | 1 | #0415 2026-11-13 12:16 | step4 | s4_flow E1 pendulum/resonance, s4_reverse R2 pulsed monitors, s4_lockphase L1-L5 |
| chip-arithmetic-splits | 11 | 9 | 0 | #0098 2026-11-09 02:51 | software | swstack (overflow.py, rounding.py, memory.py; tests) + V2 CHIP-1..3 exerciser |
| eyeglass-test | 2 | 1 | 0 | #0808 2026-11-17 11:52 | AI-combine | phoropter search (eye_search) plus s4 phoropter tuning of security knobs |
| dmz-mesh-software | 8 | 9 | 0 | #0893 2026-11-18 06:43 | software | software lane (10-software-code: dmz, mesh) |
| vehicles-places | 9 | 6 | 0 | #0023 2026-11-08 12:26 | group2 | PPA place families and workload set |
| stronger-lighter | 1 | 0 | 0 | #0095 2026-11-09 02:48 | group2 | M5 / PPA-2 material search |
| method-instructions | 296 | 169 | 34 | #0001 2026-11-07 11:53 | no-sim | method instructions (handled by the combine / tier loops / legal rules) |
| restamp-software | 1 | 1 | 0 | #0990 2026-11-18 01:04 | software | swstack (restamp fixtures) |
| supply-chain-variants | 7 | 2 | 0 | #0081 2026-11-09 01:33 | step4 | s4_extra_sims supply-chain variants (US-only / allies / world: cost, availability, cost per good unit); market research stays separate |
| missed-common-materials | 2 | 2 | 0 | #0897 2026-11-18 06:50 | group2 | material libraries (M1-M7 and PPA lists) |
| gen-tiers | 3 | 2 | 0 | #0465 2026-11-16 01:05 | AI-combine | Gen-1 / Gen-2 tiers |
| derating-handicap | 1 | 1 | 0 | #0913 2026-11-18 07:46 | earlier-screen+ | tier-cap rechecks (final_audit) re-run in checks |
| ac-dc | 0 | 0 | 1 | 2026-11-19 11:22 | step4 | s4_flow E2/E5 (DC distribution, phase/power factor, ripple) |
| pendulum-resonance | 0 | 0 | 2 | 2026-11-19 11:22 | step4 | s4_flow E1/E5 pendulum exchange; E7 M2 resonance timing |
| staged-boost-slow | 5 | 1 | 4 | #0057 2026-11-09 12:33 | step4 | s4_flow E3/E5/E7 net balance, diversion, zero-added-input boosts |
| self-running | 1 | 0 | 2 | #0080 2026-11-09 01:32 | step4 | s4_flow self-run fraction and outside-energy cut with recovery share |
| catalog-release | 4 | 5 | 3 | #0918 2026-11-18 08:07 | no-sim | release order / catalogs: later, no sim (-) |
| film-wrap | 1 | 1 | 2 | #1261 2026-11-18 10:47 | step4 | s4_film strip/overlap wrap model; M3-cover item race |
| robot-arms-optimus | 1 | 1 | 1 | #0045 2026-11-08 02:08 | step4 | s4_bas route 2 (AI-printed arms) + part B; PPA-1 / PPA-6 families in s4_post / s4_flow |
| heat-reuse-energy | 3 | 3 | 3 | #0470 2026-11-16 01:31 | step4 | s4_flow E3/E5 (slow-down recovery, diversion), s4_heatlight (heat to power: thermoelectric, mechanical, TPV, thermionic, within Carnot) |
| obsidian-volcanic | 2 | 2 | 1 | #0470 2026-11-16 01:31 | step4 | s4_bas route 4 (obsidian blunts on BAs; diamond / cBN edges); volcanic / all materials in the combine material sets |
| magnet-field-energy | 2 | 2 | 1 | #0735 2026-11-17 01:29 | step4 | s4_bas route 6 (temporary magnetic carrier); MAG-1..4 (VSMS) for storing / converting fields; not a combine knob |
| weld-mesh-lock | 1 | 1 | 2 | #0893 2026-11-18 06:43 | step4 | s4_bas route 1 (joins: laser fuse, diffusion bond, braze, regrowth; seam resistance and arsenic) |
| bas-thin-film | 0 | 0 | 5 | 2026-11-19 11:51 | step4 | s4_bas (routes 1-6, part B), s4_film, s4_enable |
| heat-as-light | 0 | 0 | 1 | 2026-11-20 12:14 | step4 | s4_heatlight H1 (guided thermal light through coated channels, blackbody limit) and anti-Stokes cooling |
| prism-mats-enablers | 0 | 0 | 1 | 2026-11-20 12:11 | step4 | s4_enable (the prism / optical work and materials as enablers across all concepts and inventions) |
| light-instead-of-wires | 1 | 1 | 0 | #0306 2026-11-12 06:12 | step4 | s4_enable B (optical data energy, power by light), s4_flow E6; prism optical memory in the combine |
| pulsed-instead-of-constant | 3 | 1 | 1 | #0415 2026-11-13 12:16 | step4 | s4_pulse (pulsing per medium: power, heating, cooling, magnets, lasers, fluids, data; BAs; 16 inventions) + stacked loop knobs pulsed_*; the pulsed laser #10 earlier (s4_enable pulsed HAZ, s4_reverse R2) |
| heat-powers-cooling | 2 | 2 | 1 | #0394 2026-11-12 11:23 | step4 | s4_pulse heat_driven_cooling (absorption / adsorption / thermoelectric chain, Carnot-checked) + knob heat_driven_cooling; s4_heatlight conversions |
| conduit-materials | 1 | 1 | 1 | #0469 2026-11-16 01:18 | step4 | s4_pulse conduit (13 fluids and gases incl. the new gel placeholder; capillary barrier in BAs stencils) + knob conduit_fluid; s4_channels |
| arsenic-recapture | 0 | 0 | 1 | ? | step4 | s4_growth recapture (capture x reincorporation, stable-time extension, energy in the lost vapour) + furnace heat recovery; knob recapture |
| dilution-flux-growth | 0 | 0 | 1 | ? | step4 | s4_growth dilution (flux / solution growth: boron solubility, temperature drop, growth-rate, energy); knob dilution_flux |
| dosed-injection | 0 | 0 | 2 | ? | step4 | s4_growth dosing (reservoir temperature, window P_eq to cold-spot, pulsed valve) + feeding (steady vs intermittent); knobs dosed_overpressure, intermittent_feed |
| liquid-trap | 0 | 0 | 1 | ? | step4 | s4_growth feeding (liquid trap vs open chamber) + knob liquid_trap; s4_vessel liquid cover and funnel |
| intermittent-feed | 0 | 0 | 1 | ? | step4 | s4_growth feeding: intermittent sawtooth vs steady supply, film per arsenic fed |
| gap-fill-next-best | 0 | 0 | 1 | ? | step4 | s4_fill (Bruggeman voids, grain boundaries, rough interface; 10 fillers; the methods) + knob gap_fill in s4_growth |
| larger-grains | 0 | 0 | 1 | ? | step4 | s4_fill larger grain size and tile size vs boundary resistance |
| coated-channels-tree-vein | 1 | 1 | 1 | #0803 2026-11-17 10:38 | step4 | s4_channels (tree / vein / root / helix networks with coatings), s4_pulse conduit media |
| stencils-templates | 0 | 0 | 1 | 2026-11-19 11:51 | step4 | s4_bas route 5 (stencils / templates), s4_fill methods (stencil push), s4_enable ceramic stencils |
| sim-tests-coverage | 0 | 0 | 3 | ? | step4 | s4_simcov (SIM-COVERAGE table), s4_module_tests (tests for every step-4 sim), SIM-REGISTRY section 7, s4_loop.sh |
| vessel-shapes | 0 | 0 | 1 | ? | step4 | s4_vessel vessels (tub, hole in the ground, lids, funnel head, reflux) |
| centrifugal | 0 | 0 | 1 | ? | step4 | s4_vessel spin (centrifugal drift of bubbles and grains, pulsed spin with regeneration); earlier spinning ideas #0733 / #0738 / #0742 (s4_flow E1 oscillators) |
| centripetal-reverse | 0 | 0 | 1 | ? | step4 | s4_vessel spin (inflow vortex, cyclone-style inward collection, counter-rotation) |
| multi-chamber | 0 | 0 | 1 | ? | step4 | s4_vessel canals (staged multi-chamber transfer) + architectures |
| generic-designs | 0 | 0 | 1 | ? | step4 | s4_vessel architectures: PUBLIC ampoule, multi-zone CVD, cluster tool, cascade reactor vs the |
| webs | 0 | 0 | 1 | ? | step4 | s4_vessel webs (film pattern, radial / spiral channels, lattice scaffold, gas gutters) |
| canals-locks | 0 | 0 | 1 | ? | step4 | s4_vessel canals (gated stages, side ponds, lock energy) + staged_paths for cooling / data / power; knob staged_levels in s4_stack_opt |
| names-equation | 1 | 1 | 0 | #0497 2026-11-16 04:36 | step4 | s4_extra_sims names equation (speed, ingenuity, uniqueness weights; first pass) |
| mold-ported-near-net | 0 | 0 | 1 | ? | step4 | s4_mold (vapour / liquid / powder routes through N ports, placement coverage, mold materials and release, the shapes as molds, rebuild in place) |
| seed-crystal | 0 | 0 | 1 | ? | step4 | s4_mold seeded: seed size, orientation, quality, growth rate vs defects, slicing and seed reuse |
| heatshield-space-note | 2 | 2 | 4 | #0080 2026-11-09 01:32 | step4 | NOTE kept : section 10 notes kept for later; space family (PPA-5 Sunreach) already in s4_flow / s4_enable / s4_heatlight; no heat-shield sim yet (carry-forward) |
| rocket-engine-track | 0 | 0 | 2 | ? | step4 | s4_rocket (PUBLIC Raptor basics + nozzle / Bartz / regen / film / transpiration physics; throat, materials, system pairings, instability, coolants, fuels, parts, priorities, clog / wear); section 8f |
| engine-goal-cards | 0 | 0 | 3 | card-answers ?  | step4 | s4_rocket goals (six goals), fuels, priority, clog_wear; every option kept; filing decided after step 4 results |
| throat-wear-direction | 0 | 0 | 1 | ? | step4 | s4_rocket neck_wear (how, where, direction, recession by channel option); section 8f |
| throat-ideas- | 0 | 0 | 1 | ? | step4 | s4_rocket throat_modules 1-5; s4_allcombos; section 8g |
| suction | 0 | 0 | 1 | ? | step4 | s4_rocket throat module 6; s4_allcombos; s4_vehicle; s4_spin |
| cycle-back-combos | 0 | 0 | 2 | ? | step4 | cycle-in (s4_cycle_in, s4_allcombos, s4_vehicle, s4_spin) and appendix (section 8j) |
| vehicle-shape | 1 | 1 | 5 | #0700 2026-11-17 12:10 | step4 | s4_vehicle (bodies, fins, vents, umbrella, eggs); section 8h |
| spin-rotate | 0 | 0 | 2 | ? | step4 | s4_spin (three phases, 26,352 combinations); section 8i |
| tests-demand | 0 | 0 | 2 | ? | step4 | dedicated tests per addition; SIM-COVERAGE tonight table |
| shed-jacket-snake | 0 | 0 | 1 | ? | step4 | s4_shed (jacket Pareto, snake features); section 8i2 |
| counter-agents-pulsed | 0 | 0 | 2 | ? | step4 | s4_counter (counter agents, continuous vs pulsed vs controlled bursts); section 8i3 |

**Messages, idea-like messages and mapping by day (Part A, since day one):**

| day | the messages | idea-like | mapped to a class | matched no class (classified below) |
|---|---|---|---|---|
| 2026-11-07 | 6 | 3 | 3 | 0 |
| 2026-11-08 | 46 | 14 | 11 | 3 |
| 2026-11-09 | 49 | 14 | 11 | 3 |
| 2026-11-11 | 1 | 0 | 0 | 0 |
| 2026-11-12 | 302 | 54 | 44 | 10 |
| 2026-11-13 | 21 | 1 | 1 | 0 |
| 2026-11-15 | 2 | 0 | 0 | 0 |
| 2026-11-16 | 272 | 68 | 60 | 8 |
| 2026-11-17 | 178 | 63 | 56 | 7 |
| 2026-11-18 | 402 | 137 | 120 | 17 |

**Classes still without a full model (2) - honest gaps:**

| class | messages | status | where / what is missing |
|---|---|---|---|
| gunpowder-explosions | 6 | excluded-safety | energy numbers recorded in s4_incl_sims explosives_cold; EXCLUDED from the design set for safety (MAG-4 flag); no sim of use |
| organic-molecule-shapes | 6 | V2 | NAT-1..3 (nautilus channel, heat-powered circulation, molecule / periodic-table layouts) |

**Instruction and step-4 messages, one row each (-):**

| message | what noted (summary) | where handled | status |
|---|---|---|---|
| | instruction: 'all my words' includes instructions | s4_nomiss parses the whole master (Part A, Part B, appended messages) incl. instructions; this table | DONE |
| | 'Literally all my words' | same; all 1,279 + 521 + 70 parsed | DONE |
| | 'Like the combine loop instructions' | combine-loop instructions are in the process-rules table below (loop until plateau under 0.5% twice, worst/mid/best, keep options, stringent checks every round) | DONE |
| | parallel worlds | s4_reverse R8/R9/R10 world simulator (6 attacker styles); s4_osiso (real OS-level isolation); s4_apply options | DONE (A for world effects) |
| | safety areas run on own compute power | s4_apply R4 / R6 (eight separate resources + backups) in every combine run; s4_osiso real namespaces + seccomp | DONE (real isolation on one machine; no cgroups) |
| | backups of the compute power | R4 (1 backup) and R6 (3 backups) options; R7 shown as an option | DONE |
| | separate sanitized dimension for updates | s4_osiso profile with no network and read-only mounts for the update step; step-2 stage tests rerun in guard/ | PARTLY (OS-level only; concept model in step 2) |
| | entry points where data begins or leaves | s4_options interceptors at entry points; step-2 stages | DONE |
| | anything not entering there is blocked | s4_osiso deny-by-default profiles (leak counts per profile) | DONE |
| | random number generators | s4_reverse R4 (CSPRNG vs Mersenne Twister vs golden-angle decoy slots; attacker prediction) | DONE |
| | apply separate compute power in any way possible | s4_apply DOMAINS: 16 domains + every item + every PPA family; inner option in the combine | DONE (A) |
| | the concept as well | s4_apply (the concept = separate resources, isolated, with backups) applied to cooling, memory, keys, control etc. | DONE (A) |
| | Card 1: keep all options for step 4 | all options are carried: R0-R7, E0-E6 erase options, the four interceptors separately, falsify as 4th erase option, SiC three CTE values | DONE |
| card-answers | cards C2-C11: keep all for step 4; C6 all seven resources isolated with backups; C9 SiC three values; C10 falsify as 4th option; C11 both real and stand-ins | s4_apply, s4_options, s4_osiso + stand-ins, s4_sic | DONE |
| | samples for Syldrun tier trees | catalog / release order; later; no sim | NO SIM (catalog; later) |
| | Syldrun gets its own catalog | catalog; later | NO SIM (catalog; later) |
| | nuclear and trade secrets get their own | catalog; nuclear stays separate (N1/N2 on hold) | NO SIM (catalog; later) |
| | full one has no overlap with the others | catalog; later | NO SIM (catalog; later) |
| | unless it needs to be, you'll check | catalog; later | NO SIM (catalog; later) |
| | full one may hold anything not secret or gov-flagged | catalog rule; later | NO SIM (catalog; later) |
| | you know where and how by now | catalog; later | NO SIM (catalog; later) |
| | AC / DC, pendulums, speed boosts / slow-downs at stages | s4_flow E1 (pendulum numerics), E2 (AC/DC), E3 (staged chain), E4 (physics bounds), E5 (16 domains); items and families via s4_post | DONE (A) |
| | one goal: run non-stop / on its own, like pendulums | s4_flow E5 self-run fraction per design | DONE (A) |
| | the boost/slow thing will help this | s4_flow E5: share of the cut in outside energy that comes from recovery | DONE (A) |
| | speed-ups cost energy; slow-downs free it and it is diverted | s4_flow E3/E5 net balance with diversion targets and closure error 0.0 | DONE (A) |
| | boosts with no or little added input | s4_flow E7: best low-input boost mix per design (M1-M5), net energy per boost, no free energy | DONE (A) |
| | 'Yes correct you understand' | confirmation of reading | NO SIM (confirmation) |
| | film wraps were mine; strip / best shapes | s4_film (strip width, overlap, turns, layers; vacuum and air; 3 cases); CARDS-BAS-FILM | DONE (A) |
| | they turned out not as good | recorded; kept as options (not dropped) | DONE |
| | do my 'all and combos' statements for mats cover this? | chat; answered by the parent (the materials in the combine already run all combinations) | CHAT |
| | BAs is public but nobody knows how to make? | chat; BAs public; making routes tested in s4_bas | CHAT -> s4_bas |
| | make me cards for that | CARDS-BAS-FILM-2026-11-19.md written earlier by the parent / earlier stretch | DONE |
| | answering keeps it mine, no claims issues? | claims question; parent handles | CHAT (claims; not model work) |
| | 'choose all in step 4' as an answer? | claims question; parent handles | CHAT (claims) |
| | good enough or need more cards? | no further cards needed; none created | DONE |
| | if I answer and step 4 solves it, mine to patent? | claims question; parent handles | CHAT (claims) |
| | didn't you say no one has saved it? | claims / prior-art question; parent handles | CHAT (claims) |
| | Ok cards | go-ahead for the card step | NO SIM (confirmation) |
| | BAs film-making routes: assembly line, AI-printed arms, lasers, obsidian, filter / stencil layers | s4_bas part A routes 1-5 (the ideas, attributed) | DONE (A) |
| | BAs is a metal so magnets / a temporary magnetically charged coating or solution could pull it through or soak it precisely, to make it extra thin or any size | s4_bas route 6 (the idea, attributed): native magnetic pull, temporary magnetic carrier, pull-through of the stencil pores, removal residue, contamination, effect on conductivity (worst/mid/best) | DONE (A); real removal data = carry-forward |
| | '?' (BAs question) | chat; answered by the parent (BAs is a semiconductor compound; gas-phase growth routes are the usual way to build it) | CHAT |
| |  | chat; answered by the parent; honest limit in section 8 (defects, grain boundaries, arsenic handling) | CHAT |
| |  | the stance: tested as routes 1-6, enablers, heat / light, channels | DONE (A) |
| | 'Precisely' | confirmation | NO SIM (confirmation) |
| |, like heat in outer space | s4_enable radiative-vacuum; s4_film vacuum wraps; the earlier #0673 (Nov 16) vacuums like outer space; R9 air-gap layer | DONE (A); finding: vacuum helps containment and insulation, radiation alone removes <1 W/cm2 |
| | the prism and so on, and mats, can help all concepts, ideas and inventions | s4_enable (A: BAs routes; B: AC/DC, pendulum, boost / slow-down; C: all 16 inventions); ladder in section 4 | DONE (A); enablers are post-processing, not combine knobs (carry-forward) |
| | let heat leave as light through prism-steered tiny coated channels; convert excess heat to other energy to help cool and / or power the devices | s4_heatlight (H1 guided light, H2 conversion efficiencies within Carnot, H3 BAs, H4 all 16 inventions) | DONE (A) |
| | 'all I just said... ?' | answer: tested now in sections 4, 8 (earlier steps covered only parts) | DONE |
| | 'No I mean since day 1' | audit scope = every message since #0001; per-day table and earliest dates in this section | DONE |
| | 'It's in my words' | same; the master record is the source | DONE |
| | 'Yes' | confirmation | NO SIM (confirmation) |
| |  | step 4 includes all ideas since day one; classes table lists the earliest message of each idea | DONE |
| | the coated channels should have happened with the tree and veins | s4_channels: coatings tested inside tree / vein / cluster-root / helix shapes (the #0803 Nov 17; #0910 and #0911 and #0974 Nov 18); fluid, light, magnetic / pre-planned routing; all 16 inventions | DONE (A); double and higher helices, build-difficulty tiers = carry-forward |
| |  | no one can honestly promise that; what this report gives is the measured audit (classes, per-day table, unmapped list classified, gate script s4_gate.py) and the honest gaps list | DONE (see gaps) |
| | 'since step 4 now has literally everything and all combos ' | optimism about a result; step 4 reports what the models show (stacked cut, plateau, honest gaps); no claim beyond that | CHAT (hope; answered by the results) |
| | BAs: dilutions; arsenic burns off at growth temperature (it is vapour, not radiation): recapture and reintroduce; worst case convert to energy; dilute / solution so it cools and lasts longer; inject arsenic and bond chemicals as often or little as optimal | s4_growth.py (recapture, furnace heat, dilution / flux, dosing, toxicity, combined recipe search 2^14) + knobs; section 8b | DONE (section 8b) |
| | '?' | s4_fill larger: grain and tile size vs boundary resistance (answer: yes, up to growth limits); section 8c | DONE (section 8c) |
| | fill remaining rough spots with the next-best conductors so smoothness is almost as good | s4_fill.py (voids, grain boundaries, rough interface, 10 fillers, interface sweep, the methods) | DONE (section 8c) |
| | make sure all proper sims and tests exist for all this; add to step 4 | s4_module_tests.py + s4_simcov.py (SIM-COVERAGE) + registry section 7 | DONE (SIM-COVERAGE) |
| | do this (sim coverage) for all things, not just tonight's | s4_simcov.py covers every inventions-master row, sweep item, idea class and tonight's list; merged into the INCLUSION-MATRIX | DONE (SIM-COVERAGE merged into the matrix) |
| | add any new sims and tests needed to step 4 | s4_extra_sims.py (spin ring, supply-chain variants, names equation) + s4_module_tests.py; gaps listed in SIM-COVERAGE | DONE |
| | if the solution is a liquid, the gas cannot escape as easily; | s4_growth feeding / liquid_trap; s4_vessel liquid cover | DONE (section 8b) |
| | not a steady supply gets way more out of it: material yield and supply rate vs baseline for liquid-trap and dosed routes | s4_growth feeding: steady vs intermittent, open vs liquid, worst / middle / best | DONE (section 8b) |
| | include the things it sits in (vacuum or not): tub, hole in the ground, covered or partly covered, shapes that make the gas collect and leave in one spot for re-bonding; distillery, beakers, funnels | s4_vessel vessels, webs gas paths; section 8d | DONE (section 8d) |
| | add centrifugal force | s4_vessel spin: centrifugal drift, pulsed spin, regeneration | DONE (section 8d) |
| | the reverse of that force (centripetal: vortex inflow, cyclone inward collection, counter-rotation) | s4_vessel spin vortex and counter-rotation | DONE (section 8d) |
| | multi-chambers of any designs on record | s4_vessel canals / architectures (the multi-chamber) | DONE (section 8d) |
| | generic designs, any (public multi-chamber and reactor designs as baselines and combos; mark PUBLIC) | s4_vessel ARCH: ampoule, multi-zone CVD, cluster tool, cascade reactor marked PUBLIC | DONE (section 8d; marked PUBLIC) |
| | 'Understood. Mine should win anyways' | reported honestly: the designs win only in the best case; a public cluster tool / cascade reactor wins in the worst / middle case (section 8d) | CHAT (answered by the result) |
| | webs too (spiderweb radial / spiral, mesh, lattice) | s4_vessel webs: film, channels, scaffold, gas paths, layout | DONE (section 8d) |
| | canals and locks (gated stages for solution level, gas, pressure, temperature; also cooling / data / power paths) | s4_vessel canals, staged_paths; knob staged_levels | DONE (section 8d) |
| | 'Awesome 💛' | no new instruction | CHAT (no action) |
| | grow BAs inside a mold of the final shape with two or the best number of ports so arsenic gas cycles out and is reintroduced, with stabilizers / bond-forming feeds to keep it bonded or rebuild the crystal in place: finished solid, no reforming | s4_mold.py routes (vapour / liquid / powder), placement, mold materials and release, the shapes as molds, rebuild in place; section 8e | DONE (section 8e) |
| | a large chunk of crystal (seed) so there are bigger pieces faster | s4_mold.py seeded: seed size / orientation / quality vs rate and defects, grow-then-slice, seed reuse; section 8e | DONE (section 8e) |
| |  | BAs is a synthetic (lab-grown) crystal, so every step-4 BAs sim already assumes synthetic material; controlled seeds, purity and defects are modelled in s4_mold seeded | DONE (noted in section 8e; no new sim) |
| | 'Sweet' | no instruction | CHAT (no action) |
| | 'It'll be a trade secret, wouldn't it?' (with the 1:49 AM card answer: keep the BAs method handling private for now, decide with the lawyer later) | process rule: BAs growth methods stay in the private step-4 files (permissions 600/700), left out of the safe summary and anything shared; legal question answered by the parent, not a sim | DONE (process; see section 11) |
| | a trade secret | legal question for the lawyer / parent, not a sim; nothing filed | CHAT (legal question, nothing done) |
| | ', I think?' | legal / process question; nuclear stays separate; nothing filed | CHAT (legal question, nothing done) |
| |  | process note: filing happens after everything is done; nothing filed or sent | CHAT (no action) |
| |  | process note: no filing before drawings and claims; step 4 only produces results | CHAT (no action) |
| | on the boron (BAs method): trade secret may be best because it is closed doors, but if others figure it out the owner cannot then use it; maybe file then | strategy question for the lawyer (trade secret vs filing the BAs method); listed in the final report as an open decision for the owner and the lawyer; BAs method details stay private in step-4 files; nothing filed | CHAT (strategy for the lawyer, nothing done) |
| | worst comes to worst the owner files what is fine now and the lawyer decides the rest | strategy note for the lawyer; nothing filed or sent | CHAT (strategy for the lawyer, nothing done) |
| | question: has a patent lawyer ever said an invention was not good to go and then kept it themselves? | legal question for the parent / lawyer step, not a sim; nothing done | CHAT (legal question, nothing done) |
| | answer to the lawyer question: only worry would be a lawyer saying it is free to do but world-changing, then running overseas to sell | legal / strategy worry for the lawyer step (the words: 'worry'); nothing done; reason for the filing-first and sealed-file approach | CHAT (worry noted, nothing done) |
| | 'Wanted the word worry but got work' | correction: 'work' means 'worry' | CHAT (typo fix, no action) |
| | keep note that some of this, when | kept as a note: section 10 notes kept for later; PPA-5 space family; no heat-shield sim yet; flagged for the lawyer step | DONE (note kept; carry-forward) |
| |  | REMINDER REQUEST for the parent: about 2 weeks from Nov 20 2026 (around Dec 4 2026) ask about 'that part' (it follows, the heat-shield note, so most likely the heat-shield / space-use note; to be confirmed); no routine created by this run | DONE (reminder passed to the parent; nothing scheduled here) |
| |; free info and any free rocket info; the inventions and new mats may build a better engine, the hourglass-shaped thing at the bottom of Starship | s4_rocket.py (PUBLIC baseline + the pairings), results section 8f; earliest earlier related words: Starship power pack #0080 (Nov 9), TPS on Starship #0647 (Nov 16), heat shield | DONE (section 8f) |
| | ' and ?' | legal question for the parent / lawyer step; nothing filed; the PUBLIC marking in the results separates public inputs from the combinations | CHAT (legal question, nothing done) |
| |  | legal / strategy statement for the lawyer step; sims are pointers, not proof; export-control review listed as a carry-forward | CHAT (nothing filed) |
| | ' if I can help that's Coolio' | no instruction | CHAT (no action) |
| |  | answered by the parent; cards were then made by the parent | CHAT (answered by the parent) |
| |  | no instruction | CHAT (no action) |
| | 'True' | no instruction | CHAT (no action) |
| | toss cards now for what is likelier to pop up so the owner can solve before step 4 | cards were produced by the parent (rocket engine choices, engine and heat shield problems, engine flash cards); answers 'Keep all for step 4' covered in section 8f (fuels, parts, priorities, six goals, clog / wear) | DONE (section 8f) |
| |  | no instruction | CHAT (no action) |
| | 'those I ?' | legal question for the parent / lawyer step; the sealed file records optional choices; the picks are 'keep all' | CHAT (legal question, nothing done) |
| | toss solving cards the owner may get hit with, like the Syldrun ones | cards by the parent; covered by section 8f (problems: throat, weight, clog / wear, shield excess heat, material temperature limits, combustion instability) | DONE (section 8f) |
| | cards the owner answers by typing, like the flash cards, if need be | cards by the parent; the answers were 'Keep all for step 4'; no typed ideas given | DONE (no typed ideas to include) |
| | 'so wait, nothing to solve... the AI cards where boxes needed solutions... I answered by thinking things up' | process question for the parent: step 4 tries every option itself; typed ideas stay welcome (they are logged and added) | CHAT (answered by the parent) |
| | 'these ? should I still answer?' | process question for the parent; the 'keep all' answers are covered by sims, nothing is left unsolved without a note | CHAT (answered by the parent) |
| |; rifled screw-shaped design so; lightweight thin sheets that weld shut over holes; liquid flow in with the shapes; magnetic forces; the boron methods | s4_rocket throat_modules modules 1-5 (worst / middle / best), tests throat; s4_allcombos full product; results section 8g | DONE (section 8g; PUBLIC overlaps flagged: swirl / vortex injection, rifled / film cooling, self-healing coatings, MHD nozzles) |
| | 'Add suction in' | s4_rocket throat_modules module 6 (suction), s4_allcombos suction axis, s4_vehicle suction vents, s4_spin suction axis; tests throat / allcombos / vehicle / spin | DONE (section 8g) |
| | 'step 4 will try everything... I pray ' | SKIPPED-AND-LOW-RANKED appendix (section 8j); combination-coverage counts; s4_allcombos; s4_vehicle; s4_spin; combine cycle-in | DONE (appendix) |
| |  | combine cycle-in (all triples + random sample), s4_allcombos, s4_vehicle, s4_spin full products; count reported | DONE (counts in appendix A) |
| |  | s4_vehicle: radiating area, flux drop vs total heat; answer in section 8h; fins and umbrella tables | DONE (answer: both; net shown) |
| | Starship itself needs a new design: top with more surface area, reverse cone / bullet, two pieces sticking out as heat spreaders and catch points, engines benefit; diamond / cone points both ends; extendable pieces; angled vents | s4_vehicle: bodies, fins, vents, materials, full product 244,944 combinations; tests vehicle; section 8h | DONE (section 8h; PUBLIC overlaps: blunt-body theory, Starship flaps and catch pins, deployable radiators) |
| | 'Umbrella shaped and or concept' | s4_vehicle umbrella axis (2x and 3x), full product; tests vehicle; section 8h | DONE (PUBLIC overlap: NASA ADEPT and HIAD) |
| | ' reverse cone shape is' | s4_vehicle: bullet body x umbrella (included in the full product; family table) | DONE (section 8h) |
| |  | s4_vehicle egg_sweep: 75 eggs (5 shape indices x 5 asymmetries x 3 orientations) plus eggs in the full product with umbrella, fins, vents, materials; tests vehicle | DONE (section 8h; pyriform term not implemented, flagged) |
| |  | no instruction; step 4 results follow | CHAT (no action) |
| |: spin the entire engine on ball bearings / side bearings and / or a giant crankshaft, spin the lower sections, rotate the nozzles; spinning could displace gas / heat / pool it to flush or siphon | s4_spin.py: 16 part subsets x 5 speeds x channels x swirl x suction x flush x counter-rotation, three phases, w/m/b (26,352 combinations); tests spin; section 8i | DONE (section 8i) |
| | ' step 4 will do that' | s4_spin.py phases run separately (ascent, landing burn, reentry) with matched comparison and four verdicts; all combinations tested | DONE (section 8i; verdict is mixed, see results) |
| | 'Time left till results' | answer is the time-left estimate in the final report (rule); nothing to simulate | DONE (answered in the final report) |
| | the life and mine easier | reuse kit REUSE-STEP4-2026-11-20.md (how to rerun the whole step 4 with one command, what each script does, where the results are); turning it into a saved skill is for the parent (skill-authoring); nothing was installed or shared | DONE (kit written; skill creation passed to the parent) |
| |  | dedicated sims and tests for every addition -; SIM-COVERAGE table section 'Tonight's additions: idea id -> sim -> tests' | DONE (SIM-COVERAGE section) |
| |  | no instruction (parent: results wait for the owner) | CHAT (no action) |
| | cheaply made jacket, disposable like a snake shedding its skin; find the | s4_shed.py: SHED-JACKET (8 materials x 6 thicknesses x 4 layers x 3 attachments) x 256 snake-feature subsets x 5 applications, Pareto and sweet spot w/m/b; snake features on jacket, channels and vehicle shape; tests shed; results section 8i2 | DONE (section 8i2; PUBLIC overlaps flagged: ablative / sacrificial TPS, peel-off layers, snake-scale biomimetics) |
| | ' and 'supers' sprayed to keep heat in check better (a gas, a gel, pykrete) | s4_counter.py: COUNTER-AGENT module, 18 agents (gas, liquid, gel, solid, supers), 3 locations (throat, nozzle skirt, heat shield), 14 injection modes, 3 intensities, plain vs the channels, with / without shed jacket; w/m/b; tests counter; section 8i3 | DONE (section 8i3; PUBLIC overlaps flagged: film / transpiration, water-spray and gel fire-fighting, ablative and ice layers, supercritical coolants) |
| | 'Night' | no instruction | CHAT (no action) |
| |  | s4_counter.py: continuous vs open-loop pulsed (1 / 10 / 100 / 1000 Hz x duty 0.1 / 0.25 / 0.5) vs sensor-triggered controlled bursts at hot spots, matched comparisons on warping and hole formation at the throat, nozzle skirt and heat shield, w/m/b; tests counter; section 8i3 | DONE (section 8i3; links to the pulsing idea #0415 Nov 13 and) |
| |  | s4_rocket neck_wear: how (doghouse ratcheting, oxidation / erosion, fouling, hot streaks), where (throat, over channel centres, under hot streaks), direction (thins and bulges toward the hot gas; throat diameter grows); wall-temperature and recession table by channel option, w/m/b; results section 8f | DONE (section 8f; PUBLIC mechanisms, assumed rates) |
| | how long until the results, so the owner | answer is the time-left estimate in the final report; nothing to simulate | CHAT (answered in the final report) |
| card-answers-rocket | card answers 2:18 / 2:20 /: Parts, Fuels,; Throat, Weight, Clog/wear, Shield excess heat, Material temp limits, Combustion instability: keep all; Melting, Many flights, More push, Reentry, Lighter, Catch problems: keep all | s4_rocket fuels, parts, priority, goals, clog_wear, throat materials, instability, heatshield; section 8f | DONE (section 8f; filing not decided here) |
| | (1) pulsing instead of constant flow (power, heating, cooling, magnets, lasers, fluids, data) to save power and control heating, with all the rest and all the inventions; (2) excess heat energy powering cooling (absorption / adsorption / thermoelectric); (3) conduit materials (fluids, gases, the rest, plus the new things); apply to BAs film making and all step 4; earliest earlier mentions: pulsed laser #0415 (13 Nov), excess heat absorb / relay #0394 (12 Nov), materials gas / liquid #0469 (16 Nov), veins / helix fluid transfer #0803 / #0910 | s4_pulse.py (pulsing per medium, heat-driven cooling, 13 conduit media, BAs section, 16 inventions) + stacked loop knobs; sections 4g-4i; class rows pulsed-instead-of-constant, heat-powers-cooling, conduit-materials | DONE (sections 4g, 4h, 4i, 8; stacked loop 4f) |
| | question: estimate of time left | answered in the report to the parent (final-stage timing); no model work | CHAT (status request) |
| |  | no cards are needed unless a real decision appears; CARDS-STEP4 is written only then (see section 11) | DONE (cards: see section 11) |
| | order: everything in, then improvements loop, then | followed: inclusion pass (s4_inclusion.py) -> stacked improvement loop (s4_stack_opt.py, plus combine rounds) -> check loop (s4_final_checks.py, guard rerun) -> results | DONE (sections 4e, 4f, 9a2, 11) |
| |  | agreement: the owner will not hold anything back; the inclusion pass puts everything into step 4 | DONE (acknowledgement; inclusion pass) |
| | FINAL INCLUSION PASS: include literally everything before, so all is done for filing as one | s4_inclusion.py: every message and every inventions-master row, idea -> earliest id and date -> where included -> status; INCLUSION-MATRIX-2026-11-20 (.md /.csv) and INCLUSION-LEDGER (per message); gaps found were added (s4_incl_sims.py) | DONE (section 9a2; matrix file) |
| | question (cut off): 'Doesn't that mean another 65' (filing cost follow-up to) | filing / cost question; the parent handles; nothing filed or paid here | CHAT (filing; not model work) |
| | question: thought new filings would be needed, as said earlier | filing question; the parent handles (nothing filed here; step 4 files nothing) | CHAT (claims / filing; not model work) |
| | The owner'll never file | s4_gate.py: a re-runnable completeness gate (fails if any master message is unclassified, any appended t-message has no audit row, or any class lacks a target); run at the end of this step | DONE (gate result in section 11) |
| | the new inventions when complete may help; test the existing ones as tools | s4_bas part B (tested now) + carry-forward list | DONE now / CARRY-FORWARD for the rest |

**The 73 idea-like messages that matched no class, classified:**

| id | text | class / where |
|---|---|---|
| A0035 |  | chat / style request |
| A0043 |  g | chat / process |
| A0046 |  | business (recipient) |
| A0077 | ? | chat / question |
| A0083 | Love you, make us and Elon proud 🤗💛 | chat |
| A0086 |  b | process rule: keep old options separate (honoured: all options kept) |
| A0135 |  | process rule: private vs public files |
| A0153 |  the | business (fees, money; not model work) |
| A0198 | ? | business (address) |
| A0268 | Do we have enough to invent more | chat / question |
| A0330 |  | IDEA mapped: faster memory tier for the 'elevator' part of the stack = tower / memory-tier knobs of the combine (earlier steps) |
| A0349 |  | chat / question |
| A0377 | ? | IDEA mapped: more units and lower heat = cooling towers + tier options in the combine |
| A0383 |   | chat |
| A0384 |   | process rule (method choice for a past run) |
| A0403 | Yes please make.it correct | chat |
| A0471 |  versi | IDEA mapped: best / fastest-cheapest / middle versions = worst/mid/best convention |
| A0537 |  | process (cards) |
| A0601 |  🙏 | process (plain language) - honoured: plain numbers up top |
| A0615 |  🙏 | process (reminders) |
| A0625 | ? | chat / business question |
| A0632 |  | IDEA mapped: apply to all levels = 'apply everywhere' in s4_apply and step 4 two-way combine |
| A0694 |  | chat |
| A0696 |  | chat |
| A0701 |  pro | IDEA mapped: use the stuff to speed manufacturing / packaging = PPA-6 Swiftforge family + BAs film routes (s4_bas part B) |
| A0707 |  me | process (earlier list) |
| A0711 |   | process (explanation of an optional-engineering idea; kept in the sealed file) |
| A0824 | Perfect, yes use your judgment 😊 | chat |
| A0849 |  🙂 | process (plain pieces and words) |
| A0854 |  ca | IDEA mapped: fields / products the stuff makes better = items and families in s4_post (every PPA family and item) |
| A0868 |  💛 | process rule (check all ways) - honoured: all-pairs searches |
| A0879 |  | business (event summary) |
| A0881 |  🙏 | process (cards) |
| A0888 |  | IDEA mapped: all ideas, concepts, everything = two-way combine across all domains |
| A0907 |   | business (provisional / refinement cost concern) |
| A0980 |  | chat |
| A0999 |  | process rule: use secrets but keep hidden (honoured) |
| A1041 |  alw | AI-security instruction:  (Syldrun rule; carried by the 10 safety checks and the lock designs; not a sim) |
| A1091 |  | process (cards) |
| A1128 |   | process (order of work) |
| A1129 | You mentioned questions, what could there be? | chat |
| A1149 |  | process: demos use public things not the |
| A1186 | ? | chat / question |
| A1210 | . | process (priors) |
| A1230 | ? | chat |
| A1234 | ? | chat |
| A1241 | ? | IDEA mapped: speed without quality loss = speed objective vs accuracy checks (identical outputs verified in s4_osiso legit hash) |
| A1278 | ??? | AI-security question: did any computer see / run / steal the stuff (answered in earlier audit; not a sim) |
| B0001 |  g | same as A0043 |
| B0013 |  b | same as A0086 |
| B0036 | Is that a good idea?    <search-snippet:2147e498aec0; search-snippet:9869b227c86b; search- | chat |
| B0037 | ?    <search-snippet:2147e498aec0; search-snip | same as A0377 |
| B0072 | [card@1609] pla | process (military wording) |
| B0144 |   | same as A0711 |
| B0249 |     <tid-quote in files (134ad88440e63252993203a749b | same |
| B0264 | Also try multi 🔑    <memory journal; tid-quote in files (05d461a3c174992942b4112e161c509e4 | IDEA mapped: multi-key = keys resource R6 and lock-phase L1/L2 |
| B0343 |     <tid-quote in files (05d4 | same |
| B0386 | AI use (the words,  + ; CONFIRMED): the invention, as already descr | IDEA mapped: AI use of the inventions = AI-combine flagship |
| B0390 | ?    <memory journal | same |
| B0398 | ?    <tid-quote in files  | same |
| B0400 | Yea just an idea    <tid-quote in files (539e9d33ac4e90b46293b8206d994f2173a5d29f0444765f6 | chat |
| B0404 | ?    <tid-quote in files (539e9 | same as A1241 |
| B0498 | ?    <tid-qu | same |
| B0503 |  versi | same as A0471 |
| B0505 |  | same as A0330 |
| Ct1378u | To any run to anything lol | IDEA mapped: apply to anything = s4_apply everywhere |
| Ct1391u |  | mapped (see row) |
| Ct1393u |  | mapped (see row) |
| Ct1394u |  temp | mapped (see row) |
| Ct1397u | Include random number generators | mapped (see row) |
| Ct1420u | (verbatim): "?" | chat (see row) |
| Ct1477u |: | legal question (provisional vs trade secret): lawyer / parent, not a sim |
| Ct1518u |:   | request to save step 4 for reuse: reuse kit written; skill creation is the parent's |

Unclassified left: 0.

### Process rules and instructions

| rule / instruction | how it was followed |
|---|---|
| The ideas stay the; decided only from WORDS-MASTER.txt and INVENTIONS-MASTER.md | / on record; my add-ons only in the sealed file |
| My own ideas go only to the sealed file as numbered choices | SEALED-STEP4-2026-11-19.md |
| Ideas that could hurt the owner go to hint-free cards | none needed this step (CARDS-STEP4 not created) |
| Nothing filed, paid, sent or published | none done |
| No claim text or secrets in any web search | one public search about BAs film conductivity; no claim text |
| Claims md5s unchanged (v9 66a68b41, v10 1db53e09, v11 bf97ece1) | see verification |
| Original Syldrun code not edited; safety checks 10/10 | see verification |
| Files 600, dirs 700, back up before edits, snapshot + sha256 | see verification |
| Loop until plateau (<0.5% twice), worst / middle / best on every sim | see plateau table |
| Nuclear separate (N1/N2 as options on hold) | not combined |
| Mark assumption-driven numbers (A) | done throughout |

## 10. Honest gaps and assumptions

Carry-forward items (untestable now because the record gives the idea but not the data; each says what to test later):

**BAs film / the inventions as enablers (-):**
- The prism / pulsed laser (invention #7, #10) as the process laser: its pulse energy, wavelength and spot are not specified in the record; needs the laser spec from the invention drafts. Test later: ablation threshold and thinning rate with the pulse parameters.
- AI-printed robot arms / hands (idea 2): needs a model of the printer, the print resolution of each generation and measured arm precision; only the tolerance-accumulation math is tested here. Test later: bootstrap simulation with real printer data.
- The new inventions 'when complete' : not complete yet; nothing to test. Test later: re-run part B when each is final.
- The optics (prism memory) as inspection / alignment metrology for the stencil stack: no overlay-metrology spec. Test later: overlay error budget with the optics.
- The materials (Cu-diamond spreader, [REDACTED media A], aerographite) as handling / bonding aids: no bonding or wetting data for BAs. Test later: bond and wetting tests, then rerun route 1 seams.
- Syldrun running the real line (closed loop, not just tuning): needs sensor interfaces and a real line. Test later: hardware-in-the-loop.
- Arsenic safety case (enclosure, scrubber, waste): engineering design and regulation check. Test later: safety review before any real work.

**prism / optical / materials enablers :**
- TS-M02 prism-face spacer and TS-M03 coolant + light hollow core: no geometry or optical-loss data in the record; only the idea is on file. Test later: optical path loss and thermal resistance of a light-carrying coolant channel.
- The prism angles for the pulsed laser patterning (real prism geometry and wavelength): the record gives no wavelength, pulse energy or prism angles. Test later: ray-trace of the splitter chain and the real beam-position budget.
- Enablers as search knobs in the combine loop: combine rounds 9-11 were already running; adding knobs would restart them (told: do not start over). Test later: add optical-data and radiative-control knobs to the next combine round and re-run to plateau.
- Colour-light matcher / translator (#38) as a process-recipe lock in the film line: no line to attach it to. Test later: with the real line (hardware-in-the-loop).
- Real optical-link energy per bit and laser duty for the stack: the data-movement share and optical efficiency are assumptions (A). Test later: replace with measured or datasheet numbers.

**heat as light / heat to power :**
- Real emitter / absorber / thermoelectric module data for the stack: efficiencies are public ranges as fractions of Carnot (A). Test later: datasheet or measured modules at the real hot-side temperature.
- Prism-steered thermal light through coated channels (geometry, coating emissivity, guide loss): no optical design on file; blackbody-limited model only. Test later: ray-trace plus thermal model of a channel array.
- Hot-spot light cooling (transient above 1000 K): needs a transient model of the spot. Test later: spot-scale thermal-optical simulation.

**coated channels :**
- Real channel geometry from the tree / vein / root / helix designs (dimensions, branching rules, coil pitch): the record names the shapes but gives no dimensions; library shapes with textbook sizing used. Test later: CFD of the actual geometries.
- Coating durability (slip surfaces, mirror coatings, anti-fouling) under flow and temperature: slip lengths and fouling resistances are assumptions (A); public slip surfaces often fail with bubbles. Test later: coating life tests.
- Helix variants (double, triple and higher; all animal / insect / human helices, #0911): only a single-coil Dean-flow model is run here. Test later: family sweep over helix number and pitch.
- Ease-of-making tiers for the shapes (#0918: the tree may be very hard to make): needs a manufacturing-difficulty scale. Test later: tier the shapes by build difficulty with the BAs / Swiftforge routes.

**pulsing, heat-driven cooling, conduit media :**
- The new heating / cooling gels and the 'new things' as conduit media: no composition or property data on file; a placeholder gel is used (A). Test later: measure viscosity, k, cp of each new medium and rerun the conduit table.
- Real pulsed-flow heat-transfer gain in the tree / vein / helix channels: the gain 1.0-1.3 is a public range for pulsatile laminar flow, not the geometry. Test later: CFD or bench test of pulsatile flow in the actual channel shapes.
- Heat-driven chiller sizing and drive temperature at each invention's real coolant return temperature: chiller minimum drive temperatures (about 328 K adsorption, 345 K absorption) are public; each design's real return temperature is assumed. Test later: datasheet COP curves at the real temperatures.
- Pulsed magnet drive for the BAs flake carrier: latching and resonant recovery: Q and latching fractions are assumed. Test later: coil bench test with the real carrier.
- Stencil clogging times under pulsed backflush: clog times are assumed. Test later: pore-array flow test with real flake suspensions.

**arsenic recapture, dilution, dosing, liquid trap, feeding :**
- Real equilibrium As pressure over BAs vs temperature and the BAs / B12As2 phase boundary: calibrated stand-in (onset 1 nm/s at 1200 K, open) because the exact curve is not in the record. Test later: measured decomposition rate and phase diagram under controlled As pressure.
- A flux or solvent that dissolves enough boron and arsenic without forming a competing compound: boron solubility values are assumptions (1e-4 to 1e-2 mole fraction). Test later: solubility and crystal-growth trials with candidate fluxes, one at a time.
- Arsenic reservoir / valve control loop and cold-spot map of the real chamber: control and cold-spot figures are assumed. Test later: chamber thermal map and dosing bench test (inert surrogate first).
- Arsenic safety case: closed system, filter, trap handling, waste: design flags only; no safety case written. Test later: qualified safety review before any real arsenic work.
- Stencil cavity sealing (gap conductance) against leaving As vapour: leak factors 0.5 / 0.1 / 0.02 are assumptions. Test later: gap-conductance model with the real stencil and film.

**gap fills and larger pieces :**
- Real void, gap and grain-boundary statistics of a BAs film grown by the routes: porosity, void size, open-boundary share and gap widths are assumed (worst / middle / best). Test later: electron microscopy and thermal-reflectance map of real films, then rerun.
- Measured interface conductance of each filler on BAs: interface values are public ranges for similar pairs, not measured on BAs. Test later: TDTR of each filler / BAs pair.
- Filler particle size and wetting in the stencils: particle sizes of 50-200 nm assumed. Test later: fill trials with real paste through the stencil.

**vessels, spin, canals and locks, webs, generic PUBLIC designs (-):**
- Real geometry and sticking of As on the vessel walls, lid and condenser: view factors are ideal; sticking and return fractions are assumed. Test later: Monte-Carlo free-molecular transport on the real vessel CAD, then a surrogate-gas test.
- Spin rate, vessel size and solvent density in the designs: values chosen as a range (60-1000 rpm, 0.15 m). Test later: bench centrifuge test with a surrogate solute and gas bubbles.
- Lock timing, leak per lock and thermal shock limit of BAs on the chambers: leak 0.1-2% per lock and shock step 150-600 K are assumptions. Test later: staged transfer test with an inert surrogate wafer.
- Web geometry (spokes, ring spacing) and tension for the scaffolds: no dimensions on file; library values. Test later: FEM and heat-spreading model of the actual web.
- Cost, footprint and build time of each architecture: not modelled: only As loss, energy, throughput, inventory and hazard. Test later: vendor quotes for public tools; estimates for the designs.

**ported mold and seeded growth :**
- Real reach of arsenic and boron species into a BAs preform or flux pocket: sticking, pore size, stirring gain and diffusion are assumed (worst / middle / best). Test later: infiltration trials on a coupon with 2, 4 and 8 ports; weigh and section.
- Mold material trials with boron and arsenic at ~1250 K: compatibility and CTE are public ranges for similar pairs, not tested with BAs. Test later: pBN, SiC and W coupons in a sealed ampoule: contact, release, stress.
- Defect density versus growth rate and seed quality: critical rate and defect law are assumed. Test later: seeded growth at 3 rates; etch-pit and thermal-conductivity map.
- Wire-saw kerf and wafer yield on BAs: BAs hardness / brittleness assumed. Test later: slice a test crystal; count cracked wafers.

**shed jacket and snake designs :**
- Real ablation / mass-loss rates and heat of ablation of cheap jacket materials in the engine gas (not in the public record at this flux): a single effective heat of ablation per material is assumed; throat and nozzle fluxes are 10-100x shield fluxes. Test later: arc-jet and hot-gas rig coupons of each jacket material.
- Jacket attachment and release (peel-off) behaviour at temperature and in a pressure field: handling cost per m2 is assumed. Test later: peel / pull tests after thermal cycling.
- Snake-feature effect sizes (microtexture wear, scale overlap gap heating, pit sensing, undulation flex, coiling, sidewinding): assumed from public biomimetics trends only. Test later: coupon tests per feature.
- Disposal / debris from shed jackets (launch pad, catch arm) and environmental limits: not modelled. Test later: lawyer / environmental review.
- Export control (ITAR / EAR) for thermal-protection jackets: same as the engine and vehicle tracks. Test later: lawyer / export-control review.

**counter agents and pulsed injection :**
- Real spray / gel / pykrete behaviour at engine and re-entry conditions (adhesion, residence time, blow-off): residence times and utilisation are assumed. Test later: hot-gas and arc-jet coupons with sprays and gels.
- Valve and injector bandwidth for 100-1000 Hz bursts and hot-spot detection latency: wall time constants at the throat are milliseconds; detection and valves may be slower. Test later: rig test of burst injection with an IR sensor loop.
- Agent compatibility (water with copper and steel, lithium hazards, pykrete mass): not modelled. Test later: materials and safety review.
- Superfluid helium and supersolids: no hot-wall role / no engineering data. Test later: none planned.
- Export control (ITAR / EAR): same as the engine and vehicle tracks. Test later: lawyer / export-control review.

**vehicle shapes (-):**
- Real Starship re-entry trajectory, heating map and tile limits (not published here): a single triangular heating pulse, Sutton-Graves scaling and a calibrated transient factor stand in for the real trajectory. Test later: trajectory + CFD for each shape; arc-jet tests.
- Egg pyriform term and real egg strength under aerodynamic load: only the Hugelschaffer ovoid is implemented; no structural or stability analysis. Test later: CFD of the egg family including angle of attack and stability.
- Sharp-tip and fin leading-edge survival: a 1/sqrt(radius) heating rule gives infeasible tips; real caps (ablative or UHTC) not modelled. Test later: arc-jet coupons of blunted tips and fin edges.
- Umbrella / canopy material, deployment and opening shock: canopy areal mass, reliability and temperature limit are assumed; NASA ADEPT and HIAD give public precedents only. Test later: deployment tests and arc-jet tests of the canopy.
- Vent direction effectiveness, suction and opposing-jet performance: effectiveness curves are assumed from published trends; real flow is 3-D and unsteady. Test later: wind-tunnel / CFD with blowing and suction.
- Export control (ITAR / EAR) for re-entry vehicle shapes and thermal protection: same as the engine track. Test later: lawyer / export-control review.

**spin module :**
- Rotating hot-gas seals, propellant rotary joints and bearings at 3000+ K and 300 bar: no public rotating-chamber rocket engine flies; the failure probabilities are assumed. Test later: subscale spinning-chamber rig.
- Gyroscopic and roll-control coupling with 33 engines, flip and catch: first-order torque numbers only. Test later: 6-DOF simulation of ascent and landing with spinning engines.
- Rotisserie averaging during reentry for the aft section: thermal time constant and heating asymmetry assumed. Test later: arc-jet with a rotating aft-section model.

**rocket-engine track  and engine cards:**
- Swirl number, sheet melt-seal behaviour, jet-in-hole heating and magnet field at the throat (modules): all four are assumed; swirl thrust cost, seal-vs-growth race and the weakly ionized exhaust are first-order. Test later: cold-flow swirl rig, burn-through coupon with sheets in a hot-gas rig, seeded-plasma MHD rig.
- Real throat wear rates and the wear map of a flown engine (not published): wear direction is public (doghouse bulge into the chamber, hot-side recession); the rates are order-of-magnitude assumptions. Test later: cycled hot-gas rig with a measured throat insert; post-flight borescope and diameter checks.
- Real engine wall temperatures, coolant channel geometry and materials (not published): the baseline was calibrated so a Raptor-class engine works (it does fly); channel size, wall thickness and coolant velocity are assumed. Test later: subscale coupon in a hot-gas rig; instrumented throat insert.
- Bartz heat-transfer coefficient accuracy (about +/-30%): first-order correlation; worst / best bracket it. Test later: CFD / rig data.
- BAs behaviour next to hot oxygen-rich or methane-rich gas, and thermal shock: decomposition above ~1200 K and oxidation are public chemistry; no test data on the material in this role. Test later: furnace and arc-jet coupons.
- Re-entry heating profile, tile properties and gap heating: triangular pulse and silica-class properties assumed; real Starship values are not published here. Test later: arc-jet test of tile + spreading layer + sink.
- Valve bandwidth for pulsed transpiration, MHD seeding, active combustion control: faster-than-wall-time-constant valves and seeded plasma are unproven at this scale. Test later: rig tests.
- Export control (ITAR / EAR) for rocket-engine and thermal-protection work: rocket propulsion technology is on the US munitions list; the lawyer step must check before anything is shared. Test later: lawyer / export-control review (folder 07-export-control).

**notes kept for later :**
- Possible use of these results for a Starship heat shield or other outer-space thermal protection (the note): kept as a note only: first-order tile sim now exists (section 8f, PUBLIC properties assumed); the space family (Sunreach orbital) already uses radiative control, vacuum foil and high-conductivity spreaders, and the same materials (BAs spreaders, high-temperature films, staged gradients) are the candidates. Test later: arc-jet tests with real tile properties; flag it for the lawyer step as a possible additional use.

**Added by the final inclusion pass (/):**
- Sound, gravity, magnets, superfluids / ionisation and cold stores are first-pass models from public constants (A), not measured; the thermosiphon share of pumping (10 / 25 / 50% of the pump load) is an assumption (A) and is zero for orbital designs.
- The stacked optimiser multiplies savings on the running outside energy; overlap factors (0.85 for ultrasound / ion-wind on top of channels; half overlap for heat store plus heat conversion) are assumptions (A). The earlier ladder double counts these overlaps.
-: pulsing, heat-driven cooling and conduit media are first-pass models from public physics and property tables (A); the per-invention shares of energy in data links, converters, lasers, magnets and cooling are assumptions; on/off pumping is shown to cost MORE (affinity law), so only pulsatile flow with a real heat-transfer gain is credited; heat-driven cooling is zero below about 328 K drive temperature and for qubit and space designs.
- Gunpowder / explosions: recorded, excluded from the design set for safety. Organic-molecule designs are covered only by the earlier V2 sims. Nuclear stays separate by design rule.
- The inclusion pass matches by keyword classes plus a reviewed list of 73 messages the classes did not match. A message that states an idea with none of the lexicon's words and is under 25 characters or has no idea verb is marked 'REVIEWED BY PATTERN', not read by a person; the per-message ledger lists them all (INCLUSION-LEDGER-2026-11-20.csv).
- Tiers, catalog and names (-, inventions #41, #44, #45) are for the later catalog step: no sim.

**Standing limits:** no cgroups without privileges (rlimits stand in); the combine search is model-based with public constants and assumed failure rates (A); worst / middle / best bracket the assumptions but do not measure hardware; all public concepts used (AC / DC, pendulums, regenerative recovery, thermophotovoltaics, thermoelectrics, BAs, GaN etc.) are public, only the combinations and applications are the.

## 11. Verification

Checks added after the inclusion pass and the stacked improvement loop: **67/67 pass** (thermoacoustic and magnetocaloric COP at or below Carnot; thermosiphon laminar with heat = rho V cp dT; field-energy store below a battery; hydrogen round trip below 60%; drive costs counted; stacked optimum at least the flow-only and all-on values, no profitable single flip left, exhaustive search agrees, worst <= middle <= best; inclusion pass has nothing missing or unreviewed).

- PASS: claims v9 / v10 / v11 md5s unchanged (3 files)
- PASS: originals untouched (no file in the earlier work dirs, claims, software, patents changed since step 4 started; earlier sims were rerun in a sandbox copy) (0 changed)
- PASS: permissions: directories 700, files not readable by group / others in the step-4 tree (all private)
- PASS: WORDS-MASTER.txt private (0o600)
- PASS: INVENTIONS-MASTER.md private (0o600)
- PASS: SIM-REGISTRY.md private (0o600)
- PASS: nothing sent, filed or spent by this run (no send / file / purchase tool used; results are local files)
- PASS: nuclear kept separate (no nuclear numbers mixed into step 4) (nuclear rows say 'kept separate' in the matrix)
