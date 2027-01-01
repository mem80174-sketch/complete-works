# -*- coding: utf-8 -*-
import html, re
from content import SRC
def e(s): return html.escape(s, quote=False)
def tag(s):  # [n] -> small superscript-ish tags, escape text
    return re.sub(r'\[(\d+(?:\]\[\d+)*)\]', lambda m: '<span class="r">['+m.group(1).replace('][','],[')+']</span>', e(s))

FITS = [
 dict(id="F1", name="Heat you already reuse", tier="C (works at your device heat)",
  items="#106 waste-heat harvest loop; #26 heat/power cross-feed loop; #119 recapture rule; #210 heat helps conversions; #252 combined stack (“something that uses the heat generated to convert”); #288 energy-degradation cleaner; #22 reverse-mode heating; #240 heat kept in along cables; #353 battery-to-grid with heat reuse at the hottest things",
  heat="Chips, coolant return, cables, packs: about 40–100 °C. Public anchor: facility water up to 45 °C (ASHRAE W45) [11]. Your own models use about a 20 K coolant rise (model estimate, not benched).",
  path="Thermoelectric module, or a thermogalvanic / thermally regenerative cell. Off-the-shelf Bi2Te3 modules: 1.6% at a 35 K difference, 2.3% at 55 K, 3.0% at 75 K (computed from the published fit [5]; cold side 25 °C). Lab record module 8% but at 230 K [6]. Thermally regenerative cell 3.7% (5.7% with assumed heat recuperation) between 10 and 60 °C [3]. Physics ceiling (Carnot, arithmetic, 25 °C cold side): 10.5% at 60 °C, 20.1% at 100 °C.",
  benefit="Small scavenger power. Arithmetic, not a bench result: 600 W of heat at 3% is about 18 W. It matters because your #119 rule says never drop a small return, not because it is big.",
  bench="Yes. A module sits in the heat path and can make the chip hotter. The first test is net gain after that penalty."),
 dict(id="F2", name="Capsules and dots", tier="C shell release; M paired contents",
  items="#224 pill-capsule combo; #253 capsule dots on bits-per-step; #257 capsule degradation for jumps and boosts; #259 no-fade capsules and dots as a stored-energy fuel reserve; #280 energy compression stores in chamber segments and capsules; #154 per-component sphere housings",
  heat="Local heat where the capsule sits, whatever that part runs at. The shell material sets the trigger temperature (wax-type shells melt at a chosen temperature) [12].",
  path="Heat-triggered shell: sealed below its melting point, bursts above it, and melting inner wax can expand and rupture a stiff shell [12]. This is the one place where “heat expands it and lets it out” is literally true. A capsule with two compartments is a tiny sealed split cell: heat opens the wall so the two sides meet. Safe payloads only (ion or redox liquids); energetic pairs are left out.",
  benefit="Heat-timed release that matches your own fade-timing words (#224) and fuel-reserve words (#259).",
  bench="Yes. Payload and shell choice are open."),
 dict(id="F3", name="Battery and energy engines", tier="M and P (needs a real hot source)",
  items="#269 batteries of every type (incl. flow-cell loops); #340 denser batteries and fuel cells; #319 new fuel and best fuel/power combos; #366 short-range new engines and batteries; #267 own-power units; #85 pocket chargers; #56 power cube; #3 Wellspring grid blocks; #305 and #331 spider garbage-to-fuel loop (civilian items only)",
  heat="Engine, turbine and reformer exhaust: microturbine 260–316 °C, gas turbine 371–510 °C, diesel 455–649 °C [10]. Battery packs and chargers are only tens of °C.",
  path="(a) Heat-paid fuel-carrier release: LOHC 160–200 °C at reduced pressure (about 290 °C normally); sodium-alanate 100–150 °C but under about 5 wt%; MgH2 about 300 °C [9]. (b) The SOFC cell run backwards (electrolysis) at 700 °C or more: the electricity share of the energy needed falls from about 93% at 100 °C to about 70% at 1000 °C [8], so heat becomes stored hydrogen. (c) Thermoelectric at a big difference: 3.7–4.9% at 100–200 K [5]. (d) Thermally regenerative cell in a pack cooling loop at 60 °C or less [3].",
  benefit="Turns exhaust heat into stored fuel or power, and gives your #319 fuel router a heat-paid option.",
  bench="Yes, all of it. Needs your real exhaust temperatures. Patent territory is crowded (see counsel list)."),
 dict(id="F4", name="Devices family", tier="C only",
  items="#7 optical memory/HBM stack; #11 base, interposer and package board; #12 rack power and cooling; #13 copper/base changes for excess heat; #104 whole-system cooling network; #145 Earth-style layered template; #189 solid endpoint electronics; #265 SUPERUNIT; #266 RACKLINK; #279 unified one-or-few cell",
  heat="About 40–100 °C.",
  path="Cold-side tools only (F1). Ceramic ion cells do not fit: Bloom’s core is above 800 °C [24] and proton-ceramic cells run 350–600 °C [1][2].",
  benefit="A little scavenger power into the #26 loop. Cooling stays first. This cannot make a device faster except by freeing spare watts.",
  bench="Yes. Needs the real heat map of each part."),
 dict(id="F5", name="Breathable and flex methods", tier="C",
  items="#123 stretching, expanding, breathing mats; #124 apply-all rule; #281 breathable sweating skins (filed in PPA-17); #262 pocket-hose cables; #263 chamber fin and port materials; #272 foams; #299 stretch-bond thin mat (named only); #239 thin coatings",
  heat="Skin and cable temperatures, roughly 30–100 °C.",
  path="Heat-gated pores: PNIPAM-type membranes collapse above about 32 °C and open [13]; your own bimetal and shape-memory flaps in #281 cover higher temperatures. A stretchable thermogalvanic hydrogel (4.4 to 5.49 mV/K [14]) can be the flex skin that harvests from its own hot-to-cold difference; it fits the hydrogel layer already in #281.",
  benefit="A skin that opens at a set temperature and makes a little power while it does.",
  bench="Yes. Whether the filed #281 covers a heat-harvest add-on is open for counsel."),
 dict(id="F6", name="Your new mats and common mats", tier="C, M, P by role",
  items="#30 new heating/cooling media (your “new mats creations”; names stay in the private catalog); #239 coatings; #299; #306; #310 (trade-secret items are named only, nothing described here). Common mats: ceria and zirconia ceramics, bismuth telluride, hydrogels, wax.",
  heat="Depends on the role.",
  path="Your mats could be the host, support, electrode or skin around any cell above. Whether any of them carries ions or has a useful thermoelectric or thermogalvanic coefficient is unknown until measured.",
  benefit="This is where your edge would be, since the cell types themselves are public.",
  bench="Yes. Question for you at the end."),
 dict(id="F7", name="The Rubik’s-cube rooms", tier="C and M",
  items="Your words , , ,  (“individual rooms … is better”, ); cube floorplan  (in filed PN-8E1); related #7, #265, #279. No numbered master row exists for it.",
  heat="Leftover trapped light becomes heat in each room; each room runs at its own temperature.",
  path="Each room gets the cell that fits its own temperature. A sealed room has no air, so it is a natural split cell. Heat-gated doors or shutters use F5.",
  benefit="Scavenger power inside rooms and per-room tuning, which is the option you already prefer.",
  bench="Yes."),
]

