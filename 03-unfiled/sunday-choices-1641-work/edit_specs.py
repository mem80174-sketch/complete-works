import re
from pathlib import Path
B=Path('/workspace/legal/unfiled-sealed-nonsecret-2026-12-20')
def edit(d, fn):
    p=B/d/f'01-{d}-SPECIFICATION.md'
    t=p.read_text(encoding='utf-8')
    t2=fn(t)
    assert t2!=t
    p.write_text(t2,encoding='utf-8')
def ins_after_line(t, anchor, add):
    i=t.index(anchor); j=t.index('\n',i)
    return t[:j+1]+add+t[j+1:]
def ins_before(t, anchor, add):
    i=t.index(anchor)
    return t[:i]+add+t[i:]

TIER_SENT = (" Per the Sunday choice of Dec 20, 2026, Tier C (commercial), Tier M (middle / military), and Tier P (prime / top-end best) are kept equal for now, and a lead tier will be picked later. "
 "Each of the three tiers holds multiple options within it wherever options exist, and every option inside each tier stays selectable.")

# ---------------- UNF-001 ----------------
def unf1(t):
    t=ins_after_line(t,"- FIG. 14 is a structural and functional diagram of Selectable Tier C / M / P And Per-Part Option Architecture (Parts 1 To 13).",
      "\n- FIG. 15 is a structural and functional diagram of the optional rocket feed valve diagnostics with ultrasonic differential-pressure flow transducers and a pre-ignition seating-drift comparator added to Part 1.\n"
      "- FIG. 16 is a structural and functional diagram of the optional re-entry return capsule recovery kit with a dual-band emergency recovery beacon and a passive corner reflector added to Part 3.\n"
      "- FIG. 17 is a structural and functional diagram of the optional trapped-ion getter regeneration with resistive reactivation heaters and a programmable reactivation schedule controller added to Part 4 and Part 12.\n")
    # Part 1
    t=ins_after_line(t,"Build chain runs from Stage 0 (commercial electric pump and check valves) to Stage 3 (integrated spacecraft propulsion bus).",
      "[0039] Optional rocket feed valve diagnostics (FIG. 15). Ultrasonic differential-pressure flow transducers (122) are mounted across the isolating dual check-valve block (106), spanning the outlet of the high-power electric pump loop (102) and the outlet of the independent pressure-fed or gas-generator fallback loop (104). Each transducer pair measures the differential pressure and the ultrasonic flow signature across its check valve while the valve is seated and unpowered before ignition. A pre-ignition seating-drift comparator (124) compares each measured signature with a stored seated-valve baseline and flags seating drift, such as a slowly leaking or incompletely seated check valve, before the ignition command is released. The diagnostics run as a pre-ignition health check only and do not alter the fail-independent decoupling of the two feed loops. The diagnostics are selectable in every tier, with multiple transducer and baseline options inside each tier where available: Tier C (commercial) uses commercial clamp-on or inline ultrasonic transducers with a fixed baseline; Tier M (middle / military) uses hardened inline transducers with a baseline updated after each ground test; and Tier P (prime / top-end best) uses redundant transducer pairs on both valves with trend logging across flights.\n")
    t=ins_after_line(t,"- 120: Rechargeable High-Rate Pump Battery\n",
      "- 122: Ultrasonic Differential-Pressure Flow Transducers Across Isolating Check Valves\n- 124: Pre-Ignition Valve Seating-Drift Comparator\n")
    t=t.replace("then deploy the solar arms (114) and run functional, leak, thermal, and safety-interlock acceptance tests of both feed loops.\n",
      "then deploy the solar arms (114) and run functional, leak, thermal, and safety-interlock acceptance tests of both feed loops.\n"
      "12. Where the optional valve diagnostics are selected, mount the ultrasonic differential-pressure flow transducers (122) across each check valve of the isolating dual check-valve block (106), one pair on the electric pump loop (102) side and one pair on the fallback loop (104) side.\n"
      "13. Connect the transducers (122) to the pre-ignition seating-drift comparator (124), record the seated-valve baseline for each check valve, and verify that an intentionally loosened valve seat is flagged before the ignition command is released.\n",1)
    # Part 3
    t=ins_after_line(t,"Selectable modes include Mode C (ground-assembled fixed truss), Mode M (hybrid ground-prefab plus orbital latch), and Mode P (autonomous multi-spider on-orbit completion and recoverable return).",
      "[0040] Optional re-entry return beacon (FIG. 16). The hitch-a-ride parachute return capsule formed by the thermal shield and parachute return pack (306) carries a dual-band emergency recovery beacon (310) and a passive corner reflector (312) for ocean recovery. After splashdown the beacon (310) transmits on two separated frequency bands so that recovery ships, aircraft, or satellites can locate the capsule even if one band is blocked by sea state or interference. The passive corner reflector (312) returns radar energy from search radars without drawing capsule power, so the capsule remains locatable if the beacon battery is depleted. Both items are selectable in every tier, with multiple options inside each tier where available: Tier C (commercial) uses a commercial dual-band beacon and a folding corner reflector; Tier M (middle / military) uses a hardened beacon with a flotation-activated switch and a fixed corner reflector; and Tier P (prime / top-end best) uses a beacon with stored position reporting on both bands together with a multi-face corner reflector array.\n")
    t=ins_after_line(t,"- 308: Ground & On-Orbit Modular Docking Node\n",
      "- 310: Dual-Band Emergency Recovery Beacon on Return Capsule\n- 312: Passive Corner Reflector on Return Capsule\n")
    t=t.replace("5. Install the ground and on-orbit modular docking node (308) on the sections and spider chassis, then test identical latching for ground assembly and orbital assembly and run release, re-entry, and touchdown acceptance tests.\n",
      "5. Install the ground and on-orbit modular docking node (308) on the sections and spider chassis, then test identical latching for ground assembly and orbital assembly and run release, re-entry, and touchdown acceptance tests.\n"
      "6. Where the optional return beacon is selected, mount the dual-band emergency recovery beacon (310) on the return capsule beside the thermal shield and parachute return pack (306), clear of the parachute deployment path, and test transmission on both bands.\n"
      "7. Mount the passive corner reflector (312) on an outer face of the return capsule that stays above the waterline after splashdown, then run flotation, beacon-activation, and radar-return acceptance tests.\n",1)
    # Part 4
    t=ins_after_line(t,"and chemical-vapor-deposition (CVD) trap surfaces (442) grown from the material classes.",
      "[0041] Optional trapped-ion getter regeneration (FIG. 17). The textured getter and chamber wall system (428) carries resistive reactivation heaters (444) bonded to the textured getter walls. A programmable low-power reactivation schedule controller (446) drives the heaters (444) at low power on a stored schedule that is synchronized with scheduled trap maintenance cycles, so the getter walls are reactivated between operating runs rather than during qubit operations. A trap maintenance cycle synchronization link (448) passes the maintenance-cycle timing between the controller (446) and the hybrid classical CPU-plus-qubit core (410). The same heaters, controller, and synchronization link serve the zoned getter wall texture (1230) of the standalone qubit device of Part 12. The regeneration option is selectable in every tier, with multiple schedule options inside each tier where available: Tier C (commercial) uses a fixed periodic schedule; Tier M (middle / military) uses a schedule adjusted from pressure readings taken at each maintenance cycle; and Tier P (prime / top-end best) uses zone-by-zone schedules matched to the smooth and rough getter wall zones.\n")
    t=ins_after_line(t,"- 442: CVD-grown trap electrode and wall surfaces from inventor material classes\n",
      "- 444: Resistive reactivation heaters on textured getter walls\n- 446: Programmable low-power getter reactivation schedule controller\n- 448: Trap maintenance cycle synchronization link\n")
    t=t.replace("6. Connect the self-feed energy recovery loop (440) to the host system reuse/healing and waste-heat buses, evacuate and bake the chamber, verify chemical-vapor erasure and electron-flip timing, and validate hybrid CPU-qubit dispatch.\n",
      "6. Connect the self-feed energy recovery loop (440) to the host system reuse/healing and waste-heat buses, evacuate and bake the chamber, verify chemical-vapor erasure and electron-flip timing, and validate hybrid CPU-qubit dispatch.\n"
      "7. Where the optional getter regeneration is selected, bond the resistive reactivation heaters (444) to the textured getter walls of the textured getter and chamber wall system (428) before closing the chamber.\n"
      "8. Connect the heaters (444) to the programmable low-power reactivation schedule controller (446), connect the trap maintenance cycle synchronization link (448) between the controller (446) and the hybrid classical CPU-plus-qubit core (410), load the reactivation schedule, and verify that reactivation runs only during scheduled trap maintenance cycles.\n",1)
    # Part 12 assembly note
    t=t.replace("activate the zoned getter wall under vacuum bakeout, and verify base pressure and thermal heat-leak limits.\n",
      "activate the zoned getter wall under vacuum bakeout, and verify base pressure and thermal heat-leak limits.\n"
      "7. Where the optional getter regeneration of Part 4 (FIG. 17) is selected, bond the resistive reactivation heaters (444) to the zoned getter wall texture (1230), connect them to the programmable low-power reactivation schedule controller (446) and the trap maintenance cycle synchronization link (448), and verify scheduled low-power reactivation of the smooth and rough getter zones.\n",1)
    # figure parts lists
    add=("\n### 14.1 Optional Rocket Feed Valve Diagnostics (FIG. 15)\n"
      "Referring to FIG. 15, the ultrasonic differential-pressure flow transducers (122) straddle the check valves of the isolating dual check-valve block (106) on the electric pump loop (102) side and the fallback loop (104) side, and report to the pre-ignition seating-drift comparator (124).\n"
      "- 122: Ultrasonic Differential-Pressure Flow Transducers Across Isolating Check Valves\n- 124: Pre-Ignition Valve Seating-Drift Comparator\n"
      "\n### 14.2 Optional Re-Entry Return Beacon (FIG. 16)\n"
      "Referring to FIG. 16, the return capsule with the thermal shield and parachute return pack (306) carries the dual-band emergency recovery beacon (310) and the passive corner reflector (312) on a face that remains above the waterline after splashdown.\n"
      "- 310: Dual-Band Emergency Recovery Beacon on Return Capsule\n- 312: Passive Corner Reflector on Return Capsule\n"
      "\n### 14.3 Optional Trapped-Ion Getter Regeneration (FIG. 17)\n"
      "Referring to FIG. 17, the resistive reactivation heaters (444) sit on the textured getter and chamber wall system (428) and on the zoned getter wall texture (1230), and are driven by the programmable low-power reactivation schedule controller (446), which is synchronized with scheduled trap maintenance cycles through the trap maintenance cycle synchronization link (448).\n"
      "- 444: Resistive reactivation heaters on textured getter walls\n- 446: Programmable low-power getter reactivation schedule controller\n- 448: Trap maintenance cycle synchronization link\n")
    t=ins_before(t,"\n## ABSTRACT", add.rstrip('\n')+"\n\n")
    # tiers
    old="every part below may be built in Tier C (commercial, floor; ordinary parts at today's market level), Tier M (middle; the Tier C parts upgraded with the filed materials, cooling, and control), or Tier P (best; the best filed parts with the higher combinations selected by the combination tests)."
    assert old in t
    t=t.replace(old,"every part below may be built in Tier C (commercial, floor; ordinary parts at today's market level), Tier M (middle / military; the Tier C parts upgraded with the filed materials, cooling, and control), or Tier P (prime / top-end best; the best filed parts with the higher combinations selected by the combination tests)."+TIER_SENT,1)
    return t
