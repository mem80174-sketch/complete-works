rho=1.225
def drag(V,U,Cd=0.033): return 0.5*rho*Cd*V**(2/3)*U*U
def fan_power(T,U,eta=0.63): return T*U/eta
V=600
for mph in (20,30,40,60):
    U=mph*0.44704; T=drag(V,U)
    ehd=T/20; fan=fan_power(T,U)/1000
    print(f"{mph} mph: drag {T:.0f} N, ionic wind {ehd:.1f} kW, fans {fan:.1f} kW")
# Payload comparison at 600 m3
area=422; lift=0.85*V
extras=32.2+4.2+22+5
common=51+28+3+31.7+60+18+37.5+20
base=lift-(0.25*area+common)
for tier,m in (("C",0.40),("M",0.50),("P",0.25)):
    p=lift-(m*area+common+extras)
    print(f"tier {tier}: payload {p:.0f} kg vs conventional {base:.0f} kg")
print(f"Break-even gel skin mass with extras kept: {0.25-extras/area:.3f} kg/m2")
# Heavy core
for L_ in (1,5,10): print(f"{L_} L mercury core costs {13.5*L_:.0f} kg of payload")
# Morphing
print(f"slender vs reference speed gain {(0.035/0.032)**(1/3)-1:.1%}; wide to slender {(0.040/0.032)**(1/3)-1:.1%}")
# Stratosphere: air density at 20 km ~0.089 kg/m3
print("helium lift at 20 km about", round(0.089*0.86,3), "kg/m3")
