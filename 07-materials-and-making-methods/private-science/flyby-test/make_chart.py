import numpy as np, json, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from flyby_model import FLYBYS, LABEL
eff = json.load(open('effects.json'))
OBS = {'GLL1':(3.92,0.3),'GLL2':(-4.6,1.0),'NEAR':(13.46,0.01),'CAS':(-2.0,1.0),'ROS1':(1.80,0.03),'MES':(0.02,0.01),'ROS2':(0.0,0.1),'ROS3':(0.0,0.1),'JUNO':(0.0,0.1)}
SHOW = [('Geopotential 2-50 x spin','Shape/bulge x spin (EGM2008 2-50)'),('Deg-2 tesseral (triaxial bulge x spin)','Degree-2 triaxial bulge x spin'),
        ('Moon third-body','Moon (time-varying part)'),('Sun third-body','Sun (time-varying part)'),('Solid Earth tides (k2)','Solid tides'),
        ('Ocean tides (10 m, co-rotating extreme)','Ocean tides (extreme bound)'),('Atmospheric drag (estimate)','Drag (estimate)'),
        ('SRP (shadow part only)','Sunlight pressure, eclipse part'),('Earth albedo pressure','Earth albedo'),('Earth IR pressure','Earth IR (hot Earth)'),
        ('Spacecraft thermal re-emission (hot/cold) bound','Spacecraft hot/cold recoil (bound)'),('Lorentz force (1 kV charging bound)','Magnetic Lorentz (1 kV bound)'),
        ('Solar neutrino push (overestimate)','Solar neutrinos (overestimate)'),('Graviton/gravitino handoff (solar-column bound)','Graviton/gravitino handoff (bound)')]
FLOOR = 1e-22
fig, ax = plt.subplots(figsize=(22,9))
nb = len(SHOW)+1; w = 0.85/nb; cmap = plt.get_cmap('tab20')
x0 = np.arange(len(FLYBYS))
for j,(k,lab) in enumerate([('ANOM','Published anomaly')]+SHOW):
    vals = []; signs = []
    for n in FLYBYS:
        v = OBS[n][0] if k=='ANOM' else eff[n]['effects'][k]['asym']
        if k=='ANOM' and v==0: v = OBS[n][1]   # null: plot the 1-sigma level
        vals.append(max(abs(v),FLOOR)); signs.append(np.sign(v) if k!='Spacecraft thermal re-emission (hot/cold) bound' else 0)
    col = 'black' if k=='ANOM' else cmap(j-1)
    xs = x0 - 0.425 + (j+0.5)*w
    for xi, v, sg, n in zip(xs, vals, signs, FLYBYS):
        null = (k=='ANOM' and OBS[n][0]==0)
        ax.bar(xi, v, w, color='white' if null else col, edgecolor='black' if (k=='ANOM') else col,
               hatch=None, linewidth=1.2 if k=='ANOM' else 0.5, label=None)
        if k=='ANOM':
            ax.text(xi, v*2.2, ('null' if null else ('+' if sg>0 else '-')) , ha='center', fontsize=11 if not null else 7, fontweight='bold')
        elif sg != 0:
            ax.plot(xi, v*1.9, marker='^' if sg>0 else 'v', color='green' if sg>0 else 'red', markersize=4)
    ax.bar([np.nan],[1],color=col,label=lab)
ax.bar([np.nan],[1],color='white',edgecolor='gray',hatch='////',label='red down-triangle = negative (slows the craft); green up-triangle = positive (speeds it up)')
ax.set_yscale('log'); ax.set_ylim(1e-22, 1e3)
ax.axhspan(1e-22, 1e-21, color='0.92'); ax.text(-0.45, 1.3e-22, 'floor: smaller values clipped (geoneutrinos ~1e-27, atmospheric neutrinos ~1e-22)', fontsize=8)
ax.set_xticks(x0); ax.set_xticklabels([f"{LABEL[n]}\n{eff[n]['alt_km']:.0f} km" for n in FLYBYS], fontsize=10)
ax.set_ylabel('|change in asymptotic speed|  (mm/s, log scale)', fontsize=11)
ax.set_title('Earth flyby anomaly vs size of each physical effect (perigee +/-6 h, JPL Horizons trajectories)\n'
             'Exactly zero net energy, so not plotted: static bulge J2/zonals, GR Schwarzschild, Lense-Thirring frame dragging (force perpendicular to motion). '
             'Null flybys: white bar = published 1-sigma level', fontsize=11)
ax.grid(axis='y', which='major', alpha=0.3)
ax.legend(ncol=4, fontsize=8.5, loc='upper center', bbox_to_anchor=(0.5,-0.09))
plt.tight_layout(); plt.savefig('flyby_effects.png', dpi=130)
print('saved')
