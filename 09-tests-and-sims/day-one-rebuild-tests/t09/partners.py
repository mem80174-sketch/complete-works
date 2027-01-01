import math, numpy as np
from common import I, save, load
D=load('display'); Ho=load('holo'); O={'040':{},'128':{}}
hy=I['hyperid']; d=O['040']; h=O['128']
def change_only(frac): return 0.05+0.95*frac
# display
d['001']={str(f):change_only(f) for f in (0.05,0.2,0.5,1.0)}
d['006']=dict(save_vs_slow=I['control_saving'], vs_fast=0.0)
d['008']=dict(link_240=D['link']['240'], lanes_at_25Gbps=math.ceil(D['link']['240']/25))
d['010']=dict(loss_single=D['dc']['loss1'], loss_dual=D['dc']['loss2'], heat_moved_out=D['dc']['inside_heat'])
d['011']=dict(rel=hy['crystal']/hy['base'], rise=hy['rise_crystal'], link=I['crystal_stack_link'])
d['014']=dict(wired=hy['wired']/hy['base'], filed80=hy['filed80']/hy['base'], light=hy['light']/hy['base'], mixed=hy['mixed']/hy['base'], mixed_rise=hy['rise_mixed'])
d['015']=dict(vortex_K=31, still_K=56)
d['016']=dict(gem=I['gem_K']['gem'], board=I['gem_K']['board'], gel_Tj=D['media']['gel'], gel_graphite_Tj=D['media']['gel_graphite'])
d['017']=dict(rel=1636/1606)
d['018']=dict(hold_ns=I['lightgate']['sin_ns'], frame_fraction=I['lightgate']['sin_ns']*1e-9*120)
d['021']=dict(carnot_at_50C=1-298.15/323.15)
d['023']=dict(spreader_saving_K=5.0)
d['025']=dict(K_range=(0.1,2.0))
d['026']=dict(stream_energy_at_20pct_change=change_only(0.2))
d['034']=dict(gain=I['interconnect_gain'])
d['039']=dict(console_W=723, screen_W=2*D['validate']['panelW32'], screen_T_separate=D['chimney']['32_40_0.6_1']['T'])
d['046']=dict(save_vs_slow=I['control_saving'], vs_fast=0.0)
d['047']=dict(needed_for_60rt_at_424=60/D['gfx']['424']['rt'], needed_for_120raster_at_700=120/D['gfx']['700']['raster'])
d['095']=dict(dT=D['texture']['1.0']-D['texture']['1.13'])
A55=D['validate']['area55']
d['123']=dict(al_skin_kg=A55*0.0015*2700, ceramic_skin_kg_if_same_stiffness=A55*0.0015*(70/100)**(1/3)*3000)
d['128']=dict(voxels=Ho['versions']['v6_combined']['voxels'], holo_W=Ho['versions']['v6_combined']['W'])
d['142']=dict(prism_split_upper=3.0, panelW55_if_2x=D['validate']['panelW55']/2)
d['145']=dict(fold=D['split']['32'])
d['111']=dict(kg_per_hour_screens=2*D['validate']['panelW32']/200, kg_per_hour_whole=D['combined']['32_2.0']['wall']/200)
d['104']=dict(displays_per_MWe=1e6/D['combined']['55_2.0']['wall'])
d['LEVER-REUSE']=dict(teg_W=D['teg']['W'], cavity=D['recover'])
# later knobs
d['later']=dict(B10_TIER2_LASER_PRISM_OPT=I['interconnect_gain'], B10_3D_CUBE_hop_halving=0.5,
  P6_GEM_SILICON_HYBRID=D['media']['gel_graphite'])
d['027']=dict(display_share_of_core=0.01, note='display scan-out is a small share of rendering')
# holo
v6=Ho['versions']['v6_combined']
h['011']=dict(phasing_flops=2560*125*10000*20, crystal_flops=1654e12)
h['014']=dict(solid_like=Ho['electro']['200um_1000'], foam_like=Ho['electro']['200um_30'])
h['015']=dict(coolant_K=31, still_K=56)
h['016']=dict(gem=I['gem_K']['gem'], board=I['gem_K']['board'])
h['010']=dict(cable_loss_W=(v6['W']/48)**2*1.68e-8*4/2.08e-6)
h['008']=dict(colors=8, laser_points_if_8_colors=8*Ho['laser']['0.1']['per_frame'])
h['026']=dict(latency_ms=15, hand_move_mm_at_0_5mps=0.5*15)
h['131']=dict(draft_hold_still=Ho['electro']['200um_30'])
mri=256*256*128
h['130']=dict(mri_vox=mri, ratio=v6['voxels']/mri, surface_ratio=v6['voxels']/(256*256))
h['185']=dict(atoms_at_20_vox=int(v6['voxels']//20))
h['084']=dict(filler_noise_drop_dB=-10*math.log10(0.1))
h['006']=dict(save_vs_slow=I['control_saving'], vs_fast=0.0)
h['046']=h['006']
h['039']=dict(render_share=v6['voxels']*30/(3840*2160*60))
h['040']=dict(bg_px=1920*1080)
h['018']=dict(hold_ns=I['lightgate']['sin_ns'])
h['038']=dict(paul=Ho['paul']['200Hz'])
h['142']=dict(afterglow=Ho['afterglow']['0.005'])
h['034']=dict(gain=I['interconnect_gain'])
h['111']=dict(kg_per_hour=v6['W']/200)
h['104']=dict(holos_per_MWe=1e6/v6['W'])
h['LEVER-REUSE']=dict(airr_loss=1-I['airr_eff'], recovered_W_at_20pct=0.2*(1-I['airr_eff'])*15)
h['N6']=dict(droplet_hold=Ho['electro']['200um_1000'])
h['027']=dict(holo_share=v6['voxels']*30/(3840*2160*60))
h['041']=dict(holo_W=v6['W'], floating_load_note='holo hardware would need to sit on the dock')
h['later']=dict(B10_TIER2_LASER_PRISM_OPT=I['interconnect_gain'])
save('partners',O)
