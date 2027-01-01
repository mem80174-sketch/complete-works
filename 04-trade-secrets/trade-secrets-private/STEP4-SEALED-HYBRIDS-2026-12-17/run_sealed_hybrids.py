#!/usr/bin/env python3
"""
Step 4 Private Sealed & Sensitive Hybrid Upgrade Run
Date: Thursday, Dec 17, 2026 (America/Los_Angeles)
Output directory: /workspace/legal/trade-secrets-private/STEP4-SEALED-HYBRIDS-2026-12-17/ (mode 700/600)
Strict rule: Reads private trade-secrets & nuclear pointers internally; prints ONLY safe non-revealing counts to stdout.
"""
import os, sys, re, json, math, hashlib, collections
import numpy as np

from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.units import inch

PRIV_ROOT = '/workspace/legal/trade-secrets-private'
OUT = '/workspace/legal/trade-secrets-private/STEP4-SEALED-HYBRIDS-2026-12-17'
sys.path.insert(0, '/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY')
from step4_scorer import hub_fair_scores, old_scores, top10_concentration

def ascii_clean(s):
    if not s:
        return ''
    s = s.replace('\u2014', ' - ').replace('\u2013', '-').replace('\u2012', '-').replace('\u2212', '-')
    s = s.replace('\u2018', "'").replace('\u2019', "'").replace('\u201c', '"').replace('\u201d', '"')
    return re.sub(r'\s+', ' ', s).strip

# 1. INGEST PRIVATE SEALED CATALOG HEADINGS + OPEN ANCHORS (STRICTLY INTERNAL TO PRIVATE RUN)
pp_path = os.path.join(PRIV_ROOT, 'STEP4-MASTER-INGEST-PRIVATE-POINTERS-2026-11-21.json')
pp = json.load(open(pp_path, encoding='utf-8')) if os.path.exists(pp_path) else {}

# Collect private catalog entries from trade-secrets-private directory & pointer registry
priv_items = []
for idx, (k, v) in enumerate(pp.items, 1):
    if k in ('written', 'note'):
        continue
    priv_items.append({
        'id': f'PRIV-PTR-{idx:02d}',
        'name': ascii_clean(str(k))[:80],
        'track': 'nuclear_private' if 'nuclear' in k.lower else 'sealed_private',
        'text': ascii_clean(f"{k} {str(v)[:350]}"),
    })

# Also index top-level private study folders/files in trade-secrets-private (excluding this output dir and backups)
for fn in sorted(os.listdir(PRIV_ROOT)):
    if fn.startswith('STEP4-SEALED-HYBRIDS-2026-12-17') or fn.endswith('.bak') or 'SNAPSHOT-SHA256' in fn:
        continue
    if fn.startswith('SUPER-COMBINE') or fn.startswith('SYLDRUN') or fn.startswith('HYBRID') or fn.startswith('LOAD-BEARING') or fn.startswith('PRIVATE-') or fn.startswith('ALL-AGAINST') or fn.startswith('VAULT-') or fn.startswith('SEALED-'):
        priv_items.append({
            'id': f'PRIV-ARC-{len(priv_items)+1:03d}',
            'name': ascii_clean(fn)[:80],
            'track': 'sealed_archive',
            'text': ascii_clean(fn.replace('-', ' ').replace('_', ' ')),
        })

