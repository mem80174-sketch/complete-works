import json,re
d=json.load(open('/workspace/legal/11-go-to-market/tiers-/TIERS--ROWS.json'))
M=open('/workspace/legal/INVENTIONS-MASTER.md').read
full={int(m.group(1)):m.group(2) for m in re.finditer(r'^\| (\d+) \| ([^|]+)\|',M,re.M)}
CAT={ # keyword -> why own-power + plug-in helps (first order)
 'ride-through':(r'rack|server|superunit|package|board|interposer|core|gpu|cpu|hbm|memory|latch|store',"keeps state through a supply dip: local store carries the load until the source returns"),
 'peak-shave':(r'campus|power island|grid|battery|fab|park|site',"local store covers peaks so the plug-in feed can be sized for average, not peak"),
 'off-grid/mobile':(r'vehicle|carrier|truck|orbital|satellite|marine|float|hull|pontoon|ship|space|capsule',"works unplugged between charge points, plugs in when docked"),
 'per-segment power':(r'cable|path|lane|link|chamber|fiber|fibre|light source|pulse|laser|emitter|pillar',"each segment or emitter has its own small store, so one break does not drop the whole run"),
 'safe stop':(r'syldrun|control|kill|stop|security|switch',"control and stop logic keeps running on its own store when outside power is cut"),
 'harvest buffer':(r'heat|thermo|solar|regen|recapture|waste|refreeze|cool',"harvested energy is irregular; a local store smooths it before use"),
}
TW={'MAX':2,'MAXPROFIT':2,'UPPER':1}
rows=[]
for r in d:
    text=(full.get(r['n'],r['title'])[:220]).lower
    hits=[k for k,(p,_) in CAT.items if re.search(p,text)]
    if not hits or r['level']=='—': continue
    tags=r['tiers'].split; w=sum(TW.get(t,0) for t in tags)+(1 if r['lp']=='PARTNER-ABLE' else 0)
    self_ov=r['n'] in (12,26,55,56,86)
    rows.append(dict(n=r['n'],title=r['title'],hits=hits,score_basis=f"{len(hits)} fit areas; tags {r['tiers']}",rank=(len(hits)+w,len(hits)),self=self_ov))
rows.sort(key=lambda x:x['rank'],reverse=True)
json.dump(rows,open('OWNPOWER-FITS.json','w'),indent=1,ensure_ascii=False)
extra=[('Core A light-decoded core (PPA-17)','ride-through, per-segment power',"timed sources and hold-until-change registers keep state on a local store"),
 ('Converter Z converter body (PPA-17)','ride-through, harvest buffer',"lane warm-up and feedback run on a local store; recaptured heat charges it, capped at the unused remainder"),
 ('Energy combos ()','harvest buffer',"phase-change store, thermoelectric and radiative outputs feed a local electric or thermal store, then the outlet feed"),]
L=['# Own power unit + plug-in source, applied to everything ( idea,  "apply to everything")\n',
'PRIVATE. . Lean run. Nothing filed, sent or paid. NOT in PPA-17; staged as a PPA-18 candidate.\n',
'**The idea (the, ):** like extension cords and power boxes that have their own power unit and also plug into a wall source, give every invention its own local power unit while it can still plug into an outside source. **Public base:** power strips and UPS units with built-in batteries, and battery-backed devices. **Ownership label:** combo WITH PUBLIC PIECES.\n',
'## First-order physics (public formulas; device values OPEN)\n',
'- **Ride-through time:** t = E_store × η / P_load. All three values are OPEN per item.',
'- **Store sizing:** E_store = P_load × t_needed / η. The mass follows from the specific energy of the chosen store (cell or chemistry choice OPEN).',
'- **Worst / mid / best:**',
'  - worst: no gain where the source never dips, and the store adds weight, cost, heat and failure modes;',
'  - mid: the store covers short dips and peaks, so the outside feed can be sized nearer average than peak;',
'  - best: an item runs unplugged between docks or charge points, or keeps safe-stop and state through a full outage.',
'  All values OPEN until a real load and store are picked.',
'- **No energy is created.** The local store only shifts energy in time. Each charge-discharge cycle loses some energy, and the round-trip efficiency is OPEN per store.\n',
'## Self-overlap (already the, already on record or filed)\n',
'- #12 rack backup light sources (FS-G)',
'- #26 battery like on the HBM',
'- #55 conduit / charger box that stores and boosts',
'- #56 small power cube, a shared buffer',
'- #86 stores as a source',
'The new part is applying "own unit + plug-in" as a rule to every item, and pairing it with the control layer\'s timing.\n',
f'## Where it helps: {len(rows)} of 266 rows matched at least one fit area\n',
'Ranking basis: the number of fit areas matched plus the existing tier tags (MAX and MAXPROFIT count 2 each, UPPER and PARTNER-ABLE count 1 each). This is a sort order, not a value.\n',
'| # | Row | Item | Fit areas | Why (first order) | Tags | Self-overlap |','|---|---|---|---|---|---|---|']
for i,r in enumerate(rows[:10]):
    L.append(f"| {i+1} | #{r['n']} | {r['title']} | {', '.join(r['hits'])} | {CAT[r['hits'][0]][1]} | {r['score_basis'].split('tags ')[1]} | {'yes' if r['self'] else 'no'} |")
L.append('\n## Also applies to the new PPA-17 items (no change to the PPA-17 files)\n')
for a,b,c in extra: L.append(f'- **{a}:** {b}. {c}.')
L.append('\nThe full list of all matched rows is in OWNPOWER-FITS.json. Prior art: UPS and battery backup, battery-backed power strips, and per-node backup are public. A claim would rely on the combinations (per-segment stores in the chambered cable, per-unit stores in the superunit timed by the control layer, and so on). Counsel should check before any PPA-18.')
open('OWNPOWER-APPLY-ALL-.md','w').write('\n'.join(L)+'\n')
for r in rows[:10]: print(r['n'],r['title'][:50],r['hits'],r['rank'])
print(len(rows))
