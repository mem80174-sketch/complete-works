# Covered enough? — readout before counsel (PRIVATE)

**17 Nov 2026, (America/Los_Angeles).** Written on the box only. **Nothing was filed, sent, or published. counsel was not contacted.** This is a plain-language status readout, not a legal opinion, not a patentability or freedom-to-operate opinion, and not advice about benefits, taxes, or export control.

project’s words (verbatim, now in `IDEA-PRISM-OPTICAL-STACK.md`):

- 2:42 AM: “”
- 2:44 AM: “.”
- 2:45 AM: “Pause counsel's booking until the claims are done”

The claims draft is now on the box (`claims/CLAIMS-DRAFT-v1.md` and `CLAIMS-NOTES.md`). This note is the “let me know prior to counsel” readout requested for. **counsel is intake, not the lawyer.**

**Update, the same day.** the owner answered the open decisions at 9:18 and 9:28 AM. **9:18 AM, verbatim:** “Wait until I make the decisions first.” **counsel booking stays paused.** Nothing was filed, sent, or paid. The decisions-round write-up is `DECISIONS-ROUND-2026-11-17.md` (drawings pro bono / costs, royalty structures above 5%, full exclusive and non-exclusive licence menu, improved fee paths, 1,080-bit width with a 1,024-below-floor flag and an export-control note, inventorship (a)/(b)/(c) with problem statements, manufacturing patent-vs-secret options, US-first / buyer-paid foreign). No one should be contacted until so.

---

## 1. What is protected, and how strongly

“Protected” here means: a **draft** claim set exists, tied to a specification and 30-sheet filing-prep drawings, for **one** US application (nuclear kept out). Nothing is protected in the legal sense until an application is filed, and even then an examiner, prior art, and (if it ever matters) a court decide what holds. A preliminary prior-art pass was done on 16 Nov 2026; **a final professional search is still pending.** Ratings below are honest and qualitative: **strong / medium / weak**, with why.

| Family | Rating | Why |
|---|---|---|
| **TwinPath** (0/1 onto unequal-delay paths; more frequent value on the shorter path) | **Medium–strong** (best hook in the set) | Independents 10–12, and it is built into the tower (13). The 16 Nov preliminary search did **not** find this combination as drafted (short vs long path encoding of a classical bit, more frequent value on the shorter path, on a processor-to-memory lane). That is “not found in that pass,” not “clear.” Single pieces around it (optical vias, wavelength-selective mirrors, glass interposers) are crowded. A professional search may still find closer art. Strength is the *combination*, plus the dependents that cover prism, polarization (an implementation alternate — see §4), folds, and the flip flag. |
| **HoldGate** (hold until changed; no refresh of the held value) | **Medium–strong** | Independents 1–3, and the tower. Optical and photonic latches, and photonic SRAM, already exist as *devices*. The draft claims the **use** (hold until changed, update only on a difference), not a particular cell circuit (G16). The preliminary search treated “optical latch as a device” as crowded standing alone, and did not find this use tied to the two-path memory lane with deskew. Detectability is a real limit: a method inside a chip is hard to see from the outside (audit residual risk 9). Structural tower and path claims sit beside the method for that reason. |
| **Latch-driven laser gating** | **Medium** | Independents 4–6. Burst, idle, and link-presence laser gating is crowded. The hook this draft uses is the one the preliminary search called out: light is emitted or passed **only when the bit differs from the held value**, not merely when a link is up or a FIFO is empty. That distinction has to survive a professional search and an obviousness combination (KSR). Fallback claim 27 (always-on source plus an electronic latch, or a retrofit on an existing link) is there so a competitor cannot step sideways into the obvious backup. |
| **Latch-activity predictive control** | **Medium–weak to medium** | Independents 7–9. Workload-aware power, cooling, and job placement is a crowded field (the 16 Nov pass opened nearby art, including a workload-aware facility-control application). The hook is the **signal source**: the count or rate of *HoldGate changes*, used to adjust power, cooling, or routing *ahead of time*. If a competitor uses ordinary thermal sensors or a generic workload forecast and no latch-change signal, these claims may not reach them. That is also why this family should not be over-claimed. Dependents on latch-predicted stores, switched emissivity, and Earth heat-reuse stay tied to that same signal. |
| **Memory tower** | **Medium** | Independent 13 plus the width, shape, colour, cooling, and face ladders. This is the sellable product form of the core methods. Many parts are known (stacked memory, WDM per layer, optical vias, cooling layers). Strength is the combination: stacked dies, vertical optical channel, per-die tap, TwinPath selector, HoldGate. Structural features (faces, planform, pillar, sites) are easier to see than a hidden method. The G2 width-floor question (§2) and enablement edges on hollow core and 40–64 Gb/s affect how broad this family can safely be. |
| **Computing package** | **Medium** | Independent 14: a processor (no brand), one or more towers, and a controller that gates light and/or steers power, cooling, or routing from the activity signal. Glass-core and photonic packages are crowded standing alone. Dependents cover bases, fibre-to-the-base, shaft-to-edge, towers beside and/or above the processor, a processor-to-processor optical path (G10, in this same filing), environments, and C/M/P lines. Restriction risk is highest here, because this claim sits at the top of several groups. |
| **Manufacturing methods** (latch-count sort, TwinPath loopback at test, activity feed-forward to a test head, replaceable optically coupled towers, co-fired carrier) | **Weak to medium** | Claims 96–100, teaching level only. The report already records that generic BIST, loopback, tester thermal control, and co-fired ceramic channels are likely prior art. Any value is in the *tie* to HoldGate, TwinPath, and the activity signal. Exact recipes and thresholds are **not** claimed and should stay secret. project and counsel still have to choose what is patented vs kept secret (G12). If those claims are cancelled to save fees or to keep secrets, this family is protected only by trade secret, if it is actually guarded. |
| **Trade secrets** (recipes, tool settings, bin maps, supplier lists, cost/yield models, US-only line know-how, production tooling millimetres and field maps) | **Only as strong as the guarding** | These are **not** in the claims, the drawings, or the patent teaching, by design (project, 1:12 AM and 4:06 AM). A trade secret is not a patent. It lasts only while it is secret and reasonably guarded. The *plan* is written (NDA, need-to-know, split knowledge, access logs, assignment and secrecy agreements, licence audit rights). **Nothing is signed.** Until NDAs and logs are actually in place, this layer is a plan, not a protection. Independent discovery or reverse engineering is a residual hole no patent claim is meant to close. |

