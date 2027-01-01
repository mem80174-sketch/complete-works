# STANDARD FIN BLOCK : pumped thin-fin cooling block for campus and rack builds
PRIVATE. DRAFT. Content only. Model numbers use ASSUMED inputs; bench test before relying on any number. No prices or $ values.

## Parts list
| Ref. | Part | Where it goes | What it does | Made of / kind |
|---|---|---|---|---|
| 1200 | Base plate | Under the device or heat source | Spreads heat into the fin field | Al (k about 200) or Cu (k about 390); thickness ASSUMED 3 mm to 5 mm |
| 1202 | Fin field | On the base plate, facing the flow | Carries heat into the liquid; shape per fluid (louvered or wavy plate for water, wavy plate for dielectric, elliptical pin for oil; older shapes as options) | Al or Cu; gap and wall at least 0.2 mm; default height 100 mm (60, 150, 300 mm options) |
| 1204 | Flow shroud / cover | Over the fin field | Forces all flow through the gaps, none over the tips | Same metal, or polymer cover |
| 1206 | Inlet manifold | At the cold end of the fins | Spreads flow evenly over the fin field | Metal or polymer |
| 1208 | Outlet manifold | At the warm end | Collects flow | Metal or polymer |
| 1210 | Ports | On the manifolds | Liquid in and out | Fittings |
| 1212 | Strainer | Ahead of the inlet manifold | Protects gaps under 1 mm from particles; mesh ASSUMED about 100 micrometres | Mesh |
| 1214 | Seal or braze joint | Between base, shroud and manifolds | Keeps the liquid in | Gasket, braze or bond |
| 1216 | Thermal interface | Between device and base | Moves heat into the base | Paste, pad or solder |
| 1218 | Sensor pockets and pressure taps | Base, inlet and outlet | Measure temperature and pressure drop during the bench test | Thermocouples, pressure ports |
| 1220 | Pump of the chosen class | In the loop | C about 2 kPa, M about 10 kPa, P about 50 kPa over the flow length (ASSUMED classes) | Pump |
| 1222 | Hybrid wall (option mode only) | One perforated supply-return wall among plain fins | Lets flow cross the wall at low pump pressure only | Same metal, holes 0.2 mm or larger |

## Assembly steps
(1) Choose the fluid, the tier (C, M or P), the material (Al or Cu) and the shape mode from the mode table.

(2) Make the fin field to the mode: stamp or fold (louvered or wavy), skive or machine (plate, pins), or print or cast (honeycomb, gyroid); keep gap and wall at or above 0.2 mm.

(3) Bond the fin field to the base plate (braze, solder or diffusion bond; Cu or Al to match).

(4) Fit the shroud so no flow bypasses the fins.

(5) Fit the inlet and outlet manifolds, the ports and the strainer.

(6) Fit the seals or finish the braze; fit the sensor pockets and pressure taps.

(7) Pressure test and leak test, then flush and fill with the fluid.

(8) Mount the block on the device or heat source with the thermal interface.

(9) Connect the pump of the chosen class and run the bench test list.

(10) For the hybrid mode only: replace one fin with the perforated supply-return wall and add the supply and return manifold; use only below about 5 kPa.

## Bench test list
B1: pressure drop against flow for each shape and gap (checks the Shah-London and compact-fin multipliers; louver j 1.7 and f 2.2, wavy 1.35 and 1.6, offset 2.0 and 3.5 are ASSUMED).

B2: heat removed at 20 K for each fluid, shape and tier against the model value.

B3: fluid temperature rise along the flow length (checks the capacity-rate cap).

B4: elliptical pin Euler and Nusselt multipliers (0.6 and 0.9 are ASSUMED).

B5: gyroid and foam correlations (extrapolated; test before use).

B6: gap clogging and strainer mesh with real particles; fouling over time.

B7: corrosion and erosion of 0.2 mm walls in water and dielectric.

B8: pump power against the model (flow times pressure).

B9: orientation and air-bubble sensitivity.

B10: Al against Cu fin efficiency at 100 mm to 300 mm height.

B11: hybrid wall: hole fabrication at 0.2 mm, manifold loss, and gain against plain fins at 2 kPa and 5 kPa.

B12: repeat each tier after 1000 hours.

## Tier and license options kept (condition)
| Tier | Modes | Offerings (x sell / license / rent) |
|---|---|---|
| C (least, 2 kPa) | 264 | 792 |
| M (mid, 10 kPa) | 264 | 792 |
| P (best, 50 kPa) | 264 | 792 |
| **Total** | **792** | **2376** |
| Tree  | Modes |
|---|---|
| commons | 180 |
| commons shapes, Cu | 172 |
| the shapes | 404 |
| main (best of the best) | 36 |

Every row of FIN-TIER-MODES-.csv is a separate selectable mode (fluid x material x shape x height x tier); FIN-OFFERINGS-.csv adds sell / license / rent per mode.

## Defaults and options
| Fluid | Tier | Pump class (ASSUMED) | The named default (Al) | W/m2 | Cu option W/m2 | Model-best shape (any, Al) | W/m2 | Default below model-best by |
|---|---|---|---|---|---|---|---|---|
| oil | C (least) | 2 kPa | pin elliptical | 360,285 | 447,785 | pin elliptical | 360,285 | 0.0 % |
| oil | M (mid) | 10 kPa | pin elliptical | 602,629 | 759,683 | pin elliptical | 602,629 | 0.0 % |
| oil | P (best) | 50 kPa | pin elliptical | 871,454 | 1,138,778 | pin elliptical | 871,454 | 0.0 % |
| dielectric | C (least) | 2 kPa | wavy plate | 389,658 | 468,807 | pin elliptical | 437,432 | 10.9 % |
| dielectric | M (mid) | 10 kPa | wavy plate | 548,209 | 733,845 | pin elliptical | 630,972 | 13.1 % |
| dielectric | P (best) | 50 kPa | wavy plate | 619,410 | 851,238 | open-cell metal foam | 849,307 | 27.1 % |
| water | C (least) | 2 kPa | wavy plate | 1,327,357 | 1,608,430 | plate | 1,328,281 | 0.1 % |
| water | M (mid) | 10 kPa | louvered plate | 1,920,485 | 2,508,030 | offset-strip plate | 1,928,248 | 0.4 % |
| water | P (best) | 50 kPa | louvered plate | 2,144,611 | 2,891,899 | pin elliptical | 2,478,738 | 13.5 % |

![std](chart-std-block.png)

## Hybrid option (default OFF)
Plain thin fins plus one perforated supply-return wall; use only below about 5 kPa; see RESULTS-.md section 5.
