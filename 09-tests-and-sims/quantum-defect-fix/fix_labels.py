import fitz, re, os
from reportlab.pdfbase.pdfmetrics import stringWidth
R='/workspace/legal/provisional-packets-new'
# Bundle: sheets 1-25 carry overlay streams with hex label text; replace trailing '25' (hex 3235) by '31' (hex 3331)
f=R+'/MYSTERIUM-BUNDLE-001/02-MYSTERIUM-BUNDLE-001-DRAWINGS.pdf'
d=fitz.open(f); changed=0
for i in range(25):
    cs=d[i].get_contents()
    old=(str(i+1)+'/25').encode().hex().encode()
    new=(str(i+1)+'/31').encode().hex().encode()
    hits=[x for x in cs if old in d.xref_stream(x)]
    assert len(hits)==1,(i+1,hits)
    x=hits[0]; s=d.xref_stream(x); assert s.count(old)==1
    d.update_stream(x, s.replace(old,new)); changed+=1
d.save(f+'.tmp', garbage=0, deflate=False); d.close()
os.replace(f+'.tmp',f); os.chmod(f,0o600); print('bundle changed',changed)
# Q4K: sheets 1-6 have literal '(n/6)' in the single content stream
f=R+'/MYSTERIUM-Q4K-001/02-MYSTERIUM-Q4K-001-DRAWINGS.pdf'
d=fitz.open(f); changed=0
for i in range(6):
    cs=d[i].get_contents(); assert len(cs)==1
    x=cs[0]; s=d.xref_stream(x)
    n=i+1
    old=('BT 1 0 0 1 299.05 746 Tm (%d/6) Tj'%n).encode()
    assert s.count(old)==1,(n,s[:300])
    w_old=stringWidth('%d/6'%n,'Helvetica',10); w_new=stringWidth('%d/12'%n,'Helvetica',10)
    xpos=299.05 + w_old/2 - w_new/2
    new=('BT 1 0 0 1 %.2f 746 Tm (%d/12) Tj'%(xpos,n)).encode()
    d.update_stream(x, s.replace(old,new)); changed+=1
d.save(f+'.tmp', garbage=0, deflate=False); d.close()
os.replace(f+'.tmp',f); os.chmod(f,0o600); print('q4k changed',changed)
