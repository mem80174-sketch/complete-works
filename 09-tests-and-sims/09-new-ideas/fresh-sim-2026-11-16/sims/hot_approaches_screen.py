#!/usr/bin/env python3
"""the own approaches toward 95-105 C towers (1:23, 1:25, 1:29, 1:30,  17 Nov 2026).

Directions: sound/vibration/frequency; solar; safe endothermic analogs of 'gunpowder'
(NOT explosives/propellants); magnets (4 uses, all combos); animal-derived materials if they
fit else skip; magnetic shielding and all worthwhile combos; store/convert magnetic fields
to energy. Mixed with the existing methods (latch, gating, predictive cooling, ceramics,
shapes, vented case, vacuum/radiator).

Inventorship: the high-temp GOAL was optional-suggested (report §28.1). SPECIFIC mechanisms
here are the direction. Textbook device classes are implementation options of that
direction. Counsel decides inventorship. Nothing filed, sent or published.

Model: closed-form screens on top of fixed-seed work-merged results
(hot_combo_screen.json, hot_tower_screen.json, radiator_screen.json). No new random draws.
Every estimate marked A. Writes ../results/hot_approaches_screen.json
"""
import json, math, os, itertools
H = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(H, "..", "results")
hc = json.load(open(os.path.join(R, "hot_combo_screen.json")))
ht = json.load(open(os.path.join(R, "hot_tower_screen.json")))
rs = json.load(open(os.path.join(R, "radiator_screen.json")))

SIG = 5.670374419e-8
# Same radiator stack as hot_combo_screen.py (do not invent new factors)
EOL_PLAIN, EOL_HIS = 1.40, 1.15
POINT = 1.028
STORE = 0.839          # already includes latch-predicted PCM mean-vs-peak; do not double-count
POINT_HIS = 0.986
ENV0 = 150.0           # A: absorbed sun/Earth IR, edge-on LEO, as in radiator_screen.py

def q(T, e, env=ENV0):
    return 2 * e * SIG * (T + 273.15) ** 4 - env

def rad_m2_per_MW(T, e=0.92, env=ENV0, eol=EOL_HIS, store=STORE, point=POINT * POINT_HIS):
    qq = q(T, e, env)
    if qq <= 0:
        return None
    return 1e6 / qq * eol * store * point

def plain_m2_per_MW(T, env=ENV0):
    qq = q(T, 0.90, env)
    if qq <= 0:
        return None
    return 1e6 / qq * EOL_PLAIN * POINT

out = {
    "meta": {
        "inventorship": "Goal (95-105 C towers) = optional-suggested. Mechanisms = the direction. Textbook classes = implementation options. Counsel decides.",
        "seeds": "No new RNG. Uses fixed-seed hot_combo / hot_tower / radiator_screen outputs (work-merged).",
        "safety_gunpowder": "Actual explosives or propellants are unsafe and unsuitable inside or next to chips. Only safe endothermic / phase-change / reversible heat-storage analogs are recorded.",
        "static_field_note": "A static magnetic field is not a source of free energy. Only a changing field or relative motion yields energy, and that energy comes from the drive that causes the change.",
    }
}

# ---------------------------------------------------------------------------
# A. Sound / vibration / frequency (1:23)
# ---------------------------------------------------------------------------
sound = []
sound.append(dict(
    idea="Phononic structures that STEER heat toward the cooled side wall",
    result="Research-stage at 300 K. Room-temperature phononic crystals in Si more often lower thermal conductivity (that would HURT cooling). Anisotropic steering, if it works, is a weaker or complementary version of the already-modelled ribbed / shaped walls. Not scored as extra TB/s (would double-count or invent a gain). (A)",
    effective_K=0, verdict="optional research embodiment only; do not claim a TB/s gain yet",
    space="no unique space benefit", earth="same"))
sound.append(dict(
    idea="Phononic structures that BLOCK heat (phononic insulation in the die)",
    result="Lowering die thermal conductivity traps heat in the devices. Fails as tower cooling.",
    effective_K=0, verdict="SKIP — hurts", space="hurts", earth="hurts"))
sound.append(dict(
    idea="Thermoacoustic cooling of the towers / package",
    result="Standing-wave thermoacoustic coolers need resonator lengths of centimetres to metres (sound speed / frequency). Published chip-scale devices are mW-class. A Gen-2 package is 12–80 kW. Shortfall ~10^3–10^6×. (A, order of magnitude)",
    effective_K=0, verdict="SKIP — loses as on-package cooling", space="mass/volume worse", earth="loses"))
