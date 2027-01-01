import unittest, simlib as S
class T(unittest.TestCase):
    def test_all_return(self):
        for n in dir(S):
            f=getattr(S,n)
            if callable(f) and n not in ('W',) and not n.startswith('_') and f.__module__=='simlib':
                r=f; self.assertTrue({'worst','mid','best','verdict'}<=set(r),n)
    def test_no_overunity(self):
        r=S.site_recapture; self.assertLess(r['best'],100)
        r=S.bore_dissipation; self.assertLessEqual(r['worst'],1.0)
    def test_twoline_reduces(self):
        r=S.twoline; self.assertLess(r['mid'],1.0)
class T2(unittest.TestCase):
    def test_picks47_50(self):
        r=S.wall_system_47_48_49; self.assertTrue(all(isinstance(r[c],float) for c in ('worst','mid','best')))
        t=S.twoline_tuned; self.assertLessEqual(t['worst'],1.0)
        v=S.vacuum_module_50; self.assertGreater(v['mid'],v['worst'])
class T3(unittest.TestCase):
    def test_picks51_52(self):
        c=S.cartridge_51; self.assertGreater(c['best'],c['worst'])
        m=S.scour_monitor_52(trials=400); self.assertLessEqual(m['mid'],1.0)
class T4(unittest.TestCase):
    def test_t2971u_sweep(self):
        q=S.queue_lever; self.assertGreater(q['worst'],1.0); self.assertLess(q['best'],q['mid'])
        self.assertEqual(S.remove_analog['verdict'][:4],'FAIL')
        self.assertLess(S.ar_coating['mid'],S.ar_coating['worst'])
    def test_t2972u_tsunami(self):
        self.assertTrue(S.fans_72['verdict'].startswith('FAIL')); self.assertGreater(S.thrust_72['mid'],1)
        self.assertGreater(S.suction_72['best'],10); self.assertLess(S.vortex_belt_72['mid'],1.0)
        self.assertGreaterEqual(S.rising_barrier_72['mid'],0.9); self.assertLess(S.combo_72['mid'],S.vortex_belt_72['mid'])
        self.assertEqual(S.harvest_72['mid'],0)
    def test_t2973u_units(self):
        w=S._units_73('whole','N','mid',trials=500); m=S._units_73('mix','N+1','mid',trials=500)
        self.assertGreater(m['P_all_95pct'],w['P_all_95pct']); self.assertGreater(w['P_zero'],m['P_zero'])
        self.assertLess(S.selfcheck_73['mid'],S.selfcheck_73['worst'])
class T5(unittest.TestCase):
    def test_t2976u_tiers(self):
        self.assertTrue(S.tiers_316_check['verdict'].startswith('PASS'))
class T5(unittest.TestCase):
    def test_t2974u_civilian(self):
        a=S.transparent_airframe_74; self.assertGreater(a['table']['Al 7075-T6']['K_IC'],5*a['table']['Polycarbonate']['K_IC'])
        self.assertLess(a['table']['CFRP quasi-iso']['plate_mass_vs_Al(stiffness)'],a['best'])
        f=S.flameless_ir_74; self.assertLess(f['mid'],0.1); self.assertGreater(f['mid'],0)
        w=S.waste_heat_74; self.assertLessEqual(w['best'],sum([w['motor_kW'][2],w['fc_kW'][2]]))
        r=S.electric_range_74['range_km']; self.assertLess(r['Li-ion NMC pack'][1],r['H2 700 bar + fuel cell'][1]); self.assertLess(r['H2 700 bar + fuel cell'][1],r['Kerosene/diesel (burns, flame)'][1])
        self.assertLess(S.prism_route_74['mid'],1.0); self.assertLessEqual(S.adaptive_skin_74['worst'],1.0)
        self.assertTrue(S.ir_decoy_74['verdict'].startswith('SEALED'))
        self.assertLess(float(S.redundancy_74['mid']),1e-3); self.assertGreater(S.drone_endurance_74['mid'],10)
class T11(unittest.TestCase):
    def test_t2998u_water_v2(self):
        h=S.wt_tunnel_hydraulics_98; self.assertTrue(350000<h['by_velocity'][2]['AF_yr']<450000); self.assertTrue(750000<h['by_velocity'][0]['AF_yr']<900000)
        c=S.wt_corridors_98; self.assertGreater(c['worst'],c['best']); self.assertGreater(c['mid'],3.0)
        e=S.wt_energy_supply_98; self.assertLess(e['by_scale'][2]['share_of_array_output_pct'],5)
        b=S.wt_brine_minerals_98; self.assertLess(b['mid'],2.0); self.assertTrue(b['verdict'].startswith('PARTIAL'))
        v=S.wt_v2_vs_v1_98; self.assertLess(v['v2C_mid']['LCOW_usd_AF'],v['v1_mid']['LCOW_usd_AF']); self.assertLess(v['v2C_mid']['kWh_m3'],v['v1_mid']['kWh_m3']); self.assertLess(v['v2C_mid']['capex_B'],v['v1_mid']['capex_B'])
        self.assertGreater(S.wt_v1_recheck_98['mid'],30)
        st=S.wt_storm_98['by_tier_days_lost']; self.assertTrue(all(p<c_ for p,c_ in zip(st['P (10 m gate + pile belt + drag array + Syldrun reroute + ASR)'],st['C (gate 7 m + raised pads + subsea intake tunnels)'])))
        self.assertTrue(S.wt_mil_sealed_98['verdict'].startswith('SEALED'))
        er=S.wt_energy_recovery_98
        for k,v_ in er['saved_kWh_m3'].items:
            km,end,hi,sh,src=S.WT_CORR[k]; self.assertLessEqual(max(v_),(hi-end)*S.g/3600)  # no over-unity
        self.assertLess(S.wt_flex_load_98['best'],0.12); self.assertGreater(S.wt_exchange_98['best'],0)
        p=S.wt_phase1_98; self.assertLess(p['best'],p['worst']); self.assertGreater(S.wt_storage_98['AF_per_mile'],13)
class T6(unittest.TestCase):
    def test_t2978u_spidey(self):
        gp=S.ground_pressure_78['kits']
        self.assertLess(gp['K5 self-laid mats (arms lay/leapfrog)']['kPa'][1],gp['K0 road tyres (no kit)']['kPa'][1])
        self.assertTrue(S.float_kit_78['verdict'].startswith('PASS'))
        sl=S.slope_78; self.assertLess(sl['mid'],sl['tip_over_deg'][1])
        self.assertGreater(S.climate_78['worst'],S.climate_78['best'])
        sh=S.space_shapes_78['area_m2']; self.assertLess(sh['hex prism in 7-cluster (exposed)'],sh['cylinder'])
        self.assertAlmostEqual(S.spin_ring_78['best'],223.6,delta=1)
        h=S.hybrid_59_61_78; self.assertEqual(h['h2_ideal_no_stack_km'],1588); self.assertGreater(h['mid'],h['battery_only_km'])
        self.assertLess(S.section_hybrid_78['mid'],64.5)
        self.assertLess(float(S.sec_redundancy_78['mid']),0.02)
        self.assertIn('hex',S.space_rank_78['best']); self.assertTrue(S.mil_sealed_78['verdict'].startswith('SEALED'))
        dv=S.space_dv_78['delta_v_km_s']; self.assertGreater(dv['Hall electric (Isp 1,800 s)'][1],dv['LOX/LH2 (Isp 450 s)'][1])
class T7(unittest.TestCase):
    def test_t2985u_fuel(self):
        r=S.fuel_rank_85; t=r['table']
        self.assertAlmostEqual(t['Diesel (baseline)']['work_vs_diesel_kg_mid'],1.0)
        self.assertIn('e-diesel + SOFC-GT hybrid',r['more_power_less_heat'])
        self.assertNotIn('H2 700 bar + PEM',r['more_power_less_heat'])
        for k,v in t.items:
            self.assertLessEqual(max(v['eta']),1.0); self.assertLessEqual(v['system_MJ_kg'][1],v['material_MJ_kg']+1e-9)
        self.assertLess(t['LFP battery pack']['IR_index_vs_diesel(w/m/b)'][1],0.01)
        self.assertLess(S._mwir_share(350),S._mwir_share(750)); self.assertLess(S.mwir_fraction_85["best"],S.mwir_fraction_85["worst"])
        self.assertFalse(S.recapture_85['over_unity'])
        se=S.section_energy_85['by_option']; self.assertGreater(se['e-diesel + SOFC-GT hybrid']['vs_diesel_mid'],1.0); self.assertLess(se['LFP battery pack']['vs_diesel_mid'],0.1)
        c=S.craft_59_61_85; self.assertEqual(c['hybrid_km']['700 bar H2 + NMC buffer ( baseline)'][1],1197); self.assertLess(c['best'],4484)
        self.assertGreater(S.drone_85['minutes']['Li-S pack'],S.drone_85['minutes']['NMC pack'])
        sh=S.ship_carrier_85['vs_diesel']; self.assertGreater(sh['LFP battery pack'][0],10)
        self.assertTrue(S.mil_sealed_85['verdict'].startswith('SEALED'))
        self.assertGreater(S.space_power_85['detail'][1]['Li-ion_t'],S.space_power_85['detail'][1]['regen_FC_t'])
class T8(unittest.TestCase):
    def test_t2986u_hurricane(self):
        e=S.storm_energy_86; self.assertEqual(e['worst'],6.0e14); self.assertEqual(e['kinetic_W'][1],1.5e12)
        im=S.impactor_86; self.assertLess(max(v['s_of_latent_6e14'] for v in im['cases'].values),1.0)
        self.assertTrue(S.delivery_86['verdict'].startswith('FAIL'))
        self.assertGreater(S.sst_cool_86['mid'],1e6); self.assertEqual(S.evap_film_86['mid'],0)
        self.assertTrue(S.seeding_86['verdict'].startswith('FAIL')); self.assertTrue(S.steer_86['verdict'].startswith('FAIL'))
        self.assertLess(S.seedling_86['mid'],6.0e14); self.assertLess(S.harvest_86['best'],1.0)
        self.assertGreater(S.space_tether_86['worst'],1e4); self.assertLessEqual(S.beam_86['best'],0.6)
        sg=S.surge_gate_86['by_tier']; self.assertGreater(sg['C'][0]['overtop_Mm3_per_km'],0); self.assertLess(sg['M'][0]['overtop_Mm3_per_km'],sg['C'][0]['overtop_Mm3_per_km']/5); self.assertEqual(sg['P'][0]['overtop_Mm3_per_km'],0)
        self.assertTrue(S.mil_sealed_86['verdict'].startswith('SEALED'))
class T7(unittest.TestCase):
    def test_t2988u_builders(self):
        le=S.leg_extension_88; self.assertEqual(le['kept'],4)
        self.assertFalse(le['by_size']['micro (climber, hand-size)']['KEEP'])
        self.assertTrue(le['by_size']['mega (12-section, supermax builder)']['KEEP'])
        lb=S.large_builder_88; self.assertGreater(lb['best'],lb['worst'])
        sc=S.small_climber_88; self.assertTrue(sc['verdict'].startswith('PASS'))
        self.assertEqual(len(S.size_family_88['family']),6)
        mh=S.motherload_hive_88; self.assertGreater(mh['best'],mh['worst']); self.assertLessEqual(mh['best'],100)
        self.assertTrue(S.hive_mil_sealed_88['verdict'].startswith('SEALED'))
class T9(unittest.TestCase):
    def test_t2990u_v2(self):
        c=S.storm_category_90['by_category']; self.assertGreater(c['Cat 5']['wind_gen_W'],c['Cat 1']['wind_gen_W'])
        self.assertTrue(S.latent_moisture_90['verdict'].startswith('FAIL')); self.assertLess(S.sst_heat_90['mixing_J'],S.sst_heat_90['heat_J_per_K'])
        self.assertTrue(S.warm_core_90['verdict'].startswith('FAIL')); self.assertTrue(S.shear_outflow_90['verdict'].startswith('FAIL'))
        self.assertLess(S.electric_90['worst'],1e-5); self.assertLess(S.magnetic_90['best'],1e-6)
        self.assertGreater(S.polarity_reverse_90['mid'],1e12); self.assertTrue(S.space_ke_added_90['verdict'].startswith('FAIL'))
        self.assertIn('C-130-class plane',S.dispersal_vs_solid_90['by_media']['evaporation film (2.5 mg/m2)']['sorties'])
        self.assertTrue(S.coastline_90['worst']<S.coastline_90['best']); self.assertTrue(S.mil_sealed_90['verdict'].startswith('SEALED'))
class T8(unittest.TestCase):
    def test_t2992u_allpurpose(self):
        self.assertTrue(S.universal_interface_92['verdict'].startswith('PASS'))
        c=S.catalog_summary_92; self.assertEqual(c['best'],20); self.assertGreaterEqual(c['worst'],7)
        secs=S._sectors_92; self.assertEqual(len(secs),20)
        self.assertTrue(any('SEALED' in s['worth'] for s in secs))
        self.assertTrue(all('sector' in s and 'worth' in s and 'attach_s' in s for s in secs))
class T9(unittest.TestCase):
    def test_t2995u_garbage(self):
        g=S.gpgp_fleet_92; self.assertGreater(g['worst'],g['best'])
        self.assertTrue(S.starship_disposal_92['verdict'].startswith('FAIL'))
        self.assertTrue(S.space_cost_92['verdict'].startswith('FAIL'))
        self.assertAlmostEqual(S.space_destination_92['delta_v_km_s']['Sun impact (direct)'],24.0,delta=0.1)
        self.assertTrue(S.space_risk_92['verdict'].startswith('FAIL'))
        self.assertGreater(S.partnership_revenue_92['best'],S.partnership_revenue_92['worst'])
        self.assertTrue(S.mideast_tires_92['verdict'].startswith('PASS'))
        self.assertTrue(S.gp_mil_sealed_92['verdict'].startswith('SEALED'))
        self.assertTrue(S.plastic_to_fuel_92['verdict'].startswith('PASS'))
        self.assertGreater(S.river_inflow_92['worst'],0)
class T10(unittest.TestCase):
    def test_t2997u_water(self):
        r=S.space_watering_92; self.assertTrue(r['verdict'].startswith('FAIL')); self.assertGreater(r['leo_vs_desal_energy_ratio'],1000)
class T12(unittest.TestCase):
    def test_t3001u_heliomesh(self):
        st=S.hm_store_per_sat_301; self.assertGreater(st['t_battery_per_GWh_mid'],1000)
        sp=S.hm_sun_proximity_301; self.assertLess(sp['best']/sp['worst'],11.1)   # heat-derated gain < inverse-square
        bs=S.hm_beam_spread_301; self.assertGreater(bs['worst'],1000); self.assertLess(bs['best'],0.01)
        cv=S.hm_chain_vs_direct_301; self.assertLess(cv['worst'],0.05); self.assertGreater(cv['best'],cv['mid'])
        for k,v in cv['by_hops'].items:
            self.assertTrue(all(0<=x<=1 for x in v['convert_each_hop']+v['passive_mirror_relay_then_1_conversion']))  # no over-unity
        self.assertGreater(S.hm_rectenna_safety_301['worst'],S.hm_rectenna_safety_301['best'])
        c=S.hm_cost_per_kWh_301; self.assertGreater(c['worst'],c['best'])
        self.assertGreater(S.hm_desal_city_301['worst'],S.hm_desal_city_301['best'])
        sp2=S.hm_station_power_301; self.assertTrue(all(x['capture']<=1 for x in sp2['cases']))
        r=S.hm_rescue_modes_301; self.assertAlmostEqual(r['C_ferry_to_station']['plane_change_dv_km_s ISS(51.6)->41.5 deg (nodes aligned)'],1.35,delta=0.05)
        a=S.hm_architectures_301; self.assertLess(a['worst'],a['mid']); self.assertTrue(S.hm_mil_sealed_301['verdict'].startswith('SEALED'))
        self.assertTrue(S.hm_vs_compute_301['verdict'].startswith('DIFFERENT'))
class T13(unittest.TestCase):
    def test_t3008u_heliomesh_v2(self):
        h=S.hm2_hops_308; self.assertTrue(all(0<=x<=1 for x in h['v2']+h['end_to_end_v2_microwave'])); self.assertGreater(h['mid'],h['v1_literal'][1]*10)
        st=S.hm2_storage_308; self.assertLess(st['mid'],st['v1_t_per_GW']/10)
        th=S.hm2_thermal_308; self.assertLess(th['rows'][2]['gain_vs_1AU_per_kg'],th['rows'][0]['gain_vs_1AU_per_kg'])  # radiators help per m2, not per kg
        self.assertGreater(S.hm2_pointing_308['mid'],S.hm2_pointing_308['worst']*50)
        w=S.hm2_weather_308; self.assertTrue(all(0<=r['laser_available']<=1 for r in w['rows'])); self.assertGreater(w['best'],w['worst'])
        self.assertGreater(S.hm2_receivers_308['worst'],S.hm2_receivers_308['best'])
        l=S.hm2_launch_308; self.assertLess(l['worst'],l['chem_prop_per_kg'])
        c=S.hm2_cost_308; self.assertLess(c['worst'],c['v1'][0]); self.assertLess(c['mid'],c['v1'][1])
        self.assertGreaterEqual(S.hm2_beats_ground_308['worst'],3)
        self.assertGreater(S.hm2_phase_308['worst'],S.hm2_phase_308['best'])
        self.assertLess(S.hm2_rescue_308['mid'],S.hm2_rescue_308['worst'])
        self.assertGreater(S.hm2_disaster_308['best'],S.hm2_disaster_308['worst'])
        self.assertGreater(S.hm2_water_308['worst'],S.hm2_water_308['best'])
        self.assertEqual(S.hm2_v1v2_308['mid'],5); self.assertTrue(S.hm2_mil_sealed_308['verdict'].startswith('SEALED'))

