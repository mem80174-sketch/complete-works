A=0.04*0.04
for k in (0.27,0.7,1.0,5.0):
  print('1mm potting k',k,'K/W',1e-3/(k*A))
print('bare window added K/W 0, same as an unpotted heat face')
print('erase time s',8/32768)
print('coin cell years',225/0.005/24/365.25)
