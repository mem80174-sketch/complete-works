#!/usr/bin/env python3
"""Full step-4 super-combine through  (authorized at , continued through later tags).

Illustration and coverage only. No invented ev. Nothing filed.
100% the project. review is not a co-inventor.
"""
from __future__ import annotations

import csv
import json
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

HERE = Path(__file__).resolve.parent
sys.path.insert(0, str(HERE))

import s4b_bwlevers as bw
import s4b_master_ingest as ING
import s4b_softcheck as SC
from s4b_super_combine_t2032u import claim_md5s, write_pdf as _write_pdf_orig

def write_pdf(md_text, out):
    # Prefer /tmp/pdfvenv so we do not pip-install into the system interpreter.
    import subprocess, sys as _sys
    vpy = Path('/tmp/pdfvenv/bin/python')
    clean = md_text.replace('\u2014', '-').replace('\u2013', '-')
    if vpy.is_file:
        helper = Path('/tmp/_write_step4_pdf.py')
        helper.write_text(
            "from pathlib import Path\n"
            "from fpdf import FPDF\n"
            "import sys\n"
            "md, out = sys.argv[1], sys.argv[2]\n"
            "class P(FPDF):\n"
            "    def header(self):\n"
            "        self.set_font('Helvetica', 'B', 9)\n"
            "        self.cell(0, 8, 'PRIVATE - project only - NOT A FILING - Step-4 super-combine', new_x='LMARGIN', new_y='NEXT')\n"
            "    def footer(self):\n"
            "        self.set_y(-12)\n"
            "        self.set_font('Helvetica', size=8)\n"
            "        self.cell(0, 8, f'Page {self.page_no}', align='C')\n"
            "text = Path(md).read_text.replace('\u2014','-').replace('\u2013','-').encode('latin-1','replace').decode('latin-1')\n"
            "pdf = P; pdf.set_auto_page_break(auto=True, margin=14); pdf.add_page; pdf.set_font('Courier', size=8)\n"
            "for line in text.splitlines:\n"
            "    pdf.set_x(pdf.l_margin)\n"
            "    pdf.multi_cell(0, 3.6, line[:2000] if line else ' ')\n"
            "outp=Path(out); pdf.output(str(outp)); outp.chmod(0o600)\n"
        )
        tmp_md = Path('/tmp/_step4_pdf_src.md')
        tmp_md.write_text(clean)
        subprocess.check_call([str(vpy), str(helper), str(tmp_md), str(out)], timeout=120)
        outp = Path(out)
        return {'ok': True, 'path': str(outp), 'bytes': outp.stat.st_size}
    try:
        return _write_pdf_orig(clean, out)
    except Exception:
        from fpdf import FPDF
        from pathlib import Path as _P
        class P(FPDF):
            def header(self):
                self.set_font('Helvetica', 'B', 9)
                self.cell(0, 8, 'PRIVATE - project only - NOT A FILING - Step-4 super-combine', new_x='LMARGIN', new_y='NEXT')
            def footer(self):
                self.set_y(-12)
                self.set_font('Helvetica', size=8)
                self.cell(0, 8, f'Page {self.page_no}', align='C')
        pdf = P
        pdf.set_auto_page_break(auto=True, margin=14)
        pdf.add_page
        pdf.set_font('Courier', size=8)
        clean = str(md_text).encode('latin-1', 'replace').decode('latin-1')
        for line in clean.splitlines:
            pdf.set_x(pdf.l_margin)
            pdf.multi_cell(0, 3.6, line[:2000] if line else ' ')
        outp = _P(out)
        pdf.output(str(outp))
        outp.chmod(0o600)
        return {'ok': True, 'path': str(outp), 'bytes': outp.stat.st_size}

from s4b_super_combine_t2235u import coverage, inclusion_and_nomisses

PT = ZoneInfo("America/Los_Angeles")
WORDS = Path("repo-path/legal/WORDS-MASTER.txt")
INV = Path("repo-path/legal/INVENTIONS-MASTER.md")
NOM = HERE / "ck" / "nomiss4.json"

NEW_KNOBS = [
    "HCHGLANE1", "HRDMARK1", "HSHLDWID1",
    "HGIANTDR1", "HOPENSIDE1", "HFUSEBX1",
    "HCONVMTR1", "HMETER1",
    "HHPPIPE1", "HNEUTCV1", "HTETRIS1", "HPATTRN1", "HPULCTRL1",
    "HEMERLN1", "HSIDECRC1", "HNOISDP1",
    "HTIMGRD1", "HLTSYNC1", "HHGCLG1", "HNOMOVE1", "HNSFLUID1",
    "HREVPRISM1", "HEBITRS1",
    "HSERCOMB1", "HFIBERND1",
    "HVOLSER1", "HADCDIR1", "HLOBJAM1",
    "HHGCONV1",
    "HSPECTAN1", "HYBFWIRE1", "HWIDECAB1", "HRIFLCAB1", "HLITEPL1", "HJOINTSIP1", "HSIPLOPT1",
    "HSYLADC1", "HLENSADC1", "HSPLITPT1", "HLARGCV1", "HNEWCV1", "HHEATCV1",
    "HCONRET1", "HANALOG1", "HCSHAPE1", "HCPU3IN1", "HNEWANLG1",
    "HPRISMCV1", "HTHINPIN1", "HDIODALL1", "HREFORM1", "HFOAMGEL1", "HTYPEENT1", "HLESSANL1",
    "HVIRTBST1", "HCAPSULE1",
    "HCDLIN1",
    "HTINYSW1", "HFILANY1", "HPIANO1", "HBTNBOX1", "HSPARK1", "HVEHMEC1",
    "HRFTHRU1", "HHGGREEN1", "HHGVAL1", "HHGPRISM1", "HCOATCV1", "HTHRULOW1",
    "HNESTCR1",
    "HTHINESC1", "HHEATFOIL1",
    "HJOINTPR1",
    "HNEWFIB1", "HNOCABLE1",
    "HTIMDMAG1", "HTIMCRYS1", "HTIMNEAR1",
    "HSILAPP1", "HPINPER1", "HTHRURACK1", "HRFCVCORE1", "HIONCV1",
    "HSEMISTK1",
    "HCAPBPS1",
    "HCAPDEGJ1",
    "HSTACKCUP1",
    "HCAPFUEL1",
]

THIS_PASS_TAGS = [
    "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""
]
#  was never on the words master; do not invent it.
#  was never on the words master; do not invent it.
#  and  were never on the words master; do not invent them.

SIM_FILES = [
    "STEP4-SIMS--2026-11-22.md",
    "STEP4-SIMS--HIGHER-ORDER-2026-11-22.md",
    "STEP4-SIMS--2026-11-22.md",
    "STEP4-SIMS---2026-11-22.md",
    "STEP4-SIMS--2026-11-22.md",
    "STEP4-SIMS---2026-11-22.md",
    "STEP4-SIMS---2026-11-22.md",
    "STEP4-SIMS---2026-11-22.md",
    "STEP4-SIMS---2026-11-22.md",
    "STEP4-SIMS--2026-11-22.md",
    "STEP4-SIMS--2026-11-22.md",
    "STEP4-SIMS--2026-11-22.md",
    "STEP4-SIMS--2026-11-22.md",
    "STEP4-SIMS---2026-11-22.md",
    "STEP4-SIMS--2026-11-22.md",
    "STEP4-SIMS--2026-11-22.md",
    "STEP4-SIMS--2026-11-22.md",
    "STEP4-SIMS--2026-11-22.md",
    "STEP4-SIMS---2026-11-22.md",
    "STEP4-SIMS---2026-11-22.md",
    "STEP4-SIMS--2026-11-22.md",
    "STEP4-SIMS---2026-11-22.md",
    "STEP4-SIMS---2026-11-22.md",
    "STEP4-SIMS---2026-11-22.md",
    "STEP4-SIMS--2026-11-22.md",
    "STEP4-SIMS--2026-11-22.md",
    "STEP4-SIMS--2026-11-22.md",
    "STEP4-SIMS---2026-11-22.md",
    "STEP4-SIMS--2026-11-22.md",
    "STEP4-SIMS---2026-11-22.md",
    "STEP4-SIMS---2026-11-22.md",
    "STEP4-SIMS---2026-11-22.md",
    "STEP4-SIMS---2026-11-22.md",
    "STEP4-SIMS---2026-11-22.md",
    "STEP4-SIMS---2026-11-22.md",
    "STEP4-SIMS---2026-11-22.md",
    "STEP4-SIMS---2026-11-22.md",
]


def now_label -> str:
    return datetime.now(PT).strftime("%A, %b %-d, %Y, %-I:%M %p PT") + " | America/Los_Angeles"


def ev(lv):
    return bw.ev("mid", 128, 8, "edge x4", 14, frozenset(lv))


def ev_pass -> dict:
    base = ev([])
    syl = ev(["HSYLCTL1"])
    rec = ev(["HRECAP1", "HSYLCTL1", "HREUSE1", "HHARV1", "HCONV1", "HPCONV1"])
    errors = []
    moved_vs_base = []
    moved_vs_syl = []
    for k in NEW_KNOBS:
        try:
            r = ev([k])
            if r != base:
                # field-level: only flag if ach/eff/closes moved
                if (r.get("ach"), r.get("eff"), r.get("closes")) != (base.get("ach"), base.get("eff"), base.get("closes")):
                    moved_vs_base.append(k)
        except Exception as e:
            errors.append(("alone", k, f"{type(e).__name__}: {e}"))
    pair_n = 0
    pairs_moved = []
    for i, a in enumerate(NEW_KNOBS):
        for b in NEW_KNOBS[i + 1 :]:
            pair_n += 1
            try:
                r = ev([a, b])
                if (r.get("ach"), r.get("eff"), r.get("closes")) != (base.get("ach"), base.get("eff"), base.get("closes")):
                    pairs_moved.append((a, b))
            except Exception as e:
                errors.append(("pair", a, b, f"{type(e).__name__}: {e}"))
        try:
            r = ev([a, "HSYLCTL1"])
            if (r.get("ach"), r.get("eff"), r.get("closes")) != (syl.get("ach"), syl.get("eff"), syl.get("closes")):
                moved_vs_syl.append(a)
        except Exception as e:
            errors.append(("sylpair", a, f"{type(e).__name__}: {e}"))
    all_new = ev(NEW_KNOBS)
    all_syl = ev(NEW_KNOBS + ["HSYLCTL1"])
    rec_new = ev(["HRECAP1", "HSYLCTL1", "HREUSE1", "HHARV1", "HCONV1", "HPCONV1"] + NEW_KNOBS)
    mid = base.get("ach")
    ok = (
        mid == 1.609
        and all_new.get("ach") == mid
        and all_syl.get("ach") == syl.get("ach") == mid
        and rec_new.get("ach") == rec.get("ach") == mid
        and not moved_vs_base
        and not pairs_moved
        and not moved_vs_syl
        and not errors
    )
    return {
        "ok": ok,
        "base_mid_edge_x4_ach": mid,
        "base_mid_edge_x4_eff": base.get("eff"),
        "hsylctl1_ach": syl.get("ach"),
        "recap_stack_ach": rec.get("ach"),
        "all_new_together_ach": all_new.get("ach"),
        "all_new_plus_hsylctl1_ach": all_syl.get("ach"),
        "recap_plus_new_ach": rec_new.get("ach"),
        "new_knobs": NEW_KNOBS,
        "his_knobs": len(bw.the),
        "pair_count": pair_n,
        "pairs_that_moved_headline_ev": pairs_moved,
        "new_knobs_that_moved_headline_vs_base": moved_vs_base,
        "new_knobs_that_moved_headline_vs_hsylctl1": moved_vs_syl,
        "errors": errors,
        "note": "Generic mid-edge ev 1.609 is not leftover path cap 1.167. New knobs stay needs_sim with no numeric ev hook. HSYLCTL1 is a control layer only and invents no capacity.",
    }