GATES = [
 ("Electric field / ionic gating", "[20][21]", "A voltage moves O²⁻ or H⁺ through a thin oxide. About ±2 V and about 10 s at room temperature in a nanometre-thin film; lowering the barrier cut switching time about 6 orders; local activation drew magnetic patterns on demand.", "Real, small. It makes ion pathways where you choose, at nanometre scale. It switches properties; it does not make power.", "Realistic now (lab) for switching, sensing and memory-type uses. Not a way to cool down a bulk fuel cell."),
 ("Light", "[19]", "Above-gap light cut grain-boundary resistance in Gd-doped ceria: conductivity about 3.5× at 250 °C, activation energy 1.12 to 0.68 eV, heating ruled out. Focused light can pick the spot. It did not help YSZ [19].", "Real, modest, material-specific.", "Realistic in the lab for a ceria-based cell around 250 °C. Medium."),
 ("Strain", "[18]", "Coherent strain can raise ion transport at most about 10× (Korte). The famous 8-orders claim is disputed.", "A design tweak, not a switch, unless strain is driven by an actuator (idea in the sealed file).", "Medium. Modest gain."),
 ("Magnetic field", "[22]", "Small gains reported in some lithium oxide solids (3.02 to 3.14 ×10⁻⁴ S/cm at 960 mT in LLZO); theory says Lorentz steering alone cannot raise bulk conductivity.", "Weak in dry solids. Strong effects are in liquids.", "Long shot."),
 ("The new magnetism (altermagnets)", "[23][21]", "Altermagnets are a real third magnetic class: spin-split bands, zero net magnetization; CrSb and MnTe are examples [23]. I found no public work where altermagnetism steers ion motion. Magneto-ionics so far runs the other way: ions steer magnetism [21].", "Possible role: a sensing or reading layer that shows where ions are. Your  run found CrSb survives chip heat and MnTe only works below about 34 °C (your run’s note).", "Long shot. Needs a physics lab, not a bench."),
]

