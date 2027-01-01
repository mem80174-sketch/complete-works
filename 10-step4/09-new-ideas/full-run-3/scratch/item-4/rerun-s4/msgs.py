import re
def load():
    L=open("/workspace/legal/WORDS-MASTER.txt").read().split("\n")
    end=next(i for i,l in enumerate(L) if l.startswith("PART B — EARLIER"))
    msgs=[];cur=None
    for l in L[7:end]:
        m=re.match(r"#(\d{4}) \[([^\]]+)\] \[pos (\d+)\]",l)
        if m: cur=[m.group(1),m.group(2),[]]; msgs.append(cur)
        elif cur is not None and not l.startswith("===="): cur[2].append(l)
    return [(a,b,"\n".join(c).strip()) for a,b,c in msgs]
if __name__=="__main__":
    import sys
    M=load(); print(len(M))
    pat=re.compile(sys.argv[1],re.I)
    for a,b,t in M:
        if pat.search(t): print(f"#{a} [{b}] {t[:int(sys.argv[2]) if len(sys.argv)>2 else 600]}\n")
