import json, math
A = json.load(open("results/sim_A_hotspot.json")); B = json.load(open("results/sim_B_well.json")); C = json.load(open("results/sim_C_dimples.json"))
D = json.load(open("results/sim_D_fluid.json")); E = json.load(open("results/sim_E_ballast.json"))
def g(x): return "%.6g" % x
def dB(x): return 10 * math.log10(x)
def v(d): return d["v"]
out = []
def w(s=""): out.append(s)

w("# Hotspot Pattern-Coating, Dimples and Reverse Dimples, and 064 Ballast Batch Harvest (public sweep)")
w()
w("Run: Fri Dec 11, 2026, evening PT (America/Los_Angeles). . Public-safe paper model only. Nothing was built, bench-tested, filed, sent or posted. No claim work and no claim text.")
w()
w("Every number below is a paper model with picked inputs and needs bench verification. Tags: [PUBLISHED] outside source, [DERIVED] closed-form physics, [MODELED] this sim, [ASSUMED] input picked here. Figures are shown to 6 significant digits; the results/*.json files hold the full double-precision values. Sims: sims/sim_A_hotspot.py, sim_B_well.py, sim_C_dimples.py, sim_D_fluid.py, sim_E_ballast.py (shared sims/common.py). Re-run with sims/run_all.sh.")
w()
w("the ideas tested (Dec 11, 2026):")
w("1. Use chaos, Fibonacci, golden-ratio and worst-case maps to find where light leaks most, then pattern-coat only there ().")
w("2. Golf-ball dimples and reverse dimples (bumps), added to every public family and compared ().")
w("3. Batch harvest of the 100 m pressure drop when flooding an empty 1 atm ballast tank or flushing a seawater battery (), with staged interlocking canal-lock compartments and Venturi eductor staging () and valved seawater intake ports that start the Venturi from ocean pressure ().")
w("4. Add diodes, reflectors, coating and patterns onto the sunken parabola well ().")
w()
w("Source notes [PUBLISHED, read through search summaries; the original papers were not opened]: Chyu, Yu, Ding, Downs and Soechting (1997) report staggered hemispherical and teardrop concavities raising channel heat transfer about 2.5 times over a smooth wall for Re 10,000 to 50,000, with pressure loss about half that of protruding turbulators. A dimple-plus-secondary-protrusion channel study reports Nu/Nu0 of about 2.1 to 2.2 at f/f0 of about 1.9 to 2.1. Achenbach (1972) gives smooth-sphere critical Re of about 3.5e5; Bearman and Harvey (1976) give golf-ball critical Re of about 6.0e4 (read in Asai et al., SpringerPlus 2013, 2:171). No published heat-transfer or drag data for Fibonacci (phyllotaxis) dimple layouts was found in this run, so every grid-versus-Fibonacci figure here is geometric or ray-based [MODELED] only.")
w()

# ---------------------------------------------------------------- Section 1
S = A["setup"]
w("## 1. Leak-hotspot pattern-coating in the 063 optical baffle cavity")
w()
w("Cavity [ASSUMED]: cylinder radius %s m, length %s m, entrance and exit apertures of radius %s m on the end caps (direct line-of-sight half angle %s deg [DERIVED]). Wall cells: %d [DERIVED] (48 around x 40 along the wall plus two caps of 6 x 24). Bare wall: diffuse reflectance %s [ASSUMED]; CNT black %s [ASSUMED, same as the diode run]; thin uniform black %s [ASSUMED]. Every figure counts only rays with at least one wall bounce (direct rays excluded). %d rays per scenario [ASSUMED]; evaluation rays are identical across coatings (paired comparison)." % (g(v(S["radius_m"])), g(v(S["length_m"])), g(v(S["aperture_radius_m"])), g(v(S["direct_line_of_sight_half_angle_deg"])), v(S["cells"]), g(v(S["rho_bare"])), g(v(S["rho_cnt"])), g(v(S["rho_thin"])), v(S["eval_rays_per_scenario"])))
w()
w("Scenarios: S1 = the stray the map was built for (cosine-law launch from the entrance aperture to 85 deg). S2 = unexpected grazing launch 75 to 89 deg. S3 = unexpected scatter source, a small wall spot at z = 0.12 m emitting diffusely. The map never saw S2 or S3.")
w()
b = A["bare"]
w("Reference return fraction out of the exit aperture [MODELED]: bare walls S1 %s (%s dB), S2 %s (%s dB), S3 %s (%s dB); 100%% CNT black S1 %s (%s dB), S2 %s (%s dB), S3 %s (%s dB); 100%% thin black S1 %s (%s dB), S2 %s (%s dB), S3 %s (%s dB)." % tuple(
    x for e in (A["bare"], A["full_cnt"], A["full_thin"]) for s in ("S1_mapped_cos_law_to_85deg", "S2_unexpected_grazing_75_to_89deg", "S3_unexpected_wall_spot_scatter") for x in (g(v(e[s]["exit_fraction"])), g(dB(v(e[s]["exit_fraction"]))))))
w()
w("### 1.1 Return fraction (dB) by coating strategy and area fraction [MODELED]")
w()
names = ["random_patches", "random_mc", "chaos_logistic", "chaos_tent", "chaos_arnold_cat", "fibonacci_lattice", "one_bounce_bound"]
label = {"random_patches": "Random patches (no map)", "random_mc": "Map: random MC pilot", "chaos_logistic": "Map: logistic chaos pilot", "chaos_tent": "Map: skew-tent chaos pilot", "chaos_arnold_cat": "Map: Arnold-cat chaos pilot", "fibonacci_lattice": "Map: Fibonacci / golden-angle pilot", "one_bounce_bound": "Deterministic one-bounce bound"}
SC = ["S1_mapped_cos_law_to_85deg", "S2_unexpected_grazing_75_to_89deg", "S3_unexpected_wall_spot_scatter"]
w("| Strategy | Area coated | S1 return, dB | S2 return, dB | S3 return, dB |")
w("|---|---|---|---|---|")
for nm in names:
    for f in ("0.1", "0.25", "0.5"):
        e = A["strategies"][nm][f]
        w("| %s | %s | %s | %s | %s |" % (label[nm], g(v(e["area_fraction_actual"])), *[g(dB(v(e[s]["exit_fraction"]))) for s in SC]))
w("| 100%% CNT black | 1 | %s | %s | %s |" % tuple(g(dB(v(A["full_cnt"][s]["exit_fraction"]))) for s in SC))
w("| 100%% thin black (rho %s) | 1 | %s | %s | %s |" % ((g(v(S["rho_thin"])),) + tuple(g(dB(v(A["full_thin"][s]["exit_fraction"]))) for s in SC)))
w("| Bare | 0 | %s | %s | %s |" % tuple(g(dB(v(A["bare"][s]["exit_fraction"]))) for s in SC))
w()
w("### 1.2 Gain over random patches at the same area, dB [MODELED] (positive = map lower return than random)")
w()
w("| Strategy | Area | S1 | S2 | S3 |")
w("|---|---|---|---|---|")
for nm in names[1:]:
    for f in ("0.1", "0.25", "0.5"):
        e = A["strategies"][nm][f]; r = A["strategies"]["random_patches"][f]
        w("| %s | %s | %s | %s | %s |" % (label[nm], f, *[g(dB(v(r[s]["exit_fraction"])) - dB(v(e[s]["exit_fraction"]))) for s in SC]))
w()
w("Map quality [MODELED]: share of the 60,000-ray reference leak weight that sits inside the top 25% of area picked by each map: " + "; ".join("%s %s" % (label[k], g(v(A["pilot_map_quality"][k]))) for k in names) + ". Random patches would capture 0.25 on average by construction.")
w()
w("### 1.3 Mass and cost [DERIVED from ASSUMED inputs]")
w()
w("| Coat | Area fraction | Mass, g | Cost, USD |")
w("|---|---|---|---|")
for f in ("0.1", "0.25", "0.5", "1.0"):
    m = A["mass_cost"][f]; w("| CNT black (10 g/m2, 2000 USD/m2) | %s | %s | %s |" % (f, g(v(m["cnt_mass_g"])), g(v(m["cnt_cost_usd"]))))
