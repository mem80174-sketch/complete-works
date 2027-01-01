import re,json,gen,merge,bundle_d,entries as EN
S=json.load(open('summary2.json'))
where={}
for k,v in S.items():
    ids=v['ids'] if isinstance(v['ids'],list) else []
    for num,i in ids: where[i]=(v['code'],num)
RX=r"\b(orbit\w*|satellite\w*|spacecraft|in space|deep space|outer space|space[- ](station|residence|based|power|solar|haven|tug|dock|elevator|ring|cluster|mining|habitat|suit|debris|capable|build|version|use|craft|ferry|truss)\w*|space\b(?! (above|between|heater|saving|frame|for|in the|under|around|inside|left|of))|lunar|moon|mars|asteroid|helio\w*|sun ring|rectenna|power[- ]beam\w*|beamed (power|energy)|wireless power|microwave power|re-?entry|heat shield|rocket\w*|thruster\w*|propellant|propulsion|launch\w*|qubit\w*|quantum|trapped[- ]ion|ion trap|crypt\w*|encrypt\w*|directed[- ]energy|laser (weapon|power)|high[- ]energy laser|nuclear|radioactiv\w*|fission|reactor core|isotope|uranium|plutonium|warship|naval|navy|carrier hull|aircraft carrier|flight deck|military|weapon\w*|stealth|missile|armou?r(ed)?|ballistic|explosive)\b"
def hit(t): return sorted(set(m.group(0).lower() for m in re.finditer(RX,t,re.I)))
out=[]
for b,code in (('A','PN-8A'),('BC','PN-8BC'),('D','PN-8D')):
    for n in gen.BUN[b]['rows']:
        nm=gen.rows[str(n)]['name']; h=hit(nm+' '+gen.E.get(n,''))
        if h: out.append(('ROW',code,n,h,gen.clean_name(nm)[:150]))
for b in ('A','BC'):
    for x in EN.ENT[b]:
        v=x['v']; t=gen.vtext(v)+' '+v['name']; ch,tier,hosts=EN.chosen(v)
        hn=' '.join(gen.rows[str(h)]['name'] for h in hosts[:1] if str(h) in gen.rows)
        h=hit(t); hh=hit(hn)
        if h or hh: out.append(('VER',where.get(v['id'],('?',))[0],v['id'],h+(['host:'+','.join(hh)] if hh else []),gen.trimw(gen.vtext(v),150)))
for o in out: print(o)
print(len(out))
