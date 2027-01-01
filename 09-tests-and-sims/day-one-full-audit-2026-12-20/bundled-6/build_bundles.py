#!/usr/bin/env python3
# Local review-only builder for the 6 bundled provisional review packets. Never signs, pays, uploads, or submits.
import os, glob, shutil, subprocess, sys
from reportlab.pdfbase.pdfmetrics import stringWidth
import pypdf
from pypdf.generic import NameObject, TextStringObject, BooleanObject, DictionaryObject

os.umask(0o077)
BASE = '/workspace/legal/day-one-full-audit-2026-12-20'
SRC = BASE + '/packets'
OUT = BASE + '/bundled-6'
TPL_DIR = SRC + '/B7-MYSTERIUM-NUC-001'
TPL15 = glob.glob(TPL_DIR + '/03*.pdf')[0]
TPL16 = glob.glob(TPL_DIR + '/04*.pdf')[0]

def src_title(pk):
    f = glob.glob(f'{SRC}/{pk}/04*.pdf')[0]
    return str(pypdf.PdfReader(f).get_fields()['TITLE OF THE INVENTION 500 characters maxRow1']['/V'])

BUNDLES = [
 dict(folder='BUNDLE-01-MYSTERIUM-COMPUTE-TAMP', docket='MYSTERIUM-BUNDLE-01', srcs=['B5-MYSTERIUM-UNF-COMPUTE-TAMP-001'], target=92,
      title=None),  # single packet: keep its verified title
 dict(folder='BUNDLE-02-MYSTERIUM-PN8H-UNF001', docket='MYSTERIUM-BUNDLE-02', srcs=['B8-MYSTERIUM-PN8H-001','B2-MYSTERIUM-UNF-001'], target=91,
      title='BUNDLE 2: SPACE SOLAR POWER RELAY CHAIN AND GROUND HUB, ORBITAL PLATFORMS AND LAUNCH/RETURN, TRAPPED-ION AND QUBIT MODULES, AND SPACE SPIDER UNIT IN STAGED TIERS C, M, AND P; MODULAR AEROSPACE PROPULSION, ORBITAL PLATFORMS, BIO-INSPIRED SPACE ROBOTICS, ARTIFICIAL-GRAVITY SPIN RING, CIVILIAN DISASTER MITIGATION, AND COMPLETE HYBRID QUANTUM HARDWARE ARCHITECTURE'),
 dict(folder='BUNDLE-03-MYSTERIUM-HELIOMESH-PN5BD-UNF002', docket='MYSTERIUM-BUNDLE-03', srcs=['B1-MYSTERIUM-HELIOMESH-001','B6-MYSTERIUM-UNF-PN5BD-001','B3-MYSTERIUM-UNF-002'], target=93,
      title='BUNDLE 3: MODULAR SPACE-BASED SOLAR AND MULTI-SOURCE POWER RELAY NETWORK, ORBITAL FATHER HUBS, HELIOMESH PRIME CHAIN-LINK POWER RELAY, AND CIVILIAN ON-ORBIT AID AND SUPPORT SYSTEMS; CIVIL REMOTE-SITE POWER, THERMAL STORAGE, LOGISTICS, CARGO HANDLING, AND MAINTENANCE SYSTEMS (PN-5B AND PN-5D); MODULAR EXHAUST-HEAT GRADED ZONES, THERMAL LANE SHAPERS, HEAT-SPREADING SEEDS, PHYSICAL AIR-GAP VAULT BRIDGES, SECURITY HARDWARE, AND PRECISION TIMING SYSTEMS'),
 dict(folder='BUNDLE-04-MYSTERIUM-CORR-A1-A2-A3', docket='MYSTERIUM-BUNDLE-04', srcs=['A1-MYSTERIUM-CORR-DRAW-001','A2-MYSTERIUM-CORR-PPA1-16','A3-MYSTERIUM-CORR-20ABCD-PN9'], target=72,
      title='BUNDLE 4: COMBINED CORRECTIVE FOLLOW-ON DRAWINGS, BI-DIRECTIONAL REFERENCE-NUMERAL TABLES, PARTS LISTS, AND STEP-BY-STEP ASSEMBLY SEQUENCES FOR FILED PROVISIONAL APPLICATIONS PN-6, MYSTERIUM-HX6-001, MYSTERIUM-HX6-002A, EIGHT EARLY APPLICATIONS 64/204,907 THROUGH 64/205,358, PPA-20A THROUGH PPA-20D, PN-9A, AND PN-9B'),
 dict(folder='BUNDLE-05-MYSTERIUM-DEFENSE-STEALTH-ARMOR', docket='MYSTERIUM-BUNDLE-05', srcs=['B4-MYSTERIUM-MIL-001','B9-MYSTERIUM-SA-001','B10-MYSTERIUM-STEALTH-001','B11-MYSTERIUM-SD-SPIDEY-001'], target=40,
      title='BUNDLE 5: NON-WEAPON MILITARY AND DUAL-USE LOGISTICS, MOBILE MICRO-GRID, RESILIENT COMMUNICATIONS, DAMAGE-CONTROL SENSING, AND COUNTER-UAS PROTECTION; CONCEPTUAL VACUUM-CONFINED ANTIMATTER AND POSITRON TRAP ARCHITECTURE FOR DEFECT METROLOGY AND MATERIALS SHAPING; DEFENSIVE MULTI-SPECTRAL OPTICAL AND THERMAL SIGNATURE MANAGEMENT AND ADAPTIVE CAMOUFLAGE; MODULAR HARDENED MULTI-LEGGED ROBOTIC PLATFORM FOR DEFENSIVE LOGISTICS, RECONNAISSANCE, AMPHIBIOUS RESCUE, AND ORBITAL SERVICING'),
 dict(folder='BUNDLE-06-MYSTERIUM-NUC-001', docket='MYSTERIUM-BUNDLE-06', srcs=['B7-MYSTERIUM-NUC-001'], target=8,
      title=None),  # single packet: keep its verified title
]

