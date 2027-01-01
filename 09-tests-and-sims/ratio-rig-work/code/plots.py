import numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
W='/workspace/ratio-rig-work'
d=pd.read_csv(f'{W}/objects.csv'); o=d[np.isfinite(d.M_total_Msun)&(d.ratio>0)]
G=6.67430e-11; c=299792458.0; hbar=1.054571817e-34  # CODATA 2022 (NIST)
Msun=1.3271244e20/G   # IAU 2015 nominal GM_sun / CODATA G (standard conversion)
kpc=3.0856775814913673e19
lm=np.linspace(-45,17,400); m=10**lm*Msun
Rs=np.log10(2*G*m/c**2/kpc); Rc=np.log10(hbar/(m*c)/kpc)
mx=np.sqrt(hbar*c/(2*G)); lmx=np.log10(mx/Msun); lrx=np.log10(2*G*mx/c**2/kpc)
cols={'spiral/irregular (SPARC)':'tab:blue','dwarf (Local Group, McConnachie 2012)':'tab:green','galaxy cluster (gas+stars)':'tab:red',
 'galaxy cluster (gas only, stars missing)':'salmon','galaxy cluster/group (gas only, stars missing)':'orange','dark-matter-poor UDG':'k','elliptical (SLACS strong lens)':'tab:purple','galaxy group (gas only, stars missing)':'gold'}
fig=plt.figure(figsize=(17,8))
for i,(full) in enumerate([True,False]):
    ax=fig.add_subplot(1,2,i+1,projection='3d')
    z0=-1.6
    for cl,g in o.groupby('cls'):
        y=np.log10(np.clip(g.ratio,0.03,None))
        ax.scatter(np.log10(g.M_total_Msun),np.log10(g.R_kpc),y,c=cols.get(cl,'gray'),s=14,label=f'{cl} (N={len(g)})',depthshade=False)
    if full:
        ax.plot(lm,Rs,z0,'k-',lw=1.5,label='black-hole line R=2GM/c^2')
        ax.plot(lm,Rc,z0,'m--',lw=1.5,label='quantum (reduced Compton) line hbar/mc')
        ax.scatter([lmx],[lrx],[z0],c='m',marker='*',s=150,label=f'Planck crossing m=sqrt(hbar c/2G)')
        ax.set_xlim(-45,17); ax.set_ylim(-60,6)
    else:
        mm=np.linspace(4,16,50); ax.plot(mm,np.log10(2*G*10**mm*Msun/c**2/kpc),z0,'k-',lw=1.5,label='black-hole line (far below in size)')
        ax.set_ylim(-2.5,4)
    X,Y=np.meshgrid(np.linspace(*ax.get_xlim(),2),np.linspace(*ax.get_ylim(),2))
    ax.plot_surface(X,Y,np.full_like(X,np.log10(5.364327224)),alpha=0.15,color='gold')
    ax.set_xlabel('log10 total mass [Msun]'); ax.set_ylabel('log10 size [kpc]'); ax.set_zlabel('log10 dark/ordinary')
    ax.set_zlim(z0,4); ax.view_init(22,-60)
    ax.set_title('Full chart: objects + black-hole and quantum lines' if full else 'Zoom on measured objects; gold plane = Planck 5.36432722')
    if full: ax.legend(fontsize=7,loc='upper left')
fig.suptitle("Private universe ratio rig (Dec 11, 2026): mass, size, dark-to-ordinary ratio. DF4 (ratio consistent with 0) shown at floor 0.03",fontsize=10)
plt.tight_layout(); plt.savefig(f'{W}/ratio-rig-3d.png',dpi=130)
# ratio scan chart
R=pd.read_csv(f'{W}/ratio_scan.csv')
fig,axs=plt.subplots(1,2,figsize=(17,7.5),gridspec_kw=dict(width_ratios=[1,1.3]))
ax=axs[0]; lr=np.log10(o[~o.upper_limit].ratio)
ax.hist(lr,bins=60,color='lightsteelblue',edgecolor='k',lw=0.3)
tg={'0.5':0.5,'2':2,'2.17158262':2.17158262,'5.36432722':5.36432722,'3.19274460':3.1927446,'3.23':3.23,'8/3':8/3,'3/8':3/8,'2/3':2/3,'1/3':1/3,'m_n/m_p':1.00137841946,'m_p/m_e':1836.152673426,'NuFIT dm2 33.92':33.9218329}
for k,v in tg.items():
    ax.axvline(np.log10(v),color='r' if k=='5.36432722' else 'gray',lw=1); ax.text(np.log10(v),ax.get_ylim()[1]*0.95,k,rotation=90,fontsize=7,va='top')
ax.set_xlabel(f'log10 dark/ordinary ({len(lr)} objects, no upper limits)'); ax.set_ylabel('count'); ax.set_title('Object ratios with tested targets')
ax=axs[1]; fams=R.family.unique(); x=0; ticks=[];labs=[]
cl=['tab:blue','tab:green','tab:purple','tab:orange','tab:brown']
for fi,f in enumerate(fams):
    g=R[R.family==f]
    for _,r in g.iterrows():
        ax.bar(x,-np.log10(r.p_raw),color=cl[fi]); ticks.append(x); labs.append(r.target[:24]); x+=1
    x+=1
ntr=len(R); ax.axhline(-np.log10(0.05),color='gray',ls=':',label='raw p=0.05')
ax.axhline(-np.log10(1-(1-0.05)**(1/ntr)),color='r',ls='--',label=f'look-elsewhere (Sidak, {ntr} tests) p=0.05')
ax.set_xticks(ticks); ax.set_xticklabels(labs,rotation=90,fontsize=6); ax.set_ylabel('-log10 raw p')
from matplotlib.patches import Patch
handles=[Patch(color=cl[fi],label=f) for fi,f in enumerate(fams)]+ax.get_legend_handles_labels()[0]
ax.legend(handles=handles,fontsize=7); ax.set_title('Ratio scan: no test crosses the corrected line')
plt.tight_layout(); plt.savefig(f'{W}/ratio-scan.png',dpi=130)
print('ok',lmx,lrx)
