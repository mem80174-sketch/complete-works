"""First-order tests for the  ideas on #386. Worst/mid/best. Assumed inputs are labelled ASSUMED; no measured data."""
import math,json
R={}
# (a) multiple shapers: k fixed shaper bars, each a straight bar divided at the centre (2 arms) across a rotating bed.
# k=1 is today's bar; k=2 is the "+" or "x" (the same thing, one rotated); k=3,4,6,8 and more. Crossings per turn = 2k.
import math
a={}
for name,tau in (('worst',0.5),('mid',0.2),('best',0.05)):   # ASSUMED fill time constant as fraction of one turn
    row={'tau_over_T(ASSUMED)':tau}
    for k in (1,2,3,4,6,8,12):
        n=2*k; fill=1-math.exp(-(1.0/n)/tau)
        row[f'k={k}']={'arms':n,'passes_per_turn':n,'fill_per_pass':round(fill,3),'completed_rebuilds_per_turn':round(n*fill,3)}
    a[name]=row
R['a_multi_shapers']=a
# (b) zoned: two zones, demand split ASSUMED 70/30; K shapers total
b={}
def comp(n,tau): return n*(1-math.exp(-(1.0/n)/tau)) if n>0 else 0
for name,tau in (('worst',0.5),('mid',0.2),('best',0.05)):
    out={}
    for K in (2,4,8):
        N=2*K
        uni=0.7*comp(N/2,tau)+0.3*comp(N/2,tau)
        n1=max(2,2*round(K*0.7)); n2=N-n1   # arms in zone 1 and 2 (whole shaper bars split by demand, at least one each)
        zon=0.7*comp(n1,tau)+0.3*comp(n2,tau)
        out[f'K={K}']={'uniform':round(uni,3),'zoned_70_30':round(zon,3),'arms_zone1_zone2':[n1,n2]}
    b[name]={'tau_over_T(ASSUMED)':tau,**out}
R['b_zoned']=b
# (c) adjustable pins vs fixed teeth: width-matching error; needed width uniform in [thin,wide]=[1,3] units (ASSUMED ratio 3)
def err(levels):
    xs=[1+2*i/2000 for i in range(2001)]
    return sum(min(abs(x-l) for l in levels) for x in xs)/len(xs)
fixed=err([1,3]); c={'fixed_two_state_mean_width_error':round(fixed,3)}
for m in (4,8,16):
    c[f'pins_{m}_levels']=round(err([1+2*i/(m-1) for i in range(m)]),3)
c['note']='error in units of thin-lane width; actuator speed, wear, jam in loose carrier: needs_sim'
R['c_pins_vs_teeth']=c
# (d) no moving parts: force vs weight for one grain
mu0=4*math.pi*1e-7; g=9.81; eps0=8.854e-12
d={}
# magnetic: needed B*dB/dz = rho*g*mu0/chi_eff
d['magnetic_needed_BdBdz_T2_per_m']={'plain_quartz_sand(chi=-1.6e-5, rho=2650)':round(2650*g*mu0/1.6e-5),
  'iron_bearing_powder(chi_eff~3 ASSUMED demag-limited, rho=7870)':round(7870*g*mu0/3,3),
  'public_reference_water_levitation_about':1400}
# electrostatic charged grain: force/weight = 3 eps0 E^2/(r rho g), r=50um sand ASSUMED, E field limit at surface
e={}
for name,E in (('worst',3e5),('mid',1e6),('best',3e6)):
    e[name]={'E_V_per_m':E,'force_over_weight_upper_bound':round(3*eps0*E**2/(50e-6*2650*g),1)}
d['electrostatic_upper_bound_r50um']=e
d['note']='upper bounds from public physics; real grain charge is far below the surface-charge limit; liquid coolant (electro-osmotic/EHD) lane forming: needs_sim'
R['d_no_moving_parts']=d
# (e) diodes on tips: sensed (only reshape lanes that need it) vs blind (all lanes each pass); need-rate p ASSUMED
e={}
for name,p in (('worst',0.8),('mid',0.4),('best',0.1)):
    e[name]={'lanes_needing_change(ASSUMED)':p,'reshape_work_saved_vs_blind':round(1-p,2)}
e['diode_power_response_and_in-medium_wear']='needs_sim'
R['e_diodes']=e
# (f) light bounces: ray in lane width w advances w/tan(theta) per bounce; L=1 cm, theta=5deg, w_thin=100um (ASSUMED geometry)
L=0.01;th=math.radians(5);wt=100e-6; f={}
for name,Rr in (('worst',0.95),('mid',0.98),('best',0.995)):  # ASSUMED wall reflectivity per bounce
    row={'R(ASSUMED)':Rr}
    for lab,ratio in (('thin',1),('wide_2x',2),('wide_3x',3)):
        N=L*math.tan(th)/(wt*ratio); row[lab]={'bounces':round(N,2),'transmission':round(Rr**N,3),'hit_spacing_um':round(wt*ratio/math.tan(th))}
    f[name]=row
f['note']='ray optics only valid for smooth-walled or set lanes in a clear medium; loose sand scatters diffusely, so the light mode needs a set or smooth lane (needs_sim for real surfaces)'
R['f_light_bounce']=f
# (g) prisms around the field: floor of a lane lit from one wall side at angle phi from vertical: 1 - tan(phi)/a, a=width/depth
g={}
for name,a_ in (('worst',0.5),('mid',1.0),('best',2.0)):   # ASSUMED aspect ratio width/depth
    row={'aspect_w_over_d(ASSUMED)':a_}
    for phi in (15,30,45):
        f1=max(0,1-math.tan(math.radians(phi))/a_)
        row[f'phi={phi}']={'1_prism':round(f1,2),'2_opposed':round(min(1,2*f1),2),'4_prisms(2 axes, straight lane)':round(min(1,2*f1),2)}
    g[name]=row
g['note']='extra prisms beyond 2 opposed add no floor coverage in a straight lane; they help only where lanes run in several directions (star/X shaper) or for redundancy'
R['g_prisms']=g
# (h) reverse (split) prism default: peak spot power / n if absorption equal; delivered = (1-loss)^passes (split + recombine = 2 passes)
h={}
for name,loss in (('worst',0.10),('mid',0.05),('best',0.02)):   # ASSUMED loss per prism pass
    row={'loss_per_pass(ASSUMED)':loss,'delivered_split_and_recombine':round((1-loss)**2,3)}
    for n in (2,4,8): row[f'peak_spot_power_x_n={n}']=round(1/n,3)
    h[name]=row
h['note']='n is a design choice; assumes equal absorption per colour and equal spot size. Not valid where the job needs the full combined intensity at one point.'
R['h_reverse_prism_default']=h
json.dump(R,open('SIM-RESULTS-.json','w'),indent=1)
print(json.dumps(R,indent=1)[:6000])