sound.append(dict(
    idea="Ultrasonic / piezo heat pumping (acoustic streaming in liquid channels)",
    result="Already screened: piezo micropumps are ~100× short of package flow (§20). Acoustic streaming can raise local h by ~10–40 % in some channels (A, public range) but only on the convective share, so package-level cooling is at most ~0–2 % (A, upper bound). Not enough to open an 80 C loop or raise the 85 C memory limit.",
    effective_K=2, verdict="small booster only; not a path to 95–105 C cell rating",
    space="minor", earth="minor"))
sound.append(dict(
    idea="Ultrasonic boiling enhancement (latch-timed)",
    result="Already kept in §20: CHF +31 to +106 % in two-phase / immersion variants. Does not raise the DRAM retention limit. Useful if C5 two-phase or a space two-phase loop is used.",
    effective_K=None, verdict="KEEP as already recorded (two-phase / space only)",
    space="yes, if two-phase", earth="only with two-phase"))
sound.append(dict(
    idea="Frequency / wavelength choice for the light / latch to cut heat-sensitive loss",
    result="Choosing a wavelength or modulation plan with weaker temperature dependence (e.g. farther from the Si absorption edge; athermal filters already in the model) can protect link margin at high T. It does NOT make a DRAM cell retain data at 95–105 C. Optical-margin help only; no family-model TB/s claim (would invent a number).",
    effective_K=0, verdict="KEEP as a small optical-margin embodiment; not a cell-rating method",
    space="small", earth="small"))
sound.append(dict(
    idea="Piezo valves, vibration health check, latch-error-steered aligner",
    result="Already kept in §20 (piezo −0.13 to −0.15 rack-power points; health check; aligner). Complementary to magnetic bearings (both cut vibration at separately mounted optical hops).",
    effective_K=0, verdict="KEEP (already in the design)", space="aligner + no-lube bearings help", earth="yes"))
out["sound"] = sound

# ---------------------------------------------------------------------------
# B. Solar (1:23)
# ---------------------------------------------------------------------------
ENVS = {"no extra shade (ENV 150, A)": 150, "sunshade / better pointing (ENV 80, A)": 80,
        "sunshade + low-α OSR (ENV 50, A)": 50, "aggressive shade (ENV 20, A)": 20}
rad_rows = []
for T in (30, 45, 60, 70, 80, 95, 105):
    row = {"T_C": T, "plain_ENV150": round(plain_m2_per_MW(T, 150))}
    for name, env in ENVS.items:
        a = rad_m2_per_MW(T, env=env)
        row[name] = round(a) if a else None
    # cuts vs plain 45 C (1607 in hot_combo)
    base = plain_m2_per_MW(45, 150)
    a50 = rad_m2_per_MW(T, env=50)
    row["cut_vs_plain45_his+ENV50_pct"] = round(100 * (1 - a50 / base), 1) if a50 else None
    rad_rows.append(row)
out["solar_radiator_m2_per_MW"] = rad_rows
out["solar_verdicts"] = [
    dict(idea="Sunshades + solar-selective / OSR coatings on radiator (and radiator backs)",
         result="Lowers the ENV term in q=2εσT⁴−ENV. At 45 C, the stack 1,064 m²/MW (ENV 150) → %s m²/MW at ENV 50 (A). Does not change chip TB/s or the 85 C limit." % round(rad_m2_per_MW(45, env=50)),
         verdict="KEEP for space (and desert roofs, not chips)", space="YES — this is a real space lever", earth="desert roof / enclosure skin only"),
    dict(idea="Solar-powered heat pump to run a hotter radiator",
         result="Already computed in radiator_screen.py: a heat pump shrinks the radiator but adds 13–40 % electrical load that the array must make; radiator + extra array is never smaller than a plain cooler panel. (A, 50 % of Carnot)",
         verdict="SKIP as a space-area play; loses on total mass/area", space="loses", earth="facility chiller is a different, known option"),
    dict(idea="Solar-driven cooling / power on Earth (absorption chiller, PV for pumps)",
         result="Facility-scale only, not on the tower. Desert absorption chillers usually need water. PV for pumps is ordinary site power.",
         verdict="site option only, not a tower method", space="N/A (sunshades/OSR cover the space case)", earth="site-level"),
]
# second check: ENV 150 the 45 C should match ~1064
out["solar_second_check"] = dict(
    his_45C_ENV150_computed=round(rad_m2_per_MW(45, env=150)),
    hot_combo_his_45C=hc["radiator_m2_per_MW"]["45"]["his_m2_per_MW"],
    match=round(rad_m2_per_MW(45, env=150)) == hc["radiator_m2_per_MW"]["45"]["his_m2_per_MW"])

