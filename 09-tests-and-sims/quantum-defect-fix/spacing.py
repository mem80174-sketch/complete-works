import fitz,sys
d=fitz.open(sys.argv[1])
tot=0
for i,p in enumerate(d):
    ys=[]
    for b in p.get_text('dict')['blocks']:
        for l in b.get('lines',[]):
            ys.append((l['bbox'][1],l['bbox'][3],''.join(s['text'] for s in l['spans'])[:50]))
    ys=[y for y in ys if y[0]>45 and y[0]<740]
    ys.sort()
    bottom=max(y[1] for y in ys)
    bl=732-bottom; tot+=bl
    print(i+1, 'blank_at_bottom',round(bl,1),'|', ys[0][2])
print('pages',len(d),'total blank', round(tot))
