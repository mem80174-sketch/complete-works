p="part8_content.py"
s=open(p).read()
reps=[
("FIG. 19 is a side-elevation schematic of the Standalone Part VIII cable-free levitating gaming/compute console and dock system (1900), illustrating a floating console (1902)",
 "FIG. 19 is a plan view and side-elevation schematic of the Standalone Part VIII cable-free levitating gaming/compute console and dock system (1900), illustrating a hex-shaped floating console (1902)"),
("and 360-degree cooling airflow (1926) around all faces of the floating console.\",",
 "360-degree cooling airflow (1926) around all faces of the floating console, detachable controllers (1934) docked on facets of the hex-shaped console, a deployable mini drone (1936) on a drone bay / perch (1938), and a flip / fold-out display screen (1940) on a screen hinge (1942).\","),
("an optional civilian high-reliability layered shield (2008), the air gap (1910), and the console Halbach permanent-magnet ring (1908), together",
 "the air gap (1910), and the console Halbach permanent-magnet ring (1908), shown beside a separate localized high-reliability / orbital compute vault in which the optional civilian high-reliability layered shield (2008) is placed as a compute-vault-only layer excluded from the zero-tungsten floating console, together"),
("1932 optional pyrolytic-graphite passive damping element; 2000",
 "1932 optional pyrolytic-graphite passive damping element; 1934 detachable controllers docked on hex facets or dock bays; 1936 deployable mini drone; 1938 drone bay / perch with charging pad; 1940 flip / fold-out display screen; 1942 screen hinge; 2000"),
]
for a,b in reps:
    assert s.count(a)==1, a
    s=s.replace(a,b)
anchor='    ("H2", "8E.2 Resonant Wireless Power Transfer Across the Air Gap"),'
assert s.count(anchor)==1
para='    ("P", "As shown in the plan view and side elevation of FIG. 19, the floating console (1902) has a hex-shaped chassis, in preferred embodiments upside-down hexagonal-diamond console shell with a hexagonal base, outward-flared facets rising to a girdle waist, and an inward-faceted crown. Detachable controllers (1934), including split controller halves, dock on facets of the hex-shaped console or in controller bays of the dock base (1904) and are charged there. A deployable mini drone (1936) rests on a drone bay / perch (1938) with a charging pad on the dock or console and deploys as an optional relay. A flip / fold-out display screen (1940) is mounted on a screen hinge (1942) on the hex-shaped console and folds flat against the console for stowage and flips open for use. The dock base (1904) has a matching hexagonal or ring plan form."),\n'
s=s.replace(anchor, para+anchor)
open(p,"w").write(s)
p2="appendix_8f.py"
t=open(p2).read()
a="optional pyrolytic-graphite damping element (1932). Materials stack (2000)"
assert t.count(a)==1
t=t.replace(a,"optional pyrolytic-graphite damping element (1932), detachable controllers (1934), deployable mini drone (1936), drone bay / perch (1938), flip / fold-out display screen (1940), and screen hinge (1942); the floating console (1902) has a hex-shaped chassis. Materials stack (2000)")
open(p2,"w").write(t)
print("edited")