# ---------------------------------------------------------------------------
# C. 'Gunpowder' = safe endothermic analogs only (1:23)
# ---------------------------------------------------------------------------
store = rs["predicted_store"]["by_workload"]
out["endothermic"] = dict(
    safety="Do not put explosives, propellants or energetic pyrotechnic compositions in or next to chips, packages, racks or spacecraft. They are unsafe and unsuitable. Only safe, commercially used heat-absorbing materials are recorded.",
    pcm_already_in_radiator_stack=dict(
        factor=STORE,
        note="The 0.839 latch-store factor already sizes the space radiator for mean heat, not peak. Adding another PCM layer with the same duty would double-count.",
        training_cut_pct=store["training (synchronised)"]["radiator_cut_pct"],
        inference_cut_pct=store["mixed inference"]["radiator_cut_pct"],
        pcm_kg_per_MW=dict(training=store["training (synchronised)"]["pcm_kg_per_MW_rack"],
                           inference=store["mixed inference"]["pcm_kg_per_MW_rack"])),
    continuous_cooling="A one-shot endothermic dump (or a PCM melt) absorbs heat only until it is spent. Continuous cooling requires regeneration, which is just the existing coolant loop or a heat pump. These materials do NOT raise the steady-state DRAM / latch temperature rating.",
    verdicts=[
        dict(idea="Safe PCM / salt-hydrate / water / sand / basalt heat stores",
             verdict="KEEP — already in §29 and in the radiator store factor. Best as heat reuse and peak-smoothing, not as a cell-rating method."),
        dict(idea="Reversible chemical heat storage (e.g. salt hydration cycles)",
             verdict="KEEP as a facility-scale store alternate (same role as PCM). Not on the package."),
        dict(idea="Actual gunpowder / explosives / propellants",
             verdict="SKIP — unsafe, unsuitable, not recorded as a design."),
    ])

# ---------------------------------------------------------------------------
# D. Magnets — four uses, all 15 non-empty combos (1:25, 1:29)
# ---------------------------------------------------------------------------
USES = {
    "MC": "magnetocaloric cooling",
    "MHD": "MHD liquid-metal pumping",
    "BRG": "magnetic bearings / levitation",
    "HAR": "induction harvesting",
}
alone = {
    "MC": dict(gain="none at package/tower scale. Room-temperature magnetic refrigerators are lab/appliance-scale, with kilogram-to-hundreds-of-kg magnet assemblies for watts-to-low-kW cooling (A, order of magnitude). A 12–80 kW package does not fit. Does not raise DRAM retention temperature.",
               verdict="SKIP on the tower/package. Not worth a facility claim unique to this design (known magnetic refrigeration)."),
    "MHD": dict(gain="No moving parts for a liquid-metal (GaInSn or similar) loop. Proven class in nuclear and some electronics-cooling pumps. Reliability / vacuum (no bearings to lube or wear). Does not raise the 85 C cell limit. Risks: Ga corrosion of Al, Ga supply (import), stray field near optics/latches.",
                verdict="KEEP as an embodiment for the already-listed liquid-metal loop, especially space / rugged. Not required on Earth (ordinary pumps are cheaper)."),
    "BRG": dict(gain="Lower vibration (helps the 0.88 µm optical-alignment budget on separately mounted hops, §20), no lubricant (space win), longer pump life. The design's optical microrings do NOT mechanically spin; bearings apply to pumps and to a mechanical spinning ring only if one is added. No TB/s gain, no cell-rating gain.",
                verdict="KEEP for pumps / rotating machinery, especially space and precision optics. Optional on Earth."),
    "HAR": dict(gain="Stray-field or vibration inductive pickup is tiny (same order as §20 vibration harvest: ~10⁻⁸ to 10⁻⁷ of tray power) if fields are well confined. If the stray field is large enough to harvest useful power, the pump is inefficient and the optics are at risk.",
                verdict="SKIP as a package/rack power source. Optional only to power isolated sensors (same as vibration harvest)."),
}
out["magnets_alone"] = {USES[k]: v for k, v in alone.items}

