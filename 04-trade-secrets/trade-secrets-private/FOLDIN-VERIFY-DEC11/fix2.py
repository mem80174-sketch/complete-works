import sys, os, re, json, hashlib, subprocess
B = '/workspace/legal/09-new-ideas/'
sys.path.insert(0, B + 'released-four-dec10'); import build_common as bc
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def edit(p, reps):
    t = open(p).read(); t0 = t
    for a, b in reps: t = t.replace(a, b)
    if t != t0: open(p, 'w').write(t); os.chmod(p, 0o600)
    return t != t0, t
A = B + 'ppa-386-lanes-draft/'
r1 = [('trade-secret and nuclear roots', 'trade-secret and other private roots')]
ch, card = edit(A + 'FILING-CARD.md', r1); print('040 card', ch)
if ch: bc.md_html(card, 'JX-PPA-040 filing card', A + 'src/FILING-CARD.html'); bc.pdf(A + 'src/FILING-CARD.html', A + 'FILING-CARD.pdf')
print('040 readme', edit(A + 'README.md', r1)[0])
D = B + 'packet-B2-earth-sheltered-data-center/'
r2 = [('Covers the water-covered placement', 'Reads on the under-water placement'), ("050's water-covered version", "050's under-water version"), ('water-covered', 'under-water'),
      ('soil-covered portions of storm shelters', 'soil cover over storm shelters'), ('up.codes/s/soil-covered-portions-of-storm-shelters', 'up.codes (ICC 500 section 305.2.2)')]
ch, pa = edit(D + 'PRIOR-ART-CHECK.md', r2); print('050 pa', ch)
if ch: bc.md_html(pa, 'JX-PPA-050 prior-art check', D + 'src/PRIOR-ART-CHECK.html'); bc.pdf(D + 'src/PRIOR-ART-CHECK.html', D + 'PRIOR-ART-CHECK.pdf')
print('050 readme', edit(D + 'README.md', r2)[0]); print('050 runs', edit(D + 'RUNS-DEC10-B2.md', r2)[0])
C = B + 'COMBINED-CLAIMS-REVIEW-DEC11/COMBINED-CLAIMS-MASTER-BINDER.md'
t = open(C).read()
for l in t.split('\n'):
    if 'fallout' in l.lower(): print('BINDER LINE:', l[:900])
