# Bench-test cost notes (Tests 1 and 2)

Researched 2026-12-06, web sources only; no one was contacted. All dollar figures are as published on the cited page or document. 2009 Holometer figures are then-year USD and are not inflated. Catalog prices are list or advertised sale prices fetched on 2026-12-06. Where no source was found, the item is marked unknown.

These notes treat the two tests as generic laboratory measurements. They do not discuss any inventor-specific apparatus or purpose.

---

## Plain cheap-to-high breakdown

### Test 1 — two-cavity correlated-noise measurement (Holometer-style)

There is no posted hourly or fixed price for an outsider to buy this as a service. Universities do not rent “Holometer time.” The practical path is a sponsored research agreement with a group that already has (or will build) the apparatus.

| Path | What the sources support | What is unknown |
|---|---|---|
| **Cheaper: use an existing university or lab apparatus under an agreement** | No fee schedule was found. The closest published dollar figures are multi-year NSF awards for comparable tabletop precision-measurement programs, typically about **$369k–$641k** over ~3–7 years (personnel, some equipment, and F&A). A short campaign on already-built gear could cost less than a full grant, but that number is not published and would have to be quoted. On top of direct costs, universities add F&A of about **54–65% of MTDC** for industry/for-profit work at the schools checked below. | The actual quote from any specific group. |
| **Higher: buy a new tabletop system (~0.1 m to a few meters)** | A **priced-but-incomplete** catalog subset (tables, compact chambers, two turbo+scroll stacks, two 100 MS/s digitizers, two balanced detectors) comes to about **$111k** using current advertised prices, **excluding lasers, custom coatings, mounts, viewports, fittings, PXI chassis, and labor**. In 2009 the Holometer team budgeted **$280k** just for two laser-table optics packages and **$60k per laser**. Current NPRO list prices are quote-only. A Holometer-quality dual interferometer is therefore well above the catalog subset; the 2009 construction materials budget for the 40 m apparatus was **$977k**, or **$1.55M with 50% contingency**, excluding scientist salaries. | A complete current turnkey quote. |
| **Highest published scale: 40 m Holometer** | Press and DOE-program figures cluster around **$2M–$2.5M** for the Fermilab project as funded. The 2009 proposal’s construction-plus-operations plan was larger if a $900k warehouse lease and contingencies are included; the apparatus was later built in an existing tunnel, so that lease line likely did not apply. Actual total expenditure was not found in a single official accounting. | Official close-out cost. |

### Test 2 — heating rate of a levitated or trapped test mass

| Path | What the sources support | What is unknown |
|---|---|---|
| **Cheaper: use an existing levitation/optomechanics lab under an agreement** | Same as Test 1: no posted service rate. Closest published figures are NSF awards to groups that optically levitate microspheres to test gravity at short range, about **$385k–$420k** per ~3-year award (Geraci) and **$400k–$480k** per ~3-year award (Gratta). | A short-campaign quote. |
| **Buy new, simpler trap (diamagnetic or commercial tweezers kit)** | A Thorlabs non-vacuum modular optical-tweezers kit (OTKB) lists at **$23,835.59**. That kit is not a high-vacuum levitation apparatus. A compact UHV cube chamber lists at **$3,752.35**; a turbo pump at about **$15k–$17k**; a dry scroll backing pump at about **$7.8k–$10.6k**; an isolated 4'×8' table at **$10,148.48**. No published total was found for a complete diamagnetic-in-vacuum setup. | Complete system cost and typical setup time in months. |
| **Buy new, Delic/Magrini-style UHV optical tweezers plus cavity** | No public equipment total was found. These setups use a 1064 or 1550 nm laser, a high-NA objective, a vacuum (often UHV) chamber, nanopositioners, detection, and often a high-finesse cavity. High-NA objectives are described in a 2023 roadmap as costing “thousands of euros,” with turnkey tweezers systems called expensive, but no total is given. | Total cost; setup time. |

Staffing dominates agreement-based work: at UIUC FY26 illustrative rates, one postdoc is **$90,299** salary+fringe, or **$143,214** including F&A; a 50% 11-month chemistry RA is **$80,926** including tuition and F&A.

---

## Test 1. Holometer-scale (40 m) cost and funding

### 2009 construction proposal (then-year USD)

Source: Fermilab Proposal 0990, “The Fermilab Holometer,” https://lss.fnal.gov/archive/test-proposal/0000/fermilab-proposal-0990.pdf

