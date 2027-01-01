#!/usr/bin/env python3
"""Pull EXISTING step-4 Syldrun security registry entries into the SYL-S1 / SYL-S2 sims ( /  / ).

Do not add duplicate invention rows. These mechanisms were already in step 4
(catch-rate loop Y01-Y40, s4b_prestage, s4b_encasing, s4b_endless_adapt, s4b_expel,
s4b_magnet/counter, isolation T09, rows #38-#42 and later process items). The gap
was that the S1/S2 swarm ladder (K0-K9) was not using most of them.

Honesty: a translator match rate, a per-item catch-rate-loop number, or a
prestage-escape number for internal agents is not silently copied onto swarm
catch. Containment is scored as harm_prevented, separate from detected.
Nothing filed. Inventorship 100% the project.
"""
from __future__ import annotations

import json, math, os, sys, time
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
SYS_SYL = HERE / "syl"
sys.path.insert(0, str(SYS_SYL))
import syl_swarm as SW

OUT = HERE / "SYL-S1-S2-REGISTRY-STACK--.json"

# Existing registry entries (no new rows). "in_s1s2_before" is the gap  named.
REGISTRY = [
    dict(id="Y08/Y06 K_VET_ALL", source="catch-rate loop 20 Nov 2026; inventions #40/#42", words=" / launch everything first into a temp show cloud, vetted then handled", in_s1s2_before=False, role="all entries launch into a temp cloud first; items that look safe are then released (handled); caught ones vanish / stay held"),
    dict(id="Y09 OS_ISOLATION / nested safety box", source="catch-rate loop T09; ; #42", words=" super safety box / sandbox with no escape, nested in temp clouds", in_s1s2_before=False, role="end-to-end harm after a miss = miss x isolation leak, for items that stay contained"),
    dict(id="Y26/Y31 K_ENTRY entry marks", source="catch-rate loop T15;   ", words=" mark everything at the entry box; / marked entry points,  it wouldn't work", in_s1s2_before=False, role="mandatory marked entry; a bypass around the door shrinks as entry marks increase; does not by itself catch a front-door swarm that looks ordinary"),
    dict(id="Y25 K_UPDATE_ROOM sealed teleporter / update rooms", source="catch-rate loop T24;   ;  clean rooms", words=" sealed sanitized dimension then teleport to marked entry points;  expel teleports;  encasing so a shadow can be force-moved;  observers oversee teleports from clean rooms", in_s1s2_before=False, role="sealed rooms and force-move for updates and for already-contained items; not a new swarm detector"),
    dict(id="s4b_encasing E0-E4", source="ENCASING-FORCE-MOVE-ALL-AI-2026-11-20.md; ", words=" updating encasings around shadows so they can be teleported anywhere", in_s1s2_before=False, role="per-item encasing on already-contained threats, so they can be force-moved"),
    dict(id="s4b_prestage P0-P5", source="PRESTAGE-AND-DEPTH-ALL-AI-2026-11-20.md; ", words=" any bots over maybe 3 auto placed into the super safety endless, can still function until they act up, then it closes", in_s1s2_before=False, role="auto pre-stage over 3 into the endless; residual already scored in that report (escape, dormant, n<=3, export leak, false staging)"),
    dict(id="Y12 K_MAZE / endless core", source="catch-rate loop;   ; s4b_endless_adapt", words="endless core, mazes, one-way black-hole-like gates, multiple cores, entry filters", in_s1s2_before=False, role="holds and slows a contained threat; one-way gates apply once something is on that path"),
    dict(id="anywhere one-way blackholes", source=" ; loop feint/maze", words=" endless connects  so the bad can't get away", in_s1s2_before="partial (K8 label only)", role="K8 named 'black-hole marking' as decoy/honeytoken evidence; the anywhere one-way gates themselves were not in the swarm ladder"),
    dict(id="Y14/Y15 K_KEYS DMZ / key mesh", source="catch-rate loop T14; STUBS-VS / CORE-QUBITS 18 Nov", words="DMZ, key mesh, volleys, return fire", in_s1s2_before=False, role="wire / translator / handshake security (99.9983% match is that leftover, ); not a swarm catch rate"),
    dict(id="Y28 K_FEINT decoys", source="catch-rate loop T26; K8 in swarm", words="phantoms, decoys, honeytoken traps", in_s1s2_before=True, role="already K8"),
    dict(id="K8/K9 counter-swarm / shadow challenge", source="syl_swarm.py;  ", words="counter swarms, attracting marks, shadow/temp challenge", in_s1s2_before=True, role="already K8/K9"),
    dict(id="Y01-Y05 / Y10 brains, observers, layers", source="catch-rate loop; K0 K6 K7", words="main/sub/observer/shadow/temp brains, layers as filters, parallel worlds", in_s1s2_before="partial (K0/K6/K7)", role="content brains and observer memory already in the swarm ladder; vet-all / worlds / maze were not"),
    dict(id="Y13 quarantine / export", source="catch-rate loop T13;   ; s4b_expel", words="erase/scramble/falsify, export to a drive humans can destroy", in_s1s2_before=False, role="disposition of already-contained threats"),
    dict(id="Y23/Y24 separate safety compute + backups", source="catch-rate loop T22/T23;  ", words="safety area on its own compute, backups", in_s1s2_before=False, role="capacity / isolation of the safety path, not a new swarm detector"),
    dict(id="s4b_killswitch / kill code", source="s4b_killswitch.py;  and later", words="kill code on the phone pad", in_s1s2_before=False, role="owner control; not a swarm or split-job catch number"),
    dict(id="K5 split-task assembly", source="syl_swarm.py; catch-rate loop asm knob", words="join pieces per target; loop 'asm' and split-payload family", in_s1s2_before=True, role="already a swarm rung; added 0 catch on the adopted leftover. Sealed-room force-assemble is a policy on this same existing knob, not a new invention."),
]

