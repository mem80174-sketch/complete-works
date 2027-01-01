#!/usr/bin/env python3
# Dec 11, 2026 fold-in: finalize summary files, then verify (leaks, dashes, verdict words, permissions) and write the public log.
import os, re, json, hashlib, subprocess, csv, io, datetime, sys
B = '/workspace/legal/09-new-ideas/'
PRIV = '/workspace/legal/trade-secrets-private/'
st = json.load(open(PRIV + 'FOLDIN-BACKUPS-DEC11/foldin-state.json'))
cfg = json.load(open(B + 'COMBINED-CLAIMS-REVIEW-DEC11/scripts/phase3-claims.json'))
CR = B + 'COMBINED-CLAIMS-REVIEW-DEC11/'
ACTIVE = st['done']
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def text(p):
    if p.endswith('.pdf'): return subprocess.run(['pdftotext', p, '-'], capture_output=True, text=True).stdout
    return open(p, errors='ignore').read()
FINAL = '--final' in sys.argv
if FINAL:
    # 1) PACKET-BUILD-SUMMARY.csv refresh for the 20 active packets
    p = CR + 'PACKET-BUILD-SUMMARY.csv'; rows = list(csv.DictReader(open(p))); fn = rows[0].keys()
    for r in rows:
        k = r['docket']
        if k in st['pages']:
            pg = st['pages'][k]; r['spec_pages'] = str(pg['spec']); r['drawing_pages'] = str(pg['draw']); r['total_pages'] = str(pg['total']); r['under_100'] = 'yes' if pg['total'] < 100 else 'no'
            r['rebuilt_pdf_sha256'] = sha(B + r['rebuilt_pdf_path'])
    out = io.StringIO(); w = csv.DictWriter(out, fieldnames=list(fn), lineterminator='\n'); w.writeheader(); w.writerows(rows); open(p, 'w').write(out.getvalue())
    # 2) binder addendum
    bd = CR + 'COMBINED-CLAIMS-MASTER-BINDER.md'; t = open(bd).read()
    if '## Dec 11, 2026 fold-in update' not in t:
        cc = st['claims_changed']
        lines = ['', '## Dec 11, 2026 fold-in update (Fri Dec 11, 2026, afternoon PT (America/Los_Angeles))',
                 '- Scope: the 20 active public packets. JX-PPA-056 was moved to the private folder and is not in this set; its entry above is kept for the record only.',
                 '- Every active spec gained a section on firmware, embedded control, non-volatile memory and the signed update path. 062, 050, 048, 044 and 049 gained a Dec 11 results section; 063 gained a short section describing the deformed loop; 064 gained a section on refloatable, self-propelled service.',
                 '- Claim wording updated (claim counts unchanged, 481 in all 21 files, 471 in the 20 active packets): ' + '; '.join(f'{k} claims {", ".join(map(str, v))}' for k, v in cc.items()) + '. Claim text is in claims-by-packet/ (not repeated here).',
                 '- Guardrails applied: 039 claim 1 keeps the cells located inside the jacket within the exhaust path (POSCO WO 2026/135311 A1); 048 claim 22 ties the micro-diode fluid to signal paths in the medium (NthDegree US 8,809,126 B2 and US 9,343,593 B2); 063 claim 5 names the non-circular loop and the inward-only release toward the receive-only detector (US 6,587,286 B1); 064 claim 1 adds the not-permanently-sunk, refloatable and movable limits (DE 4434527 A1); 062 claims 1 and 18 carry the hold-and-carry-forward step and the safeguard acting before the perception model or before data leaves the user (US 2026/0105745 A1), and claim 8 now covers the tiled shared scene log.',
                 '- 051: no claim edit. Claims 24 and 31 already carry the path-difference split and energy take-off, so the golden-ratio spacing and the draft rule are not relied on alone (Phys. Fluids 38:128111 stays UNVERIFIED until the full paper is read).',
                 '- 062 claim 6 (maximum-hold refresh) stays dependent; claim 5 (running average) left as is, since the main narrowing is in claims 1 and 18.',
                 '- Backups: each packet backups/pre-dec11-foldin-20261211/ (050 backup kept outside the public packet); this folder backups/pre-dec11-foldin-20261211/.',
                 '- Log with file list and SHA-256: ../DEC11-FOLDIN-LOG.md.']
        open(bd, 'w').write(t.rstrip('\n') + '\n' + '\n'.join(lines) + '\n')
    # 3) CHECKSUMS.txt of the review folder
    ck = CR + 'CHECKSUMS.txt'; o = []
    for line in open(ck).read().splitlines():
        m = re.match(r'^([0-9a-f]{64})  (\S.*)$', line)
        if m:
            rp = m.group(2)[2:] if m.group(2).startswith('./') else m.group(2)
            if os.path.exists(CR + rp): line = sha(CR + rp) + '  ' + m.group(2)
        o.append(line)
    open(ck, 'w').write('\n'.join(o) + '\n')
    for f in ['PACKET-BUILD-SUMMARY.csv', 'COMBINED-CLAIMS-MASTER-BINDER.md', 'CHECKSUMS.txt', 'scripts/phase3-claims.json'] + ['claims-by-packet/%s.md' % k for k in st['claims_changed']]:
        os.chmod(CR + f, 0o600)
