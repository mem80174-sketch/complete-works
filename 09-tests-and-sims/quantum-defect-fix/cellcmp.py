import subprocess,re,sys
def units(f):
    t=subprocess.run(['pdftotext','-layout',f,'-'],capture_output=True,text=True).stdout
    out=[]
    for line in t.split('\n'):
        for c in re.split(r'\s{3,}', line.strip()):
            c=c.strip()
            if len(c)>=6: out.append(c)
    full=re.sub(r'\s+','',t.replace('-\n','-'))
    return out, full, re.sub(r'\s+','',t)
a,af,af2=units(sys.argv[1]); b,bf,bf2=units(sys.argv[2])
miss=[]
for c in a:
    k=re.sub(r'\s+','',c)
    if k in bf or k in bf2: continue
    # try without trailing hyphen join
    miss.append(c)
print('==',sys.argv[1].split('provisional-packets-new/')[1],'| layout cells not found in new:',len(miss))
for m in miss: print('   -',m[:200])
