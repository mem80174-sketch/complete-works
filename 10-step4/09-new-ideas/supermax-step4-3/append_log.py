import shutil,datetime,sys,os
P='repo-path/legal/WORDS-MASTER.txt'
NB=open('repo-path/legal/09-new-ideas/notebook-pages-/NOTEBOOK-TRANSCRIPT-.md').read
def page(a,b):
    s=NB.index(a); e=NB.index(b) if b else len(NB); return NB[s:e].strip
pA=page('## Page A','## Page B').replace('## Page A','Page A:')
pB=page('## Page B','## Page C').replace('## Page B','Page B:')
pC=page('## Page C','## Page D').replace('## Page C','Page C:')
pD=page('## Page D','## Page E').replace('## Page D','Page D:')
pE=page('## Page E','## Sealing notes').replace('## Page E','Page E:')
# sealed lines replaced by pointer in the open master; verbatim kept in the sealed file
ANTI='- Antimatter if using vacuums for other things like bits as an example maybe we could trap some to use in things like shrinking and shaping'
STE='- Also could maybe use all this plus my other stuff to make objects invisible plus use my stuff to make heat signatures vanish so true stealth can be used, maybe'
assert ANTI in pB and STE in pC
pB=pB.replace(ANTI,'- [SEALED LINE S-A (antimatter trap), named only; verbatim in 09-new-ideas/supermax-step4-/sealed/SENSITIVE-TRACK--SEALED.md]')
pC=pC.replace(STE,'- [SEALED LINE S-B (invisibility + heat-signature stealth), named only; verbatim in 09-new-ideas/supermax-step4-/sealed/SENSITIVE-TRACK--SEALED.md]')
pC=pC.replace('as an example. Also try polar','(continues sealed line S-A) as an example. Also try polar',1) if pC.startswith('Page C:\nas an example') else pC
E=[
('',', Tue Nov 24 2026 (relay note, VERBATIM PENDING; the exact text not on this executor): the owner sent a public news post (@SciNatureNews, Russian plasma engine prototype claim, Mars ~30 days). PUBLIC reference, not the; propulsion lane stays SEALED (see ref-item14-run/sealed/PROPULSION-LANE-REFERENCES.md).  relates to the same reference.'),
('',', Wed Nov 25 2026 (relay note, VERBATIM PENDING; the exact text not on this executor): the questions about the Syldrun CUDA translator, the improved version — SEALED TRADE SECRET, named only.'),
('',', Wed Nov 25 2026 (relay note, VERBATIM PENDING; the exact text not on this executor): idea to use a high-security contract fab (the owner cited Elon\'s chip fab) only for the secret making methods — SEALED strategy note, named only, lawyer flag (ref-item14-run/sealed/MANUFACTURING-STRATEGY-SEALED.md).'),
('',', Wed Nov 25 2026 (relay note, VERBATIM PENDING; the exact text not on this executor): public benchmark the owner sent (@Lethain, ~150 production PRs/week with an AI agent harness — PUBLIC, not the) and the autonomous-throughput demo milestone (11-go-to-market/PROOF-MILESTONES.md).'),
('',', Thu Nov 26 2026 (relayed verbatim): ""\n(Screenshots/links sent with – are PUBLIC references, not the words: agentic design patterns, Project-tooling Bot harness article, second-brain guide, Lauren Tan pstack bug-reproduction skills, DOE microreactor / GovNuclear, energy-conversion screenshots, Fibonacci circles, braille typewriter, folding cube, stem cells, NEOM, Buehler materials, quantum gravity and Lean RH proof claims, plus X posts fetched on Nov 26.)'),
('',',  (relayed verbatim, the handwritten notebook pages, best reading of the handwriting; sealed lines replaced by pointers):\n'+'\n'.join([pA,pB,pC,pD,pE])),
('',',  (relayed verbatim): "?\n2nd,  💛"'),
]
txt=open(P).read
for tid,entry in E:
    if ('\n'+tid+',') in txt: print('skip (already logged)',tid); continue
    ts=datetime.datetime.now.strftime('%Y%m%d-%H%M%S')
    b=f'{P}.bak-{ts}-pre-{tid}'; shutil.copy2(P,b); os.chmod(b,0o600)
    with open(P,'a') as f: f.write('\n'+entry+'\n')
    txt=open(P).read; print('appended',tid,'backup',os.path.basename(b))
