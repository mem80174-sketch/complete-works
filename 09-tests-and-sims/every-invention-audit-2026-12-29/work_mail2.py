
import re,json
g=json.load(open('/workspace/tester-cleanup-2026-12-28/traces/gmail_design_sent_bodies.json'))
ms=[m for p in g for m in p.get('messages',[])]
print(ms[1].keys())
print(ms[2]['body'][:1200])
print('trunc',sum(1 for m in ms if m.get('truncated')), 'att', sum(1 for m in ms if m.get('attachments')))
L=sorted(len(m.get('body') or '') for m in ms); print(L[-5:])
# tester final
import html
h=open('/workspace/tester-cleanup-2026-12-28/after/tester_final.html',errors='replace').read()
h=re.sub(r'(?s)<(script|style).*?</\1>','',h)
t=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',h)))
print(t[:400])