edit('MYSTERIUM-UNF-001',unf1)

# ---------------- UNF-002 ----------------
def unf2(t):
    t=ins_after_line(t,"- FIG. 7 is a structural and functional diagram of Selectable Tier C / M / P And Per-Part Option Architecture (Parts 1 To 6).",
      "\n- FIG. 8 is a sectional diagram of the optional heat-spreading seed stress relief with a compliant micro-pillar thermal interface layer beneath the high-conductivity seed added to Part 3.\n"
      "- FIG. 9 is a structural diagram of the optional vault bridge optical interlock with a passive mechanical cam-driven shutter pin added to Part 4.\n")
    t=ins_after_line(t,"Standard commercial chemical-vapor-transport or high-conductivity substrates work in Stage 0; proprietary in-house growth recipes are omitted.",
      "[0021] Optional heat-spreading seed stress relief (FIG. 8). A compliant micro-pillar thermal interface layer (1310) is placed beneath the last-placed high-conductivity spreading seed (1302), between the seed (1302) and the peak-flux thermal hotspot interface (1300). The layer (1310) comprises an array of compliant micro-pillars (1312) that bend laterally to absorb thermal-expansion mismatch between the seed (1302) and the hotspot interface (1300) during rapid thermal cycling, while still conducting heat from the hotspot interface into the seed. The stress relief is selectable in every tier, with multiple pillar options inside each tier where available: Tier C (commercial) uses commercial compliant thermal pads or polymer micro-pillars; Tier M (middle / military) uses metal-coated micro-pillars with higher through-thickness conductance; and Tier P (prime / top-end best) uses high-conductivity micro-pillars with graded compliance across the seed footprint.\n")
    t=ins_after_line(t,"- 1308: Cold-Side Heat Rejection Manifold\n",
      "- 1310: Compliant Micro-Pillar Thermal Interface Layer Beneath Seed\n- 1312: Compliant Micro-Pillars Absorbing Thermal-Expansion Mismatch\n")
    t=t.replace("4. Place the high-conductivity spreading seed (1302) last, directly at the hottest spot of the hotspot interface (1300), with its lateral span proportioned to the fin-length matched spreading array (1304).\n",
      "4. Where the optional seed stress relief is selected, place the compliant micro-pillar thermal interface layer (1310) at the hottest spot of the hotspot interface (1300) so that its compliant micro-pillars (1312) contact the interface.\n"
      "5. Place the high-conductivity spreading seed (1302) last, directly at the hottest spot of the hotspot interface (1300) and, where selected, on top of the compliant micro-pillar thermal interface layer (1310), with its lateral span proportioned to the fin-length matched spreading array (1304).\n",1)
    t=t.replace("5. Connect the cold-side heat rejection manifold (1308)","6. Connect the cold-side heat rejection manifold (1308)",1)
    t=t.replace("and run thermal-resistance, temperature-uniformity, and converter output acceptance tests.\n",
      "and run thermal-resistance, temperature-uniformity, and converter output acceptance tests, including rapid thermal cycling to confirm that the micro-pillar layer (1310) absorbs thermal-expansion mismatch where selected.\n",1)
    t=ins_after_line(t,"Hardware mutual-exclusion power cutout (1408) guarantees at most one port can open or receive power at any instant.",
      "[0022] Optional vault bridge optical interlock (FIG. 9). A passive mechanical cam-driven shutter pin (1410) is driven by a shutter interlock cam (1412) coupled to the 90-degree standby rotating turret or non-rotating quick-connect shuttle (1404). As the turret or shuttle moves toward either port, the cam (1412) drives the pin (1410) into the path of the opposite shutter, physically blocking both the ingress port shutter A (1400) and the vault port shutter B (1402) from opening at the same time. Because the pin is moved only by the cam, the block remains effective even under complete control-electronics loss, and it backs up the hardware mutual-exclusion power cutout (1408). The interlock is selectable in every tier, with multiple cam and pin options inside each tier where available: Tier C (commercial) uses a machined cam and a spring-returned pin; Tier M (middle / military) uses a hardened cam and pin with a manual inspection window; and Tier P (prime / top-end best) uses dual opposed cam-driven pins, one for each shutter.\n")
    t=ins_after_line(t,"- 1408: Hardware Mutual-Exclusion Power Cutout\n",
      "- 1410: Passive Mechanical Cam-Driven Shutter Pin\n- 1412: Shutter Interlock Cam Coupled to Turret or Shuttle\n")
    t=t.replace("5. Wire the hardware mutual-exclusion power cutout (1408) to both shutters and the turret or shuttle, and verify that at most one port can open or receive power at any instant.\n",
      "5. Wire the hardware mutual-exclusion power cutout (1408) to both shutters and the turret or shuttle, and verify that at most one port can open or receive power at any instant.\n"
      "6. Where the optional optical interlock is selected, mount the shutter interlock cam (1412) on the turret or shuttle (1404) and fit the passive mechanical cam-driven shutter pin (1410) so that the cam drives the pin into the path of the opposite shutter as either port is approached.\n"
      "7. With control electronics fully disconnected, move the turret or shuttle by the manual quick-crank and verify that the pin (1410) physically blocks shutters A and B (1400, 1402) from opening at the same time.\n",1)
    add=("\n### Optional Add-On Figure Parts Lists\n"
      "### 7.1 Optional Heat-Spreading Seed Stress Relief (FIG. 8)\n"
      "Referring to FIG. 8, the compliant micro-pillar thermal interface layer (1310) lies between the peak-flux thermal hotspot interface (1300) and the last-placed high-conductivity spreading seed (1302), and its compliant micro-pillars (1312) absorb thermal-expansion mismatch during rapid thermal cycling.\n"
      "- 1310: Compliant Micro-Pillar Thermal Interface Layer Beneath Seed\n- 1312: Compliant Micro-Pillars Absorbing Thermal-Expansion Mismatch\n"
      "\n### 7.2 Optional Vault Bridge Optical Interlock (FIG. 9)\n"
      "Referring to FIG. 9, the shutter interlock cam (1412) on the turret or shuttle (1404) drives the passive mechanical cam-driven shutter pin (1410), which physically blocks the ingress port shutter A (1400) and the vault port shutter B (1402) from opening at the same time.\n"
      "- 1410: Passive Mechanical Cam-Driven Shutter Pin\n- 1412: Shutter Interlock Cam Coupled to Turret or Shuttle\n")
    t=ins_before(t,"\n## ABSTRACT", add.rstrip('\n')+"\n\n")
    old="every part below may be built in Tier C (commercial, floor), Tier M (middle), or Tier P (best), and every lesser tier and earlier version stays a selectable option."
    assert old in t
    t=t.replace(old,"every part below may be built in Tier C (commercial, floor), Tier M (middle / military), or Tier P (prime / top-end best), and every lesser tier and earlier version stays a selectable option."+TIER_SENT,1)
    return t