**Overall, in one sentence:** the draft is broad on project’s four core methods and on the tower/package, with fallbacks written in, and it is **not** “untouchable”; strength sits in the *combinations*, a professional search is still outstanding, and nothing is on file.

---

## 2. Claim breadth versus risks (options, not a choice)

The draft is **100 claims, 14 independents** (or 17 if the Office counts manufacturing methods 96, 99, and 100 as independents). That matches the “strongest broadest” direction, at a cost in fees and in examiner practice.

**112 enablement edges**

- **Claim 35 (40–64 Gb/s)** is a Gen-3 / Gen-4 *projection* in the specification. It can be attacked as not enabled. Options: keep it, cancel it, or move the band to a continuation once it is enabled. Not decided here.
- **Claim 56 (hollow coolant-core tower)** is described, but the specification also says it needs invention and further test. Same options as claim 35.
- Everything in the file is modelled; **nothing is measured.** Broad claims to unproven ceilings (especially two-phase in-stack cooling, 64-colour athermal rings, towers on top of a processor) carry enablement risk (audit residual risk 4). The draft already uses fallbacks (single-phase cooling, 32 colours, towers beside the processor) so a failure in the lab does not empty the claim set.

**G2 width floor (not chosen)**

- Claim 13 has **no** numeric floor (broadest).
- Ladder A: 2,048–16,384 bits (claims 48–49).
- Ladder B: 2,000–3,000 bits (project’s own commercial widths, including 2,000) and fewer than 2,048, including modelled 1,024-bit parts (claims 50–52).
- A rival at 2,000 bits, or a laptop part under 2,048, sits *outside* the old D1 floor. Cancelling ladder B would reopen that hole. Putting 2,048 into an independent would also reopen it unless ladder B stays. **project and counsel must choose.** A 1,536-bit floor was suggested in the audit only “if the spec supports it”; a 1,536-*bit* embodiment was not found, so it is not used.

**Prior art — residual, and a search still pending**

