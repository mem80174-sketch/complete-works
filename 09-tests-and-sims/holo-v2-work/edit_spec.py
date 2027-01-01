import re
P='/workspace/legal/provisional-packets-new/MYSTERIUM-BUNDLE-002/01-MYSTERIUM-BUNDLE-002-SPECIFICATION.md'
B='/workspace/legal/provisional-packets-new/MYSTERIUM-BUNDLE-002/backups-pre-holo-v2-/01-MYSTERIUM-BUNDLE-002-SPECIFICATION.md'
s=open(B).read()
def rep(old,new,count=1):
    global s
    n=s.count(old)
    assert n==count, (old[:80], n)
    s=s.replace(old,new)

rep("illustrated in the accompanying drawings (FIG. 1 through FIG. 21)","illustrated in the accompanying drawings (FIG. 1 through FIG. 22)")
rep("- **Part V (FIG. 9 - FIG. 10, numerals 500-514):** An interactive midair volumetric holographic display combining retro-reflective aerial projection (AIRR), a prism dome and 3-to-6 height-adjustable outer prism spheres around a central hub, public-safe acoustic/diamagnetic voxel traps, multi-angle mini projectors with afterglow-synchronized brightness enhancement, a sealed pinpoint multi-color laser filler with hand-blanking, and eye/ear/nose registration.",
"- **Part V (FIG. 9 - FIG. 10 and FIG. 22, numerals 500-520):** An interactive midair volumetric holographic display combining retro-reflective aerial projection (AIRR), a prism dome and 3-to-6 height-adjustable outer prism spheres around a central hub, public-safe acoustic/diamagnetic voxel traps, multi-angle mini projectors with afterglow-synchronized brightness enhancement, a sealed pinpoint multi-color laser filler with hand-blanking, and eye/ear/nose registration, together with Part V-B enclosed Class 1 optical containment, baffled 40/80/120 kHz parallel acoustic trap zones, closed-loop camera alignment, and acoustically decoupled interactive 3D touch with external midair fingertip haptics.")
n=len(re.findall(r'\(Sheet \d+/21\)', s))
assert n==21, n
s=re.sub(r'\(Sheet (\d+)/21\)', r'(Sheet \1/22)', s)
rep("### PART V - INTERACTIVE MIDAIR VOLUMETRIC HOLOGRAPHIC DISPLAY WITH RETRO-REFLECTIVE AERIAL PROJECTION, PRISM MULTI-SPHERE ARRAY, AND PINPOINT LASER FILLER (FIG. 9 - FIG. 10)",
    "### PART V - INTERACTIVE MIDAIR VOLUMETRIC HOLOGRAPHIC DISPLAY WITH RETRO-REFLECTIVE AERIAL PROJECTION, PRISM MULTI-SPHERE ARRAY, AND PINPOINT LASER FILLER (FIG. 9 - FIG. 10 AND FIG. 22)")

fig22 = """
[0024b] **FIG. 22 (Sheet 22/22)** is a system schematic of Part V-B showing the enclosed Class 1 optical containment chamber (515) with beam dump, interlocked service panels, IR-blocking / visible-passing viewing window, and microsecond hardware safety shutter around the internal acoustic/diamagnetic trap grid (504), multi-angle mini projectors (506), and sealed pinpoint laser filler (508); the baffled / multi-frequency parallel acoustic trap zone array (516) with 40 kHz, 80 kHz, and 120 kHz sub-arrays and acoustic isolation baffles; the closed-loop marker-capsule alignment camera and micro-prism AIRR layer (517); the external floating 3D aerial image outside the viewing window with the external 3D optical hand-and-finger tracking sensor suite (518); the acoustically decoupled external midair ultrasonic fingertip haptic array (519); and the real-time interactive touch-to-voxel control loop (520) integrated inside the potted tamper-protected holo safety and control core (514).
"""
anchor = "integrated inside the tamper-protected controller (1011).\n"
rep(anchor, anchor + fig22)

vb = open('/workspace/holo-v2-work/vb.md').read()
anchor2 = "verify laser hand-blanking and aerial image luminance (80 / 156.2 / 200.7 cd/m2 [PUBLISHED/DERIVED]), and commission owner re-key port.\n\n### PART VI"
rep(anchor2, anchor2.replace("port.\n\n### PART VI", "port.\n") + vb + "\n### PART VI")

rep("the Part V interactive midair holographic display (500-514)","the Part V interactive midair holographic display (500-520)")
rep("| Part V: Interactive Midair Holo (500-514) |","| Part V: Interactive Midair Holo (500-520) |")

rep("Every reference numeral below (92 unique numerals across non-overlapping blocks 100-1024) appears in the specification text above and is illustrated with the identical numeral on its designated drawing sheet (FIG. 1 through FIG. 21).",
    "Every reference numeral below (98 unique numerals across non-overlapping blocks 100-1024) appears in the specification text above and is illustrated with the identical numeral on its designated drawing sheet (FIG. 1 through FIG. 22).")
rows = open('/workspace/holo-v2-work/bop.md').read()
anchor3 = "| 600 | Golden-Ratio / Fibonacci / Chaos Shaped Acoustic Wall Panel"
rep(anchor3, rows + anchor3)
open(P,'w').write(s)
print("edited")