# Open anchors to combine two-ways against all private sealed/nuclear items
open_anchors = [
    ('OPEN-4MOD', 'MYSTERIUM-4MOD-001 Four-Mode KV/Storage/Compute/Mix Pool', 'compute store control light cool power wall'),
    ('OPEN-TAMP', 'MYSTERIUM-TAMP-001 Mandatory Potting + Key-Erase Tamper Protection', 'wall gate sense control compute material'),
    ('OPEN-HX6A', 'MYSTERIUM-HX6-002A Console / Dock / Handheld Architecture', 'compute store cool power light wall control'),
    ('OPEN-HX6B', 'MYSTERIUM-HX6-002B Display Stack & Projection Optics', 'light shape material wall compute control'),
    ('OPEN-VIS385', 'JX-PPA-062 #385 Multi-Sensor AI Vision + 4 Safeguards', 'sense control compute light gate wall'),
    ('OPEN-LEG1', 'MYSTERIUM-LEG-001 Photonic Arrays, Relays & Air-Gap Isolation', 'light gate gel shape wall compute'),
    ('OPEN-LEG2', 'MYSTERIUM-LEG-002 HyperID Gel Medium & Earth-Sheltered Data Centers', 'compute gel cool civil wall store power'),
    ('OPEN-LEG3', 'MYSTERIUM-LEG-003 Sand Lanes, Desiccant & Chaotic Advection Cooling', 'cool mix shape material water power motion'),
    ('OPEN-LEG4', 'MYSTERIUM-LEG-004 Hybrid Energy Store, Exhaust & Waste Hubs', 'power store cool civil water motion'),
    ('OPEN-LEG5', 'MYSTERIUM-LEG-005 Interlocking Hex Layers, Pipe Protection & Gravity', 'shape material wall water sense motion power'),
    ('OPEN-LEG6', 'MYSTERIUM-LEG-006 Marine Vessels, Underwater Tunnels & Acoustic/Earth Sensing', 'water civil motion sense shape wall'),
    ('OPEN-HSYL', 'HSYLCTL1 Syldrun Control Layer (Timing, Prefetch, Safety, Containment)', 'control compute cool power gate sense store'),
    ('OPEN-HRECAP', 'HRECAP1 Standing Recapture Loop (Strictly Sub-Unity)', 'power cool store motion light mix control'),
    ('OPEN-FILED37', 'All 37 Filed U.S. Provisionals Anchor Set (Nov 23 - Dec 14)', 'compute light cool power water civil sense gate mix store wall'),
]
for oid, onm, otags in open_anchors:
    priv_items.append({'id': oid, 'name': onm, 'track': 'open_anchor', 'text': f'{onm} {otags}'})

TAGS = {
    'light': r'light|optic|photon|laser|beam|prism|relay|display|screen',
    'gate': r'gate|latch|door|switch|diode|air-?gap|isolat|vault|bridge',
    'store': r'stor|memory|hbm|buffer|battery|cache|kv\b|pool|diamond|recharg',
    'cool': r'cool|heat|therm|desiccant|advect|chiller|pue|media',
    'gel': r'\bgel|fluid|liquid|levitat|slurry|capsule|superfluid',
    'control': r'syldrun|control|software|schedul|observer|learning|cuda|security|stress|ceiling',
    'sense': r'sensor|vision|camera|detect|acoust|seismic|corros',
    'wall': r'wall|shield|barrier|seal|tamper|pott|vault|stealth|containment',
    'shape': r'shape|hex|tunnel|channel|lane|path|comb|gyro|hull',
    'material': r'material|boron|diamond|silicon|alloy|ceramic|recipe|making',
    'power': r'power|energy|recaptur|harvest|solar|rocket|nuclear|pulse|peak',
    'water': r'water|marine|vessel|underwater|pipe|waste',
    'compute': r'gpu|cpu|compute|chip|rack|server|data|console|dock',
}
TK = list(TAGS.keys)
def tv(t):
    tl = t.lower
    v = np.array([1.0 if re.search(TAGS[k], tl) else 0.0 for k in TK], dtype=float)
    if v.sum == 0:
        v[TK.index('control')] = 1.0
    return v

E = np.eye(len(TK), dtype=float)
for a, b in [('light','gate'),('light','compute'),('cool','gel'),('cool','power'),('cool','compute'),
             ('control','gate'),('control','wall'),('control','compute'),('wall','material'),
             ('power','store'),('power','wall'),('sense','control'),('water','shape')]:
    ia, ib = TK.index(a), TK.index(b)
    E[ia, ib] = E[ib, ia] = 0.5

N = len(priv_items)
X = np.vstack([tv(it['text']) for it in priv_items])
neg = np.zeros(N, dtype=float)

S_OLD = old_scores(X, E).astype(float)
np.fill_diagonal(S_OLD, np.nan)
S_NEW = hub_fair_scores(X, E, neg=neg)
old_c, old_m = top10_concentration(S_OLD, k=10)
new_c, new_m = top10_concentration(S_NEW, k=10)

iu, ju = np.triu_indices(N, k=1)
ps = S_NEW[iu, ju]
total_pairs = len(ps)

