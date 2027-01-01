#!/usr/bin/env python3
"""Combined – addendum: keep prior throughput results, add
both-side optical entry/exit (), verify the optic-cable name
( / ). No invented ev or real path dims. No new unique row.
"""
from __future__ import annotations
import json, math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

WDIR = Path("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20")
CARDS = Path("/workspace/cards")
PRIOR = json.loads((WDIR / "STEP4-STACK-CUP-THROUGHPUT---2026-11-23.json").read_text)
FONT_REG = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

GAPS = {"best": 0.0, "mid": 0.10, "worst": 0.20}
# Labeled hypothetical port lengths, not measured hardware.
LPORT_D = {"best": 1.0, "mid": 2.0, "worst": 4.0}
# Optical window thickness hypotheses (thin face), not measured.
LOPT_D = {"best": 0.0, "mid": 0.25, "worst": 0.5}

C_BG=(12,14,16); C_GREEN=(46,204,113); C_LIME=(160,230,80)
C_YELLOW=(241,196,15); C_ORANGE=(230,126,34); C_RED=(231,76,60)
C_MUTED=(180,184,190); C_WHITE=(245,246,247); C_LINE=(40,48,52)


def port_recovery(L, L_port, L_opt):
    """Usable packed fraction of a window of length L when each end
    occupies L_port (old hardware) or L_opt (optical window). Both sides = 2 ends.
    """
    pack_old = max(0.0, L - 2.0 * L_port)
    pack_new = max(0.0, L - 2.0 * L_opt)
    frac_old = pack_old / L if L else 0.0
    frac_new = pack_new / L if L else 0.0
    gain = (frac_new / frac_old) if frac_old > 0 else None
    return {
        "L": L, "L_port": L_port, "L_opt": L_opt,
        "packed_length_old": pack_old, "packed_length_new": pack_new,
        "frac_old": frac_old, "frac_new": frac_new, "gain": gain,
        "formula": "Q_old = λ v (L-2 L_port)/L;  Q_new = λ v (L-2 L_opt)/L;  gain = (L-2 L_opt)/(L-2 L_port). L_port and L_opt are OPEN; values here are labeled hypotheses.",
    }


