for name,t,L in (('OLED',0.38,400),('microLED',0.60,800)):
  for T in (0.52,0.89,0.97):
    print(name,T,'match limit nits',round(L/(1-t*T)),'view at 8000 nit scene',round(t*T*8000+L))
for L in (2000,5000): print('opaque display limit',L)
for T in (0.52,0.89,0.97): print('relay alone',T,'at 8000',round(T*8000))
# break-even layer brightness to beat 5000 nit opaque
for t in (0.6,0.8,0.9): print('layer brightness needed at t',t,'T 0.97',round(5000*(1-t*0.97)))