m = A["mass_cost"]["thin_full"]; w("| Thin black (1 g/m2, 50 USD/m2) | 1 | %s | %s |" % (g(v(m["mass_g"])), g(v(m["cost_usd"]))))
w()
w("Wall area is %s m2 [DERIVED]. Coating only 25%% saves 75%% of the CNT mass and cost [DERIVED]; the price is the return numbers in 1.1." % g(v(S["wall_area_m2"])))
w()
s1 = SC[0]
thin = v(A["full_thin"][s1]["exit_fraction"]); h10 = v(A["thin_vs_pocket"]["fib_10pct_cnt"][s1]["exit_fraction"]); h50 = v(A["strategies"]["fibonacci_lattice"]["0.5"][s1]["exit_fraction"])
c100 = v(A["full_cnt"][s1]["exit_fraction"])
bexp = math.log(thin / c100) / math.log(v(S["rho_thin"]) / v(S["rho_cnt"]))
rho_be = v(S["rho_thin"]) * (h50 / thin) ** (1.0 / bexp)
w("### 1.4 Honest read of 1.1 to 1.3 [MODELED]")
w()
w("- Equal-mass test: 10%% hotspot CNT (average 1 g/m2) leaves return %s on S1, while 100%% thin black (also 1 g/m2) leaves %s: the thin uniform coat is %s times lower [MODELED]. In this geometry thick pockets did not beat a thin full coat at equal mass." % (g(h10), g(thin), g(h10 / thin)))
w("- Why: the leak is carried by many diffuse bounces on uncoated area, so any bare patch at rho %s keeps feeding the exit aperture. Return scales close to the first power of wall rho (fitted exponent %s [DERIVED] from the two full-coat points), so a thin coat would need rho above about %s [DERIVED, power-law extrapolation] before 50%% hotspot CNT (%s) wins." % (g(v(S["rho_bare"])), g(bexp), g(rho_be), g(h50)))
w("- Fibonacci, tent, logistic, cat and random-MC pilots all reach nearly the same map quality (%s to %s) because the next-event score converges with 4,096 rays; chaos and golden-angle sampling showed no measurable edge over random sampling here [MODELED]." % (g(min(v(A["pilot_map_quality"][k]) for k in names[1:6])), g(max(v(A["pilot_map_quality"][k]) for k in names[1:6]))))
w("- Maps beat random patches on the scenario they were built for (S1) but lose or tie on the unexpected scenarios: see 1.2 (negative entries). A map tuned on one stray model misses scatter from sources it never sampled, and the deterministic one-bounce bound is worst on S3 at small area (it only sees single-bounce paths).")
w()

# ---------------------------------------------------------------- Section 2
w("## 2. Golf-ball dimples (concave) and reverse dimples (convex bumps), 063 optics")
w()
G = C["geometry"]
w("Surface [ASSUMED]: spherical-cap dimples or bumps of diameter 0.9 x pitch, relief h/D swept 0.05 to 0.5, on three layouts of the same count (%d points [DERIVED]): smooth, square grid, Fibonacci (Vogel golden-angle phyllotaxis, same mean area per point). Surface coverage %s (grid) and %s (Fibonacci) [MODELED]. Fibonacci nearest-neighbor spacing: min %s, mean %s, max %s pitches; pairs closer than one dimple diameter: %d [DERIVED] (grid: min %s, 0 pairs)." % (v(G["nn_grid"]["points"]), g(v(G["grid|concave|0.3"]["coverage"])), g(v(G["fib|concave|0.3"]["coverage"])), g(v(G["nn_fib"]["min_nn"])), g(v(G["nn_fib"]["mean_nn"])), g(v(G["nn_fib"]["max_nn"])), v(G["nn_fib"]["pairs_closer_than_D"]), g(v(G["nn_grid"]["min_nn"]))))
w("Method: deterministic ray marching over the height field with diffuse (Lambertian) walls, %d rays per incidence and azimuth; the effective reflectance for any wall rho is the mean of rho^n over rays that escape after n bounces [MODELED]. Specular mirrors, wave optics and polarization are not modeled; valid only when D is much larger than the wavelength." % 6000)
w()
O = C["optics"]
def oe(kind, typ, h, th, rho): return v(O["%s|%s|%g" % (kind, typ, h)]["theta_%g" % th]["rho_eff_" + rho])
w("### 2.1 Effective reflectance, CNT black wall (rho 0.00035), incidence 45 deg [MODELED]")
w()
w("| h/D | Grid concave | Grid convex | Fibonacci concave | Fibonacci convex | Fibonacci concave vs flat, dB |")
w("|---|---|---|---|---|---|")
for h in (0.05, 0.1, 0.15, 0.2, 0.3, 0.4, 0.5):
    rr = "cnt_black_3p5e-4"
    w("| %g | %s | %s | %s | %s | %s |" % (h, g(oe("grid", "concave", h, 45, rr)), g(oe("grid", "convex", h, 45, rr)), g(oe("fib", "concave", h, 45, rr)), g(oe("fib", "convex", h, 45, rr)), g(dB(oe("fib", "concave", h, 45, rr) / v(S["rho_cnt"])))))
w()
w("### 2.2 Effective reflectance, bare diffuse wall (rho 0.5), all incidences [MODELED]")
w()
w("| h/D | Layout | Concave 0 deg | Concave 45 deg | Concave 75 deg | Convex 0 deg | Convex 45 deg | Convex 75 deg |")
w("|---|---|---|---|---|---|---|---|")
for h in (0.1, 0.3, 0.5):
    for kind in ("grid", "fib"):
        w("| %g | %s | %s |" % (h, kind, " | ".join(g(oe(kind, t, h, th, "bare_diffuse_0p5")) for t in ("concave", "convex") for th in (0, 45, 75))))
w()
w("### 2.3 Comparison with the Christmascene CNT tile figure")
w()
best = min(oe(k, t, 0.5, th, "cnt_black_3p5e-4") for k in ("grid", "fib") for t in ("concave", "convex") for th in (0, 45, 75))
w("Best dimpled or bumped flat CNT wall in this sweep: rho_eff %s [MODELED] (h/D 0.5), a factor %s lower than flat CNT 0.00035 [MODELED]. The earlier Christmascene CNT tile return was 3.03171e-05 [MODELED, 063 diode run], which is %s times lower than the best dimpled flat wall here [MODELED]. Dimples help a flat black wall modestly; they do not replace the multi-bounce tile geometry." % (g(best), g(v(S["rho_cnt"]) / best), g(best / 3.03171e-05)))
w()
w("### 2.4 Honest read [MODELED]")
w()
w("- Concave dimples and convex bumps of equal relief give nearly the same trapping on diffuse walls (valleys between bumps trap like dimples); differences are within %s at 45 deg for h/D 0.3. Convex bumps lose at 75 deg and h/D 0.5 (rho_eff %s vs concave %s at rho 0.5)." % (g(abs(oe("fib", "concave", 0.3, 45, "bare_diffuse_0p5") - oe("fib", "convex", 0.3, 45, "bare_diffuse_0p5"))), g(oe("fib", "convex", 0.5, 75, "bare_diffuse_0p5")), g(oe("fib", "concave", 0.5, 75, "bare_diffuse_0p5"))))
w("- Grid versus Fibonacci made no meaningful difference to trapping (largest gap across the sweep %s in rho_eff, rho 0.5 [MODELED]); the layout matters for coverage uniformity and grating lobes, not for ray trapping at this relief." % g(max(abs(oe("grid", t, h, th, "bare_diffuse_0p5") - oe("fib", t, h, th, "bare_diffuse_0p5")) for t in ("concave", "convex") for h in (0.05, 0.1, 0.15, 0.2, 0.3, 0.4, 0.5) for th in (0, 45, 75))))
w("- Shallow dimples (h/D 0.05) do almost nothing (rho_eff %s vs flat 0.5). Only h/D at or above 0.3 gives a visible drop, and the surface area ratio rises to %s [MODELED] at h/D 0.5." % (g(oe("fib", "concave", 0.05, 45, "bare_diffuse_0p5")), g(v(G["fib|concave|0.5"]["area_ratio"]))))
w()

