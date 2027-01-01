"""Generates the 4 USPTO-style schematic sheets for the Rev 6 Drawer-Free Hex Diamond Console and Ecosystem.
Run: python3 generate_all.py   (matplotlib + numpy). Output: 2400 x 1600 px PNGs next to this script."""
import os, re, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.getcwd())
import lib, fig1, fig2, fig3, fig4
jobs = [("FIG_1_console_rev6_internal_cutaway.png", lambda: fig1.make()),
        ("FIG_2_console_3sizes_rear_io_dock.png", lambda: fig2.make()),
        ("FIG_3_controller_morph_unified_2d.png", lambda: fig3.make()[0]),
        ("FIG_4_handheld_and_forearm_holsters.png", lambda: fig4.make())]
problems = 0
for name, fn in jobs:
    lib.ALL_TEXT.clear()
    S = fn()
    bad = S.save(name)
    texts = list(lib.ALL_TEXT)
    banned = [t for t in texts if re.search(r"\b(ok|cleared|file-ready|covered)\b|nothing is missing|at the ceiling", t, re.I)]
    dashes = [t for t in texts if re.search("[\u2012\u2013\u2014\u2015\u2212]", t) or any(ord(ch) > 127 for ch in t)]
    print(name, "overlap/out-of-frame:", bad, "banned:", banned, "dash/non-ascii:", dashes)
    problems += len(bad) + len(banned) + len(dashes)
print("TOTAL PROBLEMS", problems)