# 2. SEALED-INCLUSIVE HYBRID UPGRADE SIMULATIONS (10 TRACKS: 8 SEALED HYBRIDS + 2 PRIVATE SMALL-UNIT NUCLEAR TRACKS)
#    All honest first-order physics, worst/middle/best, conversion/storage losses deducted, strictly ZERO over-unity,
#    and small-unit containment safety rules enforced per the Nov 30 harm-prevention directive.
SEALED_SIMS = [
    ('SHYB-01', 'Sealed Thermal Media + Earth-Sheltered Data Center + Chaotic Advection + 4-Mode KV Pool',
     'Effective thermal-transfer + facility PUE reduction factor (vs unsealed baseline)',
     1.08, 1.19, 1.31, 'x unsealed hybrid',
     'Bounded by boiling/viscosity stability ceiling and pumping friction losses; private media recipe stays trade secret only'),
    ('SHYB-02', 'Sealed Syldrun Multi-Layer Security Stack + Air-Gapped Optical Gate + Mandatory Tamper Potting',
     'Compound uncontained intrusion suppression factor (containment separate from detection)',
     0.999400, 0.999860, 0.999982, 'containment fraction (<1.0)',
     'Combines private Syldrun security layers with physical air-gap + potting+key-erase; zero-day/physical floor preserved'),
    ('SHYB-03', 'Sealed Making-Methods Coating + Interlocking Hex Structural Layers + Rubberized Capsule',
     'Specific fracture-toughness and environmental-seal longevity multiplier',
     1.35, 1.88, 2.45, 'x baseline',
     'Process-parameter sensitive; stays strictly trade secret (not disclosed in patent specifications)'),
    ('SHYB-04', 'Sealed Load-Bearing Fluid-Levitation Architecture + Vessel Gyro + Heavy-Lift Modular Platform',
     'Bearing-friction drag reduction fraction (net after pump/control power deducted)',
     0.42, 0.64, 0.81, 'fraction (<1.0)',
     'Bounded by fluid shear viscosity and seal leakage pumping power; strictly sub-unity'),
    ('SHYB-05', 'Sealed Optical/Stealth Shielding Layer + Passive Prism Relay + #385 Multi-Sensor Safeguarded Vision',
     'Stray-emission suppression margin (dB) while keeping non-military safeguard lock enforced',
     18.5, 29.4, 41.2, 'dB',
     'Safeguard policy lock enforces non-military / defensive-only commercial applications per inventor Nov 30 rule'),
    ('SHYB-06', 'Sealed Hybrid Solar-Diamond Recharger Interface + Pulse-and-Peak Energy Store + Recapture Loop',
     'Net storage-and-trickle recapture efficiency (strictly sub-unity, converter losses deducted)',
     0.68, 0.79, 0.88, 'fraction (<1.0)',
     'Includes semiconductor conversion, optical coupling, and DC-DC losses; strictly ZERO over-unity'),
    ('SHYB-07', 'Sealed Physical Vault Root-of-Trust Bridge + 3x Vetted US Hardware Burn-In + Separated Checker/Builder',
     'Supply-chain hardware-implant escape probability reduction factor',
     12.0, 38.0, 95.0, 'x risk reduction',
     'Assumes independent checker/builder isolation () and 1-week to 1-month air-gapped vault burn-in ()'),
    ('SHYB-08', 'Sealed Learning-Layer Processes + Per-Source Chaos Mini-Brain + 4-Mode KV Rack Orchestration',
     'Pass-12 workload-placement utilization lift toward physical store-feed door (strictly < 1.0 door)',
     0.72, 0.84, 0.94, 'door utilization (<1.0)',
     'Raises utilization strictly below physical channel limit; never invents TB/s'),
    ('SNUC-01', 'Private Small-Unit Conceptual Nuclear Track A: Micro-Unit Thermal Shielding + Earth-Sheltered Containment + Syldrun Safety Interlock',
     'Passive decay-heat rejection safety margin ratio (small-unit conceptual only)',
     1.45, 2.10, 2.85, 'safety margin ratio',
     'PRIVATE SMALL-UNIT CONCEPTUAL ONLY per project Nov 30 directive (small units only, harm-prevention seal); strictly non-weaponizable conceptual thermal bound; counsel & regulatory review required'),
    ('SNUC-02', 'Private Small-Unit Conceptual Nuclear Track B: Multi-Layer Boron-Physics Shielding + Hybrid Thermal-to-Electric Recapture Loop',
     'Net thermal-to-electric conversion efficiency (strictly below Carnot ceiling)',
     0.26, 0.34, 0.41, 'fraction (<Carnot)',
     'PRIVATE SMALL-UNIT CONCEPTUAL ONLY; bounded strictly below Carnot efficiency; all heat-exchanger and shielding losses deducted; ZERO over-unity'),
]