REAL = [
 ("Realistic now (public parts, bench-able)",[
  "Thermoelectric skin on the #106 loop at C tier. Expect about 1.6–3% of the heat; test the net after the heat-path penalty.",
  "Temperature-gated pores and skins (#281, #123). The materials are public.",
  "Wax-type heat-triggered capsules for #224 and #259 with safe payloads.",
  "Heat-paid carrier release for #319 and #340 wherever a 100–300 °C source exists.",
  "Treat a Bloom-class cell as a public power block (see the Bloom briefing) and wrap your heat reuse around it."]),
 ("Lab-stage (published, not product)",[
  "Thermally regenerative and thermogalvanic cells: 3.7–5.7% in the best lab cell, about 0.5% overall for the ammonia type [3][4].",
  "Proton-ceramic cells at 350–600 °C (needs fuel and an own-heat site) [1][2].",
  "Light-gated ceria around 250 °C [19]; nanometre-scale field gating [20][21]."]),
 ("Long shot",[
  "Ceramic ion conduction below 100 °C. Heat is what lets oxide ions hop; no gate has turned that into a hundreds-of-degrees drop.",
  "Altermagnet-controlled ion paths.",
  "Making devices faster from waste heat, or “all things”. Heat to power always needs a hot side and a cold side and is capped by Carnot. Nothing here gives more energy than goes in, which also matches your #119 rule."]),
]

QUESTIONS = [
 "Which heat matters most to you: chip and rack heat (cold, 40–100 °C, small scavenger power, C tier) or engine and power-site exhaust (hot, real conversion, M and P tiers)? That decides what leads.",
 "Which of your new mats do you mean for the ion-path and gating ideas? I only listed item numbers and kept trade-secret items named only. If you want, the full run can test all of them against each cell type.",
 "The Rubik’s-cube rooms idea and your new-magnetism (altermagnet) idea only exist in your words and run files, with no numbered master rows. Do you want each to get its own row?",
]
COUNSEL = [
 "Bloom Energy: about 380 active US utility patents and 252 international (FY2025 10-K [24]). Any build near a solid-oxide cell, internal reforming, heat capture, electrolysis or CO2 capture needs prior-art and freedom-to-operate review.",
 "Other solid-oxide and proton-ceramic cell holders (including university groups behind the public papers [1][2]): not searched yet.",
 "Thermoelectric module makers and waste-heat harvesting patents: not searched yet.",
 "Thermally regenerative and thermogalvanic cells (the authors’ institutions of [3][4][14]): patent status not checked.",
 "Ionic gating, magneto-ionic and opto-ionic work [19][20][21]: patent status not checked.",
 "Coverage: do your filed items already cover heat-harvest or heat-gated variants (#106, #210, #252, #259, and #281 in PPA-17)? Open.",
 "Secrecy-order screen: this concept is civilian and public-principle only, but any hot-engine or fuel variant tied to #319 should go through your usual screen first.",
]

