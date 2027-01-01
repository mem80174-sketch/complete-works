driver=58640/0.70
miles=20000
diesel=miles/5*5.15
elec=miles*1.7/0.9*0.1427
print('driver',round(driver),'diesel fuel',round(diesel),'electricity',round(elec))
def cost(price,energy,labor,extra=0): return price/5+energy+labor+extra
d=cost(215000,diesel,driver)
e=cost(350000,elec,driver)
print('diesel manned',round(d),'electric manned',round(e))
for ratio in (2,5,12):
  sup=90000/ratio+8000+8000+75000/5/ratio
  a=cost(350000+14000,elec,0,sup)
  print('ratio',ratio,'autonomous commercial electric',round(a),'saving vs diesel',round(1-a/d,3))
  print('  pickup pack share per truck kWh',123/ratio)
print('solar canopy 5 m2 at 200 W/m2 for 5 h kWh/day',5*0.2*5)
print('break-even: shared-parts truck must cost less than a commercial electric truck with the same autonomy kit')
