import re,glob,os,collections
specs={}
for f in sorted(glob.glob('txt/*.txt')):
    n=os.path.basename(f)[:-4]
    specs[n]=open(f).read()
def sents(t):
    out=[];page=0
    for blk in re.split(r'(=====PAGE \d+=====)',t):
        m=re.match(r'=====PAGE (\d+)=====',blk)
        if m: page=int(m.group(1));continue
        b=re.sub(r'-\n(?=[a-z])','',blk)
        b=re.sub(r'\s+',' ',b)
        for s in re.split(r'(?<=[.;:])\s+(?=[A-Z0-9\[\(])',b):
            if s.strip(): out.append((page,s.strip()))
    return out
S={n:sents(t) for n,t in specs.items()}
C={
 'cone':r'\bcone|funnel|tapers?\b|tapering|throat|conical|frustum',
 'doorgate':r'inner door|inner gate|hold-?gate|gate at the|door or gate',
 'solidshort':None,
 'index':r'index member|indexing|index station|load station|release station|pocketed wheel|rotating door|revolver|carousel|turret',
 'gear':r'\bgears?\b|sprocket|derailleur|crank|shifter|throttle|bicycle|spokes?\b|selectable[- ]ratio',
 'pin':r'pin array|pin[- ]impression|pin screen|pinscreen|\bsand\b|granular|displacement array|rod pins|pin-art|knobs',
 'mag':r'levitat|maglev|diamagnet|float(s|ing)? on magnet',
 'hub':r'octagon|octa|roundabout|rotary distributor|central (circulation )?hub|circulation hub|field-driven',
 'open':r'open side|giant door|fully open|completely open|fuse ?box|fuse-box|regulator',
 'button':r'push[- ]?button|buttons?\b|spark ?plug|igniter|piano|wall switch|vehicle mechanic|tiny switch',
 'conv':r'converter|\bmeters?\b',
 'entry':r'entry spot|type-entry|designated (type|spot)|not admitted|did not enter|did not get to enter|not enter',
 'opt':r'prism|\blens|photodiode|\bfoam|\bgel\b|\bgelled|analog|thin pins|diodes?',
 'fig':r'FIG\.? ?(57|59|73)\b',
}
if __name__=='__main__':
    import sys
    print('%-8s'%'spec',*['%6s'%k for k in C])
    for n,ss in S.items():
        row=[]
        for k,p in C.items():
            if k=='solidshort':
                c=sum(1 for _,s in ss if re.search(r'\bshort',s,re.I) and re.search(r'\bsolid',s,re.I))
            else: c=sum(1 for _,s in ss if re.search(p,s,re.I))
            row.append(c)
        print('%-8s'%n,*['%6d'%x for x in row])
