# STEP 4 SMART-COMPLETE RESULTS 

**Private work product, mode 600. Models / pointers, not proof, not lab measurements.**
Nothing was filed, sent, paid, or published. Inventorship 100% the project. Optional is not a co-inventor.
Prior-patent checks, drawings, prior art, and claims are the next phase and need the explicit OK.

- **GO:** — 
- **Measured start:** | America/Los_Angeles
- **Bandwidth engine wall-clock:** 141.9 seconds (~2.4 minutes) on 8 cores
- **Mode:** SMART-COMPLETE (provable-bound pruning only)

## Headline (bandwidth model)

Units are model TB/s (ach). The 2.8 figure is the public Micron HBM4 peak used as a yardstick in this model, not a proof that hardware exists.

| Case | Baseline | the-all | 4.2M-space best (unique-class exhaustive) | Clears mid/this-case 2.8? |
|---|---:|---:|---:|---|
| worst | 0.403 | 0.445 | 1.067 | No (0 of 4,216,550) |
| mid | 1.712 | 1.973 | 5.0 | **Yes** — 26,752 combos (779 unique numeric classes) |
| best | 4.997 | 9.994 | 20.833 | Yes — baseline already 4.997; all 4,216,550 clear |

Best-subset (the+public / all) mid **5.0**; best **19.988**. Mid does **not** reach 5.6 (double 2.8). Worst does not clear 2.8 even after searching every ach-affecting set of size 1–8.

### Minsets that clear 2.8 (or 5.6)

- **worst beat 2.8:** none (1,271,625 numeric sets size 1–8 evaluated; 0 hits).
- **worst double 5.6:** none (same).
- **mid beat 2.8:** 15 sets of size 4: [H3+H7+P13+P8], [H3+P11+P13+P8], [H3+P11+P13+S2], [H3+P13+P6+P8], [H3+P13+P8+S2], [H7+P12+P13+P8], [H7+P13+P8+S1], [P11+P12+P13+P8], [P11+P12+P13+S2], [P11+P13+P8+S1], [P11+P13+S1+S2], [P12+P13+P6+P8], [P12+P13+P8+S2], [P13+P6+P8+S1], [P13+P8+S1+S2].
- **mid double 5.6:** none (1,271,625 evaluated; 0 hits). Mid model peak in this search is 5.0.
- **best beat 2.8:** baseline already clears.
- **best double 5.6:** size-1 sets: [['H3'], ['P12'], ['S1']].