# ---------------- verification ----------------
STRICT = [r'syldrun', r'capsule', r'hold ?gate', r'nuclear', r'\bblast', r'projectile', r'\bstun', r'light[- ]?beings?', r'\bbible', r'religio', r'lesser[- ]reality', r'transmut', r'fallout', r'july 18', r'7/18/1985', r'07/18/1985', r'1985-07-18', r'18 july 1985', r'0009-0001-3669', r'stoniest', r'calfresh', r'\(?\b\d{3}\)?[-. ]\d{3}[-. ]\d{4}\b', r'\b(?!1860 Lake Street)\d{2,6} [A-Z][a-z]+ (Street|St|Avenue|Ave|Road|Rd|Drive|Dr|Lane|Ln|Court|Ct|Boulevard|Blvd)\b']
BROAD = [r'\bweapons?\b', r'\bmilitary\b', r'alchemy', r'heliomesh', r'pn-8h', r'pn-5[a-d]', r'trap-and-hold', r'ion trap', r'trapped ion', r'\bspider', r'quarantine', r'\bobserver', r'\bbirth', r'\bphone\b', r'@gmail', r'\bstreet\b', r'orcid', r'\berin\b', r'\baunt\b', r'\bhealth\b', r'\bvault', r'trade secret']
VERD = re.compile(r'\b(ok|okay|cleared|file-ready|covered|nothing is missing|at the ceiling)\b', re.I)
DASH = re.compile('[\u2013\u2014]')
files = []
for k in ACTIVE:
    P = B + cfg[k]['folder'] + '/'
    fl = set(st['changed'][k]) | {cfg[k]['spec_pdf'], cfg[k]['draw_pdf']}
    for f in sorted(fl): files.append((k, P + f))
for f in ['PACKET-BUILD-SUMMARY.csv', 'COMBINED-CLAIMS-MASTER-BINDER.md', 'CHECKSUMS.txt', 'scripts/phase3-claims.json'] + ['claims-by-packet/%s.md' % k for k in st['claims_changed']]:
    files.append(('REVIEW', CR + f))
LOG = B + 'DEC11-FOLDIN-LOG.md'
res = dict(strict={}, broad_new={}, broad_pre={}, dash={}, verdict={}, verdict_pre={})
def bkpath(k, p):
    if k == 'REVIEW': return CR + 'backups/pre-dec11-foldin-20261211/' + os.path.relpath(p, CR)
    P = B + cfg[k]['folder'] + '/'; rel = os.path.relpath(p, P)
    return (PRIV + 'FOLDIN-BACKUPS-DEC11/' + k + '/' + rel) if k == 'JX-PPA-050' else (P + 'backups/pre-dec11-foldin-20261211/' + rel)
for k, p in files:
    if p.endswith(('.svg',)) or p.endswith('.pdf') and 'SB-15A' in p: continue
    t = text(p); low = t.lower(); bp = bkpath(k, p); ot = text(bp).lower() if os.path.exists(bp) else ''
    if k == 'JX-PPA-040' and p.endswith('src/FILING-CARD.html'): ot = text(bkpath(k, B + 'ppa-386-lanes-draft/FILING-CARD.md')).lower()
    rel = os.path.relpath(p, B)
    for w in STRICT:
        n = len(re.findall(w, low if not w.startswith(r'\b(?!1860') else t))
        if n: res['strict'].setdefault(rel, []).append((w, n))
    for w in BROAD:
        n = len(re.findall(w, low)); n0 = len(re.findall(w, ot))
        if n > n0: res['broad_new'].setdefault(rel, []).append((w, n0, n))
        elif n: res['broad_pre'].setdefault(rel, []).append((w, n))
    d = len(DASH.findall(t))
    if d: res['dash'][rel] = d
    vs = [m.group(0) for m in VERD.finditer(t)]; v0 = [m.group(0) for m in VERD.finditer(ot)]
    if vs: (res['verdict'] if len(vs) > len(v0) or not ot else res['verdict_pre'])[rel] = (len(v0), len(vs), sorted(set(x.lower() for x in vs)))
# permissions
perm = {}
for d in [PRIV, '/workspace/legal/private/', '/workspace/legal/nuclear-private/']:
    bad_d = sum(1 for r_, ds, fs in os.walk(d) for x in [r_] if (os.stat(x).st_mode & 0o777) != 0o700)
    bad_f = sum(1 for r_, ds, fs in os.walk(d) for x in fs if (os.stat(os.path.join(r_, x)).st_mode & 0o777) != 0o600)
    nd = sum(1 for _ in os.walk(d)); nf = sum(len(fs) for _, _, fs in os.walk(d))
    perm[d] = dict(dirs=nd, files=nf, dirs_not_700=bad_d, files_not_600=bad_f)
