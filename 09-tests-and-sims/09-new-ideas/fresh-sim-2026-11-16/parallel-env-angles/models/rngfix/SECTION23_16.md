# 23.16 Placement: towers on top of the GPU vs around it (engineering estimate)

*Implementation options, not the conception. Patch-only text for a later PDF update. Script: `prism_placement.py`. Results: `prism_placement_results.json`. Chart: `fig18-placement-on-top-vs-around.png`. Checked with `prism_check.py` first: PASS, with the 3 known warnings.*

## Public inputs (each opened on 2026-11-16)
- **GPU:** NVIDIA Blackwell datasheet. Two reticle-limited dies, 8 HBM3E stacks, TDP up to 1,000 W (HGX B200) or 1,200 W (GB200). https://dam-cdn.nvd.orangelogic.com/AssetLink/y441155802qub41q118b2852i557jem5.pdf
- **Reticle size and 12-stack packages:** TSMC, reported by Tom's Hardware on 27 Apr 2026. A reticle is 26×33 mm (858 mm²). A 5.5-reticle CoWoS package with up to 12 HBM3E/HBM4 stacks is in mass production. https://www.tomshardware.com/tech-industry/semiconductors/tsmcs-details-next-gen-cowos-roadmap-over-14-reticle-packages-and-48x-leap-in-compute-power-expected-by-2029-massive-size-enables-24-hbm5e-stacks-and-additional-memory-bandwidth-jump
- **HBM4 footprint:** SK hynix at Hot Chips 2026, reported by ServeTheHome. The part is 12.8×11 mm with a 775 µm Z-height. https://www.servethehome.com/sk-hynix-hbm-packaging-at-hot-chips-2026/
- **DRAM temperature:** a JEDEC-standard DDR4 datasheet. Normal case range is 0–85 °C. The extended range is 85–95 °C and needs double refresh. https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/6465/D2516AN9EXGXN-TU.pdf
- **Competitors (already cited in §20.1):**
  - Samsung: HBM4E is 4 TB/s per stack; HBM4 is 3.3 TB/s.
  - Chip Log: 4× zHBM gives about 32 TB/s.

## Assumptions
- Each GPU die is about 800 mm², so 2 dies are about 1,600 mm².
- Average GPU flux is 0.625 W/mm² at 1,000 W and 0.75 W/mm² at 1,200 W.
- Hotspots are not modelled. This makes the on-top result look better than it really is.
- The Gen-2 GPU is set at 1,200–1,600 W. No public spec exists.
- The thermal model is the 1-D ladder from §§23.11–23.15: a 121 mm² column, 40 °C coolant, a DRAM limit of 85 °C, and the S3/S5/S6/P1 levers.
- **On top:** the GPU patch is added as a node under the tower's base die, and the bottom cold-plate lever now cools the GPU.
- **Fit on top:** 6 sites per die, 12 in total, with no keep-out. This is optimistic.

## Results
**On top of the GPU** (heat from the GPU soaks up into the DRAM):
- The highest GPU flux a tower can sit on at full load is 0.22–0.67 W/mm², depending on the model.
- The average flux of today's GPUs is 0.625–0.75 W/mm².
- **So 0 towers can go on top at full GPU power, for every model.** Only the P1 tiers come close: Gen-1 P-Std3 reaches 0.59 W/mm² and Gen-2 P-Premium reaches 0.67 W/mm².
- Putting a tower on top would only work over low-power areas of the GPU (SRAM or I/O) at 0.2–0.4 W/mm² or less. No public flux map exists to confirm this.
- This matches §22.3.

**Around the GPU** (limited by beachfront):
- 8 sites, as on B200-class GPUs, or 12 sites, as on TSMC's 5.5-reticle package.
- Each tower keeps its §23.14 margin of 15.5–28.8%.

| Gen | Model range | Package TB/s, 8 around | Package TB/s, 12 around | On-package heat, 8 around (GPU + towers, laser excluded) | Off-stack laser, 8 towers |
|---|---|---|---|---|---|
| Gen-1 | C-Std3 to P-Prem | 49.1–83.0 | 73.7–124.4 | 2,120–2,880 W (at 1,000 W GPU) | 573–838 W |
| Gen-2 | C-Std3 to P-Prem | 213–313 | 319–470 | 2,376–2,912 W (at 1,200 W GPU) | 2,442–3,231 W |

**Recommended mix: 0 on top + 8 around, or 12 around on a 5.5-reticle package.**
- With 8 around, every model beats 8× HBM4E (32 TB/s) and 4× zHBM (about 32 TB/s) by 1.5–2.6× in Gen-1 and 6.7–9.8× in Gen-2.
- A lower-power option for the same bandwidth:
  - 4 Gen-1 P-Premium towers give 41.5 TB/s, with 940 W of tower heat plus 419 W of laser.
  - 1 Gen-2 P-Premium tower gives 39.2 TB/s.

## Limits
- **Package power is the real limit.** With 8 towers, the package draws 2.1–2.9 kW, more than the 1.2 kW zHBM-class budget. Gating (§23.15) reduces this.
- HBM4E power per stack is not cited, so no like-for-like power comparison against HBM is made.
- This is a 1-D model, with no lateral spreading and no hotspots. Its results are directional only.
