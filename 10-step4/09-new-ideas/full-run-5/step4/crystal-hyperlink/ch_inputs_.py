""" Crystal hyperlink: inputs. the = the filed PN-9A text (crystal unit) or the filed PPA-16 text (superunit spaces), or the words of Dec 4 2026 evening.
PUBLIC = standard handbook / textbook values (approximate, room temperature), marked PUBLIC. Anything not given = the-OPEN (no stand-in)."""
import math
# ---- the: crystal versions (PN-9A ladder table, T4 rows; PF FP8 worst/mid/best; W) ----
VERS={
 '3P single crystal package (hex-capsule P)':dict(W=3600,PF=(23.35,38.55,84.69),A=5773,src='the PN-9A ladder 3P'),
 '4P single crystal package (improved P)':dict(W=3600,PF=(24.0,40.23,84.7),A=5773,src='the PN-9A ladder 4P'),
 '5P single crystal package run harder (sustained)':dict(W=8441,PF=(61.05,93.17,146.81),A=5773,src='the PN-9A ladder 5P'),
 '9.5-reticle crystal':dict(W=11608,PF=(84.7,130.03,205.27),A=8151,src='the PN-9A 6.15 / ladder 6P'),
 '14-reticle crystal':dict(W=15597,PF=(112.33,183.92,290.76),A=12012,src='the PN-9A 6.15 / ladder 6P'),
}
AREA_NOTE='single-package area = the 5,773 mm2 unit of the PN-9A power section (assigned to the P single packages); C/M 1.8 kW versions left out of area metrics (area the-OPEN)'
PAD_CAP_KW_PER_MM2=(8.1/5773,8.8/5773)   # the PN-9A 6.8: 13,000 A through pads+base of a 5,773 mm2 unit = 8.1-8.8 kW sustained
PDN={'base+pads+H-tree':1.4,'base only':2.1,'4-side pads only':10.7,'lateral':21.3}  # the PN-9A % loss at 1.8 kW
HSKIN=(3500.0,12500.0)                     # the PN-9A 6.3 package skin coefficient W/m2K (range ends)
CUBE_CM3=(10.0,100.0); CUBE_DT=20.0; CUBE_BURST=0.10   # the PN-9A 6.4
HOLLOW_CORE=dict(area=0.05,dist_cut=0.57)  # the PN-9A 6.2
MOVE_MS=(10,100); MOVE_NOTE='the PN-9A 6.14: mechanical move 10-100 ms; inside a sealed package a loss, at rack and tray level neutral to useful'
RACK_DIST_M=dict(superunit=(0.36,0.54),tray_rack=(1.7,6.2))   # the PPA-16 [0066]
CATCH_RETURN=(0.0003,0.0022,0.0092)        # the PN-9A: caught light returns 0.03/0.22/0.92 % of optical link energy
# ---- the: spaces (PPA-16 [0068] table; superunit equipment volume m3 worst/mid/best) ----
SPACES={'20-ft container':(4.83,12.64,23.33),'40-ft high-cube container':(17.38,36.11,59.36),
 'flood/gel enclosure, 40-ft HC (capsule units)':(23.73,42.17,61.32),'one 42U rack cabinet space':(0.38,0.64,1.30),
 'rack wrap: round case r=1.2 m, ring sectors, per m':(1.21,2.36,4.07),'hexagonal case R=1.2 m, per m':(0.92,1.97,3.12),
 'open room 10x3 m, per m':(11.55,19.20,26.10),'wall unit 0.6x2.7 m, per m of wall':(0.48,0.80,1.40)}
ISO668_GROSS_KG=30480   # PUBLIC ISO 668 max gross mass, 20-ft and 40-ft (marker only; tare and unit mass the-OPEN)
# ---- the: shapes (PN-9A 6.2) -> PUBLIC geometry of a unit-area plan ----
def shapes:
    r=math.sqrt; out={}
    out['hex body 9130 / hex plan 9142']=dict(cr=r(2/(3*r(3))),tile=1.0,flat_join=True)
    out['square plan 9144']=dict(cr=r(0.5),tile=1.0,flat_join=True)
    out['triangle plan']=dict(cr=r(4/(3*r(3))),tile=1.0,flat_join=True)
    out['rhombus plan (60 deg)']=dict(cr=r(2/r(3))/2*r(3)**0 if False else 0.9306,tile=1.0,flat_join=True)  # unit-area 60-deg rhombus: long half-diagonal = sqrt(3)/2*s, s=sqrt(2/sqrt3) -> 0.9306
    out['circle plan']=dict(cr=1/r(math.pi),tile=math.pi/(2*r(3)),flat_join=False)
    out['capsule plan 9143 (aspect walked)']=dict(cr=None,tile=None,flat_join=False)
    out['hex-capsule column 9140 (domed caps 9141 each face; the best shape candidate)']=dict(cr=r(2/(3*r(3))),tile=1.0,flat_join=False,domed=True)
    return out
