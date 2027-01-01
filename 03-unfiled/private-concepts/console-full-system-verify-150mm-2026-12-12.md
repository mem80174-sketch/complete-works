# Full-System Verification: 150.0 mm Open-Air Max-Quiet Hex Cupola + Center Hot Core / Hybrid (2026-12-12)

Ordinary commercial (C-tier) hardware only. No claim text. First-pass lumped and geometric screens, not CFD, not prototype data. Script: console_full_system_verify_150mm.py; raw output: console_full_system_verify_150mm_output.txt (appended below). CAD plates: cad-plates-150mm/ (read geom_150mm.json written by the script).

## Headline
- All locked 150.0 mm figures re-derived exactly from the shared model: volume 8.6201 L, tip 68.5044 deg, fin 59.74 mm, shrouded headroom 1069.9 / 1272.8 W at 50.0 / 55.0 C, SoC 66.84 / 76.80 / 88.18 C at 350 / 420 / 500 W, 1.32 dBA ranking, filter-to-tray gap 51.700 mm [MODELED/DERIVED].
- 62 checks, 53 pass, 9 fail. Every fail is a first-try or alternative layout that has an adopted fix in the same run; no subsystem is left without a fitting layout.
- New adopted fixes: rear 16.446 mm shroud built as vertical pods (parallel pods overhang the base by 6.637 mm); front 92 mm intake fan tilted 1.0 deg (gap 15.159 mm vs 14.624 mm vertical); chin intake louver 140.0 x 44.0 mm = 61.600 cm2 (underside slots gave only 25.818 cm2); cartridge pocket above the front fan with the face flush to the outer skin and the top 140 mm fan moved 5.0 mm rearward (+2.808 mm depth margin; -2.192 mm without the move); Morph halves 138 g (0.900 kg handheld; 140 g gives 0.904 kg); screen strut kickstand 180 mm stowed sideways + 74 mm forward-stop foot (first try 130 mm leg / 40 mm stop gave 4.79 N rear and 2.38 N forward vs 8.0 / 4.0 N).
- 8-button rings: pitch 47.5 mm, primaries 8.0 mm, extras 7.0 mm, chord 18.177 mm, edge gap 10.677 mm, cap at full tilt 7.750 mm clear of the cardinal extras; Morph seam SF 2.80 pins / 4.66 hooks at 138 g [DERIVED].

## Appendix: full script output
# Unified full-system verification: 150.0 mm Open-Air Max-Quiet Hex Cupola + Center Hot Core / Hybrid (2026-12-12)
Ordinary commercial hardware only. No claim text. First-pass screens. Every figure carries a tag.

## 1. Console geometry and thermal-acoustic core (config P, standard 140 x 25 mm top fan, three 92 mm rear fans)
### 1.1 Locked numbers re-derived from the shared model
- [PASS] Envelope height: 150.0 mm [DERIVED]; base flat-to-flat 318.697 mm x vertex-to-vertex 368.000 mm, top flat-to-flat 191.218 mm, wall tilt 23.0221 deg, slant 162.981 mm [DERIVED]
- [PASS] Volume: 8.6201 L exact geometry [DERIVED] (locked 8.6201 L)
- [PASS] Tip angle: 68.5044 deg uniform solid [DERIVED] (locked 68.5044 deg)
- [PASS] Fin stack, locked rule: 59.74 mm [DERIVED] vs 60.0 mm nominal design fin
- [PASS] Shrouded headroom 50.0 C / 55.0 C: 1069.9 W / 1272.8 W [MODELED] (unshrouded 996.5 / 1184.8 W)
- [PASS] SoC at 350 W: 66.84 C vs 95.0 C limit, margin +28.16 K [MODELED]; VRM 41.27 C (105.0), PSU 41.95 C (90.0), NVMe 41.81 C (70.0), hottest exhaust branch 32.26 C [MODELED]
- [PASS] SoC at 420 W: 76.80 C vs 95.0 C limit, margin +18.20 K [MODELED]; VRM 45.07 C (105.0), PSU 43.99 C (90.0), NVMe 41.81 C (70.0), hottest exhaust branch 33.99 C [MODELED]
- [PASS] SoC at 500 W: 88.18 C vs 95.0 C limit, margin +6.82 K [MODELED]; VRM 49.41 C (105.0), PSU 46.32 C (90.0), NVMe 41.81 C (70.0), hottest exhaust branch 35.96 C [MODELED]
- [PASS] Relative noise ranking: 1.32 dBA lined 90 deg bend + 45 deg rear louvers, speed 0.3000 (min stable 0.30) [MODELED ranking]; straight intake, flat top 4.38 dBA
- [PASS] Filter-to-tray gap: 51.700 mm vs 45.0 mm target (+6.700 mm) [DERIVED]; filter center y = +80.850 mm, tray y = -150.850 to -40.850 mm
- [PASS] Rear 92 mm fan shroud: fan face 15.136 mm short of the 15.0 mm ring gap in the bare wall; outboard shroud 16.446 mm restores it [DERIVED]; slant room +39.250 mm, facet width margin +34.834 mm

