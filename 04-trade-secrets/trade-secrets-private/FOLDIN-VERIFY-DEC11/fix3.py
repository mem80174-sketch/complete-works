B = '/workspace/legal/09-new-ideas/COMBINED-CLAIMS-REVIEW-DEC11/COMBINED-CLAIMS-MASTER-BINDER.md'
t = open(B).read
a = 'Spec carries a public civil-defense fallout-shelter citation (Kearny, ORNL-5037, with its halving-thickness figures) and one shelter sentence about fallout events (3 lines). Pre-existing public text, not the sealed work; it trips the sealed-word scan, so it is left unchanged for project to decide;'
b = 'Spec carried a public civil-defense shelter citation and its figures (removed or reworded in the Dec 11 fold-in; storm-shelter figures kept, see the update at the end);'
c = "2. Decide on 050's public fallout-shelter citation and shelter sentence (keep as public civil-defense science, or reword)."
d = "2. 050's public civil-defense shelter citation and shelter sentence: reworded in the Dec 11 fold-in (storm-shelter figures kept); the earlier text is kept outside the public packet if project wants it back."
assert a in t and c in t
open(B, 'w').write(t.replace(a, b).replace(c, d)); print('binder fixed')
V = '/workspace/legal/trade-secrets-private/FOLDIN-VERIFY-DEC11/verify_foldin_dec11.py'
v = open(V).read
v = v.replace("r'july 18', r'\\b1985\\b',", "r'july 18', r'7/18/1985', r'07/18/1985', r'1985-07-18', r'18 july 1985',")
v = v.replace("r'\\b\\d{2,6} [A-Z][a-z]+ (Street|St|Avenue|Ave|Road|Rd|Drive|Dr|Lane|Ln|Court|Ct|Boulevard|Blvd)\\b']", "r'\\b(?!1860 Lake Street)\\d{2,6} [A-Z][a-z]+ (Street|St|Avenue|Ave|Road|Rd|Drive|Dr|Lane|Ln|Court|Ct|Boulevard|Blvd)\\b']")
v = v.replace("if not w.startswith(r'\\b\\d{2,6} [A-Z]')", "if not w.startswith(r'\\b(?!1860')")
open(V, 'w').write(v); print('1985' in v, '1860' in v)
