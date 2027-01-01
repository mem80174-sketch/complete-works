
def layer_band(c, x0, x1, y, h, lines, sl, num, fs=6.4):
    c.setLineWidth(1.0)
    c.setFillColor(colors.white)
    c.rect(x0, y, x1 - x0, h, stroke=1, fill=1)
    if sl != 0:
        hatch(c, x0, y, x1 - x0, h, 8, sl)
    if num == "2016":
        for i in range(5):
            for j in range(2):
                c.circle(x0 + 8 + i * 7, y + 7 + j * 12, 0.9, stroke=1, fill=1)
                c.circle(x1 - 8 - i * 7, y + 7 + j * 12, 0.9, stroke=1, fill=1)
    c.setFillColor(colors.white)
    th = len(lines) * 8.6
    yy = y + h / 2 + th / 2 - 7
    for ln in lines:
        w = c.stringWidth(ln, "Helvetica", fs)
        c.rect((x0 + x1) / 2 - w / 2 - 3, yy - 2, w + 6, 8.6, stroke=0, fill=1)
        txt(c, (x0 + x1) / 2, yy, ln, fs, False, "c")
        c.setFillColor(colors.white)
        yy -= 8.6
    c.setFillColor(colors.black)

def draw_fig20(c):
    setup(c, 20, "FIG. 20")
    c.saveState()
    c.setLineWidth(0.9)
    c.setDash(5, 3)
    c.rect(DL + 4, DB + 4, DW - 8, (DT - DB) - 8, stroke=1, fill=0)
    c.setDash()
    txt(c, DR - 12, DT - 18, "2000", 9, True, "r")
    txt(c, DL + 12, DT - 18, "PART VIII: BUNDLE 09 MATERIALS + NON-SOLID SUBSTANCES: HEX CONSOLE vs COMPUTE VAULT", 7.2, True)
    c.restoreState()

    # ---------- LEFT: hex-shaped floating console (zero-tungsten) ----------
    lx0, lx1 = DL + 22, DL + 232
    lcx = (lx0 + lx1) / 2
    txt(c, lcx, DT - 40, "HEX-SHAPED FLOATING CONSOLE (1902)", 7.6, True, "c")
    txt(c, lcx, DT - 51, "ZERO-TUNGSTEN IN EVERY TIER", 7.0, True, "c")
    # hex outline behind stack
    htop = DT - 60
    hbot = DT - 392
    inset = 26
    hexpts = [(lcx - 105, htop - inset), (lcx + 105, htop - inset), (lx1 + 8, (htop + hbot) / 2),
              (lcx + 105, hbot + inset), (lcx - 105, hbot + inset), (lx0 - 8, (htop + hbot) / 2)]
    c.saveState(); c.setLineWidth(1.6)
    p = c.beginPath(); p.moveTo(*hexpts[0])
    for q in hexpts[1:]:
        p.lineTo(*q)
    p.close(); c.drawPath(p, stroke=1, fill=0)
    c.restoreState()

    left_layers = [
        ("2012", ["NOBLE-GAS (Ar+/He+) ION-PEENED", "OUTER SKIN, 98.5-99.4% TD"], 34, 1),
        ("2002", ["La/Ce-DOPED Al2O3/SiC CERAMIC", "THERMAL SHELL, 1-3 wt% La2O3/CeO2"], 36, -1),
        ("2004", ["WOVEN HIGH-SILICA (96-99% SiO2) / SiC", "MESH EMI / STRUCTURAL FRAME"], 36, 1),
        ("2006", ["BRAIDED SLAG-BASALT", "REINFORCEMENT BACKING"], 32, -1),
        ("2016", ["NON-SOLID SUBSTANCE ZONE:", "DIELECTRIC FLUID / INERT GAS /", "PHASE-CHANGE BUFFER"], 42, 0),
        ("2018", ["INTERNAL HEAT SPREADER +", "COMPUTE DIE / MEMORY"], 34, 1),
        ("1908", ["CONSOLE HALBACH", "PERMANENT-MAGNET RING"], 32, 1),
    ]
    y = htop - 14
    lc = {}
    for num, lines, h, sl in left_layers:
        y -= h
        layer_band(c, lx0 + 8, lx1 - 8, y, h, lines, sl, num)
        lc[num] = (y, h)
        y -= 5
    # air gap under console, outside hex bottom
    ag_t = hbot - 8
    ag_b = ag_t - 26
    c.saveState(); c.setLineWidth(0.9); c.setDash(4, 3)
    c.rect(lx0 + 8, ag_b, (lx1 - 8) - (lx0 + 8), ag_t - ag_b, stroke=1, fill=0)
    c.setDash(); c.restoreState()
    txt(c, lcx, (ag_t + ag_b) / 2 - 3, "AIR GAP 15-35 mm (360-DEGREE COOLING)", 6.2, False, "c")
    # dock strip
    c.setLineWidth(1.2)
    c.rect(lx0 + 8, ag_b - 22, (lx1 - 8) - (lx0 + 8), 18, stroke=1, fill=0)
    txt(c, lcx, ag_b - 16, "HEX / RING MAGLEV DOCK (1904)", 6.4, True, "c")
    # numerals under left panel
    ny = ag_b - 40
    txt(c, lx0, ny, "Numerals: 2012 ion-peened skin; 2002 La/Ce shell;", 6.2)
    txt(c, lx0, ny - 10, "2004 woven SiO2/SiC frame; 2006 slag-basalt backing;", 6.2)
    txt(c, lx0, ny - 20, "2016 non-solid zone; 2018 spreader + die; 1908 Halbach ring;", 6.2)
    txt(c, lx0, ny - 30, "1910 air gap. No tungsten, WC, or W-boride.", 6.2, True)
    # 1910 leader to air gap
    lead(c, [(lx1 - 12, (ag_t + ag_b) / 2), (lx1 + 2, (ag_t + ag_b) / 2)], "1910", [], "r")

    # ---------- RIGHT: localized compute vault ----------
    rx0, rx1 = DL + 262, DR - 16
    rcx = (rx0 + rx1) / 2
    txt(c, rcx, DT - 40, "LOCALIZED HIGH-RELIABILITY /", 7.6, True, "c")
    txt(c, rcx, DT - 51, "ORBITAL COMPUTE VAULT (NON-LEVITATED)", 7.2, True, "c")
    vtop = DT - 62
    right_layers = [
        ("2012", ["ION-PEENED OUTER SKIN"], 30, 1),
        ("2002", ["La/Ce-DOPED CERAMIC", "THERMAL SHELL"], 34, -1),
        ("2004", ["WOVEN HIGH-SILICA / SiC", "MESH FRAME"], 34, 1),
        ("2006", ["BRAIDED SLAG-BASALT BACKING"], 28, -1),
        ("2016", ["NON-SOLID SUBSTANCE ZONE"], 32, 0),
        ("2018", ["HEAT SPREADER + COMPUTE DIE"], 30, 1),
    ]
    y = vtop
    rc = {}
    for num, lines, h, sl in right_layers:
        y -= h
        layer_band(c, rx0 + 10, rx1 - 10, y, h, lines, sl, num)
        rc[num] = (y, h)
        y -= 5
    # 2008 shield, dashed, emphasized
    h = 62
    y -= h
    c.saveState(); c.setLineWidth(1.6); c.setDash(6, 3)
    c.rect(rx0 + 10, y, (rx1 - 10) - (rx0 + 10), h, stroke=1, fill=0)
    c.setDash(); c.restoreState()
    hatch(c, rx0 + 10, y, (rx1 - 10) - (rx0 + 10), h, 7, -1)
    lines = ["OPTIONAL LAYERED SHIELD (2008):", "H-RICH + B-10 + PIANO-KEY LANTHANIDE /", "La-Ce BUFFER / W-BORIDE STOPPER /", "ION-PEENED SKIN"]
    c.setFillColor(colors.white)
    yy = y + h - 14
    for ln in lines:
        w = c.stringWidth(ln, "Helvetica-Bold" if ln.startswith("OPT") else "Helvetica", 6.3)
        c.rect(rcx - w / 2 - 3, yy - 2, w + 6, 8.6, stroke=0, fill=1)
        txt(c, rcx, yy, ln, 6.3, ln.startswith("OPT"), "c")
        c.setFillColor(colors.white)
        yy -= 10
    c.setFillColor(colors.black)
    sh_c = y + h / 2
    y -= 8
    # exclusion label box
    eb_t = y
    eb_b = y - 44
    c.saveState(); c.setLineWidth(1.4)
    c.rect(rx0 + 10, eb_b, (rx1 - 10) - (rx0 + 10), eb_t - eb_b, stroke=1, fill=0)
    c.restoreState()
    txt(c, rcx, eb_t - 14, "2008: COMPUTE VAULT ONLY", 7.4, True, "c")
    txt(c, rcx, eb_t - 26, "(EXCLUDED FROM FLOATING CONSOLE)", 7.0, True, "c")
    txt(c, rcx, eb_t - 38, "Too heavy for levitation mass range", 6.2, False, "c")
    # vault outline
    c.saveState(); c.setLineWidth(1.6)
    c.rect(rx0, eb_b - 10, rx1 - rx0, vtop - (eb_b - 10), stroke=1, fill=0)
    c.restoreState()
    txt(c, rx0, eb_b - 26, "Numerals: 2008 optional layered shield", 6.2)
    txt(c, rx0, eb_b - 36, "(localized vault only); vault uses the same", 6.2)
    txt(c, rx0, eb_b - 46, "2012 / 2002 / 2004 / 2006 / 2016 / 2018 layers.", 6.2)

    # separation marker between panels
    c.saveState(); c.setLineWidth(0.8); c.setDash(2, 3)
    c.line(DL + 247, DT - 60, DL + 247, eb_b - 10)
    c.restoreState()

    # bottom: cross-application targets 2020
    box(c, DL + 14, DB + 14, DW - 28, 118, None, num="2020", lw=0.9)
    txt(c, DL + 22, DB + 116, "CROSS-APPLICATION TARGETS (2020): COMPUTE, CHIP, THERMAL-SPREAD, AND CONSOLE HARDWARE", 7.0, True)
    lines = [
        "PART I / III 3D COMPUTE CUBE AND OVERFLOW-LANE ENCLOSURES: La/Ce ceramic shell + ion-peened skin",
        "PART IV / V CHIPLET, 3D CONICAL X-HUB AND HOLLOW-HEX STACKS: woven SiO2/SiC EMI/structural frame",
        "PART VI GEM-SILICON / ADAPTIVE-STIFFNESS PACKAGES: braided slag-basalt backing + ceramic CTE buffer",
        "THERMAL-SPREAD LAYERS: dielectric fluid loop, inert-gas loop, or phase-change thermal buffer (2016)",
        "HEX CONSOLE (1902): zero-tungsten La/Ce shell + woven SiO2/SiC frame + non-solid thermal path (2016)",
        "LAYERED SHIELD (2008): COMPUTE VAULT ONLY (EXCLUDED FROM FLOATING CONSOLE). First-order modeled.",
    ]
    for i, ln in enumerate(lines):
        txt(c, DL + 22, DB + 100 - i * 14.5, ln, 6.5)