The introduction states that construction cost, exclusive of scientist effort, was estimated to be **under $2M**, dominated by optics, electronics, and mechanical components. Procurement lead times were estimated at 10 weeks or less, with **three months** allocated to the construction phase (parts on the floor), **six months** to commission the interferometers, and **up to 2.5 years** of measurement.

Table 8 (M&S, page 39) and the cost roll-up:

| Phase | M&S | Non-scientist salary (fully loaded) | With 50% contingency |
|---|---|---|---|
| Design | $226k | $98k | not stated as a contingency total |
| Construction | $977k | $58k | **$1.55M** construction budget total |
| Operations (3 years) | $970k | $381k | **$676k/year** over three years |

Construction M&S line items (Table 8):

| Item | Design | Construction | Operations |
|---|---|---|---|
| DAC system | $54k | $54k | — |
| Laser-table optics | $140k | $140k | — |
| Interferometer optics | — | $68k | — |
| Intensity and frequency servos | $32k | $32k | — |
| Operations-site computing | — | $40k | — |
| Fermilab computing | — | — | $70k for 70 TByte |
| Vacuum vessels and tubes | — | $250k | — |
| Vacuum pumps and instrumentation | — | $175k | — |
| Baffles | — | $10k | — |
| Portable clean room | — | $48k (Terra Universal) | — |
| Support stands | — | $30k | — |
| Laser table (mechanical) | — | $120k | — |
| Safety (goggles, partitions, interlocks) | — | $10k | — |
| Warehouse lease | — | — | $900k |
| **Total** | **$226k** | **$977k** | **$970k** |

Other proposal details:

- Interferometer optics and mounts (Table 2): end mirrors 6 × totaling $16k; power-recycling mirrors 4 × $14k; beam splitters 4 × $14k; mounts 8 × $24k; **total $68k**. IBS coating runs were quoted from a prior LIGO run at Research Electro-Optics at **$10k per coating run** and **$1k per substrate**, 9-week lead time.
- Laser-table optics per interferometer (Table 3): laser **$60k**, reference cavity **$30k**, mode cleaner **$30k**, power controller **$5k**, detectors including optics **$10k**, steering **$5k**; **$140k each, $280k for two**.
- Electronics (Table 4): DAC subtotal **$107.4k**, intensity and frequency servos **$64.0k**, **total electronics $171.4k**. This included, at 2009 prices, four NI PXIe-5122 100 MS/s digitizers at **$5.8k each** ($23.2k) and two 18-slot PXIe chassis at **$5.6k each**.
- Vacuum vessels and tubes for both 40 m interferometers: vendor budgetary quote **~$250k**, 10-week delivery.
- Pumps: scroll **$10k**, turbo with controller **$40k**, two pumping carts **$100k**, 10 ion pumps including controllers **$25k**, pumps subtotal **$125k**; gauges, RGA ($5k each), leak detector (~$30k) **$50k**; pumps and instrumentation **$175k**.
- Optical tables: Newport ST series 5 ft × 6 ft × 8 in at **$7,585 each**, CI-2000 isolating legs **$4,650 per table**, four tables per interferometer, plus $20k accessories, **$120k** total.
- Support stands: **$750** each, budgeted at 10 per arm, **$30k**.
- One small clean room: **$7,800** (Table 5); portable clean-room package in Table 8 is $48k.
- Site: renting commercial space was judged cheaper than modifying or building on site, which “cost at least ~$1M.” The $900k operations line is the warehouse lease in that plan.

The construction phase is also described as “spending on order of $1M for purchasing vacuum, optics, and electronics from vendors,” lasting less than three months.

### What was later reported as the project cost, and who paid

These figures do not all describe the same accounting box (proposal vs. one grant vs. press “project cost”). They are listed separately.

1. **DOE Office of Science Early Career Award, FY 2011, to review Chou (Fermilab).** DOE’s own profile states that this award “funded the development of the Holometer experiment at Fermilab.” https://www.energy.gov/science/articles/review-s-chou-then-and-now-2011-early-career-award-winner  
   The FY 2011 program announcement set national-laboratory awards at **at least $500,000 per year for five years** (university awards at least $150,000 per year for five years). https://science.osti.gov/Science-Features/News-Archive/Science-Headlines/2010/07-01-10  
   Contemporary lab announcements described 2011 laboratory awards as **$2.5 million over five years**. Example: Pacific Northwest National Laboratory, two awardees, “each researcher will receive grants totaling $2.5 million over five years” (May 11, 2011). https://www.einpresswire.com/article/56863294/2-pnnl-scientists-receive-early-career-research-awards  
   Chou’s exact obligated amount was not found on the DOE profile page itself.

