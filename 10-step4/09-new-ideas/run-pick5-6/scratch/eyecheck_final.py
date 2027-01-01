import json,re,sys,collections,glob,hashlib,os
sys.path.insert(0,'/workspace/legal/09-new-ideas/run-pick4-/scratch'); os.chdir('/workspace/legal/09-new-ideas/run-pick4-/scratch')
from crosscheck import *
E=lambda p:'/workspace/legal/09-new-ideas/run-pick5-/eyecheck/'+p
u=json.load(open(E('uniq.json'))); pm=u['pagemap']; uq=u['uniq']; o2=json.load(open(E('ocr2.json')))
old=json.load(open('ocr-fs-summary.json')); cc=json.load(open('crosscheck-data.json'))
BAD={'000','0000','00','0０００'}
def nums(items):
    r=set()
    for it in items:
        t=it[4].strip().replace(']','').replace(')','').rstrip('.')
        if re.fullmatch(r'\d{2,4}',t) and t not in BAD: r.add(t)
    return r
FIX={'9421':'942'}   # visual: G-04 bracket mark read as '1'
pagenums={}
for h,v in uq.items():
    f=v['file']; n=f.split('/')[1][-1]; pg=int(re.search(r'p-(\d+)',f).group(1))
    s=nums(v['items'])|nums(o2['hi/%s-%02d.png'%(n,pg)])
    pagenums[h]={FIX.get(x,x) for x in s}
new={}
for fn in sorted({k.split('/')[-1:][0] if False else k.split('/')[-2] for k in pm}):
    s=set()
    for k,h in pm.items():
        if ('/'+fn+'/') in ('/'+k): s|=pagenums[h]
    new['PPA-'+fn]=s
s20={}
for f,fnm in (('20A','spec20A.txt'),('20B','spec20B.txt')):
    s20.update({app:dict(v,doc='PPA-'+f) for app,v in sec20(fnm,None).items()})
res={}
for n,s in new.items():
    c=cc[n]; app=c['app']; oldset=set(old[n]['nums'])
    rows=s20[app]['rows']; spec=set(); 
    res[n]={'old_n':len(oldset),'new_n':len(s),'added':sorted(s-oldset,key=int),'removed':sorted(oldset-s,key=int),
            'p20_rows':len(rows),'old_in_dr':c['p20_in_drawing'],'new_in_dr':len(rows&s),'old_not_in_dr':c['p20_not_in_drawing'],'new_not_in_dr':sorted(rows-s,key=int),'nums':sorted(s,key=int)}
json.dump(res,open(E('numerals-corrected.json'),'w'),indent=1)
for n,r in res.items(): print(n,r['old_n'],'->',r['new_n'],'added',len(r['added']),'p20 in dr',r['old_in_dr'],'->',r['new_in_dr'],'/',r['p20_rows'],'not in dr now',r['new_not_in_dr'])
