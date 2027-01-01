import hashlib
P='packets/'
h=lambda f: hashlib.sha256(open(P+f,'rb').read()).hexdigest()
g='01-REVIEW-PACKETS-AND-REMOVAL-GUIDE.md'
s=open(g).read()
s=s.replace('8373c07e2fe0232290340a70d38d7a0d64e468c98c60388e2eb9bca88c1a440a  packets/B7-MYSTERIUM-NUC-001/01', h('B7-MYSTERIUM-NUC-001/01-MYSTERIUM-NUC-001-SPECIFICATION.pdf')+'  packets/B7-MYSTERIUM-NUC-001/01')
s=s.replace('dad3a8f969e756cc248387548ad72614554d40b2509f065ed85abb94e468a47f  packets/B7-MYSTERIUM-NUC-001/02', h('B7-MYSTERIUM-NUC-001/02-MYSTERIUM-NUC-001-DRAWINGS.pdf')+'  packets/B7-MYSTERIUM-NUC-001/02')
s=s.replace('18069d21ac1911e7d6ecb709d929c8c59f24484357ae77947c73489205b3ed36  packets/B10', h('B10-MYSTERIUM-STEALTH-001/01-MYSTERIUM-STEALTH-001-SPECIFICATION.pdf')+'  packets/B10')
lines=s.split('\n')
note='Modular-interface insulation pass:  (America/Los_Angeles), per project (,  "Please"). B10 specification: added paragraphs [0003A], [0006A], and [0014A] stating that separate civilian see-through frames, transparent structural housings, display and projection panels, crystal optics, and ambient optical systems are referenced strictly at a standardized modular optical and panel interface port used by 5110, 5112, and 5114 (B10 drawings unchanged). B7 specification and drawings: all separate civilian family names, docket numbers, and internal codes replaced with generic engineering descriptions and standardized modular interface ports (modular external cooling interface port, modular safety-interlock and control interface port, modular flight-canister transfer interface port); new paragraph [0001A] states the modular-interface insulation. Page counts unchanged (B7 5p spec + 3p drawings = 8 sheets; B10 4p spec + 3p drawings = 7 sheets). Pre-change copies are kept in insulation-work/backup-before-insulation/. Nothing signed, paid, or uploaded to the USPTO.'
if 'Modular-interface insulation pass' not in s:
    lines.insert(5, note)
open(g,'w').write('\n'.join(lines))
v='/workspace/legal/TRADE-SECRETS-VAULT-PRIVATE/00-TRADE-SECRET-VS-PATENT-INDEX.md'
t=open(v).read()
old='External civilian cooling insulated via modular interface port; 35 USC 181 / ITAR / EAR counsel review note in checklist.\n- B11'
if old in t:
    t=t.replace(old,'External civilian cooling, and separate civilian see-through frames, transparent housings, display/projection panels, crystal optics, and ambient optical systems, are insulated via standardized modular interface ports (tightened Dec 20, 2026, /); 35 USC 181 / ITAR / EAR counsel review note in checklist.\n- B11')
old2='- B7-MYSTERIUM-NUC-001 is conceptual civilian nuclear energy only.\n'
if old2 in t and 'B7-MYSTERIUM-NUC-001 (8 sheets' not in t:
    t=t.replace(old2, old2+'- B7-MYSTERIUM-NUC-001 (8 sheets: 5p spec + 3p drawings): separate civilian cooling, safety-control, and launch/propulsion transfer systems are referenced strictly at standardized modular interface ports; no separate civilian family names, docket numbers, or internal codes remain in its specification or drawings (tightened Dec 20, 2026, /).\n')
open(v,'w').write(t)
print('ok')
