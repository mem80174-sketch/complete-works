#!/usr/bin/env python3
"""GEM (gel energy matter), CIVIL / NON-HARM SIDE ONLY: a plain gel carrier with a hardened outer skin or whole-body hardening,
used for civil energy storage, thermal and structural-carrier roles. The payload substance is NOT modelled here: it is a swept
energy-density input. No harm-side use is modelled or implied. Public physics only. No claims.
Tags: [PUBLISHED] [MODELED] [DERIVED] [ASSUMED]."""
import math, json
g=9.80665
R={}
# ---- materials
gel   = dict(rho=1000.0, cp=4000.0, k=0.6, G_lo=8e3, G_hi=54e3, tau_y_lo=1.0, tau_y_hi=100.0)   # k near water 0.598 [PUBLISHED]; polyacrylamide G 8-54 kPa [PUBLISHED]; Carbopol-type yield stress 1-100 Pa [PUBLISHED]; rho,cp [ASSUMED]
epox  = dict(rho=1200.0, E=3.0e9, sig=60e6, k=0.2, nu=0.35)    # unfilled epoxy typical [PUBLISHED nominal]
steel = dict(rho=7850.0, E=205e9, sig=355e6, nu=0.30)
# ---- 1. containment mass fraction of a hardened skin (internal pressure p) [DERIVED thin-wall]
cont={}
for shape,coef in (("sphere",1.5),("cylinder_hoop",3.0)):
    for mat,m in (("epoxy skin",epox),("steel skin",steel)):
        for p in (1e5,1e6,1e7,5e7):
            sig_allow=m["sig"]/2.0   # SF 2 [ASSUMED]
            # sphere: t = pR/(2 sig); m_sh/m_c = 3 p rho_sh/(2 sig rho_c) ; cylinder hoop: 2x that
            ratio = coef*p*m["rho"]/(sig_allow*gel["rho"])
            cont[f"{shape}|{mat}|p={p/1e6:g}MPa"]={"shell_mass_over_gel_mass":ratio,"shell_share_of_total":ratio/(1+ratio)}
R["containment_internal_pressure"]=cont
# ---- 2. external-pressure buckling of a hollow shell and of a gel-filled shell [DERIVED]
buck={}
for mat,m in (("epoxy",epox),("steel",steel)):
    for tR in (0.005,0.01,0.02,0.05):
        pcl = 2*m["E"]/math.sqrt(3*(1-m["nu"]**2))*tR**2        # Zoelly classical [PUBLISHED relation]
        pkd = 0.2*pcl                                             # knockdown ~0.2 [PUBLISHED, Hutchinson, NASA SP-8032]
        py = 2*m["sig"]*tR                                        # membrane yield of sphere under external p
        buck[f"{mat}|t/R={tR:g}"]={"p_classical_MPa":pcl/1e6,"p_knockdown_0.2_MPa":pkd/1e6,"p_yield_MPa":py/1e6,"limit_MPa":min(pkd,py)/1e6,
                                  "shell_mass_over_displaced_water":3*tR*m["rho"]/1025.0}
R["external_pressure_buckling_sphere"]=buck
R["gel_fill_note"]="A fully filled, incompressible gel removes the volume change a lobar buckle needs, so it tends to raise the buckling pressure; by how much needs a nonlinear FE run. No number is claimed."
# ---- 3. thermal behaviour: sensible-heat storage in a gel sphere with hardened skin [MODELED lumped + conduction]
th={}
for Rad in (0.02,0.05,0.20):
    for sk in (0.0005,0.002,0.01):
        for kg in (0.33,0.6):     # PAAm 0.33-0.51, high-water 0.57, water 0.598 [PUBLISHED]
            tau_in = gel["rho"]*gel["cp"]*Rad**2/(math.pi**2*kg)       # internal conduction time constant of sphere
            Rsh = sk/(epox["k"]*4*math.pi*Rad**2)                       # shell conduction resistance K/W
            Cth = gel["rho"]*gel["cp"]*4/3*math.pi*Rad**3
            tau_sh = Rsh*Cth                                            # time constant through the skin
            th[f"R={Rad:g}|skin={sk*1e3:g}mm|k_gel={kg}"]={"tau_internal_s":tau_in,"tau_skin_s":tau_sh,"tau_total_s":tau_in+tau_sh,
                  "heat_stored_60K_Wh":Cth*60/3600.0,"gel_mass_kg":gel["rho"]*4/3*math.pi*Rad**3}
