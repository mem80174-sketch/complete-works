# Core + converter: ownership re-check, worth-it, explainers — 
Check only. Nothing filed. optional IDEAS are numbered choices only and must stay out of the drafts unless the owner adopts them in the words. Unknowns OPEN; no invented numbers.

## 1 · Are the 3 things yours?  (importance: green; card)
**Short answer.** Yes, all 3 can be counted as combos of your own pieces. None is one sentence you said word for word, and the hardening/cooling/alarm techniques themselves are public.

**Rad-hard latches = COMBO OF the PIECES.** Your pieces: "" ; "optimize for each place and climate ... outer space" ; space computing (PPA-5; "?"); your HoldGate top latch (Nov 12). Public part: radiation hardening of parts.

**Cold-running path = COMBO OF the PIECES.** Your pieces: "" ; hollow core, pumps, flood gates (Nov 17); superfluids (Nov 18); underground / under water / space places (Nov 16). Public part: cryogenic (very cold) operation; the word "cryogenic" was the optional.

**Tamper monitor = COMBO OF the PIECES.** From Nov 22. Your pieces: ; pin-periscope probe measuring loss (#248); converter or meter on paths (#176); Syldrun view-only observers (#91). Public part: tamper-evident seals and power monitors.

**Not a picked card choice.** No card pick found for these. The first write-up (concept section 11, Nov 12-13) was optional-drafted from your top-secret request. Counsel flag: call them combos of your pieces plus public techniques.

## 2 · Worth filing a small PPA-17 now?  (importance: green; card)
**For filing now.** Locks a date for the unfiled pieces (#92, #96 pair, #138-140, #33, #125, #202, partials). Only $65 micro. A nonprovisional can still claim all 17 if filed by Nov 23, 2027 (12 months from your first 15).

**Against filing now.** The two big missing parts (a core that runs instructions, and how the converter actually changes forms) are not in your words yet. Filing now protects the edges, not the heart. #245 time crystals is weak (public physics, no how-to). A second filing later costs another $65 anyway.

**Recommendation.** Wait. Work through cards 3-9, then file ONE bigger PPA-17 with the real core and converter mechanism. Exception: if you will show any of these pieces to anyone (outreach, NDA talks, posts) before then, file the small one first.

**Your question: the 3-4 hours.** That was paperwork only: writing the spec, figures, claims, PDFs and checks. No new sims or improvements were in that estimate.

## 3 · Missing part: a core that runs instructions  (importance: lime; card)
**What it is.** The "brain" of a CPU. It fetches an instruction, decodes it (works out what it means), executes it (math or a memory move), and writes the result into registers. Today's software expects a known instruction set (x86, Arm, RISC-V).

**What problem it solves.** Your filed package moves data to and from a core faster and cooler. FIG. 43 says it is NOT a core. Without a core of your own, the package needs an open or licensed core in the middle.

**How the public does it.** Pipeline: fetch, decode, execute, memory, write-back, with branch prediction and out-of-order queues. The rules are an instruction set; RISC-V is an open one anyone may build. Sources: RISC-V ISA spec (riscv.org/specifications); Hennessy & Patterson, Computer Architecture: A Quantitative Approach.

**Optical computing today.** Optics is good at moving data and at some math (light interference can multiply). Logic and memory are still mostly electronic; an all-optical general core is not shown in public work. OPEN.

**optional IDEAS (numbered choices only).** 1. Keep a licensed RISC-V core inside your filed package (fastest, already your path).  
2. Use your TwinPath for instruction bits: the most common instructions ride the short path to decode.  
3. Use your HoldGate as register cells that hold until changed.  
All need your own words before any draft.

## 4 · Missing part: how the converter changes forms (#220)  (importance: lime; card)
**What it is.** A converter turns one form into another: light to electricity, electricity to light, smooth (analog) to numbers (digital), numbers to smooth.

**Problem it solves.** You said you are unsure how to actually make them change forms (#220). Your filed nested core and prism converter are shapes; the physics step is the missing part.

**How the public does it.** Light to electricity: a photodiode. Light frees electrons in the material and a current flows.  
Electricity to light: a laser driven on/off, or a modulator. A voltage changes the glass-like crystal's index (Pockels effect) so light passes or cancels.  
Smooth to numbers (ADC): sample at an instant, then compare against levels.  
Numbers to smooth (DAC): add weighted currents or lights.

**Sources.** Wang et al., Nature 562, 101 (2018), thin-film lithium niobate modulators (doi 10.1038/s41586-018-0551-y). Valley, Optics Express 15, 1955 (2007), photonic ADC review (doi 10.1364/OE.15.001955).

**optional IDEAS (numbered choices only).** 1. Your prism / nested core splits light by colour onto a row of photodiodes: each colour band = one level (like "electronic sampling, photonic quantizing" in Valley).  
2. Your HoldGate as the sample-and-hold step.  
3. Your dots as level labels per step (#253).

## 5 · Missing: ADC without analog / new analog front  (importance: yellow; card)
**What it is.** The analog front is the part of an ADC that grabs the smooth signal at exact instants (sample-and-hold) and compares it (comparators).

**Problem it solves.** You want analog gone (#212, #215, #222). Truth: anything coming from the real world (radio, sensors) starts analog, so it cannot be removed, only moved or shrunk.

**How the public does it.** Photonic sampling: a very steady pulsed laser takes the snapshots, because light pulses can be more regular in time than electronic clocks; electronics then count the levels. Valley notes all four photonic ADC types still need some electronic sampling or quantizing.

**Source.** Valley, Optics Express 15, 1955 (2007).

**optional IDEAS (numbered choices only).** 1. Your light pulses (#180) do the sampling; electronics only count.  
2. Keep data digital in light end-to-end so the ADC sits only at true analog edges (radio, sensors).  
3. Your piano-key idea (#228) as a bank of comparators, one key per level (like a public flash ADC).

## 6 · Missing: the reinstater (#92)  (importance: yellow; card)
**What it is.** Your pair: a converter before the gate splits bits/energy into smaller pieces, a reinstater after the gate puts them back to normal.

**Problem it solves.** The gate limits how much passes per second because of heat and energy per unit time.

**How the public does it.** Splitting and rejoining is multiplexing: demultiplex into lanes, mux back (WDM by colour, SerDes by time). Restoring faded signals is "3R" regeneration: re-amplify, reshape, retime.  
Key point: smaller pieces only help if they pass through MORE gates side by side; the total energy is the same.

**optional IDEAS (numbered choices only).** 1. Splitter, then several smaller gates side by side, then the reinstater (a wider gate in effect).  
2. Reinstater built as a 3R regenerator to clean faded pieces.  
3. Your prism pair (#96) as colour demux before and mux after the gate.

## 7 · Missing: pulling light into joints (#202)  (importance: orange; card)
**What it is.** Something at a joint that draws light in so it enters faster and with less loss.

**Problem it solves.** At every plug or joint, light that misses the core is lost (mismatch in size, angle or alignment).

**How the public does it.** Light is not attracted, but it bends toward higher refractive index ("optically denser" material). Joints use that: tapers and inverse tapers, graded-index (GRIN) lenses, ball lenses, and grating couplers.

**Sources.** Almeida, Panepucci, Lipson, Optics Letters 28, 1302 (2003), nanotaper mode converter. Taillaert et al., IEEE J. Quantum Electron. 38, 949 (2002), grating coupler.

**optional IDEAS (numbered choices only).** 1. A graded-index end section from your mats.  
2. Your prism/diamond rifling (#201) shaped as a funnel taper at the end.  
3. Your split ports (#207) each with its own small taper.

## 8 · Missing: the redesigned clock (#33)  (importance: orange; card)
**What it is.** The internal clock keeps every part in step. Your idea: sun gear with radiating gears, and an optical timing reference.

**Problem it solves.** Sending the clock across a chip costs power, and small timing errors (skew, jitter) limit speed.

**How the public does it.** A quartz crystal sets the beat, PLL circuits multiply it, and a balanced tree (H-tree) spreads it so every branch is equal length. Pulsed (mode-locked) lasers make very steady pulses and are studied for optical clock distribution. Optical atomic clocks are the most exact time standards (NIST).

**Sources.** NIST Time and Frequency Division (nist.gov). Hennessy & Patterson (clocking basics).

**optional IDEAS (numbered choices only).** 1. A pulsed laser as master beat sent on your light paths (your pinhole laser #155).  
2. Your sun gear as a star layout: equal-length spokes from the centre (like an H-tree).  
3. Your HoldGate deskew at each arrival point.

## 9 · Missing: hypervisor / virtual / hybrid (#138-140)  (importance: red; card)
**What it is.** A hypervisor lets one machine run many separate "virtual machines". Virtual cores (vCPUs) are software cores scheduled onto real cores.

**Problem it solves.** Sharing hardware safely and fully, keeping guests apart, and moving work around.

**How the public does it.** Popek & Goldberg (1974) set the rules: guests act as on real hardware, cannot grab resources not given, and most instructions run directly. Hardware help: Intel VT-x, AMD-V. Software: KVM, Xen.

**Source.** Popek & Goldberg, Comm. ACM 17(7), 1974 (doi 10.1145/361011.361073).

**optional IDEAS (numbered choices only).** 1. Syldrun as the scheduler and containment layer of the hypervisor on your package.  
2. Your endless cores as a pool of vCPUs spawned and recycled.  
3. HoldGate keeps state while switching guests (benefit OPEN, needs sim).