### 1.2 New packaging checks (not in earlier runs)
- [PASS] Vertical stack closes: cold plate top z = 25.60 mm, fin top z = 85.34 mm, top fan z = 110.00 to 135.00 mm, louver to 147.00 mm, roof to 150.0 mm; fin-to-fan plenum 24.66 mm vs 10.0 mm minimum [DERIVED]
- [PASS] Top 140 mm fan under the flat top: 144.0 mm frame centered at y = +10.0 mm: rear edge room +8.609 mm, front edge room +28.609 mm inside the 181.218 mm inner flat [DERIVED]
- [PASS] Rear fan frame top vs top fan frame: bare rear fan top edge z = 108.354 mm, with the 16.446 mm shroud z = 114.786 mm; top fan bottom z = 110.00 mm; horizontal separation at the shroud top: rear fan inner face 100.000 mm from center vs top fan rear edge 82.000 mm (18.000 mm clear) [DERIVED]
- [FAIL] Rear shroud pod vs base footprint (parallel 16.446 mm offset): lowest outer corner of a pod offset 16.446 mm along the wall normal sits 6.637 mm outboard of the base hex flat (a0 159.349 mm) [DERIVED]
- [PASS] Rear shroud, vertical (angled) pod - adopted: fan held vertical with its inner face 100.000 mm from center (15.0 mm gap to the ring kept): skin 130.000 mm from center vs base flat 159.349 mm (29.349 mm inside the footprint); pod rises out of the sloped wall above z = 69.067 mm and stands 19.943 mm proud at the fan top z = 116.0 mm [DERIVED]
Front intake 92 mm fan (frame 96.0 mm, 25.0 mm deep) standing vertical behind the sloped front wall, frame z = 20.0 to 116.0 mm [DERIVED placement]:
- [FAIL] Front fan to fin ring air gap: fan front face y = -104.624 mm (touching the inner wall at the frame top), rear face y = -79.624 mm, fin ring front y = -65.0 mm: gap 14.624 mm vs 15.0 mm [DERIVED]
- [PASS] Front fan tilted 1.0 deg (bottom edge forward) - adopted: pivot at the frame top on the inner wall; rear face at the fin top z = 85.34 mm moves 0.535 mm forward: gap 15.159 mm vs 15.0 mm (+0.159 mm) [DERIVED]
- [PASS] Lined 90 deg bend volume: wedge between sloped front wall and fan face: 39.118 mm deep at z = 20.0 mm tapering to 0.0 at z = 116.0 mm; inlet = two downward slots beside the tray [DERIVED]
- [FAIL] Front inlet, two underside slots beside the tray: 2 x 33.0 mm x 39.118 mm = 25.818 cm2 vs 60.0 cm2 modeled grille [ASSUMED slot width, DERIVED area] (-34.182 cm2)
- [PASS] Front inlet, downward-angled chin louver on the lower front facet - adopted: 140.0 mm wide x 44.0 mm tall (z 20.0 to 64.0 mm, vertical projection) = 61.600 cm2 vs 60.0 cm2 (+1.600 cm2); facet usable width at z = 64.0 mm 142.597 mm; slats point down, the fan sits behind the lined wedge so it has no line of sight to the player [ASSUMED size, DERIVED]
- [FAIL] Cartridge pocket above the front fan, inner-wall datum, top fan at y = +10.0 mm: cartridge z = 118.0 to 126.0 mm (pocket 117.0 to 127.0 mm), depth from the inner wall at z = 126.0 mm to the top fan frame front edge (y = -62.0 mm): 38.375 mm vs 46.0 mm (45.0 mm cartridge + 1.0 mm) -> -7.625 mm [DERIVED]
- [FAIL] Cartridge pocket above the front fan, cartridge face flush with the outer skin, top fan at y = +10.0 mm: cartridge z = 118.0 to 126.0 mm (pocket 117.0 to 127.0 mm), depth from the outer skin at z = 126.0 mm to the top fan frame front edge (y = -62.0 mm): 43.808 mm vs 46.0 mm (45.0 mm cartridge + 1.0 mm) -> -2.192 mm [DERIVED]
- [PASS] Cartridge pocket above the front fan, flush face, top fan shifted 5.0 mm rearward - adopted: cartridge z = 118.0 to 126.0 mm (pocket 117.0 to 127.0 mm), depth from the outer skin at z = 126.0 mm to the top fan frame front edge (y = -57.0 mm): 48.808 mm vs 46.0 mm (45.0 mm cartridge + 1.0 mm) -> +2.808 mm [DERIVED]
- [PASS] Top fan shifted 5.0 mm rearward still fits: frame rear edge room at z = 135.0 mm: +9.550 mm; 140 mm rotor circle to the inner flat-top edge under the louver grille: +5.609 mm [DERIVED]
- [FAIL] Front alternative: side by side (fan + cartridge across the facet): needs 162.0 mm vs 114.139 mm facet inner width at z = 122.0 mm [DERIVED]
- [PASS] Front face strip (cartridge slot + 2 USB-C + power): 62.0 mm slot + 2 x 9.0 mm USB-C + 10.0 mm power + gaps = 104.0 mm vs 114.139 mm usable facet width at z = 122.0 mm [ASSUMED part sizes, DERIVED]
- [PASS] Rear lower I/O strip: 8 ports = 136.0 mm wide, 14.0 mm tall vs 165.659 mm usable rear facet width at z = 17.0 mm and 16.0 mm slab band (z 3.0 to 19.0) [ASSUMED port cutouts, DERIVED]
- [PASS] Side pop-out vent cartridge on front-left / front-right facet: 120.0 x 50.0 mm cartridge at mid-height: facet width 147.200 mm, side margin 13.600 mm each [ASSUMED size, DERIVED]; retention 8 x 4.0-5.0 N or 6 x 6.0 N magnets = 10-25 N net on keyed hard-stop bosses, no exhaust gasket (a 45 kPa gasket would push back 113.77 N) [MODELED, prior]

