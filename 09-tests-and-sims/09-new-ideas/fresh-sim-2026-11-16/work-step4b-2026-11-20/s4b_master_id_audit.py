#!/usr/bin/env python3
"""Verbatim inclusion audit: every id .. has a header line in the words master; addenda map ..."""
import re, glob, collections
L = open("/workspace/legal/WORDS-MASTER.txt", encoding="utf-8").read().split("\n")
ids = collections.Counter()
for l in L:
    if l.startswith("["):
        h = l[:300]; found = set()
        for pat in (r"\bt(\d{3,4})u:", r"\[t(\d{3,4})u ", r"\] t(\d{3,4})u", r", t(\d{3,4})u[,\]]"):
            found |= {int(x) for x in re.findall(pat, h)}
        for x in found: ids[x] += 1
miss = [i for i in range(1273, 1693) if i not in ids]
dups = sorted(i for i in range(1273, 1693) if ids[i] > 1)
add = "".join(open(f).read() for f in glob.glob("VERBATIM-ADDENDUM-*.md"))
unmapped = [i for i in range(1648, 1693) if f"t{i}u" not in add]
print(f"master missing -: {miss}\nduplicate headers: {dups}\naddenda unmapped -: {unmapped}")
