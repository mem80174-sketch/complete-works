
s=open('fig3_extra.py').read()
anchor='    # ===== alternate reverse-C trigger, same reinforcement (left margin) ====='
notes='''    # ===== trigger and handle notes =====
    nx = 52
    S.text(nx, 250, "HANDLE AND TRIGGER NOTES", 13, ha="left", weight="bold")
    note_lines = [
        "Handle toe-out, drawn front view:",
        "27.962754403530774 deg [DERIVED]",
        "Grip axis cant 25.0 deg [DERIVED]",
        "Toe-out range 22.0 to 34.0 deg [NOMINAL]",
        "Trigger pin dia 3.0 mm [DERIVED]",
        "Pin dia range 2.5 to 4.0 mm [NOMINAL]",
        "Root thickness 7.4844056600129125 mm [DERIVED]",
        "Root range 6.0 to 10.0 mm [NOMINAL]",
        "Rib thickness 1.6 mm [DERIVED]",
        "Rib range 1.2 to 2.5 mm [NOMINAL]",
        "Stop clearance 1.1899505057026039 mm [DERIVED]",
        "Trigger travel to stop 4.0 to 8.0 mm [NOMINAL]",
        "Bumpers and triggers curve down and",
        "back toward the handles.",
    ]
    for i, t in enumerate(note_lines):
        S.text(nx, 226 - i * 20, t, 11.5, ha="left")
'''
s=s.replace(anchor, notes+anchor, 1)
s=s.replace('(120, "C-curved pistol trigger, concave")', '(120, "Normal-C trigger, reinforced")')
s=s.replace('(138, "Ribbed tiers, 18.4 down to 9.6 mm")]', '(138, "Ribbed tiers, 18.4 down to 9.6 mm"),\n            (140, "Thick trigger root and hub"), (142, "Steel pivot pin through both walls"),\n            (144, "Pivot bosses, both side walls"), (146, "Stiffening rib on back spine"),\n            (148, "Hard over-travel stop"), (150, "Alternate reverse-C trigger")]')
open('fig3_extra.py','w').write(s)
