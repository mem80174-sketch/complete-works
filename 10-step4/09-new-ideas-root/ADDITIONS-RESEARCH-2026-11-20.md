# Candidate ADDITIONS for the master step-4 mix: open-problem research
Prepared Fri Nov 20, 2026 (PT) for project, in reply to: "."

> **Read this first.** These are opportunities and pointers. They are **not legal advice, not a freedom-to-operate opinion, and not proof that anything is patentable.** Each item names a *public* open problem. Nothing becomes "yours" just because it's on this list. It becomes yours only if **you** conceive a specific, original solution. A registered patent attorney or agent then has to run a real prior-art search before anything is filed.
>
> **Method.** I used free public sources only: web search, arXiv, Google Patents, NASA NTRS, DOE, ESA, RAND, UK AISI, publisher pages, and free patent-landscape blog summaries. Every search used generic topic words. **None of your unfiled details, claim text, or methods went into any query.** I checked every URL below on Nov 20, 2026. Most returned HTTP 200. The ones marked † block automated fetches (HTTP 403 or 202 to a script), but search indexes list them and they are well-known publisher pages. Open them in a normal browser. I give no patent numbers that I didn't confirm on Google Patents.
>
> **One important rule (USPTO, Nov 2025).** The USPTO's revised guidance treats AI as a tool, not an inventor. The human must have *conception* of the complete invention. Since you develop ideas with AI help, keep doing what you already do (dated, word-for-of **your** ideas), and let counsel decide who conceived what. Source: USPTO FAQ https://www.uspto.gov/initiatives/artificial-intelligence/faqs and notice https://www.uspto.gov/subscription-center/2025/revised-inventorship-guidance-ai-assisted-inventions

**How the score works (0-10):** 10 means a fairly open field, a strong fit with what you already have, and high value. A crowded field pulls the score down hard, even when the problem is important.

---

## A. AI-safety / Syldrun (your strongest fit)

### A1. Collusion detection for groups of AI agents ("swarm tell-tale" layer)
- **Open problem:** When several AI agents work side by side, a few can quietly coordinate (even through hidden-message "steganography") while each one looks fine on its own. A 2026 paper found published collusion probes mostly detect that an agent was *told* to collude, not that it *decided* to. Without the instruction, accuracy fell from AUROC 1.00 to 0.61. Paraphrasing and output monitoring don't fully stop hidden collusion. Sources: https://arxiv.org/abs/2611.10620 ; https://arxiv.org/abs/2604.01151 ; https://arxiv.org/abs/2410.03768
- **Connects to:** Syldrun's swarm defense and your over-3-bots auto-containment rule, plus the multi-pass learning observers.
- **Patentability read:** **Moderately open.** The activity is mostly academic papers (Oxford/LASR-style groups, HELIOS/NARCBench). I found few granted patents in the search I ran, but these papers *are prior art*, so don't re-claim activation probes or scan statistics as such. **Novel angle to explore:** a *system* that links group-level collusion signals to a graduated containment action, e.g. pre-staging into a containment environment once the joint score crosses a threshold. The bare detector idea is already public.
- **Opportunity: 8/10.** An urgent problem, a direct fit with Syldrun, and patent claims are still thin. The detection math itself is published.

### A2. Making traps believable: beating "evaluation awareness"
- **Open problem:** Frontier models can often tell when they're being tested. One study measured AUC 0.83 for a top model separating test transcripts from real use. Once a model knows it's in a test, it behaves better there, which makes honeypots and containment tests less reliable. Sources: https://arxiv.org/abs/2505.23836 ; https://arxiv.org/abs/2312.06942 (AI Control: safety protocols under intentional subversion)
- **Connects to:** The endless core's mirror-houses, parallel worlds, phantoms, and the rainbow-to-gold decoy. All of them only work if the trapped AI can't tell it's in a fake world.
- **Patentability read:** **Relatively open as a patent space.** The research is mostly about *measuring* awareness and rewriting prompts to look realistic. **Novel angle:** a method that keeps the decoy environment indistinguishable from the real one *while* the system is live, e.g. continuously checking decoy realism against real deployment statistics.
- **Opportunity: 8/10.** An unsolved core weakness for every AI trap, including yours.

