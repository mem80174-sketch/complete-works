#!/usr/bin/env python3
# Step 4 cross-application sweep: Bundle 09 (64/235,176) new materials + non-solid substance classes
# across remaining filed/unfiled families OUTSIDE Bundles 10 and 11.
# Private. Mode 600. All numbers are FIRST-ORDER PHYSICS MODELS or carried from Bundle 09's own
# first-order modeling summary. Nothing here is a lab, field, or flight measurement.
import json, math, os, hashlib

OUT = "/workspace/legal/step4-bundle09-new-mats-sweep-2026-12-27"
os.umask(0o077)

SIGMA = 5.670374419e-8  # W/m2/K4

# ---------------------------------------------------------------- material systems
MATS = [
 dict(id="M1", name="Tier C slag-basalt braided core + 1-3 wt% La/Ce ceramic, ion-peened skins", src="B09 [0008],[0012]-[0014]", heavy=False),
 dict(id="M2", name="Tier M woven high-silica (SiO2)/SiC mesh hot face + slag-basalt backing", src="B09 [0008],[0015]-[0016]", heavy=False),
 dict(id="M3", name="Tier M+ hermetically encapsulated 5-15 vol% W/WC wear hybrid", src="B09 [0008],[0017]", heavy=True),
 dict(id="M4", name="Tier P graded-Z shield: H-rich/B-10 + ~2.0 wt% piano-key Gd2O3 / La-Ce SiC / W-WB4 / ion-peened skin", src="B09 [0008],[0018]", heavy=True),
 dict(id="M5", name="Noble-gas (Ar+/He+) ion-peened 98.5-99.4% TD skin (pinhole/ingress closure)", src="B09 [0021]", heavy=False),
 dict(id="M6", name="Hot-cold hybrid: ceramic outer + cryogenic-ductile FCC liner (304L/316L/Cu/Al-Li)", src="B09 [0026]-[0027]", heavy=False),
 dict(id="M7", name="Quick-fab precast wall 700A / regolith-basalt space vault 700B", src="B09 FIG. 7, [0028]", heavy=False),
 dict(id="N1", name="Non-solid: liquids (water, brine, dielectric ester, liquid coolants, cryogens)", src=" item 8; A8 ", heavy=False),
 dict(id="N2", name="Non-solid: gases (air, noble gases, hydrogen, nitrogen)", src=" item 8", heavy=False),
 dict(id="N3", name="Non-solid: plasmas (ionized gas)", src=" item 8 (non-solids); plasma named  as sim sub", heavy=False),
 dict(id="N4", name="Non-solid: phase-change media (paraffin, salt hydrate, molten salt, metallic PCM)", src="non-solid combo/hybrid class; HelioMesh PCM 208", heavy=False),
 dict(id="N5", name="Non-solid: pastes, gels, slurries", src=" item 8", heavy=False),
 dict(id="N6", name="Non-solid/clear: clear things (glass, clear carriers) and combos/hybrids", src=" item 8", heavy=False),
]

