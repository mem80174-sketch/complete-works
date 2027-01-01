# CARDS, IMPROVEMENTS ROUND 1, 19 Nov 2026

PRIVATE (mode 600). These are for project as picture cards: plain questions, no hints. The card text below says nothing about which option is better. The effects are kept separately in the appendix, which is for the analysis only and isn't shown on the cards. Nothing changes until the owner answers and says go.

## Cards (show these)

**W1. Side-wrap sheet thickness.** How thick should the graphite sheet around each memory tower be?
- A. 25 um
- B. 40 um
- C. 50 um
- D. 70 um
- E. Three 25 um sheets stacked

**W2. Which tower sides get the wrap?**
- A. The two long sides only
- B. All four sides

**W3. Tower side wall type.**
- A. Graphite sheet
- B. Thin vapor-chamber wall (a maker has to confirm it can be made)
- C. Keep graphite now and check the vapor-chamber wall with a maker later

**P1. Base plate if a 5 mm copper-diamond plate can't be made.**
- A. Wait for a maker to confirm 5 mm
- B. 4 mm copper-diamond
- C. 3 mm copper-diamond
- D. Copper with a vapor plate

**L1. Messages between the GPUs in a rack.**
- A. Keep them as they are
- B. Your light lanes also carry the GPU-to-GPU messages
- C. A standard public network method
- D. Test B and C side by side

**C1. Cover thickness (air side).**
- A. 200 mm
- B. 300 mm
- C. 400 mm

**V1. Lifehaven battery and wall insulation.**
- A. 700 kWh with 200 mm
- B. 800 kWh with 250 mm
- C. 900 kWh with 300 mm

**I1. Pykrete module envelope thickness.**
- A. 300 mm
- B. 400 mm
- C. 500 mm

**H1. Hull panel faces.**
- A. 2 mm faces, 40% composite
- B. 1.5 mm faces, 40% composite
- C. 2 mm faces, 60% composite
- D. 1.5 mm faces, 60% composite

**S1. Sunreach solar array weight class.**
- A. 120 W per kg
- B. 140 W per kg
- C. 160 W per kg

**T1. Heat store temperature window.**
- A. 40 degrees
- B. 50 degrees
- C. 60 degrees

**Q1. How should the AI rack score count security?**
- A. Speed only
- B. Speed and security equally
- C. Security first, then speed

---

## Appendix (optional only; not on the cards): effect of each option, worst / middle / best, model results (A)

- **W1** (tower heat today, vs 25 um):
  - A: 0 (the saved);
  - B: +5% / +7% / +9%;
  - C: +7% / +12% / +16%;
  - D: +8% / +13% / +17%;
  - E: +8% / +14% / +28%.
  - At the same power the hottest layer runs 85.0 C (A), 82.0 (B), 80.3 (C), 79.9 (D) or 79.5 (E).
  - Weight 4-13 mg and cost about 5 cents per tower; none limits anything.
- **W2:**
  - A: no pitch change for any thickness up to 0.9 mm (fits the margin of the 12.8 mm sides). The model assumes the full perimeter, so 2 sides gives roughly half the side gain unless the sheet carries heat around the corners (to check).
  - B: the full gain; adds 2 x (sheet + 5 um) to the 11 mm width (+110 um at 50 um).
- **W3:**
  - A: as W1;
  - B: tower heat today +42% / +82% / +150%, near +51%, future +33% (middle), ~0.3 mm thick, extrapolated model, no stock part;
  - C: as A now, B later after a maker check.
- **P1** (vs the 5 mm result):
  - A: +379% over copper, but unconfirmed;
  - B: -14.5% (about +310%);
  - C: -30% (about +235%);
  - D: the earlier diamond race found copper + vapor the best the-only plate in the middle and best cases (copper alone at 5 mm: -67% to -72%).
- **L1:**
  - A: no change;
  - B / C: if the per-step message delay halves, decode tokens/s +33% / +26% / +19%. The method decides the real number.
  - B uses the invention for a new job. Prior-art care: Microsoft's MOSAIC is public optical-link work, so it's for counsel before any claim.
- **C1:**
  - A: 0;
  - B: +48% / +48% / +49%;
  - C: +95% / +96% / +96%.
  - Room isn't scored.
- **V1:**
  - A: 0;
  - B: +16% / +15% / +14%;
  - C: +31% / +28% / +27% service hours per charge.
  - Stays under 24 t; interior room isn't scored.
- **I1:**
  - A: 0;
  - B: +27%;
  - C: +53% (all cases).
- **H1:**
  - A: 0;
  - B: +5.7% / +5.4% / +5.2%;
  - C: +4.5% / +4.8% / +5.0%;
  - D: +10.6% in all cases.
  - Dent and puncture aren't scored.
- **S1:**
  - A: 0;
  - B: +14% / +13% / +13%;
  - C: +27% / +25% / +25%.
  - Depends on what suppliers can deliver.
- **T1:**
  - A: 0;
  - B: +7% / +4% / +3%;
  - C: +14% / +7% / +7% (up to +14% middle with a 12 h charge).
  - Needs a hotter heat source.
- **Q1:**
  - A: current score;
  - B / C: the secure link and timing (worth 0% on speed, -0.2% cost) would rank higher. No speed number changes.
