"""Fetch geocentric ICRF state vectors from JPL Horizons API (data only)."""
import urllib.request, urllib.parse, json, sys, os
FLY = {
 'GLL1':('-77','1990-12-07 20:00','1990-12-09 20:00'),
 'GLL2':('-77','1992-12-07 15:00','1992-12-09 15:00'),
 'NEAR':('-93','1998-01-22 07:00','1998-01-24 07:00'),
 'CAS':('-82','1999-08-17 03:00','1999-08-19 03:00'),
 'ROS1':('-226','2005-03-03 22:00','2005-03-05 22:00'),
 'MES':('-236','2005-08-01 19:00','2005-08-03 19:00'),
 'ROS2':('-226','2007-11-12 21:00','2007-11-14 21:00'),
 'ROS3':('-226','2009-11-12 07:00','2009-11-14 07:00'),
 'JUNO':('-61','2013-10-08 19:00','2013-10-10 19:00'),
}
def get(name, cmd, t0, t1, step):
    p = dict(format='json', COMMAND=f"'{cmd}'", OBJ_DATA='NO', MAKE_EPHEM='YES', EPHEM_TYPE='VECTORS',
             CENTER="'500@399'", START_TIME=f"'{t0}'", STOP_TIME=f"'{t1}'", STEP_SIZE=f"'{step}'",
             REF_PLANE='FRAME', REF_SYSTEM='ICRF', VEC_TABLE='2', OUT_UNITS='KM-S', CSV_FORMAT='YES', TIME_TYPE='TDB')
    url = 'https://ssd.jpl.nasa.gov/api/horizons.api?' + urllib.parse.urlencode(p)
    r = json.loads(urllib.request.urlopen(url, timeout=120).read())
    return r.get('result', str(r))
if __name__ == '__main__':
    step = sys.argv[1] if len(sys.argv) > 1 else '10m'
    names = sys.argv[2:] or list(FLY)
    for n in names:
        c, a, b = FLY[n]
        if len(sys.argv) > 3 or step != '10m':
            pass
        res = get(n, c, a, b, step)
        open(f'horizons/{n}_{step}.txt', 'w').write(res)
        ok = '$$SOE' in res
        print(n, 'OK' if ok else 'MISSING', '' if ok else res[:400].replace('\n', ' | '))