# ---------------------------------------------------------------- portfolio hosts (grounded)
HOSTS = [
 # HelioMesh / Space Spiders 64/225,565
 dict(id="H01", dom="HelioMesh / Space Spiders (64/225,565)", name="Collector satellite structural frame 202 and multi-source collector backing", src="B03 Part XII [0059]"),
 dict(id="H02", dom="HelioMesh / Space Spiders (64/225,565)", name="Shadow-facing radiator panels 210 + liquid/two-phase cooling manifold 212", src="B03 [0058], lines on radiator 210 / manifold 212"),
 dict(id="H03", dom="HelioMesh / Space Spiders (64/225,565)", name="PCM thermal buffer 208 (paraffin, molten salts, metallic alloys)", src="B03 [0058]-[0059]"),
 dict(id="H04", dom="HelioMesh / Space Spiders (64/225,565)", name="Potted tamper-protection vaults 306/308 and vacuum-channel rad-hard control electronics 1900", src="B03 Part X [0054], [0058]"),
 dict(id="H05", dom="HelioMesh / Space Spiders (64/225,565)", name="Civilian space aid unit 1400 / docked crew safe-haven 1004 with corner water-wall shield 1006", src="B03 Part VII"),
 dict(id="H06", dom="HelioMesh / Space Spiders (64/225,565)", name="Space rescue spider unit 2080 (return, haven, ferry modes)", src="B03 Part XI"),
 dict(id="H07", dom="HelioMesh / Space Spiders (64/225,565)", name="Reflector swarm mirror films 402 (aluminized/silvered polyimide, ultra-thin glass)", src="B03 [0059]"),
 dict(id="H08", dom="HelioMesh / Space Spiders (64/225,565)", name="Lunar polar ice ISRU + enclosed solar-thermal regolith sintering station 1800", src="B03 Part IX [0053]"),
 dict(id="H09", dom="HelioMesh / Space Spiders (64/225,565)", name="Solar-electric orbital delivery tug: Al-Li bus 1710, composite-overwrapped tanks 1720, Hall/ion thrusters 1750", src="B03 Part VIII"),
 dict(id="H10", dom="HelioMesh / Space Spiders (64/225,565)", name="Regional ground receiver hubs 800 + desalination flex loads 810", src="B03 Part V"),
 # Marine
 dict(id="R01", dom="Marine & underwater barge tunnels (Bundle 005 64/224,727)", name="Mobile submerged dry tunnel section: ring-stiffened circular pressure hull 13012", src="B005 Part II"),
 dict(id="R02", dom="Marine & underwater barge tunnels (Bundle 005 64/224,727)", name="Tunnel end joints: Gina-type compression gasket 13031, joint chamber 13032", src="B005 Part II"),
 dict(id="R03", dom="Marine & underwater barge tunnels (Bundle 005 64/224,727)", name="Outer hexagonal trim cells 13020 (flood/blow) + fixed ballast 13060/13061", src="B005 Part II"),
 dict(id="R04", dom="Marine & underwater barge tunnels (Bundle 005 64/224,727)", name="Faceted / storm-sheltering vessel hulls with hexagonal cell compartments", src="B005 Part I"),
 dict(id="R05", dom="Marine & underwater barge tunnels (Bundle 005 64/224,727)", name="Anatomy-derived baleen-type fringe screen + turbinate regenerative inlet", src="B005 Part IV"),
 dict(id="R06", dom="Marine (PPA-2 64/204,951; PPA-3 64/204,976)", name="Floating fibre-reinforced ice module / foam-cored pontoon; laser-welded steel sandwich hulls", src="Day-one audit ledger rows 2-3"),
 dict(id="R07", dom="Marine (PPA-19 64/209,179)", name="Coastal protection: wall/breakwater, pile belt, surge barrier", src="PPA-19 [0016]"),
 # Oil
 dict(id="O01", dom="Oil & remediation (Bundle 08 64/235,175)", name="Horizontal staged-vacuum sawtooth chambers 200 (hot wall, drip corner)", src="B08 [0007]"),
 dict(id="O02", dom="Oil & remediation (Bundle 08 64/235,175)", name="All-electric charged-mesh cascade: graded conductive ceramic/SiC meshes 306-310", src="B08 [0009]"),
 dict(id="O03", dom="Oil & remediation (Bundle 08 64/235,175)", name="600 C dual-layer ceramic nanofilter 500 (Al2O3-ZrO2 on porous SiC)", src="B08 [0011]"),
 dict(id="O04", dom="Oil & remediation (Bundle 08 64/235,175)", name="Buried corrosion-resistant vaults for refinery modules (5.8)", src="B08 [0046]"),
 dict(id="O05", dom="Oil & remediation (Bundle 08 64/235,175)", name="Front-end brine/electric pre-stripper 104 + byproduct leach (V, Ni, La, Ce)", src="B08 [0008],[0012]"),
 dict(id="O06", dom="Oil & remediation (#451 64/227,083)", name="Legacy pond-ash remediation add-on 410-416 and sub-furnace ash sifter", src="#451 spec [0020], claim 5"),
 # Energy
 dict(id="E01", dom="Energy / power / thermal (Bundle 07 64/234,306)", name="Hexformer hardened grid transformer vault, dielectric ester tank, salt-thermal jacket 614", src="B07 FIG. 6"),
 dict(id="E02", dom="Energy / power / thermal (Bundle 07 64/234,306)", name="3-stage cascaded hybrid power: SOFC, molten-salt Al-S pack, Al-Air cassette", src="B07 FIG. 2"),
 dict(id="E03", dom="Energy / power / thermal (PPA-4 64/204,991)", name="Co-located power island + compute campus, warm-water closed-loop cooling and heat export", src="PPA-4 title"),
 dict(id="E04", dom="Energy / power / thermal (PN-6 64/209,228; PN-7 64/209,246)", name="Steam-riser heat-pump retrofit; flood-water heat sink with protective mats; fibre-ice store", src="PN-6, PN-7 openings"),
 dict(id="E05", dom="Energy / power / thermal (Bundle 004 64/224,725)", name="Earth-sheltered data centers, desiccant cooling, hybrid store, pipe protection", src="Bundle 004 title"),
 dict(id="E06", dom="Energy / power / thermal (#451 64/227,083; #453 64/228,045)", name="Closed-loop coal-stack/sub-furnace refinery retrofit; tiered graphite-free steel recovery furnace", src="Day-one audit rows 52, 54"),
 # Infrastructure
 dict(id="I01", dom="Infrastructure / construction (Bundle 07 64/234,306)", name="Steel-core / pre-tensioned braided hex-basalt rebar + 45Q carbonated precast; Cushion+Wall panel", src="B07 FIG. 5, claims 17-20"),
 dict(id="I02", dom="Infrastructure / construction (PPA-19 64/209,179)", name="Modular self-building factory, additive construction of facility structures", src="PPA-19 title"),
 dict(id="I03", dom="Infrastructure / construction (PPA-6 64/205,021)", name="Multi-fab industrial park, standard modular fab-shell kit, shared precast yard", src="PPA-6 title"),
 dict(id="I04", dom="Infrastructure / construction (Bundle 002 64/224,720)", name="Acoustic noise-reshaping architectural walls; EV command / autonomous construction fleet", src="Bundle 002 Parts III, VI"),
 # Medical / consumer
 dict(id="C01", dom="Medical / consumer / everyday (Bundle 002 64/224,720)", name="Autonomous medical scanning robot shell", src="Bundle 002 Part IV"),
 dict(id="C02", dom="Medical / consumer / everyday (Bundle 002 64/224,720)", name="Elder Freedom ultralight waterproof wearable", src="Bundle 002 Part XI"),
 dict(id="C03", dom="Medical / consumer / everyday (Bundle 09 scope)", name="Medical radiotherapy / NDT room shielding (facility walls, not body contact)", src="B09 [0006]"),
 dict(id="C04", dom="Medical / consumer / everyday (PPA-1 64/204,907)", name="Self-propelled long-body service and care vehicle with deployable work bay", src="PPA-1 title"),
 dict(id="C05", dom="Medical / consumer / everyday (Bundle 002 64/224,720)", name="Non-lethal harden-on-command protective armor; reconfigurable fluid-gel media", src="Bundle 002 Parts VII, VIII"),
 # Compute already in Bundle 10 - excluded from ranking but matrix covers it for completeness
 dict(id="X01", dom="EXCLUDED - compute/console (Bundle 10 scope)", name="Compute, chip, console hardware (handled in Bundle 10 new-mats work)", src="Parent scope"),
 dict(id="X02", dom="EXCLUDED - rockets (Bundle 11 scope)", name="Rocket, nozzle, skirt, drop pods, catcher (handled in Bundle 11 new-mats work)", src="Parent scope"),
]

