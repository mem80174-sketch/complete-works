# Search log  — every query run, with result count

Source for all rows: USPTO Patent Public Search (ppubs.uspto.gov), API `POST /api/searches/searchWithBeFamily`, databases US-PGPUB + USPAT, BRS syntax, plurals on. Date limit on every row: publication/issue date `@pd>="20261109"<="20261203"` (Nov 9 – Dec 3, 2026). Run Thu Dec 3, 2026, about 6:10– (America/Los_Angeles).

| Pass | The filing | What the query looks for | Count | Query (BRS) |
|---|---|---|---|---|
| 1 (SAME, narrow) | PPA-1 | service vehicle with deployable work bay / lift interlock | 0 | `(((vehicle WITH (lift OR hoist) WITH (deploy$ OR bay)) AND (interlock$ OR inhibit$ OR stabili$ OR outrigger$)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PPA-1 | mobile clinic / care vehicle with deployable room | 1 | `(((vehicle OR truck OR trailer) SAME (expandable OR deployable OR slide-out) SAME (medical OR care OR clinic OR patient)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PPA-2 | fibre reinforced ice / pykrete floating | 14 | `(((ice SAME (fiber OR fibre OR pulp OR pykrete) SAME (reinforc$ OR composite)) OR pykrete OR (ice ADJ (island OR platform OR raft OR barge)))) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PPA-2 | thermosyphon in ice / frozen floating body | 0 | `(((thermosyphon$ OR heat ADJ pipe$) SAME (ice OR frozen) SAME (float$ OR buoyan$ OR hull OR platform)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PPA-2 | foam-cored concrete pontoon | 0 | `(((pontoon OR float$ ADJ module) SAME (concrete OR cementitious) SAME (foam OR polystyrene OR core)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PPA-3 | steel sandwich panel decks / foam-glass void fill hull | 0 | `((((sandwich ADJ panel$) SAME (laser ADJ weld$)) OR ((foam ADJ glass OR cellular ADJ glass) SAME (void OR hull OR buoyan$)) OR ((hull) SAME (sandwich ADJ panel$) SAME (composite ADJ superstructure)))) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PPA-3 | lightweight hull for large ship | 0 | `(((hull OR ship OR vessel) SAME (weight ADJ (reduc$ OR saving)) SAME (high-strength OR composite OR sandwich)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PPA-4 | data center co-located power plant islanding on grid stress | 0 | `(((data ADJ (center OR centre) OR computing ADJ (campus OR facility)) SAME (microgrid OR (on-site ADJ generation) OR (power ADJ island) OR islanding) SAME (grid OR utility)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PPA-4 | data center demand response export to grid | 0 | `(((data ADJ (center OR centre)) SAME (grid ADJ (stress OR emergency OR event) OR demand ADJ response OR curtail$) SAME (battery OR generator OR export)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PPA-4 | solid-state transformer DC bus racks | 1 | `(((solid-state ADJ transformer$) SAME (data ADJ center OR rack$ OR server$)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PPA-5 | orbital / space data center compute satellites | 9 | `(((satellite$ OR spacecraft OR orbit$ OR space-based) SAME (data ADJ center OR computing OR compute OR (machine ADJ learning) OR training OR inference OR GPU$ OR accelerator$) SAME (solar OR radiator$ OR workload$)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PPA-5 | dawn-dusk sun-synchronous compute | 4 | `(((dawn-dusk OR (sun-synchronous) OR (sun ADJ synchronous)) SAME (comput$ OR data OR server$ OR processor$))) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PPA-5 | energy return packs from orbit | 0 | `(((battery OR energy ADJ storage) SAME (orbit$ OR space) SAME (return$ OR reentry OR re-entry OR deliver$) SAME (ground OR earth)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PPA-6 | modular semiconductor fab / multi-fab park | 0 | `(((semiconductor ADJ (fab OR fabrication ADJ facility OR fabs OR fabrication ADJ plant) OR cleanroom) SAME (modular OR prefabricat$ OR kit OR precast)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PPA-6 | rare gas recovery neon xenon fab | 0 | `(((neon OR krypton OR xenon OR helium) SAME (recover$ OR recycl$) SAME (semiconductor OR fab OR lithograph$)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | FS-A | optical memory update only on change | 8 | `(((optical OR photonic) SAME (memory OR storage ADJ element OR latch OR register) SAME (compar$) SAME (chang$ OR differ$ OR update$)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | FS-A | photonic memory hold value | 2 | `(((photonic OR optical) ADJ (memory OR ram OR latch OR flip-flop OR register)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | FS-B | intake cone / inner door computing package | 3 | `(((cone OR funnel OR taper$) SAME (inner ADJ door OR gate OR shutter) SAME (chip OR package OR processor OR comput$ OR rack)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | FS-C | multi-lane paths loss map placement in package | 0 | `(((lane$ OR path$ OR waveguide$) SAME (stack$ OR bridge) SAME (package OR interposer OR chiplet$) SAME (loss OR tightest OR bottleneck)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | FS-D | rack tray store edge buffer recycle | 0 | `(((rack OR tray) SAME (store OR storage OR buffer OR reservoir) SAME (edge) SAME (recycl$ OR recover$ OR return)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | FS-E | function-specific material regions computing package | 1 | `(((package OR chip OR module) SAME (region$ OR zone$) SAME (different ADJ material$ OR material ADJ (class OR selected)) SAME (intake OR detect$ OR optical)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | FS-F | control layer dispatch to cooling actuator / switchable path | 0 | `(((control ADJ layer OR controller) SAME (switchable OR reconfigurable) SAME (path OR link OR lane) SAME (cooling OR recycl$ OR depot)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | FS-G | container data center flood empty seal / hexagonal enclosure | 1 | `((((container$ OR enclosure$ OR tank) SAME (flood$ OR fill$) SAME (drain$ OR empty$) SAME (rack$ OR server$ OR comput$)) OR ((hexagonal OR hexagon) SAME (rack OR enclosure OR data ADJ center))).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | FS-G | immersion cooling tank rack | 17 | `(((immersion ADJ (cooling OR cooled OR tank) OR two-phase ADJ immersion) SAME (rack OR server OR tank OR container)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PPA-14 | CUDA / GPU instruction translation compatibility layer | 6 | `(((GPU OR accelerator OR graphics ADJ processing) SAME (translat$ OR compatib$ OR emulat$) SAME (instruction$ OR kernel$ OR API OR programming ADJ (model OR platform) OR CUDA OR binary)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PPA-14 | encrypted native path with license unlock tiers | 0 | `(((vendor OR proprietary OR first ADJ (library OR platform)) SAME (native OR second ADJ (library OR platform)) SAME (translat$ OR switch$ OR migrat$) SAME (license OR unlock OR tier$ OR encrypt$)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PPA-15 | malicious AI agent containment / quarantine sandbox decoy | 74 | `(((agent$ OR AI OR (artificial ADJ intelligence) OR bot$ OR swarm$ OR malware OR malicious) SAME (contain$ OR quarantin$ OR sandbox$ OR honeypot$ OR decoy$ OR deception) SAME (one-way OR mark$ OR tag$ OR kill ADJ switch OR stop$)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PPA-15 | AI agent kill switch owner control | 20 | `(((AI ADJ agent$ OR autonomous ADJ agent$ OR agentic OR (artificial ADJ intelligence ADJ agent$) OR LLM ADJ agent$) SAME (kill ADJ switch OR halt$ OR stop$ OR shut$ OR terminat$ OR contain$) SAME (owner OR operator OR user OR authoriz$)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PPA-15 | swarm of agents malicious detection | 1 | `(((swarm$ OR multi-agent OR (plurality ADJ agents)) SAME (malicious OR rogue OR adversarial OR compromis$) SAME (contain$ OR isolat$ OR quarantin$ OR detect$)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PPA-16 | chambered cable carrying power light and data | 3 | `(((cable OR conduit OR duct) SAME (chamber$ OR compartment$ OR lumen$) SAME (optical OR fiber OR light) SAME (power OR energy OR electrical OR coolant)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PPA-16 | cable with magnetic strips / polarization lining | 0 | `(((cable OR conduit OR waveguide) SAME (magnetic ADJ strip$ OR polariz$ ADJ (lining OR layer OR coating))).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PPA-17 | k-of-M wavelength instruction encoding optical processor | 4 | `(((wavelength$ OR color$ OR colour$) SAME (instruction$ OR opcode$ OR code ADJ word) SAME (optical OR photonic OR prism OR dispersive) SAME (detector$ OR photodetector$)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PPA-17 | photonic processor core hybrid electronic | 6 | `(((photonic OR optical) ADJ (processor OR core OR computing OR compute) SAME (electronic OR detector$ OR hybrid)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PPA-17 | constant-weight / k-of-n code check optical | 79 | `(((constant-weight OR (k-of-n) OR (m-of-n) OR (fixed ADJ number ADJ (lit OR active))) SAME (wavelength$ OR optical OR light OR color$)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PPA-18 | equal-length branching tree power/clock distribution | 0 | `(((equal ADJ length OR equal-length OR (same ADJ path ADJ length) OR H-tree OR (h ADJ tree) OR fractal) SAME (branch$ OR tree) SAME (power OR energy OR clock OR coolant OR distribution)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PPA-18 | sharing spare power cooling capacity between units | 0 | `(((spare OR excess OR surplus OR unused OR idle) SAME (power OR cooling OR capacity) SAME (lend$ OR shar$ OR borrow$ OR transfer$ OR pool$) SAME (rack$ OR server$ OR unit$ OR module$) SAME (data ADJ center OR computing)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PPA-19 | self-propelled modular factory / road-legal sections / mobile factory | 3 | `(((factory OR manufacturing ADJ (system OR plant OR facility) OR (micro-factory)) SAME (mobile OR self-propelled OR transportable OR deployable OR containerized OR (shipping ADJ container$)) SAME (robot$ OR additive OR construct$ OR assembl$)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PPA-19 | robots 3D printing building on site | 2 | `(((robot$ OR (mobile ADJ printer$) OR autonomous ADJ vehicle$) SAME (additive ADJ manufactur$ OR 3D ADJ print$ OR (construction ADJ printing)) SAME (building OR structure OR facility OR shell OR on-site)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PPA-19 | aerial carrier airship delivering robots/modules | 0 | `(((airship OR dirigible OR (aerial ADJ carrier) OR heavy-lift ADJ (drone OR aircraft)) SAME (robot$ OR module$ OR container$ OR work ADJ unit$)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PPA-19 | coastal protection barrier | 0 | `(((coast$ OR shoreline OR seawall OR (sea ADJ wall) OR breakwater) SAME (modular OR deploy$ OR additive OR printed) SAME (protect$ OR barrier)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PPA-19 | small flying robots with grip legs perch | 1 | `(((drone$ OR UAV$ OR (unmanned ADJ aerial)) SAME (grip$ OR grasp$ OR perch$ OR leg$ OR claw$) SAME (climb$ OR inspect$ OR survey$ OR map$)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PN-3 | pumped thin fin liquid cooling block / cold plate | 1 | `(((cold ADJ plate OR (cooling ADJ block) OR water ADJ block) SAME (fin$ OR micro-channel$ OR microchannel$) SAME (pump$ OR header$ OR manifold$)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PN-3 | cold plate with perforated wall / selectable header | 3 | `(((cold ADJ plate OR cooling ADJ block OR heat ADJ sink) SAME (perforat$ OR (jet ADJ impingement) OR branched ADJ (header OR manifold))).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PN-6 | steam heating retrofit heat pump riser | 0 | `(((steam) SAME (riser$ OR radiator$) SAME (heat ADJ pump$) SAME (retrofit$ OR convert$ OR replac$))) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PN-6 | sub-atmospheric vapor heating | 0 | `(((sub-atmospheric OR vacuum OR (below ADJ atmospheric)) SAME (steam OR vapor OR vapour) SAME (heating) SAME (building OR radiator$ OR riser$)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PN-7 | flood water heat sink network vault / ice store heat pump | 0 | `((((vault$ OR manhole$ OR underground ADJ enclosure) SAME (flood$ OR water) SAME (heat ADJ (sink OR exchang$ OR reject$)) SAME (transformer$ OR network OR equipment)) OR ((ice ADJ (storage OR store OR bank)) SAME (heat ADJ pump$) SAME (apartment OR dwelling OR unit OR building))).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PN-7 | passive wall loop / hypocaust | 0 | `(((wall) SAME (loop OR channel$ OR duct$) SAME (passive) SAME (heat$ OR cool$) SAME (building)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PN-4 | ideal diode bidirectional transfer / latch ladder release inhibit | 0 | `(((ideal ADJ diode) SAME (bidirectional OR two-way OR transfer)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PN-4 | energy ledger per unit accounting | 14 | `(((energy OR power) SAME (ledger OR blockchain OR accounting) SAME (rack OR unit OR device OR data ADJ center)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PN-8A | rack feet pads rack wrap enclosure | 2 | `(((rack OR server ADJ rack OR cabinet) SAME (wrap OR (flexible ADJ cover) OR (feet OR foot OR pad$)) SAME (vibration OR seismic OR shield$ OR cooling)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PN-8A | direct path from source to GPU/HBM without separate storage | 26 | `(((GPU OR HBM OR (high ADJ bandwidth ADJ memory) OR processor) SAME (optical OR photonic) SAME (direct$ OR without) SAME (buffer OR storage OR store)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PN-8BC | power from disconnected steam riser / tenant credit | 0 | `(((tenant$ OR resident$ OR apartment$) SAME (credit OR bill$) SAME (energy OR power) SAME (storage OR battery OR generat$)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PN-8BC | independent drive shaft per wheel / tire | 2 | `(((independent OR separate OR individual) SAME (drive ADJ shaft OR motor) SAME (each ADJ (wheel OR tire OR tyre))).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PN-8BC | water tunnel network with lock doors / drains | 0 | `(((tunnel$) SAME (canal OR lock) SAME (water OR flood) SAME (door$ OR gate$)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PN-8BC | battery to grid DC coupled bidirectional | 1 | `(((battery OR energy ADJ storage) SAME (DC ADJ (bus OR coupled OR link)) SAME (grid) SAME (bidirectional OR export OR backup)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PN-8E2 | prism spacer reduce optical interference | 1 | `(((prism) SAME (spacer OR gap OR separation) SAME (interference OR crosstalk OR stray ADJ light)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PN-9A | hexagonal stacked processor with coolant core / interlayer microchannels | 0 | `((((3D OR stacked OR three-dimensional) SAME (die$ OR chip$ OR layer$ OR processor) SAME (interlayer OR inter-tier OR embedded OR between ADJ layers) SAME (coolant OR microchannel$ OR micro-channel$ OR fluid ADJ channel$))).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PN-9A | hexagonal chip package / coolant core | 0 | `(((hexagonal OR hexagon) SAME (chip OR die OR package OR processor OR wafer) SAME (cool$ OR stack$)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PN-9A | altermagnet memory | 1 | `((altermagnet$)) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PN-9A | gel water buffer / burst | 0 | `(((gel$) SAME (coolant OR water) SAME (burst OR leak$ OR buffer) SAME (chip OR processor OR electronic$)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PN-9B | HBM / stacked memory on pluggable module (CXL / DIMM) | 4 | `(((HBM OR (high ADJ bandwidth ADJ memory) OR (stacked ADJ memory) OR (memory ADJ stack$)) SAME (DIMM OR module OR card OR stick OR CXL OR (compute ADJ express ADJ link) OR PCIe OR slot OR expansion)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PN-9B | memory module sized to link bandwidth | 1 | `(((memory ADJ module OR memory ADJ expansion OR memory ADJ card) SAME (bandwidth) SAME (link OR slot OR interface) SAME (number OR count OR height OR stack$)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 1 (SAME, narrow) | PN-9B | power gating idle memory stacks | 1 | `(((memory ADJ (stack$ OR die$ OR rank$ OR tower$)) SAME (idle OR unused) SAME (power ADJ (gat$ OR down OR off) OR disabl$)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PPA-1 | vehicle + lift + deploy/work bay + interlock (AND) | 1 | `(((vehicle OR truck) AND (lift OR hoist) AND (deploy$ OR (work ADJ bay)) AND (interlock$ OR inhibit$ OR stabili$ OR outrigger$)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PPA-1 | care/medical vehicle expandable | 2 | `(((vehicle OR truck OR trailer) AND (expandable OR deployable OR slide-out OR (slide ADJ out)) AND (medical OR care OR clinic OR patient)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PPA-2 | ice + fibre/buoyancy floating | 0 | `((ice AND (fiber OR fibre OR pulp) AND (float$ OR buoyan$ OR pontoon OR hull)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PPA-2 | thermosyphon + ice | 0 | `(((thermosyphon$ OR thermosiphon$) AND (ice OR frozen OR permafrost)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PPA-2 | concrete pontoon / floating module | 0 | `(((pontoon$ OR (floating ADJ (module OR platform OR structure))) AND (concrete OR cementitious)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PPA-3 | hull + sandwich panel / foam glass | 0 | `(((hull OR ship OR vessel) AND ((sandwich ADJ panel$) OR (foam ADJ glass) OR (cellular ADJ glass))).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PPA-4 | data center + microgrid / on-site generation / islanding | 5 | `(((datacenter OR (data ADJ center) OR (data ADJ centre) OR (computing ADJ facility)) AND (microgrid OR islanding OR (on-site ADJ generation) OR (onsite ADJ generation) OR (behind-the-meter) OR (grid AND battery))).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PPA-4 | data center + grid services / demand response | 1 | `(((datacenter OR (data ADJ center)) AND (grid) AND (demand ADJ response OR frequency ADJ regulation OR curtail$ OR export$ OR (grid ADJ (stress OR event OR emergency)))).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PPA-4 | data center heat reuse heat pump district | 1 | `(((datacenter OR (data ADJ center)) AND (waste ADJ heat OR heat ADJ reuse OR district ADJ heating) AND (heat ADJ pump$)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PPA-5 | space / orbit + data center / compute | 15 | `(((orbit$ OR satellite$ OR spacecraft OR (outer ADJ space) OR space-based) AND ((data ADJ center) OR datacenter OR (machine ADJ learning ADJ training) OR (GPU OR GPUs) OR (computing ADJ (node$ OR resource$)) OR (workload$))).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PPA-6 | semiconductor fab + modular / prefabricated | 0 | `(((semiconductor AND (fab OR fabs OR (fabrication ADJ facility) OR cleanroom OR (clean ADJ room))) AND (modular OR prefabricat$ OR precast OR kit)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PPA-6 | rare gas recovery | 10 | `(((neon OR krypton OR xenon) AND (recover$ OR recycl$ OR separat$)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | FS-A | optical/photonic memory | 2 | `((((optical OR photonic OR all-optical) ADJ (memory OR memories OR ram OR latch OR flip-flop OR register OR storage))).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | FS-B | computing + intake cone/funnel + door | 1 | `(((chip OR package OR processor OR rack OR server OR comput$) AND (cone OR funnel) AND (door OR shutter OR gate) AND (intake OR inlet)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | FS-C | chiplet/interposer + multi-lane / stacked paths | 0 | `(((chiplet$ OR interposer OR (multi-chip ADJ module)) AND (lane$) AND (stack$) AND (bridge)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | FS-D | recycle unused remainder loss node | 0 | `(((recycl$ OR recover$) AND (remainder OR residual OR unused) AND (rack OR package OR data ADJ center) AND (return ADJ path OR upstream)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | FS-G | immersion / flood rack container | 6 | `(((immersion OR submerg$ OR flood$) AND (rack$ OR server$) AND (container$ OR tank$ OR enclosure$)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | FS-G | hexagonal data center / rack | 5 | `(((hexagon$) AND ((data ADJ center) OR datacenter OR rack$ OR server$)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PPA-14 | GPU + translation + CUDA/kernel | 5 | `(((GPU OR GPUs OR accelerator$ OR (graphics ADJ processing ADJ unit$)) AND (translat$ OR transpil$ OR emulat$ OR compatib$) AND (CUDA OR kernel$ OR (instruction ADJ set) OR (programming ADJ model) OR binar$ OR PTX)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PPA-15 | AI agent + contain/quarantine/sandbox | 71 | `((((AI ADJ agent$) OR (autonomous ADJ agent$) OR agentic OR (LLM ADJ agent$) OR (software ADJ agent$) OR (agent ADJ swarm$)) AND (contain$ OR quarantin$ OR sandbox$ OR isolat$ OR (kill ADJ switch) OR deception OR decoy$ OR honeypot$)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PPA-15 | malware/malicious + decoy/honeypot + containment | 1 | `(((malicious OR malware OR adversar$ OR rogue) AND (decoy$ OR honeypot$ OR deception) AND (contain$ OR quarantin$ OR isolat$ OR sandbox$)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PPA-15 | data tagging at entry + one-way gate / data diode | 7 | `(((one-way ADJ (gate OR gateway OR transfer OR link)) OR (data ADJ diode) OR (unidirectional ADJ gateway)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PPA-16 | cable + chambers + optical + power | 12 | `(((cable OR conduit) AND (chamber$ OR compartment$ OR lumen$) AND (optical OR (optical ADJ fiber) OR light) AND (power OR energy)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PPA-16 | hybrid power/optical/cooling cable for data center | 1 | `(((cable OR umbilical OR conduit) AND (optical OR fiber) AND (coolant OR cooling OR liquid) AND (power) AND (rack OR server OR data ADJ center)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PPA-17 | wavelength-encoded instructions / optical processor | 19 | `(((wavelength$ OR color$ OR colour$) AND (instruction$ OR opcode$) AND (optical OR photonic) AND (detector$ OR photodetector$ OR photodiode$)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PPA-17 | optical/photonic processor or computing | 27 | `((((photonic OR optical OR optoelectronic) ADJ (processor OR processing ADJ unit OR computing OR compute OR computer OR core OR accelerator OR neural ADJ network))).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PPA-17 | energy recapture from processor/light | 11 | `(((recaptur$ OR harvest$ OR recover$) AND (light OR photon$ OR optical) AND (processor OR chip OR comput$) AND (energy)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PPA-18 | equal-length / H-tree distribution | 1 | `(((H-tree OR (equal ADJ length ADJ (path$ OR branch$ OR line$)) OR (equal-length) OR (equidistant AND branch$)) AND (power OR energy OR coolant OR distribution OR clock)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PPA-18 | shared spare capacity between racks/units | 0 | `(((spare OR surplus OR excess OR stranded OR unused) AND (power OR cooling) AND (shar$ OR lend$ OR borrow$ OR pool$) AND (rack$ OR server$ OR (data ADJ center))).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PPA-19 | mobile/containerized factory or robot construction | 5 | `(((factory OR (manufacturing ADJ (system OR cell OR plant))) AND (mobile OR self-propelled OR transportable OR containeriz$ OR (shipping ADJ container$) OR relocatable) AND (robot$ OR additive OR 3D)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PPA-19 | construction 3D printing robot on site | 11 | `(((robot$ OR autonomous) AND ((additive ADJ manufactur$) OR (3D ADJ print$) OR (construction ADJ print$)) AND (building$ OR structure$ OR wall$ OR site)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PPA-19 | airship / heavy lift carrying modules | 4 | `(((airship$ OR dirigible$ OR blimp$ OR (lighter-than-air)) AND (cargo OR module$ OR robot$ OR container$ OR payload)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PPA-19 | modular robot / reconfigurable robots coupling | 11 | `(((modular ADJ robot$) OR (self-reconfigurable) OR (robot$ AND coupl$ AND (split OR detach$ OR rejoin$ OR reconnect$) AND (section$ OR module$))).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PN-3 | cold plate / liquid cooling block with fins + pump | 11 | `((((cold ADJ plate$) OR (cooling ADJ block) OR (water ADJ block) OR (liquid ADJ cooling ADJ (block OR plate))) AND (fin$ OR channel$) AND (pump$ OR header$ OR manifold$)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PN-6 | steam + heat pump building | 3 | `(((steam) AND (heat ADJ pump$) AND (building OR radiator$ OR riser$ OR heating)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PN-6 | vacuum / sub-atmospheric steam heating | 1 | `(((vacuum OR sub-atmospheric OR subatmospheric) AND (steam OR vapor OR vapour) AND (radiator$ OR riser$ OR building ADJ heating)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PN-7 | ice storage + heat pump | 0 | `((((ice ADJ (storage OR store OR bank OR tank OR battery)) OR (ice ADJ thermal)) AND (heat ADJ pump$)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PN-7 | flooded vault / manhole heat | 0 | `(((vault$ OR manhole$ OR (underground ADJ (enclosure OR structure))) AND (flood$ OR water) AND (transformer$ OR (network ADJ protector$) OR electrical)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PN-7 | in-unit water loop heat pump backflow | 0 | `(((heat ADJ pump$) AND (backflow OR (back ADJ flow)) AND (loop) AND (apartment$ OR unit$ OR dwelling$)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PN-4 | ideal diode two-way / bidirectional power transfer | 0 | `(((ideal ADJ diode$) AND (bidirectional OR two-way OR (both ADJ directions))).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PN-4 | latch with release inhibit relay | 0 | `(((latch$) AND (release) AND (inhibit$) AND (relay)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PN-4 | energy ledger | 24 | `(((energy OR power) AND (ledger) AND (rack OR unit$ OR device$ OR (data ADJ center))).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PN-8A | rack wrap / rack feet pads | 1 | `(((rack OR cabinet) AND (wrap OR (flexible ADJ (cover OR enclosure OR skin))) AND (server$ OR comput$)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PN-8A | vented stacked pipe / pipe with vent strip | 0 | `(((pipe$) AND (stack$) AND (vent ADJ (strip OR slot)) ).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PN-8BC | tenant credit energy | 1 | `(((tenant$ OR resident$) AND (credit$) AND (energy OR power OR battery)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PN-8BC | independent drive per wheel | 8 | `(((each ADJ (wheel OR tire OR tyre)) AND (independent$ OR separate OR individual) AND (drive ADJ shaft$ OR motor$ OR drive ADJ unit$)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PN-8BC | battery to grid DC unit backup two grid connections | 0 | `(((battery OR (energy ADJ storage)) AND (grid) AND ((dual ADJ (feed OR connection$)) OR (two ADJ grid ADJ connection$) OR (double-connected) OR (second ADJ utility ADJ feed))).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PN-8BC | non-conducting dividers apartment walls | 0 | `(((apartment$ OR dwelling ADJ unit$) AND (wall$ OR divider$ OR partition$) AND (non-conductive OR non-conducting OR insulat$) AND (fire OR electric$)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PN-8D | magnetic shielding + field storage + data center | 2 | `(((magnetic ADJ shield$) AND (rack$ OR server$ OR (data ADJ center) OR processor$)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PN-8E2 | prism + spacer + interference | 1 | `(((prism$) AND (spacer$) AND (interference OR crosstalk OR (stray ADJ light))).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PN-9A | 3D stacked die + interlayer cooling | 2 | `((((3D OR stacked OR three-dimensional) AND (die$ OR chip$ OR chiplet$) AND (interlayer OR inter-tier OR inter-die OR (between ADJ (dies OR layers OR chips))) AND (cool$ OR fluid OR microchannel$ OR micro-channel$))).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PN-9A | hexagonal chip/package/die | 42 | `(((hexagon$) AND (chip$ OR die OR dies OR package OR wafer OR processor$)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PN-9A | processor + memory + optics + coolant in one sealed unit | 0 | `(((sealed OR hermetic$) AND (processor OR logic) AND (memory) AND (optical OR photonic) AND (coolant OR liquid ADJ cooling)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PN-9A | altermagnet | 1 | `((altermagnet$)) AND @pd>="20261109"<="20261203"` |
| 2 (AND, broader) | PN-9B | HBM / stacked memory module CXL DIMM | 2 | `(((HBM OR (high ADJ bandwidth ADJ memory) OR (stacked ADJ memory) OR (memory ADJ stack$)) AND (DIMM OR (memory ADJ module) OR CXL OR (compute ADJ express ADJ link) OR (expansion ADJ (card OR slot)) OR PCIe)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 3 (CPC class) | PPA-17/FS-A | CPC G06E (optical computing devices) | 14 | `(G06E$.cpc.) AND @pd>="20261109"<="20261203"` |
| 3 (CPC class) | PPA-17 | CPC G06N3/067 optical neural nets | 13 | `((G06N3/067$).cpc.) AND @pd>="20261109"<="20261203"` |
| 3 (CPC class) | FS-A | CPC G11C13/04 optical memory / G11C11/42 | 6 | `((G11C13/04$ OR G11C11/42$ OR G11C13/047$).cpc.) AND @pd>="20261109"<="20261203"` |
| 3 (CPC class) | PPA-5 | CPC B64G + computing/data | 54 | `((B64G$.cpc.) AND (comput$ OR data ADJ center OR processor$ OR accelerator$ OR server$).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 3 (CPC class) | FS-G | CPC H05K7/20236 immersion | 139 | `((H05K7/20236$ OR H05K7/203$).cpc.) AND @pd>="20261109"<="20261203"` |
| 3 (CPC class) | FS-G/PN-8A | CPC H05K7/1497 data-center rooms/containers | 9 | `((H05K7/1497$ OR H05K7/1485$ OR H05K7/1488$).cpc.) AND @pd>="20261109"<="20261203"` |
| 3 (CPC class) | PN-9A/PN-3 | CPC H01L23/473 liquid cooling in package | 0 | `((H01L23/473$ OR H01L23/46$ OR H01L23/44$).cpc.) AND @pd>="20261109"<="20261203"` |
| 3 (CPC class) | PN-6 | CPC F24D (heating) + steam | 0 | `((F24D$.cpc.) AND (steam OR vapor OR vapour).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 3 (CPC class) | PPA-2/PPA-3 | CPC B63B floating structures / hull material | 43 | `((B63B$.cpc.) AND (concrete OR ice OR foam OR sandwich OR composite OR pontoon OR floating).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 3 (CPC class) | PPA-19 | CPC B33Y/E04G21/04 + building | 213 | `(((B33Y$ OR E04G21/04$ OR B28B1/001$).cpc.) AND (building OR structure OR construction OR wall$).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 3 (CPC class) | PPA-19 | CPC B64B airships | 5 | `(B64B$.cpc.) AND @pd>="20261109"<="20261203"` |
| 3 (CPC class) | PPA-14 | CPC G06F8/52 binary translation / G06F9/455 emulation + GPU | 2 | `(((G06F8/52$ OR G06F9/45504$ OR G06F9/45516$ OR G06F8/76$).cpc.) AND (GPU OR accelerator$ OR graphics).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 3 (CPC class) | PPA-15 | CPC G06F21/53 sandbox + agent | 19 | `((G06F21/53$.cpc.) AND (agent$ OR AI OR (machine ADJ learning) OR model$).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 3 (CPC class) | PPA-4 | CPC H02J3 + data center | 5 | `(((H02J3$ OR H02J9$).cpc.) AND (datacenter OR (data ADJ center)).ab,ti,clm.) AND @pd>="20261109"<="20261203"` |
| 3 (CPC class) | PN-9B | CPC G11C5/04 memory modules + stacked | 35 | `((G11C5/04$ OR G11C5/02$).cpc.) AND @pd>="20261109"<="20261203"` |
| 3 (CPC class) | PPA-16 | CPC G02B6/4416 hybrid cables / H01B9/005 | 5 | `((G02B6/4416$ OR H01B9/005$ OR H01B11/22$).cpc.) AND @pd>="20261109"<="20261203"` |
| 3 (CPC class) | PPA-1 | CPC B60P3/14 + B60P3/11 vehicles w/ workshop/medical | 13 | `((B60P3/14$ OR B60P3/11$ OR A61G3/001$ OR B60P3/34$).cpc.) AND @pd>="20261109"<="20261203"` |
| 3 (CPC class) | PN-7 | CPC F28D20/02 ice/latent storage + heat pump | 9 | `((F28D20/02$ OR F24F5/0017$).cpc.) AND @pd>="20261109"<="20261203"` |
| 3 (CPC class) | PPA-6 | CPC H01L21/67 + fab building / E04H5/02 | 3 | `((E04H5/02$ OR E04H5/00$ OR H01L21/67017$).cpc.) AND @pd>="20261109"<="20261203"` |

## Zero-result searches (named)

- pass 1: PPA-1 — service vehicle with deployable work bay / lift interlock
- pass 1: PPA-2 — thermosyphon in ice / frozen floating body
- pass 1: PPA-2 — foam-cored concrete pontoon
- pass 1: PPA-3 — steel sandwich panel decks / foam-glass void fill hull
- pass 1: PPA-3 — lightweight hull for large ship
- pass 1: PPA-4 — data center co-located power plant islanding on grid stress
- pass 1: PPA-4 — data center demand response export to grid
- pass 1: PPA-5 — energy return packs from orbit
- pass 1: PPA-6 — modular semiconductor fab / multi-fab park
- pass 1: PPA-6 — rare gas recovery neon xenon fab
- pass 1: FS-C — multi-lane paths loss map placement in package
- pass 1: FS-D — rack tray store edge buffer recycle
- pass 1: FS-F — control layer dispatch to cooling actuator / switchable path
- pass 1: PPA-14 — encrypted native path with license unlock tiers
- pass 1: PPA-16 — cable with magnetic strips / polarization lining
- pass 1: PPA-18 — equal-length branching tree power/clock distribution
- pass 1: PPA-18 — sharing spare power cooling capacity between units
- pass 1: PPA-19 — aerial carrier airship delivering robots/modules
- pass 1: PPA-19 — coastal protection barrier
- pass 1: PN-6 — steam heating retrofit heat pump riser
- pass 1: PN-6 — sub-atmospheric vapor heating
- pass 1: PN-7 — flood water heat sink network vault / ice store heat pump
- pass 1: PN-7 — passive wall loop / hypocaust
- pass 1: PN-4 — ideal diode bidirectional transfer / latch ladder release inhibit
- pass 1: PN-8BC — power from disconnected steam riser / tenant credit
- pass 1: PN-8BC — water tunnel network with lock doors / drains
- pass 1: PN-9A — hexagonal stacked processor with coolant core / interlayer microchannels
- pass 1: PN-9A — hexagonal chip package / coolant core
- pass 1: PN-9A — gel water buffer / burst
- pass 2: PPA-2 — ice + fibre/buoyancy floating
- pass 2: PPA-2 — thermosyphon + ice
- pass 2: PPA-2 — concrete pontoon / floating module
- pass 2: PPA-3 — hull + sandwich panel / foam glass
- pass 2: PPA-6 — semiconductor fab + modular / prefabricated
- pass 2: FS-C — chiplet/interposer + multi-lane / stacked paths
- pass 2: FS-D — recycle unused remainder loss node
- pass 2: PPA-18 — shared spare capacity between racks/units
- pass 2: PN-7 — ice storage + heat pump
- pass 2: PN-7 — flooded vault / manhole heat
- pass 2: PN-7 — in-unit water loop heat pump backflow
- pass 2: PN-4 — ideal diode two-way / bidirectional power transfer
- pass 2: PN-4 — latch with release inhibit relay
- pass 2: PN-8A — vented stacked pipe / pipe with vent strip
- pass 2: PN-8BC — battery to grid DC unit backup two grid connections
- pass 2: PN-8BC — non-conducting dividers apartment walls
- pass 2: PN-9A — processor + memory + optics + coolant in one sealed unit
- pass 3: PN-9A/PN-3 — CPC H01L23/473 liquid cooling in package
- pass 3: PN-6 — CPC F24D (heating) + steam
