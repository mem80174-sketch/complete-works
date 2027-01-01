# -*- coding: utf-8 -*-
"""PHASE A1 CONTENT (frozen before any sim). Heating / cooling / storage / transport MEDIA registry.
No result is computed here. Every property is an INPUT: 'H' = handbook-typical value written from general engineering knowledge (A, spot-checked in the check phase,
not a lab measurement); 'S' = value already sourced in the saved reports (section named). Costs are order-of-magnitude US$/kg bulk (A). Recipes (exact fractions,
sizes, process settings) are NOT recorded here as designs: fractions below are SWEEP POINTS for the model. Real recipes stay trade secret (the 1:12 AM 17 Nov rule)."""
# category codes (the words first, then the full class checklist)
CATS={"ORG-P":"organic, plant-derived","ORG-A":"organic, animal-derived","ORG-O":"organic, other (synthetic or petro oils, polymers aside)","MET":"metals and alloys","CER":"ceramics",
"CAR":"carbon and diamond","POL":"polymers","SAL":"salts and hydrates","MIN":"minerals, rock, soil","VOL":"volcanic","DUS":"dusts and powders","WAT":"water and aqueous fluids","GAS":"gases",
"COM":"composites and combos","GLS":"glass and foam glass","SOL":"solar-related surfaces and absorbers","PCM":"phase-change store","VAC":"vacuum"}
# forms (the words: gels, liquids, gases, pastes, powders, solids, combos; plus foams and phase-change from the storage idea)
FORMS=["gel","liquid","gas","paste","powder","solid","foam","phase-change","mix"]
ROLES={"COOL-IF":"cooling: interface (TIM, bond fill)","COOL-SOL":"cooling: solid spreader or wrap","COOL-FLU":"cooling: moving fluid (cavity or loop)","STORE":"heat storage","MOVE":"heat transport (thermosyphon, loop, long run)",
"HEAT":"heating (start-up, reverse mode, store-release)","COVER":"cover, blanket, insulation, fill","SURF":"radiator or solar surface","SHELL":"structural-thermal shell (PPA-2, PPA-3)"}
MATS={}
def M(i,name,cats,form,k,cp,rho,Tlo,Thi,cost,supply,safety,diel,vac,src="H",**x):
    MATS[i]=dict(id=i,name=name,cats=cats,form=form,k=k,cp=cp,rho=rho,Tlo=Tlo,Thi=Thi,cost=cost,supply=supply,safety=safety,diel=diel,vac=vac,src=src,**x)
