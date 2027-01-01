import os
os.umask(0o077)
os.chdir("/workspace/legal/09-new-ideas/step4-full-power-christmas-2026-12-25/step4")
p = "sim_full_power_xmas.py"
s = open(p).read
block = r'''
# ---------------- V6 (-): Hexformer hardened grid ----------------
def hexformer_modular_transformer:
    """HHEXFORM25 (-): rolling-spare modular grid transformer built from
    reclaimed GOES steel + copper of retired 50-300 ton units, 6 or 9 snap-in hex
    pods in a non-magnetic 45Q carbonated concrete + braided hex-basalt shell.
    Cases worst / middle / best. All lead times, costs and loss shares are
    first-order assumptions; needs_measurement on real units."""
    out = {}
    cases = {
        "worst":  dict(new_lead_mo=48.0, swap_days=5.0, reman_wk=8.0, cost_saving=0.30, stray_share=0.05, stray_removed=0.50),
        "middle": dict(new_lead_mo=36.0, swap_days=3.0, reman_wk=6.0, cost_saving=0.40, stray_share=0.10, stray_removed=0.70),
        "best":   dict(new_lead_mo=24.0, swap_days=2.0, reman_wk=4.0, cost_saving=0.50, stray_share=0.15, stray_removed=0.90),
    }
    for case, c in cases.items:
        new_days = c["new_lead_mo"] * 30.44
        reman_days = c["reman_wk"] * 7.0
        out[case] = dict(
            new_custom_lead_time_months=c["new_lead_mo"],
            new_custom_lead_time_days=round(new_days, 0),
            rolling_spare_swap_days=c["swap_days"],
            regional_reman_days=reman_days,
            swap_speedup_vs_new_x=round(new_days / c["swap_days"], 1),
            reman_speedup_vs_new_x=round(new_days / reman_days, 1),
            unit_cost_saving_pct=round(c["cost_saving"] * 100.0, 1),
            stray_tank_loss_share_of_total_loss=c["stray_share"],
            stray_loss_removed_fraction=c["stray_removed"],
            total_loss_reduction_from_nonmagnetic_shell_pct=round(c["stray_share"] * c["stray_removed"] * 100.0, 2),
            n_minus_1_capacity_6_pods_pct=round(100.0 * 5 / 6, 1),
            n_minus_1_capacity_9_pods_pct=round(100.0 * 8 / 9, 1),
            goes_copper_reclaim_yield="needs_measurement",
            pod_parallel_load_sharing="needs_measurement",
            assumptions="lead times, cost saving and stray-loss shares are brief/model assumptions, not quotes",
        )
    return out

def dc_rod_spine_feed_door:
    """HDCROD25 (, -): central HV DC busbar rod spine for
    server-blade blind-mate pod swaps + underground #264 dead-front feed door.
    Beamed microwave/laser power kept for wildfire/remote/emergency hops only."""
    out = {}
    cases = {
        "worst":  dict(wired_loss=0.02, beam_loss=0.65, pods=6),
        "middle": dict(wired_loss=0.015, beam_loss=0.52, pods=6),
        "best":   dict(wired_loss=0.01, beam_loss=0.40, pods=9),
    }
    for case, c in cases.items:
        out[case] = dict(
            pod_count=c["pods"],
            pods_online_after_one_blind_mate_swap=c["pods"] - 1,
            capacity_online_during_single_pod_swap_pct=round(100.0 * (c["pods"] - 1) / c["pods"], 1),
            underground_wired_feed_loss_fraction=c["wired_loss"],
            open_air_beamed_power_loss_fraction=c["beam_loss"],
            beamed_minus_wired_loss_points=round((c["beam_loss"] - c["wired_loss"]) * 100.0, 1),
            beamed_power_role="wildfire/remote/emergency hops only",
            exposed_porcelain_bushings="removed; recycled as aggregate/fill",
            blind_mate_contact_resistance_and_hv_creepage="needs_measurement",
        )
    return out

def dual_wall_hex_jacket:
    """HDUALWALL25 (): inner hex wall holds live 69-500 kV windings in
    non-flammable ester dielectric; waste heat crosses the wall into an
    electrically isolated outer salt-thermal / ground-cooled / Al-S loop.
    Conductive salt water must never touch live windings."""
    sigma_ester = 1e-12      # S/m, natural ester dielectric (order of magnitude)
    sigma_salt = 5.0         # S/m, seawater-like salt mix (order of magnitude)
    out = {}
    cases = {
        "worst":  dict(kv=69.0, wall_mm=40.0, k_wall=1.0, dt_k=20.0),
        "middle": dict(kv=230.0, wall_mm=25.0, k_wall=1.4, dt_k=30.0),
        "best":   dict(kv=500.0, wall_mm=15.0, k_wall=2.0, dt_k=40.0),
    }
    for case, c in cases.items:
        q_w_m2 = c["k_wall"] * c["dt_k"] / (c["wall_mm"] / 1000.0)
        field_kv_mm = c["kv"] / c["wall_mm"]
        out[case] = dict(
            system_voltage_kv=c["kv"],
            wall_thickness_mm=c["wall_mm"],
            wall_conductivity_w_mk=c["k_wall"],
            wall_delta_t_k=c["dt_k"],
            heat_flux_across_wall_kw_m2=round(q_w_m2 / 1000.0, 2),
            inner_dielectric_conductivity_s_m=sigma_ester,
            outer_salt_mix_conductivity_s_m=sigma_salt,
            conductivity_ratio_salt_to_ester=sigma_salt / sigma_ester,
            salt_isolated_from_live_windings=True,
            inner_fluid="non-flammable natural ester / silicone dielectric",
            wall_average_field_if_wall_were_only_insulation_kv_mm=round(field_kv_mm, 2),
            wall_dielectric_strength_and_leak_integrity="needs_measurement",
            heat_transfer_and_salt_storage_capacity="needs_measurement",
            assumptions="conductivities are order-of-magnitude literature values; wall is a thermal path, HV insulation stays with the dielectric and solid insulation",
        )
    return out

def surge_overvoltage_recapture:
    """HSURGECAP25 (): fast MOV/spark-gap arresters clamp microsecond
    lightning to ground (not stored). Sustained overvoltage swells and switching
    spikes divert through the SiC bridge into #383 capacitor + Al-S buffer.
    Recapture strictly < 100%."""
    out = {}
    cases = {
        "worst":  dict(diverted=0.60, sic_eff=0.95, store_eff=0.90),
        "middle": dict(diverted=0.75, sic_eff=0.97, store_eff=0.93),
        "best":   dict(diverted=0.85, sic_eff=0.98, store_eff=0.95),
    }
    for case, c in cases.items:
        rec = c["diverted"] * c["sic_eff"] * c["store_eff"]
        out[case] = dict(
            swell_energy_diverted_fraction=c["diverted"],
            sic_bridge_efficiency=c["sic_eff"],
            buffer_store_efficiency=c["store_eff"],
            recapture_fraction_of_swell_energy=round(rec, 4),
            recapture_strictly_below_100pct=bool(rec < 1.0),
            lightning_microsecond_energy_stored_fraction=0.0,
            lightning_path="clamped to ground by MOV/spark-gap arrester",
            arrester_energy_rating_and_sic_surge_withstand="needs_measurement",
            assumptions="diverted fraction and efficiencies are model assumptions",
        )
    return out

def main:'''
if "def hexformer_modular_transformer" not in s:
    assert s.count("\ndef main:") == 1
    s = s.replace("\ndef main:", block, 1)
    old = "        v5_mobility_stack=dict("
    assert old in s
    s = s.replace(old, "        v6_hexformer_grid=dict(hexformer_modular_transformer=hexformer_modular_transformer, dc_rod_spine_feed_door=dc_rod_spine_feed_door, dual_wall_hex_jacket=dual_wall_hex_jacket, surge_overvoltage_recapture=surge_overvoltage_recapture),\n" + old, 1)
    open(p, "w").write(s)
