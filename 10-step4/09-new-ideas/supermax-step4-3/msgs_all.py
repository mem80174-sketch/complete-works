import re
P='/workspace/legal/WORDS-MASTER.txt'
def load():
    L=open(P,encoding='utf-8',errors='ignore').read().split('\n')
    pb=next(i for i,l in enumerate(L) if l.startswith('PART B — EARLIER'))
    out=[];cur=None
    # Part A
    for l in L[7:pb]:
        m=re.match(r'#(\d{4}) \[([^\]]+)\] \[pos (\d+)\]',l)
        if m: cur={'id':'#'+m.group(1),'date':m.group(2),'txt':[]}; out.append(cur)
        elif cur and not l.startswith('===='): cur['txt'].append(l)
    # after part B: tagged entries
    start=next(i for i,l in enumerate(L) if i>pb+20 and re.match(r'^\[(t\d+u|20\d\d-)',l))
    cur=None
    for l in L[start:]:
        m=re.match(r'^\[(t\d+u)[ |,]([^\]]*)\](.*)',l) or re.match(r'^\[(t\d+u)\] ([^(]*)\(verbatim[^)]*\):(.*)',l) or re.match(r'^(t\d+u), ([^(]*?) \(relayed verbatim\):(.*)',l) or re.match(r'^\[(20\d\d-[^\]]+)\]\s*(t\d+u)?:?(.*)',l)
        if m:
            g=m.groups()
            if g[0].startswith('t'): tid,date,rest=g[0],g[1],g[2]
            else: tid,date,rest=(g[1] or 'tag?'),g[0],g[2]
            cur={'id':tid,'date':date.strip(' |'),'txt':[rest]}; out.append(cur)
        elif cur is not None: cur['txt'].append(l)
    for c in out: c['txt']='\n'.join(c['txt']).strip()
    return out
if __name__=='__main__':
    M=load(); print(len(M), M[0]['id'], M[-1]['id'])
    import collections; print(collections.Counter(m['id'][:2] for m in M))