# k W/mK; cp J/gK; rho g/cm3; Tlo/Thi usable C; cost $/kg (A); supply US/allies/global/lab; safety 1 best .. 5 worst; diel Y/N/P(partial); vac 0 no,1 limited,2 ok
# ---- metals
M("cu","Copper",("MET",),"solid",400,0.385,8.96,-269,1085,10,"global",1,"N",2)
M("ag","Silver",("MET",),"solid",429,0.235,10.5,-269,960,1200,"global",1,"N",2)
M("al","Aluminium",("MET",),"solid",237,0.90,2.70,-269,660,2.5,"global",1,"N",2)
M("[REDACTED media A]","Gallium-indium-tin liquid metal",("MET",),"liquid",16.5,0.296,6.44,-19,500,300,"allies",3,"N",2,"S:23.17",mu=2.4,note="stains and attacks aluminium; needs insulating coat where it touches active die")
M("gaslid","Gallium (pure, melts 30 C)",("MET",),"liquid",29,0.37,6.1,30,500,250,"allies",3,"N",2,mu=1.9,Tm=30,Lh=80)
M("nak","Sodium-potassium alloy (liquid)",("MET",),"liquid",23,0.98,0.87,-12,700,100,"global",5,"N",2,mu=0.5,note="reacts violently with water; listed and rejected for safety")
M("bialloy","Low-melt Bi-In-Sn alloy (62 C)",("MET",),"phase-change",15,0.2,9.0,20,62,60,"allies",2,"N",2,Tm=62,Lh=30,note="metal PCM; latent heat is an assumption (A)")
M("snagcu","Tin-silver-copper solder",("MET",),"solid",58,0.23,7.4,-55,217,35,"global",2,"N",2)
M("agsinter","Sintered silver bond (after cure)",("MET",),"solid",200,0.235,8.0,-55,400,900,"global",1,"N",2,note="paste before cure, solid after")
M("steel","Carbon or HSLA steel",("MET",),"solid",45,0.49,7.85,-40,500,1,"US",1,"N",2,note="PPA-3 hull plate")
M("ironpow","Iron or ferrite powder",("MET","DUS"),"powder",5,0.45,4.8,-50,300,2,"global",1,"P",2,note="magnetic shielding or magnet-fluid filler (the 1:29 AM magnet words)")
# ---- carbon
M("diamond","Diamond (CVD plate)",("CAR",),"solid",2000,0.51,3.52,-269,700,12000,"allies",1,"Y",2,"S:23.17")
M("diampow","Diamond powder (HPHT, micron)",("CAR","DUS"),"powder",1000,0.51,3.52,-269,700,10000,"allies",1,"Y",2,note="filler value after interface loss is computed in the sim")
M("graphite","Natural flake graphite",("CAR","MIN","DUS"),"powder",200,0.71,2.2,-200,2500,1.5,"allies",1,"N",2,note="in-plane flake aggregate value (A)")
M("pgs","Pyrolytic graphite sheet (in-plane)",("CAR",),"solid",1950,0.71,2.1,-200,400,800,"allies",1,"N",2,"S:23.17",note="through-sheet only 15 W/mK")
M("gnp","Graphene nanoplatelets",("CAR","DUS"),"powder",1500,0.71,2.2,-200,400,100,"allies",1,"N",2)
M("cnt","Carbon nanotubes",("CAR","DUS"),"powder",1500,0.7,1.8,-200,400,300,"allies",2,"N",2,note="inhalation caution")
M("carbonblack","Carbon black",("CAR","DUS","SOL"),"powder",6,0.71,1.8,-200,400,1.5,"global",1,"N",2,note="also a high-absorption solar and heat-absorbing pigment")
M("biochar","Biochar / charcoal (plant-derived carbon)",("CAR","ORG-P","DUS"),"powder",0.15,0.85,0.3,-50,300,1,"US",1,"P",1,note="plant-derived; loose powder")
M("pitchfibre","Pitch carbon fibre",("CAR",),"solid",900,0.71,2.2,-200,400,200,"allies",1,"N",2)
M("graphfoam","Graphite foam (bulk)",("CAR","COM"),"foam",150,0.71,0.5,-200,400,600,"US",1,"N",2)
# ---- ceramics and glass
M("aln","Aluminium nitride",("CER",),"solid",170,0.74,3.26,-200,1000,100,"allies",1,"Y",2)
M("bn","Boron nitride (hexagonal platelets)",("CER","DUS"),"powder",100,0.8,2.1,-200,900,200,"allies",1,"Y",2,note="platelet value after averaging directions (A)")
M("beo","Beryllium oxide",("CER",),"solid",250,1.0,3.0,-200,1000,400,"allies",5,"Y",2,note="toxic dust; listed and rejected for safety")
M("al2o3","Alumina",("CER","DUS","MIN"),"powder",30,0.88,3.95,-200,1700,2,"global",1,"Y",2)
M("sic","Silicon carbide",("CER","DUS"),"powder",150,0.69,3.21,-200,1600,5,"global",1,"P",2)
M("si3n4","Silicon nitride",("CER",),"solid",90,0.7,3.2,-200,1200,50,"allies",1,"Y",2)
M("mgo","Magnesium oxide",("CER","DUS","MIN"),"powder",45,0.9,3.58,-200,2000,1.5,"global",1,"Y",2,note="absorbs water")
M("zno","Zinc oxide",("CER","DUS"),"powder",30,0.5,5.6,-200,1000,3,"global",1,"P",2)
M("silica","Fused silica (powder)",("CER","DUS","GLS"),"powder",1.4,0.74,2.2,-200,1000,3,"global",1,"Y",2)
M("glass","Soda-lime glass",("GLS",),"solid",1.0,0.84,2.5,-100,500,0.5,"global",1,"Y",2)
M("foamglass","Foam glass (closed cell)",("GLS","MIN"),"foam",0.045,0.84,0.12,-260,430,3,"US",1,"Y",2,note="PPA-2 and PPA-3 void and cell fill (the draft); crushes under deep-sea pressure above about 1 MPa (A)")
M("aerogel","Silica aerogel blanket",("CER","GLS"),"foam",0.016,1.0,0.15,-200,650,40,"US",2,"Y",1,note="bake out water before vacuum use; dust irritant")
M("cement","Ultra-high-performance fibre concrete",("CER","MIN","COM"),"solid",2.2,0.88,2.4,-60,300,1.5,"US",1,"Y",1,note="PPA-2 pontoon shell (the draft)")
M("geopoly","Geopolymer concrete",("CER","MIN","VOL","COM"),"solid",0.9,0.9,2.2,-60,800,0.4,"US",1,"Y",1,note="fly-ash or volcanic-ash based; PPA-2 shell option (the draft)")
M("basalt","Basalt rock",("MIN","VOL"),"solid",2.0,0.84,2.9,-270,1100,0.03,"US",1,"Y",2,"S:report30",note="Pacific Northwest and Hawaii supply")
M("basaltfibre","Basalt fibre (mat)",("MIN","VOL","COM"),"solid",0.04,0.84,0.1,-260,700,2,"allies",1,"Y",2,note="PPA-2 fibre; value is the mat, the fibre itself is about 1.7 W/mK")
M("pumice","Pumice or perlite powder",("MIN","VOL","DUS"),"powder",0.045,0.84,0.1,-270,900,0.3,"US",1,"Y",2,"S:report30",note="loose fill; New Mexico and Oregon supply")
M("ash","Volcanic ash / pozzolan powder",("MIN","VOL","DUS"),"powder",0.15,0.8,0.9,-270,900,0.05,"US",1,"Y",2,note="loose dry bulk value (A); lunar-regolith-like for vacuum insulation")
M("obsidian","Obsidian (volcanic glass)",("MIN","VOL","GLS"),"solid",1.4,0.8,2.4,-270,700,0.2,"US",1,"Y",2,"S:23.18")
M("sand","Dry sand",("MIN","DUS"),"powder",0.3,0.8,1.6,-270,1000,0.02,"global",1,"Y",2,"S:report29",note="saturated sand about 2 W/mK")
M("mud","Wet clay or mud",("MIN","DUS","WAT"),"paste",1.3,1.5,1.8,0,100,0.02,"global",1,"N",0,note="heavy; dries and cracks")
M("kaolin","Kaolin / bentonite clay powder",("MIN","DUS"),"powder",0.5,0.9,2.6,-100,600,0.2,"global",1,"Y",1)
M("diatom","Diatomaceous earth",("MIN","DUS"),"powder",0.08,0.84,0.4,-200,900,0.5,"US",1,"Y",2,note="respirable silica dust caution")
M("vermic","Exfoliated vermiculite",("MIN","DUS"),"powder",0.06,0.84,0.1,-200,1000,0.5,"allies",1,"Y",2)
M("rockwool","Mineral (rock) wool",("MIN","VOL"),"foam",0.04,0.84,0.1,-200,700,1.5,"US",1,"Y",1)
M("caco3","Calcium carbonate / eggshell powder",("MIN","ORG-A","DUS"),"powder",3.0,0.83,2.7,-200,800,0.3,"global",1,"Y",2,note="chalk, limestone, or crushed eggshell (animal-derived)")
M("hydroxy","Hydroxyapatite / bone or shell mineral",("MIN","ORG-A","DUS"),"powder",1.2,0.8,3.1,-100,900,8,"global",1,"Y",2,note="value from search excerpts only in the saved report; weak")
# ---- organic plant / animal
M("cellulose","Cellulose fibre loose-fill",("ORG-P","DUS"),"foam",0.04,1.4,0.05,-40,100,0.5,"US",1,"Y",0,note="borate-treated; fire and moisture limits; outgasses")
M("sawdust","Sawdust / wood pulp",("ORG-P","DUS"),"powder",0.07,1.4,0.2,-40,100,0.1,"US",1,"Y",0,"S:report29",note="PPA-2 fibre (the draft)")
M("wood","Wood (dry, across grain)",("ORG-P",),"solid",0.14,1.7,0.5,-60,120,0.5,"US",1,"Y",0)
M("cork","Cork",("ORG-P",),"foam",0.04,1.8,0.12,-100,120,5,"allies",1,"Y",0)
M("hemp","Hemp or flax fibre batt",("ORG-P",),"foam",0.045,1.4,0.04,-40,100,4,"US",1,"Y",0)
M("cnf","Cellulose nanofibre (film or aerogel)",("ORG-P","COM"),"foam",0.03,1.4,0.02,-100,200,50,"allies",1,"Y",1,note="PPA-2 nanocellulose fibre (the draft); aerogel form")
M("wool","Sheep wool batt",("ORG-A",),"foam",0.038,1.7,0.04,-60,100,5,"US",1,"Y",0,note="animal-derived (the 1:29 AM words)")
M("down","Down feathers (loose)",("ORG-A",),"foam",0.035,1.3,0.01,-60,100,40,"allies",1,"Y",0,"S:report34",note="the 1:29 AM 17 Nov words; plentiful animals; humidity collapses it")
M("leather","Leather / skins / collagen sheet",("ORG-A",),"solid",0.15,1.5,0.9,-50,100,6,"US",1,"Y",0,note="the 1:29 AM words; weak insulator")
M("chitin","Chitin / chitosan (shell-derived)",("ORG-A","POL"),"powder",0.4,1.4,1.4,-50,200,15,"global",1,"Y",1,note="crab-shell; conductivity not found numerically in the saved report (A)")
M("hydrogel","Water hydrogel (gelatin, agar or cellulose, 95 percent water)",("ORG-P","ORG-A","WAT"),"gel",0.58,3.9,1.0,2,80,3,"global",1,"N",0,note="gelatin is animal-derived; agar and cellulose are plant-derived; dries in vacuum")
# ---- waxes, fats, sugars, acids (organic PCMs)
M("beeswax","Beeswax",("ORG-A","PCM"),"phase-change",0.25,2.0,0.96,-20,150,12,"global",1,"Y",1,Tm=63,Lh=177,note="insect-derived")
M("soywax","Soy or palm wax",("ORG-P","PCM"),"phase-change",0.18,2.1,0.9,-20,150,3,"US",1,"Y",1,Tm=53,Lh=170)
M("tallow","Tallow / lard (animal fat)",("ORG-A","PCM"),"phase-change",0.2,2.0,0.92,-10,200,1.5,"US",1,"Y",1,Tm=38,Lh=115,note="the 1:29 AM words; melts around 30 to 45 C; oxidises (rancid) over time")
M("coconut","Coconut oil / fat",("ORG-P","PCM"),"phase-change",0.17,2.0,0.92,10,200,3,"allies",1,"Y",1,Tm=24,Lh=103)
M("stearic","Stearic acid (fat-derived)",("ORG-P","ORG-A","PCM"),"phase-change",0.17,2.2,0.94,0,200,2,"global",1,"Y",1,Tm=69,Lh=200)
M("lauric","Lauric acid (coconut-derived)",("ORG-P","PCM"),"phase-change",0.16,2.2,0.88,0,200,2.5,"allies",1,"Y",1,Tm=44,Lh=180)
M("eicosane","n-Eicosane (paraffin)",("ORG-O","PCM"),"phase-change",0.2,2.2,0.79,0,200,40,"US",2,"Y",1,Tm=37,Lh=247)
M("paraffin","Paraffin wax (blend)",("ORG-O","PCM"),"phase-change",0.2,2.1,0.8,-10,200,2,"US",2,"Y",1,Tm=52,Lh=200,src="S:23.17")
M("peg","Polyethylene glycol (PEG 1000 to 4000)",("ORG-O","PCM"),"phase-change",0.3,2.2,1.1,0,200,3,"US",1,"Y",1,Tm=45,Lh=160)
M("[REDACTED media B]","[REDACTED media B] (sugar alcohol)",("ORG-P","PCM"),"phase-change",0.7,1.4,1.48,0,200,3,"global",1,"Y",1,Tm=118,Lh=340,src="S:23.18",note="fermentation or corn derived; supercools")
M("xylitol","Xylitol (sugar alcohol)",("ORG-P","PCM"),"phase-change",0.5,1.5,1.5,0,150,4,"global",1,"Y",1,Tm=94,Lh=240)
M("mannitol","Mannitol (sugar alcohol)",("ORG-P","PCM"),"phase-change",0.6,1.4,1.5,0,250,5,"global",1,"Y",1,Tm=165,Lh=300)
# ---- salts and hydrates
M("cacl2h","Calcium chloride hexahydrate",("SAL","PCM"),"phase-change",0.8,1.7,1.6,0,60,0.5,"global",2,"Y",0,Tm=29,Lh=180,note="corrosive; supercools; needs a nucleator")
M("glauber","Sodium sulfate decahydrate (Glauber salt)",("SAL","PCM"),"phase-change",0.5,1.9,1.46,0,60,0.15,"global",1,"Y",0,Tm=32,Lh=250,note="phase separation on cycling")
M("naac","Sodium acetate trihydrate",("SAL","PCM"),"phase-change",0.4,2.1,1.45,0,90,1,"global",1,"Y",0,Tm=58,Lh=265,note="supercools on purpose: heat-on-demand pack")
M("mgcl2h","Magnesium chloride hexahydrate",("SAL","PCM"),"phase-change",0.7,2.0,1.57,0,150,0.3,"global",2,"Y",0,Tm=117,Lh=165,note="corrosive")
M("mgno3h","Magnesium nitrate hexahydrate",("SAL","PCM"),"phase-change",0.6,2.0,1.64,0,120,0.5,"global",2,"Y",0,Tm=89,Lh=160,note="oxidiser")
M("solarsalt","Solar salt (60 NaNO3 / 40 KNO3)",("SAL","PCM"),"phase-change",0.5,1.5,1.85,220,565,0.7,"US",2,"Y",1,Tm=222,Lh=100,note="liquid storage and heat-transport salt, used in solar plants")
M("nacl","Rock salt (NaCl)",("SAL","MIN"),"solid",6.5,0.85,2.16,-270,800,0.1,"global",1,"Y",1)
M("kformate","Potassium formate brine (organic salt)",("SAL","ORG-P","WAT"),"liquid",0.5,3.0,1.3,-45,100,3,"allies",1,"N",0,mu=2.5,note="agricultural-derived anti-freeze, less corrosive than chloride brines")
M("cacl2br","Calcium chloride brine 30 percent",("SAL","WAT"),"liquid",0.5,2.9,1.28,-48,100,0.5,"global",2,"N",0,mu=3.0,note="corrosive")
M("seawater","Seawater",("WAT","SAL"),"liquid",0.6,4.0,1.03,-2,100,0.0,"global",2,"N",0,mu=1.0,note="free at sea sites; corrosive; fouling")
M("zeolite","Zeolite 13X (adsorption heat store)",("MIN","SAL"),"powder",0.2,0.9,0.65,-50,300,2,"global",1,"Y",1,note="stores about 0.5 GJ/m3 as water-sorption heat; charge at 130 to 180 C (A)",Lsorb=0.5)
M("silicagel","Silica gel (adsorption heat store)",("MIN","CER"),"powder",0.2,0.9,0.7,-50,200,2,"global",1,"Y",1,note="stores about 0.2 GJ/m3; charge at 70 to 90 C (A)",Lsorb=0.2)
# ---- water and aqueous
M("water","Water",("WAT",),"liquid",0.60,4.18,1.0,0,100,0.001,"global",1,"N",0,"S:23.17",mu=0.89)
M("ice","Ice",("WAT",),"phase-change",2.2,2.1,0.92,-270,0,0.001,"global",1,"Y",0,Tm=0,Lh=334,note="PPA-2 body material")
M("egw","Ethylene glycol / water 50 percent",("WAT","ORG-O"),"liquid",0.40,3.3,1.07,-37,110,2,"global",3,"N",0,mu=3.4,note="toxic")
M("pgw","Propylene glycol / water 50 percent",("WAT","ORG-O"),"liquid",0.37,3.6,1.04,-34,110,3.5,"global",2,"N",0,mu=5.0)
M("ethw","Ethanol / water 40 percent (plant-derived)",("WAT","ORG-P"),"liquid",0.40,3.6,0.94,-25,78,1.5,"global",3,"N",0,mu=2.8,note="flammable")
M("glycw","Glycerol / water 50 percent (fat or plant-derived)",("WAT","ORG-P","ORG-A"),"liquid",0.43,3.3,1.13,-23,100,2,"global",1,"N",0,mu=6.0)
M("steam","Steam (100 C, 1 atm)",("WAT","GAS"),"gas",0.025,2.0,0.0006,100,400,0.001,"global",1,"N",0)
# ---- dielectric and heat-transfer liquids
M("mineraloil","Mineral (transformer) oil",("ORG-O",),"liquid",0.13,1.9,0.85,-40,130,2,"global",2,"Y",1,mu=15,note="flash point about 145 C")
M("pao","Polyalphaolefin oil",("ORG-O",),"liquid",0.14,2.1,0.80,-60,200,5,"US",1,"Y",1,mu=19)
M("siloil","Silicone oil (5 cSt)",("ORG-O","POL"),"liquid",0.12,1.6,0.92,-50,180,10,"allies",1,"Y",2,mu=4.6)
M("soyester","Natural ester (soy or rapeseed oil)",("ORG-P",),"liquid",0.17,1.9,0.92,-15,250,3,"US",1,"Y",0,mu=60,note="plant-derived dielectric coolant; viscous when cold; oxidises")
M("hfe","Fluorinated dielectric (HFE-7100 class)",("ORG-O",),"liquid",0.069,1.18,1.51,-135,61,100,"allies",2,"Y",0,mu=0.58,twoph=True,note="boils at 61 C; PFAS regulation and supplier exit are a supply risk (A)")
M("fc72","Fluorinated dielectric (FC-72 class)",("ORG-O",),"liquid",0.057,1.1,1.68,-90,56,120,"allies",3,"Y",0,mu=0.64,twoph=True,note="boils at 56 C; PFAS risk")
M("r1233","Low-GWP refrigerant (R1233zd class)",("ORG-O",),"liquid",0.080,1.25,1.27,-100,18,40,"allies",2,"Y",0,mu=0.4,twoph=True,note="boils near 18 C at 1 atm; runs pressurised")
M("ammonia","Ammonia (liquid, pressurised)",("ORG-O",),"liquid",0.50,4.7,0.64,-77,40,0.5,"global",4,"N",0,mu=0.14,twoph=True,note="toxic; PPA-2 thermosyphon fluid (the draft)")
M("co2","Carbon dioxide (liquid or supercritical)",("GAS",),"liquid",0.11,2.2,0.9,-56,31,0.1,"global",2,"Y",0,mu=0.08,twoph=True,note="PPA-2 thermosyphon fluid (the draft); high pressure")
M("propane","Propane (R290)",("ORG-O",),"liquid",0.11,2.5,0.5,-42,60,0.8,"global",4,"Y",0,mu=0.11,twoph=True,note="flammable")
M("therminol","Synthetic heat-transfer oil (to 400 C)",("ORG-O",),"liquid",0.12,2.3,0.9,12,400,6,"US",2,"Y",1,mu=3.0,note="hot transport loops")
# ---- polymers
M("silicone","Silicone gel or elastomer matrix",("POL",),"gel",0.2,1.5,1.05,-55,200,8,"allies",1,"Y",1,note="outgassing-tested grades exist")
M("epoxy","Epoxy matrix",("POL",),"paste",0.2,1.2,1.15,-40,160,8,"global",2,"Y",1)
M("polyimide","Polyimide",("POL",),"solid",0.15,1.1,1.4,-269,400,60,"allies",1,"Y",2)
M("ptfe","PTFE",("POL",),"solid",0.25,1.0,2.2,-200,260,15,"global",1,"Y",2)
M("pir","Polyisocyanurate (PIR) foam",("POL",),"foam",0.023,1.4,0.035,-50,120,3,"US",1,"Y",0,note="PPA-2 insulating envelope (the draft)")
M("xps","Extruded polystyrene foam",("POL",),"foam",0.033,1.3,0.035,-50,75,2,"US",1,"Y",0)
M("mli","Multilayer insulation (aluminised film, vacuum)",("POL","MET","VAC"),"foam",0.0003,1.0,0.02,-269,250,300,"allies",1,"Y",2,note="effective value in vacuum only (A); useless in air")
M("pcmcapsule","PCM micro-capsules (paraffin core, melamine shell)",("PCM","POL","COM"),"powder",0.15,2.0,0.9,0,150,15,"allies",1,"Y",1,Tm=45,Lh=150,note="slurry or paste additive")
# ---- gases and vacuum
M("air","Air",("GAS",),"gas",0.026,1.0,0.0012,-80,300,0.0,"global",1,"Y",0,mu=0.018)
M("n2","Dry nitrogen",("GAS",),"gas",0.026,1.04,0.00115,-196,300,0.1,"global",1,"Y",0,mu=0.018,note="sealed dry case")
M("he","Helium",("GAS",),"gas",0.15,5.19,0.00016,-269,300,30,"US",1,"Y",0,"S:23.17",mu=0.02)
M("h2","Hydrogen",("GAS",),"gas",0.18,14.3,0.00008,-250,300,3,"global",4,"Y",0,mu=0.009,note="flammable")
M("xe","Xenon or krypton (low-k gas fill)",("GAS",),"gas",0.0055,0.16,0.0054,-100,300,3000,"allies",1,"Y",0,note="best gas insulator, very costly")
M("vacuum","Vacuum (no gas path)",("VAC",),"gas",0.0,0.0,0.0,-269,1000,0.0,"global",1,"Y",2,note="removes conduction and convection; leaves radiation only")
# ---- surfaces (alpha = solar absorptance, eps = infrared emittance)
M("osr","Optical solar reflector (second-surface mirror)",("SOL","GLS"),"solid",1.0,0.8,2.5,-269,300,2000,"allies",1,"Y",2,alpha=0.08,eps=0.80,note="space radiator face")
M("whitepaint","White thermal paint (Z93 class)",("SOL","POL"),"paste",0.3,1.0,1.4,-180,200,60,"US",1,"Y",1,alpha=0.15,eps=0.90)
M("blackpaint","Black paint",("SOL","POL","CAR"),"paste",0.3,1.0,1.4,-180,200,20,"global",1,"Y",1,alpha=0.95,eps=0.90)
M("goldfoil","Gold foil",("SOL","MET"),"solid",317,0.13,19,-269,500,50000,"allies",1,"N",2,alpha=0.30,eps=0.03)
M("polal","Polished aluminium foil",("SOL","MET"),"solid",237,0.9,2.7,-269,400,4,"global",1,"N",2,alpha=0.10,eps=0.05,note="the space foil / blanket words (12:51 AM 17 Nov)")
M("blackchrome","Selective absorber (black chrome class)",("SOL","MET"),"solid",100,0.5,7,-100,400,200,"allies",1,"N",2,alpha=0.95,eps=0.10)
M("basaltdust","Dark basalt dust (solar absorber, regolith-like)",("SOL","VOL","DUS"),"powder",0.15,0.84,1.5,-270,900,0.05,"US",1,"Y",2,alpha=0.90,eps=0.90,note="the 'solar' and 'volcanic' words together")
M("regolith","Lunar-type regolith (basaltic dust, in vacuum)",("VOL","MIN","DUS"),"powder",0.01,0.8,1.5,-270,1000,0.0,"lab",1,"Y",2,note="on the Moon in vacuum the loose top layer is a very good insulator; value from public lunar literature, range 0.001 to 0.02 (A)")
for _k,_v in MATS.items: _v["words"]=[]
# ---- tags to the words (what in the words this material answers)
W_ORG="12:51 AM 17 Nov 'all mats from organic'"; W_MET="12:51 AM 17 Nov 'to metals'"; W_DUS="12:51 AM 17 Nov 'to dusts to powders'"; W_GAS="12:51 AM 17 Nov 'to gas to water'"; W_COMBO="12:51 AM 17 Nov 'to combos'"
W_SOLAR="12:51 AM 17 Nov 'to solar to volcanic stuff'"; W_PRE="16 Nov question (CONCEPT 23.17) ''"; W_ANIM="1:29 AM 17 Nov ''"
W_130="1:30 AM 18 Nov 'gels, liquids, gases, pastes, powders, solids, combos'"
def tagwords:
    for v in MATS.values:
        c=set(v["cats"])
        if c&{"ORG-P","ORG-A","ORG-O"}: v["words"].append(W_ORG)
        if "MET" in c: v["words"].append(W_MET)
        if "DUS" in c or v["form"]=="powder": v["words"].append(W_DUS)
        if "GAS" in c or "WAT" in c: v["words"].append(W_GAS)
        if c&{"SOL","VOL"}: v["words"].append(W_SOLAR)
        if v["id"] in ("sand","mud","foamglass","polal","glass","kaolin","water","air"): v["words"].append(W_PRE)
        if v["id"] in ("down","tallow","leather","wool"): v["words"].append(W_ANIM)
        v["words"].append(W_130)