def card(f):
    return f'''<section class="card"><h3>{f["id"]}. {e(f["name"])} <span class="tier">Tier {e(f["tier"])}</span></h3>
<p><b>Your items:</b> {tag(f["items"])}</p>
<p><b>Heat source and temperature:</b> {tag(f["heat"])}</p>
<p><b>Conversion path that fits:</b> {tag(f["path"])}</p>
<p><b>Benefit:</b> {tag(f["benefit"])}</p>
<p><b>Bench test needed?</b> {tag(f["bench"])}</p></section>'''

DIAGRAM = '''<svg viewBox="0 0 640 400" role="img" aria-label="Which heat level fits which tool">
<style>text{font-family:Helvetica,Arial,sans-serif} .t{font-size:16px;font-weight:700} .s{font-size:14px} .h{font-size:13px;fill:#6b3a12;font-weight:700}</style>
<rect x="10" y="10" width="620" height="84" rx="8" fill="#e7f0ea" stroke="#1f4d3a"/>
<text x="24" y="36" class="t">Under 100 °C: your devices, coolant, packs</text>
<text x="24" y="58" class="s">Thermoelectric module (1.6–3%), thermogalvanic and thermally</text>
<text x="24" y="78" class="s">regenerative cells, heat-gated pores, wax capsules. No ceramic cells.</text>
<rect x="10" y="104" width="620" height="84" rx="8" fill="#f3efe6" stroke="#8a8372"/>
<text x="24" y="130" class="t">100–350 °C: hot parts, small engines, reformers</text>
<text x="24" y="152" class="s">Heat-paid fuel-carrier release (about 100–300 °C), thermoelectric at a</text>
<text x="24" y="172" class="s">larger difference (3.7–4.9%). Still too cold for oxide-ion cells.</text>
<rect x="10" y="198" width="620" height="84" rx="8" fill="#f6eadc" stroke="#6b3a12"/>
<text x="24" y="224" class="t">350–600 °C: engine and turbine exhaust</text>
<text x="24" y="246" class="s">Proton-ceramic fuel cells (350–600 °C, needs fuel). Thermoelectric on</text>
<text x="24" y="266" class="s">exhaust. Heat keeps the cell conductive; it does not become power.</text>
<rect x="10" y="292" width="620" height="84" rx="8" fill="#ece4f2" stroke="#4a3a6b"/>
<text x="24" y="318" class="t">600 °C and up: Bloom-class cells</text>
<text x="24" y="340" class="s">Oxide ions hop through the ceramic. Run backwards (electrolysis),</text>
<text x="24" y="360" class="s">heat helps make hydrogen. Own-heat power sites only.</text>
<text x="620" y="394" text-anchor="end" class="h">Temperatures are public figures; see sources.</text>
</svg>'''

CSS = open('/workspace/legal/research-bloom-sofc-/REPORT-BLOOM-SOFC-.html').read().split('<style>')[1].split('</style>')[0]
CSS = CSS.replace('font-size: 15.5px','font-size: 15.5px')
CSS += '''
.card{background:#fbfaf6;border:1px solid var(--line);border-left:5px solid var(--accent);border-radius:8px;padding:10px 12px;margin:0 0 12px;page-break-inside:avoid}
.card h3{margin:0 0 6px;font-size:17px}.card p{margin:0 0 6px;font-size:15px}
.tier{display:block;font-size:12.5px;color:var(--muted);font-weight:600;margin-top:2px}
.r{font-size:11.5px;color:#1a3d73;white-space:nowrap}
.pb{page-break-before:always}
table.g td,table.g th{font-size:13.5px}
.src li{font-size:12.2px;line-height:1.35;margin-bottom:4px}
'''