edit('MYSTERIUM-UNF-002',unf2)

# ---------------- MIL-001 ----------------
def mil(t):
    t=ins_after_line(t,"- FIG. 9 is a structural and functional diagram of Selectable Tier C / M / P And Per-Part Non-Weapon Option Architecture (Parts 1 To 8).",
      "\n- FIG. 10 is a sectional diagram of the optional protective body armor thermal comfort liner with a passive phase-change micro-channel comfort liner behind the graded-stiffness backing added to Part 1.\n")
    t=ins_after_line(t,"with sensing latency modeled across worst, middle, and best trigger intervals.",
      "[0025] Optional body armor thermal comfort liner (FIG. 10). A passive phase-change micro-channel comfort liner (2112) is placed behind the graded-stiffness cushion and quick-inflate blunt-trauma module (2108), on the wearer side of the armor stack. The liner (2112) contains passive phase-change micro-channels (2114) filled with a phase-change material that absorbs wearer body heat as it melts, reducing wearer heat load during extended wear, and releases the stored heat when the armor is removed and cools. The liner is passive, needs no power, and does not change the protective function of the armor stack. It is usable in military protective wear and in civilian protective and work wear. The liner is selectable in every tier, with multiple phase-change options inside each tier where available: Tier C (commercial) uses a commercial phase-change comfort fabric; Tier M (middle / military) uses sealed micro-channel panels matched to military protective wear durations; and Tier P (prime / top-end best) uses multi-temperature phase-change zones across the liner.\n")
    t=ins_after_line(t,"- 2110: Microsecond Optical/RF Pre-Impact Sensor\n",
      "- 2112: Passive Phase-Change Micro-Channel Comfort Liner\n- 2114: Passive Phase-Change Micro-Channels\n")
    t=t.replace("6. Mount the microsecond optical and radio-frequency pre-impact sensor (2110), connect it to the gel excitation circuit, and run sensing-latency, inflation, and impact-energy acceptance tests.\n",
      "6. Mount the microsecond optical and radio-frequency pre-impact sensor (2110), connect it to the gel excitation circuit, and run sensing-latency, inflation, and impact-energy acceptance tests.\n"
      "7. Where the optional thermal comfort liner is selected, fill the passive phase-change micro-channels (2114) of the passive phase-change micro-channel comfort liner (2112) with phase-change material and seal them.\n"
      "8. Attach the comfort liner (2112) behind the graded-stiffness cushion and quick-inflate blunt-trauma module (2108) on the wearer side, and run extended-wear heat-load, melt-refreeze cycling, and impact acceptance tests.\n",1)
    add=("\n### Optional Add-On Figure Parts List\n"
      "### 9.1 Optional Body Armor Thermal Comfort Liner (FIG. 10)\n"
      "Referring to FIG. 10, the passive phase-change micro-channel comfort liner (2112) lies behind the graded-stiffness cushion and quick-inflate blunt-trauma module (2108) on the wearer side, and its passive phase-change micro-channels (2114) absorb wearer heat during extended wear.\n"
      "- 2112: Passive Phase-Change Micro-Channel Comfort Liner\n- 2114: Passive Phase-Change Micro-Channels\n")
    t=ins_before(t,"\n## ABSTRACT", add.rstrip('\n')+"\n\n")
    old="every part below may be built in Tier C (commercial, floor), Tier M (middle), or Tier P (best), and every lesser tier and earlier version stays a selectable option."
    assert old in t
    t=t.replace(old,"every part below may be built in Tier C (commercial, floor), Tier M (middle / military), or Tier P (prime / top-end best), and every lesser tier and earlier version stays a selectable option."+TIER_SENT,1)
    return t
edit('MYSTERIUM-MIL-001',mil)

# ---------------- NUC ----------------
def nuc(t):
    old="the unit may be built in Tier C (commercial, floor), Tier M (middle), or Tier P (best), and every lesser tier and earlier version stays a selectable option."
    assert old in t
    t=t.replace(old,"the unit may be built in Tier C (commercial, floor), Tier M (middle / military), or Tier P (prime / top-end best), and every lesser tier and earlier version stays a selectable option."+TIER_SENT,1)
    return t
edit('MYSTERIUM-NUC-PRIVATE-001',nuc)
print('ok')
