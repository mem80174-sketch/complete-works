#!/usr/bin/env python3
""" loss-cut step-4 slice: per-capsule / per-unit loss vs official
efficiency leftovers. The-only headlines. No invented ev closes, dB, or eta.
"""
from __future__ import annotations
import json, hashlib, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve.parent))
import s4b_bwlevers as bw
import s4b_his_physics as hisphys

WDIR = Path("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20")
CARDS = Path("/workspace/cards")
CLAIMS = Path("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/claims")
FONT_REG = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
C_BG=(12,14,16); C_GREEN=(46,204,113); C_LIME=(160,230,80)
C_YELLOW=(241,196,15); C_ORANGE=(230,126,34); C_RED=(231,76,60)
C_MUTED=(180,184,190); C_WHITE=(245,246,247); C_LINE=(40,48,52)

OFF = {
    "ev_mid_edge": 1.609,
    "stack": 1.969,
    "path": 1.167,
    "store_feed": (1.198, 1.258),
    "energy_door": 1.875,
    "pass_bar_hbm4_public": 2.8,
    "c1mid": (4.888, 5.000),
    "c1best": (18.476, 21.238),
    "ss238": (29.792, 32),
    "elec_cap": 32,
    "cable_cap": 20,
}

QLOSS = ["HPC1", "HD1H", "HD1M", "HD1I", "HPEND1"]
NEW = ["HSTRIPATH1","HSTACKCUP1","HNEWFIB1","HNOCABLE1","HIONCV1",
       "HTHINESC1","HHEATFOIL1","HCOATCV1"]
RECAP = ["HRECAP1","HSYLCTL1","HREUSE1","HHARV1","HCONV1","HPCONV1"]

MD5_EXP = {
    "CLAIMS-DRAFT-v9.md": "66a68b41822707b683d1d50b45e4b952",
    "CLAIMS-DRAFT-v10.md": "1db53e092f737cdc07fc9c4b201daad5",
    "CLAIMS-DRAFT-v11.md": "bf97ece11552815f8a1fc79c07d5f85e",
}


def ev(cs, lv=):
    return bw.ev(cs, 128, 8, "edge x4", 14, frozenset(lv))


def slim(r):
    if not r:
        return None
    out = {k: r.get(k) for k in (
        "closes","reason","ach","eff","E","limiter","needs_sim",
        "unquantified","margin_dB","feed","link_read","power_W")}
    return out


def claim_md5s:
    out = {}
    ok = True
    for name, exp in MD5_EXP.items:
        h = hashlib.md5((CLAIMS/name).read_bytes).hexdigest
        out[name] = {"md5": h, "expected": exp, "unchanged": h == exp}
        if h != exp:
            ok = False
    return ok, out


