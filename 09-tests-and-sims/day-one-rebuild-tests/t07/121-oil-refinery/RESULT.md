# Oil refinery: three designs tested separately

Basis: 150,000 barrels per day of medium crude, pseudo-component flash model (Raoult, Clausius-Clapeyron). Energies are site energy per barrel of crude. Model code: model.py, energy.py, dumps.py, compare.py, run.py. Raw output: raw_results.json.

## Validation
The baseline atmospheric plus vacuum model gives 162 MJ per barrel of fired fuel for separation. The DOE bandwidth figures (atmospheric 109.1 thousand Btu per barrel crude, vacuum 89.1 thousand Btu per barrel vacuum feed, vacuum feed 45 percent of crude) give 157 MJ per barrel. The model is 3 percent high. Vacuum pump work is small, under 1 MJ per barrel.

## Baseline
Conventional atmospheric crude unit plus vacuum unit, fired heaters, with a delayed coker finishing the residue. Separation fuel 162 MJ per barrel, residue finishing 28 MJ per barrel, total about 190 MJ per barrel. FCC steam export is about 29 MJ per barrel of crude. Both sides can use that steam, so it is not credited to the designs alone.

A stronger staged baseline was also built: the same series of flash stages, with the light stages at atmospheric pressure and the heavy stages under vacuum. It uses about 122 MJ per barrel for separation, against 162 for the two-column baseline.

## Design 1: sawtooth vacuum refinery
Outcome: mixed. It beats the conventional two-column baseline on energy, and is about even with a staged atmospheric plus vacuum train.
- Separation fuel 115 MJ per barrel, plus pumps and rods about 1 MJ, plus fired residue finishing 28 MJ: about 144 MJ per barrel, 24 percent below the conventional baseline.
- Against the staged atmospheric plus vacuum train (122 MJ separation), the saving is about 5 percent, close to the model spread. Most of the gain comes from taking cuts off in stages, which a staged conventional train also gets. Vacuum on the light stages adds a smaller part.
- Hottest stage 349 C, below the coking range. FCC surplus of 29 MJ per barrel covers only part of the heat, not most of it as hoped.
- Reflux 0.1 to 0.6 moves separation fuel from 110 to 124 MJ per barrel.
- Energy cost at $4 gas: about $0.56 per barrel against $0.72.
- Byproducts: coke about 7.5 kg per barrel (about $0.60) and sulfur about 2.4 kg per barrel (about $0.36, or about $0.89 as sulfuric acid). Same crude gives the same yields on both sides, so byproduct value changes the result only if recovery differs.
- Limits: flash stages are not tray columns, so cut purity is not settled. Sloped floors, the tapered base and the horizontal layout affect fouling, footprint and capital, which were not modeled. Capital cost was not modeled.

## Design 2: all-electric charged-mesh pipe
Outcome: mixed, and depends on electricity price and on unmeasured mesh behavior.
- Without naphtha at the dumps (as filed): separation electricity 96 MJ per barrel, total with pumps, mesh charge, electric cake finishing and losses about 122 MJ per barrel. Lowest site energy of all versions. But each dump is a single flash: in the diesel stage the product is about 63 percent diesel, with 37 percent heavier oil.
- With naphtha at each dump (the words): the naphtha has to be heated and vaporized, adding about 26 MJ per barrel at 0.05 kg naphtha per kg crude. Total about 148 MJ per barrel. Two contacts with naphtha raise the diesel share to about 72 percent, similar to ordinary reflux (about 69 percent). So naphtha buys purity at an energy cost.
- Energy cost at $80 per MWh: about $2.71 per barrel without naphtha and $3.29 with it, against $0.72 for the baseline. Break-even electricity price is about $21 per MWh without naphtha and $18 per MWh with it.
- Primary energy, counting 2.5 units of fuel per unit of grid electricity, is about 305 MJ per barrel without naphtha, above the baseline.
- Limits: whether a charged mesh separates cuts by charge, and how much polar sulfur it strips, are unmeasured. A bench test is needed. Buried versus elevated heat loss is negligible in this model.

## Design 3: hybrid combo
Outcome: about even with Design 1 on energy, and depends on unmeasured mesh stripping for its extra benefit.
- Mesh pre-stripper ahead of the sawtooth section, plus a catalytic polisher. Separation energy is the same as Design 1, about 144 MJ per barrel including finishing, plus a small mesh charge.
- Its claimed benefit is cleaner cuts and less hydrotreating. Hydrotreating uses about 85 MJ per barrel of feed (DOE). The share saved by polar stripping before the sawtooth is unmeasured, so no saving is credited.
- Byproducts are the same as Design 1.

## Combinations
Every dossier, private dossier and candidate was screened in both directions (COMBOS-SCREEN.csv, private screen in private/). No partner combination was modeled in this run because of time. FCC heat and byproduct values are part of the design and were counted. Relevant partners not modeled are listed in COMBOS-OWED.csv (29) and private/COMBOS-OWED-PRIVATE.csv (21), including the brine pre-stripper, furnace and steel work, Hexformer retrofit, coal refinery, batteries, fuel and power mixes, Syldrun control, and HyperID and GEM, which were considered and have no stated refinery role.

## Left out
Tray-column purity, fouling, capital cost, retrofit cost, and measured mesh behavior.