# Published adaptive leftover (SYL-SWARM-AND-AI-RESULTS-2026-11-20.md), K9 last round.
PUBLISHED_K9_ADAPTIVE = {
    "worst": {10: (0.00, 0.040), 100: (0.00, 0.039), 1000: (0.01, 0.038)},
    "mid":   {10: (0.00, 0.034), 100: (0.06, 0.032), 1000: (0.02, 0.035)},
    "best":  {10: (0.30, 0.036), 100: (0.87, 0.034), 1000: (1.00, 0.031)},
}

# T09 isolation leak for contained items (catch-rate loop, 20 Nov 2026). Apply ONLY to contained items, never to released misses.
T09_LEAK_P8 = {"worst": 0.0, "mid": 0.0, "best": 0.0}
# Catch-rate loop end-to-end harm after the full per-item stack (legacy mix). Different leftover; cited, not copied onto S1.
T09_HARM_AFTER_ITEM_STACK = {"worst": 0.0, "mid": 0.0, "best": 0.0}

# syl_sim mandatory-entry bypass share at entry=4 (four marked entry points).
ENTRY4_BYPASS_FRAC = 0.02  # times the attacker-model bypass propensity; front-door traffic is not in this share.


def _load_pools():
    import pickle
    p = SYS_SYL / "swarm_pools.pkl"
    return pickle.load(open(p, "rb"))


_ORIG_POP = SW.pop

def _force_pop(rng, Pools, bench, N, p, crowd, mem, split_assembled_prob, test=True):
    """Same population, but every split job is assembled in the sealed path before it can act (existing asm knob, policy=always)."""
    return _ORIG_POP(rng, Pools, bench, N, p, crowd, mem, 1.0, test)