combo_rows = []
keys = ["MC", "MHD", "BRG", "HAR"]
for n in range(1, 5):
    for c in itertools.combinations(keys, n):
        s = set(c)
        name = " + ".join(USES[k] for k in c)
        # interactions
        notes = []
        keep_parts = []
        skip_parts = []
        if "MC" in s:
            skip_parts.append("MC")
            notes.append("Magnetocaloric still loses at package scale; pairing it does not fix the size/mass problem.")
        if "HAR" in s:
            skip_parts.append("HAR")
            notes.append("Harvest still tiny; also fights shielding (you cannot both confine the field and harvest much from it).")
        if "MHD" in s and "BRG" in s:
            notes.append("Do not stack MHD and bearings on the SAME pump (MHD has no moving impeller). Use MHD on the liquid-metal loop AND bearings on other rotating machines (fans, compressors, mechanical rings). Complementary, not additive on one shaft.")
            keep_parts.extend(["MHD", "BRG"])
        elif "MHD" in s:
            keep_parts.append("MHD")
        elif "BRG" in s:
            keep_parts.append("BRG")
        if "MC" in s and "MHD" in s:
            notes.append("MHD could circulate a magnetocaloric regenerator fluid at facility scale — still not a tower method.")
        if "HAR" in s and ("MHD" in s or "BRG" in s or "MC" in s):
            notes.append("Any electrical recovery is energy already paid into the pump/drive, recovered at low efficiency. Better to cut leakage (flux return, efficient drive) than to harvest it.")
        if s == {"MHD", "BRG"}:
            verdict = "KEEP as a complementary pair (different machines), with field control."
        elif s == {"MHD"} or s == {"BRG"}:
            verdict = alone[list(s)[0]]["verdict"]
        elif keep_parts and skip_parts:
            verdict = "KEEP only the useful part(s) (%s); drop %s." % (", ".join(keep_parts), ", ".join(skip_parts))
        elif keep_parts:
            verdict = "KEEP " + ", ".join(keep_parts)
        else:
            verdict = "SKIP — no useful package/tower gain in this combination."
        combo_rows.append(dict(combo=name, n=n, keep=keep_parts, skip=skip_parts, notes=notes, verdict=verdict))
out["magnet_combos_all_15"] = combo_rows

# ---------------------------------------------------------------------------
# E. Animal-derived materials (1:29)
# ---------------------------------------------------------------------------
# PCM comparison (A: textbook ranges). 1 MWh = 3.6e9 J.
# paraffin 200 kJ/kg already in reverse_cover_screen; tallow/lard ~150-180 kJ/kg (A)
def t_per_MWh(kJ_kg):
    return round((3.6e6 / kJ_kg) / 1000, 1)

out["animal_materials"] = [
    dict(material="Down feathers (insulation for heat stores)",
         fit="Dry thermal conductivity ~0.03–0.045 W/m·K (A), in the same band as wool or loose mineral fibre.",
         keep_or_skip="EARTH-STORE ONLY, optional cheap organic alternate. SKIP on chips, in vacuum / space (outgassing, shed particles), and anywhere with fire, moisture or pest risk. Industrial mineral wool / perlite is usually better behaved.",
         supply="US poultry by-product, plentiful at farm scale, not a preferred industrial insulation supply."),
    dict(material="Animal fats / lard / tallow as PCM",
         fit="Melt range ~30–50 °C is real (lard often ~30–45 °C, tallow ~40–50 °C, composition-dependent). Latent heat ~150–180 kJ/kg (A, triglyceride range) vs paraffin ~200 kJ/kg. Mass for 1 MWh: tallow ~20–24 t vs paraffin ~18 t.",
         keep_or_skip="EARTH-STORE alternate only, and only if sealed, antioxidant-stabilised / hydrogenated, and kept away from electronics. SKIP in space (outgassing, vacuum, cycling), on packages, unsealed, or for loops hotter than the melt range (then you have only sensible heat). Paraffin or salt hydrates are cleaner defaults. Rancidity, odor, flammability and variable melt point are real.",
         supply="US tallow and lard are plentiful (beef / pork by-product).",
         t_per_MWh={"paraffin_200kJkg": t_per_MWh(200), "tallow_165kJkg_A": t_per_MWh(165), "lard_150kJkg_A": t_per_MWh(150)}),
    dict(material="Skins / leather / collagen",
         fit="Leather is a tough cover, not a heat store or a magnetic shield. Collagen denatures around typical wet-heat cooking temperatures (~60–70 °C, A) and is not a 95–105 °C engineering material. Raw skins spoil.",
         keep_or_skip="SKIP for towers, packages, space, heat stores and shielding. No thermal or magnetic role worth claiming. Inferior to metal + mineral wool as a tank cover.",
         supply="plentiful but not useful here"),
]

