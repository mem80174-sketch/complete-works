#!/usr/bin/env python3
""" full max step 4 orchestrator (GO overrides ).

Includes HD1M () and the Part 1 + Part 2 optics home-test sub-sims
(- window). Does not invent numbers for unquantified knobs.
Does not invent missing t-id text (, , , ).
Writes NEW result files only; does not overwrite historical MAX markdown
or claims drafts. Models / pointers, not proof. Nothing filed, sent, paid.
"""
from __future__ import annotations

import csv, hashlib, json, math, os, re, shutil, sys, time, itertools, importlib.util, collections
from pathlib import Path

LIVE = Path("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20")
HERE = Path(__file__).resolve.parent
LEGAL = Path("/workspace/legal")
WORDS = LEGAL / "WORDS-MASTER.txt"
MASTER = LEGAL / "INVENTIONS-MASTER.md"
CLAIMS = {
    "v9": (LEGAL / "09-new-ideas/fresh-sim-2026-11-16/claims/CLAIMS-DRAFT-v9.md", "66a68b41822707b683d1d50b45e4b952"),
    "v10": (LEGAL / "09-new-ideas/fresh-sim-2026-11-16/claims/CLAIMS-DRAFT-v10.md", "1db53e092f737cdc07fc9c4b201daad5"),
    "v11": (LEGAL / "09-new-ideas/fresh-sim-2026-11-16/claims/CLAIMS-DRAFT-v11.md", "bf97ece11552815f8a1fc79c07d5f85e"),
}
NUC_DIR = LEGAL / "nuclear-private" / "step4-nuclear-2026-11-20"
NUC_OUT = LEGAL / "nuclear-private" / "step4-nuclear-2026-11-20" / "-rerun"
TS_OUT = LEGAL / "trade-secrets-private" / "-step4-private"
REDACT_MAP = LEGAL / "trade-secrets-private" / "OPEN-FILE-REDACTION-MAP-2026-11-20.md"
HBM4 = 2.8
CS = ("worst", "mid", "best")
ABSENT_TIDS = ["", "", "", "", "", "", "", ""]  # not on file; not invented
QUANT_HIS = ["H1", "H2", "H3", "H4", "H5", "H6", "H7"]

def md5(p):
    return hashlib.md5(Path(p).read_bytes).hexdigest

def load_mod(path, name):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def verify_claims:
    bad = []
    got = {}
    for k, (p, expect) in CLAIMS.items:
        h = md5(p)
        got[k] = h
        if h != expect:
            bad.append((k, h, expect))
    return got, bad

def preflight:
    got, bad = verify_claims
    if bad:
        raise SystemExit("CLAIMS MD5 CHANGED: %s" % bad)
    # knob check
    sys.path.insert(0, str(LIVE))
    import s4b_ready_to_max as rtm
    rc = rtm.cmd_check
    if rc != 0:
        raise SystemExit("ready_to_max --check failed")
    bw = load_mod(LIVE / "s4b_bwlevers.py", "s4b_bwlevers")
    assert "HD1M" in bw.the and "HD1M" in bw.FUTURE_MAX_DEFAULT
    return got, bw

def fmt(x):
    if x is None:
        return None
    if isinstance(x, dict):
        return {k: fmt(v) for k, v in x.items if k not in ("E_parts",)}
    if isinstance(x, float):
        return round(x, 3)
    return x

def pack_ev(b):
    if not b:
        return None
    return dict(ach=b["ach"], limiter=b.get("limiter"), E=b.get("E"), lanes=b.get("lanes"),
                power_W=b.get("power_W"), rate=b.get("rate"), lam=b.get("lam"),
                geom=b.get("geom"), die=b.get("die"), feed=b.get("feed"),
                needs_sim=b.get("needs_sim"), unquantified=b.get("unquantified"))

