#!/usr/bin/env python3
# Shared helpers for the Dec 11, 2026 gap packets (#385, 056, 057, row 450). Reads build_common from released-four-dec10 (read only).
import sys, os, re, json, math, html, subprocess, glob
sys.path.insert(0, '/workspace/legal/09-new-ideas/released-four-dec10')
from build_common import md_html, pdf, pages, md_pdf, T, arrow, box, lead, build_figs, DASH, W, Hh
def R(x, y, w, h, dash=False, sw=None):
    d = ' stroke-dasharray="7 5"' if dash else ''
    s = f' stroke-width="{sw}"' if sw else ''
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}"{d}{s}/>'
def B(x, y, w, h, label, num=None, sub=None, dash=False, size=13):
    s = R(x, y, w, h, dash) + T(x + w / 2, y + h / 2 - (4 if sub else -4), label, size)
    if sub: s += T(x + w / 2, y + h / 2 + 14, sub, 11)
    if num: s += lead(x + w, y + h / 2, num, 34, -14)
    return s
def L(x1, y1, x2, y2, dash=False, sw=None):
    d = ' stroke-dasharray="6 4"' if dash else ''
    s = f' stroke-width="{sw}"' if sw else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"{d}{s}/>'
def DIA(cx, cy, w, h, label, sub=None):
    p = f'{cx},{cy-h/2} {cx+w/2},{cy} {cx},{cy+h/2} {cx-w/2},{cy}'
    s = f'<polygon points="{p}"/>' + T(cx, cy + (0 if sub else 4), label, 12)
    if sub: s += T(cx, cy + 15, sub, 11)
    return s
def chain(stages, numfirst, numlast, note='each stage stays selectable as a buyer option; every lower stage remains available'):
    bx = []
    for i, t in enumerate(stages):
        d = dict(t=t)
        if i == 0: d['n'] = numfirst
        if i == len(stages) - 1: d['n'] = numlast
        bx.append(d)
    return dict(boxes=bx, notes=[note])
LEAKTERMS = [r'syldrun', r'capsule', r'hold ?gate', r'nuclear', r'\bblast', r'light[- ]?beings?', r'\bbible', r'religio', r'\bgod\b', r'\bangels?\b', r'lesser[- ]reality', r'\bweapons?\b', r'\bmilitary\b', r'\bstun\b', r'alchemy', r'heliomesh', r'pn-8h', r'pn-5[a-d]', r'trap-and-hold', r'ion trap', r'trapped ion', r'\bspider', r'quarantine', r'\bobserver', r'm(o|\u00f6)bius', r'\bbirth', r'\b1985\b', r'july 18', r'\bphone\b', r'@gmail', r'\bstreet\b', r'calfresh', r'orcid', r'stoniest', r'\berin\b', r'\baunt\b', r'disabilit', r'\bhealth\b', r'\bvault\b', r'trade secret']
def scan(folder, allow=()):
    out = {'dash': {}, 'leak': {}}
    for p in sorted(glob.glob(folder + '/**/*', recursive=True)):
        if '/backups/' in p or os.path.isdir(p): continue
        rel = os.path.relpath(p, folder)
        if rel in ('LEAK-CHECK.txt', 'CHECKSUMS.txt') or rel.endswith('.py'): continue
        if p.endswith('.pdf'): t = subprocess.run(['pdftotext', p, '-'], capture_output=True, text=True).stdout
        elif p.endswith(('.md', '.html', '.svg', '.txt')): t = open(p, errors='ignore').read()
        else: continue
        out['dash'][rel] = len(DASH.findall(t))
        low = t.lower()
        hits = [w for w in LEAKTERMS if re.search(w, low) and w not in allow]
        if hits: out['leak'][rel] = hits
    return out
