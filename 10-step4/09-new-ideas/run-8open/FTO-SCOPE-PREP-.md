# Paid-FTO SCOPE prep (NOT ordered) — TwinPath + HoldGate inside GPU routes (item 4)

For counsel, Dec 7. A free screen is not a paid FTO. Nothing ordered, paid or sent.

**Product to clear:** a GPU or accelerator die/package where on-chip and short-reach links use:
- (a) the TwinPath (#8): a value-dependent path, where the bit or frequency picks a short or long optical/electrical path;
- (b) the HoldGate (#9): a hold-until-change latch that keeps a lane static until its data changes;
- (c) optionally, HoldGate state signals passed to the voltage regulator (item 2);
- (d) optionally, a wavelength-per-layer memory tower.

**Priority the owner already holds:** PPA-FS-A 64/205,038 (Nov 23, 2026), claims incl. 7 and 12; PPA-17 ¶0038; PPA-14 64/205,094 (software).

**Claim elements to search (for the searcher):**
1. On-chip optical network between GPU cores and memory with WDM;
2. Path selection based on data value or bit frequency;
3. Hold or latch of an optical/electrical lane until a data change; energy gating;
4. Activity-signal-driven VR or cooling control;
5. Stacked-memory optical vias with a distinct wavelength per die.

**Closest art from the free screens (start list):**
- US 2022/0173825 A1 (GPU–memory optical NoC, WDM, SiPh interposer);
- Lightmatter US 11,860,413 B2;
- Ayar Labs US 11,822,119 B2;
- STMicro US 8,538,273;
- US 9,136,969 (bit value → wavelength label; closest to TwinPath);
- US 8,634,714 (energy-aware optical bypass);
- US 9,449,653 (stacked memory, per-die wavelength via);
- US 12,386,512 (TSOV in 3D DRAM);
- US 11,204,766; US 11,275,644 B2; US 10,162,396; US 2026/0020192.

**Assignees to watch:** NVIDIA, AMD, Intel, Lightmatter, Ayar Labs, Celestial AI, Broadcom, TSMC, Micron, SK hynix, Samsung.

**Suggested CPC:** G02B 6/12, G02B 6/43, H04B 10/80, H04J 14/02, G06F 15/78, G06F 1/3206, G06F 1/324, H01L 25/065, H05K 7/20836.

**Jurisdictions:** US, plus EP/CN/JP/KR/TW if selling there.

**Questions for counsel:**
- Search only, or search plus opinion?
- Budget ceiling?
- Include CUDA-compatibility software (copyright/EULA, not patents)?
- Timing relative to the FS-A non-provisional?