# ---- couplers from the words / filed text (no run-invented coupler) ----
COUPLERS={
 'magnetized edge (the Dec 4)':dict(src='the words Dec 4 evening',modes=('fixed','tiny','sway'),field=True,contact='magnetic face contact or gap',replace=True),
 'HoldGate latch':dict(src='the row #9 (HoldGate latch)',modes=('fixed','tiny'),field=False,contact='metal latch contact',replace=True),
 'top latch / latch everywhere':dict(src='the row #10, latch-everywhere item',modes=('fixed','tiny'),field=False,contact='metal latch contact',replace=True),
 'keys / meshing teeth':dict(src='the rows #33, #74',modes=('fixed','tiny'),field=False,contact='tooth contact',replace=True),
 'magnetic levitation / floating':dict(src='the row #161',modes=('tiny','sway'),field=True,contact='none (gap)',replace=True),
 'altermagnetic hold (altermagnetic layers)':dict(src='the PN-9A 6.9 altermagnetic layers',modes=('fixed','tiny'),field=True,contact='film',replace=False),
 'rack pads':dict(src='the PN-9A 9122 / JX-PPA-030',modes=('fixed','tiny'),field=False,contact='flexible pad',replace=True),
 'flexible wrap':dict(src='the PN-9A 9120 / JX-PPA-030',modes=('tiny','sway'),field=False,contact='flexible wrap',replace=True),
 'rack feet':dict(src='the rack feet (named in the Dec 4 words)',modes=('fixed','tiny'),field=False,contact='foot contact',replace=True),
 'RACKLINK / bridge links':dict(src='the RACKLINK (filed PPA-16)',modes=('fixed','tiny'),field=False,contact='link',replace=True),
 'hybrid bond (permanent joint)':dict(src='the PN-9A 6.16 joints',modes=('fixed',),field=False,contact='bonded copper',replace=False),
 'liquid-metal paste':dict(src='the row #105',modes=('fixed','tiny','sway'),field=False,contact='liquid metal film',replace=True,conductive=True),
 'gel fill between units':dict(src='the PPA-16 flood/gel enclosure; PN-9A gelled water',modes=('tiny','sway'),field=False,contact='gel film',replace=True),
 'suction / vacuum zone hold':dict(src='the row #271',modes=('fixed','tiny'),field=False,contact='suction seal',replace=True),
 'gel ion/polarization actuator (the Dec 4)':dict(src='the words Dec 4 evening',modes=('fixed','tiny','sway'),field=False,contact='gel film + electrodes',replace=True,conductive=True),
 'clips':dict(src='named in the brief as the; not found in the inventions table (kept, to be checked against the words)',modes=('fixed','tiny'),field=False,contact='clip contact',replace=True),
}
# ---- materials: the-named first (PN-9A 6.17 and the inventions table), then PUBLIC families. k W/mK, CTE ppm/K, rho g/cm3 (PUBLIC handbook, approx.) ----
BODY={ # crystal body / case / heat spreader (logic and memory layers stay silicon per the PN-9A 6.17)
 'silicon':(148,2.6,2.33,'the'),'diamond CVD (the-named)':(2000,1.0,3.52,'the'),'silicon carbide (the-named)':(370,4.0,3.21,'the'),
 'boron arsenide (the-named)':(1300,3.0,5.22,'the'),'glass / fused silica':(1.4,0.55,2.20,'the'),'silicon nitride':(30,3.3,3.20,'the'),
 'copper':(400,16.5,8.96,'the'),'aluminium (the-named)':(237,23.1,2.70,'the'),'ceramic alumina (the-named)':(30,7.2,3.95,'the'),
 'GaN (the-named)':(130,5.6,6.15,'the'),'germanium (the PIN)':(60,5.9,5.32,'the'),
 'aluminium nitride (PUBLIC)':(170,4.5,3.26,'PUBLIC'),'cubic boron nitride (PUBLIC)':(740,1.2,3.48,'PUBLIC'),'molybdenum (PUBLIC)':(138,4.8,10.2,'PUBLIC'),
 'tungsten (PUBLIC)':(173,4.5,19.3,'PUBLIC'),'Invar (PUBLIC)':(10,1.2,8.05,'PUBLIC'),'titanium (the-named)':(22,8.6,4.51,'the'),
}
MAGNET={ # Br T (mid of range), max operating C (approx), PUBLIC
 'NdFeB (PUBLIC)':(1.3,80,150),'SmCo (PUBLIC)':(1.05,250,300),'ferrite (PUBLIC)':(0.4,250,250),'AlNiCo (PUBLIC)':(1.0,450,525)}
