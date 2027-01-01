#!/usr/bin/env python3
"""Educational CPU / qubit explainer. GENERAL PUBLIC BACKGROUND.
NOT an invention of the project. NOT part of the filing.
Includes a coverage overlay pointing each ordinary part to the already-
recorded features (COVERED / PARTLY / GAP). 17 Nov 2026, America/Los_Angeles.
"""
from __future__ import annotations

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle

plt.rcParams["text.parse_math"] = False

OUT = Path(__file__).resolve.parent
PDF = OUT / "CPU-QUBIT-EXPLAINER.pdf"
BANNER = "GENERAL PUBLIC BACKGROUND  —  NOT AN INVENTION OF the project  —  NOT PART OF THE FILING"

# distinct from patent black-line sheets
INK = "#1a1a1a"
RULE = "#333333"
BANNER_BG = "#3b1f1f"
BANNER_FG = "#fff8f0"
COVERED = "#1b5e20"
PARTLY = "#8a5a00"
GAP = "#8b1e1e"
BOX_FILL = "#f4f1ea"
BOX_EDGE = "#222222"
NOTE_BG = "#eef3ea"
GAP_BG = "#f7eeee"
PART_BG = "#f7f1e3"


def letter:
    f = plt.figure(figsize=(8.5, 11.0), facecolor="white")
    a = f.add_axes([0, 0, 1, 1])
    a.set_xlim(0, 85)
    a.set_ylim(0, 110)
    a.axis("off")
    a.set_facecolor("white")
    # banner
    a.add_patch(Rectangle((0, 104.2), 85, 5.8, facecolor=BANNER_BG, edgecolor="none"))
    a.text(42.5, 107.8, "EDUCATIONAL EXPLAINER  ·  CPU AND QUBIT PARTS IN PLAIN WORDS",
           ha="center", va="center", fontsize=8.5, color=BANNER_FG, weight="bold")
    a.text(42.5, 105.6, BANNER,
           ha="center", va="center", fontsize=6.4, color=BANNER_FG)
    a.text(42.5, 3.2,
           "Private study copy. Not a patent drawing. Not a filing. 17 November 2026, America/Los_Angeles (PT).",
           ha="center", va="center", fontsize=6.2, color="#333")
    return f, a


def rbox(a, x, y, w, h, title, sub=None, fill=BOX_FILL, lw=1.0, ls="-"):
    a.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="square,pad=0",
                               facecolor=fill, edgecolor=BOX_EDGE, linewidth=lw, linestyle=ls))
    a.text(x + w / 2, y + h - 1.6 if sub else y + h / 2, title,
           ha="center", va="center", fontsize=7.2, color=INK, weight="bold")
    if sub:
        a.text(x + w / 2, y + h / 2 - 0.4, sub,
               ha="center", va="center", fontsize=6.0, color=INK)


def arr(a, x1, y1, x2, y2):
    a.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=9,
                                lw=0.8, color=RULE, shrinkA=0, shrinkB=0))


def tag(a, x, y, kind):
    color = {"COVERED": COVERED, "PARTLY": PARTLY, "GAP": GAP}[kind]
    a.text(x, y, kind, ha="left", va="center", fontsize=6.3, color=color, weight="bold")


def part_row(a, y, name, mark, explain, plugin):
    bg = {"COVERED": NOTE_BG, "PARTLY": PART_BG, "GAP": GAP_BG}[mark]
    a.add_patch(Rectangle((6, y - 3.55), 73, 7.2, facecolor=bg, edgecolor="#cccccc", linewidth=0.4))
    a.text(7.0, y + 2.15, name, ha="left", va="center", fontsize=7.3, color=INK, weight="bold")
    tag(a, 28.5, y + 2.15, mark)
    a.text(7.0, y + 0.15, explain, ha="left", va="center", fontsize=6.3, color=INK)
    a.text(7.0, y - 1.85, "Where your existing pieces could plug in: " + plugin,
           ha="left", va="center", fontsize=6.15, color="#222")


