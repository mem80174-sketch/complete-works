# Software prism / optics home-test sub-sims (included in the  max)

20 Nov 2026, PT. Mode 600. **Modeled check, not a lab measurement, not proof, not a data-rate claim.**
Part 1 requested in the – window (exact wording was not on was not invented).
Part 2 requested by (verbatim on file). HD1M is included as a focusing-lens check: it does not add total energy.

## Light instructions (asked for these again)

HOME LIGHT INSTRUCTIONS (restated for ; same safety rules as the earlier home-test writeup).
Modeled demo of the idea — not a lab measurement, not a data-rate test.

1. Use class-2 laser pointers only (typically under 1 mW). Safe colours already in the model: red about 650 nm, and/or green about 532 nm. A phone white LED shining through a narrow slit is the colour-spread source. Do not use class 3 or stronger lasers at home. Memory-model lasers and gas/other emitter are for the software model only — not home instructions.

2. Never point any beam at eyes, faces, skin at close range, pets, windows toward a street, vehicles, or aircraft. Watch reflections off the prism, glass, and screens. If anyone might walk into the beam, do not run it.

3. SECOND HOME TEST (the one  asked to software-sim): a 45-90-45 right-angle prism (glass or acrylic). Send a class-2 pointer into one of the legs so the beam hits the long slanted face from the inside at about 45 degrees.
   - Air behind that slanted face: the beam should bounce (total internal reflection). You should see the bounce, not a bright beam leaving that face.
   - Then put a drop of water on the outside of that same slanted face (household water is enough to try it). The bounce should weaken and the beam should escape into or through the drop — that is the controlled release. The TS-M01 paste can be used the same way in the model; water is the easier first try.
   - A leftover air gap (poor contact, dirty face, or a bubble) can keep the bounce going; the model treats that as frustrated TIR / a leaky gap, worst case.

4. FIRST HOME TEST (colour split): a 60-degree prism (or the same prism used on a colour-spread path), phone white LED through a narrow slit, a screen about 2 m away. Red + green class-2 pointers also show two colours, but white + slit shows a spread. This shows dispersion, not data rates.

5. A water-filled thin-wall box used as a prism cannot show this TIR bounce against water (the critical angle is near 88 degrees). Use a glass or acrylic 45-90-45 for the bounce-and-release test.

6. Optional: a magnifying glass (/ HD1M) can focus the already-existing beam to a smaller spot. It does not add energy. Keep the focused spot off eyes and skin.

7. If you think you may already have something that works: try the second test first with a class-2 pointer and a drop of water on a 45-90-45 prism, following the rules above. The software results are a modeled check of that same setup, not a substitute for what you see, and not proof of a data-rate.

8. This shows the ideas. It is not a bandwidth measurement and not a lab certification.

## Part 1 — ray + wave (refraction, dispersion, TIR, configurable sources)

Physics used: Snell's law, unpolarised Fresnel reflectance, Cauchy dispersion, TIR when the incidence angle exceeds the critical angle, and an evanescent 1/e depth for the wave side of TIR. Sources: home class-2 red/green pointers and a phone white LED + slit; plus memory-model (not home) narrow laser and gas/other emitter. Plasma was not added, because / verbatim is not on file.

- **worst** (alignment ±3.0 deg): best TIR demo: acrylic (PUBLIC), green pointer 532 nm (class 2), contrast 0.9876, visible=True, evanescent 1/e depth 0.246 µm. Best colour split at 2 m / 60°: acrylic (PUBLIC), phone white LED + slit, spread 34.88 mm vs blur 7.0 mm, resolved=True.
  HD1M magnifying glass (worst): energy throughput 0.837, modeled intensity gain at spot 2.32× (assumed 2.0 mm → 1.2 mm). Adds total energy: no.
- **mid** (alignment ±1.0 deg): best TIR demo: acrylic (PUBLIC), red pointer 650 nm (class 2), contrast 0.9909, visible=True, evanescent 1/e depth 0.31 µm. Best colour split at 2 m / 60°: acrylic (PUBLIC), phone white LED + slit, spread 34.88 mm vs blur 7.0 mm, resolved=True.
  HD1M magnifying glass (mid): energy throughput 0.877, modeled intensity gain at spot 9.74× (assumed 2.0 mm → 0.6 mm). Adds total energy: no.
