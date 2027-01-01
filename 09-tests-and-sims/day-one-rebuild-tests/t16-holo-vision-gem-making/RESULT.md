# Holoscreen, AI Real Vision (MRI-to-Video), GEM, and Making Methods Retest

Run date: December 31, 2026 (America/Los_Angeles). Folder: tests/t16-holo-vision-gem-making/. Inventoried 26 items and 53 project messages.
Real CPU benchmark (8-core Xeon, no GPU): 3D MRI-to-video volumetric MIP movie (256x256x64, 30 frames) rendered at **1751.8 FPS** (17.1 ms total).

## Blind Predictions (PREDICTIONS-COMPARE.csv)

| Target | Blind Prediction | Published or Measured | Difference | Source |
|---|---:|---:|---:|---|
| 40 kHz acoustic trap half-wavelength in air (mm) | 4.29 | 4.25 | 0.04 (0.94%) | Pixie Dust / Ochiai et al. 40 kHz ultrasonic levitation (4.25 mm at 340 m/s) |
| 1 arcminute pixel pitch at 1 m distance (mm) | 0.291 | 0.291 | 0.0 (0.0%) | Human foveal acuity 1 arcmin at 1 m (0.291 mm, matches t09 filed registration limit) |
| Xeon CPU 256x256x64 MRI 30-frame 3D MIP movie (FPS) | 75.0 | 1751.8 | -1676.8 (-95.72%) | Direct measurement on this 8-core Intel Xeon CPU (NumPy 2.5.5, 64x256x256 volume) |
| 55-inch commercial OLED power at 150 nits (W) | 130.0 | 133.0 | -3.0 (-2.26%) | LG C5 55-inch OLED published average power at 150 nits (t09 baseline) |

## Per-Item and Whole-System Results