def pages(f):
    out = subprocess.run(['pdfinfo', f], capture_output=True, text=True).stdout
    return int([l for l in out.splitlines() if l.startswith('Pages:')][0].split()[1])

def esc(s):
    return s.replace('\\', '\\\\').replace('(', '\\(').replace(')', '\\)')

def wrap(text, size, width):
    lines, cur = [], ''
    for w in text.split(' '):
        t = (cur + ' ' + w).strip()
        if stringWidth(t, 'Helvetica', size) <= width:
            cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def find_widget(writer, name):
    for p in writer.pages:
        for a in p.get('/Annots') or []:
            a = a.get_object()
            par = a.get('/Parent').get_object() if a.get('/Parent') else a
            if (a.get('/T') or par.get('/T')) == name:
                return a, par
    raise KeyError(name)

def set_text(writer, name, value, lines, size, leading, top_align, center=False):
    a, par = find_widget(writer, name)
    par[NameObject('/V')] = TextStringObject(value)
    if par is not a and '/V' in a:
        a[NameObject('/V')] = TextStringObject(value)
    n = a['/AP']['/N'].get_object()
    bb = [float(x) for x in n['/BBox']]
    W, H = bb[2] - bb[0], bb[3] - bb[1]
    res = n.get('/Resources')
    if res is None or '/Font' not in res:
        helv = writer._root_object['/AcroForm']['/DR']['/Font']['/Helv']
        n[NameObject('/Resources')] = DictionaryObject({NameObject('/Font'): DictionaryObject({NameObject('/Helv'): helv})})
    ops = ['/Tx BMC', 'q', '1 w', f'1 1 {W-2:.3f} {H-2:.3f} re', 'W', 'n', 'BT', '0 g']
    if top_align:
        y = H - 1 - size
    else:
        y = (H - size) / 2 + size * 0.2
    for i, ln in enumerate(lines):
        x = 2.0
        if center:
            x = max(2.0, (W - stringWidth(ln, 'Helvetica', size)) / 2)
        ops.append(f'1 0 0 1 {x:.3f} {y - i*leading:.3f} Tm')
        ops.append(f'/Helv {size:.3f} Tf')
        ops.append(f'({esc(ln)}) Tj')
    ops += ['ET', 'Q', 'EMC', '']
    n.set_data('\n'.join(ops).encode('latin-1'))
    return W, H