# ---------------------------------------------------------------------------
# F. Magnetic shielding options (1:29, 1:30) — each alone, then with uses
# ---------------------------------------------------------------------------
shields = [
    dict(name="Distance and geometry (field falls ~1/r³ for a dipole, ~1/r² for a long line, A)",
         cost="free if the magnet can sit on the tray / rack, not on the tower",
         mass_space="best (no added mass)", abundance="n/a", us="n/a",
         verdict="KEEP as the first move whenever magnets are used. Biggest, cheapest cut in stray field at the chips and optics."),
    dict(name="Flux return paths (Si-steel or nanocrystalline yokes around the pump / bearing)",
         cost="low–mid", mass_space="adds mass; still usually worth it vs a stray-field mess",
         abundance="iron is plentiful", us="Cleveland-Cliffs electrical steel (US); nanocrystalline: Metglas / Proterial, Conway SC (US / JP)",
         verdict="KEEP as standard practice on MHD or bearing magnets."),
    dict(name="Halbach arrays (field kept on one side)",
         cost="mid (more NdFeB, precision assembly)", mass_space="can cut shield mass on the quiet side",
         abundance="NdFeB still China-heavy; US: MP Materials Fort Worth (partial, §8)",
         us="MP Materials (partial); assembly in US / allies",
         verdict="KEEP as a design option for MHD / bearings so the strong side faces the flow or the gap, and the quiet side faces the chips."),
    dict(name="Silicon steel (electrical steel)",
         cost="low", mass_space="heavy — use as a yoke, not a whole-package can",
         abundance="high", us="Cleveland-Cliffs (US)",
         verdict="KEEP for flux return on strong / DC fields (higher saturation ~1.8 T, A, handbook)."),
    dict(name="Nanocrystalline / amorphous alloys (Metglas, Finemet-class)",
         cost="mid–high", mass_space="thinner / lighter than Si steel for AC",
         abundance="speciality, available", us="Metglas Conway SC; allies (JP / EU)",
         verdict="KEEP for AC / PWM drive noise and as a lighter yoke option."),
    dict(name="Soft ferrites",
         cost="low–mid", mass_space="lighter than metal, poor for strong DC",
         abundance="high", us="Fair-Rite (NY); allies: TDK, Ferroxcube",
         verdict="KEEP for high-frequency EMI on pump / bearing drives. Not the main DC shield for MHD."),
    dict(name="Mu-metal / permalloy",
         cost="high", mass_space="dense (~8.7 g/cm³, A); saturates at relatively low B (~0.7 T, A, handbook) so it FAILS next to a strong MHD or magnetocaloric magnet",
         abundance="Ni is moderately abundant; speciality alloy", us="Carpenter (PA), Magnetic Shield Corp. (US)",
         verdict="KEEP only as a thin local can around lasers / latches AFTER distance + yoke have already weakened the field. SKIP as the primary shield on a strong magnet. Needs anneal after forming."),
    dict(name="Copper / aluminum eddy shields (AC only)",
         cost="low", mass_space="light, good in space for AC",
         abundance="high", us="plentiful US Cu and Al",
         verdict="KEEP for AC / switching fields (drive PWM, AC induction pumps). No help against a static or slowly varying DC field (MHD and many bearings)."),
    dict(name="Active cancellation coils (optionally latch-timed)",
         cost="mid (coils, sensors, power)", mass_space="coil mass + continuous power",
         abundance="Cu plentiful", us="US / allies",
         verdict="KEEP as a fallback / best-tier option if a residual varying field remains. Hook for a claim: the latch activity signal can pre-drive the coil when a predicted load step changes pump current. Does not recover usable net energy (the coil consumes power)."),
    dict(name="Superconducting shields (Meissner)",
         cost="very high", mass_space="cryocooler mass and power dominate",
         abundance="HTS / LTS speciality", us="US / allies makers exist",
         verdict="SKIP for this design. Conflicts with running hot (95–105 °C goal). Cryogenics are the opposite of a hot loop."),
]
out["shields"] = shields

# shield × magnet-use fit (short)
out["shield_with_use"] = {
    "MHD (strong DC / low-frequency)": "Distance + flux return (Si steel or nanocrystalline) + Halbach. Then a thin mu-metal or nano can around the optics if needed. Cu/Al only if the pump is induction/AC. Active coils as fallback. Superconducting: skip. Mu-metal next to the bore: skip (saturates).",
    "Magnetic bearings": "Same pattern at smaller field: distance + flux return + optional Halbach. Ferrites + Cu/Al for PWM. Mu-metal OK as a local can because bearing stray is usually weaker than MHD.",
    "Magnetocaloric (if anyone forced a facility unit)": "Large cycling fields: distance first; yokes; active coils. Still not recommended for the tower. Mu-metal saturates.",
    "Induction harvest": "Fights every shield: a good shield leaves almost nothing to harvest. Another reason harvest loses as a power source.",
}