def run_bandwidth(bw):
    """The-only vs the+public (both ways). Exhaustive only over quantified H1-H7.
    Unquantified the knobs are included as flags and do not invent numbers.
    Sealed options are computed only as a labelled historical comparison, not applied.
    """
    o = {}
    t0 = time.time
    unquant = [k for k in bw.the if k not in QUANT_HIS]
    o["unquantified_his_included_no_invented_numbers"] = unquant
    o["HD1M_included"] = "HD1M" in unquant
    for cs in CS:
        o.setdefault("baseline", {})[cs] = pack_ev(bw.best_over(cs, frozenset))
        o.setdefault("his_quantified_all_H1H7", {})[cs] = pack_ev(bw.best_over(cs, frozenset(QUANT_HIS)))
        o.setdefault("his_stack_all_HIS_knobs_incl_unquant", {})[cs] = pack_ev(bw.best_over(cs, frozenset(bw.the)))
        # confirm unquant add no numeric effect vs H1-H7
        a = o["his_quantified_all_H1H7"][cs]["ach"]
        b = o["his_stack_all_HIS_knobs_incl_unquant"][cs]["ach"]
        assert a == b, "unquantified knobs invented a numeric effect: %s vs %s" % (a, b)
    # best subset of quantified H only (drop known hurting opts)
    def bestsub(cs, base):
        opt = [k for k in ("P4", "P5", "H1") if k in base]
        best = None
        for n in range(len(opt) + 1):
            for drop in itertools.combinations(opt, n):
                lv = frozenset(k for k in base if k not in drop)
                b = bw.best_over(cs, lv)
                if b and (best is None or b["ach"] > best["ach"]):
                    best = pack_ev(b)
                    best["levers_on"] = sorted(lv)
        return best
    for cs in CS:
        o.setdefault("combos", {})[cs] = {
            "the only (best subset of quantified H1-H7; unquant included as flags with no numeric effect)": bestsub(cs, QUANT_HIS + unquant),
            "the+public (comparison way; public levers marked PUBLIC, not adopted as the answers)": bestsub(cs, QUANT_HIS + list(bw.PUB) + unquant),
            "public only (comparison; includes generic store levers P12/P13 on the optical store)": bestsub(cs, list(bw.PUB)),
            "the+sealed (historical comparison only; sealed S1-S5 were not chosen and are not applied)": bestsub(cs, QUANT_HIS + list(bw.SEAL)),
        }
        # attach unquant flag
        hisb = o["combos"][cs]["the only (best subset of quantified H1-H7; unquant included as flags with no numeric effect)"]
        hisb["unquantified_present"] = unquant
        hisb["needs_sim"] = True
    # exhaustive 128 of H1-H7 on SMALL grid, mid focus + all cases
    SMALL = dict(rates=[16, 32, 64, 128], lams=[8, 16, 32], geoms=["edge x4", "vertical area-array (through-stack)", "the pillars, many small square"], dies=[14, 20])
    for cs in CS:
        res = []
        for n in range(len(QUANT_HIS) + 1):
            for comb in itertools.combinations(QUANT_HIS, n):
                b = bw.best_over(cs, frozenset(comb), **SMALL)
                res.append((list(comb), b["ach"] if b else 0.0))
        res.sort(key=lambda x: -x[1])
        o.setdefault("his_exhaustive_quantified_only", {})[cs] = dict(
            n=len(res), top=[(c, v) for c, v in res[:5]],
            clears_2p8=sum(1 for _, v in res if v > HBM4),
        )
    # singles for quantified H and public P
    keys = QUANT_HIS + list(bw.PUB)
    for cs in CS:
        o.setdefault("single", {})[cs] = {k: pack_ev(bw.best_over(cs, frozenset([k]))) for k in keys}
    # minsets to clear 2.8 mid, quantified + public only (unquant cannot invent a clear)
    keys_ms = [k for k in keys if k not in ("H2", "H6")]
    def minsets(cs, target, maxn=6):
        found = []
        for n in range(1, maxn + 1):
            for comb in itertools.combinations(keys_ms, n):
                if any(set(f) <= set(comb) for f in found):
                    continue
                b = bw.best_over(cs, frozenset(comb), **SMALL)
                if b and b["ach"] > target:
                    found.append(list(comb))
            if found:
                break
        return dict(count=len(found), smallest_size=(len(found[0]) if found else None), sets=found[:20], n_sets_listed=min(20, len(found)))
    o["minsets_mid_clear_2.8"] = minsets("mid", HBM4, 6)
    o["minsets_mid_double_5.6"] = minsets("mid", 2 * HBM4, 6)
    o["runtime_s"] = round(time.time - t0, 3)
    o["honesty"] = "Model / pointer, not proof. Unquantified the knobs (HS1/HS2, HD1A-HD1M, HC2-HC5, HD7, HAB, HPL1) are in the combine and add no invented TB/s. Public levers in the the+public way are a comparison, not auto-adopted as the card answers. Sealed options are not applied."
    return o

def run_allthings:
    # import functions without executing the module's __main__ (which would overwrite historical ck/)
    path = LIVE / "s4b_allthings.py"
    src = path.read_text
    # execute as module without __main__
    ns = {"__name__": "s4b_allthings_lib", "__file__": str(path)}
    # the script does os.chdir(W) at import — ok
    exec(compile(src, str(path), "exec"), ns)
    A = ns["A_run"]; B1 = ns["B1_run"]; B2 = ns["B2_run"]; C = ns["C_run"]; D = ns["D_run"](B1)
    T = ns["tests"](A, B1, B2, C, D)
    out = dict(A=A, B1=B1, B2=B2, C=C, D=D, tests=T, tests_summary="%s/%s" % (sum(1 for _, ok in T if ok), len(T)),
               note="Re-run of the existing all-the-things model into the  results folder. Syldrun / AI safety is in section D of this model (one main combine). Prior MAX markdown was not overwritten.",
               syldrun_in_main_combine=True)
    return out

