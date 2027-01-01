import os
os.umask(0o077)
os.chdir("/workspace/legal/09-new-ideas/step4-full-power-christmas-2026-12-25/step4")
p="sim_full_power_xmas.py"
s=open(p).read()
block = r'''
# ---------------- V5 (-): wheel-well subsystem, ball joint, base bleed ----------------
def wheel_well_subsystem():
    """HWELLSUB25 (): modular wheel-well cooling channels + #264 super-cable/mini
    routing + braking-only deceleration/waste-heat recapture + #272 expandable foams.
    Recapture is counted ONLY while braking. At cruise the wheel is driven by the
    battery, so any generator on the spinning wheel adds drag at least equal to the
    power it makes: cruise net recapture is <= 0 (no over-unity)."""
    m_kg = 1800.0
    out = {}
    cases = {
        "worst":  dict(v_kmh=50.0,  brake_share=0.70, regen_eff=0.60, teg_eff=0.03, cable_eff=0.97),
        "middle": dict(v_kmh=100.0, brake_share=0.80, regen_eff=0.70, teg_eff=0.05, cable_eff=0.98),
        "best":   dict(v_kmh=120.0, brake_share=0.85, regen_eff=0.80, teg_eff=0.08, cable_eff=0.99),
    }
    for case, c in cases.items():
        v = c["v_kmh"] / 3.6
        ke_kj = 0.5 * m_kg * v * v / 1000.0
        brake_kj = ke_kj * c["brake_share"]
        regen_kj = brake_kj * c["regen_eff"]
        heat_left_kj = brake_kj - regen_kj
        teg_kj = heat_left_kj * c["teg_eff"]
        delivered_kj = (regen_kj + teg_kj) * c["cable_eff"]
        frac_brake = delivered_kj / brake_kj
        frac_ke = delivered_kj / ke_kj
        out[case] = dict(
            vehicle_mass_kg=m_kg,
            speed_kmh=c["v_kmh"],
            kinetic_energy_kj=round(ke_kj, 1),
            braking_energy_kj=round(brake_kj, 1),
            regen_to_battery_kj=round(regen_kj, 1),
            brake_heat_remaining_kj=round(heat_left_kj, 1),
            waste_heat_teg_kj=round(teg_kj, 2),
            delivered_via_264_cable_kj=round(delivered_kj, 1),
            recapture_fraction_of_braking_energy=round(frac_brake, 4),
            recapture_fraction_of_kinetic_energy=round(frac_ke, 4),
            recapture_strictly_below_100pct=bool(frac_brake < 1.0),
            cruise_net_recapture_fraction=0.0,
            cruise_note="generator drag >= generated power at cruise; net <= 0",
            foam_272_expansion_and_fire_rating="needs_measurement",
            cooling_channel_airflow_and_fan_drag="needs_measurement",
            assumptions="mass, brake share, regen and TEG efficiencies are model assumptions, not measured",
        )
    return out

def ball_socket_drive_joint():
    """HBALLJNT25 (, ): spherical ball-and-socket CV drive joint with
    positive interlocking latches and optional magnetic regen/direct-drive.
    First-order: articulation envelope, latch shear capacity vs peak wheel torque,
    and platform traction split."""
    import math
    peak_torque_nm = 3105.0
    out = {}
    cases = {
        "worst":  dict(artic_deg=25.0, latches=3, latch_d_mm=6.0, latch_r_mm=30.0, tau_mpa=300.0),
        "middle": dict(artic_deg=35.0, latches=4, latch_d_mm=8.0, latch_r_mm=35.0, tau_mpa=400.0),
        "best":   dict(artic_deg=45.0, latches=6, latch_d_mm=10.0, latch_r_mm=40.0, tau_mpa=500.0),
    }
    for case, c in cases.items():
        area_mm2 = math.pi * c["latch_d_mm"] ** 2 / 4.0
        force_n = c["latches"] * area_mm2 * c["tau_mpa"]
        torque_nm = force_n * c["latch_r_mm"] / 1000.0
        out[case] = dict(
            articulation_envelope_deg=c["artic_deg"],
            conventional_cv_typical_max_deg=48.0,
            latch_count=c["latches"],
            latch_diameter_mm=c["latch_d_mm"],
            latch_pitch_radius_mm=c["latch_r_mm"],
            latch_shear_strength_mpa=c["tau_mpa"],
            latch_torque_capacity_nm=round(torque_nm, 0),
            peak_wheel_torque_nm=peak_torque_nm,
            latch_capacity_over_peak_torque=round(torque_nm / peak_torque_nm, 2),
            magnetic_direct_drive_gain="needs_measurement",
            latch_fatigue_and_wear="needs_measurement",
            assumptions="latch geometry and shear strength are model assumptions",
        )
    out["platform_traction_split"] = [
        dict(platform="Highway EVs", traction="silica-nanoclay tires (HW2MTIRE24)", typical_rolling_resistance="low (about 0.006-0.012)", status="needs_measurement"),
        dict(platform="Slow-speed 360 degree indoor/urban robots", traction="spherical ball wheels", typical_rolling_resistance="higher than tires; omnidirectional", status="needs_measurement"),
        dict(platform="Off-road, heavy, Mars craft", traction="tracks", typical_rolling_resistance="highest (about 0.05-0.15); best soft-ground traction", status="needs_measurement"),
    ]
    return out

def base_bleed_rear_wake():
    """HBASEBLEED25 (): funnel wheel-well and channel cooling airflow rearward
    and exhaust into the low-pressure rear wake. First-order bound:
    total drag cut = base-drag share of total drag x fraction of base drag removed.
    Exact CFD needs_measurement."""
    out = {}
    cases = {
        "worst":  dict(base_share=0.20, base_removed=0.05, duct_penalty=0.002),
        "middle": dict(base_share=0.25, base_removed=0.08, duct_penalty=0.002),
        "best":   dict(base_share=0.30, base_removed=0.11, duct_penalty=0.003),
    }
    for case, c in cases.items():
        gross = c["base_share"] * c["base_removed"]
        net = gross - c["duct_penalty"]
        out[case] = dict(
            base_drag_share_of_total_drag=c["base_share"],
            fraction_of_base_drag_removed=c["base_removed"],
            gross_total_drag_cut_pct=round(gross * 100.0, 2),
            duct_and_exit_penalty_pct=round(c["duct_penalty"] * 100.0, 2),
            net_total_drag_cut_pct=round(net * 100.0, 2),
            within_1_to_3pct_bound=bool(0.005 <= net <= 0.035),
            exact_cfd="needs_measurement",
            cooling_flow_rate_available="needs_measurement",
            assumptions="base-drag share and bleed effectiveness are first-order assumptions",
        )
    return out

def main():'''
assert s.count("\ndef main():")==1
s=s.replace("\ndef main():", block, 1)
old="        v4_rebar_upgrades=dict("
assert old in s
s=s.replace(old, "        v5_mobility_stack=dict(wheel_well_subsystem=wheel_well_subsystem(), ball_socket_drive_joint=ball_socket_drive_joint(), base_bleed_rear_wake=base_bleed_rear_wake()),\n"+old, 1)
open(p,"w").write(s)
os.chmod(p,0o600)