### 1.3 Charger, cartridge, booster and converters (restated from the locked runs, rechecked arithmetic)
- [PASS] Detached charging pad: 29.73 / 34.47 / 39.20 C at 5 / 10 / 15 W [MODELED, prior]
- [PASS] Cartridge connector life: 10,000-cycle contact set vs 7300 swaps in 5 years [DERIVED, prior] -> 1.3699x; bare M.2 edge about 50 cycles [PUBLISHED class value]
- [PASS] Cartridge unmount-hold latch: 10.0 ms pin-sequence warning is shorter than a 32.0 ms cache flush [ASSUMED], so the latch holds until unmount completes; separate WP# flash for Museum Saves (pull-up fails to protected)
- [PASS] Cartridge shell temperature: aluminum clamped shell 80.0 C passive / 70.0 C with intake air vs 167.7 C closed plastic [MODELED, prior]
- [PASS] OCuLink tandem return link: uncompressed 4K 120 Hz 8-bit 23.888 Gbps = 0.3791 of OCuLink PCIe 4.0 x4 63.015 Gbps [DERIVED]; USB4 22.0 Gbps tunnel would be 1.0858 [DERIVED]
- [PASS] Legacy converter level and write gate: 3.3 V host is 0.20 V short of 3.50 V CMOS VIH, 5.0 V into 3.3 V overshoots 1.40 V [DERIVED]; rails off by default, ID resistor first, translators high impedance until rail good + 10.0 ms, hardware write-block gate