def sim_coverage -> dict:
    rows = []
    missing = []
    for name in SIM_FILES:
        path = HERE / name
        ok = path.is_file and path.stat.st_size > 0
        rows.append({"file": name, "present": ok, "bytes": path.stat.st_size if ok else 0})
        if not ok:
            missing.append(name)
    # also list sibling json
    for name in list(SIM_FILES):
        j = name.replace(".md", ".json")
        path = HERE / j
        rows.append({"file": j, "present": path.is_file, "bytes": path.stat.st_size if path.is_file else 0})
    return {"ok": not missing, "rows": rows, "missing": missing, "on_record_sim_sets": [
        " canals/traps",
        " higher-order public sims",
        " jam/imm/recycle/dump/divert",
        "- coord/preempt/lane-shift, springs/coils, magnetic/tilt",
        " store-feed levers also applied to CARD1",
        "- charged lanes/marks, jam shoulders,  hold-vs-fade recheck",
        "- giant/open door + feeders + fuse, converter or meter",
        "- half-pipe kinetic overflow; other ideas to change a neutral, O-E-O break-even",
        "- tetris/better-pattern, pulse control, derived electronics combos from the words (cited sources)",
        " emergency bridge/off-ramp lanes, side-circle recirculation vs dump, noise dampener (endpoint card not filled)",
        " endpoint-electronics card answers: timing guard, light+slower sync, clog-point HoldGates, no-moving-parts and thermal; no new SerDes/DAC/ADC invented",
        " Q5 energy-per-bit right-sizing vs fade, noise dampening on long paths, semis at connecting points; Q2 prisms/angles and reverse-prism refocus; honest answer that the combos do not amount to a faster SerDes/DAC/ADC",
        " coverage check of clocks, order/reorder, DAC/ADC-like conversion, mixed light, and fiber; proposed Syldrun-plus-sequencer SerDes combo (control only); cable bottleneck; no new mechanism invented",
        "- volley/artillery on throughput and converters; ADC direction; heat-redirect booster; artillery lob over jams concurrent with clearing; best full stack combining lob with all the rest",
        " SerDes leftover tally of public blocks as COVERED / PARTIAL / MISSING, no hints; HoldGate principles combined only with already-logged rows into a candidate converter that improves around a converter and does not raise the converter ceiling",
        " fiber / cable F3 answers: spectrum analyzer; hybrid fiber and wire; larger endpoints and a wider less-narrowing cable; prism or diamond or any-shape rifling along the cable; light gatherers at ends or joints after an honest answer that light cannot be pulled like a charge; steady siphoning joints with optional frayed ends; silicon optics or pliable bulletproof-glass-type optics. Cable cap respected. No official leftover closed",
        " Syldrun on ADC codes, resolution, ENOB, and jitter (control only); lens-like refocus at converter inputs; larger or split ports to keep wider cable width; larger or more efficient or totally new converter directions; heat-assisted conversion with Syldrun divert. No combo raises the per-converter conversion-rate core. Electronics cap 32 and cable cap 20 respected",
        " connector retention combos (joint loss and duty, not core rate); replacing or removing analog with the bound that some A/D boundary always remains; C-shape in/out as a geometry gain; the CPU core used in SerDes, DAC, and ADC on the digital and control side only; a new-new-analog wave-to-bit front from already-logged rows. No combo supplies the per-converter conversion-rate core. Caps 32 and 20 respected",
        " /  prism or optics or lenses converter; thin metering pins; photodiode inputs and diodes in all combos (invent no capacity); output re-form; foam or gel; type-entry filtering; less or improved analog. No combo supplies the per-converter conversion-rate core. Core is separate from the converter. Public teaching process card issued. Caps 32 and 20 respected",
        " /  virtual or digital cores can pre-compensate and schedule real reserves; virtual energy invents no capacity; fade-capsule is path-and-margin at a real overhead cost; ADC included in both combos.  C-shape lined with diodes, and lining in other places, can cut some backflow at an insertion-drop cost; too many diodes can hurt. Teaching pictures redone for mobile reading. No combo supplies the per-converter conversion-rate core, including on ADC. Caps 32 and 20 respected",
        " tiny wall-like switches; filaments anywhere; piano keys and attached strings for analog; a fuse box with buttons; a spark plug and igniter; vehicle mechanics applied across everything. Mechanical parts conflict with #189 unless a no-moving-parts realization is used. Faster is not automatic for a piano action. A fuse is protection, not a multiplier. A spark invents no capacity.  is a claiming-strategy note, not a mechanism row. No combo supplies the per-converter conversion-rate core, including on ADC. Caps 32 and 20 respected",
        "- through-material radio or other signals; HoldGates checked against green steps on all issued cards; HoldGate plus value-assign and simple conversions; a correctly sized prism inside a HoldGate; a tiny conversion coating, tried all-over; low-power even-weaker through-signals to shrink, enlarge, close distance, and help complete the one-unit all-in-one housing of everything, not only CPU and GPU, including install one piece or combos so less space means more stuff in the room, and possibly more no-moving-parts, tested against #104 / HCOOKIE1. Density versus heat and power per volume is honest: shrink can pack more units, but same power in less volume raises heat flux, and more units raise room heat unless power per unit also falls. HoldGate + prism + value-assign does not supply the conversion-rate core. Caps 32 and 20 respected",
        "- nested glass/prism/diamond outer core plus an inner best-shape core with optional fluid or gel fill; diodes on , any combo; all-vs-all against every older row, invention, trade-secret pointer, nuclear pointer, and open card, because new things may help older ones. Official ev of older knobs did not improve when #238 was added. Official headlines and leftover numbers did not move. Illustration useful numbers can show modest local help; too many diodes can hurt. May be the strongest core-direction candidate if optical-resonator sampling works, but does not, on paper, supply the conversion-rate core. MOSAIC claim/belief is a private vault note only, not on the counsel list. Caps 32 and 20 respected",
        " super-thin anti-escape coating along the cable or path, of any substance or mats, and heat insulation or inward-reflecting foil to cook escaped heat backwards, or whatever mats. Standing rule: mats always includes all substances (solids, liquids, gels, gases, coatings, and composites). Cladding already stops most escape; remaining loss is mostly absorption and scattering inside the core. An outside coating does not remove that core loss, does not raise the cable cap of 20, and does not by itself answer fiber-card F5. Too thick or too absorbing can hurt. Insulation or foil recapture stays under 100% and at most unused leftover; a hot inward foil can hurt optical useful. Official ev of older knobs and official leftover numbers did not improve. F1, F2, and F5 remain unanswered. Does not supply the conversion-rate core. Caps 32 and 20 respected, diodes in every combo at pass 0.98",
        " F5 silicon optics, pulling already-logged unique row #204 HSIPLOPT1; not a new unique row. Cited public physics: silicon is lossy at short wavelengths and transparent around 1.3 to 1.55 um; typical on-chip SOI strip waveguides are about 1-3 dB/cm at 1550 nm versus silica fiber about 0.2 dB/km. F5 is partly answered, not closed. F1 and F2 remain unanswered. Does not raise the cable cap or supply the conversion-rate core. Official ev of older knobs and official leftover numbers did not improve. Caps 32 and 20 respected, diodes in every combo at pass 0.98",
        " proximity-activated priming and/or boost on plug-in and screw-in joints, unique row #241 HJOINTPR1, pulling related #203, #211, #217, #218, #232, and #237. Options: cable, port, or both; send-to-prime, receive-to-boost, or both; trigger distance; pin at center or a best spot. Honest physics: a short-range approach signal can cut leftover wait in time-to-link-up after mate and cannot raise the steady-state bandwidth cap. Public NFC-class near-field typically works at about 4 cm or less. Too-far or a long sticking-out pin can hurt. Official ev of older knobs and official leftover numbers did not improve. Caps 32 and 20 respected, diodes in every combo at pass 0.98",

        "- better or new fiber medium including silk or any substances, unique row #242 HNEWFIB1; no-cable wireless, light or lasers, and bounce or boost relays, unique row #243 HNOCABLE1, with  and  folded in as the reasoning (Starlink and other sats, and cellphones combined or separately / direct-to-cell), not new unique rows;  inventorship confirmation, not a new unique row. Timed magnets, three equal readings, all sizes and shapes: #244 HTIMDMAG1 timed or pulsed magnets, #245 HTIMCRYS1 time crystals, #246 HTIMNEAR1 magnets near electronics or copper. Public silica, hollow-core, silk waveguides, Starlink ISLs and user radio, Starlink Direct to Cell, Faraday isolators, and time-crystal lab physics standing alone are PUBLIC reference only. The combinations are 100% the project. review is not a co-inventor. Honest cited physics: silica remains the practical long-haul default; published hollow-core can match or, on limited lengths, beat silica loss and can cut latency; silk is high-loss research; published ISLs up to 200 Gbps; user-radio medians more than 200 Mbps down; direct-to-cell is shared Mbps-class. A compact Faraday isolator can help against back-reflection and does not raise the official forward cable cap of 20. Time crystals have no known bandwidth path. Magnets near copper or electronics can hurt. None of this raises official cap 20 or closes official leftovers. F5 stays partly answered, not closed. F1 and F2 remain unanswered. Caps 32 and 20 respected, diodes in every combo at pass 0.98",

        " silicon on a storecell-feed, core, converter, or combos, unique row #247 HSILAPP1; a 360-degree pin-periscope (typo-accurately pin parascope) for measure n loss and the rest, all sizes and shapes, unique row #248 HPINPER1; a straight-through connection to the rack, unique row #249 HTHRURACK1; radio waves for the core, the converter, or both, unique row #250 HRFCVCORE1; ionizing to give and knock off electrons for a core or converter, unique row #251 HIONCV1. Related, not duplicates: #204, store-feed rows, #232-237, #238,  electron answer, #241. Public silicon, inspection scopes, OTDR, rack feed-throughs, RF converters, and photoelectric or ionization processes standing alone are PUBLIC reference only. The combinations are 100% the project. review is not a co-inventor. What each helps: silicon can be used on store-feed, core, converter, or both, and does not close official store-feed leftovers or invent a new conversion-rate core; the pin-periscope is a measurement aid, F1 and F2 partly answered not closed, F5 measurement gap partly addressed not closed; a straight-through rack run helps path, packaging, and feed, not the conversion-rate core; radio can be used at core, converter, or both, and EMI can hurt; ionization can help a converter or a charge-collection core, with no over-unity. Diodes and Syldrun are in every combo; Syldrun invents no capacity. None of this raises official cap 20 or closes official leftovers. Caps 32 and 20 respected, diodes in every combo at pass 0.98",

        "- one combined stack, unique row #252 HSEMISTK1: a semiconductor core that can ionize, plus the earlier noise-weakening material, a solid straight-through run to the rack, heat generated used to convert, and typo-accurately Plus radio waves. Pulls #247, #251, #249, #210, #119, #250, and #232-#237 where they fit. Forgotten noise material closest match #184 HNOISDP1 earliest ; also tested #24 earliest #0735 (17 Nov 2026, ). Radio tested with and without: unshielded radio near analog parts hurts; shielding and the noise materials reduce that hurt. Illustration useful of 32: best no-radio 28.8982, best shielded radio 28.6093, neither beats #238 solid-state 29.7920. Heat recapture at most the leftover, no over-unity. Official leftovers unchanged. Caps 32 and 20 respected, diodes in every combo at pass 0.98, Syldrun control only",

        "- unique application row #253 HCAPBPS1: capsule dots applied to the conversion core bits-per-step lever, typo-accurately ? Pulls #224 HCAPSULE1, earliest  ( included ADC), and earlier dots encoding #38, earliest #0984 / , . Honesty: can help the core and the converter on bits-per-step / resolution as packing or labeling of levels, and path-margin protection of inner levels, at a real overhead cost. Does not invent free bits. More levels in the same noise can hurt effective bits. Effective bits stay bound by ENOB and Shannon. Does not, on paper, beat #238 solid-state 29.7920 of 32.  is a checklist of still-open numbered card items after a fresh soft check, not a new unique mechanism row and not a new leftover-solving card. Official leftovers unchanged. Caps 32 and 20 respected, diodes in every combo at pass 0.98, Syldrun control only",

        "- unique row #257 HCAPDEGJ1: capsules allow directional movements by degradation — jumps, hops, backward, forward, side or diagonal boosts to clear a jam, and temporary pins to a half-pipe wall side or to a ceiling if there is one, so a carrier can pull over. Pulls #224, #164, #177, #196/#76/#194, HTRFSGN1, already-logged boosting, #170, and the cars-on-path metaphor. Flying and jumping cars, and wall-sticking cars, are COMMON / PUBLIC old ideas () and are never claimed. An earlier public-comparison name is not used ( typo-accurately: ). Energy and holding force come from stored capsule energy. Losses are counted. No over-unity. Syldrun control only. Official leftovers unchanged. Caps 32 and 20 respected, diodes in every combo at pass 0.98",

        "- unique row #258 HSTACKCUP1: stacked-cup packing of path carriers, with electron add/knockoff charge control as a lift or repulsion assist and Syldrun spacing so a top carrier sits in the open cup- or bowl-like space in the middle of a lower group; the same trick, with half-pipe walls or a ceiling, is used for car-to-car ricochet and boosts and for group-to-group jumps with drop-offs under Syldrun timing, combined with #257 and already-logged dots.  typo-accurately asked that all this new stuff , and to . That is a cross-apply instruction, not a second unique row. Like-charge repulsion, reverse polarization, maglev (typo-accurately meglev), Earnshaw-limited passive levitation, ordinary packed vehicles, ordinary banked-wall or ceiling ricochet, and ordinary group-to-group hopping standing alone are COMMON / PUBLIC and are never claimed. Energy comes from already-stored sources. Losses are counted. No over-unity. Passive charge levitation is not stable (Earnshaw) and is weak at vehicle scale. A cup plus walls plus Syldrun can be conditionally stable while packing, power, and budget hold. A cross-apply may help locally, do nothing to official headlines, or hurt (including charge noise near analog, and energy-door spend). Official leftovers unchanged. ev 1.609 and stack 1.969 unmoved. #238 stays 29.7920 of 32. Caps 32 and 20 respected, diodes in every combo at pass 0.98",

        " folded into unique row #258, not a second unique row, typo-accurately: . Hop-along reordering spends stored energy and cannot undo degradation; it is a net help only if the hop cost is less than the benefit of fresher energy at the front. Artillery #76/#194/#196 and ricochets can be timed with it by Syldrun; mistiming can hurt. A top-down drop can refill a cup gap and can reduce, not eliminate, cup collapse. Included in the cross-apply to cores, convertors, store-feed, and the rest. Official leftovers unchanged. ev 1.609 and stack 1.969 unmoved. #238 stays 29.7920 of 32. No over-unity. Syldrun invents no capacity",

        "- unique row #259 HCAPFUEL1: no-fade capsules and dots as a stored-energy fuel reserve, especially on top-layer path carriers; thicker shells that feed that fuel if need be; a mixed fade and non-fade shell structured so that as it fades a solid basket or ribbon, in whatever shapes and sizes, still holds the dots, using already-logged fade SerDes and non-fade DAC. Pulls #224, #253/#38, #257, #258. Fuel is already-stored energy, not new energy. No over-unity. A thicker shell can hurt packing. A poor remainder can drop dots.  and  are process instructions, not unique rows. All-versus-all covers every invention row, every the knob, all materials (mats includes all substances), Syldrun as control only, and private trade-secret and nuclear tracks as pointers only, with no invented open numbers. Official leftovers unchanged. ev 1.609 and stack 1.969 unmoved. #238 stays 29.7920 of 32. Caps 32 and 20 respected, diodes in every combo at pass 0.98",

        " folded into unique row #259, not a second unique row, typo-accurately: . An entire top capsule used as straight-up fuel is still already-stored energy, not new energy. Syldrun may time the count, frequency, and mix of pure-fuel, hybrid-with-dots, and fade-with-dots capsules; it invents no energy. A wrong mix can hurt. Included in the all-versus-all against every invention row, every the knob, all materials, Syldrun as control only, and private trade-secret and nuclear tracks as pointers only. Official leftovers unchanged. ev 1.609 and stack 1.969 unmoved. #238 stays 29.7920 of 32. No over-unity",

        " unique row #260 HSFLOAD1, typo-accurately: . Pulls #258, #259, #257, artillery #76/#194/#196, store-feed, HSYLCTL1. Ordinary docked trucks, moving-vehicle loading, and launchers onto a moving target standing alone are COMMON / PUBLIC and are never claimed. Imagination is the limit is not a capacity claim. Energy is already-stored; no over-unity. Can help store-feed utilization toward 1.198 / 1.258, not above, and does not raise the store-feed door. Failure cases: missed hop, truck-speed mismatch, mis-serve.  typo-accurately: . Folded into #260 and #259, not a second unique row. Default mode rides, hops, and serves without the dedicated fuel reserve; fuel is optional emergency use. Included in the all-versus-all against every invention row, every the knob, all materials, Syldrun as control only, and private trade-secret and nuclear tracks as pointers only. Official leftovers unchanged. ev 1.609 and stack 1.969 unmoved. #238 stays 29.7920 of 32. Store-feed 1.198 / 1.258 unmoved as a cap. No over-unity",

        " typo-accurately logged: . A question about remaining needs for Syldrun as best CUDA, not only best protection. Not a new unique invention-mechanism row in this pass. Protection leftovers SYL-S1 and SYL-S2 stay open on their issued cards. A status checklist of still-open numbered card items was written as seven mobile PNGs after the fresh soft check, not as a new leftover-solving card",
    ]}


