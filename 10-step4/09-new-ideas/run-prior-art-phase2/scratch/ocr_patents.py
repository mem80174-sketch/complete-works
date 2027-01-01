#!/usr/bin/env python3
"""OCR first page + trailing claims pages of USPTO image PDFs."""
import fitz, subprocess, pathlib, os, tempfile, concurrent.futures, sys
SRC = pathlib.Path("/workspace/legal/09-new-ideas/run-prior-art-phase2-/fetched")
DST = SRC / "ocr"
DST.mkdir(exist_ok=True)
os.chmod(DST, 0o700)

def pages_to_do(n):
    if n <= 10:
        return list(range(n))
    # first 2 + last 5, unique, ordered
    s = list(dict.fromkeys([0, 1] + list(range(n-5, n))))
    return s

def ocr_one(pdf: pathlib.Path):
    out = DST / (pdf.stem + ".txt")
    if out.exists() and out.stat().st_size > 800:
        return pdf.stem, "skip", out.stat().st_size
    try:
        doc = fitz.open(pdf)
    except Exception as e:
        return pdf.stem, "open-fail", str(e)
    texts = []
    with tempfile.TemporaryDirectory() as td:
        for i in pages_to_do(doc.page_count):
            pix = doc[i].get_pixmap(matrix=fitz.Matrix(0.4, 0.4), colorspace=fitz.csGRAY)
            img = os.path.join(td, f"p{i:03d}.png")
            pix.save(img)
            r = subprocess.run(["tesseract", img, "stdout", "--psm", "6", "-l", "eng"],
                               capture_output=True, text=True)
            texts.append(f"\n\n===== PAGE {i+1} of {doc.page_count} =====\n" + (r.stdout or ""))
    doc.close()
    body = "".join(texts)
    out.write_text(body, encoding="utf-8")
    os.chmod(out, 0o600)
    return pdf.stem, "ok", len(body)

def main():
    pdfs = sorted(SRC.glob("*.pdf"))
    results = []
    # 4 workers to avoid overloading
    with concurrent.futures.ProcessPoolExecutor(max_workers=4) as ex:
        futs = {ex.submit(ocr_one, p): p for p in pdfs}
        for fut in concurrent.futures.as_completed(futs):
            try:
                r = fut.result()
            except Exception as e:
                r = (futs[fut].stem, "exc", str(e))
            results.append(r)
            print(r[0], r[1], r[2], flush=True)
    ok = sum(1 for r in results if r[1] in ("ok","skip"))
    print("DONE", ok, "/", len(results))

if __name__ == "__main__":
    main()