2. **Scientific American (Aug. 1, 2014), Michael Moyer:** “In 2011 they were awarded **$2 million** … The money will fund the entire project.” https://www.scientificamerican.com/article/do-we-live-in-a-holographic-universe/

3. **Science / AAAS (Dec. 3, 2015), Adrian Cho:** refers to “the **$2.5 million** Fermilab Holometer,” built “in a disused tunnel.” https://www.science.org/content/article/controversial-experiment-sees-no-evidence-universe-hologram

4. **John Templeton Foundation grant** “Experimental Probe of Quantum Space-time,” University of Chicago, Craig Hogan and Stephan Meyer: **$259,445**, to support graduate students during commissioning and data taking, described as filling a gap after “the major funding for the experiment is in place.” https://www.templeton.org/grant/experimental-probe-of-quantum-space-time

5. **NSF PHY-1205254**, “Planck Scale Holographic Noise Search Experiment,” Herold R. Gustafson, University of Michigan, 2012-04-01 to 2019-03-31: **$368,939** obligated ($247,721 in FY 2012 and $121,218 in FY 2014). Official JSON: https://api.nsf.gov/services/v1/awards/1205254.json  Award page: https://www.nsf.gov/awardsearch/showAward?AWD_ID=1205254

6. **Additional support** listed on the first Holometer results paper, but **without dollar amounts**: DOE contract DE-AC02-07CH11359 and Early Career program FNAL FWP 11-03; Templeton; NSF PHY-1205254, DGE-0909667, DGE-0638477, DGE-1144082; NASA NNX09AR38G; Fermi Research Alliance; Ford Foundation; Kavli Institute for Cosmological Physics; University of Chicago/Fermilab Strategic Collaborative Initiatives. https://www.osti.gov/pages/servlets/purl/1330368

The apparatus was built on the Fermilab site in a former beam tunnel, not in the leased warehouse assumed in Table 8 (Scientific American; Science). Whether the $900k lease was spent is unknown; if it was not, the proposal’s operations M&S would have been much smaller. **A single official total of money actually spent was not found.**

### Staffing in the proposal

Table 9 budgets non-scientist effort (electronics engineer/tech, mechanical engineer/tech, computing professional, engineering physicist) using Fermilab PPD FY2009 rates inflated 3%, with “OPTO, vacation, fringe, and overhead included.” Design 6.0 FTE-months ($84k in one partially OCR’d cost line; the roll-up uses $98k), construction 5.00 FTE-months, commissioning 7.75 FTE-months, measurement “continuing 1.0 FTE.” Scientist salaries were excluded from the “under $2M” construction estimate. Templeton later paid for graduate students. A 2014 Scientific American feature described “a loosely knit team of 20 or so,” including senior advisers who were not on site daily.

---

## Test 1. Tabletop equipment, current catalog prices

A tabletop version would not need 40 m beam tubes ($250k in 2009) or a warehouse large enough for 40 m arms. It would still need two independent lasers, high-reflectivity optics, vibration isolation, some vacuum, photodetectors, and a fast digitizer. Current list prices:

