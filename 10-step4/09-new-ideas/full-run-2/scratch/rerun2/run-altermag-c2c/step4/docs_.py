import json,sys,re
sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/scratch/rerun2/run-altermag-c2c-/step4'); import sims_t3726u as SM
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY'); import simlib as L
O='/workspace/legal/09-new-ideas/full-run-/scratch/rerun2/run-altermag-c2c-/'
R=json.load(open(O+'step4/COMBINE--RESULTS.json')); A=json.load(open(O+'step4/AUDIT-.json'))
sims={n:getattr(SM,n) for n in dir(SM) if n.endswith('_') and callable(getattr(SM,n))}
su=L.gpu_superunit_t3226u; sims_used_reg={'gpu_superunit_ (registered, reused)':su}
json.dump({k:{kk:vv for kk,vv in v.items if kk!='materials'} for k,v in {**sims,**sims_used_reg}.items},open(O+'step4/SIM-RESULTS-.json','w'),indent=1,default=str)
def wmb(r): return f"{r['worst']} / {r['mid']} / {r['best']}"
START=open(O+'scratch/start-time.txt').read.strip
HDR="CONFIDENTIAL. the project, sole inventor. Private work notes. Not filed, not sent, not paid, not published. Not a legal opinion. Sims are pointers, not proof: every figure is model-only and needs bench.\n"
fam=[
('Memory / stores / HBM-type towers (#7, #9, #26, #86, #126, towers)','HAMMEM1','am_bit_crosstalk_','am_write_time_','am_read_margin_'),
('Logic / idle hold (#125 idle-on, #33 clock)','HAMLOGIC1','am_nonvolatile_idle_',None,None),
('Syldrun hardware control / event recorder S5 (–)','HAMSYL1','am_field_robust_','am_syldrun_learn_',None),
('Sensors (energy door, #287 H-energy accounting, motors, MHD, spiders)','HAMSENSE1','am_field_robust_',None,None),
('Interconnect: altermagnet THz link inside #266 RACKLINK','HAMLINK1','am_thz_link_',None,None),
('Quantum / qubit (SEED-B trapped ion #341)','HAMQUBIT1','am_stray_qubit_',None,None),
('Energy converters / recapture (#119 rule)','HAMCONV1','am_ane_harvest_',None,None),
('Magnets, motors, maglev, MHD, shields (#23, #24, #25, #161, #172, #244–#246)','HAMMOTOR1 / HAMSHIELD1','am_motor_shield_',None,None),
('Materials (public altermagnet families)','HAMMAT1','am_material_temp_',None,None),
('CUDA W2 memory waits (sim only, ON HOLD)','HAMCUDA1','am_cache_capacity_W2_',None,None),
]
def famrows:
    out=[]
    for name,k,a,b,c in fam:
        for s in (a,b,c):
            if not s: continue
            r=sims[s]; out.append(f"| {name} | {k} | `{s}` | {wmb(r)} | {r['unit']} | {r['verdict']} |"); name='↳'; k=''
    return '\n'.join(out)
