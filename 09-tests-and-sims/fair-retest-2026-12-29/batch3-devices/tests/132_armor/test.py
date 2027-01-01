for v in (5,30,400,900):
  for t in (1e-3,10e-3):
    print('speed',v,'m/s response',t*1e3,'ms detection range needed m',v*t)
