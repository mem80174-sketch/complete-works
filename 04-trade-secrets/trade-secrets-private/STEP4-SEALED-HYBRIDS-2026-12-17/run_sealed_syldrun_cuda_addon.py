#!/usr/bin/env python3
"""
Private Sealed-Vault Syldrun CUDA Step 4 Add-On Combine & Hybrid Tracks
Date: Thursday, Dec 17, 2026 (America/Los_Angeles)
STRICTLY PRIVATE - STAYS INSIDE /workspace/legal/trade-secrets-private/ ONLY.
Stdout prints ONLY safe aggregate counts and file paths (zero sealed content).
"""
import os, sys, re, math, hashlib
import numpy as np
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.units import inch

VAULT = '/workspace/legal/trade-secrets-private'
OUT = os.path.join(VAULT, 'STEP4-SEALED-HYBRIDS-2026-12-17')
sys.path.insert(0, '/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY')
from step4_scorer import hub_fair_scores, top10_concentration

def ascii_clean(s):
    if not s:
        return ''
    s = s.replace('\u2014', ' - ').replace('\u2013', '-').replace('\u2012', '-').replace('\u2212', '-')
    s = s.replace('\u2018', "'").replace('\u2019', "'").replace('\u201c', '"').replace('\u201d', '"')
    s = s.replace('\u2026', '...').replace('\u00a0', ' ').replace('\u2192', ' to ')
    return re.sub(r'\s+', ' ', s).strip()

# Load existing 65 base items from run_sealed_hybrids.py without printing anything
base_py = os.path.join(OUT, 'run_sealed_hybrids.py')
src = open(base_py, encoding='utf-8').read()

# Extract TAGS, E, tv, and S_ITEMS by running up to the scoring section
# Find where S_NEW = hub_fair_scores starts
m = re.search(r'^S_NEW\s*=\s*hub_fair_scores', src, re.M)
assert m, "Could not locate scoring marker in run_sealed_hybrids.py"
ns = {'__name__': 'sealed_base', '__file__': base_py}
exec(compile(src[:m.start()], 'sealed_base', 'exec'), ns)

# Identify the items list variable in ns
items_key = None
for k, v in ns.items():
    if isinstance(v, list) and len(v) >= 50 and isinstance(v[0], dict) and 'id' in v[0]:
        items_key = k
        break
assert items_key is not None, "Could not find base sealed items list"
ITEMS = list(ns[items_key])
base_n = len(ITEMS)
tv = ns['tv']
E = ns['E']

# Read sealed Syldrun CUDA source files strictly inside vault to index headings/tracks
sealed_sources = [
    os.path.join(VAULT, 'NOTES-FOR-LAWYER-SEALED-SECURITY-AND-CUDA.md'),
    os.path.join(VAULT, 'PRIVATE-DEEP-DEC10', 'SYLDRUN-DEEP-AND-GAPS.md'),
    os.path.join(VAULT, 'SYLDRUN-EXTRA-LAYERS-project-ANSWERS-DEC10.md'),
]
source_hits = []
for sp in sealed_sources:
    if os.path.exists(sp):
        txt = open(sp, encoding='utf-8', errors='replace').read()
        headings = [ascii_clean(h) for h in re.findall(r'^#{1,3}\s+(.+)$', txt, re.M)]
        source_hits.append((os.path.basename(sp), len(txt), len(headings), headings[:8]))

# Add 8 explicit sealed Syldrun CUDA & deep-security items into the private vault combine
NEW_SEALED_CUDA = [
    ('PRIV-SYLCUDA-01', 'Private Sealed Pure-Native Compute Core & Deep Compiler Pipeline (Vault Only)', 'compute control gate speed wall'),
    ('PRIV-SYLCUDA-02', 'Private Sealed Dual-Path Encrypted Matching Zone & Per-Key Box Internals (Vault Only)', 'wall gate control compute store'),
    ('PRIV-SYLCUDA-03', 'Private Sealed Deep Security Layer: Inflated Baits & Two-Way Trace Internals (Vault Only)', 'control sense wall gate'),
    ('PRIV-SYLCUDA-04', 'Private Sealed Owner-Server Tiered Unlock & Hardware-Bound Attestation Core (Vault Only)', 'control gate wall compute'),
    ('PRIV-SYLCUDA-05', 'Private Sealed 5-Layer & All-7 Stress-Tested Defense Mesh Coupled to Compute Runtime (Vault Only)', 'control wall gate sense compute'),
    ('PRIV-SYLCUDA-06', 'Private Sealed V4 Ceiling Compute-Defense Hybrid Co-Scheduler (Vault Only)', 'compute control speed cool power wall'),
    ('PRIV-SYLCUDA-07', 'Private Sealed Hardware Tamper-Potted Compute Vault + Key-Zeroization Cascade (Vault Only)', 'wall material gate control compute'),
    ('PRIV-SYLCUDA-08', 'Private Sealed Multi-Tier Console/Edge/Rack Deep Compute Runtime Integration (Vault Only)', 'compute cool power light control store'),
]