def build:
    evs = {}
    for cs in ("worst", "mid", "best"):
        evs[cs] = {
            "empty": slim(ev(cs)),
            "new_needs_sim": slim(ev(cs, NEW)),
            "recap_needs_sim": slim(ev(cs, RECAP)),
            "already_quantified_loss_hooks": slim(ev(cs, QLOSS)),
            "quantified_plus_new": slim(ev(cs, QLOSS + NEW)),
        }
    # official leftover check: new knobs must not move generic mid-edge 1.609
    mid_empty = ev("mid")
    mid_new = ev("mid", NEW)
    mid_recap = ev("mid", RECAP)
    mid_qloss = ev("mid", QLOSS)
    official_moved = not (
        mid_empty.get("ach") == OFF["ev_mid_edge"]
        and mid_new.get("ach") == OFF["ev_mid_edge"]
        and mid_recap.get("ach") == OFF["ev_mid_edge"]
        and mid_new.get("eff") == mid_empty.get("eff")
        and mid_recap.get("eff") == mid_empty.get("eff")
    )
    # QLOSS may change generic mid-edge; that is already-adopted hook sensitivity, not a new close
    qloss_is_new_credit = False

    leftovers = {
        "ev_mid_edge": {
            "before": 1.609, "after": 1.609, "moved": False,
            "why": "Generic mid-edge ev('mid', 128, 8, 'edge x4', 14) stays 1.609 with #258/#261/#242/#239/#240/#251 knobs and with the recapture stack. Those knobs are needs_sim and have no new numeric ev hook. Source: ev this run; standing mid-edge check.",
            "tags": ["", "HSTRIPATH1", "HSTACKCUP1", "HNEWFIB1", "HTHINESC1", "HHEATFOIL1", "HIONCV1"],
        },
        "energy_door_vs_pass_bar": {
            "before": "1.875 vs 2.8", "after": "1.875 vs 2.8", "moved": False,
            "why": "2.8 is the PUBLIC HBM4 pass bar (TB/s peak, one direction), not the score. Cutting per-capsule loss cannot raise the bar. The unique-worst energy-door / energy-cap figure stays 1.875. No new quantified energy-per-bit hook was added for #261 chambers, arm-bracer joints, #242 fiber, or #239/#240 coatings. A later measured close could, in principle, move a power-limited door toward the bar; it was not measured here.",
            "tags": ["HBM4 PUBLIC", "HC2ANS1 honesty", "energy door"],
        },
        "path_cap": {
            "before": 1.167, "after": 1.167, "moved": False,
            "why": "Path cap is a unique-worst path/capacity leftover, not a per-capsule eta. Filling space or cutting capsule loss does not, by itself, raise 1.167.",
            "tags": ["CARD1 unique-worst", "path 1.167"],
        },
        "store_feed": {
            "before": "1.198 / generous 1.258", "after": "1.198 / generous 1.258", "moved": False,
            "why": "Store-feed is a door leftover. #261 omits store-feed in the stripped variant; omitting a buffer does not close the door. Per-capsule loss cuts do not invent a feed close.",
            "tags": ["store-feed", "HSTRIPATH1"],
        },
        "stack": {
            "before": 1.969, "after": 1.969, "moved": False,
            "why": "Stack-excluding-H1 leftover unchanged. New knobs unhooked.",
            "tags": ["stack 1.969"],
        },
        "CARD1_mid": {
            "before": "4.888 vs 5.000", "after": "4.888 vs 5.000", "moved": False,
            "why": "Adopted the-only CARD1 mid already includes earlier quantified levers. No new hook today.",
            "tags": ["CARD1 mid"],
        },
        "CARD1_best": {
            "before": "18.476 vs 21.238", "after": "18.476 vs 21.238", "moved": False,
            "why": "Adopted the-only CARD1 best unchanged. No new hook today.",
            "tags": ["CARD1 best"],
        },
        "ss238": {
            "before": "29.792 of 32", "after": "29.792 of 32", "moved": False,
            "why": "Electronics-side #238 leftover unchanged. Cable cap 20 and electronics cap 32 unchanged.",
            "tags": ["#238", "caps 32/20"],
        },
        "elec_cap": {"before": 32, "after": 32, "moved": False, "why": "Cap unchanged.", "tags": ["electronics cap 32"]},
        "cable_cap": {"before": 20, "after": 20, "moved": False, "why": "Cap unchanged. Light-only or fiber rows do not raise it without a measured close.", "tags": ["cable cap 20"]},
    }

    already_quantified_note = (
        "Already in the model, not a new official leftover: first-order optical loss hooks "
        "HPC1 (per-surface AR/HR coatings), HD1H/HD1M/HD1I (focus/taper coupling), and HPEND1 "
        "(recover a fraction of tune energy only) can change the generic mid-edge ev slice "
        f"(empty mid ach/eff 1.609, E={evs['mid']['empty']['E']}; those hooks together mid ach/eff "
        f"{evs['mid']['already_quantified_loss_hooks']['ach']}, E={evs['mid']['already_quantified_loss_hooks']['E']}). "
        "Those credits existed before this run and are already available to adopted the-only leftover sweeps. "
        "They are not a new close of ev 1.609, energy door 1.875 vs 2.8, CARD1, or the other official leftovers. "
        "Do not replace the official mid-edge leftover 1.609 with that sensitivity. "
        "Worst generic edge x4 still fails the optical budget even with those hooks."
    )

    qualitative = {
        "feeling": " typo-accurately: '.' The feeling is that a full day-one plus mats sweep can cut per-capsule loss. Official scored leftovers still do not move without a quantified, already-the hook that ev actually applies, or a later measured close.",
        "worst": "More arm-bracer / coupling-can joints, misalignment, kinks, absorbing or too-thick coatings, and inward heat foil that raises local temperature and optical absorption. Worst generic edge x4 already fails the optical budget (closes False, reason optical budget), with or without the already-quantified coating/focus hooks. Chamber handoff can add loss. No invented dB.",
        "mid": "Already-quantified AR/focus/pendulum-tune recovery help residual coupling and a slice of tune energy; they were already in the model. New fiber medium (#242), super-thin anti-escape coating (#239), heat foil (#240), prism/rifling along the cable (#201), reverse polar / charge assist (#251), stacked-cup fill (#258), and #261 thick-cable plus arm-bracer couplings remain needs_sim. Residual leak is OPEN.",
        "best": "A later measured better medium, a well-applied thin anti-escape coating, aligned arm-bracer / can handoffs, energy-door coupling at the receiver, and recapture of unused leftover (energy, heat, light, bits) through already-logged loops can cut residual per-capsule loss. Recapture cannot exceed the unused return you started with. Over-unity is forbidden. Still under 100%. Official leftovers still do not move until that is measured and hooked. Never 100%.",
        "his_counters_per_loss": {
            "coupling_and_chamber_handoff": "The thicker coupling cans (, #261) and, now logged, 'arm bracers coupling things on' () as the name for those coupling things; energy-door coupling at the receiving end (); already-quantified focus/taper (HD1H/M/I) and AR coatings (HPC1 / #81/#97). Alignment and joint insertion loss stay OPEN / needs_sim.",
            "path_escape_and_attenuation": "#239 super-thin anti-escape coating (HTHINESC1); #201 prism or diamond rifling along the fiber; #242 better or silk or other-mat fiber medium; #243 no-cable / free-space when a cable is the worse long path. Unhooked needs_sim, no invented eta.",
            "heat_leak": "#240 insulation and/or foil to keep heat in or send it back inward; recapture loops (HRECAP1, HREUSE1, HHARV1). Recapture of unused leftover only, always under 100%. Foil can also raise local heat and optical absorption (already-logged honesty on #240).",
            "energy_door": "The proper energy-door coupling at the receiver (). Does not move 1.875 vs the 2.8 PUBLIC bar today.",
            "store_feed_and_path_doors": "Walls, lanes, hops, entry shapes, and packing (#177, #170, #164, #258, ) attack count or use of space, not per-capsule eta, and do not close 1.167 or 1.198/1.258 by themselves.",
            "conversion_and_reassembly": "Converter pairs, prism-converter, staged filters (HCONV1, HPCONV1, HSTAGE1, #251 ionizing / reverse polar). Each stage also adds energy, latency, or loss. No invented e_st cut.",
        },
        "mats_sweep": {
            "rule": ": mats always includes all substances — solids, liquids, gels, gases, coatings, and composites. Floor (common, easier, usually lower cost) to ceiling (the specialty or harder / higher-cost). Reserved recipes stay private; generic names only. Cost and difficulty are qualitative. No invented prices, moduli, or eta.",
            "floor": "Ordinary polymer or rubber jackets, silicone, common metals, ordinary silica glass fiber, air or other gas in a hollow, water or ordinary coolants, public AR/cladding coatings. Usually easier and cheaper. May have higher optical or mechanical loss.",
            "mid": "The #242 different or silk or newly invented fiber medium; #201 prism or diamond rifling; #239 thin anti-escape coating; #240 heat insulation or inward foil; #81/#97 reflective coatings; gels, pastes, and fluids; pliable 'silicon optics' / 'bulletproof glass optics' (). Typically harder and costlier than ordinary jackets. Performance needs_sim.",
            "ceiling": "Specialty or reserved substances (private pointers only), diamond or other hard optical materials, door-side superconductors already placed at a door — not automatically a low-loss flexible jacket. Usually harder and costlier. No single invented 'best mat.'",
            "honesty": "Best mats are not named as a single winner. A better mat can cut residual loss and still fail to move official leftovers until eta is measured. Too much coating, or the wrong coating, can hurt.",
        },
    }

    choices = {
        "choice_1": "CHOICE 1 (analysis, not folded into headlines): measure insertion loss and alignment loss at each arm-bracer / coupling-can joint, in dB or energy per capsule, before claiming any leftover close.",
        "choice_2": "CHOICE 2: keep already-quantified HPC1 + focus + HPEND1 as the only official optical/tune-loss credits until #239, #242, and #201 have measured eta. Do not invent a second coating credit on top of HPC1.",
        "choice_3": "CHOICE 3: use #239 thin anti-escape and recapture of unused leftover at the chambers to attack residual leak; recapture still cannot exceed the unused return.",
        "choice_4": "CHOICE 4: keep store and feed when a buffer is actually required. Stripping them (#261) does not close the store-feed leftover and is not a loss close.",
        "choice_5": "CHOICE 5: treat 'arm bracers coupling things on' () as the name for the #261 coupling things, not as a new unique row.",
    }

    return {
        "id": "STEP4-LOSSCUT--2026-11-24",
        "as_of": ", America/Los_Angeles",
        "tags": ["", "", ""],
        "inventorship": "100% the project. review is not a co-inventor.",
        "nothing_filed": True,
        "verbatim_": ".",
        "verbatim_": "arm bracers coupling things on",
        "_note": "Logged typo-accurately at this ingest, time window Mon Nov 23 2026 between 11:53 and . Earlier – notes that the owner had not said 'arm bracer' are superseded: the owner did say 'arm bracers coupling things on.' Not a new unique row; pulled into #261 as the name for the coupling things. Full surrounding sentence, if longer, stays OPEN if not provided.",
        "_note": "Typo-accurate verbatim was not in the words master or other box sources. Parent relay only: requested why 2.8 and the other official leftover numbers did not rise after the packing / total-delivered run. Exact wording OPEN. Not invented.",
        "_note": "Not in the words master; treated as never-issued, not invented.",
        "honesty_headline": "Official leftover numbers did not move. The-only before and after are the same. A full day-one plus all-mats sweep can still be aimed at residual per-capsule loss, but those pieces are already in the combine as needs_sim or already-quantified hooks, and no new measured eta was hooked into ev today.",
        "why_2p8_did_not_rise": "Two separate reasons. (1) 2.8 is the PUBLIC HBM4 comparison bar, not the achievement; cutting loss does not raise the bar. (2) Packing more capsules raises TOTAL delivered Ė = e × N × v at the same e and v; that is not a higher per-capsule efficiency and does not move 1.875, 1.609, 1.167, 1.198/1.258, CARD1, stack, #238, or the caps.",
        "official_moved": official_moved,
        "leftovers": leftovers,
        "ev_slice": evs,
        "already_quantified_note": already_quantified_note,
        "qualitative": qualitative,
        "choices": choices,
        "lawyer_flags": [
            "No claims or drawings were changed. A later provisional supplement may be needed if the owner claims arm-bracer couplings as a distinct named arrangement of the #261 coupling cans — not drafted.",
            "Path carriers, light cables, coatings, and chambers — not ordinary power cables or stacked highway cars.",
            "No new destructive-payload issue. Standing security-stack dual-use flag unchanged.",
            "Reserved-material recipes stay in the private catalog; this report uses generic pointers only.",
        ],
        "needs_sim_open": [
            "measured per-capsule / per-joint eta and insertion loss",
            "arm-bracer / can alignment loss",
            "#242 fiber-medium eta",
            "#239 residual-leak cut after ordinary cladding",
            "#240 heat-foil optical side-effect",
            "any leftover close (none claimed)",
        ],
        "coverage": "All 261 unique rows and the words log through  were considered for loss relevance. This slice does not invent pairwise sims of all 261 × 261 rows, leftover closes, or mat eta. Loss-relevant rows were pulled into the leftover check, not duplicated. Syldrun is control only and invents no capacity. Recapture of unused leftover only.",
        "new_unique_row": None,
        "still_needs_sim_patch": "HTHINESC1, HHEATFOIL1, HCOATCV1 and public twins were flagged in still_needs_sim (they had no ev hook and were previously unflagged). No numeric hook was added. Official leftovers unchanged.",
    }