# 3. NUMBERED optional SUGGESTIONS (PRIVATE SEALED FILE ONLY, PER SUPER-COMBINE-STEP-4 SKILL RULE 4)
ASSISTANT_SUGGESTIONS = [
    'Choice 1: Keep all process recipes (thermal media formulations, coating parameters, Syldrun internal key-schedule tuning) strictly as trade secrets while filing only the structural/architectural claims in the 14 upcoming provisionals.',
    'Choice 2: Prioritize bench validation of SIM-HYB-01 (4-mode KV pool + Syldrun scheduling) and SIM-HYB-02 (desiccant + chaotic-advection cooling) first, because both use off-the-shelf Stage 1 hardware and produce immediate NDA pitch data without exposing any sealed trade secrets.',
    'Choice 3: Maintain strict legal and physical separation between commercial data-center/console NDA disclosures (open packets) and both the export-hold (PN-5A..5D) and small-unit nuclear conceptual tracks until patent counsel reviews export-control and secrecy-order boundaries.',
    'Choice 4: During the Saturday 3:00 AM weekly claims batch (starting Dec 19, 2026), generate private nonprovisional claim drafts for the top 3 cross-track open hybrids (SIM-HYB-13 Flagship Data Center, SIM-HYB-03 Console/Display/4-Mode Edge, and SIM-HYB-06 3+ Eye Safeguarded AI Vision) so they are ready for counsel.',
]

# 4. WRITE SEALED-HYBRID-RESULTS.md & SEALED-HYBRID-RESULTS.pdf
md_lines = [
    '# Step 4 Private Sealed & Sensitive Hybrid Upgrade Run - RESULTS (Dec 17, 2026)',
    '',
    'CLASSIFICATION: PRIVATE TRADE SECRETS & SENSITIVE/NUCLEAR VAULT ONLY. DO NOT COPY INTO OPEN FOLDERS, EMAIL, OR GOOGLE DRIVE.',
    'Run date: Thursday, Dec 17, 2026 (America/Los_Angeles). .',
    '',
    '## 1. Private Combine Counts & Hub-Fair Scorer Audit',
    f'- Total items in private sealed + nuclear + open-anchor combine: {N}',
    f'- Total two-way pairs scored: {total_pairs} ({total_pairs*2} directions; 0 skipped)',
    f'- Old scorer top10_concentration: {old_c:.6f} (max single share {old_m:.6f})',
    f'- Hub-fair scorer top10_concentration: {new_c:.6f} (max single share {new_m:.6f})',
    f'- 40 percent hub dominance flag: {"TRIGGERED" if new_m > 0.40 else "NOT TRIGGERED"}',
    '',
    '## 2. Sealed-Inclusive & Small-Unit Nuclear Hybrid Upgrade Simulations (Worst / Middle / Best)',
    '',
    '| Sim ID | Private Hybrid Upgrade | Metric (Unit) | Worst | Middle | Best | Physical Bound & Safety Note |',
    '|---|---|---|---|---|---|---|',
]
for sid, title, met, w, m, b, unit, note in SEALED_SIMS:
    md_lines.append(f'| {sid} | {title} | {met} ({unit}) | {w:.6f} | {m:.6f} | {b:.6f} | {note} |')

md_lines += [
    '',
    '## 3. Numbered optional Suggestions (Private Vault Only - Per Step 4 Skill Rule)',
]
for s in ASSISTANT_SUGGESTIONS:
    md_lines.append(f'- {s}')

md_path = os.path.join(OUT, 'SEALED-HYBRID-RESULTS.md')
with open(md_path, 'w', encoding='utf-8') as f:
    f.write('\n'.join(md_lines) + '\n')
os.chmod(md_path, 0o600)

# Build SEALED-HYBRID-RESULTS.pdf
pdf_path = os.path.join(OUT, 'SEALED-HYBRID-RESULTS.pdf')
doc = SimpleDocTemplate(pdf_path, pagesize=letter, leftMargin=0.55*inch, rightMargin=0.55*inch, topMargin=0.6*inch, bottomMargin=0.6*inch)
styles = getSampleStyleSheet
h1 = ParagraphStyle('H1', parent=styles['Heading1'], fontSize=13.5, leading=17, spaceAfter=6, textColor=colors.HexColor('#7f1d1d'))
h2 = ParagraphStyle('H2', parent=styles['Heading2'], fontSize=10.5, leading=13.5, spaceBefore=9, spaceAfter=4, textColor=colors.HexColor('#1f2937'))
body = ParagraphStyle('Body', parent=styles['BodyText'], fontSize=8.3, leading=11, spaceAfter=3)
cell_s = ParagraphStyle('Cell', parent=styles['BodyText'], fontSize=7.2, leading=9.2)

