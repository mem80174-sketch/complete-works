from core import *

WIDTH = 20.0

STEAM_K = 0.08  # calibration: 0.4 partial-pressure share costs about 1.5 wt% steam on crude
def steam_for(vap, yhc):
    """Stripping steam heat to hold hydrocarbon mole fraction yhc in the flash zone."""
    n = (vap/MW).sum()*(1-yhc)/yhc
    return float(STEAM_K*n*0.018*2.6e6)
RFAC = 1.3
DT = 20.0

def section(pl, feed, cutC, P, Tin, steam=0.0, naph=0.0, naph_T=TOUT, rfac=RFAC, width=WIDTH, overflash=0.0, draw=True, strip=True):
    """One fractionation section taking off everything lighter than cutC.
    P is the hydrocarbon partial pressure. naph is cool naphtha sprayed in as reflux (kg/kg crude)."""
    light, heavy = split(feed, cutC, width)
    yhc = 1.0
    Tb_ = bubble(heavy, P)
    if Tb_ > 643.15 and strip:
        yhc = brentq(lambda y: bubble(heavy, P*y)-643.15, 0.02, 1.0) if bubble(heavy, P*0.02) < 643.15 else 0.02
        Tb_ = bubble(heavy, P*yhc)
        pl.steam += steam_for(light, yhc)
    Td, Tc = cond_range(light, P*yhc)
    V = vapor_need(feed, light, cutC, (Tb_+Td)/2, rfac, width)
    reflux = max(V - light.sum(), 0.0) + overflash*light.sum()
    lh = latent(light)/light.sum()
    pl.heat(feed, Tin, Tb_)
    pl.boil(latent(light), Tb_, span=max(Tb_-Tin, 10) if Tin < Tb_-10 else 10)
    # reflux duty. Cool naphtha supplies part of the reflux by its sensible heat and vaporization.
    q_ref = reflux*lh
    if naph > 0:
        nm = W0*MASK['naphtha']; nm = nm/nm.sum()*naph
        # naphtha sprayed at the top absorbs heat while warming and vaporizing
        q_abs = naph*CP*max(Td-naph_T, 0) + latent(nm)
        # the absorbed heat condenses heavier vapor; the naphtha vapor leaves overhead and is condensed and recycled
        extra = max(q_abs - q_ref, 0.0)
        pl.boil(q_ref + extra, Tb_)
        pl.cond(q_ref + extra, Td, Tc)
    else:
        pl.boil(q_ref, Tb_)
        pl.cond(q_ref, Td, Tc)
    pl.cond(latent(light), Td, Tc)
    pl.heat(light, Tb_, Tc)
    if draw: pl.cool_out(light, Tc)
    pl.elec += vac_load(light, P)
    return light, heavy, Tb_, dict(cut=cutC, P_mmHg=P/MM, bottom_C=Tb_-273.15, top_C=Td-273.15, reflux=reflux, gap=overlap(light, heavy))

def conventional(rfac=RFAC, width=WIDTH, overflash=0.03, name="conventional"):
    """Atmospheric column with side draws and pumparounds, then vacuum column."""
    pl = Plant(name)
    # steam stripping lowers hydrocarbon partial pressure in the flash zone
    Pa = 0.4*ATM
    atm = W0*0; ar = W0.copy()
    for c in (177, 204, 343):
        l, ar = split(ar, c, width); atm = atm + l
    Tf = bubble(ar, Pa)
    pl.heat(W0, T0, Tf)
    pl.boil(latent(atm), Tf, span=120)
    # side sections: vapor traffic shared up the column; take the largest section demand
    secs = []; f = W0.copy(); qs = []
    for c in (177, 204, 343):
        l, h = split(f, c, width)
        Td, Tc = cond_range(l, ATM*1.5)
        V = vapor_need(f, l, c, (Td+Tf)/2, rfac, width)
        q = (max(V-l.sum(), 0)+overflash*l.sum())*latent(l)/l.sum()
        qs.append(q)
        # pumparound removes heat at the draw temperature
        pl.cond(latent(l), Td, Tc)
        pl.heat(l, Tf, Tc)
        pl.cool_out(l, Tc)
        secs.append(dict(cut=c, top_C=Td-273.15, gap=overlap(l, h)))
        f = h
    # column internal reflux is common; charge the largest and  the pumparound share of the others
    qr = max(qs) + 0.3*(sum(qs)-max(qs))
    pl.boil(qr, Tf)
    pl.cond(qr, Tf-40, Tf-200)
    # stripping steam 1% of crude
    pl.steam += steam_for(atm, 0.4)
    # vacuum
    Pv = 20*MM
    vgo = W0*0; vr = ar.copy()
    for c in (455, 565):
        l, vr = split(vr, c, width); vgo = vgo + l
    Tv = bubble(vr, 0.7*Pv)
    pl.heat(ar, Tf, Tv)
    pl.boil(latent(vgo), Tv, span=40)
    f = ar.copy()
    for c in (455, 565):
        l, h = split(f, c, width)
        Td, Tc = cond_range(l, 0.7*Pv)
        V = vapor_need(f, l, c, (Td+Tv)/2, rfac, width)
        q = (max(V-l.sum(), 0)+overflash*l.sum())*latent(l)/l.sum()
        pl.boil(q, Tv); pl.cond(q, Td, Tc)
        pl.cond(latent(l), Td, Tc); pl.heat(l, Tv, Tc); pl.cool_out(l, Tc)
        secs.append(dict(cut=c, top_C=Td-273.15, gap=overlap(l, h)))
        f = h
    pl.cool_out(vr, Tv)
    pl.elec += vac_work(Pv, 0.01)
    pl.steam += steam_for(vgo, 0.7)
    pl.info = dict(Tmax_C=max(Tf, Tv)-273.15, atm_flash_C=Tf-273.15, secs=secs, ar=ar.sum())
    return pl