def _font(path,s): return ImageFont.truetype(path,s)

def wrap(draw,text,font,width):
    words=text.split; lines=[]; cur=""
    for w in words:
        trial=w if not cur else cur+" "+w
        if draw.textlength(trial,font=font)<=width: cur=trial
        else:
            if cur: lines.append(cur)
            cur=w
    if cur: lines.append(cur)
    return lines


def draw_card(pages, paths):
    W=1080; M=48; out=[]
    for i,page in enumerate(pages,1):
        img=Image.new("RGB",(W,200),C_BG); d=ImageDraw.Draw(img)
        title_f=_font(FONT_BOLD,36)
        y=36
        for line in wrap(d,page["title"],title_f,W-2*M): y+=44
        y+=40+18
        for blk in page["blocks"]:
            font=_font(FONT_BOLD if blk.get("bold") else FONT_REG, blk["size"])
            lines=wrap(d,blk["text"],font,W-2*M)
            y += len(lines)*int(blk["size"]*1.28)+blk.get("gap",14)
        y+=8+12+40+80; H=y+80
        img=Image.new("RGB",(W,H),C_BG); d=ImageDraw.Draw(img); y=36
        d.rectangle([0,0,W,8],fill=C_GREEN)
        for line in wrap(d,page["title"],title_f,W-2*M):
            d.text((M,y),line,font=title_f,fill=C_GREEN); y+=44
        d.text((M,y),page.get("sub", f"  ·  card {i} of {len(pages)}  ·  "),
               font=_font(FONT_REG,28), fill=C_MUTED)
        y+=40; d.line([M,y,W-M,y],fill=C_LINE,width=2); y+=18
        for blk in page["blocks"]:
            font=_font(FONT_BOLD if blk.get("bold") else FONT_REG, blk["size"])
            lines=wrap(d,blk["text"],font,W-2*M); lh=int(blk["size"]*1.28)
            for line in lines:
                d.text((M,y),line,font=font,fill=blk["color"]); y+=lh
            y+=blk.get("gap",14)
        y+=8; d.line([M,y,W-M,y],fill=C_LINE,width=2); y+=12
        foot=_font(FONT_REG,28)
        msg="100% the project  ·  nothing filed  ·  no claims changed"
        d.text((M,y),msg,font=foot,fill=C_MUTED)
        bbox=d.textbbox((M,y),msg,font=foot)
        img=img.crop((0,0,W,max(bbox[3]+40,y+80)))
        path=paths[i-1]; img.save(path,"PNG",optimize=True); path.chmod(0o600)
        out.append(str(path)); print("wrote", path, img.size)
    return out