def build_form(tpl, dst, title, docket, spec_pages=None, draw_pages=None, is15=False):
    w = pypdf.PdfWriter(clone_from=tpl)
    af = w._root_object['/AcroForm']
    af[NameObject('/NeedAppearances')] = BooleanObject(False)
    if is15:
        a, _ = find_widget(w, 'Title of Invention')
        n = a['/AP']['/N'].get_object(); bb = [float(x) for x in n['/BBox']]
        W, H = bb[2]-bb[0]-4, bb[3]-bb[1]-2
        size = 4.0
        while True:
            lines = wrap(title, size, W)
            if len(lines) * size * 1.12 <= H or size <= 2.0:
                break
            size -= 0.1
        set_text(w, 'Title of Invention', title, lines, size, size*1.12, top_align=(len(lines) > 1))
        for nm in ('Signature', 'Date'):
            a, par = find_widget(w, nm)
            assert str(par.get('/V') or '') == '', nm
    else:
        a, _ = find_widget(w, 'TITLE OF THE INVENTION 500 characters maxRow1')
        n = a['/AP']['/N'].get_object(); bb = [float(x) for x in n['/BBox']]
        W, H = bb[2]-bb[0]-4, bb[3]-bb[1]-2
        size = 7.5
        while True:
            lines = wrap(title, size, W)
            if len(lines) * size * 1.116 <= H or size <= 5.0:
                break
            size -= 0.25
        set_text(w, 'TITLE OF THE INVENTION 500 characters maxRow1', title, lines, size, size*1.116, top_align=True)
        set_text(w, 'DOCKET NUMBER', docket, [docket], 9.0, 9.0, top_align=False)
        set_text(w, 'Number of Pages', str(spec_pages), [str(spec_pages)], 10.0, 10.0, top_align=False)
        set_text(w, 'Number of Sheets', str(draw_pages), [str(draw_pages)], 10.0, 10.0, top_align=False)
        for nm in ('signature', 'DATE'):
            a, par = find_widget(w, nm)
            assert str(par.get('/V') or '') == '', nm
    with open(dst, 'wb') as fh:
        w.write(fh)
    os.chmod(dst, 0o600)

def merge(files, dst):
    w = pypdf.PdfWriter()
    for f in files:
        w.append(f, import_outline=False)
    with open(dst, 'wb') as fh:
        w.write(fh)
    os.chmod(dst, 0o600)

report = []
for b in BUNDLES:
    d = os.path.join(OUT, b['folder'])
    os.makedirs(d, mode=0o700, exist_ok=True); os.chmod(d, 0o700)
    pv = os.path.join(d, 'PRIVATE-DO-NOT-UPLOAD')
    os.makedirs(pv, mode=0o700, exist_ok=True); os.chmod(pv, 0o700)
    specs = [glob.glob(f"{SRC}/{s}/01-*.pdf")[0] for s in b['srcs']]
    draws = [glob.glob(f"{SRC}/{s}/02-*.pdf")[0] for s in b['srcs']]
    name = b['folder']
    sp = os.path.join(d, f'01-{name}-SPECIFICATION.pdf')
    dp = os.path.join(d, f'02-{name}-DRAWINGS.pdf')
    merge(specs, sp); merge(draws, dp)
    ns, nd = pages(sp), pages(dp)
    assert ns == sum(pages(x) for x in specs) and nd == sum(pages(x) for x in draws)
    assert ns + nd == b['target'] and ns + nd < 100, (name, ns, nd)
    title = b['title'] or src_title(b['srcs'][0])
    assert len(title) <= 500, (name, len(title))
    build_form(TPL15, os.path.join(d, f'03-{name}-PTO-SB-15A-UNSIGNED.pdf'), title, b['docket'], is15=True)
    build_form(TPL16, os.path.join(d, f'04-{name}-PTO-SB-16-UNSIGNED.pdf'), title, b['docket'], ns, nd)
    for s in b['srcs']:
        for f in sorted(glob.glob(f'{SRC}/{s}/*.md')):
            t = os.path.join(pv, s + '__' + os.path.basename(f))
            shutil.copyfile(f, t); os.chmod(t, 0o600)
    report.append((name, b['srcs'], ns, nd, ns+nd, len(title)))
for r in report:
    print(r)