# ---------------------------------------------------------------- Section 3
w("## 3. Combined 063 test: sunken parabola + diodes + reflectors + ultra-black coating + hotspot and dimple patterns ()")
w()
BS = B["setup"]
w("Geometry [ASSUMED]: paraboloid floor, focal length %s m, vertex depth %s m, rim at z = -0.03 m, cylindrical side wall radius %s m up to z = 0; entrance aperture radius %s m [DERIVED] (set by the collar so every layer sees the same light); pinpoint absorber sphere of radius %s m at the focus with absorptance %s [MODELED, 063 diode-cone run]. Mirror reflectance %s specular [ASSUMED]; bare wall %s diffuse [ASSUMED]; CNT wall %s [ASSUMED]; dimpled CNT wall rho_eff %s [MODELED, section 2, Fibonacci concave h/D 0.3 at 45 deg]. Internal reflector = specular 15 deg tilted conical collar in the top 0.015 m of wall [ASSUMED]. Diode window [ASSUMED]: single-stage Faraday isolator, 38 dB reverse isolation, forward 0.891251 [MODELED, 063 diode run], acceptance half angle 2 deg, blackened housing face, fused-silica window Fresnel loss %s per surface uncoated [DERIVED] or %s per surface with AR coat [ASSUMED]. %d rays per case." % (g(v(BS["focal_m"])), g(v(BS["vertex_depth_m"])), g(v(BS["sidewall_radius_m"])), g(v(BS["aperture_radius_m"])), g(v(BS["absorber_radius_m"])), g(v(BS["absorber_absorptance"])), g(v(BS["mirror_rho"])), g(v(BS["wall_bare_rho"])), g(v(BS["wall_cnt_rho"])), g(v(BS["dimpled_cnt_rho_eff"])), g(v(BS["fresnel_uncoated_fused_silica"])), g(v(BS["ar_residual_per_surface"])), v(BS["rays"])))
w()
w("Stray = Lambertian light entering the aperture out to 80 deg. Pinpoint beam = collimated light over the whole aperture with the stated divergence or tilt. Every layer adds to the one above it unless marked as a variant; L1h swaps L1's full coat for a 25%% hotspot pattern picked by a Fibonacci-lattice pilot trace on the bare-wall well. Energy balance residual (all outcomes sum to 1) is at most %s [DERIVED] across layers." % g(max(abs(v(L["stray"]["energy_residual"])) for L in B["layers"].values())))
w()
w("| Layer | Stray return out of aperture, dB | Stray into pinpoint absorber | Beam div 0.5 deg: absorbed | Tilt 2 deg: absorbed | Tilt 4 deg: absorbed | Tilt 4 deg: returned |")
w("|---|---|---|---|---|---|---|")
for nm, L in B["layers"].items():
    s = L["stray"]
    ret = v(s["return_fraction_with_diode"]) if "return_fraction_with_diode" in s else v(s["return_fraction"])
    w("| %s | %s (%s) | %s | %s | %s | %s | %s |" % (nm, g(dB(ret)), g(ret), g(v(s["absorber_fraction"])), g(v(L["beam_div_0.5"]["absorber_fraction"])), g(v(L["beam_tilt_2"]["absorber_fraction"])), g(v(L["beam_tilt_4"]["absorber_fraction"])), g(v(L["beam_tilt_4"]["return_fraction"]))))
w()
Et = B["etendue"]
w("### 3.1 Etendue and reflection bounds [DERIVED]")
w()
w("- Full-capture half angle onto a sphere of radius %s m under a %s m aperture: asin(2 ra / Ra) = %s deg. A perfect concentrator cannot send more of the wide stray to the absorber than %s of it (etendue ratio 4 ra^2 / (Ra^2 sin^2 80 deg)); the simulated layers reach at most %s of the stray at the absorber, below the bound as required." % (g(v(BS["absorber_radius_m"])), g(v(BS["aperture_radius_m"])), g(v(Et["max_half_angle_full_capture_deg"])), g(v(Et["max_stray_capture_fraction"])), g(max(v(L["stray"]["absorber_fraction"]) for L in B["layers"].values()))))
w("- The diode window accepts only %s of the stray (sin^2 2 deg / sin^2 80 deg); the rest meets the blackened face. Two uncoated fused-silica surfaces lose %s of the pinpoint beam [DERIVED]; with AR coat %s [ASSUMED]." % (g(v(Et["diode_accepted_stray_fraction"])), g(v(Et["window_two_surface_fresnel_loss_uncoated"])), g(v(Et["window_two_surface_loss_ar"]))))
w()
L0, L1, L1h, L2, L3, L4, L5 = [B["layers"][k] for k in B["layers"]]
w("### 3.2 What each layer did [MODELED]")
w()
w("- L0 to L1 (ultra-black walls): stray return %s to %s; pinpoint beam capture unchanged at %s (mirror reflectance %s limits it)." % (g(v(L0["stray"]["return_fraction"])), g(v(L1["stray"]["return_fraction"])), g(v(L1["beam_div_0.5"]["absorber_fraction"])), g(v(BS["mirror_rho"]))))
w("- L1h (25%% hotspot pattern instead of full coat): stray return %s versus %s for full coat and %s for bare walls; 25%% of the area gives %s of the full-coat improvement [MODELED]." % (g(v(L1h["stray"]["return_fraction"])), g(v(L1["stray"]["return_fraction"])), g(v(L0["stray"]["return_fraction"])), g((v(L0["stray"]["return_fraction"]) - v(L1h["stray"]["return_fraction"])) / (v(L0["stray"]["return_fraction"]) - v(L1["stray"]["return_fraction"])))))
w("- L2 (concave dimples on the black wall): stray return %s versus %s without dimples, a change of %s dB [MODELED]; the wall was already absorbing, so most of the remaining return is mirror-reflected light that never touches the wall." % (g(v(L2["stray"]["return_fraction"])), g(v(L1["stray"]["return_fraction"])), g(dB(v(L2["stray"]["return_fraction"]) / v(L1["stray"]["return_fraction"])))))
w("- L3 (specular reflector collar): stray return rose to %s from %s, because a polished collar redirects light back out as well as down. Honest loss: the reflector made wide-angle rejection worse [MODELED]. Tilt-4-deg capture changed from %s to %s." % (g(v(L3["stray"]["return_fraction"])), g(v(L2["stray"]["return_fraction"])), g(v(L2["beam_tilt_4"]["absorber_fraction"])), g(v(L3["beam_tilt_4"]["absorber_fraction"]))))
w("- L4 (black outer mirror ring, r > 0.018 m): stray return fell to %s but beam capture fell from %s to %s, because the mirror area that feeds the pinpoint absorber shrank. A direct trade of pinpoint power for stray rejection [MODELED]." % (g(v(L4["stray"]["return_fraction"])), g(v(L3["beam_div_0.5"]["absorber_fraction"])), g(v(L4["beam_div_0.5"]["absorber_fraction"]))))
w("- L5 (diode window): the stray that exits back toward the source drops to %s (%s dB) from %s, but this floor is set by the diode housing face (coat rho %s), not by the 38 dB isolation; the pinpoint beam pays the forward loss, %s absorbed versus %s. Light already traveling forward is not stopped by the diode (the 063 diode-run caveat stands)." % (g(v(L5["stray"]["return_fraction_with_diode"])), g(dB(v(L5["stray"]["return_fraction_with_diode"]))), g(v(L5["stray"]["without_diode_return"])), g(v(BS["wall_cnt_rho"])), g(v(L5["beam_div_0.5"]["absorber_fraction"])), g(v(L4["beam_div_0.5"]["absorber_fraction"]))))
w("- Pinpoint capture falls off between 2 deg tilt (%s) and 4 deg tilt (%s at L0) because paraboloid coma moves the focal spot off the 1 mm absorber; this is a lens-error limit on top of the etendue limit [MODELED]." % (g(v(L0["beam_tilt_2"]["absorber_fraction"])), g(v(L0["beam_tilt_4"]["absorber_fraction"]))))
w()

# ---------------------------------------------------------------- Section 4
Dd = D
w("## 4. 048/050 cooling plates and 039/042 airflow channels: dimples versus bumps")
w()
w("What this run can and cannot compute: no CFD was run. The figures are (a) geometric area gain from the height fields, (b) published enhancement points, (c) TPF arithmetic, and (d) roughness-style friction bounds. Fibonacci versus grid has no flow data.")
w()
w("### 4.1 Geometric area ratio of the textured surface (pure area, no flow change) [MODELED]")
w()
w("| h/D | Grid | Fibonacci | Coverage grid | Coverage Fibonacci |")
w("|---|---|---|---|---|")
for h in (0.05, 0.1, 0.15, 0.2, 0.3, 0.4, 0.5):
    w("| %g | %s | %s | %s | %s |" % (h, g(v(G["grid|concave|%g" % h]["area_ratio"])), g(v(G["fib|concave|%g" % h]["area_ratio"])), g(v(G["grid|concave|%g" % h]["coverage"])), g(v(G["fib|concave|%g" % h]["coverage"]))))
