from mpmath import mp, mpf, sqrt, pi, e, exp, floor, factorial
mp.dps=50
# Koide
me,dme=mpf('0.51099895069'),mpf('0.00000000016')
mm,dmm=mpf('105.6583755'),mpf('0.0000023')
for lab,mt,dmt in [('PDG2025',mpf('1776.93'),mpf('0.09')),('CODATA2022',mpf('1776.86'),mpf('0.12'))]:
    def Q(a,b,c): return (a+b+c)/(sqrt(a)+sqrt(b)+sqrt(c))**2
    q=Q(me,mm,mt)
    h=mpf('1e-6')
    dq=abs(Q(me,mm,mt+h)-Q(me,mm,mt-h))/(2*h)*dmt
    print('Koide',lab,mp.nstr(q,12),'+-',mp.nstr(dq,3),'gap',mp.nstr(q-mpf(2)/3,4),'sigma',mp.nstr((q-mpf(2)/3)/dq,3))
    # predicted tau
    # solve Q=2/3 for mt
    from mpmath import findroot
    t=findroot(lambda x:Q(me,mm,x)-mpf(2)/3, 1777)
    print(' tau pred',mp.nstr(t,10),'gap',mp.nstr(t-mt,4),'sigma',mp.nstr((t-mt)/dmt,3))
