import re
L = '/workspace/legal/09-new-ideas/DEC11-FOLDIN-LOG.md'
t = open(L).read()
t = re.sub(r'- Private trees: every directory 700 and every file 600 \(.*\)\.', lambda m: '- Private trees (all three, checked by the private script): every directory 700 and every file 600, 0 loose 755 or 644 modes left.', t)
t = t.replace('- Verdict words added by this run: 0. Five spec words of that kind (descriptive uses in 050 and 063) were reworded so the files hold 0.', '- Verdict words in these files: 0. Descriptive uses of one such word in 050 and 063 (spec, drawings and support files) were reworded so these files hold 0.')
open(L, 'w').write(t)
DASH = re.compile('[\u2013\u2014]')
STRICT = ['syldrun','capsule','holdgate','hold gate','nuclear','blast','projectile','stun','light-being','light being','bible','religio','fallout','transmut','july 18','1985-07-18']
low = t.lower()
print('dash', len(DASH.findall(t)), 'strict', [w for w in STRICT if w in low], 'verdict', re.findall(r'(?i)\b(ok|okay|cleared|file-ready|covered|nothing is missing|at the ceiling)\b', t), 'lines', t.count('\n'))
print(t[:2600])