w()
w("Concave and convex of equal relief have the same area ratio. Even at h/D 0.5 the area gain is %s, far below the published Nu/Nu0 of about 2.5, so almost all of the published enhancement comes from flow mixing, not area [DERIVED comparison]." % g(v(G["fib|concave|0.5"]["area_ratio"])))
w()
w("### 4.2 Thermal performance factor TPF = (Nu/Nu0) / (f/f0)^(1/3) [DERIVED arithmetic]")
w()
w("| Nu/Nu0 \\ f/f0 | " + " | ".join(str(x) for x in (1.5, 1.9, 2.0, 2.1, 3.0, 4.0, 6.0)) + " |")
w("|---|" + "---|" * 7)
for n in (2.0, 2.1, 2.2, 2.5):
    w("| %g | %s |" % (n, " | ".join(g(v(D["tpf_table"]["%g|%g" % (n, f)])) for f in (1.5, 1.9, 2.0, 2.1, 3.0, 4.0, 6.0))))
w()
w("- Published dimple plus secondary-protrusion point (Nu/Nu0 2.1 to 2.2, f/f0 1.9 to 2.1): TPF %s to %s [DERIVED]." % (g(v(D["tpf_secondary_protrusion_range"]["low"])), g(v(D["tpf_secondary_protrusion_range"]["high"]))))
w("- TPF stays above 1 only while f/f0 < (Nu/Nu0)^3: break-even f/f0 is %s at Nu/Nu0 2.0, %s at 2.1, %s at 2.2 and %s at 2.5 [DERIVED]." % tuple(g(v(D["breakeven_f_ratio"][k])) for k in ("2", "2.1", "2.2", "2.5")))
w("- Chyu et al. found concavity pressure loss about half that of protruding turbulators. If a protruding element has twice the friction at equal Nu, the dimple TPF is %s times higher [DERIVED]. This supports the expectation that concave dimples beat convex bumps or pin-fins on TPF; the f/f0 value itself was not retrieved, so the expectation is a ratio, not a table value." % g(v(D["protrusion_vs_dimple_tpf_ratio_if_loss_doubles"])))
w()
w("### 4.3 Friction penalty if the texture acts like roughness (upper bound) [MODELED]")
w()
w("Colebrook-White pipe flow with sand-grain roughness set equal to the texture depth (a pessimistic bound; real dimples shed vortices and are not sand-grain roughness).")
w()
w("| Dh, m | Re | ks, mm | ks/Dh | f/f0 bound |")
w("|---|---|---|---|---|")
for k, e in D["pipe_friction"].items():
    p = dict(x.split("=") for x in k.split("|") if "=" in x)
    if p["Re"] in ("100000.0", "1e+05") or float(p["Re"]) == 1e5:
        w("| %s | %s | %s | %s | %s |" % (p["Dh"], p["Re"], g(float(p["ks"]) * 1e3), g(v(e["rel_rough"])), g(v(e["f_over_f0_upper_bound"]))))
w()
w("Reading: dimples 0.5 mm deep in a 10 mm channel at Re 1e5 would cost at most f/f0 %s if they behaved as sand roughness, against the published f/f0 of about 2 for working dimpled channels; so the published numbers sit near the roughness bound, and deeper texture on larger channels loses TPF quickly [MODELED]." % g(v(D["pipe_friction"]["Dh=0.01|Re=100000|ks=0.0005"]["f_over_f0_upper_bound"])))
w()

# ---------------------------------------------------------------- Section 5
w("## 5. 064 subsea hulls and intakes, 040 plumbing: drag crisis and skin friction")
w()
w("Model [MODELED]: a sphere or bluff body's Cd(Re) is a logistic step in log10 Re. Inputs: critical Re 3.5e5 smooth and 6.0e4 dimpled [PUBLISHED]; pre-crisis Cd 0.47, smooth post-crisis 0.10 plus 0.04 per decade of Re above 10^5.6, dimpled post-crisis 0.25 plus 0.01 per decade above Re 1e5 [ASSUMED plateau values, not from a source I opened]. Treat plateau heights as placeholders; the crossover Reynolds numbers are the sourced part.")
w()
w("| Re | Cd smooth | Cd dimpled | Dimpled / smooth |")
w("|---|---|---|---|")
for k, e in sorted(D["drag_crisis"].items(), key=lambda kv: float(kv[0])):
    w("| %s | %s | %s | %s |" % (k, g(v(e["cd_smooth"])), g(v(e["cd_dimpled"])), g(v(e["ratio_dimpled_over_smooth"]))))
w()
w("- Window where dimples win: Re from about 6e4 to 3.5e5. Above the smooth-sphere crisis the dimpled body is %s times worse at Re 5e5 and %s times worse at Re 1e7 [MODELED, plateau values ASSUMED]. At Re 3e4 or below there is no difference." % (g(v(D["drag_crisis"]["500000"]["ratio_dimpled_over_smooth"])), g(v(D["drag_crisis"]["1e+07"]["ratio_dimpled_over_smooth"]))))
w("- A 0.3 m bluff cylinder-or-sphere-class intake or sensor pod in seawater (nu 1.19e-6 m2/s [PUBLISHED, approximate, 15 C]) sits at Re %s at 0.2 m/s and %s at 1.2 m/s [DERIVED], inside the window; at 3 m/s it is at Re %s [DERIVED], past it." % (g(v(D["subsea_bluff"]["U=0.2"]["Re"])), g(v(D["subsea_bluff"]["U=1.2"]["Re"])), g(v(D["subsea_bluff"]["U=3"]["Re"]))))
w()
w("Drag per frontal-area unit (0.5 rho U^2 Cd, rho 1025 kg/m3) [MODELED]: " + "; ".join("U %s m/s: smooth %s Pa, dimpled %s Pa" % (k[2:], g(v(e["drag_per_area_smooth_Pa"])), g(v(e["drag_per_area_dimpled_Pa"]))) for k, e in D["subsea_bluff"].items()) + ".")
w()
w("### 5.1 Streamlined hulls and pipes: skin-friction penalty [MODELED]")
w()
w("ITTC-57 line Cf0 = 0.075 / (log10 Re - 2)^2 and Bowden-Davison roughness allowance dCf = (105 (ks/L)^(1/3) - 0.64) x 1e-3 [PUBLISHED formulas], with ks set equal to the texture depth (upper bound).")
w()
w("| L, m | U, m/s | Re | Cf0 | ks, mm | dCf | Penalty vs Cf0 |")
w("|---|---|---|---|---|---|---|")
for k, e in D["hull_friction"].items():
    p = dict(x.split("=") for x in k.split("|") if "=" in x)
    w("| %s | %s | %s | %s | %s | %s | %s |" % (p["L"], p["U"], g(v(e["Re"])), g(v(e["Cf0"])), g(float(p["ks"]) * 1e3), g(v(e["dCf"])), g(v(e["penalty_fraction"]))))
w()
w("Reading: on an already streamlined high-Re hull there is no bluff-body separation to delay, so texture deep enough to matter at the sphere scale costs 24% or more extra skin friction at 100 m length and 61% or more at 10 m length in this bound. Dimples on hulls and straight pipes are a loss in this model; on bluff intakes, fairings behind struts and sensor pods in the 6e4 to 3.5e5 window they can cut drag. The pipe friction bounds in 4.3 apply to 040 plumbing the same way.")
w()

# ---------------------------------------------------------------- Section 6
w("## 6. 051 acoustic and vibration surfaces: concave cavity versus convex diffuser")
w()
w("Method [MODELED]: Kirchhoff far field in the x-z plane from a rigid patch (the same 9 x 9 pitch height fields), normal incidence, 33 receivers from -80 to +80 deg; diffusion coefficient d = ((sum I)^2 - sum I^2) / ((n-1) sum I^2) (ISO 17497-2 form). kD = k x dimple diameter; for D = 20 mm in air (343 m/s [PUBLISHED standard value]) kD of 0.5, 1, 2, 4, 8 is about 1.37, 2.73, 5.47, 10.9 and 21.9 kHz [DERIVED].")
w()
Ac = C["acoustics"]
w("| kD | Smooth d | Grid h/D 0.3 d | Fibonacci h/D 0.3 d | Specular change h/D 0.3, dB | Grid peak off-specular vs smooth specular, dB | Fibonacci peak off-specular, dB |")
w("|---|---|---|---|---|---|---|")
for kd in (0.5, 1, 2, 4, 8):
    gk = Ac["grid|concave|0.3|kD=%g" % kd]; fk = Ac["fib|concave|0.3|kD=%g" % kd]
    w("| %g | %s | %s | %s | %s | %s | %s |" % (kd, g(v(Ac["smooth|kD=%g" % kd]["diffusion"])), g(v(gk["diffusion"])), g(v(fk["diffusion"])), g(v(fk["specular_change_dB"])), g(v(gk["peak_offspec_vs_smooth_specular_dB"])), g(v(fk["peak_offspec_vs_smooth_specular_dB"]))))