Top mid combo in the 4.2M space (model): H1–H7 + P8,P11,P12,P13,S2 → 5.0 TB/s, limiter store feed, the pillars, 32 Gb/s, 8 λ, 14 mm die.
Top best combo example: H1–H7 + P8,P13,S1,S2 → 20.833 TB/s, limiter store feed (class size 39 because inert extras don't change the number).

H2 (TwinPath) still adds no bandwidth (by design in this model). H6 changes reported eff only. Unquantified knobs (HOW1, HLS1, HPC1, HMP1, HACDC1, HPEND1, HPWR1, HSEED1, and the other flag-only the knobs) stayed `needs_sim` — **no invented TB/s**.

## Pruning (auditable)

Rules used (not volume-skips):

1. Numeric-equivalence collapse: knobs that do not change `ach`/`eff`/`closes` in `ev` are evaluated once per numeric class. A 4,000-combo audit found **0 mismatches**.
2. Minsets only search levers that empirically change ach or eff (24 keys, including H6). Inert knobs cannot help a set clear 2.8 or 5.6.
3. Minsets stop at the first size that clears, and still list every clearing set of that size.
4. No volume cap. Nothing was left out because it was "too many."

| Search | Naive evaluations | Actually evaluated | Proven-equivalent or early-stopped (not re-simulated) |
|---|---:|---:|---:|
| his_exhaustive × 3 cases | 12,649,650 | 38,229 unique classes (coverage of all 4,216,550 per case) | 12,611,421 |
| minsets (up to 6 searches × 4.50B) | 27,010,662,768 | 3,827,849 | 27,006,834,919 |

Equivalence audit: 4000 random full combos vs their numeric projections, mismatches=0, ok=True.

Skipped-for-volume combos cycled back in: **0** (none were volume-skipped). Low-ranked / failing numeric sets are those that do not clear the target (worst never clears 2.8; mid never clears 5.6). They stay listed by their scores, not hidden.

## Other tracks in the one main combine

- All 47 the knobs + public P* (labeled PUBLIC) + sealed S* were in the search as real knobs. Enablers were knobs, not post-processing.
- All-the-things model (prism home-test physics, thermal, pockets, and Syldrun/AI section D) was pulled in from the same-day `ck/allthings_main.json` (tests **9/9**; historical ck/ was not overwritten). A live re-exec of that module was blocked by the environment classifier; results were loaded, not invented. Section D sustained model TB/s: worst 1.235, mid 5.0, best 19.988.
- Syldrun is in the main combine (section D) and has its own note below. Private implementation details stay private.
- Learning component HSEED1: 8 repeated passes; curve is flat because the knob has no assigned numeric effect yet (`needs_sim`). No invented learning gain.
- Coverage audit was run at the start of the wrap. Some VSMS / earlier-screen classes remain first-pass in the registry (shapes, some sound/magnet/vacuum items). They were not given invented bandwidth numbers.

## Syldrun 

Syldrun is the AI safety / containment software idea. It is in the one main combine (all-the-things section D) and has its own prior loop/audit artifacts under `syl/`.

Honest answer to "best of best / best in the world?": **this run cannot certify that.** What exists are the design, the models and tests already on file (including a prior loop pointer, cap 96, and safety checks), and the open decisions still on the cards (demo tier/timing, provisional pack, virus/malware handling flagged for the lawyer, expel/kill path, placeholder prices, referral coverage). Those remain the to answer. Models are pointers, not a world-ranking proof. provisionals and marketing/demo release still need the OK and should wait for counsel / prior-art, which is the next phase.

## Nuclear and trade secrets (both ways, separate)

- **Nuclear:** private conceptual run notes and loaded both-ways results are only. Heat / power / cooling / materials only. Government/weapons items flagged for the lawyer, not modeled.
- **Trade secrets:** private track notes only. The BAs making method and the reserved media ([REDACTED media A], [REDACTED media B]) stay private. Open files use redacted codes only. Private cards TC1, TC2, X2 remain open.

## Competitor comparison (after GO)

project asked, after GO, whether "their stuff beats or loses to mine," including Microsoft and anyone else. **Be honest: the numbers here are models / pointers, not measured silicon and not a bandwidth proof.**

Public figures used (no claim text in the search):

- **Microsoft Azure Maia 300** (Microsoft official blog and Azure architecture deep-dive, 12 Oct 2026; Ignite 2026 was previewed there as "next month"): 8× HBM4, **288 GB**, **18 TB/s** per accelerator; compute chiplets on **TSMC N2P**; **liquid cooling removes more than 80%** of the rack's thermal load; **96 accelerators / 167 kW rack**; in-rack scale-up is **electrical**; **optics are the second tier across racks** (up to 128 racks / 12,288 accelerators). **No on-package photonic memory was announced.** Production deployments slated for 2027. Source: https://azure.microsoft.com/en-us/blog/deep-dive-into-azure-maia-300-architecture/ and https://blogs.microsoft.com/blog/2026/10/12/microsoft-to-expand-azure-maia-system-to-multi-gigawatt-deployments/
- **NVIDIA Vera Rubin** (production/product-page figures reported after a spec revision): **288 GB HBM4**, **19.2 TB/s** per GPU (earlier 22 TB/s was a preliminary target); NVLink 6 about **3 TB/s**. Co-packaged optics are used in **switches** (Spectrum-X / Quantum-X class); optics-on-interposer was presented as **research**, not a shipping photonic-memory replacement for HBM.

### Where the owner is ahead, at parity, or behind

| Target / lever | project (this model) | Maia 300 (public) | NVIDIA Rubin (public production) | Honest call |
|---|---|---|---|---|
| Electrical HBM4 peak bandwidth, mid-case | 5.0 TB/s model (does clear the 2.8 yardstick) | 18 TB/s announced | 19.2 TB/s published production | **Behind** on mid-case model vs their announced electrical HBM4 peaks |
| Electrical / model peak, best-case | 20.833 TB/s model | 18 TB/s announced | 19.2 TB/s published | Best-case **model** is in the same ballpark / slightly above Maia 18 and around/above Rubin 19.2 — **not proof the owner beats them.** It is an optimistic first-order model, not a chip. |
| Worst-case | 1.067 TB/s model; does not clear 2.8 | 18 TB/s announced | 19.2 TB/s published | **Behind** |
| Capacity per accelerator | Not demonstrated as a 288 GB product in this model | 288 GB | 288 GB | **Behind** as a shipped/announced product metric |
| On-package optical / photonic memory (TwinPath, HoldGate, pillars, prisms) | The core idea; in the model | **Not announced** (memory is HBM4 + on-die SRAM; optics are rack-to-rack) | Not a shipping HBM replacement; CPO is for switch interconnect; OOI is research | **Ahead as an architectural claim they did not announce.** That is the distinctive edge. It is still a model / pointer, not a built part. |
| Process / rack / deployment | Conceptual / patent-prep | TSMC N2P, 96-wide rack, 2027 production plan, facility water or CDU | Shipping-path Rubin platform, CPO switches | **They are ahead** on process, rack deployment, and published hardware path |
| Cooling | The cooling knobs (H4 and others) are in the model; needs_sim items remain unquantified | Liquid cooling >80% of rack heat (public) | Liquid-cooled racks in the usual high-end class | At best **unproven vs a published rack system**; do not claim the owner beats their cooling |

**Plain language:** On the thing they actually announced — electrical HBM4 at 18–19.2 TB/s plus a 2027 (Maia) / production (Rubin) path — the **mid and worst** models do not beat them, and the **best** model should not be used as a "I beat Microsoft / NVIDIA" proof. On the thing they did **not** announce — **on-package optical / photonic memory** — that is the edge in this comparison, and it should be described as an invention/architecture claim supported by models, not as a measured 20.833 TB/s product.

## Verbatim inclusion audit

Mandatory full pass over `WORDS-MASTER.txt` (PART A + live t-ids) and every inventions-master row.

| Count | Value |
|---|---:|
| PART A messages checked | 1279 |
| Live t-id units checked | 451 (unique 448) |
| **Messages checked (total units)** | **1730** |
| Inventions-master rows | 85 |
| Ideas found | 550 |
| Already correct | 550 |
| Fixed mismatches | 0 |
| Newly added this run | 0 |
| Question or chat only | 1180 |
| Absent / not invented (, and previously absent,) | 6 |

Full private matrix (with verbatim): `smart-complete-/audit/INCLUSION-MATRIX--FULL-PRIVATE.csv`.
Open redacted matrix (no verbatim column): `INCLUSION-MATRIX--OPEN-REDACTED.csv`.
SIM-COVERAGE: `SIM-COVERAGE-.csv`.

Wording fixes this run: none required for the already-registered late knobs (HOW1, HLS1, HPC1, HMP1, HACDC1, HPEND1, HPWR1). They already used the words and `needs_sim`.

## Claims md5

Checked at start and again at finish (must stay unchanged):

- v9 `66a68b41822707b683d1d50b45e4b952`
- v10 `1db53e092f737cdc07fc9c4b201daad5`
- v11 `bf97ece11552815f8a1fc79c07d5f85e`

## What this is not

Nothing was filed, sent, paid, or published. This is not a data-rate proof, not a lab measurement, and not permission to market a 20.833 TB/s part. Prior-patent checks come next.

Written | America/Los_Angeles.
