#!/usr/bin/env python3
"""Private: rebuild CONCEPT-PRISM-OPTICAL-STACK.html and .pdf from the markdown."""
from pathlib import Path
import base64
import re
import subprocess
import markdown

ROOT = Path("/workspace/legal/09-new-ideas/prism-concept")
MD = ROOT / "CONCEPT-PRISM-OPTICAL-STACK.md"
HTML = ROOT / "CONCEPT-PRISM-OPTICAL-STACK.html"
PDF = ROOT / "CONCEPT-PRISM-OPTICAL-STACK.pdf"

FIGURES = [
    (
        "fig1-stack-side-view.png",
        "FIG. 1. Side view of a stacked memory device, with a single base source firing upward, per-layer prisms on a free-space path, metal power/ground remaining, and latching storage at the top layers. Example with eight layers shown.",
    ),
    (
        "fig2-prism-split-bounce.png",
        "FIG. 2. Single prism (example geometry): one entering beam is split into a shorter 0-path and a longer 1-path. The long path includes a bounce / folded TIR segment for timing. Dashed electrodes are option A only.",
    ),
    (
        "fig3-timing.png",
        "FIG. 3. Timing examples, not to a measured scale. (a) Skew from unequal path lengths. (b) Arrivals aligned after bounce / folded-path compensation (matching folds on the faster arm in this example). (c) Source fires only when a held top-layer value changes.",
    ),
    (
        "fig4-throughput-flip-bounce.png",
        "FIG. 4. (a) Many parallel optical channels, each a prism column (example with eight shown). (b) One source and beam carrying bits in a row over time. (c) Path-assignment flip, with a flip flag; arrival skew Δt remains. (d) Bounces on the shorter path, so the two outputs can arrive together.",
    ),
    (
        "fig5-best-mode-block.png",
        "FIG. 5. Block diagram of the preferred embodiment (best mode). A base source and path-select (110) feeds a hybrid array of about 128–256 lightly serialized channels (620). Per-layer angled prisms (210) split each beam into a shorter 0-path (430) and a longer 1-path (440), with the common bit on the short path. Both paths end at the top latching storage (300), which holds until changed, latches on arrival, and reads out on a common clock edge (610). A fire-on-change line returns to the source. Power and ground remain metal (130). Dashed blocks are options: the flip flag (530), short-path folds (540), and a thin-film lithium niobate electro-optic prism (480). This best mode is the fallback if the Section 17 variant is no good.",
    ),
    (
        "fig6-hybrid-shaft-edge.png",
        "FIG. 6. Preferred variant. (a) Side view of a 12-layer example: high-rate shaft lasers (740 / 110) in the base fire up a central shaft (120) through the lower about one-third; a transition prism (710) redirects to edge columns (720) for the upper about two-thirds; per-layer prisms (210) sit on the shaft below the handoff and on the edges above it; each layer may be assigned a wavelength (730); latching storage (300) at the top is fed from the edges; power and ground remain metal (130). (b) Fan-out schematic: few high-rate shaft lanes (740) enter the transition (710), which redirects and demultiplexes or deserializes into more side-by-side edge channels (750) that feed the top storage (300).",
    ),
    (
        "fig7-product-family-tiers.png",
        "FIG. 7. Example bandwidth per tower versus interface width for the product family. Grouped bars: commercial (8 Gb/s per bit), private advanced (11 Gb/s per bit), and military hardened (10 Gb/s per bit), at 2,000 / 2,250 / 2,500 / 2,750 / 3,000 bits. The dashed line is the JEDEC HBM4 example of 2.0 TB/s. Speeds are the same in the Section 18 alternative family and the Section 19 improved family. All values are examples under the stated rates, not measurements on a device.",
    ),
    (
        "fig8a-improved-architecture.png",
        "FIG. 8(a). Improved best-feasible version (Section 19), side view of a 12-layer example: an external comb laser (800) sits off-stack and feeds unmodulated multi-color light through a source-delivery fiber (810) to a base coupler (820); a few thin-film lithium niobate switches (830) at shaft entry perform 0/1 path-select; the tower paths are passive silicon nitride, with a central shaft in the lower about one-third, a transition prism (710) to edge columns for the upper two-thirds, per-layer angled prisms and per-layer color, and top latching storage (300); power and ground remain metal (130). The source, fiber-to-base feed, and few-switch material split are implementation options, not the conception.",
    ),
    (
        "fig8b-family-table.png",
        "FIG. 8(b). Reworked fifteen-version family (Section 19). Speeds are unchanged. In-stack power and relative build cost/complexity are engineering estimates, not measurements, under the Section 19 planning model. Private and military defaults are 16 layers; taller stacks remain an optional capacity add-on. The Section 18 family is the alternative.",
    ),
    (
        "fig9a-high-width-bandwidth.png",
        "FIG. 9(a). High-width family (Section 20): example bandwidth per tower versus logical interface width at 4,096 / 5,120 / 6,144 / 7,168 / 8,192 bits. Grouped bars: commercial (16 Gb/s per bit), private advanced (20 Gb/s per bit), and military hardened (18 Gb/s per bit). Dashed line: Samsung published HBM4E of 4 TB/s. Dotted line: 8 TB/s, an illustrative reading of “2× HBM4E” using Samsung’s 4 TB/s product figure, not a JEDEC HBM5 number. All values are engineering estimates, not measurements.",
    ),
    (
        "fig9b-high-width-family.png",
        "FIG. 9(b). High-width fifteen-version family (Section 20; now an alternative). Logical widths 4,096–8,192 bits. In-stack power, external laser power, and relative cost (C-4096 = 1.00) are engineering estimates, not measurements, under the Section 20 planning model. Military includes 20% spare lanes and hardening. The earlier 2,000–3,000-bit families remain alternatives. Section 21 is the preferred family.",
    ),
    (
        "fig10a-highest-width-bandwidth.png",
        "FIG. 10(a). Preferred nine-version family (Section 21): example bandwidth per tower versus logical interface width at 8,192 / 12,288 / 16,384 bits (entry / mid / top). Grouped bars: commercial (16 Gb/s per bit), private advanced (18 Gb/s per bit), and military hardened (17 Gb/s per bit). Dashed line: Samsung published HBM4E of 4 TB/s. Dotted line: 8 TB/s, an illustrative reading of “2× HBM4E” using Samsung’s 4 TB/s product figure, not a JEDEC HBM5 number. All values are engineering estimates, not measurements. A five-width, fifteen-version breakdown of the same range is an appendix only.",
    ),
    (
        "fig10b-highest-width-family.png",
        "FIG. 10(b). Preferred nine-version family (Section 21). Logical widths 8,192 / 12,288 / 16,384 bits. In-stack power, external laser power under the tightened (BF, 6.0 dB) path budget, and relative cost (C-8192 = 1.00) are engineering estimates, not measurements. Military includes 20% spare lanes and hardening. Under the conservative 8.8 dB budget, external laser power is about 1.90× higher. Earlier families remain alternatives.",
    ),
    (
        "fig11a-on-gpu-placement.png",
        "FIG. 11(a). Co-equal preferred placement (2) (Section 22): the optical stack mounted on a GPU, side view of an example. A GPU or processor logic die (900) at the bottom, an interlayer optical die (910) with a coupler (820) and a few thin-film lithium niobate path-select switches (830), the optical memory stack on top with a shaft-to-edge transition (710) and top latching storage (300), and an off-assembly comb laser (800) feeding the interlayer by a source-delivery fiber (810) only. Metal power and ground remain (130). Laser heat is kept off the 3D assembly; GPU heat still reaches the DRAM and is not cancelled. Placement is an implementation option, not the conception. The standalone stack (placement (1)) is FIG. 8; none of the three placements is ranked as the single best-mode placement over the others.",
    ),
    (
        "fig11b-beside-gpu-fallback.png",
        "FIG. 11(b). Co-equal preferred placement (3) (Section 22): the stack beside the GPU on an interposer. A GPU or processor logic die (900) and the optical memory stack sit on a common interposer or 2.5D substrate (920). An optical hop (930) carries the logical width in place of a classic PHY beachfront. The same off-package comb laser (800) feeds the stack base (100) by a source-delivery fiber (810) only. Top latching storage (300) is unchanged. Placement is an implementation option, not the conception. None of the three placements is ranked as the single best-mode placement over the others.",
    ),
    (
        "fig12-thermal-corrected-family.png",
        "FIG. 12. Section 23 thermally corrected nine-version family (supersedes the Section 21 headline numbers). In-stack heat per stack at the 6.0 dB budget, split into DRAM layers (roadmap-class energy), light absorbed in the stack, top latch and readout clock, and base-die path-select drivers, after implementation option 1 (no SerDes/TIA/CDR in the memory layers; one optical channel per logical bit; photodiode-driven top latch). Black marks: the same at research-class DRAM energy. Dashed lines: ~75 W HBM4-class envelope and ~160 W advanced-cooling projection. Per-bit rates unchanged (16 / 18 / 17 Gb/s). Engineering estimates, not measurements; the implementation options are not the conception.",
    ),
    (
        "fig13-width-vs-heat.png",
        "FIG. 13. Logical width versus estimated in-stack heat at unchanged per-bit rates (Section 23), roadmap-class DRAM energy, implementation option 1, 6.0 dB budget. 14,000 and 15,000 bits (the question) and 16,384 bits exceed ~160 W and are kept as future / roadmap embodiments. Engineering estimates, not measurements.",
    ),
    (
        "fig14-heat-levers.png",
        "FIG. 14. Section 23.11 speed-neutral heat levers (implementation options, not the conception). Bars: estimated in-stack heat per version before (Section 23.4), after two-sided cooling + hybrid bonding + an off-stack electro-optic switch die, and after adding fine-grained DRAM banks (optimistic, may double-count roadmap gains). Lines: calibrated cooling ceiling before (single-sided, MR-MUF, ~74 W) and after (~125 W). Per-bit rates unchanged; 6.0 dB budget; roadmap-class DRAM energy. Engineering estimates, not measurements.",
    ),
    (
        "fig15-lever-combos.png",
        "FIG. 15. Section 23.13 combinations of speed-neutral thermal levers on top of a+b+d (implementation options, not the conception). Left: estimated cooling ceiling per combo (45 K rise). Right: largest feasible bandwidth today (today's DRAM energy, Commercial at 16 Gb/s) versus HBM4E ~4.1 TB/s, and the number of the nine 2035-DRAM family versions (8,192/10,240/12,288 bits at C16/P18/M17) that come out feasible. S3 (copper thermal pillars + copper/vapor-chamber base + diamond spreader) is the recommended sellable combo. Engineering estimates, not measurements.",
    ),
    (
        "fig16-max-width.png",
        "FIG. 16. Section 23.14. (a) Maximum width per line that stays feasible (at least 15 % thermal margin, feasible link at 6.0 dB) at full lane rates (Commercial 16, Private 18, Military 17 Gb/s), in 512-bit steps, for today's and 2035 roadmap DRAM energy, under cooling combos S3 and S5. (b), (c) Tiered headline family for Gen-1 (today's DRAM) and Gen-2 (2035 DRAM): at every tier Commercial < Military < Private on both bits and TB/s; labels give bits and cooling combo (S3, S5, S6, P1). Cooling combos are implementation options, not the conception. Military bars belong to the separate military application. Engineering estimates, not measurements.",
    ),
    (
        "fig17-laser-gating.png",
        "FIG. 17. Section 23.15: the latch-coordinated laser gating (light emitted only when the data on a path changes; dark while the top latch holds). Estimated package power per stack including the external laser versus data-change activity, for the Premium models of the tiered family. Solid: bursty traffic (per-lane SOA gating in about 1 ns windows plus whole-comb gating during idle periods). Dashed: random traffic. Gating hardware is an implementation option. Engineering estimates, not measurements.",
    ),
]