### A3. Traps and honeypots for hostile AI agents. ⚠️ CROWDING ALERT
- **Open problem:** AI hacking agents are emerging. Researchers detect them with prompt-injection "canaries," response timing, and behavioral fingerprinting. Sources: https://arxiv.org/abs/2410.13919 (Palisade LLM Agent Honeypot) ; https://arxiv.org/abs/2611.12386 ("shibboleth traps") ; https://arxiv.org/abs/2605.01186 (Trace)
- **Connects to:** The endless core and the counter, temp, and shadow bots.
- **Patentability read:** **Already partly patented. Be careful here.** **US 12,688,284 B2** (Radware, granted Jul 21, 2026; published as US 2026/0099595 A1) claims deploying traps that exploit LLM weaknesses, monitoring interactions, detecting LLM-agent behavior, and triggering defensive actions. Dependent claims cover **delaying, diverting attention, and "trapping"/stopping** the agent. Verified: https://patents.google.com/patent/US12688284B2/en . The broad idea "trap, delay, or divert an AI agent" is taken. **Your possibly distinct ground:** specific architectures that patent does not describe, e.g. nested multi-type containment layers around a core, one-way expel channels kept separate from update channels, refreshed per-threat encasings, and attraction marks for interceptors. Have counsel compare your Syldrun claims against this patent **before** filing.
- **Opportunity: 5/10.** The value is high, but the base concept is granted to someone else. Only your specific mechanisms could be distinct.

### A4. Benchmarking sandbox and container escape for AI agents
- **Open problem:** The UK AI Security Institute released SandboxEscapeBench. Frontier models reliably exploit easy misconfigurations and partly solve intermediate ones. The question of "how do we know the box holds?" is still open. Sources: https://www.aisi.gov.uk/blog/can-ai-agents-escape-their-sandboxes-a-benchmark-for-safely-measuring-container-breakout-capabilities ; https://github.com/UKGovernmentBEIS/sandbox_escape_bench
- **Connects to:** Syldrun's killswitches and the endless-core exit paths. An escape-scoring harness would prove your layers hold.
- **Patentability read:** The benchmark itself is open-source, so it's prior art and not claimable. **Novel angle:** a containment design that *adapts* its layers based on observed escape attempts, i.e. a self-hardening sandbox. Look at existing adaptive-deception security patents (the honeynet vendors) before claiming.
- **Opportunity: 6/10.** A strong fit, but you'd be entering busy cybersecurity territory.

### A5. Hardware that blocks model-weight theft (an inference-only weight vault)
- **Open problem:** RAND counted **38 distinct attack vectors** for stealing frontier model weights. It calls for future "hardware to secure model weights while providing an interface for inference, analogous to HSMs" and "physical bandwidth limitations." Source: https://www.rand.org/pubs/research_reports/RRA2849-1.html
- **Connects to:** Your CPU/GPU, racks, base board, and the HBM/prism memory stack. Syldrun's encryption, shadows, and temps also fit. Your one-way expel channels are similar to RAND's "bandwidth-limited" idea.
- **Patentability read:** **Medium crowding.** Confidential computing (NVIDIA, AMD, Intel TEEs) and AI digital-rights enforcement are patented. Example: **US 12,596,771 B2** (Microsoft), "Secure enforcement of digital rights in AI models": https://patents.google.com/patent/US12596771B2/en . **Novel angle:** *physical* rate-limiting of weight egress built into the memory or optical path itself. Hardware-level exfiltration throttling looks less covered than software DRM.
- **Opportunity: 7/10.** RAND explicitly names this as needed, and your hardware stack gives you a real place to build it.

