import json, math
r = json.load(open("results.json"))
E = 68.9e9; RHO = 2700.0
m_sand = r["bending"]["sandwich_mass_kg_m2"]
t = m_sand / RHO
D_solid = E * t ** 3 / 12
r["bending"]["solid_equal_mass_D"] = D_solid
r["bending"]["sandwich_over_solid_equal_mass"] = r["bending"]["D_Nm"] / D_solid
# stiffened aluminium panel: skin 1 mm with stiffeners; approximate as sandwich-like if stiffeners are deep. Use a Z-stiffened panel:
# skin 1.0 mm, stiffener height 20 mm, thickness 1.5 mm, pitch 100 mm. Bending stiffness about axis along stiffeners.
def stiffened(ts=0.001, hs=0.020, tw=0.0015, pitch=0.100, bf=0.015):
    # per pitch: skin + web + flange
    A_s = ts * pitch; A_w = tw * hs; A_f = bf * tw
    A = A_s + A_w + A_f
    y_s = ts / 2; y_w = ts + hs / 2; y_f = ts + hs + tw / 2
    yb = (A_s * y_s + A_w * y_w + A_f * y_f) / A
    I = (pitch * ts ** 3 / 12 + A_s * (y_s - yb) ** 2 + tw * hs ** 3 / 12 + A_w * (y_w - yb) ** 2 + bf * tw ** 3 / 12 + A_f * (y_f - yb) ** 2)
    mass = A / pitch * RHO
    return E * I / pitch, mass
Ds, ms = stiffened()
r["stiffened_panel"] = dict(D_per_m=Ds, mass=ms)
# hexcomb mount vs stiffened panel of similar mass: scale stiffened by mass? report both
tf, c = 0.002, 0.080; d = c + tf
D_hex = 70e9 * tf * d ** 2 / 2
r["hexcomb_mount"]["vs_stiffened_D_ratio_not_equal_mass"] = D_hex / Ds
r["hexcomb_mount"]["stiffened_mass"] = ms

# material version: published comparisons
r["material_version"] = dict(
  steel="Published: impact toughness falls and ductile-to-brittle transition rises as Widmanstatten ferrite fraction rises, sharply above about 10 percent (Thermal Processing Magazine summary of Bhadeshia et al. 1995). Standard fine-grained or quenched-and-tempered steel is tougher.",
  titanium="Published trend: lamellar/Widmanstatten Ti-6Al-4V has lower yield strength and ductility but better fatigue crack growth resistance and fracture toughness than equiaxed. Mixed.",
  iron_nickel="Meteorite-type pattern needs very slow cooling; furnace-made patterns are poorly developed. No published strength gain found.")
json.dump(r, open("results.json", "w"), indent=1, default=float)
print(r["bending"]["sandwich_over_solid_equal_mass"], r["stiffened_panel"], r["hexcomb_mount"])