R["thermal_gel_sphere"]=th
# ---- 4. energy ceilings vs commodity batteries / capacitors  [PUBLISHED refs, DERIVED]
ref = {
 "supercapacitor Skeleton D60 SCX5000 11.1 Wh/kg [PUBLISHED datasheet]":11.1,
 "supercapacitor Skeleton D60 SCF3400 8.27 Wh/kg [PUBLISHED datasheet]":8.27,
 "Skeleton SuperBattery D60 68 Wh/kg [PUBLISHED datasheet, per earlier file]":68.0,
 "A123 ANR26650M1-B 108.553 Wh/kg [DERIVED from datasheet 2.5 Ah x 3.3 V / 76 g]":2.5*3.3/0.076,
 "Amprius SiMaxx 450 Wh/kg commercial cell [PUBLISHED press release]":450.0,
 "gasoline LHV 43.448 MJ/kg = 12.0689 kWh/kg (fuel only) [PUBLISHED]":43.448e6/3.6e6*1000,
 "hydrogen LHV 33.3 kWh/kg (fuel only) [PUBLISHED DOE AFDC]":33300.0,
}
mat_cls = {
 "water-gel sensible heat, 60 K swing":4182.0*60/3600.0,
 "paraffin latent 200 kJ/kg (in gel) [PUBLISHED 180-220]":200e3/3600.0,
 "paraffin latent + 60 K sensible (cp 2000 assumed)":200e3/3600.0+2000.0*60/3600.0,
}
R["reference_specific_energy_Wh_per_kg"]=ref; R["material_class_specific_energy_Wh_per_kg"]=mat_cls
be={}
for fp in (0.2,0.5,0.8):
    for s in (0.05,0.2,0.5):
        for nm,r in ref.items():
            be[f"fp={fp}|shell/body={s}|{nm[:28]}"]={"payload_Wh_per_kg_needed_to_equal":r*(1+s)/fp}
R["breakeven_payload_specific_energy"]=be
# what a plain carrier alone gives: payload fraction 0 -> only sensible heat of the gel itself
R["plain_gel_alone_Wh_per_kg_60K"]=gel["cp"]*60/3600.0
# swept payload effect at body level
pack={}
for ex in (100.0,450.0,1000.0,12069.0,33300.0):
    for fp in (0.2,0.5,0.8):
        for s in (0.05,0.2):
            pack[f"e_payload={ex:g}|fp={fp}|s={s}"]=fp*ex/(1+s)
R["body_level_specific_energy_Wh_per_kg"]=pack
# ---- 5. hardening time of a skin (diffusion limited, whole-body cure) [DERIVED scale only]
cure={}
for Rad in (0.02,0.05,0.2):
    cure[f"R={Rad:g}"]={"thermal_diffusion_time_h":Rad**2/(1.4e-7)/3600.0}   # alpha ~1.4e-7 m2/s [ASSUMED water-like]
R["whole_body_cure_diffusion_scale"]=cure
# ---- 6. carrier gel holds shape? yield stress vs self weight at height H: rho g H vs tau_y
hold={}
for H in (0.05,0.2,1.0):
    hold[f"H={H:g} m"]={"rho_g_H_Pa":gel["rho"]*g*H,"min_tau_y_to_stand_free_Pa_approx":gel["rho"]*g*H/ (2.0)}   # ~rho g H/2 scale (vane/slump criterion, order of magnitude)
R["gel_free_standing_yield_stress"]=hold
json.dump(R,open("/workspace/legal/09-new-ideas/GAP-SIMS-AND-BENCHMARKS-DEC11/results/gem_civil_results.json","w"),indent=1)
print("done")
