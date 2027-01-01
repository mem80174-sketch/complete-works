import csv,collections,re,glob,json
B='/workspace/legal/day-one-rebuild-2026-12-29/'
M=list(csv.DictReader(open(B+'MESSAGE-MAP.csv')))
docs={}
for p in glob.glob(B+'dossiers/*')+glob.glob(B+'private/*'):
    docs[p.split('/')[-1]]=open(p,errors='ignore').read.lower
allc='\n'.join(docs.values)
notes=collections.defaultdict(list)
for m in M:
    if m['note']: notes[m['note']].append(m)
stop=set('and the for with from into that this also part excluded the her its are was were not all any use used uses asks where new old log entry version card choices logged rows around base design recheck copy optional note only item items more other same over under each per via etc plus one two three four'.split)
out=[]
for note,ms in notes.items:
    words=[w for w in re.findall(r"[a-z][a-z\-]{3,}", note.lower) if w not in stop]
    if not words: continue
    absent=[w for w in words if w not in allc and w.rstrip('s') not in allc]
    if absent:
        ids=[m['id'] for m in ms]
        out.append((note, absent, ids, ms[0]['invention'][:80]))
for note,absent,ids,inv in sorted(out):
    print(note[:90],'| absent:',','.join(absent),'|',','.join(ids[:8]),'|',inv)
print(len(out))