def build:
    mid_l = PRIOR["winner"]["headlines_Q_over_v_mid_window_4x10x4"]
    mid_c = PRIOR["winner"]["headlines_counts_mid_window_4x10x4"]
    sky = PRIOR["winner"]["headlines_Q_over_v_sky10"]
    hl = PRIOR["hypothetical_highlights_L10D"]
    xo = PRIOR["crossovers_v_ratio_to_beat_full_fcc"]["mid_window"]

    L = 10.0  # same illustrative window length, units of D
    # λ of full FCC fill on 4x10x4 and 10x10x10
    lam = {
        "mid4": {"best": mid_l["best_full_fcc"], "mid": mid_l["mid_full_fcc"], "worst": mid_l["worst_full_fcc"]},
        "sky10": {"best": sky["best_full_fcc"], "mid": sky["mid_full_fcc"], "worst": sky["worst_full_fcc"]},
        "trough4": {"best": mid_l["best_trough_4p1"], "mid": mid_l["mid_trough_4p1"], "worst": mid_l["worst_trough_4p1"]},
    }

    ports = {}
    for g in GAPS:
        rec = port_recovery(L, LPORT_D[g], LOPT_D[g])
        rec["Q_over_v_old_mid4"] = lam["mid4"][g] * rec["frac_old"]
        rec["Q_over_v_new_mid4"] = lam["mid4"][g] * rec["frac_new"]
        rec["Q_over_v_old_sky10"] = lam["sky10"][g] * rec["frac_old"]
        rec["Q_over_v_new_sky10"] = lam["sky10"][g] * rec["frac_new"]
        rec["Q_over_v_trough_mid4"] = lam["trough4"][g]  # trough already doesn't use the sky; still can have port waste, applied separately
        rec["Q_over_v_trough_with_old_ports"] = lam["trough4"][g] * rec["frac_old"]
        rec["n_face_approx_mid4"] = lam["mid4"][g]  # carriers in a 1D slab ≈ admission target per D of travel at v=1
        rec["coupling_eta"] = "OPEN / needs_sim — do not invent a coupling efficiency. Best run is over-capped as η→1; real η is under 100%."
        ports[g] = rec

    optic = {
        "_guess": "Prism optic maybe?",
        "guess_accepted": False,
        "reason": (
            "The record does not name the optic *cable* 'prism optic' or 'prism-optic'. "
            "The word in front of optic/optical in the cable is 'fiber'."
        ),
        "cable_name": "fiber optic / fiber optics cable",
        "word_before_optical": "fiber",
        "quotes": [
            {
                "tag": "",
                "when": ", America/Los_Angeles",
                "text": ".",
                "row": "#193 / later folded into #242 family",
            },
            {
                "tag": "",
                "when": ", America/Los_Angeles",
                "text": "?",
                "row": "#242 HNEWFIB1",
            },
            {
                "tag": "",
                "when": ", America/Los_Angeles",
                "text": ".",
                "row": "#201",
                "note": "Prism is used *with/along* the fiber optics cable; it is not the recorded name of the cable.",
            },
        ],
        "related_not_the_cable_name": [
            {
                "term": "free space optical",
                "tag": "",
                "when": ", America/Los_Angeles",
                "text": ".",
                "row": "#243 HNOCABLE1",
                "note": "This is the no-cable / laser-or-light link, which 's entry/exit points also tie to. 'Free space' sits in front of 'optical', but it is not the name of the optic *cable*.",
            },
            {
                "term": "prism optical memory / HBM stack",
                "row": "#7",
                "note": "A recorded prism-optical *memory* name, not the fiber-optics cable.",
            },
            {
                "term": "silicon optics / bulletproof glass optics",
                "tag": " / ",
                "when": " and ",
                "note": "Other optics variants named; not the cable title.",
            },
        ],
        "filename_not_his_cable_name": "IDEA-PRISM-OPTICAL-STACK.md is a source-log filename in the words master, not a name provided the cable.",
    }

    winner = {
        "name": (
            "Best combo: upscale the 4+1 into a full-volume fill of the path in all directions "
            "(width, length, and sky) with the 4-cup tiled as FCC or hex/HCP (same 74.05% ceiling), "
            "keep hops, drop-in, and half-pipe walls inside that fill, and replace both-side entry/exit "
            "hardware with per-capsule-size laser/light links (the free-space optical / #243, and/or the "
            "fiber optics cable / #242) so the path can be packed through the old port zones and sent "
            "directly to the next point."
        ),
        "his_words": " upscale and stuff through;  covering the sky and entire path is 'better prob';  both-side sized entry/exits as laser or light like the optic cable, to fill perfectly and send to the next point.",
        "equal_v": "At equal v, full-volume fill plus recovered end/side volume beats a trough 4+1 and beats a full fill that still wastes port length. Coupling efficiency and real L_port / L_opt stay OPEN.",
    }

    return {
        "id": "STEP4-STACK-CUP-COMBO---2026-11-23",
        "as_of": ", America/Los_Angeles",
        "tags": ["","","","","","","","",""],
        "__": "Not in the words master at ingest; treated as never-issued, not invented.",
        "inventorship": "100% the project. review is not a co-inventor.",
        "nothing_filed": True,
        "no_drawings_or_claims_changes": True,
        "new_unique_row": False,
        "unique_row_primary": 258,
        "pulled": ["#258 HSTACKCUP1", "#242 HNEWFIB1 fiber-optics cable", "#243 HNOCABLE1 free-space optical / light / lasers",
                   "#201 prism/diamond rifling along the fiber", "#193 new fiber optic cables ()",
                   "#7 prism optical memory (not the cable name)", "#251","#224","#257","#177","#164","#148","#170",
                   "#76/#194/#196","#259","#260","#249 straight-through","#248 pin-periscope loss","HSYLCTL1"],
        "files_intact": True,
        "prior_throughput_reused": str(WDIR / "STEP4-STACK-CUP-THROUGHPUT---2026-11-23.json"),
        "optic_cable_name": optic,
        "winner": winner,
        "prior_headlines": {"mid_window_4x10x4_Q_over_v": mid_l, "mid_window_counts": mid_c, "sky10_Q_over_v": sky},
        "ports": ports,
        "port_assumptions": {
            "LPORT_D": LPORT_D, "LOPT_D": LOPT_D,
            "note": "L_port, L_opt, coupling η, and per-port rate are OPEN / needs_sim. The numbers below apply those labeled hypotheses to the already-computed λ values. They are not measured hardware.",
        },
        "hypothetical_highlights_L10D": hl,
        "crossovers_mid_window": xo,
        "choices": {
            "choice_1": "CHOICE 1 (analysis, not a new row): treat tightly tiled 'one group per' and one giant group as the same full-volume FCC/HCP fill, and fill to the sky.",
            "choice_2": "CHOICE 2: keep jumps in the 'just enough space' pitch, not in an empty sky.",
            "choice_3": "CHOICE 3: use a reserved corridor or small separate groups only if a measured v or jam-recovery advantage beats the crossover λ ratio.",
            "choice_4": "CHOICE 4: size a full-face bank of laser/light ports to the packed cross-section (one aperture family per capsule size) on both ends, and on the sides where side-load helps, so admission can match the fill. Do not invent η.",
        },
        "lawyer_flags": [
            "No claims or drawings were changed. A provisional supplement may later be needed if the owner claims a specific packed arrangement, or a specific both-side per-size optical entry/exit arrangement, as distinct from public fiber, free-space optical, and sphere packing — not drafted.",
            "These are path carriers / capsules, not stacked highway cars.",
            "No new destructive-payload issue. Standing security-stack dual-use flag unchanged.",
        ],
        "leftovers": "Unchanged: path 1.167, store-feed 1.198/1.258, energy door 1.875 vs 2.8, CARD1 mid 4.888 vs 5.000 and best 18.476 vs 21.238, ev 1.609, stack 1.969, #238 29.792 of 32. Caps 32 and 20 respected. This does not raise the official cable cap of 20. CARD1, CARD2, SYL-S1, SYL-S2 stay open.",
        "needs_sim_open": [
            "Real carrier shape and mass; measured W, H, pipe radius",
            "Measured Syldrun gap, headway, and speed v",
            "Measured L_port, L_opt, coupling η, and per-port send rate (no invented optical efficiency)",
            "Leave rate and hop/drop-in success (no invented catch rate)",
            "Any ev or leftover-door close (none claimed)",
        ],
    }