- **best** (alignment ±0.3 deg): best TIR demo: acrylic (PUBLIC), red pointer 650 nm (class 2), contrast 0.9915, visible=True, evanescent 1/e depth 0.31 µm. Best colour split at 2 m / 60°: acrylic (PUBLIC), phone white LED + slit, spread 34.88 mm vs blur 7.0 mm, resolved=True.
  HD1M magnifying glass (best): energy throughput 0.897, modeled intensity gain at spot 57.39× (assumed 2.0 mm → 0.25 mm). Adds total energy: no.

Plain read: a 45-90-45 glass or acrylic prism still shows the bounce-vs-air demo in this model; a water-filled prism does not show TIR against water. Colour split is clearest with a 60° prism and a white LED + slit at about 2 m, or two class-2 pointers as a simpler two-colour check. These are idea demos, not memory bandwidth.

## Part 1 addendum — HDF1 diffraction as an alternative colour-split 

 verbatim: "Include diffraction I'm step4 too"
First-order grating equation (PUBLIC): d (sin θm − sin θi) = m λ. CD-style ~1.6 µm and DVD-style ~0.74 µm pitches are public example surfaces, not the invention. The part is including diffraction / grating / multi-slit / structured-ridge concepts in this system. Mechanism is interference, not refraction. Modeled, not lab. No TB/s assigned. Does not add total energy.

- **worst:** best modeled first-order split: DVD-style 0.74 um (PUBLIC example surface) at 0.0° incidence, spread 837.57 mm at 2 m vs blur 7.0 mm, resolved=True. Adds total energy: no.
- **mid:** best modeled first-order split: DVD-style 0.74 um (PUBLIC example surface) at 0.0° incidence, spread 837.57 mm at 2 m vs blur 7.0 mm, resolved=True. Adds total energy: no.
- **best:** best modeled first-order split: DVD-style 0.74 um (PUBLIC example surface) at 0.0° incidence, spread 837.57 mm at 2 m vs blur 7.0 mm, resolved=True. Adds total energy: no.

Plain read: a structured surface (a grating, or a public CD/DVD-style pitch used only as an example) can split white light into colours by diffraction, alongside the 60° prism split already in Part 1. Which setup looks clearer depends on pitch, angle, and blur; this model is a check of the idea, not a ranking that invents a data rate.

## Part 2 — second home test (45-90-45 TIR + controlled release)

 verbatim: 

| Case | BK7 + class-2 red, air (should hold) R / mode | same, water drop (should release) T / mode | same, TS-M01 paste T / mode | water-prism vs water R (should NOT hold) |
|---|---|---|---|---|
| worst (gap 2.0 µm assumed when contacting) | R=1.0 TIR | T=0.0 still_held | T=0.0 still_held | R=0.2567 released |
| mid (gap 0.2 µm assumed when contacting) | R=1.0 TIR | T=0.2246 released | T=0.2271 released | R=0.2567 released |
| best (gap 0.0 µm assumed when contacting) | R=1.0 TIR | T=0.9887 released | T=0.9997 released | R=0.0 released |

Plain read: in this model, a glass or acrylic 45-90-45 with a class-2 pointer holds the bounce when air is behind the slanted face, and releases when a water drop or TS-M01 paste makes contact, unless a leftover air gap (worst case, 2 µm in the model) keeps it leaky or still held. A water-filled prism cannot do this bounce-against-water demo. If you already have a prism and a class-2 pointer, the water-drop version is the one to try, following the light instructions above. Modeled, not lab.

## Tests: 15/15

- PASS: BK7 critical angle in air near 41.2 deg
- PASS: BK7 at 45 deg is TIR vs air
- PASS: BK7 at 45 deg is NOT TIR vs water (release path exists)
- PASS: water prism has no TIR vs water at 45
- PASS: HD1M does not add energy
- PASS: worst/mid/best present
- PASS: HDF1 mid has a usable first-order colour spread (model)
- PASS: HDF1 does not add energy
- PASS: HDF1 mid spread is finite and not a data-rate claim
- PASS: air contact holds TIR on BK7 red mid
- PASS: water contact releases on BK7 red mid
- PASS: TS-M01 contact also releases on BK7 mid
- PASS: water prism vs water does not do this TIR demo
- PASS: worst/mid/best present
- PASS: R+T <= 1+eps on recommended mid water

Nothing was filed, sent, or paid. Claims drafts were not edited. Trade-secret chemistry is not expanded here (TS-M01 only).