tagwords
# ---- formulation families: matrix x filler x shape. Fractions are SWEEP POINTS, not recipes.
MATRICES=["silicone","epoxy","mineraloil","pao","siloil","soyester","glycw","beeswax","soywax","tallow","paraffin","peg","water","egw","hydrogel","[REDACTED media A]","cement","ice"]
FILLERS=["al2o3","zno","mgo","aln","bn","sic","diampow","graphite","gnp","cnt","cu","ag","al","silica","caco3","kaolin","basaltdust","carbonblack","biochar","cnf","ironpow","pcmcapsule","pumice","hydroxy"]
SHAPES={"sphere":dict(A=1.5,phim=0.64),"bimodal sphere":dict(A=1.5,phim=0.78),"flake":dict(A=3.0,phim=0.52),"fibre":dict(A=6.0,phim=0.40)}
DIAMETERS_um=[0.05,0.3,1,3,10,30,100]       # particle diameter sweep
FRACTIONS=[0.05,0.10,0.20,0.30,0.40,0.50,0.60,0.70]   # volume fraction sweep points
RK=5e-9                                       # interfacial (Kapitza) resistance m2K/W (A)
# ---- slots (where a medium is used in the inventions) and what they demand
SLOTS={
"TOP-TIM":dict(role="COOL-IF",what="tower top to lid or plate",mm2KW_today=15,mm2KW_LM=4,diel_needed=False,vac_needed=False,Tmax=110,units="mm2K/W",the="23.17 L1; chip line K14"),
"SIDE-WRAP":dict(role="COOL-SOL",what="side-wall wrap carrying heat to the plate",diel_needed=False,vac_needed=False,Tmax=110,units="W/K per tower",the="23.17 L2; K14"),
"BOND-FILL":dict(role="COOL-IF",what="gap between dies (filled bond, pillars)",diel_needed=True,vac_needed=False,Tmax=110,units="x of baseline Rif",the="23.17 L3; K14"),
"CAVITY":dict(role="COOL-FLU",what="interlayer coolant cavity inside the tower",diel_needed=True,vac_needed=False,Tmax=110,units="mm2K/W per cavity",the="23.17 L5; the 'hollow' 10:38 AM 17 Nov; K13 K14"),
"LOOP":dict(role="COOL-FLU",what="package cold plate and rack loop",diel_needed=False,vac_needed=False,Tmax=110,units="rank",the="23.18; K21; PPA-4 warm-water loop"),
"STORE":dict(role="STORE",what="burst or reverse-mode heat store (45 to 120 C)",diel_needed=False,vac_needed=False,Tmax=200,units="J/cm3",the="12:51 AM 17 Nov 'reverse ... feed storage unit/s'; 23.18; K22"),
"MOVE":dict(role="MOVE",what="thermosyphon, heat pipe or long loop fluid",diel_needed=False,vac_needed=False,Tmax=200,units="merit",the="PPA-2 thermosyphon; PPA-5 thermal path; claims 173-174"),
"HEATER":dict(role="HEAT",what="cold start and reverse-mode heating",diel_needed=False,vac_needed=False,Tmax=200,units="Wh/kg",the="12:51 AM 17 Nov reverse mode; X07 cold start"),
"COVER":dict(role="COVER",what="covers, blankets, outboard fill, enclosure fill",diel_needed=False,vac_needed=False,Tmax=200,units="W/mK",the="12:51 AM 17 Nov covers and blankets; claim 197 uses; K25"),
"SURFACE":dict(role="SURF",what="radiator or solar surface",diel_needed=False,vac_needed=True,Tmax=200,units="alpha/eps",the="10:44 PM 16 Nov radiator; K29"),
"SHELL":dict(role="SHELL",what="PPA-2 pontoon or fibre-ice body, PPA-3 voids",diel_needed=False,vac_needed=False,Tmax=100,units="W/mK",the="PPA-2, PPA-3 drafts"),
}
# ---- slot scoring weights (sum 1). dims: perf, range, cost, supply, safety, space (vacuum/radiation), climate. Weights are a documented choice (A); sensitivity is run.
WEIGHTS={"TOP-TIM":dict(perf=.40,range=.10,cost=.10,supply=.10,safety=.10,space=.10,climate=.10),"SIDE-WRAP":dict(perf=.40,range=.05,cost=.15,supply=.10,safety=.10,space=.10,climate=.10),
"BOND-FILL":dict(perf=.35,range=.10,cost=.10,supply=.10,safety=.15,space=.10,climate=.10),"CAVITY":dict(perf=.35,range=.10,cost=.10,supply=.10,safety=.20,space=.05,climate=.10),
"LOOP":dict(perf=.30,range=.15,cost=.15,supply=.10,safety=.15,space=.05,climate=.10),"STORE":dict(perf=.35,range=.15,cost=.10,supply=.10,safety=.10,space=.10,climate=.10),
"MOVE":dict(perf=.35,range=.15,cost=.10,supply=.10,safety=.15,space=.05,climate=.10),"HEATER":dict(perf=.30,range=.15,cost=.10,supply=.10,safety=.20,space=.05,climate=.10),
"COVER":dict(perf=.35,range=.05,cost=.15,supply=.10,safety=.10,space=.15,climate=.10),"SURFACE":dict(perf=.40,range=.05,cost=.10,supply=.10,safety=.05,space=.20,climate=.10),
"SHELL":dict(perf=.30,range=.05,cost=.20,supply=.15,safety=.10,space=.05,climate=.15)}
# ---- maturity tiers used to map media to the existing cooling classes (what is buyable at the horizon)
MATURITY={"today":"commercial products or standard industrial practice","near":"pilot or early commercial (about 2028 to 2030)","ceiling":"lab or research grade"}
TODAY_OK={"al2o3","zno","mgo","aln","bn","sic","diampow","graphite","cu","ag","al","silica","caco3","kaolin","basaltdust","carbonblack","pumice","cnf","ironpow","pcmcapsule","hydroxy","biochar"}   # fillers already in commercial pastes or composites
TODAY_MATRIX={"silicone","epoxy","mineraloil","pao","siloil","soyester","paraffin","peg","water","egw","[REDACTED media A]","cement","beeswax","soywax","tallow","glycw","hydrogel","ice"}
NEAR_ONLY={"gnp"}; CEILING_ONLY={"cnt"}   # filler needing pilot (near) or lab (ceiling) status
# ---- manufacturing media: heating and cooling media inside the making of chips, towers, packages and media (known art; recipes not recorded)
MFG=[
("M01","Wafer thinning and grinding","chilled deionised water plus slurry","cooling and lubrication","DUS WAT","Section 25; tower tiles"),
("M02","Hybrid bonding anneal","dry nitrogen or forming gas, 200 to 300 C oven","heating atmosphere","GAS","tile and tower bonding"),
("M03","Solder reflow","nitrogen oven, or vapour-phase fluorinated fluid at fixed boiling point","heating medium","GAS ORG-O","package assembly"),
("M04","Sintered silver bond","paste cured at 200 to 250 C under pressure","heating, then solid bond","MET","base to tile, side foil"),
("M05","Underfill and thermal-paste cure","oven or hot plate, 100 to 165 C","heating","POL COM","bond fill, TIM"),
("M06","Burn-in and thermal test","fluorinated or glycol thermal-fluid baths, -40 to 150 C","heating and cooling fluid","ORG-O WAT","claim 98 test and burn-in thermal control"),
("M07","Tile known-good sort","thermal chuck, chilled liquid","cooling","WAT","claim 96 tile test"),
("M08","Glass or ceramic carrier firing","kiln atmospheres; slow cool","heating atmosphere","CER GLS","claim 100 ceramic carrier"),
("M09","Liquid-metal TIM fill","glove-box dry argon or nitrogen","protective gas","GAS MET","top TIM"),
("M10","Foam-glass and fibre-ice making","blown glass cullet; frozen fibre slurry layers at -15 to -20 C","heating, cooling","GLS WAT ORG-P","PPA-2, PPA-3 drafts"),
("M11","PCM compounding","melt-blend above the melt point, then cool","heating","PCM ORG-A ORG-P","store media"),
("M12","Cryogenic or chilled test","liquid nitrogen vapour or chiller","cooling","GAS","cold-start screens"),
("M13","Laser weld and brazing","shield gas, water-cooled fixtures","cooling and gas","GAS WAT","PPA-3 panels; heat-sink brazing"),
("M14","Cement shell cure","steam or ambient wet cure","heating, water","CER WAT","PPA-2 pontoon shell"),
]

