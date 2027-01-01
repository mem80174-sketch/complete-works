import sys, json, os
sys.path.insert(0, '/workspace/legal/09-new-ideas/released-four-dec10')
from build_common import *
P = '/workspace/legal/09-new-ideas/packet-JX-PPA-039-PN-9C'
D = 'JX-PPA-039'
def duct:
    s = '<rect x="80" y="300" width="660" height="140"/>' + arrow(30, 370, 80, 370) + T(40, 355, 'exhaust in', 11, 'start')
    s += '<line x1="300" y1="300" x2="300" y2="440" stroke-dasharray="6,4"/><line x1="560" y1="300" x2="560" y2="440" stroke-dasharray="6,4"/>'
    for x in range(100, 300, 25): s += f'<rect x="{x}" y="320" width="16" height="100"/>'
    for x in range(320, 560, 25): s += f'<rect x="{x}" y="320" width="16" height="100" stroke-dasharray="3,2"/>'
    s += T(190, 470, 'first zone: oxide-ion cells', 12) + T(440, 470, 'second zone: proton cells', 12) + T(650, 470, 'C / M lanes', 12)
    s += lead(150, 320, 9481, 30, -60) + lead(400, 320, 9482, 30, -60) + lead(300, 440, 9483, 30, 60) + lead(560, 440, 9483, 30, 60) + lead(740, 340, 9412, 30, -40) + lead(80, 440, 9480, -30, 50)
    s += '<polyline points="100,540 300,610 560,660 740,690" />' + '<line x1="100" y1="760" x2="740" y2="760"/><line x1="100" y1="520" x2="100" y2="760"/>'
    s += T(420, 790, 'distance along the jacket', 12) + T(90, 515, 'exhaust temperature', 12, 'start')
    s += '<line x1="100" y1="610" x2="740" y2="610" stroke-dasharray="4,4" stroke-width="0.8"/>' + T(745, 614, 'first / second zone boundary', 10, 'start')
    s += '<line x1="100" y1="660" x2="740" y2="660" stroke-dasharray="4,4" stroke-width="0.8"/>' + T(745, 664, 'lower end of second range', 10, 'start')
    return s
def stack:
    s = ''
    y = 260
    for i in range(3):
        s += f'<rect x="220" y="{y}" width="380" height="40"/>' + T(410, y+25, 'first sealed chamber', 11)
        s += f'<rect x="220" y="{y+40}" width="380" height="10" stroke-width="2.6"/>'
        s += f'<rect x="220" y="{y+50}" width="380" height="14"/>' + T(410, y+61, 'ion-conducting layer', 10)
        s += f'<rect x="220" y="{y+64}" width="380" height="10" stroke-width="2.6"/>'
        s += f'<rect x="220" y="{y+74}" width="380" height="40"/>' + T(410, y+99, 'second sealed chamber', 11)
        s += f'<rect x="210" y="{y+114}" width="400" height="12" stroke-dasharray="2,2"/>'
        if i == 0:
            s += lead(600, y+20, 9424) + lead(600, y+45, 9422, 40, -5) + lead(600, y+57, 9421, 40, 5) + lead(600, y+69, 9423, 40, 15) + lead(600, y+94, 9425) + lead(610, y+120, 9426, 40, 10)
        y += 126
    s += '<rect x="200" y="250" width="420" height="390" stroke-width="0.9"/>' + lead(200, 400, 9427, -40, 0)
    s += '<rect x="170" y="660" width="480" height="30"/>' + T(410, 680, 'jacket contact plate', 11) + lead(650, 675, 9428)
    s += '<rect x="140" y="230" width="540" height="480" stroke-dasharray="8,5"/>' + lead(140, 600, 9418, -40, 0) + lead(400, 230, 9420, 40, -40)
    for x in range(220, 620, 60): s += arrow(x, 760, x, 692)
    s += T(410, 785, 'heat from the exhaust (no heater of its own in normal running)', 11)
    return s