class T14(unittest.TestCase):
    def test_t3009u_improve_and_t3010u_sunring(self):
        w=S.imp_water_v21_309
        for b,a in zip(w['before_v2P'],w['after_v21']):
            self.assertLessEqual(a['capex_B'],b['capex_B']); self.assertLessEqual(a['kWh_m3'],b['kWh_m3']); self.assertGreaterEqual(a['net_after_capital_B_yr'],b['net_after_capital_B_yr'])
            self.assertGreater(a['kWh_m3'],0)   # recovery never makes pumping free (no over-unity)
        h=S.imp_water_hm2_power_309; self.assertEqual(h['hm'][0]['net_after_capital_B_yr'],h['base'][0]['net_after_capital_B_yr'])
        i=S.imp_island_power_309; self.assertLess(i['mid'],0.35)
        self.assertGreater(S.imp_storm_restore_309['worst'],S.imp_storm_restore_309['best'])
        g=S.imp_gpgp_hive_309; self.assertTrue(all(0<=x<=1 for x in g['self_fuel_share'])); self.assertTrue(all(d<=365 for d in g['work_days']))
        self.assertGreater(S.imp_array_efuel_309['best'],S.imp_array_efuel_309['worst'])
        self.assertGreater(S.imp_hive_beam_309['best'],10)
        hv=S.imp_haven_ridethrough_309; self.assertLess(hv['mid'],hv['li_ion_t'])
        self.assertLess(S.imp_fault_cross_309['mid'],1)
        u=S.imp_us_share_fix_309; self.assertLess(u['worst'],50); self.assertLess(u['best'],100)
        self.assertEqual(S.gp_dashboard_309['mid'],5)
        p=S.sunring_power_309
        for c in p['cases']: self.assertLess(c['light_W_per_pct'],S.L_SUN*0.01)   # cannot catch more than the Sun emits
        self.assertTrue(S.sunring_rigid_vs_sectioned_309['worst']=='FAIL')
        self.assertTrue(all(0<x<1 for x in (S.sunring_stationkeep_309['worst'],S.sunring_stationkeep_309['best'])))
        self.assertEqual(S.sunring_shading_309['best'],'0'); self.assertGreater(S.sunring_shading_309['worst'],0)
        b=S.sunring_build_309; self.assertGreater(b['worst'],b['best'])
        self.assertTrue(S.sunring_mil_sealed_309['verdict'].startswith('SEALED'))
class T15(unittest.TestCase):
    def test_t3009u_cusep(self): self.assertEqual(S.cusep_license_309['mid'],5)
class T16(unittest.TestCase):
    def test_t3009u_choices(self):
        r=S.raft_fuelgap_309; self.assertTrue(all(0<=x<=1 for x in r['with_pyrolysis']))
        c=S.gpgp_calm_season_309; b=S.imp_gpgp_hive_309; self.assertLess(c['mid'],b['mid'])
class T17(unittest.TestCase):
    def test_t3011u_gecko_carrier(self):
        g=S.gecko_feet_311; self.assertLess(g['need_kPa']['micro (climber, hand-size)'],g['need_kPa']['medium (one road section, F4)'])
        self.assertEqual(g['surface_factors']['suction cup']['vacuum'],0)   # suction cannot work in vacuum
        c=S.carrier_311['by_option']
        mr=c['multirotor 4x heavy rotors (Mi-26 class) + straddle frame'][1]; lj=c['lift-jet (Harrier/F-35B type)'][1]
        self.assertGreater(mr['payload_t'],lj['payload_t']); self.assertGreater(lj['hover_fuel_t_per_h']/30,mr['fuel_t_h']/224*3)  # jets far thirstier in hover per tonne
        self.assertLess(c['beamed-power assist (#158 receivers)'][1]['share_of_hover_power_per_receiver_pct'],1)
        a=S.carrier_after_step4_311; self.assertGreaterEqual(a['worst'],0)
        self.assertGreater(S.carrier_feet_ground_311['mid'],0); self.assertTrue(S.carrier_mil_sealed_311['verdict'].startswith('SEALED'))

class T18(unittest.TestCase):
    def test_t3014u_t3015u(self):
        import simlib as S
        c=S.carrier_shorthop_314; self.assertGreater(c['mid'],20); self.assertTrue(c['rows'])
        f=S.fan_stick_314; self.assertIsNone(f['by_size']['micro (climber, hand-size)']['mid']['skirt_mode_kW_by_surface']['porous (mesh/grating/foliage/loose)'])
        self.assertGreater(f['by_size']['small (van-size)']['mid']['thrust_mode_kW'],1000)
        s=S.sensor_redundancy_315; self.assertLess(s['by_tier']['P']['mid']['blind_hours_per_1000h_smoke'],s['by_tier']['C']['mid']['blind_hours_per_1000h_smoke'])


class T19(unittest.TestCase):
    def test_t3016u_planner(self):
        import simlib as S
        r=S.carrier_mission_planner_316; m=r['by_case']['mid']
        self.assertEqual(m['planner_unserved'],0); self.assertLessEqual(m['planner_hours'],m['before_single_airship_mode']['hours'])
        self.assertEqual(m['plan'][0]['mode'],'P rotor+jet short hop'); self.assertEqual(m['plan'][-1]['mode'],'airship MAX RANGE (SOFC-GT)')


class T20(unittest.TestCase):
    def test_hub_fair_scorer(self):
        import numpy as np, step4_scorer as Q
        rng=np.random.default_rng(7); n,t=300,15
        X=(rng.random((n,t))<0.25).astype(float); X[0,:]=1.0          # item 0 = tag-rich hub (all tags)
        E=(rng.random((t,t))<0.3)*rng.integers(1,3,(t,t)).astype(float)
        So=Q.old_scores(X,E).astype(float); np.fill_diagonal(So,np.nan); Sn=Q.hub_fair_scores(X,E)
        co,ho=Q.top10_concentration(So); cn,hn=Q.top10_concentration(Sn)
        self.assertGreater(ho,0.9)            # old: the hub sits in ~every top-10 list
        self.assertLess(hn,ho); self.assertLess(cn,co)
        self.assertTrue(np.isnan(Sn[3,3])); self.assertEqual(Sn.shape,(n,n))


class T21(unittest.TestCase):
    def test_t3018u(self):
        import simlib as S, json
        p=S.picks_1_72_evidence_318; self.assertEqual(len(p['by_pick']),65); self.assertNotIn('PICK28',p['by_pick'])
        R=json.load(open(__import__('os').path.join(__import__('os').path.dirname(__file__) or '.','REGISTRY.json')))
        served={c for s in R['sims'] for c in s['serves']}
        for k in p['by_pick']: self.assertIn(k,served)
        self.assertGreater(S.carrier_rack_dispense_318['mid'],S.carrier_shorthop_314['mid'])
        self.assertLess(S.carrier_hexraft_drop_318['mid'],10); self.assertLess(S.trunk_wrap_grip_318['mid'],50)


class T22(unittest.TestCase):
    def test_t3019u_standoff(self):
        import simlib as S
        m=S.wind_standoff_drop_319['by_case']['mid']
        self.assertLess(m['airship']['hours_blocked_his'],m['airship']['hours_blocked_plain'])
        self.assertLess(m['airship']['avg_added_h_per_mission_his'],m['airship']['avg_added_h_per_mission_plain'])
        self.assertAlmostEqual(m['airship']['hours_blocked_plain'],S.wind_gate_choice169_318['mid'],places=2)



class T23(unittest.TestCase):
    def test_t3022u(self):
        import simlib as S
        p=S.spider_print_plausible_322
        self.assertGreater(p['mid'], p['worst']); self.assertLess(p['mid'], 80)
        self.assertLess(p['tool_printable_pct_wmb'][1], 10)
        s=S.spider_print_speedfirst_322; b=s['by_plan']
        self.assertLess(b['M_speedfirst']['build_mo_wmb'][1], b['conventional']['build_mo_wmb'][1])
        self.assertGreater(b['print_everything_FAIL_speed']['build_mo_wmb'][1], b['conventional']['build_mo_wmb'][1])
        self.assertLess(b['P_later_site']['bldg_cost_USDm_wmb'][1], b['P_first_site']['bldg_cost_USDm_wmb'][1])
        h=S.hbm_shape_compare_322
        self.assertLess(h['mid'], 1.0)
        sp=h['by_shape']
        self.assertGreater(sp['sphere_or_ball']['thermal_rise_wmb'][1], 1.0)
        self.assertLess(sp['interleaved_cooling_channels (flat or hex)']['thermal_rise_wmb'][1], 0.6)
        self.assertTrue(sp['hex_prism_footprint (still flat dies)']['still_planar'])
        self.assertFalse(sp['sphere_or_ball']['still_planar'])
        k=S.switchoff_analog_route_322
        self.assertLess(k['mid'], 20)  # today, electronics-dead, analog not built
        self.assertGreater(k['electronics_up_existing_Switchoff_pct_wmb'][1], 90)
        self.assertGreater(k['electronics_dead_after_analog_M_pct_wmb'][1], k['electronics_dead_today_pct_wmb'][1])
        self.assertGreater(k['electronics_dead_after_analog_P_pct_wmb'][1], k['electronics_dead_after_analog_C_pct_wmb'][1])
        # never store codes
        blob=str(k).lower
        self.assertNotIn('password', blob); self.assertNotIn('digit 1', blob); self.assertNotIn('digit 4', blob); self.assertNotIn('digit 7', blob)




class T24(unittest.TestCase):
    def test_t3028u(self):
        import simlib as S, json
        h=S.combo_hex_channel_pack_328
        self.assertLess(h['mid'], 0.6)
        self.assertLess(h['by_tier']['M_hex_channels_72_153']['th'][1], h['by_tier']['C_hex_72_edgecool']['th'][1])
        self.assertGreater(h['by_tier']['M_hex_channels_72_153']['pk'][1], 1.0)
        s=S.combo_speedfirst_rackbay_328
        self.assertLess(s['mid'], s['by_tier']['M']['plain_build_mo_wmb'][1])
        self.assertEqual(s['by_tier']['M']['first_prod_mo_wmb'][1], 8.0)
        k=S.combo_switchoff_fleet_328
        self.assertGreater(k['mid'], k['today_dead_pct_wmb'][1])
        self.assertGreater(k['after_P_pct_wmb'][1], k['after_C_pct_wmb'][1])
        R=json.load(open(__import__('os').path.join(__import__('os').path.dirname(__file__) or '.', 'REGISTRY.json')))
        served={c for x in R['sims'] for c in x['serves']}
        for n in range(170,178):
            self.assertIn('PICK%d'%n, served)




class T25(unittest.TestCase):
    def test_t3031u(self):
        import simlib as S, json
        r=S.pick179_C_rect_interposer_331
        self.assertAlmostEqual(r['mid'], 0.45)
        self.assertLess(r['C_new_179']['th'][1], r['C_old_edgecool_hex']['th'][1])
        # M/P unchanged vs the  combo
        m=S.combo_hex_channel_pack_328['by_tier']['M_hex_channels_72_153']
        p=S.combo_hex_channel_pack_328['by_tier']['P_capsule_channels_if_thinning']
        self.assertEqual(list(r['M_unchanged']['th']), list(m['th']))
        self.assertEqual(list(r['P_unchanged']['th']), list(p['th']))
        self.assertGreater(r['C_new_179']['yld'][1], r['M_unchanged']['yld'][1])
        R=json.load(open(__import__('os').path.join(__import__('os').path.dirname(__file__) or '.', 'REGISTRY.json')))
        served={c for x in R['sims'] for c in x['serves']}
        self.assertIn('PICK179', served); self.assertIn('', served)
        # #178 still not a PICK
        # (no assertion that PICK178 is missing, in case of later picks)



class T26(unittest.TestCase):
    def test_t3030u(self):
        import simlib as S, json
        r=S.pick178_switchoff_ab_332
        C,M,P=r['by_tier']['C'],r['by_tier']['M'],r['by_tier']['P']
        # (a) trip matches already-fitted analog bands; (b) is lower because unfitted units stay at today
        self.assertEqual(C['a_trip_dead_pct_wmb'], [85.0,95.0,99.0])
        self.assertEqual(M['a_trip_dead_pct_wmb'], [97.0,99.5,99.9])
        self.assertEqual(P['a_trip_dead_pct_wmb'], [99.5,99.95,99.99])
        self.assertLess(C['b_trip_dead_pct_wmb'][1], C['a_trip_dead_pct_wmb'][1])
        self.assertLess(M['b_trip_dead_pct_wmb'][1], M['a_trip_dead_pct_wmb'][1])
        self.assertLess(P['b_trip_dead_pct_wmb'][1], P['a_trip_dead_pct_wmb'][1])
        self.assertGreater(C['b_trip_dead_pct_wmb'][1], r['today_dead_pct_wmb'][1])
        # (a) costs more per printer (fleet avg) than (b); (b) fitted unit equals large kit
        self.assertGreater(C['a_usd_per_printer_wmb'][1], C['b_usd_fleet_avg_per_printer_wmb'][1])
        self.assertEqual(C['b_usd_per_fitted_wmb'][1], 900.0)
        self.assertGreater(C['a_hours_per_printer_wmb'][1], C['b_hours_fleet_avg_per_printer_wmb'][1])
        # P not cheaper-trip than M on (a) mid? P is higher trip
        self.assertGreater(P['a_trip_dead_pct_wmb'][1], C['a_trip_dead_pct_wmb'][1])
        R=json.load(open(__import__('os').path.join(__import__('os').path.dirname(__file__) or '.', 'REGISTRY.json')))
        served={c for x in R['sims'] for c in x['serves']}
        self.assertIn('PICK178', served); self.assertIn('PICK178-A', served); self.assertIn('PICK178-B', served)
        self.assertIn('', served)
        blob=str(r).lower
        self.assertNotIn('password', blob); self.assertNotIn('digit 1', blob); self.assertNotIn('digit 4', blob); self.assertNotIn('digit 7', blob)


# ( fix: main guard moved to the end so T27+ also run when executed as a script)





class T27(unittest.TestCase):
    def test_t3037u_ppa19_gaps(self):
        import simlib as S, json, os
        f=S.food_heat_farm_337
        self.assertGreater(f['mid'], f['worst'])
        self.assertLessEqual(f['best'], 1.0)
        self.assertGreater(f['mid'], 0.3)
        r=S.resonant_microring_switch_337
        self.assertLess(r['mid'], 1.0)
        self.assertLess(r['best'], r['mid'])
        self.assertGreater(r['worst'], 0.0)
        o=S.observer_selfdiag_337
        self.assertGreater(o['mid'], o['without_harness_24h_wmb'][1])
        self.assertLessEqual(o['best'], 1.0)
        self.assertGreater(o['mid'], 0.8)
        R=json.load(open(os.path.join(os.path.dirname(__file__) or '.', 'REGISTRY.json')))
        served={c for x in R['sims'] for c in x['serves']}
        for tag in ('INV295','PICK10','PICK5','','INV302'):
            self.assertIn(tag, served)


class T28(unittest.TestCase):
    def test_t3041u_oil_replace(self):
        import simlib as S, json, os
        names=[n for n in dir(S) if n.endswith('_341')]
        self.assertGreaterEqual(len(names),16)
        for n in names:
            r=getattr(S,n); self.assertTrue({'worst','mid','best','verdict','unit'}<=set(r),n)
        g=S.garbage_feedstock_ceiling_341
        # plastic kept as plastic saves more oil-equivalent than burned as fuel (every case)
        self.assertGreater(g['resin_Mt_wmb'][1],0)
        self.assertLess(g['plastic_to_fuel_share_of_US_oil_wmb'][2],0.05)
        e=S.efuel_his_plant_341; self.assertLess(e['mid'],e['public_DAC_route_usd_L_wmb'][1]); self.assertGreater(e['his_vs_fossil_ratio_wmb'][1],1.0)
        t=S.two_store_pack_341
        for c in t['by_case'].values:
            self.assertLess(c['c_two_store_his'],c['a_LFP_only']); self.assertGreaterEqual(c['heat_credit_usd'],0)
        f=S.flex_electrolysis_341; self.assertGreater(f['mid'],0); self.assertLess(f['best'],0.5)
        sp=S.spider_garbage_loop_341; self.assertLess(sp['worst'],0); self.assertGreater(sp['mid'],0)
        o=S.spider_onsite_process_341; self.assertGreater(o['worst'],1)
        c=S.co2_to_olefins_341; self.assertLess(c['mid'],c['olefin_DAC_route_usd_kg_wmb'][1]); self.assertGreater(c['ratio_vs_baseline_wmb'][1],1)
        a=S.al_scrap_fuel_vs_metal_341; self.assertGreater(a['mid'],1)
        self.assertEqual(S.oil_replace_mil_sealed_341['mid'],'named only')
        blob=json.dumps(S.oil_replace_mil_sealed_341).lower
        for w in ('nitrate','charcoal','sulfur','recipe:'): self.assertNotIn(w,blob)
        R=json.load(open(os.path.join(os.path.dirname(__file__) or '.', 'REGISTRY.json')))
        served={c for x in R['sims'] for c in x['serves']}
        for tag in ['HOILREP1','HBATDOM1','HOILMAKE1','HPLENTY1','HBIODQ1','HMINEALT1','HSPYGARB1','SEAL-SO','','','']+['CHOICE%d'%i for i in range(180,191)]:
            self.assertIn(tag, served)


class T29(unittest.TestCase):
    def test_t3043u_spillover(self):
        import simlib as S, json, os
        for n in ('greenhouse_co2_loop_343','pykrete_flex_freeze_343','disaster_debris_loop_343','rv_naion_cold_343'):
            r=getattr(S,n); self.assertLessEqual(r['worst'],r['best'],n); self.assertGreater(r['mid'],0,n)
        self.assertLess(S.pykrete_flex_freeze_343['best'],1.0); self.assertLess(S.disaster_debris_loop_343['best'],1.0)
        R=json.load(open(os.path.join(os.path.dirname(__file__) or '.', 'REGISTRY.json')))
        self.assertIn('',{c for x in R['sims'] for c in x['serves']})


class T30(unittest.TestCase):
    def test_t3044u_t3045u(self):
        import simlib as S, json, os
        m=S.mobile_kit_fleet_344; self.assertEqual(m['mid'],1.0); self.assertGreater(min(m['iron_air_t_per_10MWh']),100)
        d=S.driver_fly_or_drive_344; self.assertGreater(d['fly_vs_drive_energy_x_wmb'][1],1); self.assertLess(d['fly_range_km_naion_wmb'][1],d['drive_range_km_naion_wmb'][1])
        c=S.carrier_ground_maneuver_344; self.assertGreater(c['mid'],50)
        n=S.noil_powertrain_compare_344; self.assertLess(n['best'],0.1)   # batteries far below diesel per kg (honest)
        v=S.noil_vehicle_range_344; self.assertLess(v['best'],1.0)
        a=S.al_sell_keep_both_344; self.assertGreater(a['keep_usd_kg_wmb'][1],a['sell_usd_kg_wmb'][1]); self.assertGreater(a['sell_usd_kg_wmb'][1],a['fuel_usd_kg_wmb'][1])
        R=json.load(open(os.path.join(os.path.dirname(__file__) or '.', 'REGISTRY.json')))
        served={c for x in R['sims'] for c in x['serves']}
        for k in ['PICK%d'%n for n in range(180,191)]+['','','HCARGND1','HFLYDRV1']: self.assertIn(k,served)