def page_cpu:
    f, a = letter
    a.text(42.5, 102.2, "Diagram 1. A generic CPU (ordinary public background, not the invention)",
           ha="center", va="center", fontsize=9.0, color=INK, weight="bold")
    a.text(42.5, 100.4, "This is how a typical computer processor is usually described in textbooks. It is not a drawing of the chip.",
           ha="center", va="center", fontsize=6.5, color="#333")

    # layout of generic CPU
    rbox(a, 32, 91.0, 21, 6.4, "Control unit", "fetch and decode")
    rbox(a, 58, 91.0, 16, 6.4, "Clock", "keeps steps in time")
    rbox(a, 11, 79.5, 28, 8.8, "Cores", "each core has an ALU\nand registers inside it")
    rbox(a, 42, 79.5, 16, 8.8, "Cache\nL1 / L2 / L3", "nearby fast memory")
    rbox(a, 61, 79.5, 16, 8.8, "Memory\ncontroller", "talks to main memory")
    rbox(a, 11, 70.0, 18, 6.6, "Interconnect", "on-chip wiring")
    rbox(a, 32, 70.0, 18, 6.6, "I/O", "links to the outside")
    rbox(a, 53, 70.0, 12, 6.6, "Power")
    rbox(a, 67, 70.0, 10, 6.6, "Cooling", "often a fan")
    arr(a, 42.5, 91.0, 25, 88.4)
    arr(a, 58, 93.5, 53, 88.4)
    arr(a, 39, 79.5, 39, 76.7)
    arr(a, 50, 84.0, 61, 84.0)
    arr(a, 20, 79.5, 20, 76.7)

    a.text(42.5, 67.6, "Each part, in plain words, plus a coverage mark against the already-recorded features.",
           ha="center", va="center", fontsize=6.6, color="#333")

    rows = [
        (63.6, "Cores", "GAP",
         "The engines that run instructions. The owner has not described an instruction set or a pipeline of the.",
         "The package (claim 14; Use 8) wraps an open or licensed core. A new core is question Q1."),
        (55.8, "ALU", "GAP",
         "The arithmetic and logic unit does the adding, subtracting, and comparing inside a core.",
         "Not described. That is question Q2. Nothing was invented here."),
        (48.0, "Registers", "PARTLY",
         "Tiny, closest storage that a core uses while it works on a value.",
         "HoldGate and side-of-stack latches already hold a value until changed, as a fast buffer (claims 1-5). Not an ISA register file."),
        (40.2, "Cache (L1 / L2 / L3)", "PARTLY",
         "Smaller, faster memory layers close to the cores, then larger layers behind them.",
         "Side latches as a fast buffer; memory towers as optical memory. No L1/L2/L3 design of the. Question Q3."),
        (32.4, "Control unit", "PARTLY",
         "Fetches each instruction and decides what the core should do next.",
         "The compare-and-update memory controller (claims 1-3) is not instruction decode."),
        (24.6, "Memory controller", "COVERED",
         "The part that moves data between the cores and main memory.",
         "Processor plus the optical memory and hold-until-change path (claims 1-3, 9, 14)."),
        (16.8, "Interconnect and I/O", "COVERED",
         "On-chip links, and the paths that go off the chip to the rest of the system.",
         "TwinPath, optical lanes, shutters, cycler, flood-gate steering, and optical I/O (claims 4-5, 48-52, 162, 169-172)."),
        (9.0, "Power, clock, and cooling", "COVERED / PARTLY",
         "Power feeds the chip. A clock keeps steps in time. Cooling (often a fan) takes heat away.",
         "Fanless cooling and power hook-ups are COVERED (claims 159-190, 196-197). Optical timing is only PARTLY a clock (Q4)."),
    ]
    # last row uses a combined mark - tag needs exact key. I'll draw this last row manually if needed.
    for y, name, mark, exp, plug in rows[:-1]:
        part_row(a, y, name, mark, exp, plug)
    # last row special
    y, name, mark, exp, plug = rows[-1]
    a.add_patch(Rectangle((6, y - 3.55), 73, 7.2, facecolor=PART_BG, edgecolor="#cccccc", linewidth=0.4))
    a.text(7.0, y + 2.15, name, ha="left", va="center", fontsize=7.3, color=INK, weight="bold")
    a.text(28.5, y + 2.15, "COVERED", ha="left", va="center", fontsize=6.3, color=COVERED, weight="bold")
    a.text(40.5, y + 2.15, "/  PARTLY (clock)", ha="left", va="center", fontsize=6.3, color=PARTLY, weight="bold")
    a.text(7.0, y + 0.15, exp, ha="left", va="center", fontsize=6.3, color=INK)
    a.text(7.0, y - 1.85, "Where your existing pieces could plug in: " + plug,
           ha="left", va="center", fontsize=6.15, color="#222")

    a.text(7.2, 4.8, "Page 1 of 3. Full cites: CPU-QUBIT-COVERAGE-TEST-2026-11-17.md. The fanless package is in CONCEPT section 29 and claims 196-199.",
           ha="left", va="center", fontsize=6.0, color="#333")
    return f