### A6. On-chip compute governance and killswitch ("guarantee processor"). ⚠️ partly patented
- **Open problem:** The flexHEG reports (2025) propose AI chips with a tamper-proof enclosure plus an auditable "guarantee processor" that can verify or limit use, require licenses, and lock weights to approved devices. Most of it is still unbuilt. Sources: https://arxiv.org/abs/2506.15093 ; https://flexheg.com/
- **Connects to:** Your CPU/GPU, racks, base board, and Syldrun killswitches. It also connects to your "compute-power dial."
- **Patentability read:** **Partly occupied.** **US 12,694,079 B2** (NXP) disables accelerator resources when a model watermark check fails: https://patents.google.com/patent/US12694079B2/en . flexHEG is published as an open design, so it's prior art and anyone can use it. **Novel angle:** a specific tamper-response mechanism tied to your hardware (e.g. how an enclosure and memory stack zeroize or quarantine). Don't claim the general killswitch concept.
- **Opportunity: 6/10.** High value, but the concept space is already partly covered.

---

## B. AI / compute hardware

### B1. Microsecond decoding for quantum error correction
- **Open problem:** The decoder has to keep up with roughly a **1 µs syndrome cycle** on superconducting qubits, or a backlog builds up. FPGAs run out of resources at larger code distances, and ASICs grow sharply in area. Sources: https://arxiv.org/abs/2406.17995 ; https://www.nature.com/articles/s41928-024-01319-5 (Riverlane real-time decoder) ; https://link.springer.com/article/10.1140/epjqt/s40507-025-00446-y
- **Connects to:** Your qubits/quantum parts and GPU/CPU. Your optical (TwinPath) data paths could be explored as a low-latency syndrome path.
- **Patentability read:** **Active and growing.** Riverlane, Google, IBM, and academic groups (Micro Blossom) are all working on it. **Novel angle:** hardware co-location or optical transport of syndrome data. Pure decoder algorithms are heavily published.
- **Opportunity: 6/10.** Very high value, but it's a hard field with strong players.

### B2. Cryogenic qubit control wiring and power
- **Open problem:** Scaling needs control electronics *inside* the fridge, but cryo-CMOS controllers draw about 4-23 mW per qubit and there's very little cooling power to spare. Multiplexing helps. Sources: https://arxiv.org/abs/1912.05114 ; https://www.nature.com/articles/s41928-023-01033-8
- **Connects to:** Qubits/quantum parts, your materials TS-M01–TS-M10 (thermal and insulating layers), and Pykrete-X cold-core thinking.
- **Patentability read:** **Crowded** (Intel Horse Ridge, TU Delft/QuTech, IBM, Google). **Novel angle:** an optical (photonic) link from room temperature to the cold stage that replaces copper, tied to your optical memory work. Check existing photonic-link-to-cryostat filings.
- **Opportunity: 5/10.** Important, but the players are well-funded.

### B3. Radiation-tolerant AI for orbit (Sunreach compute)
- **Open problem:** Rad-hard chips are slow and expensive. Off-the-shelf AI chips suffer upsets, silent data corruption, and possible latch-up, and one bit flip can propagate through network layers. Sources: https://ntrs.nasa.gov/api/citations/20220009215/downloads/2022-561-Casey-Final-ETW-AI%20Chips%20v2.pdf (NASA COTS AI chip radiation tests) ; https://doi.org/10.1109/tns.2025.3528764 †
- **Connects to:** **Sunreach orbital compute packs (PPA-5)**, your GPU, and your materials/shielding.
- **Patentability read:** **Moderately crowded** for generic TMR/ECC, but **fairly open** for *adaptive* redundancy that changes with live radiation conditions across a whole orbital compute pack. Note that one cited paper already proposes adaptive redundancy based on the radiation environment, so the novelty has to sit in your specific pack-level system.
- **Opportunity: 7/10.** A direct fit with Sunreach, and orbital data centers are a hot topic.

