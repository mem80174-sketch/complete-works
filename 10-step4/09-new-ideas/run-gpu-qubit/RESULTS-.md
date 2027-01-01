# RESULTS: super-combine step 4 on SEED-A (the GPU processor) + SEED-B (the qubit)

CONFIDENTIAL. the project, sole inventor. Private work notes. Not filed, not sent, not paid, not published. Not a legal opinion. A free screen is not a paid FTO search. Generated.

GO: "🏃‍♂️ 🏃‍♀️" (logged verbatim). Folded in: the answers - and additions. and were never relayed and are not invented.

## Headlines
1. **The run is complete.** 2025 items; 4,098,600 pairs, all scored, 0 skipped. 327/327 master rows are in. 2636 messages audited; the last is. 136 run knobs, 0 missing. **needs_sim = 0.** 513 registry sims, 0 errors. 119/119 tests pass.
2. **GPU (SEED-A):** a full own GPU is reachable only as staged work. It builds on the filed CPU core (#36/#214, PPA-17), the filed TwinPath + HoldGate (PPA-FS-A), the filed SUPERUNIT/RACKLINK/stripped path (#265/#266/#261, PPA-16/17), and the GPU-v5 towers. Power saved at the same work, from the GPU-v5 loop: **15.6 / 25.8 / 29.3 (% GPU power saved at same work (the GPU-v5 loop))**. **No FLOPS figure is given** because there is no design yet. The formula is peak = 2 × units × MAC/unit/cycle × clock.
3. **Qubit (SEED-B):** trapped ion first is a sound pick. It has the best public 2-qubit fidelity (99.99%, IonQ 2025), coherence on the scale of seconds, and needs **no mK fridge**. Error correction costs **1057 / 337 / 161 (physical qubits per logical qubit at 1e-12 logical error)**. Show-first stages S1-S3 (1, 2 and ~10 ions) can be built from public parts.
4. **Prior art:** nothing in SEED-A or SEED-B holds as a new standalone claim except the already-filed optical pieces (TwinPath + HoldGate) used inside GPU routes. Most of the rest is either combination-only on top of the filed pieces or anticipated (see table).
5. **Honest corrections from the sims:**
   - Raising pressure hurts an ion trap; only better vacuum helps.
   - Magnets do work (Penning traps), so "mags prob not an option" is not right.
   - "Electron on/off flip" is standard electron shelving readout.
   - "TwinLight" is not in the record; the nearest is TwinPath #8, and both are kept.
   - A9 radiator: real as a ~35-40 K pre-stage, but it cannot reach 4 K alone.
   - Self-feed: about 1-6% of host waste heat comes back as electricity. That is under 100%; there is no over-unity.
   - On-chip radio at 60 GHz is inside the broad microwave band, so it is kept selectable, not default.

## Calls
| Call | GPU | Qubit |
|---|---|---|
| HOLDS-CANDIDATE | A6: TwinPath + HoldGate in GPU global routes (the, PPA-FS-A priority Nov 23) | none standalone |
| COMBINATION-ONLY | A4 catch-net; A8 superunit extension of the #265/#266; A9 #261 super path; A10 ISA + compat | B3 CVD mats; B6 hollow-hexcomb package; B7 warm+cold rack; B8 A9 pre-stage; B9 self-feed; B10 HoldGate/TwinPath laser gating; B13 translucent mats |
| ANTICIPATED | A1 generic GPU/tensor; A2 shared-scale formats; A3 underflow predict; A6 optical NoC itself; A7 radio NoC; A8 one-package APU | B1 trapped ion; B3 erasure + cleaning; B4 shelving; B5 QEC; B6 layouts; B11 Paul/Penning; B12 photonic |
| OPEN | A5 towers (never searched); A11 predictive VR/cooling from latch activity | B3 CVD-grown trap surfaces from the mats |
| NO-GO | — | B2 raising pressure; B13 fluids/gels/pastes around ions |

Full element-by-element table with patent ids: `PRIOR-ART-CLAIM-SCREEN-.md`.

## Sims (worst / mid / best)
| Sim | Result | Knobs served |
|---|---|---|
| gpu_own_processor_ | 15.6 / 25.8 / 29.3 (% GPU power saved at same work (the GPU-v5 loop)) | HGPUOWN1, HGPUSM1, HGPUTENSOR1, HGPURASTER1, HGPUIMPROVE1, HGPUGFX1, HGPUCMP1, HGPUTIER1, HGPUFILE1, HGPUSECR1, HGPUMILRDY1 |
| gpu_number_format_ | 0.8841 / 0.4333 / 0.0 (share of values lost to underflow (wide spread case): FP8 plain / block-shared scale / block-shared + catch-net) | HGPUFMT1, HGPUOWNFMT1, HGPUFMTNET1 |
| gpu_memory_compare_ | 14.7 / 29.5 / 83.4 (% memory-path energy saved vs HBM2-class) | HGPUMEMCMP1, HGPUFAM1 |
| gpu_short_route_ | 11.1 / 10.0 / 7.5 (mm where optical beats copper) | HGPUELC1, HGPUOPT1, HGPUWAV1, HGPURADIO1, HGPUMW1 |
| gpu_superunit_ | 88.9 / 93.5 / 97.8 (% of data-movement energy saved (NOT % of total power; data movement is ~40-60% of GPU power per GPU-v5 sources)) | HGPUSUPERPATH1, HGPUSUPERUNIT1, HGPURACKREDUCE1, HGPUUNIT1, HGPURACK1, HGPUHOST1 |
| gpu_isa_path_ | 12 / 12 / 14 (hand score /20) | HGPUISA1, HGPUNAT1, HGPUCUDA1, HGPUSWCMB1, HGPUSWCHG1, HGPUEXCL1 |
| qubit_own_device_ | 1057 / 337 / 161 (physical per logical qubit at 1e-12 (QEC route)) | HQUBITOWN1 |
| qubit_modality_compare_ | 2000 / 10000 / 1000000 (coherence/gate-time ratio (ops before decoherence, order only; sorted across modalities)) | HQUBITBUILD1, HQUBITTRAP1, HQUBITPHOT1 |
| qubit_qec_overhead_ | 1057 / 337 / 161 (physical qubits per logical qubit at 1e-12 logical error) | HQUBITQEC1, HQUBITCVE1 |
| qubit_ion_vacuum_ | 27.6 / 2760.0 / 42300.0 (seconds between background-gas collisions) | HQUBITPRES1, HQUBITCVE1, HQUBITMAT1, HQUBITMED1 |
| qubit_array_layout_ | 5132 / 11547 / 32075 (trap sites on 100 mm2 (hex, by geometry only)) | HQUBITMOD1, HQUBITSWISS1, HQUBITHEX1, HQUBITRIDE1, HQUBITBOX1 |
| qubit_cold_stage_ | 7400 / 1217 / 450 (input W per W of heat lifted at 4 K) | HQUBITCOLD1, HQUBITWARM1, HQUBITTOG1, HQUBITA9R1 |
| qubit_selffeed_ | 0.94 / 2.94 / 5.83 (% of host waste heat turned back into electricity) | HQUBITSELFFEED1 |
| qubit_hold_trap_ | 1 / 2 / 4 (trap options workable today (count of 4)) | HQUBITHOLD1, HQUBITEFLIP1, HQUBITRO1 |
| qubit_show_scale_ | 1 / 2 / 10 (qubits in the show-first demo stage) | HQUBITSHOW1, HQUBITCIV1, HQUBITEFLIP1, HQUBITRO1 |
| gpu_qubit_cross_ | 116 / 2 / 38 (ordered pairs low/middle/viable) | HCROSS2, HSYLCTL1 |

Number formats, widest-spread case (fraction of values lost to underflow):

| Format | Lost |
|---|---|
| FP16 | 0.2695 |
| FP8-E5M2 | 0.6381 |
| FP8-E4M3 | 0.8841 |
| FP8 + one global scale | 0.9196 |
| block-shared, 8.25 b/value | 0.4333 |
| block + catch-net | 0 (at 24.282 b/value) |

One global scale cannot fix a 15-decade spread. Block-sharing (the "pack more into one space") is what helps.

## Assumptions and sources
Every sim states its sources and assumption ranges in its docstring (`STEP4-SIM-LIBRARY/simlib.py`,  block). Public anchors: IEEE 754; OCP OFP8 and MX v1.0; Dally 2018 wire energy; US 11,329,362; Gade 2018; AMD MI300A data sheet and ISCA 2024; IonQ 2025; PRX Quantum 4 020358; arXiv 1112.5419, 1901.03630; PRA 89 012318; NIST Penning. The figures come from GPU-v5.md (16 Nov).

## Combine notes
- top10_concentration = **0.294** (0.167). The rise comes from text overlap: INV275 (Syldrun bait layer) shares words like "syldrun", "software" and "control" with many new knobs. This is a scorer artifact, not a design link.
- Meaning-based anchors per knob are listed in `ANCHORS-.md` so the real pieces are tied in by name.
- Low-scored pairs are cycled back, not dropped: 403,190.

## Still open
1. Tower memory prior-art search (A5).
2. Predictive regulator/cooling from HoldGate activity (A11).
3. CVD-grown trap surfaces from the mats (B3).
4. Paid FTO on TwinPath + HoldGate in GPU routes (A6).
5. CUDA-compat legal question (A10).
6. A real GPU block design before any FLOPS number.
7. Trap fab partner for S4 (2D junction trap).
8. The batteries/fuel-densify seed is still queued for its own run.

## Kept selectable (all options)
Every option named in the answers stays selectable: one of each plus combos and hybrids; all three memory types; electrical, optical, waves and radio (microwaves parked); host one/some/all; separate units or one unit or super unit; graphics and compute; all tiers; native, CUDA-replacement or hybrid; Syldrun-in-all plus options; all qubit modalities; warm and cold; Swiss cheese, hexcomb and others; mats and media; civilian/domestic first.

Nothing was filed, sent, paid or published.
