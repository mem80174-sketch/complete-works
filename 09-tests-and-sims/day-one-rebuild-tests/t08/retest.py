import json, math, csv
from core import *
from console_model import *
V=json.load(open(HERE+'/raw/versions.json')); E=json.load(open(HERE+'/raw/ecosystem.json'))
FL=json.load(open(HERE+'/raw/float.json')); PA=json.load(open(HERE+'/raw/partners.json')); S=json.load(open(HERE+'/raw/search.json'))
R={}
# center fan with parts around vs center hot core
def center_fan():
    # six small sinks around a central fan, same total fin volume and same fans as the core case
    vol=math.pi*(75**2-45**2)*69.74
    sk=Sink(vol/(40*30),40,30,gap=1.6,t=0.5)
    i,e=layout('G'); r=Net(i,e,sk).at_noise(30); return capacity(sk,r['Q'])[0]
def center_core():
    vol=math.pi*(75**2-45**2)*69.74
    sk=Sink(vol/(69.74*30),69.74,30,gap=1.6,t=0.5)
    i,e=layout('G'); r=Net(i,e,sk).at_noise(30); return capacity(sk,r['Q'])[0]
R['center_fan']=center_fan(); R['center_core']=center_core()
vol=math.pi*(75**2-45**2)*69.74
for nm,hh in (('center_fan_hp',40),('center_core_hp',69.74)):
    sk=Sink(vol/(hh*30),hh,30,gap=1.2,t=0.2,heatpipe=True); i,e=layout('G'); r=Net(i,e,sk).at_noise(30); R[nm]=capacity(sk,r['Q'])[0]
# vent wall count
for n in (1,2,3,5):
    sk=ring(40); i=[(fan(120),1.0,0.006*n)]; e=[(fan(92),0.0,0.17*0.06*0.35)]*n
    r=Net(i,e,sk).at_noise(30); R['vents_%d'%n]=capacity(sk,r['Q'])[0]
# weight reduction: ribbed panel vs solid at equal bending stiffness
def ribbed(t,h,c,w):
    # second moment per unit width
    A1=c*t; A2=h*w; yc=(A1*t/2+A2*(t+h/2))/(A1+A2)
    I2=(c*t**3/12+A1*(yc-t/2)**2+w*h**3/12+A2*(t+h/2-yc)**2)/c
    return I2,(A1+A2)/c
I2,teq=ribbed(2.0,4.0,20.0,0.3)
tsolid=(12*I2)**(1/3)
R['ribbed']=dict(equiv_thickness=teq,solid_same_stiffness=tsolid,saving=1-teq/tsolid)
R['ribbed_items']={}
for nm,a in (('morph',(1.2,2.0,8.0,0.3)),('tank',(1.6,2.0,12.0,0.3)),('companion',(1.2,4.0,20.0,0.3)),('dock_case',(1.6,4.0,20.0,0.3)),('holster',(1.6,2.0,12.0,0.5))):
    i2,te=ribbed(*a); R['ribbed_items'][nm]=1-te/((12*i2)**(1/3))
# spreader sandwich
R['spreader']=dict(solid_kgt=200*0.003,sandwich_kgt=400*0.0006)
# ripple: extra area vs lower coefficient
R['ripple']={str(a):dict(area_gain=1+(math.pi*a)**2, h_drop_breakeven=1-1/(1+(math.pi*a)**2)) for a in (0.05,0.1,0.2)}
# keyboard slip
R['keyboard_mu']=0.6/(0.2*9.81)
# screen tip
R['screen_tip_N']=0.62*9.81*0.05/0.17
# Qi pad
R['qi_heat_W']={str(p):p*(1/0.81-1) for p in (5,15)}
# tandem full stack
g=V['graphics']['flagship_hp']['gpu']
R['rt_stack']={'5080_alone':42.1,'5080_mem1.5_f0.5':PA['008']['amdahl']['0.5_1.5'],'5080_plus_tandem_0.5':42.1*1.5,'5080_plus_tandem_0.8':42.1*1.8}
# liquid tier 3
R['liquid']=PA['013']
# cupola heights
R['heights']={str(h):run('G',H=h)['W'] for h in (47.74,54.74,56.74,59.74,69.74,80)}
# fin ring radius sweep
R['ring']={f'{a}_{b}':run('G',ri=a,ro=b)['W'] for a,b in ((35,65),(45,75),(45,95),(35,95),(55,85))}
json.dump(R,open(HERE+'/raw/retest.json','w'),indent=1)
print(json.dumps(R))
