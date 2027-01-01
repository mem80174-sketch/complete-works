import os
os.umask(0o077)
RUN="/workspace/legal/09-new-ideas/step4-full-power-christmas-2026-12-25"
p=RUN+"/DEC24-25-WORDS-SUPPLEMENT-PRIVATE.txt"
s=open(p,encoding="utf-8").read
add=[]
if "[" not in s:
    add.append("[ | logged by V5 run] VERBATIM TEXT NOT AVAILABLE ON DISK. Task brief attributes to  the HBALLJNT25 platform traction split: silica-nanoclay tires for highway EVs; spherical ball wheels for slow-speed 360 degree indoor/urban robots; tracks for off-road/heavy/Mars craft. Not a verbatim quote.")
if "[" not in s:
    add.append("[ | owner message relayed with the V5 request]  😊")
if add:
    if not s.endswith("\n"): s+="\n"
    s+="\n".join(add)+"\n"
    open(p,"w",encoding="utf-8").write(s)
os.chmod(p,0o600)
print(open(p,encoding="utf-8").read.splitlines[-3:])
os.chdir(RUN+"/step4")
p="run_full_power_combine.py"
s=open(p).read
anchor='    ("HRUBBEROFF25", "Rubber added to offset stretching of basalt rebar ( option)", "the"),\n'
if "HWELLSUB25" not in s:
    assert anchor in s
    new=anchor+'''    ("HWELLSUB25", "Modular wheel-well subsystem: wheel-well cooling channels, #264 super-cable mini all-in-one cable routing, braking-only deceleration and waste-heat regen recapture returned to the battery (strictly below 100 percent, no cruise harvesting), and #272 expandable crash and fire-suppression safety foams inside the hollow wheel arch cavity, thermal power energy cooling ()", "the"),
    ("HBALLJNT25", "Ball-and-socket spherical CV drive joint with positive interlocking latches and optional magnetic regen direct-drive turbo, platform traction split: silica-nanoclay tires for highway EVs, spherical ball wheels for slow-speed 360 degree indoor urban robots, tracks for off-road heavy Mars craft, mechanical drive wheel torque (, )", "the"),
    ("HBASEBLEED25", "Rear-wake base-bleed cooling exhaust: funnel wheel-well and internal channel cooling airflow rearward and exhaust it into the flat rear tail low-pressure vacuum wake to shrink rear aerodynamic drag, aero thermal cooling ()", "the"),
'''
    s=s.replace(anchor,new,1)
    open(p,"w").write(s)
os.chmod(p,0o600)
print("knobs ok", s.count("HWELLSUB25"))
