import sys, fitz, collections
for f in sys.argv[1:]:
    d=fitz.open(f); print('==',f,len(d))
    fonts=collections.Counter(); bbox=[999,999,0,0]
    for pi,p in enumerate(d):
        for b in p.get_text('dict')['blocks']:
            for l in b.get('lines',[]):
                for s in l['spans']:
                    fonts[(s['font'],round(s['size'],2))]+=len(s['text'])
                    x0,y0,x1,y1=s['bbox']
                    bbox=[min(bbox[0],x0),min(bbox[1],y0),max(bbox[2],x1),max(bbox[3],y1)]
        for dr in p.get_drawings():
            r=dr['rect']; bbox=[min(bbox[0],r.x0),min(bbox[1],r.y0),max(bbox[2],r.x1),max(bbox[3],r.y1)]
    print(' fonts',dict(fonts)); print(' bbox', [round(v,1) for v in bbox])
    p=d[0]
    for b in p.get_text('dict')['blocks']:
        for l in b.get('lines',[]):
            for s in l['spans']:
                print('  p1',s['font'],round(s['size'],1),[round(v,1) for v in s['bbox']],repr(s['text'][:90]))
    p=d[min(3,len(d)-1)]
    sp=set()
    for b in p.get_text('dict')['blocks']:
        for l in b.get('lines',[]):
            for s in l['spans']:
                sp.add((s['font'],round(s['size'],1),round(s['bbox'][0],1),repr(s['text'][:60])))
    for x in sorted(sp,key=lambda t:t[2])[:12]: print('  p4',x)