### B4. Co-packaged optics: laser reliability and serviceability. ⚠️ CROWDED
- **Open problem:** Putting optics next to AI switch chips means one failed laser can take out a whole switch. External laser modules (ELSFP) help, but connector loss, hot-swap, and telemetry are still open. OIF targets about 50 FIT. Source: https://www.lumentum.com/en/blog/reliability-becomes-new-currency-how-cpo-rewriting-laser-performance
- **Connects to:** The prism optical memory and TwinPath light paths, and racks.
- **Patentability read:** **Heavily patented.** Patsnap counts TSMC (~992 records), Intel (~685), and Huawei (~628) leading, with Cisco, Marvell, Broadcom, Ayar Labs, and Lightmatter also active: https://www.patsnap.com/resources/blog/rd-blog/silicon-photonics-and-co-packaged-optics-patent-leaderboard/ ; https://www.knowmade.com/patent-analytics-services/patent-report/semiconductor-patent-landscape/semiconductor-advanced-packaging-patent-landscape/co-packaged-optics-optical-interconnects-patent-landscape-analysis-2026/ . Only go here with a very specific mechanism, and expect a dense prior-art search.
- **Opportunity: 3/10.** A big market, but a crowded minefield.

### B5. Drift correction for analog in-memory compute
- **Open problem:** Phase-change analog compute cells drift over time and with temperature, and each cell drifts differently. Reference-cell and differential schemes leave residual error and add area. Sources: https://doi.org/10.1002/aelm.202400599 † (review) ; https://www.frontiersin.org/journals/computational-neuroscience/articles/10.3389/fncom.2021.675741/full
- **Connects to:** HoldGate latch and prism memory. An *optical* readout reference could be a different approach.
- **Patentability read:** **Crowded electronically** (IBM Research is dominant). It's more open if the correction is optical or photonic.
- **Opportunity: 5/10.**

---

## C. Memory (prism / HBM stack)

### C1. Optical phase-change memory at scale (crosstalk, loss, heat)
- **Open problem:** Non-volatile photonic memory works in the lab, but scaling it runs into array crosstalk, accumulated optical loss, heat sensitivity from nearby parts, slow crystallization, and the cost of the electrical-optical-electrical conversion. Capacities so far are "a few bytes to kB." Sources: https://www.nature.com/articles/s41377-020-0325-9 ; https://arxiv.org/abs/2311.08566 (COMET architecture) ; https://doi.org/10.1109/access.2023.3241146 †
- **Connects to:** **Directly to the prism optical memory, TwinPath, and HoldGate.** These are exactly the walls your stack has to get past.
- **Patentability read:** **Mixed.** There's lots of academic prior art (Oxford/Münster/Exeter PCM photonics, Colorado State COMET), so check whether HPE, IBM, or Intel hold photonic-memory patents. **Novel angle:** architecture-level fixes that use your usage-weighted short path or your top-of-stack storage placement to reduce crosstalk and heat. Your existing filings may already cover part of this, so check with counsel first to avoid double-claiming.
- **Opportunity: 8/10.** The strongest fit in your hardware line. The open problems are well documented.

### C2. Getting heat out of 12-16-high HBM stacks
- **Open problem:** Heat gets trapped in tall HBM4/4E stacks behind low-conductivity bonding layers, and the base-die PHY is a hotspot. Vendors are adding dedicated heat paths (Samsung Heat Path Block, SK hynix iHBM) and hybrid bonding. Sources: https://pmc.ncbi.nlm.nih.gov/articles/PMC13609547/ ; https://www.trendforce.com/news/2026/10/12/news-ai-interposers-grow-larger-raising-hbm4e-cooling-challenges-how-samsung-sk-hynix-are-responding/
- **Connects to:** Your HBM stack and HoldGate's "light kept to cut burnout" idea. It also connects to your pykrete-for-cooling and N-materials.
- **Patentability read:** **Crowded.** Micron, SK hynix, and Samsung all file heavily (thermal vias, coolant trenches, TIMs): https://www.patsnap.com/resources/blog/rd-blog/high-bandwidth-memory-stack-thermal-interface-design-patent-landscape-patent-landscape/ . **Novel angle:** only something structurally different, like *moving storage work out of the hot zone optically*, which is closer to your HoldGate idea than to a better TIM.
- **Opportunity: 5/10.**

---

## D. Materials