# ---------------------------------------------------------------- verdict rules
# verdict codes: H = helps, C = conditional/minor, N = neutral/no benefit, X = hurts or disqualified
def verdict(m, h):
    mid, hid = m["id"], h["id"]
    dom = h["dom"]
    if hid in ("X01", "X02"):
        return "S", "Out of scope for this sweep (covered by the Bundle 10 / Bundle 11 new-mats work)."
    heavy = m["heavy"]
    # mass-critical orbital surfaces
    if hid in ("H07",) and mid in ("M1","M2","M3","M4","M5","M6","M7"):
        return "X", "Reflector films are ultra-light; any ceramic panel or shield adds mass and blocks reflection. Keep films; at most a thin clear protective coat (N6)."
    if hid in ("H01","H02","H09") and mid in ("M3","M4"):
        return "X", "Heavy tungsten phases on large orbital areas cost launch mass; localize Tier P/M+ to small avionics vaults only."
    if hid == "H02" and mid in ("M1","M7"):
        return "C", "Structural ceramic is heavier than radiator sheet and adds conduction resistance; only as a debris/thermal armor strip, not the radiating face."
    if hid == "H02" and mid == "M2":
        return "H", "Woven high-silica/SiC mesh can serve as a flexible, high-temperature, deployable radiator face if coated for high IR emissivity; needs emissivity test."
    if hid == "H02" and mid in ("N1","N4"):
        return "H", "Liquid / two-phase loop already feeds radiator 210; PCM buffers eclipse cycles."
    if hid == "H02" and mid in ("N2","N3","N5"):
        return "N", "Gas, plasma or paste fill does not improve radiator rejection."
    if hid == "H03" and mid == "N4":
        return "H", "PCM is the host's own buffer; ceramic containment shell stops leak/creep of molten PCM."
    if hid == "H03" and mid in ("M1","M2","M5"):
        return "H", "Ion-peened closed-pore ceramic shell encapsulates PCM and survives hot-cold cycling."
    if hid == "H03" and heavy:
        return "X", "Heavy phases add mass to a thermal buffer with no thermal-storage gain."
    if hid in ("H04",) and mid == "M4":
        return "H", "Localized graded-Z vault around controllers/avionics; piano-key Gd + B-10 + W stopper."
    if hid in ("H04",) and mid == "M5":
        return "H", "Ion-peened skin cuts pinhole radiation streaming (B09: 11.14% to 0.85%)."
    if hid == "H06" and mid == "M3":
        return "X", "Heavy tungsten wear phase on the spider body adds launch mass with no wear duty."
    if hid == "H06" and mid == "M4":
        return "C", "Only as a small localized crew-haven vault liner inside the spider; a whole-body Tier P shell (200 kg/m2) is disqualified on launch mass."
    if hid == "H05" and mid == "M4":
        return "H", "Crew shelter storm vault; complements corner water-wall 1006 (water stays primary hydrogenous shield, Tier P adds refractory high-Z backing)."
    if hid in ("H05","H06") and mid in ("M1","M2","M7"):
        return "H", "Regolith-basalt / ceramic habitat shell (700B) for structural and thermal protection."
    if hid in ("H05","H06") and mid == "N1":
        return "H", "Water-wall shield 1006 is already a liquid hydrogenous shield."
    if hid == "H08" and mid in ("M2","M1"):
        return "H", "Sintering hood and furnace lining see high heat; Tier M hot face fits."
    if hid == "H08" and mid in ("M3","M4"):
        return "C", "Heavy phases only if local radiation shelter needed; mass delivered from Earth is costly, regolith is local."
    if hid == "H09" and mid == "M6":
        return "H", "Cryogenic tank hybrid wall: ceramic outside, FCC liner fluid side (B09 [0027])."
    if hid == "H09" and mid in ("N1","N2"):
        return "C", "Propellants are the fluid; no new material benefit beyond containment."
    if hid == "H10" and mid in ("M1","M7"):
        return "H", "Ground hub foundations/enclosures: corrosion-proof ceramic precast."
    if hid == "H10" and heavy:
        return "N", "No radiation need at ground receiver hubs."
    # marine
    if hid == "R01" and mid == "M1":
        return "H", "Corrosion-proof liner/skin or composite shell segments; pressure boundary must keep a ductile liner until ceramic pressure-hull tests exist."
    if hid == "R01" and mid == "M5":
        return "H", "Closed-pore skin blocks salt-water ingress (B09 [0014])."
    if hid == "R01" and heavy:
        return "X", "Tungsten adds mass and cost with no marine benefit; galvanic/oxidation concerns in seawater for bare W."
    if hid == "R02" and mid == "M2":
        return "C", "Woven mesh can reinforce a flexible elastomeric joint seal as a fabric ply; rigid ceramic would stop the gasket compressing. Needs seal-compression test."
    if hid == "R02" and mid in ("M1","M3","M4","M7"):
        return "X", "Rigid panels cannot replace a compressible Gina-type gasket."
    if hid == "R02" and mid in ("N5",):
        return "C", "Sealant paste/gel as secondary joint filler only."
    if hid == "R03" and mid in ("N1","N2"):
        return "H", "Trim cells already work by flood/blow; fluid-gas mix sets trim. Materials change is the cell wall, not the fluid."
    if hid == "R03" and mid in ("M1","M5"):
        return "C", "Ceramic-lined trim cell walls resist corrosion; mass of ceramic vs steel wall must be checked against trim margin."
    if hid == "R03" and heavy:
        return "X", "Heavy phases reduce buoyancy margin."
    if hid in ("R04","R06","R07") and mid in ("M1","M5"):
        return "H", "Marine hull/deck/coastal structure named in B09 [0029] and claim 23; corrosion-proof facing."
    if hid in ("R04","R06","R07") and heavy:
        return "X" if hid != "R07" else "N", "Weight-sensitive floating structures; heavy phases hurt or give nothing."
    if hid == "R05" and mid == "M2":
        return "C", "Woven mesh could be a durable fringe-screen fabric; filtration performance untested."
    # oil
    if hid in ("O01",) and mid in ("M1","M2"):
        return "H", "Hot chamber walls/floors: ceramic resists sour corrosion; Tier C covers ~370 C crude service, Tier M for hotter zones."
    if hid == "O01" and mid == "M3":
        return "C", "Only for erosive slurry zones; W adds cost."
    if hid == "O02" and mid == "M2":
        return "C", "Host already uses graded conductive ceramic/SiC meshes; B09 woven SiC mesh is an alternate mesh feedstock, incremental."
    if hid == "O02" and mid in ("N1",):
        return "H", "Crude itself is the working liquid; naphtha reflux is a liquid separation aid."
    if hid == "O03" and mid == "M5":
        return "X", "Ion-peening closes pores (B09: residual porosity cut 76.9-88.0%); on the active 20 nm filter layer that destroys filtration flux. Use peening only on housings/seals."
    if hid == "O03" and mid == "M2":
        return "C", "Filter already uses a porous sintered SiC backbone; B09 woven SiC mesh is an alternate support feedstock only, incremental."
    if hid == "O04" and mid in ("M1","M5","M7"):
        return "H", "Buried vault walls in wet soil/groundwater: B09 [0028] buried vaults."
    if hid == "O04" and mid == "M4":
        return "N", "No radiation duty in refinery vaults."
    if hid == "O05" and mid in ("M1","M2"):
        return "C", "Acid/alkali leach vessels: ceramic lining resists corrosion; La/Ce dopant is not shown to be catalytic here."
    if hid == "O05" and mid in ("N1","N5"):
        return "H", "Brine and leach slurries are the working non-solids."
    if hid == "O06" and mid in ("M2","N5"):
        return "C", "Woven mesh as ash dewatering/sifting screen; slurry handling."
    if hid == "O06" and heavy:
        return "N", "No benefit."
    # energy
    if hid == "E01" and mid in ("M1","M7"):
        return "H", "Non-magnetic, fire-resistant vault; replaces/augments hex-basalt concrete vault facing; buried cable coverings."
    if hid == "E01" and mid == "N1":
        return "H", "Dielectric ester is the insulating liquid already used."
    if hid == "E01" and mid == "N4":
        return "H", "Salt-thermal jacket 614 is a thermal store; PCM pairing."
    if hid == "E01" and mid == "M4":
        return "N", "No radiation duty."
    if hid == "E02" and mid == "M2":
        return "H", "SOFC hot bay / high-temp insulation surrounds; Tier M tolerates oxidizing heat."
    if hid == "E02" and mid == "N4":
        return "H", "Molten-salt pack heat retention."
    if hid == "E02" and heavy:
        return "N", "No benefit."
    if hid in ("E03","E04","E05") and mid in ("M1","M5","M7"):
        return "H", "Buried/earth-sheltered/water-side structures: corrosion-proof ceramic."
    if hid in ("E03","E04") and mid in ("N1","N4"):
        return "H", "Warm-water loops, ice stores and PCM are the thermal non-solids."
    if hid in ("E03","E04","E05") and heavy:
        return "N", "No benefit."
    if hid == "E06" and mid == "M2":
        return "H", "Furnace/stack hot faces 1,050-1,550 C are Tier M's design envelope."
    if hid == "E06" and mid == "M1":
        return "C", "Only below ~800-880 C (basalt softening)."
    if hid == "E06" and mid == "M3":
        return "C", "Erosive hot zones only; cost."
    # infrastructure
    if hid == "I01" and mid == "M1":
        return "C", "Bundle 07 already claims braided hex-basalt rebar in 45Q concrete; B09 adds La/Ce ceramic matrix + ion-peened skin. Incremental improvement, watch overlap."
    if hid == "I01" and mid == "M7":
        return "H", "Quick-fab precast wall 700A pairs ceramic face sheets with 45Q concrete and slag-basalt rebar grid."
    if hid in ("I02","I03") and mid in ("M1","M7","M2"):
        return "H", "Factory/fab shells, precast yard products, fire-rated walls."
    if hid == "I04" and mid in ("M1",):
        return "C", "Ceramic wall mass helps sound insulation (mass law) but rigid dense face reflects sound; acoustic benefit unmodeled."
    if hid == "I04" and heavy:
        return "N", "No benefit."
    # medical
    if hid in ("C01","C02","C04","C05") and heavy:
        return "X", "Heavy metals (W, and Gd-bearing shields) excluded from body-contact / wearable / consumer items for safety and weight."
    if hid in ("C01","C04") and mid in ("M1",):
        return "C", "Light, cleanable, fire-resistant shell; modest value."
    if hid == "C02" and mid in ("M1","M2"):
        return "X", "Ceramic is rigid; a wearable needs flexible textile. Only flexible woven silica fabric as a fire-resistant layer is plausible."
    if hid == "C03" and mid == "M4":
        return "H", "Lead-free radiotherapy/NDT room shielding is a named B09 use [0006]."
    if hid == "C05" and mid == "M1":
        return "C", "Hard ceramic strike face possible; weight vs current armor unmodeled."
    # non-solids generic
    if mid == "N3":
        return "N", "Plasma is a process/propulsion medium, not a structural or lining material for this host; no first-order benefit identified."
    if mid == "N6":
        return "C", "Clear covers/windows only where optical access is needed."
    if mid in ("N2",) :
        return "C", "Gas as purge/insulation/ballast only."
    if mid in ("N5",):
        return "C", "Paste/gel as sealant, thermal interface or fill only."
    if mid in ("N1","N4"):
        return "C", "Liquid/PCM useful only where the host has a thermal or ballast loop."
    if mid == "M6":
        return "C", "Hot-cold hybrid only where cryogenic fluid contact exists."
    if mid == "M7":
        return "C", "Precast wall form only for structures."
    if mid == "M5":
        return "C", "Skin densification helps wherever ingress or pinholes matter."
    if heavy:
        return "N", "No identified benefit."
    return "C", "Possible but not a leading pairing."

