for f in (40e3,80e3,120e3):
  p=343/f/2
  for n,v,hz in ((10,0.72,90),(25,2.235,30),(276,3.75,10)):
    vox=n*5*v/hz/p
    print(int(f/1e3),'kHz',n,'capsules/zone voxels per frame',round(vox))
print('Voxon-class voxels per frame at 30 Hz from 1e8 per second',round(1e8/30))
print('AIRR theoretical max efficiency with 50/50 splitter',0.25)
print('laser pulses per frame at 0.15 W, 50 uJ, 30 Hz',0.15/50e-6/30)
