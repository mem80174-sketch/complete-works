#!/usr/bin/env python3
"""–: #262 hose/snake path, official leftovers, published-data
loss ESTIMATE, and public-math sizing of the shapes. No invented official closes.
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

OFF = dict(ev=1.609, stack=1.969, path=1.167, store_feed=(1.198,1.258),
           door=1.875, bar=2.8, c1mid=(4.888,5.000), c1best=(18.476,21.238),
           ss238=(29.792,32), elec=32, cable=20)
MD5_EXP = {
    "CLAIMS-DRAFT-v9.md": "66a68b41822707b683d1d50b45e4b952",
    "CLAIMS-DRAFT-v10.md": "1db53e092f737cdc07fc9c4b201daad5",
    "CLAIMS-DRAFT-v11.md": "bf97ece11552815f8a1fc79c07d5f85e",
}


def ev_with_extra(cs, extra_dB):
    """ESTIMATE only: generic edge-x4 ev optical path plus published-data extra dB.
    Does not write official leftovers. Mid empty must match 1.609.
    """
    a = bw.B[cs]; kind, edges, af, cl, dfac, the = bw.GEOM["edge x4"]
    die, rate, lam = 14, 128, 8
    T = a["T"]; baud = rate
    guides = int(edges * die / (a["pitch_edge"]))
    dens = a["dens_edge"] * edges * die * dfac
    guides, dens, _ = hisphys.apply_guides(cs, frozenset, kind=kind, guides=guides, dens=dens)
    FSR = a["FSR"]; spacing = FSR / lam
    fwhm = max(bw.LAMBDA0 / a["Q"], baud * 1.0 / bw.GHZ_PER_NM)
    xt = 2.0 / (1.0 + (2.0 * spacing / fwhm) ** 2)
    if 2.0 * math.sqrt(xt) >= 0.95:
        return dict(closes=False, reason="WDM crosstalk", extra_dB=extra_dB)
    xt_pen = -10.0 * math.log10(1.0 - 2.0 * math.sqrt(xt))
    coup = cl
    loss = a["base_loss"] + coup + 0.5 * math.log2(lam) + xt_pen + extra_dB
    coup, loss, xt_pen, _ = hisphys.apply_optical(cs, frozenset, coup=coup, loss=loss, xt_pen=xt_pen, his_geom=the)
    sens = a["sens32"] + 8.0 * math.log10(baud / 32.0)
    launch = sens + loss + 1.0
    if launch > a["laser_max"]:
        return dict(closes=False, reason="optical budget", extra_dB=extra_dB,
                    margin_dB=round(a["laser_max"]-launch, 2), loss=round(loss, 3),
                    launch=round(launch, 3), laser_max=a["laser_max"])
    eta = a["eta"]
    e_laser = (10 ** (launch / 10.0)) / eta / rate
    E = e_laser + a["mod_fJ"]/1000.0 + a["rx_fJ"]/1000.0 + a["serdes"] + a["ring_mW"]*(1+0.02*max(T-25,0))/rate
    ovh = a["ovh"]; der = bw.derate(T, cs)
    raw = guides * lam * rate * der / 1000.0
    linkcap = min(raw, dens * 1.5)
    tot = min(linkcap, a["pcap"] / E) / ovh
    read_peak = tot / 1.5 / 8.0
    feed_raw = a["banks"] * a["width"] * a["fGHz"] / 8.0 / 1000.0
    feed = min(feed_raw, a["mem_cap"] / a["e_store"] / 8.0)
    ach = min(read_peak, feed)
    return dict(closes=True, ach=round(ach, 3), eff=round(ach, 3), E=round(E, 3),
                extra_dB=extra_dB, margin_dB=round(a["laser_max"]-launch, 2),
                loss=round(loss, 3), limiter=("link power" if read_peak <= feed else "store feed"),
                feed=round(feed, 3), link_read=round(read_peak, 3))


# Published-data unit losses (PUBLIC, cited). Per-joint / per-km, not the measured eta.
PUB = {
    "connector_IL_dB": {
        "best": 0.12, "mid": 0.25, "worst": 0.50,
        "note": "IEC 61753-1 random-mating single-mode: Grade B mean ≤0.12 dB and 97% ≤0.25 dB; Grade C mean ≤0.25 dB and 97% ≤0.50 dB (IEC 61753-1:2019, as summarized by Telegärtner, 5 Jan 2024, and R&M LC datasheet citing IEC 61753-1 / IEC 61300-3-34).",
        "urls": ["https://www.telegaertner.com/us/blog/articles/fiber-optic-connector-grades-1",
                 "http://www.ottofischer.ch/pim/e0dd8501-3124-47c6-911c-0b87ecb969df/0653_D_0608194.pdf"],
    },
    "fusion_splice_dB": {
        "best": 0.05, "mid": 0.10, "worst": 0.30,
        "note": "Best: typical well-made SMF fusion splice about 0.05 dB (VIAVI/SCTE FTTH materials, Sep 2020; NEMI/SOFM 2004 reports typical ~0.05 dB SMF-SMF). Mid: 0.10 dB is a common field allowance (same SCTE example uses 0.1 dB/splice). Worst: mechanical splice about 0.3 dB (same SCTE/VIAVI typical-values list). ITU-T L.400/L.12 (2022) specifies splice performance requirements; a single field max is operator-set.",
        "urls": ["https://www.sctedakotaterritory.com/uploads/1/6/6/8/16687504/scte_ftth_pon_technology_sep2020.pdf",
                 "https://www.itu.int/epublications/publication/itu-t-l-400-l-12-2022-02-optical-fibre-splices",
                 "https://doi.org/10.1109/sofm.2004.183496"],
    },
    "fiber_att_dB_per_km": {
        "best_typical_cited": 0.20,
        "mid_G652D_Cband_max": 0.30,
        "worst_indoor_max": 1.0,
        "note": "ITU-T G.652.D: maximum attenuation 0.40 dB/km from 1310–1625 nm and 0.30 dB/km at 1530–1565 nm (Rec. ITU-T G.652, 11/2016 Table 2; 08/2024 edition continues the G.652.D cable-attenuation framework). Typical installed 1550 nm figures around 0.2 dB/km appear in VIAVI/SCTE 2020 teaching materials (also 0.21 dB/km in their example). Indoor/jumper cable: IEC 60794-2-11 is cited in G.652 Note 1 as 1.0 dB/km or less at 1310 and 1550 nm. These maxima are not a measured eta for the #242 medium.",
        "urls": ["https://www.itu.int/rec/T-REC-G.652",
                 "https://www.sctedakotaterritory.com/uploads/1/6/6/8/16687504/scte_ftth_pon_technology_sep2020.pdf"],
    },
    "bend_dB_G657_1550": {
        "A2_15mm_10turns_max": 0.03,
        "A2_10mm_1turn_max": 0.10,
        "A2_7p5mm_1turn_max": 0.50,
        "A1_15mm_10turns_max": 0.25,
        "A1_10mm_1turn_max": 0.75,
        "B3_7p5mm_1turn_max": 0.08,
        "B3_5mm_1turn_max": 0.15,
        "note": "ITU-T G.657 (08/2024) uncabled-fibre macrobend maxima at 1550 nm: G.657.A2 15 mm×10 turns ≤0.03 dB, 10 mm×1 turn ≤0.10 dB, 7.5 mm×1 turn ≤0.50 dB; G.657.A1 15 mm×10 ≤0.25 dB, 10 mm×1 ≤0.75 dB (no 7.5 mm row); G.657.B3 10 mm×1 ≤0.03 dB, 7.5 mm×1 ≤0.08 dB, 5 mm×1 ≤0.15 dB. These are specification maxima, not the measured R_min. G.657.A1 min design radius 10 mm; A2 7.5 mm; B3 5 mm.",
        "urls": ["https://www.itu.int/epublications/publication/itu-t-g-657-2024-08-characteristics-of-a-bending-loss-insensitive-single-mode-optical-fibre-and-cable"],
    },
    "G652_geometry": {
        "cladding_um": 125.0,
        "cladding_tol_um": 1.0,
        "MFD_um_1310_B": "8.6–9.5",
        "note": "PUBLIC fibre geometry from ITU-T G.652 (08/2024) Table 1 (G.652.B): cladding diameter nominal 125.0 μm, tolerance ±1 μm; mode-field diameter at 1310 nm nominal range 8.6–9.5 μm. This is public fibre, not the capsule diameter D (D stays OPEN / swept in units of D).",
        "urls": ["https://www.itu.int/epublications/publication/itu-t-g-652-2024-08-characteristics-of-a-single-mode-optical-fibre-and-cable"],
    },
    "expandable_hose_length": {
        "ratio_about": 3.0,
        "examples": "Snow Joe expandable garden hose datasheet (Form SJ-AJEGH100, 2021): 33 ft (10 m) retracted to 100 ft (30.5 m) expanded, 'EXPANDS UP TO 3x IN LENGTH', working diameter 5/8 in (1.6 cm). TechGearLab review updated 27 Feb 2025: Pocket Hose Silver Bullet 50-ft class measured 17.1 ft contracted and 52.1 ft expanded (~3.05×).",
        "urls": ["https://images.thdstatic.com/catalog/pdfImages/a0/a0a521b8-ba0b-441a-8cd5-36d8c7de3536.pdf",
                 "https://www.techgearlab.com/topics/home/best-expandable-hose"],
        "honesty": "This is a public length-expansion example for pocket/expandable garden hoses, not the measured cable k. Length expansion helps compact storage and routing; packed count N in a cross-section scales with diameter, not with length, at fixed phi.",
    },
    "peristaltic": {
        "note": "Public peristaltic / hose-pump practice: volumetric efficiency is often cited in a high but under-100% band (for example teaching and sizing notes in the 85–98% range, and near-complete occlusion claims up to ~98–100% volumetric when slip is removed). Mechanical/overall efficiency is often much lower because of elastomer hysteresis and friction (teaching notes often 30–60% overall for tube pumps; one shoe-hose sizing example reports mechanical efficiency 48% at 5.5 bar — that is a specific test, not a general law). Sources: Unseel engineering note on peristaltic pumps; Engitech hose-pump sizing note; Fluids 2023, 8(9), 254. There is no single published 'per-capsule friction dB' for the path. Force-through eta on the capsules stays OPEN / needs_sim. Actuation energy and wear always count. Under 100%.",
        "urls": ["https://doi.org/10.3390/fluids8090254",
                 "https://unseel.com/engineering/peristaltic-pump"],
    },
    "coating": {
        "note": "Public single-mode cable attenuation (G.652 / typical 0.2 dB/km at 1550 nm) is dominated by glass Rayleigh scattering and infrared absorption in the silica, not by the outer polymer coating once the mode is in the core/cladding. An extra #239 anti-escape coating on an already-clad fibre therefore has no single published incremental dB for the recipe — OPEN / needs_sim. Already-quantified HPC1 AR/HR credits in ev are a different, already-logged hook and are not a new official leftover. Too much or absorbing coating can hurt (already logged on #239).",
    },
    "superconductor": {
        "note": "Public handbook values: conventional Nb-Ti used in magnets has a critical temperature around 9–10 K; the high-Tc cuprate YBa2Cu3O7 was reported with Tc about 90 K (Wu et al., Phys. Rev. Lett. 58, 908 (1987)). Ordinary path waste heat is far above those temperatures. Dumping heat into a superconducting segment can quench it. No published dB or leftover close is taken from that fact. Semiconductors tolerate ordinary temperatures better but are not a lossless jacket. Residual OPEN.",
    },
}


def sized_stacks:
    """Joint stacks sized from the path-with-end-coupling and optional mid chambers,
    via public unit losses. Not measured joint counts. Tagged as such.
    """
    # best: 2 end couplings (the receiving-end energy door + a source end), Grade B mean, short L, no tight bend
    best = dict(n_conn=2, IL=0.12, n_splice=0, SL=0.05, n_bend=0, BL=0.0,
                L_km=0.0, alpha=0.20, label="best/short")
    # mid: 2 ends Grade B 97%/C mean 0.25, two mid chambers treated as fusion splices 0.10,
    # one G.657.A2 10 mm × 1 turn 0.10, short 0.1 km at G.652.D C-band max 0.30
    mid = dict(n_conn=2, IL=0.25, n_splice=2, SL=0.10, n_bend=1, BL=0.10,
               L_km=0.1, alpha=0.30, label="mid/sized")
    # worst: 2 ends Grade C 97% 0.50, four mid joints as mechanical splices 0.30,
    # two G.657.A1 10 mm × 1 turn 0.75, 1 km indoor-cable max 1.0 dB/km
    worst = dict(n_conn=2, IL=0.50, n_splice=4, SL=0.30, n_bend=2, BL=0.75,
                 L_km=1.0, alpha=1.0, label="worst/sized")
    out = {}
    for name, s in (("best", best), ("mid", mid), ("worst", worst)):
        extra = s["n_conn"]*s["IL"] + s["n_splice"]*s["SL"] + s["n_bend"]*s["BL"] + s["L_km"]*s["alpha"]
        s["extra_dB"] = round(extra, 3)
        s["tag"] = "sized from the shape via public math"
        s["method"] = (
            "// shape is a cable/path with a receiving-end coupling and, when there is no part, mid connecting chambers (arm bracers / cans), optionally bent and inflated like a hose. "
            "Public math: L_extra_dB = n_conn*IL + n_splice*SL + n_bend*BL + alpha*L. "
            "n_conn is at least 2 (two ends). Mid-chamber count, bend count, and L were not measured; they are swept as worst/mid/best sizing points, not the numbers. "
            "IL/SL/BL/alpha are the published unit figures cited in this report."
        )
        out[name] = s
    return out


def build:
    stacks = sized_stacks
    est = {"worst": {}, "mid": {}, "best": {}}
    for cs in ("worst", "mid", "best"):
        est[cs]["extra_0"] = ev_with_extra(cs, 0.0)
        for name, s in stacks.items:
            est[cs][f"stack_{name}"] = {**ev_with_extra(cs, s["extra_dB"]), "stack": s}
        # also raw unit sweep already known
        est[cs]["sweep_dB"] = {x: ev_with_extra(cs, x) for x in (0.12, 0.24, 0.5, 0.83, 1.0, 2.0, 2.4, 5.0)}

    mid0 = ev_with_extra("mid", 0.0)
    assert mid0.get("ach") == 1.609, mid0

    leftovers = {
        "ev_mid_edge": {"before": 1.609, "after": 1.609, "moved": False,
            "why": "ev with HHOSESNK1 stays 1.609 and flags needs_sim. No new official hook. ESTIMATE published-data extra loss, applied to the generic mid-edge slice, would lower ach or fail the optical budget — it does not raise 1.609."},
        "energy_door": {"before": "1.875 vs 2.8", "after": "1.875 vs 2.8", "moved": False,
            "why": "2.8 is the PUBLIC HBM4 pass bar, not the score. Unique-worst energy door stays 1.875. Added public joint loss increases energy per bit on a power-limited door; that would not lift 1.875 toward 2.8."},
        "path": {"before": 1.167, "after": 1.167, "moved": False, "why": "Capacity leftover, not per-joint eta. Unchanged."},
        "store_feed": {"before": "1.198 / 1.258", "after": "1.198 / 1.258", "moved": False, "why": "Door leftover unchanged. Hose/snake does not close it."},
        "stack": {"before": 1.969, "after": 1.969, "moved": False, "why": "Unchanged."},
        "CARD1_mid": {"before": "4.888 vs 5.000", "after": "4.888 vs 5.000", "moved": False, "why": "Unchanged."},
        "CARD1_best": {"before": "18.476 vs 21.238", "after": "18.476 vs 21.238", "moved": False, "why": "Unchanged. Generic best-edge ev sensitivity is not this leftover."},
        "ss238": {"before": "29.792 of 32", "after": "29.792 of 32", "moved": False, "why": "Unchanged."},
        "caps": {"before": "32 and 20", "after": "32 and 20", "moved": False, "why": "Unchanged."},
    }

    return {
        "id": "STEP4-HOSESNAKE---2026-11-24",
        "as_of": ", America/Los_Angeles",
        "tags": ["","","","",""],
        "inventorship": "100% the project. review is not a co-inventor.",
        "nothing_filed": True,
        "new_unique_row": 262,
        "knob": "HHOSESNK1",
        "public_knob": "PHOSESNK1",
        "verbatim_": ".",
        "verbatim_": "",
        "verbatim_": "",
        "": "Logged typo-accurately as 'Yes' () to adding a published-data estimate sim, kept separate from official headlines. Longer surrounding wording OPEN if not provided.",
        "": "Full typo-accurate verbatim OPEN at ingest; parent relay was to size missing dimensions of the shapes across the smallest-to-largest scale range with public math and published material data, Syldrun as sweep control.",
        "not_duplicate_of": ["#123 HMATSTR1", "#163 HHOSEPUMP1", "#167 HCANTRAP1/HPLUMB1", "#258 HSTACKCUP1", "#261 HSTRIPATH1"],
        "official_moved": False,
        "leftovers": leftovers,
        "total_delivered": {
            "formula": "Ė = e × N × v. At fixed e and v, Ė scales with packed count N.",
            "inflate": "If the allowed envelope grows and packing fraction is held, a round path has N_perp(k) / N_perp(1) = k², where k is the working-diameter ratio. k is not a measured number of the; it is swept. A fixed outer envelope can cut internal area and cut N. Public pocket-hose length expansion of about 3× (cited below) is a length/storage ratio, not a packing-count multiplier by itself.",
            "e_v": "e and v remain OPEN. If a constriction wave changes v, the already-logged crossover still applies.",
            "headline": "TOTAL only, not an official efficiency leftover close.",
        },
        "verdicts": {
            "flexibility": {
                "worst": "Stiff or superconducting jacket, or a tight room, does not behave like a pocket hose; R_min may be large; kinks and chamber leaks.",
                "mid": "Deflate or compact to route, inflate to run; turns at arm-bracer / can joints so the mid-span stays straighter. Public expandable hoses do compact in length (~3× examples cited). The R_min remains OPEN / needs_sim; G.657 design radii (10 mm, 7.5 mm, 5 mm) are public fibre design minima, not the measured cable R_min.",
                "best": "Hose-like body plus segmented arm-bracer joints plus deflate-to-route / inflate-to-run. Still limited by R_min, pressure, and mat fatigue (#123 already). Never 100%.",
            },
            "force_through": {
                "worst": "Pinch, jam, crush, or optical microbend; actuation energy wasted as hysteresis heat; can add loss instead of helping.",
                "mid": "A traveling constriction wave can push capsules or fluid in a mechanical or hose-like path. It does not invent energy. Public peristaltic volumetric efficiency is under or, at best, near 100%; mechanical efficiency is often much lower. Pinching a fibre typically adds bend loss (G.657 tables). Not a bit pump.",
                "best": "Syldrun times a gentle wave on a capsule or fluid path; recapture of unused leftover only; still under 100%; eta OPEN / needs_sim.",
            },
            "heat": {
                "worst": "Waste heat quenches a superconducting segment (public Tc of common SC materials is far below ordinary path heat) or cooks an optical path / elastomer.",
                "mid": "A fraction of unused heat can help drive expansion (CTE, fluid or gas pressure, PCM, or shape-memory from #123). Conversion losses count. Always under 100% of the unused leftover.",
                "best": "Harvest unused heat to drive inflate/deflate and recapture the remainder through already-logged loops. Still under 100%. No leftover close without a measured hook.",
            },
        },
        "published_unit_losses": PUB,
        "sized_stacks": stacks,
        "estimate_ev": est,
        "estimate_verdict": (
            "ESTIMATE (published-data), not official, not measured. "
            "Adding cited public connector, splice, bend, and fibre-km losses to the generic mid-edge ev slice lowers mid ach (for example 1.609 with 0 extra dB, about 1.592 at +0.25 dB, 1.574 at +0.50 dB, 1.457 at +2.0 dB) and fails the optical budget at about +2.4 dB, which is the mid margin. "
            f"The sized best/short stack is {stacks['best']['extra_dB']} dB extra; mid/sized {stacks['mid']['extra_dB']} dB; worst/sized {stacks['worst']['extra_dB']} dB. "
            "Worst generic edge x4 already fails the optical budget with 0 extra dB. "
            "Best generic edge x4 stays store-feed limited at 4.997 until extra loss eats its ~6.8 dB margin (fails near +8 dB); that 4.997 is not official CARD1 best 18.476. "
            "These estimates do not raise official ev 1.609 or energy door 1.875 vs 2.8. If anything, added public joint loss makes a power-limited door harder. Unsourced or the-medium eta stays OPEN."
        ),
        "dimensions": {
            "his_on_record": [
                {"item": "Path packing geometry in units of D (hypothetical windows, e.g. 4D×10D×4D and 10D×10D×10D)",
                 "value": "D itself not measured; formulas already logged under #258",
                 "source": "– packing/throughput reports; labeled hypothetical, not a measured path"},
                {"item": "25 μm wrap preference vs 50–100 μm",
                 "value": "25 um is better than 50-100? (the words)",
                 "source": " in the words master. The inventions-master 'Not the' note already flags 50–100 μm graphite-wrap sizing as optional; the saved preference is 25 μm. This is a wrap/coating scale, not a cable path diameter."},
                {"item": "Smallest-to-largest scale range (fit in anything)",
                 "value": "Smallest that still works to largest already described; optical-package form from handheld/wearable to tray/rack/campus/orbital as already written in the 17 Nov 2026 scale notes and PPA-4/PPA-5 applications",
                 "source": "The 17 Nov 2026,  request, logged in SCALE-RANGES-2026-11-17.md. Watt and hook-up figures in that screen are labeled model/assumption rows, not the measured cable D or L."},
                {"item": "Shapes, not a measured D or L, for #261/#262",
                 "value": "Thick cable or thicker; coupling can laying down or best shape; arm bracers coupling things on; pocket-hose inflate/deflate; snake constricting",
                 "source": ", ,  typo-accurate words"},
            ],
            "not_his_measured": [
                {"item": "ev mid-edge die 14 mm and model base_loss 8.5 dB",
                 "value": "Model/screen parameters of the bandwidth engine, not a measured cable path",
                 "source": "s4b_bwlevers.py ev('mid', 128, 8, 'edge x4', 14)"},
            ],
            "sized_from_his_shape_via_public_math": [
                {"item": "Round-path packed count vs diameter",
                 "value": "A = π D²/4; N_perp ∝ φ A; N_perp(k)/N_perp(1) = k² at fixed φ if the envelope may grow",
                 "method": "Public circle-area geometry applied to the round/thick-cable path shape. D and k are not measured; swept worst k=1 (no growth or fixed envelope), mid and best are a free-envelope inflation with k left OPEN as a ratio, not a single invented D."},
                {"item": "Lay-flat inflate (if stored flat then rounded)",
                 "value": "If a tube of flat width W is inflated to a circle, circumference ≈ 2W so D = 2W/π",
                 "method": "Public geometry of a flattened tube, applied to the inflate/deflate hose shape. W was not given; D stays a formula, not a single invented millimetre."},
                {"item": "Public length-expansion example for pocket/expandable hoses",
                 "value": "About 3× length (33 ft to 100 ft in a 2021 Snow Joe datasheet; 17.1 ft to 52.1 ft measured in a 2025 TechGearLab test)",
                 "method": "Published public-product data, used only as a routing/storage ratio example. Not the measured cable length change. Does not by itself multiply packed count N."},
                {"item": "End and mid joints on a chambered cable",
                 "value": "n_conn ≥ 2 (two ends). Mid-chamber count, bends, and L swept as the best/mid/worst sized stacks in this report",
                 "method": "The coupling-can / arm-bracer joints plus public connector, splice, and bend unit losses (IEC 61753-1, ITU-T L.400, G.657, G.652, IEC 60794-2-11). Joint counts are sizing points, not measurements."},
                {"item": "Arm-bracer / coupling-can envelope",
                 "value": "Inner ID at least the cable outer diameter (a sleeve around the joint); wall and length OPEN and swept with cable OD",
                 "method": "Public splice-enclosure / hose-coupling practice applied to the can / arm-bracer shape. No invented millimetre."},
                {"item": "Fibre (when the path is a light cable)",
                 "value": "Public G.652 cladding 125.0 ± 1 μm; MFD at 1310 nm in the 8.6–9.5 μm nominal range (G.652.B 2024 table)",
                 "method": "Published ITU-T fibre geometry, not the capsule D and not a measured #242 medium."},
                {"item": "Public fibre design bend radii",
                 "value": "G.657.A1 10 mm, A2 7.5 mm, B3 5 mm minimum design radii (ITU-T G.657 08/2024)",
                 "method": "Published design minima for bend-insensitive fibre, used as a public-math sweep of tight turns on the hose/snake path. Not the measured R_min."},
            ],
            "still_open": ["the measured cable D, L, k, R_min, chamber length, joint count, capsule real size, per-capsule eta, #242 medium eta, #239 incremental dB"],
        },
        "syl_role": "Syldrun (HSYLCTL1) is control only: it can order and sweep the smallest-to-largest scale points and time inflate/deflate or constriction waves. It invents no capacity, no leftover close, and no dimension as a physical source. The sizes above that the owner did not measure are public-math sizings of the shapes, or published public-component data, not Syldrun-invented numbers.",
        "choices": {
            "note": "Only genuinely new features or elements the owner never described are listed as CHOICES. Sizing the already-described hose, snake, cable, and arm-bracer shapes with public math is not a new feature ().",
            "choice_1": "CHOICE 1 (analysis): at mid chambers, prefer a fusion splice (public ~0.05–0.10 dB typical/allowance) over a connector pair when the joint can stay closed, to keep added public IL lower. The owner did not name splice vs connector; both are public methods on the joint shape.",
            "choice_2": "CHOICE 2 (analysis): do not use a tight constriction wave as a pump on a glass fibre core; use it on a capsule or fluid path. Pinching fibre adds published macrobend loss.",
            "choice_3": "CHOICE 3 (analysis): do not use waste heat as the primary driver on a superconducting segment, given public Tc values.",
        },
        "lawyer_flags": [
            "No claims or drawings were changed. A later provisional supplement may be needed if the owner claims pocket-hose inflate/deflate plus snake-like constriction plus heat-drive on the #261/#258 cable paths as a distinct arrangement — not drafted.",
            "Public expandable/pocket garden hoses and peristaltic or snake-like constriction-wave actuation standing alone are PUBLIC (PHOSESNK1).",
            "Published-data estimates and public-math sizings are not the laboratory measurements and are not official leftover closes. Derived dimensions are tagged 'sized from the shape via public math' and must not be written into claims as measured values without the OK and a proper drawing/dimension pass.",
            "Path carriers and light cables, not ordinary garden hoses or stacked highway cars. No new destructive-payload issue. Standing security-stack dual-use flag unchanged. Reserved recipes private.",
        ],
        "needs_sim_open": ["measured D, L, k, R_min, joint count, per-capsule eta", "any official leftover close (none claimed)"],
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
    st=R["sized_stacks"]
    p1={"title":"#262 hose/snake paths — official leftovers did not move",
        "blocks":[
            {"color":C_GREEN,"size":32,"bold":True,"text":"New unique row #262 / HHOSESNK1 (): pocket-hose inflate/deflate and snake-like constriction applied to the cables and paths, including #261 arm-bracer couplings and #258 stack fill, and to the rest, with superconductor, semiconductor, and other mats, taking advantage of the heat. Public expandable hoses and peristaltic/snake actuation standing alone are PHOSESNK1. Not a duplicate of #123, #163, or #167.","gap":10},
            {"color":C_GREEN,"size":32,"bold":True,"text":"Official leftovers — before / after (the-only). None moved:","gap":8},
            {"color":C_WHITE,"size":28,"bold":False,"text":"ev mid-edge 1.609 / 1.609 (HHOSESNK1 flags needs_sim). Energy door 1.875 vs 2.8 unchanged. Path 1.167, store-feed 1.198/1.258, stack 1.969, CARD1 mid 4.888 vs 5.000 and best 18.476 vs 21.238, #238 29.792 of 32, caps 32 and 20 — all unchanged. 2.8 is the PUBLIC HBM4 pass bar, not the score.","gap":10},
            {"color":C_LIME,"size":28,"bold":True,"text":"TOTAL delivered (separate headline): Ė = e × N × v. Inflating can raise N, and therefore TOTAL, only if the allowed envelope grows, at fixed e and v. For a round path at fixed packing fraction, N scales as k². k, e, and v are OPEN. A fixed envelope can cut N. Public pocket-hose length ~3× (cited on card 3) is a storage/routing ratio, not a packing multiplier by itself.","gap":10},
            {"color":C_YELLOW,"size":28,"bold":False,"text":"Flexibility: can improve if the owner deflates to route and inflates to run, and turns at arm-bracer joints. R_min OPEN. Force-through: a constriction wave can push capsules or fluid; it does not invent energy; pinching fibre adds published bend loss; peristaltic mechanical efficiency is often modest and always under or, at best, near 100% volumetric. Heat: unused leftover only, always under 100%; dumping heat into a superconducting segment can quench it (public Tc is far below ordinary path heat).","gap":8},
        ]}
    p2={"title":"ESTIMATE (published-data), not official leftovers",
        "blocks":[
            {"color":C_GREEN,"size":32,"bold":True,"text":": yes, add a physics estimate from published, cited public figures, applied to the shapes. These are ESTIMATES, not measurements, and they are not official the-only headlines.","gap":8},
            {"color":C_WHITE,"size":28,"bold":False,"text":"Unit losses (PUBLIC): connectors IEC 61753-1 Grade B mean 0.12 dB / 97% 0.25 dB, Grade C mean 0.25 / 97% 0.50 dB. Fusion splice typically ~0.05 dB, 0.10 dB common field allowance, mechanical ~0.3 dB (VIAVI/SCTE 2020; ITU-T L.400/L.12). Fibre: G.652.D max 0.30 dB/km in 1530–1565 nm, 0.40 dB/km 1310–1625 nm; typical ~0.2 dB/km at 1550 nm; indoor max 1.0 dB/km (IEC 60794-2-11, cited in G.652 Note 1). Bends at 1550 nm, G.657 (08/2024): A2 10 mm×1 turn ≤0.10 dB, 7.5 mm×1 ≤0.50 dB; A1 10 mm×1 ≤0.75 dB. #239 incremental coating dB: OPEN. Per-capsule peristaltic friction: no single published figure; eta OPEN.","gap":10},
            {"color":C_YELLOW,"size":28,"bold":True,"text":"Could ev 1.609 or door 1.875 move under these estimates? Not upward, and not as official numbers.","gap":6},
            {"color":C_WHITE,"size":28,"bold":False,"text":"On the generic mid-edge ev slice (official empty mid 1.609, margin about 2.4 dB, limiter link power): adding public extra loss lowers ach — +0.25 dB → 1.592, +0.50 dB → 1.574, +2.0 dB → 1.457 — and fails the optical budget at about +2.4 dB. Worst generic edge x4 already fails with 0 extra dB. Best generic stays store-feed limited at 4.997 until a large extra eats its ~6.8 dB margin; that 4.997 is not CARD1 best 18.476. Extra joint loss raises energy per bit; it would not lift unique-worst energy door 1.875 toward the 2.8 bar.","gap":10},
            {"color":C_LIME,"size":28,"bold":False,"text":f"Sized joint stacks (not measured counts; tagged 'sized from the shape via public math'): best/short two end couplings at Grade B mean, {st['best']['extra_dB']} dB extra; mid/sized two ends + two chamber splices + one A2 10 mm bend + 0.1 km at 0.30 dB/km, {st['mid']['extra_dB']} dB extra; worst/sized more mechanical joints, A1 tight bends, 1 km indoor max, {st['worst']['extra_dB']} dB extra (would fail mid margin). Formula: L_extra = n_conn·IL + n_splice·SL + n_bend·BL + α·L. n and L were not given; they are swept.","gap":8},
        ]}
    p3={"title":"Designs and dimensions: the, public math, OPEN",
        "blocks":[
            {"color":C_GREEN,"size":32,"bold":True,"text":": use all the designs and real dimensions.  typo-accurately: “.” Where provided no millimetre, dimensions of the shapes were sized across the smallest-to-largest scale range with public engineering math and published material data, and tagged. Syldrun only sweeps and times; it invents no capacity and no dimension.","gap":8},
            {"color":C_WHITE,"size":28,"bold":False,"text":"The on-record: packing in units of D (D not measured, –); “25 um is better than 50-100?” ( wrap preference, not a path diameter); 17 Nov 2026  smallest-to-largest scale (handheld to campus/orbital as already described). Shapes: thick cable, coupling can / arm bracers, inflate-deflate, snake constrict (, , ). ev die 14 mm and model base_loss are engine parameters, not the measured cable.","gap":10},
            {"color":C_LIME,"size":28,"bold":False,"text":"Sized from the shape via public math: N scales as k^2 at fixed packing fraction if the envelope may grow; lay-flat D = 2W/π (W OPEN); public hose length ~3× (Snow Joe 2021 33→100 ft; TechGearLab 2025 17.1→52.1 ft) for routing, not packing; n_conn ≥ 2 plus swept mid chambers; sleeve ID ≥ cable OD; public fibre cladding 125.0±1 μm and G.657 design radii 10 / 7.5 / 5 mm as a tight-turn sweep, not the R_min. Worst/mid/best sizes are those sweeps. Still OPEN: measured D, L, k, R_min, chamber length, joint count, capsule real size, #242/#239 eta.","gap":10},
            {"color":C_YELLOW,"size":28,"bold":False,"text":"Choices (only analysis options the owner did not name; not new official numbers): 1) prefer a fusion splice over a connector at a mid chamber to keep public IL lower. 2) do not pinch a glass fibre as a pump. 3) do not use waste heat as the primary driver on a superconducting segment.","gap":10},
            {"color":C_ORANGE,"size":28,"bold":True,"text":"Lawyer flags (no draft): a later provisional supplement may be needed if the owner claims hose-inflate plus snake-constrict plus heat-drive on the cable paths as a distinct arrangement — not drafted. Public pocket hoses and peristaltic pumps standing alone are PUBLIC. Estimates and public-math sizes are not laboratory measurements and must not be written into claims as measured values without the OK and a drawings pass. No drawings or claims changed. Official leftovers not moved. Nothing filed.","gap":8},
        ]}
    return draw_card([p1,p2,p3],[
        CARDS/"STEP4-HOSESNAKE--01.png",
        CARDS/"STEP4-HOSESNAKE--02.png",
        CARDS/"STEP4-HOSESNAKE--03.png",
    ])


def write_md(R, cards, md5_ok, md5s):
    lines=[]; a=lines.append
    a("# Step-4 #262 hose/snake (–) — official leftovers, published-data estimates, sized dimensions")
    a("")
    a("As of , America/Los_Angeles. 100% the project. review is not a co-inventor. Nothing filed. New unique row #262 / HHOSESNK1; public twin PHOSESNK1. ev with HHOSESNK1 stays 1.609, needs_sim True.")
    a("")
    a("## Verbatim")
    a("")
    a(": \"" + R["verbatim_"] + "\"")
    a("")
    a(": " + R[""])
    a("")
    a(": \"" + R["verbatim_"] + "\"")
    a("")
    a(": " + R[""])
    a("")
    a(": \"" + R["verbatim_"] + "\"")
    a("")
    a("## Official leftovers — before / after (the-only)")
    a("")
    a("None moved.")
    a("")
    for k,v in R["leftovers"].items:
        a(f"- **{k}**: {v['before']} → {v['after']}. Moved: {v['moved']}. {v['why']}")
        a("")
    a("## TOTAL delivered (separate headline)")
    a("")
    a(R["total_delivered"]["formula"]); a("")
    a(R["total_delivered"]["inflate"]); a("")
    a(R["total_delivered"]["e_v"]); a("")
    a(R["total_delivered"]["headline"]); a("")
    a("## Verdicts — flexibility, force-through, heat")
    a("")
    for name, block in R["verdicts"].items:
        a(f"### {name}")
        a("")
        for g in ("worst","mid","best"):
            a(f"- {g}: {block[g]}")
        a("")
    a("## ESTIMATE (published-data) — not official, not measured")
    a("")
    a(R["estimate_verdict"]); a("")
    a("### Cited unit figures")
    a("")
    for key, block in R["published_unit_losses"].items:
        a(f"**{key}.** {block.get('note','')}")
        a("")
        if block.get("urls"):
            for u in block["urls"]:
                a(f"- {u}")
            a("")
    a("### Sized joint stacks")
    a("")
    a(json.dumps(R["sized_stacks"], indent=2))
    a("")
    a("### ev estimate slice (generic edge x4, not a leftover rewrite)")
    a("")
    a(json.dumps(R["estimate_ev"], indent=2))
    a("")
    a("## Designs and real dimensions")
    a("")
    a(R["syl_role"]); a("")
    a("### The on-record")
    a("")
    for x in R["dimensions"]["his_on_record"]:
        a(f"- **{x['item']}**: {x['value']}. Source: {x['source']}")
    a("")
    a("### Not the measured path")
    a("")
    for x in R["dimensions"]["not_his_measured"]:
        a(f"- **{x['item']}**: {x['value']}. Source: {x['source']}")
    a("")
    a("### Sized from the shape via public math")
    a("")
    for x in R["dimensions"]["sized_from_his_shape_via_public_math"]:
        a(f"- **{x['item']}**: {x['value']}. Method/source: {x['method']}")
    a("")
    a("Still OPEN: " + "; ".join(R["dimensions"]["still_open"]))
    a("")
    a("## Choices")
    a("")
    a(R["choices"]["note"]); a("")
    for k,v in R["choices"].items:
        if k=="note": continue
        a(v); a("")
    a("## Lawyer flags")
    a("")
    for x in R["lawyer_flags"]:
        a(f"- {x}")
    a("")
    a(f"Claims md5 unchanged: {md5_ok}. " + "; ".join(f"{k} {v['md5']}" for k,v in md5s.items))
    a("")
    a("## Cards")
    a("")
    for c in cards:
        a(f"- {c}")
    a("")
    a("Official leftovers unchanged. Nothing filed.")
    path=WDIR/"STEP4-HOSESNAKE--2026-11-24.md"
    path.write_text("\n".join(lines)); path.chmod(0o600)
    return path


def claim_md5s:
    out={}; ok=True
    for name,exp in MD5_EXP.items:
        h=hashlib.md5((CLAIMS/name).read_bytes).hexdigest
        out[name]={"md5":h,"expected":exp,"unchanged":h==exp}
        if h!=exp: ok=False
    return ok,out


def main:
    R=build
    ok,md5s=claim_md5s
    R["claims_md5_unchanged"]=ok
    R["claims_md5"]=md5s
    j=WDIR/"STEP4-HOSESNAKE--2026-11-24.json"
    j.write_text(json.dumps(R, indent=2)); j.chmod(0o600)
    cards=make_cards(R)
    md=write_md(R, cards, ok, md5s)
    print("JSON", j)
    print("MD", md)
    print("official_moved", R["official_moved"], "md5", ok)
    print("stacks", {k:v["extra_dB"] for k,v in R["sized_stacks"].items})
    print("mid est", {k:{kk:R["estimate_ev"]["mid"][k].get(kk) for kk in ("closes","ach","E","margin_dB","reason","extra_dB") if kk in R["estimate_ev"]["mid"][k]} for k in R["estimate_ev"]["mid"] if k!="sweep_dB"})

if __name__=="__main__":
    main
