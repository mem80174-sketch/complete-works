import json,os,math
H=os.path.dirname(os.path.abspath(__file__))
O={}
O['160']=dict(paul_stable_Hz=200, basis='same electrostatic hold as the static holo')
O['170']=dict(breakeven='switching energy below silicon; composition not defined')
O['139']=dict(display_skin_W_m2=math.pi*150/4)
O['LEVER-MATS']=dict(basis='t04-combos: new materials need a connected skeleton to carry heat like silicon')
json.dump(O,open(H+'/private_results.json','w'),indent=1)
