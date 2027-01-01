# NEXT-RUN SEEDS — GPU processor + qubit (registered only; not in this combine)

**Date:** (America/Los_Angeles). **Mode:** 600. **.** Content only. Nothing filed, sent or paid. **No full run, no new sims/tests, no prior-art screen in this task** — those are flagged for the **next** combine run, after the owner answers the pre-run questions below.

**The words (verbatim):** ""

**Worth queuing:** yes, at the go. These are the two gaps called out in the / inventory. Both are **crowded** fields, so the next run must do a **deep prior-art screen** and honest worst/mid/best sims before any claim talk. Keep selectable either way.

---
## SEED-A — full in-house GPU processor (selectable)

A **GPU processor of the**: shader / SM / tensor / raster cores plus a GPU instruction set. Reuse what is already on record where it fits: the CPU core (PPA-17, 64/206,028), paths and package (TwinPath, HoldGate, memory towers, optical computing package 64/205,038), rack board (#11 / #265 / #266, PPA-16 64/205,358), making-methods (including  /  thinning and densifying), and the latest Syldrun (Side 1 CUDA-compatible + pure modes, Side 2 safety, HSYLCTL1).

**Prior choice kept selectable:** on 16 Nov 2026 selected IMPROVE — "Do not design a whole GPU"; license the paths, latch and base into GPU makers (GPU-v5 memo; `improve-list/MASTER-IMPROVE-LIST.md`). **SEED-A reverses that as the new lead**, because on record now said "we are def doing this." The Nov 16 IMPROVE / license-into-makers path stays a **selectable backup**.

**Planned knobs (not added to this run):** HGPUOWN1 (lead, whole GPU processor), HGPUISA1 (instruction set), HGPUSM1 (shader / SM cores), HGPUTENSOR1 (tensor / matrix cores), HGPURASTER1 (raster / graphics pipeline), HGPUIMPROVE1 (Nov 16 backup: GPU-side claims / license only, no whole die).

**Planned sim + tests:** `gpu_own_processor_` in STEP4-SIM-LIBRARY, with unit tests and a REGISTRY `LIB-` entry serving those knobs.

**Honesty bounds for the run:** no invented FLOPS, bandwidth or power. Worst / mid / best against a named public baseline. Chemistry and physics stay public-bounded. A store only gives back what was put in, minus losses. Always under 100%. No over-unity. `needs_sim` must end at 0. Deep prior-art required (GPU ISAs, SMs, tensor cores, raster pipelines, optical-NoC GPUs, chiplets). Syldrun name stays out of claims. Sealed items named only.

---
## SEED-B — full in-house qubit (selectable)

A **qubit of the**: the device that holds 0 and 1 at once, how it is built, error correction, and the cold stage. Reuse the pieces where they honestly fit: optical package and paths (control / readout / data paths), rack and cooling (including the A9 cold / space-facing rack, still concept-only until otherwise), the CPU core and Syldrun as classical control, PPA-18 quantum test cores (64/206,175) as the test lane, and making-methods.

This is the missing qubit-chip half flagged in. Support racks and test cores are not a substitute for the qubit.

**Planned knobs (not added to this run):** HQUBITOWN1 (the qubit device), HQUBITBUILD1 (how it is built), HQUBITQEC1 (error correction), HQUBITCOLD1 (cold stage), HQUBITMOD1 (physical modality, once selection open or asks to explore several).

**Planned sim + tests:** `qubit_own_device_` in STEP4-SIM-LIBRARY, with unit tests and a REGISTRY `LIB-` entry serving those knobs.

**Honesty bounds for the run:** no invented coherence time, gate fidelity or fridge power. Worst / mid / best against named public baselines. Classical light gating, HoldGate and TwinPath are **not** a qubit. A store is not a quantum memory unless a real quantum mechanism is present. Export-control and the Cloud One rule still apply; quantum and cryogenic items may need counsel review; military / sealed items stay named only. No over-unity. `needs_sim` must end at 0. Deep prior-art required (superconducting, ion, photonic, spin / NV, topological; QEC; cryostats). Syldrun name stays out of claims.

---
## Status

Registered and queued as two next-run seeds. **Not** in the / combine. **Not** a PICK. **Not** filed. Pre-run questions are in the next section; answers (when the owner gives them) should be logged verbatim and folded into the run. Every option stays selectable (/).

---
## Pre-run an open question (draft; no answers invented)

These are only the forks the existing pieces do **not** already answer. The CPU core, paths, package, rack, test cores and Syldrun are assumed in. The owner can pick one, pick several to explore, or say "you decide and keep the others selectable."

### GPU questions (SEED-A)

1. **What should this GPU be best at first?** AI training, AI inference, graphics and games, scientific / HPC, general-purpose, or a set order of those? This choice drives the cores and the instruction set.
2. **Number formats:** should it lean on the common ones (FP32, FP16, bfloat16, FP8, INT8), or do you want a format of your own as well? If you have a format in mind, say so in your own words.
3. **Memory:** should your optical towers / HoldGate be the **main** memory, sit beside HBM-class memory, or should the run compare all three (towers-only, HBM-only, hybrid) and keep them selectable?
4. **On-die paths:** for short routes inside a core, do you want to stay electrical (as in the old GPU-v5 split: optical only on the longer routes), push your optical paths deeper into the core, or have the run compare both?
5. **Instruction set:** should this GPU use **your own** instruction set, share or extend your CPU core's set, or use an open set with Syldrun translating existing programs onto it? You already have Syldrun's pure mode and CUDA-compatible mode; this is about the **hardware** instructions under that.
6. **How does your CPU core fit?** Is the GPU a separate processor that your CPU hosts, or do you want one family where CPU and GPU cores share more of the same design?
7. **Graphics pipeline:** include raster, texture and display in the first design, or start as a compute / AI chip and add graphics later (kept selectable)?
8. **First build to aim the run at:** a small edge / workstation part, a datacentre part, or all of your usual size tiers at once?
9. **Day-one software:** must it run existing CUDA-style programs through Syldrun from the first design, or is a native-only first design all right, with compatibility as a selectable add-on?
10. **What should stay out of a filing** (trade secret, or later) if we get that far — for example making recipes, exact timings, or tier-to-chip maps?

### QUBIT questions (SEED-B)

1. **What kind of qubit do you want the run to try first?** Superconducting, trapped ion, photonic (light), spin / diamond (NV), topological, something in your own words, or "explore several and keep them selectable"? Your files do not yet pick a physical type.
2. **Temperature:** must it work with your existing rack and cooling (mostly warm-side), or is a dedicated cold fridge all right? If a fridge is all right, do you have a temperature you are willing to live with, or should the run compare a few ranges?
3. **Error correction:** do you want a full error-correction stack in the first design, a physical qubit first with error correction as a selectable next layer, or both compared?
4. **Does it have to ride your existing rack, optical package, paths and Syldrun as the classical control**, or can it also be a separate quantum box that talks to them?
5. **The A9 cold, space-facing rack** is still concept-only in your files. Should the run treat that as a real option to develop, keep it concept-only, or drop it?
6. **Scale to aim at first:** a few qubits as a proof, tens, hundreds, or "show me what each size costs and can do"?
7. **Your optical paths:** should the run try using TwinPath / HoldGate / light towers as part of a **photonic** qubit or as **control and readout only** (the support role already on the record)? Classical light gating is not itself a qubit; this is whether you want that line explored anyway.
8. **If a design only works with export-controlled cold gear or restricted use**, do you want that parked as named-only / counsel-flagged, or still designed as a civilian version first?

The owner does not need to answer every item for the seeds to stay queued. Answers the owner does give will be logged verbatim and will steer the run.

---
## SEED-A answers — (| America/Los_Angeles)

The words (verbatim, questions 1–5 only; 6–10 and all qubit answers still coming):

"."

**Recorded against SEED-A (all kept selectable, standing keep-all rule):**

| Q | the pick | how the next run should treat it | planned knobs (still not added until the run) |
|---|---|---|---|
| 1. What should this GPU be best at first? | One of each **and** combos / hybrids. The owner loves options. | Include AI training, AI inference, graphics/games, scientific/HPC, and general-purpose, **each on its own**, plus combinations and hybrids. No single lead workload. | HGPUOWN1 stays the seed lead; workload options stay selectable under it (no workload dropped). |
| 2. Number formats | All common ones **plus** combos and hybrids, **plus the**. The owner loves the. | Compare FP32, FP16, bfloat16, FP8, INT8, **and a format of the** (to be specified in the words when the owner gives it; not invented here), plus combos and hybrids. the is kept as a first-class option, not a backup. | **HGPUFMT1** (all public formats + combos/hybrids); **HGPUOWNFMT1** (the format, details when the owner gives them). |
| 3. Memory | **. | The run must compare towers-only, HBM-class only, and hybrid, and report which is best, in which role or place, and by how much (honest worst/mid/best, no invented numbers). | **HGPUMEMCMP1** (the three-way compare, with where + how-much). Towers / HBM / hybrid stay selectable. |
| 4. On-die short routes | Compare **both** electrical and optical, **and add** safe waves and radio (fast when short), and the rest of the safe waves. **Not microwaves** on this path. Microwaves are parked as a **separate selectable** for the **other** inventions. | Short-route compare: electrical, optical (TwinPath/HoldGate), safe waves, and radio — each and combos. Microwaves are **not** a GPU short-route option; they stay a selectable for other things only. | **HGPUELC1**, **HGPUOPT1**, **HGPUWAV1** (safe waves, not microwaves), **HGPURADIO1**. **HGPUMW1** = microwave path, **parked / other-inventions only**, selectable, not part of the GPU short-route lead. |
| 5. Instruction set | All three **and** combos and hybrids. There can be cases where one, some, or all options are better. | Keep the ISA, share/extend the CPU-core set, and an open set with Syldrun translating existing programs — each, plus combos and hybrids. The run should show when one, some, or all is the better fit (honest compare). One / some / all stay selectable. | **HGPUISA1** now covers all three paths + combos/hybrids (own, shared/extended with the CPU core, open + Syldrun translate). |

GPU questions 7–10 and all SEED-B qubit answers are **not** in yet. Q6 is recorded below. Seeds stay queued, not a pick, not filed, **no run** until the owner finishes the questions required to answer and says to run.

### Q6 

The words (verbatim): "."

**Recorded against SEED-A Q6 (all kept selectable):** compare all three placements, and honor **all** of the rack types, shapes and wraps (#11 / #265 / #266 and the rest of the rack family already on the record):

- CPU beside GPU (separate processor that the CPU hosts);
- one shared CPU/GPU family (CPU and GPU cores share more of the same design);
- **and** a single combined unit — one thing on the rack.

Planned knobs (still not added until the run): **HGPUHOST1** (CPU-beside-GPU), **HGPUFAM1** (shared family), **HGPUUNIT1** (single combined unit on the rack), **HGPURACK1** (apply across the rack types, shapes and wraps).

GPU questions 8–10 and all SEED-B qubit answers are still coming. Q7 is recorded below. No run.

### Q7 

The words (verbatim): ""

**Recorded against SEED-A Q7 (all kept selectable):** do **both** paths, for options and for speed:

- graphics, texture and display in the first design (graphics from day one);
- **and** start as a compute / AI chip and add graphics later.

**Also** treat **product exclusivity** as a goal: variants / SKUs that are exclusive (not invented in detail here; the run should keep exclusive variants selectable).

Planned knobs (still not added until the run): **HGPUGFX1** (graphics from day one), **HGPUCMP1** (compute/AI first, graphics later), **HGPUEXCL1** (product-exclusivity variants / SKUs).

GPU questions 9–10 and all SEED-B qubit answers are still coming. Q8 is recorded below. No run.

### Q8 

The words (verbatim): ""

**Recorded against SEED-A Q8 (all kept selectable):** include **all** size tiers for options — edge / workstation, datacentre, and the full usual tier range — **plus combos and hybrids**. No single first-build lead.

Planned knob (still not added until the run): **HGPUTIER1** (all tiers + combos + hybrids).

GPU question 10 and all SEED-B qubit answers are still coming. Q9 is recorded below. No run.

### Q9 

The words (verbatim): "."

**Recorded against SEED-A Q9 (all kept selectable):**

- **Preference:** Syldrun and/or the offshoots are inside all of the. This lines up with the / in-house-replacement option (HSYLINH1), still selectable, with the same honest limits (Stage C still gated on firmware and an OS).
- **Day-one software paths to include, plus combos and hybrids:** native-only, **and** CUDA-compatible through Syldrun from day one. Both, not one lead.
- **Runtime-changeable once active:** the owner can change, remove, or add these once they are running (swap in, swap out, or combine).

The Syldrun name stays out of claims. Planned knobs (still not added until the run): **HGPUNAT1** (native-only), **HGPUCUDA1** (CUDA-compat via Syldrun from day one), **HGPUSWCMB1** (combos/hybrids), **HGPUSWCHG1** (runtime add/remove/swap). Preference that Syldrun/offshoots sit inside everything is recorded against **HSYLINH1** as well.

All ten GPU questions are now answered. SEED-B qubit answers are still coming. Q10 is recorded below. No run.

### Q10 

The words (verbatim): "."

**Recorded against SEED-A Q10 (all kept selectable).** This is a **file-vs-secret policy** for when a filing is later prepared. It is **not** a go to file, and no items are moved in this task.

- The owner delegates the file-vs-secret call to the analysis, using the big picture, all the time. The owner can move items out of secret later if the owner needs to.
- **Best patents:** prepare to file the strong, distinguishing pieces.
- **Secrets / nuclear / military:** keep sealed and named-only, under the standing sealed-trade-secret rules. Military items stay **filing-ready** (complete and ready to file if go is given), but stay in secrets unless and until to file them.
- **Normal items, and items only equal to up-and-coming public art:** fine to include in a filing, because that art will be around anyway.
- Apply the standing **C < M < P** tiering (commercial / mid / private) together with those sealed-trade-secret rules. The Syldrun name stays out of claims. Nothing is filed, sent or paid until the owner expressly says to file that specific item.

Planned knobs (still not added until the run): **HGPUFILE1** (best-patent / normal / up-and-coming-equal filing track), **HGPUSECR1** (secrets held, movable later), **HGPUMILRDY1** (military named-only and filing-ready, no file without the go). Nuclear stays named-only in the sealed track.

All GPU questions 1–10 are now on the record. SEED-B qubit answers (questions 11–18) are recorded below. Seeds stay queued, not a pick, not filed. **No run** until go.

---
## SEED-B answers — (| America/Los_Angeles)

The words (verbatim, numbered 11–18 = qubit Q1–Q8). All kept selectable (standing keep-all rule). No answers invented; no mechanisms invented for the new sub-ideas; no run.

**Q1 (11). Modalities.** ""

- All physical types + combos/hybrids. **First to try: trapped ion.**
- New the sub-ideas, selectable, logged as the, not designed or claimed to work in this task: **pressure**; **chemical vapor erasure**; **flip electrons on/off while trapped**.

Planned knobs: **HQUBITMOD1** (all modalities + combos/hybrids), **HQUBITTRAP1** (trapped-ion first try), **HQUBITPRES1** (pressure), **HQUBITCVE1** (chemical vapor erasure), **HQUBITEFLIP1** (electron on/off flip while trapped).

**Q2 (12). Temperature.** "."

- Try both warm-rack and cold-fridge, plus hybrids.
- The run must **check the existing pieces first** (the owner thinks they may already cover this). That check is for the run, not a finding made here.

Planned knobs: **HQUBITWARM1**, **HQUBITCOLD1**, plus hybrids under them (HQUBITCOLD1 was already planned for the cold stage).

**Q3 (13). Error correction.** ""

- Compare full error-correction in the first design **and** a physical qubit first with QEC as a next layer, plus hybrids/combos.
- Try all of the designs, shapes, and the rest.
- New selectable structures (the words): **Swiss-cheese** holes of different sizes, with one of each or several in each hole; **or the hollow hexcomb** (the spelling).

Planned knobs: **HQUBITQEC1** (both QEC paths + hybrids/combos), **HQUBITSHP1** (all the designs/shapes), **HQUBITSWISS1** (Swiss-cheese holes), **HQUBITHEX1** (hollow hexcomb).

**Q4 (14). Classical control / packaging.** "."

- Try both: ride the existing rack/package/paths/Syldrun, **and** a separate quantum box that talks to them.
- Also **one of each together** on the same parts or rack.
- Plus combos and hybrids.

Planned knobs: **HQUBITRIDE1** (ride the rack), **HQUBITBOX1** (separate box), **HQUBITTOG1** (one of each together on the same parts/rack).

**Q5 (15). A9 cold, space-facing rack.** "Real. It should be good right?"

- The A9 rack is no longer concept-only: **develop it as a real option** in the next run.
- "It should be good right?" is logged as the question. It is **not** answered here and is **not** a performance promise. The run should give an honest worst/mid/best, with no invented numbers.

Planned knob: **HQUBITA9R1** (A9 as a real develop option).

**Q6 (16). Scale.** "Show first"

- Show first: what each size costs and can do (a few qubits, tens, hundreds, etc.), then that can be choose. No scale is invented here.

Planned knob: **HQUBITSHOW1** (show each size first).

**Q7 (17). Optical paths and media.** "."

- Try both: TwinPath / HoldGate / towers as part of a **photonic qubit**, and as **control and readout only**, plus combos/hybrids. Classical light gating is still not itself a qubit.
- Also try , sizes and density; and fluids, gases, gels or pastes.
- Try all of the pieces, in case they help either way.

Planned knobs: **HQUBITPHOT1** (photonic-qubit path), **HQUBITRO1** (control/readout only), **HQUBITMAT1** (solid / translucent mats), **HQUBITMED1** (fluids, gases, gels, pastes).

**Q8 (18). Export-control / filing stance.** "Civilian first, or domestic tiers first. Options 😊"

- **Civilian first**, or **domestic tiers first**. Keep options. Export-controlled or restricted designs stay selectable but are not the lead; they remain named-only / counsel-flagged unless later stated otherwise. Nothing filed.

Planned knob: **HQUBITCIV1** (civilian / domestic-tiers first; other options kept).

All eight qubit questions and GPU questions 1–10 are on the record. additions to GPU Q2, GPU Q5 and qubit Q11 are recorded below. Seeds stay queued, not a pick, not filed. **No run** until go.

---
## Additions — (| America/Los_Angeles)

The words (verbatim) add to SEED-A Q2, SEED-A Q5, and SEED-B Q11 (the number 11). the, all kept selectable. No run. No invented numbers or mechanisms. Excess-heat reuse is **not** free energy.

### SEED-A Q2 (own number format) — pack-more + safety net

"."

- The existing pieces apply, plus combos and hybrids (already on this question).
- **Pack more numbers into a single space** so the range can go further **without losing the tiny values** (the word: "tmrange"). This is an addition to **HGPUOWNFMT1**, still to be specified in a later run, not designed here.
- **Safety-net** sub-idea: if there is a way, catch, collect, and predict or know when a tiny piece is going to drop or fall off. Planned knob: **HGPUFMTNET1**. Selectable; not claimed to work in this task.

### SEED-A Q5 (instruction set / unit) — super-path, small/flexible, super-unit

"."

- Use the **** as a candidate hardware primitive (fits the already-on-record stripped / no-store-on-the-path line). Combos, hybrids, and the other pieces stay in. Planned knob: **HGPUSUPERPATH1**.
- Make it small and flexible; faster, shorter waves (ties to the  safe-waves / radio short-route options).
- **One super-unit on the rack**, or join CPU + GPU + HBM and the rest so there are fewer separate parts on the rack (the fewer, the better). This adds to the single-combined-unit path. Planned knobs: **HGPUSUPERUNIT1**, **HGPURACKREDUCE1**.

### SEED-B Q11 (hold / read / trap / feed)

""

- **Hold + read candidates:** HoldGate, and maybe TwinLight or path (noted the owner doesn't remember which), or modified versions of those. Combos, hybrids, and all the pieces. The run already tries the pieces. Planned knob: **HQUBITHOLD1**.
- **Trapped ion (first try) held by** electricity, current, polar/reverse, and magnetic. Magnetic is flagged as **the maybe / unsure** ("") — kept **selectable**, not dropped. Adds to **HQUBITTRAP1**.
- **The honest tradeoff, recorded as the:** superconductors give , which limits size. Other modalities may match or beat that. "We'll see" — the run must compare honestly, no invented winner.
- **Self-feed from reuse / healing loops:** use energy, maybe even excess heat, from other things it is attached, plugged or connected to, to feed this. Planned knob: **HQUBITSELFFEED1**.
- **Honesty bound (standing, not optional):** this is recapture only. A store or loop only gives back what was put in, minus losses. Always under 100%. **No over-unity, no perpetual motion, no free energy.** Excess-heat reuse stays bounded by real losses.

Seeds stay queued, not a pick, not filed. **No run** until go.