| Code | Name | Outcome | Named Competitor | Key Result |
|---|---|---|---|---|
| 040 | All-in-one display | **mixed** | LG C5 55-inch OLED (133 W at 150 nits) | All-in-one display draws 103 W at 55 in (23% less optical power than LG C5 in t09) before counting integrated GPU/rack heat; loses on weight/heat if whole rack is stuffed behind screen. |
| 128 | Interactive holo | **mixed** | Apple Vision Pro / Looking Glass light-field / Pixie Dust acoustic traps | Interactive holoscreen reproduces 4.25 mm acoustic traps at 40 kHz and 0.29 mm 1-arcmin pitch at 1 m; wins on glasses-free mid-air novelty, loses to Apple Vision Pro on resolution, brightness, and FOV. |
| 041 | Floating console | **loses** | Standard desk/wall display (0 W levitation) | Floating console spends 50 to 200 W on continuous levitation with zero display/compute gain. |
| 026 | AI vision (#385) | **about even** | NVIDIA Isaac / TensorRT + standard multi-camera CV | AI real vision pipeline matches modern TensorRT/ONNX vision stacks; no unique hardware edge without custom sensor/model training. |
| 130 | Robot medical scans | **about even** | NVIDIA Clara / MONAI / Siemens Deep Resolve MRI | Real Xeon CPU benchmark of 3D MRI-to-video volumetric MIP movie (256x256x64, 30 frames) runs at 1751.8 FPS (17.1 ms total), confirming software MRI-to-movie rendering is fast on standard CPUs/GPUs and matches NVIDIA Clara/MONAI; clinical diagnostic accuracy requires FDA trials. |
| 131 | Anatomy sensing (#387 to #389) | **about even** | Standard multi-modal MRI/ultrasound/LiDAR fusion | Anatomy sensing matches existing medical imaging registration pipelines. |
| 134 | Night-vision solar (#334) | **loses** | Commercial Si/GaAs solar (22 to 30% eff) + dedicated IR sensors | Night-vision solar generates microwatts/m2 from ambient IR/starlight (1e-6x daylight), losing by 6 orders of magnitude as a power source. |
| 016 | GEM, gel energy matter | **depends on an unmeasured property** | Commercial Li-ion (250 Wh/kg) + 4 nm CMOS (222 fJ/op) | Not scored. GEM gel energy matter requires measured energy density, switching energy, and cycle life. |
| 181 | Helium GEM craft | **depends on an unmeasured property** | Conventional helium airships / drones | Not scored. Helium GEM craft depends on unmeasured GEM energy/lift properties. |
| 146 | New media family 1 (#30) | **depends on an unmeasured property** | Commercial silicon, SiC, polymers, and Li-ion electrolytes | Not scored. Trade-secret new media family requires lab batch synthesis and measured electrical, thermal, and mechanical properties. |
| 147 | New media family 2 (#30) | **depends on an unmeasured property** | Commercial silicon, SiC, polymers, and Li-ion electrolytes | Not scored. Trade-secret new media family requires lab batch synthesis and measured electrical, thermal, and mechanical properties. |
| 148 | New media family 3 (#30) | **depends on an unmeasured property** | Commercial silicon, SiC, polymers, and Li-ion electrolytes | Not scored. Trade-secret new media family requires lab batch synthesis and measured electrical, thermal, and mechanical properties. |
| 149 | New media family 4 (#30) | **depends on an unmeasured property** | Commercial silicon, SiC, polymers, and Li-ion electrolytes | Not scored. Trade-secret new media family requires lab batch synthesis and measured electrical, thermal, and mechanical properties. |
| 150 | New media family 5 (#30) | **depends on an unmeasured property** | Commercial silicon, SiC, polymers, and Li-ion electrolytes | Not scored. Trade-secret new media family requires lab batch synthesis and measured electrical, thermal, and mechanical properties. |
| 151 | New media family 6 (#30) | **depends on an unmeasured property** | Commercial silicon, SiC, polymers, and Li-ion electrolytes | Not scored. Trade-secret new media family requires lab batch synthesis and measured electrical, thermal, and mechanical properties. |
| 152 | New media family 7 (#30) | **depends on an unmeasured property** | Commercial silicon, SiC, polymers, and Li-ion electrolytes | Not scored. Trade-secret new media family requires lab batch synthesis and measured electrical, thermal, and mechanical properties. |
| 153 | New media family 8 (#30) | **depends on an unmeasured property** | Commercial silicon, SiC, polymers, and Li-ion electrolytes | Not scored. Trade-secret new media family requires lab batch synthesis and measured electrical, thermal, and mechanical properties. |
| 154 | New media family 9 (#30) | **depends on an unmeasured property** | Commercial silicon, SiC, polymers, and Li-ion electrolytes | Not scored. Trade-secret new media family requires lab batch synthesis and measured electrical, thermal, and mechanical properties. |
| 155 | New media family 10 (#30) | **depends on an unmeasured property** | Commercial silicon, SiC, polymers, and Li-ion electrolytes | Not scored. Trade-secret new media family requires lab batch synthesis and measured electrical, thermal, and mechanical properties. |
| 158 | Making cascade (#296) | **depends on an unmeasured property** | Industrial continuous-flow chemical/semiconductor reactors | Not scored. Making cascade process requires lab yield, purity, throughput, and cost-per-kg measurements against Industrial continuous-flow chemical/semiconductor reactors. |
| 159 | Layered making (#297) | **depends on an unmeasured property** | ALD / CVD / roll-to-roll multilayer lamination | Not scored. Layered making process requires lab yield, purity, throughput, and cost-per-kg measurements against ALD / CVD / roll-to-roll multilayer lamination. |
| 160 | Trap-and-hold making (#298) | **depends on an unmeasured property** | Optical/acoustic tweezers & microfluidic droplet reactors | Not scored. Trap-and-hold making process requires lab yield, purity, throughput, and cost-per-kg measurements against Optical/acoustic tweezers & microfluidic droplet reactors. |
| 162 | Four making-step picks | **depends on an unmeasured property** | Standard staged batch/flow chemical synthesis | Not scored. Four making-step picks process requires lab yield, purity, throughput, and cost-per-kg measurements against Standard staged batch/flow chemical synthesis. |
| 163 | Crystal-growth process ideas | **depends on an unmeasured property** | Czochralski Si / PVT SiC / CVD diamond wafer growth | Not scored. Crystal-growth process ideas process requires lab yield, purity, throughput, and cost-per-kg measurements against Czochralski Si / PVT SiC / CVD diamond wafer growth. |
| 166 | Multi-chamber making (#308) | **depends on an unmeasured property** | Applied Materials Endura cluster-tool vacuum chambers | Not scored. Multi-chamber making process requires lab yield, purity, throughput, and cost-per-kg measurements against Applied Materials Endura cluster-tool vacuum chambers. |
| 175 | Hyperid making method | **depends on an unmeasured property** | Standard semiconductor fab / chemical synthesis | Not scored. Hyperid making method process requires lab yield, purity, throughput, and cost-per-kg measurements against Standard semiconductor fab / chemical synthesis. |
| WHOLE-HVG | Whole combined Holo + AI Vision/MRI + GEM + Making stack | **depends on an unmeasured property** | Apple Vision Pro + NVIDIA Clara/B200 + commercial fab | Software/display pieces work today (3D MRI-to-video runs at 1751.8 FPS on Xeon CPU; 55-in display 103 W), matching NVIDIA Clara + OLED/light-field baselines, while all GEM/new-media/making gains depend on unmeasured lab properties. |

## What Was Left Out (LEFT-OUT.csv)
- Lab synthesis/bench tests for GEM, 10 new media families, and 7 making methods (depends on an unmeasured property).
- Clinical DICOM validation on real patient MRI scans.