## 2. Controllers (Tank and Morph)
Inputs: cap 16.0 mm, travel 4.5 mm, stick-to-wall clearance 1.0 mm [ASSUMED, locked]; ring pitch diameter 47.5 mm [DERIVED from the Loop 2 candidate]; diagonal primaries 8.0 mm at +1.3 mm, cardinal extras 7.0 mm at +0.6 mm, collar +2.0 mm, cap top +6.3 mm above the deck [ASSUMED within the brief ranges]; XL thumb 26.0 mm, small thumb 18.0 mm, thumb offset 2.0 mm [ASSUMED, Loop 2].
- [PASS] Stick well and collar: well 27.0 mm (inner radius 13.50 mm), collar OD 31.0 mm (outer radius 15.50 mm), swept cap radius at full tilt 12.50 mm [DERIVED]
- [PASS] Button count and pitch: 8 buttons at 0, 45, 90, 135, 180, 225, 270, 315 deg (E, NE, N, NW, W, SW, S, SE); 4 primaries on the diagonals, 4 extras on the cardinals [DERIVED]
- [PASS] Button-to-button chord clearance: pitch chord 18.177 mm center to center; edge gap primary-to-extra 10.677 mm vs 3.0 mm minimum [DERIVED]
- [PASS] Stick cap at full tilt to cardinal extra: cap edge at 12.50 mm vs cardinal inner edge 20.250 mm: 7.750 mm; collar outer 15.50 mm to cardinal inner edge 4.750 mm [DERIVED]
- [PASS] Stick cap at full tilt to diagonal primary: cap edge 12.50 mm vs primary inner edge 19.750 mm: 7.250 mm; collar to primary 4.250 mm [DERIVED]
- [PASS] XL thumb flank vs cardinal extras (straight N/S/E/W flick): flesh reach 19.50 mm vs cardinal inner edge 20.250 mm: +0.750 mm, flank force 0.00 gf at 1000 gf [MODELED, Loop 2 model]
- [PASS] XL thumb flank vs diagonal primaries (diagonal flick): flesh reach 19.50 mm vs primary inner edge 19.750 mm: +0.250 mm [MODELED]
- [PASS] Small thumb reach to the primaries: reach 24.00 mm vs ring radius 23.75 mm: +0.250 mm [MODELED]
- [PASS] Height tiering: collar +2.0 mm shields primaries (+1.3 mm) by 0.7 mm and extras (+0.6 mm) by 1.4 mm; cap top 5.0 mm above primaries (4-6 mm rule) [ASSUMED]
Ring grid (pitch 46.0 to 50.0 mm, primaries 7.5 / 8.0 / 8.5 mm, extras smaller): 23 combinations keep every margin at or above 0.0 mm [MODELED]: D 46.5, 7.5 / 6.5 mm -> +0.00 / +0.50 / +0.75 mm; D 46.5, 7.5 / 7.0 mm -> +0.00 / +0.25 / +0.75 mm; D 47.0, 7.5 / 6.5 mm -> +0.25 / +0.75 / +0.50 mm; D 47.0, 7.5 / 7.0 mm -> +0.25 / +0.50 / +0.50 mm; D 47.0, 8.0 / 6.5 mm -> +0.00 / +0.75 / +0.50 mm; D 47.0, 8.0 / 7.0 mm -> +0.00 / +0.50 / +0.50 mm; D 47.0, 8.0 / 7.5 mm -> +0.00 / +0.25 / +0.50 mm; D 47.5, 7.5 / 6.5 mm -> +0.50 / +1.00 / +0.25 mm; D 47.5, 7.5 / 7.0 mm -> +0.50 / +0.75 / +0.25 mm; D 47.5, 8.0 / 6.5 mm -> +0.25 / +1.00 / +0.25 mm; D 47.5, 8.0 / 7.0 mm -> +0.25 / +0.75 / +0.25 mm; D 47.5, 8.0 / 7.5 mm -> +0.25 / +0.50 / +0.25 mm; D 47.5, 8.5 / 6.5 mm -> +0.00 / +1.00 / +0.25 mm; D 47.5, 8.5 / 7.0 mm -> +0.00 / +0.75 / +0.25 mm; D 47.5, 8.5 / 7.5 mm -> +0.00 / +0.50 / +0.25 mm; D 48.0, 7.5 / 6.5 mm -> +0.75 / +1.25 / +0.00 mm; D 48.0, 7.5 / 7.0 mm -> +0.75 / +1.00 / +0.00 mm; D 48.0, 8.0 / 6.5 mm -> +0.50 / +1.25 / +0.00 mm; D 48.0, 8.0 / 7.0 mm -> +0.50 / +1.00 / +0.00 mm; D 48.0, 8.0 / 7.5 mm -> +0.50 / +0.75 / +0.00 mm; D 48.0, 8.5 / 6.5 mm -> +0.25 / +1.25 / +0.00 mm; D 48.0, 8.5 / 7.0 mm -> +0.25 / +1.00 / +0.00 mm; D 48.0, 8.5 / 7.5 mm -> +0.25 / +0.75 / +0.00 mm
- [PASS] 2 + 2 hex utility buttons: hex 7.0 mm across flats at (stick x +/- 8.0, -40.0) mm: 9.001 mm to the ring outer edge, 7.917 mm between the pair [ASSUMED placement, DERIVED]
- [PASS] Rings vs Morph seam: stick centers +/- 40.0 mm from the center seam, ring outer radius 27.75 mm: 12.25 mm from ring to seam, 24.50 mm between rings [ASSUMED spacing, DERIVED]
- [PASS] Morph seam, 4 tapered pins + 2 bayonet hooks at 138 g: drop inertia 676.9 N, pins 1920 N -> SF 2.84 (1.51 at the old 260 g), hooks vs 203.1 N rebound -> SF 4.73 (2.51 at 260 g) [DERIVED]; magnets alone 14.4 N shear
- [PASS] 4-tier rear finger pockets: pocket pitch 19.0 mm, pockets 18 / 18 / 17 / 15 mm wide, total arc 73.5 mm vs 85.0 mm grip length; recess 2.5 mm under a 1.5 mm load-carrying rim [ASSUMED, DERIVED]
- [PASS] Graded descending force: 65-80 gf (index, middle) -> 50-60 gf (ring) -> 35-45 gf (pinky); band gaps 5.0 gf and 5.0 gf [ASSUMED bands]

