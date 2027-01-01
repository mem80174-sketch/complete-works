import json,re,os,shutil,sys
import gen,draw,merge,bundle_d,entries as EN
from build_packets_lib import build_one
S=json.load(open('summary2.json'))
HOLD_ROWS={58:('PN-8A','rocket-engine / nozzle concept (propulsion wording)'),341:('PN-8A','trapped-ion quantum (qubit)'),
 322:('PN-8BC','HelioMesh space solar power relay chain; power beamed to Earth'),323:('PN-8BC','HelioMesh sun ring (space power, far-future tier)'),
 365:('PN-8BC','space spider units kept on orbit with HelioMesh'),369:('PN-8BC','ground hub that catches power beamed from HelioMesh'),
 375:('PN-8BC','HelioMesh power-satellite on-board communications'),
 36:('PN-8D','CPU core plus qubits (quantum)'),318:('PN-8D','spider space version (space platform; source note names a military line)'),
 354:('PN-8D','launch cargo, then return to Earth by parachute or capable return (re-entry)'),370:('PN-8D','space parts launched and completed in orbit')}
Q='qubit / ion-trap (quantum)'; SP='space platform / orbit'; HM='HelioMesh / space power beaming'
HOLD_IDS={**{i:Q for i in 'HADOPT-PLACE1 HCAPSULEQ1 HPILLQ1 HQUBITALL1 HQUBITBUILD1 HQUBITCOLD1 HQUBITCVE1 HQUBITEFLIP1 HQUBITHEX1 HQUBITHOLD1 HQUBITPHOT1 HQUBITPRES1 HQUBITQEC1 HQUBITSELFFEED1 HQUBITSWISS1 HTRAPFAB1 PICK--5 HTRAPCVD1 PICK--1 PICK--1 PICK--4 HADOPT-ALL1 HADOPT-TEXTURE1 HQUBITMAT1 HQUBITOWN1'.split},
 **{i:HM for i in 'PICK142 HHMDESAL1 H2WATER1 H2HELIOS1 H2V2 HWTHELIO1 IMP--WATER-HM PICK140 PICK141 PICK153 HHELIOV2N1 HHMBEAM1 HHMDEPLOY1 HHMELON1 HHMFATHER1 HHMPRIME1 HSUNRINGMOVE1 HSUNRINGSTAGE1 PICK148 PICK149 PICK150'.split},
 **{i:SP for i in 'PICK143 HHMHAVEN1 PICK164 IMP--HAVEN HGPDEST1 HGPSTARSHIP1 HGPWATER1 HHMFERRY1 HHMRESCUE1 HHYB14 HHYB15 HHYB16 PICK144 PICK145 PICK146 PICK66 PICK67 PICK122 PICK123 PICK--2'.split},
 'HHMRETURN1':'space rescue unit capable of return (re-entry)','PICK156':'re-entry capsule tug (re-entry)','H2LAUNCH1':'launch / orbital tug (propulsion)','PICK154':'solar-electric space tugs with propellant (propulsion)',
 'CC-RADHARD':'radiation-hardened latches for outer space (source wording names a secret line)','PICK25':'vacuum-channel control parts for space / hardened lanes (rad-hard)',
 'HSHIELDREROUTE1':'Syldrun shield that intercepts and diverts a threat trajectory (defense-like)','HSHIELDSPC1':'space units added to the Syldrun nation/world shield (defense-like, #320 family)'}
HOLD_IDS.update({i:'words tie it to HelioMesh / space power beaming' for i in 'H2HOPS1 H2PHASE1 PICK138 PICK147 PICK137 H2POINT1 H2RECV1 H2WEATHER1 IMP--HIVEBEAM PICK139 HCHAINORB1'.split})
HOLD_IDS['HHMSTARLINK1']='LEO relay constellation (space platform / orbit)'
EN.MANW['PICK132']=(None,('"?" (), applied to this pick','the water-plan pick (picked)'))
_GP=('"?" (), applied to this pick; confirmed (, Nov 30, 2026): "?" (answered yes)','; , Mon Nov 30, 2026 (picked)')
EN.MANW['PICK121']=(None,_GP); EN.MANW['PICK127']=(None,_GP)
_ow=EN.words
SENS=re.compile(r'\b(secrets?|nuclear|military|weapons?|sealed)\b',re.I)
def _words(v,text):
    q,w=_ow(v,text)
    if SENS.search(q):
        body=q.strip.strip('"')
        parts=[x for x in re.split(r'(?<=[.!?…])\s+',body) if not SENS.search(x)]
        nq=' '.join(parts).strip
        if len(nq)>=15: return '"'+nq+'"',w
        return '"?" (), applied to this pick',w
    return q,w
