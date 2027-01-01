#!/usr/bin/env python3
"""Build one-page teaser (full + no-PN-9A) and per-company variants. 1080x1920 phone page."""
import subprocess, os, re, html, glob
from pathlib import Path
OUT = Path("/workspace/legal/11-go-to-market/outreach-/teaser")
VAR = OUT / "variants"

LINES = {
 "D": ("Compute devices", "Optical memory and signal paths, multi-lane high-capacity paths, a light-decoded processor core, an integrated cable-chamber-rack-board unit, GPU software compatibility, dense racks and enclosures."),
 "C": ("Cooling", "Pumped thin-fin liquid cooling block with selectable pump and header tiers, plus a pack of ten improvement add-ons."),
 "P": ("Power", "Modular power islands and compute campuses, controlled energy recovery, units with their own power stores, battery and grid-backup units, per-unit energy accounting."),
 "R": ("Robots and building systems", "Modular self-building factory with multi-size work units, road-legal sections, additive and conventional construction, full parts lists and proposed assembly orders."),
 "B": ("Buildings", "Heating retrofit that keeps existing steam risers; water-side retrofits (flood-water heat sink, in-unit heat-pump loop)."),
 "V": ("Vehicles and marine", "Service vehicle with a deployable work bay, floating modules, light hull structures, independent drive shaft per tire."),
}
FIG_SAFE = [
 ("Lowest 600 W workstation-class version", "3.2 to 8.3 PF (FP8 dense) vs 1.01 PF for the NVIDIA RTX PRO 6000 (public spec). Worst-to-best model range."),
 ("Lowest 130 W edge version", "0.69 to 1.79 PF vs 0.517 PF for NVIDIA Jetson Thor (public spec). Worst-to-best model range."),
 ("Entry rung around today's part", "Same peak PF as the RTX PRO 6000 at 15.6 to 29.3 % less power."),
]
FIG_PN9A = [
 ("Version ladder", "77 of 79 rungs with figures beat or equal today's market part (model, mid case)."),
 ("Stacked 1.8 kW module", "About 1.14x a Rubin-class part (range 0.68 to 2.38x) and about 2x per watt at the same node (mid case)."),
 ("GPU block, emulated FP64", "About 3x an NVIDIA B300 (paper estimate)."),
]
CSS = """@page{size:1080px 1920px;margin:0}
html,body{margin:0;padding:0}
body{font-family:'DejaVu Sans';font-size:27px;line-height:1.3;color:#151515;width:1080px;height:1920px;position:relative;overflow:hidden}
.hd{background:#147832;color:#fff;padding:34px 48px 26px}
.hd h1{margin:0;font-size:50px;line-height:1.1}
.hd .sub{font-size:28px;margin-top:8px}
.bd{padding:20px 48px 0}
h2{font-size:31px;margin:20px 0 8px;color:#147832;border-bottom:4px solid #147832;padding-bottom:4px}
.pend{background:#eef6ee;border-left:10px solid #147832;padding:10px 16px;font-size:28px;font-weight:bold}
.ln{margin:6px 0;font-size:27px}.ln b{color:#147832}
.fig{border:2px solid #888;border-radius:8px;padding:8px 12px;margin:7px 0;font-size:26px}
.fig b{color:#b83020}
.tag{font-size:23px;color:#555;font-style:italic}
.why{background:#fff6e0;border-left:10px solid #c27a00;padding:10px 16px;font-size:27px;margin-top:14px}
.ft{position:absolute;left:0;right:0;bottom:0;background:#f1f1f1;padding:18px 48px 20px;font-size:24px;line-height:1.28}
.ct{font-size:29px;font-weight:bold}
"""

def page(title_sub, lines_keys, figs, why=None, pn9a_line=False, today_note=True):
    extra = '.ln{font-size:24px!important;margin:4px 0!important}.fig{font-size:23px!important;margin:5px 0!important;padding:6px 10px!important}h2{font-size:28px!important;margin:12px 0 6px!important}.pend{font-size:25px!important}.hd{padding:26px 48px 18px!important}.tag{font-size:21px!important}' if pn9a_line else ''
    h = ["<html><head><meta charset='utf-8'><style>%s%s</style></head><body>" % (CSS, extra)]
    h.append("<div class='hd'><h1>the project</h1><div class='sub'>Independent inventor, California &middot; %s</div></div><div class='bd'>" % html.escape(title_sub))
    h.append("<div class='pend'>U.S. provisional patent applications pending (more than 30 filed; more being filed this week). Inventor-owned.</div>")
    if why:
        h.append("<div class='why'><b>Why this page:</b> %s</div>" % html.escape(why))
    h.append("<h2>What is on offer</h2>")
    for k in lines_keys:
        n, t = LINES[k]
        h.append("<div class='ln'><b>%s.</b> %s</div>" % (html.escape(n), html.escape(t)))
    if pn9a_line:
        h.append("<div class='ln'><b>Single-unit stacked processor (&ldquo;crystal unit&rdquo;)</b> and its version ladder; application being filed today.</div>")
    h.append("<div class='ln tag'>Every line is built as a three-step ladder, lesser to best, with option modes, so a buyer can start at the version that fits.</div>")
    if figs:
        h.append("<h2>Results so far (model estimates, not benched)</h2>")
        for a, b in figs:
            h.append("<div class='fig'><b>%s.</b> %s <span class='tag'>Model estimate, not benched.</span></div>" % (html.escape(a), html.escape(b)))
    h.append("<h2>Next step</h2><div class='ln'>Technical details are available under a mutual NDA. A short call is the first step; licence, supply or co-development.</div>")
    h.append("</div><div class='ft'><div class='ct'>the project &middot; [email-redacted] &middot; [site-redacted]</div>"
             "Technical details available under mutual NDA. Figures are the owner&rsquo;s own simulations, not lab or bench results; public comparison figures come from vendor datasheets. "
             "No claim text or workings included. Not an offer for sale.</div></body></html>")
    return "".join(h)