## 3. Companion screen and split keyboard
- [FAIL] Handheld mass, 140 g halves (earlier target): screen 0.620 kg [ASSUMED] + M.2 2230 NVMe 0.004 kg [ASSUMED mid of 3-5 g] + halves 0.280 kg = 0.904 kg vs 0.90 kg comfort limit [DERIVED]
- [PASS] Handheld mass, 138 g halves - adopted: 0.620 + 0.004 + 0.276 kg = 0.900 kg vs 0.90 kg (+0.000 kg) [DERIVED]
- [PASS] Screen thickness with NVMe: M.2 2230 single-sided 0.8 mm PCB + 1.5 mm top parts = 2.3 mm [PUBLISHED class] sits beside the 5.5 mm battery layer; stack glass 0.7 + panel 2.5 + frame 0.8 + battery 5.5 + board 1.0 + back 1.5 = 12.0 mm vs 12.0 mm shell [ASSUMED]
- [PASS] Side cartridge slot in the screen edge: slot 10.0 mm (8.0 mm cartridge + 2 x 1.0 mm) in a 12.0 mm edge: 2.0 mm skin left [DERIVED]
- [FAIL] Screen + halves at 15 deg, first try: 40.0 mm stop, 130.0 mm leg: no stop: forward tip at 0.45 N pull; with a 40.0 mm forward-stop foot [ASSUMED]: 2.38 N vs 4.0 N touch; rear tip 4.79 N vs 8.0 N target [DERIVED]
- [FAIL] Screen + halves at 25 deg, first try: 40.0 mm stop, 130.0 mm leg: no stop: forward tip at 1.03 N pull; with a 40.0 mm forward-stop foot [ASSUMED]: 3.09 N vs 4.0 N touch; rear tip 5.80 N vs 8.0 N target [DERIVED]
- [PASS] Screen + halves at 15 deg with 74 mm forward-stop foot and 180 mm kickstand leg - adopted: forward tip 4.01 N (needs stop at 73.766 mm), rear tip 8.02 N (needs leg 179.664 mm) vs 4.0 / 8.0 N [DERIVED]
- [PASS] Screen + halves at 25 deg with 74 mm forward-stop foot and 180 mm kickstand leg - adopted: forward tip 4.83 N (needs stop at 57.845 mm), rear tip 9.08 N (needs leg 162.491 mm) vs 4.0 / 8.0 N [DERIVED]
- [PASS] Kickstand strut stows flat: 180 mm strut folds sideways across the 270 mm back (70 mm spare after 10.0 mm edges); 74 mm forward-stop foot folds up against the back (190 mm tall) [DERIVED]; a vertical-folding leg hinged at 0.55 of the height would have only 104.5 mm below and 85.5 mm above the hinge
- [PASS] Keyboard grip friction: single 0.20 kg half at 0.6 N key push needs mu 0.306; pad target 0.50 = 1.6350x [DERIVED]
- [PASS] Keyboard magnetic center join: 4 x 6.0 N magnets [ASSUMED], shear at mu 0.30 = 7.20 N vs 1.20 N two-hand typing push [ASSUMED] -> 6.00x
- [PASS] Sloping wedge profile and tilt kickstands: rear 12.0 mm to front 5.0 mm over 110.0 mm = 3.6412 deg slope; fold-out kickstands add 6.0 deg and fold flush for rail docking; USB-C mouse pass-through on the inner edge [ASSUMED dims, DERIVED slope]
- [PASS] Screen ports: USB-C + USB-A for mouse/keyboard on the right edge, side aluminum cartridge slot on the left edge, rear vent band above the kickstand hinge [ASSUMED placement]