def ul(items): return '<ul>'+''.join(f'<li>{tag(i)}</li>' for i in items)+'</ul>'
H = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Heat-activated split cells (, , )</title><style>{CSS}</style></head><body>
<header class="top"><p class="kicker">Private briefing · research only ·  /  /  / </p>
<h1>Heat-activated split cells: where your idea fits</h1>
<p class="sub">For the project. Tuesday, December 1, 2026, America/Los_Angeles. Nothing here was tried, filed, sent or contacted.</p></header>
<div class="banner"><b>Hold and queue.</b> Per your  rule this new idea sits behind your filed work, and per your  “Yes and log it all” it is queued for the next full everything run. The run starts only when you say so. This is row #379 in your inventions master, with every word of yours logged.</div>
<div class="summary"><p><b>In short.</b> Your core idea holds up: heat can switch a material on so it passes charge or lets stored energy out, and a cell can run backwards. One physics fix: in Bloom’s plate, heat does not expand the ceramic much. It shakes oxygen ions loose so they hop between gaps that are already in the crystal [17]. Those cells also turn fuel into power; they do not turn heat into power, they need heat to stay conductive. Heat itself becomes power through other tools (thermoelectric, thermogalvanic and thermally regenerative cells), and becomes stored energy through heat-paid electrolysis and fuel-carrier release at higher heat. Most of your device heat (about 40–100 °C) is far too cold for ceramic cells, so there the real gain is small: about 1.6–3% of the heat from off-the-shelf modules [5]. Capsules with dots, breathable skins and sealed rooms fit the heat-triggered release and heat-gated pore ideas well. Your ion-trapping and new-magnetism ideas are real research levers for steering where ions go, but so far they give factors of a few, not hundreds of degrees; those are long shots.</p></div>
<h2>Your words</h2>
<div class="quote">“.”<span class="tag">, </span></div>
<div class="quote">“”<span class="tag">, </span></div>
<div class="quote">“Or the new magnetism”<span class="tag">, </span> &nbsp; “. 😀”<span class="tag">, </span></div>

<h2>1. What Bloom’s cell really does, in one picture</h2>
<p>In a solid-oxide cell, oxygen takes up electrons on one side and becomes an ion (O²⁻). The ceramic lets ions through but not electrons. Heat gives each ion the energy to hop into a neighbouring gap (an oxygen vacancy); conductivity rises steeply with temperature, which is why cells run near 800–1000 °C unless the ceramic is made very thin or swapped for a proton-conducting one [1][17][25]. The crystal swells only slightly. So the “space” is not made by heat; the gaps are already there from doping, and heat is what lets ions use them.</p>
<p>Run backwards, the same cell is an electrolyzer, and heat can supply part of the energy needed, so less electricity is used [8]. That is the true “reverse” for waste heat: heat becomes stored hydrogen, not electricity.</p>
<figure class="figbox">{DIAGRAM}<figcaption>One picture: which heat level fits which tool. Sources [1]–[14].</figcaption></figure>

<h2>2. Where it fits your items (item number and plain name)</h2>
<p class="small">Each card: heat source and temperature, the path that fits, the benefit, and whether it needs a bench. Public figures carry a source tag. Anything computed from a public fit or from arithmetic is marked as such. None of these is a result from your own benches.</p>
{''.join(card(f) for f in FITS[:3])}
{''.join(card(f) for f in FITS[3:])}

<h2>3. Your extension: making space when and where you want</h2>
<p>You asked whether the ion-trapping principles could make space on demand and help the heat part. Your trapping words: “” ( Q11); see also #341 trapped-ion, #349 heat drawn by ions and polarization, #32 ionization and electrolysis, #263, #279 and #280.</p>
<p><b>Honest physics.</b> In a solid ceramic, “trapping” is real but works against flow: dopants trap vacancies and raise the barrier (in YSZ the apparent migration enthalpy rises from about 0.48 to 0.75 eV as doping goes up) [17]. That makes trapping and releasing a possible switch. The goal of lowering the temperature or choosing where conduction happens is real research; here is what has actually been shown:</p>
<table class="g"><tr><th>Gate</th><th>What is shown</th><th>What it means</th><th>Status</th></tr>
{''.join(f'<tr><td><b>{e(a)}</b> <span class="r">{b}</span></td><td>{tag(c)}</td><td>{tag(d)}</td><td>{tag(s)}</td></tr>' for a,b,c,d,s in GATES)}</table>
<p><b>Biggest real temperature drops so far</b> come from the material choice itself: proton-ceramic cells at 350–600 °C instead of 800–1000 °C [1][2][25]. The gates above add factors of a few.</p>