w()
w("- Exact symmetry [DERIVED]: for a rigid surface at normal incidence, flipping a dimple into a bump of equal height conjugates the Kirchhoff phase, which mirrors the pattern in angle. Diffusion coefficient and specular change are identical for concave and convex in this model (they match to all printed digits in results/sim_C_dimples.json). Any concave-versus-convex difference comes from multiple scattering, shadowing and cavity resonance that the model leaves out.")
w("- Below kD 2 the surface is acoustically smooth (d within 0.01 of smooth, specular change under 0.7 dB at h/D 0.3). The first real specular reduction is at kD 4 (%s dB) and kD 8 (%s dB) for h/D 0.3 [MODELED]." % (g(v(Ac["fib|concave|0.3|kD=4"]["specular_change_dB"])), g(v(Ac["fib|concave|0.3|kD=8"]["specular_change_dB"]))))
w("- At kD 8 the square grid scores a higher d (%s) than Fibonacci (%s) in this single-plane receiver set, because the grid puts energy into discrete grating lobes that land on receivers; the peak off-specular level is %s dB for the grid and %s dB for Fibonacci relative to the smooth specular peak. A lower peak means the energy is spread rather than concentrated; the diffusion coefficient alone does not capture that [MODELED]." % (g(v(Ac["grid|concave|0.3|kD=8"]["diffusion"])), g(v(Ac["fib|concave|0.3|kD=8"]["diffusion"])), g(v(Ac["grid|concave|0.3|kD=8"]["peak_offspec_vs_smooth_specular_dB"])), g(v(Ac["fib|concave|0.3|kD=8"]["peak_offspec_vs_smooth_specular_dB"]))))
w("- Rigid dimples do not absorb. The Helmholtz or cavity idea needs a lossy neck or porous fill to remove energy; this model has none, so it does not test absorption. The Kirchhoff method also loses accuracy for deep cavities (h/D 0.3 and up at kD 4 and up).")
w()

# ---------------------------------------------------------------- Section 7
w("## 7. 064 ballast flood, seawater battery flush, staged canal-lock compartments and Venturi staging")
w()
Hd = E["head"]; En = E["energy"]
w("### 7.1 Energy per 1 m3 flooded at 100 m [DERIVED unless marked]")
w()
w("- Gauge head: rho g h = 1025 x 9.80665 x 100 = %s Pa [DERIVED] (rho 1025 kg/m3 [ASSUMED]). Ambient absolute pressure %s Pa. If the tank interior is held at 1 atm (vented to a 1 atm reservoir or gas bag), the pressure step across the flooding valve is exactly the gauge head, so the ideal work per m3 is %s J [DERIVED] (the 1.005 MJ/m3 figure, now with the exact value)." % (g(v(Hd["dP_Pa"])), g(v(Hd["P_amb_abs_Pa"])), g(v(Hd["energy_per_m3_J"]))))
w("- Turbine or ram mechanical recovery at assumed efficiencies [MODELED]: 0.6 gives %s J, 0.8 gives %s J, 0.9 gives %s J." % (g(v(En["turbine_eta_0.6"])), g(v(En["turbine_eta_0.8"])), g(v(En["turbine_eta_0.9"]))))
w("- Sealed tank with trapped 1 atm air (no vent), isothermal fill [DERIVED]: water in %s m3, ideal turbine work %s J, with %s J left stored as compressed air. Adiabatic (gamma 1.4) fill: water in %s m3, ideal turbine work %s J. A sealed tank harvests less than the vented case because the air takes back part of the head." % (g(v(En["sealed_air_tank_isothermal"]["water_in_m3"])), g(v(En["sealed_air_tank_isothermal"]["turbine_work_ideal_J"])), g(v(En["sealed_air_tank_isothermal"]["air_compression_store_J"])), g(v(En["sealed_air_tank_adiabatic"]["water_in_m3"])), g(v(En["sealed_air_tank_adiabatic"]["turbine_work_ideal_J"]))))
w("- Seawater or sea-salt battery flush [ASSUMED 50 kPa across the electrolyte channels]: pushing 1 m3 through costs %s J, which is %s of the head [DERIVED]; the other %s J is either throttled or caught by a turbine in series." % (g(v(En["flush_energy_per_m3_flushed_at_50kPa_J"])), g(v(En["flush_share_of_head"])), g(v(En["flood_remaining_after_flush_J"]))))
w("- Cycle limit [DERIVED]: harvesting happens once per flood. Expelling 1 m3 against the same head with an ideal pump costs %s J (>= the harvest, equal only at 100%% efficiency in both directions). Blowing it out with 1 atm-sourced gas compressed isothermally to ambient costs %s J, which is %s times the pump bound. Round trip with turbine 0.6 and pump 0.7 nets %s J input per m3 [MODELED]; at turbine 0.8 it nets %s J. So the harvest is not a source of net energy, only a way to avoid throwing the head away." % (g(v(En["pump_ideal_expel_J"])), g(v(En["blow_out_with_1atm_gas_isothermal_J"])), g(v(En["blow_over_pump_ratio"])), g(v(En["round_trip_turbine_then_pump_eta_0.6_pump_0p7_net_input_J"])), g(v(En["round_trip_turbine_then_pump_eta_0.8_pump_0p7_net_input_J"]))))
w()
w("### 7.2 Staged interlocking canal-lock compartments () [DERIVED]")
w()
w("n equal pressure steps in series; velocity from v = Cd sqrt(2 dP / rho) with Cd 0.97 [ASSUMED]. Cavitation number sigma = (p_downstream - p_vapor) / dP for the first stage, vapor pressure 1706 Pa [ASSUMED].")
w()
w("| Stages n | Stage dP, Pa | Jet velocity, m/s | sigma (first stage) | Peak pump head per stage, Pa | Total throttled loss if no energy is recovered, J |")
w("|---|---|---|---|---|---|")
for n, e in sorted(E["stages"].items(), key=lambda kv: int(kv[0])):
    w("| %s | %s | %s | %s | %s | %s |" % (n, g(v(e["stage_dP_Pa"])), g(v(e["jet_velocity_m_s"])), g(v(e["sigma_first_stage"])), g(v(e["peak_pump_head_per_stage_Pa"])), g(v(e["total_throttle_loss_J"]))))
w()
w("- Staging does not reduce the total dissipated energy for one fixed drop: n steps of dP/n dissipate the same %s J [DERIVED]. What staging changes is the peak: valve and pump head per stage falls as 1/n, jet velocity as 1/sqrt(n), and sigma rises from %s (a cavitating jet) to above 1.5 [ASSUMED threshold] at n = %d [DERIVED]." % (g(v(En["pump_ideal_expel_J"])), g(v(E["stages"]["1"]["sigma_first_stage"])), v(E["stages_needed_for_sigma"]["n"])))
w("- Energy is saved only when stages exchange work, as simultaneously flooding and draining chambers do in an isobaric pressure exchanger. Electric input to expel 1 m3 while another chamber floods, with booster pump efficiency 0.7 [ASSUMED]: exchanger efficiency 0.80 gives %s J, 0.90 gives %s J, 0.95 gives %s J, 0.98 gives %s J [MODELED, exchanger efficiencies are swept inputs]. Net expulsion of a volume that is not matched by a flood still costs rho g h per m3." % tuple(g(v(E["exchanger_pair_electric_per_m3_expelled_J"]["eta_x_%s" % k])) for k in ("0.8", "0.9", "0.95", "0.98")))
w()
w("### 7.3 Venturi (jet-pump) eductor model [MODELED]")
w()
JI = E["jet_inputs"]
w("Constant-pressure mixing with throat momentum balance, nozzle velocity coefficient %s, throat loss coefficient %s, diffuser recovery %s [ASSUMED]. R = nozzle area / throat area; M = entrained flow / motive flow; H = (P_discharge - P_suction) / (P_motive - P_suction); efficiency = M H / (1 - H)." % (g(v(JI["nozzle_velocity_coeff"])), g(v(JI["throat_loss_coeff"])), g(v(JI["diffuser_recovery"]))))
w()
w("| R | Shutoff head ratio H0 | Max efficiency | M at max | H at max |")
w("|---|---|---|---|---|")
for k, e in E["jet_table"].items():
    w("| %s | %s | %s | %s | %s |" % (k[2:], g(v(e["H0_shutoff_head_fraction"])), g(v(e["max_efficiency"])), g(v(e["M_at_max"])), g(v(e["H_at_max"]))))
