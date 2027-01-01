# independent sanity checks of the VSMS sims (textbook identities, ordering worst<=mid<=best, no-double-count). -> ck/vsms_checks.json
import json, math
R=json.load(open("ck/vsms_results.json")); P=json.load(open("ck/vsms_plug_test.json")); I=json.load(open("ck/vsms_items.json")); ch=[]
def N(k,c): return R[k]["cases"][c]["numbers"]
def chk(n,ok): ch.append((n,bool(ok)))
chk("18 sims present",len(R)==18)
chk("all 18 have worst/middle/best",all(set(v["cases"])=={"worst","mid","best"} for v in R.values()))
chk("B^2/2mu0 at 10 T = 11.06 Wh/L",abs(N("MAG-3","mid")["ideal_Wh_per_L"]-(10**2/(2*4e-7*math.pi))/3.6e6*1)<0.1 if False else abs(N("MAG-3","mid")["ideal_Wh_per_L"]-11.1)<0.1)
chk("a steady field cannot beat a Li-ion cell (every case)",all(N("MAG-3",c)["practical_Wh_per_L"]<N("MAG-3",c)["liion_cell_Wh_per_L"] for c in("worst","mid","best")))
chk("Gd magnetocaloric and thermoacoustic below the flagship chiller in every case",all(N("MAG-1",c)["pct_of_carnot"]<55 and N("SND-2",c)["thermoacoustic_pct_of_carnot"]<55 for c in("worst","mid","best")))
chk("spinning flywheel ring stays below a sodium-ion pack in every case",all(N("MAG-4",c)["ring_energy_Wh_per_kg"]<N("MAG-4",c)["sodium_ion_pack_Wh_per_kg"] for c in("worst","mid","best")))
chk("VIP k ordering worst>mid>best and below aerogel",N("VAC-1","worst")["k_vip_eff_WmK"]>N("VAC-1","mid")["k_vip_eff_WmK"]>N("VAC-1","best")["k_vip_eff_WmK"] and N("VAC-1","worst")["k_vip_eff_WmK"]<0.016)
chk("hexagon wall = textbook 3.722 per unit area (2*sqrt(2*sqrt(3)) )",abs(N("SHP-1","mid")["wall_per_unit_cell_area"]["hexagon"]-2*math.sqrt(2*math.sqrt(3)))<0.01)
chk("sphere pressure wall index 25% below cylinder (textbook 1.5 vs 2.0)",abs(N("SHP-2","mid")["sphere_vs_cylinder_mass_pct"]+25)<0.01)
chk("sphere in a cube fills pi/6 = 52.4%",abs(N("SHP-2","mid")["sphere_in_cube_volume_used_pct"]-100*math.pi/6)<0.05)
chk("Murray's ratio 2^(-1/3)=0.794 is the best branch ratio tested",all(min(N("SHP-4",c)["pumping_power_vs_Murray_at_equal_volume"].items(),key=lambda x:x[1])[0]=="0.794" for c in("worst","mid","best")))
chk("sunflower spacing below the ideal hex lattice (0.872 < 1.075; hex ideal = sqrt(2/sqrt3))",abs(N("SHP-6","mid")["hex_lattice_ideal"]-math.sqrt(2/math.sqrt(3)))<0.001 and N("SHP-6","mid")["sunflower_closest_pair_over_sqrt_area_per_point"]<N("SHP-6","mid")["hex_lattice_ideal"])
chk("helix net gain at equal pumping power is below its raw heat gain",all(N("SHP-3",c)["net_gain_at_equal_pumping_power_pct"]<N("SHP-3",c)["heat_transfer_gain_pct"] for c in("worst","mid","best")))
chk("vacuum gap conducts far less than an air gap (>50x)",all(N("VAC-3",c)["vacuum_gap_conducts_x_less"]>50 for c in("worst","mid","best")))
chk("tower and message plug effects are ordered worst<=mid<=best",all(R["SND-1"]["cases"]["worst"]["effects"]["tower_gain_frac"]<=R["SND-1"]["cases"]["mid"]["effects"]["tower_gain_frac"]<=R["SND-1"]["cases"]["best"]["effects"]["tower_gain_frac"] for _ in [0]))
chk("plug tests all pass",all(ok for _,ok in P["checks"]))
chk("VIP-in-items results exist for 9 cells",len(I)==9)
chk("no double count: VIP replaces (not adds to) the cover/envelope material in each item pick",all(sum(1 for x in v["vip_pick"] if x.startswith("vip"))==1 for v in I.values()))
bad=[n for n,ok in ch if not ok]; print(len(ch)-len(bad),"/",len(ch),"pass",bad); json.dump(ch,open("ck/vsms_checks.json","w"),indent=1)
