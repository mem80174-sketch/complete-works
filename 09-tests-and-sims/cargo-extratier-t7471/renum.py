import re
P='/workspace/legal/provisional-packets-new/MYSTERIUM-BUNDLE-002/01-MYSTERIUM-BUNDLE-002-SPECIFICATION.md'
s=open(P).read()
s=s.replace("The disclosure provides eight standalone modular inventions and a ninth","The disclosure provides nine standalone modular inventions and a cross-system integration architecture")
lines=s.split('\n')
start=lines.index('## DETAILED DESCRIPTION OF EMBODIMENTS')
n=25
for i in range(start,len(lines)):
    m=re.match(r'^\[(\d{4})\]',lines[i])
    if m:
        lines[i]='[%04d]'%n+lines[i][6:]
        n+=1
s='\n'.join(lines)
# summary line check
open(P,'w').write(s)
print(n-1)
