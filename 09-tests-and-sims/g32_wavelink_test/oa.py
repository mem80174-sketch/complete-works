import sys, json, urllib.request, urllib.parse
def inv(ii):
    if not ii: return ""
    pos={}
    for w,ps in ii.items():
        for p in ps: pos[p]=w
    return " ".join(pos[k] for k in sorted(pos))
for q in sys.argv[1:]:
    print("===", q)
    u="https://api.openalex.org/works?per-page=8&search="+urllib.parse.quote(q)
    try:
        d=json.load(urllib.request.urlopen(u, timeout=40))
    except Exception as e:
        print("fail", e); continue
    for w in d.get("results",[]):
        print("-", w.get("title"), "|", w.get("publication_year"), "|", w.get("doi"), "|", (w.get("open_access") or {}).get("oa_url"))
        print("   ", inv(w.get("abstract_inverted_index"))[:1100])