EN.words=_words
_oq=gen.quote
def _quote(n):
    q,w=_oq(n)
    if n==113:
        i=q.find('maybe syldrun')
        if i>0: q=q[:i+len('maybe syldrun')]+' …"'
    return q,w
gen.quote=_quote
HOLD_IDS['HCORRECT1']='chosen by the qubit modalities sim (quantum)'
EXCLUDE={'PICK261':'VERIFY — entry text says "optional specifics, OPEN"; not the words, kept out of filing ()'}
EN.MANW['HWATERV21N1']=(None,('"Ok then let\'s include … water."',', '))
BUILDING=['']
_of=EN.fam
def _fam(t):
    f=_of(t)
    if BUILDING[0]!='H' and f in('space_power','space_station','space_tug','qubit'):
        return 'optical' if re.search(r'beam|light|reflect|laser|optic|mirror',t,re.I) else ('vehicle' if f=='space_tug' else 'robot')
    return f
EN.fam=_fam
BYID={x['v']['id']:x for b in('A','BC') for x in EN.ENT[b]}
for _k in S:
    for _n,_i in S[_k]['ids']:
        if _i not in BYID: BYID[_i]=dict(v=gen.byid[_i],src='the chain version ( scan)')
# entries fitted to a held row also move
for i,x in BYID.items:
    hosts=EN.chosen(x['v'])[2]
    if i not in HOLD_IDS and hosts and hosts[0] in HOLD_ROWS: HOLD_IDS[i]=f'fitted to held item #{hosts[0]}'
where={i:(S[k]['code'],n) for k in S for n,i in S[k]['ids']}
missing=[i for i in HOLD_IDS if i not in where]; assert not missing,missing
# ---- rows / claims / titles
for b in ('A','BC','D'): gen.BUN[b]['rows']=[n for n in gen.BUN[b]['rows'] if n not in HOLD_ROWS]
old=gen.CLAIMS['BC']; drop={i for i,(c,t) in enumerate(old,1) if t in('#322/#369','#375','#323')}
mp={}; j=0
for i in range(1,len(old)+1):
    if i not in drop: j+=1; mp[i]=j
gen.CLAIMS['BC']=[(re.sub(r'claim (\d+)',lambda m:f'claim {mp[int(m.group(1))]}',c),t) for i,(c,t) in enumerate(old,1) if i not in drop]
hcl=[(c,t) for i,(c,t) in enumerate(old,1) if i in drop]
first=min(drop); gen.CLAIMS['H']=[(re.sub(r'claim (\d+)',lambda m:f'claim {int(m.group(1))-first+1}',c),t) for c,t in hcl]
B=gen.BUN['BC']
B['title']=B['title'].replace('HelioMesh relay-chain power satellites with on-board coordination and a ground hub; ','')
B['field']=B['field'].replace('space solar power relay chains and ground receiving hubs, ','')
B['refs']=[r for r in B['refs'] if r[0] not in('US 4,305,555 A','Purdue SEDS 2016','US 7,077,361')]
hrefs=[r for r in gen.BUN['C']['refs'] if r[0] in('US 4,305,555 A','Purdue SEDS 2016','US 7,077,361')]
gen.ABS['BC']=gen.ABS['BC'].replace('chained deployable satellites that store solar energy and pass it along to an Earth-orbiting collector and a ground hub, with on-board coordination; ','').replace('delivery by airship, space residence, ','delivery by airship, ')
B['title']=B['title'].replace('spider-family delivery, space residence, ','spider-family delivery, ')
hm_impl='HelioMesh: optical or microwave links between chain satellites; a rectenna or photovoltaic receiver at the ground hub; standard spacecraft radios for on-board coordination. '
gen.IMPL['BC']=gen.IMPL['BC'].replace(hm_impl,'')
gen.BUN['D']['title']=gen.BUN['D']['title'].replace('and field and space builds','and field builds')
# ---- H5 as a dedicated section in PN-8E2
W1=('"."',', ; earlier context, the #0895, : "?"')
gen.K['H5']=dict(title='Prism-face spacer against light interference (TS-M02)',parts=[
 ('prism','prism or pillar','in a light path of the incorporated applications (prism memory, prism routing, light lanes)','carries and turns the beam or beams by reflection at its face'),
 ('face','reflecting face','at the face of the prism or pillar where the beam turns','the face the spacer protects'),
 ('spacer','light-interference spacer','on or just off the reflecting face','keeps outside light, contact and fills from reaching the face so the bounce does not fail'),
 ('seal','spacer edge seal','around the edge of the spacer','keeps dust, liquid, gel and paste out of the gap or layer at the face'),
 ('cover','outer light shield','outside the spacer, facing away from the prism','blocks other light sources so they do not disrupt the beam or beams'),
 ('beam','protected beam path','inside the prism or pillar','carries the beam or beams that the spacer keeps from failing')],
 modes=["C (just under / equal to today's market): a plain spacer frame holding a small gap at the face, with an opaque outer shield",
  'M (equal to / a bit over): a spacer layer on the face with a sealed edge and the filed materials and cooling behind it, so heat can be taken from behind the face without losing the bounce',
  'P (best, above today\'s market): spacer, seal and shield on every prism and pillar face of the light paths, checked by the sensors and the control layer, with every lesser mode kept as an option'])