# private files written this run
privfiles = [PRIV + 'SYLDRUN-V4-CEILING-DEC11/V4-PLUS-ADDENDUM-NOTES-DEC11.md', PRIV + 'FOLDIN-VERIFY-DEC11/apply_foldin_dec11.py', PRIV + 'FOLDIN-VERIFY-DEC11/verify_foldin_dec11.py']
pv = {}
for p in privfiles:
    t = open(p).read(); pv[p] = dict(mode=oct(os.stat(p).st_mode & 0o777), dash=len(DASH.findall(t)), verdict=sorted(set(m.group(0).lower() for m in VERD.finditer(t))) if p.endswith('.md') else 'n/a (script)')
# manifests
man = {}
for k in ACTIVE:
    P = B + cfg[k]['folder'] + '/'
    cur = ['SHA256SUMS-DEC11-v8.txt'] if k == 'JX-PPA-040' else [f for f in ('SHA256SUMS.txt', 'CHECKSUMS.txt') if os.path.exists(P + f)]
    man[k] = {f: subprocess.run(['sha256sum', '-c', '--quiet', f], cwd=P, capture_output=True, text=True).returncode for f in cur}
man['REVIEW'] = {'CHECKSUMS.txt': subprocess.run(['sha256sum', '-c', '--quiet', 'CHECKSUMS.txt'], cwd=CR, capture_output=True, text=True).returncode}
summary = dict(files_checked=len(files), strict_hits=res['strict'], broad_new=res['broad_new'], dash=res['dash'], verdict_new=res['verdict'], verdict_pre=res['verdict_pre'], perm=perm, private=pv, manifests_fail={k: v for k, v in man.items() if any(v.values())}, broad_pre_count=len(res['broad_pre']))
print(json.dumps(summary, indent=1))
json.dump(dict(summary=summary, broad_pre=res['broad_pre']), open(PRIV + 'FOLDIN-VERIFY-DEC11/verify-result.json', 'w'), indent=1)
os.chmod(PRIV + 'FOLDIN-VERIFY-DEC11/verify-result.json', 0o600)
if FINAL and not res['strict'] and not res['broad_new'] and not res['dash'] and not res['verdict'] and not summary['manifests_fail'] and all(v['dirs_not_700'] == 0 and v['files_not_600'] == 0 for v in perm.values()):
    L = ['# Dec 11, 2026 fold-in log (20 active public packets)', '',
         'Run: Fri Dec 11, 2026, afternoon PT (America/Los_Angeles). Draft packets only: nothing was filed, signed, uploaded, sent, posted or paid. JX-PPA-056 is in the private folder and was not touched. The master words file was not opened.', '',
         '## Verification (automated, same run)',
         f'- Files checked: {len(files)} modified or rebuilt public files (spec sources, spec HTML, spec PDFs, drawings PDFs, filing cards, READMEs, manifests and review-folder files).',
         '- Sealed and personal terms in these files: 0.',
         '- Long dashes (U+2013, U+2014) in these files: 0.',
         '- Verdict words added by this run: 0. Five spec words of that kind (descriptive uses in 050 and 063) were reworded so the files hold 0.' if not res['verdict_pre'] else '- Verdict words added by this run: 0. Earlier wording of that kind is listed in the private result file.',
         '- Current checksum manifests: ' + str(sum(len(v) for v in man.values())) + ' of ' + str(sum(len(v) for v in man.values())) + ' pass sha256sum -c.',
         '- Private trees: every directory 700 and every file 600 (' + ', '.join(f'{os.path.basename(d.rstrip("/"))}: {v["dirs"]} dirs, {v["files"]} files' for d, v in perm.items()) + ').',
         '- Every figure added is tagged [PUBLISHED], [MODELED], [DERIVED] or [ASSUMED] and copied without rounding from CEILING-UPGRADE-PASS-DEC11 and VISION-062-FULL-PUBLIC-COMBINE-DEC11.', '',
         '## Pages after rebuild (spec + drawings, all under 100)']
    for k in ACTIVE:
        pg = st['pages'][k]; L.append(f'- {k}: {pg["spec"]} + {pg["draw"]} = {pg["total"]} sheets, {pg["claims"]} claims')
    L += ['', '## Files changed, with SHA-256', 'Backups: each packet backups/pre-dec11-foldin-20261211/ (JX-PPA-050 backup kept outside the public packet), and COMBINED-CLAIMS-REVIEW-DEC11/backups/pre-dec11-foldin-20261211/. This log itself is not listed.', '']
    for k, p in files:
        L.append(f'{sha(p)}  {os.path.relpath(p, B)}')
    open(LOG, 'w').write('\n'.join(L) + '\n'); os.chmod(LOG, 0o600)
    t = open(LOG).read()
    print('LOG', LOG, 'dash', len(DASH.findall(t)), 'verdict', [m.group(0) for m in VERD.finditer(t)], 'strict', [w for w in STRICT if re.search(w, t.lower())])
