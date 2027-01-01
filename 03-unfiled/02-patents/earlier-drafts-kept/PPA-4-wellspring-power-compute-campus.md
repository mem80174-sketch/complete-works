# PROVISIONAL PATENT APPLICATION: DRAFT FOR UPLOAD

**Status: draft, not filed.** Prepared 12 November 2026 (Pacific Time). **Not legal advice;** attorney review strongly advised (close prior art exists, e.g. US 2025/0192559 A1 and US 12,244,147; business-method aspects are hard to patent under 35 U.S.C. §101, so the claims below are written as physical systems). Upload with `pdf/PPA-4-drawings.pdf` and the cover sheet in `SB16-cover-sheets.md`.

**Inventor / applicant:** [project TO FILL: full legal name], [project TO FILL: city, state, country]
**Docket number (optional):** JX-PPA-004

## TITLE
CO-LOCATED POWER ISLAND AND MODULAR COMPUTE CAMPUS WITH CURTAILABLE BATTERY-BACKED EXPORT TIE, DC DISTRIBUTION, WARM-WATER CLOSED-LOOP COOLING AND HEAT EXPORT

## FIELD
Electric power supply, distribution and cooling for large computing facilities, and their integration with a public grid and district heating.

## BACKGROUND
Large AI computing sites need a gigawatt or more. Grid interconnection queues are long (about 2,290 GW queued in the US at the end of 2024; median 61 months from request to operation for projects built in 2025). Evaporative cooling uses about 2 L of water per kWh. Large transformers have lead times of about 128 weeks. Sites built behind the meter usually do not support the grid.

## SUMMARY
A power island 10 of on-site generation and storage, sized about 1.3× the campus load, is co-located with a compute campus 30 built from factory-made compute blocks 32. One medium-voltage tie 20 connects island, campus and the public grid 40 under control of a site controller 50 that (i) supplies the campus from the island, (ii) exports surplus to the grid, and (iii) on a grid-stress signal disconnects the campus from grid import within minutes and carries the campus on batteries 14 while continuing or increasing export. Solid-state transformers 22 feed an 800 V DC bus 24 to the racks. A sealed warm-water direct-to-chip loop 60 rejects heat through dry coolers 62, with heat pumps 64 lifting loop heat for export to a heat network 70.

## DETAILED DESCRIPTION
1. **Power island (FIG. 1).** Example per 1 GW IT (1.15 GW with cooling): firm units 12 of about 1.0 GW (hydrogen-ready gas turbines or engines in phase 1), solar 16 of about 1.5 GW, batteries 14 of about 4 GWh. Later phases replace firm gas with enhanced geothermal or small modular reactors; gas becomes backup.
2. **Tie and controller (FIG. 2).** Priority order: grid emergency needs first, campus second, export third. On a curtailment signal the controller opens campus import, keeps the island feeding the campus, and dispatches batteries; example ride-through about 3.5 h at full load (estimate). Example export capacity about 300 MW per GW campus (estimate).
3. **DC distribution.** SSTs 22 on the MV tie feed 800 V DC bus 24 directly to racks of 130–250 kW, removing low-frequency transformer stages; a pool of standard-rating spare transformers is shared across sites.
4. **Cooling and heat (FIG. 3).** Cold plates on every accelerator; supply about 40–45 °C; dry coolers most hours; a small adiabatic stage only on the hottest days; design target WUE below 0.05 L/kWh and PUE 1.10–1.20 (targets). Heat pumps 64 lift ~30 °C loop water to ~86 °C for district heating, greenhouses or absorption chillers. Optional thermal storage 66 in water tanks or shafts charges on hot afternoons and discharges at night.
5. **Compute blocks (FIG. 4).** Factory-built 50 MW IT blocks of about 350 racks with matching power and cooling skids, placed on pre-approved sites; a scheduler targets >80% utilisation; a cascade moves older accelerators from training to inference to low-cost tiers; tiered memory (HBM hot, pooled CXL cold); co-packaged optical switching on a rail-optimised fabric; satellite links for backup and remote operations only.
6. **Alternative embodiments (all Wellspring models kept).** (a) Phase-1 gas+solar+battery; (b) geothermal-firm island; (c) SMR-firm island; (d) solar+battery-only island with grid backup; (e) island at retired power plants, brownfields or federal land; (f) second-life EV battery packs as buffer storage; (g) export of heat only, power only, or both; (h) island serving a semiconductor fab park instead of, or in addition to, compute (see JX-PPA-006); (i) sizing factors other than 1.3× (for example 1.1–2.0×).

**Combinations.** Any combination of the alternative embodiments above may be used together at one site or across sites, and a single power island may serve both a compute campus and a fab park. Each embodiment is disclosed both alone and in every combination with the others.

## FIGURES (pdf/PPA-4-drawings.pdf)
- FIG. 1: block diagram of power island 10, tie 20, campus 30 and grid 40.
- FIG. 2: controller 50 priority logic and curtailment sequence.
- FIG. 3: cooling loop 60, dry coolers 62, heat pumps 64, storage 66 and heat network 70.
- FIG. 4: factory-built compute block 32 with power and cooling skids.

## EXAMPLE CLAIMS
1. A power and computing installation comprising: on-site generation including firm generators, solar generation and batteries, having a combined capacity greater than a load of a co-located computing campus; a single medium-voltage tie connecting the on-site generation, the campus and a public grid; and a controller configured, on receipt of a grid-stress signal, to stop grid import to the campus, supply the campus from the batteries and the on-site generation, and export power to the grid through the tie.
2. The installation of claim 1, further comprising solid-state transformers connected to the tie and feeding a DC bus that supplies computing racks directly.
3. The installation of claim 1, further comprising a closed liquid loop removing heat from the racks at a supply temperature of at least 35 °C, dry coolers rejecting the heat, and a heat pump lifting heat from the loop to a temperature of at least 70 °C for export to a heat network.
4. The installation of claim 1, wherein the campus consists of a plurality of factory-built compute blocks, each with a matching power skid and cooling skid.
5. The installation of claim 1, wherein the combined capacity is between 1.1 and 2.0 times the campus load.
6. The installation of claim 3, further comprising a thermal store charged from the loop during peak ambient temperature and discharged to the dry coolers at lower ambient temperature.
7. The installation of claim 1, wherein the on-site generation also supplies a semiconductor fabrication facility on the same site.

## ABSTRACT
A computing campus is co-located with its own oversized power island of firm generation, solar and batteries. One medium-voltage tie links island, campus and grid; on grid stress the campus stops importing and runs on batteries while the island exports. Solid-state transformers feed a DC bus to racks, warm-water closed-loop cooling uses dry coolers, and heat pumps export waste heat.
