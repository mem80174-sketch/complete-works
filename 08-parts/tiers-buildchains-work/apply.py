import sys, os, copy, re, shutil
sys.path.insert(0, "/workspace/tiers-buildchains-work")
from content import *
from pypdf import PdfReader, PdfWriter
from pypdf.generic import ArrayObject
import docx

L = "/workspace/legal/"
A = "/workspace/tiers-buildchains-work/addenda/"
BK = "/workspace/legal/backups/pre-tiers-buildchains-20261217-154008/"

P = {
 "PN3467": dict(dir=L+"filed-follow-on-fixes-2026-12-17/MYSTERIUM-FIL-PN3467/", spec="MYSTERIUM-FIL-PN3467-specification.pdf", docx="MYSTERIUM-FIL-PN3467-specification.docx", add=A+"PN3467.pdf", items=PN3467),
 "FS1519": dict(dir=L+"filed-follow-on-fixes-2026-12-17/MYSTERIUM-FIL-FS1519/", spec="MYSTERIUM-FIL-FS1519-specification.pdf", docx="MYSTERIUM-FIL-FS1519-specification.docx", add=A+"FS1519_12.pdf", items=FS1519),
 "PN8": dict(dir=L+"filed-follow-on-fixes-2026-12-17/MYSTERIUM-FIL-PN8-343/", spec="MYSTERIUM-FIL-PN8-343-specification.pdf", docx="MYSTERIUM-FIL-PN8-343-specification.docx", add=A+"PN8_12.pdf", items=PN8),
 "TAMP": dict(dir=L+"MYSTERIUM-TAMP-001-tamper-catch-up-2026-12-17/", spec="MYSTERIUM-TAMP-001_Provisional_Specification.pdf", docx="MYSTERIUM-TAMP-001_Provisional_Specification.docx", add=A+"TAMP.pdf", items=TAMP),
 "V385": dict(dir=L+"09-new-ideas/packet-385-ai-vision/", spec="PPA-385-specification.pdf", docx=None, add=A+"V385.pdf", items=V385),
}

def append_pdf(src, add, dst, fix_tamp=False):
    r = PdfReader(src); a = PdfReader(add)
    w = PdfWriter()
    n_old = len(r.pages); total = n_old + len(a.pages)
    for p in r.pages:
        if fix_tamp:
            arr = p["/Contents"]
            objs = list(arr) if isinstance(arr, ArrayObject) else [arr]
            hits = 0
            for o in objs:
                st = o.get_object()
                data = st.get_data()
                nd = data.replace(b"of 12) Tj", b"of %d) Tj" % total)
                if nd != data:
                    st.set_data(nd); hits += 1
            assert hits == 1, hits
        w.add_page(p)
    for p in a.pages:
        w.add_page(p)
    if r.metadata:
        w.add_metadata({k: v for k, v in r.metadata.items() if isinstance(v, str)})
    with open(dst, "wb") as f:
        w.write(f)
    return n_old, total

def append_docx(path, items):
    d = docx.Document(path)
    paras = d.paragraphs
    body_t = paras[-1]._p
    head_t = None
    for p in reversed(paras):
        if p.runs and p.runs[0].bold:
            head_t = p._p; break
    assert head_t is not None
    anchor = body_t
    for k, t in items:
        new = copy.deepcopy(head_t if k == "h" else body_t)
        texts = new.findall('.//{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t')
        texts[0].text = t
        texts[0].set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
        for extra in texts[1:]:
            extra.getparent().remove(extra)
        anchor.addnext(new)
        anchor = new
    d.save(path)

if __name__ == "__main__":
    for k, p in P.items():
        src = p["dir"] + p["spec"]
        # always start from backup copy to stay idempotent
        bkname = os.path.basename(p["dir"].rstrip("/"))
        orig = BK + bkname + "/" + p["spec"]
        print(k, append_pdf(orig, p["add"], src, fix_tamp=(k == "TAMP")))
        if p["docx"]:
            shutil.copy2(BK + bkname + "/" + p["docx"], p["dir"] + p["docx"])
            append_docx(p["dir"] + p["docx"], p["items"])