w()
w("- Best model efficiency %s at R = %s [MODELED]. The earlier vortex and fluidic run quoted a maximum jet efficiency of 0.363065 [MODELED, earlier run]. The two differ because this model's loss coefficients are picked inputs; use 0.363065 as the conservative planning number until a jet pump is measured. A lossless bound for the same momentum model is %s [DERIVED]." % (g(v(E["jet_best"]["max_efficiency"])), g(v(E["jet_best"]["R"])), g(v(E["jet_lossless_max_efficiency"]))))
w("- Zero moving parts: the motive stream is the sea itself, the entrained stream comes from the lower-pressure chamber, and no electric pump is involved in the eductor.")
w()
w("### 7.4 Valved seawater intake at 100 m that self-starts the Venturi () [MODELED]")
w()
SS = E["self_start"]
w("Setup [ASSUMED]: intake port with a spring check valve cracking at %s Pa; motive nozzle diameter %s m; suction chamber vented to a 1 atm gas bag at 1 atm (holds P_suction at %s Pa); receiving chamber 1 m3 sealed, air at 1 atm compressing as water arrives. Phase 1 is the eductor (motive plus entrained water) until entrainment shuts off at P_discharge max; phase 2 is direct inflow through the same valve until the check valve closes (chamber pressure within %s Pa of ambient)." % (g(v(SS["check_valve_crack_Pa"])), g(v(SS["nozzle_diameter_m"])), g(P0 if False else 101325.0), g(v(SS["check_valve_crack_Pa"]))))
w()
w("- Nozzle velocity v = Cd sqrt(2 dP / rho) = 0.97 x sqrt(2 x %s / 1025) = %s m/s [DERIVED] with dP = ambient minus 1 atm suction chamber. Motive flow through a %s m nozzle: %s m3/s [DERIVED]. Dynamic head %s Pa [DERIVED]." % (g(v(SS["static_drop_from_ambient_Pa"])), g(v(SS["nozzle_velocity_m_s"])), g(v(SS["nozzle_diameter_m"])), g(v(SS["motive_flow_m3_s"])), g(v(SS["dynamic_head_Pa"]))))
w("- Suction pressure drop: the static pressure falls from ambient by the full %s Pa across the nozzle (to the 1 atm suction level) [DERIVED]. Electric primer power: %s W [DERIVED]; the valve opens on its own whenever ambient exceeds the chamber pressure by more than the crack pressure." % (g(v(SS["static_drop_from_ambient_Pa"])), g(v(SS["electric_primer_power_W"]))))
w("- Honest cavitation limit [DERIVED]: jet cavitation number at a 1 atm suction level is %s, far below 1, so a single-stage jet from 100 m into a 1 atm chamber runs with a cavitating shear layer and the jet-pump numbers below are optimistic for it. Staging (7.2) is how the sigma is raised." % g(v(SS["cavitation_number_jet_at_1atm"])))
w()
w("| R | Fill | P_discharge max, bar gauge | Phase 1 time, s | Entrained, m3 | Motive, m3 | Phase 2 time, s | Time to valve close, s | t50, s | t90, s | t99, s |")
w("|---|---|---|---|---|---|---|---|---|---|---|")
for k, e in E["self_start_runs"].items():
    R_, f_ = k.split("|")
    w("| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (R_[2:], f_, g(v(e["P_d_max_bar_gauge"])), g(v(e["phase1_time_s"])), g(v(e["entrained_m3"])), g(v(e["motive_m3_phase1"])), g(v(e["phase2_time_s"])), g(v(e["total_time_to_valve_close_s"])), g(v(e["t50_s"])), g(v(e["t90_s"])), g(v(e["t99_s"]))))
w()
w("t50, t90 and t99 are the times for the chamber to reach 50%%, 90%% and 99%% of the gauge head. Total water in at valve close: %s m3 isothermal or %s m3 adiabatic [DERIVED]." % (g(v(E["self_start_runs"]["R=0.3|isothermal"]["water_in_total_m3"])), g(v(E["self_start_runs"]["R=0.3|adiabatic_1.4"]["water_in_total_m3"]))))
w()
w("### 7.5 Cascade and the expel-to-sea limit [MODELED]")
w()
w("Chain of eductors, each sucking from the previous chamber with the sea as motive. Each stage closes only a fraction H of the remaining gap to ambient, so the gap shrinks by (1 - H) per stage and never reaches zero at nonzero entrainment.")
w()
w("| Case | H per stage | Gap left after n = 1, 2, 3, 4, 6, 8 stages |")
w("|---|---|---|")
for k, e in E["cascade"].items():
    if "shutoff" in k: continue
    if not v(e["reachable"]):
        w("| %s | not reachable (above M*) | - |" % k.replace("|", ", "))
    else:
        w("| %s | %s | %s |" % (k.replace("|", ", "), g(v(e["H_per_stage"])), ", ".join(g(v(x)) for x in e["remaining_gap_fraction_after_n_stages"].values())))
w()
for k, e in E["cascade"].items():
    if "shutoff" in k:
        w("- %s: at zero entrained flow it takes %d stages to close 99%% of the gauge head (H0 %s) [DERIVED]." % (k.replace("|", ", "), v(e["stages_to_reach_99pct_of_gauge_head_at_zero_flow"]), g(v(e["H0"]))))
w()
w("- The sea cannot be the motive stream for expelling water to the sea at the same depth: a jet pump needs motive pressure above its discharge pressure, and discharge to the sea equals the motive pressure, so M = 0 [DERIVED]. The best shutoff head ratio in the table is %s, so the eductor chain lifts water only part way up the ladder. The last part of the lift to ambient needs a pump, a stored high-pressure gas source, or a motive stream taken from a deeper intake [MODELED]." % g(v(E["expel_limit"]["H0_best"])))
w("- Conservation [DERIVED]: the net P dV work to expel 1 m3 against the gauge head stays bounded below by %s J; Venturi mixing losses (efficiency below 1) and the check-valve crack pressure add to it. Staged chambers and eductors move the energy between a flooding chamber and a draining chamber; they do not create it. The 'less power' gain is the share of the lift done by the sea's own head and by exchange between chambers, as in 7.2 and 7.4." % g(v(En["pump_ideal_expel_J"])))
w()

# ---------------------------------------------------------------- Section 7.6
ST = E["staggered_teeth"]
w("### 7.6 Staggered angled-tooth / partial-baffle narrowed Venturi letdown (), intake shapes () and graduated sizes ()")
w()
SI = ST["inputs"]
w("Setup: the 1.00518e+06 Pa gauge head is split across N equal staggered teeth (partial baffles that do not reach wall to wall), N = 1, 2, 4, 6, 8, 12. Two tooth styles: smooth multi-stage converging-diverging stages (stage loss zeta %s [ASSUMED], recovery share %s [ASSUMED]) and sharp staggered labyrinth teeth (stage loss zeta %s [ASSUMED], recovery share %s for a square tooth [ASSUMED]). Throat velocity coefficient %s [ASSUMED]. Tooth angle to the flow axis 0, 15, 30, 45 deg with recovery multipliers %s [ASSUMED]; 30 deg is the picked best angle. All loss and recovery coefficients are picked inputs, not measured." % (g(v(SI["smooth_stage_loss_zeta"])), g(v(SI["smooth_recovery_share"])), g(v(SI["labyrinth_stage_loss_zeta"])), g(v(SI["labyrinth_recovery_share_square_tooth"])), g(v(SI["throat_velocity_coefficient"])), v(SI["angle_recovery_multiplier"])))
w()
w("#### 7.6.1 Cavitation number at the worst point [MODELED]")
w()
w("Worst point: the last gap, which discharges into the receiving chamber while that chamber is near 1 atm. sigma = (p_min - p_vapor) / (0.5 rho v_throat^2), with p_min taken as the stage downstream pressure (1 atm at the start). Single-stage reference %s [DERIVED]." % g(v(SI["sigma_single_stage_reference"])))
w()
w("| N teeth | Stage drop, Pa | Throat velocity, m/s | sigma (throat at stage exit pressure) | sigma, valve form (P0 - pv) / stage drop | Smooth: static rise after throat, Pa | Labyrinth square tooth: rise after gap, Pa | Labyrinth 30 deg: rise after gap, Pa |")
w("|---|---|---|---|---|---|---|---|")
for n, c in sorted(ST["cavitation_by_N"].items(), key=lambda kv: int(kv[0])):
    w("| %s | %s | %s | %s | %s | %s | %s | %s |" % (n, g(v(c["stage_dP_Pa"])), g(v(c["throat_velocity_m_s"])), g(v(c["sigma_smooth"])), g(v(c["sigma_valve_form_downstream_over_drop"])), g(v(c["smooth_static_pressure_rise_after_throat_Pa"])), g(v(c["labyrinth_angle_0"]["static_pressure_rise_after_gap_Pa"])), g(v(c["labyrinth_angle_30"]["static_pressure_rise_after_gap_Pa"]))))
w()
NN = ST["N_needed"]
w("- sigma rises in proportion to N: %s at N = 1, %s at N = 8, %s at N = 12 [MODELED]. It passes 1.0 at N = %d and 1.5 at N = %d [DERIVED]. So 12 teeth clears 1.0 but not 1.5; 15 teeth would be needed for 1.5." % (g(v(ST["cavitation_by_N"]["1"]["sigma_smooth"])), g(v(ST["cavitation_by_N"]["8"]["sigma_smooth"])), g(v(ST["cavitation_by_N"]["12"]["sigma_smooth"])), v(NN["sigma_1"]), v(NN["sigma_1p5"])))
w("- In this model sigma depends on the stage drop and the downstream pressure, not on the tooth style, because the throat or vena contracta is taken to reach the stage downstream pressure. The tooth style changes the pressure recovered after the gap, the loss and the flow, which are in 7.6.2 and 7.6.3. A sharp lip can also pull the local pressure below the downstream pressure; that dip is not resolved here and is listed as a leftover.")
w("- The margin holds only while the receiving chamber is near 1 atm. As the chamber fills and its pressure rises, the last stage drop shrinks and sigma rises further.")
w()
w("#### 7.6.2 Runtime: narrowed staggered paths [MODELED]")
w()
RB = ST["runtime_baseline"]
w("Baseline single 0.02 m nozzle, Cd 0.97: entrainment phase %s s isothermal, %s s adiabatic; time to valve close %s s isothermal [MODELED, section 7.4]. Time scales as 1 / flow ratio, because the pressure history does not change when only the conductance changes. Flow ratio = (d/d0)^2 x sqrt(K1 / (N zeta + K1)), K1 = 1 / Cv^2." % (g(v(RB["entrainment_phase_isothermal_s"])), g(v(RB["entrainment_phase_adiabatic_s"])), g(v(RB["time_to_valve_close_isothermal_s"]))))
w()
w("| Style | N | d/d0 | Flow ratio | Entrainment phase, s isothermal | Entrainment phase, s adiabatic | Time to valve close, s isothermal | Extension factor |")
w("|---|---|---|---|---|---|---|---|")
for style in ("smooth", "labyrinth"):
    for n in (1, 2, 4, 6, 8, 12):
        for dr in ("1", "0.5", "0.25"):
            e = ST["runtime"]["%s|N=%d|d_ratio=%s" % (style, n, dr)]
            w("| %s | %d | %s | %s | %s | %s | %s | %s |" % (style, n, dr, g(v(e["flow_ratio_to_baseline"])), g(v(e["entrainment_phase_isothermal_s"])), g(v(e["entrainment_phase_adiabatic_s"])), g(v(e["time_to_valve_close_isothermal_s"])), g(v(e["runtime_extension_factor"]))))
w()
w("- More teeth and narrower throats both stretch the entrainment phase past the baseline %s to %s s. Example: 12 sharp teeth at full diameter give %s s isothermal (extension %s); at half diameter %s s (extension %s) [MODELED]." % (g(v(RB["entrainment_phase_adiabatic_s"])), g(v(RB["entrainment_phase_isothermal_s"])), g(v(ST["runtime"]["labyrinth|N=12|d_ratio=1"]["entrainment_phase_isothermal_s"])), g(v(ST["runtime"]["labyrinth|N=12|d_ratio=1"]["runtime_extension_factor"])), g(v(ST["runtime"]["labyrinth|N=12|d_ratio=0.5"]["entrainment_phase_isothermal_s"])), g(v(ST["runtime"]["labyrinth|N=12|d_ratio=0.5"]["runtime_extension_factor"]))))
w("- Longer runtime is a slower fill, not more harvested energy: the energy per m3 stays bounded by the head (section 7.1). Narrowing also raises the risk of clogging by debris or marine growth, which is not modeled.")
w()
w("#### 7.6.3 Pressure recovery and entrainment tradeoff [MODELED]")
w()
w("| Style | N | Static pressure rise after throat, Pa | Rise / stage drop | Effective motive velocity coefficient | Jet-pump max efficiency | M at max efficiency |")
w("|---|---|---|---|---|---|---|")
for style in ("smooth", "labyrinth"):
    for n in (1, 2, 4, 6, 8, 12):
        e = ST["tradeoff"]["%s|N=%d" % (style, n)]
        w("| %s | %d | %s | %s | %s | %s | %s |" % (style, n, g(v(e["static_pressure_rise_after_throat_Pa"])), g(v(e["static_pressure_rise_fraction_of_stage_drop"])), g(v(e["motive_velocity_coefficient_effective"])), g(v(e["jet_pump_max_efficiency"])), g(v(e["jet_pump_M_at_max"]))))
w()
TB = ST["tradeoff_baseline_single_nozzle"]
w("- Baseline single nozzle jet-pump max efficiency %s [MODELED, section 7.3]." % g(v(TB["jet_pump_max_efficiency"])))
w("- Angled converging-diverging teeth recover static pressure after each throat: the smooth stage recovers %s of the stage drop, the square labyrinth tooth %s, and the 30 deg tooth more than the square one (see 7.6.1 columns) [MODELED]. This is a local static pressure rise." % (g(v(ST["tradeoff"]["smooth|N=1"]["static_pressure_rise_fraction_of_stage_drop"])), g(v(ST["tradeoff"]["labyrinth|N=1"]["static_pressure_rise_fraction_of_stage_drop"]))))
w("- Honest limit: staggered teeth cannot raise the total stagnation pressure above the inlet. Inlet stagnation pressure %s Pa, exit stagnation pressure %s Pa [DERIVED]; the whole %s Pa head is converted or dissipated, never created." % (g(v(ST["tradeoff"]["smooth|N=1"]["inlet_stagnation_pressure_Pa"])), g(v(ST["tradeoff"]["smooth|N=1"]["exit_stagnation_pressure_Pa"])), g(v(ST["tradeoff"]["smooth|N=1"]["total_head_loss_Pa"]))))
w("- Tradeoff against entrainment: if the letdown sits in the motive path of the jet pump, extra stage losses lower the effective motive velocity coefficient, and the jet-pump efficiency falls. Smooth stages keep more of it than sharp labyrinth teeth: at N = 12, smooth %s versus labyrinth %s [MODELED]. The entrainment ratio M at the maximum stays %s because it is set by the area ratio, while the head ratio and efficiency fall." % (g(v(ST["tradeoff"]["smooth|N=12"]["jet_pump_max_efficiency"])), g(v(ST["tradeoff"]["labyrinth|N=12"]["jet_pump_max_efficiency"])), g(v(ST["tradeoff"]["smooth|N=12"]["jet_pump_M_at_max"]))))
w("- So the safety and runtime gains of staggered teeth and narrowed paths are paid for with lower motive velocity and lower jet-pump efficiency when the teeth are in the motive path. Putting the letdown in the suction or discharge path instead changes where the loss falls; that layout is not modeled.")
w()
w("#### 7.6.4 Intake shape () [MODELED]")
w()
w("| Intake | Cd | Cc | Flow, m3/s | Flow / baseline | Vena-contracta velocity, m/s | sigma at vena contracta | Entrainment phase, s isothermal |")
w("|---|---|---|---|---|---|---|---|")
for nm in ("smooth_bellmouth", "tapered_cone", "sharp_edged_orifice"):
    e = ST["intake_shapes"][nm]
    w("| %s | %s | %s | %s | %s | %s | %s | %s |" % (nm, g(v(e["Cd"])), g(v(e["Cc"])), g(v(e["flow_m3_s"])), g(v(e["flow_ratio_to_baseline_Cd097"])), g(v(e["vena_contracta_velocity_m_s"])), g(v(e["sigma_at_vena_contracta"])), g(v(e["entrainment_phase_isothermal_s"]))))
w()
w("- The bellmouth passes the most flow (Cd 0.98) and the sharp-edged orifice the least (Cd 0.61), so the sharp orifice stretches the entrainment phase to %s s isothermal [MODELED]." % g(v(ST["intake_shapes"]["sharp_edged_orifice"]["entrainment_phase_isothermal_s"])))
w("- sigma at the vena contracta is nearly the same for all three (%s, %s, %s) because the vena-contracta velocity is close to Cv sqrt(2 dP / rho) in each case; the shape changes how much flow passes, not the peak velocity much [MODELED]. The bellmouth benefit modeled here is that the flow stays attached, so there is no separated lip region; a local lip pressure dip below the downstream pressure for the sharp edge is not resolved by this one-dimensional model and is a leftover." % (g(v(ST["intake_shapes"]["smooth_bellmouth"]["sigma_at_vena_contracta"])), g(v(ST["intake_shapes"]["tapered_cone"]["sigma_at_vena_contracta"])), g(v(ST["intake_shapes"]["sharp_edged_orifice"]["sigma_at_vena_contracta"]))))
w()
w("#### 7.6.5 Graduated intake diameters and graduated compartment volumes (, ) [MODELED]")
w()
w("Dynamic chain of N sealed interlocking compartments, total volume 1 m3, each starting with air at 1 atm, sea intake Cd 0.97, bellmouth Cc 0.99. Volume grading: equal; increasing (small high-head starter first, weights 1..N); decreasing (large first). Intake grading: equal; small first and wider later (area ratios 1, 1.5, ...); large first and narrower later. Time is when the last compartment reaches 99% of the gauge head.")
w()
w("| N | Volumes | Intakes | Fill | t99 last compartment, s | Worst sigma | Min sigma by intake (sea intake first) | Max stage dP, Pa (sea intake first) |")
w("|---|---|---|---|---|---|---|---|")
for k, e in sorted(ST["graduated"].items()):
    p = dict(x.split("=") for x in k.split("|") if "=" in x)
    w("| %s | %s | %s | %s | %s | %s | %s | %s |" % (p["N"], p["vol"], p["intake"], k.split("|")[-1], g(v(e["t99_last_compartment_s"])), g(v(e["worst_sigma"])), v(e["min_sigma_by_intake"]), v(e["max_stage_dP_Pa"])))
w()
w("- The worst sigma is %s in every grading, and it is always the sea intake [MODELED]. At the start every compartment is at 1 atm, so the sea intake sees the full head no matter how the later compartments or intakes are sized. Grading does not fix the first-intake cavitation; staggered teeth inside the sea intake path (7.6.1) do." % g(v(ST["graduated"]["N=6|vol=equal|intake=equal|isothermal"]["worst_sigma"])))
w("- Small-first, wider-later intakes raise the sigma of the later intakes above the equal-intake case, because the later drops shrink. Example N = 6, equal volumes, isothermal: second-intake minimum sigma %s for small-first versus %s for equal intakes [MODELED]. The later intakes are wider, so the fill is faster than equal intakes: %s s versus %s s." % (v(ST["graduated"]["N=6|vol=equal|intake=small_first_wider_later|isothermal"]["min_sigma_by_intake"]).split(", ")[1], v(ST["graduated"]["N=6|vol=equal|intake=equal|isothermal"]["min_sigma_by_intake"]).split(", ")[1], g(v(ST["graduated"]["N=6|vol=equal|intake=small_first_wider_later|isothermal"]["t99_last_compartment_s"])), g(v(ST["graduated"]["N=6|vol=equal|intake=equal|isothermal"]["t99_last_compartment_s"]))))
w("- Volume grading: with equal intakes, increasing volumes (small starter first) give the longest t99 and decreasing volumes the shortest. N = 6, isothermal: increasing %s s, equal %s s, decreasing %s s [MODELED]. A small starter compartment pressurizes quickly, which lowers the drop across the sea intake sooner, but the last compartment is what sets t99." % (g(v(ST["graduated"]["N=6|vol=increasing_small_to_large|intake=equal|isothermal"]["t99_last_compartment_s"])), g(v(ST["graduated"]["N=6|vol=equal|intake=equal|isothermal"]["t99_last_compartment_s"])), g(v(ST["graduated"]["N=6|vol=decreasing_large_to_small|intake=equal|isothermal"]["t99_last_compartment_s"]))))
w("- Compartment chains start empty at 1 atm, unlike a labyrinth of teeth in one passage where the intermediate pressures are set by the resistances. The two are different layouts; 7.6.1 models the teeth, 7.6.5 models the compartments.")
w()

# ---------------------------------------------------------------- Section 8
w("## 8. Leftovers to watch (kept in notes, not dropped)")
w()
lv = [
 "Hotspot maps beat random patches only on the scenario they were built for (S1); on grazing (S2) and wall-spot (S3) scatter random patches tied or won at some areas. Test a map built from a mixture of scenarios and a map that updates from measured leak.",
 "Thin uniform black coat beat 10% to 50% thick hotspot pockets at equal mass; no geometry where pockets win was found with these inputs. Try deeper pockets (blind holes, honeycomb) and a lossy first bounce.",
 "Chaos and golden-angle pilots gave no edge over random sampling at 4,096 rays; try the budget at 128 rays and adjoint tracing from the exit aperture, where low-discrepancy sampling should show up.",
 "Dimples cut flat-wall reflectance only at h/D of 0.3 or more; combine with the Christmascene tile geometry (3.03171e-05 [MODELED, earlier run]) rather than a flat wall.",
 "The specular reflector collar made stray return worse (L3); try a diffuse-black collar, a Winston-cone profile and a knife-edge baffle.",
 "Paraboloid coma limits pinpoint capture past 2 deg tilt; try an off-axis or aspheric well and a larger absorber.",
 "No Fibonacci-layout dimple data was found, and no CFD was run here, so grid versus Fibonacci for Nu and f is untested. A small RANS or lattice-Boltzmann channel run would settle it.",
 "Drag-crisis plateau heights (0.10, 0.25) are placeholders; replace with digitized golf-ball and sphere Cd tables.",
 "Roughness bounds treat depth as sand roughness; actual dimples may sit well below the bound for hulls. Needs a towing-tank or CFD point.",
 "Kirchhoff acoustics ignores multiple scattering and cavity resonance, so concave versus convex is identical by symmetry; a boundary-element run is the next test, plus a lossy-neck Helmholtz dimple for absorption.",
 "Jet-pump loss coefficients are inputs; the model efficiency %s versus the earlier 0.363065 should be settled by a bench jet pump at several R." % g(v(E["jet_best"]["max_efficiency"])),
 "Cavitation at a single-stage 100 m jet (sigma %s) is a real design limit; the staged ladder with 6 or more steps is the straightforward fix to test." % g(v(SS["cavitation_number_jet_at_1atm"])),
 "Sealed-air receiving chamber was modeled as isothermal and adiabatic bounds; real heat transfer sits between them (water-in 0.908012 to 0.818111 m3 [DERIVED]).",
 "Pressure exchanger efficiencies 0.80 to 0.98 are swept inputs, not measured values.",
 "Staggered-tooth loss, recovery and angle multipliers are picked inputs; a CFD or bench pressure-tap run along the teeth would replace them.",
 "Local lip pressure dip at sharp teeth and sharp-edged intakes is not resolved by the one-dimensional model; it could lower sigma below the values in 7.6.1 and 7.6.4.",
 "Debris and marine-growth clogging of narrowed tooth gaps is not modeled.",
 "Sea intake sees the full head at the start in every compartment grading; staggered teeth or a pre-pressurized first compartment inside the sea intake path is the next layout to test.",
]
for i, t in enumerate(lv, 1): w("%d. %s" % (i, t))
w()
w("## 9. Reproducibility")
w()
w("Deterministic scripts (fixed seeds, numpy PCG64, integer cat map, fixed quadrature). run_all.sh and verify_twice.sh in sims/ run the full set twice and compare SHA-256 of every results file and this report; the verified hashes are in CHECKSUMS.sha256 and VERIFY-2RUN.txt. Hygiene scan (dashes, verdict words, private terms) is in sims/hygiene_check.py.")
open("HOTSPOT-COATING-DIMPLES-REPORT.md", "w").write("\n".join(out) + "\n")
print("report lines", len(out))
