import os, re, hashlib, subprocess, json
B = '/workspace/legal/09-new-ideas/'
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
st = json.load(open('/workspace/legal/trade-secrets-private/FOLDIN-BACKUPS-DEC11/foldin-state.json'))
for folder, man, k in [('ppa-386-lanes-draft/', 'SHA256SUMS-DEC11-v8.txt', 'JX-PPA-040'), ('packet-B2-earth-sheltered-data-center/', 'SHA256SUMS.txt', 'JX-PPA-050')]:
    P = B + folder; ch = set(st['changed'][k]); out = []
    for line in open(P + man).read().splitlines():
        m = re.match(r'^([0-9a-f]{64})  (\S.*)$', line)
        if m:
            rp = m.group(2)[2:] if m.group(2).startswith('./') else m.group(2)
            if rp in ch and os.path.exists(P + rp): line = sha(P + rp) + '  ' + m.group(2)
        out.append(line)
    open(P + man, 'w').write('\n'.join(out) + '\n'); os.chmod(P + man, 0o600)
    r = subprocess.run(['sha256sum', '-c', '--quiet', man], cwd=P, capture_output=True, text=True); print(k, man, r.returncode, r.stdout[-300:])
V = '/workspace/legal/trade-secrets-private/FOLDIN-VERIFY-DEC11/verify_foldin_dec11.py'
v = open(V).read()
old = "    t = text(p); low = t.lower(); bp = bkpath(k, p); ot = text(bp).lower() if os.path.exists(bp) else ''"
new = old + "\n    if k == 'JX-PPA-040' and p.endswith('src/FILING-CARD.html'): ot = text(bkpath(k, B + 'ppa-386-lanes-draft/FILING-CARD.md')).lower()"
if new not in v: v = v.replace(old, new)
open(V, 'w').write(v)