os.chmod(p, 0o600)

t = "test_sim_full_power.py"
s = open(t).read
tests = '''
class TestV6HexformerGrid(unittest.TestCase):
    CASES = ("worst", "middle", "best")

    def test_29_hexformer_lead_time_cost_and_n_minus_1(self):
        h = S.hexformer_modular_transformer
        for c in self.CASES:
            x = h[c]
            self.assertGreaterEqual(x["new_custom_lead_time_months"], 24.0)
            self.assertLessEqual(x["new_custom_lead_time_months"], 48.0)
            self.assertGreaterEqual(x["rolling_spare_swap_days"], 2.0)
            self.assertLessEqual(x["rolling_spare_swap_days"], 5.0)
            self.assertGreaterEqual(x["regional_reman_days"], 28.0)
            self.assertLessEqual(x["regional_reman_days"], 56.0)
            self.assertLess(x["rolling_spare_swap_days"], x["regional_reman_days"])
            self.assertLess(x["regional_reman_days"], x["new_custom_lead_time_days"])
            self.assertGreaterEqual(x["unit_cost_saving_pct"], 30.0)
            self.assertLessEqual(x["unit_cost_saving_pct"], 50.0)
            self.assertGreater(x["total_loss_reduction_from_nonmagnetic_shell_pct"], 0.0)
            self.assertLess(x["total_loss_reduction_from_nonmagnetic_shell_pct"], 100.0 * x["stray_tank_loss_share_of_total_loss"] + 1e-9)
            self.assertAlmostEqual(x["n_minus_1_capacity_6_pods_pct"], 83.3, places=1)
            self.assertAlmostEqual(x["n_minus_1_capacity_9_pods_pct"], 88.9, places=1)
        self.assertLess(h["worst"]["unit_cost_saving_pct"], h["best"]["unit_cost_saving_pct"])

    def test_30_dc_rod_feed_door_and_beamed_loss(self):
        d = S.dc_rod_spine_feed_door
        for c in self.CASES:
            x = d[c]
            self.assertEqual(x["pods_online_after_one_blind_mate_swap"], x["pod_count"] - 1)
            self.assertGreater(x["open_air_beamed_power_loss_fraction"], x["underground_wired_feed_loss_fraction"])
            self.assertGreaterEqual(x["open_air_beamed_power_loss_fraction"], 0.40)
            self.assertLessEqual(x["open_air_beamed_power_loss_fraction"], 0.65)
            self.assertIn("emergency", x["beamed_power_role"])

    def test_31_dual_wall_dielectric_safety(self):
        w = S.dual_wall_hex_jacket
        for c in self.CASES:
            x = w[c]
            self.assertTrue(x["salt_isolated_from_live_windings"])
            self.assertLess(x["inner_dielectric_conductivity_s_m"], 1e-9)
            self.assertGreater(x["conductivity_ratio_salt_to_ester"], 1e9)
            self.assertGreater(x["heat_flux_across_wall_kw_m2"], 0.0)
            self.assertGreaterEqual(x["system_voltage_kv"], 69.0)
            self.assertLessEqual(x["system_voltage_kv"], 500.0)
            self.assertEqual(x["wall_dielectric_strength_and_leak_integrity"], "needs_measurement")

    def test_32_surge_recapture_below_100pct(self):
        g = S.surge_overvoltage_recapture
        for c in self.CASES:
            x = g[c]
            self.assertLess(x["recapture_fraction_of_swell_energy"], 1.0)
            self.assertTrue(x["recapture_strictly_below_100pct"])
            self.assertAlmostEqual(x["recapture_fraction_of_swell_energy"], x["swell_energy_diverted_fraction"] * x["sic_bridge_efficiency"] * x["buffer_store_efficiency"], places=4)
            self.assertEqual(x["lightning_microsecond_energy_stored_fraction"], 0.0)
        self.assertLess(g["worst"]["recapture_fraction_of_swell_energy"], g["best"]["recapture_fraction_of_swell_energy"])

if __name__ == "__main__":'''
if "TestV6HexformerGrid" not in s:
    assert s.count('\nif __name__ == "__main__":') == 1
    s = s.replace('\nif __name__ == "__main__":', "\n" + tests, 1)
    open(t, "w").write(s)