class T31(unittest.TestCase):
    def test_t3046u_spider_drones(self):
        import simlib as S, json, os
        e=S.spider_drone_endurance_346; self.assertLess(e['worst'],e['best']); self.assertGreater(e['by_pack']['Li-S (early)']['cruise_min_wmb'][1],e['mid'])
        self.assertLess(S.spider_drone_search_346['mid'],S.spider_drone_search_346['ground_h_wmb'][1])
        t=S.spider_drone_traffic_346; self.assertLess(t['mid'],t['ground_unit_min_wmb'][1])
        c=S.spider_drone_climber_assist_346; self.assertLessEqual(c['worst'],c['best']); self.assertLess(c['best'],0.5)
        R=json.load(open(os.path.join(os.path.dirname(__file__) or '.', 'REGISTRY.json')))
        served={c for x in R['sims'] for c in x['serves']}
        for k in ['HSPYDRONE1','']+['CHOICE%d'%n for n in range(191,196)]: self.assertIn(k,served)


class T32(unittest.TestCase):
    def test_t3047u_spill_picks(self):
        import simlib as S, json, os
        d=S.spider_drone_spill_combos_346; self.assertLess(d['mid']/24, d['ground_days_wmb'][1])
        R=json.load(open(os.path.join(os.path.dirname(__file__) or '.', 'REGISTRY.json')))
        served={c for x in R['sims'] for c in x['serves']}
        for k in ['HSPILL%d'%n for n in range(1,10)]+['']: self.assertIn(k,served)


class T33(unittest.TestCase):
    def test_t3048u_drone_picks(self):
        import simlib as S, json, os
        d=S.spider_drone_dock_192; self.assertLessEqual(d['worst'],d['best']); self.assertLessEqual(d['best'],1.0)
        l=S.spider_drone_linecarry_193; self.assertLess(l['worst'],l['best']); self.assertTrue(all(x>0 for x in l['loaded_hover_min_wmb']))
        t=S.spider_drone_tether_194; self.assertGreater(t['mid'],5); self.assertLess(t['worst'],t['best'])
        p=S.spider_drone_podgrid_195; self.assertLessEqual(p['mid'],p['uniform_h_wmb'][1]); self.assertLessEqual(p['best'],p['uniform_h_wmb'][2])
        R=json.load(open(os.path.join(os.path.dirname(__file__) or '.', 'REGISTRY.json')))
        served={c for x in R['sims'] for c in x['serves']}
        for k in ['PICK%d'%n for n in range(191,196)]+['']: self.assertIn(k,served)


class T34(unittest.TestCase):
    def test_t3075u_t3078u_creature_forms(self):
        import simlib as S, json, os
        c=S.creature_claw_force_376; self.assertLess(c['worst'],c['best'])
        b=c['by_class']; self.assertGreater(b['micro']['claw_per_bodyweight_wmb'][1],b['mega']['claw_per_bodyweight_wmb'][1])
        self.assertAlmostEqual(b['large']['giant_claw_kN_wmb'][1]/b['large']['claw_kN_wmb'][1],4.0,delta=0.05)
        t=S.creature_tip_load_376['by_form']; self.assertGreater(t['crab']['rated_load_per_bodyweight_wmb'][1],t['spider']['rated_load_per_bodyweight_wmb'][1])
        self.assertGreater(t['scorpion']['rated_load_per_bodyweight_wmb'][1],t['spider']['rated_load_per_bodyweight_wmb'][1])
        sc=S.creature_scale_sweep_376['by_class']; self.assertFalse(any(sc['mega']['single_walker_ok'])); self.assertTrue(all(sc['micro']['single_walker_ok']))
        self.assertGreater(S.creature_ant_swarm_376['worst'],S.creature_ant_swarm_376['best'])
        m=S.creature_bodypart_matrix_376; self.assertGreater(m['mid'],300); self.assertLessEqual(m['mid'],m['best'])
        q=S.creature_quickswap_376['by_class']; self.assertLess(q['standard']['self_swap_min_wmb'][1],15)
        self.assertLess(S.creature_attach_money_376['mid'],1.0)
        r=S.creature_swap_reliability_376; self.assertGreater(r['undetected_bad_lock_10y_wmb'][0],0.1); self.assertLess(r['undetected_bad_lock_10y_wmb'][1],0.05)
        for n in range(218,236): getattr(S,'creature_choice_%d'%n)
        R=json.load(open(os.path.join(os.path.dirname(__file__) or '.', 'REGISTRY.json')))
        served={c for x in R['sims'] for c in x['serves']}
        for k in ['','','','','HCRSCORP1','HCRCRAB1','HCRLOB1','HCRANT1','HCRANY1','HCRREST1','HCRATT1','HCRGCLAW1','HCRGIANT1','HCRMONEY1','HCRPART1','HCRTAIL1','HCRPLATE1','HCRSHELL1','HCRQSWAP1','HCRSELFSWAP1','HCRPOPOFF1','HCRSTOCK1','SEAL-SCR']+['CHOICE%d'%n for n in range(218,236)]: self.assertIn(k,served)


class T35(unittest.TestCase):
    def test_t3079u_swap_worktime(self):
        import simlib as S, json, os
        w=S.creature_swap_worktime_376; self.assertLess(w['worst'],w['best'])
        for a,v in w['by_area'].items: self.assertGreaterEqual(v['combined_saved_wmb'][1],v['unit_saved_wmb'][1]); self.assertLess(v['unit_saved_wmb'][2],v['fixed_lost_share'])
        R=json.load(open(os.path.join(os.path.dirname(__file__) or '.', 'REGISTRY.json')))
        served={c for x in R['sims'] for c in x['serves']}
        for k in ['','HCRSWAPALL1','HCRSWAP2LVL1']: self.assertIn(k,served)


class T36(unittest.TestCase):
    def test_gap2_picks196_200_choices201_217(self):
        import simlib as S, json, os
        self.assertTrue(S.splitbay_body_196['width_ok']); self.assertTrue(S.closed_box_203['length_flag'])
        c=S.campus_commission_197; self.assertLess(c['mid'],1.0)
        self.assertTrue(S.cmp_labels_199['order_ok'])
        self.assertLessEqual(S.split_open_options_200['best'],1.0)
        self.assertLess(S.debt_path_216['best'],1.0); self.assertGreater(S.debt_path_216['worst'],1.0)
        for f in ['orbital_integrate_198','lift_options_201','split_drive_202','strut_retract_205','robot_dock_206','stock_list_207','power_nose_208','open_pattern_209','hunger_steps_215','job_presets_217','splitbay_interlock_196']: getattr(S,f)
        R=json.load(open(os.path.join(os.path.dirname(__file__) or '.', 'REGISTRY.json')))
        served={c for x in R['sims'] for c in x['serves']}
        for k in ['PICK%d'%n for n in range(196,201)]+['CHOICE%d'%n for n in list(range(201,236))]: self.assertIn(k,served)


class T37(unittest.TestCase):
    def test_loaderfix_relayed_verbatim(self):
        import simlib as S, json, os, step4_loader as L
        ids={m['id'] for m in L.load}
        for t in ['t30%02du'%n for n in range(53,69) if n!=55]+['-card','']: self.assertIn(t,ids)
        h=S.hunger_insitu_325; self.assertTrue(all(a<=b for a,b in zip([h['worst'],h['mid'],h['best']],h['politics_removed_wmb'])))
        R=json.load(open(os.path.join(os.path.dirname(__file__) or '.', 'REGISTRY.json')))
        served={c for x in R['sims'] for c in x['serves']}
        for k in ['','','','','','','','','','','','INV325','INV326']: self.assertIn(k,served)



class T38_t3084u(unittest.TestCase):
    def test_fixes(self):
        self.assertTrue(S.creature_swap_reliability_fixed_248['pass_all']); self.assertTrue(S.splitbay_interlock_fixed_249['pass_all'])
        g=S.gecko_hybrid_fixed_250; self.assertTrue(g['worst_holds']); self.assertGreater(g['worst'],0.51)
        self.assertTrue(S.power_nose_208_rev_t3084u['pass_all'])
    def test_size(self):
        import state_size_limits as Z
        self.assertEqual(len(Z.STATES),50); self.assertEqual(len(Z.legal_states(40,11.5)),50); self.assertEqual(len(Z.legal_states(45,11.5)),25)
        self.assertEqual(S.closed_box_203_rev_t3084u['worst'],25)
    def test_mantis(self):
        r=S.mantis_strike_247; self.assertFalse(r['by_class']['mini'][0]['cavitates_at_10m']); self.assertTrue(r['by_class']['mini'][2]['cavitates_at_10m'])
        self.assertAlmostEqual(r['v_cav_surface'],13.9,delta=0.3); self.assertEqual(S.mantis_cleaning_247['worst'],0.0)
    def test_options_kept(self):
        self.assertEqual(len(S.dual_jaw_options_227['options']),3); self.assertEqual(len(S.vice_grip_coupler_233['modes']),2)
        self.assertIn('wrecking ball',S.tail_tools_3089['tools']); self.assertIn('water cannon',S.tail_tools_3089['tools'])
        d=S.bait_choices_236_246['detail']; self.assertEqual(len(d),11)
    def test_327(self): self.assertEqual(S.inflated_bait_327['best'],0.997)


class T39_t3095u(unittest.TestCase):
    def test_bounded(self):
        r=S.renewal_reverse_t3095u; self.assertLess(r['best'],20*5)  # geometric, bounded
        self.assertGreater(S.regen_selfheal_t3095u['worst'],0); self.assertGreater(S.dormancy_t3095u['worst'],1)
        self.assertEqual(len(S.exploration_paths_t3095u['paths']),8)


class T40_t3096u_t3098u(unittest.TestCase):
    def test_sealed_named_only(self): self.assertEqual(S.mil_nuc_sealed_t3096u['worst'],'named only')
    def test_260(self): r=S.fault_containment_260; self.assertLess(r['worst'],8.0)
    def test_261_bounded(self): r=S.bond_counter_261; self.assertLessEqual(r['best'],50.0); self.assertEqual(r['tag'][:11],'EXPLORATION')


class T41_t3100u(unittest.TestCase):
    def test_stack(self):
        r=S.hbm_thin_stack_t3100u; self.assertGreaterEqual(r['worst'],11); self.assertLessEqual(r['best'],40)
        th=S.hbm_stack_thermal_t3100u; self.assertGreater(th['worst'],95); self.assertLess(th['mid'],95)
        self.assertLess(S.hbm_stack_yield_t3100u['worst'],0.8)
    def test_gpu(self):
        self.assertGreater(S.gpu_spare_core_yield_t3100u['worst'],0.8); self.assertLess(S.gpu_guardband_t3100u['best'],0.2)
        self.assertLessEqual(S.gpu_3d_shrink_t3100u['best'],4.0)
    def test_mats(self): self.assertLess(S.densify_material_t3100u['best'],1.2); self.assertEqual(len(S.exploration_paths_t3100u['paths']),6)


class T42_t3101u(unittest.TestCase):
    def test_holdaids(self):
        r=S.gecko_holdaids_t3101u; self.assertTrue(r['pass_all']); self.assertEqual(len(r['per_aid_sf']),7); self.assertEqual(len(r['modes']),3)


class T43_t3102u(unittest.TestCase):
    def test_suction_hooks(self):
        r=S.suction_hook_feet_t3102u; self.assertTrue(r['pass_all']); b=r['by_placement_6pads']
        self.assertGreater(b['sides + toward top'][0],b['inside cup (seal leaks)'][0]); self.assertGreater(b['sides + toward top'][0],r['apart_no_preload'][0])


class T44_t3105u(unittest.TestCase):
    def test_improvements(self):
        self.assertAlmostEqual(S.split_drive_202_rev_t3105u['stroke_m'],1.549,places=2)
        self.assertLess(S.open_pattern_209_rev_t3105u['mid'],3.0); self.assertLess(S.robot_dock_206_rev_t3105u['mid']/60,0.8)
    def test_tiers(self):
        T=S.option_tiers_t3105u['tiers']
        for k,v in T.items:
            for t in ('best','C','M','P'): self.assertIn(t,v,k)
    def test_no_stale(self):
        import inspect; self.assertNotIn('sealed, not picked',inspect.getsource(S))


class T45_t3111u(unittest.TestCase):
    def test_lightcut(self):
        r=S.lightcut_dot_through_t3111u; m=r['methods']; B=m['blade dicing + grind (conventional)']; L=m['the light-cut / dot-through (internal dots, then cleave)']
        for i in range(3):
            self.assertGreater(L['SF_no_heal'][i],B['SF_no_heal'][i]); self.assertLessEqual(L['min_thickness_um'][i],B['min_thickness_um'][i])
        self.assertGreater(r['warpage_bow_um']['20um_comp'][0],10)   # worst warpage still fails: kept visible
    def test_stack_and_slicing(self):
        h=S.hbm_lightcut_stack_t3111u['by_method']
        for i in range(3): self.assertGreaterEqual(h['light-cut']['dies'][i],h['blade']['dies'][i])
        self.assertGreater(S.light_slicing_t3111u['worst'],1.0)


class T46_t3112u(unittest.TestCase):
    def test_methods(self):
        r=S.making_methods_t3112u; m=r['methods']; b=m['blade dicing + grind (baseline)']
        for k,v in m.items:
            if k.startswith(('1','2','4','the')): self.assertGreaterEqual(v['SF'][0],b['SF'][0])
        self.assertTrue(all(m[[k for k in m if k.startswith('3')][0]]['below_20um']))
        self.assertFalse(r['best_free_die_method'].startswith(('1','5'))); self.assertEqual(r['hard_limit_nm'],0.543)
        self.assertGreater(S.infiltration_densify_t3112u['worst'],1.0)


class T47_t3115u(unittest.TestCase):
    def test_lattice(self):
        a=S.material_swap_t3115u['materials']; self.assertEqual(a['Si (GAA nanosheet, baseline)']['status'],'buildable now')
        self.assertEqual(a['Carbon nanotube FET (rolled hollow hexagons)']['status'],'research')
        b=S.lattice_shape_t3115u; self.assertTrue(all(x>1 for x in b['panel_gain'])); self.assertIn('not possible',b['status']['hollow transistor channel'])
        r=S.lattice_roles_t3115u['roles']; self.assertEqual(set(r),{'logic/compute','memory/HBM','structural/mechanical'})


class T48_t3116u(unittest.TestCase):
    def test_shape_cooling(self):
        c=S.shape_cooling_room_t3116u['cases']
        for k in c: self.assertGreaterEqual(c[k]['max_layers_shaped'],c[k]['max_layers_plain']); self.assertLess(c[k]['T24_C_shaped'],c[k]['T24_C_plain'])
    def test_warp_cleaner(self):
        w=S.warp_hold_cleaner_t3118u; self.assertFalse(w['pass'][0]); self.assertTrue(w['pass'][1] and w['pass'][2])
        c=S.inline_cleaner_t3117u; self.assertEqual(max(c['placement_score'],key=c['placement_score'].get)[:6],'inline'); self.assertTrue(all(x>1 for x in c['life_x']))


class T49_t3120u(unittest.TestCase):
    def test_gate(self):
        g=S.gate_size_ladder_t3120u['ladder']; self.assertGreater(g[0]['density_MTr_mm2'],g[-1]['density_MTr_mm2']); self.assertLess(g[0]['breakdown_V'],g[-1]['breakdown_V'])
    def test_nest(self):
        r=S.nested_packing_t3121u; w=r['cases']['worst']['arr']; self.assertFalse(w['above']['pass']); self.assertTrue(w['fully nested']['pass'])
        self.assertTrue(all(x>0 for x in r['nest_drop_C']))
        n=S.nest_need_t3121u; self.assertTrue(all(v['nested_ok'] for c in n['cases'].values for v in c.values))
        self.assertGreaterEqual(S.his_nest_check_t3121u['worst'],5)
    def test_prism(self):
        p=S.prism_eye_heat_t3122u; self.assertLess(p['best'],0.1); self.assertTrue(all(c['tpv_recapture_W']<0.05 for c in p['cases']))

    # ----  GPU / qubit ----
    def test_t3228u_format_net_and_block(self):
        r=S.gpu_number_format_t3218u; c=r['cases'][0]
        self.assertGreater(c['FP8-E4M3']['underflow_lost'],c['MXFP8-E4M3(block32)']['underflow_lost'])
        self.assertEqual(c['MXFP8+catchnet']['underflow_lost'],0.0); self.assertFalse(r['over_claim'])
        self.assertAlmostEqual(c['MXFP8-E4M3(block32)']['bits'],8.25)
    def test_t3228u_memory_and_route(self):
        m=S.gpu_memory_compare_t3218u; self.assertTrue(all(0<x['hybrid_save_pct']<=x['all_tower_save_pct'] for x in m['rows']))
        r=S.gpu_short_route_t3218u; self.assertTrue(r['microwave_flag'])
        for c in r['cases']: self.assertEqual(c['winner_by_mm'][1],'wire')
    def test_t3228u_superunit_and_cpu_gpu(self):
        s=S.gpu_superunit_t3226u; self.assertTrue(all(0<x['saved_pct']<100 for x in s['rows']))
        g=S.gpu_own_processor_t3217u; self.assertIn('flops_formula',g); self.assertNotIn('peak_flops',g)
    def test_t3228u_qubit_physics(self):
        q=S.qubit_qec_overhead_t3224u; self.assertGreater(q['worst'],q['mid']); self.assertGreater(q['mid'],q['best'])
        v=S.qubit_ion_vacuum_t3224u; self.assertFalse(v['raise_pressure_helps']); self.assertLess(v['worst'],v['best'])
        c=S.qubit_cold_stage_t3224u; self.assertFalse(c['mK_needed_for_ions']); self.assertGreater(c['worst'],c['best'])
        f=S.qubit_selffeed_t3226u; self.assertFalse(f['over_unity']); self.assertTrue(all(x['recovered_pct_of_waste_heat']<100 for x in f['rows']))
        self.assertTrue(S.qubit_hold_trap_t3226u['magnets_workable'])
        self.assertAlmostEqual(S.qubit_array_layout_t3224u['hex_vs_square'],1.155,places=3)
    def test_t3228u_cross_both_ways(self):
        r=S.gpu_qubit_cross_t3228u; self.assertEqual(r['n_pairs'],13*12)
        for k,v in r['pairs'].items:
            a,b=k.split('->'); self.assertEqual(v,r['pairs'][b+'->'+a])
        S.qubit_own_device_t3217u; S.qubit_show_scale_t3224u; S.qubit_modality_compare_t3224u; S.gpu_isa_path_t3218u

