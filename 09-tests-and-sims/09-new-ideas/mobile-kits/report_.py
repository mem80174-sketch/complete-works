import json,subprocess,os,sys,markdown
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY'); import simlib as S
R='/workspace/legal/09-new-ideas/mobile-kits-/'
C=json.load(open(R+'step4/COMBINE--RESULTS.json')); AS=json.load(open(R+'scratch/ALL-SIMS-.json'))
REG=json.load(open('/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json'))
mk=S.mobile_kit_fleet_344; dr=S.driver_fly_or_drive_344; cg=S.carrier_ground_maneuver_344; pc=S.noil_powertrain_compare_344; vr=S.noil_vehicle_range_344; al=S.al_sell_keep_both_344; tr=S.mobile_noil_tiers_344
w=lambda t: ' / '.join(str(x) for x in t)
L=[];A=L.append
A('# RESULTS- — mobile kits, drivers that drive or fly, carrier ground drive, no-oil comparison, aluminium (Fri Nov 27 2026, PST)\n')
A('Sources (verbatim in WORDS-MASTER.txt): ****  and ****  (correction). Picks **#180–#190 = the** ( "180-190 yes"). All numbers are worst / **mid** / best from registered sims. Baselines are PUBLIC; the systems are the. Nothing was filed, sent or paid.\n')
A('** correction applied:** the DRIVERS (driver units carried by the carrier) each drive or fly per trip, whichever is best or more convenient. The carrier is NOT the fly-or-drive chooser. Separately, the carrier keeps a **ground-drive mode** to maneuver on the ground before flying. Words-log check: no earlier message asked for carrier ground driving; the closest basis is  ("like the ones that move superships... 4 legs like the ship ones", i.e. ship-lift carriers, which drive on wheels), and the  sims only had a parked straddle stance. So it is credited as ** (basis )**.\n')
A('## 1. Mobile kits () — mobile_kit_fleet_344\n')
A(f"- Carrier payload {w(mk['carrier_payload_t_wmb'])} t. All **10/10** larger kit types fit one lift: pellet/shred, residue, digester (empty), e-fuel unit, sodium-ion pack, print/factory section, road-recycling section, ice store (empty), used-oil skid, and Al bale/remelt section.")
A(f"- A full one-of-each site set takes {w(mk['carrier_sorties_wmb'])} carrier sorties, versus {w(mk['road_loads_wmb'])} truck loads by road.")
A(f"- **Exception:** iron-air multi-day stores weigh about {w(mk['iron_air_t_per_10MWh'])} t per 10 MWh. They go by road or rail, or are built on site. Sodium-ion packs fly.\n")
A('## 2. Drivers drive or fly (/) — driver_fly_or_drive_344\n')
A(f"- Flying uses {w(dr['fly_vs_drive_energy_x_wmb'])}× the energy of driving per trip. It pays whenever the driver's time is worth more than about **${dr['mid']}/h** (worst ${dr['worst']}, best ${dr['best']}).")
A(f"- Range on sodium-ion: flying {w(dr['fly_range_km_naion_wmb'])} km; driving {w(dr['drive_range_km_naion_wmb'])} km. With a Li-S buffer, flying reaches {w(dr['fly_range_km_lis_wmb'])} km.")
A('- So the chooser flies short hops and gaps (water, rubble, blocked roads) and drives the longer legs. The carrier drops drivers close and recharges or swaps them.\n')
A('## 3. Carrier ground drive () — carrier_ground_maneuver_344\n')
A(f"- Driving on the ground uses **{cg['mid']}×** less power than hover-taxiing (worst {cg['worst']}×, best {cg['best']}×). That saves {w(cg['fuel_saved_t_per_10min_wmb'])} t of fuel per 10-minute maneuver, with no downwash on people or debris.")
A(f"- Cost: {w(cg['drive_gear_t_wmb'])} t of drive gear comes out of payload. Soft ground needs the pads and mats.\n")
A('## 4. No oil vs diesel / jet fuel — noil_powertrain_compare_344, noil_vehicle_range_344\n')
A('| Option | Usable kWh/kg (w/m/b) | × diesel per kg | Usable kWh/L | Power density, W/in³ of the motor/engine/stack | W/in² of cell area | Life |\n|---|---|---|---|---|---|---|')
for k,v in pc['rows'].items:
    A(f"| {k} | {w(v['usable_kWh_per_kg_wmb'])} | {w(v['x_of_diesel_per_kg_wmb'])} | {w(v['usable_kWh_per_L_wmb'])} | {w(v['W_per_in3_converter_wmb'])} | {w(v['W_per_in2_cell_area_wmb']) if v['W_per_in2_cell_area_wmb'] else '—'} | {v['life']} |")