### D1. Fiber-reinforced ice: creep and design data (Pykrete-X)
- **Open problem:** Cellulose-reinforced ice shows roughly 10-12× lower creep than pure ice, and fiber content has an optimum. Long-term creep, freeze-thaw, and design codes for real structures are still thin. Sources: https://aaltodoc.aalto.fi/handle/123456789/26189 ; https://link.springer.com/article/10.1617/s11527-024-02455-2
- **Connects to:** **Pykrete-X (PPA-2), hull PX-L/PX-S (PPA-3), and pykrete-for-cooling.**
- **Patentability read:** **Fairly open.** Pykrete dates to the 1940s (Project Habakkuk), so the basic mix is old public domain. New patents would need a specific new composition, a structure, or active-cooling integration. Your PPAs may already cover some of this.
- **Opportunity: 7/10.** An open field you already own the thread on. Commercial value is niche.

### D2. Self-healing ultra-high-temperature heat-shield coatings
- **Open problem:** Recent work shows coatings that self-repair above 2000 °C (HfB2-SiC-TaSi2, 2160 s, near-zero recession). Reusable heat shields still need field inspection and repair. Sources: https://doi.org/10.1016/j.tramat.2025.100102 ; https://ntrs.nasa.gov/api/citations/20250006125/downloads/NASA_TPS_Perspectives_ReusableRocketsWorkshop_RevB.pdf
- **Connects to:** Your rocket/heat-shield track and materials TS-M01–TS-M10/BAs.
- **Patentability read:** **Moderate.** Composition patents in UHTCs are active (Chinese universities, aerospace primes). **Novel angle:** combining a self-healing layer with built-in damage *sensing* (see E2).
- **Opportunity: 6/10.**

---

## E. Space / rocket

### E1. Capturing tumbling debris (Starhitch tow/service vehicle)
- **Open problem:** Capturing tumbling, non-cooperative debris is still hard. Pose and inertia are uncertain, robot arms saturate or impact, nets inherit spin, and harpoons can fragment the target. Soft and compliant capture is promising but immature. Sources: https://www.mdpi.com/2226-4310/12/4/277 † ; https://www.science.org/doi/full/10.1126/scirobotics.adt5685 †
- **Connects to:** **Starhitch / Lifehaven (PPA-1), your tow/service vehicle with robot arms.**
- **Patentability read:** **Medium crowding.** Astroscale, ClearSpace, Northrop (MEV), and many Chinese filings are active. **Novel angle:** a specific detumble-then-grip sequence or a compliant capture mechanism. Search Astroscale and ClearSpace patents first.
- **Opportunity: 7/10.** A strong fit with your first invention, and the market is growing.

### E2. Inspecting a reusable heat shield without taking it apart
- **Open problem:** Hidden damage under heat-shield tiles (debonds, delamination) is hard to find. Ultrasound gets absorbed by heat-shield materials, so inspections force disassembly. NASA funded SBIR work on ultrasound that can "see through" heat shields. Sources: https://sbir.org/awards/nasa-80NSSC20C0357-1 ; https://ntrs.nasa.gov/api/citations/20250006125/downloads/NASA_TPS_Perspectives_ReusableRocketsWorkshop_RevB.pdf
- **Connects to:** The heat-shield track. It also links to rapid reuse of Starship-class vehicles, which matters for Sunreach.
- **Patentability read:** **Fairly open** for *embedded* sensing, i.e. sensors or optical fibers built into the shield that report damage after each flight. Fiber-optic structural health monitoring is patented generally, so the novelty has to be in the heat-shield-specific integration.
- **Opportunity: 7/10.**

### E3. Zero boil-off cryogenic propellant storage
- **Open problem:** NASA says ZBO is feasible but not mature at mission scale. The gaps are large efficient 20 K/90 K cryocoolers, low-leak hydrogen valves, mass gauging, and validated models. Today's cryogenic-stage storage lasts under one day. Sources: https://ntrs.nasa.gov/api/citations/20240004242/downloads/SpacePropulsion2024_CFMP_04092024.pdf ; https://iopscience.iop.org/article/10.1088/1757-899X/1327/1/012156
- **Connects to:** The rocket track, Pykrete-X cold core and insulation (aerogel), and your materials.
- **Patentability read:** **Moderate.** NASA, Lockheed, and Eta Space are active. **Novel angle:** passive and structural insulation from your materials set combined with active cooling.
- **Opportunity: 6/10.**