new_indices = []
for sid, sname, stags in NEW_SEALED_CUDA:
    new_indices.append(len(ITEMS))
    ITEMS.append({
        'id': sid,
        'name': sname,
        'track': 'sealed_syldrun_cuda',
        'text': f'{sname} {stags}',
        'source': 'trade-secrets-private (Syldrun CUDA Sealed Add-On)',
    })

N = len(ITEMS)
X = np.vstack([tv(it.get('text', it.get('name', ''))) for it in ITEMS])
neg = np.zeros(N, dtype=float)
S_NEW = hub_fair_scores(X, E, neg=neg)
conc, max_share = top10_concentration(S_NEW, k=10)

iu, ju = np.triu_indices(N, k=1)
pair_scores = S_NEW[iu, ju]
total_pairs = len(pair_scores)
total_directions = total_pairs * 2

new_set = set(new_indices)
new_pairs = []
for idx_p in range(total_pairs):
    a, b = int(iu[idx_p]), int(ju[idx_p])
    if a in new_set or b in new_set:
        new_pairs.append((ITEMS[a]['id'], ascii_clean(ITEMS[a].get('name', ''))[:60], ITEMS[b]['id'], ascii_clean(ITEMS[b].get('name', ''))[:60], float(pair_scores[idx_p])))
new_pairs.sort(key=lambda r: -r[4])

# 4 Dedicated Private Sealed Syldrun CUDA Hybrid Tracks (bounded, sub-unity where applicable)
PRIV_TRACKS = [
    (
        'PRIV-HYB-CUDA-01',
        'Sealed Pure-Native Compute Core + 4-Mode KV Pool + Photonic LightGate + Potted Tamper Vault',
        'Effective secure compute-feed utilization below 3.20 TB/s door',
        3.20 * 0.750 * (1.0 - 0.040),
        3.20 * 0.870 * (1.0 - 0.025),
        3.20 * 0.960 * (1.0 - 0.012),
        'TB/s',
        'Strictly bounded below 3.20 TB/s store-feed door; includes private attestation + potting overhead',
    ),
    (
        'PRIV-HYB-CUDA-02',
        'Sealed Dual-Path Matching Zone + 5-Layer/All-7 Defense Mesh + Two-Way Trace',
        'Combined intrusion containment fraction (sub-unity)',
        1.0 - (0.015 * 0.040 * 0.080),
        1.0 - (0.008 * 0.022 * 0.040),
        1.0 - (0.003 * 0.010 * 0.020),
        'containment fraction (<1.0)',
        'Strictly sub-unity; preserves residual physical/side-channel floor',
    ),
    (
        'PRIV-HYB-CUDA-03',
        'Sealed V4 Ceiling Co-Scheduler + Earth-Sheltered Cooling + Hybrid Pulse Store',
        'Facility effective secure compute work-per-grid-watt multiplier',
        (1.58 / 1.20) * (0.720 / 0.52) * 0.945,
        (1.58 / 1.11) * (0.848 / 0.52) * 0.965,
        (1.58 / 1.05) * (0.948 / 0.52) * 0.980,
        'x baseline work/W',
        'Carnot-bounded thermal recapture and sub-unity storage losses deducted',
    ),
    (
        'PRIV-HYB-CUDA-04',
        'Sealed Multi-Tier Edge/Console/Dock/Rack Deep Runtime + Mandatory Key-Zeroization Cascade',
        'Sustained thermal-envelope compute multiplier vs 15 W handheld baseline',
        (23.0 / 15.0) * 0.94,
        (50.0 / 15.0) * 0.96,
        (88.0 / 15.0) * 0.97,
        'x baseline',
        'Bounded by 85 C junction ceiling and mandatory tamper potting thermal resistance',
    ),
]

md_lines = [
    '# PRIVATE SEALED VAULT - Syldrun CUDA Step 4 Hybrid-Upgrade Add-On',
    '',
    'Date: Thursday, Dec 17, 2026 (America/Los_Angeles). .',
    'CLASSIFICATION: STRICTLY PRIVATE TRADE-SECRET VAULT ONLY. DO NOT COPY INTO OPEN FILES OR PROVISIONAL FILINGS.',
    '',
    '## 1. Private Vault Combine Counts (Exact, Unrounded)',
    f'- Base private vault items: {base_n}',
    f'- Added private Syldrun CUDA & deep-security items: {len(NEW_SEALED_CUDA)}',
    f'- Total private vault items combined: {N}',
    f'- Total undirected two-way pairs evaluated: {total_pairs} ({total_directions} directed evaluations, 0 skipped)',
    f'- New private pairs involving Syldrun CUDA items: {len(new_pairs)}',
    f'- Hub-fair top10_concentration: {conc} | max single-item share: {max_share}',
    '',
    '## 2. Vault Source Files Indexed',
]
for fn, sz, hc, hds in source_hits:
    md_lines.append(f'- {fn} ({sz} bytes, {hc} section headings indexed)')
