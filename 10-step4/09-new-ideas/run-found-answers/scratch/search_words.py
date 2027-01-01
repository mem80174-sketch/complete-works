#!/usr/bin/env python3
"""Parse WORDS-MASTER.txt and search per open card. Read-only on sources."""
import re, json, os, html
from pathlib import Path
from collections import defaultdict

OUT = Path("repo-path/legal/09-new-ideas/run-found-answers-/scratch")
MASTER = Path("repo-path/legal/WORDS-MASTER.txt")

OPEN = """P07 P09 P13 P15 P16 P17 P18 P19 P20 P21 P22 P23 P24 P25 P26 P27 P28 P29 P30 P31 P32 P33 P34 P35 P36 P37 P38 P39 P40 P41 P42 P44 P45 P47 P54 P55 P56 P57 P58 P59 P60 P61 P62 P63 P64 P65 P68 P69 P71 P72 P73 P75 P76 P77 P79""".split()
ANSWERED = """P01 P02 P03 P04 P05 P06 P08 P10 P11 P12 P14 P43 P46 P48 P49 P50 P51 P52 P53 P66 P67 P70 P74 P78""".split()

# keywords: list of regex (case-insensitive). Prefer phrases. Avoid ultra-broad single words unless needed.
# Each card gets specific + synonym/typo variants.
KW = {
"P07": [
    r"dark\s+holed", r"holed\s+wall", r"black\s+(perforated|holed|holey|pitted)", r"perforated\s+(wall|panel|fin|radiator)",
    r"sheds?\s+heat", r"radiat(e|ion|or)\s+(panel|wall|fin)", r"black\s+(wall|panel|heat\s*sink)",
    r"dark\s+(wall|panel|fin)", r"holes?\s+in\s+(the\s+)?(wall|panel|fin)", r"emissiv", r"blackbody",
    r"holed", r"perforat", r"slotted\s+fin",
],
"P09": [
    r"latch\s+stack", r"latch\s+gate", r"flood,?\s*seal,?\s*(and\s+)?release", r"flood\s+gate",
    r"seal\s+(and|&)\s+release", r"release\s+gate", r"latch", r"flood.?seal", r"gate\s+stack",
    r"flood.{0,20}(seal|release|gate)", r"seal.{0,20}(flood|release|gate)",
],
"P13": [
    r"\bdot\s+(tally|ledger|count|counter|log)", r"tally", r"ledger", r"\bdots\b", r"dot\s+system",
    r"keep\s+(a\s+)?tally", r"dot\s+mark",
],
"P15": [
    r"shore[- ]transfer", r"land\s+and\s+water", r"amphib", r"shore\s+(to|from)", r"ship.to.shore",
    r"transfer\s+module", r"docking\s+(module|ramp)", r"roll.on", r"ro-ro", r"beach\s+landing",
    r"from\s+(the\s+)?(ship|boat|shore|dock)", r"onto\s+(land|shore|the\s+dock)",
],
"P16": [
    r"orbiting\s+service", r"towing\s+vehicle", r"space\s+tow", r"on[- ]orbit\s+service", r"orbital\s+service",
    r"service\s+(and\s+)?tow", r"tow(ing)?\s+(in\s+)?(orbit|space)", r"servicer", r"debris\s+tow",
],
"P17": [
    r"fuel\s*cell", r"more\s+than\s+one\s+fuel", r"multi[- ]?fuel", r"dual[- ]?fuel", r"several\s+fuels",
    r"run\s+on\s+(any|more|multiple|several|different)\s+fuel", r"any\s+fuel", r"switch\s+(the\s+)?fuel",
    r"hydrogen.{0,30}fuel\s*cell", r"flexible\s+fuel",
],
"P18": [
    r"island.{0,20}(fuel|power|kit)", r"remote\s+(fuel|power|island|kit)", r"fuel-and-power", r"off[- ]grid\s+(fuel|power|kit)",
    r"island\s+(or\s+remote|kit|power)", r"self[- ]contained\s+(fuel|power)", r"microgrid", r"remote\s+site.{0,20}(fuel|power)",
],
"P19": [
    r"which\s+fuel\s+goes", r"choos(e|ing)\s+which\s+fuel", r"fuel\s+(routing|allocation|priority|dispatch)",
    r"send\s+(the\s+)?fuel", r"fuel\s+goes\s+where", r"split\s+(the\s+)?fuel",
],
"P20": [
    r"alumin(i?um).{0,40}seawater", r"seawater.{0,40}alumin", r"aluminum.{0,20}(water|ocean|sea)", r"al[- ]air",
    r"aluminium.{0,20}(boat|seawater|ocean)", r"salt.?water.{0,20}(aluminum|power)", r"seawater\s+power",
],
"P21": [
    r"storm[- ]harden", r"coastal.{0,20}(storm|port|harden|protect)", r"port.{0,20}(storm|harden|protect)",
    r"hurricane.{0,20}(port|coast|harbor|dock)", r"storm.{0,20}(kit|barrier|wall|protect)",
    r"sea\s*wall", r"storm\s+surge.{0,20}(port|coast|harbor)",
],
"P22": [
    r"deliver(ing)?\s+sensors?", r"sensor.{0,20}(deploy|deliver|drop|package)", r"civil\s+monitoring",
    r"drop\s+(a\s+)?sensor", r"sensor\s+(network|array|buoy)", r"monitor(ing)?\s+(the\s+)?(coast|ocean|area|site)",
],
"P23": [
    r"space\s+comm", r"communications?\s+relay", r"orbital\s+relay", r"sat(ellite)?\s+relay",
    r"relay.{0,20}(in\s+)?(space|orbit)", r"comms?\s+relay", r"laser\s+comm", r"optical\s+comm",
],
"P24": [
    r"rout(e|ing)\s+(a\s+)?fleet", r"fleet\s+rout", r"dispatch.{0,15}fleet", r"vehicle\s+fleet",
    r"fleet.{0,20}(vehicle|rout|dispatch|manage)", r"convoy", r"which\s+(vehicle|truck|ship).{0,20}(goes|route)",
],
"P25": [
    r"hardened\s+shelter", r"rapid.{0,15}shelter", r"blast\s+shelter", r"emergency\s+shelter",
    r"shelter.{0,20}(rapid|harden|deploy|kit)", r"pop[- ]up\s+shelter", r"fold(ing|able)\s+shelter",
    r"bunker", r"safe\s+room",
],
"P26": [
    r"self[- ]supply(ing|ing)?\s+work", r"mobile.{0,20}(work\s+base|base|workshop)", r"self[- ]contained\s+(base|camp|work)",
    r"work\s+base", r"mobile\s+(factory|workshop|camp|base)", r"self[- ]building", r"go\s+straight\s+to\s+a\s+site",
    r"fully\s+autonomous", r"unload,?\s*unfold", r"refills?,?\s*restocks?",
],
"P27": [
    r"decontaminat", r"hazardous[- ]materials?", r"hazmat", r"haz[- ]?mat", r"chem(ical)?\s+spill",
    r"clean[- ]?up.{0,20}(toxic|hazard|chem)", r"NBC", r"CBRN",
],
"P28": [
    r"cargo\s+handling", r"recovery\s+heads?", r"cargo.{0,20}(head|arm|grab|hook)", r"handling\s+head",
    r"grabber", r"recovery.{0,15}(cargo|load|pack)", r"load[- ]handling",
],
"P29": [
    r"chemical\s+waste", r"hazardous.{0,15}waste", r"toxic\s+waste", r"waste\s+handling",
    r"chem(ical)?.{0,15}waste", r"waste.{0,15}(process|treat|handle|neutral)",
],
"P30": [
    r"drinking[- ]water", r"water\s+reserve", r"hardened.{0,15}water", r"potable", r"water\s+storage",
    r"cistern", r"water\s+cache", r"safe\s+water", r"water.{0,15}(backup|reserve|store|stockpile)",
],
"P31": [
    r"desalinat", r"desalin", r"fresh\s+water.{0,20}(from|sea|ocean|salt)", r"salt.?water.{0,20}(to\s+)?(fresh|drink)",
    r"make\s+(drinking\s+)?water", r"water\s+from\s+(the\s+)?(sea|ocean)", r"reverse\s+osmosis", r"\bRO\b.{0,10}water",
],
"P32": [
    r"utility\s+tunnel", r"dual[- ]use\s+tunnel", r"tunnels?.{0,20}(utility|power|water|cable)",
    r"underground\s+(utility|corridor|tunnel)", r"shared\s+tunnel", r"service\s+tunnel",
],
"P33": [
    r"beamed?\s+power", r"power\s+as\s+a\s+beam", r"send(ing)?\s+power.{0,20}(beam|wireless|laser|microwave)",
    r"power\s+beam", r"wireless\s+power.{0,20}(remote|site|long)", r"microwave\s+power", r"laser\s+power",
    r"energy\s+beam", r"transmit.{0,15}power",
],
"P34": [
    r"on[- ]orbit\s+rescue", r"orbit(al)?\s+rescue", r"rescue.{0,20}(in\s+)?(space|orbit)", r"space\s+rescue",
    r"save.{0,15}(astronaut|crew|spacecraft)", r"stranded.{0,15}(in\s+)?(orbit|space)",
],
"P35": [
    r"beamed?-?power\s+receiver", r"portable.{0,20}(beam|receiver|rectenna)", r"rectenna",
    r"receive(r)?.{0,20}(beamed?\s+power|power\s+beam)", r"power\s+receiver",
],
"P36": [
    r"solar[- ]electric\s+(space\s+)?tug", r"space\s+tug", r"solar.{0,20}tug", r"electric\s+tug",
    r"tug.{0,20}(solar|orbit|space)", r"SEP\b", r"solar\s+electric\s+propulsion",
],
"P37": [
    r"making\s+fuel", r"make\s+fuel", r"fuel\s+at\s+a\s+remote", r"produce\s+fuel", r"fuel\s+production",
    r"ISRU", r"in[- ]situ.{0,15}(fuel|resource)", r"make.{0,15}(hydrogen|methane|fuel).{0,20}(on|at|from)",
    r"remote\s+site.{0,20}fuel", r"fuel.{0,20}(from|using)\s+(water|air|local)",
],
"P38": [
    r"debris\s+waste", r"waste\s+processing", r"process(ing)?\s+(hazard|debris|waste|rubble)",
    r"rubble", r"debris.{0,20}(process|recycl|handle)", r"disaster\s+waste",
],
"P39": [
    r"mobile\s+kit", r"kit\s+modules?", r"driver\s+units?", r"modular\s+kit",
    r"modules?\s+and\s+driver", r"plug[- ]in\s+module", r"swap(pable)?\s+module",
],
"P40": [
    r"physically\s+fit", r"routes?\s+they.{0,15}fit", r"clearance", r"too\s+(tall|wide|big|narrow)",
    r"vehicle.{0,20}(fit|size|gauge|height|width).{0,20}(route|road|tunnel|bridge)",
    r"route.{0,20}(fit|clearance|height|width|gauge)", r"oversize", r"low\s+bridge",
],
"P41": [
    r"production\s+line", r"line\s+units?", r"restor(e|ing)\s+(line|unit|station)", r"factory\s+line",
    r"assembly\s+line", r"repair.{0,15}(the\s+)?line", r"bring.{0,15}line.{0,15}(back|up)",
],
"P42": [
    r"thermal\s+store", r"ice\s+store", r"ice\s+storage", r"steadily\s+running", r"thermal\s+storage",
    r"store\s+(heat|cold|ice|thermal)", r"ice\s+bank", r"phase[- ]change\s+stor",
    r"constant.{0,15}(load|site|plant)", r"baseload.{0,15}(store|ice|thermal)",
],
"P44": [
    r"ready\s+to\s+switch", r"when.{0,15}(riser|steam).{0,20}(ready|switch)", r"switch(over)?\s+(the\s+)?riser",
    r"cutover", r"when\s+to\s+switch", r"riser.{0,20}(done|ready|complete|switch)",
    r"changeover", r"flip.{0,15}(the\s+)?riser", r"steam.{0,15}(to|until).{0,15}(new|vapor|heat\s+pump)",
],
"P45": [
    r"radiator\s+vent", r"vent(s|ing)?.{0,20}radiator", r"steam\s+vent", r"radiator.{0,20}(air|vent|bleed)",
    r"bleed\s+(the\s+)?radiator", r"vent.{0,15}(the\s+)?(radiator|heat|air)",
],
"P47": [
    r"household\s+hot\s+water", r"domestic\s+hot\s+water", r"DHW", r"hot\s+water.{0,20}(home|house|apartment|unit|riser|steam)",
    r"tap\s+water", r"shower.{0,15}(hot|water|heat)", r"hot\s+water\s+(from|with|on)\s+(the\s+)?(riser|loop|steam|system)",
],
"P54": [
    r"household\s+hot\s+water", r"hot\s+water.{0,25}(apartment|loop|in-apartment|unit)",
    r"apartment.{0,25}hot\s+water", r"DHW", r"domestic\s+hot\s+water",
    r"hot\s+water.{0,20}(from|on|with)\s+(the\s+)?(loop|heat.?pump)",
],
"P55": [
    r"three\s+sizes", r"three\s+(apartment|unit|building)\s+sizes", r"small,?\s*medium,?\s*(and\s+)?(large|big)",
    r"C.?M.?P.{0,20}(apartment|building|size)", r"size(s)?\s+(for\s+)?(the\s+)?(apartment|building|unit|vault)",
    r"studio.{0,15}(and|,).{0,15}(large|whole)", r"whole[- ]building\s+size",
],
"P56": [
    r"shells?\s+of\s+the\s+(split|service|vehicle)", r"split[- ]body.{0,20}(shell|make|mold|print|cast)",
    r"how\s+to\s+make\s+the\s+shells", r"vehicle\s+shells?", r"hull\s+shell", r"print.{0,15}(the\s+)?(shell|body|hull)",
    r"mold.{0,15}(the\s+)?(shell|body|hull)", r"cast.{0,15}(the\s+)?shell",
],
"P57": [
    r"level\s+enough", r"knowing.{0,15}(the\s+)?vehicle\s+is\s+level", r"level(ing)?\s+(sensor|switch|the\s+vehicle)",
    r"out\s+of\s+level", r"tilt\s+(sensor|switch|alarm)", r"inclinometer", r"bubble\s+level",
    r"is\s+(the\s+)?vehicle\s+level", r"levelness", r"not\s+level",
],
"P58": [
    r"campus\s+cooling", r"cooling\s+loop", r"what\s+runs\s+in\s+(the\s+)?(pipes|loop)", r"campus.{0,15}(pipe|coolant|fluid)",
    r"pipes?.{0,20}(and\s+)?what\s+runs", r"loop.{0,15}(water|dielectric|coolant|fluid|glycol)",
    r"data\s+center.{0,20}(loop|pipe|coolant)",
],
"P59": [
    r"carries?\s+heat\s+out", r"heat\s+out\s+of\s+the\s+(computing|package|chip|memory)", r"package\s+cooling",
    r"heat\s+from\s+the\s+(die|package|memory|chip)", r"cold\s+plate", r"heat\s+spreader",
    r"what\s+carries\s+heat", r"cooling.{0,15}(the\s+)?(memory|package|die|hbm)",
],
"P60": [
    r"stack\s+(the\s+)?memory", r"memory\s+dies?", r"memory\s+tower", r"die\s+stack", r"stack(ing)?.{0,15}dies?",
    r"HBM", r"through[- ]silicon", r"TSV", r"tower\s+of\s+(dies|memory)",
],
"P61": [
    r"seat(ing)?\s+(a\s+)?memory\s+tower", r"failed\s+(one|tower|module)\s+can\s+be\s+replaced", r"replace(able)?\s+(memory|tower|module)",
    r"hot[- ]swap.{0,15}(memory|tower|module)", r"socket.{0,15}(tower|memory)", r"failed.{0,15}(memory|tower)",
    r"swap.{0,15}(a\s+)?(failed|bad|dead)\s+(one|tower|module)",
],
"P62": [
    r"steer\s+light", r"steering\s+light", r"electro[- ]?optic", r"signal\s+is\s+applied.{0,20}light",
    r"light.{0,20}(when|when\s+a)\s+signal", r"beam\s+steer", r"phase\s+(shifter|array).{0,15}light",
    r"liquid\s+crystal.{0,15}(light|beam|steer)", r"Pockels", r"waveguide.{0,15}steer",
],
"P63": [
    r"moisture", r"hermetic", r"keep(ing)?\s+(water|moisture|humid)", r"desiccant", r"seal.{0,15}(the\s+)?(case|package|housing)",
    r"package\s+case", r"waterproof.{0,15}(package|case)", r"ingress", r"IP67", r"dry.{0,15}(the\s+)?(case|package|inside)",
],
"P64": [
    r"optical\s+package", r"rest\s+of\s+how\s+the\s+optical", r"package\s+is\s+built", r"how.{0,15}(the\s+)?package.{0,15}built",
    r"build.{0,15}(the\s+)?(optical\s+)?package", r"package.{0,15}(lid|lid|seal|substrate|interposer)",
],
"P65": [
    r"order\s+for\s+making", r"assembly\s+order.{0,20}(memory|package|optical)", r"making\s+one\s+optical",
    r"process\s+order", r"build\s+order.{0,15}(package|memory|optical)", r"first.{0,15}(die|stack|lid|seal).{0,15}then",
    r"sequence.{0,15}(for\s+)?(making|building|assembling).{0,15}(package|memory)",
],
"P68": [
    r"fibre[- ]?ice", r"fiber[- ]?ice", r"ice\s+module", r"fibre.{0,15}(module|hull)", r"grouping.{0,20}(fibre|fiber|ice|hull)",
    r"hull.{0,20}(order|assembl|group)", r"pykrete", r"wood\s+fibre.{0,15}ice", r"sawdust.{0,15}ice",
],
"P69": [
    r"multi[- ]?fab", r"fab\s+park", r"building\s+order.{0,20}(fab|park|campus)", r"grouping.{0,20}(fab|park)",
    r"factory\s+park", r"order.{0,15}(to\s+)?(build|site).{0,15}(the\s+)?(fab|park|factories)",
],
"P71": [
    r"intake.{0,20}(path|store|order|group)", r"path\s+system", r"grouping.{0,20}(intake|path|store)",
    r"order.{0,20}(intake|path\s+system|the\s+store)", r"air\s+intake.{0,20}(path|order)",
],
"P72": [
    r"rack\s+frame", r"control\s+layer", r"grouping.{0,20}(rack|enclosure|control\s+layer)",
    r"order.{0,20}(rack|enclosure|control\s+layer)", r"enclosure.{0,20}(order|assembl|group)",
],
"P73": [
    r"superlink", r"five\s+later\s+filings", r"software\s+package.{0,20}(safety|cable|converter)",
    r"safety\s+system.{0,20}(cable|converter|order)", r"grouping.{0,20}(software|safety|cable|converter|superlink)",
    r"PPA-FS", r"later\s+filings",
],
"P75": [
    r"no\s+number\s+on\s+the\s+filed", r"unnumbered", r"marking\s+parts", r"parts.{0,20}(have\s+)?no\s+number",
    r"number(ing)?\s+(set|scheme|those\s+parts)", r"intake.{0,20}(number|mark|drawing)",
    r"path\s+system.{0,20}(number|mark|drawing)", r"bookkeeping", r"OK\s+with\s+a\s+numbering",
],
"P76": [
    r"no\s+number\s+on\s+the\s+filed", r"unnumbered", r"marking\s+parts", r"rack\s+regions",
    r"edge\s+store", r"number(ing)?\s+(set|scheme|those\s+parts)", r"bookkeeping",
    r"OK\s+with\s+a\s+numbering", r"enclosure.{0,20}(number|mark|drawing)",
],
"P77": [
    r"no\s+number\s+on\s+the\s+filed", r"unnumbered", r"control[- ]layer.{0,20}(number|mark|drawing)",
    r"commanded\s+parts", r"number(ing)?\s+(set|scheme|those\s+parts)", r"bookkeeping",
    r"OK\s+with\s+a\s+numbering",
],
"P79": [
    r"later\s+drawings", r"assembly[- ]sequence\s+drawing", r"what.{0,15}drawings?\s+should\s+show",
    r"drawings?\s+should\s+show", r"how\s+to\s+put\s+each\s+machine\s+together",
    r"parts\s+that\s+are\s+not\s+on\s+the\s+filed", r"assembly\s+sequence", r"exploded\s+(view|drawing)",
    r"when\s+it\s+is\s+time.{0,20}drawing", r"builder\s+see\s+on\s+a\s+drawing",
],
}

