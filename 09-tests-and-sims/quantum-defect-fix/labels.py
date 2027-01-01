import fitz,sys,re
for f in sys.argv[1:]:
    d=fitz.open(f); print('==',f)
    for i,p in enumerate(d):
        out=[]
        for b in p.get_text('dict')['blocks']:
            for l in b.get('lines',[]):
                t=''.join(s['text'] for s in l['spans'])
                if re.fullmatch(r'\s*\d+\s*/\s*\d+\s*',t) and int(t.split('/')[0])==i+1:
                    s=l['spans'][0]; out.append((repr(t),s['font'],round(s['size'],2),[round(v,1) for v in l['bbox']],l['dir']))
        print(i+1, p.rect, p.rotation, out, 'annots',len(list(p.annots() or [])))