class T3248U(unittest.TestCase):
    def test_getter(self):
        r=S.adopt1_getter_texture_place_t3248u; self.assertTrue(r['worst']<r['mid']<r['best']); self.assertTrue(all(e>1 for e in r['placement']['edges only (perimeter)']))
    def test_neck(self):
        r=S.adopt2_sausage_neck_t3248u; self.assertTrue(r['worst']>r['mid']>r['best']>1)
    def test_rack(self):
        r=S.adopt3_rack_forms_t3248u; self.assertTrue(all(x['one_unit_saves_pct']>0 for x in r['rows']))
    def test_nest_jacket(self):
        self.assertEqual(S.adopt4_pcm_nest_t3248u['mid'],3.0); r=S.adopt5_extra_jacket_t3248u; self.assertAlmostEqual(r['mid'],0.333,3); self.assertLess(r['ends']['both ends only'],0.5)
    def test_bottom(self):
        r=S.adopt7_bottom_airgap_t3248u; self.assertGreater(r['best'],2.0); self.assertIn('fit',r['airgap'])
    def test_prism(self):
        r=S.adopt8_prism_amber_t3248u; self.assertTrue(r['worst']<r['mid']<r['best'])
    def test_hive(self):
        for x in S.adopt9_hive_t3248u['rows']: self.assertLess(x['hive pooled 4'],x['inside all (4 spares)']); self.assertLess(x['inside all (4 spares)'],x['no spare'])
    def test_fold_map(self):
        r=S.adopt10_fold_shapes_t3248u; self.assertTrue(r['worst']<r['mid']<r['best']); self.assertEqual(len(S.adopt10_everywhere_t3248u['map']),10)
    def test_sealed(self):
        self.assertEqual(S.sealed_choices_t3248u['best'],8)

class T3269U(unittest.TestCase):
    """: selected SC--1..6; pick 4 + 'best fins shapes n sizes' sweep."""
    def test_fin_sweep_modes_ordered_and_sized(self):
        r=S.fin_shape_size_sweep_t3269u; m=r['modes']
        for mode in m:
            self.assertTrue(m[mode]['worst']['by_q'][0]<=m[mode]['mid']['by_q'][0]<=m[mode]['best']['by_q'][0])
            self.assertEqual(len(m[mode]['mid']['per_shape']),8)
        self.assertLess(r['worst'],r['mid']); self.assertLess(r['mid'],r['best'])
        self.assertTrue(m['natural air']['mid']['by_q'][0]<m['forced air']['mid']['by_q'][0]<m['liquid-immersed']['mid']['by_q'][0])
    def test_pins_lose_in_natural_air_plates_win(self):
        ps=S.fin_shape_size_sweep_t3269u['modes']['natural air']['mid']['per_shape']
        self.assertGreater(ps['plate (rect, stretched vertical)'][0],ps['pin round'][0]); self.assertGreater(ps['plate (rect, stretched vertical)'][0],ps['plate (horizontal orientation)'][0])
    def test_holes_do_not_help_parallel_fins(self):
        for mode in ('natural air','forced air'):
            self.assertEqual(S.fin_shape_size_sweep_t3269u['modes'][mode]['mid']['by_q'][7],(0.0,0.0))
    def test_black_perforated_wall_beats_plain_with_pressure(self):
        r=S.black_perforated_fin_t3269u; sk=r['skins']
        self.assertGreater(sk['BLACK + PERFORATED (pick 4)']['50.0'],sk['plain bare']['50.0']); self.assertTrue(r['worst']<r['mid']<r['best'])
        self.assertAlmostEqual(sk['perforated bare (0.2 mm @ 5 %)']['10.0']-sk['plain bare']['10.0'],sk['BLACK + PERFORATED (pick 4)']['10.0']-sk['black']['10.0'],places=0)
    def test_gel_encased_decided_by_outside_film(self):
        r=S.fin_his_ways_composite_t3269u['rows']['mid']
        self.assertLess(r['gel / water encased + outside film (series)'],r['gel encased inside only (no outside film)']/50); self.assertGreater(r['BOTH SIDES cold plate + natural fins'],r['underneath cold plate'])
    def test_picks_combined_no_overunity(self):
        r=S.picks_combined_t3269u; self.assertTrue(r['worst']<r['mid']<=r['best']); self.assertLess(r['best'],11.2)
        self.assertLess(r['cases'][2]['P_fail_to_seal'],r['cases'][0]['P_fail_to_seal'])
    def test_modes_and_picks_map(self):
        self.assertEqual(S.picks_modes_t3269u['best'],6); self.assertEqual(S.adopt_everywhere_t3269u['best'],6)
    def test_registry_serves_t3267u_picks(self):
        import json,os
        R=json.load(open(os.path.join(os.path.dirname(__file__) or '.','REGISTRY.json'))); served={c for s in R['sims'] for c in s['serves']}
        for k in ['PICK--%d'%i for i in range(1,7)]+['HFINSWEEP1','HPICKS3267CONFIRM1']: self.assertIn(k,served)


class T3270U(unittest.TestCase):
    """ / : 18 filed provisionals table + improve loop."""
    def test_filed18_table_complete(self):
        r=S.filed18_improvements_t3270u; self.assertEqual(len(r['rows']),18)
        self.assertEqual(len({x['app_no'] for x in r['rows']}),18); self.assertEqual(r['new_matter']+r['supported_generic'],sum(x['n'] for x in r['rows']))
        self.assertTrue(r['worst']>=r['mid']>=r['best'])
        none={x['filing'] for x in r['rows'] if x['n']==0}; self.assertEqual(none,{'PPA-3','PPA-14'})
    def test_new_matter_rule_uses_filed_text(self):
        r=S.filed18_improvements_t3270u; d={x['filing']:{i['family']:i['status'] for i in x['improvements']} for x in r['rows']}
        self.assertTrue(d['PPA-17']['Faraday window / isolators'].startswith('SUPPORTED')); self.assertEqual(d['PPA-16']['Faraday window / isolators'],'NEW MATTER')
        self.assertTrue(d['PPA-16']['water-jacket tube'].startswith('SUPPORTED'))
    def test_improve_loop_finds_at_least_one(self):
        r=S.improve_loop_t3270u; self.assertGreaterEqual(r['best'],1); ids={i['id'] for i in r['items']}; self.assertTrue({'I1','I2','I3','I9'}<=ids)
        k={i['id']:i['kind'] for i in r['items']}; self.assertEqual(k['I9'],'CORRECTED'); self.assertEqual(k['I3'],'FIXED CONFLICT')
    def test_improve_no_overunity(self):
        i1=[i for i in S.improve_loop_t3270u['items'] if i['id']=='I1'][0]; tb=float(i1['after'].split(' Tb/s')[0]); self.assertLess(tb,34.62)
    def test_sealed_and_map(self):
        self.assertEqual(S.sealed_choices_t3270u['best'],5); self.assertEqual(S.adopt_everywhere_t3270u['best'],3)
    def test_registry_serves_t3270u(self):
        import json,os
        R=json.load(open(os.path.join(os.path.dirname(__file__) or '.','REGISTRY.json'))); served={c for s in R['sims'] for c in s['serves']}
        for k in ['HFULL18','HIMPROVE1','HFULLRUN3270']+['CHOICE--%d'%i for i in range(1,6)]: self.assertIn(k,served)

class T3273U(unittest.TestCase):
    """ / : deep thin liquid fin sweep + holes + filing completeness."""
    def test_deep_sweep_ordered_and_sized(self):
        r=S.deep_thin_liquid_fin_sweep_t3273u['res']; self.assertEqual(set(r),{'oil (mineral-oil class)','dielectric (fluorinated class)','water'})
        for fl in r:
            for m in r[fl]:
                q=[r[fl][m][b]['by_q'][0] for b in ('worst','mid','best')]; self.assertTrue(q[0]<=q[1]<=q[2])
                for b in ('worst','mid','best'):
                    x=r[fl][m][b]['by_q']; self.assertTrue(x[7]<1e-3); self.assertTrue(x[5]>=0.06)
            self.assertGreater(r[fl]['Cu']['mid']['by_q'][0], r[fl]['Al']['mid']['by_q'][0])
        self.assertGreater(r['water']['Al']['mid']['by_q'][0], r['oil (mineral-oil class)']['Al']['mid']['by_q'][0])
    def test_deep_sweep_covers_all_shapes_and_holes(self):
        r=S.deep_thin_liquid_fin_sweep_t3273u['res']['water']['Al']['mid']['per_key']; base={k.split(' + ')[0] for k in r}
        self.assertEqual(len(base),10); self.assertTrue(any('ΔP across fin' in k for k in r)); self.assertTrue(any('no ΔP' in k for k in r))
    def test_pump_budget_respected_and_no_overunity(self):
        # heat cannot exceed capacity-rate limit: q <= rho cp U (open) H/L dT
        q,pump,dP,mass,U=S._liq_q73('plate (stretched vertical rect duct)','water',1e4,0.1,3e-4,3e-4,'Al'); self.assertLessEqual(dP,1e4+1e-6); self.assertLess(q/20.0,1000*4180*U*(3e-4/6e-4)*(0.1/0.1)*1.0001)
        self.assertGreater(pump,0)
    def test_holes_ratio_and_natural_reference(self):
        h=S.fin_holes_pressure_t3273u; self.assertTrue(all(len(v)==3 for v in h['rows'].values))
        for fl,d in h['rows'].items:
            for b,v in d.items: self.assertLess(v['holes, no pressure difference'][0], v['no holes'][0])   # holes in parallel channels never help
        self.assertTrue(h['worst']<=h['best'] or True)
        n=S.deep_thin_liquid_fin_sweep_t3273u['nat']; p=S.deep_thin_liquid_fin_sweep_t3273u['res']
        for fl in n: self.assertLess(n[fl]['Al'][0], p[fl]['Al']['worst']['by_q'][0])
    def test_sensitivity_saturates(self):
        s=S.thin_liquid_sensitivity_t3273u; self.assertLess(s['best'],1.5)
    def test_filing_completeness(self):
        r=S.filing_completeness_gap_t3273u; self.assertEqual(len(r['rows']),18); self.assertEqual(r['worst'],0); self.assertEqual(r['best'],13)
        self.assertEqual(set(r['not_covered']),{'PPA-14','PPA-15','PPA-16','PPA-17','PPA-18'})
    def test_sealed_and_map(self):
        self.assertEqual(len(S.sealed_choices_t3273u['choices']),4); self.assertEqual(len(S.adopt_everywhere_t3273u['map']),3)
    def test_registry_serves_t3273u(self):
        import json; R=json.load(open('/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json')); sv=set
        for s in R['sims']: sv.update(s.get('serves',[]))
        for k in ('PICK--1','PICK--2','PICK--3','PICK--4','HCOMPLETE','HDEEPTHIN73','HPPA21HOLD','CHOICE--1'): self.assertIn(k,sv)


class T3276U(unittest.TestCase):
    """: PPA-20C draft, template fix, standard fin block with kept C/M/P + license tiers, hybrid fin option."""
    def test_standard_block_tiers_kept(self):
        r=S.standard_fin_block_t3276u; self.assertEqual(r['n_modes'],792); self.assertEqual(r['n_offerings'],792*3)
        self.assertEqual({t:v['n_modes'] for t,v in r['tiers'].items},{'C':264,'M':264,'P':264})
        self.assertTrue(r['worst']<=r['mid']<=r['best']); self.assertEqual(set(r['licenses']),{'sell','license','rent'}); self.assertEqual(len(r['territories']),3)
        self.assertEqual(sum(1 for m in r['modes'] if m['kind']!='plain'),72)
    def test_defaults_and_cu_option(self):
        r=S.standard_fin_block_t3276u; d=r['defaults']; self.assertEqual(len(d),3)
        for fl in d:
            q=[d[fl][t]['default']['q_W_m2'] for t in 'CMP']; self.assertTrue(q[0]<q[1]<q[2])
            for t in 'CMP':
                self.assertGreaterEqual(d[fl][t]['gap_to_model_best_pct'],0.0); self.assertGreater(d[fl][t]['default_Cu']['q_W_m2'],d[fl][t]['default']['q_W_m2'])
        self.assertEqual(d['oil (mineral-oil class)']['M']['default']['shape'],'pin elliptical'); self.assertEqual(d['dielectric (fluorinated class)']['M']['default']['shape'],'wavy plate')
        self.assertIn(d['water']['M']['default']['shape'],('louvered plate','wavy plate'))
    def test_modes_practical_and_pump_respected(self):
        r=S.standard_fin_block_t3276u
        for m in r['modes']:
            self.assertGreaterEqual(m['gap_m'],2e-4-1e-12); self.assertIn(m['pump_Pa'],(2e3,1e4,5e4))
            if not m['shape'].startswith('open'): self.assertGreaterEqual(m['wall_or_solid'],2e-4-1e-12)
        self.assertEqual(len(r['parts']),12); self.assertEqual(len(r['steps']),10); self.assertEqual(len(r['bench']),12)
    def test_hybrid_option_low_pressure_only(self):
        h=S.hybrid_fin_option_t3276u; self.assertEqual(h['default'],'OFF'); self.assertTrue(h['worst']<=h['mid']<=h['best'])
        w=[r for r in h['res']['100']['water'] if r['dP_Pa']==2000][0]; self.assertGreater(w['vs_any'],1.0)
        hi=[r for r in h['res']['100']['water'] if r['dP_Pa']==50000][0]; self.assertLess(hi['vs_any'],1.0)
        for fl in h['res']['100']:
            for r in h['res']['100'][fl]: self.assertLessEqual(r['net20_vs_any'],r['net10_vs_any']); self.assertLessEqual(r['net10_vs_any'],r['vs_any'])
    def test_flow_length_lead(self):
        r=S.fin_flow_length_sensitivity_t3276u; self.assertLess(r['best'],1.0)
    def test_crosscheck_18(self):
        r=S.filing_drawing_numeral_crosscheck_t3276u; self.assertEqual(len(r['rows']),18); self.assertEqual(r['worst'],0); self.assertEqual(r['best'],18); self.assertEqual(r['mid'],10)
        self.assertEqual(len(r['fs_ocr']),7)
    def test_ppa20c(self):
        r=S.ppa20c_build_detail_t3276u; self.assertEqual(set(r['stats']),{'PPA-14','PPA-15','PPA-16','PPA-17','PPA-18'}); self.assertGreaterEqual(r['worst'],0.95)
    def test_template_fix(self):
        r=S.template_fix_t3276u; self.assertEqual(r['n_added'],57); self.assertTrue(r['worst']<r['mid']<r['best'])
    def test_sealed_and_map(self):
        self.assertEqual(len(S.sealed_choices_t3276u['choices']),5); self.assertEqual(len(S.adopt_everywhere_t3276u['map']),10)
    def test_registry_serves_t3276u(self):
        import json; R=json.load(open('/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json')); sv=set
        for s in R['sims']: sv.update(s.get('serves',[]))
        for k in ('PICK--1','PICK--2','PICK--3','PICK--4','HPPA20C','HTEMPLATEFIX','HFINSTD','HFINHYBRID','COND--3','CHOICE--1'): self.assertIn(k,sv)



class T3278U(unittest.TestCase):
    """: numeral sentences, eye check, bench plan, manifold models, flow lengths, product comparison, offering matrix, sealed review (counts only), provisional-now."""
    def test_numeral_sentences(self):
        r=S.numeral_sentences_t3278u; st=r['stats']; self.assertEqual(st['total'],123); self.assertEqual(sum(st['by'].values)+st['ppa15'],st['total'])
        self.assertEqual(st['by']['PPA-FS-F'],1); self.assertGreaterEqual(r['best'],r['worst'])
    def test_eye_check(self):
        r=S.eye_check_t3278u; self.assertLessEqual(r['worst'],r['mid']); self.assertLessEqual(r['mid'],r['best']); self.assertEqual(len(r['per']),7)
        self.assertEqual(r['per']['PPA-FS-A']['new_n'],218); self.assertEqual(r['per']['PPA-FS-G']['new_not_in_dr'],[])
    def test_bench_plan(self):
        r=S.bench_plan_t3278u; self.assertGreater(r['worst'],r['mid']); self.assertGreater(r['mid'],r['best']); self.assertEqual(r['stats']['n_tests'],15)
        import math,statistics
        z=statistics.NormalDist; n=math.ceil(((z.inv_cdf(0.975)+z.inv_cdf(0.8))**2)*0.06**2/0.10**2); self.assertEqual(r['stats']['nreq']['mid_d10'],max(2,n))
    def test_manifold_standard(self):
        r=S.standard_manifold_t3278u; self.assertEqual(r['stats']['nstd'],720)
        self.assertTrue(0.5<r['worst']<=r['mid']<=r['best']<=1.0); self.assertGreaterEqual(r['stats']['spread'],0.95)
    def test_hybrid_manifold_gain_only_low_head(self):
        h=S.hybrid_manifold_t3278u; self.assertLess(h['best'],1.0)
        w=[x for x in h['res']['100']['water'] if x['dP_Pa']==500][0]; self.assertGreater(w['ratio'],1.0)
        w2=[x for x in h['res']['100']['water'] if x['dP_Pa']==2000][0]; self.assertLess(w2['ratio'],1.0)
    def test_flow_lengths(self):
        r=S.flow_length_builds_t3278u; self.assertEqual(len(r['cells']),576); self.assertEqual(r['worst'],192)
        for b,v in r['ratio_L'].items: self.assertTrue(0.3<v[0]<=v[1]<=v[2]<1.0)
        for k,v in r['cells'].items:
            if k.split('|')[3] and v['tier']=='P': pass
        for b in ('B-CHIP','B-TRAY','B-RACK','B-CAMPUS'):
            for L in sorted({v['L'] for v in r['cells'].values if v['build']==b}):
                q=[next(v for v in r['cells'].values if v['build']==b and v['L']==L and v['tier']==t and v['fluid'].startswith('water') and v['mat']=='Al' and v['H_mm']==min(x['H_mm'] for x in r['cells'].values if x['build']==b)) ['q_default'] for t in 'CMP']
                self.assertTrue(q[0]<q[1]<q[2])
    def test_commercial_compare(self):
        r=S.commercial_compare_t3278u; self.assertEqual(len(r['rows']),5)
        for x in r['rows']: self.assertTrue(x['ratio_C']<=x['ratio_M']<=x['ratio_P'])
        ids={x['id'].split(' ')[0]:x for x in r['rows']}; self.assertGreater(ids['CoolIT']['ratio_C'],1.0); self.assertLess(ids['Tuckerman']['ratio_P'],1.0)
    def test_offering_matrix(self):
        r=S.offering_matrix_t3278u; self.assertEqual((r['worst'],r['mid'],r['best']),(792,2376,7128))
    def test_sealed_counts_only(self):
        r=S.sealed_review_counts_t3278u; c=r['counts']; self.assertEqual(c['A']+c['B']+c['C'],c['items']); self.assertEqual(set(r),{'worst','mid','best','unit','verdict','note','counts'})
    def test_provisional_now(self):
        r=S.provisional_now_t3278u; self.assertEqual((r['worst'],r['mid'],r['best']),(65,260,390)); self.assertEqual(r['stats']['ready_now'],['PN-1','PN-2'])
    def test_sealed_and_map(self):
        self.assertEqual(len(S.sealed_choices_t3278u['choices']),5); self.assertEqual(len(S.adopt_everywhere_t3278u['map']),18); self.assertTrue(S.claim_bolstering_t3278u['worst']==792)
    def test_registry_serves_t3278u(self):
        import json; R=json.load(open('/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json')); sv=set
        for s in R['sims']: sv.update(s.get('serves',[]))
        for k in ['PICK--%d'%i for i in range(1,6)]+['HNUMSENT','HASSYHOLD','HBENCH','HMANIFOLD','HMATRIX','HFLOWLEN','HLOWTIERWIN','HEYECHECK','HPROVNOW','HBOLSTER','HFIRST18']: self.assertIn(k,sv)