A preliminary, generic-term pass was done on 16 Nov 2026 (`searches/PRIOR-ART-AND-TM-2026-11-16.md`). It is **not** a final search. USPTO Patent Public Search (PPUBS) could not be queried from this environment. The pass itself says a full professional search can still find closer art.

Crowded standing alone: glass-core and tiled photonic interposers; optical latches as devices; laser idle/burst/link-presence gating; shared or redundant lasers; workload-aware power and cooling.

Not found in that pass (again: “not found there,” not “does not exist”): TwinPath-style short/long encoding with the more frequent value on the shorter path; that path pair ending at a hold latch; gating the light off while that latch holds; using the *latch-change* count as the feed-forward signal; a tray laser with shelf backup and latches that hold through switch-over.

An examiner can still combine known pieces (KSR). Wrong inventorship can invalidate a patent. Those residuals cannot be drafted away.

**Restriction risk**

With 14 independents, a **restriction requirement is likely** (already flagged in the audit and in the earlier v3 outline). The Office would probably split the case into groups (for example: path selector / TwinPath; HoldGate and gating; predictive control; tower and package; manufacturing methods; maybe environments or processor-to-processor optics). project would then elect one group in this application and file **divisionals** for the others if required them patented too. Divisionals can keep this filing’s date for matter disclosed here, but **each divisional is another filing**: micro-entity electronic utility block **$400**, plus any excess-claim fees, and later issue and maintenance fees (`FINANCIALS.md`). That is the hidden cost of a very broad first application. It is not a reason by itself to shrink the draft, and it is not a reason to pretend the 100-claim set is cheap.

**Fee options (micro-entity, verified 17 Nov 2026 on uspto.gov; do not choose here)**

Source: USPTO fee schedule, “Effective January 19, 2025 (Last revised November 1, 2026),” already recorded in `FINANCIALS.md` and `CLAIMS-NOTES.md` §8. Counsel must confirm micro-entity status before any fee is paid.

| Option | Office fees (micro, electronic, no size fee) | What you get | What you give up |
|---|---|---|---|
| **A. File the full 100-claim draft as a utility** | About **$4,920** at filing ($400 + $1,320 excess independents + $3,200 excess totals); about **$5,280** if 17 independents are counted | Strongest/broadest first filing, closest to the 2:44 AM direction | Highest office fee now; likely restriction and later divisional fees; more for counsel to prosecute |
| **B. Recast to 3 independents and 20 total claims** | **$400** at filing | Cheap first utility; still a real filing date | Much thinner coverage than “strongest broadest”; more matter has to wait for a continuation, and a continuation cannot add *new* matter |
| **C. A middle set** (for example 3–5 independents and about 40 total; method/system forms rewritten as dependents; some range ladders reserved to a continuation) | Somewhere between $400 and $4,920; counsel would count it | A compromise on fee and breadth | Still a choice about what is postponed |
| **D. Provisional first, $65** (37 CFR 1.16(d)), then a utility within 12 months at whichever of A–C is chosen | **$65** now; utility fees later, within 12 months | Preserves a US filing date while counsel trims the claims, runs a professional search, and settles inventorship and G2, *if* the provisional includes a supporting specification and drawings (the current report, drawings, and claim draft can be attached so the date is only as good as that disclosure) | A thin or incomplete provisional is a weak date. A provisional is not examined and is not a patent. Foreign rights still need a utility or PCT within 12 months. Public disclosure after the provisional is safer in the US but is not a licence to publish |

Attorney and draftsperson fees are **on top of** these office fees and are not a USPTO number. Formal 1.84 drawings still need a draftsperson (typical cited vendor range for this 30-sheet set: about $2,550–$4,500; not a quote).

---

## 3. Design-around holes, and the workaround or fix for each

Taken from `CLAIMS-NOTES.md` §6, in plain language.

