#!/usr/bin/env python3
""" HSTRIPATH1 — stripped no-store no-feed thick-path / light-cable variant.
Head-to-head vs full/older builds and the #258 full-path capsule winner.
No invented ev, leftover closes, optical η, or real cable sizes.
"""
from __future__ import annotations
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

WDIR = Path("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20")
CARDS = Path("/workspace/cards")
PRIOR = json.loads((WDIR/"STEP4-STACK-CUP-THROUGHPUT---2026-11-23.json").read_text)
FONT_REG="/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
FONT_BOLD="/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
C_BG=(12,14,16); C_GREEN=(46,204,113); C_LIME=(160,230,80)
C_YELLOW=(241,196,15); C_ORANGE=(230,126,34); C_RED=(231,76,60)
C_MUTED=(180,184,190); C_WHITE=(245,246,247); C_LINE=(40,48,52)

OFF = {
    "path_cap": 1.167, "store_feed": (1.198, 1.258),
    "energy_door": 1.875, "energy_bar": 2.8,
    "CARD1_mid": (4.888, 5.000), "CARD1_best": (18.476, 21.238),
    "ev": 1.609, "stack": 1.969, "ss238": 29.792,
    "elec_cap": 32, "cable_cap": 20,
}

# Reused capsule λ from the finished winner (hypothetical windows, units of D).
LAM = PRIOR["winner"]["headlines_Q_over_v_mid_window_4x10x4"]
SKY = PRIOR["winner"]["headlines_Q_over_v_sky10"]
HL  = PRIOR["hypothetical_highlights_L10D"]["best"]  # W,H,fcc_lambda, counts