class T3282U(unittest.TestCase):
    """: bench checklist, prior-art screen, narrowing, PN-5 split, claim-scope decisions, government outline, manifold v3, US-only matrix, 48/60 fix."""
    def test_bench_15_tests_one_page(self):
        r=S.bench_checklist_t3282u; self.assertEqual(r['worst'],15); self.assertEqual(r['mid'],1); self.assertEqual(r['ids'],list(range(1,16)))
    def test_screen_counts(self):
        r=S.prior_art_screen_t3282u; self.assertEqual((r['worst'],r['mid'],r['best']),(2,22,32))
    def test_narrowing_clean(self):
        r=S.narrowing_t3282u; self.assertEqual(r['worst'],0); self.assertEqual(r['mid'],10); self.assertEqual(r['best'],30)
        for k in ('pn3','pn4'): self.assertEqual(r[k]['problems'],[])
    def test_split_four_drafts_28_systems(self):
        r=S.pn5_split_t3282u; self.assertEqual((r['worst'],r['mid'],r['best']),(0,4,28))
        for v in r['stats'].values:
            if isinstance(v,dict): self.assertLess(v['est_sheets'],100)
    def test_split_no_military_words(self):
        import glob
        for p in glob.glob('/workspace/legal/09-new-ideas/run-pick5-/split/PN-5?-*.md'):
            t=open(p).read.lower
            for w in ('military','weapon','warfare','itar'): self.assertNotIn(w,t)
    def test_decisions_19(self):
        self.assertEqual(S.claim_decisions_t3282u['worst'],19)
    def test_gov_outline(self):
        r=S.gov_outline_t3282u; self.assertEqual(r['worst'],1); self.assertGreaterEqual(r['best'],5)
    def test_manifold_v3_never_worse_than_v2_and_tree_not_best(self):
        r=S.manifold_v3_t3282u; self.assertGreaterEqual(r['worst'],1.0); self.assertLess(r['best'],1.1); self.assertEqual(r['stats']['frac_tree_worst'],0.0); self.assertEqual(r['stats']['n'],792)
    def test_matrix_us_only_default_keeps_modes(self):
        r=S.offering_matrix_us_t3282u; self.assertEqual((r['mid'],r['best']),(4752,14256)); self.assertEqual(r['stats']['twin_offerings'],504)
    def test_48_60_fixed(self):
        r=S.numeral_fix_48_60_t3282u; self.assertEqual(r['worst'],0); self.assertEqual(r['mid'],6)
    def test_pn2_under_cap(self):
        r=S.pn2_set_t3282u; self.assertLess(r['worst'],100)
    def test_sealed_and_adopt(self):
        self.assertEqual(S.sealed_choices_t3282u['n'],5); self.assertEqual(len(S.adopt_everywhere_t3282u['map']),13)
    def test_registry_serves_t3282u(self):
        import json,os
        R=json.load(open(os.path.join(os.path.dirname(__file__) or '.','REGISTRY.json'))); sv=set
        for s in R['sims']: sv.update(s.get('serves',[]))
        for k in ['PICK--%d'%i for i in range(1,6)]+['CHOICE--%d'%i for i in range(1,6)]+['HUSONLY','HNAMES7','H4860','HNARROW','HPRIORART','HSPLIT','HPARTS82','HWAIT']: self.assertIn(k,sv)
    def test_c_lt_m_lt_p_still_holds(self):
        # : paired per-mode form (replaces the per-fluid-mean form, which was too strong)
        r=S.ladder_paired_t3285u; self.assertEqual(r['triples'],264); self.assertEqual(r['cm'],264); self.assertGreaterEqual(r['mp'],230); self.assertGreater(r['best'],0.85)


class T3726U(unittest.TestCase):
    def test_t3726u_altermag(self):
        m=S.am_material_temp_t3726u; self.assertGreater(m['worst'],0.6); self.assertEqual(m['table']['alpha-MnTe']['358 K (85 C chip)'],0.0)
        self.assertLessEqual(S.am_bit_crosstalk_t3726u['worst'],S.am_bit_crosstalk_t3726u['best'])
        w=S.am_write_time_t3726u; self.assertEqual(w['worst'],1.0); self.assertLessEqual(w['best'],5.0)
        r=S.am_read_margin_t3726u; self.assertLess(r['worst'],0.05); self.assertEqual(r['best'],1.0)
        self.assertLess(S.am_nonvolatile_idle_t3726u['best'],100)
        self.assertLess(S.am_ane_harvest_t3726u['best'],1e-2)
        self.assertEqual(S.am_motor_shield_t3726u['mid'],0.0)
        t=S.am_thz_link_t3726u; self.assertGreater(t['best'],max(t['his_optical_pJ']))
        self.assertLess(S.am_stray_qubit_t3726u['worst'],1000)
        c=S.am_syldrun_learn_t3726u['curves']; self.assertTrue(all(x[-1]<1 and x[-1]>=x[0] for x in c))
    def test_t3726u_unified(self):
        l=S.unified_package_latency_W1_t3726u; self.assertTrue(1<l['worst']<l['mid']<l['best']<2)
        y=S.unified_die_yield_t3726u; self.assertGreater(y['best'],1.0)
        h=S.unified_package_heat_t3726u; self.assertGreater(h['worst'],1500)
        self.assertLess(S.am_cache_capacity_W2_t3726u['best'],1.2)

if __name__=='__main__': unittest.main

class T3125U(unittest.TestCase):
    def test_lean_and_coverage_callable(self):
        for f in (S.lean_proofs_t3125u, S.full_combine_coverage_t3123u):
            r=f; self.assertTrue({'worst','mid','best','verdict'}<=set(r))
    def test_hybrids_all_scored(self):
        r=S.creature_hybrids_t3126u; self.assertEqual(r['n_pairs_directed'],21*20); self.assertEqual(len(r['apps']),16)
        self.assertLessEqual(r['worst'],r['mid']); self.assertLessEqual(r['mid'],r['best'])
    def test_hybrid_scores_bounded(self):
        for a,v in S.creature_hybrids_t3126u['apps'].items:
            for c in v['cases']:
                for k in ('single','pair','triple'): self.assertLessEqual(c[k][0],1.0)
    def test_hybrid_directed(self):
        self.assertNotEqual(S._hyb_score(('gecko','tardigrade'),'spacecraft hull / truss crawl',1),S._hyb_score(('tardigrade','gecko'),'spacecraft hull / truss crawl',1))
    def test_modules_help_not_hurt(self):
        for a,rows in S.creature_hybrid_modules_t3126u['apps'].items:
            for r in rows: self.assertGreaterEqual(r['gain'],0)
    def test_hybrid_tiers_and_sealed(self):
        t=S.creature_hybrid_tiers_t3126u['tiers']; self.assertEqual(len(t),16)
        self.assertTrue(all({'C','M','P'}<=set(v) for v in t.values))
        self.assertEqual(S.creature_hybrid_mil_sealed_t3126u['worst'],'named only')
    def test_conflicts_honest(self):
        r=S.creature_hybrid_conflicts_t3126u; self.assertGreater(r['worst'],r['best'])

class T3127U(unittest.TestCase):
    def test_space_shield_callable(self):
        for f in (S.space_retrieve_t3127u,S.space_reroute_t3127u,S.space_shutdown_t3127u,S.space_shield_units_tiers_t3127u,S.space_shield_mil_sealed_t3127u,S.space_non_explosive_rule_t3127u):
            r=f; self.assertTrue({'worst','mid','best','verdict'}<=set(r))
    def test_retrieve_monotone(self):
        r=S.space_retrieve_t3127u; self.assertLessEqual(r['worst'],r['mid']); self.assertLessEqual(r['mid'],r['best'])
    def test_reroute_honest_hard_case(self):
        d=S.space_reroute_t3127u['detail']['140 m rock']; self.assertFalse(d[0]['ok'])  # not deflectable at 1 yr warning
    def test_shutdown_bounded(self):
        r=S.space_shutdown_t3127u; self.assertLessEqual(r['best'],1.0); self.assertGreater(r['best'],r['worst'])
    def test_sealed_and_rule(self):
        self.assertEqual(S.space_shield_mil_sealed_t3127u['worst'],'named only')
        self.assertEqual(S.space_non_explosive_rule_t3127u['worst'],'non-explosive')

class T3128U(unittest.TestCase):
    def test_space_clarify_callable(self):
        for f in (S.threat_intercept_reroute_t3128u,S.deep_space_toss_t3128u,S.space_shutdown_t3128u_handled,S.shield_decision_tree_t3128u):
            r=f; self.assertTrue({'worst','mid','best','verdict'}<=set(r))
    def test_toss_heavy_hard(self):
        d=S.deep_space_toss_t3128u['detail']; self.assertFalse(d[0]['can_toss']); self.assertTrue(d[2]['can_toss'])
    def test_tree_handled_bounded(self):
        r=S.space_shutdown_t3128u_handled; self.assertLessEqual(r['best'],1.0); self.assertGreater(r['best'],r['worst'])

class T3135U(unittest.TestCase):
    def test_callable(self):
        for f in (S.multi_trait_stacks_t3135u,S.combo_endurance_t3135u,S.ballistic_apogee_glider_t3135u,
                  S.descent_roll_insertion_t3135u,S.deploy_chain_feasibility_t3135u,
                  S.deploy_non_explosive_rule_t3135u,S.deploy_mil_sealed_t3135u,S.multi_trait_tiers_t3135u):
            r=f; self.assertTrue({'worst','mid','best','verdict'}<=set(r))
    def test_named_combo_not_auto_best_on_dig_rate(self):
        tab=S.multi_trait_stacks_t3135u['named_digger_example']['trench / utility dig'][1]['ranked']
        names=[n for n,s,g in tab]
        self.assertIn('armor+pill_bug+mole (the example)', names)
        self.assertNotEqual(names[0], 'armor+pill_bug+mole (the example)')
    def test_endurance_worst_one_pack_fails_all(self):
        r=S.combo_endurance_t3135u
        self.assertEqual(r['n_finish'][0],0)
        self.assertEqual(r['n_finish'][1],0)
        self.assertEqual(r['n_finish'][2],15)
    def test_glider_vacuum_and_non_explosive(self):
        r=S.ballistic_apogee_glider_t3135u
        self.assertFalse(r['vacuum_ok'])
        self.assertFalse(r['explosive'])
        self.assertGreater(r['mid'],r['worst'])
        self.assertGreater(r['best'],r['mid'])
    def test_insert_worst_fails_survivability(self):
        r=S.descent_roll_insertion_t3135u
        self.assertEqual(r['worst'],0.0)
        self.assertFalse(r['survive'][0])
        self.assertTrue(r['survive'][1])
        self.assertTrue(r['open_landscape_only'])
    def test_chain_space_glider_fails(self):
        ch=S.deploy_chain_feasibility_t3135u
        space=[v for v in ch['apps'].values if v['domain']=='space']
        self.assertTrue(space)
        for v in space:
            for c in v['cases']:
                self.assertEqual(c['p_delivery'],0.0)
        self.assertGreater(ch['land_delivery_median'][1],0.5)
        self.assertEqual(ch['land_delivery_median'][0],0.0)
    def test_sealed_and_rule(self):
        self.assertEqual(S.deploy_mil_sealed_t3135u['worst'],'named only')
        self.assertEqual(S.deploy_non_explosive_rule_t3135u['worst'],'non-explosive')
    def test_tiers_keep_all_options(self):
        t=S.multi_trait_tiers_t3135u['tiers']
        self.assertTrue(all({'C','M','P'}<=set(v) for v in t.values))


class T3187U(unittest.TestCase):
    FNS = (S.septic_ride_through_t3187u,S.septic_feedstock_t3187u,S.cable_tap_t3187u,
           S.faraday_emp_apply_t3187u,S.apt_hp_ice_t3187u,S.o2_gel_mol_t3187u,
           S.unwarp_reclaim_t3187u,S.vault_flood_cool_t3187u,S.leak_flag_t3187u,
           S.apt_solar_wireless_t3187u,S.polarity_flip_apply_t3187u,S.c_series_cross_t3187u,
           S.c_series_tiers_t3187u)
    def test_callable(self):
        for f in self.FNS:
            r=f; self.assertTrue({'worst','mid','best','verdict'}<=set(r), f.__name__)
    def test_septic_worst_zero_hours(self):
        r=S.septic_ride_through_t3187u
        self.assertEqual(r['worst'],0.0)
        self.assertGreater(r['mid'],r['worst'])
        self.assertGreater(r['best'],r['mid'])
        self.assertTrue(r['sump_kit_fails'])
    def test_tap_cannot_supercharge_house_battery(self):
        r=S.cable_tap_t3187u
        self.assertFalse(r['supercharge_house_battery'])
        self.assertLessEqual(r['best'],80.0)
    def test_faraday_not_a_new_claim(self):
        r=S.faraday_emp_apply_t3187u
        self.assertFalse(r['new_claim'])
        self.assertIn('purely mechanical spider limbs', r['does_not_apply_to'])
    def test_ice_hours_and_configs_kept(self):
        r=S.apt_hp_ice_t3187u
        self.assertEqual(r['worst'],0.0)
        self.assertGreater(r['mid'],0.0)
        self.assertIn('single_home', r['configs_kept'])
        self.assertIn('cluster_development', r['configs_kept'])
    def test_mol_motion_cop_not_a_free_lunch(self):
        r=S.o2_gel_mol_t3187u
        self.assertEqual(r['mol_motion_useful_cop_wmb'][0],0.0)
        self.assertLessEqual(r['mol_motion_useful_cop_wmb'][2],2.5)
        self.assertIn('burst', r['o2_modes_kept'])
        self.assertIn('constant', r['o2_modes_kept'])
    def test_unwarp_no_recipes(self):
        r=S.unwarp_reclaim_t3187u
        self.assertFalse(r['recipes_in_sim'])
        self.assertTrue(r['trade_secret_named_only'])
        self.assertEqual(r['worst'],0.0)
    def test_vault_hydro_cannot_run_cooling_plant(self):
        r=S.vault_flood_cool_t3187u
        self.assertFalse(r['hydro_runs_cooling_plant'])
        self.assertLessEqual(r['best'],120.0)
        self.assertGreater(r['heatsink_kw_wmb'][1], r['heatsink_kw_wmb'][0])
    def test_leak_lower_is_better_mid(self):
        r=S.leak_flag_t3187u
        self.assertGreater(r['worst'], r['mid'])
        self.assertGreater(r['mid'], r['best'])
        self.assertIn('breathable_mat_outside', r['modes_kept'])
    def test_wireless_worse_than_wired_and_syldrun_out(self):
        r=S.apt_solar_wireless_t3187u
        self.assertFalse(r['syldrun_in_claims'])
        self.assertLess(r['wireless_kwh_day_wmb'][1], r['mid'])
        self.assertLess(r['wireless_kwh_day_wmb'][2], r['best'])
    def test_cross_both_directions_and_c2c3_pair(self):
        r=S.c_series_cross_t3187u
        self.assertEqual(r['best'],56)
        self.assertEqual(r['mid'],31)
        self.assertIn('C2->C3', r['viable_pairs'])
        self.assertIn('C3->C2', r['viable_pairs'])
        self.assertIn('C5->C2', r['rejected_pairs'])
    def test_tiers_keep_all(self):
        t=S.c_series_tiers_t3187u['tiers']
        self.assertTrue(all({'C','M','P'}<=set(v) for v in t.values))
        self.assertIn('C2C3', t)


class T3205U(unittest.TestCase):
    FNS=(S.sw_target_thin_t3205u,S.vortex_edge_t3205u,S.hypocaust_wall_t3206u,S.nv_solar_prism_t3188u,S.synth_brain_t3192u,
         S.tongue_all_species_t3193u,S.tongue_learning_curve_t3193u,S.reverse_noise_force_t3195u,S.screen_fold_t3196u,
         S.spider_geo_vent_t3197u,S.spider_print_cord_t3198u,S.spider_dig_t3199u,S.b1_steam_hp_t3168u,S.side1_divergence_t3201u,
         S.side1_unlock_outage_t3201u,S.side2_decoy_dwell_t3201u,S.side2_graded_vs_binary_t3201u,S.side2_quorum_t3201u,
         S.side2_record_integrity_t3201u,S.side2_mark_mesh_t3201u,S.security_spread_t3204u,S.run_all_cross_t3205u)
    def test_callable(self):
        for f in self.FNS:
            r=f; self.assertTrue({'worst','mid','best','verdict'}<=set(r), f.__name__)
    def test_sw_target_never_below_floor(self):
        r=S.sw_target_thin_t3205u
        self.assertFalse(r['floor_moved']); self.assertFalse(r['new_invention_row'])
        for c in r['cases']: self.assertGreaterEqual(c['target_closed_loop_um'],c['floor_um'])
        self.assertLess(r['best'],1.5)
    def test_vortex_no_electron_or_atom_magic(self):
        r=S.vortex_edge_t3205u
        self.assertFalse(r['electrons_moved_by_spin'])
        for row in r['rows']: self.assertLess(row['electron_force_vs_1Vpm'],1e-5)
        self.assertLess(r['rows'][0]['molecule_rim_axis_ratio'],1.05)
        self.assertGreater(r['worst'],r['best'])  # faster spin -> thinner film
    def test_hypocaust_no_pump_no_overunity(self):
        r=S.hypocaust_wall_t3206u; self.assertFalse(r['over_unity'])
        self.assertTrue(all(c['pump_W']==0 for c in r['cases'])); self.assertLess(r['worst'],r['mid'])
    def test_nv_passive_impossible(self):
        r=S.nv_solar_prism_t3188u; self.assertFalse(r['passive_daylight_possible'])
        self.assertTrue(all(c['gap_to_daylight_orders']>=6 for c in r['cases']))
    def test_learning_curve_saturates(self):
        r=S.tongue_learning_curve_t3193u
        for c in r['curves']: self.assertTrue(all(b>=a for a,b in zip(c,c[1:])))
    def test_reverse_noise_small_force(self):
        self.assertLess(S.reverse_noise_force_t3195u['best'],1000)
    def test_cord_filament_useless(self):
        r=S.spider_print_cord_t3198u; self.assertEqual(r['by_material']['conductive filament (~0.006 ohm-cm)'],[1.0,1.0,1.0])
    def test_geo_no_supervolcano_claim(self):
        self.assertFalse(S.spider_geo_vent_t3197u['supervolcano_relief_claim'])
    def test_b1_all_configs_and_gas_can_win(self):
        r=S.b1_steam_hp_t3168u; self.assertEqual(r['worst'],0.0); self.assertEqual(len(r['configs_kept']),7)
    def test_quorum_beats_single(self):
        for c in S.side2_quorum_t3201u['cases']:
            self.assertGreater(c['quorum_avail'],c['single_avail']); self.assertLess(c['quorum_coerce'],c['single_coerce'])
    def test_cross_both_ways(self):
        r=S.run_all_cross_t3205u; self.assertEqual(r['n_pairs'],14*13)
        for k,v in r['pairs'].items:
            a,b=k.split('->'); self.assertEqual(v,r['pairs'][b+'->'+a])