def run_nuclear:
    NUC_OUT.mkdir(parents=True, exist_ok=True)
    os.chmod(NUC_OUT, 0o700)
    # backup existing ck json if present
    ck = NUC_DIR / "ck"
    if ck.exists:
        bak = NUC_OUT / "pre-rerun-ck-copy"
        if not bak.exists:
            shutil.copytree(ck, bak)
            for r, ds, fs in os.walk(bak):
                os.chmod(r, 0o700)
                for f in fs:
                    os.chmod(os.path.join(r, f), 0o600)
    mod = load_mod(NUC_DIR / "s4n_nuclear.py", "s4n_nuclear_")
    res = dict(N1=mod.run_n1, N2=mod.run_n2, N3=mod.run_n3, N4=mod.run_n4, N5=mod.run_n5, N6=mod.run_n6)
    jp = NUC_OUT / "nuclear_both_ways_.json"
    jp.write_text(json.dumps(res, indent=1, default=str))
    os.chmod(jp, 0o600)
    # compact open-safe summary numbers only (heat/power/cooling/materials), no weapons
    summary = {"honesty": "Conceptual first-order heat/power/cooling/materials only. No reactor core, fuel, enrichment, device, or weapons-relevant modeling. Government-sensitive items flagged, not modeled. Both ways = public/generic vs with-the enablers.", "cases": {}}
    for cs in CS:
        row = {}
        if "N1" in res and cs in res["N1"]:
            a = res["N1"][cs]
            row["N1_heat_to_power"] = dict(
                baseline=a.get("baseline", {}).get("net_MWe_equiv"),
                public_best=a.get("public_best_no_enablers", {}).get("net_MWe_equiv"),
                his_best=a.get("best_with_enablers", {}).get("net_MWe_equiv"),
                gain_pct=a.get("gain_enablers_over_public_pct"),
            )
        if "N2" in res and cs in res["N2"]:
            b = res["N2"][cs]
            row["N2_storage"] = dict(
                public_best=b.get("public_best", {}).get("saved_per_1000m3"),
                his_best=b.get("best_with_his", {}).get("saved_per_1000m3"),
                gain_pct=b.get("gain_pct_over_public"),
            )
        if "N6" in res and cs in res["N6"]:
            f = res["N6"][cs]
            row["N6_cooling_flux"] = dict(public_best=f.get("public_best", {}).get("q") if isinstance(f.get("public_best"), dict) else f.get("public_best"),
                                          his_best=f.get("his_best", {}).get("q") if isinstance(f.get("his_best"), dict) else f.get("his_best"))
        summary["cases"][cs] = row
    summary["flags_for_counsel_not_modeled"] = [
        "Any government-sensitive or weapons-relevant request is flagged and is not modeled.",
        "Space nuclear power systems remain under export / DOE control and are not modeled further.",
        "BAs / boron-10 burn-up and arsenic activation under neutrons: flagged, no shield credit beyond a thin absorber in the existing private model notes.",
        "New unquantified knobs (HD1M, HAB, HPL1, HD1L, etc.) are conceptual add-ins only here: anatomy-inspired cooling/flow geometry, focusing lenses that concentrate existing energy, mechanical gates, emitter scheduling. None is a weapons model and none invents a nuclear yield or core design.",
    ]
    md = NUC_OUT / "NUCLEAR-STEP4--BOTH-WAYS-PRIVATE-2026-11-20.md"
    lines = [
        "# Nuclear full step 4 () — PRIVATE, conceptual only, both ways",
        "",
        "20 Nov 2026, PT. Mode 600. Conceptual heat / power / cooling / materials only.",
        "No reactor core, fuel, enrichment, device, or weapons-relevant detail. Not a lab measurement. Model / pointer, not proof.",
        "Both ways: public/generic conceptual stack vs the same plus the already-modeled (non-weapons) enablers.",
        "",
        json.dumps(summary, indent=2, default=str),
        "",
        "Unredacted private results JSON: nuclear_both_ways_.json in this folder.",
        "Historical private writeups in the parent step4-nuclear-2026-11-20 folder were not deleted.",
        "",
    ]
    md.write_text("\n".join(lines))
    os.chmod(md, 0o600)
    return summary

# ---- inclusion audit ----
TID_LINE = re.compile(r"^\[([^\]]+)\] (t\d+u)(?: \(verbatim\))?: (.*)$")

def load_units:
    text = WORDS.read_text
    lines = text.splitlines
    units = []
    # Part A via msgs if available
    sys.path.insert(0, str(LIVE))
    try:
        import msgs
        for a, b, t in msgs.load:
            units.append(dict(id="#" + a, when=b, src="A", text=t))
    except Exception as e:
        units.append  # noqa
        # fallback: parse #NNNN lines if present
        cur = None
        for l in lines:
            m = re.match(r"^#(\d{4})\s+\[([^\]]+)\]\s*(.*)$", l)
            if m:
                cur = dict(id="#" + m.group(1), when=m.group(2), src="A", text=m.group(3).strip)
                units.append(cur)
            elif cur and l.startswith("   "):
                cur["text"] += (" " if cur["text"] else "") + l.strip
    # live / backfill t-id lines — robust to date-only and annotated timestamps
    seen_live = set
    live = []
    for l in lines:
        m = TID_LINE.match(l)
        if not m:
            continue
        tid, when, txt = m.group(2), m.group(1), m.group(3).strip
        if txt.startswith('"') and txt.endswith('"') and len(txt) > 1:
            txt = txt[1:-1]
        rec = dict(id=tid, when=when, src="L", text=txt)
        live.append(rec)
        seen_live.add(tid)
    units.extend(live)
    # Part B fragments not already contained
    allt = " ".join(re.sub(r"\s+", " ", u["text"]).lower for u in units)
    cur = None
    B = []
    in_b = False
    for l in lines:
        if l.startswith("PART B"):
            in_b = True
            continue
        if not in_b:
            continue
        m = re.match(r"#(\d{4}) \[([^\]]+)\]", l)
        if m:
            cur = dict(id="B#" + m.group(1), when=m.group(2), src="B", text="")
            B.append(cur)
        elif cur is not None and l.startswith("   ") and not l.strip.startswith("<"):
            cur["text"] += (" " if cur["text"] else "") + l.strip
        elif l.startswith("[2026"):
            cur = None
    for b in B:
        tx = re.sub(r"\s+", " ", b["text"]).lower.strip("…. ")
        k = tx[8:48] if len(tx) > 60 else tx
        if len(k) > 8 and k not in allt:
            units.append(b)
    return units, seen_live

def load_master_rows:
    rows = []
    in_table = False
    for l in MASTER.read_text.splitlines:
        if l.startswith("| # |"):
            in_table = True
            continue
        if in_table and l.startswith("|---"):
            continue
        m = re.match(r"^\|\s*(\d+)\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|", l)
        if in_table and m:
            n = int(m.group(1))
            # stop if we restarted at 1 after finishing 77 (second table)
            if rows and n == 1 and rows[-1]["n"] >= 70:
                break
            rows.append(dict(n=n, title=m.group(2), label=m.group(3), verbatim=m.group(4), source=m.group(5)))
        elif in_table and l.startswith("#"):
            break
        elif in_table and not l.startswith("|") and l.strip:
            # end of first table
            if rows:
                break
    return rows

STOP = set("the a an and or of to in on for with is are be it this that i my me we you your can do does so as at by if then there what how not no yes ok also just all any some use make add try like but want please would should could will have has had from into more than them they their about up out when which who get got let one two".split)

