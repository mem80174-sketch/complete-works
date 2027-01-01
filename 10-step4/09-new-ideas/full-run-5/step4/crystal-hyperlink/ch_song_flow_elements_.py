#!/usr/bin/env python3
"""FLOW, BUBBLE, RIVER-MODEL, MIST, ELEMENT voices, stems, and ancient-stone Pb table."""
import math, os, json, wave, subprocess
from pathlib import Path
import numpy as np

CREDIT_DEFAULT = "the project, with the AI assistant review (Project-tooling Bot)"
MINNAERT = 3.26  # Hz * m, atmospheric-pressure approximation (Minnaert 1933)

def gate_with_tail(G, a):
    """Vectorized holdgate: 1 when open, exponential tail after falling edges. Start-off stays 0."""
    n = len(G)
    y = np.zeros(n, dtype=float)
    on = np.asarray(G) >= 0.5
    y[on] = 1.0
    d = np.diff(on.astype(np.int8), prepend=0)
    fall = np.where(d == -1)[0]
    rise = np.where(d == 1)[0]
    for s in fall:
        nxt = rise[rise > s]
        e = int(nxt[0]) if len(nxt) else n
        L = e - s
        y[s:e] = a ** np.arange(1, L + 1, dtype=float)
    return y

def add_pool_rows(NP, C, P, PRIVACY):
    C_LIGHT = C.C_LIGHT
    def hz_nm(nm):
        return C_LIGHT / (nm * 1e-9)
    NP.add("ACOUSTIC", "Minnaert bubble resonance 3.26/R", "flow/bubble",
           "Minnaert, Phil. Mag. 16, 235 (1933): f=(1/(2 pi R)) sqrt(3 gamma p0/rho) ≈ 3.26/R Hz·m at atmospheric pressure. Leighton, The Acoustic Bubble. Sizes are tuned to pool notes by R=3.26/f. No cavitation-intensity numbers are given here. Inspired by the bubble concepts (no design specifics).",
           MINNAERT, "Hz·m", None, "f=3.26/R", notes="FLOW and BUBBLE voices")
    NP.add("ACOUSTIC", "FLOW stream / pour over the stone and dent", "flow",
           "Constant sheet flow and pour, speed and depth swept. Brook/turbulence texture plus Doppler and convected propagation in moving water. Analog-gravity precedents: Unruh 1981 sonic horizons; Weinfurtner et al. 2011 water-wave stimulated Hawking emission; Hamilton and Lisle 2008 river model of black holes. A gentle pour does not reach the sound speed of water (~1482 m/s); a surface-gravity-wave horizon can exist when flow speed equals that much slower wave speed. Streaming potential (Helmholtz-Smoluchowski) is a small measurable voltage in porous stone; parameters swept, not invented.",
           None, "m/s (SWEEP)", None, "FLOW voice and FLOW stem")
    NP.add("ACOUSTIC", "mist / Wilson cloud-chamber layer", "mist",
           "Wilson 1911 cloud chamber (supersaturated mist makes particle tracks visible). Droplet Mie scattering and acoustic levitation/agglomeration of droplets (public precedents). Cosmic-ray muon tracks use the published sea-level flux (PDG class, about 1 cm^-2 min^-1 vertical) scaled to a stated chamber area as a percussion rate, not a new measurement. Radioactive-background track rate at a site is not invented: SWEEP or omitted if unsourced.",
           None, "n/a", None, "visual/acoustic detector layer")
    # Element strongest optical lines, NIST ASD / standard air wavelengths
    lines = [
        ("H", "H-alpha", 656.28, "Hydrogen Balmer-alpha. Water is H and O. NIST ASD / standard air wavelength."),
        ("H", "H-beta", 486.13, "Hydrogen Balmer-beta. NIST ASD / standard air wavelength."),
        ("O", "O I 777.2", 777.19, "Neutral oxygen triplet, commonly cited near 777.2-777.5 nm. NIST ASD class. Water is H and O."),
        ("Si", "Si I 288.16", 288.16, "A strong silicon UV line (NIST ASD class). Si is the detector/quartz-phonon theme."),
        ("Si", "Si I 390.55", 390.55, "Silicon visible/near-UV line, NIST ASD class."),
        ("The owner", "He I D3 587.56", 587.56, "Helium D3, NIST ASD / standard air wavelength. Superfluid He-4 detector theme (HeRALD/SPICE), second sound."),
        ("Au", "Au I 242.80", 242.80, "Gold strong UV resonance line, NIST ASD class. Plasmonics/stability theme."),
        ("Pb", "Pb I 405.78", 405.78, "Lead visible line, NIST ASD class. Shielding theme; CUORE used ancient Roman lead for low Pb-210 — that is a detector fact, not a claim about monument stones."),
    ]
    for el, name, nm, src in lines:
        NP.add("FREQUENCY", "element voice %s %s" % (el, name), "element/"+el,
               src + " f=c/lambda, octave-mapped with exact ratios into the song (and into the visible musical octave when the line is visible).",
               nm, "nm", hz_nm(nm), "f=c/lambda")