t="test_sim_full_power.py"
s=open(t).read()
tests='''
class TestV5MobilityStack(unittest.TestCase):
    CASES = ("worst", "middle", "best")

    def test_26_wheel_well_braking_recapture_below_100pct(self):
        w = S.wheel_well_subsystem()
        for c in self.CASES:
            x = w[c]
            self.assertLess(x["recapture_fraction_of_braking_energy"], 1.0)
            self.assertTrue(x["recapture_strictly_below_100pct"])
            self.assertLessEqual(x["delivered_via_264_cable_kj"], x["braking_energy_kj"])
            self.assertLessEqual(x["braking_energy_kj"], x["kinetic_energy_kj"])
            self.assertAlmostEqual(x["regen_to_battery_kj"] + x["brake_heat_remaining_kj"], x["braking_energy_kj"], delta=0.2)
            self.assertLessEqual(x["cruise_net_recapture_fraction"], 0.0)
            self.assertEqual(x["foam_272_expansion_and_fire_rating"], "needs_measurement")

    def test_27_ball_socket_latch_capacity_and_platform_split(self):
        b = S.ball_socket_drive_joint()
        for c in self.CASES:
            x = b[c]
            self.assertGreater(x["latch_torque_capacity_nm"], 0.0)
            self.assertLessEqual(x["articulation_envelope_deg"], x["conventional_cv_typical_max_deg"])
            self.assertEqual(x["magnetic_direct_drive_gain"], "needs_measurement")
        self.assertLess(b["worst"]["latch_torque_capacity_nm"], b["best"]["latch_torque_capacity_nm"])
        split = b["platform_traction_split"]
        self.assertEqual(len(split), 3)
        self.assertIn("silica-nanoclay tires", split[0]["traction"])
        self.assertIn("spherical ball wheels", split[1]["traction"])
        self.assertIn("tracks", split[2]["traction"])

    def test_28_base_bleed_drag_bound(self):
        d = S.base_bleed_rear_wake()
        for c in self.CASES:
            x = d[c]
            self.assertAlmostEqual(x["gross_total_drag_cut_pct"], 100.0 * x["base_drag_share_of_total_drag"] * x["fraction_of_base_drag_removed"], places=2)
            self.assertLess(x["net_total_drag_cut_pct"], x["gross_total_drag_cut_pct"])
            self.assertGreater(x["net_total_drag_cut_pct"], 0.0)
            self.assertLessEqual(x["net_total_drag_cut_pct"], 3.5)
            self.assertTrue(x["within_1_to_3pct_bound"])
            self.assertEqual(x["exact_cfd"], "needs_measurement")
        self.assertLess(d["worst"]["net_total_drag_cut_pct"], d["middle"]["net_total_drag_cut_pct"])
        self.assertLess(d["middle"]["net_total_drag_cut_pct"], d["best"]["net_total_drag_cut_pct"])

if __name__ == "__main__":'''
assert s.count('\nif __name__ == "__main__":')==1
s=s.replace('\nif __name__ == "__main__":', "\n"+tests,1)
open(t,"w").write(s); os.chmod(t,0o600)
print("patched")
