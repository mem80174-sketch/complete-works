#!/usr/bin/env python3
"""Build one-page teaser (full + no-PN-9A) and per-company variants. 1080x1920 phone page."""
import subprocess, os, re, html, glob
from pathlib import Path
OUT = Path("/workspace/legal/11-go-to-market/outreach-/teaser")
VAR = OUT / "variants"

LINES = {
 "D": ("Compute devices", "A new processor and memory architecture, built to work with existing GPU software, with rack-ready packaging for dense deployments."),
 "C": ("Cooling", "Tiered liquid cooling with add-on upgrades."),
 "P": ("Power", "Modular on-site power with backup, energy savings options and clear energy reporting."),
 "R": ("Robots and building systems", "A factory that helps build itself and its sites, for new construction and retrofit, with complete parts lists and build plans."),
 "B": ("Buildings", "Heating retrofit that keeps existing radiators, with options for different building types."),
 "V": ("Vehicles and marine", "Service vehicles that work on site, floating and marine options, efficient structures and drive-system upgrades."),
}
FIG_SAFE = [
 ("Lowest 600 W workstation-class version", "3.2 to 8.3 PF (FP8 dense) vs 1.01 PF for the NVIDIA RTX PRO 6000 (public spec). Worst-to-best model range."),
 ("Lowest 130 W edge version", "0.69 to 1.79 PF vs 0.517 PF for NVIDIA Jetson Thor (public spec). Worst-to-best model range."),
 ("Entry option around today's part", "Same peak PF as the RTX PRO 6000 at 15.6 to 29.3 % less power."),
]
COOL1 = ("Heat removal per footprint", "Up to about 193 W per square centimetre of footprint (water coolant, 20 K rise, mid case).")
POW1 = ("On-site power efficiency", "About 49 / 57 / 62 % net electrical efficiency (worst / mid / best) vs about 40 % for a typical generator set (public typical value).")
POW2 = ("Efficiency add-on for on-site power", "Adds about 1.1 / 1.8 / 2.9 percentage points (worst / mid / best) to the efficiency of an on-site power block (assumed inputs).")
ROB1 = ("Site fleet uptime", "About 97.4 to 99.9 % for a supported fleet vs about 60 to 70 % for a single machine that must leave site to refuel.")
PN9A_A = ("Next-generation processor unit, lowest version, 600 W", "3.9 to 12.4 PF (worst to best model range; 6.2 PF mid) vs 1.01 PF for the NVIDIA RTX PRO 6000 (public spec).")
PN9A_B = ("Same unit at 1.8 kW", "11.6 to 29.9 PF (worst to best model range; 18.6 PF mid) vs 17.5 PF for NVIDIA Rubin (public figure; its power is not officially published).")
FIG_PN9A_OLD = [
 ("Lesser-to-best options", "77 of 79 options with figures beat or equal today's market part (model, mid case)."),
 ("1.8 kW module", "About 1.14x a Rubin-class part (range 0.68 to 2.38x) and about 2x per watt at the same node (mid case)."),
 ("Double-precision (FP64) workloads", "About 3x an NVIDIA B300 (paper estimate)."),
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
    extra = '.ln{font-size:24px!important;margin:4px 0!important}.fig{font-size:23px!important;margin:5px 0!important;padding:6px 10px!important}h2{font-size:28px!important;margin:12px 0 6px!important}.pend{font-size:25px!important}.hd{padding:26px 48px 18px!important}.tag{font-size:21px!important}' if (pn9a_line or len(figs)>=5) else ''
    h = ["<html><head><meta charset='utf-8'><style>%s%s</style></head><body>" % (CSS, extra)]
    h.append("<div class='hd'><h1>the project</h1><div class='sub'>Independent inventor, California &middot; %s</div></div><div class='bd'>" % html.escape(title_sub))
    h.append("<div class='pend'>U.S. provisional patent applications pending (more than 30 filed). Inventor-owned.</div>")
    if why:
        h.append("<div class='why'><b>Why this page:</b> %s</div>" % html.escape(why))
    h.append("<h2>What is on offer</h2>")
    for k in lines_keys:
        n, t = LINES[k]
        h.append("<div class='ln'><b>%s.</b> %s</div>" % (html.escape(n), html.escape(t)))
    if pn9a_line:
        h.append("<div class='ln'><b>Next-generation processor unit</b> with its own lesser-to-best options. Patent pending.</div>")
    h.append("<div class='ln tag'>Every line comes as lesser-to-best options, so a buyer can start at the version that fits.</div>")
    if figs:
        h.append("<h2>Results so far (model estimates, not benched)</h2>")
        for a, b in figs:
            h.append("<div class='fig'><b>%s.</b> %s <span class='tag'>Model estimate, not benched.</span></div>" % (html.escape(a), html.escape(b)))
    h.append("<h2>Next step</h2><div class='ln'>Technical details are available under a mutual NDA. A short call is the first step; licence, supply or co-development.</div>")
    h.append("</div><div class='ft'><div class='ct'>the project &middot; [email-redacted] &middot; [site-redacted]</div>"
             "Technical details available under mutual NDA. Figures are the owner&rsquo;s own simulations, not lab or bench results; public comparison figures come from vendor datasheets. "
             "No technical workings included. Not an offer for sale.</div></body></html>")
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
 ("03-hudson-clean-heat","Hudson Clean Heat",["B"],[],"Your approach lets buildings keep their radiators; this page covers a retrofit with the same goal.",False),
 ("04-reframe-systems","Reframe Systems",["R","B"],[ROB1],"Your robotic microfactory and a factory that helps build itself, with parts lists and build plans, solve the same factory-to-site problem.",False),
 ("05-accelsius","Accelsius",["C","P"],[COOL1,POW2],"Your direct-to-chip cooling systems and tiered liquid cooling with add-on upgrades can sit side by side as options.",False),
 ("06-built-robotics","Built Robotics",["R","V"],[ROB1],"Autonomous construction machines; this page covers work units in several sizes, terrain options and added safety options.",False),
 ("07-zutacore","ZutaCore",["C","P"],[COOL1],"Your waterless Z2O launch and tiered liquid cooling with add-on upgrades are complementary options.",False),
 ("08-armada","Armada",["R","P","C"],[COOL1,POW2,ROB1],"Factory-built modular data centers and a factory that helps build itself share the build-in-a-factory, assemble-on-site path.",False),
 ("09-tensorwave","TensorWave",["D","C","P"],FIG_SAFE+[PN9A_A,COOL1],"A 457 MW build-out starting in H1 2027 turns rack density, cooling and power into the schedule.",True),
 ("10-crusoe","Crusoe",["P","R","C"],[POW2,COOL1,ROB1],"Spark Liquid modules and onsite power are factory-built; this page covers power, factory and cooling options.",False),
 ("11-icon","ICON",["R","B"],[ROB1],"Robotic construction at scale; this page covers construction options for new builds, with work units in several sizes.",False),
 ("12-lightmatter","Lightmatter",["D"],FIG_SAFE+[PN9A_A,PN9A_B],"Your Q1 2027 evaluation kits and a new processor and memory architecture aim at the same bottleneck: moving data faster.",True),
 ("13-ayar-labs","Ayar Labs",["D","C"],FIG_SAFE+[PN9A_A,COOL1],"Rack-scale systems make connection handling and cooling the practical limits.",True),
 ("14-penguin-solutions","Penguin Solutions",["D","C","P"],FIG_SAFE+[PN9A_A,PN9A_B,COOL1,POW2],"Rack-scale systems builders need dense racks, cooling and power as options.",True),
 ("15-bloom-energy","Bloom Energy",["P","C"],[POW2,COOL1],"Onsite power for data centers; backup and clear energy reporting can ride alongside.",False),
]

if __name__ == "__main__":
    pages = {}
    pages["TEASER-ONE-PAGE-NO-PN9A (sendable before the receipt)"] = render(page("Technical details under NDA", ["D","C","P","R","B","V"], FIG_SAFE+[PN9A_A,PN9A_B,COOL1,POW2,ROB1], pn9a_line=True), OUT/"TEASER-ONE-PAGE-v4.pdf", OUT/"TEASER-ONE-PAGE-v4.png")
    for slug, name, keys, figs, why, pa in VARIANTS:
        pages[slug] = render(page("Prepared for "+name, keys, figs, why=why, pn9a_line=pa), VAR/(slug+"-v4.pdf"), VAR/(slug+"-v4.png"))
    for k,v in pages.items(): print(v, k)