os.chmod(t, 0o600)

c = "run_full_power_combine.py"
s = open(c).read
if "HHEXFORM25" not in s:
    lines = s.split("\n")
    idx = [i for i, l in enumerate(lines) if l.strip.startswith('("HBASEBLEED25"')]
    assert len(idx) == 1
    add = [
        '    ("HHEXFORM25", "Hexformer rolling-spare modular grid transformer: tear down retired 50-300 ton substation transformers, reclaim scarce GOES electrical steel and pure copper into 6 or 9 standardized snap-in 3D hex-cluster coil pods inside a non-magnetic 45Q carbonated concrete and braided hex-basalt rebar shell with Cushion + Wall ballistic, Faraday EMP and optical air-gapped cyber armor, power grid energy (-, )", "the"),',
        '    ("HDCROD25", "Central HV DC busbar rod spine for server-blade blind-mate modular pod swaps plus underground #264 super-cable dead-front feed door replacing exposed porcelain bushings, beamed microwave laser power reserved for wildfire remote emergency hops, power grid conductor cable (, -)", "the"),',
        '    ("HDUALWALL25", "Dual-wall inner-dielectric outer-salt-thermal hex jacket isolating live 69-500 kV transformer windings in non-flammable insulating ester dielectric while transferring waste heat across the wall into an electrically isolated outer salt thermal storage, ground-cooled or Al-S backup power loop, thermal insulation power ()", "the"),',
        '    ("HSURGECAP25", "Substation surge and overvoltage recapture: fast MOV spark-gap arresters clamp microsecond lightning to ground while sustained grid overvoltage swells and switching spikes divert via solid-state SiC bridge into co-located #383 capacitor and Al-S battery buffer, strictly below 100 percent recapture, power grid energy storage ()", "the"),',
    ]
    lines[idx[0] + 1:idx[0] + 1] = add
    s = "\n".join(lines)
    open(c, "w").write(s)
os.chmod(c, 0o600)
print("patched")
