import re, subprocess, difflib
B="/workspace/legal/bundle-10-tensor-ceramic-overflow-2026-12-27/"
def norm(p):
    t=subprocess.check_output(["pdftotext",p,"-"],text=True)
    t=re.sub(r"Docket No\.: MYSTERIUM-BUNDLE-10\s*\n\s*PROVISIONAL PATENT APPLICATION","",t)
    t=re.sub(r"\n\s*- \d+ -\s*\n","\n",t)
    return re.sub(r"\s+"," ",t).split(" ")
o=norm(B+"backups/pre-bom-audit-80sheets/04-SPECIFICATION-BUNDLE-10.pdf")
n=norm(B+"04-SPECIFICATION-BUNDLE-10.pdf")
def idx(w,s):
    for i in range(len(w)-1):
        if w[i]==s[0] and w[i+1]==s[1]: return i
    return -1
A=o[:idx(o,("9.","CLAIMS"))]
N=n[:idx(n,("8F.","CONSOLIDATED"))]
sm=difflib.SequenceMatcher(None,A,N,autojunk=False)
c=0
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag!="equal":
        c+=1
        print(tag, "| OLD:", " ".join(A[max(0,i1-12):i2+12]), "| NEW:", " ".join(N[max(0,j1-12):j2+12]))
print("changes", c)
print("claims+abstract identical:", o[idx(o,("9.","CLAIMS")):]==n[idx(n,("9.","CLAIMS")):])
