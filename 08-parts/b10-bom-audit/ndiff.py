import re, subprocess, difflib
B="/workspace/legal/bundle-10-tensor-ceramic-overflow-2026-12-27/"
def norm(p):
    t=subprocess.check_output(["pdftotext",p,"-"],text=True)
    t=re.sub(r"Docket No\.: MYSTERIUM-BUNDLE-10\s*\n\s*PROVISIONAL PATENT APPLICATION","",t)
    t=re.sub(r"\n\s*- \d+ -\s*\n","\n",t)
    return re.sub(r"\s+"," ",t)
o=norm(B+"backups/pre-bom-audit-80sheets/04-SPECIFICATION-BUNDLE-10.pdf")
n=norm(B+"04-SPECIFICATION-BUNDLE-10.pdf")
print(len(o), len(n), n.find("8F. CONSOLIDATED"))
A=o[:o.find("9. CLAIMS")]
N=n[:n.find("8F. CONSOLIDATED")]
sm=difflib.SequenceMatcher(None,A,N,autojunk=False)
c=0
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag!="equal":
        c+=1
        print(tag, "| OLD:", A[max(0,i1-50):i2+50], "| NEW:", N[max(0,j1-50):j2+50])
print("changes", c)
print("claims+abstract identical:", o[o.find("9. CLAIMS"):]==n[n.find("9. CLAIMS"):])