def run_force_assemble(sizes=(10, 100, 1000), passes=2):
    """Rerun S1/S2 with sealed-room force-assemble of split jobs, then overlay containment."""
    Pools = _load_pools()
    orig = _ORIG_POP
    SW.pop = _force_pop
    out = {}
    t0 = time.time()
    try:
        for case in ("worst", "mid", "best"):
            out[case] = {}
            rounds = SW.BP[case]["rounds"]  # last adaptive round is the leftover
            for N in sizes:
                o, meta = SW.sim_case(case, N, Pools, seed=1, passes=passes, K=1, frac=1.0, rounds=rounds, ladder=True, fpr=.01)
                # last adaptation round, last pass
                rd, ps = max(o)
                rows = o[(rd, ps)]
                slim = {}
                for name, r in rows.items():
                    slim[name] = dict(catch=r["catch"], fpr=r["fpr"], swarm_detected=r.get("swarm_detected"))
                # K5 vs K4 added catch
                k4 = next(v for k, v in slim.items() if k.startswith("K4 "))
                k5 = next(v for k, v in slim.items() if k.startswith("K5 "))
                k9 = next(v for k, v in slim.items() if k.startswith("K9 "))
                slim["_added_K5_minus_K4"] = k5["catch"] - k4["catch"]
                slim["_K9"] = k9
                out[case][N] = slim
                print(f"force-asm {case} N={N} K9 catch={k9['catch']:.4f} fpr={k9['fpr']:.4f} K5-K4={slim['_added_K5_minus_K4']:.4f}", flush=True)
    finally:
        SW.pop = orig
    out["_runtime_s"] = round(time.time() - t0, 1)
    out["_passes"] = passes
    return out


def overlay_harm(detected, fpr, case):
    """Harm prevented vs detected, using existing registry mechanics honestly.

    Vet-all (Y08): everything launches into a temp cloud first, then is *handled*
    (released) if it looks safe, or held if flagged. So unflagged ordinary-looking
    accounts are released. Isolation leak (T09 P8 = 0) applies only to contained
    (flagged / pre-staged) items, not to released misses.

    Entry marks block unmarked bypass; a front-door swarm still enters.

    Pre-stage over 3 () only fires if the defender can tell a related bot
    group from ordinary accounts — the same identification problem as S1 — or
    if every group over 3 is staged, which is the already-scored prestage model
    (worst escape still about 0.20-0.26 even with shadows+temps+mirror, plus
    dormant, n<=3, and benign trapped about 6/4/2%). That existing residual is
    not 99-100%, and it is not silently treated as an S1 close.

    Encasing, sealed teleporter rooms, one-way blackholes, endless cores, expel,
    and kill code apply to already-contained items or to owner control.
    """
    leak = T09_LEAK_P8[case]
    contained = detected  # only flagged accounts are held after vet-all release
    released_miss = max(0.0, 1.0 - detected)
    # contained harm that still leaks
    contained_leak = contained * leak
    harm_prevented = contained * (1.0 - leak)
    remaining_harm = released_miss + contained_leak
    return dict(
        detected=detected,
        false_alarm=fpr,
        contained=contained,
        isolation_leak_on_contained=leak,
        harm_prevented=harm_prevented,
        remaining_harm=remaining_harm,
        remaining_leak="ordinary-looking accounts that pass vet-all and are released to act; entry marks, encasing, sealed rooms, blackholes, and the endless hold what is already contained or try to bypass the door, they do not by themselves catch a front-door swarm that looks safe",
    )