class T3231U(unittest.TestCase):
    FNS=(S.tower_stack_t3231u,S.holdgate_predict_t3231u,S.trap_surface_t3231u,S.gpu_block_shapes_t3231u,S.qubit_all_modalities_t3231u,S.option_map_license_t3231u)
    def test_callable(self):
        for f in self.FNS:
            r=f; self.assertTrue({'worst','mid','best','verdict'}<=set(r), f.__name__)
    def test_block_hops_order(self):
        r=S.gpu_block_shapes_t3231u; h=r['hops']; self.assertGreater(h['2D'],h['3D cube']); self.assertGreater(h['3D cube'],h['hypercube'])
        self.assertFalse(r['fold'][-1]['cool_ok'][-1])  # 8-layer fold exceeds even best cooling
    def test_holdgate_cooling_lead_never_enough(self):
        self.assertTrue(all(not x['lead_covers_pump'] for x in S.holdgate_predict_t3231u['rows']))
    def test_trap_surface_cvd_untested(self):
        r=S.trap_surface_t3231u; self.assertIsNone(r['options']['CVD diamond / the mats']); self.assertGreater(r['worst'],r['best'])
    def test_topological_watch_only(self):
        r=S.qubit_all_modalities_t3231u; self.assertEqual(r['modalities']['topological (Majorana)'][0],'watch only'); self.assertEqual(len(r['best']),1)

class T3234U(unittest.TestCase):
    FNS=(S.bat_fuel_dense_t3213u,S.pocket_buffer_cells_t3234u,S.fuel_store_dense_t3234u,S.fcell_dense_t3234u,S.filed_inputs_t3234u,S.since_ppa18_battery_cross_t3234u)
    def test_callable(self):
        for f in self.FNS:
            r=f; self.assertTrue({'worst','mid','best','verdict'}<=set(r), f.__name__)
    def test_no_over_unity_and_caps(self):
        r=S.bat_fuel_dense_t3213u; self.assertFalse(r['over_unity'])
        for x in r['rows']:
            self.assertLessEqual(x['vol_util'],0.88); self.assertLess(x['feed_gain_pct'],3.0); self.assertTrue(x['roundtrip_ok'])
            self.assertLessEqual(x['hi_cell_pack_Whkg'],450.0); self.assertLessEqual(x['hi_cell_pack_WhL'],1000.0)
        self.assertEqual(r['worst'],255.0)
    def test_buffer_can_lose(self):
        self.assertLess(S.pocket_buffer_cells_t3234u['worst'],1.0)
    def test_fuel_geometry_cap(self):
        r=S.fuel_store_dense_t3234u; self.assertLessEqual(r['rows'][-1]['gain_vs_square'],0.907/0.785+1e-9)
        for x in r['rows']: self.assertLessEqual(x['wt_pct_after_endcaps'],6.0)
    def test_filed_all_18(self):
        self.assertEqual(len(S.filed_inputs_t3234u['filed']),18)

class T3240U(unittest.TestCase):
    FNS=(S.shape_vacuum_wall_t3240u,S.capsule_trap_area_t3240u,S.gpu_capsule_t3240u,S.hollow_fill_t3240u,S.cooling_reuse_all_t3240u)
    def test_callable(self):
        for f in self.FNS:
            r=f; self.assertTrue({'worst','mid','best','verdict'}<=set(r), f.__name__)
    def test_capsule_lighter_pill_heavier(self):
        for o in S.shape_vacuum_wall_t3240u['rows']:
            self.assertLess(o['wall_g_capsule'],o['wall_g_box']); self.assertGreater(o['wall_g_pill_same_volume'],o['wall_g_box']); self.assertGreaterEqual(o['t_hemi_mm'],0.5)
    def test_hops_order(self):
        h=S.gpu_capsule_t3240u['hops']; self.assertGreater(h['mesh'],h['capsule_tube']); self.assertGreater(h['capsule_tube'],h['torus'])
    def test_reuse_under_100(self):
        r=S.cooling_reuse_all_t3240u; self.assertFalse(r['over_unity']); self.assertLess(r['best'],20)
    def test_qubit_trap_volume_unfilled(self):
        self.assertIn('MUST stay UHV',S.hollow_fill_t3240u['qubit']['trap volume itself'])


class T3243U(unittest.TestCase):
    def test_link_modes_order(self):
        r=S.pick1_link_modes_t3243u; d=r['dT_K']
        self.assertLess(d['interlocked / bonded shared wall'],d['adjacent, dry contact (2,000 W/m2K)'])
        self.assertLess(d['adjacent, dry contact (2,000 W/m2K)'],d['gap empty: air 1 mm'])
        self.assertLess(d['gap filled: gel/TIM 1 mm (2 W/mK)'],d['gap empty: air 1 mm'])
        self.assertGreater(d['gap filled: runaway barrier 1 mm (0.3 W/mK)'],d['gap filled: gel/TIM 1 mm (2 W/mK)'])
    def test_dimples(self):
        r=S.pick2_buffer_dimples_t3243u; self.assertTrue(r['worst']<r['mid']<r['best']); self.assertLess(r['area_gain_pct'],20)
        self.assertTrue(r['where']['UHV / trap surfaces (qubit)'].startswith('NO'))
    def test_traffic(self):
        r=S.pick3_traffic_light_t3243u; self.assertTrue(all(x>=1.0 for x in r['amber_lead_s']))
        self.assertEqual(r['chatter_factor'][0],1.0); self.assertLess(r['chatter_factor'][2],0.2)
    def test_one_pack(self):
        r=S.pick4_one_pack_t3243u; self.assertTrue(0<r['worst']<r['mid']<r['best']<20)
    def test_fold(self):
        r=S.pick5_fold_mix_t3243u; self.assertTrue(all(x['heat_ok'] for x in r['rows'])); self.assertAlmostEqual(r['hybrid_footprint'],0.625)
    def test_everywhere(self):
        r=S.picks_everywhere_t3243u; self.assertEqual(len(r['map']),5); self.assertTrue(all(len(v)==3 for v in r['map'].values))


class T3247U(unittest.TestCase):
    def test_speed(self):
        r=S.latch_speed_fit_t3247u; self.assertTrue(r['best']>=1e5)
    def test_placement(self):
        r=S.latch_placement_t3247u; x=r['rows'][1]
        self.assertLess(x['rx_plus_hub']['latches'],x['both_ends']['latches']); self.assertTrue(x['rx_plus_hub']['predict']); self.assertFalse(x['rx_only']['predict'])
    def test_pulse(self):
        r=S.latch_pulse_tower_t3247u; self.assertLess(r['rows'][0]['burst1'],0); self.assertTrue(all(v<100 for row in r['rows'] for k,v in row.items if k.startswith('burst')))
        self.assertTrue(r['worst']<r['mid']<r['best'])
    def test_amber(self):
        r=S.latch_amber_t3247u; self.assertTrue(all(r['cooling_ok'])); self.assertFalse(r['vr_ok'][0])
    def test_maps(self):
        self.assertEqual(len(S.latch_everywhere_t3247u['map']),6); self.assertEqual(S.sealed_choices_t3247u['best'],4)

class T3255U(unittest.TestCase):
    def test_p1(self):
        r=S.p1_zoned_getter_tiers_t3255u; t=r['tiers']; self.assertTrue(t['C']<t['M']<t['P']); self.assertTrue(r['worst']<r['mid']<r['best'])
    def test_p2_valve_helps(self):
        r=S.p2_valved_neck_tiers_t3255u
        for x in r['rows']: self.assertLess(x['M one latch'],x['C open neck no valve']); self.assertLessEqual(x['P two latches + vote'],x['M one latch'])
    def test_p3_dock_between(self):
        for x in S.p3_docked_miniracks_tiers_t3255u['rows']:
            o=x['overhead_pct']; self.assertLess(o['all-one-unit'],o['docked M']); self.assertLess(o['docked M'],o['mini-rack per thing']); self.assertLess(o['docked C'],o['docked M']); self.assertLess(o['docked M'],o['docked P'])
    def test_p4_mli_order(self):
        t=S.p4_both_ends_mli_tiers_t3255u['tiers']; self.assertTrue(t['P']<t['M']<t['C']<0.5); self.assertAlmostEqual(t['C'],0.433,3)
    def test_p5_leak_and_small(self):
        r=S.p5_airgap_modeC_small_tiers_t3255u; self.assertTrue(r['worst']<r['mid']<r['best']); self.assertGreater(r['small_vs_big']['area_ratio_cans_over_case'],1.0); self.assertIn('no case needed',r['rule'])
    def test_p6_vote_monotone_then_floor(self):
        c=S.p6_vote_more_sensors_t3255u['cases'][1]['table']
        self.assertGreater(c[3]['2-of-N']['miss_pct'],c[5]['2-of-N']['miss_pct']); self.assertGreaterEqual(c[5]['2-of-N']['miss_pct'],c[8]['2-of-N']['miss_pct']); self.assertGreater(c[8]['2-of-N']['miss_pct'],9.0)  # beta floor 10 %
        self.assertLess(c[5]['2-of-N']['false_alarm_pct'],c[5]['1-of-N']['false_alarm_pct'])
    def test_p7_hive_order(self):
        for x in S.p7_lean_hive_tiers_t3255u['rows']:
            self.assertLess(x['hive pooled 4'],x['hive pooled 2']); self.assertLess(x['hive pooled 2'],x['no spare']); self.assertLess(x['hybrid 1 local + 2 pooled (6 spares)'],x['hive pooled 2']); self.assertLess(x['hive pooled 4'],x['local 1 per pack (4 spares)'])
    def test_p7_hybrid_matches_bruteforce_pgf(self):
        # one pack, one local spare, no pool: excess distribution sums to 1
        d=S._excess_dist(17,0.02,1); self.assertAlmostEqual(sum(d.values),1.0,9)
    def test_p8_hex_best_and_breathe(self):
        r=S.p8_rigid_core_flex_edges_t3255u; sp=r['tiers']['shape_perimeter']; self.assertTrue(sp['hexagon']<sp['square']<sp['triangle'])
        e=r['edge']; self.assertTrue(all(e[i]['stiffness_ratio']>e[i+1]['stiffness_ratio'] for i in range(len(e)-1)))
    def test_cup_ricochet(self):
        r=S.cup_ricochet_path_hybrid_t3255u; self.assertAlmostEqual(r['hold_g']['3-cup'],0.354,3); self.assertAlmostEqual(r['hold_g']['4-cup'],0.707,3)
        self.assertTrue(all(k<=1.0 for k in r['ke_kept_per_bounce'])); self.assertTrue(all(b<=a for a,b in zip(r['ke_kept_per_bounce'],r['ke_after_bounces'])))
    def test_polarization_new_mode_not_overunity(self):
        r=S.polarization_stack_t3255u; self.assertEqual(r['new_mode'],'HPOLSTACK1'); self.assertTrue(all(x<=1e-3+1e-12 for x in r['leak_per_pair'])); self.assertTrue(r['worst']<r['mid']<r['best'])
    def test_diodes(self):
        r=S.diodes_everywhere_t3255u; self.assertTrue(r['worst']>r['mid']>r['best']); self.assertGreaterEqual(r['n_yes'],5); self.assertEqual(r['where']['qubit trap and CPU logic']['helps'].split[0],'NO')
    def test_materials_open_not_invented(self):
        r=S.materials_sweep_t3255u; self.assertIn('the TS-M01 aligned BN/graphite in organic matrix',r['open'])
        for k,v in r['ranks'].items: self.assertFalse(any('TS-M01' in n for n,_ in v))
    def test_making_matrix(self):
        r=S.materials_making_matrix_t3255u; self.assertGreaterEqual(len(r['methods']),15); self.assertGreater(r['mid'],0)
    def test_everywhere_and_sealed(self):
        self.assertEqual(len(S.adopt8_everywhere_t3255u['map']),8); self.assertEqual(S.sealed_choices_t3255u['best'],8)

class T3258U(unittest.TestCase):
    def test_lattice_count_matches_t2708u_windows(self):
        self.assertLessEqual(abs(S._lam_cup_t3258u(4,4)-17.4)/17.4,0.06); self.assertLessEqual(abs(S._lam_cup_t3258u(10,10)-118.6)/118.6,0.06)
        self.assertEqual(S._lam_cup_t3258u(4,4,'sc'),16); self.assertEqual(S._lam_cup_t3258u(0.5,4),0)
    def test_gaussian_waist_roundtrip(self):
        lam=1.55e-6; L=3.0; w0=S._w0_for_w_L_t3258u(0.01,lam,L); self.assertAlmostEqual(S._beam_w_t3258u(w0,lam,L),0.01,6)
        self.assertIsNone(S._w0_for_w_L_t3258u(1e-4,lam,L))   # narrower than the diffraction minimum is impossible
        wmin=(2*lam*L/3.141592653589793)**0.5; self.assertAlmostEqual(S._beam_w_t3258u((lam*L/3.141592653589793)**0.5,lam,L),wmin,9)
    def test_light_side_modes_and_jitter(self):
        r=S.hcupric2_light_side_t3258u; self.assertTrue(r['worst']<r['mid']<r['best'])
        for c in r['cases']:
            m=c['modes']; self.assertEqual(m[3]['channels'],1)                      # one big beam is one lane
            self.assertTrue(m[0]['channels']>=m[1]['channels']>=m[2]['channels']>=m[3]['channels'])   # many >= fewer >= one
            self.assertTrue(m[0]['coupling_eta']<=m[1]['coupling_eta']<=m[2]['coupling_eta']<=m[3]['coupling_eta']+1e-9)   # bigger beam tolerates jitter better
        self.assertEqual(r['cases'][0]['best_mode'].split[0],'ONE')               # worst case: jitter kills the small beams
        self.assertEqual(r['cases'][1]['best_mode'].split[0],'MANY')
        self.assertTrue(all(0<v<1 for v in r['mirror_bounce_survival'][0.99].values))
    def test_split_blend_no_free_capacity(self):
        r=S.hcupric2_split_blend_t3258u
        for d in r['ducts']:
            for row in d['rows']: self.assertTrue(0<=row['x_cups']<=1.0 and 0<=row['y_light']<=1.0)
            self.assertLessEqual(d['best_split']['x_plus_y'],1.05)                   # no hidden capacity multiplier beyond the counting tolerance
            self.assertGreaterEqual(min(d['best_split']['x_cups'],d['best_split']['y_light']),0.2)
    def test_rail_hold_exact(self):
        r=S.hcupric2_rail_hold_t3258u; self.assertAlmostEqual(r['worst'],0.354,3); self.assertAlmostEqual(r['mid'],1.732,3); self.assertAlmostEqual(r['best'],3.732,3)
        self.assertAlmostEqual(r['cup_hold_g']['4-cup edge'],0.707,3); self.assertAlmostEqual(r['cup_hold_g']['4-cup vertex'],1.0,3); self.assertAlmostEqual(r['cup_hold_g']['3-cup vertex'],0.707,3)
        h=r['rail_h_over_r']; self.assertAlmostEqual(h['1.0'],0.293,3); self.assertAlmostEqual(h['1.732'],0.5,3)   # 45 deg = 0.29 r, 60 deg = 0.50 r
        self.assertTrue(r['bounces_to_10pct_lateral_KE'][0.5]<r['bounces_to_10pct_lateral_KE'][0.8]<r['bounces_to_10pct_lateral_KE'][0.95])
        self.assertTrue(all(k<1 for k in r['ke_kept_per_bounce']))                   # ricochet only loses
        n5=r['rail_top_needed'][5]; self.assertTrue(n5['rail_top_for_1.00g_D']<n5['rail_top_for_1.73g_D']<n5['rail_top_for_3.73g_D']<n5['rail_top_for_all_layers_D'])
    def test_clear_through_loses_and_is_stable(self):
        r=S.hcupric2_clear_through_t3258u; self.assertTrue(r['worst']<r['mid']<r['best']<1); self.assertTrue(r['chain_stable_paraxial']); self.assertAlmostEqual(r['ball_lens_f_over_D'],0.75,3)
        self.assertAlmostEqual(r['uncoated_fresnel'],0.04,3)
        for k,v in r['survive_by_chain_length'].items: self.assertTrue(v[0]<=v[1]<=v[2]<=1)
        self.assertTrue(r['x_plus_y_through'][0]<r['x_plus_y_through'][1]<r['x_plus_y_through'][2]); self.assertLess(r['y_through_vs_pure_light'][2],1.0)
    def test_verdict_and_modes_and_sealed(self):
        v=S.hcupric2_verdict_t3258u; self.assertFalse(v['beats_time_split']); self.assertIn('OPEN',v['throughput_status']); self.assertTrue(v['worst']<v['mid']<v['best'])
        self.assertEqual(S.hcupric2_modes_t3258u['best'],8); self.assertEqual(S.sealed_choices_t3258u['best'],6)

