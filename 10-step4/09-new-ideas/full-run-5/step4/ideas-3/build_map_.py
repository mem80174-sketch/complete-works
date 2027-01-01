""" line map. Every one of the 359 distinct lines is mapped to the item its WORDS are about (rows cite whole messages, so the citing rows are kept only as a fact),
and every line that names alternatives, a combo, try-all, or start-here-and-go-up is an option line ranked on an item model or walked as SWEEP.
Only process / chat / instruction / record text with no design alternative stays NOTOPT, with the verbatim line kept in IDEA-RANKS-.json."""
R='/workspace/legal/09-new-ideas/full-run-/'
OLD={}
for l in open(R+'step4/ideas-/line_map_.txt'):
    p=l.rstrip('\n').split('|'); OLD[int(p[0])]=p[1:]
CITED={}
for l in open(R+'scratch-distinct-list-.txt'):
    a=l.split(' ',4); CITED[int(a[0])]=['INV'+x for x in a[3].split(',')]
# ---- right item for lines whose message is cited by more than one row (by what the words are about)
IT={5:'133',6:'133',8:'133',9:'133',10:'133',11:'133',13:'128',18:'394',19:'392',20:'392',21:'392',22:'392',25:'255',44:'128',45:'128',46:'129',47:'128',48:'128',49:'134',
    70:'049',71:'049',74:'119',75:'122',76:'122',82:'036',101:'181',102:'181',103:'181',106:'181',107:'181',109:'181',111:'186',112:'186',113:'186',114:'119',116:'186',117:'186',
    120:'186',121:'186',125:'186',126:'186',127:'195',129:'119',138:'195',139:'119',140:'195',141:'195',170:'317',171:'317',172:'317',174:'317',177:'317',184:'320',186:'320',
    201:'320',202:'320',206:'320',207:'320',208:'320',209:'320',267:'392',293:'392',294:'392',295:'392',296:'391',297:'392',299:'392',300:'392',301:'392',302:'392',303:'392',304:'392',305:'392',306:'392',
    308:'392',309:'392',310:'393',311:'393',312:'392',313:'394',315:'392',316:'394',317:'392',318:'392',319:'392',320:'394',321:'394',322:'394',323:'392',324:'394',
    124:'193',337:'398',338:'398',339:'398',341:'398',347:'395',348:'395',350:'395',351:'395'}