def page_qubit:
    f, a = letter
    a.text(42.5, 102.2, "Diagram 2. A generic qubit system (ordinary public background, not the invention)",
           ha="center", va="center", fontsize=9.0, color=INK, weight="bold")
    a.text(42.5, 100.4, "This is how a typical lab quantum computer is usually described. It is not a drawing of a qubit the owner invented. The owner has not invented one.",
           ha="center", va="center", fontsize=6.4, color="#333")

    rbox(a, 8, 86.0, 32, 10.5, "Control electronics", "ordinary computers that send\ncontrol signals and collect data")
    rbox(a, 46, 86.0, 31, 10.5, "Error correction", "software or firmware that\ntries to fix qubit mistakes")
    rbox(a, 8, 73.0, 32, 9.5, "Control lines", "wires or optical paths into\nthe cold system")
    rbox(a, 46, 73.0, 31, 9.5, "Readout", "sensors that ask what\nstate a qubit is in")
    # fridge dashed
    a.add_patch(Rectangle((14, 56.5), 57, 13.8, fill=False, edgecolor=BOX_EDGE, linestyle="--", linewidth=1.1))
    a.text(42.5, 68.6, "Dilution fridge  (very cold box)", ha="center", va="center", fontsize=7.2, color=INK, weight="bold")
    rbox(a, 27, 58.2, 31, 7.6, "Qubits", "the quantum bits themselves\n(many possible kinds)")
    arr(a, 24, 86.0, 24, 82.6)
    arr(a, 24, 73.0, 24, 70.0)
    arr(a, 61, 73.0, 50, 65.8)
    arr(a, 42.5, 86.0, 42.5, 70.4)

    a.text(42.5, 54.6, "Each part, in plain words, plus a coverage mark against the already-recorded features.",
           ha="center", va="center", fontsize=6.6, color="#333")

    rows = [
        (50.0, "Qubit types", "GAP",
         "The actual quantum bits (superconducting, trapped-ion, photonic, spin, or other kinds).",
         "The owner has not described a qubit. Optical paths of the are classical or optical signaling, not a qubit. Question Q6."),
        (42.2, "Control lines", "PARTLY",
         "The paths that carry pulses or light into the cold system to steer the qubits.",
         "The lanes, TwinPath, gating, shutters, and flood-gate can signal into a third-party rack. Not qubit-drive physics."),
        (34.4, "Readout", "PARTLY",
         "The sensors and circuits that read what state a qubit is in, then hand that to ordinary electronics.",
         "The detectors and HoldGate compare/update can sit in a classical data path (claims 1-3). Not qubit-state readout."),
        (26.6, "Dilution fridge", "PARTLY",
         "A very cold refrigerator that keeps many qubit types at the temperature they need.",
         "Section 11.4 already covers running the path or latches next to a cryogenic system. No fridge design. Question Q8."),
        (18.8, "Error correction", "GAP",
         "Methods that detect and fix qubit errors so a calculation can finish usefully.",
         "Not described. Classical HoldGate and gating are not quantum error correction. Question Q7."),
        (11.0, "Control electronics", "COVERED",
         "The ordinary computers, racks, and memory that drive the system and store results.",
         "Quantum-control-rack use of the fanless all-techniques package (item 24; CONCEPT section 29; claim 198). No qubit is claimed."),
    ]
    for y, name, mark, exp, plug in rows:
        part_row(a, y, name, mark, exp, plug)

    a.text(7.2, 4.8, "Page 2 of 3. This page is public background plus a coverage overlay. It is not a filing figure of a qubit or a fridge.",
           ha="left", va="center", fontsize=6.0, color="#333")
    return f


