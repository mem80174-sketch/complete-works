from obspy.clients.fdsn import Client
from obspy import UTCDateTime, Stream
import os
c = Client("https://service.earthscope.org", timeout=240)
events = {"tohoku2011": UTCDateTime("2011-03-11T05:46:00"), "chile2010": UTCDateTime("2010-02-27T06:34:00")}
stas = ["TSUM", "ANMO", "KIP", "TRQA", "SNZO", "SJG"]
for ev, t0 in events.items():
    for sta in stas:
        out = "data/P.%s.%s.mseed" % (sta, ev)
        if os.path.exists(out): continue
        st = Stream()
        try:
            for d0 in range(0, 22, 4):
                a = t0 + d0 * 86400; b = min(t0 + (d0 + 4) * 86400, t0 + 22 * 86400)
                st += c.get_waveforms("IU", sta, "30,00", "LDO", a, b)
            st.write(out, format="MSEED"); print(ev, sta, len(st), "pressure ok", flush=True)
        except Exception as e:
            print(ev, sta, "FAIL", str(e)[:100].replace(chr(10), " "), flush=True)
