import json,datetime
from zoneinfo import ZoneInfo
PT=ZoneInfo('America/Los_Angeles')
tail=json.load(open('tail-transcript.json'))
times={h['position']:h['at'] for h in json.load(open('tail-times.json'))}
us=[m for m in tail if m['role']=='user' and m['position']>35106]
out=[]
for i,m in enumerate(us):
    tid=9304+i
    at=times.get(m['position'])
    t=datetime.datetime.fromisoformat(at.replace('Z','+00:00')).astimezone(PT).strftime('%Y-%m-%d %H:%M:%S PT') if at else None
    txt=''.join(c.get('text','') for c in m['content'] if c['type']=='text')
    out.append(dict(id=f't{tid}u',time_pt=t,position=m['position'],text=txt,speaker=m.get('speaker')))
json.dump(out,open('new-msgs.json','w'),ensure_ascii=False,indent=0)
with open('new-msgs.txt','w') as f:
    for o in out:
        f.write(f"[{o['id']}] {o['time_pt']} pos {o['position']}\n{o['text']}\n\n")
print(len(out), out[0]['id'], out[-1]['id'], sum(1 for o in out if not o['time_pt']))
