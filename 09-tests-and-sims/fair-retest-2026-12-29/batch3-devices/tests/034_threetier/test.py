cu=0.5*0.2e-12*0.8**2*1e15
print('copper fJ/bit/mm',cu)
for o in (150,400,1000,5000): print('optical overhead',o,'crossover mm',round(o/(cu-5),1))
for w in (200,500,1000,4000): print('wireless',w,'crossover mm',round(w/cu,1))
for dT in (4,6,8): print('max resistance saving if cladding removes all of',dT,'K',0.00393*dT)
print('wavelength at 60 GHz mm',300/60,'at 300 GHz',1.0)