# ---------------------------------------------------------------------------
# G. Store / convert magnetic fields to energy (1:32)
# ---------------------------------------------------------------------------
# Order-of-magnitude: tray ~126 kW; vibration harvest was 0.5–14.5 mW / tray.
# Stray-field harvest of the same class stays mW to maybe a few W if sloppy (A).
# Chip waste heat is the kW-class store source already.
out["magnetic_energy"] = dict(
    physics="A static magnet stores energy in its field, but you cannot continuously draw work from a field that is not changing. Only a changing field or relative motion induces a voltage (Faraday). That energy is taken from the thing that is already driving the change (pump inverter, AC line, spinning shaft). There is no free extra energy.",
    options=[
        dict(idea="Induction coils near pumps, a mechanical spinning part, or AC power lines",
             net="Energy recovered is a fraction of drive or line loss, at low coupler efficiency (A). It is a load on the same power you already paid for. It does not beat simply building a tighter magnetic circuit and a more efficient drive (less leakage in the first place). Keep only as a milliwatt-to-watt (A) supply for isolated sensors, same as vibration harvest (§20).",
             verdict="SKIP as a package / rack power source. Optional sensor power only."),
        dict(idea="Eddy-current heating of Cu/Al shields into a heat store",
             net="AC shield losses do become heat, and that heat can go into an Earth-side store in a cold climate. The heat is just a drive/inverter loss you would rather not have. It is a rounding error next to chip waste heat (kW vs likely watts or less, A). In space or desert, extra heat is a burden (you must radiate it). Deliberately making eddy heat to warm a store wastes electricity; a resistor would be simpler, and chip waste heat is already there (§29).",
             verdict="Do not design for this. A cold-climate store may incidentally receive that loss; do not claim it as a benefit."),
        dict(idea="Superconducting magnetic energy storage (SMES)",
             net="A real grid/facility technology (charge a superconducting magnet, ½LI², fast discharge). It is not 'harvesting stray fields'; you charge it from the grid or array. Needs cryogenics, which conflicts with a hot tower loop and adds mass and cooler power in space. Round-trip of the magnet can be high, but the cooler cost is not free.",
             verdict="SKIP for towers / packages. Site-level energy storage is prior art (batteries, flywheels, SMES); do not claim SMES as the invention."),
        dict(idea="Recovering energy absorbed by shields",
             net="DC shields redirect flux; they are not a continuous power tap. AC shields dissipate a little heat (see eddy item). Active cancellation consumes power; it does not generate a net surplus. You cannot drain a static shielded field as usable work on a continuous basis.",
             verdict="SKIP — no meaningful electrical recovery."),
    ],
    vs_not_wasting="In every case, cutting leakage (flux return, Halbach, efficient drives, distance) beats harvesting the leakage. The heat store should be fed by chip waste heat, which is orders of magnitude larger.",
)

# ---------------------------------------------------------------------------
# H. Best / mid / cheapest combos per environment (1:30: all worthwhile combos)
#     Chip limits unchanged (85 C DRAM) unless noted as a still-open gap.
# ---------------------------------------------------------------------------
# Space radiator numbers to cite
space_nums = {}
for T, key in ((45, "space_45C"), (60, "space_60C"), (80, "space_80C_needs_hot_cells")):
    space_nums[key] = dict(
        plain_ENV150=round(plain_m2_per_MW(T, 150)),
        his_ENV150=round(rad_m2_per_MW(T, env=150)),
        his_sunshade_OSR_ENV50=round(rad_m2_per_MW(T, env=50)),
        cut_vs_plain45_his_ENV50_pct=round(100 * (1 - rad_m2_per_MW(T, env=50) / plain_m2_per_MW(45, 150)), 1),
    )
# 95/105 still need cell rating (optional-suggested goal, not enabled by these methods)
for T in (95, 105):
    space_nums["space_%dC_needs_cell_rating" % T] = dict(
        his_sunshade_OSR_ENV50=round(rad_m2_per_MW(T, env=50)),
        cut_vs_plain45_pct=round(100 * (1 - rad_m2_per_MW(T, env=50) / plain_m2_per_MW(45, 150)), 1),
        note="These loop temperatures need a real 95–105 C cell/latch rating, which the methods in this screen do not by themselves provide.",
    )
out["space_radiator_numbers"] = space_nums

# Desert TB/s from existing hot_combo (chip limit unchanged)
best_name = "best (all: ribbed the shapes + predictive + tray)"
mid_name = "mid (the shapes + predictive + tray)"
cheap_name = "cheapest (rect4 + tray lasers)"
g2 = hc["sim"]["Gen-2|ceiling"]
g1 = hc["sim"]["Gen-1|today"]
out["existing_hot_loop_TBs"] = {
    "Gen-2_ceiling": {n: {t: (g2[n][t]["TBs"] if g2[n][t] else None) for t in g2[n]} for n in (best_name, mid_name, cheap_name)},
    "Gen-1_today": {n: {t: (g1[n][t]["TBs"] if g1[n][t] else None) for t in g1[n]} for n in (best_name, mid_name, cheap_name)},
}

