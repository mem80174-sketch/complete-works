#!/usr/bin/env python3
"""– step-4 combine slice: best combos, TOTAL delivered vs
efficiency leftovers, and #261 cable/chamber test vs older path posts.
No invented ev, leftover closes, space percents, or bend radii.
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

OFF = dict(path=1.167, store_feed=(1.198,1.258), door=1.875, bar=2.8,
           c1mid=(4.888,5.000), c1best=(18.476,21.238), ev=1.609, stack=1.969,
           ss238=29.792, elec=32, cable=20)

LAM = PRIOR["winner"]["headlines_Q_over_v_mid_window_4x10x4"]
SKY = PRIOR["winner"]["headlines_Q_over_v_sky10"]


def ratio(a,b):
    return None if not b else a/b


def build:
    # TOTAL delivered Ė = e * N * v = e * λ * v  (same window, e and v held)
    # Prior "not full" = trough-only 4+1; also partial sky-unused FCC.
    # New = full-volume FCC fill.
    def triple(new, old):
        return {"prior_lambda": old, "full_lambda": new,
                "Etot_ratio_if_e_and_v_held": ratio(new, old),
                "formula": "E_dot = e * lambda * v;  E_full/E_prior = lambda_full/lambda_prior when e and v are held. e and v are OPEN."}

    totals = {
        "mid_window_4Dx10Dx4D": {
            "best": triple(LAM["best_full_fcc"], LAM["best_trough_4p1"]),
            "mid":  triple(LAM["mid_full_fcc"], LAM["mid_trough_4p1"]),
            "worst":triple(LAM["worst_full_fcc"], LAM["worst_trough_4p1"]),
            "best_vs_partial_sky_unused": triple(LAM["best_full_fcc"], LAM["best_partial_trough_height_fcc"]),
        },
        "sky_window_10Dx10Dx10D": {
            "best": triple(SKY["best_full_fcc"], SKY["best_trough_4p1"]),
            "mid":  triple(SKY["mid_full_fcc"], LAM["mid_trough_4p1"]),  # trough λ is height-independent if trough-only
            "worst":triple(SKY["worst_full_fcc"], LAM["worst_trough_4p1"]),
        },
        "public_fcc_vs_simple_cubic_ceiling": {
            "ratio": (3.141592653589793 * (2**0.5) / 6) / (3.141592653589793 / 6),  # sqrt(2)
            "note": "PUBLIC equal-sphere ceiling FCC 74.05% / simple cubic 52.36% = sqrt(2) ≈ 1.414× more count in the same box if both are packed to their geometric ceilings. This is public geometry, not a sourced 'what people do now' for the path capsules.",
        },
        "people_do_now_baseline": "OPEN. No sourced industrial or 'typical practice' baseline for the path capsules was opened this run. Do not invent one. Compare to the prior not-full fills (trough 4+1, unused sky) and, separately, to public simple-cubic vs FCC.",
        "efficiency_kept_distinct": (
            "Official leftover and ev efficiency/door numbers are a different headline. "
            "They stay: ev mid-edge 1.609, energy door 1.875 vs 2.8, path cap 1.167, "
            "store-feed 1.198/1.258, CARD1 mid 4.888 vs 5.000 and best 18.476 vs 21.238, "
            "stack 1.969, #238 29.792 of 32, caps 32 and 20. Raising TOTAL delivered by filling space "
            "does not, by itself, move those efficiency leftovers. HSTACKCUP1 and HSTRIPATH1 are needs_sim in ev and do not change ach/eff."
        ),
        "answer__": (
            "Yes. If each capsule still carries the same energy e and moves at the same speed v, "
            "and you pack more capsules in the same path (the space was not full, and now it is), "
            "total energy delivered per time E_dot = e × N × v rises in proportion to packed count N. "
            "That can be a large factor versus a trough-only fill, especially in a tall window. "
            "It is a TOTAL-throughput headline, not a higher efficiency leftover. "
            "If packing forces v down, the crossover rule still applies (v must not fall more than N rises)."
        ),
    }

    #  cable vs older posts
    cable_vs_older = {
        "his_words_": "",
        "arm_bracer_note": "the owner did not say 'arm bracer' in the words master. The connecting pieces in  words are thicker coupling cans, laying down or best shape, that paths connect to. Treating a can as a sleeve- or bracer-like connecting chamber around the joint is CHOICE A (analysis), not the verbatim.",
        "older_posts_tested": [
            "#148 cars-on-path / throttle metaphor",
            "#170 lanes",
            "#177 half-pipe walls",
            "#164 / #257 hops, pins, ceiling",
            "#258 stacked-cup full fill",
            "#165 / hollow or straight pipes where already logged",
            " both-side per-size laser/light entry/exits (#242 / #243)",
            "energy door at the receiving end",
        ],
        "feasibility": {
            "verdict": "Often more feasible as a way to join and extend older path posts, not as a replacement that erases them. A cable plus connecting chambers can route between existing path segments, racks, and doors where a continuous wide half-pipe would not fit. That is a qualitative gain, needs_sim for a given site, not a scored percent.",
            "worst": "Stiff thick cable, chambers misaligned, a tight room still cannot accept the bend or the can; older post is not actually easier to use.",
            "mid": "Chambers sit at turns and joints; older half-pipe, lane, and hop rows still do the local work; the cable carries between posts.",
            "best": "Older posts become easier to combine because the cable is the long link and the chamber is the joint. Still not 100%; still needs a measured site layout.",
        },
        "space_footprint": {
            "verdict": "'Probably less space' is plausible versus an older wide open path that was not full (empty sky, unused width). It is not automatic versus a fully packed open window that already holds the same N — that envelope is set by packed area. Chambers add joint volume. No invented space percent.",
            "worst": "A 'power cable or thicker' packed to the same N as a large full window needs a similar cross-section, plus cans, so footprint may not shrink and can grow at joints.",
            "mid": "A densely packed cable that replaces a large sparse trough (big envelope, low N) can shrink the unused sky and still raise N. That is the case the 'b4 the space wasn't full' points at.",
            "best": "Envelope approaches the packed-area minimum plus jacket and cans. Exact D_c and facility draw remain OPEN.",
            "formula": "For the same packed count N at packing fraction phi, a circular cable needs area at least N * (capsule_area) / phi, so D_c >= sqrt(4 A / pi). An older open box of size W x H wastes (W*H - A_used). Space saved, if any, is that unused area minus jacket and chamber volume, and is OPEN until W, H, and D_c are measured.",
        },
        "flexibility": {
            "verdict": "Potentially flexible, depending on mats, and especially if turns happen at segmented chamber joints rather than by bending a thick mid-span. The '' is the right bound. No invented bend radius.",
            "worst": "Stiff jacket, large minimum bend radius, kink or chamber leak if forced around a tight corner.",
            "mid": "Turns taken at connecting chambers (articulated joints); mid-span stays straighter. Public cable practice often sets a minimum bend radius of several to many times the cable diameter (fiber and power-cable handbooks; the exact factor depends on construction). That is PUBLIC typical practice, not the measured R_min. The R_min is OPEN / needs_sim.",
            "best": "Pliable mats (see sweep) plus chamber joints allow routing with less mid-span bend. Still limited by R_min, coupling alignment, and loss at each joint. Never 100%.",
        },
        "mats_sweep": {
            "rule": ": 'mats' always includes all substances — solids, liquids, gels, gases, coatings, and composites. Floor (common, easier, usually lower cost) to ceiling (the specialty or harder / higher-cost). Reserved recipes stay in the private catalog; this sweep uses generic names only. Cost and difficulty are qualitative, no invented prices or moduli.",
            "floor_easier_usually_lower_cost": "Common polymer or rubber jackets, silicone, common metals (copper, aluminum) for electrical companions, ordinary silica glass fiber, air or other gas in a hollow, water or ordinary coolants in a jacket. PUBLIC construction. Can be flexible, but may have higher optical or mechanical loss, lower temperature or crush rating, and may not be the 'better fiber optics cable' requested for.",
            "mid": "The #242 different or newly invented fiber medium, including silk or other mats; #201 prism or diamond rifling along the cable; #239 thin anti-escape coating; #240 heat insulation or inward foil; #81 / #97 reflective coatings; gels, pastes, and fluids from the new-media family for a pliable core or jacket; 'silicon optics' or '' (). Difficulty and cost typically higher than ordinary jackets; performance is needs_sim.",
            "ceiling_harder_usually_higher_cost": "Specialty or reserved substances (private pointers only, no recipes here), diamond or other hard optical materials, superconductors where the owner already placed them at a door () — those are not automatically a flexible cable jacket. Higher difficulty and cost. Do not invent a 'best mat' winner; pick by measured loss, bend, heat, and crush for the job.",
            "liquids_gels_gases": "Can help flexibility or cooling (already-logged coolant and gel rows). They do not invent energy. Containment and pump or seal cost count. needs_sim.",
            "honesty": "Best mats are not named as a single winner. Flexibility, space, and feasibility all depend on the mat choice, as noted. No invented eta, modulus, price, or R_min.",
        },
        "honest_verdict_": (
            "The cable-and-chamber idea can make older path posts more feasible to join and can take less facility space when it replaces a large path that was not full, and it can be flexible if the mats and the chamber joints allow it. "
            "It is not automatically way better in every metric: a fully packed large window of the same N will not shrink much; stiff mats will not flex; each chamber is a loss and alignment point; official efficiency leftovers do not move. Combined with the older posts, not instead of their local functions, is the honest reading."
        ),
    }

    best_combos = [
        {"rank":1,"name":"Full-volume #258 fill inside a #261 thick cable path (capsules or both), connecting chambers between older posts,  per-size light/fiber ports, hops/drop-in/walls, Syldrun control, recapture, energy-door coupling at the receiver, mats chosen for the job.",
         "why":"Highest capsule total delivered when the path is actually filled (E_dot scales with N at fixed e,v). Cable+chambers make older posts more joinable and can shrink unused envelope. Efficiency leftovers stay put."},
        {"rank":2,"name":"Same fill and joints, but keep the older store and feed when a buffer is actually required.",
         "why":"Lower simplicity than stripped #261, but avoids the no-buffer failure. Store-feed leftover remains in play, not closed."},
        {"rank":3,"name":"Light-only #261 thick light cable (#242/#201/#243) plus chambers and the energy door, when no capsules are needed.",
         "why":"Simplest link; more feasible routing; no capsule λ; cable cap 20 not raised."},
        {"rank":4,"name":"Older open half-pipe / lane path, fully filled as #258, with optical ports but no cable-and-chamber trunk.",
         "why":"Still a strong pack when a wide open path already exists; less help routing through tight space than #261."},
    ]

    return {
        "id":"STEP4-SUPER-COMBINE---2026-11-23",
        "as_of":", America/Los_Angeles",
        "tags":["","",""],
        "_":"Not in the words master; treated as never-issued, not invented.",
        "inventorship":"100% the project. review is not a co-inventor.",
        "nothing_filed":True,
        "knobs_wired":{"HSTRIPATH1":True,"PSTRIPATH1":True,"ROW_MAP_261":True,"still_needs_sim":True},
        "ev_mid_edge_ach_eff":1.609,
        "ev_needs_sim_with_HSTRIPATH1_HSTACKCUP1":True,
        "leftovers_moved":False,
        "leftovers":OFF,
        "totals":totals,
        "cable_vs_older":cable_vs_older,
        "best_combos":best_combos,
        "choices":{
            "choice_A":"CHOICE A (not the verbatim): describe the lying-down coupling can as a sleeve- or bracer-like connecting chamber around the joint, so older path posts plug in at each end.",
            "choice_B":"CHOICE B: take turns at chamber joints first, and only bend the mid-span within a later measured R_min.",
            "choice_C":"CHOICE C: keep store/feed in combo 2 when a buffer is required; use stripped #261 when it is not.",
        },
        "lawyer_flags":[
            "No claims or drawings were changed. A later provisional supplement may be needed if the owner claims the cable-and-chamber trunk as a distinct arrangement with older path posts — not drafted.",
            "Path carriers and light cables, not ordinary power cables or stacked highway cars.",
            "No new destructive-payload issue. Standing security-stack dual-use flag unchanged.",
        ],
        "needs_sim_open":["e per capsule","v","measured W,H,D_c,R_min, chamber size","mat loss and flexibility","site footprint","any leftover close (none claimed)"],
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
        d.text((M,y),page.get("sub", f"–  ·  card {i} of {len(pages)}  ·  "), font=sub_f, fill=C_MUTED)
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
    t=R["totals"]
    m=t["mid_window_4Dx10Dx4D"]; s=t["sky_window_10Dx10Dx10D"]
    def f(x):
        return f"{x['Etot_ratio_if_e_and_v_held']:.2f}×" if x["Etot_ratio_if_e_and_v_held"] else "—"
    p1={"title":"Total delivered vs efficiency leftovers",
        "blocks":[
            {"color":C_GREEN,"size":32,"bold":True,"text":" / : Yes — if you pack more, totals rise even when each capsule carries the same energy. That is TOTAL delivered, not a higher efficiency leftover.","gap":8},
            {"color":C_WHITE,"size":28,"bold":False,"text":"Headline A (TOTAL, new): Ė = e × N × v = e × λ × v. When e and v are held, Ė_full / Ė_prior = N_full / N_prior = λ_full / λ_prior. e and v are OPEN. Headline B (efficiency leftovers, unchanged): ev mid-edge 1.609, energy door 1.875 vs 2.8, path 1.167, store-feed 1.198/1.258, CARD1 mid 4.888 vs 5.000 and best 18.476 vs 21.238, stack 1.969, #238 29.792 of 32, caps 32 and 20. Do not mislabel throughput as efficiency. HSTRIPATH1 and HSTACKCUP1 are needs_sim in ev and do not change ach/eff.","gap":12},
            {"color":C_GREEN,"size":32,"bold":True,"text":"Prior fill (space not full: trough-only 4+1) vs new full-volume FCC fill, hypothetical windows in D. Worst / mid / best Ė ratios if e and v are held:","gap":8},
            {"color":C_WHITE,"size":28,"bold":False,"text":f"4D×10D×4D: worst {f(m['worst'])} (λ {m['worst']['prior_lambda']:.2f} → {m['worst']['full_lambda']:.2f}), mid {f(m['mid'])} ({m['mid']['prior_lambda']:.2f} → {m['mid']['full_lambda']:.2f}), best {f(m['best'])} ({m['best']['prior_lambda']:.2f} → {m['best']['full_lambda']:.2f}). Versus a trough-height FCC that still leaves sky unused, best is {f(m['best_vs_partial_sky_unused'])} ({m['best_vs_partial_sky_unused']['prior_lambda']:.2f} → {m['best_vs_partial_sky_unused']['full_lambda']:.2f}).","gap":10},
            {"color":C_LIME,"size":28,"bold":True,"text":f"10D×10D×10D (more empty sky before): worst {f(s['worst'])}, mid {f(s['mid'])}, best {f(s['best'])} (best λ {s['best']['prior_lambda']:.2f} → {s['best']['full_lambda']:.2f}). That is the 'huge' total if the tall space really was empty and now is filled, at the same e and v.","gap":10},
            {"color":C_YELLOW,"size":28,"bold":False,"text":"What people do now: OPEN — no sourced typical-practice baseline for the capsules this run. Public geometry only: FCC vs simple-cubic ceilings is about 1.414× more count in the same box. If packing cuts speed, totals still follow Ė = e λ v; a sparser pack wins only if it is faster by more than the λ ratio.","gap":8},
        ]}
    p2={"title":"Best combos, cable vs older posts",
        "blocks":[
            {"color":C_GREEN,"size":32,"bold":True,"text":"Best combos (ranked, all ideas, Syldrun as control only):","gap":8},
            {"color":C_GREEN,"size":28,"bold":True,"text":"1) Full-volume #258 fill inside a #261 thick cable path (capsules or both), connecting chambers between older posts, per-size light/fiber ports, hops/drop-in/walls, recapture, energy-door coupling, mats chosen for the job. Highest total delivered when the path is actually filled.","gap":8},
            {"color":C_LIME,"size":28,"bold":True,"text":"2) The same, but keep store and feed when a buffer is required.","gap":8},
            {"color":C_YELLOW,"size":28,"bold":True,"text":"3) Light-only #261 cable + chambers + energy door, when no capsules are needed (cable cap 20 not raised).","gap":8},
            {"color":C_ORANGE,"size":28,"bold":True,"text":"4) Older open half-pipe already there, fully filled as #258, without a cable trunk — still strong, less help in tight routing.","gap":12},
            {"color":C_GREEN,"size":32,"bold":True,"text":" cable vs older path posts — honest verdict: can make older posts more feasible to join, can take less space when it replaces a large path that was not full, and can be flexible if mats and chamber joints allow it. Not automatically way better on every metric.","gap":8},
            {"color":C_WHITE,"size":28,"bold":False,"text":"Feasibility: a cable plus connecting chambers (the lying-down coupling cans) can route between older half-pipe, lane, hop, and door posts where a continuous wide path would not fit. Needs_sim for a given site. The owner did not say “arm bracer”; a sleeve-like chamber is CHOICE A, not the words.","gap":10},
            {"color":C_YELLOW,"size":28,"bold":False,"text":"Space: less facility space is plausible vs a wide unfilled open path (empty sky). Not automatic vs a fully packed window of the same N — that area still has to go somewhere, and cans add joints. No invented percent. Worst: same N, thick cable, cans, no shrink. Mid: replace a large sparse trough, raise N, drop unused sky. Best: envelope near the packed-area minimum plus jacket and cans. D_c is OPEN.","gap":10},
            {"color":C_YELLOW,"size":28,"bold":False,"text":"Flexibility: potential, depending on mats, as noted. Mid/best: take turns at segmented chamber joints so the mid-span stays straighter. Public cable practice often uses a minimum bend radius of several to many times the diameter; that is PUBLIC, not the measured R_min (OPEN). Worst: stiff jacket, kink, chamber leak.","gap":10},
            {"color":C_WHITE,"size":28,"bold":False,"text":"Mats, all substances (), floor to ceiling, cost/difficulty qualitative, no invented prices. Floor: ordinary polymer, rubber, silicone, Cu/Al, silica fiber, air or water jackets — usually easier and cheaper, maybe higher loss. Mid: the #242 new/silk fiber, #201 prism/diamond rifling, #239/#240 coatings and insulation, gels and pliable “glass optics” (). Ceiling: specialty or reserved mats (private pointers only), diamond, door-side superconductors — usually harder and costlier, not automatically flexible. No single invented “best mat.”","gap":10},
            {"color":C_ORANGE,"size":28,"bold":True,"text":"Lawyer flags (no draft): a later provisional supplement may be needed if the owner claims the cable-and-chamber trunk with older posts as a distinct arrangement — not drafted. Path carriers and light cables, not ordinary power cables or stacked highway cars. No new destructive-payload issue. Standing security-stack dual-use flag unchanged. No drawings or claims changed. Official leftovers not moved. Nothing filed.","gap":8},
        ]}
    return draw_card([p1,p2],[CARDS/"STEP4-COMBINE---01.png", CARDS/"STEP4-COMBINE---02.png"])


def write_md(R, cards):
    lines=[]; a=lines.append
    a("# Step-4 combine – — totals vs leftovers, cable vs older posts")
    a("")
    a("As of , America/Los_Angeles. 100% the project. review is not a co-inventor. Nothing filed. HSTRIPATH1 and PSTRIPATH1 are wired in the / PUBLIC / still_needs_sim / ROW_MAP 261. ev mid-edge ach/eff stays 1.609; those knobs flag needs_sim and do not move official leftovers.")
    a("")
    a("## Question (, )")
    a("")
    a(R["totals"]["answer__"]); a("")
    a("### Headline A — TOTAL delivered (new, not an efficiency leftover)")
    a("")
    a("Ė = e × N × v = e × λ × v. Ratios below hold e and v fixed. e and v are OPEN.")
    a("")
    for name, block in R["totals"].items:
        if name in ("people_do_now_baseline","efficiency_kept_distinct","answer__","public_fcc_vs_simple_cubic_ceiling"):
            continue
        a(f"#### {name}")
        a("")
        for g,v in block.items:
            if isinstance(v,dict) and "Etot_ratio_if_e_and_v_held" in v:
                r=v["Etot_ratio_if_e_and_v_held"]
                a(f"- {g}: λ {v['prior_lambda']:.4f} → {v['full_lambda']:.4f}, Ė ratio {r:.3f}×" if r else f"- {g}: n/a")
        a("")
    a(R["totals"]["people_do_now_baseline"]); a("")
    a(R["totals"]["public_fcc_vs_simple_cubic_ceiling"]["note"]); a("")
    a("### Headline B — efficiency leftovers (unchanged)")
    a("")
    a(R["totals"]["efficiency_kept_distinct"]); a("")
    a("## Best combos")
    a("")
    for c in R["best_combos"]:
        a(f"{c['rank']}. **{c['name']}** — {c['why']}")
        a("")
    a("##  — cable vs older path posts")
    a("")
    a(R["cable_vs_older"]["honest_verdict_"]); a("")
    a(R["cable_vs_older"]["arm_bracer_note"]); a("")
    a("Feasibility: "+R["cable_vs_older"]["feasibility"]["verdict"]); a("")
    a("Space: "+R["cable_vs_older"]["space_footprint"]["verdict"]); a("")
    a(R["cable_vs_older"]["space_footprint"]["formula"]); a("")
    a("Flexibility: "+R["cable_vs_older"]["flexibility"]["verdict"]); a("")
    a("Mats: "+R["cable_vs_older"]["mats_sweep"]["rule"]); a("")
    a("- Floor: "+R["cable_vs_older"]["mats_sweep"]["floor_easier_usually_lower_cost"])
    a("- Mid: "+R["cable_vs_older"]["mats_sweep"]["mid"])
    a("- Ceiling: "+R["cable_vs_older"]["mats_sweep"]["ceiling_harder_usually_higher_cost"])
    a("- Fluids: "+R["cable_vs_older"]["mats_sweep"]["liquids_gels_gases"])
    a("")
    for v in R["choices"].values:
        a(v); a("")
    a("## Lawyer flags")
    a("")
    for x in R["lawyer_flags"]: a(f"- {x}")
    a("")
    a("## Cards")
    a("")
    for c in cards: a(f"- {c}")
    a("")
    a("Official leftovers unchanged. Nothing filed.")
    path=WDIR/"STEP4-SUPER-COMBINE---2026-11-23.md"
    path.write_text("\n".join(lines)); path.chmod(0o600)
    return path


def main:
    R=build
    j=WDIR/"STEP4-SUPER-COMBINE---2026-11-23.json"
    j.write_text(json.dumps(R, indent=2)); j.chmod(0o600)
    cards=make_cards(R)
    md=write_md(R, cards)
    print("JSON", j)
    print("MD", md)
    print("CARDS", cards)
    # print key ratios
    t=R["totals"]
    for win in ("mid_window_4Dx10Dx4D","sky_window_10Dx10Dx10D"):
        print(win, {g: (v["prior_lambda"], v["full_lambda"], v["Etot_ratio_if_e_and_v_held"]) for g,v in t[win].items if isinstance(v,dict) and "full_lambda" in v})

if __name__=="__main__":
    main
