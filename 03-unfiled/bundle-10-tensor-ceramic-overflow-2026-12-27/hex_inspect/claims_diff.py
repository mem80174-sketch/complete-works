import re, difflib
from pypdf import PdfReader
def txt(path):
    return "\n".join(p.extract_text() for p in PdfReader(path).pages)
def clean(s):
    out=[]
    for l in s.splitlines():
        t=l.strip()
        if t.startswith("Docket No.:") or t=="PROVISIONAL PATENT APPLICATION" or re.fullmatch(r"- \d+ -", t) or not t:
            continue
        out.append(t)
    return out
def claims(t):
    return t[t.find("9. CLAIMS"):t.find("ABSTRACT OF THE DISCLOSURE")]
t0=txt("/tmp/spec_before_hex.pdf"); t1=txt("04-SPECIFICATION-BUNDLE-10.pdf")
a=clean(claims(t0)); b=clean(claims(t1))
print("claims identical ignoring headers/page numbers:", a==b)
d=list(difflib.unified_diff(a,b,lineterm="",n=1))
print("\n".join(d[:40]))
A=clean(t0); B=clean(t1)
d2=[l for l in difflib.unified_diff(A,B,lineterm="",n=0) if not l.startswith(("---","+++","@@"))]
print("whole-spec changed lines (ignoring headers):", len(d2))
print("\n".join(d2))