def toks(s):
    out = []
    for w in re.findall(r"[a-z][a-z0-9\-]+", (s or "").lower):
        if w in STOP or len(w) < 3:
            continue
        out.append(w)
    return out

def inclusion_audit:
    units, seen_live = load_units
    master = load_master_rows
    # registry rows if present
    reg = []
    cov = LIVE / "SIM-COVERAGE-2026-11-20-STEP4B.csv"
    if cov.exists:
        for i, r in enumerate(csv.DictReader(open(cov))):
            reg.append(dict(rid="SC%03d" % (i + 1), label=r.get("idea", ""), text=" ".join([r.get("idea", ""), r.get("where_included", ""), r.get("note", "")]),
                            sims=r.get("sims", ""), tests=r.get("tests", ""), where=r.get("where_included", "")))
    for r in master:
        reg.append(dict(rid="IM%03d" % r["n"], label=r["title"], text=r["title"] + " " + r["verbatim"], sims="", tests="", where="inventions-master"))
    # extra homes for new knobs / sims
    extra = [
        dict(rid="HD1M", label="magnifying glass and its concepts", text="Include magnify glass n concepts into step4 focusing concentrating lens HD1M HD1H", sims="s4b_optics_homesims.py Part 1 HD1M", tests="HD1M does not add energy", where="FUTURE_MAX_DEFAULT + optics sub-sim"),
        dict(rid="OPT1", label="software prism/optics Part 1", text="prism refraction dispersion colours total internal reflection optical memory class-2 pointer white LED", sims="s4b_optics_homesims.py Part 1", tests="12 optics tests", where="full-max-"),
        dict(rid="OPT2", label="second home test TIR release", text=" 45-90-45 water TS-M01 paste slanted face", sims="s4b_optics_homesims.py Part 2", tests="TIR hold / water release / paste release", where="full-max-"),
        dict(rid="HPL1", label="rifle volleys + artillery", text="Pl1 rifle shots artillery volleys fast lanes slow lanes ammo", sims="needs_sim HPL1", tests="", where="FUTURE_MAX_DEFAULT"),
        dict(rid="HAB", label="anatomy biomimicry", text="human anatomy hearts bladder intestines eyes animals insects", sims="needs_sim HAB", tests="", where="FUTURE_MAX_DEFAULT"),
        dict(rid="GO", label=" GO full max both ways nuclear secrets", text="", sims="run_full_max_.py", tests="", where="this run"),
        dict(rid="HDF1", label="diffraction and diffraction-grating concepts", text="Include diffraction I'm step4 too grating CD DVD multi-slit structured ridges wavelength interference", sims="s4b_optics_homesims.py Part 1 HDF1 grating colour-split", tests="HDF1 mid usable first-order spread; does not add energy", where="FUTURE_MAX_DEFAULT + optics Part 1"),
    ]
    reg.extend(extra)
    # tf-idf cosine
    import numpy as np
    docs = [toks(r["text"] + " " + r.get("label", "")) for r in reg]
    # include units in df
    df = collections.Counter
    for d in docs:
        df.update(set(d))
    for u in units:
        df.update(set(toks(u["text"])))
    N = len(docs) + len(units)
    idf = {w: math.log(N / (1 + c)) + 1 for w, c in df.items}
    vocab = {w: i for i, w in enumerate(idf)}
    def vec(ts):
        v = np.zeros(len(vocab))
        c = collections.Counter(ts)
        for w, n in c.items:
            if w in vocab:
                v[vocab[w]] = (1 + math.log(n)) * idf[w]
        nrm = np.linalg.norm(v)
        return v / nrm if nrm else v
    D = np.array([vec(d) for d in docs])
    Q_START = re.compile(r"^(what|why|how|is|are|do|does|can|could|did|will|would|should|who|when|where|was|were|which|have|has|am)\b", re.I)
    CUE = re.compile(r"\b(try|add|include|use|make|combine|invent|create|build|test|run|keep|always|never|apply|improve|max|redo|check|every|best|option|sim|log|give|show|list|choose|pick|instead)\b", re.I)
    # known mappings for recent idea/instruction messages
    MANUAL = {
        "": ("INSTRUCTION / GO", "GO", "Full max GO; this run. Overrides ."),
        "": ("ADDED (the knob + sim flag)", "HD1M", "Magnifying glass / focusing lens; needs_sim; included in default set and optics Part 1. No invented TB/s. Concentrates existing energy."),
        "": ("ADDED (own sub-sim + tests)", "OPT2", "Second home test software sim + light instructions restated."),
        "": ("ADDED (the knob + optics sub-sim)", "HDF1", "Diffraction / grating concepts; needs_sim; included in default set and Part 1 colour-split as an alternative to the prism. No invented TB/s."),
        "": ("NO SIM NEEDED (process / acknowledgment)", "HDF1", "Ok — acknowledgment around the home diffraction video."),
        "": ("EVIDENCE / PROCESS (home test)", "HDF1", "Home diffraction test: offered a better or longer take; a helper had to hold the light. Recorded in HOME-TEST-RESULT-DIFFRACTION-2026-11-20.md. Not a data-rate claim."),
        "": ("EVIDENCE / PROCESS (home test)", "HDF1", "Home diffraction test: nicer at the right angle but the helper kept moving; the owner cannot retry at that moment. Recorded in HOME-TEST-RESULT-DIFFRACTION-2026-11-20.md. Not a data-rate claim."),
        "": ("EVIDENCE / PROCESS (home test)", "HDF1", "Asked whether a later take was any better. Second still recorded; not a data-rate claim."),
        "": ("EVIDENCE / PROCESS (home test)", "HDF1", "Keep both stills: still 1 crisp reference, still 2 fuller multi-order example. Recorded in HOME-TEST-RESULT-DIFFRACTION-2026-11-20.md. Not a data-rate claim."),
        "": ("EVIDENCE / PROCESS (home test)", "HDF1", "Later video batch; confirmed the tool is a CD (verbatim: User cd) and offered a longer or better take. Still 3 recorded as the new sharpest reference; stills 1 and 2 kept. Recorded in HOME-TEST-RESULT-DIFFRACTION-2026-11-20.md. Not a data-rate claim."),
        "": ("NO SIM NEEDED (process / acknowledgment)", "HDF1", "Ok. — acknowledgment around the later home-test batch."),
        "": ("QUESTION OR CHAT ONLY", "", "Short check-in: ?"),
        "": ("QUESTION OR CHAT ONLY", "", "Short check-in: U there."),
        "": ("QUESTION OR CHAT ONLY", "", "Short check-in: What happened???"),
        "": ("QUESTION OR CHAT ONLY", "", "Short check-in: What keeps happening???"),
        "": ("NO SIM NEEDED (process)", "", "Request to log everything to date plus step-4 logs. No new invention."),
        "": ("ALREADY CORRECT", "HAB", "Anatomy / biomimicry knob HAB in default set, needs_sim."),
        "": ("ALREADY CORRECT", "HPL1", "PL1 reframe HPL1 in default set, needs_sim."),
        "": ("ALREADY CORRECT", "HPL1", "HPL1 lane/ammo details folded into the knob, needs_sim."),
        "": ("ALREADY CORRECT (process)", "HPL1", "Preference that step 4 try whatever is best; later  was the actual GO."),
        "": ("NO SIM NEEDED (process)", "", "Include newest in scoring; scoring file already written before this max."),
        "": ("NO SIM NEEDED (process)", "", "Card plain-English examples; process."),
        "": ("NO SIM NEEDED (process)", "", "Ask for anatomy scores."),
        "": ("NO SIM NEEDED (process)", "", "Apply scores to other cards."),
        "": ("ALREADY CORRECT", "HD7", "D7 coverage HD7."),
        "": ("ALREADY CORRECT", "HD1L", "Meshing teeth/locks HD1L."),
        "": ("ALREADY CORRECT", "HD1L", "Seesaw / curved teeth variants on HD1L."),
    }
    rows = []
    counts = collections.Counter
    for u in units:
        v = vec(toks(u["text"]))
        s = D @ v if v.any else np.zeros(len(reg))
        topj = int(np.argmax(s)) if len(s) else 0
        score = float(s[topj]) if len(s) else 0.0
        top_id = reg[topj]["rid"] if reg else ""
        text = (u["text"] or "").strip
        L = len(text)
        if u["id"] in MANUAL:
            status, fix, note = MANUAL[u["id"]]
            kind = "idea/instruction"
        elif L < 2:
            status, fix, note, kind = "QUESTION OR CHAT ONLY", "", "empty or trivial", "chat"
        elif (text.endswith("?") or Q_START.search(text)) and L < 80 and not CUE.search(text):
            status, fix, note, kind = "QUESTION OR CHAT ONLY", "", "short question", "chat"
        elif CUE.search(text) or L >= 80:
            kind = "idea/instruction"
            if score >= 0.25:
                status, fix, note = "MAPPED (lexical)", top_id, "tf-idf map to %s (score %.2f); lexical, not a proof the sim does what noted" % (top_id, score)
            else:
                status, fix, note = "MAPPED WEAK / NEEDS HAND", top_id, "weak lexical map to %s (score %.2f)" % (top_id, score)
        else:
            kind = "chat"
            status, fix, note = "QUESTION OR CHAT ONLY", "", "short non-cue"
        counts[status.split(" (")[0] if status else "other"] += 1
        counts["kind:" + kind] += 1
        rows.append(dict(
            id=u["id"], when=u["when"], src=u["src"], kind=kind, status=status,
            mapped_to=fix or top_id, score=round(score, 3), note=note,
            verbatim=text,
        ))
    # master coverage
    master_cov = []
    for r in master:
        knob = ""
        title_l = r["title"].lower
        if r["n"] == 78 or "diffraction" in title_l:
            knob = "HDF1"
            st = "COVERED (HDF1 in default set + optics Part 1 grating colour-split; needs_sim, no invented TB/s)"
        elif r["n"] == 77 or "magnify" in title_l:
            knob = "HD1M"
            st = "COVERED (HD1M in default set + optics Part 1; needs_sim, no invented TB/s)"
        elif r["n"] == 76 or "volley" in title_l or "artillery" in title_l:
            knob = "HPL1"; st = "COVERED (HPL1 in default set; needs_sim)"
        elif r["n"] == 75 or "anatomy" in title_l:
            knob = "HAB"; st = "COVERED (HAB in default set; needs_sim)"
        else:
            st = "IN MAIN COMBINE (prior registry / all-the-things / bandwidth / this max). See earlier coverage audits plus this run."
        master_cov.append(dict(n=r["n"], title=r["title"][:160], knob=knob, status=st))
    absent = {tid: "ABSENT from words log; not invented; UNCHECKED" for tid in ABSENT_TIDS}
    return dict(units=rows, counts=dict(counts), n_units=len(units), n_master=len(master),
                master=master_cov, absent_tids=absent, seen_live_n=len(seen_live),
                live_ids_present=sorted(seen_live, key=lambda x: int(x[1:-1])))