| Hole | Workaround / fix already in the draft, or still to be decided |
|---|---|
| Ship at **2,000 bits**, or another 2,000–3,000 commercial width | Keep claim 13 floorless **and** keep ladder B (claims 50–51). **Fix that would reopen the hole:** electing only a 2,048-bit independent and cancelling 50–52. |
| Ship a **laptop / edge part under 2,048 bits** (including modelled 1,024) | Keep claim 52 and the small-stack claims 59 and 95. Same reopening risk if ladder B is cancelled. 1,536 bits is not used, because it was not found as a supported bit width. |
| Use **32 colours** (Gen-1, or the F7 fallback) | Claims 43–44 (range 16–128, with 32 named). Old D4 (33–128 only) would have missed this. Below 16 colours, keep claim 42 (“one or more wavelengths”). |
| Use an **8:1** rectangle, or a **hollow** core | Claims 53 and 56. Hollow has an enablement flag: if it cannot be supported, keep 53–55 (1:1 through 8:1, 4:1, square) and reserve hollow to a continuation. |
| Use a **mirror** face, **glass in air or vacuum**, or a **grating** turn, instead of silicon TIR | Claims 37–39 and 41. Glass TIR into underfill or coolant is *deliberately not claimed* (it is a bad embodiment). |
| Use **LN** at a safe index or a steeper face | Claim 40. The non-working 47° + high-n underfill pair is not claimed. |
| Use an **LED** source | Claim 23, only in combination with the core methods. A bare LED link, with no HoldGate / TwinPath / gating, is known and is not claimed alone. |
| **Always-on laser** plus an electronic latch, or a **latch-only retrofit** | Claims 1–3 and 27. This is also the intended latch-only licence path. |
| **Omit TwinPath** (the model still ran at about half speed without it) | Still caught by HoldGate, gating, and predictive control (1–9), and by the tower if a per-die tap and hold element remain. |
| **Principal remaining hole:** an optical-via or wavelength-mirror stack that uses **none** of HoldGate, TwinPath, or a latch-change activity signal | No claim in this draft is meant to monopolize “light in a memory stack.” That field is old. The fix is not to over-claim it; it is to keep the combination claims and to have counsel search that crowded edge carefully. |
| Use a **polarization** splitter instead of a prism | Generic “path selector” in 10–13 still reads on it *if* 0 and 1 go onto unequal-delay paths. Claim 32 is a named alternate and is an inventorship flag (§4). |
| Use **intensity encoding** instead of delay | Claim 36, only together with the turning element. Intensity encoding alone is old. |
| Run at **18 or 25 Gb/s** instead of 32 | Claims 33–34. Rates outside 8–32, other than the flagged 40–64 claim, are a hole if claim 35 is cancelled and nothing replaces it in a continuation. |
| Put **more than 24 towers** in a sunburst | Claims 58 and 61 (up to 48, first ring 24–48). Above 48 is a hole. |
| Use **30 µm** endpoints, **16 sites**, or a **bridge / silicon** base instead of glass | Claims 63, 62, 74. |
| Towers **only around** the processor, not on top | Claim 75. |
| **Single-phase** or **non-fluorinated** coolant instead of two-phase C5 | Claims 66–67; two-phase and non-fluorinated are kept in *separate* claims so they do not conflict (G14). |
| Outlet temperature **outside 40–70 °C** | Claim 70 (30–80 °C as a *loop* temperature, not a cell rating). Above 80 °C, or a 95–105 °C *cell*, is not covered, by design. |
| **Fixed** radiator panels or mechanical louvers instead of switched emissivity | Claim 86 includes a louver or shade. A plain radiator with no latch tie is ordinary packaging. |
| **Local sensing** or generic workload forecast instead of a latch activity signal | May miss claims 7–9. Deliberate: the hook is the latch-change source. |
| **Electrical die-to-die** instead of an optical path between processors | Claim 79 is the fallback; 1–14 still apply on the memory side. An electrical-only processor with no licensed memory tower and no core methods is not caught. |
| Copy **generic BIST / loopback / tester control / co-fired channels** without the latch, TwinPath, or activity signal | Claims 96–100 are written to require those ties. Generic versions are likely prior art. |
| Practise only the **recipes and tool settings** | Not claimed, by design. Protected only if actually guarded under NDA. |
| Practise the **nuclear** portfolio | Not in this application. Separate filing only, with the flags in §6. |

---

## 4. Inventorship flags — problems for project to solve (not answers)

Wrong inventorship can invalidate a patent. These are **problems**, not recommended answers. Counsel will help; project has to decide what is the, what required kept, and what should be cancelled or moved.