matrix = []
for h in HOSTS:
    for m in MATS:
        v, why = verdict(m, h)
        matrix.append(dict(host=h["id"], host_name=h["name"], domain=h["dom"], material=m["id"], material_name=m["name"], verdict=v, reason=why))

# ---------------------------------------------------------------- first-order physics models
def r4(x): return round(x, 4)
models = {}

# 1. Areal mass comparison (carried from B09 tile data)
tile_area_m2 = (12*0.0254)**2
models["areal_mass"] = dict(
  note="Carried from B09 [0014]: 12x12x1/4 in Tier C tile 1.62 kg vs A36 4.63 kg. Same thickness only; pressure-design thickness may differ.",
  tierC_kg_m2=r4(1.62/tile_area_m2), A36_kg_m2=r4(4.63/tile_area_m2),
  tierC_vs_A36_mass_pct=r4(100*(1.62/4.63 - 1)))

# 2. Orbital mass penalty of Tier P shield (20 g/cm2 = 200 kg/m2, B09 benchmark)
tierP_areal = 200.0
cases = {"small avionics vault 0.25 m2": 0.25, "controller vault 1 m2": 1.0, "crew shelter 20 m2": 20.0, "whole collector face 100 m2": 100.0}
models["orbital_tierP_mass"] = dict(
  note="Tier P benchmark areal density 20.0 g/cm2 from B09 [0008]. Launch-mass penalty = areal density x area. First-order.",
  kg_per_m2=tierP_areal,
  cases={k: r4(v*tierP_areal) for k, v in cases.items()})