gen.byid['H5']=dict(id='H5',name='A spacer on the reflecting face of a prism or pillar that protects the prism from failing when it meets other light or light sources that could disrupt the beam or beams',words=W1[0],words_src=W1[1])
def h5fig(fig,pl):
    b='<polygon points="170,620 470,620 170,320" fill="none" stroke="black" stroke-width="2"/>'
    b+='<polygon points="182,316 482,616 494,604 194,304" fill="none" stroke="black" stroke-width="1.5" stroke-dasharray="5,3"/>'  # spacer layer
    b+='<polygon points="206,292 506,592 530,568 230,268" fill="none" stroke="black" stroke-width="2"/>'  # cover
    b+=draw.circ(188,310,7)+draw.circ(488,610,7)  # seals
    b+='<path d="M60,470 L320,470 L320,700" fill="none" stroke="black" stroke-width="1.5" stroke-dasharray="10,5"/>'
    b+='<path d="M320,700 l-6,-14 l12,0 z" fill="black"/>'
    for k,(x,y) in enumerate([(620,250),(640,330),(600,180)]): b+=draw.line(x,y,x-55,y+40)+f'<path d="M{x-55},{y+40} l4,-12 l8,9 z" fill="black"/>'+draw.circ(x+8,y-6,8)
    b+=draw.lead(250,560,110,600,pl[0][0])+draw.lead(320,470,110,420,pl[1][0])
    b+=draw.lead(400,530,560,470,pl[2][0])+draw.lead(488,610,560,650,pl[3][0])+draw.lead(250,312,330,220,pl[4][0])+draw.lead(120,470,90,520,pl[5][0])
    b+='<text x="560" y="140" font-size="13">other light sources</text>'
    return draw.svg(b,fig,'')
draw.SPECIAL['H5']=h5fig
# ---- X1/X2/H bundles
for ob,part,nd in (('X1',1,34),('X2',2,35)):
    gen.BUN[ob]=dict(code=f'PN-8E{part}',docket=f'JX-PPA-0{nd}',base=4000,companion='JX-PPA-030 and JX-PPA-031',
      title='Further chain versions and adopted picks — rack, path, signal and compute; energy, buildings, vehicle, materials and field platforms (companion to JX-PPA-030 and JX-PPA-031)',
      field=gen.BUN['A']['field'][:-1]+'; and '+gen.BUN['BC']['field'][0].lower+gen.BUN['BC']['field'][1:],keys=[],rows=[],refs=[])
    gen.CLAIMS[ob]=[]; gen.IMPL[ob]="Each entry of section 9 may be built from ordinary parts (C), with the filed materials, cooling and control (M), or with the best filed parts (P), as its tier states."
    gen.ABS[ob]="Further versions and adopted picks of the build chain, each logged from the words with its date and the test that chose it, each fitted to a named host feature, with C/M/P tiers kept as options."
    gen.VAR[ob]=[]
X2=gen.BUN['X2']; X2['keys']=['H5']; X2['base']=6800
X2['title']=X2['title'].replace('Further chain versions and adopted picks','Prism-face spacer against light interference, and further chain versions and adopted picks')
X2['refs']=[('US 7,576,932','Prism assembly: TIR face covered by a spaced element with a sealed gap so contaminants cannot nullify TIR (DLP projector)','https://patents.justia.com/patent/7576932'),
 ('US 2009/0067072 A1','Prism system with a transparent spacer of lower refractive index between two prism faces so light is totally reflected','https://pubchem.ncbi.nlm.nih.gov/patent/US-2009067072-A1'),
 ('WO 2010/121054 A1','Low refractive index coating (about 1.1-1.3) on TIR faces so dirt, water or adhesive does not prevent total internal reflection','https://patents.google.com/patent/WO2010121054A1/en'),
 ('US 7,505,208 B1','Air-gap optical structure with a nonreflective spacer between prisms to cut stray light','https://patents.google.com/patent/US7505208B1/en'),
 ('US 9,110,153 B2','Covering device on prism areas that keeps light from reaching scattering edges (stray light)','https://exa.ai/library/legal/patent/g9438kf03jt'),
 ('US 11,106,018 B2','Folded camera prism with an opaque mask that stops stray light reaching the sensor','https://patents.google.com/patent/US11106018B2/en')]