def page_verdict:
    f, a = letter
    a.text(42.5, 101.8, "What the coverage test found, in short",
           ha="center", va="center", fontsize=10.0, color=INK, weight="bold")
    a.text(42.5, 99.6, "Asked at 2:47-, 17 Nov 2026: invent first from all of the words; maybe skip the fan; find out if on record to lift a figure; apply every technique and keep it the.",
           ha="center", va="center", fontsize=6.3, color="#333")

    # three verdict boxes
    a.add_patch(Rectangle((6, 82.0), 73, 14.8, facecolor=NOTE_BG, edgecolor=COVERED, linewidth=1.0))
    a.text(8, 94.6, "the owner does NOT need new words for:", ha="left", va="center", fontsize=8.0, color=COVERED, weight="bold")
    a.text(8, 87.6,
           "• A fanless all-techniques optical CPU package around an open or licensed core,\n"
           "  using the memory, links, timing, shapes, materials, pumps, flood gates, and scale range,\n"
           " and using unused fan volume only for uses the owner already named (save power, charge a top piece,\n"
           "  a pump or hollow-core assist, or another already-described element).\n"
           "• Using that same package as quantum-rack control, memory, timing, and cooling electronics.",
           ha="left", va="center", fontsize=6.5, color=INK)

    a.add_patch(Rectangle((6, 68.6), 73, 11.6, facecolor=GAP_BG, edgecolor=GAP, linewidth=1.0))
    a.text(8, 77.8, "He WOULD need new words only if required:", ha="left", va="center", fontsize=8.0, color=GAP, weight="bold")
    a.text(8, 72.4,
           "A CPU core of the, an ALU, a named register file or L1/L2/L3 design, a core clock tree,\n"
           "a further use of the unused fan volume, a qubit of the, a quantum error-correction method,\n"
           "or a dilution fridge. Those are questions Q1-Q8. No design for them was invented here.",
           ha="left", va="center", fontsize=6.5, color=INK)

    a.add_patch(Rectangle((6, 59.6), 73, 7.4, facecolor=PART_BG, edgecolor=PARTLY, linewidth=1.0))
    a.text(8, 64.8, "Does the owner have to lift a new CPU-core or qubit figure?", ha="left", va="center", fontsize=8.0, color=PARTLY, weight="bold")
    a.text(8, 61.6,
           "No, not unless the owner later describes a core or a qubit in the words. Existing figures plus FIG. 46-48\n"
           "and this educational explainer are enough for what is already the. This PDF is not a filing drawing.",
           ha="left", va="center", fontsize=6.5, color=INK)

    a.text(8, 56.6, "Questions (answer in the words only if required them in the drafts; leave blank to keep them out)",
           ha="left", va="center", fontsize=7.4, color=INK, weight="bold")
    qs = [
        "Q1. Do you want to invent your own CPU core (instruction set, fetch and decode, a pipeline)?",
        "Q2. Do you want to invent your own arithmetic / logic unit?",
        "Q3. Do you want a named architectural register file or a named L1 / L2 / L3 cache design of yours?",
        "Q4. Do you want your own processor-core clock tree or clock generator, beyond your optical timing?",
        "Q5. Besides the already-named uses, is there a further use of the unused fan volume you want to name?",
        "Q6. Do you want to invent your own qubit (name the kind, in your own words)?",
        "Q7. Do you want to invent your own quantum error-correction method?",
        "Q8. Do you want to invent your own dilution fridge or cryostat?",
    ]
    y = 53.8
    for q in qs:
        a.text(8, y, q, ha="left", va="center", fontsize=6.5, color=INK)
        y -= 2.35

    a.text(8, 33.0, "Where to read more (the drafts, not this explainer)", ha="left", va="center", fontsize=7.4, color=INK, weight="bold")
    a.text(8, 26.6,
           "• Coverage test, with cites:  CPU-QUBIT-COVERAGE-TEST-2026-11-17.md\n"
           "• Fanless all-techniques package and quantum-rack build:  CONCEPT section 29; claims 196-199\n"
           "• Scale ranges:  CONCEPT section 28; SCALE-RANGES-2026-11-17.md; claims 184-195; FIG. 46-47\n"
           "• Review-copy fanless / quantum-rack figure (the combinations):  FIG. 48 in DRAWINGS-V8-ADDENDUM.pdf\n"
           "• Questions also listed in:  CHOICES-2026-11-17.md",
           ha="left", va="center", fontsize=6.5, color=INK)

    a.text(8, 17.2,
           "How to tell this file from the patent drawings: this explainer has a dark red banner, color coverage marks,\n"
           "and textbook diagrams of a generic CPU and a generic qubit system. The review-copy patent figures are black\n"
           "line art labeled FIG. 1 through FIG. 48. Do not attach this explainer to a filing.",
           ha="left", va="center", fontsize=6.5, color=INK)

    a.text(7.2, 4.8, "Page 3 of 3. Nothing in this file is a restriction election, an offer, or a waiver. Nothing was filed.",
           ha="left", va="center", fontsize=6.0, color="#333")
    return f


def main:
    pages = [page_cpu, page_qubit, page_verdict]
    with PdfPages(PDF) as pp:
        for i, f in enumerate(pages, 1):
            png = OUT / f"CPU-QUBIT-EXPLAINER-p{i}.png"
            f.savefig(png, format="png", dpi=160, facecolor="white")
            pp.savefig(f)
            plt.close(f)
            print("wrote", png.name)
    print("wrote", PDF)


if __name__ == "__main__":
    main