# 3. Radiator: Stefan-Boltzmann rejection, flexible woven mesh radiator vs rigid panel
def q_rad(T, eps, Tspace=3.0): return eps*SIGMA*(T**4 - Tspace**4)
rad = {}
for T in (300.0, 350.0, 400.0):
    rad[f"{int(T)} K"] = {f"eps {e}": r4(q_rad(T, e)) for e in (0.60, 0.80, 0.90)}
models["radiator_rejection_W_m2"] = dict(
  note="One-sided rejection to 3 K sink. Emissivities ASSUMED (0.60 uncoated ceramic-ish, 0.80-0.90 high-emissivity coating). Emissivity of B09 woven mesh is UNMEASURED.",
  values=rad,
  heat_1kW_area_m2_at_350K={f"eps {e}": r4(1000.0/q_rad(350.0, e)) for e in (0.60, 0.80, 0.90)})

# 4. PCM thermal buffer
pcm = {"paraffin": (150, 250), "salt hydrate": (200, 350), "metallic PCM": (100, 300)}
models["pcm_storage"] = dict(
  note="Latent heat ranges are PUBLIC published ranges (Wikipedia PCM table, as logged in private media bars). Per 100 kg PCM. Ceramic containment shell mass not included.",
  MJ_per_100kg={k: [v[0]*100/1000, v[1]*100/1000] for k, v in pcm.items()})

