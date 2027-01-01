#!/usr/bin/env python3
"""Verify DOIs / citations with the Crossref API. Output citation_crossref.json"""
import urllib.request, urllib.parse, json, time
H = {"User-Agent": "Mozilla/5.0 (citation check; mailto:none)"}
def get(u): return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=30))
DOIS = ["10.1016/j.physletb.2010.04.066", "10.3847/2041-8213/acdac6", "10.1103/PhysRevX.8.021021", "10.1140/epjc/s10052-010-1470-8",
        "10.1038/s41586-020-2649-2", "10.1038/s41592-019-0686-2", "10.1038/nature01997", "10.1103/PhysRevLett.124.101101", "10.1103/PhysRevLett.123.031101",
        "10.1086/587859", "10.1126/science.1261381", "10.1103/PhysRevLett.129.121102"]
QUERIES = ["LZ dark matter search results 4.2 tonne-years Physical Review Letters 135 011802 2025", "Hofmann Muller Relativistic tests with lunar laser ranging Classical and Quantum Gravity 35 035015",
           "Broussard New search for mirror neutrons at HFIR Physical Review Letters 128 212503", "Berezhiani Comelli Villante The early mirror universe: inflation, baryogenesis, nucleosynthesis and dark matter Physics Letters B 503 362",
           "Bertotti Iess Tortora A test of general relativity using radio links with the Cassini spacecraft", "Zhang Muller Biskupek lunar laser ranging galactic dark matter acceleration",
           "Beane Davoudi Savage Constraints on the universe as a numerical simulation", "Kapner Cook Adelberger Tests of the gravitational inverse-square law below the dark-energy length scale",
           "Adelberger Gundlach Heckel Hoedl Schlamminger Torsion balance experiments: a low-energy frontier of particle physics"]
out = {}
for d in DOIS:
    try:
        m = get("https://api.crossref.org/works/" + d)["message"]; out[d] = dict(title=m["title"][0], first_author=m["author"][0].get("family") if m.get("author") else None, container=(m.get("container-title") or [None])[0], vol=m.get("volume"), page=m.get("page") or m.get("article-number"), year=m["issued"]["date-parts"][0][0])
    except Exception as e: out[d] = dict(error=str(e))
    print(d, out[d]); time.sleep(0.5)
for q in QUERIES:
    try:
        it = get("https://api.crossref.org/works?rows=3&query.bibliographic=" + urllib.parse.quote(q))["message"]["items"]
        out["Q:" + q] = [dict(doi=m["DOI"], title=m["title"][0] if m.get("title") else None, first_author=m["author"][0].get("family") if m.get("author") else None, container=(m.get("container-title") or [None])[0], vol=m.get("volume"), page=m.get("page") or m.get("article-number"), year=(m.get("issued") or {}).get("date-parts", [[None]])[0][0]) for m in it]
        print("Q:", q[:60]); [print("   ", x) for x in out["Q:" + q]]
    except Exception as e: print("ERR", q, e)
    time.sleep(0.5)
json.dump(out, open("citation_crossref.json", "w"), indent=1)
