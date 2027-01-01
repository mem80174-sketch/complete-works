#!/usr/bin/env python3
"""Verify arXiv identifiers: fetch title/authors/journal-ref/doi from the arXiv API. Output citation_arxiv.json"""
import urllib.request, re, json, time, sys
IDS = sys.argv[1:] 
out = {}
for i in IDS:
    t = urllib.request.urlopen(urllib.request.Request("https://export.arxiv.org/api/query?id_list=" + i, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read().decode()
    e = t.split("<entry>")[-1] if "<entry>" in t else ""
    g = lambda tag: (re.search("<%s[^>]*>(.*?)</%s>" % (tag, tag), e, re.S).group(1).strip().replace("\n", " ") if re.search("<%s[^>]*>(.*?)</%s>" % (tag, tag), e, re.S) else None)
    au = re.findall("<name>(.*?)</name>", e)
    out[i] = dict(title=g("title"), first_author=au[0] if au else None, n_authors=len(au), journal_ref=g("arxiv:journal_ref"), doi=g("arxiv:doi"), published=g("published"))
    print(i, "|", out[i]["title"], "|", out[i]["first_author"], len(au), "|", out[i]["journal_ref"], "|", out[i]["doi"]); time.sleep(3)
json.dump(out, open("citation_arxiv.json", "w"), indent=1)