| Item | Price as published | Source |
|---|---|---|
| Thorlabs T48HK Nexus 4'×8'×8.3" optical table with 700 mm active isolator legs | **$10,148.48** | https://www.thorlabs.com/item/T48HK |
| Kurt J. Lesker CU6-0600, 6-inch 6-way UHV cube | **$3,752.35** | https://www.lesker.com/flanges/fittings-cf-crosses/part/cu6-0600 |
| Pfeiffer HiPace 300 turbo (ISO-K 100, TC 400), Ideal Vacuum | List **$17,118.74**, on sale **$15,235.68** | https://www.idealvac.com/en-us/Pfeiffer-HiPace-300-Turbo-Pump-with-TC-400-Drive-Unit-ISO-K-100-Inlet-Flange-260-ls-Pumping-Speed-Water-Cooled-PN:-PM-P03-900-C/pp/P103385 |
| Pfeiffer HiScroll 12 dry scroll backing pump with sensor, Ideal Vacuum | List **$10,600.00**, on sale **$7,844.00** | https://www.idealvac.com/en-us/Pfeiffer-Vacuum-HiScroll-12-Oil-Free-Dry-Scroll-Vacuum-Pump-Standard-Version-Includes-ATEX-and-Manual-Gas-Ballast-Integrated-Pressure-Sensor-100-240-VAC-71-cfm-KF-25-Inlet-Outlet-PN:-PD-S20-010-B/pp/P1011107 |
| NI PXIe-5122, 100 MS/s, 2-ch, 14-bit digitizer (same family as the Holometer digitizer) | **$16,859.00** (8 MB/ch), **$21,069.00** (64 MB/ch), **$22,876.00** (256 MB/ch) | https://www.ni.com/en/shop/hardware/oscilloscopes-and-digitizers/model-pxie-5122 |
| NI LabVIEW Professional, subscription | **$2,805.00** | same NI page |
| Thorlabs PDB425C, InGaAs balanced amplified photodetector, 800–1700 nm, 75 MHz | **$1,785.32** | https://www.thorlabs.com/balanced-amplified-photodetectors-with-fast-monitor-output |
| OptoSigma 25 mm 1064 nm IBS “super mirror,” R = 99.999% | **€994.53**, 5–8 week delivery (European list; USD list not fetched) | https://www.optosigma.com/eu_en/optics/mirrors/super-mirrors/super-mirror-25mm-diameter-1064nm-wavelength.html |
| Coherent Mephisto / NPRO 1064 nm laser | **Current list price unknown** (quote-only on the manufacturer site). The 2009 Holometer budget used **$60k per laser**. No reliable current USD list price was found. | 2009 proposal, Table 3; https://www.coherent.com/industrial/lasers/cw-solid-state-lasers/mephisto.html |

**Incomplete catalog subtotal**, assuming two tables, two UHV cubes, two turbo+scroll stacks at the advertised sale prices, two PXIe-5122 units at the $16,859 option, and two PDB425C detectors: **$111,249.66**. This is not a working interferometer. It omits the lasers, custom or catalog cavity optics, mounts, viewports, valves, gauges, PXI chassis and timing modules, piezos, mode-matching optics, installation, and labor. The 2009 laser-table optics budget alone ($280k for two interferometers, including $60k lasers) shows how large the missing pieces can be.

Holometer-grade IBS coatings in 2009 were custom shop runs, not catalog supermirrors. Catalog R = 99.999% mirrors are a lower-cost starting point, not a demonstrated substitute.

---

## Test 2. Levitated or trapped test-mass heating-rate setup

Published apparatus descriptions (equipment lists, not prices):

- Delić et al. and related Vienna work use a 1064 nm optical tweezer (example: 0.17 W), a high-NA long-working-distance objective, a triaxial nanopositioner, forward-scatter detection, parametric feedback, and often a high-finesse Fabry–Pérot cavity, in high vacuum (example base pressure 4.8×10^-7 mbar). The current Delić lab describes a later UHV-compatible (to 10^-11 mbar) 1550 nm upgrade with a near-concentric cavity and hollow-core-fiber loading. https://iopscience.iop.org/article/10.1088/2058-9565/ab7989 ; https://www.deliclab.at/research/cavity-lab  
- **No public total cost** for those apparatuses was found.

Priced pieces that can sit in such a lab, with limits stated:

| Item | Price | Limit |
|---|---|---|
| Thorlabs OTKB modular optical-tweezers kit (essentials) | **$23,835.59** | Commercial, non-vacuum kit for conventional optical tweezers; not a UHV nanoparticle or microsphere levitation system. https://www.thorlabs.com/ja/item/OTKB |
| Table, UHV cube, turbo, scroll (same catalog prices as Test 1) | see table above | Necessary but not sufficient. |
| High-NA microscope objectives | “thousands of euros” (2023 roadmap; no SKU price) | https://iopscience.iop.org/article/10.1088/2515-7647/acb57b |
| Diamagnetic (pyrolytic graphite) levitation in vacuum | no published total | Papers describe magnet arrays, vacuum hardware, and optical readout, but no bill of materials with prices. |

**Typical setup time:** unknown as a published number of months. No source was found that states how long a Delic/Magrini-style UHV tweezer apparatus takes to build. Related NSF awards are typically **three-year** grants (see below). The Holometer proposal’s only sourced commissioning figure is **six months** after parts arrived, for a different (40 m interferometer) apparatus.

