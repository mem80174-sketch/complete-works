"""Search the words master (WORDS-MASTER.txt) for multi-keyword hits; returns (id/date header, text)."""
import re,sys,json
T=open('/workspace/legal/WORDS-MASTER.txt').read
# split entries: '#NNNN [date]' blocks and '[tNNNNu | date | project...] "..."' lines
ents=[]
for m in re.finditer(r'^#(\d{4}) \[(.*?)\][^\n]*\n(.*?)(?=^#\d{4} \[|^={10}|\Z)',T,re.M|re.S):
    ents.append(('#'+m.group(1)+' '+m.group(2),m.group(3).strip))
for m in re.finditer(r'^\[(t\d+u[a-z0-9]*) \| (.*?) \| project A\. project\] (.*)$',T,re.M):
    ents.append((m.group(1)+' '+m.group(2),m.group(3).strip))
big=[e for e in ents if len(e[1])>4000]
ents=[e for e in ents if len(e[1])<=4000]
for h,t in big:
    for ln in t.split('\n'):
        if len(ln)>20: ents.append((h+' (part-B line)',ln))
def find(*alls,anyof=,maxn=8,width=300):
    out=[]
    for h,t in ents:
        tl=t.lower
        if all(re.search(a,tl) for a in alls) and (not anyof or any(re.search(a,tl) for a in anyof)):
            m=re.search(alls[0],tl); st=max(0,m.start-width//2)
            out.append((h,t[st:st+width]))
    return out[:maxn]
if __name__=='__main__':
    print(len(ents))
    for q in sys.argv[1:]:
        parts=q.split('&')
        print('=== ',q)
        for h,t in find(*parts): print('  ',h,'::',t.replace('\n',' '))