<h2>4. Sealed split cells (no air)</h2>
<p>You asked for cells that hold both sides, or one and one. Three real sealed designs exist in public work:</p>
<ul><li><b>Thermally regenerative cell</b> (two electrodes that respond differently to heat, sealed, low heat): lab 3.7–5.7% between 10 and 60 °C [3]; the ammonia version gives about 0.5% overall [4]. Closest to your “one and one”.</li>
<li><b>Sealed hydrogen-oxygen regenerative cell</b> (NASA Glenn): sealed, two stacks, room-temperature class [16]. Closest to your “holds both”.</li>
<li><b>Sealed oxide-ion cell with an iron bed</b> at 800 °C: 348 Wh per kg of iron and 91.5% round trip over 20 cycles in the lab [15]. Hot-core only; a long shot inside devices.</li></ul>

<h2>5. Realistic now versus long shot</h2>
{''.join(f'<h3>{e(t)}</h3>'+ul(i) for t,i in REAL)}

<h2>6. Questions only you can answer</h2>
<ol>{''.join(f'<li>{tag(q)}</li>' for q in QUESTIONS)}</ol>
<h2>7. Flags for counsel (December 7 list)</h2>
{ul(COUNSEL)}
<div class="caution"><b>Tiers kept (C&lt;M&lt;P).</b> C: heat-harvest and heat-gated skins on your existing heat reuse. M: heat-regenerated cells, heat-triggered capsule release, heat-paid carrier release. P: ion-ceramic reversible cells on hot sources, plus the field, light, strain and new-magnetism gates. Lesser versions are kept as buyer options. My own implementation ideas are in a sealed file (OPTIONAL-IMPLEMENTATIONS-.md) for you to accept or reject; none is mixed into your items.</div>

<h2 class="pb">Sources</h2>
<ol class="src">{''.join(f'<li value="{k}">{e(v)}</li>' for k,v in SRC.items())}</ol>
<footer>Private. Modeled or computed figures are labelled in the text; all others are from the public sources above. Nothing filed, sent, paid, built or contacted. Files: /workspace/legal/09-new-ideas/run-heat-split-cell-/.</footer>
</body></html>'''
open('REPORT-HEAT-SPLIT-CELL-.html','w').write(H)

# FIT-MAP.md
M=['# FIT-MAP  /  /  (private; row #379; HELD per ; queued Q-HEAT-SPLIT per )\n','Public figures carry [n] tags (see Sources in the PDF and SRC in content.py). Computed or arithmetic figures are labelled. Nothing filed, sent or contacted.\n']
for f in FITS:
    M.append(f'\n## {f["id"]}. {f["name"]} (Tier {f["tier"]})\n- Items: {f["items"]}\n- Heat: {f["heat"]}\n- Path: {f["path"]}\n- Benefit: {f["benefit"]}\n- Bench: {f["bench"]}\n')
M.append('\n## Gates ( ion trapping,  new magnetism)\n')
for a,b,c,d,s in GATES: M.append(f'- {a} {b}: {c} Meaning: {d} Status: {s}\n')
M.append('\n## Realistic vs long shot\n')
for t,i in REAL:
    M.append(f'### {t}\n'+''.join(f'- {x}\n' for x in i))
M.append('\n## Questions\n'+''.join(f'{n+1}. {q}\n' for n,q in enumerate(QUESTIONS)))
M.append('\n## counsel flags\n'+''.join(f'- {x}\n' for x in COUNSEL))
M.append('\n## Sources\n'+''.join(f'[{k}] {v}\n' for k,v in SRC.items()))
open('FIT-MAP.md','w').write(''.join(M))