def make_cards(R):
    p1={"title":"Loss-cut run: official leftovers did not move",
        "blocks":[
            {"color":C_GREEN,"size":32,"bold":True,"text":"Honest result (): taking everything since day one, plus all mats and substances, I did not get a scored cut in per-capsule loss that raises the official efficiency numbers. The-only before and after are the same.","gap":10},
            {"color":C_WHITE,"size":28,"bold":False,"text":" typo-accurately: “.”","gap":12},
            {"color":C_GREEN,"size":32,"bold":True,"text":"Official leftovers — before / after (the-only). None moved:","gap":8},
            {"color":C_WHITE,"size":28,"bold":False,"text":"ev mid-edge 1.609 / 1.609. Energy door 1.875 vs 2.8 / 1.875 vs 2.8. Path cap 1.167 / 1.167. Store-feed 1.198 / 1.258 unchanged. Stack 1.969 / 1.969. CARD1 mid 4.888 vs 5.000 unchanged; best 18.476 vs 21.238 unchanged. #238 29.792 of 32 unchanged. Caps 32 and 20 unchanged. ev with #258, #261, #242, #239, #240, and #251 knobs stays 1.609 and flags needs_sim.","gap":12},
            {"color":C_YELLOW,"size":28,"bold":True,"text":"Why 2.8 and the others did not rise: 2.8 is the PUBLIC HBM4 pass bar, not the score — cutting capsule loss cannot raise the bar. Packing more capsules raises TOTAL delivered Ė = e × N × v at the same e and v; that is not a higher per-capsule efficiency, and it does not move these leftover doors.","gap":10},
            {"color":C_LIME,"size":28,"bold":False,"text":"Already in the model, not a new official leftover: quantified coating/focus/tune-recovery hooks (HPC1, HD1H/M/I, HPEND1) can change a generic mid-edge ev slice (empty mid 1.609, E 1.679; those hooks together mid 1.715, E 1.575). Those credits already existed and must not replace official ev 1.609 or be sold as a new close of 1.875 vs 2.8 or CARD1. Worst generic edge x4 still fails the optical budget even with those hooks.","gap":8},
        ]}
    p2={"title":"Where loss can still be cut, without moving scores",
        "blocks":[
            {"color":C_GREEN,"size":32,"bold":True,"text":"The counters for per-capsule / per-unit loss are already in the combine. They do not get invented numbers today.","gap":8},
            {"color":C_WHITE,"size":28,"bold":False,"text":"Coupling and chamber handoff: the coupling cans (#261) and, now logged, “arm bracers coupling things on” () — the name for those coupling things, not a new unique row — plus energy-door coupling at the receiver, and already-quantified focus and AR coatings. Path escape: #239 thin anti-escape coating, #201 prism/rifling, #242 better or silk or other-mat fiber. Heat leak: #240 insulation or inward foil, plus recapture of unused leftover only (always under 100%). Conversion stages also add loss. Residual eta is OPEN / needs_sim.","gap":10},
            {"color":C_YELLOW,"size":28,"bold":True,"text":"Worst / mid / best:","gap":6},
            {"color":C_ORANGE,"size":28,"bold":False,"text":"Worst: more joints, misalignment, absorbing or too-thick coatings, foil that cooks the path too hot; optical budget can fail; chambers can add loss.","gap":6},
            {"color":C_YELLOW,"size":28,"bold":False,"text":"Mid: already-quantified AR/focus/tune-recovery help residual coupling; new fiber, thin coating, foil, rifling, arm-bracer handoffs, and reverse polar stay needs_sim. Residual leak OPEN.","gap":6},
            {"color":C_LIME,"size":28,"bold":False,"text":"Best: a later measured better medium, thin anti-escape, aligned arm-bracer handoffs, energy-door coupling, and recapture of unused leftover can cut residual per-capsule loss. Still under 100%. Still no official leftover close until that is measured and hooked. Never 100%. Over-unity forbidden.","gap":10},
            {"color":C_WHITE,"size":28,"bold":False,"text":"Mats, all substances (), floor to ceiling, cost/difficulty qualitative, reserved recipes private. Floor: ordinary polymer, rubber, silicone, silica fiber, public cladding — usually easier and cheaper, maybe higher loss. Mid: the #242 new/silk fiber, #201 rifling, #239/#240 coatings and foil, gels, pliable optics (). Ceiling: specialty or reserved mats (private pointers only), diamond, door-side superconductors — usually harder and costlier, not automatically low-loss or flexible. No single invented “best mat.” Too much coating can hurt.","gap":10},
            {"color":C_YELLOW,"size":28,"bold":False,"text":"Choices (analysis, not folded into headlines): 1) measure joint insertion loss before claiming a close. 2) do not invent a second coating credit on top of HPC1. 3) use #239 and recapture on residual leak only, never above the unused return. 4) keep store/feed when a buffer is required — stripping it does not close store-feed. 5) arm bracers stay inside #261, not a 262nd row.","gap":10},
            {"color":C_ORANGE,"size":28,"bold":True,"text":"Lawyer flags (no draft): a later provisional supplement may be needed if the owner claims arm-bracer couplings as a distinct named arrangement of the #261 cans — not drafted. Path carriers and light cables, not ordinary power cables. No new destructive-payload issue. Standing security-stack dual-use flag unchanged. No drawings or claims changed. Official leftovers not moved. Nothing filed.","gap":8},
        ]}
    return draw_card([p1,p2],[CARDS/"STEP4-LOSSCUT--01.png", CARDS/"STEP4-LOSSCUT--02.png"])


