#!/usr/bin/env python3
import fitz, subprocess, pathlib, os, tempfile, sys
pdf = pathlib.Path(sys.argv[1])
out = pathlib.Path(sys.argv[2])
if out.exists() and out.stat().st_size > 800:
    print("skip", pdf.stem, out.stat().st_size)
    sys.exit(0)
doc = fitz.open(pdf)
n = doc.page_count
if n <= 10:
    idxs = list(range(n))
else:
    idxs = list(dict.fromkeys([0, 1] + list(range(n-5, n))))
texts = []
with tempfile.TemporaryDirectory() as td:
    for i in idxs:
        pix = doc[i].get_pixmap(matrix=fitz.Matrix(0.4, 0.4), colorspace=fitz.csGRAY)
        img = os.path.join(td, f"p{i:03d}.png")
        pix.save(img)
        r = subprocess.run(["tesseract", img, "stdout", "--psm", "6", "-l", "eng"],
                           capture_output=True, text=True)
        texts.append(f"\n\n===== PAGE {i+1} of {n} =====\n" + (r.stdout or ""))
doc.close()
out.write_text("".join(texts), encoding="utf-8")
os.chmod(out, 0o600)
print("ok", pdf.stem, len("".join(texts)))
