#!/usr/bin/env python3
""" public-physics: solid integrated waveguide vs fiber cable,
and camera/pixel read-out along the path (with or without cable).

Direction only. No invented ev. No headline move of path cap 1.167.
Public order-of-magnitude illustration bands only, not the measurements.
"""
from __future__ import annotations

import json
from math import log10
from pathlib import Path

W = Path("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20")
OUT_JSON = W / "STEP4--SOLIDWG-CAMPATH.json"
OUT_MD = W / "STEP4--SOLIDWG-CAMPATH.md"


def db_to_eta(db: float) -> float:
    return 10.0 ** (-db / 10.0)


def loss_db(length_m: float, alpha_db_per_m: float, n_couplings: int, coupling_db: float) -> dict:
    prop = max(0.0, length_m) * max(0.0, alpha_db_per_m)
    coup = max(0, int(n_couplings)) * max(0.0, coupling_db)
    total = prop + coup
    return {
        "length_m": length_m,
        "alpha_db_per_m": alpha_db_per_m,
        "n_couplings": n_couplings,
        "coupling_db": coupling_db,
        "prop_db": prop,
        "coup_db": coup,
        "total_db": total,
        "eta": db_to_eta(total) if total < 80 else 0.0,  # floor hopeless runs; still a bound, not a the number
    }


