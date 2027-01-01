#!/usr/bin/env python3
"""Rebuild phone-readable catalog PDFs (1080px wide, text >= 28px, green-to-red h2)."""
import markdown, subprocess, os, re, shutil, glob, sys
from pathlib import Path

COLS = ["#147832", "#3f8a1e", "#7a9a10", "#a89400", "#c27a00", "#c85a10", "#b83020"]
CSS = """@page{size:1080px 1920px;margin:56px 48px}
body{font-family:'DejaVu Sans';font-size:30px;line-height:1.38;color:#151515}
h1{font-size:46px;color:#fff;background:#147832;padding:18px}
h2{font-size:40px;color:#fff;padding:14px;page-break-after:avoid}
h3{font-size:34px;page-break-after:avoid}
table{border-collapse:collapse;font-size:28px;width:100%;word-break:break-word}
td,th{border:1px solid #888;padding:6px;vertical-align:top}
th{background:#e6efe6}
code{font-size:28px;word-break:break-all}
blockquote{border-left:10px solid #147832;margin:0;padding:8px 18px;background:#eef6ee}
p,li{font-size:30px}
"""

def build(md, pdf, mob, timeout=720):
    md = str(md); pdf = str(pdf)
    if mob is None or str(mob) in ('None', '', 'False'):
        mob = ''
    else:
        mob = str(mob)
    print("BUILD", md, "->", pdf, flush=True)
    s = Path(md).read_text()
    h = markdown.markdown(s, extensions=["tables"])
    n = len(re.findall("<h2", h))
    i = [0]
    def col(m):
        c = COLS[min(len(COLS) - 1, int(i[0] * len(COLS) / max(n, 1)))]
        i[0] += 1
        return '<h2 style="background:%s"' % c
    h = re.sub("<h2", col, h)
    tmp = "/tmp/cat-.html"
    Path(tmp).write_text("<html><head><meta charset='utf-8'><style>" + CSS + "</style></head><body>" + h + "</body></html>")
    r = subprocess.run(
        ["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu",
         "--no-pdf-header-footer", "--print-to-pdf=" + pdf, tmp],
        capture_output=True, timeout=timeout,
    )
    if r.returncode != 0:
        print("CHROME FAIL", r.returncode, r.stderr[-2000:].decode("utf-8", "replace"), flush=True)
        raise SystemExit(2)
    if not Path(pdf).exists() or Path(pdf).stat().st_size < 1000:
        raise SystemExit("PDF missing or tiny: " + pdf)
    if mob:
        shutil.rmtree(mob, ignore_errors=True)
        os.makedirs(mob, mode=0o700)
        subprocess.run(["pdftoppm", "-png", "-scale-to-x", "1080", "-scale-to-y", "1920", pdf, mob + "/page"], check=True)
        for f in glob.glob(mob + "/page-*.png"):
            m = re.search(r"page-0*(\d+)\.png", f)
            os.rename(f, mob + "/page-%02d.png" % int(m.group(1)))
        for f in glob.glob(mob + "/*"):
            os.chmod(f, 0o600)
        os.chmod(mob, 0o700)
        npng = len(os.listdir(mob))
    else:
        npng = 0
    os.chmod(pdf, 0o600)
    info = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout
    pages = int(re.search(r"Pages:\s+(\d+)", info).group(1))
    print("OK", pdf, "pages", pages, "pngs", npng, "bytes", Path(pdf).stat().st_size, flush=True)
    return pages

def main():
    G = Path("/workspace/legal/11-go-to-market")
    K = G / "outreach-kit-"
    jobs = [
        (G / "CATALOG-BUYER-SAFE.md", G / "CATALOG-BUYER-SAFE.pdf", G / "catalog-buyer-safe-mobile"),
        (G / "CATALOG-BUYERS-SELLERS-PRIVATE.md", G / "CATALOG-BUYERS-SELLERS-PRIVATE.pdf", G / "catalog-buyers-sellers-private-mobile"),
        (G / "CATALOG-PER-ITEM-BREAKDOWN-PRIVATE.md", G / "CATALOG-PER-ITEM-BREAKDOWN-PRIVATE.pdf", G / "catalog-per-item-mobile"),
        (G / "CATALOG-FULL-PRIVATE.md", G / "CATALOG-FULL-PRIVATE.pdf", G / "catalog-full-private-mobile"),
        (G / "TIERS--2026-11-24.md", G / "TIERS--PHONE.pdf", G / "tiers-mobile"),
        (G / "MARKET-TIER-TREES.md", G / "MARKET-TIER-TREES-PHONE.pdf", G / "market-tier-trees-mobile"),
        (G / "MARKETING-OUTREACH-STRATEGY.md", G / "MARKETING-OUTREACH-STRATEGY-PHONE.pdf", G / "marketing-strategy-mobile"),
        (G / "ranking-/RANKING-NOV23-24-VS-ALL-.md", G / "ranking-/RANKING-NOV23-24-VS-ALL-.pdf", G / "ranking-/ranking-mobile"),
        (G / "ranking-/WHAT-CHANGED-.md", G / "ranking-/WHAT-CHANGED-.pdf", G / "ranking-/what-changed-mobile"),
        (K / "teasers/TEASERS.md", K / "teasers/TEASERS--PHONE.pdf", K / "teasers/phone-"),
        (K / "teasers/TEASERS.md", K / "teasers/TEASERS.pdf", K / "teasers/png"),
        (Path("/workspace/legal/10-filing-packet/FILING-PACKET-INDEX.md"), Path("/workspace/legal/10-filing-packet/FILING-PACKET-INDEX.pdf"), None),
    ]
    # optional only-one
    want = sys.argv[1:]
    done = []
    for md, pdf, mob in jobs:
        if want and not any(w in str(pdf) or w in str(md) for w in want):
            continue
        if not Path(md).exists():
            print("SKIP missing", md)
            continue
        pages = build(md, pdf, mob)
        done.append((str(pdf), pages))
    print("ALL DONE", len(done))
    for p, n in done:
        print(" ", n, p)

if __name__ == "__main__":
    main()