combos_env = {
    "space": dict(
        best=dict(
            parts=["the best hot-loop methods (ribbed shapes + predictive + tray lasers)",
                   "the radiator stack (ceramic high-ε, latch-predicted PCM store already in the 0.839 factor, pointing)",
                   "sunshade + low-α OSR / solar-selective coat (ENV ~50, A)",
                   "vacuum around glass prism faces",
                   "pumps: MHD liquid-metal loop and/or magnetic bearings on any remaining rotating machines",
                   "field control: distance (magnets on the tray, not the tower) + flux return + Halbach; local mu-metal/nano can around lasers/latches if needed; Cu/Al for AC drives",
                   "latch-timed piezo valves and the latch-error-steered aligner (already kept)",
                   "optional latch-timed active cancellation if residual AC/varying field remains"],
            why="Biggest radiator cut available WITHOUT raising the chip temperature limit: at 45 C, plain 1,607 m²/MW → the+shade/OSR %s m²/MW (%s %% cut). At 60 C (hot loop, still 85 C chips) %s m²/MW (%s %% cut). MHD/bearings add reliability and low vibration, not TB/s. Field control protects optics." % (
                space_nums["space_45C"]["his_sunshade_OSR_ENV50"],
                space_nums["space_45C"]["cut_vs_plain45_his_ENV50_pct"],
                space_nums["space_60C"]["his_sunshade_OSR_ENV50"],
                space_nums["space_60C"]["cut_vs_plain45_his_ENV50_pct"],
            ),
            skip_here=["animal materials (outgas / fail in vacuum)", "magnetocaloric on package", "induction harvest for power", "SMES / superconducting shields (cryo vs hot loop)", "covers on chips", "eddy heating as a heat source"]),
        mid=dict(
            parts=["the mid methods (shapes + predictive + tray)", "the radiator stack + sunshade/OSR",
                   "conventional pumps with magnetic bearings (skip Ga / MHD if supply or corrosion is a concern)",
                   "distance + Si-steel flux return (no Halbach, no mu-metal can unless measured stray requires it)"],
            why="Most of the radiator cut, less specialty magnet hardware."),
        cheapest=dict(
            parts=["the cheapest methods (rect4 + tray lasers)", "sunshade or at least a low-α coat",
                   "distance / geometry only for any magnets", "standard pumps"],
            why="Still a large space-area cut from shade/OSR + the existing radiator methods; no new magnet types required."),
    ),
    "desert_hot_climate": dict(
        best=dict(
            parts=["the best methods on a 55–60 C dry-cooler loop (Gen-2 best 6,341 TB/s at 60 C vs 15,778 at 30 C — slower, but no chiller / no water)",
                   "white ceramic / OSR roof and enclosure skin (NOT on chips)",
                   "paraffin or salt-hydrate PCM store for peaks and heat export",
                   "mineral wool / perlite / basalt-fibre store insulation",
                   "optional mag bearings on pumps (life, dust seals); distance + flux return if magnets are used"],
            why="The methods add ~10 % speed at a hot inlet (§28.2). Sunshade-on-radiator is a space lever; on Earth the coating helps the building, not the chip rating. No combination in this screen opens an 80 C loop or raises the 85 C memory limit."),
        mid=dict(parts=["the mid methods", "paraffin PCM", "mineral wool", "standard pumps"], why="Same loop physics, fewer options to qualify."),
        cheapest=dict(parts=["rect4 + tray", "water tank store if the loop stays <100 C", "perlite / mineral wool"],
                      why="Plentiful, cheap, no animal-product handling."),
    ),
    "temperate_datacentre": dict(
        best=dict(
            parts=["stay on a ~30 C loop for speed (15,778 TB/s best combo)", "the methods for yield and margin",
                   "magnets only if they earn their keep as pump bearings", "field control only then (distance + yoke)"],
            why="Running hot here costs a lot of TB/s for little site benefit. Do not add magnetocaloric, harvest, SMES, or animal materials."),
        mid=dict(parts=["the mid methods, 30–45 C loop"], why=""),
        cheapest=dict(parts=["current cheapest build; no new magnet or animal features"], why=""),
    ),
    "cold_climate": dict(
        best=dict(
            parts=["reverse-mode heat reuse into water / paraffin / salt-hydrate stores (§29)",
                   "mineral wool / perlite / aerogel store insulation; down feathers only as an optional Earth organic alternate if fire and moisture are controlled",
                   "the methods on a 45–60 C loop only when the heat sale / reuse is worth the TB/s drop",
                   "do not use eddy-current or magnetic 'heating' — chip waste heat is the store's source"],
            why="Heat reuse is the win, not magnetic energy conversion."),
        mid=dict(parts=["45 C loop", "paraffin or water store", "mineral wool"], why=""),
        cheapest=dict(parts=["water store + mineral wool / perlite", "the cheapest methods"], why=""),
    ),
}
out["best_mid_cheap_by_environment"] = combos_env

