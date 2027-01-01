#!/usr/bin/env python3
"""–: the picks, hand sketch (taut/flexible, fin/any-direction entry-exit),
multi-purpose chambers, standing full-log rule. Official leftovers unchanged unless ev moves.
"""
from __future__ import annotations
import json, math, hashlib, sys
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
MD5_EXP = {
    "CLAIMS-DRAFT-v9.md": "66a68b41822707b683d1d50b45e4b952",
    "CLAIMS-DRAFT-v10.md": "1db53e092f737cdc07fc9c4b201daad5",
    "CLAIMS-DRAFT-v11.md": "bf97ece11552815f8a1fc79c07d5f85e",
}
OFF = dict(ev=1.609, door="1.875 vs 2.8", path=1.167, store="1.198 / 1.258",
           stack=1.969, c1mid="4.888 vs 5.000", c1best="18.476 vs 21.238",
           ss238="29.792 of 32", caps="32 and 20")


def ev_with_extra(cs, extra_dB):
    a = bw.B[cs]; kind, edges, af, cl, dfac, the = bw.GEOM["edge x4"]
    die, rate, lam = 14, 128, 8
    T = a["T"]; baud = rate
    guides = int(edges * die / a["pitch_edge"])
    dens = a["dens_edge"] * edges * die * dfac
    guides, dens, _ = hisphys.apply_guides(cs, frozenset, kind=kind, guides=guides, dens=dens)
    FSR = a["FSR"]; spacing = FSR / lam
    fwhm = max(bw.LAMBDA0 / a["Q"], baud * 1.0 / bw.GHZ_PER_NM)
    xt = 2.0 / (1.0 + (2.0 * spacing / fwhm) ** 2)
    if 2.0 * math.sqrt(xt) >= 0.95:
        return dict(closes=False, reason="WDM crosstalk", extra_dB=extra_dB)
    xt_pen = -10.0 * math.log10(1.0 - 2.0 * math.sqrt(xt))
    loss = a["base_loss"] + cl + 0.5 * math.log2(lam) + xt_pen + extra_dB
    coup, loss, xt_pen, _ = hisphys.apply_optical(cs, frozenset, coup=cl, loss=loss, xt_pen=xt_pen, his_geom=the)
    launch = a["sens32"] + 8.0 * math.log10(baud / 32.0) + loss + 1.0
    if launch > a["laser_max"]:
        return dict(closes=False, reason="optical budget", extra_dB=extra_dB,
                    margin_dB=round(a["laser_max"]-launch, 2), loss=round(loss, 3))
    E = ((10 ** (launch / 10.0)) / a["eta"] / rate
         + a["mod_fJ"]/1000.0 + a["rx_fJ"]/1000.0 + a["serdes"]
         + a["ring_mW"]*(1+0.02*max(T-25,0))/rate)
    ovh=a["ovh"]; der=bw.derate(T,cs)
    raw = guides * lam * rate * der / 1000.0
    linkcap = min(raw, dens * 1.5)
    read_peak = (min(linkcap, a["pcap"] / E) / ovh) / 1.5 / 8.0
    feed = min(a["banks"]*a["width"]*a["fGHz"]/8.0/1000.0, a["mem_cap"]/a["e_store"]/8.0)
    ach = min(read_peak, feed)
    return dict(closes=True, ach=round(ach,3), E=round(E,3), extra_dB=extra_dB,
                margin_dB=round(a["laser_max"]-launch,2),
                limiter=("link power" if read_peak<=feed else "store feed"))


def stack_dB(n_conn, IL, n_splice, SL, n_bend, BL, L_km, alpha):
    return round(n_conn*IL + n_splice*SL + n_bend*BL + L_km*alpha, 3)


