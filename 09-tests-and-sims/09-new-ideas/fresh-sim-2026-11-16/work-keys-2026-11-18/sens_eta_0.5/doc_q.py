# -*- coding: utf-8 -*-
from doc_common import *
import re
OLD=open("/workspace/legal/backups/CPU-OPEN-PROBLEMS-2026-11-18.md.pre-redo-final-20261118-013420").read
blocks={}
for m in re.finditer(r"\*\*(\d+[a-f]?)\. .*?(?=\n\*\*\d+[a-f]?\. |\n\nRules that still hold)",OLD,re.S): blocks[m.group(1)]=m.group(0).strip
NEW=[
("22","Organic line.","Do you want a named family of plant- and animal-derived pastes, waxes, esters and fibres (beeswax and soy-ester pastes, soy wax, fibre-ice) as one of your cooling-media lines?","Your  words 'organic for example'. Best organic paste about 6.5 mm2K/W; commodity pastes are known art, so this is a trade-secret line (MC2, MC3)."),
("23","Boiling fluid for the ceiling.","The ceiling classes (C5 to C7) need a boiling fluid in the cavities. Do you want ammonia (toxic, most heat), propane (flammable), R1233zd (a PFAS-class fluid, below C5), or to keep the ceiling as a goal only?","Water and CO2 boiling were found impossible in 150 um cavities. Each fluid needs a hazard review before use (MC1)."),
("24","Side wrap size.","Do you want the graphite side wrap sized 50 to 100 um (4 to 6 W/K) instead of the 25 um in your drafts (2 W/K)?","A sizing option from the media pass; it changes no claim. About +31 percent tower heat today."),
("25","Water or dielectric in the cavities.","For the near-term package, do you want passivated water (best, conducts electricity if it leaks) or a dielectric single-phase fluid (about half the heat)?","Class MB versus MB-d: 1,123 W versus 525 W per tower."),
("26","Heat store and heater.","Which should be the default pack: sodium acetate in foam (best store), copper block (fast and cheap), zeolite (best heater, needs a dry charge), or sodium acetate click-pack (heat on demand)?","Choices MC5 and MC10. Practical sodium acetate heat is 20 to 35 percent below the lab value."),
("27","Moon and Mars.","Which surface do you want first: Moon equator (long 354-hour night), Moon pole (cold shadow, warm ridge), or Mars (thin gas, weak convection)? Do you want regolith burial for Moon modules as an insulator (it is not a radiator)?","Screens are done (gap table). Choices MC6 and MC12."),
("28","Shock and seismic.","Do you want powder-damping cells and gel mounts as the standard shock and seismic pack?","Powder damping is best in every case tested; the solder-ball margin falls to 1.6 only at 2,000 g pyroshock (MC7)."),
("29","Salt air, humidity and dust.","Do you want a sealed dry case with desiccant and a hermetic seal as the rule for corrosion places, with an outside radiator instead of air filters for dust?","Silicone seals let in 77 g of water over 15 years (0.31 kg desiccant); epoxy 3.9 g; hermetic none (MC8)."),
("30","Deep sea.","For deep modules do you want an oil-filled pressure-compensated case (thin 3 mm wall, oil thickens 9 times at 11 km) or a sealed steel cylinder (18, 85 or 482 mm wall at 1, 4 or 11 km)?","Foam glass crushes near 100 m (MC9)."),
("31","Cold start.","For winter and polar places do you want potassium formate in the loop (the only coolant that stays liquid to -45 C; none survive -55 C) plus a heat-on-demand pack, or a drain-back loop?","MC10. Warm-up pack sizes are in the gap table."),
("32","Recipes: trade secret or patent.","Should paste, gel and powder recipes stay trade secrets under NDA, or do you want counsel to look at any of them for protection?","Nothing is sent to counsel without your OK. Recipes are held as trade-secret options."),
("33","Tiers T1 to T3.","Do you want the saved T1, T2 and T3 builds re-opened one by one with the new media, for cost and size (they are not heat-limited, so speed will not change)?","Honest limit of this pass."),
("34","Limit of 'all the climates n space'.","Do you also want screens for lightning and electrical storms, fire and wildfire smoke, flood and tsunami, and hail or ice loading?","Not yet screened. Gap list, section 7.2 of the full report."),
]
def build:
    o="# CPU, qubit, space and media: newest open problems for project (rebuilt "+TS+")\n\n"
    o+=box(["These are problems, not answers. Answer any you like, in your own words, in any order. Skip any you don't want.","Whatever you write is yours and gets logged word for word with the date.","Problems 1 to 9f are your original nine (unchanged). 10 to 21 came from the space pass (16 and 19 are now covered and dropped). 22 to 34 are new from the media, places and gaps pass."])
    o+="Asked verbatim  18 Nov: \"Then ask questions again\". Your  18 Nov pick of the 28 new joins is recorded (inventor pick). Your  ask to \" ... plus any new questions\" is done here: the nine are kept with all bullets, results are added below each, and new questions follow.\n\n"
    o+="Results behind these: `FULL-REPORT-REDO-2026-11-18.md` (with PDF), `HEATING-COOLING-MEDIA-2026-11-18.md`, `REDO-ALL-INVENTIONS-2026-11-18.md`.\n\n"
    o+="## The original nine problems (1 to 9f), with what the redo adds\n\n"
    adds={"1":"Redo result: cooling and power around a core are covered, and the media pass lets a core package carry more heat (class MA +31 percent today). Decode and run are still open.",
     "2":"Redo result: nothing new. Still open.","3":"Redo result: the level counts per placement are unchanged. Rules still open.","3b":"Redo result: nothing new.","4":"Redo result: nothing new.",
     "5":"Redo result: the freed fan volume can hold a heat store (sodium acetate in foam, 506 J/cm3) or a heater pack; this joins your  picks.","6":"Redo result: nothing of yours here; nothing new.","7":"Redo result: none.","8":"Redo result: the cold stage is still open. Cold-side media (ammonia, CO2) exist but need a cryo stage that is not yours.",
     "9a":"Redo result: none.","9b":"Redo result: none.","9c":"Redo result: none.","9d":"Redo result: none.","9e":"Redo result: none.","9f":"Redo result: none."}
    for k in ["1","2","3","3b","4","5","6","7","8","9a","9b","9c","9d","9e","9f"]:
        b=blocks.get(k)
        if b is None: continue
        o+=b+"\n   "+adds[k]+"\n\n"
    o+="## From the space pass (10 to 21), kept or dropped\n\n"
    for k in ["10","11","12","13","14","15","17","18","20","21"]:
        o+=blocks[k]+"\n\n"
    o+="**Dropped (answered or now covered):** 16 *Places with no screen yet* is covered by the gap screens (Moon, planets, shock, corrosion, dust, deep sea, radiation, cold start). Remaining places are asked as 34. 19 *Later generations in every place* is covered: Gen-2.5, Gen-3 low/mid/high and Gen-4 low/high were run for every place (saved projections, A). Problem 17 now also covers the Gen-3a/b/c labels.\n\n"
    o+="## New problems from the media, places and gaps pass (22 to 34)\n\n"
    for n,t,q,w in NEW: o+=f"**{n}. {t}** {q}\n   Why it is asked: {w}\n\n"
    o+="Rules that still hold: the ideas stay the; any answer is logged verbatim with the date; nothing is filed, sent, paid or shared; military stays generic and held for counsel; trade secrets stay under NDA; nuclear stays separate; HoldGate and TwinPath are classical.\n"
    return o
if __name__=="__main__":
    print(len(blocks),sorted(blocks)); open(FS/Q_DOC,"w").write(build)
