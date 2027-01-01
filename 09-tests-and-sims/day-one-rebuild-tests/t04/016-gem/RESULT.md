# GEM, gel energy matter (dossier 016)

Job: a gel body that holds computing modules and can switch between soft and hard, cooled by the same cold plates on every side. Metric: thermal resistance from the module plane to the coolant (m2K/W), compute per wall watt, hardening time, shock peak, stored energy per kg.
Baseline: chips on a board or spreader with a 50 to 200 um silicone gap pad at 6 W/mK to a cold plate (commercial pad class), spreading factor 1 to 3. Typical 3.3e-5, best 8.3e-6 m2K/W.
Model: 2D finite volume cell of gel with edge-on graphite sheets (common/gelcell.py). Checks: bare gel matches the closed form to 1e-13, dense sheets match the parallel rule within 0.2 percent, grid change under 1e-5, energy balance within 1e-12. Graphite sheet data: Panasonic PGS datasheet, 10 um at 1950 W/mK down to 100 um at 700.

Versions (10 mm layer cooled on both faces, gel 0.6 W/mK unless stated):
- Filed GEM host, no sheets: loses on heat. Resistance 0.0042 (gel 0.6) to 0.0125 (gel 0.2), 60 to 375 times the typical baseline. Break-even gel conductivity 75 W/mK at 10 mm, 15 W/mK at 2 mm, far above published gels (0.2 to 2). Light powering delivers 0.30 of wall power to modules (normal), 0.51 with the best published laser and prism path, against 0.90 wired.
- Filed coarse graphite, 1 mm sheets at 20 mm: 0.0039, almost no help.
- Dec 14 design with closer spacing: mixed. The staged 1.24 mm spacing gives 1.6e-4, 4.7 times the typical baseline. With 1 mm modules fitting between sheets, the best is 100 um sheets at 1.12 mm: 8.7e-5, 2.6 times typical and 10 times best baseline. With 0.2 mm modules, 50 um sheets at 0.27 mm give 1.3e-5, better than typical baseline but 1.6 times the best baseline. Sheets take 9 to 18 percent of the volume. The closer spacing helps a lot against the coarse filed example (25 times lower) but does not beat a strong cold plate baseline for 1 mm modules.
- Gel power body: loses on stored energy. Gel carries no energy itself, so 62 Wh/kg at 0.7 cell share and 0.8 battery share, against 76 Wh/kg for an LFP pack at the same cell share. Break-even: the gel would need 43 Wh/kg of its own at 0.5 cell share. Power can rise from supercaps.
- GEM silicon hybrid, gel based: depends on an unmeasured property for heat. A gel substrate at 0.2 to 2 W/mK has 74 to 740 times the resistance of silicon (148). Silicon particles in gel reach about 3.7 W/mK at 64 percent. Break-even 148 W/mK to match silicon, 0.46 to match a polyimide flex substrate. Bending is plausible: 25 um silicon at 6.2 mm radius has 0.20 percent strain. The stiffness swing of the gel is unmeasured; published thermal gels switch 760 to 1800 times.
- Combined latest (closer graphite, hardened skin, wired or super cable power, tamper): same heat result as the Dec 14 row, with wired power at 0.90 per wall watt. Light power stays a penalty.

Hardening: agar heat release takes 4 s at 2 mm, 100 s at 10 mm; poloxamer set 1.5 s and 38 s. Silicone cure is 0.5 to 4 h.
Shock: a very soft mount (150 Hz) cuts a 0.5 ms shock to 0.28 of peak, but raises a 5 ms shock to 1.64. A firm gel (2 kHz) raises short shocks. Depends on gel modulus and pulse.
Combinations: 189 dossiers screened, 42 in (common/combination-screen.csv). Coolant side items help both sides equally. Super cable power moves light powering toward wired.
Limits: uniform heat in the gel, sheets touching the cooled faces, no contact resistance, no module level spreading, no cost data.