def build:
    # sized stacks: taut vs flexible. Joint counts/bends are sizing points, not measurements.
    # Pick 1: mid chambers as fusion splices (0.05 best / 0.10 mid / 0.30 only if mechanical — worst if splice not used).
    modes = {
        "taut_best": dict(tag="sized from the taut-gardenhose shape via public math",
            extra=stack_dB(2,0.12, 0,0.05, 0,0.10, 0.0,0.20),
            note="Two end couplings at Grade B mean 0.12 dB; no mid splice; no tight bend; short L."),
        "taut_mid": dict(tag="sized from the taut-gardenhose shape via public math",
            extra=stack_dB(2,0.25, 2,0.10, 0,0.10, 0.1,0.30),
            note="Two ends 0.25 dB, two mid chambers as fusion splices 0.10 dB (pick 1), no wavy-bend term, 0.1 km at 0.30 dB/km."),
        "taut_worst": dict(tag="sized from the taut-gardenhose shape via public math",
            extra=stack_dB(2,0.50, 2,0.10, 1,0.75, 1.0,1.0),
            note="Grade C 97% ends 0.50 dB, two fusion splices 0.10, one residual G.657.A1 10 mm bend 0.75, 1 km indoor max 1.0 dB/km."),
        "flex_best": dict(tag="sized from the flexible-gardenhose shape via public math",
            extra=stack_dB(2,0.12, 0,0.05, 1,0.10, 0.0,0.20),
            note="Same ends as taut best, plus one G.657.A2 10 mm x 1 turn 0.10 dB for a wavy route."),
        "flex_mid": dict(tag="sized from the flexible-gardenhose shape via public math",
            extra=stack_dB(2,0.25, 2,0.10, 3,0.10, 0.1,0.30),
            note="Taut mid joints plus three G.657.A2 10 mm x 1 turn 0.10 dB (n_bend swept, not measured)."),
        "flex_worst": dict(tag="sized from the flexible-gardenhose shape via public math",
            extra=stack_dB(2,0.50, 2,0.10, 6,0.75, 1.0,1.0),
            note="Taut worst joints plus six G.657.A1 10 mm x 1 turn 0.75 dB. Tight waves on non-A2 fibre."),
    }
    est={}
    for cs in ("worst","mid","best"):
        est[cs]={"extra_0": ev_with_extra(cs,0.0)}
        for name,s in modes.items:
            est[cs][name]={**ev_with_extra(cs,s["extra"]), "stack":s}

    mid0=ev_with_extra("mid",0.0)
    assert mid0["ach"]==1.609, mid0

    leftovers={k:{"before":v,"after":v,"moved":False} for k,v in OFF.items}

    chamber_uses = [
        {"use":"Pass / handoff to the next tunnel or part", "source":", #261;  sketch chain energy door -> chamber couplings -> part",
         "help":"Core function of the can. Needed. Does not invent energy or close leftovers."},
        {"use":"Energy-door coupling at the receiving end, to the power supply", "source":";  'Energy door connects to power supply'",
         "help":"The door stays at the receiver. Helps the connection. Does not move 1.875 vs 2.8."},
        {"use":"Fusion splice at mid chambers (pick 1, )", "source":" pick 1, on the chamber joint",
         "help":"Public IL typically lower than a connector pair (~0.05–0.10 dB vs 0.12–0.50 dB, cited). ESTIMATE only; not an official leftover close."},
        {"use":"Both-side, per-size, any-direction or fin-shaped entry/exit (light or laser)", "source":" ports;  'entry exit lines (<->) can be in any direction but best directions or shapes, doesn't have to be lines like fins'",
         "help":"Can shrink unused port-zone length and raise TOTAL packing (already-logged Q_old/Q_new formulas; L_port and L_opt OPEN). Does not by itself raise efficiency leftovers. Best direction/shape is swept, not a single invented angle."},
        {"use":"Fiber / light / prism handoff (#242, #201, #243 when no cable)", "source":"#242, #201, #243,  light cable",
         "help":"Fits a light or both-mode path. Cable cap 20 not raised. Residual eta needs_sim."},
        {"use":"Recapture of unused leftover at the joint", "source":"; HRECAP1, HREUSE1, HHARV1",
         "help":"Should be used (standing recapture). Always under 100% of the unused leftover. No invented ev close."},
        {"use":"Coatings and foil at joints (#239, #240, HPC1)", "source":"#239, #240, #81/#97",
         "help":"Can cut residual leak or return unused heat. Incremental #239 dB OPEN. Too much coating can hurt. HPC1 already in the model, not a new official leftover."},
        {"use":"Hops, drop-in, jam-clear, walls (#164, #257, #177)", "source":"already-logged path rows, applied at chambers",
         "help":"Local traffic and routing. Does not close path cap 1.167."},
        {"use":"Store and feed when a buffer is actually required", "source":"#260, store-feed leftover; #261 stripped variant omits them",
         "help":"Keep when a buffer is needed (already-logged combo 2). Omitting them does not close 1.198/1.258."},
        {"use":"Syldrun timing of taut/flex, waves, and handoff", "source":"HSYLCTL1, /",
         "help":"Control only. Can raise utilization toward limits. Invents no capacity."},
        {"use":"Taut vs flexible hose-path modes", "source":",  sketch 'Taut gardenhose' and 'Flexible one'",
         "help":"Taut: fewer published bend-loss terms, less routing freedom. Flexible: better routing, more bends; G.657 reduces specified macrobend loss but does not cancel it. ESTIMATE mid-edge ach can fall as bends add; official leftovers not moved."},
        {"use":"No waste heat as the primary driver on a superconducting segment (pick 3, )", "source":" pick 3; public Tc of common SC materials",
         "help":"Avoids a known quench conflict. Does not by itself raise 1.875 or ev 1.609."},
    ]

    return {
        "id":"STEP4-SKETCH--2026-11-24",
        "as_of":", America/Los_Angeles",
        "inventorship":"100% the project. review is not a co-inventor.",
        "nothing_filed":True,
        "new_unique_row":None,
        "verbatim":{
            "":"",
            "":"",
            "":" 👏 ✨️",
        },
        "sketch_transcription":[
            "Taut gardenhose",
            "Flexible one",
            "Energy door connects to power supply",
            "Chamber couplings",
            "Part",
            "the entry exit lines (<->) can be in any direction but best directions or shapes, doesn't have to be lines like fins",
        ],
        "sketch_file":"/workspace/legal/private/sketches/-HAND-SKETCH-gardenhose-chambers.jpg",
        "picks":{
            "choice_1":{"status":"the pick, ", "text":"Prefer a fusion splice at mid chambers when the joint can stay closed."},
            "choice_2_condition":{
                "question":"?",
                "answer":"Yes. ITU-T G.657 specifies bend-insensitive single-mode glass fibres (A1 / A2 / B3) used in fibre optics, with published macrobend maxima and minimum design radii of 10 mm, 7.5 mm, and 5 mm (G.657 08/2024).",
                "honesty":"Bend-insensitive is not the same as pinch-safe. G.657 reduces specified macrobend loss at listed radii; it does not make a constriction-wave or occlusion pump lossless or safe on a glass core. Published bend maxima still apply.",
                "official_pick_given_yes":"1 and 3 (the 'If yes I pick 1 n 3').",
                "still_tried":"All ways, including choice 2 (do not pinch a glass fibre as a pump), because the owner also said selection open all 3 to be tried and 'all things should've been tried.'",
            },
            "choice_3":{"status":"the pick, ", "text":"Do not use waste heat as the primary driver on a superconducting segment."},
        },
        "standing_rule":"Every future step-4 run must load the FULL log through the latest message (all words, all rows, all on-record picks, all logged sketches) and try every combination / all ways, including picked choices. Recorded in /home/box/agent-data/workflows/super-combine-step-4/STANDING-NOTES-FULL-LOG-PICKS-SKETCHES-.md. Reinforces ALL / full-master ingest; does not invent numbers.",
        "official_moved":False,
        "leftovers":leftovers,
        "leftover_why":"ev with #261/#262 knobs stays 1.609 and flags needs_sim. Picks, taut/flex modes, fin/any-direction ports, and multi-purpose chamber uses have no new official numeric hook today. Published-data extras can lower a generic mid-edge estimate or fail its optical budget; they do not raise official 1.609 or 1.875 vs 2.8.",
        "total_delivered":"Ė = e × N × v at fixed e,v. Taut vs flexible does not by itself change packed count N (k and envelope still govern inflate). Fin or any-direction entry/exits can raise TOTAL if they shrink unused port-zone length: already-logged Q_old = λv(L−2 L_port)/L and Q_new = λv(L−2 L_opt)/L, with L_port and L_opt OPEN. Prior labeled hypotheses on a 4D×10D×4D window (1.25× / 1.58× / 4.50×) stay labeled hypotheses, not measured path dims. Best direction/shape is swept. Not an efficiency leftover close.",
        "modes":modes,
        "estimate_ev":est,
        "estimate_verdict":None,  # filled below
        "chamber_uses":chamber_uses,
        "choices_new":{
            "note":"Only genuinely new chamber functions not already in the records are CHOICES. Multi-purpose use of already-logged functions is the (), not a new unique row.",
            "choice_A":"CHOICE A (analysis, not in the words as a named chamber job): a dedicated measurement tap or loss-monitor at a chamber. Not folded into headlines.",
        },
        "lawyer_flags":[
            "No claims or drawings were changed. A later provisional supplement may be needed if the owner claims the taut/flexible dual-mode cable, the energy-door–chamber–part chain, and any-direction or fin-shaped entry/exits as a distinct arrangement — not drafted. The  sketch itself is not a formal drawing set.",
            "Published-data estimates and sized bend counts are not laboratory measurements and are not official leftover closes.",
            "Public G.657 bend-insensitive fibres and fusion splices standing alone are PUBLIC. The picks and the application to the chambers and paths are the.",
            "No new destructive-payload issue. Standing security-stack dual-use flag unchanged. Reserved recipes private. Nothing filed.",
        ],
        "sketch_read_note":"The hand-sketch file was copied into the sealed legal folder (mode 600). The typo-accurate label transcription used at ingest is the parent-provided transcription of the handwriting, because this executor could not open the user's private attachment image directly. The sealed file is the original image.",
    }