gen.IMPL['X2']=gen.IMPL['X2']+' Prism-face spacer (section 8.1), for project to accept or reject: (a) on a silica prism face, a magnesium fluoride (MgF2) spacer layer about 0.5 micrometre thick keeps total internal reflection at a 45-degree face even with a paste or liquid behind it (the Nov 18, 2026 calculation note: a silica 45-degree face needs a behind-index below about 1.025); (b) a silicon face is reported safe behind any of the tested pastes, so a silicon prism may skip the spacer layer and keep only the seal and shield; (c) the outer light shield may be a black anodized or black-painted cover or a light-absorbing film. These are optional examples only.'
gen.BUN['H']=dict(code='PN-8H',docket='JX-PPA-036',base=8000,held='<p class="kicker" style="color:#000;border:2px solid #000;padding:4px">HELD — NOT TO BE FILED until counsel completes an export-control and secrecy-order (35 U.S.C. 181) review</p>',
  title='Held for counsel review: space solar power relay chain and ground hub, space platforms and launch/return, trapped-ion and qubit versions, and related chain versions moved out of PN-8A, PN-8BC, PN-8D, PN-8E1 and PN-8E2',
  field='The invention relates to space solar power relay chains and ground receiving hubs, space-based work units, launch and return of field units, and trapped-ion and other qubit devices, used with the apparatus of the incorporated applications.',
  keys=[],rows=[n for n in HOLD_ROWS],refs=hrefs+[r for r in EN.PA['qubit']])
gen.IMPL['H']=hm_impl+'Qubit devices: a vacuum package with a getter and cryogenic or warm modes, as the tier states. Space units: standard spacecraft structures, radios and docking ports.'
gen.ABS['H']='Held draft: space power relay chains and ground hubs, space work units, launch and return, and trapped-ion and qubit versions of build chain, each with the words, parts and C/M/P modes.'
gen.VAR['H']=[]
# ---- entries per packet
code2k={'PN-8A':'A','PN-8BC':'BC','PN-8E1':'X1','PN-8E2':'X2'}
ENTS={k:[] for k in ('A','BC','X1','X2','D','H')}
for k in ('A','BC','X1','X2'):
    for n,i in S[k]['ids']:
        if i in HOLD_IDS or i in EXCLUDE: continue
        x=dict(BYID[i]); x['num']=n; ENTS[k].append(x)
hold_list=[]
for k in ('A','BC','X1','X2'):
    for n,i in S[k]['ids']:
        if i in HOLD_IDS:
            x=dict(BYID[i]); x['oldnum']=n; x['from']=S[k]['code']; x['why']=HOLD_IDS[i]; hold_list.append(x)
for j,x in enumerate(hold_list): x['num']=8800+j
ENTS['H']=hold_list
if __name__=='__main__':
    only=sys.argv[1:] or ['A','BC','X1','X2','D','H']
    res=json.load(open('summary3.json')) if os.path.exists('summary3.json') else {}
    for k in only:
        BUILDING[0]=k
        r=build_one(k,ENTS[k],0); r['ids']=[(x['num'],x['v']['id']) for x in ENTS[k]]
        r.pop('review',None); res[k]=r; print(k,r['code'],r['spec'],r['draw'],r['total'],len(ENTS[k]),flush=True)
    json.dump(res,open('summary3.json','w'),indent=1,default=str)
    json.dump({k:dict(code=gen.BUN[k]['code'],docket=gen.BUN[k]['docket'],title=gen.BUN[k]['title'],companion=gen.BUN[k].get('companion')) for k in res},open('bun3.json','w'),indent=1)
    json.dump({'rows':{str(n):v for n,v in HOLD_ROWS.items},'ids':[(x['num'],x['v']['id'],x['from'],x['oldnum'],x['why'],gen.trimw(gen.vtext(x['v']),120)) for x in hold_list]},open('held_.json','w'),indent=1)
