"""Fetch 30 s geocentric ICRF vectors (+-6.5 h around coarse perigee) for each flyby, plus Sun and Moon at 10 min."""
import json, time
from fetch_horizons import FLY, get
per = json.load(open('horizons/perigee_coarse.json'))
for n,(jd,alt) in per.items():
    cmd = FLY[n][0]
    a = f"JD{jd-6.5/24:.6f}"; b = f"JD{jd+6.5/24:.6f}"
    for tag, c, step in ((n, cmd, '1560'),):
        res = get(tag, c, a, b, step)
        open(f'horizons/{tag}_fine.txt','w').write(res)
        print(tag, '$$SOE' in res)
        time.sleep(1)
