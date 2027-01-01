#!/usr/bin/env python3
"""Second Crossref batch: DOIs introduced in this pass. Output citation_crossref2.json"""
import urllib.request, json, time
H = {"User-Agent": "citation-check/1.0"}
DOIS = ["10.1051/0004-6361/202346844", "10.3847/2041-8213/acdd02", "10.1093/mnras/stab3418", "10.1051/0004-6361/202142841", "10.1103/PhysRevLett.120.141101", "10.1103/PhysRevLett.119.231101",
        "10.3847/2041-8213/acdac6", "10.1103/PhysRevLett.98.021101", "10.1103/PhysRevLett.100.041101", "10.1103/PhysRevLett.93.261101", "10.1103/PhysRevLett.103.131101",
        "10.1016/s0370-2693(01)00217-9", "10.1088/1361-6382/aa8f7a", "10.1093/mnras/stz2857", "10.1103/PhysRevLett.135.011802", "10.1126/science.1261381", "10.1086/587859", "10.3390/universe7020034",
        "10.1088/2058-9565/abf719", "10.1051/0004-6361/201833910", "10.1103/PhysRevLett.128.212503", "10.1140/epja/i2014-14148-0", "10.1016/j.ppnp.2008.08.002"]
out = {}
for d in DOIS:
    try:
        r = urllib.request.urlopen(urllib.request.Request("https://api.crossref.org/works/" + d, headers=H), timeout=30); m = json.load(r)["message"]
        t = " ".join(m["title"][0].split()); out[d] = dict(title=t[:140], first_author=(m.get("author") or [{}])[0].get("family"), container=(m.get("container-title") or [None])[0], vol=m.get("volume"), page=m.get("page") or m.get("article-number"), year=m["issued"]["date-parts"][0][0])
    except Exception as e: out[d] = dict(error=str(e)[:80])
    print(d, out[d]); time.sleep(1.2)
json.dump(out, open("citation_crossref2.json", "w"), indent=1)
