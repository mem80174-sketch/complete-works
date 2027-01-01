import math
ve=380*9.81/1000
def burn(mf,dv): return mf*math.exp(dv/ve)
def lor(ship,lander,pay):
  # lander round trip from orbit
  l_up=burn(lander,1.9); l_dn=burn(l_up+pay,1.9)
  ret=burn(ship,0.9)
  out=burn(ret+l_dn,3.9)
  return out-ship-lander-pay
def direct(ship,pay):
  m=burn(ship,0.9); m=burn(m,1.9); m=burn(m+pay,1.9); m=burn(m,3.9)
  return m-ship-pay
print('lunar orbit rendezvous propellant t',round(lor(100,15,20)))
print('direct landing propellant t',round(direct(100,20)))
def mars(ship,lander):
  ret=burn(ship,2.3); return burn(ret+lander,3.8)-ship-lander
print('Mars orbit mothership propellant t',round(mars(100,30)))
print('carrying an extra 50 t mini ship to Mars adds t',round(burn(50,3.8)-50))
print('Isp +11.7 s propellant change',round((math.exp(3.8/(391.7*9.81/1000))-1)/(math.exp(3.8/ve)-1)-1,3))