# Also a broad extra pass for typo-friendly tokens that might have been missed
BROAD = {
"P07": ["nuzzle", "nano coil", "nanocoil", "phase.change", "coil.shaped", "gel fiber"],  # prior art related only
}

def parse_master(text):
    lines = text.splitlines()
    msgs = []

    def add(mid, date, body, section, raw_header, flags=None):
        body = body.strip()
        if not body:
            return
        msgs.append({
            "id": mid or "?",
            "date": date or "",
            "body": body,
            "section": section,
            "header": raw_header[:240],
            "flags": flags or [],
        })

    # PART A: lines 1-3898
    # header: #0001 [2026-11-07 ] [pos 9]
    i = 0
    # find start of first #0001
    while i < len(lines):
        if re.match(r'^#0001 \[', lines[i]) and i < 20:
            break
        i += 1

    part_a_end = None
    for j,l in enumerate(lines):
        if l.startswith("PART B — EARLIER") or (l.startswith("PART B") and "EARLIER PARTIAL" in l):
            # include the === line before it if present
            part_a_end = j
            if j>0 and lines[j-1].startswith("===="):
                part_a_end = j-1
            break
    if part_a_end is None:
        part_a_end = 3899
    print("part_a_end line", part_a_end+1, "text", lines[part_a_end][:80] if part_a_end < len(lines) else "?")

    cur = None
    body_lines = []
    def flush():
        nonlocal cur, body_lines
        if cur:
            add(cur["id"], cur["date"], "\n".join(body_lines), cur["section"], cur["header"], cur.get("flags"))
        cur = None
        body_lines = []

    # PART A
    for j in range(0, part_a_end):
        l = lines[j]
        m = re.match(r'^#(\d{4}) \[([^\]]+)\]', l)
        if m and j < part_a_end:
            flush()
            mid = f"#{m.group(1)}"
            date = m.group(2)
            cur = {"id": mid, "date": date, "section": "PART-A", "header": l}
            body_lines = []
            continue
        if cur is not None:
            if l.startswith("====") or l.startswith("PART B"):
                flush()
                continue
            body_lines.append(l)
    flush()

    # Skip PART B numbered snippets as primary (duplicates / truncated). We'll add unique later if needed.
    # Appends after PART B last message (~L5481)
    # Find first append after '#0521'
    start_app = None
    for j,l in enumerate(lines):
        if j > part_a_end and (l.startswith("[, ") or re.match(r'^\[', l)):
            start_app = j
            break
    if start_app is None:
        for j,l in enumerate(lines):
            if j > part_a_end and re.match(r'^\[(t\d+|Nov |2026-)', l):
                # skip part B headers like #0001
                start_app = j
                # but part B also has no [t early... part B is #NNNN
                if j > 5470:
                    break
        # safer: after line with '#0521'
        for j,l in enumerate(lines):
            if l.startswith("#0521 "):
                start_app = j+1
                break

    # Parse appends: many formats. Treat a line starting with [ or tNNNN as a new message if it looks like a header.
    header_re = re.compile(
        r'^(?:'
        r'\[(t\d+[a-z]?(?:-t\d+[a-z]?)?)\s*[\|,]?\s*(.*?)\]\s*(.*)$'  # [ | date] rest OR [ Nov..] rest
        r'|\[([^|\]]+?),\s*(t\d+[a-z]?)[^\]]*\]\s*(.*)$'  # [, ] text
        r'|(t\d+[a-z]?)\s*\|\s*([^\]]+?)\]?\s*(.*)$'  #  | 2026-11-29 12:19 PT] text (missing [)
        r'|\[(W\d+ card answer[^\]]*)\]\s*(.*)$'
        r'|\[(ref-item-14[^\]]*)\]\s*(.*)$'
        r'|\[(BACKFILL NOTE[^\]]*)\]\s*(.*)$'
        r'|\[(RELAYED[^\]]*)\]\s*(.*)$'
        r'|\[(2026-\d\d-\d\d[^\]]*)\]\s*(.*)$'
        r')'
    )

    cur = None
    body_lines = []
    flags = []

    def flush2():
        nonlocal cur, body_lines, flags
        if cur:
            add(cur["id"], cur["date"], "\n".join(body_lines), cur["section"], cur["header"], flags)
        cur = None
        body_lines = []
        flags = []

    j = start_app or (part_a_end + 1)
    # skip remaining part B until we see a t-id or Nov 19 append
    while j < len(lines):
        if lines[j].startswith("#0521") or (j > 5470 and (lines[j].startswith("[Nov 19") or lines[j].startswith("[t13"))):
            if lines[j].startswith("#0521"):
                j += 1
                # skip until first [
                while j < len(lines) and not lines[j].startswith("["):
                    j += 1
            break
        j += 1

    while j < len(lines):
        l = lines[j]
        # detect headers
        is_header = False
        mid = date = rest = ""
        these_flags = []
        if l.startswith("[RELAYED"):
            these_flags.append("RELAYED-not-exact")
            is_header = True
            mtid = re.search(r'(t\d+[a-z]?)', l)
            mid = mtid.group(1) if mtid else "RELAYED"
            date = ""
            rest = l
        elif l.startswith("[ref-item-14"):
            these_flags.append("ref-item-14-mixed")
            is_header = True
            mid = "ref-item-14-note"
            date = ""
            rest = l
        elif l.startswith("[BACKFILL NOTE"):
            these_flags.append("BACKFILL-NOTE")
            is_header = True
            mid = "BACKFILL-NOTE"
            date = ""
            rest = l
        elif l.startswith("[W") and "card answer" in l.lower():
            is_header = True
            mid = re.search(r'W\d+', l).group(0) if re.search(r'W\d+', l) else "W-card"
            date = "Nov 19 2026"
            dm = re.search(r'Nov[^]]+', l)
            if dm: date = dm.group(0)
            rest = re.sub(r'^\[[^\]]+\]\s*', '', l)
        elif re.match(r'^\[t\d+', l) or re.match(r'^t\d+[a-z]? \|', l) or re.match(r'^\[(?:Nov |Dec |2026-)', l):
            is_header = True
            # extract tid
            mtid = re.search(r'(t\d+[a-z]?(?:-t\d+[a-z]?)?)', l)
            mid = mtid.group(1) if mtid else "?"
            # date
            dm = re.search(r'(20\d\d-\d\d-\d\d[^|\]]*(?:PT)?)', l)
            if not dm:
                dm = re.search(r'((?:Mon|Tue|Wed|Thu|Fri|Sat|Sun)?\s*(?:Nov|Dec|Jan)[^|\]]*PT)', l)
            if not dm:
                dm = re.search(r'(Nov[^|\],]*|Dec[^|\],]*|2026[^|\]]*)', l)
            date = dm.group(1).strip() if dm else ""
            # rest after closing bracket
            if ']' in l:
                rest = l.split(']', 1)[1].strip()
                if rest.startswith(':'):
                    rest = rest[1:].strip()
                if rest.startswith('"') and rest.endswith('"') and len(rest)>2:
                    rest = rest[1:-1]
            else:
                rest = ""
        if is_header:
            flush2()
            cur = {"id": mid, "date": date, "section": "APPEND", "header": l[:240]}
            flags = these_flags
            body_lines = [rest] if rest else []
        else:
            if cur is not None:
                body_lines.append(l)
            # else skip preamble
        j += 1
    flush2()
    return msgs

