for N in (1,2,3,4,6):
  for cm in (0,0.001,0.01):
    p=0.01
    f=cm+(1-cm)*p**N
    print(N,cm,'all-down probability',f)
print('standard N-way redundancy has the same formula')