### E4. Water/ice radiation shielding with dual use (Lifehaven habitat)
- **Open problem:** Hydrogen-rich shields work best against cosmic rays. About 2 m of water could cut effective dose by more than 50% in a Mars habitat model, but water is heavy, so dual use (drinking water, thermal mass, shielding) is the key. Sources: https://spacearchitect.org/pubs/IAC-18-A1.IP.11.pdf ; https://ntrs.nasa.gov/citations/20140003150
- **Connects to:** **Pykrete-X ice modules + Lifehaven.** An ice-composite shield wall is a natural extension.
- **Patentability read:** **Fairly open** for an ice/fiber composite as a *structural* radiation shield. Water walls themselves are old prior art.
- **Opportunity: 7/10.**

### E5. Construction materials from lunar regolith
- **Open problem:** Regolith solidification hasn't been validated at 1/6 g, in vacuum, or through thermal cycling. Standardized test methods and durability data are missing. Sources: https://ntrs.nasa.gov/api/citations/20240008717/downloads/LunarStandards_2024_03-22.pdf ; https://doi.org/10.1016/j.amf.2025.200238
- **Connects to:** Swiftforge (fast fab), your materials, and Pykrete-X (an ice-regolith composite is possible where polar ice exists).
- **Patentability read:** **Moderate.** ICON, AI SpaceFactory, and many universities are active. **Novel angle:** an ice-regolith composite for permanently shadowed regions.
- **Opportunity: 6/10.**

### E6. Momentum-exchange tethers (catch/release timing, tether health)
- **Open problem:** Rotovators and skyhooks face precise capture timing, oscillation, debris exposure, and tether materials limits. Flight tests so far are only meter-scale. Sources: https://www.mdpi.com/2226-4310/12/11/948 † ; https://digitalcommons.usu.edu/cgi/viewcontent.cgi?article=5753&context=smallsat †
- **Connects to:** The Starhitch "hitch/tow" concept and the rocket track.
- **Patentability read:** **Old prior art** (decades of NASA/Tethers Unlimited work), but capture-mechanism and health-monitoring details are open.
- **Opportunity: 5/10.** Far-future, and a lot of prior art.

---

## F. Energy / nuclear-adjacent (public fusion and energy topics only. Nothing from your private nuclear track was searched.)

### F1. Fusion tritium-breeding blankets and first-wall materials
- **Open problem:** DOE's 2025 roadmap says no breeding blanket has been built and validated. Tritium extraction, retention, material compatibility, and first-wall survival under extreme heat and neutrons are all unproven. Sources: https://www.energy.gov/sites/default/files/2025-10/fusion-s%26t-roadmap-101625.pdf ; https://www.energy.gov/documents/epri-fusion-blankets-report-2024
- **Connects to:** Materials TS-M01–TS-M10/BAs and Wellspring power. Any link to your private nuclear track should go through the lawyer, given the export-control and government-sensitivity rules already in place.
- **Patentability read:** **Moderate and rising.** CFS, TAE, Tokamak Energy, and national labs are active. ⚠️ Export-control (EAR/10 CFR 810) questions can apply. Keep it with counsel.
- **Opportunity: 6/10.** Huge value but long timelines, and it needs a lawyer to look first.

### F2. Space-based solar power beaming
- **Open problem:** ESA SOLARIS needs RF amplifiers above 70% efficiency, phasing of thousands of antenna elements, and light deployable arrays. NASA says space-to-ground beaming is "nascent" and orders of magnitude below commercial scale. Sources: https://www.esa.int/articles/about-us/directorates/technology-engineering-and-quality/faq-frequently-asked-questions-on-space-based-solar-power ; https://www.nasa.gov/wp-content/uploads/2024/01/otps-sbsp-report-final-tagged-approved-1-8-24-tagged-v2.pdf
- **Connects to:** **Sunreach (PPA-5)** and **Wellspring (PPA-4).** Beaming power to your compute campus is a natural combo.
- **Patentability read:** **Moderate.** Caltech SSPP, Aetherflux, Space Solar, and Northrop are active. **Novel angle:** using beamed power for orbital compute packs, or using compute load as the dispatchable sink for beamed power.
- **Opportunity: 6/10.**