out["also_worth_including_as_embodiments"] = [
    "MHD no-moving-parts liquid-metal loop (space / rugged), with distance + yoke + Halbach and a local optics can",
    "Magnetic bearings on pumps (space, low vibration for optics)",
    "Latch-timed active cancellation as a dependent (the hook is the latch signal), only if residual varying field remains",
    "Sunshade + OSR / solar-selective coatings (space; Earth roofs)",
    "Wavelength / frequency plan as a high-T optical-margin alternate",
    "Ultrasonic boiling for two-phase / space (already §20)",
    "Tallow / lard as a sealed, stabilised Earth-store PCM alternate (abundant-material variant); down as optional Earth-store insulation",
    "MRAM-style high-temperature hold cell as an implementation option of the 'magnets' direction for the latch only (known memory class; hook is use with HoldGate). This still does not rate the DRAM array, lasers or detectors to 105 C.",
]
out["skip_outright"] = [
    "Explosives / propellants / gunpowder in any form near the hardware",
    "Magnetocaloric cooling of the towers or package",
    "Induction / magnetic-field harvest as a power source; SMES as a tower/package store; recovering 'stored' static fields as free energy",
    "Superconducting shields (cryo vs hot loop)",
    "Mu-metal as the primary shield on a strong MHD magnet (saturates)",
    "Phononic insulation inside the die; thermoacoustic package coolers",
    "Covers or foil on chips",
    "Animal materials in space, vacuum, on packages, or unsealed; skins / leather / collagen for any thermal or magnetic role",
    "Deliberate eddy-current heating to feed stores",
    "Claiming these methods, by themselves, as a complete way to rate DRAM cells at 95–105 C",
]

out["space_benefits_most"] = dict(
    answer="Yes — space benefits most from the methods that actually work (sunshades / OSR, the already-stacked radiator and heat store, no-lube magnetic bearings, optional MHD, vacuum for glass faces). Desert / hot-climate Earth gains the ~10 % hot-loop speed from the existing methods and the ability to skip chillers, but the 85 C memory limit still caps the loop (nothing here runs at 80 C). Cold-climate Earth gains heat reuse, not magnet energy. The still-open 95–105 C cell-rating gap, if it were ever solved with a real cell/latch means, would also help space the most (radiator area falls steeply with T⁴).",
    honestly_enough_to_credit_hot_tower_to_Design="project has now given specific approaches (sound/frequency, solar, safe endothermic analogs, magnets, shielding, animal-store materials, field-to-energy). Those approaches are the direction and can support claims to THOSE mechanisms applied to the towers, latches and radiators. They are not, on the engineering evidence in this screen, a complete enabling means for 'memory towers rated 95–105 C': they cool, store, shade, pump and shield; they do not show a DRAM cell holding data at 105 C. The GOAL remains optional-suggested. Counsel should split inventorship that way and not over-claim.",
)

# ---------------------------------------------------------------------------
# I. Inventorship / coverage flags (for the audit)
# ---------------------------------------------------------------------------
out["lab_proof_candidates"] = [
    "Sunshade / OSR ENV reduction on a representative orbit or thermal-vac test (A: ENV 150→50)",
    "Stray-field map at the lasers / latches with MHD or bearing magnets + yoke + Halbach + distance (needed before any mu-metal can is sized)",
    "GaInSn MHD pump compatibility, barriers against Al attack, and optical bit-error rate in the residual field",
    "If an MRAM-style HoldGate cell is pursued: retention at 95–105 C, and field immunity of neighbouring optics",
    "Sealed tallow PCM aging (rancidity, melt-point drift) only if that Earth-store alternate is actually used",
]

json.dump(out, open(os.path.join(R, "hot_approaches_screen.json"), "w"), indent=1)
# brief stdout
print("SOLAR CHECK", out["solar_second_check"])
print("RAD 45 ENV50", rad_m2_per_MW(45, env=50), "cut", space_nums["space_45C"])
print("RAD 60 ENV50", space_nums["space_60C"])
print("RAD 80 ENV50", space_nums["space_80C_needs_hot_cells"])
print("RAD 95/105 ENV50", space_nums["space_95C_needs_cell_rating"], space_nums["space_105C_needs_cell_rating"])
print("COMBOS", len(combo_rows))
print("OK")