1. **The 95–105 °C cell *goal*** was optional-suggested. The later mechanisms (shade and coatings, pumps and bearings, latch-predicted stores, Earth heat reuse, and so on) are the direction and are drafted as mechanisms only. A 95–105 °C *cell rating* is not claimed. **Problem:** does the owner want those mechanism claims in this application, and is the owner satisfied that no claim is written as if it were a complete high-temperature cell?

2. **Claim 20** (holding the value in part by photocurrent during dark) and **claim 21** (opening the gate at least one timing window early) came from an earlier outline, not from a quote of the in the decisions log. **Problem:** does the owner adopt them as the, drop them, or leave them for counsel to sort?

3. **Claim 25** lists hardware for the gate (including a semiconductor optical amplifier used as a gate, and a MEMS shutter). Current or power modulation of the source is the natural reading of the gating idea. **Problem:** does the owner want those extra hardware examples in the claim?

4. **Claim 32** (polarization rotator and beam splitter) is labelled an implementation alternate on FIG. 13, not the original prism. **Problem:** keep it as a fallback, cancel it, or treat inventorship as mixed?

5. **Claim 35** (40–64 Gb/s) is a model projection, not a rate the owner specified. **Problem:** keep, cancel, or reserve to a continuation?

6. **Claims 62–63** turn specification ranges (12–24 sites, 20–40 µm pitch) into claim limits. **Problem:** is the owner content with those bounds in a claim, or should they stay in the specification only?

7. **Claim 56** (hollow core) and **claim 57** (ribbed or scalloped walls) come from the shapes and nature-shape direction; the specification also says hollow needs invention, and “scallop by plasma dicing” is an implementation note. **Problem:** claim them now, leave them in the specification, or wait?

8. **Claim 78** applies the methods to a path between processors, or between dies of a processor package — because requested about a CPU. The wording is generic (“a processor”), not a brand. **Problem:** does the owner want that family in this same application?

9. **Claim 80** recites fabric keep, shrink, or drop as *alternatives* and does not pick one. **Problem:** is that the way required it written, given that on record not picked a product SKU?

10. **Manufacturing claims 96–100:** the *ideas* are in the manufacturing direction; exact test sequences are not. **Problem:** which of these method ideas should be patented, and which should stay trade secret?

11. **Extra independents 13 and 14** (tower and package) were added by the drafter so the sellable products are claimed in the same application as the four core methods. The elements inside are the; the extra independents are a fee and structure choice. **Problem:** keep all 14 independents, or recast some as dependents to save fees (§2)?

The owner does **not** need to solve the still-unpicked product questions (a named processor, a single fabric *product* pick, a 1,440 W one-tower named SKU, a T2 2.2 kW hook-up) in order for the claim draft to sit as it is. Those remain product choices. The **1,080-bit dependent range** is the 9:28 AM claim decision; it is not a preferred product SKU. A double-check of the flags above is in `DECISIONS-ROUND-2026-11-17.md` §D3, with (a)/(b)/(c) classes, verbatim dates, and problem statements only for the (c) items (no solution hints). Some flags *are* the (fabric keep/shrink/drop; 12- and 16-site builds; manufacturing direction; nature/shell shapes). Some are not. counsel booking stays paused.

---

## 5. What needs a demo or lab proof, versus paper-only

A US application can be filed on a written description that teaches a skilled person how to make and use the invention. **A working prototype is not a filing requirement.** Everything in this file is still a model. Lab items are in `LAB-PROOF-LIST.md` (items 1–92).

**Paper-only is enough to *file* the core methods**, if counsel agrees the specification and drawings enable them: HoldGate, gating, TwinPath, the activity-signal *idea*, the tower arrangement, face-material limits, colour and width ranges that already have worked examples, and teaching-level manufacturing ideas. Filing does not prove they work in silicon.

**A short bench demo is not required to file, and is usually needed to get paid seriously** in this industry (`MARKET-MAP.md` §8, `FINANCIALS.md` §2.3). Public demos or pitches **before** a filing are not recommended (they can start the US one-year clock and can destroy foreign rights). The planned path is: file first, then a partner-funded, NDA-bound bench, not a self-funded 92-item campaign.

**Natural first bench (after a filing; item numbers from the lab list):** 8–11 (latch timing and recovery), 62 and 74 (prism / tap faces, angle and underfill), 68 and 75 (beam entry and a 1 dB class light-budget check), 4 (source / wavelength stability), 42–43 (known-good tile / in-package test at teaching level). That is a suggested short list, not a picked demo scope — picking the list is a project / counsel / partner question.