figs = [
 dict(title='Exhaust lane tiers C, M and P', boxes=[dict(t='P: graded sealed split cells',n=9403,s='kept conducting by rejected heat; both directions'),dict(t='M: warm-side cascade',n=9402,s='heat used as heat, stores, desiccant loop'),dict(t='C: thermoelectric skin on the jacket',n=9401,s='heat to electricity')], notes=['every lower tier stays selectable; the control layer may run more than one']),
 dict(title='Section of the exhaust lane', layout='grid', cols=2, boxes=[dict(t='exhaust duct',n=9411),dict(t='damper',n=9419),dict(t='heat-collecting jacket',n=9412),dict(t='split cell zones',n=9420),dict(t='thermoelectric skin',n=9413),dict(t='insulation',n=9418),dict(t='warm-side loop',n=9414),dict(t='heat store',n=9415),dict(t='heat-use outlet',n=9416),dict(t='electric store',n=9417)], links=[[0,2],[1,3],[2,4],[4,6],[6,8],[3,5],[5,7],[7,9]]),
 dict(title='Graded split cell zones along the exhaust', svg=duct),
 dict(title='Sealed split cell stack', svg=stack),
 dict(title='Split cell variants', layout='grid', cols=2, boxes=[dict(t='both-held cell',n=9431,s='both reactants sealed in'),dict(t='one-and-one cell',n=9432,s='one reactant each side'),dict(t='combo cell',n=9433,s='several sections'),dict(t='open-side cell',n=9434,s='where air is part of the item')]),
 dict(title='Two-direction operation and the heat-store hold', layout='grid', cols=2, boxes=[dict(t='heat path from the exhaust',n=9461),dict(t='heat store',n=9415),dict(t='split cell stack',n=9420),dict(t='heat-store hold after host stop',n=9485),dict(t='electric input while host runs',n=9462),dict(t='restored reactants',n=9463),dict(t='discharge path',n=9464),dict(t='two-direction operation',n=9460)], links=[[0,2],[1,3],[4,5],[5,7],[2,6],[3,6]]),
 dict(title='Control-layer routing with the fast buffer and desiccant loop', layout='grid', cols=2, boxes=[dict(t='temperature and zone sensors',s='9441, 9483'),dict(t='control layer',n=9440),dict(t='heat router',n=9442),dict(t='energy ledger',n=9443),dict(t='output router',n=9444),dict(t='with / without selector',n=9445),dict(t='fast buffer and converter',s='9486, 9487'),dict(t='desiccant regeneration loop',n=9488)], links=[[0,2],[1,3],[2,4],[3,5],[4,6],[2,7]]),
 dict(title='Hosts fitted with the lane module 9455', layout='grid', cols=2, boxes=[dict(t='carrier at a store-feed dock',n=9451),dict(t='bond break-down / build-up unit',n=9452),dict(t='cleanup with built-in backup',n=9453),dict(t='grid-tied backup generator',n=9454),dict(t='data-center heat source',n=9456),dict(t='lane module',n=9455)], links=[[0,2],[2,4],[1,3],[3,5]]),
 dict(title='Build chain stages from today to the most advanced version', boxes=[dict(t='B0: bought TE skin, warm loop, store, battery + capacitor',n=9490),dict(t='B1: bought solid-oxide stack in the hot zone',n=9491),dict(t='B2: sealed storage split cells, reverse recharge',n=9492),dict(t='B3: graded zones, heat-store hold, buffer, desiccant loop',n=9493),dict(t='B4: built into the filed host families',n=9494)], notes=['each stage stays selectable as a buyer option']),
 dict(title='Making and assembly steps', boxes=[dict(t='materials'),dict(t='parts: jacket, modules, cells per zone'),dict(t='subassemblies: skin, sealed stacks, loop'),dict(t='map exhaust temperature on the host'),dict(t='place zones, insulate, join, fit control'),dict(t='test, then tier assignment',n=9476)]),
 dict(title='Host groups, host-fit table and zone-fit selector', layout='grid', cols=2, boxes=[dict(t='group (a): everyday hosts',n=9465,s='engines, turbines, furnaces, kilns, boilers, incinerators'),dict(t='group (b): own filed systems',n=9466,s='generators, hybrids, boilers, heat sources'),dict(t='group (d): spider units, work units, hive, air crane, aerial carriers',n=9475,s='civilian ground and site use; atmospheric aerial carriers'),dict(t='group (c): ties to other applications',n=9467,s='store, desiccant, layers, lanes'),dict(t='host-fit table',n=9468,s='published range and zone'),dict(t='zone-fit selector',n=9469,s='from measured exhaust temperature'),dict(t='pre-cooling length',n=9470,s='where exhaust is above the first range'),dict(t='jacket',n=9412),dict(t='lane module',n=9455)], links=[[0,3],[1,3],[2,4],[3,4],[4,5],[5,6],[6,7],[7,8]]),
 dict(title='Staged build chain for each host group', boxes=[dict(t='B0: bought jacket, modules, store, battery on any host',n=9490,s='group (a) and group (b) hosts; bought capacitor and desiccant unit for ties'),dict(t='B1: bought solid-oxide or proton stack in the hot zone',n=9491),dict(t='B2: sealed split cells, reverse recharge',n=9492),dict(t='B3: graded zones, hold, buffer, desiccant loop, pre-cooling length',n=9493,s='mode selector 9471 and salt choice 9472 for ties'),dict(t='B4: lane module assigned by zone-fit selector',n=9494,s='group (a) hosts, own filed systems, layer housing 9473 and loop lanes 9474')], notes=['each stage stays selectable as a buyer option']),
]
h = build_figs(figs, D, P + '/src/figs-v4')
pdf(h, P + '/PN-9C-drawings-v4-dec10.pdf')
n = md_pdf(P + '/src/PN-9C-spec-v4-dec10.md', P + '/PN-9C-specification-v4-dec10.pdf', 'JX-PPA-039 specification v4')
print('spec pages', n, 'sheets', pages(P + '/PN-9C-drawings-v4-dec10.pdf'))
ab = open(P + '/src/PN-9C-spec-v4-dec10.md').read.split('## 8. ABSTRACT')[1].split
print('abstract words', len(ab))