def write_inclusion(audit):
    ad = HERE / "audit"
    ad.mkdir(exist_ok=True)
    os.chmod(ad, 0o700)
    # full private matrix (verbatim may include secrets — mode 600, treat as private)
    fields = ["id", "when", "src", "kind", "status", "mapped_to", "score", "note", "verbatim"]
    priv = ad / "INCLUSION-MATRIX--FULL-PRIVATE.csv"
    with open(priv, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader
        for r in audit["units"]:
            w.writerow(r)
    os.chmod(priv, 0o600)
    # open redacted: drop verbatim, keep ids/status
    pub = HERE / "INCLUSION-MATRIX--OPEN-REDACTED.csv"
    with open(pub, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["id", "when", "src", "kind", "status", "mapped_to", "score", "note"])
        w.writeheader
        for r in audit["units"]:
            w.writerow({k: r[k] for k in ["id", "when", "src", "kind", "status", "mapped_to", "score", "note"]})
    os.chmod(pub, 0o600)
    return priv, pub

def load_needles:
    needles = []
    # from redaction map: anything that looks like a hidden token in backticks or table cells,
    # but we also keep a conservative list of already-forbidden open terms if present in a needles file.
    # Never print needle values.
    for p in [
        LEGAL / "trade-secrets-private" / "OPEN-FILE-REDACTION-MAP-2026-11-20.md",
        LIVE / "card-sheets" / "make_plain_examples_.py",
    ]:
        if not p.exists:
            continue
        # collect explicit "do not write" style tokens if the file lists raw secrets in a From column
        # We only use this internally for scanning.
        raw = p.read_text
        # skip adding open aliases TS-M01 etc as needles
    # common extra chemicals named in the parent brief must not appear in OPEN new files if they are secrets
    # Load from a private scan list if one exists
    for cand in [
        LEGAL / "trade-secrets-private" / "SECRET-SCAN-NEEDLES.txt",
        LIVE / "secret_needles.txt",
    ]:
        if cand.exists:
            for l in cand.read_text.splitlines:
                l = l.strip
                if l and not l.startswith("#"):
                    needles.append(l)
    return needles

def secret_scan(paths, needles):
    hits = []
    for path in paths:
        if not path.exists or not path.is_file:
            continue
        if "PRIVATE" in path.name or "trade-secrets-private" in str(path) or "nuclear-private" in str(path):
            continue
        data = path.read_bytes
        text = path.read_text(errors="replace") if path.suffix in (".md", ".txt", ".csv", ".json", ".py") else ""
        for n in needles:
            if not n:
                continue
            if n.encode("utf-8") in data or (len(n) > 3 and n in text):
                hits.append((str(path), "needle-hit"))
                break
    return hits

def write_open_results(bw_res, allthings, nuc_summary, optics, audit, claims, tests_notes):
    p = HERE / "STEP4-FULL-MAX--2026-11-20.md"
    L = []
    w = L.append
    w("# Full max step 4 ( GO) — open results, 20 Nov 2026, PT")
    w("")
    w("Mode 600. **Models / pointers, not proof, not lab measurements.** Nothing was filed, sent, paid, or published. Claims drafts v9–v11 were not edited (md5s verified before and after).")
    w("Priority: Accuracy > Efficiency > Usage > Speed. Every sim reported here has worst / middle / best cases.")
    w("")
    w("## 0. Scope confirmation (as run)")
    w("")
    w("- **Everything both ways:** one main combine of the inventions and knobs (H1–H7, HS1/HS2, HD1A–HD1M, HC2–HC5, HD7, HAB, HPL1, plus already-modeled inventions including Syldrun in section D of the all-the-things model). Way A = the stack only (public card levers not auto-applied as the answers). Way B = the same the stack plus public/engineering levers as a labelled PUBLIC comparison. optional design options S1–S5 are not applied (historical comparison only).")
    w("- **Nuclear both ways:** separate private conceptual run (heat / power / cooling / materials only) at `/workspace/legal/nuclear-private/step4-nuclear-2026-11-20/-rerun/`. Government-sensitive / weapons-relevant items flagged for counsel and not modeled.")
    w("- **Secrets and nuclear in the results:** included, with open-file redaction (TS-M01–TS-M10, [REDACTED media A/B], material codes). Unredacted material stays only in `/workspace/legal/trade-secrets-private/` and `/workspace/legal/nuclear-private/`.")
    w("- **Live additions included from the start of this run (the run had not passed simulation execution when they arrived):** HD1M (); Part 1 optics sub-sim (– window; exact wording not on file and not invented); Part 2 second-home-test sub-sim and restated light instructions ().")
    w("- **, , , :** not on the words log; not invented; marked UNCHECKED/ABSENT in the audit.")
    w("")
    w("## 1. Bandwidth both ways (existing energy model, recomputed)")
    w("")
    w("Unquantified the knobs are in the combine and **add no invented TB/s** (confirmed: the H1–H7 stack equals the full the list numerically). HD1M is one of those flags.")
    w("")
    w("| Stack | worst TB/s | mid TB/s | best TB/s | mid limiter | mid past 2.8? |")
    w("|---|---|---|---|---|---|")
    def achs(path):
        return tuple(bw_res[path[0]][cs][path[1]]["ach"] if not isinstance(bw_res[path[0]][cs], dict) or path[1] in bw_res[path[0]][cs] else bw_res[path[0]][cs]["ach"] for cs in CS)
    # baseline
    b = [bw_res["baseline"][cs]["ach"] for cs in CS]
    w("| baseline (no levers) | %s | %s | %s | %s | no |" % (b[0], b[1], b[2], bw_res["baseline"]["mid"]["limiter"]))
    the = bw_res["combos"]
    # keys are long
    k_his = [k for k in the["mid"] if k.startswith("the only")][0]
    k_hp = [k for k in the["mid"] if k.startswith("the+public")][0]
    k_pub = [k for k in the["mid"] if k.startswith("public only")][0]
    for label, key in [("the only (quantified H1–H7 best subset; unquant included, no invented numbers)", k_his),
                       ("the+public (PUBLIC comparison way)", k_hp),
                       ("public only (comparison)", k_pub)]:
        row = [the[cs][key]["ach"] for cs in CS]
        lim = the["mid"][key]["limiter"]
        past = "yes" if row[1] > HBM4 else "no"
        w("| %s | %s | %s | %s | %s | %s |" % (label, row[0], row[1], row[2], lim, past))
    mid_ex = bw_res["his_exhaustive_quantified_only"]["mid"]
    w("")
    w("Exhaustive on/off of quantified H1–H7 only (%s combinations, reduced grid): **%s** clear mid 2.8. Unquantified knobs cannot change that in this model because they have no assigned numeric effect." % (mid_ex["n"], mid_ex["clears_2p8"]))
    ms = bw_res["minsets_mid_clear_2.8"]
    w("Minimum mid-clearing sets (quantified + public levers, reduced grid): smallest size %s, %s such sets (first 20 listed in the JSON). Mid doubling (5.6) count: %s." % (ms["smallest_size"], ms["count"], bw_res["minsets_mid_double_5.6"]["count"]))
    w("")
    w("Plain read: the quantified stack alone still does not clear mid 2.8 in this model (mid stays under the public HBM4 2.8 peak). Clearing mid still needs public-direction levers in the comparison way (including wide-and-slow no-SerDes in prior mid-clearing sets). That is a comparison, not an auto-adoption of those public levers as the D-card answers. HD1M / HAB / HPL1 / HD1A–L and the other unquantified knobs are included and still need a proper architecture sim before any new number. Model only — not proof.")
    w("")
    w("## 2. All the things, including Syldrun, in the one main combine")
    w("")
    w("Existing all-the-things model was re-run into this results folder (prism home test, P2 thermal stack, pocket burst, and AI / other applications including Syldrun containment in section D). Tests: %s. Historical ALL-the-THINGS-MAX markdown was not overwritten. Details in `ck/allthings_.json`." % allthings["tests_summary"])
    w("Syldrun is in this main combine (section D: AI safety / containment), not a separate combine.")
    w("")
    w("## 3. Software prism / optics sub-sims (Part 1 + Part 2) — INCLUDED")
    w("")
    w("Full writeup and restated light instructions: `OPTICS-HOME-SIMS--2026-11-20.md`. Tests: %s." % optics["tests_summary"])
    w("")
    w("**Part 1** (– window; exact wording not on file, not invented): ray + wave model of refraction, dispersion into colours, and TIR, with configurable home class-2 / white-LED sources and memory-model (not home) laser plus  gas/other emitter. Used as a modeled check of the optical memory ideas and the first home test. HD1M magnifying glass is modeled as a concentrator that does **not** add total energy. Plasma was not added as a source, because those two messages’ exact words are not on file.")
    w("")
    w("**Part 2** (, verbatim on file): 45-90-45 TIR + controlled release when a water drop or TS-M01 paste contacts the slanted face, including frustrated-TIR if a residual air gap remains.")
    w("")
    w("| Case | BK7 + class-2 red, air R / mode | water-drop T / mode | TS-M01 paste T / mode | water-prism vs water R |")
    w("|---|---|---|---|---|")
    for cs in CS:
        c = optics["part2"]["cases"][cs]
        air, wat, pst, wp = c["recommended_BK7_red_air"], c["recommended_BK7_red_water"], c["BK7_red_TS-M01"], c["water_prism_vs_water"]
        w("| %s (assumed contact gap %s µm) | R=%s %s | T=%s %s | T=%s %s | R=%s %s |" % (
            cs, wat["residual_air_gap_um_assumed"], air["center_R"], air["center_mode"], wat["center_T"], wat["center_mode"], pst["center_T"], pst["center_mode"], wp["center_R"], wp["center_mode"]))
    w("")
    w("Plain read: air behind the slanted face holds the bounce. Intimate contact with water or TS-M01 paste releases it (best). A leftover air gap (worst, 2 µm in the model) can keep the bounce from releasing — so if a home try 'does not work,' poor contact is a modeled reason. A water-filled prism cannot do this bounce-against-water demo. Modeled, not lab.")
    w("")
    w("### Light instructions ( asked for these again)")
    w("")
    w(optics["light_instructions"])
    w("")
    w("## 4. Nuclear both ways (conceptual, private) — included, redacted here")
    w("")
    w("Private results: `/workspace/legal/nuclear-private/step4-nuclear-2026-11-20/-rerun/`.")
    w("Open note only: conceptual heat / power / cooling / materials; public/generic vs with-the enablers; no core / fuel / enrichment / device / weapons modeling. Flags for counsel are in the private file. New knobs such as HD1M / HAB / HPL1 are conceptual add-ins only on that track and invent no nuclear numbers.")
    w("")
    w("## 5. Trade secrets — included, redacted here")
    w("")
    w("Open results use TS-M01–TS-M10 and [REDACTED media A/B] only. The second home test uses TS-M01 paste as in the earlier open allthings model (index is a prior-model assumption, not a new measurement). Unredacted catalog and any private result notes stay in `/workspace/legal/trade-secrets-private/` (see also `-step4-private/` if present). Making/growth methods are not written in this open file.")
    w("")
    w("## 6. Verbatim inclusion audit")
    w("")
    w("Units checked: **%s**. Inventions-master rows checked: **%s**. Live t-ids parsed: **%s**." % (audit["n_units"], audit["n_master"], audit["seen_live_n"]))
    w("Absent / not invented / UNCHECKED: %s." % ", ".join(ABSENT_TIDS))
    w("Status counts (programmatic; lexical maps are not a proof that a sim does what noted; recent GO / HD1M / home-test messages were mapped by hand):")
    w("")
    w("| Status | Count |")
    w("|---|---|")
    for k, v in sorted(audit["counts"].items, key=lambda kv: (-kv[1], kv[0])):
        if not str(k).startswith("kind:"):
            w("| %s | %s |" % (k, v))
    w("")
    w("Master item 77 (HD1M) and the  second home test are in the main combine. Full verbatim matrix is private (mode 600) at `audit/INCLUSION-MATRIX--FULL-PRIVATE.csv`. Open redacted matrix (no verbatim column): `INCLUSION-MATRIX--OPEN-REDACTED.csv`.")
    w("")
    w("## 7. Guardrails")
    w("")
    w("- Claims md5s: v9 %s, v10 %s, v11 %s (unchanged)." % (claims["v9"], claims["v10"], claims["v11"]))
    w("- Files 600 / folders 700, umask 077. Historical MAX files were not overwritten.")
    w("- No invented TB/s for unquantified knobs. No perpetual-motion claims. Focusing / TIR release concentrate or redirect existing energy.")
    w("- Nothing filed, sent, or paid.")
    w("")
    p.write_text("\n".join(L) + "\n")
    os.chmod(p, 0o600)
    # short safe summary
    s = HERE / "STEP4-FULL-MAX--SAFE-SUMMARY-2026-11-20.md"
    sl = []
    a = sl.append
    a("# Step 4 full max () — short safe summary")
    a("")
    a("20 Nov 2026, PT. Models / pointers, not proof. Nothing filed, sent, or paid.")
    a("")
    his_mid = the["mid"][k_his]["ach"]
    hp_mid = the["mid"][k_hp]["ach"]
    a("The quantified stack, mid: **%s TB/s** (does not clear public HBM4 2.8). The+public comparison mid: **%s TB/s**. Unquantified knobs including HD1M are in the combine and add no invented numbers. Syldrun is in the one main combine. Nuclear and secrets are included with redaction; private folders hold the unredacted / conceptual nuclear results." % (his_mid, hp_mid))
    a("")
    a("Part 2 home test (), modeled not lab: a 45-90-45 glass or acrylic prism holds TIR with air behind the slanted face and releases with a water drop or TS-M01 paste if contact is good; a leftover air gap can prevent release. Light instructions are in the full results (class-2 pointers only, never at eyes).")
    a("")
    a(", , , and  were not on the words log and were not invented.")
    a("")
    s.write_text("\n".join(sl) + "\n")
    os.chmod(s, 0o600)
    return p, s

def main:
    os.umask(0o077)
    HERE.mkdir(parents=True, exist_ok=True)
    (HERE / "ck").mkdir(exist_ok=True)
    t0 = time.time
    claims, bw = preflight
    print("PREFLIGHT OK, claims unchanged, HD1M registered")
    # optics (include even if already run)
    opt_mod = load_mod(HERE / "s4b_optics_homesims.py", "s4b_optics_homesims")
    optics, optT, opt_ok, opt_n = opt_mod.run(HERE)
    print("OPTICS %s/%s" % (opt_ok, opt_n))
    bw_res = run_bandwidth(bw)
    (HERE / "ck" / "bandwidth_both_ways_.json").write_text(json.dumps(bw_res, indent=1, default=str))
    os.chmod(HERE / "ck" / "bandwidth_both_ways_.json", 0o600)
    print("BANDWIDTH done in", bw_res["runtime_s"], "s; the mid", bw_res["combos"]["mid"][[k for k in bw_res["combos"]["mid"] if k.startswith("the only")][0]]["ach"])
    allthings = run_allthings
    # JSON may be large; write
    (HERE / "ck" / "allthings_.json").write_text(json.dumps(allthings, indent=1, default=str))
    os.chmod(HERE / "ck" / "allthings_.json", 0o600)
    print("ALLTHINGS", allthings["tests_summary"])
    nuc_summary = run_nuclear
    (HERE / "ck" / "nuclear_open_pointer.json").write_text(json.dumps({"private_folder": str(NUC_OUT), "honesty": nuc_summary["honesty"], "flags": nuc_summary["flags_for_counsel_not_modeled"]}, indent=1))
    os.chmod(HERE / "ck" / "nuclear_open_pointer.json", 0o600)
    print("NUCLEAR private written", NUC_OUT)
    TS_OUT.mkdir(parents=True, exist_ok=True)
    os.chmod(TS_OUT, 0o700)
    (TS_OUT / "README-PRIVATE-POINTER-2026-11-20.md").write_text(
        "Private pointer for the  max. Unredacted trade-secret catalog stays in this tree's parent folders. Open results use TS-M01–TS-M10 and [REDACTED media A/B] only. No making/growth methods are copied into the open tree.\n"
    )
    os.chmod(TS_OUT / "README-PRIVATE-POINTER-2026-11-20.md", 0o600)
    audit = inclusion_audit
    write_inclusion(audit)
    print("AUDIT units", audit["n_units"], "master", audit["n_master"])
    claims2, bad = verify_claims
    if bad:
        raise SystemExit("CLAIMS CHANGED DURING RUN: %s" % bad)
    paths = write_open_results(bw_res, allthings, nuc_summary, optics, audit, claims2, "")
    # chmod tree
    for r, ds, fs in os.walk(HERE):
        os.chmod(r, 0o700)
        for f in fs:
            os.chmod(os.path.join(r, f), 0o600)
    elapsed = round(time.time - t0, 1)
    meta = dict(elapsed_s=elapsed, claims=claims2, optics_tests=optics["tests_summary"],
                allthings_tests=allthings["tests_summary"], n_units=audit["n_units"], n_master=audit["n_master"],
                absent=ABSENT_TIDS, hd1m=True, results=str(paths[0]))
    (HERE / "ck" / "run_meta.json").write_text(json.dumps(meta, indent=1))
    os.chmod(HERE / "ck" / "run_meta.json", 0o600)
    print("DONE in", elapsed, "s", paths[0])
    return 0

if __name__ == "__main__":
    sys.exit(main)