---

## How an outsider would pay a university group

### Sponsored research agreement (SRA)

An SRA is a contract: the sponsor funds a defined scope of work, with a detailed budget, term, publication terms, confidentiality, and IP terms. The university’s sponsored-research or industrial-contracts office negotiates and signs it. A faculty member cannot sign it personally.

- Stanford Industrial Contracts Office: every industry SRA needs a scope of work, detailed budget, and contract; negotiation “can take from a few days to several months,” and usually covers IP, liability, and publication. After signature, an account is set up and work can start. https://ico.stanford.edu/stanford-researchers/agreement-types/sponsored-research-agreements/sra-process
- Princeton: industry can fund work as a **research gift** (no sponsor IP rights; the cited page says none of the gift goes to overhead) or as a **sponsored research agreement** (binding contract; the budget “must include a percentage of funding equal to the federally negotiated facilities and administrative (overhead) rate”). Princeton retains the freedom to publish; it will not agree to work-for-hire. https://partnerships.princeton.edu/collaborate-research/FAQs-Working-With-Industry

A private individual can, in principle, be the sponsor if a faculty member is willing to host the work and the university accepts the agreement. Whether any given group will take on a small one-off measurement is unknown and would have to be asked later; this research did not contact anyone.

### Published F&A / indirect rates (industry or for-profit where stated)

Rates are applied to modified total direct costs (MTDC) unless noted. Equipment and tuition are often excluded from MTDC, so F&A is charged mainly on personnel, supplies, and similar.

| University | Published rate | Source |
|---|---|---|
| University of Pittsburgh | **Industry-sponsored research 65% MTDC** (FY26–FY29); federal on-campus research 59%; fee-for-service in academic units 59% MTDC | https://www.controller.pitt.edu/wp-content/uploads/Rates2026.pdf |
| UW–Madison | **64% MTDC**, full uncapped rate, on new for-profit proposals/awards/agreements effective Oct. 1, 2025 | https://rsp.wisc.edu/chap4/rn/rn26-1.cfm |
| Oregon State | **Industry organized research 58.5% MTDC** on campus (Jul 1, 2025–Jun 30, 2029); federal organized research 49.5% | https://research.oregonstate.edu/osraa/facilities-administration-information-and-rates |
| MIT | FY2026 fixed on-campus research **62.00%**; the same federal research F&A rates “are applied to all federally sponsored and industry-sponsored research projects” | https://ras.mit.edu/rates/federal-research-facilities-and-administrative-fa-rates |
| Stanford | FY2026 on-campus organized research **54.0%**. The rate announcement does not list a separate industry rate. | https://ora.stanford.edu/news/facilities-administrative-rates-fy2025-and-fy2026 |
| UC San Diego | FY2026 on-campus sponsored research and industry-sponsored research both **59% MTDC** (FY2027 60%) | https://blink.ucsd.edu/research/spo/preparing-proposals/budgets/indirect.html |

A useful planning band for industry-funded on-campus work at these schools is **about 54–65% of MTDC**.

### Annual personnel cost

| Role | Published figure | Source |
|---|---|---|
| NIH NRSA postdoc stipend, FY2026, 0 years of experience | **$63,480** (rises to $77,076 at 7+ years). This is a stipend floor used in training grants, not a full employment cost. | https://grants.nih.gov/grants/guide/notice-files/NOT-OD-26-044.html |
| UIUC FY26 illustrative postdoc at NIH 0-level salary **$62,232** | Fringe **$28,067** → salary+fringe **$90,299**; plus F&A **$52,915** → **$143,214** on a grant. (Campus PDRA minimum salary is listed as $45,395; the NIH 0-level is used for the illustration.) | https://scs.illinois.edu/sites/default/files/2025-12/FY26%20PI%20PD%20RA%20Costs%20Memo_September%202025.pdf |
| UIUC FY26 chemistry RA, 50%, 11 months | Salary $34,000 + fringe $3,305 + tuition $21,760 + F&A $21,861 = **$80,926** on a grant | same memo |
| UIUC FY26 illustrative PI, one summer month at $10,000 salary | Salary+fringe $14,510; with F&A **$23,013** | same memo |
| Pitt FY26 fringe (for budgeting) | Research associates/staff **33.0%** federal / **34.6%** non-federal; graduate students **50.0%**; non-medical faculty **32.1% / 33.2%** | Pitt FY26 rates PDF above |

