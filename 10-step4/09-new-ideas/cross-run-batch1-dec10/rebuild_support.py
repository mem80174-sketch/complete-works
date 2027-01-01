
import sys,re,subprocess,os
sys.path.insert(0,'/workspace/legal/09-new-ideas/released-four-dec10'); sys.path.insert(0,'/workspace/legal/09-new-ideas')
from build_common import md_pdf,pages
from finish_packet import finish,leak_scan
B='/workspace/legal/09-new-ideas/'
def claimsof(t): return t.split('## 7. CLAIMS')[1].split('## 8. ABSTRACT')[0]
def abswords(t): return len(t.split('## 8. ABSTRACT')[1].split())
def latest(d,prefix):
    bs=sorted(x for x in os.listdir(B+d+'/backups') if x.startswith(prefix)); return B+d+'/backups/'+bs[-1]
for d,n,dk,item,tt in [('packet-382-interlocking-layers','382','JX-PPA-043','#382','JX-PPA-043 specification'),('packet-383-hybrid-store','383','JX-PPA-041','#383','JX-PPA-041 specification'),('packet-384-desiccant-cooling','384','JX-PPA-042','#384','JX-PPA-042 specification')]:
    P=B+d
    new=open(P+'/src/PPA-%s-spec.md'%n).read()
    old=open(latest(d,'pre-v')+'/src/PPA-%s-spec.md'%n).read()
    pg=md_pdf(P+'/src/PPA-%s-spec.md'%n,P+'/PPA-%s-specification.pdf'%n,tt)
    title=new.split('## TITLE\n')[1].split('\n')[0]
    nc=len(re.findall(r'^\d+\. ',claimsof(new),re.M))
    print(d,'pages',pg,'claims',nc,'claims identical',claimsof(new)==claimsof(old),'abstract identical',new.split('## 8. ABSTRACT')[1]==old.split('## 8. ABSTRACT')[1],'abstract words',abswords(new))
    print(finish(P,dk,item,title,'PPA-%s-specification.pdf'%n,'PPA-%s-drawings.pdf'%n,nc))
    print('leak',leak_scan(P,allow=('spider',)))
# 386 v7
D=B+'ppa-386-lanes-draft/'
o=subprocess.run(['python3','build_v2_dec10.py','PPA-386-spec-v7-dec10.md','PPA-386-specification-v7-dec10.html'],cwd=D+'src',capture_output=True,text=True); print(o.stderr[-300:])
subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--no-pdf-header-footer','--print-to-pdf='+D+'JX-PPA-040-specification-v7-dec10.pdf','file://'+D+'src/PPA-386-specification-v7-dec10.html'],capture_output=True,timeout=180)
n7=open(D+'src/PPA-386-spec-v7-dec10.md').read(); n6=open(D+'src/PPA-386-spec-v6-dec10.md').read()
print('386 pages',pages(D+'JX-PPA-040-specification-v7-dec10.pdf'),'claims identical',claimsof(n7)==claimsof(n6),'abstract identical',n7.split('## 8. ABSTRACT')[1]==n6.split('## 8. ABSTRACT')[1],'abstract words',abswords(n7),'nclaims',len(re.findall(r'^\d+\. ',claimsof(n7),re.M)))
subprocess.run(['pdfunite',D+'CLAIM-REVIEW.pdf',D+'JX-PPA-040-specification-v7-dec10.pdf',D+'JX-PPA-040-drawings-v5-dec10.pdf',D+'JX-PPA-040-REVIEW-COMBINED-v7-dec10.pdf'])
print('combined pages',pages(D+'JX-PPA-040-REVIEW-COMBINED-v7-dec10.pdf'))
# PN-9C
P=B+'packet-JX-PPA-039-PN-9C'
a=open(P+'/src/PN-9C-spec-v4-dec10.md').read(); b=open(latest('packet-JX-PPA-039-PN-9C','pre-v4d')+'/src/PN-9C-spec-v4-dec10.md').read()
pg=md_pdf(P+'/src/PN-9C-spec-v4-dec10.md',P+'/PN-9C-specification-v4-dec10.pdf','JX-PPA-039 specification v4')
print('PN9C pages',pg,'claims identical',claimsof(a)==claimsof(b),'abstract words',abswords(a),'nclaims',len(re.findall(r'^\d+\. ',claimsof(a),re.M)),'abstract identical',a.split('## 8. ABSTRACT')[1]==b.split('## 8. ABSTRACT')[1])