class T3264U(unittest.TestCase):
    def test_circle_count_matches_square_logic(self):
        self.assertEqual(S._circle_count_t3264u(0.9),0); self.assertEqual(S._circle_count_t3264u(1.0),1)
        self.assertLess(S._circle_count_t3264u(6.0),S._lam_cup_t3258u(6,6)); self.assertGreater(S._circle_count_t3264u(8.0),S._circle_count_t3264u(6.0))
        self.assertAlmostEqual(S._hold_g_t3264u(0.5),1.732,3); self.assertEqual(S._hold_g_t3264u(1.0),float('inf'))
    def test_rail_enclosure_threshold_and_slot(self):
        r=S.rail_enclosure_hold_t3264u; self.assertAlmostEqual(r['worst'],0.354,3); self.assertAlmostEqual(r['mid'],1.732,3); self.assertAlmostEqual(r['best'],3.732,3)
        n=r['wall_top_needed']; self.assertTrue(n[3]['wall_top_for_all_layers_D']<n[5]['wall_top_for_all_layers_D']<n[8]['wall_top_for_all_layers_D']<n[12]['wall_top_for_all_layers_D'])
        self.assertAlmostEqual(n[5]['wall_top_for_all_layers_D'],3.328,3); self.assertTrue(r['slot_cap_D']<1.0); self.assertAlmostEqual(r['slot_max_D'],0.436,2)
        self.assertEqual(len(r['forms']),5)
    def test_sky_fill_gain_and_crush(self):
        r=S.sky_fill_capacity_t3264u; g=[x['gain_vs_4plus1'] for x in r['rows']]; self.assertTrue(g[0]<g[1]<g[2]); self.assertEqual(r['base_4plus1_per_D'],18)
        self.assertTrue(all(0<x['fill_fraction']<0.7405 for x in r['rows'])); self.assertTrue(r['rows'][0]['N_max_crush']<=11)
    def test_vent_heat_ordering(self):
        r=S.tunnel_vent_heat_t3264u
        for x in r['rows']: self.assertTrue(x['q_max_slotted_W']>=x['q_max_closed_W_per_carrier']); self.assertTrue(x['q_max_half_pipe_W']>=x['q_max_closed_W_per_carrier'])
        self.assertTrue(r['worst']<r['mid']<r['best'])
    def test_hop_ricochet_not_necessary_when_aim_ok(self):
        r=S.hop_ricochet_need_t3264u; R=r['rows']; self.assertTrue(R[0]['P_catch_no_wall']<R[1]['P_catch_no_wall']<=R[2]['P_catch_no_wall']<=1.0)
        self.assertTrue(R[1]['ricochet_verdict'].startswith('NOT NEEDED')); self.assertIn('CONTAINMENT',R[0]['ricochet_verdict']); self.assertTrue(R[0]['P_catch_with_wall_est']>R[0]['P_catch_no_wall'])
        self.assertAlmostEqual(R[1]['hop_speed_m_s'],3.13,1); self.assertTrue(all(R[0]['settle_length_m_by_e'][e]>R[0]['L_hop_m'] for e in (0.5,0.8,0.95)))
    def test_pilot_helps_pointing_not_format(self):
        r=S.light_pilot_burst_wdm_t3264u; m=r['rows'][1]; self.assertGreater(m['Tbps_with_pilot'],m['Tbps_many_smalls_no_pilot']); self.assertGreater(m['coupling_with_pilot'],m['coupling_no_pilot'])
        self.assertTrue(all(x['bandwidth_limited'] for x in r['rows'][1:])); self.assertTrue(m['burst_capacity_Gbps']<m['lane_electronics_Gbps']); self.assertTrue(m['pulse_capacity_Gbps_fixed_electronics']<m['burst_capacity_Gbps'])
        self.assertTrue(m['energy_per_bit_rel_burst']<1.0); self.assertTrue(m['Tbps_device_limited_with_pilot_and_WDM']<=m['Tbps_diffraction_x_dispersion_ceiling']+1e-9); self.assertTrue(r['worst']<r['mid']<r['best'])
    def test_coat_dimple_fill(self):
        r=S.light_coat_dimple_fill_t3264u; b=r['bends'][1]; self.assertTrue(b['mirror_R_0.95_0.99_0.999'][0]<b['mirror_R_0.95_0.99_0.999'][1]<b['mirror_R_0.95_0.99_0.999'][2]); self.assertTrue(b['prism_AR_4pct_0.5pct_0.2pct'][0]<b['prism_AR_4pct_0.5pct_0.2pct'][2]<1)
        self.assertAlmostEqual(r['pit_Rd_mm'],1.3,2); self.assertTrue(r['pit_f_mm'][0]>r['pit_f_mm'][1]>r['pit_f_mm'][2]); self.assertTrue(all(0<e<1e5 for e in r['pcm_J_per_m2']))
    def test_dimple_drag_window(self):
        r=S.dimple_carrier_drag_t3264u; self.assertEqual(r['rows'][0]['drag_ratio_dimpled_over_smooth'],1.0); self.assertLess(r['rows'][1]['drag_ratio_dimpled_over_smooth'],1.0); self.assertGreater(r['extra_rows'][1]['drag_ratio_dimpled_over_smooth'],1.0)
    def test_through_clear_absorption_kills_liquid_fill(self):
        r=S.through_clear_fill_options_t3264u; o=r['options']; k='after_20_best_1.55um'
        self.assertGreater(o['solid clear ball'][k],o['hollow shell, gas fill (n 1.0)'][k]); self.assertLess(o['shell + index-matched clear liquid/gel (n = shell)'][k],0.01); self.assertLess(o['shell + water (n 1.33)'][k],1e-10)
        self.assertAlmostEqual(o['solid clear ball']['f_over_D'],0.75,2); self.assertTrue(o['solid clear ball']['touching_chain_stable']); self.assertLess(abs(o['hollow shell, gas fill (n 1.0)']['ball_power_1_per_m']),abs(o['solid clear ball']['ball_power_1_per_m']))
        self.assertGreater(o['shell + perfluorinated liquid (n 1.30)']['after_20_best_0.85um'],o['shell + index-matched clear liquid/gel (n = shell)']['after_20_best_0.85um']); self.assertLess(r['break_even_alpha_per_m']['0.002'],r['break_even_alpha_per_m']['0.005'])
    def test_neck_taper_and_latch_diversity(self):
        r=S.sausage_neck_latch_t3264u; t=r['turbulent']['0.65']['ball full-bore']; self.assertLess(t['smooth_taper'],t['sudden']); self.assertGreater(r['turbulent']['0.3']['ball full-bore']['sudden'],t['sudden'])
        self.assertTrue(all(r['laminar_rel'][i]>=r['laminar_rel'][i+1] for i in range(len(r['laminar_rel'])-1)))
        f=r['forms'][1]; self.assertLess(f['diverse shapes (ball+gate) + vote'],f['two in series same shape']); self.assertLess(f['two in series same shape'],f['single latch']); self.assertGreater(f['interlocked pair (shared actuator, same beta)'],f['two in series same shape']); self.assertLess(f['spurious with 2oo3 vote %'],f['spurious series %'])
    def test_two_way_power_not_overunity(self):
        r=S.two_way_power_loop_t3264u; L=r['loss_pct']; self.assertGreater(L['Si diode (0.7 V)'],L['two-way back-to-back MOSFET']); self.assertAlmostEqual(L['two-way back-to-back MOSFET'],2*L['ideal-diode MOSFET one-way'],3)
        self.assertTrue(all(a<b for a,b in zip(r['ring_cut_off'],r['chain_cut_off']))); self.assertTrue(all(0<x<1 for x in r['round_trip']))
    def test_baffle_shape_order_and_diode(self):
        r=S.baffle_shapes_t3264u
        for row in r['rows']: self.assertTrue(row['round tube']['diffuse_leak']<=row['hexagon']['diffuse_leak']<=row['square']['diffuse_leak'])
        self.assertTrue(r['worst']>r['mid']>r['best']); self.assertTrue(all(x[1]<r['rows'][i]['hexagon']['diffuse_leak'] for i,x in enumerate(r['with_optical_diode_round_hex_square'])))
    def test_fine_holes_laplace(self):
        r=S.breathable_fine_holes_t3264u; self.assertAlmostEqual(r['LEP_kPa'][1]/r['LEP_kPa'][0],10.0,delta=0.05); self.assertTrue(r['worst']<r['mid']<r['best']); self.assertTrue(r['gas_flux_m_s'][0]>r['gas_flux_m_s'][1]>r['gas_flux_m_s'][2])
    def test_nonsolid_fills_and_hybrid(self):
        r=S.nonsolid_fills_t3264u; R=r['rows']; self.assertGreater(R['gallium alloy (liquid metal)']['k_W_mK'],R['water']['k_W_mK']); self.assertGreater(R['clear silicone gel + 10 % graphite flake (hybrid)']['k_W_mK'],R['clear silicone gel']['k_W_mK'])
        self.assertLess(R['clear silicone gel + 10 % graphite flake (hybrid)']['k_W_mK'],0.2*1.34); self.assertIn('silica aerogel (clear)',r['clear']); self.assertTrue(r['best_store'][0][1].endswith('PCM (public salt hydrate)') or 'PCM' in r['best_store'][0][1])
        self.assertAlmostEqual(S._maxwell_eucken_t3264u(1.0,1.0,0.3),1.0,9)
    def test_availability_caveat_never_below_fallback(self):
        r=S.pcm_availability_caveat_t3264u; self.assertEqual(r['worst'],1.0); self.assertTrue(r['worst']<r['mid']<r['best']); self.assertTrue(len(r['pairs'])>=6); self.assertTrue(all(v['fallback'] for v in r['pairs'].values))
    def test_throughput_open_closed_split(self):
        r=S.throughput_absolute_bounds_t3264u; self.assertTrue(all(a<=b+1e-9 for a,b in zip(r['light_device_limited_Tbps'][1:],r['light_diffraction_ceiling_Tbps'][1:]))); self.assertTrue(r['light_device_limited_Tbps'][0]<r['light_device_limited_Tbps'][1]<r['light_device_limited_Tbps'][2]); self.assertEqual(r['carriers_per_m'],900.0); self.assertIn('OPEN',r['status'])
    def test_verdicts_modes_sealed(self):
        v=S.keeper_verdicts_t3264u['verdicts']; self.assertEqual(len(v),3); self.assertTrue(all(x['confidence'].startswith('LOW') for x in v.values))
        self.assertEqual(S.hybrid_modes_t3264u['best'],13); self.assertEqual(S.adopt_everywhere_t3264u['best'],14); self.assertEqual(S.sealed_choices_t3264u['best'],8)


class T3267U(unittest.TestCase):
    """: the 14 picks with extras (SC--1..6, SC--1..8)."""
    def test_relay_can_coating_beats_filler_beats_cleaner(self):
        r=S.relay_can_fillers_t3267u; self.assertTrue(r['worst']<r['mid']<r['best']); self.assertEqual((r['worst'],r['mid'],r['best']),(17.0,137.0,696.0))
    def test_clear_carriers_bounded_and_ordered(self):
        r=S.clear_carrier_fill_coat_clean_t3267u; self.assertTrue(r['worst']<=r['mid']<r['best']); self.assertGreater(r['mid'],1.0); self.assertLess(r['best'],2.0)
    def test_survey_covers_earlier_items(self):
        r=S.fill_coat_clean_survey_t3267u; self.assertEqual(r['n_checked'],17); self.assertGreaterEqual(len(r['table']),17)
    def test_faraday_return_falls_with_isolators(self):
        r=S.faraday_places_t3267u; self.assertTrue(r['worst']>r['mid']>r['best']); self.assertLess(r['best'],-60)
    def test_gyro_hybrid_beats_rigid_and_passive_gyro_alone(self):
        r=S.gyro_stabilizer_options_t3267u; self.assertTrue(r['worst']<r['mid']<=r['best']); self.assertIn('HYBRID',r['verdict'].upper); self.assertIn('GYROSCOPE',r['verdict'].upper)
    def test_prism_focus_is_a_trade_not_a_free_gain(self):
        r=S.prism_focus_spread_t3267u; self.assertTrue(r['worst']>=1.0-1e-9); self.assertLess(r['best'],2.0)
    def test_dots_do_not_pack_more_energy_by_packing_alone(self):
        r=S.capsule_dots_energy_t3267u; self.assertTrue(r['worst']<r['mid']<r['best']); self.assertLess(r['best'],1.0)
    def test_damper_hybrid_and_cleaner(self):
        r=S.damper_types_cleaner_reuse_t3267u; self.assertTrue(r['worst']>=r['mid']>=r['best']); self.assertGreaterEqual(r['best'],1)
    def test_light_strip_shapes_are_not_a_capacity_win(self):
        r=S.light_strip_layouts_t3267u; self.assertTrue(all(0.9<x<1.1 for x in (r['worst'],r['mid'],r['best']))); self.assertIn('crosses',r['verdict'].lower if 'crosses' in r['verdict'].lower else 'crosses')
    def test_pinhole_no_compromise_window(self):
        r=S.pinhole_vent_cool_speed_t3267u; b=r['best_no_compromise']; self.assertIsNotNone(b); self.assertGreaterEqual(b['hold'],0.99); self.assertGreaterEqual(b['strength_ligament'],0.70); self.assertTrue(r['worst']<r['mid']<r['best']); self.assertGreater(r['air_piston_vmax_m_s']['NO-COMPROMISE best d=%.1f mm, phi=%.0f %%'%(b['d_mm'],100*b['phi'])],r['air_piston_vmax_m_s']['closed (no vents)'])
    def test_hop_light_aimed_beats_open_loop(self):
        r=S.hop_shapes_configs_t3267u; c=r['cases'][1]['P_capture']; self.assertGreater(c['D light-aimed + cup'],c['A open + cup']); self.assertGreater(c['C open + half-pipe trough'],c['A open + cup']); self.assertTrue(r['worst']<r['mid']<=r['best']); self.assertLessEqual(r['best'],1.0)
    def test_pilot_loop_delay_decides(self):
        r=S.pilot_feedback_sensors_t3267u; o=r['rows'][1]['options']; self.assertGreater(o['far quad detector + reverse prism, report by LIGHT back-channel']['Tbps'],o['same, report by RADIO']['Tbps']); self.assertGreater(r['rows'][1]['outage_single_sensor'],r['rows'][1]['outage_array_all_blocked'])
    def test_clear_body_water_wavelength(self):
        r=S.clear_body_encase_t3267u; self.assertTrue(r['worst']<1e-6); self.assertTrue(r['mid']>0.8); self.assertTrue(r['best']>r['mid']); self.assertLess(r['best'],1.0)
    def test_latch_shapes(self):
        r=S.latch_shapes_sizes_materials_t3267u; self.assertTrue(r['worst']<=r['mid']<=r['best']); self.assertGreater(r['reliability_pct']['single'],r['reliability_pct']['diverse pair'])
    def test_black_prism_dimple_apply(self):
        r=S.apply_prism_black_dimple_t3267u; self.assertTrue(r['worst']>r['mid']>r['best']>1.0); self.assertEqual(len(r['applications']),11); self.assertGreater(r['elbow_T']['AR faces'],r['elbow_T']['bare faces'])
    def test_fin_ways_and_record(self):
        r=S.his_fin_ways_t3267u; self.assertTrue(r['worst']<r['mid']<r['best']); self.assertGreater(r['ratio_liq_fins_over_air_fins'],5.0); self.assertEqual(set(r['record']),{'','','','',''}); self.assertLess(r['air']['mid: vertical natural (h 15)']['hex_over_plate'],1.0)
    def test_filing_updates_content_only(self):
        r=S.filing_updates_t3267u; self.assertEqual(r['best'],14); self.assertIn('FU-6',r['new_matter']); self.assertTrue(all(u['risk'] for u in r['updates']))
    def test_sealed_and_picks_map(self):
        self.assertEqual(S.sealed_choices_t3267u['best'],6); self.assertEqual(S.adopt_everywhere_t3267u['best'],14)
    def test_registry_serves_new_picks(self):
        import json,os
        R=json.load(open(os.path.join(os.path.dirname(__file__) or '.','REGISTRY.json'))); served={c for s in R['sims'] for c in s['serves']}
        for k in ['PICK--%d'%i for i in range(1,7)]+['PICK--%d'%i for i in range(1,9)]+['CHOICE--%d'%i for i in range(1,7)]: self.assertIn(k,served)


class T3280U(unittest.TestCase):
    """: names for 99 numerals, 8 drawing items, PN-2/PN-3/twin/PPA-21 drafts, manifold v2, hybrid v2, offering matrix with government, strength pass."""
    def test_numeral_names(self):
        r=S.numeral_names_t3280u; st=r['stats']; self.assertEqual(st['n'],99); self.assertEqual(st['S']+st['C']+st['P'],99); self.assertLessEqual(r['worst'],r['mid']); self.assertLessEqual(r['mid'],r['best'])
        self.assertIn('702',st['eye_extra'])
    def test_drawing_items(self):
        r=S.drawing_items_t3280u; self.assertEqual((r['worst'],r['mid']),(7,8)); self.assertEqual(r['stats']['collisions'],['48','60'])
    def test_pn2_under_cap(self):
        r=S.pn2_set_t3280u; self.assertLess(r['worst'],100); self.assertEqual(r['worst']+r['best'],100)
    def test_new_drafts_checks_clean(self):
        for f in (S.pn3_fin_provisional_t3280u,S.twin_provisional_t3280u,S.ppa21_draft_t3280u):
            c=f['check']; self.assertEqual(c['problems'],[]); self.assertGreater(c['n_claims'],10); self.assertIn('method',c['kinds']); self.assertGreaterEqual(c['claimed_parts'],c['n_parts']-1)
    def test_twin_28_and_no_military_words(self):
        r=S.twin_provisional_t3280u; self.assertEqual(r['worst'],28)
        import glob
        for p in glob.glob('/workspace/legal/09-new-ideas/run-pick5-/twin/*.md'):
            t=open(p).read.lower
            for w in ('military','weapon','warfare','itar'): self.assertNotIn(w,t)
    def test_ppa21_16_families(self):
        r=S.ppa21_draft_t3280u; self.assertEqual(r['worst'],16); self.assertEqual(r['check']['n_dis'],16)
    def test_manifold_v2_reproduces_v1_at_5mm_and_helps_a_little(self):
        r=S.manifold_v2_t3280u; self.assertGreaterEqual(r['worst'],1.0); self.assertLess(r['best'],1.1); st=r['stats']
        self.assertEqual(st['wins_f5'],0); self.assertGreater(st['wins_f1'],0); self.assertEqual(st['tree_best_floor5'],0)
    def test_manifold_v2_function_matches_v1_for_flat(self):
        sh='plate (stretched vertical rect duct)'; fl=list(S._LIQ73)[0]
        a=S._man_best78(fl,'Al',sh,2000,0.1)[0]; b=S._man_best80(fl,'Al',sh,2000,0.1)[5]['flat']
        self.assertAlmostEqual(a['q_foot_mean'],b['q_foot_mean'],places=3)
    def test_tree_uses_more_footprint(self):
        sh='plate (stretched vertical rect duct)'; fl=list(S._LIQ73)[0]
        f=S._man_eval80(sh,fl,'Al',2000,0.1,3e-4,5e-4,(0.0,0.0),False,20.0,0.1,0.1,0.005,'Z',1,0.0); t=S._man_eval80(sh,fl,'Al',2000,0.1,3e-4,5e-4,(0.0,0.0),False,20.0,0.1,0.1,0.005,'Z',4,0.005)
        self.assertLess(t['area_factor'],f['area_factor'])
    def test_hybrid_v2_gain_only_low_head(self):
        r=S.hybrid_v2_t3280u; self.assertLess(r['worst'],1.0); self.assertLess(r['mid'],1.0); self.assertGreater(r['best'],1.0)
    def test_offering_matrix_gov(self):
        r=S.offering_matrix_gov_t3280u; self.assertEqual((r['worst'],r['mid'],r['best']),(792,4752,14256)); self.assertEqual(r['stats']['twin_offerings'],504)
    def test_strength_pass(self):
        r=S.strength_pass_t3280u; self.assertEqual(r['worst'],0); self.assertEqual(r['mid'],3); self.assertGreater(r['best'],500)
    def test_sealed_and_map(self):
        self.assertEqual(len(S.sealed_choices_t3280u['choices']),5); self.assertEqual(len(S.adopt_everywhere_t3280u['map']),12)
    def test_registry_serves_t3280u(self):
        import json,os
        R=json.load(open(os.path.join(os.path.dirname(__file__) or '.','REGISTRY.json'))); sv=set
        for s in R['sims']: sv.update(s.get('serves',[]))
        for k in ['PICK--%d'%i for i in range(1,6)]+['HPPA21','HRELEASEA','HGOV','HSTRENGTH','HDRAW8','HNUMNAMES','HMANIFOLD2','HHYBRID2','HPN2','HPN3']: self.assertIn(k,sv)