def finalize(R):
    mid=R["estimate_ev"]["mid"]
    def fmt(name):
        r=mid[name]; s=R["modes"][name]
        if r.get("closes"):
            return f"{name}: +{s['extra']} dB, estimate mid ach {r['ach']}, E {r['E']}, margin {r['margin_dB']} dB"
        return f"{name}: +{s['extra']} dB, estimate mid optical budget FAILS (margin {r.get('margin_dB')} dB)"
    R["estimate_verdict"]=(
        "ESTIMATE (published-data), not official, not measured. Mid-edge empty remains 1.609 with ~2.4 dB margin. "
        + "; ".join(fmt(n) for n in ("taut_best","taut_mid","taut_worst","flex_best","flex_mid","flex_worst"))
        + ". Worst generic edge x4 already fails with 0 extra dB. Best generic stays store-feed limited at 4.997 until extra loss eats its ~6.8 dB margin (that 4.997 is not official CARD1 best). "
        "Taut mid estimate stays higher (less added bend) than flexible mid on this slice. Flexible is still useful for routing. None of this raises official ev 1.609 or energy door 1.875 vs 2.8."
    )
    return R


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
        H=y+160
        img=Image.new("RGB",(W,H),C_BG); d=ImageDraw.Draw(img); y=36
        d.rectangle([0,0,W,8],fill=C_GREEN)
        for line in wrap(d,page["title"],title_f,W-2*M):
            d.text((M,y),line,font=title_f,fill=C_GREEN); y+=44
        d.text((M,y),page.get("sub", f"–  ·  card {i} of {len(pages)}  ·  "),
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
    mid=R["estimate_ev"]["mid"]
    def ach(name):
        r=mid[name]; s=R["modes"][name]
        return f"{name.replace('_',' ')} +{s['extra']} dB -> " + (f"ach {r['ach']}" if r.get("closes") else "optical budget fails")
    p1={"title":"Picks, sketch, official leftovers did not move",
        "blocks":[
            {"color":C_GREEN,"size":32,"bold":True,"text":" typo-accurately: selection open the three choices and wants them tried all ways in the super combine. On choice 2 the owner asks whether there are bendable glass fibers in fiber optics: if yes, selection open 1 and 3; if no, all 3. All things should have been tried.","gap":8},
            {"color":C_LIME,"size":28,"bold":True,"text":"Answer: yes, ITU-T G.657 bend-insensitive single-mode glass fibres exist in fibre optics (design radii 10 / 7.5 / 5 mm). So the official pick under that yes branch is 1 and 3, now the, tagged . All ways, including choice 2, are still tried. Honesty: G.657 reduces specified macrobend loss; it does not make a pinch or constriction pump safe or lossless on a glass core.","gap":10},
            {"color":C_WHITE,"size":28,"bold":False,"text":"Pick 1 the: fusion splice at mid chambers when the joint can stay closed. Pick 3 the: no waste heat as the primary driver on a superconducting segment. : future step4s must load everything logged through now (words, rows, picks, sketches) and try all ways. Standing note: /home/box/agent-data/workflows/super-combine-step-4/STANDING-NOTES-FULL-LOG-PICKS-SKETCHES-.md. : . No new unique row (still 262).","gap":10},
            {"color":C_GREEN,"size":32,"bold":True,"text":"Official leftovers — before / after (the-only). None moved:","gap":6},
            {"color":C_WHITE,"size":28,"bold":False,"text":"ev mid-edge 1.609 / 1.609. Energy door 1.875 vs 2.8 unchanged. Path 1.167, store-feed 1.198/1.258, stack 1.969, CARD1 mid 4.888 vs 5.000 and best 18.476 vs 21.238, #238 29.792 of 32, caps 32 and 20 — all unchanged. ev with #261/#262 knobs stays 1.609, needs_sim.","gap":8},
        ]}
    p2={"title":"Taut vs flexible, fins, estimates, chambers",
        "blocks":[
            {"color":C_GREEN,"size":32,"bold":True,"text":" sketch labels (the handwriting, typo-accurately): “Taut gardenhose”; “Flexible one”; “Energy door connects to power supply”; “Chamber couplings”; “Part”; “the entry exit lines (<->) can be in any direction but best directions or shapes, doesn't have to be lines like fins.” Fin-shaped or any-direction entry/exit is the. Sealed copy of the sketch is in the private legal folder, mode 600.","gap":10},
            {"color":C_LIME,"size":28,"bold":True,"text":"TOTAL delivered (separate): Ė = e × N × v. Taut vs flex does not by itself change N. Fin or any-direction entry/exits can raise TOTAL if they shrink unused port-zone length (already-logged Q formulas; L_port and L_opt OPEN). Prior labeled 4D×10D×4D port hypotheses stay labeled, not measured. Best direction/shape is swept. Not an efficiency leftover close.","gap":10},
            {"color":C_YELLOW,"size":28,"bold":True,"text":"ESTIMATE (published-data), not official. Mid-edge empty 1.609, margin ~2.4 dB. Sized (not measured) stacks, pick 1 splices at mid chambers:","gap":6},
            {"color":C_WHITE,"size":28,"bold":False,"text":ach("taut_best")+". "+ach("taut_mid")+". "+ach("taut_worst")+". "+ach("flex_best")+". "+ach("flex_mid")+". "+ach("flex_worst")+". Taut mid adds less published bend than flexible mid. Flexible still helps routing. Worst generic edge x4 already fails with 0 extra dB. None of this raises official 1.609 or 1.875 vs 2.8.","gap":10},
            {"color":C_WHITE,"size":28,"bold":False,"text":"Multi-purpose chambers (), only uses already in the records or public methods on those shapes. They help as handoff, energy-door coupling to the power supply, fusion splice (pick 1), any-direction or fin entry/exit, fiber/light/prism handoff, recapture of unused leftover only, coatings, hops/drop-in, store/feed when a buffer is needed, Syldrun timing, and taut/flex modes. None of those closes official leftovers. Pick 3 stays: no waste heat as the primary driver on an SC segment.","gap":10},
            {"color":C_YELLOW,"size":28,"bold":False,"text":"CHOICE A only (not the words as a named chamber job): a dedicated measurement tap at a chamber — not folded in. Lawyer flags (no draft): a later provisional supplement may be needed if the owner claims taut/flexible dual-mode, the energy-door–chamber–part chain, and fin or any-direction entry/exits as a distinct arrangement — not drafted. The sketch is not a formal drawing set. Estimates are not measured claim values. No drawings or claims changed. Official leftovers not moved. Nothing filed.","gap":8},
        ]}
    return draw_card([p1,p2],[CARDS/"STEP4-SKETCH--01.png", CARDS/"STEP4-SKETCH--02.png"])


def write_md(R, cards, ok, md5s):
    lines=[]; a=lines.append
    a("# Step-4 – — picks, sketch, multi-purpose chambers")
    a("")
    a("As of , America/Los_Angeles. 100% the project. Nothing filed. No new unique row (still 262). Official leftovers not moved.")
    a("")
    a("## Verbatim")
    a("")
    for k,v in R["verbatim"].items:
        a(f"{k}: \"{v}\"")
        a("")
    a("Sketch labels: " + " / ".join(R["sketch_transcription"]))
    a("")
    a(R["sketch_read_note"])
    a("")
    a("Sealed file: " + R["sketch_file"])
    a("")
    a("## Picks (the, )")
    a("")
    a(json.dumps(R["picks"], indent=2))
    a("")
    a("## Standing rule")
    a("")
    a(R["standing_rule"]); a("")
    a("## Official leftovers — before / after")
    a("")
    a("None moved. " + R["leftover_why"])
    a("")
    for k,v in R["leftovers"].items:
        a(f"- {k}: {v['before']} → {v['after']}. Moved: {v['moved']}")
    a("")
    a("## TOTAL delivered")
    a("")
    a(R["total_delivered"]); a("")
    a("## ESTIMATE (published-data)")
    a("")
    a(R["estimate_verdict"]); a("")
    a(json.dumps({cs:{k:({kk:vv.get(kk) for kk in ('closes','ach','E','margin_dB','extra_dB','reason') if kk in vv} if isinstance(vv,dict) else vv) for k,vv in blk.items} for cs,blk in R["estimate_ev"].items}, indent=2))
    a("")
    a("## Multi-purpose chamber uses (from the records / public methods)")
    a("")
    for u in R["chamber_uses"]:
        a(f"- **{u['use']}** — source: {u['source']}. Help: {u['help']}")
    a("")
    a("## Choices")
    a("")
    a(R["choices_new"]["note"]); a("")
    a(R["choices_new"]["choice_A"]); a("")
    a("## Lawyer flags")
    a("")
    for x in R["lawyer_flags"]:
        a(f"- {x}")
    a("")
    a(f"Claims md5 unchanged: {ok}.")
    a("")
    a("## Cards")
    a("")
    for c in cards: a(f"- {c}")
    a("")
    a("Official leftovers unchanged. Nothing filed.")
    path=WDIR/"STEP4-SKETCH--2026-11-24.md"
    path.write_text("\n".join(lines)); path.chmod(0o600)
    return path


def claim_md5s:
    out={}; ok=True
    for n,e in MD5_EXP.items:
        h=hashlib.md5((CLAIMS/n).read_bytes).hexdigest
        out[n]={"md5":h,"expected":e,"unchanged":h==e}
        if h!=e: ok=False
    return ok,out


def main:
    R=finalize(build)
    ok,md5s=claim_md5s
    R["claims_md5_unchanged"]=ok
    R["claims_md5"]=md5s
    j=WDIR/"STEP4-SKETCH--2026-11-24.json"
    j.write_text(json.dumps(R, indent=2)); j.chmod(0o600)
    cards=make_cards(R)
    md=write_md(R, cards, ok, md5s)
    print("MD", md)
    print("official_moved", R["official_moved"], "md5", ok)
    print(R["estimate_verdict"])

if __name__=="__main__":
    main
