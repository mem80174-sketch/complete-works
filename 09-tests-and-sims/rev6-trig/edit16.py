
s=open('fig3_extra.py').read()
a=s.index('    note_lines = [')
b=s.index('    for i, t in enumerate(note_lines):')
s=s[:a]+'''    note_lines = [
        "Toe-out, drawn front [DERIVED]",
        "27.962754403530774 deg",
        "Axis cant 25.0 deg [DERIVED]",
        "Toe-out 22.0-34.0 deg [NOMINAL]",
        "Pin dia 3.0 mm [DERIVED]",
        "Pin dia 2.5-4.0 mm [NOMINAL]",
        "Root thick. [DERIVED]",
        "7.4844056600129125 mm",
        "Root 6.0-10.0 mm [NOMINAL]",
        "Rib thick. 1.6 mm [DERIVED]",
        "Rib 1.2-2.5 mm [NOMINAL]",
        "Stop clearance [DERIVED]",
        "1.1899505057026039 mm",
        "Travel to stop [NOMINAL]",
        "4.0-8.0 mm",
        "Bumpers and triggers curve",
        "down and back to handles.",
    ]
'''+s[b:]
s=s.replace('S.text(nx, 1560, "HANDLE AND TRIGGER NOTES", 13, ha="left", weight="bold")', 'S.text(nx, 1500, "HANDLE AND TRIGGER NOTES", 11.5, ha="left", weight="bold")')
s=s.replace('S.text(nx, 1538 - i * 19, t, 11.5, ha="left")', 'S.text(nx, 1480 - i * 16, t, 10.5, ha="left")')
open('fig3_extra.py','w').write(s)
