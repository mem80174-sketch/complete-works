import numpy as np, glob, pickle, warnings
warnings.filterwarnings("ignore")
from obspy import read, UTCDateTime
from obspy.clients.fdsn import Client
c = Client("https://service.earthscope.org", timeout=240)
events = {"tohoku2011": UTCDateTime("2011-03-11T05:46:00"), "chile2010": UTCDateTime("2010-02-27T06:34:00")}
out = {}
for f in sorted(glob.glob("data/IU.*.mseed")):
    _, sta, ev, _ = f.split("/")[-1].split(".")
    st = read(f); t0 = events[ev]
    import os
    pf = "data/P.%s.%s.mseed" % (sta, ev)
    if os.path.exists(pf): st += read(pf)
    inv = c.get_stations(network="IU", station=sta, channel="LHZ,LDO", starttime=t0, endtime=t0 + 22 * 86400, level="response")
    res = {}
    for chn, outp in [("LHZ", "ACC"), ("LDO", "DEF")]:
        s = st.select(channel=chn)
        if len(s) == 0: continue
        locs = sorted(set(tr.stats.location for tr in s)); 
        # choose location with most samples
        best = max(locs, key=lambda L: sum(tr.stats.npts for tr in s.select(location=L)))
        s = s.select(location=best).copy(); s.merge(method=1, fill_value=0); tr = s[0]
        tr.detrend("linear"); tr.remove_response(inventory=inv, output=outp, pre_filt=(1e-5, 2e-5, 0.2, 0.4), water_level=None)
        tr.decimate(10, no_filter=False); tr.decimate(6, no_filter=False); tr.decimate(5, no_filter=False)
        res[chn] = (tr.stats.starttime.timestamp, tr.stats.delta, np.asarray(tr.data, float), best)
    out[(sta, ev)] = res; print(sta, ev, {k: (v[3], len(v[2]), v[1]) for k, v in res.items()}, flush=True)
pickle.dump(out, open("slichter_series.pkl", "wb"))