def _exp_tail(t, t0, tau):
    x = np.zeros_like(t)
    m = t >= t0
    x[m] = np.exp(-(t[m] - t0) / tau)
    return x

def add_audio_voices(t, n, L, R, voice_tracks, SR, PING, PHI, fold_into, vis_map, P, the):
    rng = np.random.default_rng(4460 + 11)
    mid = (L + R) * 0.5
    # --- bubbles: Minnaert sizes tuned to a set of pool notes ---
    notes = [55.0, 89.0, 144.0, 220.0, 233.0, 377.0, 528.0, 610.0]
    bub = np.zeros(n)
    for f in notes:
        R_m = MINNAERT / f  # metres
        # sparse onsets
        n_hits = 8
        times = rng.uniform(0.3, float(t[-1]) - 0.3, size=n_hits)
        pk = np.zeros(n)
        for t0 in times:
            pk += _exp_tail(t, t0, 0.12) * np.sin(2 * math.pi * f * (t - t0))
        bub += 0.04 * pk
    # collective low cloud: a soft lower fifth of the mean note, not an invented new constant
    f_cloud = float(np.mean(notes)) / 2.0
    bub += 0.02 * np.sin(2 * math.pi * f_cloud * t) * (0.5 + 0.5 * np.sin(2 * math.pi * 0.07 * t))
    voice_tracks["bubbles"] = bub
    # --- flow turbulence (1/f-ish) + Doppler/convected copy of the current song ---
    # gentle pour v ~ 0.5-2 m/s (swept; use 1.0 m/s in this render). Sound in water ~1482 m/s: Doppler is tiny.
    # Surface-gravity-wave analog: for shallow h, c~sqrt(g h); at h=0.10 m, c~1 m/s, so a horizon is possible for *surface waves*, not for audio sound in water.
    v, c_sound, c_surf = 1.0, 1482.0, math.sqrt(9.81 * 0.10)
    dop = v / c_sound
    # convected mid: slight delay + tiny Doppler (resample by stretch 1+dop)
    dly = int(0.015 * SR)
    conv = np.zeros(n)
    src = mid
    # linear interpolate stretched
    idx = (np.arange(n) - dly) * (1.0 + dop)
    ok = (idx >= 0) & (idx < n - 1)
    i0 = np.floor(idx[ok]).astype(int)
    frac = idx[ok] - i0
    conv[ok] = (1 - frac) * src[i0] + frac * src[i0 + 1]
    # turbulence: pink-ish noise, band-limited
    white = rng.normal(0, 1, n)
    # simple first-order brown/pink
    turb = np.cumsum(white)
    turb -= np.mean(turb)
    turb /= (np.max(np.abs(turb)) + 1e-12)
    # highpass a bit so it is a brook, not a thud
    # 1-pole HP ~ 200 Hz
    a = math.exp(-2 * math.pi * 200.0 / SR)
    hp = np.zeros(n)
    for i in range(1, n):
        hp[i] = a * (hp[i - 1] + turb[i] - turb[i - 1])
    hp /= (np.max(np.abs(hp)) + 1e-12)
    flow = 0.22 * conv + 0.12 * hp + 0.85 * bub
    voice_tracks["FLOW_song"] = flow
    # --- element chord (H, O, Si, He, Au, Pb), vis-mapped or folded ---
    elem_nm = [656.28, 486.13, 777.19, 390.55, 587.56, 242.80, 405.78]
    ech = np.zeros(n)
    for nm in elem_nm:
        if 380 <= nm <= 750:
            f = vis_map(nm)
        else:
            f, _ = fold_into(C_LIGHT_HZ_NM(nm), 80, 4000)
        if f:
            ech += 0.03 * np.sin(2 * math.pi * f * t)
    voice_tracks["element_chord"] = ech
    # --- mist / muon percussion: PDG ~1 /cm^2 /min vertical, area 100 cm^2 => 100 /min ≈ 1.667 Hz ---
    muon_hz = 100.0 / 60.0
    mist = 0.02 * hp  # droplet scatter shares the brook high end, quieter
    clicks = np.zeros(n)
    period = 1.0 / muon_hz
    n_hits = int(t[-1] / period) + 1
    for i in range(n_hits):
        t0 = i * period + 0.01
        if t0 >= t[-1]:
            break
        clicks += 0.04 * _exp_tail(t, t0, 0.03) * np.sin(2 * math.pi * 3500.0 * (t - t0))
    mist += clicks
    voice_tracks["mist_chamber"] = mist
    # mix into the symphony (FLOW is also its own stem)
    L = L + 0.55 * flow * 0.7071 + 0.35 * ech * 0.7071 + 0.25 * mist * 0.7071
    R = R + 0.55 * flow * 0.7071 + 0.35 * ech * 0.7071 + 0.25 * mist * 0.7071
    return L, R

