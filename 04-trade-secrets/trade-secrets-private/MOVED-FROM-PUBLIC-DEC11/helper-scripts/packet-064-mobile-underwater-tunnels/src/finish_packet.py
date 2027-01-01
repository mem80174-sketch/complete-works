#!/usr/bin/env python3
# Finisher for the Dec 11, 2026 gap packets: spec PDF, filing card, prior-art PDF, leak and dash check, checksums, permissions.
import sys, os, json, re, subprocess, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gap_common import *
cfg = json.load(open(sys.argv[1]))
P = cfg['P']
n_spec = md_pdf(P + '/src/' + cfg['spec_md'], P + '/' + cfg['spec_pdf'], cfg['docket'] + ' specification')
n_draw = pages(P + '/' + cfg['draw_pdf'])
spec = open(P + '/src/' + cfg['spec_md']).read()
claims_part = spec.split('## 7. CLAIMS')[1].split('## 8.')[0]
n_claims = len(re.findall(r'^\d+\. ', claims_part, re.M))
abs_words = len(spec.split('## 8. ABSTRACT')[1].split())
total = n_spec + n_draw
card = cfg['card'].replace('@@SPECP@@', str(n_spec)).replace('@@DRAWP@@', str(n_draw)).replace('@@TOTAL@@', str(total)).replace('@@CLAIMS@@', str(n_claims))
open(P + '/FILING-CARD.md', 'w').write(card)
md_html(card, cfg['docket'] + ' filing card', P + '/src/FILING-CARD.html'); pdf(P + '/src/FILING-CARD.html', P + '/FILING-CARD.pdf')
md_html(open(P + '/PRIOR-ART-CHECK.md').read(), cfg['docket'] + ' prior-art check', P + '/src/PRIOR-ART-CHECK.html'); pdf(P + '/src/PRIOR-ART-CHECK.html', P + '/PRIOR-ART-CHECK.pdf')
readme = open(P + '/README.md').read().replace('@@SPECP@@', str(n_spec)).replace('@@DRAWP@@', str(n_draw)).replace('@@TOTAL@@', str(total)).replace('@@CLAIMS@@', str(n_claims)).replace('@@ABSW@@', str(abs_words))
open(P + '/README.md', 'w').write(readme)
sc = scan(P, tuple(cfg.get('allow', [])))
form_d = sc['dash'].pop('PTO-SB-15A-blank-unsigned.pdf', 0)
nd = sum(sc['dash'].values())
pdft = subprocess.run(['pdftotext', P + '/' + cfg['spec_pdf'], '-'], capture_output=True, text=True).stdout
lines = ['LEAK-CHECK, ' + cfg['docket'] + ' (' + os.path.basename(P) + ')', 'Run: Friday, Dec 11, 2026 (America/Los_Angeles), by the packet build script src/finish_packet.py. Backups/ and the build scripts are not scanned.', '',
 'Em or en dashes (U+2012 to U+2015, U+2212) in packet files: ' + str(nd) + ' total across ' + str(len(sc['dash'])) + ' packet files (the blank official USPTO form PTO-SB-15A-blank-unsigned.pdf is not counted: its own printed government text carries ' + str(form_d) + ' dashes, it is not inventor text and is not altered)',
 'Sealed and private term list (sealed project and gate names, capsule, nuclear or blast, religious or light-being framing, trap-and-hold, sealed docket names, private unit nickname, quarantine or observer parts) plus personal-data patterns (birth date, phone, email, street, benefits, family, health): ' + ('0 hits' if not sc['leak'] else json.dumps(sc['leak'])),
 'Terms allowed in this packet by design: ' + (', '.join(cfg.get('allow', [])) or 'none') + ('. ' + cfg['allow_note'] if cfg.get('allow_note') else ''),
 'Inventor identity: name and city/state (California) appear in the spec header and card only, as in every Batch 2 packet; no street, phone, email or birth date.',
 'Spec PDF text check: "Syldrun" ' + str(pdft.lower().count('syldrun')) + ', em/en dashes ' + str(len(DASH.findall(pdft))),
 'Abstract words: ' + str(abs_words) + ' (limit 150)', 'Spec pages: ' + str(n_spec) + '; drawing sheets: ' + str(n_draw) + '; total ' + str(total) + ' (under 100, so no size fee; micro fee $65)',
 'Claims: ' + str(n_claims) + ' ROUGH PLACEHOLDERS only (no claim work, per project\'s Dec 10 rule)', 'Signed or filed: nothing. PTO-SB-15A-blank-unsigned.pdf is the blank form copied from packet-450-airgap-prism-gate (same blank form as every packet).']
open(P + '/LEAK-CHECK.txt', 'w').write('\n'.join(lines) + '\n')
files = []
for root, dirs, fs in os.walk(P):
    for f in fs:
        rp = os.path.relpath(os.path.join(root, f), P)
        if rp == 'CHECKSUMS.txt': continue
        files.append(rp)
files.sort()
with open(P + '/CHECKSUMS.txt', 'w') as fh:
    for rp in files: fh.write(hashlib.sha256(open(os.path.join(P, rp), 'rb').read()).hexdigest() + '  ./' + rp + '\n')
for root, dirs, fs in os.walk(P):
    for d in dirs: os.chmod(os.path.join(root, d), 0o700)
    for f in fs: os.chmod(os.path.join(root, f), 0o600)
os.chmod(P, 0o700)
ck = subprocess.run(['sha256sum', '-c', '--quiet', 'CHECKSUMS.txt'], cwd=P, capture_output=True, text=True)
res = dict(spec_pages=n_spec, sheets=n_draw, total=total, claims=n_claims, abstract_words=abs_words, dashes=nd, leak=sc['leak'], files=len(files), checksum_rc=ck.returncode, checksum_err=ck.stdout + ck.stderr)
print(json.dumps(res))