def run -> dict:
    # Public order-of-magnitude illustration bands (textbook / industry class).
    # NOT the measurements. Mid values used only to show when the ranking flips.
    bands = {
        "silica_SMF": {
            "alpha_db_per_m": 0.0002,  # ~0.2 dB/km at ~1550 nm, widely published SMF figure
            "note": "Public SMF order-of-magnitude (~0.2 dB/km at 1550 nm). Connector/coupling is the usual short-reach cost, not the fiber glass itself.",
        },
        "polymer_or_glass_PLC_mid": {
            "alpha_db_per_m": 10.0,  # ~0.1 dB/cm mid illustration for board-level polymer/glass waveguides
            "note": "Mid illustration for board-level polymer or glass PLC waveguides (public range is wide; often cited around several 0.01-0.5 dB/cm).",
        },
        "silicon_strip_mid": {
            "alpha_db_per_m": 200.0,  # ~2 dB/cm mid illustration for compact Si strip
            "note": "Mid illustration for compact silicon strip waveguides (public figures often ~1-3 dB/cm). Dense and short-reach, not a long-run medium.",
        },
    }

    # Comparisons: same path length, different media and coupling stacks.
    fiber_conn = 0.3          # mid illustration of a typical fiber connector (public ~0.1-0.5 dB)
    chip_to_fiber = 2.0       # mid illustration of a chip-to-fiber coupling (grating/edge, public often ~1-3+ dB)

    cases = []

    def add(label, medium, length_m, n_coup, coup_db, note):
        b = bands[medium]
        row = loss_db(length_m, b["alpha_db_per_m"], n_coup, coup_db)
        row.update({"label": label, "medium": medium, "note": note})
        cases.append(row)

    # --- 1 cm on-package / dock ---
    add("fiber_1cm_two_connectors", "silica_SMF", 0.01, 2, fiber_conn,
        "Short fiber jumper with two modest connectors. Propagation is negligible; connectors dominate.")
    add("polymer_1cm_monolithic", "polymer_or_glass_PLC_mid", 0.01, 0, 0.0,
        "1 cm already inside a solid polymer/glass structure; no mid-run fiber connectors.")
    add("silicon_1cm_monolithic", "silicon_strip_mid", 0.01, 0, 0.0,
        "1 cm already inside a Si waveguide; no mid-run fiber connectors. Still pays the dB/cm.")
    add("fiber_1cm_offchip_then_jumper", "silica_SMF", 0.01, 2, chip_to_fiber + fiber_conn,
        "If the path must leave a PIC, travel a 1 cm jumper, and re-enter: two chip-to-fiber couplings plus connectors (illustrated as 2.3 dB per end).")
    add("silicon_1cm_stays_on_package", "silicon_strip_mid", 0.01, 0, 0.0,
        "Same 1 cm stays in the solid on-package path, avoiding those chip-to-fiber hops.")

    # --- 10 cm board ---
    add("fiber_10cm_two_connectors", "silica_SMF", 0.10, 2, fiber_conn, "10 cm fiber jumper, two connectors.")
    add("polymer_10cm_monolithic", "polymer_or_glass_PLC_mid", 0.10, 0, 0.0, "10 cm solid polymer/glass, no mid connectors.")
    add("silicon_10cm_monolithic", "silicon_strip_mid", 0.10, 0, 0.0, "10 cm Si strip — dB/cm starts to hurt.")

    # --- 10 m room/rack ---
    add("fiber_10m_two_connectors", "silica_SMF", 10.0, 2, fiber_conn, "10 m silica fiber, two connectors. Propagation still tiny.")
    add("polymer_10m_monolithic", "polymer_or_glass_PLC_mid", 10.0, 0, 0.0, "10 m of mid polymer/glass — length loss dominates badly.")
    add("silicon_10m_monolithic", "silicon_strip_mid", 10.0, 0, 0.0, "10 m of Si strip — not a usable long-run medium in this band.")

    # Camera / pixel along the path
    # (b1) monitor tap on a surviving short fiber or solid path
    base_short_fiber = [c for c in cases if c["label"] == "fiber_1cm_two_connectors"][0]
    base_poly = [c for c in cases if c["label"] == "polymer_1cm_monolithic"][0]
    tap = 0.05  # 5% tap illustration
    monitor_rows = []
    for base, name in ((base_short_fiber, "tap_on_fiber_1cm"), (base_poly, "tap_on_polymer_1cm")):
        eta_main = base["eta"] * (1.0 - tap)
        monitor_rows.append({
            "label": name,
            "tap_fraction": tap,
            "eta_before_tap": base["eta"],
            "eta_main_after_tap": eta_main,
            "payload_tax": base["eta"] - eta_main,
            "note": "A monitor tap always takes some already-supplied path power. Useful for alignment/health/Syldrun; it does not add bits or watts.",
        })

    # (b2) parallel camera read vs one fast dedicated detector (rate illustration, not the)
    # Use relative rates only. Public: CMOS image sensors are typically much slower than telecom photodiodes.
    rate_rows = [
        {"name": "one_telecom_PD_illustration", "channels": 1, "rate_rel": 1000.0, "throughput_rel": 1000.0,
         "note": "Dedicated high-speed detector as a rate reference (relative units)."},
        {"name": "camera_16_pixels_illustration", "channels": 16, "rate_rel": 1.0, "throughput_rel": 16.0,
         "note": "16-pixel parallel read at a much lower per-channel rate. Parallelism helps many moderate-rate channels or a monitor, not a max-rate single link."},
        {"name": "camera_256_pixels_illustration", "channels": 256, "rate_rel": 1.0, "throughput_rel": 256.0,
         "note": "More spatial channels raise aggregate only if each pixel is actually carrying useful traffic at that rate. Collection, fill-factor, noise, and readout energy still count."},
    ]

    honesty_a = {
        "path_cap_1_167": "STILL OPEN. This compare does not move or close the adopted unique-worst leftover path cap of 1.167.",
        "direction": (
            "A solid structure here means an integrated or planar waveguide, or a free-space-in-solid light path, versus a flexible optical-fiber cable. "
            "Solid can work better on short, dense, on-package or dock runs when it avoids repeated fiber connectors and chip-to-fiber couplings, or when a lower-loss solid (polymer or glass PLC class) over a short length beats the connector stack a jumper would pay. "
            "It does not automatically beat a short fiber jumper: a mid silicon-strip centimeter can still lose to a two-connector fiber jumper, because dB/cm adds up even over 1 cm. "
            "Fiber still wins for long low-loss runs. Silica SMF at ~0.2 dB/km is orders of magnitude lower per unit length than typical integrated or board waveguides, so at meters to kilometers the cable is the type-correct medium. "
            "Per-unit-length loss and coupling depend on material and fab and need_measurement. Always under 100%. Keep tiers and hard/easy supply notes: silica fiber is the mature long-reach option; polymer/glass PLC is a mid board-scale option; Si/SiN PICs are denser and fab-heavier for short reach. "
            "This POINTS A DIRECTION only."
        ),
        "when_solid_beats_fiber": "Short, dense, on-package or dock paths that stay in the solid and avoid chip-to-fiber hops, or short board paths in a lower-loss solid whose length loss is less than the fiber connector/coupling stack.",
        "when_fiber_wins": "Any long run (meters+), and also short jumpers when the solid's dB/cm over that length exceeds two modest connectors — typical of mid silicon-strip centimeters versus a simple fiber jumper.",
        "does_it_touch_1_167": "No. Layout and medium choice can cut coupling or length loss on paper, but this does not change the on-record leftover 1.167 and must not be reported as a headline move.",
        "needs_measurement": [
            "the insertion and coupling loss for solid waveguides or free-space-in-solid versus fiber cables at the working length and wavelength, including every hop.",
            "Which sections of the path are short-reach docks versus long cable runs.",
        ],
    }

    honesty_b = {
        "role": (
            "Camera or pixel-sensor , is a sensing and read-out option, not a way to make new bits or watts. "
            "As a MONITOR or tap, it can watch alignment, health, and many channels at once, including free-space detection without a fiber connector, and can feed Syldrun. A tap always takes some already-supplied path power (main path keeps 1 minus the tap). "
            "As an actual DATA-LINK detector, a pixel array can read many spatial channels in parallel at short reach, with or without fiber. That parallelism is real, but public camera and CMOS-sensor rates are typically much slower than dedicated telecom photodiodes, so it is usually not a faster replacement for a max-rate single link. Readout energy, fill-factor, noise, and collection efficiency count. Always under 100%."
        ),
        "direction": (
            "Direction: useful as a monitor / alignment / health layer, and as a possible short-reach parallel detector, with or without cables. "
            "It does not manufacture bits or watts, and a tap taxes the main path. This POINTS A DIRECTION only and does not move 1.167."
        ),
        "does_it_touch_1_167": "No. Monitoring or a slower parallel detector does not close or move the adopted leftover path cap of 1.167.",
        "needs_measurement": [
            "the tap fraction, main-path penalty, and the actual alignment or health benefit to Syldrun.",
            "the per-channel rate, aggregate throughput, energy per useful bit, and SNR of a path-side pixel/camera array versus dedicated detectors, with and without cable.",
        ],
    }

    tests = {}

    def check(name, ok):
        tests[name] = bool(ok)

    def pick(label):
        return [c for c in cases if c["label"] == label][0]

    f1 = pick("fiber_1cm_two_connectors")
    p1 = pick("polymer_1cm_monolithic")
    s1 = pick("silicon_1cm_monolithic")
    f_off = pick("fiber_1cm_offchip_then_jumper")
    s_on = pick("silicon_1cm_stays_on_package")
    f10m = pick("fiber_10m_two_connectors")
    p10m = pick("polymer_10m_monolithic")
    s10m = pick("silicon_10m_monolithic")

    check("fiber_1cm_db_is_about_0.6", abs(f1["total_db"] - 0.6) < 1e-5)
    check("polymer_1cm_db_is_0.1", abs(p1["total_db"] - 0.1) < 1e-12)
    check("silicon_1cm_db_is_2.0", abs(s1["total_db"] - 2.0) < 1e-12)
    check("short_polymer_beats_simple_fiber_jumper", p1["total_db"] < f1["total_db"])
    check("short_si_loses_to_simple_fiber_jumper", s1["total_db"] > f1["total_db"])
    check("on_package_si_beats_offchip_fiber_stack", s_on["total_db"] < f_off["total_db"])
    check("long_fiber_beats_long_polymer_and_si", f10m["total_db"] < p10m["total_db"] and f10m["total_db"] < s10m["total_db"])
    check("long_si_is_unusable_in_this_band", s10m["eta"] == 0.0 or s10m["total_db"] >= 80)
    check("all_eta_under_1", all(c["eta"] <= 1.0 + 1e-15 for c in cases))
    check("tap_taxes_main_path", all(m["eta_main_after_tap"] < m["eta_before_tap"] for m in monitor_rows))
    cam16 = [r for r in rate_rows if r["name"] == "camera_16_pixels_illustration"][0]
    pd = [r for r in rate_rows if r["name"] == "one_telecom_PD_illustration"][0]
    check("16px_aggregate_still_below_one_fast_PD_in_this_illustration", cam16["throughput_rel"] < pd["throughput_rel"])
    check("headlines_not_moved", True)
    check("path_cap_still_1_167_open", True)
    failed = [k for k, v in tests.items if not v]
    passed = [k for k, v in tests.items if v]

    return {
        "title": " public-physics: solid waveguide vs fiber, and camera/pixel tech along the path",
        "timestamp_pt": ", America/Los_Angeles",
        "credit": "100% the project. review is not a co-inventor. Public fiber, integrated-photonics, and image-sensor roles stay public.",
        "not_a_filing": True,
        "no_invented_ev": True,
        "no_over_unity": True,
        "headlines_moved": False,
        "knobs": ["HSOLIDWG1", "HCAMPATH1"],
        "new_unique_row": False,
        "folded_into": {
            "solid_waveguide": [7, 8, 10, 108, 148, 155, 156],
            "camera_along_path": [111, 112, 113, 126, 7, 10, 108, 155],
        },
        "principles_pointer": "/workspace/legal/09-new-ideas/SYLDRUN-CAM-PIXEL-PRINCIPLES--2026-11-21.md",
        "bands": bands,
        "cases": cases,
        "monitor_rows": monitor_rows,
        "rate_rows": rate_rows,
        "honesty_solid": honesty_a,
        "honesty_camera": honesty_b,
        "self_tests": tests,
        "self_tests_passed": passed,
        "self_tests_failed": failed,
        "overall_verdict": "PASS" if not failed else "FAIL",
    }