mat=sims['am_material_temp_']
mtab='\n'.join(f"| {m} | {v['kind']} | {v['TN_K'] if v['TN_K'] else 'not verified here'} | {v['status']} | {mat['table'][m]['358 K (85 C chip)']} | {mat['table'][m]['4 K (qubit cryo)']} | {v['src']} |" for m,v in SM.AM_MATERIALS.items)
lat=sims['unified_package_latency_W1_']; yld=sims['unified_die_yield_']; heat=sims['unified_package_heat_']
res=f"""# RESULTS : altermagnetism on all the stuff + chip-to-chip / one whole unit (full private step-4 run)

{HDR}
Run started {START} (America/Los_Angeles). The words – logged verbatim first, with a backup made beforehand.

## 0. The ask (verbatim)
- : "?"
-  (): "."

## 1. How much combining you already did (plain answer)
**You did combine a lot, but at the board, rack and package level, not as one single chip.**

What you already combined (on record; the  coverage check finds #265 / #266 in PPA-16, the superlink in PPA-18, #249 in PPA-FS-E, #153 in PPA-FS-G and #170 / #173 in PPA-19. Filing status of #11 itself was not re-checked in this run):
- **#11 base / interposer / package board** that the HBM and GPU sit on: "[logB-4142]" (13 Nov, IDEA log). You asked "?" (#0487, ), then "Yes all 4 including rack" (#0491, ).
- **#265 SUPERUNIT**: "." (, ). Plus "" ().
- **#266 RACKLINK**: "" (, ); "" (, ).
- **#286 H-tree superlink** (–), **#249 straight-through to the rack** (), **#153 container-as-rack** (, Nov 21), and **#170–#173 hex / capsule HBM stacks with cooling channels** (from : "", ).
- **Your CPU core** #36 ("I did a cpu already I thought...", Nov 17) and #214 (that core in SerDes/DAC/ADC).

What you only partly combined:
- **A whole GPU of your own** is staged work, not a finished design (SEED-A run ). You asked "?" (, ).
- **One single unit on the rack** was asked and simmed, but not designed: "" (, ). Also: "." (, ). The  sim said it saves 88.9 / 93.5 / 97.8 % of the inter-chip data-movement energy. That is not total power, and it is model-only. The plain "one package with CPU + GPU + HBM" idea itself screened as **anticipated** (public AMD MI300A), so your edge there is your path, tower and cooling mix (combination-only).

What you have not combined:
- **HBM + GPU + CPU + cores merged into one die or one 3D-bonded stack.** No such design exists in your record, and no FLOPS figure exists.
- **Qubits inside the same unit.** They need vacuum or cold, so you kept a separate warm + cold rack (SEED-B, B7).

## 2. New public input (verified this run, marked PUBLIC)
- **Altermagnetism (PUBLIC):** the X post (Nov 30, 2026) points to the SLAC-led paper "Chiral altermagnon in MnTe", *Science* 394:541, published **Oct 29, 2026** (doi 10.1126/science.adv3196; arXiv 2501.17380). The team used left- and right-circular polarized X-rays (CD-RIXS) at ESRF ID32. Public properties: zero net magnetization, no stray field, spin-split bands, and THz-range spin dynamics. In MnTe the magnon sits near 32–35 meV, which works out to {sims['am_write_time_']['mnte_magnon_THz']} THz, and T_N is about 307–310 K. The paper shows a material property, **not a device**.
- **Altermagnet families (PUBLIC):** see section 5. RuO2 is contested.
- **nvdriver / consumer GPU PCIe P2P (PUBLIC, prior art only, not installed):** github.com/QuixiAI/nvdriver. It is software that unlocks direct links between separate cards. It does not make one whole unit.

## 3. Where altermagnetism helps (every family, worst / mid / best; all model-only, needs bench)
| Family | Knob | Sim | Worst / mid / best | Unit | Verdict |
|---|---|---|---|---|---|
{famrows}

**Plain read:** altermagnetism helps most in **(1) Syldrun's tamper-resistant record and state**, **(2) field-robust sensors**, **(3) a hybrid hold layer in your stores**, and **(4) a power-off idle mode**. It does **not** help motors, maglev, MHD, shields, power harvesting, or chip-to-chip links today. Its wins are mostly placement and robustness, not raw speed.

## 4. Chip-to-chip and the one whole unit vs your current design
| Question | Result (worst / mid / best) | What it means |
|---|---|---|
| Decode speed if chip-to-chip messages stay inside one unit (W1, sim only, CUDA on hold) | **{wmb(lat)}** {lat['unit']} | {lat['verdict']} |
| Data-movement energy, one superunit (registered  sim, reused) | **{wmb(su)}** % | inter-chip share only, not total power |
| One single die vs chiplets in one package | **{wmb(yld)}** {yld['unit']} | {yld['verdict']} |
| Cooling needed at the package skin | **{wmb(heat)}** W/m²K | {heat['verdict']} |
| Altermagnet THz link vs your optical links | **{wmb(sims['am_thz_link_'])}** pJ/bit | {sims['am_thz_link_']['verdict']} |

**Result vs your current design:** your SUPERUNIT / RACKLINK / H-tree already get most of the energy win. The new lever is **latency**: keeping more GPU-to-GPU messages inside one package gives about 1.04x / 1.17x / 1.50x decode in the model, on top of path D. The "one whole thing" has to be **one package or one 3D stack, not one die**. A single die would be over the reticle limit, DRAM cannot share a logic die, and a monolithic die costs 1.9–33x more per good unit. Altermagnets add a stray-field-free nonvolatile layer that can sit right on the logic. That is a P-tier extra, not the main chip-to-chip gain.

**Modes (C < M < P; lesser versions kept):**
- **C:** board-level SUPERUNIT (#265) with RACKLINK short optical/radio links (#266), as filed.
- **M:** one package. Your #11 base / interposer, with your CPU-core chiplet (#36/#214), GPU chiplets, and towers/HBM next to them. Your path, tower, and cooling mix is the edge, because plain one-package is public art. Optional M extra: a hybrid altermagnet-pinned hold layer.
- **P:** 3D memory-on-logic stack with your interleaved cooling channels (#171) between layers, TwinPath/HoldGate optical global routes, an altermagnet nonvolatile layer (CrSb-class, needs bench), and Syldrun mode control. Wafer-scale with spare tiles is the P-only extreme.
- **Placement:** altermagnet layer on the hot logic side only if CrSb-class. MnTe only on the cooled side or next to the qubit rack. Qubits stay in their own warm + cold rack.
- **Specs the sims allow:** chiplets about 1–2 cm² each; cooling h of 3,500 to 12,500 W/m²K (direct liquid, two-phase, or your channels); altermagnet layer T_N at least about 2x operating temperature. **No FLOPS, TB/s, or capacity figure is given, because there is no block design yet.**

## 5. New material candidates (public families only; needs bench)
| Material | Kind | T_N (K) | Status | Order fraction at 85 °C chip | at 4 K | Source |
|---|---|---|---|---|---|---|
{mtab}

Rank for your use: **CrSb first** (hot chips, hot space side, nuclear instruments), **MnTe** for the cooled side and next to qubits, **Mn5Si3** cryo only, **KV2Se2O** once its T_N is verified, and **RuO2 last** (contested). New combos with your own mats (the diamond, liquid metal, layered making) are needs_bench and get no invented properties. Recipes, if any, stay trade secret (sealed).

## 6. Other honest corrections
- MnTe's T_N of about 307 K is about 34 °C, so **MnTe loses its order on any hot GPU**.
- "No stray field" barely helps density at today's ~20 nm bits (1.0x). It only reaches about 1.46x at 10 nm bits with a tight budget.
- Altermagnet material dynamics are about 30–290x faster than FM in these cases, but **wires and drivers cap the real write at 1–4x**.
- Pure altermagnet readout is the weak spot today (0.005–0.2x of FM MRAM read margin). Hybrid mode fixes it.
- Stray fields at a trapped-ion qubit from a memory array are already tiny (at most about 56 nT at 1 mm, fully aligned), so the altermagnet gain there is small.
- Recapture: Nernst harvesting is 1e-7 to 6e-4 of a thermoelectric. It is kept as a sensor or trickle only, losses count, and it is never over-unity.
- KV2Se2O TMR figures (4.6e7 %, 1e12 %) are ideal DFT calculations and are **not** used as device values.

## 7. Combine
- Items: **{R['n_items']}**. That covers all 377 inventions-master rows, §2 materials, the MS register, all registered knobs and picks, HSYLCTL1, trade-secret and nuclear pointers, {R['n_words_items']} post-master words items (–, which includes the S1–S9 security words), 17 new  knobs, and 5 PUBLIC items.
- Pairs: **{R['pairs_total']:,}**, all scored both ways, **0 skipped**. Every item was scored against every new knob ({R['all_items_scored_vs_new']}/{R['n_items']}).
- Hub-fair scorer ( fix) applied: top-10 concentration **{R['top10_concentration']}** (old scorer {R['S_OLD_vs_new_top10conc']}); the top hub is {R['top_hubs'][0][0]} at {R['top_hubs'][0][1]} of top-10 lists, under the 40% flag.
- Tag-scorer partners are pointers only. The meaning-based family map for every row is in INCLUSION-MATRIX.md (appendix A).

## 8. Sensitive tracks
Trade secrets, nuclear (small-unit only) and military/defensive were run **sealed**, conceptual and defensive only, in `sealed/SENSITIVE-TRACKS--SEALED.md`. No weapon designs and no invented numbers.

## 9. Still open / needs bench
1. CrSb film readout at 25 / 85 / 105 °C.
2. A field-robustness bench (magnet vs FM MRAM).
3. Hybrid altermagnet-pinned MTJ read margin.
4. A one-whole-unit thermal mock-up.
5. KV2Se2O T_N verification.
6. Radiation tolerance of altermagnets (unknown).
7. Prior-art phase: MI300A / NVLink-C2C / UCIe / hybrid bonding, altermagnet MTJ patents, nvdriver.
8. A real GPU block design before any FLOPS figure.
CUDA W-list stays on hold. Only sims were run.

optional suggestions are only in `sealed/OPTIONAL-IMPLEMENTATIONS--SEALED.md` (10 numbered choices). No cards are needed: there is no real decision blocking this run.
"""
open(O+'RESULTS-.md','w').write(res)
safe=f"""# SAFE SUMMARY  (plain)

Private. Not filed, sent, or published. Everything here is model-only and needs bench tests.

- **What you already combined:** you combined the base/interposer the HBM and GPU sit on (#11), the SUPERUNIT (#265), the RACKLINK (#266), the H-tree superlink (#286), the straight-through rack connection (#249) and container-as-rack (#153). These are at the board, rack and package level, and most of them are in your filed specs.
- **Partly combined:** your own GPU is still staged work, and the "single unit on the rack" was simmed but not designed.
- **Not combined:** HBM, GPU, CPU and cores merged into one die or one 3D stack. Qubits stay in their own rack.
- **Altermagnetism helps most:** Syldrun's tamper-resistant records, field-robust sensors, a hybrid hold layer in your stores, and a power-off idle mode.
- **It doesn't help:** motors, maglev, shields, power harvesting, or chip-to-chip links today.
- **Chip-to-chip:** the big new lever is keeping messages inside one package. The model gives about 1.04x / 1.17x / 1.50x decode speed. That has to be one package or one 3D stack, not one die (a single die costs 1.9–33x more per good unit and can't hold DRAM). It needs strong cooling: 3,500–12,500 W/m²K.
- **New materials:** CrSb leads (survives hot chips). MnTe only works on the cold side (it loses order above about 34 °C). Mn5Si3 is cryo only. KV2Se2O needs a check. RuO2 is contested.
- **Sensitive tracks:** trade secrets, nuclear (small-unit only) and military were run sealed, conceptual and defensive only.
"""
open(O+'SAFE-SUMMARY.md','w').write(safe)
