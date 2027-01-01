# Standalone Build Guide: Mineral Refinery, Hybrid Battery, Quick-Release Wheel, and Basalt Rebar

## 1. What It Is

This four-part industrial hardware bundle (Spec 57) covers a closed-loop ethanol/CO2/acid/lye mineral refinery for extracting valuable metals from ore or waste, a hybrid battery combining high-energy lithium cells with high-power supercapacitors, a dual-locked quick-release wheel hub, and corrosion-proof continuous-pultruded basalt-fiber rebar. Each of the four parts can be built and deployed independently.

## 2. Materials

| Subsystem | Commercial / Lowest Cost | Middle / Industrial Production | Best / High-Duty & Long-Life |
| --- | --- | --- | --- |
| Mineral refinery | HDPE / polypropylene leach tanks; 316L stainless valves; reagent-grade acid, lye, ethanol, CO2 | PTFE-lined / 316L / Alloy C-276 closed-loop extraction columns + solvent-recovery still | Automated multi-stage rare-earth/lithium separation skid with >98% solvent/reagent recycle (exact extraction recovery per ore: to be set by assay testing) |
| Hybrid battery | Prismatic LFP (LiFePO4) cells + commercial 2.7 V / 3.0 V EDLC supercapacitor bank + aluminum busbars | Automotive-grade LFP + hybrid lithium-ion capacitors + bidirectional SiC DC-DC balancer + liquid cold plate | Solid-state or high-cycle LFP + high-energy supercapacitor bank with fire-isolated modular cells (cycle life under pulsed load: to be set by testing) |
| Quick-release wheel hub | CNC-turned 4140 chromoly steel splined hub + cam-lock collar + stainless secondary safety pin | Heat-treated 4340 / 17-4PH stainless hub + dual-independent spring-loaded locking pawls + wear indicator | Forged Ti-6Al-4V / 4340 aerospace/heavy-duty quick-release hub with electronic lock-engaged sensor |
| Basalt rebar | Continuous volcanic basalt fiber roving + vinyl-ester or epoxy resin | High-modulus basalt roving + alkali-resistant vinyl-ester resin + helical surface rib wrap (ASTM D7957) | High-density basalt-fiber rebar with sand-coated concrete-bond finish for marine/bridge/corrosive structures |

## 3. Parts List (BOM)

| Subsystem (Spec 57) | Key Parts |
| --- | --- |
| Mineral Refinery | Crushed-ore feed hopper, acid/lye/ethanol/CO2 leach reactors, solid-liquid filter press, selective precipitation tanks, closed-loop ethanol/CO2 recovery still, pH/ORP/conductivity sensors |
| Hybrid Battery | LFP energy module stack, supercapacitor power module stack, bidirectional DC-DC power-sharing converter, Battery Management System (BMS) with cell-level voltage/temp sensing, main contactor & pyro-fuse |
| Quick-Release Wheel | Axle-side splined adapter flange, wheel-side mating splined hub, primary cam/collar lock, independent secondary spring-loaded safety pin, dust seal |
| Basalt Rebar Line | Basalt roving creel rack, heated resin impregnation bath, helical rib winder, heated pultrusion die, caterpillar puller, diamond cutoff saw |

## 4. How Each Part Is Made

- **Mineral refinery skids:** Weld 316L/HDPE/PTFE-lined tanks and distillation columns; pressure-test piping; install explosion-proof pumps for ethanol handling.
- **Hybrid battery:** Laser-weld LFP cell busbars; assemble supercapacitor modules with passive/active balancing boards; mount bidirectional DC-DC converter and BMS inside fire-rated enclosure.
- **Quick-release wheel:** CNC-turn and broach involute splines in 4140/4340 steel; heat-treat to HRC 32 to 38; magnetic-particle inspect for cracks; assemble dual-independent locking mechanism.
- **Basalt rebar:** Pull continuous basalt fiber strands through vinyl-ester resin bath, wrap helical rib strand for concrete grip, pull through heated steel die to cure, and cut to standard lengths (6 m / 12 m).

## 5. Step-by-Step Assembly

1. **Mineral refinery:** Bolt reactor, filter-press, and solvent-recovery skids inside a chemical containment dike; calibrate pH/ORP/pressure sensors; run water-only leak and circulation check before loading reagents.
2. **Hybrid battery:** Install LFP and supercapacitor stacks in isolated bays; wire BMS sense harnesses and bidirectional DC-DC converter; verify contactor pre-charge and over-current trip.
3. **Quick-release wheel:** Torque axle adapter to vehicle hub per OEM spec; slide wheel hub onto splines; rotate primary lock collar until audible click; engage secondary safety pin and verify zero axial play.
4. **Basalt rebar:** Thread basalt roving from creel through resin bath and heated die; dial pull speed and die temperature until cured bar surface is smooth and void-free.

## 6. How to Test It and What "Working" Looks Like

- **Mineral refinery:** Run representative ore sample; working means target metal recovery meets assay goals and ethanol/CO2/acid/lye closed-loop losses stay minimal (recovery % per ore type: to be set by testing).
- **Hybrid battery:** Run high-C pulsed charge/discharge cycles (e.g., regenerative braking + acceleration bursts); working means supercapacitors absorb peak transients while LFP cells see smooth average current and minimal temperature rise.
- **Quick-release wheel:** Pass SAE J328 / J2530 radial and cornering fatigue tests plus 500 quick-change cycles; working means zero spline fretting and zero unlock even if primary lock is deliberately unlatched while secondary pin is engaged.
- **Basalt rebar:** Pass ASTM D7957 tensile strength, transverse shear, alkaline-durability, and concrete pull-out bond tests.

## 7. Options, Choices, and Tiers

- **Tier 1 (Commercial / Single-Product):** Standalone pultruded basalt rebar line; standalone LFP+supercapacitor starter/peak-shaving battery pack; off-road/industrial quick-release wheel hub.
- **Tier 2 (Middle / Industrial Integration):** Modular containerized mineral refinery skid; EV/micro-grid liquid-cooled hybrid battery; road-certified dual-lock quick-release hub.
- **Tier 3 (Best / Full Closed-Loop Industrial):** Multi-ore closed-loop refinery + solid-state/supercap hybrid storage + marine-grade basalt-rebar infrastructure.

## 8. Safety Notes

- **Chemical & flammable solvents (Mineral Refinery):** Ethanol vapor is flammable (Class I Div 1 electrical required); never mix concentrated acids and lye uncontrolled; use full chemical PPE, ventilation, and secondary containment.
- **High-voltage batteries:** Isolate DC buses above 60 V; include thermal-runaway vent path and UL 9540 / UN 38.3 testing.
- **Road-vehicle wheels:** Any on-road quick-release wheel requires FMVSS / SAE J2530 / TUV structural certification and mandatory dual-independent mechanical locks.

## 9. Source Files in This Repo

- `02-filed/57-mineral-refinery-hybrid-battery-quick-release-wheel-basalt-rebar/spec-57.txt`
- `03-unfiled/improved-designs/04-energy-factories-and-materials/IMPROVED-DESIGN.md`
- `10-step4/step4-dayone-2026-12-31/TESTED.csv`
