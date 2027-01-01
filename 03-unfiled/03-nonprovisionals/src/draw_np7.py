"""Black-and-white patent-style SVGs for NP-7. ViewBox 1000x760, FIG. n at bottom."""
import os

OUT = "/workspace/legal/03-nonprovisionals/NP-7/drawings"
os.makedirs(OUT, exist_ok=True)

def wrap(name, body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 1000 760" font-family="Arial, Helvetica, sans-serif">
<rect x="0" y="0" width="1000" height="760" fill="white"/>
<g stroke="black" fill="none" stroke-width="2">
{body}
</g>
<text x="500" y="740" text-anchor="middle" font-size="30" font-weight="bold">{name}</text>
</svg>
'''

def L(x1, y1, x2, y2, num, anchor=None):
    """Leader from feature (x1,y1) to label (x2,y2)."""
    if anchor is None:
        anchor = "start" if x2 >= x1 else "end"
    tx = x2 + (6 if anchor == "start" else -6)
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2 - 12
    return (
        f'<path d="M{x1},{y1} Q{mx},{my} {x2},{y2}" stroke-width="1.2"/>'
        f'<text x="{tx}" y="{y2 + 6}" font-size="20" stroke="none" fill="black" text-anchor="{anchor}">{num}</text>'
    )

def T(x, y, s, size=16, anchor="middle"):
    return f'<text x="{x}" y="{y}" font-size="{size}" stroke="none" fill="black" text-anchor="{anchor}">{s}</text>'

# ---------- FIG. 1 room view ----------
fig1 = f'''
<!-- floor and walls -->
<line x1="40" y1="580" x2="960" y2="580" stroke-width="2.5"/>
<line x1="40" y1="160" x2="40" y2="580"/>
<!-- window frame / opening 48 -->
<rect x="700" y="150" width="240" height="430"/>
<rect x="715" y="165" width="210" height="180"/>
<!-- lower sash 68 -->
<rect x="715" y="345" width="210" height="145"/>
<!-- window adapter board 34 in the opening, sash down onto it -->
<rect x="715" y="490" width="210" height="75" stroke-width="2.5"/>
<!-- through-collar -->
<circle cx="820" cy="528" r="16"/>
<circle cx="820" cy="528" r="10"/>
<!-- outdoor downturn -->
<path d="M836,528 L880,528 L880,560" stroke-width="2.5"/>
<!-- effluent arrow outdoors -->
<path d="M890,555 L930,555"/>
<polygon points="930,555 918,549 918,561" fill="black"/>
<!-- housing 10 -->
<rect x="160" y="360" width="300" height="220" stroke-width="2.5"/>
<!-- front door 14 -->
<rect x="185" y="390" width="200" height="165"/>
<!-- latch -->
<rect x="370" y="460" width="14" height="20"/>
<!-- handle 16 -->
<rect x="250" y="335" width="90" height="25" rx="4"/>
<!-- relief coupling on top-right of box -->
<rect x="410" y="345" width="28" height="16"/>
<!-- high-temp conduit 32 (flexible, wavy) -->
<path d="M438,353 C500,330 540,400 600,420 C660,440 700,500 804,520" stroke-width="5"/>
<path d="M438,353 C500,330 540,400 600,420 C660,440 700,500 804,520" stroke-width="2" stroke-dasharray="1 8"/>
<!-- power cord 18 to wall outlet 50 -->
<path d="M160,540 C90,540 80,500 80,455" stroke-width="2.5"/>
<rect x="62" y="410" width="36" height="48"/>
<circle cx="74" cy="426" r="3" fill="black"/>
<circle cx="86" cy="426" r="3" fill="black"/>
<circle cx="74" cy="442" r="3" fill="black"/>
<circle cx="86" cy="442" r="3" fill="black"/>
<!-- indoor / outdoor labels as numerals only -->
{L(200,400,130,250,'10')}
{L(285,470,200,640,'14')}
{L(295,335,250,200,'16')}
{L(110,520,70,640,'18')}
{L(520,380,500,200,'32')}
{L(800,500,640,640,'34')}
{L(300,580,300,660,'44')}
{L(930,555,960,640,'46')}
{L(820,150,820,90,'48')}
{L(80,410,50,180,'50')}
{L(820,360,960,250,'68')}
{T(200,150,"INDOOR SPACE",14,"start")}
{T(860,130,"OUTDOOR",14,"start")}
'''

# ---------- FIG. 2 cutaway ----------
fig2 = f'''
<!-- outer housing -->
<rect x="180" y="140" width="620" height="460" stroke-width="2.8"/>
<!-- inner wall (double wall / insulation) -->
<rect x="205" y="165" width="570" height="410"/>
<!-- insulation hatch between walls, top and right only a band -->
<path d="M180,140 L205,165 M200,140 L225,165 M220,140 L245,165 M240,140 L265,165 M260,140 L285,165 M280,140 L305,165 M300,140 L325,165 M320,140 L345,165 M340,140 L365,165 M360,140 L385,165 M380,140 L405,165 M400,140 L425,165 M420,140 L445,165 M440,140 L465,165 M460,140 L485,165 M480,140 L505,165 M500,140 L525,165 M520,140 L545,165 M540,140 L565,165 M560,140 L585,165 M580,140 L605,165 M600,140 L625,165 M620,140 L645,165 M640,140 L665,165 M660,140 L685,165 M680,140 L705,165 M700,140 L725,165 M720,140 L745,165 M740,140 L765,165 M760,140 L785,165 M780,140 L800,165" stroke-width="1"/>
<!-- door 14 on left, open in section as a leaf -->
<path d="M180,200 L80,170 L80,560 L180,530" stroke-width="2.5"/>
<!-- intumescent seal 22 along door jamb -->
<path d="M180,200 L180,530" stroke-width="6"/>
<path d="M175,210 L185,220 M175,230 L185,240 M175,250 L185,260 M175,270 L185,280 M175,290 L185,300 M175,310 L185,320 M175,330 L185,340 M175,350 L185,360 M175,370 L185,380 M175,390 L185,400 M175,410 L185,420 M175,430 L185,440 M175,450 L185,460 M175,470 L185,480 M175,490 L185,500 M175,510 L185,520" stroke-width="1.2"/>
<!-- partition for charger chamber 58 -->
<line x1="620" y1="165" x2="620" y2="575" stroke-dasharray="8 5"/>
<!-- batteries -->
<rect x="250" y="300" width="200" height="90"/>
<rect x="250" y="410" width="90" height="70"/>
<!-- receptacle 20 -->
<rect x="500" y="330" width="50" height="36"/>
<line x1="510" y1="338" x2="540" y2="338"/>
<line x1="510" y1="348" x2="540" y2="348"/>
<line x1="510" y1="358" x2="540" y2="358"/>
<!-- charger 56 in chamber 58 -->
<rect x="650" y="300" width="100" height="70"/>
<!-- cable from charger toward packs, through grommet -->
<path d="M650,350 L550,350 L520,350" stroke-width="1.5"/>
<circle cx="620" cy="350" r="8"/>
<!-- relief port 24 at top wall -->
<rect x="430" y="125" width="50" height="20"/>
<line x1="455" y1="125" x2="455" y2="100"/>
<circle cx="455" cy="95" r="8"/>
<!-- handle 16 -->
<rect x="400" y="115" width="80" height="18" rx="3"/>
<!-- interior volume pointer inside empty space -->
<!-- power inlet cord 18 leaving housing -->
<path d="M180,550 C120,560 90,600 70,640" stroke-width="2.5"/>
{L(780,140,900,70,'10')}
{L(350,220,300,80,'12')}
{L(80,170,50,90,'14')}
{L(440,115,200,80,'16')}
{L(120,560,90,660,'18')}
{L(525,366,500,640,'20')}
{L(180,360,50,360,'22')}
{L(455,125,620,70,'24')}
{L(350,345,250,230,'52')}
{L(295,445,200,640,'54')}
{L(700,335,900,250,'56')}
{L(700,200,900,140,'58')}
'''

# ---------- FIG. 3 relief-port detail ----------
fig3 = f'''
<!-- housing wall fragment -->
<line x1="80" y1="200" x2="920" y2="200" stroke-width="3"/>
{T(90,190,"HOUSING WALL (SECTION)",14,"start")}
<!-- port opening 24 -->
<rect x="430" y="200" width="140" height="18"/>
<!-- burst-disk holder 72 -->
<rect x="410" y="218" width="180" height="70"/>
<!-- burst disk 26, scored -->
<ellipse cx="500" cy="253" rx="50" ry="16"/>
<line x1="450" y1="253" x2="550" y2="253" stroke-dasharray="4 3"/>
<!-- one-way valve 28 in series below -->
<rect x="430" y="300" width="140" height="90"/>
<path d="M500,315 L545,345 L500,375 Z"/>
<line x1="455" y1="345" x2="500" y2="345"/>
<!-- coupling 30 -->
<rect x="445" y="400" width="110" height="50"/>
<line x1="445" y1="415" x2="555" y2="415"/>
<line x1="445" y1="435" x2="555" y2="435"/>
<!-- hose clamp 74 -->
<rect x="455" y="450" width="90" height="16"/>
<!-- conduit 32, corrugated suggestion -->
<path d="M470,466 L470,640" stroke-width="8"/>
<path d="M530,466 L530,640" stroke-width="8"/>
<line x1="470" y1="490" x2="530" y2="490" stroke-width="1.5"/>
<line x1="470" y1="510" x2="530" y2="510" stroke-width="1.5"/>
<line x1="470" y1="530" x2="530" y2="530" stroke-width="1.5"/>
<line x1="470" y1="550" x2="530" y2="550" stroke-width="1.5"/>
<line x1="470" y1="570" x2="530" y2="570" stroke-width="1.5"/>
<line x1="470" y1="590" x2="530" y2="590" stroke-width="1.5"/>
<line x1="470" y1="610" x2="530" y2="610" stroke-width="1.5"/>
<!-- flow arrow down -->
<path d="M500,630 L500,680"/>
<polygon points="500,680 494,668 506,668" fill="black"/>
{L(500,209,200,80,'24')}
{L(500,253,160,150,'26')}
{L(520,345,800,250,'28')}
{L(555,425,800,400,'30')}
{L(530,560,800,560,'32')}
{L(410,250,200,320,'72')}
{L(455,458,200,500,'74')}
'''

# ---------- FIG. 4 hung-sash adapter section ----------
fig4 = f'''
<!-- floor / sill line and wall -->
<line x1="40" y1="560" x2="960" y2="560" stroke-width="2.5"/>
<!-- wall with window opening 48 -->
<path d="M480,80 L480,400" stroke-width="8"/>
<path d="M560,80 L560,400" stroke-width="8"/>
<!-- sill block -->
<rect x="450" y="540" width="140" height="20" fill="white"/>
<path d="M450,540 L450,560 L590,560 L590,540" stroke-width="2.5"/>
<!-- sash board 36 sitting on sill -->
<rect x="470" y="400" width="100" height="140" stroke-width="2.5"/>
<!-- gasket 42 around board edges -->
<rect x="462" y="392" width="116" height="156" stroke-dasharray="5 3" stroke-width="1.5"/>
<!-- lower sash 68 lowered onto the board -->
<rect x="488" y="120" width="64" height="280"/>
<line x1="500" y1="140" x2="540" y2="140"/>
<line x1="500" y1="200" x2="540" y2="200"/>
<line x1="500" y1="260" x2="540" y2="260"/>
<!-- sealed passage 40 / collar through the board -->
<ellipse cx="520" cy="470" rx="28" ry="18"/>
<ellipse cx="520" cy="470" rx="18" ry="10"/>
<!-- conduit 32 from indoor left through collar, outdoor downturn -->
<path d="M80,470 C200,470 300,470 492,470" stroke-width="6"/>
<path d="M548,470 C620,470 680,470 700,470 L700,530" stroke-width="6"/>
<!-- rain downturn / outdoor discharge arrow -->
<path d="M700,530 L760,530"/>
<polygon points="760,530 748,524 748,536" fill="black"/>
<!-- indoor / outdoor annotations -->
{T(180,140,"INDOOR SPACE",14,"middle")}
{T(820,140,"OUTDOOR SPACE",14,"middle")}
{L(200,200,80,80,'44')}
{L(840,200,960,80,'46')}
{L(480,80,200,80,'48')}
{L(200,470,80,400,'32')}
{L(520,400,200,300,'36')}
{L(548,470,800,400,'40')}
{L(462,392,800,300,'42')}
{L(552,200,800,80,'68')}
{L(520,540,200,640,'34')}
'''

# ---------- FIG. 5 sliding-window plan ----------
fig5 = f'''
<!-- window frame in plan -->
<rect x="120" y="200" width="760" height="300" stroke-width="3"/>
<rect x="140" y="220" width="720" height="260"/>
<!-- sliding panel 70 occupying the left portion -->
<rect x="150" y="230" width="430" height="240" stroke-width="2.5"/>
<line x1="170" y1="250" x2="560" y2="250"/>
<line x1="170" y1="450" x2="560" y2="450"/>
<!-- sliding-window board 38 in the remaining vertical gap -->
<rect x="600" y="230" width="90" height="240" stroke-width="2.8"/>
<!-- gasket 42 -->
<rect x="592" y="222" width="106" height="256" stroke-dasharray="5 3" stroke-width="1.5"/>
<!-- sealed passage 40 -->
<circle cx="645" cy="350" r="22"/>
<circle cx="645" cy="350" r="14"/>
<!-- conduit 32 -->
<path d="M80,350 L631,350" stroke-width="6"/>
<path d="M659,350 L920,350" stroke-width="6"/>
<polygon points="920,350 908,344 908,356" fill="black"/>
{T(200,150,"INDOOR",14,"middle")}
{T(850,150,"OUTDOOR",14,"middle")}
{L(360,230,200,80,'70')}
{L(645,230,500,80,'38')}
{L(592,222,80,200,'42')}
{L(667,336,900,280,'40')}
{L(200,350,80,280,'32')}
{L(200,150,80,80,'44')}
{L(850,150,960,80,'46')}
{L(645,470,800,560,'34')}
{L(880,200,960,160,'48')}
'''

# ---------- FIG. 6 electrical block ----------
def box(x, y, w, h, lines, num=None, nx=None, ny=None):
    t = f'<rect x="{x}" y="{y}" width="{w}" height="{h}"/>'
    cy = y + h / 2 - 8 * (len(lines) - 1)
    for i, line in enumerate(lines):
        t += T(x + w / 2, cy + i * 20 + 6, line, 17)
    return t

def arrow(x1, y1, x2, y2):
    # horizontal or vertical arrow
    if abs(y2 - y1) < 1:
        if x2 > x1:
            poly = f'{x2},{y2} {x2-12},{y2-6} {x2-12},{y2+6}'
        else:
            poly = f'{x2},{y2} {x2+12},{y2-6} {x2+12},{y2+6}'
        return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/><polygon points="{poly}" fill="black"/>'
    if y2 > y1:
        poly = f'{x2},{y2} {x2-6},{y2-12} {x2+6},{y2-12}'
    else:
        poly = f'{x2},{y2} {x2-6},{y2+12} {x2+6},{y2+12}'
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/><polygon points="{poly}" fill="black"/>'

fig6 = f'''
{box(60, 300, 180, 90, ["Ordinary", "wall outlet"])}
{box(340, 300, 180, 90, ["Power inlet", "(cord / plug)"])}
{box(620, 300, 180, 90, ["Power-cutoff", "device"])}
{box(400, 520, 200, 90, ["Charging", "receptacle"])}
{box(400, 80, 200, 90, ["Thermal-event", "detector"])}
<!-- user battery, dashed, not part of invention hardware -->
<rect x="700" y="520" width="200" height="90" stroke-dasharray="8 5"/>
{T(800, 558, "Removable", 17)}
{T(800, 578, "battery pack", 17)}
{arrow(240, 345, 340, 345)}
{arrow(520, 345, 620, 345)}
{arrow(710, 390, 710, 480)}
<line x1="710" y1="480" x2="500" y2="480"/>
{arrow(500, 480, 500, 520)}
{arrow(600, 565, 700, 565)}
<!-- detector to cutoff, dashed control -->
<line x1="500" y1="170" x2="500" y2="240" stroke-dasharray="6 5"/>
<line x1="500" y1="240" x2="710" y2="240" stroke-dasharray="6 5"/>
{arrow(710, 240, 710, 300)}
{L(150,300,80,200,'50')}
{L(430,300,280,200,'18')}
{L(800,300,960,230,'62')}
{L(400,520,200,560,'20')}
{L(500,80,200,80,'60')}
{L(900,520,960,640,'52')}
{T(600, 220, "trip signal", 13, "start")}
'''

figs = {
    1: ("FIG. 1", fig1),
    2: ("FIG. 2", fig2),
    3: ("FIG. 3", fig3),
    4: ("FIG. 4", fig4),
    5: ("FIG. 5", fig5),
    6: ("FIG. 6", fig6),
}
for i, (name, body) in figs.items():
    path = f"{OUT}/NP-7-fig{i}.svg"
    open(path, "w").write(wrap(name, body))
    print("wrote", path)
