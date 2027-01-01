from model import *
r1=json.load(open(H+'/raw/001.json')); r2=json.load(open(H+'/raw/002.json')); r3=json.load(open(H+'/raw/003.json'))
chk={}
chk['frustum_equal_ends']=abs(frustum_R(1,1e-4,1e-4)-CU/1e-4)<1e-12
chk['frustum_symmetric']=abs(frustum_R(1,1e-4,4e-4)-frustum_R(1,4e-4,1e-4))<1e-15
chk['teg_below_carnot']=0<teg(353,308)<(353-308)/353
chk['copper_grows_with_length']=copper(100)>copper(10)
chk['link_positive']=E()>0
chk['lower_duty_cheaper']=E(duty=0.3)<E(duty=0.5)
# known case: published silicon photonics range 0.4 to 1.02 pJ/bit
chk['standard_link_in_published_range']=0.4<=r1['tower']['std_optical']<=1.02
chk['hbm_in_published_range']=r1['tower']['hbm']<=6.7
rng=np.random.default_rng(0); b=rng.integers(0,2,(4000,64))
s=stats(b); chk['random_change_half']=abs(s['change']-0.5)<0.01
chk['dbi_ac_random_near_0.4']=0.3<s['dbi_ac']<0.5
a=arrivals(2000,0.5,8); q=queue(a,base=8); chk['queue_conserves']=q['served']+q['maxq']>=a.sum() and q['served']<=a.sum()
save('validation',chk); assert all(chk.values()),chk; print(chk)