def progressive(rfac=RFAC, width=WIDTH, overflash=0.03):
    """Technip-style progressive distillation: successive columns, light cuts near atmospheric, heavy under vacuum."""
    return cascade("progressive", [(177, 1.2*ATM), (204, 1.0*ATM), (343, 1.0*ATM), (455, 40*MM), (565, 20*MM)], rfac, width, overflash)

def cascade(name, steps, rfac=RFAC, width=WIDTH, overflash=0.03, naph=None, naph_route="direct", steam=0.0):
    pl = Plant(name); f = W0.copy(); T = T0; secs = []
    for i, (c, P) in enumerate(steps):
        n = 0.0 if naph is None else naph[i]
        nT = TOUT
        if naph_route == "reverse" and n > 0:
            nT = TOUT  # handled below
        l, f, T, s = section(pl, f, c, P, T, naph=n, naph_T=nT, rfac=rfac, width=width, overflash=overflash)
        secs.append(s)
    pl.cool_out(f, T)
    pl.steam += steam
    pl.info = dict(Tmax_C=max(s['bottom_C'] for s in secs), secs=secs)
    return pl

def open_pool(rfac=RFAC, width=WIDTH, overflash=0.03, P=60*MM):
    """Shared base at one pressure: all vapor rises from one pool and the four chambers fractionate it in turn."""
    pl = Plant("open_pool")
    v = W0*0; r = W0.copy()
    for c in (177, 204, 343, 455, 565):
        l, r = split(r, c, width); v = v + l
    Tf = bubble(r, P)
    pl.heat(W0, T0, Tf); pl.boil(latent(v), Tf, span=150)
    f = W0.copy(); secs = []
    for c in (177, 204, 343, 455, 565):
        l, h = split(f, c, width)
        Td, Tc = cond_range(l, P)
        V = vapor_need(f, l, c, (Td+Tf)/2, rfac, width)
        q = (max(V-l.sum(), 0)+overflash*l.sum())*latent(l)/l.sum()
        pl.boil(q, Tf); pl.cond(q, Td, Tc); pl.cond(latent(l), Td, Tc); pl.heat(l, Tf, Tc); pl.cool_out(l, Tc)
        secs.append(dict(cut=c, top_C=Td-273.15, gap=overlap(l, h))); f = h
    pl.cool_out(r, Tf); pl.elec += vac_load(v, P)
    pl.info = dict(Tmax_C=Tf-273.15, secs=secs)
    return pl

def summary(pl, dT=DT):
    H, C = pinch(pl.cold, pl.hot, dT)
    gross = sum(q for *_, q in pl.cold); hot = sum(q for *_, q in pl.hot)
    return dict(name=pl.name, gross=gross/1e3, hot=hot/1e3, balance=(gross-hot)/1e3, net=H/1e3, cool=C/1e3,
                vac=pl.elec/1e3, steam=pl.steam/1e3, Tmax_C=pl.info['Tmax_C'])

if __name__ == "__main__":
    for p in (conventional(), progressive(), cascade("filed", [(177,350*MM),(204,350*MM),(343,350*MM),(455,30*MM),(565,30*MM)]), open_pool()):
        print({k:(round(v,1) if isinstance(v,float) else v) for k,v in summary(p).items()})
        print([ (s['cut'], round(s['top_C']), round(s.get('bottom_C',0)), round(s['gap'])) for s in p.info['secs']])
