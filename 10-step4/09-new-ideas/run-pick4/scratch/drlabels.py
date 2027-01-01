import subprocess,re,json,collections
from xml.etree import ElementTree as ET
def labels(pdf):
    x=subprocess.run(['pdftotext','-bbox-layout',pdf,'-'],capture_output=True,text=True).stdout
    x=re.sub(r'<!DOCTYPE[^>]*>','',x); x=x.replace('xmlns="http://www.w3.org/1999/xhtml"','')
    root=ET.fromstring(x); out=[]
    for pi,page in enumerate(root.iter('page'),1):
        lines=[]
        for ln in page.iter('line'):
            ws=[w.text or '' for w in ln.iter('word')]
            if ws: lines.append((float(ln.get('xMin')),float(ln.get('yMin')),float(ln.get('xMax')),float(ln.get('yMax')),ws))
        fig=None
        for l in lines:
            m=re.search(r'FIG\.?\s*(\d+)',' '.join(l[4]))
            if m: fig=m.group(1)
        def isnum(w): return re.fullmatch(r'\d{1,4}',w) is not None
        textlines=[l for l in lines if any(not isnum(w) for w in l[4]) and not re.search(r'FIG\.?|^\d+/\d+$|Suppl',' '.join(l[4]))]
        for l in lines:
            ws=l[4]; joined=' '.join(ws)
            if re.search(r'FIG\.?\s*\d|^\d+/\d+$|^Suppl',joined): continue
            idx=[k for k,w in enumerate(ws) if isnum(w)]
            if not idx: continue
            # skip k-of-M style: numerals inside parentheses or after 'of','=','x'
            for k in idx:
                n=ws[k]
                if k>0 and ws[k-1].lower() in ('of','=','x','k','m','up','to','about','per','than','over'): continue
                if re.search(r'[()=/]',ws[k-1] if k>0 else '') : continue
                txt=[w for w in ws if not isnum(w)]
                lab=None
                if txt:
                    # same-line label: words before the numeral if any, else after
                    before=[w for w in ws[:k] if not isnum(w)]
                    lab=' '.join(before) if before else ' '.join(w for w in ws[k+1:] if not isnum(w))
                if not lab:
                    cx=l[0]+(l[2]-l[0])*(idx.index(k)+0.5)/len(idx); best=None
                    for t in textlines:
                        dy=t[1]-l[3]
                        if dy<-3 or dy>60: continue
                        dx=0 if t[0]<=cx<=t[2] else min(abs(cx-t[0]),abs(cx-t[2]))
                        if dx<70:
                            d=dx*1.5+dy
                            if best is None or d<best[0]: best=(d,' '.join(t[4]),t)
                    lab=best[1] if best else None
                    if best:
                        cur=best[2]; used={id(cur)}
                        while True:
                            nxt=None
                            for t in textlines:
                                if id(t) in used: continue
                                gap=t[1]-cur[1]
                                if 8<=gap<=18 and abs((t[0]+t[2])/2-(cur[0]+cur[2])/2)<45 and not re.search(r'^\d',' '.join(t[4])):
                                    if nxt is None or gap<nxt[0]: nxt=(gap,t)
                            if not nxt or len(lab)>90: break
                            cur=nxt[1]; used.add(id(cur)); lab=lab+' '+' '.join(cur[4])
                out.append({'page':pi,'fig':fig,'num':n,'label':lab})
    return out