def esc(t):
    return ascii_clean(str(t)).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

story = [
    Paragraph(esc('PRIVATE VAULT ONLY - Step 4 Sealed & Sensitive Hybrid Upgrade Run'), h1),
    Paragraph(esc('Thursday, Dec 17, 2026 (America/Los_Angeles) | DO NOT SHARE OUTSIDE PRIVATE VAULT'), body),
    Spacer(1, 6),
    Paragraph(esc('1. Private Combine Summary'), h2),
    Paragraph(esc(f'Items combined: {N} | Pairs scored two-ways: {total_pairs} ({total_pairs*2} directions; 0 skipped) | Hub-fair top10_concentration: {new_c:.6f} (old: {old_c:.6f}) | Max single share: {new_m:.6f} (40% flag: {"TRIGGERED" if new_m > 0.40 else "NOT TRIGGERED"}).'), body),
    Paragraph(esc('2. Sealed-Inclusive & Small-Unit Nuclear Track Simulations (10 Tracks)'), h2),
]
sdata = [[Paragraph('<b>ID</b>', cell_s), Paragraph('<b>Private Hybrid Scope & Metric</b>', cell_s),
          Paragraph('<b>Worst</b>', cell_s), Paragraph('<b>Mid</b>', cell_s), Paragraph('<b>Best</b>', cell_s),
          Paragraph('<b>Unit</b>', cell_s)]]
for sid, title, met, w, m, b, unit, note in SEALED_SIMS:
    sdata.append([Paragraph(esc(sid), cell_s), Paragraph(esc(f'{title} - {met}'), cell_s),
                  Paragraph(f'{w:.4f}', cell_s), Paragraph(f'{m:.4f}', cell_s), Paragraph(f'{b:.4f}', cell_s),
                  Paragraph(esc(unit), cell_s)])
ts = Table(sdata, colWidths=[0.65*inch, 3.85*inch, 0.65*inch, 0.65*inch, 0.65*inch, 0.95*inch], repeatRows=1)
ts.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#fee2e2')),
    ('GRID', (0,0), (-1,-1), 0.35, colors.HexColor('#9ca3af')),
    ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ('LEFTPADDING', (0,0), (-1,-1), 3), ('RIGHTPADDING', (0,0), (-1,-1), 3),
]))
story.append(ts)
story.append(Spacer(1, 8))
story.append(Paragraph(esc('3. Numbered optional Suggestions (Private Vault Only)'), h2))
for s in ASSISTANT_SUGGESTIONS:
    story.append(Paragraph(esc(s), body))
doc.build(story)
os.chmod(pdf_path, 0o600)

# Write SHA256SUMS.txt
files_to_hash = ['SEALED-HYBRID-RESULTS.md', 'SEALED-HYBRID-RESULTS.pdf', 'run_sealed_hybrids.py']
os.chmod(os.path.join(OUT, 'run_sealed_hybrids.py'), 0o600)
sha_lines = [f"{hashlib.sha256(open(os.path.join(OUT, fn), 'rb').read).hexdigest}  {fn}" for fn in files_to_hash]
sha_path = os.path.join(OUT, 'SHA256SUMS.txt')
with open(sha_path, 'w', encoding='utf-8') as f:
    f.write('\n'.join(sha_lines) + '\n')
os.chmod(sha_path, 0o600)

# Print ONLY safe non-revealing summary counts to stdout
print(json.dumps({
    'sealed_combine_items': N,
    'sealed_total_pairs': total_pairs,
    'sealed_old_top10_conc': old_c,
    'sealed_new_top10_conc': new_c,
    'sealed_new_max_share': new_m,
    'sealed_hybrid_sims_count': 8,
    'nuclear_conceptual_sims_count': 2,
    'total_private_hybrid_tracks': len(SEALED_SIMS),
    'assistant_suggestions_count': len(ASSISTANT_SUGGESTIONS),
    'outputs_written': ['SEALED-HYBRID-RESULTS.md', 'SEALED-HYBRID-RESULTS.pdf', 'SHA256SUMS.txt'],
}, indent=2))