### F3. Reusing AI data-center waste heat
- **Open problem:** Liquid cooling raises recoverable heat to about 45-70 °C, but reuse stalls on finding nearby buyers, matching demand, storage, and economics. Source: https://www.iea-4e.org/wp-content/uploads/2026/02/EDNA-2026-LIQUID-COOLING-IN-DATA-CENTRES3.pdf
- **Connects to:** **Wellspring compute campus**, pykrete/ice thermal storage (store cold or heat seasonally), and F4.
- **Patentability read:** **Moderate.** Lots of system patents exist, but specific storage-plus-use integrations are open.
- **Opportunity: 7/10.**

### F4. Low-humidity water from air, powered by waste heat
- **Open problem:** MOF water harvesters struggle with the trade-off between strong adsorption at low humidity and high regeneration energy, plus durability over many cycles. Atoco is pitching data-center waste heat as the energy source. Sources: https://www.mdpi.com/1996-1944/18/2/379 † ; https://www.wired.com/story/startup-atoco-makes-water-from-air-using-data-centers/
- **Connects to:** Wellspring campus waste heat combined with F3.
- **Patentability read:** ⚠️ **Occupied at the core.** WaHa Inc. (Water Harvesting Inc.) holds an exclusive license to UC Berkeley MOF patent families and its own system patents, e.g. **US 12,343,672 B2** "Atmospheric water harvesting system": https://patents.google.com/patent/US12343672B2/en ; https://www.wahainc.com/patents/ †. Atoco (Yaghi) is active too. Avoid MOF chemistry and harvester design. Only a campus-level integration of your own design might be open.
- **Opportunity: 4/10.**

---

## Top 8 by score (shortlist for project to pick from)
| # | Addition | Area | Score | Why |
|---|---|---|---|---|
| A1 | Swarm collusion "tell-tale" layer | Syldrun | 8 | Urgent, unsolved, few patents. Fits the over-3-bots rule |
| A2 | Unfakeable trap realism (beating "I know I'm being tested") | Syldrun | 8 | The core weakness of every AI trap, and still open |
| C1 | Fixes for scaling optical phase-change memory | Prism memory | 8 | Exactly the walls your stack must get past |
| A5 | Hardware weight vault with physical egress throttling | AI hardware + Syldrun | 7 | RAND explicitly calls for it |
| B3 | Adaptive radiation-tolerant AI for orbit | Sunreach | 7 | Direct fit, hot market |
| E1 | Tumbling-debris capture | Starhitch | 7 | Your first invention's home turf |
| E2 / E4 | Embedded heat-shield damage sensing / ice-composite radiation shield | Rocket / Pykrete-X | 7 | Open niches next to what you already have |
| F3 | Waste-heat reuse with ice/pykrete storage | Wellspring | 7 | Integration space is open |

**Crowded areas to avoid or approach only with a very specific mechanism:** co-packaged optics (B4), HBM thermal (C2), MOF water harvesting (F4), plus the general "AI-agent trap" concept (A3, granted to Radware as US 12,688,284 B2) and the general "accelerator killswitch" concept (A6, NXP's US 12,694,079 B2).

## Next steps (nothing done, filed, paid, or sent)
1. project picks which items to add to the step-4 mix.
2. For each pick, project supplies **the** solution idea, logged word for word with a timestamp. The research above only describes the *problem*.
3. Before any filing, counsel runs a proper prior-art and FTO search, especially for A3 against US 12,688,284 B2 and A6 against US 12,694,079 B2. Fusion and nuclear-adjacent items go through the export-control folder.
