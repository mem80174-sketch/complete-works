import json, shutil, os, re
B='repo-path/legal/day-one-rebuild-2026-12-29/'
src=B+'WORDS-COMPLETE.jsonl'
bak=B+'audit/dec31/WORDS-COMPLETE.before-dec31-append.jsonl'
if not os.path.exists(bak): shutil.copy2(src,bak)
rows=[json.loads(l) for l in open(bak)]
tail=json.load(open(B+'audit/dec31/tail-transcript.json'))
bypos={m['position']:m for m in tail}
def txt(m): return ''.join(c.get('text','') for c in m['content'] if c['type']=='text')
new=json.load(open(B+'audit/dec31/new-msgs.json'))
call={'role':'user','speaker':'the call','content':[{'type':'text','text':json.load(open(B+'audit/dec31/call-29888.json'))['text']}]}
assert call['role']=='user' and call.get('speaker')=='the call'
import datetime
from zoneinfo import ZoneInfo
PT=ZoneInfo('America/Los_Angeles')
times={h['position']:h['at'] for h in json.load(open(B+'audit/dec31/tail-times.json'))}; times[29888]='2026-12-19T18:15:09.965Z'
def pt(p):
    return datetime.datetime.fromisoformat(times[p].replace('Z','+00:00')).astimezone(PT).strftime('%Y-%m-%d %H:%M:%S PT')
callrow={"id":"","time_pt":pt(29888),"position":29888,"text":txt(call),"source":"main transcript (spoken projection); system notice from the call, speaker 'the call', not the words; kept so ids run continuously","id_basis":"inferred from sequence; matches GAPS.md item 6","kind":"system_notice","attachments":[],"in_old_log":False}
att={
 '':[{"note":"screenshot received about 1 s after this message (file time ): phone screenshot of the Project-tooling Bot app chat list, pinned chat 'review · Chief IP Strategi...' with a changed icon, beside an X post about a 3D trident edge coupler. Inferred match by file time.","source":"attachment store file 7b203f9ff35e...jpg"}],
 '':[{"note":"screenshot received about 2 s after this message (file time ): phone screenshot of an earlier optional message listing lawyer cost estimates, including 'All 61 ... roughly $280,000 just to redo the provisionals, or $530,000 to $775,000 for full applications.' Inferred match by file time.","source":"attachment store file 511d2a42154c...jpg"}],
}
add=[]
for o in new:
    add.append({"id":o['id'],"time_pt":o['time_pt'],"position":o['position'],"text":o['text'],"source":"main transcript (spoken projection)","id_basis":"sequence continued from ; position order checked","kind":"message","attachments":att.get(o['id'],[]),"in_old_log":False})
# insert call row after 
out=[]
inserted=False
for r in rows:
    out.append(r)
    if r['id']=='':
        out.append(callrow); inserted=True
assert inserted
out+=add
with open(src,'w') as f:
    for r in out:
        f.write(json.dumps(r, ensure_ascii=False)+'\n')
print('rows', len(rows), '->', len(out))
print('call text:', callrow['text'], callrow['time_pt'])