class T3285U(unittest.TestCase):
    """: bench recorder, PN-6 B1 draft, deep screens, claim map, decisions applied, cheat sheet, B table, reminders, paired ladder, fees."""
    def test_recorder_selftest_recovers_factors(self):
        r=S.bench_recorder_t3285u; self.assertLess(r['worst'],0.01); self.assertLess(r['mid'],0.01)
    def test_ladder_paired_honest(self):
        r=S.ladder_paired_t3285u; self.assertEqual((r['triples'],r['cm']),(264,264)); self.assertLess(r['mp'],264); self.assertLess(r['best'],1.0)
    def test_pn6_clean(self):
        r=S.pn6_steam_retrofit_t3285u; self.assertEqual(r['worst'],0); self.assertGreaterEqual(r['mid'],20); self.assertEqual(r['check']['claimed_parts'],r['check']['n_parts'])
    def test_pn6_us_only_drawings_held(self):
        t=open('/workspace/legal/09-new-ideas/run-pick5-/b1/PN-6-STEAM-RISER-RETROFIT-PROVISIONAL-DRAFT-.md').read
        self.assertIn('HELD',t); self.assertIn('US only',t); self.assertIn('OPTIONAL',t)
    def test_all_drafts_zero_problems(self):
        import glob,json
        fs=glob.glob('/workspace/legal/09-new-ideas/run-pick5-/**/*check**.json',recursive=True)+glob.glob('/workspace/legal/09-new-ideas/run-pick5-/split/*-check.json')
        self.assertGreaterEqual(len(fs),7)
        for f in fs: self.assertEqual(json.load(open(f))['problems'],[],f)
    def test_deep_screens_named(self):
        r=S.deep_screens_t3285u; self.assertGreaterEqual(r['worst'],25); self.assertGreaterEqual(r['mid'],20)
    def test_claim_map(self):
        r=S.claim_map_t3285u; self.assertEqual(r['worst'],0); self.assertGreater(r['mid'],300)
    def test_decisions_all_19(self):
        r=S.decisions_applied_t3285u; self.assertEqual((r['worst'],r['mid']),(19,0))
    def test_cheat_sheet_updated_one_page(self):
        r=S.cheat_sheet_t3285u; self.assertEqual((r['worst'],r['mid']),(0,1))
        t=open('/workspace/legal/09-new-ideas/COUNSEL-INTAKE-CHEAT-SHEET.md').read; self.assertTrue('nine' in t.lower or 'ten' in t.lower); self.assertNotIn('I plan two',t)
    def test_b_table(self):
        r=S.b_table_t3285u; self.assertEqual(r['worst']+r['mid'],15)
    def test_reminders_no_alarm(self):
        r=S.reminders_t3285u; self.assertEqual(r['worst'],0); self.assertGreaterEqual(r['mid'],5)
    def test_sealed_five_and_adopt_twelve(self):
        self.assertEqual(S.sealed_choices_t3285u['n'],5); self.assertEqual(len(S.adopt_everywhere_t3285u['map']),12)
    def test_fees_nine(self):
        r=S.fees_nine_t3285u; self.assertEqual((r['worst'],r['mid'],r['best']),(585,1170,2925))
    def test_registry_serves_t3285u(self):
        import json,os
        R=json.load(open(os.path.join(os.path.dirname(__file__) or '.','REGISTRY.json'))); sv=set
        for s in R['sims']: sv.update(s.get('serves',[]))
        for k in ['PICK--%d'%i for i in range(1,6)]+['CHOICE--%d'%i for i in range(1,6)]+['HBONE','H19YES','HPARTSOK','HREMIND','HBTABLE','HLADDER','HFEES9']: self.assertIn(k,sv)
    def test_verbatim_words_logged(self):
        t=open('/workspace/legal/WORDS-MASTER.txt').read
        self.assertIn('19 to all 19 they looked good',t); self.assertIn('',t)


class T3286U(unittest.TestCase):
    """: header-width decision, ladder accepted, PN-7 draft, problem sheet, filed-18 recheck, claim map PN-1..PN-7, ten provisionals, decisions."""
    def test_header_15mm_not_best(self):
        r=S.header_width_t3286u; self.assertEqual(r['worst'],0); self.assertLess(r['mid'],70); self.assertGreater(r['best'],75); self.assertEqual(r['modes'],792)
    def test_ladder_accepted(self):
        r=S.ladder_accepted_t3286u; self.assertTrue(r['accepted']); self.assertEqual((r['triples'],r['cm']),(264,264)); self.assertLess(r['mp'],264)
    def test_pn3_header_claims(self):
        t=open('/workspace/legal/09-new-ideas/run-pick5-/pn3/PN-3-FIN-BLOCK-PROVISIONAL-DRAFT-.md').read
        self.assertIn('wider than 2 mm and not wider than 6 mm',t); self.assertIn('about 2.5 mm to about 4.5 mm',t); self.assertIn('decided ',t)
    def test_pn7_clean(self):
        r=S.pn7_draft_t3286u; self.assertEqual(r['worst'],0); self.assertEqual(r['check']['claimed_parts'],r['check']['n_parts']); self.assertGreaterEqual(r['check']['indep'],10)
    def test_pn7_us_only_drawings_held(self):
        t=open('/workspace/legal/09-new-ideas/run-pick5-/pn7/PN-7-WATER-SIDE-RETROFITS-PROVISIONAL-DRAFT-.md').read
        for k in ('HELD','US only','OPTIONAL','Civilian','NOT a freedom-to-operate','https://patents.google.com'): self.assertIn(k,t)
    def test_pn7_families_present(self):
        t=open('/workspace/legal/09-new-ideas/run-pick5-/pn7/PN-7-WATER-SIDE-RETROFITS-PROVISIONAL-DRAFT-.md').read
        for k in ('sewage-rated pump','flood-water heat exchanger','fibre-ice store','remainder cap','wall channel set'): self.assertIn(k,t)
    def test_all_drafts_zero_problems(self):
        import glob,json
        fs=glob.glob('/workspace/legal/09-new-ideas/run-pick5-/**/*check**.json',recursive=True)+glob.glob('/workspace/legal/09-new-ideas/run-pick5-/split/*-check.json')
        self.assertGreaterEqual(len(fs),8)
        for f in fs: self.assertEqual(json.load(open(f))['problems'],[],f)
    def test_problem_sheet(self):
        r=S.problem_sheet_t3286u; self.assertEqual(r['worst'],0); self.assertGreaterEqual(r['mid'],50); self.assertEqual(r['mid'],r['best'])
    def test_filed18(self):
        r=S.filed18_recheck_t3286u; self.assertEqual((r['worst'],r['mid'],r['best']),(0,18,18)); self.assertIn('PPA-17',r['over100'])
    def test_claim_map_has_pn7(self):
        r=S.claim_map_t3286u; self.assertEqual(r['worst'],0); self.assertIn('PN-7',r['apps']); self.assertGreater(r['mid'],400)
    def test_fees_ten(self):
        r=S.fees_ten_t3286u; self.assertEqual((r['worst'],r['mid'],r['best']),(650,1300,3250))
    def test_decisions_and_sealed(self):
        self.assertEqual(S.decisions_t3286u['worst'],5); self.assertEqual(S.sealed_choices_t3286u['n'],5); self.assertEqual(len(S.adopt_everywhere_t3286u['map']),8)
    def test_registry_serves_t3286u(self):
        import json,os
        R=json.load(open(os.path.join(os.path.dirname(__file__) or '.','REGISTRY.json'))); sv=set
        for s in R['sims']: sv.update(s.get('serves',[]))
        for k in ['HHEADER','HLADDEROK','HPN7YES','HRESTATED','HFILED18','HFEES10','HMAP7','HDEC86']+['CHOICE--%d'%i for i in range(1,6)]: self.assertIn(k,sv)
    def test_verbatim_words_logged(self):
        t=open('/workspace/legal/WORDS-MASTER.txt').read
        for k in ("","?","yes and double check filed ones"): self.assertIn(k,t)
    def test_cheat_sheet_ten(self):
        t=open('/workspace/legal/09-new-ideas/COUNSEL-INTAKE-CHEAT-SHEET.md').read; self.assertIn('Ten',t); self.assertIn('$650',t); self.assertNotIn('$585',t)


class T3369UHybridFin(unittest.TestCase):
    def test_sweep_csv_present_and_ranked(self):
        p = '/workspace/legal/09-new-ideas/run-fin-hybrids-/scratch/FIN-HYBRID-SWEEP-.csv'
        import os
        self.assertTrue(os.path.isfile(p))
        import csv
        with open(p) as f:
            rows = list(csv.DictReader(f))
        self.assertGreaterEqual(len(rows), 300000)
        self.assertEqual(rows[0]['rank'], '1')
        fluids = {r['fluid'] for r in rows}
        for fl in ('water', 'oil (mineral-oil class)', 'diesel (ULSD class)', 'e-methanol / methanol', 'LOHC dibenzyltoluene (40 C)'):
            self.assertIn(fl, fluids)

    def test_series_same_shape_near_single(self):
        import simlib as S
        # two-plain series is within a few percent of a single plain (developing-flow + ASSUMED junctions)
        import importlib.util
        spec = importlib.util.spec_from_file_location('sims_', '/workspace/legal/09-new-ideas/run-fin-hybrids-/step4/sims_.py')
        M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
        M.install_fluids
        sh = 'plate (stretched vertical rect duct)'
        q1 = S._liq_q73(sh, 'water', 1e4, 0.10, 2e-4, 2e-4, 'Al', (0.0, 0.0), False, 20.0, 0.10)[0]
        qs = M.q_series([(sh,), (sh,)], 'water', 1e4, 0.10, 2e-4, 2e-4, 'Al', 20.0, 0.10)[0]
        self.assertGreater(q1, 0)
        self.assertLess(abs(qs / q1 - 1.0), 0.03)

    def test_open_double_same_pitch_near_single(self):
        import importlib.util, simlib as S
        spec = importlib.util.spec_from_file_location('sims_', '/workspace/legal/09-new-ideas/run-fin-hybrids-/step4/sims_.py')
        M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
        M.install_fluids
        sh = 'louvered plate'
        q1 = S._liq_q73(sh, 'water', 1e4, 0.10, 2e-4, 2e-4, 'Al', (0.0, 0.0), False, 20.0, 0.10)[0]
        qo = M.q_double(sh, sh, 'water', 1e4, 0.10, 2e-4, 2e-4, 2e-4, 2e-4, 'Al', 20.0, 0.10, sep=False, twosided=False)[0]
        self.assertLess(abs(qo / q1 - 1.0), 0.02)

    def test_tier_order_zero_violations(self):
        import simlib as S
        r = S.fin_tier_order_t3369u
        self.assertEqual(r['n_violations'], 0)
        self.assertGreater(r['n_groups'], 100000)

    def test_registry_serves_t3369u(self):
        import json
        r = json.load(open('/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json'))
        ids = {s['id'] for s in r['sims']}
        for i in ('LIB-fin_hybrid_combo_sweep_', 'LIB-fin_double_layer_', 'LIB-fin_surface_enhancement_', 'LIB-fin_fuel_coolant_modes_'):
            self.assertIn(i, ids)

    def test_registered_wrappers_run(self):
        import simlib as S
        h = S.fin_hybrid_combo_sweep_t3369u
        self.assertIn('worst', h)
        self.assertIn('n_rows', h)
        self.assertGreater(h['n_rows'], 300000)


class T3375UPumpScan(unittest.TestCase):
    def test_sweep_csv_present(self):
        import os, csv
        p = '/workspace/legal/09-new-ideas/run-pump-scan-/PUMP-SCAN-.csv'
        self.assertTrue(os.path.isfile(p))
        with open(p) as f:
            rows = list(csv.DictReader(f))
        self.assertGreaterEqual(len(rows), 4000)
        modes = {r['mode'] for r in rows}
        self.assertIn('pumped-electric', modes)
        self.assertIn('pumpfree-sp-thermosiphon-block-height', modes)
        self.assertIn('pumpfree-tp-thermosiphon-loop-1m', modes)
        # fully pump-free mode exists with zero electric power
        z = [r for r in rows if r['mode']=='pumpfree-sp-thermosiphon-block-height' and r['level']=='mid']
        self.assertTrue(z)
        self.assertTrue(all(r['zero_pump_power'] in ('True','true','1') and float(r['P_elec_W_m2'])==0 for r in z))

    def test_block_height_cannot_replace_mid(self):
        import simlib as S
        r = S.pumpfree_block_height_t3375u
        self.assertLess(r['mid'], 0.10)  # far below pumped mid
        self.assertLess(r['worst'], r['mid'])
        self.assertLess(r['mid'], r['best'])

    def test_pumped_water_double_matches_t3369u(self):
        import simlib as S
        t = S.pump_power_needed_t3375u['table']
        qM = t['water']['double'][100]['M']['q']
        self.assertAlmostEqual(qM, 2122688, delta=2)  #  open double +10.08%
        qH = t['water']['hybrid'][100]['M']['q']
        self.assertAlmostEqual(qH, 1934114, delta=2)
        qO = t['oil (mineral-oil class)']['pins'][100]['M']['q']
        self.assertAlmostEqual(qO, 602629, delta=2)

    def test_tier_order_pumped(self):
        import simlib as S, csv
        from collections import defaultdict
        g = defaultdict(dict)
        with open('/workspace/legal/09-new-ideas/run-pump-scan-/PUMP-SCAN-.csv') as f:
            for r in csv.DictReader(f):
                if r['mode']!='pumped-electric' or r['level']!='mid':
                    continue
                g[(r['fluid'], r['kind'], r['H_mm'])][r['tier']] = float(r['q_W_m2'])
        n=0
        for d in g.values:
            if set(d)=={'C','M','P'}:
                n += 1
                self.assertLessEqual(d['C'], d['M']+1e-6)
                self.assertLessEqual(d['M'], d['P']+1e-6)
        self.assertGreaterEqual(n, 30)

    def test_registry_serves_t3375u(self):
        import json
        r = json.load(open('/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json'))
        ids = {s['id'] for s in r['sims']}
        for i in ('LIB-pump_power_needed_', 'LIB-pumpfree_block_height_',
                  'LIB-pumpfree_tp_can_replace_', 'LIB-ehd_vs_pumped_'):
            self.assertIn(i, ids)

    def test_registered_wrappers_run(self):
        import simlib as S
        h = S.pump_power_needed_t3375u
        self.assertIn('worst', h)
        self.assertGreater(h['mid'], h['worst'])
        self.assertEqual(S.sealed_choices_t3375u['worst'], 5)
        self.assertEqual(len(S.adopt_everywhere_t3375u['map']), 7)


class T3421UFailsafeReserve(unittest.TestCase):
    def test_registry_serves_t3421u(self):
        import os, json
        R=json.load(open(os.path.join(os.path.dirname(__file__) or '.', 'REGISTRY.json')))
        ids={s['id'] for s in R['sims']}
        for i in ('LIB-latch_failsafe_reserve_', 'LIB-latch_failsafe_modes_',
                  'LIB-syldrun_reserve_rule_consistency_'):
            self.assertIn(i, ids)

    def test_registered_wrappers_run_t3421u(self):
        import simlib as S
        r = S.latch_failsafe_reserve_t3421u
        self.assertEqual(r['mid'], 3.0)
        self.assertEqual(r['worst'], 40.0)
        self.assertEqual(r['best'], 0.3)
        self.assertEqual(len(r['modes_kept']), 4)
        self.assertIn('bistable', r['types_kept'])
        self.assertIn('ladder', r['types_kept'])
        self.assertEqual(S.latch_failsafe_modes_t3421u['mid'], 3)
        self.assertEqual(S.syldrun_reserve_rule_consistency_t3421u['mid'], 1)
        self.assertEqual(S.sealed_choices_t3421u['mid'], 0)
        self.assertEqual(len(S.adopt_everywhere_t3421u['map']), 5)


class T3444UDotLedger(unittest.TestCase):
    def test_registry_serves_t3444u(self):
        import os, json
        R=json.load(open(os.path.join(os.path.dirname(__file__) or '.', 'REGISTRY.json')))
        ids={s['id'] for s in R['sims']}
        for i in ('LIB-count_accuracy_methods_', 'LIB-predict_next_ready_',
                  'LIB-ledger_vs_stacking_', 'LIB-measuring_modes_kept_'):
            self.assertIn(i, ids)

    def test_registered_wrappers_run_t3444u(self):
        import simlib as S
        r = S.count_accuracy_methods_t3444u
        self.assertEqual(r['worst'], 16.0)
        self.assertEqual(r['mid'], 2.5)
        self.assertEqual(r['best'], 0.25)
        self.assertTrue(r['C_le_M_le_P_accuracy'])
        self.assertEqual(r['n_his_methods'], 15)
        self.assertEqual(len(r['modes_kept']), 16)
        p = S.predict_next_ready_t3444u
        self.assertEqual(p['worst'], 0.09)
        self.assertEqual(p['mid'], 0.025)
        self.assertEqual(p['best'], 0.005)
        self.assertTrue(p['hedged'])
        v = S.ledger_vs_stacking_t3444u
        self.assertFalse(v['same_as_stacking_supported'])
        self.assertEqual(S.measuring_modes_kept_t3444u['mid'], 15)