def C_LIGHT_HZ_NM(nm):
    return 299792458.0 / (nm * 1e-9)

def export_stems(render, PUB, C, SR, write_wav_stereo, write_mp3):
    """FLOW song as a full stem; short solos for major new voices."""
    n = render["n"]
    tlen = n / float(SR)
    tracks = render["tracks"]
    fade = np.ones(n)
    m = int(0.5 * SR)
    fade[:m] *= np.linspace(0, 1, m)
    fade[-m:] *= np.linspace(1, 0, m)
    out = []
    def mono_to_st(x, peak_db=-3.0):
        x = np.asarray(x, dtype=float) * fade
        p = np.max(np.abs(x)) + 1e-12
        g = (10 ** (peak_db / 20.0)) / p
        y = x * g
        return y, y
    # full FLOW stem
    if "FLOW_song" in tracks:
        L, R = mono_to_st(tracks["FLOW_song"])
        wav = PUB / "PUBLIC-STEM-FLOW-.wav"
        write_wav_stereo(wav, L, R, sr=SR)
        mp = write_mp3(wav, PUB / "PUBLIC-STEM-FLOW-.mp3")
        out.append(dict(name="FLOW", wav=str(wav), mp3=mp))
    # short solos (~12 s)
    n12 = int(12 * SR)
    for key, fname in [
        ("bubbles", "PUBLIC-STEM-BUBBLES-12s-"),
        ("element_chord", "PUBLIC-STEM-ELEMENT-CHORD-12s-"),
        ("mist_chamber", "PUBLIC-STEM-MIST-12s-"),
        ("harmonica", "PUBLIC-STEM-HARMONICA-12s-"),
    ]:
        if key not in tracks:
            continue
        sig = tracks[key][:n12]
        # local fade
        f = np.ones(n12)
        mm = int(0.3 * SR)
        f[:mm] *= np.linspace(0, 1, mm)
        f[-mm:] *= np.linspace(1, 0, mm)
        x = sig * f
        p = np.max(np.abs(x)) + 1e-12
        x = x * ((10 ** (-3 / 20.0)) / p)
        # write using a temporary full-length? use a small helper
        _write_short_wav(PUB / (fname + ".wav"), x, SR, C)
        write_mp3(PUB / (fname + ".wav"), PUB / (fname + ".mp3"))
        out.append(dict(name=key, wav=str(PUB / (fname + ".wav"))))
    # big-small: HI/Cs/Halpha already in tracks as lines — sum a short mirror stem if present
    parts = [tracks[k][:n12] for k in ("HI", "Cs133", "Halpha_vis", "Hbeta_vis") if k in tracks]
    if parts:
        sig = np.sum(parts, axis=0)
        f = np.ones(n12); mm = int(0.3 * SR)
        f[:mm] *= np.linspace(0, 1, mm); f[-mm:] *= np.linspace(1, 0, mm)
        x = sig * f
        p = np.max(np.abs(x)) + 1e-12
        x = x * ((10 ** (-3 / 20.0)) / p)
        _write_short_wav(PUB / "PUBLIC-STEM-BIG-SMALL-12s-.wav", x, SR, C)
        write_mp3(PUB / "PUBLIC-STEM-BIG-SMALL-12s-.wav", PUB / "PUBLIC-STEM-BIG-SMALL-12s-.mp3")
        out.append(dict(name="big-small", wav=str(PUB / "PUBLIC-STEM-BIG-SMALL-12s-.wav")))
    return out