# ---- content addenda (still before any sim): extra moving fluids, two-phase bands, channel geometry, pump budget, merit-number properties
M("methanol","Methanol (heat-pipe fluid)",("ORG-O",),"liquid",0.20,2.5,0.78,-90,100,0.5,"global",4,"Y",0,mu=0.55,twoph=True,note="toxic, flammable; heat pipes")
M("acetone","Acetone (heat-pipe fluid)",("ORG-O",),"liquid",0.16,2.2,0.78,-90,100,1,"global",3,"Y",0,mu=0.31,twoph=True,note="flammable; heat pipes")
for _i in ("methanol","acetone"): MATS[_i]["words"]=[W_ORG,W_130]
# two-phase flow-boiling heat-transfer coefficient bands, W/m2K on heated footprint (published-range class bands, A): (low, mid, high)
TWOPH_H={"water":(50e3,80e3,150e3),"ammonia":(30e3,50e3,90e3),"co2":(30e3,55e3,100e3),"propane":(20e3,35e3,55e3),"r1233":(18e3,28e3,45e3),"hfe":(8e3,15e3,25e3),"fc72":(6e3,12e3,20e3),"methanol":(25e3,40e3,70e3),"acetone":(15e3,28e3,45e3)}
# microchannel geometry for the water-anchored relative model (A): top-die channels and interlayer cavity
GEO=dict(top=dict(w=50e-6,H=300e-6,t=50e-6,L=11e-3,Nu=6.5,anchor_mm2KW=13.0),cavity=dict(w=50e-6,H=150e-6,t=50e-6,L=11e-3,Nu=6.5,anchor_mm2KW=60.0),k_si=130.0)
DP_SWEEP_kPa=[50,100,200,400,800]; PUMP_CAP_W_PER_TOWER=10.0*float(__import__('os').environ.get('ETA','1.0')); CAVITIES_PER_TOWER=16; A_H_m2=1.4e-4
# merit-number properties (T C, rho_l kg/m3, sigma mN/m, hfg kJ/kg, mu_l mPa s) at stated temperatures (H)
MERIT={
"ammonia":[(-10,650,29.5,1296,0.19),(40,580,16.8,1100,0.11)],
"co2":[(-10,982,7.0,256,0.12),(30,598,0.5,60,0.05)],
"propane":[(-10,553,10.5,391,0.15),(40,490,4.6,340,0.09)],
"water":[(40,992,69.6,2406,0.653),(100,958,58.9,2257,0.282)],
"r1233":[(40,1225,10.5,175,0.30)],
"hfe":[(40,1440,12.0,112,0.50)],
"methanol":[(40,765,20.7,1100,0.45)],
"acetone":[(40,760,21.0,520,0.28)],
}
# interface and packing inputs for the formulation model
BLT_FACTOR=2.5; BLT_MIN_um=8.0; RC_PER_INTERFACE_mm2KW=1.0; PASTE_ETA_REL_MAX=300.0; LIQ_ETA_REL_MAX=3.0
# bond-fill model inputs
BOND=dict(gap_um=1.0,k_oxide=1.4,R_fixed_mm2KW=0.3)
# side-wrap model inputs (calibrated so a 25 um pyrolytic graphite sheet = 2.0 W/K, the saved C1/C2 value; contact-limited cap 6 W/K)
WRAP=dict(g_ref=2.0,kt_ref=1950*25e-6,cap=6.0,thick_um=[12,25,50,100])
# store and heater windows
STORE_WIN=dict(inpkg=(45,85),ext=(45,120)); STORE_SLAB_mm=5.0
# enclosure reference for cover ranking
COVER_REF=dict(area_m2=1.0,thick_mm=50,dT=50)
# PPA-2 module geometry and draft numbers
PPA2=dict(L=50.0,W=20.0,D=6.0,t_ins_mm=200,dT=35.0,draft_leak_kW=13.0,fibres=[0.02,0.06,0.10,0.14])
# deep-space radiator environment (as in the saved radiator screen)
RAD=dict(env_W_m2=150.0,sigma=5.670374419e-8,T_loop_C=[45,65,85,100])

# ---- content addendum 3 (found by the physics check, see fixes F6): vapour properties for the two-phase flow (choking) limit, saturated at 45 C (H), v_max and flow area
VAP=dict(Tsat_C=45,v_max_m_s=50.0,A_flow_cavity_m2=110*50e-6*150e-6,A_flow_top_m2=110*50e-6*300e-6,
 fluids={"water":(0.065,2394),"ammonia":(13.5,1070),"propane":(33.0,330),"r1233":(14.3,172),"hfe":(4.5,110),"methanol":(0.85,1090),"acetone":(1.49,520),"co2":None})   # (rho_vapour kg/m3, hfg kJ/kg); CO2 has no liquid above 31 C
