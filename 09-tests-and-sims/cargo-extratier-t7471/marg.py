import re,sys,subprocess
for f in sys.argv[1:]:
    x=subprocess.run(['pdftohtml','-xml','-stdout',f],capture_output=True,text=True).stdout
    print('==',f)
    worst=[]
    for i,p in enumerate(x.split('<page ')[1:],1):
        ws=re.findall(r'<text top="(\d+)" left="(\d+)" width="(\d+)" height="(\d+)"[^>]*>(.*?)</text>',p)
        body=[]
        for w in ws:
            txt=re.sub('<[^>]+>','',w[4]).strip()
            if txt.startswith('Attorney Docket') or re.fullmatch(r'- \d+ -',txt): continue
            body.append((int(w[0]),int(w[0])+int(w[3])))
        T=min(b[0] for b in body); B=max(b[1] for b in body)
        worst.append((i,T/1.5/72*2.54,(1188-B)/1.5/72*2.54))
    print('min body top %.2f cm; min body bottom %.2f cm'%(min(w[1] for w in worst),min(w[2] for w in worst)))
