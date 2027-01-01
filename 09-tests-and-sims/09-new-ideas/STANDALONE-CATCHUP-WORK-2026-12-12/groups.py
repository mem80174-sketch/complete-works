import re, collections
GROUPS=[
 ('G1','Thermal and fluidic hardware','commercial fans, pumps, cold plates, heat exchangers, valves and tanks','moves, holds or rejects heat or fluid',
  r'cool|heat|thermal|fins?\b|pcm|phase-change|ice\b|ice-store|coolant|vent|airflow|dimple|suction|pump|pipe|desal|brine|aquifer|tank|fluid|superfluid|accumulator|climate|water|spreader'),
 ('G2','Electrical and power hardware','commercial power supplies, batteries, solar panels, contactors, converters and engines','supplies, stores, converts or switches power',
  r'power|batter|solar|charger|ac and dc|emp\b|cable|overload|h2\b|hydrogen|fuel|genset|microgrid|inverter|diode|electron charge|polarity|spark|igniter|gas-only|biodiesel|engine|e-fuel|pv\b|carrier mode'),
 ('G3','Mechanical, enclosure and mobility hardware','commercial motors, actuators, linkages, latches, frames, trailers and robot arms','holds, moves, joins or carries parts',
  r'arms?\b|robot|form\b|drive|sections?\b|raft|chassis|roof|trailer|outrigger|axle|attachment|swap|box\b|strut|dock|stock|spider|spidey|creature|frame|propeller|vtol|pendulum|regrow|mole-rat|turritopsis|lock\b|latch|neck|counterweight|road legal|claws|strike|worker'),
 ('G4','Optical and sensing hardware','commercial light sources, lenses, prisms, detectors, cameras and sensors','guides light or senses state',
  r'prism|light|laser|optical|pixel|diffraction|polari|camera|receiver|pinhole|sprite|tongue|sens|night vision|beam|lens|blind-spot|baffle|getter|emitter|mask|collimat|reflect|eye'),
 ('G5','Compute, memory and control hardware','commercial processors, memory, rack hardware, network interfaces and controllers','computes, stores, routes or controls',
  r'cpu|gpu|memory|dram|hbm|rack|path|routing|route|link|schedul|control layer|security|observer|shader|number format|raster|cuda|traffic|logic|analog|bits?\b|air-gap|data diode|co-processor|hypercube|cube|cores?\b|multiprocessor|store\b|lane|contention|connect mode|n\+1|hive'),
 ('G6','Materials and fabrication hardware','commercial coating, deposition, bonding, casting and printing equipment','forms, joins or treats parts',
  r'making|bond|thinn|ceramic|materials?\b|film|molecul|implant|layered|skins?\b|tiles?\b|cvd|sinter|nanotwinned|vortex|animal|denser|mat\b|copper|shrink|healing|vitrimer|dielectric|passivation'),
 ('G7','Site, water and infrastructure deployment hardware','commercial civil, marine, piping, earthmoving and site equipment','deploys and operates units at a site',
  r'coast|gate program|inlet|bore\b|passes|tsunami|barrier|river|swro|maf\b|national|mining|quarry|waves?\b|outfall|pile|garbage patch|contract|financing|costs|profit|hunger|o2|clean-air|cleanup|underwater|ocean|island|sea\b|offshore|timetable|septic'),
]
TIE=['G5','G4','G1','G2','G3','G6','G7']
def classify(title):
    t=title.lower(); best=None; bs=0
    for code in TIE:
        g=[x for x in GROUPS if x[0]==code][0]
        n=len(set(m.group(0) for m in re.finditer(r'\b(?:'+g[4]+')',t)))
        if n>bs: best,bs=code,n
    return best or 'G7'
