import re
T="SYSTEMS AND METHODS FOR MARKING, ONE-WAY CONTAINMENT, SEALED-BUBBLE HAND-OFF, AND OWNER-CONTROLLED STOPPING OF MALICIOUS SOFTWARE AGENTS AND SWARMS"
s=open('clean-sections-1-5.md').read()
s=s.replace('\n\nThese elements are intended to work together as one system.',
 '\n19. Further embodiments: permanent marked double-wall bubbles with staged hand-off; partner-code matching, decomposition, and task-specific rebuild in the sealed space; a dream-world replica; a permanent kill-switch stamp; shadow riders, reverse-time trail bubbles, a carried re-entry link, and clone bubbles; the same treatment inbound and outbound with upstream traceback; view-only observers; isolated archive, library, and storage rooms; a provenance-preserving hand-off of AI-generated output to the owner; the system’s own owner-only stop with redundant ways to execute; and an isolated endless-core enclosure with three factories and vanishing one-way links (sections 5.29 to 5.43).\n\nThese elements are intended to work together as one system.',1)
lines=s.split('\n'); k=[i for i,l in enumerate(lines) if l.startswith('- **FIG. 22**')][0]
lines.insert(k+1,open('figs_add.md').read().rstrip())
s='\n'.join(lines).replace('FIG. 1 through FIG. 28','FIG. 1 through FIG. 34')
s=s.rstrip().rstrip('-').rstrip()
head=f"# {T}\n\n**PROVISIONAL APPLICATION FOR PATENT — SPECIFICATION**  \nInventor and applicant: the project  \nDocket: JX-PPA-015\n\n"
out=head+s+'\n\n'+open('additions.md').read()+'\n\n'+open('claims.md').read()
out=re.sub(r'\n---\n','\n',out)
open('PPA-15-specification.md','w').write(out)
print(len(out.split()))