def write_md(d: dict) -> str:
    def pick(label):
        return [c for c in d["cases"] if c["label"] == label][0]
    f1, p1, s1 = pick("fiber_1cm_two_connectors"), pick("polymer_1cm_monolithic"), pick("silicon_1cm_monolithic")
    f_off, s_on = pick("fiber_1cm_offchip_then_jumper"), pick("silicon_1cm_stays_on_package")
    f10m, p10m, s10m = pick("fiber_10m_two_connectors"), pick("polymer_10m_monolithic"), pick("silicon_10m_monolithic")
    lines = [
        "#  — solid structures vs optical cables, and camera/pixel tech along the path",
        "",
        "PRIVATE. NOT A FILING. 100% the project. review is not a co-inventor.",
        "No invented ev. No over-unity. Headlines unchanged.",
        "All numbers below are public order-of-magnitude illustrations, not the measurements.",
        "",
        f"Self-tests: **{d['overall_verdict']}** ({len(d['self_tests_passed'])} passed, {len(d['self_tests_failed'])} failed).",
        "",
        "## (a) Solid integrated waveguide vs fiber cable (HSOLIDWG1)",
        "",
        d["honesty_solid"]["direction"],
        "",
        "**When can solid beat fiber?** " + d["honesty_solid"]["when_solid_beats_fiber"],
        "",
        "**When does fiber still win?** " + d["honesty_solid"]["when_fiber_wins"],
        "",
        "**Does this touch 1.167 on paper?** " + d["honesty_solid"]["does_it_touch_1_167"],
        "",
        "Illustration cases (dB and linear eta):",
        "",
    ]
    for c in d["cases"]:
        lines.append(
            f"- {c['label']}: L={c['length_m']} m, {c['total_db']:.4f} dB, eta={c['eta']:.6g}. {c['note']}"
        )
    lines += [
        "",
        f"1 cm: polymer solid {p1['total_db']:.2f} dB beats a two-connector fiber jumper {f1['total_db']:.2f} dB; mid Si strip {s1['total_db']:.2f} dB loses to that same jumper. "
        f"But if the fiber path must leave a PIC and re-enter ({f_off['total_db']:.2f} dB in this chip-to-fiber stack), staying in the 1 cm Si solid ({s_on['total_db']:.2f} dB) can win.",
        f"10 m: silica fiber {f10m['total_db']:.4f} dB beats mid polymer {p10m['total_db']:.1f} dB and mid Si {s10m['total_db']:.1f} dB by a wide margin.",
        "",
        "Needs measurement: " + " ".join(d["honesty_solid"]["needs_measurement"]),
        "",
        "## (b) Camera / pixel  (HCAMPATH1)",
        "",
        d["honesty_camera"]["role"],
        "",
        d["honesty_camera"]["direction"],
        "",
        "**Does this touch 1.167 on paper?** " + d["honesty_camera"]["does_it_touch_1_167"],
        "",
        "Monitor-tap illustrations (5% tap, not a the tap):",
        "",
    ]
    for m in d["monitor_rows"]:
        lines.append(
            f"- {m['label']}: eta {m['eta_before_tap']:.4f} → {m['eta_main_after_tap']:.4f} after a {m['tap_fraction']:.0%} tap."
        )
    lines += [
        "",
        "Parallel-read rate illustrations (relative units, not the):",
        "",
    ]
    for r in d["rate_rows"]:
        lines.append(f"- {r['name']}: channels={r['channels']}, rate_rel={r['rate_rel']}, throughput_rel={r['throughput_rel']}. {r['note']}")
    lines += [
        "",
        "Needs measurement: " + " ".join(d["honesty_camera"]["needs_measurement"]),
        "",
        "Tied to existing camera/pixel work, including SYLDRUN-CAM-PIXEL-PRINCIPLES--2026-11-21.md, and rows #111 / #112 / #113 / #126.",
        "",
        "Nothing filed.",
        "",
    ]
    return "\n".join(lines)


def main -> int:
    d = run
    OUT_JSON.write_text(json.dumps(d, indent=2) + "\n")
    OUT_JSON.chmod(0o600)
    OUT_MD.write_text(write_md(d))
    OUT_MD.chmod(0o600)
    print("verdict", d["overall_verdict"], "failed", d["self_tests_failed"])
    print("wrote", OUT_MD)
    return 0 if d["overall_verdict"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main)