CSS = r'''
@page { size: letter; margin: 0.7in 0.7in 0.75in 0.7in; }
html, body { background: #fff; color: #111; }
body {
  font-family: "Liberation Serif", "Times New Roman", Times, serif;
  font-size: 11pt;
  line-height: 1.35;
  max-width: 7.3in;
  margin: 0 auto;
  padding: 0;
}
.banner {
  border: 1.5pt solid #000;
  padding: 6pt 10pt;
  margin: 0 0 14pt 0;
  font-size: 9.5pt;
  font-family: "Liberation Sans", Arial, Helvetica, sans-serif;
  text-align: center;
}
.banner strong { letter-spacing: 0.04em; }
h1 { font-size: 16pt; margin: 0 0 4pt 0; line-height: 1.2; page-break-after: avoid; }
h1 + p { margin-top: 0; }
h2 { font-size: 13pt; margin: 16pt 0 6pt 0; page-break-after: avoid; border-bottom: 0.6pt solid #000; padding-bottom: 2pt; }
h3 { font-size: 11.5pt; margin: 12pt 0 4pt 0; page-break-after: avoid; }
p { margin: 0 0 7pt 0; }
li { margin: 0 0 3pt 0; }
ul { margin: 0 0 8pt 1.2em; padding: 0; }
ol { margin: 0 0 8pt 2.3em; padding: 0; }
table { border-collapse: collapse; width: 100%; margin: 0 0 10pt 0; font-size: 7.8pt; page-break-inside: avoid; }
th, td { border: 0.6pt solid #222; padding: 2pt 3pt; vertical-align: top; text-align: left; }
th { background: #f0f0f0; font-weight: bold; }
hr { border: none; border-top: 0.6pt solid #000; margin: 14pt 0; }
a { color: #111; }
.eq { text-align: center; margin: 8pt 0; font-size: 11.5pt; }
.math { font-style: italic; }
figure.drawing { margin: 10pt 0 14pt 0; page-break-inside: avoid; text-align: center; }
figure.drawing img { max-width: 100%; max-height: 7.35in; height: auto; border: 0.4pt solid #888; }
figcaption { font-size: 9.5pt; margin-top: 4pt; text-align: left; }
code, pre { font-family: "Liberation Mono", "Courier New", monospace; font-size: 8.5pt; }
'''