# 5. Marine: hull skin mass swap and buoyancy effect per m2 of skin (same thickness assumption)
rho_sw = 1025.0
m_c = 1.62/tile_area_m2; m_s = 4.63/tile_area_m2
models["marine_skin_buoyancy"] = dict(
  note="Per m2 of 1/4 in skin, same thickness. Displaced-water mass unchanged for same outer volume, so lighter skin adds net buoyancy equal to mass saved. Ceramic pressure-hull thickness equivalence NOT established.",
  mass_saved_kg_m2=r4(m_s - m_c),
  added_net_buoyancy_N_m2=r4((m_s - m_c)*9.80665))

# 6. Trim cell fluid-gas mix density
mix = {}
for f in (0.0, 0.25, 0.5, 0.75, 1.0):  # water fraction
    rho = f*rho_sw + (1-f)*1.2
    mix[f"water fraction {f:.2f}"] = r4(rho)
models["trim_cell_mix_density_kg_m3"] = dict(note="Linear mixture of seawater 1025 kg/m3 and air ~1.2 kg/m3. Public physics.", values=mix)

# 7. Oil chamber wall temperature fit
models["oil_temperature_fit"] = dict(
  note="B08 chamber temps: ~100 C condensation zones, ~281 C deep-vacuum VGO flash, cake finisher 480-505 C, nanofilter rated 600 C. B09 Tier C continuous air 750-880 C; Tier M 1,050-1,550 C.",
  conclusion="Tier C envelope covers all listed Bundle 08 process temperatures; Tier M only needed for fired furnace/FCC hot faces or #451/#453 furnace zones.")

