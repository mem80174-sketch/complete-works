import json, csv, os
H=os.path.dirname(os.path.abspath(__file__))
J=lambda n: json.load(open(H+'/raw/'+n+'.json'))
V,E,F,P,S,R,X=J('versions'),J('ecosystem'),J('float'),J('partners'),J('search'),J('retest'),J('extra')
f=lambda x:f'{x:.0f}'
o=V['optimized']; g=V['graphics']; pw=V['power']; bh=X['bodies_hp']
box='equal-volume gaming PC box with the same fin volume, noise and optimization'
lim='lumped airflow model; die resistance assumed 0.06 K/W; swirl and heat-pipe resistance not modeled'
be=f"60 fps ray tracing needs die resistance under {X['Rdie_for_60fps_RT']:.3f} K/W"
C=E['cartridges']['bays']; K=E['controllers']; c=S['combined']; b=S['top'][0]
rows=[]
def add(n,v,out,k,base,brk,l,p): rows.append(dict(n=n,name='Hex game console' if n=='039' else 'Floating console',version=v,outcome=out,key_result=k,baseline=base,break_even=brk,limits=l,path='tests/t08/'+p))
add('039','flat hexagon','loses',f"{f(V['bodies']['flat_hex_120']['W'])} W default fins, {f(bh['flat_hex_120']['W'])} W with heat pipes",box+f" ({f(o['box_hp']['W'])} W)",'needs the side intakes of Layout F or G',lim+'; fan layout assumed','extra.py')
add('039','Hex Cupola 145 and 150 mm','loses',f"{f(bh['cupola_145']['W'])} and {f(bh['cupola_150']['W'])} W with heat pipes",box+f" ({f(o['box_hp']['W'])} W)",'needs the side intakes of Layout F or G',lim,'extra.py')
add('039','flagship hex diamond, plain fins','mixed',f"{f(V['bodies']['flagship']['W'])} W at default fins; {f(o['flagship_Al']['W'])} W optimized aluminum vs {f(o['box_Al']['W'])} W aluminum box",'aluminum-fin box of equal volume','heat pipes raise it to '+f(o['flagship_hp']['W'])+' W',lim,'versions.py')
add('039','flagship hex diamond, heat-pipe fins','about even',f"{f(o['flagship_hp']['W'])} W vs {f(o['box_hp']['W'])} W; {f(g['flagship_hp']['gpu']['raster'])}/{f(g['flagship_hp']['gpu']['rt'])} fps vs {f(g['box_hp']['gpu']['raster'])}/{f(g['box_hp']['gpu']['rt'])}",box,be,lim,'versions.py')
add('039','sleek 140 mm','about even',f"{f(o['sleek_hp']['W'])} W; {f(g['sleek_hp']['gpu']['raster'])}/{f(g['sleek_hp']['gpu']['rt'])} fps",box,be,lim,'versions.py')
add('039','compact 290 to 300 mm','about even',f"{f(bh['compact_290']['W'])} to {f(bh['compact_300']['W'])} W with the same fin ring",box,be,lim+'; internal fit not checked','extra.py')
for nm,lab in (('drop_in','drop-in bay'),('flat','flat bay'),('inverted','inverted push-up bay')):
    add('039',lab,'matches standard practice',f"8 W cartridge {f(C[nm]['T_8W_bare'])} C bare, {f(C[nm]['T_8W_natural_spreader'])} C on a passive spreader, {f(C[nm]['T_8W_fan_spreader'])} C in fan air",'clamped M.2 drive on a heat spreader','stays under 70 C even on a passive 0.16 W/K spreader','bay air temperatures assumed','ecosystem.py')
add('039','outside DC supply','matches standard practice',f"GPU budget {f(pw['outside_dc']['gpu']['W'])} W vs {f(pw['inside_psu']['gpu']['W'])} W inside; {f(pw['cable']['48'])} W cable loss",'same console with the supply inside','outside supply wins across 88 to 95% supply efficiency','external bricks are common on small PCs','versions.py')
add('039','freed space filled with cooling','about even',f"{f(pw['cool_fill_130.25']['gpu']['W'])} W GPU at 130 cm3",'outside DC with the space empty','gain is about 1 fps','fill treated as extra fin area','versions.py')
add('039','freed space filled with storage','mixed',f"{f(pw['storage_fill_2XL']['gpu']['W'])} W GPU with 2 XL, {f(pw['storage_fill_9M2']['gpu']['W'])} W with 9 drives",'outside DC with the space empty','trades about 1 to 3 fps for storage','drive power assumed','versions.py')
add('039','freed space mixed fill','about even',f"{f(pw['mix_fill']['gpu']['W'])} W GPU",'outside DC with the space empty','about level','drive power assumed','versions.py')
add('039','dual DC inlets','matches standard practice',f"cable loss {f(pw['dual_inlet'])} W vs {f(pw['cable']['48'])} W",'single 48 V inlet','second cable adds cost','cable length 2 m','versions.py')
add('039','Tank and Morph controllers','mixed',f"three-click grip fits {K['fit']['three_click']*100:.0f}% of hands vs {K['fit']['one_size']*100:.0f}% for one size; Morph seam adds a wear point",'one-size standard controller','comfort needs a hand test','no user testing','ecosystem.py')
add('039','PC tandem boost','depends on an unmeasured property',f"with half of a second RTX 5080: {f(V['tandem']['RTX 5080_0.5']['raster'])}/{f(V['tandem']['RTX 5080_0.5']['rt'])} fps for 360 W more",'standalone console','games must split frames across two GPUs','no game benchmark','versions.py')
add('039','best retail combination','about even',f"{f(b['W'])} W vs {f(S['box_with_wall']['W'])} W; {f(b['fps'])}/{f(b['rt'])} fps",box+' with the same metal wall',be,lim,'search.py')
add('041','magnetic levitation as filed','loses',f"filed magnets float at 51 to 65 mm; hover about 20 W; wireless power {F['wpt']['25_0.9']['dc']*100:.0f}%",'same console on a wired stand','no break-even on power; hover loss scales with disturbance','coil force and disturbance assumed','float_model.py')
add('041','diamagnetic support','loses','pyrolytic graphite cannot lift itself at 0.5 T and 50 T/m','permanent magnet levitation','needs 60 T2/m just to lift itself','uniform field estimate','float_model.py')
add('041','fluid levitation','mixed',f"water bearing {F['fluid']['water_0.001']['pump_W']:.1f} W at 1 mm; air {f(F['fluid']['air_0.001']['pump_W'])} W; jet {f(F['fluid']['jet_0.2']['W'])} W",'magnetic levitation','only works with a sealed gap of about 1 mm','no sideways stability modeled','float_model.py')
for k,t in S['tiers'].items():
    add('041','tier '+k,'loses',f"sealed path {f(t['sealed_W_at_20K'])} W; extra {f(t['extra_W'])} W at 250 W; link {t['link_gbps']} Gb/s",'same console on a wired stand','needs vents and fans for gaming loads','substance coefficients assumed','search.py')
add('041','combined latest floating hex console','loses',f"{c['25']['mass']:.1f} kg vs {c['stand']['mass']:.1f} kg; wall {f(c['25']['wall_W'])} W vs {f(c['stand']['wall_W'])} W; {f(c['25']['fps'])} vs {f(c['stand']['fps'])} fps",'best retail hex console on a wired stand','no break-even on power or mass','half of wireless loss assumed inside the console','search.py')
with open(H+'/SUMMARY.csv','w',newline='') as fh:
    w=csv.DictWriter(fh,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print(len(rows))