**Before quoting or selling a high-end package, not required to file:** 1–3 and 64 (athermal rings; a failure here is the biggest single drop at the Gen-2 ceiling, about 66 % in the model), 63 (two-phase in-stack cooling; fallback is single-phase, about 55 % drop), 22–29 (coupler shift, glass warpage), 32–33 or the matching yield rows, 44 and 46 (laser and detector life), 5–7 and 14–20 (control loops), 92 (CDU integration).

**Later, or only if that product is actually pursued:** 49–52 (optical CPU), 65 (hollow core — also an enablement flag), 66, 73, 78–79 (pins and leaf-vein, CFD then test), 71, 76, 86–88 (space radiator, MHD / fields), 85, 90 (stores), 67 (cold-inlet sites), 70 (Gen-3/4 assumptions), 60–61 (supply dates, not a physics proof).

**Not a filing or licence prerequisite, and not claimed as a cell rating:** 80–82 and 89 (95–105 °C cell, laser, and solder). Those stay off the critical path unless a real high-temperature cell is later enabled by a means that is the.

---

## 6. Legal items to keep straight (flags, not advice)

**Confidentiality until filing.** The standing rule is unchanged: do not publish, pitch, post, or demo in public, and do not send the idea through a company’s unsolicited-idea portal, before a filing. Many portals will not sign an NDA; some terms are one-sided. Nothing recorded shows the *chip / prism* work was already disclosed; **the owner should confirm on record not shown it to anyone.** Older notes record that some other, non-chip writings (SPLITBAY / some X posts) touched other projects; that is separate, and the owner should still confirm the facts with counsel.

**Public-disclosure bar.** In the US, an inventor’s own disclosure generally starts a **one-year** grace period to file. **Most other countries give no grace period**, or almost none. A public talk, post, or offer for sale before a filing can destroy foreign rights and, after a year, can bar a US patent as well. This is why the plan is file first, then talk.

**Foreign-filing clock.** A first US filing (provisional or utility) starts a period of about **12 months** to file a PCT or foreign applications that claim that date. Funding for PCT fees is unavailable; a later licensee can sometimes pay, but only if the clock has not run out. US-only first is the cheap path, not a finished worldwide plan.

**NDA and trade-secret plan.** Written in `TRADE-SECRET-vs-PATENT.md` §4 and in `MARKET-MAP.md` §6: NDA before any unpublished share (usually after, not before, a filing); need-to-know; split knowledge; labelling, encryption, and access logs; employee and contractor assignment and secrecy agreements; licence audit rights. Counsel drafts; **project approves before anything is sent or signed.** Nothing is signed today.

**Nuclear is a separate filing.** project, 4:07 AM: “And nuclear separate ofc.” This claim draft excludes it. If the owner *keeps* reactor-specific ideas, existing notes in `reactor-and-portfolio/REACTOR-CONCEPTS.md` already flag, for counsel to apply, not as a conclusion of this readout:

- **Atomic Energy Act §151(a)–(b)** (42 U.S.C. 2181): no patent on inventions useful *solely* in atomic weapons — the parked reactor notes are not that, but counsel should still keep the line clean.
- **AEA §151(c)–(d):** an invention useful in the production or utilization of special nuclear material or atomic energy must be reported to DOE within **180 days** of making it, *unless* it is in a US patent application filed in that time. The practical note already on file is: if those ideas are kept, file a **separate** reactor provisional within that window (the earlier write-up used about mid-May 2027 for the mid-November 2026 conceptions), or have counsel file the DOE report. **Do not put them in the chip application** (atomic-energy applications are referred to DOE; a combined filing could drag the chip into that review).
- **Invention Secrecy Act** (35 U.S.C. 181): atomic-energy applications are referred to DOE; a secrecy order, if one issued, would bar publication and foreign filing.
- **10 CFR Part 810:** sharing certain reactor technology (components in or attached to the vessel, equipment that controls core power, primary coolant) with foreign persons or countries can require authorization. The existing note is: no reactor technical details to foreign nationals, foreign companies, or foreign filings without counsel. Balance-of-plant items are treated in that write-up as mostly outside the core of 810.2(b)(5) — counsel classifies, not this readout.

