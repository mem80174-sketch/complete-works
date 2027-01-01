
import re,json,html
T='/workspace/tester-cleanup-2026-12-28/traces/'
h=open(T+'portfolio_www.html',errors='replace').read()
h=re.sub(r'(?s)<(script|style).*?</\1>','',h)
t=html.unescape(re.sub(r'<[^>]+>',' ',h)); t=re.sub(r'\s+',' ',t)
print(t[:2500])
g=json.load(open(T+'gmail_design_sent_bodies.json'))
print(type(g), len(g))
items=g if isinstance(g,list) else list(g.values())
print(str(items[0])[:1500])
