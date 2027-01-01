import math
W,H=1.218,0.685
A=W*H
for P in (100,150,300):
  for dT in (10,15):
    m=P/(1005*dT)
    for ch in (0.006,0.015,0.04,0.06):
      v=m/1.2/(W*ch)
      print(f"P={P}W rise={dT}K channel={ch*1000:.0f}mm needed air speed {v:.2f} m/s")
  # stack pressure
print('stack pressure Pa at 10K',1.2*9.81*H*10/300)
print('chimney 55in two-sided kg',71.65*0.4536,'per face',71.65*0.4536/2)
print('65in single-sided kg',71.72*0.4536)
# liquid loop: heat must leave through radiator
for UA in (12.5,25,40): print('radiator UA',UA,'rise for 424W',424/UA)
print('natural convection of 32in face at 8 W/m2K 15K',0.274*8*15)