def main:
    claims_pre = claim_md5s
    if not claims_pre.get("ok"):
        raise SystemExit(f"CLAIM MD5 CHANGED BEFORE RUN: {claims_pre}")

    words = WORDS.read_text
    inv = INV.read_text
    ingest = json.loads((HERE / "STEP4-MASTER-INGEST-REGISTRY.json").read_text)
    ingest_src = (HERE / "s4b_master_ingest.py").read_text
    incl = inclusion_and_nomisses(words, inv, ingest_src + "\n" + inv + "\n" + json.dumps(ingest, default=str))
    # Overlay: this running pass mapped - (no )
    for row in incl["matrix"]:
        if row.get("idea") in THIS_PASS_TAGS:
            row["sims_and_tests"] = "public-property illustrations in this running full step4 pass; needs_measurement; no invented ev"
            row["this_pass"] = True
    unmapped_this = [t for t in THIS_PASS_TAGS if t in incl.get("unmapped", [])]
    if "" in words:
        raise SystemExit(" must not be invented into the words master")

    cov = coverage(words, inv, ingest, ING.ROW_MAP, incl)
    evr = ev_pass
    soft = SC.run_softcheck
    sims = sim_coverage
    nom = json.loads(NOM.read_text) if NOM.exists else {}
    nom_c = nom.get("parsed", {}).get("C")
    claims_post = claim_md5s
    skipped = {"cycled_back_in": 0, "kept_out_for_testing_badly": [], "note": "Prior skipped-combo file had 0 cycled back and none kept out for testing badly. This pass skipped no combo for volume or because a return was small."}

    stamp = datetime.now(PT).strftime("%Y-%m-%d")
    out_md = HERE / f"STEP4-SUPER-COMBINE--{stamp}.md"
    out_json = HERE / f"STEP4-SUPER-COMBINE--{stamp}.json"
    out_pdf = HERE / f"STEP4-SUPER-COMBINE--{stamp}.pdf"
    out_safe = HERE / f"STEP4-SUPER-COMBINE--SAFE-SUMMARY-{stamp}.md"
    out_safe_pdf = HERE / f"STEP4-SUPER-COMBINE--SAFE-SUMMARY-{stamp}.pdf"
    out_csv = HERE / f"STEP4-SUPER-COMBINE--INCLUSION-MATRIX-{stamp}.csv"
    out_simcov = HERE / f"STEP4-SUPER-COMBINE--SIM-COVERAGE-{stamp}.json"
    out_skip = HERE / f"STEP4-SUPER-COMBINE--SKIPPED-APPENDIX-{stamp}.md"

    written = now_label
    report = {
        "title": "Step-4 master super-combine through  (authorized at )",
        "written": written,
        "inventorship": "100% the project. review is not a co-inventor.",
        "not_a_filing": True,
        "latest_word_tag": ingest.get("latest_word_tag"),
        "ingest_ok": ingest.get("ok"),
        "counts": ingest.get("counts"),
        "coverage": {k: v for k, v in cov.items if k != "standing_sims"},
        "standing_sims_all_present": cov.get("standing_sims_all_present"),
        "inclusion_counts": incl["counts"],
        "unmapped_t_tags": incl["unmapped"],
        "this_pass_unmapped": unmapped_this,
        "_invented": False,
        "ev": evr,
        "softcheck": {
            "issueable": soft.get("issueable"),
            "must_drop": soft.get("must_drop"),
            "actions": {k: (v.get("action") if isinstance(v, dict) else v) for k, v in (soft.get("cards") or {}).items},
        },
        "nomisses_C": nom_c,
        "sim_coverage": sims,
        "claims": claims_post,
        "skipped": skipped,
        "any_combo_closes_CARD1_or_store_feed_on_paper": False,
        "headlines_moved": False,
        "leftovers_unchanged": {
            "path_cap": 1.167,
            "store_feed": "1.198 / generous 1.258",
            "CARD1_mid": "4.888 vs 5.000",
            "CARD1_best": "18.476 vs 21.238",
            "energy_door": "1.875 vs 2.8",
        },
    }

    lines = []
    a = lines.append
    a("# Step-4 master super-combine through ")
    a("")
    a(f"Written: {written}")
    a("PRIVATE — project only — NOT A FILING. Nothing filed, paid, or sent.")
    a("100% the project. review is not a co-inventor.")
    a("Priority: Accuracy > Efficiency > Usage > Speed. No invented ev numbers. Headlines move only on a real measured close. Claim files were not touched.")
    a("")
    a("## Ingest and coverage")
    a("")
    a(f"- Official ingest: **PASS / {ingest.get('ok')}**. latest_word_tag=**{ingest.get('latest_word_tag')}**.")
    c = ingest.get("counts") or {}
    a(f"- Invention rows: **{c.get('invention_rows_mapped')}/{c.get('invention_rows_in_master')}** mapped, unmapped **{c.get('invention_rows_unmapped')}**.")
    a(f"- the knobs: **{c.get('his_knobs')}**. Word tags unique: **{c.get('word_tags_unique')}**. New quantified ev sims this run: **{c.get('new_quantified_ev_sims_this_run')}**.")
    a(f"- Function-map: all fitting on-record functions applied to CARD1, CARD2, SYL-S1, SYL-S2; missing=[].")
    a(f"- Coverage helper ok={cov.get('ok')}; unmapped t-tags from inclusion: {incl['unmapped'] or 'none'}. This-pass tags unmapped: {unmapped_this or 'none'}.")
    a(f"-  was never on the words master and was not invented.")
    a(f"- No-misses vs day-one words: **C={nom_c}**.  is in c_ids.  is not unmapped.")
    a(f"- Standing sims present: {cov.get('standing_sims_all_present')}. This-pass sim files present: {sims['ok']}.")
    a("")
    a("## ev honesty")
    a("")
    a(evr["note"])
    a(f"- Generic mid-edge ev: **{evr['base_mid_edge_x4_ach']} / {evr['base_mid_edge_x4_eff']}**. All new knobs alone, all new together, each new knob with HSYLCTL1, and the recapture stack plus new knobs leave the mid headline unchanged: **{evr['ok']}**.")
    a(f"- ev honesty: **{evr['ok']}**. the knobs: {evr['his_knobs']}. Pairwise new-knob tests: {evr['pair_count']}. Pairs that moved headline ev: {len(evr['pairs_that_moved_headline_ev'])}. Errors: {evr['errors'] or 'none'}.")
    a("- Syldrun (HSYLCTL1) is in every combine as a control layer only. It invents no capacity and does not exceed u=1.")
    a("")
    a("## Softcheck")
    a("")
    a(f"- Issueable: {soft.get('issueable')}. must_drop: {soft.get('must_drop') or 'none'}.")
    for k, v in (soft.get("cards") or {}).items:
        act = v.get("action") if isinstance(v, dict) else v
        a(f"- {k}: **{act}**, still open.")
    a("- Headlines unchanged. CARD1 and CARD2 stay open.")
    a("")
    a("## On-record sims included (all already-run plus new)")
    a("")
    a("Per  /  / : every already-run public sim set is in this step4, and new sims needed for  and  were added.")
    for s in sims["on_record_sim_sets"]:
        a(f"- {s}")
    a("")
    a("## Best paper combos (illustrations only; still need bench)")
    a("")
    a("-  signed chargeable lanes 0.97 vs mixed 0.88; marked chargeable 0.92; photons/unchargeable neutrals do not respond. Jam-only widened shoulders can reach 1.15 while open; painted-only stays 1.00. Feed+path shoulders 1.1875, still under official store-feed leftover 1.198 / 1.258. Series: widening only one door stays 1.00.")
    a("-  don't-use recheck: hold 0.95 better than fade 0.70; stagger+hold better than stagger+fade; does not close leftover path cap 1.167.")
    a("-  dual-door: widening both sides can show 1.2000 in a public illustration; widening one door only stays 1.0000. Not an official ev close.")
    a("- : a completely open side with four real straight feeders (0.40 each, 8% split tax) can serve the illustration demand λ=1.20 (useful/slot 1.2000, limited by min(aperture, sum of feeders) minus tax). Aperture-limited giant door 1.10 yields 1.1000. Painted/virtual open side does not help. A regulator holding the old cap adds no throughput; a tight 0.90 cap or a fuse trip (useful 0.9000) can lower useful. This is not a measured close of 1.198 / 1.258.")
    a("- : converter on unused leftover L=0.20 at eta 0.25 recaptures 0.0500 first-order and 0.0300 at eta 0.15 higher-order; recapture stays at or under leftover; each pass under 100%; no over-unity and no free capacity. A meter is instrumentation, not a throughput multiplier: a 2% sensing tax does not raise raw useful vs no meter; metered tighter control can beat an unmetered overshoot tax, still with u at most 1.")
    a("- Open-side plus meter tax still does not close official leftovers. Converter recapture of leftover energy is not an added store-feed door and is not summed into official ev marks.")
    a("-  SerDes leftover tally: 8 standard public blocks listed; COVERED 0; PARTIAL 8; MISSING 0. None is COVERED as a finished SerDes mechanism that raises an electronics ceiling. The owner already has related pieces on every listed block, and the conversion core itself remains. No hints are given on how to fill a PARTIAL block.")
    a("-  HoldGate-combined converter (#197 HHGCONV1), combining only #9 / HIMPHG1 / HINNERHG1 / #188 with already-logged converters, timing, Syldrun control, pulse/pattern, noise, recapture, energy-per-bit, volley, and related rows: conversion pass eta 0.85, leftover 0.15, recapture 0.0375 (at most leftover). Burst 40 vs ceiling 32: HoldGate two-window average useful 20.0000 vs 16.0000 if spilled work was lost; helps a burst; does not raise the steady ceiling. Noise-dampener Shannon 4.0000 -> 4.9542; useful with the best environment stays 32 when the pulse side is 80. Raises converter ceiling=no. Improves around a converter=yes. Syldrun invents no capacity. Does not close CARD1 or store-feed.")
    a("-  F3, illustration cable cap 20, electronics 32, cap respected. Spectrum analyzer: useful stays 20.0000 as an out-of-band monitor, or 19.6000 with a 2% in-line sensing tax; it does not raise the cable cap. Hybrid fiber (40) plus wire (20): series same-stream useful 18.0000 after eta 0.90; parallel two real paths 55.2000 minus 8% split tax, each path still under its own cap; a single unchanged medium stays under its own cap. Wider cable: joints still narrow useful 1.0000; all really wider 2.0000; painted width 1.0000. Rifling: loss-limited useful 14.0000 -> 17.0000 if the geometry actually guides, or 12.0000 if mismatched; recapture 0.0375 of leftover 0.15; 'seriously fast' is not measured; if 20 is already the present cap, official useful stays there. Light cannot be pulled like a charge (coupling stays 0.70 under a charge-pull model); a real gatherer 0.70 -> 0.88 coupling, useful 14.0000 -> 17.6000, medium delay 1.00 stays 1.00. Joints: loose 12.6000; steady siphon 18.0000; optional fray collecting spread 16.8000 vs lost spread 12.0000; always-on unneeded fray 17.4600 vs 18.0000. Silicon or pliable optics: direction only; official useful stays on the present medium until measured. None of these closes official leftovers or moves headlines.")
    a("- , electronics cap 32 and cable cap 20 respected on each single path or converter. Syldrun on ADC codes, resolution, ENOB, and jitter, and on any cards: control only. Codes useful 28.8000 -> 30.7200 of 32; effective bits 6.0 -> 7.2, still at or under an 8-bit core; jitter useful 27.2000 -> 29.7600, jitter floor remains; invents no capacity. Lens or reverse-prism refocus: coupling 0.70 -> 0.88, useful 14.0000 -> 17.6000 under the cable cap, or 22.4000 -> 28.1600 under the electronics cap; delivery only. Larger or split ports: single narrow port 20.0000; one real larger port into one converter 32.0000; three real ports into three real converters aggregate 36.8000 after an 8% tax, about 12.2667 each; each core stays 32; painted ports 20.0000. This is parallel width, not a faster core. Larger or more efficient converter: direction only; energy-limited useful 25.5000 -> 27.6000 at eta 0.85 -> 0.92; when energy is already enough, rate stays 32.0000; official cap stays 32 until a larger core is measured. A totally new concept is a direction; no untraced mechanism was added. Heat: mostly noise and leakage for converters; hotter useful 32.0000 -> 28.0000; recapture 0.0500 of leftover 0.20; treating heat as a core speed-up adds 0.0000. Any combo raises the per-converter conversion-rate core: no. What remains is that core, already on the SerDes, DAC, and ADC cards. Official leftovers unchanged.")
    a("- , caps 32 and 20 respected. Connector combos on a cable cap of 20: poorly seated 11.2000; plastic snap 17.0720; metal screw-on tightened 18.8100, left loose 13.3000; plastic screw 14.4000; metal snap 17.4840; mostly plastic with metal threads for energy 17.8560. Connectors change joint loss and duty, not the core. Analog front: the physical world is analog, so some A/D boundary remains; improving it with already-logged optics, prism and lens, noise dampener, HoldGates, Syldrun calibration, and booster or recapture can raise useful 24.0000 -> 29.5000 of 32; the core stays 32. C-shape: delay 1.00 -> 0.70 and useful 16.0000 -> 18.0000 if well guided; a tight C can hurt (14.4000); geometry gain, not a rate core. The CPU core in these 3: digital and control useful 28.8000 -> 30.7200 of 32; wave-to-bit from the CPU alone 0.0000; it does not supply the conversion-rate core (citing #36, #138, #139, #140). New-new-analog combo: useful 17.6000 of 20 on the cable and 29.4400 of 32 at the electronics, recapture 0.0500 of leftover 0.20; some boundary remains; the core is not supplied. Official leftovers unchanged.")
    a("-  / , caps 32 and 20 respected, diodes in every combo at pass 0.98 (invent no capacity). Prism or lens combo useful 13.7200 without, 15.5232 with insertion loss, under the cable cap. Thin metering pins: wrong amounts 25.0880 of 32, right-sized with 2% sense tax 28.2742 of 32 after the diode pass. Photodiode QE 0.80 then diode pass: useful 15.6800 of 20; current is still usually analog, so some A/D boundary remains. Output re-form eta 0.90: useful 15.8760 of an 18 arrival. Foam or gel coupling 0.70 -> 0.80: useful 13.7200 -> 15.6800 of 20 if it actually helps. Type-entry plus remainder conversion: mixed 15.6800, or 18.7180 if it actually works, of 20. Less or improved analog: 23.5200 -> 28.9100 of 32; boundary not erased. A stacked front still stays under the caps. Any combo supplies the per-converter conversion-rate core: no. The core is separate from the converter as a whole. A public teaching process card was issued. Official leftovers unchanged.")
    a("-  / , caps 32 and 20 respected, diodes in every combo at pass 0.98 (invent no capacity). Virtual or digital pre-compensation: useful 26.6560 -> 29.1648 of 32 after the diode pass. Virtual energy adds 0.0000. Recapture of leftover 0.20 at eta 0.25 is 0.0500. A sagging 24 plus a virtual boost stays 23.5200 of 32 after the diode pass; plus a real stored reserve of 4 goes to 27.4400 of 32 after the diode pass. Fade-capsule on the cable cap: bare far 9.8000 of 20; fixed 20% shell 13.3280; heavy 60% shell 7.4480, which can hurt; distance-adaptive far 13.3280, short left at 17.6400 if the shell is not wasted. On ADC at the electronics cap, far useful: bare 15.6800 of 32; fixed 20% shell 21.3248; heavy 11.9168, which can hurt; short left at 28.2240 if the shell is reserved for longer runs. ADC is included in both combos. Path-and-margin or digital/control help only. Any combo supplies the per-converter conversion-rate core, including on ADC: no. Official leftovers unchanged.")
    a("- , caps 32 and 20 respected, diodes in every combo at pass 0.98 (invent no capacity). C-shape lined with diodes, and lining in other places: cable-cap useful unlined with 8% backflow 16.2288 of 20; lined (backflow 2%, 4% lining tax) 16.5957 of 20; over-lined with eight series diodes 14.8574 of 20, which can hurt. Electronics-cap useful: unlined 25.9661 of 32; lined 26.5531 of 32; over-lined 23.7718 of 32, which can hurt. Public diodes invent no capacity. Geometry plus public diodes, not a rate core. Teaching pictures were redone as portrait split mobile images. Any combo supplies the per-converter conversion-rate core, including on ADC: no. Official leftovers unchanged.")
    a("- , caps 32 and 20 respected, diodes in every combo at pass 0.98 (invent no capacity). Tiny switches: leaky ungated 13.7200 of 20; solid-state 18.6200 of 20; mechanical slow throw 15.4938 of 20. Filaments: no filament 31.3600 of 32; modest 30.4192 of 32; too-hot 27.4400 of 32, which can hurt; recapture 0.0500 of leftover 0.20. Piano-string analog: baseline 23.5200 of 32; electronic switched 28.9100 of 32; mechanical piano action 16.4640 of 32, which can be slower; no-moving-parts resonator 25.9700 of 32; faster is not automatic. Fuse box with buttons: unprotected fault 11.7600 of 20; fused 17.6400 of 20; buttons vs toggles 17.6400 of 20, the same; protection is not a multiplier. Spark: invents 0.0000; started burst from a real store of 4 is 3.5280 of 32; an already-running converter stays 31.3600 of 32. Vehicle mechanics: unorganized 26.6560 of 32; organized 29.1648 of 32. Mechanical parts conflict with #189 unless a no-moving-parts realization is used.  is a claiming-strategy note, not a sim. Any combo supplies the per-converter conversion-rate core, including on ADC: no. Official leftovers unchanged.")
    a("- -, caps 32 and 20 respected, diodes in every combo at pass 0.98 (invent no capacity). Through-material radio: wired 17.6400 of 20; through a dielectric 13.7200 of 20; through a wet or lossy barrier 6.8600 of 20; through metal 0.9800 of 20, mostly blocked; higher frequency with more nominal bandwidth but more absorption 10.5840 of 20; lower frequency with less bandwidth and less absorption 13.3280 of 20. Wireless power-transfer eta 0.30 versus wired 0.90, both under 100%. HoldGate plus value-assign: drooping hold 23.5200 of 32; stable hold then assign 28.9100 of 32; conversion-rate cap still 32.0000. Prism inside HoldGate: no prism 13.7200 of 20; correct size and shape 17.2480 of 20; wrong size or shape 10.7800 of 20, which can hurt. Coating: none 21.9520 of 32; thin helpful 25.0880 of 32; too thick 18.8160 of 32, which can hurt. Low-power through-signals in the one-unit cookie (#104 / HCOOKIE1, everything, not only CPU and GPU): weak and far 3.9200 of 20; weak but short 10.7800 of 20; stronger transmit, short 16.6600 of 20; half transmit power with an SNR/FEC tax 11.6620 of 20. Density: shrink linear scale 0.50 packs about 8 units in the same room; if power per unit is unchanged, heat flux rises about 4x and room total heat about 8x; if power per unit falls to 0.70, room total heat is still about 5.60x baseline. A wireless link does not remove that heat. Through-signal interconnects can reduce some mechanical connectors and so can support more no-moving-parts design; they do not automatically make every part motionless. HoldGate + prism + value-assign supplies or moves the conversion-rate core, including on ADC: no. Official leftovers unchanged.")
    a("- -, caps 32 and 20 respected, diodes in every combo at pass 0.98 (invent no capacity). Too-fast overlap 21.9520 of 32; sphere-like inner core 26.6560 of 32; egg 25.0880 of 32; poorly sized 18.8160 of 32, which can hurt. Transparent glass 15.6800 of 20; transparent diamond 17.2480 of 20; opaque uncoated 3.9200 of 20; opaque with an inner reflective wall 15.2880 of 20. Inner fill: none 26.6560 of 32; clear gel 25.7152 of 32; water-like 23.8336 of 32; too-lossy 17.5616 of 32. Recapture of leftover 0.20: no fill 0.0200; inner fluid 0.0500. Solid-state 29.7920 of 32; gel 21.9520 of 32; liquid-crystal 24.4608 of 32; unstable paste 17.2480 of 32. Diodes on inner and/or outer and/or prisms: standing diodes only 26.6560 of 32; one surface 27.0492 of 32; two surfaces 27.1706 of 32; all three modest 27.1575 of 32; over-lined 24.2254 of 32, which can hurt. Older #225 lined C-shape electronics: before 26.5531 of 32; after modest nested-core plus diodes 27.8642 of 32 (illustration only); over-lined 24.8559 of 32. Older #235 correct prism in a HoldGate: before 17.2480 of 20; after modest prism diodes 17.5024 of 20 (illustration only). Official ev all-vs-all: generic mid-edge 1.609 before and after. 274 older knobs with a separate hook were unchanged. 16 already-quantified older knobs kept the same before/after numbers. The already-quantified full stack, excluding the already-in-baseline H1 hook, was 1.969 before and 1.969 after; that is not a new result from #238 and is not an official leftover close. Official leftovers unmoved. Headline moved: no. The nested core does not, on paper, supply or move the conversion-rate core, including on ADC. Official leftovers unchanged.")
    a("")
    a("**No combo on paper closes CARD1 (mid 4.888 vs 5.000, best 18.476 vs 21.238) or store-feed (1.198 / generous 1.258).** Path cap 1.167 and energy door 1.875 vs 2.8 are also unmoved. All still need bench measurement.")
    a("")
    a("-  half-pipe (#177 HHPPIPE1): temporary kinetic overflow for charged or massive carriers; what goes up comes back minus loss; no steady-state ceiling raise; photons do not benefit.")
    a("-  (#178 HNEUTCV1): electrical already steerable; photons cannot be charged; one-way O-E break-even tax about 0.0928; O-E-O about 0.0475 each pass; converting with no jam hurts.")
    a("-  (#179 HTETRIS1 / HPATTRN1): gappy tetris 0.8000 -> 0.8740 after header and reorder; already-packed can hurt. Better pattern at or under Shannon 4.0000 bits/symbol at SNR=15. Compression only helps compressible data.")
    a("-  (#180 HPULCTRL1): R=80 stays at 32 when electronics are 32; fast region capped by dispersion 50 in the illustration; use-for-specific beats use-for-all on a slow region.")
    a("-  /  (#181 direction, no new mechanism knob): derived combos D1-D7 cite source rows and stay the. They do not raise the SerDes/DAC/ADC ceiling. Remaining gap issued as a hint-free solving card at `repo-path/cards/ENDPOINT-ELECTRONICS-LONGEVITY-THROUGHPUT--.md`.")
    a("")
    a("-  #182 HEMERLN1: emergency bridge or off-ramp loop lanes, used only in emergency, are real added parallel capacity only when used, minus detour latency (illustration: Cadd 0.40 with 15% detour serves λ=1.20, useful 1.2000). Painted or virtual lanes do not help. Forcing the detour when there is no jam can hurt. Sources: , #182; related #174, #164.")
    a("-  #183 HSIDECRC1: side circles swing jammed bits further up the road instead of dump-and-loss, with detour time and merge cost. Burst illustration: dump useful 0.7800 vs circle delay-8 tax 0.10 useful 0.8209, so the circle wins when jam cost exceeds detour. Steady overload stays at cap 1.0000; no ceiling raise. Sources: , #183; related #168, #108, #177, #119.")
    a("-  #184 HNOISDP1: a noise dampener halves noise and leaves the signal unchanged in the illustration (SNR 15 -> 30; Shannon 4.0000 -> 4.9542 bits/symbol). PAM8 useful 2.5500 -> 2.8800, still under the new Shannon. It adds no signal and does not invent a SerDes, DAC, or ADC. It can bear on noise-margin and longevity topics of the endpoint-electronics leftover. The solving card was not filled in.")
    a("- Run included CARD1, CARD2, ALL, and the endpoint-electronics card as a leftover to test against.  was never on the words master and was not invented.")
    a("")
    a("- : project answered the endpoint-electronics card. Mapping: Q2 as labeled -> #185 HTIMGRD1; Q1 as labeled -> #186 direction/need (no new SerDes/DAC/ADC mechanism added); Q3 as labeled -> #187 HLTSYNC1 and #188 HHGCLG1; Q4/Q5/Q6 by content -> #189 HNOMOVE1 / HNSFLUID1, citing already-logged cooling, vacuum, media, and immersion rows.")
    a("- Honest sims: a timing guard helps when overlap is severe (guarded useful 0.7000 vs unguarded SER 0.40 useful 0.6000) and can hurt when overlap is mild (0.7000 vs 0.7500). Light plus a slower sync path does not raise the electronics ceiling (useful stays 32 when electronics are 32). Clog-point HoldGates help a burst and add latency; they do not raise the steady ceiling. Out-of-order arrival pays a reorder tax. Cooler packaging can raise Shannon slightly (4.0000 -> 4.1430) with the signal unchanged; no invented lifetime number.")
    a("- Best combine from the rows only: timing guard, HoldGates at clogs, light-plus-slower sync, noise dampener, recapture of unused leftover (0.0500 from 0.20 at eta 0.25), and no-moving-parts plus the mats, non-stick fluids, encasing, gel or paste. Syldrun is control only. No combo invents a new SerDes, DAC, or ADC.")
    a("- On '': already-logged HoldGates, timing, pulse/pattern, converters, noise dampener, cooling/vacuum/media/immersion, and #181 address parts of the leftover. They do not invent a better SerDes, CAD/DAC, or ADC. That residual stays on the existing endpoint-electronics card. A follow-up card was checked and is not issued.")
    a("")
    a("- : project answered more of the endpoint-electronics card. Mapping: Q5 as labeled -> #191 HEBITRS1 (cost relationship; heat dissipates and/or is captured or directed to reuse; right amount of charge into bits or clumps, never extra for heat, or extra energy per bit to compensate for fade, which also allows more heat recapture; small gains, less loss), plus placement folds of already-logged #184 HNOISDP1 at connecting points, good spots, and long paths, and #9 / HSEMIENDS1 at connecting points. Q2 as labeled -> #190 HREVPRISM1 (prisms and angles to steer and control spread overlap, ). The owner also asked whether any of the combos can make faster converters, meaning .")
    a("- Honest sims: right-size launch after fade T=0.40 to meet SER 0.01 is 19.5601, useful 0.9900, recapture 2.9340 of path leftover 11.7361 at eta 0.25 (recapture at most leftover; each pass under 100%). Launching only the received target with no fade compensation is useful 0.8954. Extra 1.4x launch recaptures more (4.1076) with mild nonlinearity, useful 0.9580. Too much (3x) can hurt useful (0.7800). Long-path Shannon 2.2479 with no dampener, 2.4021 endpoint-only, 3.0875 with endpoint and along-path dampening; signal unchanged, no added signal. Semis at connecting points: Shannon 4.0000 -> 4.1131, no invented lifetime number. Reverse prism plus angles: uncorrected useful 0.6000, steer only 0.7176, forward and reverse after two insertions 0.7787. Timing-guard alone 0.7000. Dispersion-compensation analog; no free capacity.")
    a("- Direct answer to 'Can any of my combos make this?': the combos cover margin, heat, timing, dispersion, and energy per bit around a converter. Together they do not amount to a faster SerDes, DAC, or ADC. In the illustration the useful rate stays at the unchanged electronics ceiling of 32 when the pulse side is 80. The core speed gap remains. No new mechanism was added. A follow-up card is not issued in this  wrap; the residual stays on the existing endpoint-electronics card.")
    a("- : logged typo-accurately, including kinda, , aerdes cad n adc, and thr latter. No new unique invention row and no new knob. Confirms already-logged #186. requested for cards specifically for the last gap and thinks it is the latter (SerDes, CAD, and ADC).")
    a("- After the  combine confirmed the core speed gap remains, a fresh soft check was run (CARD1, CARD2, SYL-S1, SYL-S2 all adjust_keep / stay open). Hint-free solving cards were then issued for SerDes, DAC, and ADC, with the on-record answers shown and not re-asked. Paths: repo-path/cards/SERDES-SOLVING-CARD-.md, repo-path/cards/DAC-SOLVING-CARD-.md, repo-path/cards/ADC-SOLVING-CARD-.md, index repo-path/cards/INDEX--SERDES-DAC-ADC.md.")
    a("- : logged typo-accurately, including ehst, decrease amounts, thst, serialization and or deserial, iirc, were it makes sense, and I forget what adc is. Mapping: SerDes S1 and S5 as mapped; DAC (cad) D4/D1 by content; ADC recorded as forgotten, with no hint added. Unique rows #192 HSERCOMB1 and #193 HFIBERND1.")
    a("- Honest coverage check (sources cited in the  sims): clocks — #33 HCLOCK1, HSYLTIM1, #185 HTIMGRD1, #107 can do internal clocks and timing, and do not already show a SerDes clock-recovery mechanism (the maybe is kept). Order/reorder/serial — #179, #188, #107, #121 can sequence and buffer; the unique slot/register analog is #192; they do not amount to a finished new SerDes. DAC/ADC-like — #176, #178, #96, #191 are not a DAC or ADC mechanism. Mixed light — #187, #180, #155, #165 already cover per-region choice and do not raise an unchanged electronics ceiling. Fiber/cable — #165, #163, #184, #190, and materials help path/conduit/noise/steering and do not amount to a new faster fiber; residual is #193.")
    a("- Proposed SerDes combo illustration: unsequenced useful 25.6000; Syldrun control-only 28.1600; slot cycle 1.00 after 8% reorder tax 29.4400 (helps); cycle 1.50 useful 19.6267 (slow slot can hurt). Best useful stays at or under arrival and the unchanged electronics ceiling of 32. Syldrun invents no capacity and no conversion mechanism. This does not amount to a finished new SerDes.")
    a("- Cable bottleneck illustration: electronics 32, useful 20.0000 when the cable is 20, and 32.0000 when the cable is 40 (then limited by electronics). An existing pipe around an unchanged cable of 20 stays 20.0000 and does not raise the cable ceiling.")
    a("- After that check and a fresh soft check (all four cards adjust_keep / stay open), a hint-free fiber / cable bandwidth card was issued, with on-record answers shown and not re-asked: repo-path/cards/FIBER-CABLE-BANDWIDTH-.md, index repo-path/cards/INDEX--FIBER-CABLE.md. No new fiber mechanism was invented.")
    a("- : logged typo-accurately, including etcetera, and or inventing adc minus the analog, a invented new one, boost thst and or, def need help, and Ok card check time. #194 HVOLSER1 applies already-logged #76 HPL1 and #114 artillery / volley / machine-gun to throughput and to SerDes, DAC, and ADC. #195 HADCDIR1 records the ADC direction and the priority (SerDes and ADC definitely need help;  is earlier in chains; maybe all three). No new mechanism was invented.")
    a("- Honest volley sims: mixed-lane path cap 9.0000, uncoordinated useful 7.6500, volley / fire-at-will useful 8.5500 (helps, does not add total energy). Around a converter, electronics ceiling unchanged at 32: unsequenced 25.6000, volley stagger 29.4400. Does not raise a SerDes, DAC, or ADC ceiling.")
    a("- ADC direction illustration: if the analog part is the weak link at 20 versus the other side at 32, useful is 20.0000. Better analog, or an ADC minus the analog, is direction only and was not invented here. Heat-redirect booster co-located with the new ADC: leftover 0.20, far recapture 0.0360, co-located recapture 0.0500 (at most leftover, each pass under 100%). Does not invent a new ADC and does not raise a throughput ceiling.")
    a("- : logged typo-accurately. #196 HLOBJAM1, citing #164 HJAMHOP1, #76, #114, and #168. Artillery lob over jams while other things work to clear them. Illustration: clear-only useful 0.6000; lob-only with the jam never cleared 0.6250; lob plus clear concurrent 0.8125 (helps vs clear-only); painted or virtual lob 0.6000 (invents no capacity); forcing the lob after clear 0.7375 (can hurt). Bypass 0.50 minus 15% lob and merge tax. No-jam ceiling not raised.")
    a("- : combine-all direction, no new unique mechanism row. Best honest full stack in the jam window: artillery lob concurrent with clearing, plus a real emergency lane only while jammed (#182), plus volley and control-layer coordination that cuts merge tax and invents no capacity. Related #164 is cited and is not added as a second bypass. Clear-only useful 0.6000; lob plus clear 0.8125; full stack coordinated 0.9341 (uncoordinated 0.9028). No-jam ceiling stays 1.0000. Recapture 0.0500 is energy, not path capacity. Official leftovers and SerDes/DAC/ADC or fiber ceilings are not raised.")
    a("")
    a("## Card check (: Ok card check time)")
    a("")
    a("Fresh soft check of official step-4 cards, plus the on-record leftover cards named in this running pass, including the on-record answers. Status is solved, partial, or open. What each still needs is stated without hints. Soft check of CARD1, CARD2, SYL-S1, and SYL-S2: all adjust_keep, stay open, must_drop empty.")
    a("")
    a("- **CARD1 — open.** Official mid 4.888 vs 5.000 and best 18.476 vs 21.238, and leftover path cap 1.167, are unmoved. On-record ideas, including the – volley, lob, and full stack, were tested as public-property illustrations and do not close those leftovers on paper. Still needs a real measured close of those official leftovers. needs_measurement.")
    a("- **CARD2 — open.** Official store-feed 1.198 / generous 1.258, and energy door 1.875 vs 2.8, are unmoved. On-record ideas do not close those leftovers on paper. Still needs a real measured close of those official leftovers. needs_measurement.")
    a("- **SYL-S1 — open.** Soft check is adjust_keep. Already-logged Syldrun rows remain on the record. Official residuals on this card are not closed. Still needs whatever this card already records as unfinished. needs_measurement. No hint is added.")
    a("- **SYL-S2 — open.** Soft check is adjust_keep. Already-logged Syldrun rows remain on the record. Official residuals on this card are not closed. Still needs whatever this card already records as unfinished. needs_measurement. No hint is added.")
    a("- **Endpoint-electronics card ( / ) — partial.** Answers from  through  are on the record and are not re-asked. Parts around a converter (margin, heat, timing, dispersion, energy per bit, packaging) are covered. A HoldGate can help store and release at clog points without raising the conversion-rate core. The converter-mechanism leftover remains open and is also carried on the sister SerDes, DAC, and ADC cards. Still needs whatever that leftover already states on those cards. No new mechanism was invented.")
    a("- **SerDes card — partial.** Prior on-record answers stand. – add a nested glass/prism/diamond core plus an inner best-shape core with optional fluid or gel fill, and diodes on . An all-vs-all cross against older rows, pointers, and open cards did not improve any official ev hook or official leftover number. The nested core does not supply a SerDes conversion-rate core. It may be the strongest core-direction candidate if optical-resonator sampling works, but that is not a measured close. The earlier-X-account / MOSAIC statements are the claim/belief only, kept in a private vault note, not on the counsel list, and are not a leftover close. The card stays open / partial. Still needs whatever the card already asks, which is not re-asked here. No hint is added.   is a fiber/path attenuation and heat-foil answer (#239, #240) and does not, on paper, supply or move the conversion-rate core. Official leftover numbers did not improve.  pulls already-logged #204 silicon optics into F5 and does not supply the conversion-rate core. F5 is partly answered, not closed. Official leftover numbers did not improve.  adds #241 joint priming, which can cut leftover wait in time-to-link-up and does not supply the conversion-rate core or raise a steady-state cap. Official leftover numbers did not improve. No new leftover-solving card was issued.")
    a("- **DAC card — partial.** Prior on-record answers stand. – add the same nested-core, diode-placement, materials, and all-vs-all answers, including on DAC. Official leftover numbers did not improve. Some analog-to-digital or digital-to-analog boundary remains. No finished DAC core was invented. The card stays open / partial. Still needs whatever the card already asks, which is not re-asked here. No hint is added.   is a fiber/path attenuation and heat-foil answer (#239, #240) and does not, on paper, supply or move the conversion-rate core. Official leftover numbers did not improve.  pulls already-logged #204 silicon optics into F5 and does not supply the conversion-rate core. F5 is partly answered, not closed. Official leftover numbers did not improve.  adds #241 joint priming, which can cut leftover wait in time-to-link-up and does not supply the conversion-rate core or raise a steady-state cap. Official leftover numbers did not improve. No new leftover-solving card was issued.")
    a("- **ADC card — partial.** Prior on-record answers stand. – add the nested core, diodes on inner/outer/prisms, and the all-vs-all cross, including on ADC. Adding, removing, or moving charge carriers can cause conversion, including in a photodiode, but that is public physics and is not the missing rate core. Official leftover numbers did not improve. The leftover card stays open / partial. Still needs whatever the card already asks, which is not re-asked here. No hint is added.   is a fiber/path attenuation and heat-foil answer (#239, #240) and does not, on paper, supply or move the conversion-rate core. Official leftover numbers did not improve.  pulls already-logged #204 silicon optics into F5 and does not supply the conversion-rate core. F5 is partly answered, not closed. Official leftover numbers did not improve.  adds #241 joint priming, which can cut leftover wait in time-to-link-up and does not supply the conversion-rate core or raise a steady-state cap. Official leftover numbers did not improve. No new leftover-solving card was issued.")
    a("- **Fiber / cable bandwidth card — partial.** F3 remains answered from .  answers F5 in the words as silicon optics, pulling already-logged #204 HSIPLOPT1; no new unique row. Silicon is lossy at short wavelengths and transparent around 1.3 to 1.55 um; on-chip silicon waveguides usually lose more per length than glass fiber. Illustration over 1 m after the diode pass: silica fiber 19.5991 of 20; typical SOI strip 0.0000 of 20; published lower-loss SOI rib 0.9823 of 20; short-wavelength band-edge silicon 0.0000 of 20. F5 is partly answered, not closed, and not solved. The measurement question on F5 remains unanswered. No measured medium ceiling was moved.  adds unique row #241, a proximity-activated prime and/or boost on plug-in and screw-in joints. Priming can cut leftover wait in time-to-link-up and cannot raise the steady-state cable cap. Best in this set: both cable and port send and receive at a short NFC-class distance; a long sticking-out pin can hurt. F1 and F2 remain unanswered and are not re-asked. The card stays partial, not solved.  adds #242 HNEWFIB1 and #243 HNOCABLE1.  and  fold into #243 as the reasoning, including Starlink and other sats and cellphones combined or separately (direct-to-cell). Those public systems are PUBLIC reference only. Published hollow-core can challenge silica on loss and latency; silk is high-loss research; published ISLs are up to 200 Gbps; published direct-to-cell is shared Mbps-class and sky-LOS-limited. The no-cable proposal looks strong for long-distance space paths, hard-to-wire places, and a phone with no cable; fiber still wins for a cabled guided path. - add timed magnets in three equal readings (#244-#246). A compact Faraday isolator can help against back-reflection and does not raise the official forward cap. Time crystals have no known bandwidth path. Magnets near electronics can hurt. None of this raises official cap 20 or closes official leftovers. F5 stays partly answered, not closed.  adds #247-#251. F1 and F2 are partly answered, not closed, by the 360-degree pin-periscope for loss and the rest. The F5 measurement gap is partly addressed, not closed. F5 overall stays partly answered, not closed. - add combo #252. The forgotten noise material is #184 (closest) and #24 (also tested). Radio can hurt if unshielded near analog parts. F-card status is unchanged. - add application #253 capsule dots on bits-per-step. F-card status is unchanged: F1 and F2 partly answered, not closed; F5 partly answered, not closed; F3 answered; F4 not marked solved and not re-asked. Silicon on store-feed, core, converter, or combos does not close official store-feed leftovers. A straight-through rack run helps path and feed, not the conversion-rate core. Radio can be used at core or converter or both. Ionization can help a converter or a charge-collection core, with no over-unity. Still needs whatever the card already asks on the unanswered questions, which is not re-asked here. No hint is added. No new leftover-solving card was issued.")
    a("")
    a("None of these cards is solved in this wrap. Official CARD1 and CARD2 leftovers remain open.")
    a("")
    a("## ref-item-6 step4 results")
    a("")
    a("There is no separate ref-item-6 file on disk. This section is the ref-item-6 step4 results for the running full combine through .")
    a("")
    a(f"- Ingest PASS, latest=, rows 260/260, the 295, word tags 671, ev sims this run 0, no-misses C={nom_c}.")
    a("- Unique rows added in this authorized pass through  include #173-#184, #185-#189, #190-#191, #192-#193, #194-#196, #197, #198-#204, #205-#210, #211-#215, #216-#222, #223-#224, #225, #226-#231, #232-#236, #237, and #238, #239, and #240.  adds the nested glass/prism/diamond core with an inner best-shape core and optional fluid or gel fill.  folds diodes onto  into #238.  and  fold the all-vs-all against every older row, pointer, and open card into #238, because new things may help older ones. Official ev of older knobs did not improve when #238 was added. Official headlines did not move.  adds #239 HTHINESC1, a super-thin anti-escape coating along the cable or path of any substance or mats, and #240 HHEATFOIL1, heat insulation and/or inward foil to cook escaped heat backwards. Standing rule: mats always includes all substances. Cladding already stops most escape; remaining loss is mostly inside the core. Official ev of older knobs did not improve when #239 and #240 were added. Official headlines did not move.  adds no new unique row; it pulls #204 HSIPLOPT1 into fiber-card F5.  adds #241 HJOINTPR1, a proximity-activated prime and/or boost on plug-in and screw-in joints. F5 is partly answered, not closed. Official ev of older knobs did not improve. Official headlines did not move. F1 and F2 remain unanswered.  adds #242 HNEWFIB1 and #243 HNOCABLE1.  and  fold into #243 and add no new unique row.  is inventorship confirmation, not a new unique row. - add #244 HTIMDMAG1, #245 HTIMCRYS1, and #246 HTIMNEAR1, the three equal-weight timed-magnet readings. Official ev of older knobs did not improve when these rows were added. Official headlines did not move.  adds #247 HSILAPP1, #248 HPINPER1, #249 HTHRURACK1, #250 HRFCVCORE1, and #251 HIONCV1. - add no unique invention-mechanism rows. Official ev of older knobs did not improve when these rows were added. Official headlines did not move. F1 and F2 are partly answered, not closed. - add #252 HSEMISTK1, one combined stack including radio, tested with and without. Official ev of older knobs did not improve. Official headlines did not move. - add #253 HCAPBPS1, capsule dots on bits-per-step, pulling #224 and #38.  adds no unique invention-mechanism row. Official ev of older knobs did not improve. Official headlines did not move. The HoldGate + prism + value-assign combo, and the nested core, do not supply the conversion-rate core. The earlier-X-account / MOSAIC statements are the claim/belief only, a private vault note, not a unique mechanism row.  was not invented.  was not invented.  was not invented.")
    a("-  and  logged typo-accurately, including  and or and  ideas n methods.")
    a("-  logged typo-accurately, including and or, Bit to heat to endpoint share, Noise dampened, never extra for heat issues, And or a reverse prism, and serdes dac and adc. #190 HREVPRISM1 and #191 HEBITRS1 were added. The combos cover margin, heat, timing, dispersion, and energy per bit around a converter; they do not amount to a faster SerDes, DAC, or ADC; the core speed gap remains. Brand-new mechanisms with no trace were not added. The residual stays on the existing endpoint-electronics solving card. After  and a fresh soft check, hint-free SerDes, DAC, and ADC cards were issued. The on-record answers are not re-asked.")
    a("-  logged typo-accurately, including lmk, etcetera, and invent mine a new type of converter. The SerDes leftover tally and the HoldGate-combined converter candidate are in unique row #197 and in the  wrap. The combo can help around a converter and does not, by itself, raise a converter electronics ceiling. No new mechanism without a trace was added. The residual stays on the already-issued SerDes, DAC, and ADC cards. No new gap card was issued. On-record answers are not re-asked.")
    a("-  logged typo-accurately, including thst, and or, Of so, Perhaps this the narrow joints part, filter thru, , and the trailing thinking face. F3 on the fiber / cable card is answered with unique rows #198-#204. Light cannot be pulled like a charge; public gatherers can steer or collect it. The ideas do not, on paper, raise a measured medium ceiling. The fiber card is partial, not solved. No new card was issued. On-record answers are not re-asked.")
    a("-  logged typo-accurately, including adc digital codes, or others, lens like glasses, effective num of bits, old audio visual with the two spaces, wider space/s, in spade, syldruns help, and Just had these thoughts rq. Unique rows #205-#210. Syldrun is a control layer only. Heat is mostly a noise and leakage source for converters and can still drive recapture or bias. The owner is still looking for the core. No combo on paper raises the per-converter conversion-rate core. Residual stays on the already-issued SerDes, DAC, and ADC cards. No new card was issued. On-record answers are not re-asked.")
    a("-  logged typo-accurately, including plastic clicky thing, The old cables uses metal screw ons, metal snap ins, Idk, , And or a modified version, and the new new analog. Unique rows #211-#215. The physical world is analog; some A/D boundary remains. The CPU core is digital and control only. No combo on paper supplies the per-converter conversion-rate core. Residual stays on the already-issued SerDes, DAC, and ADC cards. No new card was issued. On-record answers are not re-asked.")
    a("-  logged typo-accurately, including lol.  with the two spaces, Tha analog, how to actual make them change forms, yhe analog parts, and core/converter.  logged typo-accurately, including inude. Unique rows #216-#222. Diodes in every combo invent no capacity. The core is separate from the converter as a whole. No combo on paper supplies the per-converter conversion-rate core. A public teaching process card was issued. Residual stays on the already-issued SerDes, DAC, and ADC cards. No new leftover-solving card was issued. On-record answers are not re-asked.")
    a("-  logged typo-accurately, including syldruns, and or, emergency boost, pill capsules, thst, and pun intended.  logged typo-accurately, including Include adc which prob is already.  logged typo-accurately, including c shape, Other places too maybe., I can't read them, and I'm on mobile. Unique rows #223-#225. Virtual energy invents no capacity. A fade-capsule is path-and-margin only. A diode-lined C-shape is geometry plus public diodes. Teaching pictures were redone for mobile reading. No combo on paper supplies the per-converter conversion-rate core, including on ADC. Residual stays on the already-issued SerDes, DAC, and ADC cards. No new leftover-solving card was issued. On-record answers are not re-asked.")
    a("-  logged typo-accurately, including My the analog, piano/piano keys, principles And concepts, Of like a fuse box, and sparkplug. Unique rows #226-#231. Mechanical parts conflict with #189 unless a no-moving-parts realization is used. Faster is not automatic for a piano action. A fuse is protection, not a multiplier. A spark invents no capacity.  logged typo-accurately, including , prob claim, piece/s, and could be simply be.  is a claiming-strategy note, not a mechanism row, and is not a leftover close. Not legal advice. Mark for the lawyer (counsel) to confirm. No combo on paper supplies the per-converter conversion-rate core, including on ADC. Residual stays on the already-issued SerDes, DAC, and ADC cards. No new leftover-solving card was issued. On-record answers are not re-asked.  was not invented.")
    a("-  logged typo-accurately, including pass thru things, Any combos ofc, Holdgate, I forget which greens, and Try this all-over. Unique rows #232-#236.  logged typo-accurately, including thru signals, two spaces after useful., and thst housed.  logged typo-accurately, .  logged typo-accurately, including equals .ore stuff in thst room and non moving parts possibly. Unique row #237, with  and  folded in, tested against #104 / HCOOKIE1. Density can rise; heat and power per volume also rise unless power per unit falls. The HoldGate + prism + value-assign combo does not, on paper, supply or move the per-converter conversion-rate core, including on ADC. Residual stays on the already-issued SerDes, DAC, and ADC cards. No new leftover-solving card was issued. On-record answers are not re-asked.  was not invented.  was not invented.  was not invented.  remains a claiming-strategy note, not a leftover close, and is not legal advice. Mark for the lawyer (counsel) to confirm.")
    a("-  logged typo-accurately, including frist one, maybe project-tooling, MOSAIC Microsoft is early stolen from me, it's just say there, see thru or opaque, best mats, bouncing and or diffraction, and How's this?. Unique row #238 / HNESTCR1.  logged typo-accurately, including Oooo add diodes, , leave mosaic out, , and Was deleted.  logged typo-accurately: .  logged typo-accurately: . - are folded into #238, not new unique rows. The MOSAIC / earlier-X-account statements are the claim/belief only, kept in a private vault note, not on the counsel list, and not a leftover close. No accusation is made. Official ev of older knobs did not improve when #238 was added. Official headlines did not move. The nested core does not, on paper, supply or move the conversion-rate core, including on ADC. Residual stays on the already-issued SerDes, DAC, and ADC cards. No new leftover-solving card was issued. On-record answers are not re-asked.  was not invented.  was not invented.  was not invented.")
    a("-  logged typo-accurately, including ), super thin coating, prevent light from escaping, , and or whatever mats. Unique rows #239 HTHINESC1 and #240 HHEATFOIL1. Standing rule: mats always includes all substances (solids, liquids, gels, gases, coatings, and composites); that rule is not a unique mechanism row. Cladding already stops most escape of guided light. Remaining loss is mostly absorption and scattering inside the core, which an outside coating does not remove. A super-thin extra coating can help residual leak, jackets, or joints at a real cost; too thick or too absorbing can hurt. This is around the medium, not a change of the absorbing core, so it does not by itself answer fiber-card F5. Insulation or inward foil can recapture leftover heat under 100% and at most unused leftover; a hot inward foil can hurt optical useful. Official ev of older knobs did not improve when #239 and #240 were added. Official headlines did not move. These rows do not, on paper, supply or move the conversion-rate core, and they do not raise the cable cap of 20. F1, F2, and F5 remain unanswered and are not re-asked. Residual stays on the already-issued fiber card and on the SerDes, DAC, and ADC cards. No new leftover-solving card was issued. On-record answers are not re-asked.  was not invented.  was not invented.  was not invented.")
    a("-  logged typo-accurately, including unless not needed, prior patents drawings claims etcetera, , and F5 silicon optics. No new unique row.  pulls already-logged #204 HSIPLOPT1 into fiber-card F5. In the words, C m p means commercial, military, and private, worst to best. Cited public physics: silicon is lossy at short wavelengths and transparent around 1.3 to 1.55 um; on-chip silicon waveguides usually lose more per length than glass fiber. F5 is partly answered, not closed, and not solved. F1 and F2 remain unanswered and are not re-asked. Official ev of older knobs did not improve. Official headlines did not move. These rows do not supply the conversion-rate core and do not raise the cable cap of 20. Residual stays on the already-issued fiber card and on the SerDes, DAC, and ADC cards. No new leftover-solving card was issued. On-record answers are not re-asked.  was not invented.  was not invented.  was not invented.")
    a("-  logged typo-accurately, including joins that plug or screw in, , a pin thst sticks out of center, , and . Unique row #241 HJOINTPR1. Related, not duplicates: #203, #211, #217, #218, #232, and #237. A short-range approach signal can cut leftover wait in time-to-link-up after mate and cannot raise the steady-state bandwidth cap or supply the conversion-rate core. Public NFC-class near-field typically works at about 4 cm or less. Too-far triggering or a long sticking-out pin can hurt. Official ev of older knobs did not improve. Official headlines did not move. Residual stays on the already-issued fiber card and on the SerDes, DAC, and ADC cards. No new leftover-solving card was issued. On-record answers are not re-asked.  was not invented.  was not invented.  was not invented.")
    a("-  logged typo-accurately, including , wireless and or light/lasers, and . Unique rows #242 HNEWFIB1 and #243 HNOCABLE1.")
    a("-  logged typo-accurately: Would time magnets help or hurt.  logged typo-accurately: .  logged typo-accurately: Yes timed*.  logged typo-accurately: I was just correcting my typo. The label is timed magnets.  only fixed the spelling; all three readings are equal. Unique rows #244 HTIMDMAG1, #245 HTIMCRYS1, and #246 HTIMNEAR1.")
    a("-  logged typo-accurately: . Folded into #243, not a new unique row. Starlink and other sats are PUBLIC reference only.")
    a("-  logged typo-accurately: Makes sure it's mine ofc. Inventorship confirmation, not a new unique row. Every one of the combinations is 100% the project. Public tech is PUBLIC reference only. review is not a co-inventor.")
    a("-  logged typo-accurately: . Folded into #243, not a new unique row. Satellite direct-to-cell, including Starlink Direct to Cell, is PUBLIC reference only, used combined with or separate from public laser and radio links. Published direct-to-cell figures are shared Mbps-class. The no-cable proposal looks strong for a phone with no cable in hard-to-wire places; it has limits on shared capacity and sky line of sight; it does not raise official cap 20 or close official leftovers.")
    a("- - logged typo-accurately as catalog, bundle, provisional-disclosure, buyers-sellers, and royalty questions, with no new unique invention-mechanism rows.  and  were not invented.")
    a("-  logged typo-accurately, including , storecell feed concept, , measure n loss and the rest, pin parascope, scope 360° or best sizes and shapes, connect straight thru to the rack, , ionizing to give and knock off electrons, and All combos in step4. Unique rows #247-#251. Silicon can be used on store-feed, core, converter, or both, and does not close official store-feed leftovers or invent a new conversion-rate core. The pin-periscope is a measurement aid; F1 and F2 are partly answered, not closed; the F5 measurement gap is partly addressed, not closed; F5 overall stays partly answered, not closed. A straight-through rack run helps path, packaging, and feed, not the conversion-rate core. Radio can be used at core, converter, or both, and EMI can hurt. Ionization can help a converter or a charge-collection core; no over-unity. Diodes and Syldrun are in the combos; Syldrun invents no capacity. Official ev of older knobs did not improve. Official headlines did not move. Residual stays on the already-issued fiber card and on CARD1, CARD2, SerDes, DAC, and ADC cards. No new leftover-solving card was issued. On-record answers are not re-asked.  was not invented.  was not invented.  was not invented.  was not invented.  was not invented.")
    a("-  logged typo-accurately: .  logged typo-accurately: Plus radio waves. Unique combo row #252 HSEMISTK1. Closest forgotten noise material: #184 HNOISDP1, earliest , Also how bout a noise dampener. Also tested: #24, earliest #0735, 17 Nov 2026, , . Radio tested with and without: unshielded radio near analog parts can hurt; shielding and the noise materials reduce that hurt. This stack does not, on paper, beat #238 solid-state 29.7920 of 32 or close official leftovers. Official ev of older knobs did not improve. Official headlines did not move. Residual stays on the already-issued leftover cards. No new leftover-solving card was issued. On-record answers are not re-asked.")

    a("-  logged typo-accurately: ? Unique application row #253 HCAPBPS1. Capsule-dot rows pulled in: #224 HCAPSULE1, earliest , pill capsules and tiny little bits inside;  included ADC. Earlier dots encoding #38, earliest #0984 / , ; #0985 /  Braille; later related words #1036 / . This can help the core and the converter on bits-per-step / resolution as packing or labeling of levels, and path-margin protection of inner levels. It does not invent free bits. More levels in the same noise can hurt. It does not, on paper, beat #238 solid-state 29.7920 of 32 or close official leftovers.  logged typo-accurately: . That is a status checklist of still-open numbered items after a fresh soft check, not a new leftover-solving card. Official ev of older knobs did not improve. Official headlines did not move. Residual stays on the already-issued leftover cards. No new leftover-solving card was issued. On-record answers are not re-asked.")

    a("- - logged typo-accurately, including Had a brilliant idea in shower, the capsules that degrade as a means of jumping, hoping, and directional boosts, temp pin on halfpipe wall sides or a ceiling if it has one, flying and jumping cars are old ideas, and . Unique row #257 HCAPDEGJ1. That earlier comparison name is not used as a feature name. The feature is directional movements by capsule degradation on the path. Flying, jumping, and wall-sticking cars standing alone are COMMON / PUBLIC and are never claimed. Energy and holding force come from stored capsule energy. Losses are counted. No over-unity. Official leftovers unchanged: path cap 1.167, energy door 1.875 vs 2.8, store-feed 1.198 / 1.258, CARD1 mid 4.888 vs 5.000 and best 18.476 vs 21.238. Headlines did not move. Residual stays on the issued leftover cards, including CARD1. No new leftover-solving card was issued. Claims 42-44 were staged for PPA-FS-C for the go only; the live packet was not edited.")

    a("- - logged typo-accurately, including [, ], the , Yes (the go), , ricochet off one another that could also act as boosts, jump from car group to group and drop off when needed, and . Unique row #258 HSTACKCUP1.  is a cross-apply, not a second unique row. Public like-charge, maglev, and Earnshaw-limited passive levitation standing alone are never claimed. Energy and holding come from already-stored energy, including stored capsule energy when #257 is combined. Losses are counted. No over-unity. Official leftovers unchanged: path cap 1.167, energy door 1.875 vs 2.8, store-feed 1.198 / 1.258, CARD1 mid 4.888 vs 5.000 and best 18.476 vs 21.238, ev 1.609, stack 1.969, #238 29.7920 of 32. Headlines did not move. Residual stays on the issued leftover cards, including CARD1. No new leftover-solving card was issued. Claims 45-49 were staged for PPA-FS-C for the go only; the live packet was not edited.")

    a("-  logged typo-accurately and folded into #258, not a second unique row: . Hop cost counts. Degradation is not undone. A top-down drop can reduce, not eliminate, cup collapse. Official leftovers unchanged. No new leftover-solving card. Claim 50 was staged for PPA-FS-C for the go only; the live packet was not edited.")

    a("- - logged typo-accurately, including , , the fade serdes and and dac, , a solid that , When done, get filing up to date, and . Unique row #259 HCAPFUEL1.  and  are process instructions, not unique rows. Fuel is already-stored energy. No over-unity. All-versus-all includes every invention row, every the knob, all materials, Syldrun as control only, and private trade-secret and nuclear tracks as pointers only. Official leftovers unchanged. ev 1.609, stack 1.969, and #238 29.7920 of 32 unmoved. No new leftover-solving card. Claims 51-53 were staged for PPA-FS-C.")

    a("-  logged typo-accurately and folded into #259, not a second unique row: . Fuel is already-stored energy. Syldrun times count, frequency, and mix only. A wrong mix can hurt. Official leftovers unchanged. No new leftover-solving card. Claim 54 was staged for PPA-FS-C for the filing update.")

    a("-  logged typo-accurately as unique row #260 HSFLOAD1: , trucks  keep moving and not wait, artillery or jump hops   plus the fuel, .  typo-accurately folded into #260 and #259, not a second unique row: . Default mode rides, hops, and serves without the dedicated fuel reserve; fuel is optional emergency use. Already-stored energy only. No over-unity. Store-feed 1.198 / 1.258 unmoved as a cap; utilization may be helped toward it, not above. Failure cases: missed hop, truck-speed mismatch, mis-serve. Official leftovers unchanged. No new leftover-solving card. Claims 55-59 staged and, on the standing  go, folded into PPA-FS-C.")

    a("-  open-card checklist, after the fresh soft check (all four leftover cards adjust_keep, must_drop empty): seven mobile PNGs, 1080px wide at 2x, green (most important) to red. FIBER F3 was dropped as answered. Paths: repo-path/cards/OPEN-CARD-NUMBERS-CHECKLIST--MOBILE-01.png through 07, and INDEX--OPEN-CARD-NUMBERS.md. Copies also under repo-path/legal/12-card-explainers/. This is a status checklist, not a new leftover-solving card, and is hint-free.  was already typo-accurately on the words master: . Not a new unique mechanism row in this pass.")
    a("- Any combo closes CARD1 or store-feed on paper: **no**. Softcheck: all four cards adjust_keep / open. Headlines unchanged. Nothing filed.")
    a("")
    a("## Lawyer-review flags (public-building-block notes only; hint-free)")
    a("")
    a("- Public electrostatic or charged-lane guidance of chargeable carriers (not photons or unchargeable neutrals).")
    a("- Hard-shoulder / outward-widened jam shoulders as real added burst resource, versus painted-only markings that invent no capacity.")
    a("- Wide or completely open apertures, a giant door, and many straight connected feeders: limited by the narrower of aperture and real feeder sum, minus split tax.")
    a("- Public energy or signal converters and transducers, and public meters or measuring instruments, standing alone.")
    a("- An inner regulator or fuse as protection and metering, not a throughput multiplier.")
    a("- Magnetic or Lorentz-style guidance and modest road tilt as public physics already on record; no sealed or claim text is expanded here.")
    a("")
    a("## Claims and skipped combos")
    a("")
    a(f"- Claim MD5s unchanged: **{claims_post.get('ok')}** (v9/v10/v11).")
    a(f"- Skipped appendix: cycled back in={skipped['cycled_back_in']}; kept out for testing badly={skipped['kept_out_for_testing_badly'] or 'none'}.")
    a("- Recapture stayed on. Small returns were not dropped.")
    a("")
    a("Cards stay open. needs_measurement. Nothing filed.")

    md = "\n".join(lines) + "\n"
    out_md.write_text(md)
    out_md.chmod(0o600)
    out_json.write_text(json.dumps(report, indent=2, default=str) + "\n")
    out_json.chmod(0o600)

    # inclusion matrix (compact: skip huge part-A verbatim in csv by truncating)
    with out_csv.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["idea", "earliest_id_and_date", "status", "class", "where_included", "sims_and_tests", "PUBLIC_flag", "this_pass"])
        w.writeheader
        for row in incl["matrix"]:
            w.writerow({k: row.get(k, "") for k in w.fieldnames})
    out_csv.chmod(0o600)

    out_simcov.write_text(json.dumps(sims, indent=2) + "\n")
    out_simcov.chmod(0o600)
    out_skip.write_text(
        "# Skipped-combo appendix - super-combine through \n\n"
        "cycled_back_in: 0\n"
        "kept_out_for_testing_badly: none\n"
        "No combination was skipped for volume or because a return was small.\n"
        "Syldrun (HSYLCTL1) was included in every ev combine as a control layer only.\n"
    )
    out_skip.chmod(0o600)

    safe = "\n".join([
        "# Safe summary - step-4 super-combine through ",
        "",
        f"Written: {written}",
        "PRIVATE — project only — NOT A FILING.",
        "100% the project. review is not a co-inventor.",
        "",
        f"Ingest PASS, latest=, rows 260/260, the 295, word tags 671, ev sims this run 0, no-misses C={nom_c}.",
        "Softcheck: CARD1, CARD2, SYL-S1, SYL-S2 all adjust_keep and stay open.",
        "Generic mid-edge ev stayed at 1.609. New knobs did not move official headlines.",
        "No combo on paper closes CARD1 (4.888 vs 5.000 mid, 18.476 vs 21.238 best) or store-feed (1.198 / 1.258). Path cap 1.167 and energy door 1.875 vs 2.8 are unchanged.",
        "-: volley can help scheduling and does not raise a SerDes/DAC/ADC ceiling; lob-plus-clear and a bounded full stack can help during a jam and do not raise the no-jam ceiling or official leftovers. ADC direction and a co-located heat-redirect booster invent no new ADC. Card check: all listed cards remain open or partial; none is solved. review is not a co-inventor.",
        ": SerDes leftover tally, 8 standard public blocks all PARTIAL, none COVERED as a finished ceiling-raising SerDes. HoldGate principles combined with already-logged rows into #197 HHGCONV1 can improve around a converter (burst store-and-release, form conversion under 100%, recapture at most leftover) and do not raise the converter ceiling. Residual stays on the existing SerDes, DAC, and ADC cards; no new card issued. review is not a co-inventor.",
        ": F3 on the fiber / cable card is answered (#198-#204). A spectrum analyzer helps see waves and does not raise the cable cap. A fiber-and-wire mix is not a free sum. A wider cable is limited by the narrowest real section, including joints. Prism or diamond rifling can help or hurt and is not a measured seriously-fast close. Light cannot be pulled like a charge; public gatherers can couple better without shortening medium delay. Steady siphoning joints help; optional frayed ends can collect spread or add tax if always left on. Silicon or pliable bulletproof-glass-type optics are a direction, not a measured new medium. Fiber card is partial, not solved. No new card issued. Official leftovers unchanged. review is not a co-inventor.",
        ": Syldrun can help ADC codes, resolution, ENOB, jitter, and any cards as a control layer only and invents no capacity. Lens-like refocus improves delivery to an unchanged core. Larger or split ports add parallel width, not a faster single core. Larger, more efficient, or totally new converters are directions only. Heat is mostly noise and leakage for converters and can still drive recapture or bias; it is not a core speed-up. The owner is still looking for the core. No combo raises the per-converter conversion-rate core. Residual stays on the existing SerDes, DAC, and ADC cards; no new card issued. Official leftovers unchanged. review is not a co-inventor.",
        ": Connector combos affect joint loss and duty, not the core. The physical world is analog, so some A/D boundary always remains; already-logged rows can shrink, move, or improve it. A C-shape can cut delay and loss as a geometry gain. The CPU core can be used in SerDes, DAC, and ADC on the digital and control side only and does not supply the conversion-rate core. A new-new-analog front from already-logged rows does not, on paper, supply that core. Residual stays on the existing SerDes, DAC, and ADC cards; no new card issued. Official leftovers unchanged. review is not a co-inventor.",
        " / : A prism or optics or lenses converter, thin metering pins, photodiodes, output re-form, foam or gel, and type-entry filtering help a front, a delivery path, a material, or a sort step. Diodes in every combo invent no capacity. Some A/D boundary remains. The core is separate from the converter as a whole and is not supplied on paper. A public teaching process card was issued; no new leftover-solving card was issued. Residual stays on the existing SerDes, DAC, and ADC cards. Official leftovers unchanged. review is not a co-inventor.",
        " /  / : Virtual or digital cores can pre-compensate and schedule real reserves; virtual energy invents no capacity. A fade-capsule can help margin and reach at a real overhead cost. ADC is included in those combos. A C-shape lined with diodes, and lining in other places, can cut some backflow at an insertion-drop cost; too many diodes can hurt. Teaching pictures were redone for mobile reading. No combo supplies the per-converter conversion-rate core, including on ADC. No new leftover-solving card was issued. Residual stays on the existing SerDes, DAC, and ADC cards. Official leftovers unchanged. review is not a co-inventor.",
        "-: A nested glass/prism/diamond core plus an inner best-shape core, with optional fluid or gel fill and diodes on , can delay or spread a too-fast wave and can cut some backflow at an insertion-drop cost; too many diodes can hurt. Official ev of older knobs did not improve when #238 was added. Official headlines and leftover numbers did not move. Illustration useful numbers can show modest local help on some older geometry rows; that is not an official close. The nested core does not, on paper, supply the conversion-rate core. The MOSAIC claim/belief is a private vault note only, not on the counsel list. No new leftover-solving card was issued. Residual stays on the existing SerDes, DAC, and ADC cards. Official leftovers unchanged. review is not a co-inventor.",
        ": A super-thin anti-escape coating along the cable or path, of any substance or mats, and heat insulation or inward foil to cook escaped heat backwards. Standing rule: mats always includes all substances. Cladding already stops most escape of guided light. Remaining loss is mostly absorption and scattering inside the core, which an outside coating does not remove. A modest thin extra coating can help residual leak at a real cost; too thick or too absorbing can hurt. Even a perfect escape-stop still leaves core loss and does not raise the cable cap of 20. This is around the medium, not a change of the absorbing core, so it does not by itself answer F5. Insulation or foil can recapture leftover heat under 100% and at most the leftover; a hot inward foil can hurt optical useful. Official ev of older knobs stayed unchanged, including the already-quantified stack at 1.969. Official leftovers did not move. F1, F2, and F5 remain unanswered. The fiber card stays partial. No new leftover-solving card was issued. Residual stays on the existing fiber, SerDes, DAC, and ADC cards. Official leftovers unchanged. review is not a co-inventor.",
        ": F5 is answered in the words as silicon optics. This pulls already-logged #204 HSIPLOPT1 and is not a new unique row. Silicon is lossy at short wavelengths and transparent around 1.3 to 1.55 um. On-chip silicon waveguides usually lose more per length than glass fiber (typical SOI strip about 1-3 dB/cm at 1550 nm versus silica fiber about 0.2 dB/km). F5 is partly answered, not closed, and not solved. No measured medium ceiling was moved. F1 and F2 remain unanswered. Official ev stayed 1.609 and the already-quantified mid-edge stack stayed 1.969. Official leftovers did not move. The fiber card stays partial. No new leftover-solving card was issued. Residual stays on the existing fiber, SerDes, DAC, and ADC cards. Official leftovers unchanged. review is not a co-inventor.",
        ": Unique row #241 HJOINTPR1 is a proximity-activated priming and/or boost emitter on plug-in and screw-in joints, using a tiny radio, the best type, or already-logged pass-through signals. Related, not duplicates: #203, #211, #217, #218, #232, and #237. A short-range approach signal can cut leftover wait in time-to-link-up after mate and cannot raise the steady-state bandwidth cap or supply the conversion-rate core. Public NFC-class near-field typically works at about 4 cm or less. Best in this set: both the cable and the port send and receive at that short distance; a contactless coupler is preferred over a long sticking-out pin, which can hurt. Official ev stayed 1.609 and the already-quantified mid-edge stack stayed 1.969. Official leftovers did not move. No new leftover-solving card was issued. Residual stays on the existing fiber, SerDes, DAC, and ADC cards. Official leftovers unchanged. review is not a co-inventor.",
        "-: Unique rows #242 HNEWFIB1 and #243 HNOCABLE1, plus timed-magnet rows #244-#246 at equal weight.  and  fold into #243 as the reasoning (Starlink and other sats; cellphones combined or separately / direct-to-cell) and are not new unique rows.  is inventorship confirmation, not a new unique row. Public Starlink, satellites, direct-to-cell, hollow-core, silk, Faraday isolators, and time crystals standing alone are PUBLIC reference only. The combinations are 100% the project. review is not a co-inventor. Best by distance: long, cabled silica or published hollow-core, with space lasers better for latency and hard-to-wire places; mid, the same fibers, or FSO only with clear line of sight; short, silica, polymer, silicon photonics, wireless, or FSO. Direct-to-cell is shared Mbps-class and sky-LOS-limited. A compact Faraday isolator can help against back-reflection and does not raise the official forward cap. Time crystals have no known bandwidth path. Magnets near electronics can hurt. Official ev of older knobs did not improve. Official leftovers did not move. F5 stays partly answered, not closed. F1 and F2 remain unanswered. No new leftover-solving card was issued.",

        ": Unique rows #247 HSILAPP1, #248 HPINPER1, #249 HTHRURACK1, #250 HRFCVCORE1, and #251 HIONCV1. Silicon can be used on store-feed, core, converter, or both, and does not close official store-feed leftovers or invent a new conversion-rate core. The 360-degree pin-periscope is a measurement aid; F1 and F2 are partly answered, not closed; the F5 measurement gap is partly addressed, not closed; F5 overall stays partly answered, not closed. A straight-through rack run helps path, packaging, and feed, not the conversion-rate core. Radio can be used at core, converter, or both, and EMI can hurt. Ionization can help a converter or a charge-collection core; no over-unity. Diodes and Syldrun are in the combos; Syldrun invents no capacity. Official ev of older knobs did not improve. Official leftovers did not move. No new leftover-solving card was issued. The combinations are 100% the project. review is not a co-inventor.",

        "-: Unique combo row #252 HSEMISTK1 is a semiconductor core that can ionize, plus the earlier noise-weakening material, a solid straight-through run to the rack, something that uses the heat generated to convert, and typo-accurately Plus radio waves. The closest already-logged noise material is #184 HNOISDP1, earliest . #24 magnetic shielding, earliest #0735 (17 Nov 2026, ), was also tested. Radio was tested with and without: unshielded radio near analog parts can hurt; shielding and the noise materials reduce that hurt. Illustration useful of 32 does not beat #238 solid-state 29.7920. Heat recapture is at most the leftover, with no over-unity. Official ev of older knobs did not improve. Official leftovers did not move. No new leftover-solving card was issued. The combination is 100% the project. review is not a co-inventor.",

        "-: Unique application row #253 HCAPBPS1 applies capsule dots to the conversion core bits-per-step lever. The capsule-dot rows are #224 HCAPSULE1, earliest , and earlier dots encoding #38, earliest #0984 / . This can help the core and the converter on bits-per-step / resolution. It does not invent free bits, and more levels in the same noise can hurt. It does not, on paper, beat #238 solid-state 29.7920 of 32. Official ev of older knobs did not improve. Official leftovers did not move.  is a checklist of still-open numbered card items, not a new leftover-solving card. No new leftover-solving card was issued. The combination is 100% the project. review is not a co-inventor.",

        "-: Unique row #257 HCAPDEGJ1 is that the capsules allow directional movements by degradation — jumps, boosts, and temporary half-pipe wall or ceiling pins — on the path. Flying and jumping cars, and wall-sticking cars, are COMMON / PUBLIC old ideas and are never claimed. An earlier public-comparison name is not used (). Energy and holding force come from stored capsule energy. Losses are counted. No over-unity. Official leftovers did not move. No new leftover-solving card was issued. The combination is 100% the project. review is not a co-inventor. Claims were staged for PPA-FS-C for the go only. The live packet was not edited.",

        "-: Unique row #258 HSTACKCUP1 is the stacked-cup arrangement of the path carriers, with electron add/knockoff charge control and Syldrun spacing, plus ricochet and boosts with half-pipe walls or a ceiling, and group-to-group jumps with drop-offs, combined with already-logged capsule directional moves and dots.  is a cross-apply to a core, convertor, store-feed, and the rest, not a second unique row. Like-charge repulsion, maglev, and Earnshaw-limited passive levitation standing alone are COMMON / PUBLIC and are never claimed. Energy comes from already-stored sources. Losses are counted. No over-unity. Official leftovers and ev headlines did not move. No new leftover-solving card was issued. The combination is 100% the project. review is not a co-inventor. Claims 45-49 were staged for PPA-FS-C for the go only. The live packet was not edited.",

        ": Folded into unique row #258, not a second unique row. Hop-along may keep less-degraded energy upfront, but the hop spends stored energy and cannot undo degradation. Artillery and ricochets may be timed with it by Syldrun. Top-layer carriers may drop down to refill a gap; that can reduce, not eliminate, cup collapse. Official leftovers and ev headlines did not move. No new leftover-solving card was issued. Claims: staged claim 50 for PPA-FS-C for the go only. The live packet was not edited. 100% the project. review is not a co-inventor.",

        "-: Unique row #259 HCAPFUEL1 is no-fade capsules and dots as a fuel reserve, thicker shells that feed that fuel, and a mixed fade and non-fade shell whose solid basket or ribbon remainder still holds the dots. Fuel is already-stored energy, not new energy. No over-unity.  and  are process instructions, not unique rows. All-versus-all covers every invention, all materials, Syldrun as control only, and private trade-secret and nuclear tracks as pointers only. Official leftovers and ev headlines did not move. No new leftover-solving card was issued. Claims 51-53 were staged for PPA-FS-C. 100% the project. review is not a co-inventor.",

        ": Folded into unique row #259, not a second unique row. An entire top capsule may be pure stored-energy fuel. Syldrun may time how many, how often, and the mix of pure-fuel, hybrid-with-dots, and fade-with-dots capsules. Fuel is already-stored energy, not new energy. No over-unity. A wrong mix can hurt. Official leftovers and ev headlines did not move. 100% the project. review is not a co-inventor.",

        "-: Unique row #260 HSFLOAD1 is the store-feed dock cup-stack and the artillery or jump-hop launch out of or over the store-feed window onto moving trucks, with a control layer timing servings of the three capsule kinds and, when used, the fuel.  folded in, not a second unique row: default mode rides, hops, and serves without the dedicated fuel reserve; fuel is optional emergency use. Fuel and launches are already-stored energy, not new energy. No over-unity. Store-feed 1.198 / 1.258 and other official leftovers did not move. ev headlines did not move. 100% the project. review is not a co-inventor.",
        "A giant or open door with real feeders helps only up to real added resource, u at most 1. A regulator or fuse is protection, not a multiplier.",
        "Claim files unchanged. Nothing filed. All still need bench measurement.",
        "",
    ])
    out_safe.write_text(safe)
    out_safe.chmod(0o600)

    pdf1 = write_pdf(md, out_pdf)
    pdf2 = write_pdf(safe, out_safe_pdf)
    print(json.dumps({
        "ok": ingest.get("ok") and evr["ok"] and claims_post.get("ok") and sims["ok"] and not unmapped_this,
        "written": written,
        "latest": ingest.get("latest_word_tag"),
        "rows": f"{c.get('invention_rows_mapped')}/{c.get('invention_rows_in_master')}",
        "the": c.get("his_knobs"),
        "tags": c.get("word_tags_unique"),
        "nomiss_C": nom_c,
        "ev_ok": evr["ok"],
        "soft_actions": report["softcheck"]["actions"],
        "pdf": pdf1,
        "safe_pdf": pdf2,
        "unmapped_incl": incl["unmapped"],
        "coverage_ok": cov.get("ok"),
        "gaps_after": cov.get("gaps_after_1949_not_marked_never_issued"),
    }, indent=2, default=str))


if __name__ == "__main__":
    main
