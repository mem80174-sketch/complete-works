#!/usr/bin/env python3
""": apply materials redesign () and stretch/expand/breathe/tighten
() to ALL invention rows, directly and conceptually.

Honesty: no invented per-row TB/s, e_st, kappa, or catch-rate. Scored ev
headlines do not automatically move. Unknown residuals are needs_sim.
Secret recipes and nuclear details stay private. The open-problem
self-healing heat-shield is not the.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

HERE = Path(__file__).resolve.parent
INV = Path("/workspace/legal/INVENTIONS-MASTER.md")
OUT_JSON = HERE / "STEP4-MATERIALS-ALLROWS-.json"
OUT_MD = HERE / "STEP4-MATERIALS-ALLROWS-.md"

# Honest common score lines (not invented amounts).
SCORE = {
    "hw": {
        "worst": "0 or worse if actuation energy, leak, fatigue, or a conductivity tradeoff dominates; needs_sim",
        "mid": "possible local help on heat, seal, compliance, or insulation; amount needs_sim; no invented TB/s or e_st",
        "best": "needs_sim only after a real measurement shows a net gain after costs; not a close of Card 1 or Card 2 leftovers",
        "scored_ev": "none in the adopted model (HMATRE1 / HMATSTR1 / HMATALL1 stay needs_sim / inert on ev)",
    },
    "ctrl": {
        "worst": "0 scored change; a tighter or looser rule can also raise false alarms or miss events; needs_sim",
        "mid": "conceptual: rules or paths that loosen, tighten, breathe, or expand under load may help utilization or detection tradeoffs; amount needs_sim",
        "best": "needs_sim; not an invented catch-rate or ev close",
        "scored_ev": "none in the adopted model",
    },
    "none": {
        "worst": "no device or scored gain",
        "mid": "no device or scored gain",
        "best": "no device or scored gain",
        "scored_ev": "none (name, process, or non-device row)",
    },
    "private": {
        "worst": "private only; no open number",
        "mid": "private only; conceptual apply in the private catalog; no open number",
        "best": "private only; no open number",
        "scored_ev": "none in open headlines (nuclear / secret recipes stay private)",
    },
    "self": {
        "worst": "the rule itself does not invent a gain",
        "mid": "the rule is the apply-all / redesign instruction",
        "best": "gains, if any, show up on other rows after measurement; needs_sim",
        "scored_ev": "none (standing rule / this-run rows)",
    },
}


def _titles -> dict[int, str]:
    text = INV.read_text
    rows = {}
    for line in text.splitlines:
        m = re.match(r"^\| (\d+) \| ", line)
        if not m:
            continue
        n = int(m.group(1))
        if n in rows:
            continue
        cols = [c.strip for c in line.strip.strip("|").split("|")]
        rows[n] = cols[1] if len(cols) > 1 else ""
    return rows


# Row sets. First-occurrence table 1–124.
PPA = {1, 2, 3, 4, 5}
COOL_PATH_STORE = {
    6, 8, 9, 10, 11, 12, 13, 16, 17, 18, 22, 23, 26, 27, 34,
    46, 47, 48, 50, 51, 52, 55, 56, 57, 59, 60, 72, 76, 77, 78,
    81, 82, 85, 86, 92, 93, 94, 95, 96, 97, 98, 99, 101, 102,
    103, 104, 105, 106, 108, 110, 114, 115, 116, 117,
}
MATERIALS_FAMILY = {14, 28, 29, 30, 31, 35, 49, 122, 123}
OPTICAL_PRISM = {7, 46, 48, 57, 60, 77, 78, 81, 82, 96, 97, 112, 113, 114}
CPU_GPU_RACKS_QUBITS = {3, 12, 36, 37, 72}
ROCKET_NOZZLE = {58}
SYL_SW = {40, 42, 87, 91, 107, 109, 121}
SYL_NAME = {41}
NUCLEAR = {43}
BUSINESS = {44}
NAMES = {45}
PROCESS = {88, 89, 90, 120}
TRIGGERS_TIMING = {61, 62, 63, 64, 66, 67, 68, 69, 70, 71, 73}
PARTIAL_HW = {15, 19, 20, 21, 24, 25, 32, 33, 38, 39, 54, 65, 74, 75, 79, 80, 83, 84, 100, 111, 118, 119}
SELF_RULE = {124}

# Conceptual always-on for almost everything except pure names.
NO_CONCEPTUAL = NAMES | SYL_NAME


def classify(n: int, title: str) -> dict:
    placements = []
    direct = "no"
    conceptual = "yes"
    score_key = "hw"
    kind = "hardware"
    note = ""

    if n == 126:
        direct = "yes"
        conceptual = "yes"
        score_key = "hw"
        kind = "optical_store_redesign"
        placements = ["store body", "optical paths", "pinholes / walls / webs / veins / trees / tubes", "fill medium", "shell"]
        note = "Direct materials and optional pinhole structures, empty or filled. Conceptual: a store that is addressed like a camera or prism, with paths that can breathe. Light does not sit still; hold or recirculation cost counts. A alone is not a complete store without a hold. Residuals needs_sim. Not a double-count of #7 / HCAM1 / HPIXEL1 / HPXSC1."
    elif n == 125:
        direct = "partial"
        conceptual = "yes"
        score_key = "ctrl"
        kind = "idle_on_backfill"
        placements = ["idle units", "clock tree", "Syldrun control", "heat budget"]
        note = "Direct only in the sense that leave-on vs gate-off is a hardware power state. Conceptual: use leftover capacity for other useful tasks (Syldrun backfill). Idle-on power is leakage plus clock-tree heat, not stored energy. Needs_sim. Not a materials-property row, but  still applies conceptually."
    elif n in NUCLEAR:
        direct = "no_open"  # private only
        conceptual = "private_only"
        score_key = "private"
        kind = "nuclear_private"
        placements = ["private catalog only"]
        note = "Conceptual apply only in the private nuclear catalog. No open number, no open recipe, no ev headline."
    elif n in NAMES or n in SYL_NAME:
        conceptual = "no"
        score_key = "none"
        kind = "name_only"
        note = "A name itself does not take a material or a design method. No device or scored gain."
    elif n in PROCESS:
        direct = "no"
        conceptual = "yes_process"
        score_key = "none"
        kind = "process"
        note = "Inventorship or ingest process. A tighten/loosen metaphor does not change a device metric. No ev gain."
    elif n in BUSINESS:
        direct = "no"
        conceptual = "yes"
        score_key = "ctrl"
        kind = "commercial_tiers"
        note = "Tiers can loosen or tighten as a commercial/design method. No ev or catch-rate number."
    elif n in SELF_RULE or n in {122, 123}:
        direct = "self"
        conceptual = "self"
        score_key = "self"
        kind = "this_run_row"
        placements = ["all placements via the apply-all rule"]
        if n == 122:
            note = "This is the redesign sweep itself. Public graded/tunable practice is PMATRE1. Reserved recipes private."
        elif n == 123:
            note = "This is the stretch/expand/breathe/tighten sweep itself. Not HSTRETCH1 (heat-thin). Public stretch practice is PSTLMAT1."
        else:
            note = "Standing apply-all rule. Gains, if any, are scored on the target rows after measurement, not here."
    elif n in SYL_SW:
        direct = "partial" if n in {107, 121} else "no"
        conceptual = "yes"
        score_key = "ctrl"
        kind = "syldrun_software"
        placements = ["rules", "control layer", "hardware it sits in"] if n in {107, 121} else ["rules", "filters", "observers", "brains"]
        note = "Conceptual: Syldrun rules that loosen or tighten, or breathe under load. #107 and #121 also sit in hardware, so path/store/cooling materials can apply around the controller. Catch-rate and overhead residuals are needs_sim. No invented CUDA, catch-rate, or e_st cut. Adaptive on/off (HADAPT1) is already the combo on #121."
    elif n in TRIGGERS_TIMING:
        direct = "no"
        conceptual = "yes"
        score_key = "ctrl"
        kind = "timing_policy"
        placements = ["control rules", "trigger thresholds"]
        note = "Conceptual design method (thresholds that tighten, loosen, or breathe with load). Not a direct materials row. No invented trigger gain."
    elif n in ROCKET_NOZZLE:
        direct = "yes"
        conceptual = "yes"
        score_key = "hw"
        kind = "rocket_nozzle"
        placements = ["nozzle throat and expansion", "heat-resistant lining", "shell", "cooling"]
        note = "Direct: heat-resistant, insulating or conductive linings, and materials that expand or tighten with temperature at the rocket-nozzle idea (#58 / HD1I). Conceptual: a nozzle that expands or tightens under load. The open-problem self-healing heat-shield is not the and is not used as a the lever. Residual heat and durability are needs_sim."
    elif n in PPA:
        direct = "yes"
        conceptual = "yes"
        score_key = "hw"
        kind = "ppa_portfolio"
        placements = ["hull or structure", "cooling", "shell", "packs or campus hardware"]
        note = "Direct materials on the physical parts of PPA-1..6 (vehicle, ice/hull, campus, orbital packs, fab). Not an ev bandwidth-card close. Amounts needs_sim. Secrets stay private."
    else:
        # default hardware / partial
        if n in MATERIALS_FAMILY:
            direct = "yes"
            kind = "materials_family"
            placements = ["the material system itself", "paths", "store", "cooling", "shell", "nozzles"]
            note = "Already a materials row. This run is a redesign/stretch sweep, not a second copy of the same lever (no double-count of H4, HFLUID1, HPCM1, HLMDUAL1, HSEED1, HSTRETCH1-as-heat, ceramics, or diamond-replacement). Qualitatively, softer/harder, conductive/insulating, heat-resistant, power-efficient, and stretch/expand/breathe/tighten still apply as extra property axes. Residuals needs_sim."
        elif n in CPU_GPU_RACKS_QUBITS or n in COOL_PATH_STORE or n in OPTICAL_PRISM:
            direct = "yes"
            if n in CPU_GPU_RACKS_QUBITS:
                kind = "cpu_gpu_racks_qubits"
                placements = ["package", "racks", "cooling", "paths", "shell", "qubit host hardware"]
                note = "Direct materials on CPU/core, qubit host hardware, racks and stacks. Conceptual: paths that breathe or expand under load; stores or packages that soften or harden. Qubit residuals (coherence, thermal, loss) are needs_sim — no invented fidelity or TB/s."
            elif n in OPTICAL_PRISM or n == 7:
                kind = "prism_memory_optical"
                placements = ["prism body and coatings", "paths", "store", "cooling", "shell"]
                note = "Direct materials and coatings on prism memory / optical paths. Conceptual: optical paths that expand or breathe under load; a store that softens or hardens. Residual kappa, loss, and e_st are needs_sim. No invented close of Card 1 or 2."
            else:
                kind = "cooling_path_store"
                placements = ["paths", "store", "cooling", "shell", "seals"]
                if n == 94:
                    note = "HSTRETCH1 stretches *heat*, not the material. Material stretch (HMATSTR1) can still apply to the body the heat is spread in, as a different idea — not a double-count of the heat-thin lever. Residuals needs_sim."
                elif n in {85, 86, 116, 117}:
                    note = "Direct materials of the store or buffer. Conceptual: stores that soften or harden, or expand under load. Do not double-count HSTORE1 / HWHSE1 / HREUSE1 as a new ev hook. Residuals needs_sim."
                elif n in {108, 98, 99, 102, 110}:
                    note = "Direct road/path/tunnel materials and seals that can expand, breathe, or tighten. Conceptual: paths that breathe or expand under load. Card 1 leftovers stay unless a measured path-power or heat residual moves; no invented pcap."
                else:
                    note = "Direct materials at the hardware placements. Conceptual design method also applies. Residual heat, power, and durability are needs_sim. No invented ev close."
        elif n in PARTIAL_HW:
            direct = "partial"
            kind = "partial_hardware"
            placements = ["where there is a physical body, seal, path, or shell"]
            note = "Partial direct use where the idea has a physical body (keys, gears, pendulums, cameras, shells, wave or field apparatus). Conceptual method always applies. Amounts needs_sim."
            if n == 75:
                note = "Anatomy / biomimicry already points at compliant, expanding, or tightening bodies. Direct stretch materials may fit that inspiration; not a new ev hook. needs_sim."
            if n in {79, 100}:
                note = "Wave / swell language is conceptual kin to expand/breathe, plus any physical channel materials. Not a double-count of HOW1 / HWAVE1 ev hooks (those stay needs_sim)."
        else:
            # leftover rows — treat as hardware with conceptual
            direct = "partial"
            kind = "other"
            placements = ["where a physical or control placement exists"]
            note = "Classified as partial direct + conceptual. Residual needs_sim. No invented amount."

    if n in NO_CONCEPTUAL:
        conceptual = "no"

    sc = SCORE[score_key]
    gains = score_key not in {"none", "private", "self"}
    return {
        "row": n,
        "title": title[:180],
        "kind": kind,
        "direct": direct,
        "conceptual": conceptual,
        "placements": placements,
        "gains_scored_ev": False,
        "gains_qualitative": gains,
        "worst": sc["worst"],
        "mid": sc["mid"],
        "best": sc["best"],
        "scored_ev": sc["scored_ev"],
        "note": note,
        "needs_sim": score_key in {"hw", "ctrl"},
    }


def build -> dict:
    titles = _titles
    rows = [classify(n, titles.get(n, "")) for n in sorted(titles)]
    if max(titles) < 124 or 122 not in titles or 124 not in titles:
        # still include 122-124 if titles failed
        for n, fallback in (
            (122, "Materials redesign ()"),
            (123, "Stretch/expand/breathe/tighten ()"),
            (124, "Apply-all direct and conceptual ()"),
        ):
            if n not in titles:
                rows.append(classify(n, fallback))
        rows.sort(key=lambda r: r["row"])

    by_kind = {}
    gain_q = [r for r in rows if r["gains_qualitative"]]
    no_gain = [r for r in rows if not r["gains_qualitative"]]
    for r in rows:
        by_kind.setdefault(r["kind"], []).append(r["row"])
    doc = {
        "as_of": "2026-11-21, America/Los_Angeles",
        "source": ", , ",
        "honesty": (
            "No invented per-row TB/s, e_st, kappa, or catch-rate. "
            "ev headlines do not automatically move. "
            "worst/mid/best below are qualitative directions plus needs_sim, not measured amounts. "
            "Secret recipes and nuclear details stay private. "
            "The open-problem self-healing heat-shield is not the."
        ),
        "counts": {
            "rows_classified": len(rows),
            "qualitative_possible_gain_needs_sim": len(gain_q),
            "no_device_or_private_or_self": len(no_gain),
            "scored_ev_headline_movers": 0,
            "by_kind": {k: len(v) for k, v in by_kind.items},
        },
        "highlighted_tracks": {
            "syldrun": [r for r in rows if r["row"] in (SYL_SW | SYL_NAME)],
            "rocket_and_heat_related": [r for r in rows if r["row"] in (ROCKET_NOZZLE | {14, 17, 21, 22, 81, 97})],
            "prism_memory": [r for r in rows if r["row"] in (OPTICAL_PRISM | {7})],
            "cpu_gpu_racks_qubits": [r for r in rows if r["row"] in CPU_GPU_RACKS_QUBITS],
            "ppa_1_to_6": [r for r in rows if r["row"] in PPA],
        },
        "rows": rows,
        "no_gain_rows": [r["row"] for r in no_gain],
        "qualitative_gain_rows": [r["row"] for r in gain_q],
    }
    return doc


def write -> dict:
    doc = build
    # JSON without repeating highlighted full copies of huge titles? highlighted includes full row dicts — OK size.
    slim_highlight = {
        k: [{"row": r["row"], "direct": r["direct"], "conceptual": r["conceptual"], "needs_sim": r["needs_sim"], "note": r["note"]}
            for r in v]
        for k, v in doc["highlighted_tracks"].items
    }
    out = {**doc, "highlighted_tracks": slim_highlight}
    OUT_JSON.write_text(json.dumps(out, indent=2) + "\n")
    OUT_JSON.chmod(0o600)

    lines = [
        "# Materials redesign + stretch, applied to all invention rows ( /  / )",
        "",
        "Written: Saturday, Nov 21, 2026, America/Los_Angeles. PRIVATE. For project only. NOT A FILING.",
        "",
        "## Honesty",
        "",
        doc["honesty"],
        "",
        f"Rows classified: **{doc['counts']['rows_classified']}**. "
        f"Qualitative possible gain (needs_sim): **{doc['counts']['qualitative_possible_gain_needs_sim']}**. "
        f"No device gain, private-only, or self-rule: **{doc['counts']['no_device_or_private_or_self']}**. "
        f"Scored ev headline movers: **0**.",
        "",
        "## What was applied",
        "",
        "- **Direct:** actual materials (softer/harder, conductive/insulating, heat-resistant, power-efficient, graded/tunable/switchable, and stretch/expand/breathe/tighten) at placements such as cooling, sealing, paths, store, shell, and nozzles.",
        "- **Conceptual:** the same principles as a design method — Syldrun rules that loosen or tighten, paths that breathe or expand under load, stores that soften or harden, rocket nozzles and shields.",
        "- Public families are marked PUBLIC (PMATRE1, PSTLMAT1). Reserved recipes stay private (open IDs only). Nuclear stays private.",
        "- HSTRETCH1 (#94) is heat-thin, not this material-stretch idea. The open-problem self-healing heat-shield is not the.",
        "",
        "## Headlines",
        "",
        "Card 1, Card 2, and SYL-S1 / SYL-S2 adopted ev / catch-rate headlines do not move in this model. Residual kappa, e_st, path power, durability, and catch-rate effects stay **needs_sim**.",
        "",
        "## Highlighted tracks",
        "",
    ]
    for key, title in (
        ("syldrun", "Syldrun"),
        ("rocket_and_heat_related", "Rocket / heat-related (the nozzle and shells; not the open self-healing heat-shield)"),
        ("prism_memory", "Prism memory / optical"),
        ("cpu_gpu_racks_qubits", "CPU / GPU / racks / qubits"),
        ("ppa_1_to_6", "PPA-1..6"),
    ):
        lines.append(f"### {title}")
        lines.append("")
        for r in slim_highlight[key]:
            lines.append(f"- **#{r['row']}** — direct: {r['direct']}; conceptual: {r['conceptual']}; needs_sim: {r['needs_sim']}. {r['note']}")
        lines.append("")

    lines += [
        "## Rows with no device or scored gain (or private / self-rule only)",
        "",
        ", ".join(f"#{n}" for n in doc["no_gain_rows"]) or "(none)",
        "",
        "These are names, inventorship/ingest process, the apply-all / redesign rows themselves, or nuclear (private only).",
        "",
        "## All rows",
        "",
        "| Row | Direct | Conceptual | Qualitative gain? | Worst | Mid | Best | Note |",
        "| --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for r in doc["rows"]:
        title = r["title"].replace("|", "/")
        note = r["note"].replace("|", "/")
        lines.append(
            f"| {r['row']} | {r['direct']} | {r['conceptual']} | "
            f"{'yes, needs_sim' if r['gains_qualitative'] else 'no / private / self'} | "
            f"{r['worst']} | {r['mid']} | {r['best']} | {note} |"
        )
    lines += [
        "",
        "Inventorship 100% the project. Nothing filed.",
        "",
    ]
    OUT_MD.write_text("\n".join(lines))
    OUT_MD.chmod(0o600)
    return out


if __name__ == "__main__":
    out = write
    print(json.dumps(out["counts"], indent=2))
