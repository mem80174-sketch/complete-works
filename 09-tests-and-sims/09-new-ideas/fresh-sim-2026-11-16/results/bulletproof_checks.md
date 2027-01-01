| # | Check | Second method | Result | Compared with | Pass | Note |
|---|---|---|---|---|---|---|
| 1 | 3,000-bit base at 8 Gb/s | bits×rate/8 | 3.00 TB/s | decisions log 7:48 PM: ~3 TB/s | yes |  |
| 2 | Path skew 19.4 ps at 18 Gb/s | skew/UI | 0.349 UI | claim A8: ≤0.35 UI | yes |  |
| 3 | VR NVL72 TB/s per kW | 1,400 TB/s / 227 kW | 6.167 | model 6.17 | yes | inputs are NVIDIA yardstick figures cited in rack_v4.py |
| 4 | 12-site rack ×VR | 103.8/6.167 | 16.8× | report 16.8× | yes |  |
| 5 | Energy per bit, Gen-2 Best T4 | pkg W / (TB/s×8) | total 0.671 pJ/b; minus GPU and base laser 0.620 pJ/b | ceiling knob E 0.569 pJ/b + link energy | yes | power and bandwidth consistent within ~10 %; no free energy |
| 6 | Tower heat flux (footprint basis) | (pkg−GPU)/24 / 172.9 mm² | 3.36 kW/tower; 1.94 kW/cm² | lab embedded two-phase / microfluidic cooling demos reach ~1–1.7 kW/cm² (Van Erp et al., Nature 2020: 1.7 kW/cm²) | info | Ceiling is at the edge of published lab cooling; heat leaves via side walls + core (larger wetted area), so not impossible, but this is the top physics risk (lab item 63) |
| 7 | Coolant flow per Gen-2 Best package (wall 111.4 kW) | Q=m·cp·ΔT water, ΔT 10 K | 2.66 kg/s ≈ 160 L/min | rack-scale CDU flows | info | Large per package; consistent with a rack-module class part, not a socketed chip |
| 8 | T4 package area fit | GPU 3,200 + 24×172.9 mm² towers | 7,350 of 27,000 mm² (27 %) | must be <100 % with room for base tiles/routing | yes |  |
| 9 | T4 package vs Intel EMIB-T max (120×180 mm) | area compare | T4 150×180 = 27,000 mm² vs 21,600 mm² | EMIB-T announced max | **no** | T4 does NOT fit today's EMIB-T max; US-only contract path needs glass panel / larger substrate, or T3 size (120×150 fits) |
| 10 | Towers around GPU (T4) | sunburst 4:1 first ring 36 (parallel-shapes-gen3 G1) | 24 used | ≤36 | yes |  |
| 11 | Endpoint flux | model output | 0.89 W/mm² | EP_FLUX_MAX 1.0 | yes |  |
| 12 | TIR glass vs air/vacuum | Snell critical angle | 43.6° | 45–47° face | yes | marginal: <3° left for beam half-angle + tolerance |
| 13 | TIR glass vs water | Snell critical angle | 66.5° | 45–47° face | **no** |  |
| 14 | TIR glass vs underfill 1.5 | Snell critical angle | 90.0° | 45–47° face | **no** |  |
| 15 | TIR glass vs underfill 1.6 | Snell critical angle | 90.0° | 45–47° face | **no** |  |
| 16 | TIR LN (ne≈2.14 @1.3 µm, A) vs air/vacuum | Snell critical angle | 27.9° | 45–47° face | yes |  |
| 17 | TIR LN (ne≈2.14 @1.3 µm, A) vs water | Snell critical angle | 38.4° | 45–47° face | yes |  |
| 18 | TIR LN (ne≈2.14 @1.3 µm, A) vs underfill 1.5 | Snell critical angle | 44.5° | 45–47° face | yes | marginal: <3° left for beam half-angle + tolerance |
| 19 | TIR LN (ne≈2.14 @1.3 µm, A) vs underfill 1.6 | Snell critical angle | 48.4° | 45–47° face | **no** |  |
| 20 | TIR Si vs air/vacuum | Snell critical angle | 16.6° | 45–47° face | yes |  |
| 21 | TIR Si vs water | Snell critical angle | 22.3° | 45–47° face | yes |  |
| 22 | TIR Si vs underfill 1.5 | Snell critical angle | 25.4° | 45–47° face | yes |  |
| 23 | TIR Si vs underfill 1.6 | Snell critical angle | 27.2° | 45–47° face | yes |  |
| 24 | Radiator net flux 45 °C ε0.9 | 2εσT⁴−150 | 896 W/m²; 1 MW → 1,116 m² | parallel table 896/1,116 m² (45 °C); 1,437/696 (80 °C) | yes |  |
| 25 | Radiator net flux 80 °C ε0.9 | 2εσT⁴−150 | 1438 W/m²; 1 MW → 696 m² | parallel table 896/1,116 m² (45 °C); 1,437/696 (80 °C) | yes |  |
| 26 | Radiator stack product | multiply factors | 0.662 (−34 %) | −34 % | yes |  |
| 27 | Lateral offset for 0.5 dB | Gaussian: dB=4.343(d/w)² | 0.88 µm | 0.88 µm | yes |  |
| 28 | Rigid-body motion 0.5 g @ 100 Hz | a/(2πf)² | 12.42 µm | 12 / 1.4 / 0.12 µm | yes |  |
| 29 | Rigid-body motion 0.5 g @ 300 Hz | a/(2πf)² | 1.38 µm | 12 / 1.4 / 0.12 µm | yes |  |
| 30 | Rigid-body motion 0.5 g @ 1000 Hz | a/(2πf)² | 0.12 µm | 12 / 1.4 / 0.12 µm | yes |  |
| 31 | Rayleigh range 87 µm in glass | w0=√(zR λ/(π n)) | implies w0 ≈ 5.0 µm at 1.31 µm | offset check (row above) uses a 2.6 µm mode radius | info | Two parallel-job numbers assume different beams (5 µm waist in glass vs 2.6 µm mode at coupling); both fine on their own, but drawings must state one beam size per interface |
| 32 | Glass package yield | 0.80×0.995^44 | 64.2 % | model 63.8 % | yes |  |
| 33 | Latch-gating link energy | 1−0.22/0.267; 1−0.16/0.207 | 17.6 % / 22.7 % | −18–23 % | yes |  |
| 34 | Land price | $9.2M/40 acres | $230,000/acre | ~$230k | yes |  |
| 35 | Shape: rect4 vs square wall | perimeter of 121 mm² at 4:1 vs 1:1 | 55.0 vs 44.0 mm (25 %) | +25 % (PEAK-CEILING proposal) | yes |  |