The chip application still has ordinary **export-control** caveats for advanced chips, photonics, military use, and deemed export of US-only process know-how (`MARKET-MAP.md` §7). That is a classification question, not a completed filing review.

**Micro-entity certification — facts to confirm with counsel** (37 CFR 1.29), before any micro fee is paid. This readout does **not** state the income or the prior-application count.

- The owner must first qualify as a small entity.
- Neither the owner nor any other applicant, inventor, or owner may have had a gross income over the USPTO’s **current** micro-entity limit in the preceding calendar year (the limit is three times median household income and is adjusted from time to time; counsel should use the figure in force on the filing date).
- The owner must not have been named as an inventor on more than four previously filed US applications, with the usual exclusions (for example certain employer-owned applications) that counsel will apply.
- The owner must not have assigned, granted, conveyed, or licensed the invention — or be under an obligation to do so — to a party that exceeds the income limit.
- Licensing or assigning to a large company can **change** the status. Counsel should re-check before each fee, not only the first one.

Forming an LLC, and assigning the invention to it, is a related counsel question (already in the monetization memo). It is not done in this pass.

---

## 7. Questions for the volunteer lawyer, and a short cheat sheet for counsel's intake

counsel is **intake**, not the lawyer. The cheat sheet is so she can open the matter cleanly and pass the right questions on. No one is asking her to give legal advice in this note, and no one is contacting her from this pass.

### 7.1 Questions for the volunteer lawyer

1. After a professional prior-art search (including USPTO PPUBS, which this environment could not query), are the four core combination hooks still distinguishable, and where should the claims be narrowed?
2. Is the as-filed specification complete enough (especially the §25 fallback table, §31 embodiments, face-pairing limits, and width families) to support this draft under 35 U.S.C. 112?
3. What should be done with enablement edges — claims 35 and 56 — and with the unproven ceilings (two-phase cooling, 64-colour rings, towers on a processor)?
4. How should the G2 width floor be elected (floorless independent, 2,048 ladder, 2,000 / under-2,048 ladder, or some combination)?
5. Given 14 independents, what restriction and divisional plan is realistic, and which fee option in §2 (full set, recast 3/20, middle, or provisional-first at $65) fits the “few filings / strongest broadest” tension?
6. Inventorship: walk the flag list in §4 and the analysis-suggested 95–105 °C *goal* versus the mechanisms.
7. Which manufacturing method ideas (claims 96–100) should be patented at teaching level, and which should stay trade secret?
8. Micro-entity certification on the facts in §6; LLC and assignment before filing, or after; effect of a later licence on that status.
9. US-only first versus a PCT within 12 months, and who would pay.
10. Export-control review for a later military field, and a clean wall between this application and any separate nuclear filing (AEA §151, Part 810, secrecy-order risk).
11. Prosecution through examination: likely office actions, continuation practice so a child stays pending, and a realistic budget beyond USPTO fees (attorney time, draftsperson, search).
12. Outreach and licensing: no contact before a filing; NDA form; unsolicited-idea portals to avoid; whether the clinic or volunteer program will help with licences or only with the application.
13. Public-disclosure review: confirm the chip work has not been disclosed; advise on the US one-year grace period versus foreign novelty.

### 7.2 Short cheat sheet for counsel's intake

**What this matter is.** A draft US utility (or provisional-then-utility) on an optical-memory stack and package: HoldGate, latch-driven laser gating, latch-activity predictive control, TwinPath, a memory tower and computing package, plus teaching-level manufacturing methods. Formal drawings are a 30-sheet filing-prep set, still to be polished to 37 CFR 1.84 by a draftsperson. Nuclear / reactor ideas are **out of this filing** and, if kept, need a separate process.

**What required from the program.** Counsel review and filing help on this one application; a professional prior-art search; help deciding fees, inventorship flags, and the width floor; a continuation plan; NDA / trade-secret papers; later, licensing help if the program can offer it. required as few filings and fees as possible, and the strongest reasonably supported claims. No filing or outreach is authorized.

**Duration, if accepted.** Through preparation and, if the owner proceeds, through examination of the first application (office actions, possible restriction, a continuation or divisional plan). Issue and maintenance, foreign filings, and licence negotiations may run longer than a single clinic year; intake should say honestly what the program can cover and what would need a later lawyer.