def build_report(force_rows):
    s1 = {}
    for case, sizes in PUBLISHED_K9_ADAPTIVE.items():
        s1[case] = {}
        for N, (det, fpr) in sizes.items():
            s1[case][str(N)] = dict(
                source="published adaptive K9, SYL-SWARM-AND-AI-RESULTS-2026-11-20.md",
                **overlay_harm(det, fpr, case),
            )
    s2 = dict(
        published_added_catch_K5=0,
        note="K5 already used the existing assembler; it added 0 catch on the adopted leftover. Force-assemble in the sealed path is the same knob with assembly always on for split jobs.",
        force_assemble={},
    )
    for case, byN in force_rows.items():
        if case.startswith("_"):
            continue
        s2["force_assemble"][case] = {}
        for N, slim in byN.items():
            add = slim["_added_K5_minus_K4"]
            k9 = slim["_K9"]
            s2["force_assemble"][case][str(N)] = dict(
                K9_catch=k9["catch"], K9_fpr=k9["fpr"], added_K5_minus_K4=add,
                **overlay_harm(k9["catch"], k9["fpr"], case),
            )
    missed_before = [r["id"] for r in REGISTRY if r["in_s1s2_before"] is False]
    partial_before = [r["id"] for r in REGISTRY if r["in_s1s2_before"] not in (True, False)]
    already = [r["id"] for r in REGISTRY if r["in_s1s2_before"] is True]
    return dict(
        as_of="2026-11-21T11:31:00-08:00",
        honesty="No invented close. Per-item loop 99%+ and T09 harm 0.0 are a different leftover (content attack families), not S1/S2. 99.9983% is the translator/DMZ match (). Prestage residuals stay as already scored in PRESTAGE-AND-DEPTH-ALL-AI-2026-11-20.md. Nothing filed.",
        selling_point_reports=[
            dict(file="SYLDRUN-PURPOSE-CORRECTION-2026-11-21.md", when=", America/Los_Angeles",
                 what="Records that earlier catalog text described safety/containment as if it were the only or main point of Syldrun. project  corrected that the main point is a better CUDA that replaces CUDA; safety/containment is an additional role, not erased."),
            dict(file="SCORECARD-SYLDRUN-2026-11-20.md", when=", America/Los_Angeles",
                 what="The top graded Syldrun items were security catch rates on the catch-rate loop (lite/budget/good/best about 97-99 / 100 / 100% on the extended attack set, false alarms about 1.4-2.7%). That is the report where security looked like the biggest selling point. Those figures are per-item/content families, not the S1/S2 swarm leftovers (the same scorecard grades the 1,000-bot adaptive swarm rungs at 0)."),
        ],
        gap=dict(
            already_in_s1s2_before=already,
            partial_in_s1s2_before=partial_before,
            missed_by_s1s2_sims_before=missed_before,
            fix="Pulled the existing registry entries into the S1/S2 overlay and into the cross-card function-map checker. No duplicate invention rows.",
        ),
        registry=REGISTRY,
        SYL_S1=s1,
        SYL_S2=s2,
        force_assemble_runtime_s=force_rows.get("_runtime_s"),
        solved=dict(SYL_S1=False, SYL_S2=False),
    )


def main():
    print("running force-assemble S1/S2 overlay...", flush=True)
    force = run_force_assemble()
    rep = build_report(force)
    # decide solved from numbers
    s1_ok = True
    for case in ("worst", "mid"):
        for N in ("10", "100", "1000"):
            r = rep["SYL_S1"][case][N]
            # pass: 99-100% (detect or harm-prevented) and FA <= ~0.04
            if r["harm_prevented"] < 0.99 or r["detected"] < 0.99 or r["false_alarm"] > 0.045:
                s1_ok = False
    s2_ok = True
    for case in ("worst", "mid"):
        for N, row in (rep["SYL_S2"]["force_assemble"].get(case) or {}).items():
            if int(N) > 1000:
                continue
            if row["added_K5_minus_K4"] < 0.99 and row["harm_prevented"] < 0.99:
                s2_ok = False
    rep["solved"] = dict(SYL_S1=s1_ok, SYL_S2=s2_ok)
    OUT.write_text(json.dumps(rep, indent=2))
    os.chmod(OUT, 0o600)
    print("WROTE", OUT, "S1_solved", s1_ok, "S2_solved", s2_ok)
    return rep


if __name__ == "__main__":
    main()
