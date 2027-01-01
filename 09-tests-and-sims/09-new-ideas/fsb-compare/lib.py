import re,os,hashlib
from pg import pages
LOG='/workspace/legal/WORDS-MASTER.txt'
_log=None
def logmsgs():
    global _log
    if _log: return _log
    d={};cur=None
    for line in open(LOG,encoding='utf-8'):
        m=re.match(r'\[(t\d+u) \| ([^\]]+)\]',line)
        if m:
            cur=m.group(1); d[cur]={'hdr':m.group(2),'text':''}; continue
        if cur and re.match(r'(=====|\[t\d+s\]|\[t\d+u\])',line): cur=None; continue
        if cur: d[cur]['text']+=line
    for k in d: d[k]['text']=d[k]['text'].strip('\n')
    _log=d; return d
def H(tid,start,end=None):
    t=logmsgs()[tid]['text']
    i=t.find(start)
    assert i>=0,(tid,start)
    if end is None: return t[i:i+len(start)]
    j=t.find(end,i)
    assert j>=0,(tid,end)
    return t[i:j+len(end)]
def Q(spec,page,start,end,lay=False):
    if isinstance(page,str):
        a,b=[int(x) for x in page.split('-')]
        p=pages(spec)[a]+' '+pages(spec)[b]
    else: p=pages(spec)[page]
    i=p.find(start)
    assert i>=0,(spec,page,start)
    j=p.find(end,i)
    assert j>=0,(spec,page,end)
    return (spec,page,p[i:j+len(end)])
def sha(path):
    return hashlib.sha256(open(path,'rb').read()).hexdigest()
if __name__=='__main__':
    m=logmsgs()
    for t in ['','','','','','','','','','','','','']:
        print(t,m[t]['hdr'],len(m[t]['text']))
