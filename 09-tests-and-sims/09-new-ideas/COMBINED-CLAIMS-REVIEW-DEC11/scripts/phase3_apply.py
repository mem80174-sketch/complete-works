#!/usr/bin/env python3
# Phase 3 (Dec 11, 2026): replace section 7 claims in 21 packets, back up first, rebuild spec PDFs with each packet's own pipeline.
import sys, os, json, re, shutil, hashlib, subprocess
B = '/workspace/legal/09-new-ideas/'
cfg = json.load(open(B + 'COMBINED-CLAIMS-REVIEW-DEC11/scripts/phase3-claims.json'))
only = sys.argv[1:] or list(cfg)
BK = 'backups/pre-phase3-claims-20261211'
res = {}
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
for d in only:
    c = cfg[d]; P = B + c['folder'] + '/'
    md = B + c['spec_md']; md_rel = os.path.relpath(md, P)
    html_rel = 'src/' + c['spec_pdf'][:-4] + '.html'
    files = [md_rel, html_rel, c['spec_pdf']] + [f for f in ('SHA256SUMS.txt', 'CHECKSUMS.txt') if os.path.exists(P + f)]
    bk = P + BK + '/'
    if not os.path.exists(bk):
        for f in files:
            if os.path.exists(P + f):
                os.makedirs(os.path.dirname(bk + f), exist_ok=True); shutil.copy2(P + f, bk + f)
        os.chmod(P + 'backups', 0o700)
        for root, ds, fs in os.walk(bk):
            os.chmod(root, 0o700)
            for x in fs: os.chmod(os.path.join(root, x), 0o600)
    src = open(md).read()   # body outside section 7 is kept as is; section 7 is replaced
    a = src.index('## 7. CLAIMS'); b = src.index('## 8. ABSTRACT')
    cl = '## 7. CLAIMS\nWhat is claimed is:\n\n' + '\n\n'.join('%d. %s' % (i + 1, t) for i, t in enumerate(c['claims'])) + '\n\n'
    new = src[:a] + cl + src[b:]
    # JX-PPA-049: a one-time wording swap of the sealed housing word to 'rounded-end' (4 spec lines) was applied in the Dec 11 run; the backup keeps the original.
    open(md, 'w').write(new)
    if c['lib'] == 'gap':
        sys.path.insert(0, P + 'src'); import importlib; gc = importlib.import_module('gap_common'); importlib.reload(gc)
        n_spec = gc.md_pdf(md, P + c['spec_pdf'], d + ' specification'); pages = gc.pages; sys.path.pop(0)
    else:
        sys.path.insert(0, B + 'released-four-dec10'); import build_common as bc
        bc.md_html(new, d + ' specification', P + html_rel); bc.pdf(P + html_rel, P + c['spec_pdf']); n_spec = bc.pages(P + c['spec_pdf']); pages = bc.pages
    n_draw = pages(P + c['draw_pdf'])
    for f in ('SHA256SUMS.txt', 'CHECKSUMS.txt'):
        if not os.path.exists(P + f): continue
        out = []
        for line in open(P + f).read().splitlines():
            m = re.match(r'^([0-9a-f]{64})  (\S.*)$', line)
            if m:
                path = m.group(2); rp = path[2:] if path.startswith('./') else path
                if rp in (md_rel, html_rel, c['spec_pdf']) and os.path.exists(P + rp):
                    line = sha(P + rp) + '  ' + path
            out.append(line)
        open(P + f, 'w').write('\n'.join(out) + '\n')
    ck = {}
    for f in ('SHA256SUMS.txt', 'CHECKSUMS.txt'):
        if os.path.exists(P + f):
            r = subprocess.run(['sha256sum', '-c', '--quiet', f], cwd=P, capture_output=True, text=True); ck[f] = [r.returncode, (r.stdout + r.stderr)[-300:]]
    for x in (md, P + html_rel, P + c['spec_pdf']): os.chmod(x, 0o600)
    txt = subprocess.run(['pdftotext', P + c['spec_pdf'], '-'], capture_output=True, text=True).stdout
    res[d] = dict(spec_pages=n_spec, draw_pages=n_draw, total=n_spec + n_draw, spec_pdf=c['folder'] + '/' + c['spec_pdf'], sha=sha(P + c['spec_pdf']), backup=c['folder'] + '/' + BK, pdf_text_len=len(txt), checks=ck)
    print(d, json.dumps(res[d]), flush=True)
old = json.load(open(B + 'COMBINED-CLAIMS-REVIEW-DEC11/scripts/build-results.json')) if os.path.exists(B + 'COMBINED-CLAIMS-REVIEW-DEC11/scripts/build-results.json') else {}
old.update(res); json.dump(old, open(B + 'COMBINED-CLAIMS-REVIEW-DEC11/scripts/build-results.json', 'w'), indent=1)
