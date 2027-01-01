import math
# M01 aligned flakes: commercial dielectric paste about 10 W/mK; liquid metal 16.5
for eta in (0.05,0.1,0.2,0.4):
  kf=400/(1+2*1e-8*400/10e-6); print('M01 eta',eta,'k',round(0.5*0.2+0.5*eta*kf,1))
print('M01 eta needed for 10 W/mK',round((10-0.1)/(0.5*kf),3))
# M02 spacer
for n,ns,k in (('MgF2',1.38,3.0),('silica',1.444,1.4),('aerogel',1.03,0.02)):
  nc=3.48; dl=1.31/(2*math.pi*math.sqrt((nc*0.7071)**2-ns**2)); t=max(2*dl,0.5)
  print('M02',n,'R mm2K/W',round(t/k,2))
# M03 liquid core
for n,nc,a in (('water',1.33,1.3),('oil',1.47,0.3),('fluorocarbon',1.25,0.01)):
  print('M03',n,'NA with 1.20 clad',round(math.sqrt(nc**2-1.44),2),'dB per 10 mm',round(a*4.343,2))
# M04 MR valve
for tau in (20e3,50e3): print('M04 hold kPa 100um 2mm',2*tau*2e-3/1e-4/1e3)
# M05 scaffold
for n,ks,p in (('copper foam',400,0.95),('graphite foam',1500,0.9),('cellulose',0.5,0.95)):
  print('M05',n,'k',round(ks*(1-p)/3+p*0.2,2),'storage share',p)
# M06 fibres
for n,kf in (('pitch carbon',900),('basalt',1.0),('cellulose',0.5)):
  print('M06',n,'10% in ice along',round(0.9*2.2+0.1*0.5*kf,2),'in paraffin',round(0.9*0.2+0.1*0.5*kf,2))
# M07 covers
print('M07 half natural half aerogel k',0.5*0.04+0.5*0.02,'commercial aerogel blanket 0.015 to 0.02')
# M08 switch
km,ka,phi=0.2,15,0.5
kc=km+3*phi*km*(ka-km)/(ka+2*km-phi*(ka-km))
for f in (0.1,0.3,0.6): print('M08 hot path share',f,'ratio',round(((1-phi)*km+phi*ka*f)/kc,1))
# M09 gas
print('M09 any mix lies between its components; helium 0.15, xenon 0.0055')
# M10 damping
print('M10 particle damping Q values are class estimates')
# Media A
print('A galinstan k 16.5, volumetric heat capacity vs water',round(6440*296/4.17e6,2))
# Media B erythritol 340 kJ/kg, 1480 kg/m3
print('B erythritol MJ/m3',round(340*1480/1000),'salt hydrate 250 kJ/kg at 1500',375,'paraffin 200 at 900',180)
