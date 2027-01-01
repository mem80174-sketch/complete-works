p='FULL-AUDIT-MYSTERIUM-BUNDLE-001.md'
s=open(p).read()
old='- Unified 200-numeral index: remains a three-column index. Each Part has its own complete five-column Bill of Parts table, which meets checklist item 10d. Expanding the index to six columns was tested and would add 12 specification pages (52 to 64) by repeating the same data, so it was not kept.'
assert s.count(old)==1
new='- Unified 200-numeral list: at that time it remained a three-column index (Reference Numeral | Part | Element), and a six-column expansion had been tested and not kept because it added 12 specification pages (52 to 64). Correction (December 18, 2026, morning PT): project asked for five columns (, ). The unified list now has the five Bill of Parts columns; see the section "Fixes and full audit rerun after project\'s morning messages" at the end of this report.'
s=s.replace(old,new)
s=s.rstrip('\n')+'\n'
s+=open('/workspace/-work/audit-append.md').read()
open(p,'w').write(s)
print('appended')