def tex_to_html(s: str) -> str:
    """Limited TeX-ish to HTML for this document's equations only."""
    s = s.strip()
    s = s.replace(r"\,", " ")
    s = s.replace(r"\times", "×")
    s = s.replace(r"\approx", "≈")
    s = s.replace(r"\Delta", "Δ")
    s = s.replace(r"\theta", "θ")
    s = s.replace(r"\circ", "°")
    s = s.replace(r"\sqrt{2}", "√2")
    s = s.replace(r"\sqrt", "√")
    s = s.replace(r"\min", "min")
    s = s.replace(r"\cos", "cos")
    s = s.replace(r"\arcsin", "arcsin")
    s = s.replace(r"{,}", ",")
    s = re.sub(r"\\frac\{([^{}]+)\}\{([^{}]+)\}", r"\1 / \2", s)
    s = re.sub(r"\\text\{([^{}]+)\}", r"\1", s)
    s = re.sub(r"\^\{([^{}]+)\}", r"<sup>\1</sup>", s)
    s = re.sub(r"\^([0-9°]+)", r"<sup>\1</sup>", s)
    s = re.sub(r"_\{([^{}]+)\}", r"<sub>\1</sub>", s)
    s = re.sub(r"_([A-Za-z0-9]+)", r"<sub>\1</sub>", s)

    # Protect HTML tags we just inserted, using digit-only tokens (no letters).
    tags = []
    def hold(m):
        tags.append(m.group(0))
        return f"«{len(tags)}»"
    s = re.sub(r"</?(?:em|sub|sup)>", hold, s)

    reserved = {"min", "cos", "arcsin", "extra", "low", "high", "rx"}
    def ital_word(m):
        w = m.group(0)
        if w in reserved:
            return w
        return f"<em>{w}</em>"
    s = re.sub(r"[A-Za-z]+", ital_word, s)
    for k, tag in enumerate(tags, start=1):
        s = s.replace(f"«{k}»", tag)

    # Join adjacent single-letter italics: n L -> nL (matches prior typography)
    s = re.sub(r"</em>\s+<em>", "", s)
    s = re.sub(r" +", " ", s)
    # tidy "Δ t" to "Δt" and similar
    s = s.replace("Δ <em>t</em>", "Δ<em>t</em>")
    return s.strip()