def _font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, font, width):
    words=text.split; lines=[]; cur=""
    for w in words:
        trial=w if not cur else cur+" "+w
        if draw.textlength(trial, font=font)<=width:
            cur=trial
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
            y += len(lines)*int(blk["size"]*1.28) + blk.get("gap",14)
        y+=8+12+40+80; H=y+80
        img=Image.new("RGB",(W,H),C_BG); d=ImageDraw.Draw(img); y=36
        d.rectangle([0,0,W,8],fill=C_GREEN)
        for line in wrap(d,page["title"],title_f,W-2*M):
            d.text((M,y),line,font=title_f,fill=C_GREEN); y+=44
        d.text((M,y), page.get("sub", f"–  ·  card {i} of {len(pages)}  ·  "), font=sub_f, fill=C_MUTED)
        y+=40; d.line([M,y,W-M,y],fill=C_LINE,width=2); y+=18
        for blk in page["blocks"]:
            font=_font(FONT_BOLD if blk.get("bold") else FONT_REG, blk["size"])
            lines=wrap(d,blk["text"],font,W-2*M)
            lh=int(blk["size"]*1.28)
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
    p=R["ports"]; mid=R["prior_headlines"]["mid_window_4x10x4_Q_over_v"]
    cnt=R["prior_headlines"]["mid_window_counts"]; sky=R["prior_headlines"]["sky10_Q_over_v"]
    hl=R["hypothetical_highlights_L10D"]
    xb=R["crossovers_mid_window"]["best"]
    def rowline(r, prefix=""):
        gr=f"{r['gain_ratio']:.2f}×" if r.get("gain_ratio") else "—"
        return (f"W={r['W']}D H={r['H']}D: grid {r['sc_row']}×{r['sc_col']}×{r['sc_height']}={r['sc_total']}; "
                f"FCC h={r['fcc_height']} tot {r['fcc_total']} (λ={r['fcc_lambda']:.1f}); nest +{r['extra_layers']}L / +{r['extra_carriers']} ({gr}).")

    p1={
        "title": "Best path combo — and the optic name",
        "blocks":[
            {"color":C_GREEN,"size":32,"bold":True,"text":"Build: #258 HSTACKCUP1. No new unique row. Files from the earlier throughput pass are intact and reused.","gap":8},
            {"color":C_GREEN,"size":32,"bold":True,"text":"Optic cable name: “fiber optic” / “fiber optics cable.” The word in front of optic is fiber.  “Prism optic maybe?” is not accepted.","gap":8},
            {"color":C_WHITE,"size":28,"bold":False,"text":" (): “.”  (): “making a better fiber optics cable” — unique row #242 HNEWFIB1.  (): “” — prism is used with the cable (#201), it is not the recorded cable name. #7 is “prism optical memory,” a different row, not the cable.","gap":10},
            {"color":C_YELLOW,"size":28,"bold":False,"text":"For ’s laser/light entry/exits and direct send to the next point, also tie to  (): “” — #243 HNOCABLE1. “Free space” sits in front of “optical,” but that is the no-cable beamed link, not the cable title.","gap":12},
            {"color":C_GREEN,"size":32,"bold":True,"text":"Winner (best combo): upscale 4+1 into a full-volume fill of the path in all directions (width, length, and sky), 4-cup tiled as FCC or hex/HCP, with hops, drop-in, and walls kept in the fill, and both-side per-size laser/light entry/exits so the old port zones can be packed and the stream can go point-to-point.","gap":8},
            {"color":C_LIME,"size":28,"bold":False,"text":"At equal speed v, covering the sky beats a trough-only 4+1, and recovering entry/exit volume beats a fill that still wastes bulky ports. Q = λv. v, L_port, L_opt, and coupling η are OPEN — no invented speed or optical efficiency. Tightly tiled “one group per” with shared supporters is the same fill as one giant group.","gap":12},
            {"color":C_WHITE,"size":28,"bold":False,"text":f"Hypothetical 4D×10D×4D, full FCC fill, Q/v=λ. Best/mid/worst: {mid['best_full_fcc']:.2f} (count {cnt['best_full_fcc_count']}) / {mid['mid_full_fcc']:.2f} ({cnt['mid_full_fcc_count']}) / {mid['worst_full_fcc']:.2f} ({cnt['worst_full_fcc_count']}); with 1-of-4 vacant (arithmetic, not a measured rate): {mid['worst_full_fcc_with_1of4_vacancy']:.2f}. Trough-only 4+1 train: {mid['best_trough_4p1']:.2f} / {mid['mid_trough_4p1']:.2f} / {mid['worst_trough_4p1']:.2f}. Partial FCC, sky unused, best {mid['best_partial_trough_height_fcc']:.2f}.","gap":10},
            {"color":C_WHITE,"size":28,"bold":False,"text":f"Larger hypothetical 10D×10D×10D (more sky): full FCC best/mid/worst λ={sky['best_full_fcc']:.2f} / {sky['mid_full_fcc']:.2f} / {sky['worst_full_fcc']:.2f}. Trough-only 4+1 best still {sky['best_trough_4p1']:.2f}. Real W,H stay OPEN.","gap":10},
            {"color":C_YELLOW,"size":28,"bold":False,"text":f" ports, same 4×10×4 window, labeled L_port/L_opt hypotheses (not measured). Best (L_port=1D, L_opt=0): old λ_eff={p['best']['Q_over_v_old_mid4']:.2f}, new {p['best']['Q_over_v_new_mid4']:.2f}, gain {p['best']['gain']:.2f}×. Mid (2D / 0.25D): old {p['mid']['Q_over_v_old_mid4']:.2f}, new {p['mid']['Q_over_v_new_mid4']:.2f}, gain {p['mid']['gain']:.2f}×. Worst (4D / 0.5D): old {p['worst']['Q_over_v_old_mid4']:.2f}, new {p['worst']['Q_over_v_new_mid4']:.2f}, gain {p['worst']['gain']:.2f}×. Coupling η is OPEN and is not multiplied in.","gap":8},
        ],
    }

    best_tbl="Best (g=0), L=10D hypothetical. "+" ".join(rowline(r) for r in hl["best"])
    mid_tbl="Mid (g=10%, assumption). "+" ".join(rowline(r) for r in hl["mid"])
    worst_tbl="Worst (g=20%, assumption). "+" ".join(rowline(r) for r in hl["worst"])
    xr_t=xb["B_train_4p1_trough_only"]["v_ratio_needed_to_beat_full_fcc"]
    xr_p=xb["C_partial_fcc_trough_height_only"]["v_ratio_needed_to_beat_full_fcc"]
    xr_s=xb["B_train_4p1_upscaled_separate_no_share"]["v_ratio_needed_to_beat_full_fcc"]

    p2={
        "title": "Table, crossovers, step4",
        "blocks":[
            {"color":C_GREEN,"size":32,"bold":True,"text":" hypothetical table — row × column × height, units of D, no invented real path size. Formulas: p=D(1+g); n_row=floor((W−D)/p)+1, n_col=floor((L−D)/p)+1, n_height=floor((H−D)/p)+1, total=product. FCC nest z=p/√2.","gap":10},
            {"color":C_GREEN,"size":28,"bold":True,"text":best_tbl,"gap":10},
            {"color":C_YELLOW,"size":28,"bold":True,"text":mid_tbl,"gap":10},
            {"color":C_ORANGE,"size":28,"bold":True,"text":worst_tbl,"gap":10},
            {"color":C_WHITE,"size":28,"bold":False,"text":"Vertical stacks (FCC, large floor, g=0): 2D→2 layers; 3D→3; 4D→5; 6D→8; 8D→10; 10D→13; 12D→16. Straight grid only 2,3,4,6,8,10,12. The nest is the sky-cover gain.","gap":12},
            {"color":C_GREEN,"size":32,"bold":True,"text":"Crossover: a sparser combo beats full-volume FCC only if it is faster by more than λ_FCC / λ_other. v is OPEN.","gap":8},
            {"color":C_YELLOW,"size":28,"bold":False,"text":f"On 4D×10D×4D at best (g=0): trough-only 4+1 must be about {xr_t:.2f}× faster; trough-height partial FCC about {xr_p:.2f}×; separate non-sharing upscaled 4+1 about {xr_s:.2f}×. A bulky-port fill loses to optical ports whenever L_opt < L_port (formula gain (L−2L_opt)/(L−2L_port)), even at the same v.","gap":12},
            {"color":C_LIME,"size":28,"bold":True,"text":"Runners-up: (1) full-volume hex/HCP in the same window — same 74.05% ceiling, finite-window count can differ by wall fit; (2) full fill in a closed pipe or half-pipe plus ceiling — pipe radius OPEN; (3) many shared 4-cups tiled to the sky — this is the winner once supporters are shared.","gap":10},
            {"color":C_YELLOW,"size":28,"bold":False,"text":"CHOICE 1–3 as before (giant group = tiled one-group-per; hops in the pitch gap; corridors only if a measured v/jam advantage beats the crossover). CHOICE 4: a full-face bank of per-size laser/light ports on both ends, and on the sides where side-load helps, so admission can match the fill. η not invented.","gap":10},
            {"color":C_WHITE,"size":28,"bold":False,"text":"Step4 — no new unique row. Primary #258, pulled #242, #243, #201, #193, #7 (memory, not the cable name), #251, #224, #257, #177, #164, #148, #170, #76/#194/#196, #259, #260, #249, #248, HSYLCTL1. Official leftovers unchanged: path 1.167, store-feed 1.198/1.258, energy 1.875 vs 2.8, CARD1 mid 4.888 vs 5.000 and best 18.476 vs 21.238, ev 1.609, stack 1.969, #238 29.792 of 32. Caps 32 and 20 respected; this does not raise the cable cap of 20. CARD1, CARD2, SYL-S1, SYL-S2 stay open.","gap":10},
            {"color":C_ORANGE,"size":28,"bold":True,"text":"Lawyer flags (no draft): a later provisional supplement may be needed if the owner claims a specific pack or a specific both-side per-size optical entry/exit as distinct from public packing, fiber, and free-space optical — not drafted. Path carriers, not highway cars. No new destructive-payload issue. Standing security-stack dual-use flag unchanged. No drawings or claims files were changed.","gap":8},
            {"color":C_RED,"size":28,"bold":False,"text":"Open / needs_sim: real shape; measured W, H, pipe radius, gap, headway, v, L_port, L_opt, coupling η, and hop/drop-in success (no invented catch rate or optical efficiency); any ev close (none claimed). Content and checks only. Nothing filed.","gap":8},
        ],
    }
    paths=[
        CARDS/"STACK-CUP-COMBO---01.png",
        CARDS/"STACK-CUP-COMBO---02.png",
    ]
    return draw_card([p1,p2], paths)