A('\n**Range or run time per fill, with realistic installed storage:**\n')
A('| Vehicle | Diesel / jet | The e-fuel, same engine | e-fuel in SOFC-GT | Sodium-ion | Li-S | Sodium-ion as share of fossil | unit |\n|---|---|---|---|---|---|---|---|')
for v,o in vr['table'].items:
    ks=list(o.keys); base=ks[0]
    A(f"| {v} | {w(o[base])} | {w(o['e-fuel (the plant, PICK183) in the same engine'])} | {o['e-fuel in SOFC-GT hybrid (#319/#73)'] if isinstance(o['e-fuel in SOFC-GT hybrid (#319/#73)'],str) else w(o['e-fuel in SOFC-GT hybrid (#319/#73)'])} | {w(o['sodium-ion pack + electric motor (PICK186)'])} | {w(o['Li-S buffer + motor (#83/#69/#269, early tech)'])} | {w(o['sodium-ion share of fossil'])} | {o['unit']} |")
A('\n**Plain verdict:**')
A('- **Strength:** yes, as strong or stronger. Electric drives give about 3–10× more power per cubic inch than a diesel engine, with instant torque. Turbines are still the densest per cubic inch, so the carrier keeps turbines running on the e-fuel.')
A('- **Run time per fill:** no, not on batteries alone. A sodium-ion pack holds about 1/35 of diesel\'s usable energy per kg. With realistic packs that means about 24% of diesel range for an RV or a driver, about 9% for a flying driver, and about 5% of hover time for the carrier.')
A('- **Service life:** yes, longer. Electric motors last 20k–50k h and sodium-ion packs 3k–10k cycles, versus about 10k–30k h for a diesel engine before overhaul and 3k–6k h for a turbine.')
A('- **How the pieces close the range gap:** the e-fuel is a drop-in, giving the same range as oil with no oil. In the SOFC-GT it gives about 1.6× diesel range per kg, but not for hover. The carrier also swaps and charges drivers and spiders, and the solar fold-out, two-store site packs (#186), regen and recapture help further. Iron-air stays stationary.\n')
A('## 5. Aluminium: sell, keep, or both — al_sell_keep_both_344\n')
A(f"- **Value per kg, from Nov 2026 PUBLIC prices** (US yard UBC about $0.75/lb; delivered primary about LME $2,810/t plus the Midwest premium of about $1.05–1.12/lb):")
A(f"  - Keep for the builds: ${w(al['keep_usd_kg_wmb'])}/kg.")
A(f"  - Sell as scrap: ${w(al['sell_usd_kg_wmb'])}/kg.")
A(f"  - Burn as fuel: ${w(al['fuel_usd_kg_wmb'])}/kg.")
A(f"  - Keep, if the tariffs go away: ${w(al['keep_if_tariff_off_wmb'])}/kg.")
A(f"- **Recommendation: BOTH.** Keep what the builds use and sell the rest, for a blended ${w([al['worst'],al['mid'],al['best']])}/kg. Only off-spec or coated scrap goes to the Al-water and Al-air packs (#187).")
for t,v in al['tiers'].items: A(f"  - **{t}:** {v}")
A('\n## 6. Tiers (C least → P best) — mobile_noil_tiers_344\n')
for t,v in tr['tiers'].items: A(f"- **{t}:** {v}")
A('\n## 7. Combine (shared loader, hub-fair scorer)\n')
A("- **Items and pairs:** 1,684 items and 2,834,172 pairs, with **0 skipped**. The words log has 2,481 messages.")
A("- **Picks:** 183 picked, with 0 open choices.")
A("- **Hub check:** top-10 concentration is 0.202. INV317 is still the broadest hub, which is flagged.")
A("- **New knobs** (HMOBKIT1, HFLYDRV1, HCARGND1, HNOOILPT1, HALSPLIT1, PICK180–190) pair best with:")
A("  - the container/rack rows (INV153, HCONRACK1);")
A("  - the food/heat farm #295;")
A("  - the water tunnel #321;")
A("  - #317.")
A("  These are tag pointers, not physics.\n")
A('## 8. PPA-19 draft revised to v2 (NOT filed)\n')
A('- **Order followed:** content, sims, checks, drawings, claims, then a final check.')
A('- **v1 backup:** ppa-19-packet-2026-11-27-v1-backup-pre-/.')
A('- **Added:**')
A('  - §14 waste-feedstock loop ( base plus picks #180–#184, #187 and #189);')
A('  - §15 mobile kits, driver units that drive or fly, and the carrier ground drive;')
A('  - a no-petroleum paragraph in §10;')
A('  - FIG. 16–18;')
A('  - claims 56–70.')
A('- **Now:**')
A('  - spec+claims 31 pp (was 25) and drawings 18 (was 15), so **49 sheets** (was 40), under the 95 cap;')
A('  - **70 claims** (16 independent / 54 dependent);')
A('  - abstract 150 words.')
A('- **Leak scan clean.** All numerals match, PPA-17/18 are unchanged, and SHA256SUMS was regenerated.')
A('- **New prior-art flags (HIGH):**')
A('  - Amazon US 9,305,280 (airborne fulfillment center);')
A('  - truck-launched drones;')
A('  - drive-and-fly vehicles (Airbus Pop.Up, PAL-V, M4 Morphobot);')
A('  - robotic sorting and collection (AMP, TOMRA, Volvo ROAR);')
A('  - electric aircraft taxi (WheelTug, EGTS).')
A('- **Left out** (spillover idea, not the pick): greenhouse CO2 enrichment.')
A('- **Light mentions only:** #185, #186, #188, #190.\n')
A('## 9. Checks\n')
ok=sum(1 for v in AS.values if 'error' not in v)
A(f"- **Library:** {len(REG['sims'])} registered sims re-run: {ok} OK, {len(AS)-ok} errors.")
A("- **New sims:** 7 `_344` sims, plus T30. All 34 tests pass.")
A("- **needs_sim = 0.**")
A("- **Errata:** appended to RESULTS- through ADDENDA-.md. report.py now re-appends the addenda, so they are no longer lost when the md is rebuilt; PDF regenerated.")
A("- **Housekeeping:** backups were made before every edit; start and end checksums and a snapshot are in this folder; modes 600/700.")
A("- **Military:** military uses are named only (sealed S-O4).")
md='\n'.join(L)+'\n'; open(R+'RESULTS-.md','w').write(md)
css='<style>body{font-family:Arial,sans-serif;font-size:10px;margin:26px}table{border-collapse:collapse;width:100%;margin:6px 0}td,th{border:1px solid #999;padding:3px;vertical-align:top}th{background:#eee}h1{font-size:16px}h2{font-size:13px;margin-top:14px}</style>'
open(R+'t.html','w').write('<html><head><meta charset="utf-8">'+css+'</head><body>'+markdown.markdown(md,extensions=['tables'])+'</body></html>')
subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--no-pdf-header-footer',f'--print-to-pdf={R}RESULTS-.pdf','file://'+R+'t.html'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL,timeout=180); os.remove(R+'t.html')
# five audit files
open(R+'SAFE-SUMMARY-.md','w').write('# SAFE-SUMMARY-\n\nCivilian only. **Kits:** all ten larger kit types are mobile and fly one per lift; iron-air goes by road. **Drivers:** carried by the carrier, each drives or flies per trip. **Carrier:** drives on the ground to maneuver. **No oil:** e-fuel matches oil range, and batteries are stronger and longer-lived but shorter per fill. **Aluminium:** keep what the builds use, sell the rest. **PPA-19:** v2 is drafted, not filed. Military uses are named only (S-O4). No codes and no recipes.\n')
open(R+'INCLUSION-MATRIX-.md','w').write('# INCLUSION-MATRIX-\n\n| Item | Source | Tag | Sim | In PPA-19 v2 |\n|---|---|---|---|---|\n'+'\n'.join([
'| Mobile larger kits (HMOBKIT1) |  | the | mobile_kit_fleet_344 | §15, FIG. 17, claims 63–64 |',
'| Drivers drive or fly per trip (HFLYDRV1) | , corrected  | the | driver_fly_or_drive_344 | §15, FIG. 18, claims 65–67, 69 |',
'| Carrier ground drive (HCARGND1) |  (basis ) | the | carrier_ground_maneuver_344 | §6, FIG. 18, claims 68–69 |',
'| No-oil powertrains (HNOOILPT1) |  | the combo on PUBLIC cells/fuels | noil_powertrain_compare_344, noil_vehicle_range_344 | §10 paragraph, claim 70 |',
'| Aluminium sell/keep/both (HALSPLIT1) |  | the decision; PUBLIC prices | al_sell_keep_both_344 | metal-stream clause in §14 |',
'| Picks #180–#184, #187, #189 |  | the | *_341 sims (PICK keys) | §14, FIG. 16, claims 56–62 |',
'| Picks #185, #186, #188, #190 |  | the | *_341 sims | light mention only (kits/stores) |',
'| Sodium-ion, iron-air, LOHC, hydrides, Al-air, SOFC, e-fuel chemistry | public | PUBLIC | noil_powertrain_compare_344 | named as examples only |',
'| Military uses | / | SEALED S-O4 | named only | excluded |'])+'\n')
cov=[x for x in REG['sims'] if x['added'].endswith('')]
open(R+'SIM-COVERAGE-.md','w').write('# SIM-COVERAGE-\n\n| Serves | Sim / test | Status |\n|---|---|---|\n'+'\n'.join(f"| {', '.join(x['serves'])} | {x['id']} / T30 | added |" for x in cov)+'\n\nPICK180–PICK190 now serve the / sims (CHOICE aliases kept). **needs_sim = 0.**\n')
inc=json.load(open(R+'step4/INCLUSION-PER-MESSAGE-.json')); fl=json.load(open(R+'step4/FLAGGED-MESSAGES-.json'))
m={x['id']:x for x in inc}
open(R+'NO-MISSES-AUDIT-.md','w').write(f"# NO-MISSES-AUDIT-\n\nShared loader used. **Messages checked: {len(inc)}.** Auto-flagged: {len(fl)}, the same older chat/link/typo class; none of them is new.\n\n| Message | Auto coverage | Uncovered words | Resolution |\n|---|---|---|---|\n"+
'\n'.join(f"| {k} | {m[k]['coverage']} | {', '.join(m[k]['uncovered']) or '—'} | {r} |" for k,r in [('','answered by the parent (post #180–#190)'),('',' spillover addendum'),('','all parts covered: kits, drivers, no oil, comparison, Al, picks, "include all" in PPA-19 v2'),('','"maneuver" is covered by HCARGND1 / carrier_ground_maneuver_344; "convenient" by the HFLYDRV1 mode chooser')])+
'\n\nFixed mismatch: the first reading of  treated drivers and carriers together as the fly-or-drive chooser. This was corrected per  in the HFLYDRV1 text, the sims and PPA-19 §15. Master rows in combine: 324 / 324.\n')
open(R+'SKIPPED-AND-LOW-RANKED-.md','w').write('# SKIPPED-AND-LOW-RANKED-\n\nPairs: 2,834,172 scored. **Skipped: 0.** Top-10 concentration is 0.202.\n\n**Tested badly, listed and left out of the headlines:**\n- Batteries alone for the carrier: only 0.1–0.2 h of hover on sodium-ion and 0.4–0.6 h on Li-S, against 2.4–3.4 h on e-fuel.\n- SOFC-GT for hover: the stack is far too heavy at ~42 MW.\n- Iron-air on the carrier: about 333–1,000 t per 10 MWh, so it does not fly.\n- Flying drivers on sodium-ion past about 10–27 km.\n- Aluminium burned as fuel: worth only $0.34–0.95/kg.\n- LOHC and hydrides for vehicles: about 0.2–0.75 kWh/kg; they suit sites and ships only.\n- Al-air: low power (~1–4 W/in3), so it is a range extender only.\n')
print('ok',len(md))
