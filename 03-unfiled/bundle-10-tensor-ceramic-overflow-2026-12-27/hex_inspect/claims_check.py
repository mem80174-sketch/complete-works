import re
from pypdf import PdfReader
def txt(path):
    return "\n".join(p.extract_text() for p in PdfReader(path).pages)
norm=lambda s: re.sub(r"\s+"," ",s).strip()
def claims(t):
    return t[t.find("9. CLAIMS"):t.find("ABSTRACT OF THE DISCLOSURE")]
t0=txt("/tmp/spec_before_hex.pdf"); t1=txt("04-SPECIFICATION-BUNDLE-10.pdf")
c1=claims(t1)
print("claims identical:", norm(claims(t0))==norm(c1))
nums=[int(x) for x in re.findall(r"(?:^|\n)\s*(\d+)\.\s", c1)]
print("claim numbers found:", len(nums), "max:", max(nums) if nums else None)
print("abstract identical:", norm(t0[t0.find("ABSTRACT OF THE DISCLOSURE"):])==norm(t1[t1.find("ABSTRACT OF THE DISCLOSURE"):]))