def build:
    # Scale examples already computed: 4,6,10,12 D windows at g=0
    scale = [{"W":r["W"],"H":r["H"],"fcc_lambda":r["fcc_lambda"],"fcc_total":r["fcc_total"],
              "sc_total":r["sc_total"]} for r in HL if r["W"]==r["H"]]

    # Coupling shape sweep — qualitative only, no invented scores.
    shapes = [
        {"name":"lying-down can / cylinder (the named default)","note":"Aligns two path axes; simple handoff tunnel; dead volume at the sides of the can."},
        {"name":"upright can","note":"Shorter along the path, taller; may fit a vertical relay stack; less natural axial flow."},
        {"name":"sphere / ball joint","note":"No preferred axis; can take a turn; more unused volume for a given connection diameter."},
        {"name":"box / rectangle","note":"Easy packing of internals; corners are unused for a round path."},
        {"name":"cone / funnel / hourglass","note":"Useful if path thickness changes at the joint; adds a taper loss unless designed carefully."},
        {"name":"torus / elbow","note":"For a bend between tunnels; bend radius and mode/capsule loss are OPEN."},
        {"name":"hex can","note":"Tiles in a bundle of several paths; public honeycomb packing, the use is the handoff."},
    ]

    modes = {
        "light-only": {
            "what":"Thick light cable (#242/#201/#216/#96/#190 + diodes + #243 hops where no cable is better) + coupling cans + energy-door coupling at the receiver. No capsules, no store, no feed.",
            "better":"Simplest BOM; no capsule jam modes; fewer store/feed conversion stages.",
            "worse":"No capsule throughput λ; official cable cap 20 is not raised; light absorption and coupling-can insertion loss; no store buffer;  reverse-polar lift does not apply (that assist is for path carriers).",
            "leftovers":"Energy door still 1.875 vs 2.8 at the receiver. Store-feed 1.198/1.258 is not a function of this mode (omitted, not closed). Path cap 1.167 not automatically a light-cable close. Cable cap 20 unchanged.",
            "lambda_note":"No invented optical watts or η. Light throughput stays needs_sim and is capped by the official cable cap of 20; this mode does not inherit the capsule λ figures.",
        },
        "capsules-only": {
            "what":"Thick paths filled as the #258 full-volume FCC/HCP winner (4-cup tiled to the sky), no store, no feed; coupling cans are handoff / drop-in / hop chambers to the next tunnel. Reverse polar () is the optional charge-assist lift already scored on #258/#251.",
            "better":"Capsule λ scales with path cross-section (reused hypothetical windows). Same packing winner as –, now in a thicker cable-like path. No store/feed stage losses.",
            "worse":"No store buffer; a break or a jam can drop delivery until cleared. Coupling cans add handoff losses and can shrink usable packed length. Reverse polar remains weak (Earnshaw; not the official hold) and is not a λ multiplier.",
            "leftovers":"Energy door still present if this path also delivers energy. Store-feed omitted, not closed. Path cap 1.167: thickening can help utilization toward the cap, not above it, needs_sim, no measured close.",
            "lambda":{"4Dx4D_best_mid_worst":[LAM["best_full_fcc"],LAM["mid_full_fcc"],LAM["worst_full_fcc"]],
                      "4Dx4D_trough":[LAM["best_trough_4p1"],LAM["mid_trough_4p1"],LAM["worst_trough_4p1"]],
                      "10Dx10D_best_mid_worst":[SKY["best_full_fcc"],SKY["mid_full_fcc"],SKY["worst_full_fcc"]],
                      "scale_g0":scale,
                      "unit":"Q/v=λ, carriers per D of path, hypothetical windows, v OPEN"},
        },
        "both": {
            "what":"Light and capsules in the same thick path or in parallel, plus coupling-can relays and the energy-door end, plus reverse polar on the capsule part. Combined with the rest/older, as noted.",
            "better":"Can serve both jobs (energy/light link and capsule traffic) in one stripped layout. Capsule λ as in capsules-only if the fill still occupies the window; light is an added function, not a second copy of the same official number.",
            "worse":"Most complex of the three modes; possible interference between light and capsules (needs_sim). Do not double-count λ and an invented optical wattage. Still no store buffer; still the energy door; still cable cap 20 for the light part.",
            "leftovers":"Same as the other modes: no leftover door is closed. Official numbers stay unless a later measured close moves them.",
        },
    }

    verdict = {
        "short":"Not uniformly way better. Better on simplicity (no store, no feed) and on capsule throughput when the path is thickened and fully filled. Worse on buffering and store-feed capability. It does not close official leftovers or raise the cable cap of 20.",
        "answer_to_his_question":(
            "The new ideas are not automatically 'way better' on every metric. Combined with the rest and older ideas, as the owner also said, they are a strong variant: a stripped, thick, fully filled path with the light-cable and coupling-can links. "
            "They are better where fewer stages and a larger cross-section help, and worse where a store or a feed was doing a real job."
        ),
        "winner_mode":"Capsules-only or both, as a full-volume #258 fill of a thickened path, with the coupling cans as inter-tunnel handoffs and, if energy is also sent, light in parallel or in the same cable plus the energy-door coupling at the receiver. Light-only wins simplicity when the job is only a light/energy link and no capsules are needed, but it does not carry the capsule λ and remains under cable cap 20.",
        "where_better":[
            "Simplicity / parts count: no store, no feed.",
            "Possible cut in store/feed stage losses (unquantified, needs_sim, always under 100%).",
            "Capsule throughput: λ scales with path cross-section. Reused hypothetical full-FCC Q/v: 4D×10D×4D best/mid/worst 17.40 / 10.20 / 9.60; 10D×10D×10D 118.60 / 87.00 / 70.40. Thicker than that stays a formula (area ~ k²); real cable size is OPEN.",
            "Handoff between tunnels: a dedicated coupling can (the lying-down can as default) can do drop-in, hop, and light relay without a store.",
        ],
        "where_worse":[
            "No store buffer: a break, a dark interval, or a jam has nothing sitting in reserve (#259 fuel-on-top and #260 store-feed docks are not functions of this variant).",
            "Store-feed leftover 1.198 / 1.258 is omitted, not closed.",
            "Energy door 1.875 vs 2.8 remains at the receiving-end coupling; 'proper energy door coupling' does not close it.",
            "Coupling-can insertion loss and light absorption; more joints can mean more loss.",
            "Light-only does not inherit capsule λ and does not raise cable cap 20.",
            "Reverse polar () stays a weak optional capsule lift, not a new official number.",
            "Cost of very thick paths and many prism/laser/diode couplings is OPEN (not invented as cheaper).",
        ],
    }

    reverse = {
        "exact_phrase":"reverse polarization",
        "tag":"",
        "when":", America/Los_Angeles",
        "text":".",
        "rows":"#258 HSTACKCUP1 (charge-assist lift) and #251 HIONCV1 (electron add / knockoff). Charged lanes #173 are related (pos/neg) but not the same phrase.",
        "not_the_same":"Reverse prism (#96 / #190 HREVPRISM1) and reverse-mode heating (#22) are different recorded phrases, useful in the light cable, but they are not 'the reverse polar.'",
        "effect":(
            "On capsules-only and both: the same optional lift already scored on #258 — static charge in air is weak versus a macroscopic weight in the prior illustration (not official ev); Earnshaw: passive charge or maglev alone is not stable; the cup and walls remain the official hold. It does not multiply λ and does not move leftovers. "
            "On light-only: that lift does not apply. Reverse prisms may still help a light cable (refocus / recombine), which is a different tool."
        ),
    }

    losses = [
        {"loss":"No store buffer","worst":"A path break or a dark interval drops delivery to ~0 until repaired","mid":"Syldrun paces the stream; drop-in and hops repair local holes","best":"A short coupling-can reservoir is still not a store; do not relabel it as one","counter":"If buffering is required, keep a store (older build). This variant chooses not to."},
        {"loss":"Coupling-can misalignment or insertion loss","worst":"Joint blocks light or jams capsules","mid":"Sized ports and Syldrun timing; some loss counted","best":"Over-capped geometric pass, still under 100%","counter":"#248 pin-periscope for loss;  port priming; the per-size entry/exits from "},
        {"loss":"Light absorption / scatter in a long thick cable","worst":"Little useful light reaches the energy door","mid":"The #242 medium, #201 prism/diamond rifling, #239 anti-escape coating, leftover recapture","best":"Still not 100%; cable cap 20 not raised","counter":"The fiber and coating rows; #243 bounce/boost or a shorter hop"},
        {"loss":"Capsule jam in a thick fill","worst":"The whole tunnel stalls","mid":" drop-in, hops, walls","best":"Timed hops in the pitch gap, still not 100%","counter":"Same #258 counters; coupling cans as hop chambers"},
        {"loss":"Energy door still short of the pass bar","worst":"Delivered energy stays at the official 1.875 vs 2.8","mid":"Proper door coupling uses everything up to this point; no invented close","best":"Utilization toward the door, not above it, needs_sim","counter":"Do not claim a close; recapture leftover only"},
        {"loss":"Reverse polar assist fades or is weak","worst":"Treat as ~0; geometry holds the cups","mid":"Optional leftover assist","best":"Still stored energy, never new energy","counter":"Do not rely on it for the official hold"},
    ]

    return {
        "id":"STEP4-STRIPATH--2026-11-23",
        "as_of":", America/Los_Angeles",
        "tag":"",
        "unique_row":261,
        "knob":"HSTRIPATH1",
        "public_knob":"PSTRIPATH1",
        "inventorship":"100% the project. review is not a co-inventor.",
        "nothing_filed":True,
        "no_drawings_or_claims_changes":True,
        "verdict":verdict,
        "modes":modes,
        "reverse_polar":reverse,
        "coupling_shapes":shapes,
        "losses_and_his_counters":losses,
        "official":OFF,
        "leftovers_status":"Unchanged. Path 1.167, store-feed 1.198/1.258 (omitted in this variant, not closed), energy door 1.875 vs 2.8, CARD1 mid 4.888 vs 5.000 and best 18.476 vs 21.238, ev 1.609, stack 1.969, #238 29.792 of 32. Caps 32 and 20 respected; light cable does not raise 20.",
        "choices":{
            "choice_1":"CHOICE 1 (analysis, not a second row): default the inter-path coupling to the lying-down can when two tunnels are in line.",
            "choice_2":"CHOICE 2: use a funnel/hourglass can if thickness changes, or a torus/elbow if the path turns — shapes are PUBLIC; the use is the handoff internals.",
            "choice_3":"CHOICE 3: pick light-only when the job is only a light/energy link; pick capsules-only or both when capsule traffic matters. Do not run an empty sky or a store-less design if a buffer is actually required.",
        },
        "rows_pulled":["#261 HSTRIPATH1 (this row)","#258 HSTACKCUP1","#242 HNEWFIB1","#243 HNOCABLE1","#201 prism/diamond along fiber","#216 / #96 / #190 prism converters and reverse prism","#251 /  reverse polarization","#173 charged lanes (related)","#239 anti-escape coating","#248 pin-periscope","#164 / #177 / #257 hops and walls","energy door","HSYLCTL1"],
        "lawyer_flags":[
            "No claims or drawings were changed. A later provisional supplement may be needed if the owner claims this stripped no-store no-feed thick-path / light-cable / coupling-can architecture as a distinct arrangement — not drafted.",
            "Path carriers and light cables, not stacked highway cars or a claim to have invented ordinary power cables.",
            "No new destructive-payload issue. Standing security-stack dual-use flag unchanged.",
        ],
        "needs_sim_open":[
            "Real path/cable thickness, coupling-can size, and insertion loss",
            "Optical η and whether a thick light cable can approach (not exceed) cable cap 20",
            "Stage-loss savings from omitting store/feed (unquantified)",
            "Interference in the 'both' mode",
            "Any leftover close (none claimed)",
        ],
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
        title_f=_font(FONT_BOLD,36); sub_f=_font(FONT_REG,28)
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
        d.text((M,y),page.get("sub", f"  ·  card {i} of {len(pages)}  ·  "), font=sub_f, fill=C_MUTED)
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
        out.append(str(path)); print("wrote",path,img.size)
    return out


def make_cards(R):
    p1={"title":"Stripped thick-path / light-cable — verdict",
        "blocks":[
            {"color":C_GREEN,"size":32,"bold":True,"text":"New unique row #261 HSTRIPATH1 (). Not a second #242, #243, or #258.","gap":8},
            {"color":C_YELLOW,"size":32,"bold":True,"text":"Are the new ideas way better? Not uniformly. Better on simplicity and on capsule throughput when the path is thickened and fully filled. Worse on buffering and store-feed capability. Official leftovers are not closed.","gap":10},
            {"color":C_WHITE,"size":28,"bold":False,"text":"The words, : ; paths like a thick power cable or thicker; proper energy-door coupling at the receiving end; a light cable from the prism / light / laser / diode designs; thicker coupling cans (laying down or best shape) between tunnels; ; combined with the rest and older.","gap":12},
            {"color":C_GREEN,"size":32,"bold":True,"text":"Winner mode: capsules-only or both — a full-volume #258 fill of a thickened path, with the coupling cans as inter-tunnel handoffs, and light plus the energy-door coupling if energy is also sent. Light-only wins simplicity when the job is only a light/energy link.","gap":8},
            {"color":C_WHITE,"size":28,"bold":False,"text":"Capsule Q/v=λ on hypothetical windows (v OPEN; reused from the finished #258 fill). 4D×10D×4D full FCC best/mid/worst: 17.40 / 10.20 / 9.60 (counts 174 / 102 / 96). Trough-only 4+1: 2.50 / 1.85 / 1.47. 10D×10D×10D: 118.60 / 87.00 / 70.40. Thicker paths scale about with area (k²); real cable size is OPEN. Light-only has no capsule λ and does not raise the official cable cap of 20; optical watts and η are not invented.","gap":10},
            {"color":C_LIME,"size":28,"bold":True,"text":"Where it’s better: fewer stages (no store, no feed); possible cut in those stage losses (needs_sim, always under 100%); larger cross-section for capsules; coupling cans as dedicated handoffs.","gap":8},
            {"color":C_ORANGE,"size":28,"bold":True,"text":"Where it’s worse: no store buffer; store-feed 1.198/1.258 omitted, not closed; energy door 1.875 vs 2.8 still at the receiver; coupling and light losses; light-only misses capsule λ; cost of very thick paths is OPEN.","gap":8},
        ]}
    p2={"title":"Reverse polar, leftovers, step4",
        "blocks":[
            {"color":C_GREEN,"size":32,"bold":True,"text":"Reverse polar =  “reverse polarization,” : “… electron thing to add or knockoff… meglev.” Rows #258 and #251.","gap":8},
            {"color":C_YELLOW,"size":28,"bold":False,"text":"Effect: on capsules-only and both, it is the same optional charge-assist lift already scored — weak versus a macroscopic weight in the prior illustration (not official ev); Earnshaw: not stable alone; the cup and walls remain the official hold. It does not multiply λ and does not move leftovers. On light-only, that lift does not apply. Reverse prism (#96 / #190) and reverse-mode heating (#22) are different phrases, useful in a light cable, but they are not “the reverse polar.”","gap":12},
            {"color":C_GREEN,"size":32,"bold":True,"text":"Official leftovers — unchanged. Energy door 1.875 vs 2.8 remains. Store-feed 1.198/1.258 is omitted in this variant, not closed. Path 1.167: thickening can help utilization toward the cap, not above it, needs_sim. ev 1.609, stack 1.969, CARD1 mid 4.888 vs 5.000 and best 18.476 vs 21.238, #238 29.792 of 32. Caps 32 and 20 respected; a light cable does not raise 20.","gap":10},
            {"color":C_WHITE,"size":28,"bold":False,"text":"Coupling-shape sweep (qualitative; no invented winner): the lying-down can aligns two tunnels; upright can; sphere/ball for a turn; box; cone/funnel/hourglass if thickness changes; torus/elbow for a bend; hex can to tile a bundle. PUBLIC shapes; the use is the handoff internals. CHOICE 1: default to the lying-down can. CHOICE 2: funnel or torus when the path changes size or turns. CHOICE 3: light-only only when no capsules are needed; keep a store if a buffer is actually required.","gap":10},
            {"color":C_ORANGE,"size":28,"bold":False,"text":"Losses and the counters: no buffer — don’t relabel a can as a store; if you need reserve, keep the older store. Joint loss — #248 pin-periscope,  priming,  per-size ports. Light loss — #242, #201, #239, #243. Capsule jam —  drop-in, hops, walls. Energy door short — proper coupling, no invented close, recapture leftover only. Reverse polar weak — do not rely on it.","gap":10},
            {"color":C_WHITE,"size":28,"bold":False,"text":"Step4: new row #261 HSTRIPATH1. Pulled, not duplicated: #258, #242, #243, #201, #216, #96, #190, #251, #173, #239, #248, #164, #177, #257, energy door, HSYLCTL1 (control only). Diodes in all combos. CARD1, CARD2, SYL-S1, SYL-S2 stay open.","gap":10},
            {"color":C_ORANGE,"size":28,"bold":True,"text":"Lawyer flags (no draft): a later provisional supplement may be needed if the owner claims this stripped thick-path / light-cable / coupling-can architecture as a distinct arrangement — not drafted. Path carriers and light cables, not ordinary power cables or stacked highway cars. No new destructive-payload issue. Standing security-stack dual-use flag unchanged. No drawings or claims files were changed.","gap":8},
            {"color":C_RED,"size":28,"bold":False,"text":"Open / needs_sim: real thickness and can size; optical η; stage-loss savings; ‘both’ mode interference; any leftover close (none claimed). Content and checks only. Nothing filed.","gap":8},
        ]}
    return draw_card([p1,p2],[CARDS/"STRIPATH--01.png", CARDS/"STRIPATH--02.png"])


def write_md(R, cards):
    lines=[]; a=lines.append
    a("# Step-4 stripped thick-path / light-cable variant —  — #261 HSTRIPATH1")
    a("")
    a("As of , America/Los_Angeles. 100% the project. review is not a co-inventor. Nothing filed. No drawings or claims changes. New unique row #261.")
    a("")
    a("## Verdict")
    a("")
    a(R["verdict"]["short"]); a("")
    a(R["verdict"]["answer_to_his_question"]); a("")
    a("**Winner mode:** "+R["verdict"]["winner_mode"]); a("")
    a("Where better:"); a("")
    for x in R["verdict"]["where_better"]: a(f"- {x}")
    a("")
    a("Where worse:"); a("")
    for x in R["verdict"]["where_worse"]: a(f"- {x}")
    a("")
    a("## Three modes")
    a("")
    for k,v in R["modes"].items:
        a(f"### {k}"); a(""); a(v["what"]); a(""); a("Better: "+v["better"]); a(""); a("Worse: "+v["worse"]); a(""); a(v["leftovers"]); a("")
        if "lambda" in v: a(json.dumps(v["lambda"], indent=2)); a("")
        if v.get("lambda_note"): a(v["lambda_note"]); a("")
    a("## Reverse polar")
    a("")
    rp=R["reverse_polar"]
    a(f"**{rp['tag']}** ({rp['when']}): “{rp['text']}” Exact phrase: {rp['exact_phrase']}. Rows: {rp['rows']}")
    a(""); a(rp["not_the_same"]); a(""); a(rp["effect"]); a("")
    a("## Coupling shapes")
    a("")
    for s in R["coupling_shapes"]: a(f"- **{s['name']}:** {s['note']}")
    a("")
    a("## Losses and the counters")
    a("")
    for L in R["losses_and_his_counters"]:
        a(f"- **{L['loss']}.** Worst: {L['worst']}. Mid: {L['mid']}. Best: {L['best']}. Counter: {L['counter']}")
    a("")
    a("## Leftovers and flags")
    a(""); a(R["leftovers_status"]); a("")
    for v in R["choices"].values: a(v); a("")
    for x in R["rows_pulled"]: a(f"- {x}")
    a("")
    for x in R["lawyer_flags"]: a(f"- {x}")
    a("")
    a("## Cards")
    a("")
    for c in cards: a(f"- {c}")
    a("")
    a("Official leftovers unchanged. Nothing filed.")
    path=WDIR/"STEP4-STRIPATH--2026-11-23.md"
    path.write_text("\n".join(lines)); path.chmod(0o600)
    return path


def main:
    R=build
    j=WDIR/"STEP4-STRIPATH--2026-11-23.json"
    j.write_text(json.dumps(R, indent=2)); j.chmod(0o600)
    cards=make_cards(R)
    md=write_md(R, cards)
    print("JSON", j, j.stat.st_size)
    print("MD", md)
    print("CARDS", cards)

if __name__=="__main__":
    main