def search(msgs, kw_map):
    results = {}
    for pid, pats in kw_map.items():
        compiled = [re.compile(p, re.I) for p in pats]
        hits = []
        for m in msgs:
            body = m["body"]
            matched = []
            for c in compiled:
                if c.search(body):
                    matched.append(c.pattern)
            if matched:
                # excerpt: first match context
                excerpts = []
                for c in compiled:
                    mm = c.search(body)
                    if mm:
                        a = max(0, mm.start()-80)
                        b = min(len(body), mm.end()+120)
                        excerpts.append(body[a:b].replace("\n", " / "))
                        if len(excerpts) >= 3:
                            break
                hits.append({
                    "id": m["id"],
                    "date": m["date"],
                    "section": m["section"],
                    "flags": m["flags"],
                    "patterns": matched[:8],
                    "excerpts": excerpts[:3],
                    "body_len": len(m["body"]),
                    "header": m["header"],
                    "body": m["body"],
                })
        results[pid] = hits
    return results

def main():
    text = MASTER.read_text(encoding="utf-8", errors="replace")
    msgs = parse_master(text)
    # stats
    from collections import Counter
    sec = Counter(m["section"] for m in msgs)
    flagc = Counter(f for m in msgs for f in m["flags"])
    print(f"parsed messages: {len(msgs)} sections={dict(sec)} flags={dict(flagc)}")
    print(f"first: {msgs[0]['id']} {msgs[0]['date'][:40]}")
    print(f"last: {msgs[-1]['id']} {msgs[-1]['date'][:40]} :: {msgs[-1]['body'][:80]}")
    # check  present
    ids = [m["id"] for m in msgs]
    print("has ", "" in ids, "has ", "" in ids, "has #1279", "#1279" in ids, "has #0001", "#0001" in ids)
    # unique tids in append
    append_ids = [m["id"] for m in msgs if m["section"]=="APPEND"]
    print("append count", len(append_ids), "unique", len(set(append_ids)))

    # save parsed
    slim = [{k:m[k] for k in ("id","date","section","flags","header","body")} for m in msgs]
    p = OUT/"parsed-messages.json"
    p.write_text(json.dumps(slim, ensure_ascii=False, indent=1), encoding="utf-8")
    os.chmod(p, 0o600)
    print("wrote", p, "bytes", p.stat().st_size)

    results = search(msgs, KW)
    # write per-card hit summaries (without full huge bodies in index; keep full in per-card files)
    summary = {}
    hits_dir = OUT/"hits"
    hits_dir.mkdir(exist_ok=True)
    os.chmod(hits_dir, 0o700)
    for pid in OPEN:
        hits = results.get(pid, [])
        summary[pid] = {
            "n_hits": len(hits),
            "ids": [h["id"] for h in hits],
            "n_relayed": sum(1 for h in hits if "RELAYED-not-exact" in h["flags"] or "ref-item-14-mixed" in h["flags"]),
        }
        # write a readable hit file (cap body at 2000 chars)
        lines = [f"# Hits for {pid} ({len(hits)} messages)\n"]
        for h in hits:
            lines.append(f"\n## {h['id']} | {h['date']} | {h['section']} | flags={h['flags']}")
            lines.append(f"patterns: {h['patterns']}")
            lines.append(f"header: {h['header']}")
            body = h["body"]
            if len(body) > 2500:
                body = body[:2500] + "\n…[truncated]…"
            lines.append(body)
            lines.append("---")
        fp = hits_dir/f"{pid}.txt"
        fp.write_text("\n".join(lines), encoding="utf-8")
        os.chmod(fp, 0o600)
        print(f"{pid}: {len(hits)} hits")

    (OUT/"hits-summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    os.chmod(OUT/"hits-summary.json", 0o600)

if __name__ == "__main__":
    main()