def display_eq_html(inner: str) -> str:
    return f'<p class="eq">{tex_to_html(inner)}</p>'


def inline_eq_html(inner: str) -> str:
    return f"<span class='math'>{tex_to_html(inner)}</span>"


def protect_math(md: str):
    displays = []
    inlines = []

    def _disp(m):
        displays.append(m.group(1))
        return f"@@DISP{len(displays)-1}@@"

    def _inl(m):
        inlines.append(m.group(1))
        return f"@@INL{len(inlines)-1}@@"

    md = re.sub(r"\\\[(.*?)\\\]", _disp, md, flags=re.S)
    md = re.sub(r"\\\((.*?)\\\)", _inl, md, flags=re.S)
    return md, displays, inlines

def restore_math(html: str, displays, inlines) -> str:
    for i, inner in enumerate(displays):
        html = html.replace(f"@@DISP{i}@@", display_eq_html(inner))
        # markdown may wrap the placeholder in <p>
    # Unwrap <p> around eq if markdown wrapped the placeholder
    html = re.sub(r"<p>\s*(<p class=\"eq\">.*?</p>)\s*</p>", r"\1", html, flags=re.S)
    for i, inner in enumerate(inlines):
        html = html.replace(f"@@INL{i}@@", inline_eq_html(inner))
    return html