A one-year agreement that paid one postdoc plus one 50%-time graduate student, with little new equipment, would therefore sit near **$200k–$230k including F&A** at the UIUC illustrative rates, before PI time, supplies, or shop charges. That is an illustration from published rate sheets, not a quote.

### NSF / DOE award sizes for comparable tabletop work

These are research grants to existing groups, not price lists, but they show what funders actually pay for tabletop precision-measurement and levitated-mass programs.

| Award | Amount | Term | Source |
|---|---|---|---|
| NSF 1205254, Gustafson, Holometer collaboration (Michigan) | **$368,939** | 2012–2019 | https://api.nsf.gov/services/v1/awards/1205254.json |
| NSF 1205994, Geraci, levitated microspheres / short-range gravity | **$385,466** obligated | 2012–2016 | https://api.nsf.gov/services/v1/awards/1205994.json |
| NSF 1806686, Geraci continuation | **$420,000** | 2018–2021 | https://api.nsf.gov/services/v1/awards/1806686.json |
| NSF 2110524, Geraci renewal | **$420,000** | 2021–2024 | https://api.nsf.gov/services/v1/awards/2110524.json |
| NSF 1802952, Gratta, gravity at the smallest scale | **$400,000** | 2018–2021 | https://api.nsf.gov/services/v1/awards/1802952.json |
| NSF 2406999, Gratta, same theme | **$480,000** | 2024–2027 | https://api.nsf.gov/services/v1/awards/2406999.json |
| NSF 2309364, Hamilton (UCLA), precision measurement / cold atoms | **$641,347** | 2023–2027 | https://api.nsf.gov/services/v1/awards/2309364.json |
| DOE Early Career, FY 2011, national lab | **at least $500,000/year for 5 years** ($2.5M scale) | 5 years | https://science.osti.gov/Science-Features/News-Archive/Science-Headlines/2010/07-01-10 |

A compact planning range from these NSF awards is **about $370k–$640k over three to four years** for a university tabletop precision-measurement program, or about **$120k–$210k per year**. That typically already includes F&A and student/postdoc support. A 40 m Holometer-class project was funded at the **$2M–$2.5M** scale (DOE ECA plus smaller add-on grants).

### Fee-for-service optics labs

They exist, but they sell **optical characterization and cleanroom tool time**, not a two-cavity noise measurement or a levitated-mass heating-rate experiment.

Example: UNC Charlotte Center for Optoelectronics and Optical Communications (rate sheet dated **November 1, 2018**): Zygo MST interferometer **$40/hr** industrial/external, **$20/hr** academic; staff assistance **$120/hr** industrial. https://opticscenter.charlotte.edu/services/rates-list/

Pitt also publishes an F&A rate for “fee-for-service activities in academic units” (59% MTDC), which shows that some academic units do billed service work, but no physics-department menu for Tests 1 or 2 was found.

No university core facility was found that offers Holometer-style correlated interferometry or UHV optical levitation as a priced service.

---

## Time, from sources

- Holometer proposal: **~3 months** to get parts on the floor, **6 months** commissioning, **up to 2.5 years** of measurement.
- Actual Holometer timeline: proposal 2009; DOE award 2011; Scientific American site visit published August 2014 (still being built/going up); first public null result December 2015; PRL 2016. That is roughly **four years from the 2011 award to a reported result**.
- NSF awards for levitated-microsphere and short-range gravity work are typically **three-year** increments, sometimes renewed.
- SRA negotiation: Stanford says **a few days to several months**.
- Test 2 apparatus build time in months: **unknown**.

---

## Unknowns (no source found)

- Official close-out or total-spent figure for the Fermilab Holometer.
- Chou’s exact Early Career obligated amount (program size is known; the individual award letter was not found).
- Current list price for a Coherent Mephisto / NPRO 1064 nm laser.
- Current list price for a PXIe chassis and timing module (2009 prices are known).
- A complete current bill of materials, or any vendor’s turnkey quote, for a tabletop dual interferometer or a UHV optical-tweezers / diamagnetic levitation apparatus.
- Typical build time in months for a Delic/Magrini-style setup.
- Any posted fee for an outsider to use an existing Holometer-like or levitation apparatus.
- DOE Office of Science award sizes for later, non-ECA tabletop interferometer programs (not searched exhaustively beyond the Holometer ECA).