def render(htmltext, pdf, png):
    tmp = "/tmp/teaser-.html"
    Path(tmp).write_text(htmltext)
    r = subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--no-pdf-header-footer","--print-to-pdf="+str(pdf),tmp],capture_output=True,timeout=180)
    if r.returncode != 0: raise SystemExit("chrome fail "+r.stderr[-500:].decode("utf-8","replace"))
    info = subprocess.run(["pdfinfo",str(pdf)],capture_output=True,text=True).stdout
    pages = int(re.search(r"Pages:\s+(\d+)", info).group(1))
    base = str(png)[:-4]
    subprocess.run(["pdftoppm","-png","-r","96","-f","1","-l","1","-singlefile",str(pdf),base],check=True)
    os.chmod(pdf,0o600); os.chmod(str(png),0o600)
    return pages

VARIANTS = [
 ("01-axe-compute","Axe Compute",["D","P","C"],FIG_SAFE,"Your Nov 17, 2026 results cite more than $3B of signed Build contracts and sites coming online in 2027; power, cooling and deployment speed are the gating items."),
 ("02-duos-edge-ai","Duos Technologies / Duos Edge AI",["P","C","D"],FIG_SAFE[1:2]+FIG_SAFE[2:],"Duos Edge AI advertises 12 Texas sites with 150-200 kW each; power and heat per pod are the limit."),
 ("03-hudson-clean-heat","Hudson Clean Heat",["B"],[],"Your high-temperature heat pumps make steam so buildings keep their radiators; this page covers a per-riser version and a water-side loop."),
 ("04-reframe-systems","Reframe Systems",["R","B"],[],"Your robotic microfactory work and a modular self-building factory with parts lists and assembly orders solve the same factory-to-site problem."),
 ("05-accelsius","Accelsius",["C","P"],[],"Your two-phase direct-to-chip cooling and a thin-fin liquid block with selectable tiers can sit side by side as options."),
 ("06-built-robotics","Built Robotics",["R","V"],[],"Autonomous construction machines; this page covers multi-size work units, terrain kits and an independent mechanical stop."),
 ("07-zutacore","ZutaCore",["C","P"],[],"Your waterless two-phase Z2O launch and a thin-fin block with selectable pump and header tiers are complementary cooling options."),
 ("08-armada","Armada",["R","P","C"],[],"Factory-built modular data centers and a modular self-building factory share the build-in-a-factory, assemble-on-site path."),
 ("09-tensorwave","TensorWave",["D","C","P"],FIG_SAFE,"A 457 MW build-out starting in H1 2027 turns rack density, cooling and power into the schedule."),
 ("10-crusoe","Crusoe",["P","R","C"],[],"Spark Liquid modules and onsite power are factory-built; this page covers power, factory and cooling options."),
 ("11-icon","ICON",["R","B"],[],"Robotic additive construction at scale; this page covers additive and conventional construction with multi-size work units."),
 ("12-lightmatter","Lightmatter",["D"],FIG_SAFE,"Passage L20 CPX evaluation kits ship Q1 2027; optical paths, fiber and heat are shared problems."),
 ("13-ayar-labs","Ayar Labs",["D","C"],FIG_SAFE,"Optically connected racks make fiber handling and cooling the practical limits."),
 ("14-penguin-solutions","Penguin Solutions",["D","C","P"],FIG_SAFE,"Rack-scale systems builders need dense racks, cooling and power as options."),
 ("15-bloom-energy","Bloom Energy",["P","C"],[],"Onsite power for data centers; energy recovery and per-unit energy accounting can ride alongside."),
]

if __name__ == "__main__":
    pages = {}
    pages["TEASER-ONE-PAGE (full, includes PN-9A crystal-unit lines)"] = render(page("Technical details under NDA", ["D","C","P","R","B","V"], FIG_SAFE+FIG_PN9A, pn9a_line=True), OUT/"TEASER-ONE-PAGE.pdf", OUT/"TEASER-ONE-PAGE.png")
    pages["TEASER-ONE-PAGE-NO-PN9A (sendable before the receipt)"] = render(page("Technical details under NDA", ["D","C","P","R","B","V"], FIG_SAFE), OUT/"TEASER-ONE-PAGE-NO-PN9A.pdf", OUT/"TEASER-ONE-PAGE-NO-PN9A.png")
    for slug, name, keys, figs, why in VARIANTS:
        pages[slug] = render(page("Prepared for "+name, keys, figs, why=why), VAR/(slug+".pdf"), VAR/(slug+".png"))
    for k,v in pages.items(): print(v, k)