def fig_html(path: Path, caption: str) -> str:
    b64 = base64.b64encode(path.read_bytes()).decode("ascii")
    return (
        f'<figure class="drawing"><img src="data:image/png;base64,{b64}" alt="{caption}"/>'
        f"<figcaption>{caption}</figcaption></figure>\n"
    )

def insert_figures(html: str) -> str:
    block = "\n".join(fig_html(ROOT / fn, cap) for fn, cap in FIGURES)
    # Place after section 4, before section 5. The converter will have <h2>5. Detailed description</h2>
    marker = "<h2>5. Detailed description</h2>"
    if marker not in html:
        raise SystemExit("cannot find section 5 heading in HTML")
    # Also a <hr> often sits just before it
    html = html.replace(marker, block + marker, 1)
    return html

def drop_leading_h1_duplicate(html: str) -> str:
    # The markdown starts with "# Written concept / invention disclosure"
    # We keep it as h1. Good.
    return html

def main():
    md = MD.read_text()
    # Strip nothing; convert from the title down
    md, displays, inlines = protect_math(md)
    body = markdown.markdown(
        md,
        extensions=["tables", "sane_lists", "smarty"],
        output_format="html",
    )
    body = restore_math(body, displays, inlines)
    body = insert_figures(body)
    body = drop_leading_h1_duplicate(body)

    # markdown turns **Status:** into <strong> inside a p - fine
    # First heading is h1 from "# Written concept..."
    html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"/><title>Written concept — Prism optical stack — the project — CONFIDENTIAL</title><style>{CSS}</style></head><body><div class="banner"><strong>CONFIDENTIAL</strong> — Private written concept &nbsp;|&nbsp; the project &nbsp;|&nbsp; 12 November 2026, America/Los_Angeles &nbsp;|&nbsp; Not filed, not for publication, not a legal opinion</div>
{body}
</body></html>
"""
    HTML.write_text(html)
    print("wrote", HTML, "bytes", HTML.stat().st_size)

    cmd = [
        "google-chrome",
        "--headless=new",
        "--no-sandbox",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={PDF}",
        f"file://{HTML}",
    ]
    r = subprocess.run(cmd, capture_output=True, text=True)
    # chrome often logs to stderr even on success
    Path("/tmp/chrome-pdf.log").write_text((r.stdout or "") + "\n" + (r.stderr or ""))
    if r.returncode != 0:
        raise SystemExit(f"chrome failed {r.returncode}: {r.stderr[-2000:]}")
    if not PDF.exists() or PDF.stat().st_size < 10000:
        raise SystemExit(f"pdf missing or tiny: {PDF} {PDF.stat().st_size if PDF.exists() else 0}")
    print("wrote", PDF, "bytes", PDF.stat().st_size)

if __name__ == "__main__":
    main()