GEL={ # k W/mK, eps_r, n, cp J/gK, conductivity class (0 insulating ... 3 conducting), drying (0 none ... 2 evaporates), PUBLIC values approx.
 'lightly gelled water':(0.60,80,1.333,4.18,1,2,'the'),'hydrogel (the-named)':(0.55,75,1.34,4.0,2,2,'the'),'oil (the-named)':(0.13,2.1,1.47,1.9,0,0,'the'),
 'dielectric coolant (the PN-9A)':(0.06,1.9,1.27,1.1,0,1,'the'),'liquid metal (the-named)':(16.5,None,None,0.30,3,0,'the'),
 'silicone gel (the-named silicone)':(0.18,2.7,1.40,1.5,0,0,'the'),'ionic liquid (PUBLIC)':(0.20,12,1.41,1.6,2,0,'PUBLIC'),'brine / salt water (the-named)':(0.58,75,1.34,3.9,3,2,'the')}
BRIDGE={ # k W/mK, resistivity relative to Cu, flexible (0/1), optical (0/1), fatigue class (higher better), PUBLIC approx.
 'copper hybrid bond':(400,1.0,0,0,1,'the'),'nanotwinned copper bond':(400,1.05,0,0,2,'the'),'solder microbumps (the, C version)':(58,7.0,0,0,1,'the'),
 'flexible copper ribbon (PUBLIC)':(400,1.0,1,0,2,'PUBLIC'),'liquid-metal trace (the-named)':(16.5,17.0,1,0,3,'the'),
 'glass / fused-silica light bridge':(1.4,None,0,1,3,'the'),'silicon nitride waveguide bridge':(30,None,0,1,3,'the'),
 'free-space light / radio link (the RACKLINK)':(0,None,1,1,3,'the'),'gold wire (the-named gold)':(318,1.4,1,0,2,'the'),'silver (the-named)':(429,0.95,0,0,1,'the')}
FRAME={ # k, CTE, rho, magnetic (0/1)  PUBLIC approx.
 'aluminium (the-named)':(237,23.1,2.70,0,'the'),'copper':(400,16.5,8.96,0,'the'),'steel (the-named)':(50,12,7.85,1,'the'),'stainless 316 (PUBLIC)':(16,16,8.0,0,'PUBLIC'),
 'titanium (the-named)':(22,8.6,4.51,0,'the'),'carbon fibre (the-named)':(10,0.5,1.6,0,'the'),'ceramic alumina (the-named)':(30,7.2,3.95,0,'the'),
 'aluminium nitride (PUBLIC)':(170,4.5,3.26,0,'PUBLIC'),'glass':(1.1,3.3,2.23,0,'the'),'pykrete':(1.5,50,0.98,0,'the'),'concrete (the-named)':(1.7,12,2.4,0,'the'),
 'magnesium (PUBLIC)':(156,26,1.74,0,'PUBLIC'),'Invar (PUBLIC)':(10,1.2,8.05,1,'PUBLIC')}
OPT_N={'silicon':3.48,'glass/fused silica':1.45,'silicon nitride':2.0,'air':1.0}   # PUBLIC near-IR indices
EPS0=8.854e-12; E_ELECTROLYSIS_V=1.23   # PUBLIC physics
CM_C=(0.5,0.7)   # PUBLIC Coffin-Manson fatigue ductility exponent magnitude range (metals/solders): N_f ~ strain^(-1/c)