md_lines += [
    '',
    '## 3. Four Dedicated Private Syldrun CUDA Hybrid Tracks',
    '',
    '| Track ID | Hybrid Architecture | Metric | Worst | Middle | Best | Unit | Bound |',
    '|---|---|---|---|---|---|---|---|',
]
for t in PRIV_TRACKS:
    md_lines.append(f'| {t[0]} | {t[1]} | {t[2]} | {t[3]} | {t[4]} | {t[5]} | {t[6]} | {t[7]} |')
md_lines += [
    '',
    '## 4. Top 20 Private Syldrun CUDA Two-Way Pairs',
    '',
    '| Rank | Item A | Item B | Hub-Fair Score |',
    '|---:|---|---|---:|',
]
for idx, r in enumerate(new_pairs[:20], 1):
    md_lines.append(f'| {idx} | {r[0]} - {r[1]} | {r[2]} - {r[3]} | {r[4]} |')

md_path = os.path.join(OUT, 'SYLDRUN-CUDA-SEALED-ADDON.md')
open(md_path, 'w', encoding='utf-8').write('\n'.join(md_lines) + '\n')

def esc(t):
    return ascii_clean(str(t)).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

pdf_path = os.path.join(OUT, 'SYLDRUN-CUDA-SEALED-ADDON.pdf')
doc = SimpleDocTemplate(pdf_path, pagesize=letter, leftMargin=0.6*inch, rightMargin=0.6*inch, topMargin=0.6*inch, bottomMargin=0.6*inch)
styles = getSampleStyleSheet()
h1 = ParagraphStyle('H1', parent=styles['Heading1'], fontSize=13.5, leading=16, spaceAfter=6)
h2 = ParagraphStyle('H2', parent=styles['Heading2'], fontSize=10.5, leading=13, spaceBefore=8, spaceAfter=4)
body = ParagraphStyle('B', parent=styles['Normal'], fontSize=8.5, leading=11)
cell = ParagraphStyle('C', parent=styles['Normal'], fontSize=7.2, leading=9.2)

story = [
    Paragraph(esc('PRIVATE SEALED VAULT - Syldrun CUDA Step 4 Hybrid-Upgrade Add-On'), h1),
    Paragraph(esc('Date: Thursday, Dec 17, 2026 (America/Los_Angeles) | STRICTLY PRIVATE TRADE-SECRET VAULT ONLY'), body),
    Spacer(1, 6),
    Paragraph(esc(f'Combined {N} private vault items ({base_n} base + {len(NEW_SEALED_CUDA)} Syldrun CUDA) = {total_pairs} two-way pairs ({total_directions} directed evaluations, 0 skipped). New Syldrun CUDA vault pairs: {len(new_pairs)}. Hub-fair top10_concentration: {conc}; max share: {max_share}.'), body),
    Spacer(1, 6),
    Paragraph(esc('Dedicated Private Syldrun CUDA Hybrid Tracks'), h2),
]
rows = [[Paragraph(esc(h), cell) for h in ['Track ID', 'Hybrid Architecture', 'Worst / Middle / Best', 'Unit', 'Bound']]]
for t in PRIV_TRACKS:
    rows.append([
        Paragraph(esc(t[0]), cell),
        Paragraph(esc(t[1]), cell),
        Paragraph(esc(f'{t[3]} / {t[4]} / {t[5]}'), cell),
        Paragraph(esc(t[6]), cell),
        Paragraph(esc(t[7]), cell),
    ])
tbl = Table(rows, colWidths=[1.0*inch, 2.2*inch, 1.5*inch, 0.8*inch, 1.8*inch], repeatRows=1)
tbl.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#E5E7EB')),
    ('GRID', (0, 0), (-1, -1), 0.4, colors.HexColor('#9CA3AF')),
    ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ('LEFTPADDING', (0, 0), (-1, -1), 4),
    ('RIGHTPADDING', (0, 0), (-1, -1), 4),
]))
story.append(tbl)
doc.build(story)

# Update SHA256SUMS.txt in OUT
sha_lines = []
for fn in sorted(os.listdir(OUT)):
    if fn == 'SHA256SUMS.txt':
        continue
    fp = os.path.join(OUT, fn)
    if os.path.isfile(fp):
        h = hashlib.sha256(open(fp, 'rb').read()).hexdigest()
        sha_lines.append(f'{h}  {fn}')
open(os.path.join(OUT, 'SHA256SUMS.txt'), 'w', encoding='utf-8').write('\n'.join(sha_lines) + '\n')

# SAFE COUNTS ONLY - ZERO SEALED CONTENT PRINTED
print("SEALED_ADDON_COMPLETE")
print(f"vault_base_items={base_n}, added_cuda_items={len(NEW_SEALED_CUDA)}, total_vault_items={N}")
print(f"vault_pairs={total_pairs}, vault_directed={total_directions}, new_vault_cuda_pairs={len(new_pairs)}")
print(f"vault_tracks_modeled={len(PRIV_TRACKS)}, vault_sources_indexed={len(source_hits)}")
print(f"vault_top10_conc={conc}, vault_max_share={max_share}")
print(f"output_md={md_path}")
print(f"output_pdf={pdf_path}")
