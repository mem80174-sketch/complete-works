# Deep prior-art and own-work screen — pump-free / pump-assist (PN-3)

PRIVATE. Sunday, November 29, 2026, America/Los_Angeles. Not legal advice. Counsel to confirm status, families, expiry, and inventorship. Documents were opened from public Google Patents / USPTO-facing pages this run. None of the named public patents lists the project as inventor on the face of the documents opened here. That does not prove on record no earlier public disclosure of the.

Top options screened: (1) two-phase or single-phase thermosiphon / steam-riser, fully pump-free; (2) capillary / loop-heat-pipe / capillary-pumped loop; (3) EHD / electro-osmotic no-moving-parts pumping (still electrical).

## 1. Thermosiphon / pumpless liquid cooling

- **US 11,778,774 B2** — “Pumpless liquid-cooling heat dissipator.” Inventor Xiantao Geng; assignee Dongguan Leading Ship Pump Tech Co., Ltd. Filed 20 Jan 2022, granted 3 Oct 2023. [Google Patents](https://patents.google.com/patent/US11778774B2/en). Claim 1: a cooling-head assembly and a condensing assembly connected into a loop, filled with a liquid refrigerant, no mechanical water pump. CPC text on the same page includes natural convection / thermosiphons (H05K7/20245). **Closest public hit** for “remove the mechanical pump from a liquid cooler.” It is a refrigerant loop with a condenser, not the hybrid / double-layer water or oil fin block as such, but uniqueness cannot be hung on “pumpless liquid cooling” alone.
- **US 6,695,039 B1** — “Orientation insensitive thermosiphon assembly for cooling electronic components.” Reyzin, Bhatti, Joshi, Ghosh; Delphi Technologies. Granted 24 Feb 2004. Evaporator, condenser, two-phase working fluid, orientation features. [Google Patents family / records](https://patents.google.com/patent/US6695039B1/en).
- **US 11,454,462 B2** — “Heat dissipating fin with thermosiphon.” Whitney, Turmelle, Cook; Aavid Thermalloy, LLC. Filed 5 Aug 2019, granted 27 Sep 2022. A two-phase thermosiphon tube on a planar fin to spread heat across the fin, not a pumped-block replacement, but it is public two-phase-on-a-fin art.
- **US 2025/0107037 A1** — “Liquid-cooling device and electronic device.” [Google Patents](https://patents.google.com/patent/US20250107037A1/en). States that if the conductive liquid coolant can circulate in the cold-plate channel by thermosiphon, the device may not include the pump. Direct public teaching of a pump-optional cold plate.
- Older fanless / thermosiphon computer cooling: **US 6,234,240 B1** (fanless cooling system for computer).

## 2. Capillary pumped loops and loop heat pipes

- **US 6,381,135 B1** — “Loop heat pipe for mobile computers.” Prasher, Payne; Intel. Filed 20 Mar 2001, granted 30 Apr 2002; anticipated expiration 20 Mar 2021 (page text: expired). [Google Patents](https://patents.google.com/patent/US6381135B1/en). Evaporator wick, separate vapor and liquid lines, condenser wick.
- **US 6,981,543 B2** — “Modular capillary pumped loop cooling system.” Intel. Filed 20 Sep 2001, published / granted 3 Jan 2006. [freepatentsonline](https://www.freepatentsonline.com/6981543.html). Modular CPL, sintered-copper wick, flexible liquid and vapor lines for microprocessors.
- **US 6,651,735 B2** — “Evaporator of CPL cooling apparatus having fine wick structure.” Samsung Electronics. Filed 15 May 2002, granted 25 Nov 2003. [freepatentsonline](https://www.freepatentsonline.com/6651735.html).
- **US 6,976,527 B2** — MEMS micro-CPL, University of California. Granted 20 Dec 2005.

Public capillary / LHP / CPL electronics cooling is old and crowded. A wick on the double-layer block is not, by itself, a clear new class.

## 3. EHD / electrohydrodynamic pumps for dielectric liquid cooling

- **US 12,110,881 B2** — “Thermal control system.” Thorslund, Nilsson; APR Technologies AB. Filed 5 May 2022, granted 8 Oct 2024. Closed loop of circulating **dielectric** fluid, grid electrode EHD flow unit, separate heat exchanger (heat sink / cold plate). [record](https://patents.google.com/patent/US12110881B2/en) (number as granted US 12,110,881 B2).
- **US 11,708,824 B2** — “Electrohydrodynamic control device.” Same inventors / assignee. Filed 20 Jan 2017, granted 25 Jul 2023. Closed-loop dielectric liquid, grid electrode, thermal connection to a heat sink or cold plate.
- **US 9,038,407 B2** — “Electro-hydrodynamic cooling with enhanced heat transfer surfaces.” Hamilton Sundstrand. Filed 3 Oct 2012, granted 26 May 2015. Electrode pair drives a dielectric fluid across enhanced surfaces.
- **WO 2024/225948 A1** — EHD pump for a dielectric fluid, asymmetric grids (published 2024).
- NASA GSFC modular EHD cartridge pump (GSC-TOPS-139) is also public.

EHD pumping of a dielectric coolant in a loop that includes a cold plate is public. words are about drawing **heat** by ions and polarization (P50 vault). Modeling that as an EHD liquid pump is an optional design choice (CHOICE), not a restatement of the words as an EHD cold-plate patent.

## 4. Own earlier filings and drafts (for counsel)

Searched the PPA specification-and-claims texts in `run-pick14-/scratch/filetxt` and `standing/audit-/filed-text`.

- **PPA-17**, inventor the project, docket JX-PPA-017, **filed 24 Nov 2026, application 64/206,028** (as recorded in the inventions master / packet). Claim 133: passive ventilation arrangement for a computing system (stack channel, self-moving flaps). **Claim 136: “The arrangement of claim 133, further comprising a thermosiphon liquid loop that circulates without a pump.”** Specification FIG. 53 shows a thermosiphon loop with the stack channel. Also disclosed: ionic wind with no moving parts; suction / ionized-air zones (claims 85–94); a wicking layer in a breathable “sweating skin” (FIG. 58) — different context from a cold-plate wick. **This is the earlier filed disclosure of a pumpless liquid thermosiphon in a computing system.** US 1-year grace may matter; this run does not decide legal effect. Counsel must judge any later PN-3 pump-free claim against claim 136 and the FIG. 53 text.
- **PPA-20A** is an **unfiled** build-detail draft, not a filed application. It already lists part 236 “MHD pump option,” 560 “Heat drive” (“Drives coolant by excess power or heat”), 562 pump, 564 flow gauge, 592 “Tall heat-driven” loop. Those lines track the #23 / #27 / nautilus words. Counsel should know the draft exists; it is not a filing date.
- Other filed PPAs in the same folder mention pumps in ordinary cooling or cable contexts (PPA-1, 2, 3, 4, 5, 6, FS-C, PPA-19). No second filed claim was found that is as direct as PPA-17 claim 136 on a pumpless liquid thermosiphon.
- already flagged filed PPA-17 dimpled coolant surfaces as the earlier disclosure for the fin-surface work; that flag still stands and is separate from this pump question.

## 5. What this screen does not decide

It does not clear or block a filing. It does not compare claim language word-for-word beyond the points above. Abandoned or foreign-family status was not fully verified. A buyer or counsel still needs a paid or formal search if this is to be filed.