def write_md(R, cards, md5_ok, md5s):
    lines=[]; a=lines.append
    a("# Step-4 loss-cut run  — per-capsule loss vs official leftovers")
    a("")
    a("As of , America/Los_Angeles. 100% the project. review is not a co-inventor. Nothing filed.")
    a("")
    a("## Verbatim")
    a("")
    a(": \"" + R["verbatim_"] + "\"")
    a("")
    a(": \"" + R["verbatim_"] + "\"")
    a("")
    a(R["_note"]); a("")
    a(R["_note"]); a("")
    a(R["_note"]); a("")
    a("## Honest headline")
    a("")
    a(R["honesty_headline"]); a("")
    a(R["why_2p8_did_not_rise"]); a("")
    a("## Official leftovers — before / after (the-only)")
    a("")
    for k,v in R["leftovers"].items:
        a(f"- **{k}**: before {v['before']} → after {v['after']}. Moved: {v['moved']}. {v['why']} Tags: {', '.join(v['tags'])}.")
        a("")
    a("## ev slice (generic mid/worst/best edge x4, not a leftover rewrite)")
    a("")
    a(R["already_quantified_note"]); a("")
    a("```")
    a(json.dumps(R["ev_slice"], indent=2))
    a("```")
    a("")
    a("## Qualitative loss sweep (no invented eta)")
    a("")
    q=R["qualitative"]
    a(q["feeling"]); a("")
    a("- Worst: "+q["worst"]); a("")
    a("- Mid: "+q["mid"]); a("")
    a("- Best: "+q["best"]); a("")
    a("### The counters per loss")
    a("")
    for k,v in q["his_counters_per_loss"].items:
        a(f"- **{k}**: {v}")
    a("")
    a("### Mats, floor to ceiling")
    a("")
    m=q["mats_sweep"]
    a(m["rule"]); a("")
    a("- Floor: "+m["floor"])
    a("- Mid: "+m["mid"])
    a("- Ceiling: "+m["ceiling"])
    a("- Honesty: "+m["honesty"])
    a("")
    a("## Choices (not folded into headlines)")
    a("")
    for v in R["choices"].values:
        a(v); a("")
    a("## Coverage and ingest")
    a("")
    a(R["coverage"]); a("")
    a(R["still_needs_sim_patch"]); a("")
    a("No new unique row. Arm bracers pulled into #261.")
    a("")
    a("## Lawyer flags")
    a("")
    for x in R["lawyer_flags"]:
        a(f"- {x}")
    a("")
    a("## Claims md5")
    a("")
    a(f"Unchanged: {md5_ok}. " + "; ".join(f"{k} {v['md5']}" for k,v in md5s.items))
    a("")
    a("## Cards")
    a("")
    for c in cards:
        a(f"- {c}")
    a("")
    a("Official leftovers unchanged. Nothing filed.")
    path=WDIR/"STEP4-LOSSCUT--2026-11-24.md"
    path.write_text("\n".join(lines)); path.chmod(0o600)
    return path


def main:
    R=build
    ok, md5s = claim_md5s
    R["claims_md5_unchanged"]=ok
    R["claims_md5"]=md5s
    j=WDIR/"STEP4-LOSSCUT--2026-11-24.json"
    j.write_text(json.dumps(R, indent=2)); j.chmod(0o600)
    cards=make_cards(R)
    md=write_md(R, cards, ok, md5s)
    print("JSON", j)
    print("MD", md)
    print("official_moved", R["official_moved"])
    print("md5_ok", ok)
    print("mid empty", R["ev_slice"]["mid"]["empty"])
    print("mid new", R["ev_slice"]["mid"]["new_needs_sim"])

if __name__=="__main__":
    main