# ---- Q / P lines re-read against the words: put back as option lines, or kept as NOTOPT with a reason
NEW={
 0:('045','NAME','Aarkion;a better name','name choice: no physics metric; clearance is the lawyer\'s; kept open and visible (not dropped)'),
 2:('044','tiers','max tiers;fewer tiers',''),
 3:('393','NOTOPT','journal note carried in the row (record)'), 4:('393','NOTOPT','chat remark'),
 7:('133','NOTOPT','threat list (what the layers act against), not design alternatives'), 12:('128','NOTOPT','benefit statement'),
 14:('133','NOTOPT','remark'),15:('133','NOTOPT','duplicate remark'),
 33:('128','SWEEP','layers','try-all: "and or other stuff I have" -> every layer type of the is in the layers walk (all stacked = the "all" option)'),
 34:('128','NOTOPT','question to the analysis about the record'),35:('128','NOTOPT','question'),
 36:('089','NOTOPT','relay rule text (not the option words)'),37:('090','NOTOPT','relay rule text (not the option words)'),
 38:('109','NOTOPT','quality wish'),41:('120','NOTOPT','process wish'),
 43:('124','SWEEP','apply-all','the apply-all: direct AND conceptual methods both applied (both kept; no order)'),
 50:('129','NOTOPT','fragment'),53:('133','NOTOPT','requirement statement'),
 62:('141','SWEEP','layers','try-all combos: bubbles stacked with the other layers ("all" option of the layers walk)'),
 65:('142','NOTOPT','public / private split remark (lawyer)'),67:('144','NOTOPT','remark'),
 68:('143','SWEEP','layers','try-all fragment "the other options": every named option of the message is on its own ranked line'),
 31:('049','ba_seed','gas;one of the other things (thermoelectric semi);tiny BA seed',''),
 32:('058','nozzle_paths','nozzle (single, take lots in, fire it out);pathways (tons of extra);both (pathways each with a nozzle)',''),
 77:('049','ba_seed','semi;super',''),
 78:('049','NOTOPT','supply / cost remark'),79:('044','NOTOPT','process instruction (notes on hard / easy to get)'),80:('044','NOTOPT','wish for options'),
 87:('122','store_room','new semi (better than silicon);catch and shoot back out',''),
 90:('122','path','separate;adjacent;combined','racks (separate) vs no racks parts on the walls (adjacent) vs combined into the walls'),
 91:('394','NOTOPT','outcome remark'),
 92:('394','SWEEP','size','try-all "any size or amounts": the size model walks small boats to massive ships'),
 93:('394','gears','gear shifter (stepped);continuous',''),
 95:('181','SWEEP','cooling/queue/path/buffer','try-all "use all my stuff and words": every option of the on the 181 lines is ranked'),
 96:('181','NOTOPT','aim (longevity and throughput are the two metrics, not alternatives)'),97:('181','NOTOPT','wish'),
 104:('186','throughput','larger/faster converter;more efficient converter;both (larger and more efficient)','"a new piece of some combo"'),
 105:('186','NOTOPT','fragment'),108:('186','NOTOPT','problem statement'),110:('186','NOTOPT','wish'),
 115:('186','conduct','semiconductor (silicon);copper;silver;aluminum','"semis or equivalents" at the connecting points: all mats'),
 119:('186','NOTOPT','conditional remark'),
 122:('186','order','vending machine (ordered);slot machine (random)',''),
 123:('186','order','register (fixed slots);vending machine (ordered);slot machine (random)',''),
 128:('195','boost_place','at the ADC (after the link);at the source (before the link)',''),
 130:('186','convert036','new replacement;improved replacement;with analog front end;direct waves-to-bits','bits, waves or other energy types: converter options'),
 134:('193','NOTOPT','question (no alternative named)'),
 137:('193','SWEEP','optics','try-all "or any shape and order": prism placements walked in the optics model'),
 142:('119','SWEEP','recapture','routing to this or others: recapture rule keeps every return (all walked)'),
 143:('195','convert036','new replacement;improved replacement;with analog front end',''),
 144:('036','convert036','modified version (the CPU core);new replacement;improved replacement',''),
 145:('036','convert036','new replacement;improved replacement;with analog front end',''),
 146:('036','convert036','direct waves-to-bits;with analog front end',''),
 155:('396','catalyst','old (pellet / 2-way);modern (3-way monolith)',''),
 158:('396','SWEEP','energy','try-all "": every carrier incl. nuclear in the energy model'),
 159:('396','SWEEP','laser/optics','"": every laser count / timing and placement option walked'),
 161:('396','NOTOPT','process instruction'),162:('396','NOTOPT','time remark'),163:('396','NOTOPT','process instruction (iterate)'),
 167:('290','NOTOPT','relay note'),168:('290','NOTOPT','SEALED lane, named only (not opened)'),
 169:('317','tagging','color code;frequency (vibrational);frequency (magnetic resonance)',''),
 173:('317','NOTOPT','remark'),175:('317','NOTOPT','safety rule'),
 176:('317','resolution','electron beam;mould;light (DUV)','older TVs: electron beam (CRT class)'),
 178:('317','media','gases;fluids','vats of gas and liquids'),
 179:('317','build_order','inside-out;outside-in (reverse)',''),
 180:('317','SWEEP','resolution','start here and go down: thinner / smaller walked to the tool limit'),
 181:('317','hole_make','melt;vaporise / ablate;degrade (chemical)',''),
 182:('317','NOTOPT','scope remark'),
 183:('317','SWEEP','all 317 models','try-all incl. old or ruled no good: no option dropped'),
 185:('320','legs','legs (3 and up)','the "all but walker 1-2 legs": start at 3 and go up'),
 189:('391','wave_methods','break bonds;magnetic;take and use','thinning / stretching: no separate physics in the model (stated)'),
 192:('317','SWEEP','ir','jets / planes / drones or anything: platforms, every one walked on the ir model'),
 195:('317','NOTOPT','filing-scope remark'),
 196:('318','attach','versions (one per terrain);quick attachments (one base)',''),
 197:('394','NOTOPT','personal remark'),
 198:('396','DIR','more power;less heat','the words: ""'),
 199:('396','base','land;carrier;island',''),
 203:('320','delivery','space;plane;ICBM;cruise missile','from space via spiders or different types'),
 204:('320','beam_store','store at the rig (space or on site);beam back to earth / cities',''),
 205:('320','storm_goal','harness;disrupt;disperse;reroute;weaken',''),
 210:('320','NOTOPT','tier policy question (C using P), not a design'),
 219:('329','creature','armor;pill bug;mole;armor + pill bug;armor + mole;pill bug + mole;armor + pill bug + mole','the combos: every subset of armor, pill bug, mole walked'),
 220:('329','creature','armor;pill bug;mole;armor + pill bug;armor + mole;pill bug + mole;armor + pill bug + mole','roll with momentum or run; running speed the, open'),
 222:('394','leak_detect','outside layer;one inner layer;some layers',''),
 223:('388','sense_kind','combo (transducer + processing);hardware;software','taste for measuring / sorting / mats'),
 224:('388','sense_kind','digital;virtual;mechanical;analog;software;hardware;combo (transducer + processing)',''),
 225:('396','SWEEP','energy','try-all "or other things I have"'),226:('396','NOTOPT','fragment'),
 230:('341','NOTOPT','word "Options"'),
 232:('341','SWEEP','path/media/lattice','try-all "try all my stuff": every option of the 341 lines ranked'),
 234:('341','NOTOPT','output-order instruction (civilian or domestic tiers first): presentation, both kept'),
 236:('396','NOTOPT','adoption record'),245:('390','NOTOPT','remark'),258:('394','NOTOPT','run request'),
 259:('357','NOTOPT','rule (backwards compatible above C)'),
 260:('394','DIR','double latch;lesser latches','the pick: "The double latch was best" (lesser kept for licensing)'),
 261:('396','NOTOPT','remark (tests decide)'),
 262:('396','energy','electric/batteries;diesel/fuel','the new engines or batteries for the short-distance ones'),
 264:('370','crew','spiders;normal crew',''),
 266:('394','NOTOPT','process remark'),268:('390','NOTOPT','filing instruction'),
 269:('393','fuel_source','debris;on site fuel',''),
 270:('393','NOTOPT','question about earlier answers (brought in and flown or on board): logistics question, record'),
 271:('394','NOTOPT','market remark'),272:('394','NOTOPT','licensing rule'),
 275:('396','NOTOPT','relay note'),
 277:('396','path','combined;separate;adjacent','split cells: hold both (combined), one and one (separate), or combos'),
 278:('396','NOTOPT','status note'),
 282:('386','pins','adjustable comb pins;fixed pins',''),
 287:('386','SWEEP','conduct/insul (all mats)','try-all mats: all listed mats walked'),
 288:('386','SWEEP','lanes width x pattern grid','try-all shapes / sizes / thickness / patterns: the lanes grid (all cells enumerated)'),
 289:('386','NOTOPT','scope instruction'),
 290:('387','SWEEP','sense','all species / all things: every sense channel in the sense model'),
 291:('388','SWEEP','sense_kind','all species feeding parts: every kind in the model'),
 292:('389','SWEEP','sense','all anatomy: every channel in the sense model'),
 298:('392','NOTOPT','reference to public / fan designs (PUBLIC, not the)'),
 307:('392','NOTOPT','drawing note'),
 314:('394','SWEEP','all 394 models','try-all ""'),
 325:('394','flood_use','flush;reuse for energy;fuel;batteries;filter to drink',''),
 326:('394','NOTOPT','buyer remark'),
 327:('394','NOTOPT','market question (uses besides fishing, cargo, rescue)'),
 328:('394','NOTOPT','scope (no weapons)'),
 330:('395','NOTOPT','outgoing-text rule'),331:('396','NOTOPT','remark (done elsewhere; that best option is not found in the sources, not invented)'),
 332:('398','chamber','air making electricity (recapture);fuel method',''),
 333:('398','chamber','fuel method;air making electricity (recapture)',''),
 334:('398','NOTOPT','relay note'),335:('398','NOTOPT','relay note'),
 336:('398','coolant_net','vein (branched);straight channels','"The vein thing is just one"'),
 340:('395','frame','outside;inside;both',': outside / inside / both, also possibly for the engine; nothing locked as only the frame'),
 342:('398','NOTOPT','tier wish'),
 343:('398','SWEEP','engine combos / hybrids','the engine designs: single bell and split legs both kept (split-leg walk extended to 60), holes walk, mixed sizes; thrust / mass / Isp the-OPEN'),
 344:('398','feed','batteries;fuels',''),
 345:('397','NOTOPT','process remark'),346:('397','NOTOPT','process remark'),349:('397','NOTOPT','filing remark'),
 352:('398','NOTOPT','licensing remark and naming question'),353:('398','NOTOPT','fragment'),354:('397','NOTOPT','process remark'),355:('397','NOTOPT','remark'),
 356:('397','NOTOPT','tier-output instruction'),357:('397','NOTOPT','tier-output instruction'),358:('397','NOTOPT','remark'),
 # ranked lines re-read: process words, not options
 337:('398','NOTOPT','"Or adding" after "" (request, not an option)'),
 347:('395','NOTOPT','"Or adding." in "." (the later process)'),
 348:('395','NOTOPT','"Or removing." same process sentence'),
 338:('398','engine_move','all;some','"" (how they move: the, open)'),
}
out=[]; MISS=[]
for n in sorted(OLD):
    cited=CITED[n]
    if n in NEW:
        e=NEW[n]; item='INV'+e[0]; kind=e[1]
        if kind=='NOTOPT': out.append('%d|%s|NOTOPT|%s|%s'%(n,item,e[2],','.join(cited)))
        elif kind=='SWEEP': out.append('%d|%s|SWEEP|%s|%s|%s'%(n,item,e[2],e[3],','.join(cited)))
        elif kind=='DIR': out.append('%d|%s|DIR|%s|%s|%s'%(n,item,e[2],e[3],','.join(cited)))
        elif kind=='NAME': out.append('%d|%s|NAME|%s|%s|%s'%(n,item,e[2],e[3],','.join(cited)))
        else: out.append('%d|%s|MODEL|%s|%s|%s|%s'%(n,item,kind,e[2],e[3] if len(e)>3 else '',','.join(cited)))
        continue
    p=OLD[n]; item='INV'+IT[n] if n in IT else cited[0]
    if len(set(cited))>1 and n not in IT: MISS.append((n,cited)); continue
    if p[0] in ('Q','P'): raise SystemExit('Q/P line not re-read: %d'%n)
    if p[0]=='DIR': out.append('%d|%s|DIR|%s|%s|%s'%(n,item,p[1],p[2],','.join(cited)))
    elif p[0]=='rocket_walks': out.append('%d|%s|SWEEP|rocket walk|%s|%s'%(n,item,p[1],','.join(cited)))
    else: out.append('%d|%s|MODEL|%s|%s||%s'%(n,item,p[0],p[1],','.join(cited)))
if MISS: raise SystemExit('unassigned: %s'%MISS)
open(R+'step4/ideas-/line_map_.txt','w').write('\n'.join(out)+'\n')
import collections; print(len(out),collections.Counter(l.split('|')[2] for l in out))