def _write_short_wav(path, mono, sr, C):
    x = np.stack([mono, mono], axis=1)
    x = np.clip(x, -1.0, 1.0)
    pcm = (x * 32767.0).astype(np.int16)
    tmp = str(path) + ".tmp"
    with wave.open(tmp, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes(pcm.tobytes)
    data = Path(tmp).read_bytes; Path(tmp).unlink
    C.wnew(path, data, mode="wb")

def ancient_stones_pb_table:
    """Published Pb/U/Th only. Never estimate. 'no published measurement' if none found this run."""
    rows = [
        dict(site="Great Pyramid / Giza plateau monuments (limestone and granite samples)",
             Pb_ppm="no published measurement (not reported in the Liritzis et al. 2008 table used here)",
             U_ppm="0.5-3 ppm across the published monument set; igneous samples higher (granite class about 3-7 ppm, average near 5 ppm in that paper's granite discussion)",
             Th_ppm="0-21 ppm across the set; granite class about 10-20 ppm, average about 13.45 ppm in that paper's granite discussion",
             radon_radioactivity="Liritzis et al. note higher radioactivity (and possible radon) in 'blind rooms' of some Giza temples (e.g. a Valley Temple sample), as a dose-rate remark, not a new assay of Khufu's core blocks",
             citation="Liritzis, Sideris, Vafiadou and Mitsis, J. Cultural Heritage 9, 1-13 (2008), doi:10.1016/j.culher.2007.03.009, Table 3 and discussion. Samples are from Giza plateau and Abydos monuments, not a complete map of every Khufu block."),
        dict(site="Aswan granite (commercial / ornamental, same lithology class as the pyramid's granite, not a named Khufu block)",
             Pb_ppm="no published measurement in the radioactivity papers used here",
             U_ppm="activity 12-148 Bq/kg of U-238 in Gad et al. 2021; using their stated 12.35 Bq/kg per ppm U, that is about 1-12 ppm U (range of that sample set)",
             Th_ppm="activity 4-97 Bq/kg of Th-232; using 4.06 Bq/kg per ppm Th, about 1-24 ppm Th (range of that sample set)",
             radon_radioactivity="Gad et al. 2021 also report Ra-226 and K-40 activities and discuss building-material hazard indices",
             citation="Gad, El-Taher et al., Appl. Sci. 11, 6471 (2021), doi:10.3390/app11146471. This is commercial Aswan granite, not a provenanced casing stone from the pyramid."),
        dict(site="Stonehenge sarsens (silcrete, Stone 58 / Phillips core, representative of most remaining sarsens)",
             Pb_ppm="U, Th and Pb were in the pXRF element list (Nash et al. 2021); whole-rock ICP-MS includes U and Th (Nash et al.; Nash et al. Science Advances 2020 uses U/Zr). Exact ppm values are in that paper's Table 5 / supplementary data and were not copied into this table this run — see those tables. This is not 'no measurement exists'.",
             U_ppm="measured (ICP-MS); see Nash et al. 2021 Table 5 / S3 rather than a number invented here",
             Th_ppm="measured (ICP-MS); see Nash et al. 2021 Table 5 / S3 rather than a number invented here",
             radon_radioactivity="no published measurement found this run",
             citation="Nash et al., PLoS ONE 16, e0254760 (2021), doi:10.1371/journal.pone.0254760; Nash et al., Sci. Adv. 6, eabc0133 (2020). Stone 58 is 99.7 wt% SiO2."),
        dict(site="Stonehenge bluestones (Preseli dolerite and rhyolite class)",
             Pb_ppm="Williams-Thorpe et al. 2006 omitted Pb from a later comparison table because of large analytical standard deviation (not a concentration we can quote)",
             U_ppm="no published measurement quoted in the tables inspected this run",
             Th_ppm="no published measurement quoted with certainty in the tables inspected this run (trace-element suites exist in Thorpe et al. 1991 and later work)",
             radon_radioactivity="no published measurement found this run",
             citation="Thorpe, Williams-Thorpe, Jenkins and Watson, Proc. British Academy 77, 133-161 (1991); Williams-Thorpe et al., Oxford J. Archaeol. 25 (2006)."),
        dict(site="Baalbek",
             Pb_ppm="no published measurement", U_ppm="no published measurement",
             Th_ppm="no published measurement", radon_radioactivity="no published measurement",
             citation="No Pb/U/Th assay of the monument stone was found in this run."),
        dict(site="Puma Punku andesite / sandstone (the stone itself)",
             Pb_ppm="no published measurement", U_ppm="no published measurement",
             Th_ppm="no published measurement", radon_radioactivity="no published measurement",
             citation="No Pb/U/Th assay of the blocks was found in this run. Metal fittings are a separate row."),
        dict(site="Sacsayhuamán",
             Pb_ppm="no published measurement (Ogburn et al. 2013 pXRF found urban Pb contamination on some Cuzco walls and did not publish a reliable monument-stone Pb ppm)",
             U_ppm="no published measurement", Th_ppm="no published measurement",
             radon_radioactivity="no published measurement (informal field gamma remarks are not used as assays here)",
             citation="Ogburn, Sillar and Sierra, J. Archaeol. Sci. 40, 2019-2033 (2013): Pb and Zn were problematic in urban Cuzco because of pollution."),
        dict(site="Coral Castle oolitic limestone / Miami Limestone",
             Pb_ppm="no published measurement", U_ppm="no published measurement",
             Th_ppm="no published measurement", radon_radioactivity="no published measurement",
             citation="Hester and Schmoker, USGS OFR 85-21, report grain density and porosity of the oolitic facies, not Pb/U/Th."),
    ]
    fittings = [
        dict(site="Parthenon (and classical Greek monumental masonry generally)",
             fact="Iron clamps set in lead (molten lead poured around the iron in the clamp sockets). This is lead as a *fitting*, not a measurement of high lead in the marble itself.",
             citation="Standard in the classical-architecture and Acropolis-restoration literature (e.g. Korres and the Acropolis Restoration Service accounts of clamp-and-lead construction)."),
        dict(site="Puma Punku / Tiwanaku architectural cramps",
             fact="Cast-in-place (and some hammered) I-shaped cramps of a ternary Cu-As-Ni bronze, not lead. Lechtman (1998) reported two Puma Punku cramps with 6.0% As, 5.85% Ni and 0.27% Sn by weight, among other analyses of the same alloy family.",
             citation="Lechtman, 'Arsenic bronze at Tiwanaku' class: Lechtman 1998 (pp. 77-92 in the work cited by later Tiwanaku stone studies); discussed in Andean metallurgy reviews (e.g. Lechtman's later Cu-As-Ni papers). Parks's clamp-force remark is in that 1998 discussion."),
    ]
    return dict(
        what="ANCIENT-STONES factual check: do these sites have high lead? Published Pb, U, Th (ppm) and radon/radioactivity only. Never estimate a missing value.",
        credit=CREDIT_DEFAULT,
        answer_plain=("We did not find published evidence that the monument stones themselves are unusually lead-rich. "
                      "Where U and Th are published (Giza monument samples; commercial Aswan granite), they sit in the ordinary range for those lithologies — granite higher than limestone — which is expected, not a 'high lead' result. "
                      "Lead appears as a *metal fitting* at the Parthenon (iron clamps set in lead). Puma Punku cramps are Cu-As-Ni bronze, not lead. "
                      "Most of the named sites have no published Pb measurement at all."),
        rows=rows,
        metal_fittings=fittings,
        correlation=dict(
            N_sites_with_both_published_Pb_ppm_and_site_specific_sound_speed=0,
            reading=("No correlation of Pb/U/Th with sound speed, density, Q or resonance was computed as a result. "
                     "The number of sites that have both a published Pb ppm and a published site-specific acoustic speed is zero in this table. "
                     "Handbook speeds for a lithology class were not used to invent a correlation. Low N is reported honestly."),
        ),
        privacy="the numbers, when they appear elsewhere, are recorded only as 41, 18, 7, 9, 13, with no date or origin.",
    )

def write_modules(C, ROOT, PUB, CREDIT, PRIVACY, PHI):
    wj = C.wj
    wj(ROOT / "FLOW-.json", dict(
        what="FLOW / RIVER-MODEL, public side.",
        credit=CREDIT,
        river_model="Hamilton and Lisle, Am. J. Phys. 76, 519-532 (2008): a 'river model' of black holes. The flow-speed field over the dent is the analog of space flowing. A sonic horizon for *sound in water* would require flow at ~1482 m/s, which a pour does not reach. A surface-gravity-wave horizon (Weinfurtner et al., Phys. Rev. Lett. 106, 021302, 2011; Unruh 1981) can exist when the sheet-flow speed equals sqrt(g h). That distinction is kept honest.",
        minnaert="f≈3.26/R Hz·m. Bubble chorus is in the FLOW stem and the symphony.",
        streaming_potential="Helmholtz-Smoluchowski electrokinetic voltage in porous stone. A small measurable voltage; zeta, conductivity and pressure drop are swept, not invented. Tied to TRI-ARRAY as a reading channel, not as a tesla value.",
        bible_note="A short, neutral write-up note quotes Genesis 1:2 and 1:6-7 as the inspiration, clearly separate from the physics claims.",
        privacy=PRIVACY,
    ))
    wj(ROOT / "BUBBLE-.json", dict(
        what="BUBBLE voice, public side.",
        credit=CREDIT,
        acoustics="Minnaert 1933; Leighton, The Acoustic Bubble. Chorus of Minnaert frequencies tuned to pool notes. Collective low mode is a soft sub-octave of the mean note, not a new invented constant.",
        sonoluminescence="Public precedent only: Gaitan 1990 single-bubble SBSL; Barber and Putterman. Linked as a concept to LIGHT/holdgate. No cavitation-intensity or collapse-energy numbers are in any public song file.",
        syldrun="Inspired by the bubble concepts. No design specifics are in public files.",
        privacy=PRIVACY,
    ))
    wj(ROOT / "MIST-CLOUD-CHAMBER-.json", dict(
        what="MIST / cloud-chamber layer around the focus.",
        credit=CREDIT,
        wilson="Wilson 1911 cloud chamber.",
        muons="Sea-level vertical muon flux, PDG class, about 1 cm^-2 min^-1, scaled to a stated 100 cm^2 chamber area → about 1.667 Hz as a percussion rate. That is a scaling of a published flux, not a new detection.",
        privacy=PRIVACY,
    ))
    wj(ROOT / "ELEMENT-VOICES-.json", dict(
        what="Element voices H, O, Si, He, Au, Pb: optical lines plus detector themes.",
        credit=CREDIT,
        themes=dict(H_O="water", Si="detectors and quartz/silicon phonons",
                    He="superfluid He-4 dark-matter detectors (HeRALD/SPICE) and second sound",
                    Au="plasmonics/stability",
                    Pb="shielding; CUORE used ancient Roman lead because of low Pb-210. That does not mean the ancient monument stones are high-lead."),
        controls="Focal gain of the element chord vs random-element line sets is a digital test with look-elsewhere correction. No discovery is claimed.",
        privacy=PRIVACY,
    ))
    wj(ROOT / "ANCIENT-STONES-PB-.json", ancient_stones_pb_table)
    wj(PUB / "ANCIENT-STONES-PB-TABLE-.json", ancient_stones_pb_table)

def equation_section:
    return (
        "## FLOW, bubbles, river model, mist, and element chord\n\n"
        "A FLOW voice (and a separate FLOW stem) is stream turbulence plus a Minnaert bubble chorus "
        "(f≈3.26/R, R=3.26/f for chosen pool notes) plus a slightly delayed, slightly Doppler-shifted "
        "copy of the song (v=1 m/s in this render, c_water=1482 m/s). "
        "The Hamilton and Lisle 2008 river model is the analog: space 'flowing' over the dent. "
        "A pour does not make a sonic horizon for sound in water; a surface-wave horizon is the honest analog.\n\n"
        "The element chord uses NIST-class lines of H, O, Si, He, Au and Pb, octave- or visible-mapped with exact ratios. "
        "Mist/cloud-chamber percussion uses the published sea-level muon flux scaled to a stated 100 cm^2 area.\n\n"
        "Inspired by the bubble concepts; no design specifics. "
        "Sonoluminescence is a public precedent only; no collapse-energy numbers are used in the public audio.\n"
    )

def writeup_section:
    return (
        "\n## FLOW, bubbles, and the river model\n\n"
        "Water pouring constantly over the stone is in the mix and as its own stem, "
        "`PUBLIC-STEM-FLOW-.wav` / `.mp3` (turbulence, bubble chorus, and a convected copy of the song). "
        "Short solo stems were also exported where the voices existed.\n\n"
        "The physics analog is a river model of flowing space (Hamilton and Lisle 2008), with Unruh / Weinfurtner surface-wave horizons as the published precedent. "
        "A garden pour does not reach the speed of sound in water; that is stated plainly.\n\n"
        "Bubble notes follow Minnaert (1933). Inspired by the bubble concepts; no design specifics are given. "
        "Single-bubble sonoluminescence is mentioned only as a public precedent, in the LIGHT/holdgate sense, with no intensity figures in these public files.\n\n"
        "## A note on waters and space (inspiration, not a physics claim)\n\n"
        "project pointed to the way . As the inspiration, and clearly separate from the physics claims above, "
        "Genesis 1:2 says that 'the Spirit of God moved upon the face of the waters,' and Genesis 1:6–7 speaks of a firmament dividing the waters under from the waters above. "
        "Those verses are quoted here as the image the owner had in mind. They are not used as evidence for analog gravity or for any laboratory result.\n\n"
        "## Elements and a lead check on ancient stones\n\n"
        "Voices for hydrogen, oxygen, silicon, helium, gold and lead are in the element chord, with detector-themed public facts (water; silicon detectors and quartz phonons; "
        "superfluid helium detectors and second sound; gold plasmonics; lead shielding, including CUORE's use of ancient Roman lead for low Pb-210).\n\n"
        "A separate factual question was whether notable ancient stone sites are high in lead. The published table is in `ANCIENT-STONES-PB-TABLE-.json` and in the appendix of this write-up. "
        "Short answer: we did not find published evidence that those monument stones are unusually lead-rich. Lead shows up as a Parthenon *fitting* (iron clamps set in lead). "
        "Puma Punku cramps are a Cu-As-Ni bronze (Lechtman), not lead. Most named sites have no published Pb measurement. "
        "No acoustic correlation was claimed: the number of sites with both a published Pb ppm and a site-specific sound speed is zero in that table.\n"
    )

