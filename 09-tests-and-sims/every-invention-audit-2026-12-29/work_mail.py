
import re,json,collections
g=json.load(open('/workspace/tester-cleanup-2026-12-28/traces/gmail_design_sent_bodies.json'))
ms=[m for p in g for m in p.get('messages',[])]
print(len(ms))
for m in ms:
    b=(m.get('body') or '').split('\nOn ')[0]
    nums=re.findall(r'[^\n.]{0,60}\d+(?:\.\d+)?\s*(?:%|percent|x\b|times)[^\n.]{0,40}',b)
    print(m['date'][5:16], m['to'][:35], '|', m['subject'][:70], '|', '; '.join(nums)[:250])
