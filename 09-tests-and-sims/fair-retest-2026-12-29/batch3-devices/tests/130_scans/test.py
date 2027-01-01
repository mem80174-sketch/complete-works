for f in (1e9,3e9,6e9): print('microwave',f/1e9,'GHz half wavelength in tissue mm',round(3e8/f/50**0.5/2*1e3,1))
for f in (2e6,5e6,10e6): print('ultrasound',f/1e6,'MHz wavelength mm',round(1540/f*1e3,2),'approx depth cm',round(40/(f/1e6),1))
print('EIT resolution mm for 300 mm torso',30)
print('MRI about 1 mm')
