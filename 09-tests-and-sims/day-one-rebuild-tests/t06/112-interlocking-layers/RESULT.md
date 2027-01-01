# 112 Meteorite-style interlocking layers

Purpose tested: lock layers together quickly and stiffly in every in-plane direction.
Load: 1 m by 1 m aluminium sandwich panel, 1 mm faces and 20 mm core, 10 kN per m in-plane shear and 5 kN per m2 pull-apart (assumed, far below joint capacities).
Baseline: bolted aluminium honeycomb sandwich, dovetail strips, one-direction tongue and groove, structural adhesive.
Code: test_interlock.py, post.py. Output: results.json.

## Validation
Directional ratio (smallest over largest sliding resistance): one set 0, two sets 0.707, three sets 0.866, four sets 0.924. This matches the filed geometric result, recomputed independently.

## Results
Lamella sizes assumed: pitch 20 mm, width 4 mm, height 3 mm, aluminium 6061-T6.

| Joint | Sliding, worst direction (kN per m2) | Pull-apart (kN per m2) | Added mass (kg per m2) |
|---|---|---|---|
| Three-set lamellae with snap lips | 47,971 | 10,386 | 4.86 |
| Four-set lamellae with snap lips | 66,864 | 13,848 | 6.48 |
| Three-set lamellae, no snap lips | 47,971 | 0 | 4.86 |
| One-direction tongue and groove | 0 along the groove | 0 | 1.62 |
| Bolts, 6 mm, 150 mm spacing | 224,775 | 292,168 | 0.38 |
| Structural adhesive | 15,000 | 7,500 | 0.24 |

All joints except the one-direction groove carry the design load many times over. Bolts are stronger and lighter. The lamella joint adds 4.9 kg per m2 if the lamellae are extra material, against a sandwich mass of 6.4 kg per m2.

Bending: a bonded sandwich deflects 1.43 mm under a 1 kN central load. A clearance of 0.05 mm at the interlock adds slip, giving 2.62 mm, 1.84 times more. At 0.2 mm clearance it is 4.3 times more. So stiffness depends on fit.

## Per version
- Structure version: mixed. It locks every in-plane direction, unlike one-direction tongue and groove, and assembles by pressing instead of many bolts. It loses to bolts on strength per added mass, and loses bending stiffness unless the fit is tight.
- Material version: loses for steel on published toughness. Widmanstatten ferrite lowers impact toughness and raises the brittle transition, sharply above about 10 percent. Titanium is mixed: lamellar Ti-6Al-4V has lower strength and ductility but better crack-growth resistance. No published strength gain was found for furnace-made iron-nickel patterns.
- Combined version: mixed. It has the structure result, and the plate microstructure does not add a shown strength gain. The filed crack model is a direction to test, not a measurement.
- Hexcomb mounting version: matches standard practice. A honeycomb sandwich is already the standard light stiff panel. Against an equal-mass flat plate it is far stiffer, but that plate is a weak baseline. The filed comparison says the saving is smaller against stiffened plate.
- Push-and-twist ring: mixed. Eight assumed lugs carry about 199 kN pull, against about 187 kN for sixteen 8 mm bolts, with one push and twist instead of sixteen bolts. Lug sizes are assumed, and rotation needs the secondary latch.
- Combined latest design: mixed, as the structure version.

## Break-even
The interlock matches a bonded joint in bending only if clearance is near zero. At 0.02 mm clearance deflection is still 1.33 times the bonded value.

## Limits
Lamella and lug sizes, lip engagement factor and loads are assumed. No fatigue, wear on repeated assembly, or leak test. Contact friction along lamellae is ignored, which is conservative for sliding.