## Summary
Checks run: 62; pass: 53; fail: 9.
### Failed checks (hard clashes)
- Rear shroud pod vs base footprint (parallel 16.446 mm offset): lowest outer corner of a pod offset 16.446 mm along the wall normal sits 6.637 mm outboard of the base hex flat (a0 159.349 mm) [DERIVED]
- Front fan to fin ring air gap: fan front face y = -104.624 mm (touching the inner wall at the frame top), rear face y = -79.624 mm, fin ring front y = -65.0 mm: gap 14.624 mm vs 15.0 mm [DERIVED]
- Front inlet, two underside slots beside the tray: 2 x 33.0 mm x 39.118 mm = 25.818 cm2 vs 60.0 cm2 modeled grille [ASSUMED slot width, DERIVED area] (-34.182 cm2)
- Cartridge pocket above the front fan, inner-wall datum, top fan at y = +10.0 mm: cartridge z = 118.0 to 126.0 mm (pocket 117.0 to 127.0 mm), depth from the inner wall at z = 126.0 mm to the top fan frame front edge (y = -62.0 mm): 38.375 mm vs 46.0 mm (45.0 mm cartridge + 1.0 mm) -> -7.625 mm [DERIVED]
- Cartridge pocket above the front fan, cartridge face flush with the outer skin, top fan at y = +10.0 mm: cartridge z = 118.0 to 126.0 mm (pocket 117.0 to 127.0 mm), depth from the outer skin at z = 126.0 mm to the top fan frame front edge (y = -62.0 mm): 43.808 mm vs 46.0 mm (45.0 mm cartridge + 1.0 mm) -> -2.192 mm [DERIVED]
- Front alternative: side by side (fan + cartridge across the facet): needs 162.0 mm vs 114.139 mm facet inner width at z = 122.0 mm [DERIVED]
- Handheld mass, 140 g halves (earlier target): screen 0.620 kg [ASSUMED] + M.2 2230 NVMe 0.004 kg [ASSUMED mid of 3-5 g] + halves 0.280 kg = 0.904 kg vs 0.90 kg comfort limit [DERIVED]
- Screen + halves at 15 deg, first try: 40.0 mm stop, 130.0 mm leg: no stop: forward tip at 0.45 N pull; with a 40.0 mm forward-stop foot [ASSUMED]: 2.38 N vs 4.0 N touch; rear tip 4.79 N vs 8.0 N target [DERIVED]
- Screen + halves at 25 deg, first try: 40.0 mm stop, 130.0 mm leg: no stop: forward tip at 1.03 N pull; with a 40.0 mm forward-stop foot [ASSUMED]: 3.09 N vs 4.0 N touch; rear tip 5.80 N vs 8.0 N target [DERIVED]
### Leftovers to watch (near-misses with exact gaps)
- Fin stack, locked rule: fin height 59.74 mm is 0.26 mm under the 60.0 mm nominal fin (locked stack rule; explicit stack allows 84.40 mm)
- SoC at 500 W: 88.18 C, margin +6.82 K to the 95.0 C limit [MODELED]; the no-pad case is 92.92 C (margin +2.08 K), so the underside pads carry 4.74 K of that margin
- Relative noise ranking: fans run at speed 0.3000, only 0.0000 above the 0.30 minimum stable speed at 350 W, so the 1.32 dBA ranking sits on the speed floor
- Underside filter must sit 70.850 mm behind the core center; centered under the core the tray would overlap it by 19.150 mm [DERIVED]
- Rear shroud pod vs base footprint (parallel 16.446 mm offset): parallel 16.446 mm rear shroud pods overhang the base footprint by 6.637 mm at their lower edge (rear depth 325.334 mm instead of 318.697 mm); a vertical (angled) shroud keeps the pod inside the footprint: fan skin at 130.000 mm from center, pod protrudes 19.943 mm beyond the sloped skin at the fan top and merges into the wall below z = 69.067 mm [DERIVED]
- Vertical rear shroud pods point the rear exhaust horizontally instead of along the tilted wall normal; the 1.32 dBA ranking used tilted normals, so a noise recheck with horizontal rear jets is open
- Front fan to fin ring air gap: front intake fan to fin ring gap 14.624 mm, 0.376 mm short of the 15.0 mm wall gap rule (fix: 0.40 mm thinner liner at the frame top, or accept 14.6 mm)
- Front fan tilted 1.0 deg (bottom edge forward) - adopted: tilted front fan gap 15.159 mm, only +0.159 mm over the 15.0 mm rule
- Chin louver gives 61.600 cm2, +1.600 cm2 over the 60.0 cm2 grille; the 6.0 dB lined-bend insertion loss [ASSUMED] with a front chin inlet still needs a sound-meter check
- Cartridge pocket depth margin +2.808 mm needs the top fan 5.0 mm rearward of the core center (thermal model has it at y = +10.0 mm; a 5.0 mm offset over a 150.0 mm fin ring is not yet modeled)
- With the cartridge pocket above the front fan the pocket back faces the top-fan inlet plenum, so the 70.0 C (with intake air) cartridge figure is not yet valid for this placement; the 80.0 C clamped-shell figure applies until a thermal recheck, and the pocket back needs a wall to the plenum
- Ethernet jack (14.0 mm tall) in the 16.0 mm rear slab band leaves 2.0 mm; a taller jack or a 1.0 mm thicker base plate closes it
- Detached charging pad: detached 15 W pad 39.20 C is 1.20 K over the 38.0 C comfort target
- XL thumb flank vs cardinal extras (straight N/S/E/W flick): XL cardinal-flick clearance +0.750 mm
- XL thumb flank vs diagonal primaries (diagonal flick): XL diagonal-flick clearance to the primaries +0.250 mm
- Small thumb reach to the primaries: small-thumb (18.0 mm) reach margin +0.250 mm; XL-plus-small margin sum +0.500 mm (primaries) is fixed by travel and button size, not ring diameter
- Graded descending force: with the Loop 2 +/-20% dome tolerance the bands overlap (index low 52.0 gf vs ring high 72.0 gf); non-overlap needs +/-4.000% between index and ring and +/-5.263% between ring and pinky
- Handheld mass, 138 g halves - adopted: handheld 0.900 kg sits 0.000 kg under the 0.90 kg target only after trimming each half from 140 g to 138 g (a 140 g half needs a screen of 0.616 kg or less)
- Side cartridge slot in the screen edge: screen side slot leaves only 2.0 mm of skin around a 10.0 mm opening in the 12.0 mm edge
- Screen + halves at 15 deg with 74 mm forward-stop foot and 180 mm kickstand leg - adopted: at 15 deg the adopted stop and leg leave +0.01 N forward and +0.02 N rear over target
- Screen + halves at 25 deg with 74 mm forward-stop foot and 180 mm kickstand leg - adopted: at 25 deg the adopted stop and leg leave +0.83 N forward and +1.08 N rear over target
- If the minimum tabletop lean is set to 25 deg instead of 15 deg, the forward-stop foot drops from 74 mm to 57.845 mm and the strut from 180 mm to 162.491 mm

Runtime 1.18 s


## Rev 2 addendum (Dec 12, 2026, evening)
Locked 6 packaging fixes plus the finalized mirrored 8-wedge controller ring and metal finish hierarchy are consolidated in console-150mm-ecosystem-spec-2026-12-12-rev2.md and console-150mm-spec-locked-2026-12-12.json. Plate 3 rebuilt (segmented wedge rings, seams on 12/3/6/9, mirrored 1-4, colored icons). The ring figures in the Headline above (round 8.0 / 7.0 mm buttons) are superseded by the wedge ring: r 17.75 to 29.75 mm, 1.0 mm seams, 5.25 mm clear of the 12.5 mm full-tilt sweep.