**Later costs the owner should hear about up front.** USPTO micro-entity figures already verified: provisional $65; electronic utility $400 plus excess-claim fees if the full draft is used (about $4,520–$4,880 extra); issue $258; maintenance $430 / $808 / $1,656. Draftsperson typical cited range about $2,550–$4,500 for this set (not a quote). Attorney time if it is not fully pro bono. Divisionals after a restriction. Optional PCT / foreign fees within 12 months. Lab and prototype costs are unmodelled and are planned, if at all, as partner-funded after a filing. **No money has been spent, and no fee has been authorized.**

**NDAs and trade secrets.** Recipes, tool settings, bin maps, supplier lists, and production measurements stay out of the patent. required those licensed only under NDA, never published. Intake should flag that papers need to be drafted, and that nothing should be sent out unsigned or before a filing.

**Licensing help.** The commercial posture (not a signed decision) is to license the core IP first, not start a factory, and to sell hardware only through a partner. The owner will need advice on non-exclusive field licences, a possible time-limited exclusive for a demo partner, and what the program can and cannot do on the business side.

**How disability may be affected (flag, not an answer).** A pending disability claim is already noted in the private licensing notes. Money from a sale, an assignment, or an exclusive licence can affect a pending claim or later benefits. **This readout is not benefits advice.** Intake should flag the issue for the lawyer, and project should ask **David Shore**, and SSA if needed, **before any sale or exclusive-licence money**, just as those notes already say. Do not treat a filing, by itself, as a benefits event; the questions usually arise when money or ownership moves. The owner should not be asked to put medical details into a patent file.

**What not to do at intake.** Do not file, do not publish, do not email the idea to companies, do not combine the nuclear notes into this application, and do not treat this readout or the claim draft as a finished, filing-ready product until the volunteer lawyer says it is.

---

## 8. Bottom line

The gate the owner set before counsel — claims drafted, plus an honest account of coverage, workarounds, and the loose ends from before — is **met on the box**. After the 9:18 AM “Wait until I make the decisions first,” **counsel booking stays paused.** It is **not** reasonable to treat the invention as already protected, or to file, or to start outreach.

Decisions now recorded (9:28 AM), with write-up in `DECISIONS-ROUND-2026-11-17.md`: 1,080-bit *dependent* range (claim 13 still floorless so modelled 1,024-bit parts stay covered); US first, with the 12-month PCT / Paris window, ideally buyer-paid; all exclusive and non-exclusive licence options listed, trade secrets only under NDA; fee-path improvement (P0 $65 full-disclosure provisional, Track One, licensee-funded staging) listed but **not chosen**; manufacturing patent-vs-secret given as options, not a pick. Formal 1.84 drawings are not reliably free through pro bono (legal fees can be; drawing fees typically are not). Beating 4.5–5% as a running semiconductor rate is ambitious; structures that can aim above it are listed, not promised.

What still remains, before any filing: a professional prior-art search; counsel’s pass on the claim text and specification gaps; the answers to the (c) inventorship problems if required those areas to be the; a choice among the fee paths and the manufacturing options; confirmation that the chip work has not been disclosed; micro-entity facts checked; and formal drawings (or a decision to file a provisional with the current filing-prep set). Keep the nuclear work on its own clock, if the owner keeps it at all. Stay quiet in public until something is on file. No one is contacted in this pass.

---

## Files

- This readout: `fresh-sim-2026-11-16/COVERED-ENOUGH-READOUT.md`
- 9:28 AM decisions: `DECISIONS-ROUND-2026-11-17.md`, `WIDTH-1080-EMBODIMENT.md`
- Claims: `claims/CLAIMS-DRAFT-v1.md`, `claims/CLAIMS-NOTES.md`
- Support already on the box: `FRESH-SIM-REPORT.md`, `BULLETPROOF-AUDIT.md`, `LAB-PROOF-LIST.md`, `TRADE-SECRET-vs-PATENT.md`, `FINANCIALS.md`, `MARKET-MAP.md`, `drawings/DRAWINGS-INDEX.md`, `searches/PRIOR-ART-AND-TM-2026-11-16.md`, `reactor-and-portfolio/REACTOR-CONCEPTS.md` (nuclear flags only), `../IDEA-PRISM-OPTICAL-STACK.md`