def write_md(R, cards):
    p=R["ports"]
    lines=[]
    a=lines.append
    a("# Step-4 path combo – — #258 HSTACKCUP1")
    a("")
    a("As of , America/Los_Angeles. 100% the project. review is not a co-inventor. Nothing filed. No drawings or claims changes. No new unique row. Prior throughput files were checked intact and reused.")
    a("")
    a("## Optic cable name ( / )")
    a("")
    a("**Not accepted:**  “Prism optic maybe?” does not match the recorded name of the optic *cable*.")
    a("")
    a(f"**Recorded cable name:** {R['optic_cable_name']['cable_name']}. The word in front of optic/optical is **{R['optic_cable_name']['word_before_optical']}**.")
    a("")
    for q in R["optic_cable_name"]["quotes"]:
        a(f"- **{q['tag']}** ({q['when']}): “{q['text']}” — {q['row']}" + (f" {q['note']}" if q.get("note") else ""))
    a("")
    a("Related, not the cable name:")
    a("")
    for x in R["optic_cable_name"]["related_not_the_cable_name"]:
        extra=f" {x['tag']} ({x['when']}): “{x['text']}”" if x.get("text") else ""
        a(f"- **{x['term']}**{extra} — {x.get('row','')} {x['note']}")
    a("")
    a(R["optic_cable_name"]["filename_not_his_cable_name"])
    a("")
    a("## Winner / best combo")
    a("")
    a(R["winner"]["name"])
    a("")
    a(R["winner"]["his_words"])
    a("")
    a(R["winner"]["equal_v"])
    a("")
    a("Prior equal-v λ (Q/v) on hypothetical windows, reused:")
    a("")
    a(json.dumps(R["prior_headlines"], indent=2))
    a("")
    a("##  both-side per-size laser/light entry/exits")
    a("")
    a("Both ends (and sides where useful) get entry/exit points sized to each capsule diameter. Existing bulky hardware at those points is replaced with laser/light links — the #243 free-space optical / light / lasers for the direct send to the next point, and/or the #242 fiber optics cable when a guided hop is the better short or long path. That lets the packed fill occupy the old port zones (“fill the entire path perfectly”) and couple point-to-point.")
    a("")
    a("Formulas (no invented real L_port, L_opt, or η):")
    a("")
    a("- Q_old = λ v (L − 2 L_port) / L")
    a("- Q_new = λ v (L − 2 L_opt) / L")
    a("- gain = (L − 2 L_opt) / (L − 2 L_port)")
    a("- Full-face admission target ≈ λ carriers per D of travel (a 1D slab of the packed window). Old single-gate admission is a labeled contrast, not a measured gate count. Coupling η stays OPEN and is not multiplied in.")
    a("")
    a("| run | L_port (hyp.) | L_opt (hyp.) | mid-window λ_eff old | λ_eff new | gain | sky10 λ_eff old | λ_eff new |")
    a("|---|---|---|---|---|---|---|---|")
    for g in ("best","mid","worst"):
        r=p[g]; gn=f"{r['gain']:.3f}" if r["gain"] else "—"
        a(f"| {g} | {r['L_port']}D | {r['L_opt']}D | {r['Q_over_v_old_mid4']:.3f} | {r['Q_over_v_new_mid4']:.3f} | {gn} | {r['Q_over_v_old_sky10']:.3f} | {r['Q_over_v_new_sky10']:.3f} |")
    a("")
    a("## Hypothetical row × column × height table (), L=10D")
    a("")
    for g in ("best","mid","worst"):
        a(f"### {g}")
        a("")
        a("| W/D | H/D | grid r×c×h | grid tot | FCC r0×c0×h | FCC tot | FCC λ | extra layers | extra carriers | gain |")
        a("|---|---|---|---|---|---|---|---|---|---|")
        for r in R["hypothetical_highlights_L10D"][g]:
            gr=f"{r['gain_ratio']:.3f}" if r.get("gain_ratio") else "—"
            a(f"| {r['W']} | {r['H']} | {r['sc_row']}×{r['sc_col']}×{r['sc_height']} | {r['sc_total']} | {r['fcc_row0']}×{r['fcc_col0']}×{r['fcc_height']} | {r['fcc_total']} | {r['fcc_lambda']:.3f} | {r['extra_layers']} | {r['extra_carriers']} | {gr} |")
        a("")
    a("## Crossovers")
    a("")
    a("A sparser combo beats full-volume FCC only if v_other/v_FCC > λ_FCC/λ_other. On 4D×10D×4D at best:")
    a("")
    a("| combo | λ | v ratio needed |")
    a("|---|---|---|")
    for k,v in R["crossovers_mid_window"]["best"].items:
        ratio=v.get("v_ratio_needed_to_beat_full_fcc")
        a(f"| {k} | {v['lambda']:.4f} | {ratio if ratio else '—'} |")
    a("")
    a("Optical ports beat bulky ports at the same v whenever L_opt < L_port.")
    a("")
    a("## Choices, leftovers, flags")
    a("")
    for v in R["choices"].values:
        a(v); a("")
    a(R["leftovers"]); a("")
    for x in R["lawyer_flags"]:
        a(f"- {x}")
    a("")
    a("## Cards")
    a("")
    for c in cards:
        a(f"- {c}")
    a("")
    a("Also reused, intact: /workspace/cards/STACK-CUP-THROUGHPUT---01.png through -03.png, and /workspace/cards/STACK-CUP-FORMATION--01.png and -02.png.")
    a("")
    a("Official leftovers unchanged. Nothing filed.")
    path=WDIR/"STEP4-STACK-CUP-COMBO---2026-11-23.md"
    path.write_text("\n".join(lines)); path.chmod(0o600)
    return path


def main:
    R=build
    j=WDIR/"STEP4-STACK-CUP-COMBO---2026-11-23.json"
    j.write_text(json.dumps(R, indent=2, default=str)); j.chmod(0o600)
    cards=make_cards(R)
    md=write_md(R, cards)
    print("JSON", j, j.stat.st_size)
    print("MD", md, md.stat.st_size)
    print("CARDS", cards)
    print("optic", R["optic_cable_name"]["cable_name"], "guess_accepted", R["optic_cable_name"]["guess_accepted"])
    print("ports", {g:{k:R["ports"][g][k] for k in ("L_port","L_opt","Q_over_v_old_mid4","Q_over_v_new_mid4","gain")} for g in R["ports"]})

if __name__=="__main__":
    main
