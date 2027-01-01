#!/usr/bin/env python3
"""v6 (): chips-only master. Based on v5 (): minimal teasers. Benefits only, ONE or TWO Commercial-tier numbers, no boxes, no tables, no ladders."""
import subprocess, os, re, html
from pathlib import Path
OUT = Path("/workspace/legal/11-go-to-market/outreach-/teaser"); VAR = OUT/"variants"
LINES = {
 "D": ("Compute devices", "A new processor and memory architecture, built to work with existing GPU software. Patent pending."),
 "C": ("Cooling", "Liquid cooling options, from lesser to best."),
 "P": ("Power", "Modular on-site power with backup."),
 "R": ("Robots and building systems", "Robotic building systems for new construction and retrofit."),
 "B": ("Buildings", "Heating retrofit that keeps existing radiators."),
 "V": ("Vehicles and marine", "Service vehicles, floating and marine options."),
}
ENTRY = "Same output as a current workstation GPU (NVIDIA RTX PRO 6000, public spec) at about 15 to 29 % less power."
LOW600 = "Even in the worst-case model, a lowest-version 600 W unit reaches 3.2 PF (FP8 dense) vs 1.01 PF for the same public part."
CSS = """@page{size:1080px 1920px;margin:0}html,body{margin:0;padding:0}
body{font-family:'DejaVu Sans';font-size:32px;line-height:1.4;color:#151515;width:1080px;height:1920px;position:relative;overflow:hidden}
.hd{background:#147832;color:#fff;padding:44px 56px 32px}.hd h1{margin:0;font-size:58px;line-height:1.1}.hd .sub{font-size:31px;margin-top:10px}
.bd{padding:30px 56px 0}h2{font-size:36px;margin:34px 0 12px;color:#147832;border-bottom:4px solid #147832;padding-bottom:6px}
.pend{background:#eef6ee;border-left:12px solid #147832;padding:14px 20px;font-size:32px;font-weight:bold}
.ln{margin:12px 0}.ln b{color:#147832}.res{margin:16px 0;font-size:34px}.res b{color:#b83020}
.tag{font-size:26px;color:#555;font-style:italic}.why{background:#fff6e0;border-left:12px solid #c27a00;padding:14px 20px;margin-top:20px}
.ft{position:absolute;left:0;right:0;bottom:0;background:#f1f1f1;padding:24px 56px 26px;font-size:26px;line-height:1.3}.ct{font-size:31px;font-weight:bold}"""
def page(sub, keys, nums, why=None):
    h=["<html><head><meta charset='utf-8'><style>%s</style></head><body>"%CSS,
       "<div class='hd'><h1>the project</h1><div class='sub'>Independent inventor, California &middot; %s</div></div><div class='bd'>"%html.escape(sub),
       "<div class='pend'>Patent pending: more than 30 U.S. provisional patent applications. Inventor-owned.</div>"]
    if why: h.append("<div class='why'><b>Why this page:</b> %s</div>"%html.escape(why))
    h.append("<h2>What is on offer</h2>")
    for k in keys:
        n,t=LINES[k]; h.append("<div class='ln'><b>%s.</b> %s</div>"%(html.escape(n),html.escape(t)))
    h.append("<div class='ln tag'>Every line comes as lesser-to-best options, so you can start at the version that fits.</div>")
    h.append("<h2>Result so far</h2>")
    for x in nums: h.append("<div class='res'><b>&bull;</b> %s <span class='tag'>Model estimate, not benched.</span></div>"%html.escape(x))
    h.append("<h2>Next step</h2><div class='ln'>Technical details are available under a mutual NDA. A short call is the first step.</div></div>")
    h.append("<div class='ft'><div class='ct'>the project &middot; [email-redacted] &middot; [site-redacted]</div>Patent pending; details under NDA. Figures are the owner&rsquo;s own model estimates, not bench results; public comparison figures come from vendor datasheets. Not an offer for sale.</div></body></html>")
    return "".join(h)
def render(t,pdf,png):
    tmp="/tmp/teaser-.html"; Path(tmp).write_text(t)
    r=subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--no-pdf-header-footer","--print-to-pdf="+str(pdf),tmp],capture_output=True,timeout=180)
    if r.returncode: raise SystemExit(r.stderr[-400:])
    pages=int(re.search(r"Pages:\s+(\d+)",subprocess.run(["pdfinfo",str(pdf)],capture_output=True,text=True).stdout).group(1))
    subprocess.run(["pdftoppm","-png","-r","96","-f","1","-l","1","-singlefile",str(pdf),str(png)[:-4]],check=True)
    os.chmod(pdf,0o600); os.chmod(png,0o600); return pages
def page_chips():
    t=page("Technical details under NDA",["D"],[ENTRY,LOW600])
    t=t.replace("Every line comes as lesser-to-best options, so you can start at the version that fits.","Comes as lesser-to-best options, so you can start at the version that fits.")
    return t
if __name__=="__main__":
    print(render(page_chips(),OUT/"TEASER-ONE-PAGE-CHIPS-v6.pdf",OUT/"TEASER-ONE-PAGE-CHIPS-v6.png"),"chips v6")
