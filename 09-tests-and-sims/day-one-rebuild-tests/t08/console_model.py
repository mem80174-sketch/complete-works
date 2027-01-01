import math, json, os, itertools
from core import *
CFM=2118.88
def layout(name, chin=0.140*0.044):
    F=fan
    front=(F(92),1.0,chin)
    side=[(F(80),1.0,0.120*0.050)]*2
    top=(F(140),1.0,F(140)['A'])
    def rear(D,n): return [(F(D),1.0,F(D)['A'])]*n
    L={'A':([front],rear(92,3)+[top]),'B':([front],rear(92,3)+[top]),'C':([front],rear(120,2)+[top]),
       'D':([front],rear(120,2)+[top]),'E':([front],rear(80,4)+[top]),'F':([front]+side,rear(92,3)+[top]),
       'G':([front]+side,rear(120,2)+[top]),
       'G_passive_in':([(F(92),0.0,chin)]+[(F(80),0.0,0.006)]*2,rear(120,2)+[top]),
       'H_big_in':([(F(120),1.0,F(120)['A'])]+[(F(92),1.0,F(92)['A'])]*2,rear(120,2)+[top])}
    return L[name]

def ring(H=69.74,ri=45,ro=75,**kw):
    return Sink(2*math.pi*(ri+ro)/2,H,ro-ri,**kw)

def geom(f2f=318.7,H=150,waist=50,flare=8,top=191.2,kind='diamond'):
    if kind=='prism': prof=[(0,f2f),(H,f2f)]
    elif kind=='cupola': prof=[(0,f2f),(H,top)]
    elif kind=='inverted': prof=[(0,top),(H,f2f)]
    elif kind=='box':
        V=geom(f2f,H,waist,flare,top)['L']*1e6; a=math.sqrt(V/H)
        return dict(L=V/1e6,skin=(2*a*a+4*a*H)/1e6,tip=math.degrees(math.atan(a/2/(H/2))),cg=H/2)
    else: prof=[(0,f2f),(waist,f2f+2*waist*math.tan(math.radians(flare))),(H,top)]
    V=M=sk=0
    for (z0,a0),(z1,a1) in zip(prof,prof[1:]):
        for i in range(200):
            z=z0+(z1-z0)*(i+.5)/200; a=a0+(a1-a0)*(i+.5)/200; dz=(z1-z0)/200
            v=hexA(a)*dz; V+=v; M+=v*z
            sk+=2*S3*a*math.hypot(dz,(a1-a0)/2/200)
    sk+=hexA(prof[0][1])+hexA(prof[-1][1]); cg=M/V
    return dict(L=V/1e6,skin=sk/1e6,cg=cg,tip=math.degrees(math.atan(prof[0][1]/2/cg)))

def run(lay='G',H=69.74,dBA=None,ratio=1.0,Rdie=None,side=0.0,net=None,**kw):
    dBA=dBA or I['noise_dBA']
    sk=ring(H,**kw); i,e=layout(lay)
    n=Net(i,e,sk,**(net or {}))
    r=n.at_noise(dBA,ratio)
    P,R,eps=capacity(sk,r['Q'],Rdie,side=side)
    return dict(W=P,CFM=r['Q']*CFM,top_CFM=r['qe'][-1]*CFM,dBA=r['dBA'],fanW=r['W'],speed=r['speed'],R=R,eps=eps,
                fin_kg=sk.mass(),fin_eta=sk.eta(sk.h(r['Q'])[0]),Re=sk.h(r['Q'])[1],
                fan_kg=sum(f['g'] for f,_,_ in i+e)/1000)

def best_ratio(lay='G',**kw):
    c=[(run(lay,ratio=x,**kw),x) for x in (0.6,0.7,0.8,0.9,1.0,1.1,1.2,1.4)]
    c=[(r,x) for r,x in c if r['top_CFM']>=3.0]
    r,x=max(c,key=lambda t:t[0]['W']); r['ratio']=x; return r

def opt_fins(lay='G',H=69.74,**kw):
    best=None
    for g,t in itertools.product((0.8,1.0,1.2,1.6,2.0,2.5,3.0,3.5),(0.2,0.3,0.5,0.8,1.2)):
        r=run(lay,H=H,gap=g,t=t,**kw)
        if best is None or r['W']>best['W']: best=dict(r,gap=g,t=t)
    return best

def box_baseline(V_L,dBA=None,heatpipe=True):
    """Standard small-form-factor gaming PC of the same volume: a box with a tower heat-pipe cooler
    and two or three 120 mm fans. Same fin optimization and noise budget."""
    dBA=dBA or I['noise_dBA']; best=None
    for nf in (2,3):
      for g,t in itertools.product((0.8,1.0,1.2,1.6,2.0,2.5,3.0,3.5),(0.2,0.3,0.5,0.8,1.2)):
        # cooler volume matched to the filed fin ring volume (0.79 L)
        vol=math.pi*(75**2-45**2)*69.74
        sk=Sink(120 if heatpipe else 200,120 if heatpipe else 69.74,vol/((120*120) if heatpipe else 200*69.74),gap=g,t=t,heatpipe=heatpipe)
        ins=[(fan(120),1.0,fan(120)['A'])]*nf; outs=[(fan(120),1.0,fan(120)['A'])]*nf
        n=Net(ins,outs,sk)
        r=n.at_noise(dBA); P,R,eps=capacity(sk,r['Q'])
        if best is None or P>best['W']:
            best=dict(W=P,CFM=r['Q']*CFM,dBA=r['dBA'],fanW=r['W'],gap=g,t=t,nf=nf,fin_kg=sk.mass(),R=R,fan_kg=2*nf*0.205)
    return best

if __name__=='__main__':
    out={}
    # validation
    g=geom(); out['validation']={'volume_L':g['L'],'filed_L':10.683}
    sk=ring(); h,Re,v=sk.h(0.02)
    out['validation']['fan_free']=bisect(lambda q:fan_p(fan(120),1,q),0,0.1)
    out['validation']['energy']=300/(RHO*CP*0.02)
    out['validation']['eta_limit']=Sink(100,0.01,30).eta(50)
    # sanity: a 120mm tower cooler class
    out['validation']['tower_R']=capacity(Sink(120,120,50,gap=2,t=0.4,heatpipe=True),0.02,Rdie=0.0)[1]
    json.dump(out,open(HERE+'/raw/validate.json','w'),indent=1); print(out)
    print(run())
