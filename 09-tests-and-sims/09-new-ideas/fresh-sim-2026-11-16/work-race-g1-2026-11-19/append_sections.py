#!/usr/bin/env python3
"""Idempotently appends the supermax section to the group-2 and nuclear reports (marker-based)."""
import sys, os, io
HERE = os.path.dirname(os.path.abspath(__file__)); FS = os.path.dirname(HERE); sys.path.insert(0, HERE)
import report_add as RA
def app(path, domains, title, marker):
    t = open(path).read()
    if marker in t: t = t.split(marker)[0].rstrip("\n") + "\n"
    o = []; RA.sec_supermax(o.append, domains, title); t += "\n" + marker + "\n" + "\n".join(o) + "\n"
    open(path, "w").write(t)
app(FS + "/ALL-INVENTIONS-RACE-GROUP2-2026-11-19.md", ("ppa", "g2"), "Supermax-ceiling pass (phase 2, ): original six and materials", "<!-- supermax-section -->")
app(FS + "/NUCLEAR-RACE-2026-11-19.md", ("nuc",), "Supermax-ceiling pass (phase 2, ): nuclear items (kept separate)", "<!-- supermax-section -->")
print("appended")