# Dirac
G=mpf('6.67430e-11');e_=mpf('1.602176634e-19');eps=mpf('8.8541878188e-12');mp_=mpf('1.67262192595e-27');me_=mpf('9.1093837139e-31');c=mpf(299792458);hbar=mpf('1.054571817e-34')
ratio=e_**2/(4*pi*eps*G*mp_*me_)
print('Fe/Fg',mp.nstr(ratio,10))
re_=e_**2/(4*pi*eps*me_*c**2)
tau_e=re_/c
age=mpf('13.797')*mpf('1e9')*mpf('31557600')
print('r_e/c s',mp.nstr(tau_e,8),'age/(re/c)',mp.nstr(age/tau_e,6))
print('mP/mp', mp.nstr(mpf('1.220890e19')/mpf('0.93827208943'),8))
# Lambda
H0=mpf('67.4')*1000/mpf('3.0856775814913673e22')
rhoc=3*H0**2/(8*pi*G)  # kg/m3
rhoL=mpf('0.6847')*rhoc*c**2  # J/m3
rhoP=c**7/(hbar*G**2)  # J/m3 Planck energy density (hbar not reduced)
print('rhoLambda J/m3',mp.nstr(rhoL,6),'rhoPlanck',mp.nstr(rhoP,6),'ratio',mp.nstr(rhoP/rhoL,6), 'log10',mp.nstr(mp.log10(rhoP/rhoL),6))
# reduced planck energy density: c^7/(8 pi hbar G^2)? skip
# illegal cluster
print('IC',mp.nstr(sqrt(12**4-1958),12), 12**4-1958)
# near integers
print('e^(pi sqrt163)',mp.nstr(exp(pi*sqrt(163)),45))
print('e^pi - pi',mp.nstr(exp(pi)-pi,15))
print('pi^4+pi^5 vs e^6',mp.nstr(pi**4+pi**5,12),mp.nstr(exp(6),12))
print('e^(pi sqrt58)',mp.nstr(exp(pi*sqrt(58)),30))
print('6pi^5',mp.nstr(6*pi**5,12),'gap',mp.nstr(6*pi**5-mpf('1836.152673426'),6),'sigma',mp.nstr((6*pi**5-mpf('1836.152673426'))/mpf('0.000000032'),6))
wy=(9/(8*pi**4))*(pi**5/(2**4*factorial(5)))**mpf('0.25')
print('Wyler 1/a',mp.nstr(1/wy,12),'gap',mp.nstr(1/wy-mpf('137.035999177'),6),'sigma',mp.nstr((1/wy-mpf('137.035999177'))/mpf('0.000000021'),6), 'a',mp.nstr(wy,12))
print('pi^2',mp.nstr(pi**2,10),'rel',mp.nstr((pi**2-mpf('9.80665'))/mpf('9.80665'),4))
# Feynman point
digs=mp.nstr(pi,2000,strip_zeros=False).replace('.','')
i=digs.find('999999'); print('feynman pos after decimal',i, digs[i-3:i+9])
# 3 sixes? 
# Moon-Sun
print('sun/moon diam',mp.nstr(mpf('1392000')/mpf('3474.8'),8),'dist',mp.nstr(mpf('149597870.7')/mpf('384399'),8))
# Mercury GR
GM=mpf('1.32712440018e20');a=mpf('5.790905e10');ecc=mpf('0.20563');
dphi=6*pi*GM/(c**2*a*(1-ecc**2)) # rad per orbit
orbits=mpf('36525')/mpf('87.9691')
print('GR mercury arcsec/century',mp.nstr(dphi*orbits*mpf(180)/pi*3600,8))
# Titius-Bode
tb=[mpf('0.4')]+[mpf('0.4')+mpf('0.3')*2**n for n in range(0,8)]
names=['Mercury','Venus','Earth','Mars','Ceres','Jupiter','Saturn','Uranus','Neptune']
act=[mpf('0.387098'),mpf('0.723332'),mpf('1.000000'),mpf('1.523679'),mpf('2.7675'),mpf('5.2044'),mpf('9.5826'),mpf('19.2184'),mpf('30.110')]
for n,t,a_ in zip(names,tb,act): print(n,mp.nstr(t,5),mp.nstr(a_,6),mp.nstr(100*(t-a_)/a_,4))
# DM/baryon
oc,doc=mpf('0.1200'),mpf('0.0012');ob,dob=mpf('0.02237'),mpf('0.00015')
r=oc/ob; dr=r*sqrt((doc/oc)**2+(dob/ob)**2); print('DM/b',mp.nstr(r,8),'+-',mp.nstr(dr,3))
r=mpf('0.6847')/mpf('0.3153'); dr=r*sqrt((mpf('0.0073')/mpf('0.6847'))**2+(mpf('0.0073')/mpf('0.3153'))**2) # uncorrelated overestimate
print('L/m',mp.nstr(r,8),'+-',mp.nstr(dr,3))
# Hubble
d=mpf('73.04')-mpf('67.4'); s=sqrt(mpf('1.04')**2+mpf('0.5')**2); print('Hubble gap',d,mp.nstr(s,4),mp.nstr(d/s,4))
d=mpf('70.39')-mpf('67.4'); s=sqrt(mpf('1.22')**2+mpf('1.33')**2+mpf('0.7')**2+mpf('0.5')**2); print('CCHP gap',d,mp.nstr(s,4),mp.nstr(d/s,4))
# neutron
d=mpf('888.1')-mpf('877.75'); print('neutron approx', d)
d=mpf('887.7')-mpf('877.75'); s=sqrt(mpf('1.2')**2+mpf('1.9')**2+mpf('0.28')**2+mpf('0.22')**2); print('Yue vs UCNtau',d,mp.nstr(s,4),mp.nstr(d/s,4))
# g-2
d=mpf('38');s=mpf('63'); print('g2',mp.nstr(d/s,3))
print('g2 old: 4.2sigma')
# W
d=mpf('80433.5')-mpf('80357'); s=sqrt(mpf('9.4')**2+mpf('6')**2); print('W CDF vs SM',d,mp.nstr(s,4),mp.nstr(d/s,4))
d=mpf('80433.5')-mpf('80360.2'); s=sqrt(mpf('9.4')**2+mpf('9.9')**2); print('CDF vs CMS',d,mp.nstr(s,4),mp.nstr(d/s,4))
# proton radius
for lab,v,dv in [('muH2010',mpf('0.84184'),mpf('0.00067')),('PRad',mpf('0.831'),sqrt(mpf('0.007')**2+mpf('0.012')**2)),('CODATA2022',mpf('0.84075'),mpf('0.00064'))]:
    print(lab,mp.nstr(v,6),mp.nstr(dv,4))
d=mpf('0.84184')-mpf('0.8768'); print('Pohl vs C2010', d)
# Homestake
print('Homestake/pred',mp.nstr(mpf('2.56')/mpf('7.7'),4))
# lithium
print('Li ratio',mp.nstr(mpf('5.24')/mpf('2.19'),4),mp.nstr(mpf('5.24')/mpf('1.23'),4))
# Higgs
print('Higgs gap to 129.4', mp.nstr(mpf('125.20')-mpf('129.4'),4), 'sigma w/1.8', mp.nstr((mpf('129.4')-mpf('125.20'))/sqrt(mpf('1.8')**2+mpf('0.11')**2),4))
# electron/muon etc
print('mu/e',mp.nstr(mm/me,12))
print('1/alpha*alpha',1/mpf('137.035999177'))