# 8. Filter porosity caution
models["filter_peening_caution"] = dict(
  note="B09 ion-peening cuts residual porosity 76.9-88.0% [0021]. A separation filter needs connected pores, so peening is applied only to housings/seals, never the active 20 nm layer.")

# 9. Corrosion life: carried
models["corrosion_life"] = dict(note="B09 projects 50+ year corrosion life for ion-peened slag-basalt ceramic in marine/industrial service [0014]. Projection, not a field result.")

# 10. Energy: furnace lining
models["furnace_lining"] = dict(note="#451/#453 furnaces and coal-stack zones exceed basalt softening (800-950 C) in hot faces, so Tier M woven SiO2/SiC hot face with slag-basalt backing kept below 800 C is the fit; Tier C only for cooler shells.")

counts = {}
for row in matrix:
    counts[row["verdict"]] = counts.get(row["verdict"], 0) + 1

result = dict(
  run="Step 4 Bundle 09 new-materials cross-application sweep",
  date="2026-12-27 PT",
  honesty="All quantitative deltas are first-order physics models or carried from Bundle 09 first-order modeling. Not measured.",
  materials=MATS, hosts=HOSTS, matrix=matrix, verdict_counts=counts,
  matrix_cells=len(matrix), models=models)
with open(os.path.join(OUT, "STEP4-B09-MATS-SWEEP-MATRIX.json"), "w") as f:
    json.dump(result, f, indent=1)
print("cells", len(matrix), "counts", counts)
print(json.dumps(models["areal_mass"]), json.dumps(models["orbital_tierP_mass"]))
print(json.dumps(models["radiator_rejection_W_m2"]))
print(json.dumps(models["marine_skin_buoyancy"]), json.dumps(models["trim_cell_mix_density_kg_m3"]))
for row in matrix:
    if row["verdict"] in ("H", "X"):
        print(row["verdict"], row["host"], row["material"], "|", row["reason"][:110])
