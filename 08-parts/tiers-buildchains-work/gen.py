import sys
sys.path.insert(0, "/workspace/tiers-buildchains-work")
from common import *
from content import *
res = {}
res["PN3467"] = build("PN3467", PN3467, 43, hdr_docket("MYSTERIUM-FIL-PN3467"), ftr_center, M_FIL)
for sz, ld in [(12, 15.6), (11, 14.0), (10.5, 13.2)]:
    res["FS1519_%s" % sz] = build("FS1519_%s" % sz, FS1519, 99, hdr_docket("MYSTERIUM-FIL-FS1519"), ftr_center, M_FIL, size=sz, leading=ld)
    res["PN8_%s" % sz] = build("PN8_%s" % sz, PN8, 99, hdr_docket("MYSTERIUM-FIL-PN8-343"), ftr_center, M_FIL, size=sz, leading=ld)
res["V385"] = build("V385", V385, 14, hdr_none, hdr_none, M_385, size=11.5, leading=16.7)
for k, v in res.items(): print(k, v)
