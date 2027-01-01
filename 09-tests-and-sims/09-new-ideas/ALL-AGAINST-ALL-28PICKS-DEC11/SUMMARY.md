# All-against-all re-run with the 28 picked chaotic-path placements (Dec 11, 2026)

Run:. Script step4/combine_28picks.py (adapted from SUPER-COMBINE-DEC10-R2/R3/step4/combine.py; R3 files read only). Hub-fair scorer STEP4-SIM-LIBRARY/step4_scorer.py, 17 tags, same adjacency. Every pair scored both ways; nothing skipped. No claim work; results feed the later claims stage.

## Size and balance vs R3

| | R3 (Dec 10) | This run (Dec 11) |
|---|---|---|
| items | 783 | 788 |
| pairs (each scored both ways) | 306153 | 310078 |
| top10_concentration | 0.11008939974457216 | 0.11269035532994924 |
| max_share | 0.13665389527458494 | 0.13451776649746192 |
| top10_concentration_old | 0.29527458492975733 | 0.32043147208121825 |
| threshold_top | 0.7298367089827041 | 0.7411188568965794 |
| top_band | 76539 | 77520 |
| low_band | 71406 | 69779 |
| skipped_for_volume | 0 | 0 |
| kinds | {"row": 473, "packet": 50, "candidate": 3, "inventory": 33, "leftover": 137, "filed": 34, "reg": 4, "chaos": 5, "grav": 4, "r2top": 40} | {"row": 473, "packet": 50, "candidate": 3, "inventory": 33, "leftover": 137, "filed": 34, "reg": 4, "chaos": 5, "grav": 4, "pick": 28, "update": 17} |

R3 also carried 40 R2TOP knobs passed through EXTRA_KNOBS; that knob file was not saved in R3, so this run has no R2TOP knobs (783 - 40 + 28 picks + 17 update sections = 788).

## Hubs (share of all top-10 lists)

R3: PKT:F7:c13 0.1367, FILED:PPA-19 0.1328, FILED:PPA-18 0.1303, FILED:PPA-17 0.1175, PKT:C:c6 0.1098, ROW#199 0.1047, PKT:C:c11 0.0971, PKT:F8:c1 0.0907

This run: PKT:F7:c13 0.1345, FILED:PPA-18 0.132, FILED:PPA-19 0.132, FILED:PPA-17 0.1168, UPD:V 0.1091, PKT:RKT 0.1028, ROW#199 0.1015, PKT:F8:c1 0.1003

## Each pick: best partners (packets, candidates, chaos families, picks, update sections)

| pick | host | TOP-band pairs | best partners (score) | best filed |
|---|---|---|---|---|
| CH1-P01 | PN-9C (JX-PPA-039) | 109 | PICK:CH1-P04 1.1878; PICK:CH4-P22 1.1878; CH1 1.1732; PICK:CH1-P03 1.1628 | FILED:PPA-5 0.7906; FILED:PPA-FS-B 0.7807 |
| CH1-P02 | #383 (JX-PPA-041) | 313 | CH1 1.2258; PICK:CH1-P03 1.1846; PICK:CH1-P11 1.0915; PKT:386:c13 1.0630 | FILED:PPA-5 1.0294; FILED:PPA-FS-D 0.9736 |
| CH1-P03 | #384 (JX-PPA-042) | 252 | CH1 1.3399; PICK:CH1-P02 1.1846; PICK:CH4-P22 1.1628; PICK:CH1-P04 1.1628 | FILED:PPA-5 0.9823; FILED:PPA-2 0.9207 |
| CH1-P04 | #386 (JX-PPA-040) | 109 | PICK:CH4-P22 1.1878; PICK:CH1-P01 1.1878; CH1 1.1732; PICK:CH1-P03 1.1628 | FILED:PPA-5 0.7906; FILED:PPA-FS-B 0.7807 |
| CH1-P05 | HY (JX-PPA-048) | 270 | CH1 1.1768; PICK:CH4-P23 1.1445; PICK:CH1-P03 1.1247; PICK:CH1-P06 1.0949 | FILED:PPA-5 0.9804; FILED:PPA-2 0.9704 |
| CH1-P06 | CX (JX-PPA-049) | 357 | PICK:CH4-P23 1.1194; PICK:CH1-P05 1.0949; PKT:CX:c8 1.0708; CH1 1.0523 | FILED:PPA-5 1.1046; FILED:PPA-2 1.0440 |
| CH1-P07 | DC (JX-PPA-050) | 191 | CH5 1.2154; PICK:CH5-P26 1.0542; PKT:046:c12 1.0252; PKT:045:c14 0.9749 | FILED:PPA-3 1.0404; FILED:PN-3 0.9424 |
| CH1-P08 | Vessel (051) | 257 | CH1 1.1793; PICK:CH1-P03 1.1271; PICK:CH1-P02 1.0426; PICK:CH1-P01 1.0234 | FILED:PPA-2 0.9724; FILED:PPA-17 0.9118 |
| CH1-P09 | F7 anatomy (054) | 152 | PKT:F7:c13 1.0373; CH3 1.0100; PICK:CH4-P21 0.9977; PKT:F7:c1 0.9952 | FILED:PN-6 0.9541; FILED:PPA-15 0.9371 |
| CH1-P10 | LightGate (JX-PPA-044) | 280 | UPD:383 1.0635; PKT:386:c13 1.0551; PICK:CH4-P25 1.0343; PICK:CH1-P02 0.9813 | FILED:PN-9B 1.0014; FILED:PPA-FS-D 0.9302 |
| CH1-P11 | Filed families (PPA-17 cooling mats, PN-3 fin fields, FS-G gel cooling) | 183 | CH1 1.4590; PICK:CH5-P28 1.2167; PICK:CH1-P03 1.1621; CH4 1.1320 | FILED:PPA-2 1.0026; FILED:PPA-5 0.9724 |
| CH1-P12 | BA seed (056) | 163 | CH1 1.0804; PICK:CH1-P03 1.0709; PICK:CH1-P02 1.0287; PKT:C:c1 1.0074 | FILED:PPA-FS-E 0.8532; FILED:PPA-5 0.8401 |
| CH2-P13 | Waste hubs (JX-PPA-045) | 222 | PICK:CH5-P28 1.1161; CH2 1.0883; PICK:CH4-P23 1.0576; CH1 1.0516 | FILED:PPA-2 1.0116; FILED:PPA-5 0.9812 |
| CH2-P14 | Work-unit waste loop (filed 64/209,179) | 159 | CH4 1.0986; PICK:CH4-P21 1.0925; PICK:CH4-P22 1.0752; PICK:CH1-P01 1.0752 | FILED:PPA-FS-B 0.9423; FILED:PPA-FS-C 0.9406 |
| CH3-P15 | DC (JX-PPA-050) vibration harvesters 10796 | 289 | PICK:CH3-P18 1.1518; PKT:C:c6 1.0967; PICK:CH3-P17 1.0711; UPD:047 1.0247 | FILED:PN-6 1.0884; FILED:PPA-4 0.9982 |
| CH3-P16 | Vessel (051) | 91 | PICK:CH3-P19 1.2175; PKT:DC:c25 1.0402; PKT:047:c8 0.9174; PKT:V:c1 0.8889 | FILED:PPA-1 0.8256; FILED:PN-6 0.8146 |
| CH3-P17 | Pipes (JX-PPA-046) | 274 | CH3 1.1530; PICK:CH4-P21 1.1389; UPD:046 1.1237; PICK:CH3-P18 1.1004 | FILED:PN-6 1.1699; FILED:PPA-4 1.0729 |
| CH3-P18 | New: inner and outer earth detectors (057 candidate) | 181 | PICK:CH3-P15 1.1518; PICK:CH3-P17 1.1004; PKT:F7:c13 1.0611; PKT:C:c6 1.0243 | FILED:PN-6 1.0604; FILED:PPA-15 0.9941 |
| CH3-P19 | Gravity movers (JX-PPA-047) | 30 | PICK:CH3-P16 1.2175; UPD:047 0.9888; CH3 0.9661; PKT:F7:c13 0.9302 | FILED:PPA-1 0.6424; FILED:PN-6 0.6338 |
| CH4-P20 | CX (JX-PPA-049) and bit paths | 44 | PICK:CH1-P03 0.9172; PICK:CH1-P04 0.8328; PICK:CH4-P22 0.8328; PICK:CH1-P01 0.8328 | FILED:PPA-FS-C 0.7172; FILED:PN-6 0.7081 |
| CH4-P21 | Pipes (JX-PPA-046) | 252 | UPD:046 1.2352; CH4 1.1749; PICK:CH3-P17 1.1389; PICK:CH2-P14 1.0925 | FILED:PPA-15 1.0887; FILED:PN-6 1.0199 |
| CH4-P22 | Antennas in the links (filed families) | 109 | PICK:CH1-P04 1.1878; PICK:CH1-P01 1.1878; CH1 1.1732; PICK:CH1-P03 1.1628 | FILED:PPA-5 0.7906; FILED:PPA-FS-B 0.7807 |
| CH4-P23 | All-in-one fluid or gel (HY) and crystal all-in-one (PN-9A host) | 268 | PICK:CH5-P26 1.1946; PICK:CH1-P05 1.1445; PICK:CH5-P28 1.1371; PICK:CH1-P06 1.1194 | FILED:PN-3 1.0627; FILED:PPA-3 1.0562 |
| CH4-P24 | Light or laser energy path (filed PPA-16 64/205,358 super cable; PN-8A 64/209,401 section 8.4 super path; master #261) | 336 | PICK:CH1-P06 0.9922; PKT:PN-9C:c4 0.9807; PKT:CX:c1 0.9745; PKT:CX:c8 0.9583 | FILED:PPA-3 1.0445; FILED:PPA-5 1.0434 |
| CH4-P25 | LightGate (JX-PPA-044); air-gap computer (held row, not touched here); parabola light post (public, cited only) | 301 | UPD:383 1.1764; PKT:386:c13 1.1205; PKT:044:c1 1.1057; PKT:CX:c8 1.0519 | FILED:PPA-FS-D 1.0496; FILED:PPA-FS-F 1.0390 |
| CH5-P26 | Pipes (JX-PPA-046) | 176 | CH5 1.2920; PICK:CH4-P23 1.1946; PKT:046:c12 1.1889; PICK:CH5-P28 1.1205 | FILED:PPA-3 0.9936; FILED:PPA-14 0.8926 |
| CH5-P27 | Making methods (public only) | 32 | PICK:CH5-P28 1.0011; CH1 0.9646; PICK:CH1-P11 0.9370; PICK:CH2-P14 0.9093 | FILED:PPA-2 0.6496; FILED:PPA-5 0.6300 |
| CH5-P28 | #384 salt liquid and HY gel | 133 | PICK:CH1-P11 1.2167; PICK:CH4-P23 1.1371; PICK:CH5-P26 1.1205; PICK:CH2-P13 1.1161 | FILED:PPA-2 0.9105; FILED:PPA-5 0.8831 |

## Each updated packet section: best partners

| update | best partners | best filed | best leftovers |
|---|---|---|---|
| 044 | UPD:383 1.0918; PKT:386:c13 1.0832; PKT:386:c1 1.0769; PICK:CH4-P25 1.0380 | FILED:PPA-5 1.0629; FILED:PN-9A 1.0414 | LEFT:PN-9C:0 0.9327; LEFT:C:102 0.8499 |
| 045 | UPD:DC 1.1289; UPD:384 1.1156; UPD:V 1.0971; PKT:CX:c1 1.0754 | FILED:PPA-4 1.1616; FILED:PN-8D 1.0921 | LEFT:V:89 1.0280; LEFT:045:50 0.9660 |
| 046 | PKT:046:c16 1.2922; PICK:CH4-P21 1.2352; PICK:CH3-P17 1.1237; PKT:046:c1 1.1116 | FILED:PPA-15 1.0464; FILED:PPA-4 0.9445 | LEFT:DC:74 1.2667; LEFT:046:57 1.0121 |
| 047 | PKT:383:c1 1.2051; PKT:F7:c13 1.0789; CH3 1.0505; PKT:C:c6 1.0252 | FILED:PN-6 0.9373; FILED:PPA-4 0.9287 | LEFT:C:100 1.0089; LEFT:047:61 0.9888 |
| 382 | PKT:046:c16 1.1060; PICK:CH4-P23 1.0583; PKT:046:c12 1.0459; PKT:046:c1 1.0421 | FILED:PPA-FS-E 1.0576; FILED:PPA-2 1.0302 | LEFT:046:58 1.0459; LEFT:C:103 0.9312 |
| 383 | PKT:386:c13 1.2650; PICK:CH4-P25 1.1764; UPD:044 1.0918; PKT:386:c1 1.0761 | FILED:PN-9B 1.1745; FILED:PPA-FS-D 1.1172 | LEFT:383:5 1.2075; LEFT:PN-9C:0 1.1969 |
| 384 | UPD:V 1.1380; UPD:045 1.1156; UPD:C 1.1139; PKT:CX:c1 1.0705 | FILED:PPA-4 1.1548; FILED:PPA-18 1.1397 | LEFT:V:89 0.9822; LEFT:045:50 0.9464 |
| 386 | UPD:046 0.9867; PKT:046:c16 0.9332; PKT:046:c1 0.9175; PKT:F7:c1 0.9136 | FILED:PPA-15 0.7885; FILED:PPA-FS-E 0.7649 | LEFT:F7:106 0.7790; LEFT:XRUN-L6:123 0.7765 |
| C | UPD:V 1.1850; UPD:384 1.1139; PKT:384:c1 1.0790; PKT:045:c1 1.0592 | FILED:PPA-17 1.1830; FILED:PPA-18 1.1444 | LEFT:C:99 0.9793; LEFT:C:102 0.9527 |
| CX | PKT:DC:c25 0.9241; PKT:HY:c1 0.9037; PKT:HY:c16 0.9022; UPD:F8 0.8802 | FILED:PPA-20B 0.8902; FILED:PPA-4 0.8773 | LEFT:045:50 0.8756; LEFT:V:89 0.8173 |
| DC | UPD:045 1.1289; PICK:CH3-P17 1.0566; UPD:V 1.0441; PKT:384:c1 1.0342 | FILED:PPA-4 1.1055; FILED:PPA-5 1.0454 | LEFT:V:89 0.9012; LEFT:XRUN-U4:132 0.9000 |
| F7 | PKT:046:c16 0.9706; PKT:HY:c1 0.9243; UPD:V 0.9040; PKT:DC:c1 0.8907 | FILED:PPA-5 0.9051; FILED:PPA-2 0.8908 | LEFT:DC:74 0.9226; LEFT:046:58 0.8496 |
| F8 | PKT:F8:c1 1.0578; PKT:F8:c11 1.0578; PKT:046:c1 0.9195; PKT:HY:c1 0.9185 | FILED:PPA-20B 0.9459; FILED:PPA-20C 0.9403 | LEFT:F7:106 0.8198; LEFT:C:100 0.8052 |
| HY | PKT:F7:c13 1.3119; PKT:F8:c1 0.9401; PKT:F8:c11 0.9401; PKT:F7:c1 0.9153 | FILED:PN-6 0.6704; FILED:PPA-15 0.6584 | LEFT:F8:113 1.2718; LEFT:F7:109 1.2718 |
| PN-9C | UPD:V 1.0776; UPD:384 1.0705; UPD:C 1.0479; UPD:045 1.0386 | FILED:PPA-4 1.1002; FILED:PN-6 1.0687 | LEFT:047:65 0.9122; LEFT:V:89 0.9111 |
| T | PICK:CH3-P18 0.9725; PKT:V:c15 0.8979; PKT:V:c30 0.8379; PKT:F7:c13 0.8371 | FILED:PN-6 0.9126; FILED:PPA-15 0.8963 | LEFT:047:60 0.8796; LEFT:F7:106 0.7969 |
| V | UPD:C 1.1850; PKT:384:c1 1.1410; UPD:384 1.1380; PKT:V:c20 1.1339 | FILED:PPA-17 1.2787; FILED:PN-7 1.2630 | LEFT:V:87 0.9800; LEFT:C:99 0.9634 |

## Pick-to-host check (does each pick land near the packet it was placed in?)

| pick | host packet | best host-claim score | rank of host among all partners | verdict |
|---|---|---|---|---|
| CH1-P01 | PN-9C | 0.7652 | 98 of 787 | fair fit |
| CH1-P02 | 383 | 1.0119 | 33 of 787 | fair fit |
| CH1-P03 | 384 | 0.9697 | 47 of 787 | fair fit |
| CH1-P04 | 386 | 0.8731 | 47 of 787 | fair fit |
| CH1-P05 | HY | 0.8766 | 105 of 787 | weak tag fit: leftover to watch |
| CH1-P06 | CX | 1.0708 | 12 of 787 | strong fit |
| CH1-P07 | DC | 0.9405 | 37 of 787 | fair fit |
| CH1-P08 | V | 0.9355 | 52 of 787 | fair fit |
| CH1-P09 | F7 | 1.0373 | 8 of 787 | strong fit |
| CH1-P10 | 044 | 0.9088 | 65 of 787 | fair fit |
| CH1-P11 | Filed families (PPA-17 cooling mats, PN-3 fin fields, FS-G gel cooling) | n/a | n/a | host not a built packet (filed family, candidate or method) |
| CH1-P12 | BA seed (056) | n/a | n/a | host not a built packet (filed family, candidate or method) |
| CH2-P13 | 045 | 1.0452 | 13 of 787 | strong fit |
| CH2-P14 | Work-unit waste loop (filed 64/209,179) | n/a | n/a | host not a built packet (filed family, candidate or method) |
| CH3-P15 | DC | 0.8795 | 122 of 787 | weak tag fit: leftover to watch |
| CH3-P16 | V | 0.8889 | 35 of 787 | fair fit |
| CH3-P17 | 046 | 1.1237 | 11 of 787 | strong fit |
| CH3-P18 | New: inner and outer earth detectors (057 candidate) | n/a | n/a | host not a built packet (filed family, candidate or method) |
| CH3-P19 | 047 | 0.9888 | 9 of 787 | strong fit |
| CH4-P20 | CX | 0.4696 | 385 of 787 | weak tag fit: leftover to watch |
| CH4-P21 | 046 | 1.2352 | 3 of 787 | strong fit |
| CH4-P22 | Antennas in the links (filed families) | n/a | n/a | host not a built packet (filed family, candidate or method) |
| CH4-P23 | All-in-one fluid or gel (HY) and crystal all-in-one (PN-9A host) | n/a | n/a | host not a built packet (filed family, candidate or method) |
| CH4-P24 | Light or laser energy path (filed PPA-16 64/205,358 super cable; PN-8A 64/209,401 section 8.4 super path; master #261) | n/a | n/a | host not a built packet (filed family, candidate or method) |
| CH4-P25 | 044 | 1.1057 | 8 of 787 | strong fit |
| CH5-P26 | 046 | 1.1889 | 10 of 787 | strong fit |
| CH5-P27 | Making methods (public only) | n/a | n/a | host not a built packet (filed family, candidate or method) |
| CH5-P28 | 384 | 0.8677 | 62 of 787 | fair fit |

## Top new cross pairs (TOP band, a pick or update section with anything outside its own host)

| a | b | score | shared tags |
|---|---|---|---|
| ROW#15 | PICK:CH3-P16 | 1.7387 | motion+civil |
| ROW#420 | PICK:CH1-P11 | 1.459 | cool+gel+mix |
| CH1 | PICK:CH1-P11 | 1.459 | cool+gel+mix |
| ROW#437 | PICK:CH5-P28 | 1.4444 | gel+mix+water |
| ROW#435 | PICK:CH5-P26 | 1.3583 | wall+mix+water |
| ROW#436 | PICK:CH5-P26 | 1.3583 | wall+mix+water |
| LEFT:044:43 | PICK:CH1-P11 | 1.3536 | gel+mix |
| ROW#420 | PICK:CH1-P03 | 1.3399 | cool+shape+mix |
| CH1 | PICK:CH1-P03 | 1.3399 | cool+shape+mix |
| ROW#426 | PICK:CH3-P17 | 1.3293 | magnet+sense+shape+power+water+motion |
| ROW#87 | UPD:383 | 1.3123 | light+store+compute |
| PKT:F7:c13 | UPD:HY | 1.3119 | sense |
| INVY:33 | PICK:CH5-P26 | 1.3054 | wall+mix+water |
| ROW#247 | UPD:383 | 1.2923 | light+gate+store+shape+compute |
| PKT:046:c16 | UPD:046 | 1.2922 | magnet+sense+wall+water |
| CH5 | PICK:CH5-P26 | 1.292 | wall+mix+water |
| ROW#1 | PICK:CH3-P16 | 1.2861 | civil |
| ROW#449 | PICK:CH3-P16 | 1.2861 | civil |
| LEFT:T:92 | PICK:CH3-P16 | 1.2861 | civil |
| INVY:33 | PICK:CH4-P23 | 1.2845 | wall+material+mix+water |
| ROW#242 | PICK:CH4-P23 | 1.2828 | gel+wall+shape+material+mix+water |
| ROW#412 | PICK:CH1-P03 | 1.2806 | cool+shape+mix |
| ROW#421 | PICK:CH1-P03 | 1.2806 | cool+shape+mix |
| FILED:PPA-17 | UPD:V | 1.2787 | gate+store+cool+gel+magnet+control+sense+wall+shape+material+power+mix+water+compute+motion+civil |
| ROW#300 | UPD:046 | 1.2752 | magnet+sense+wall+shape+water |

## Leftovers to watch (kept with exact gaps, not dropped)

- CH1-P05 on HY (JX-PPA-048): best host score 0.8766, host rank 105; the tag model sees little overlap, recheck with a real sim of that placement.
- CH3-P15 on DC (JX-PPA-050) vibration harvesters 10796: best host score 0.8795, host rank 122; the tag model sees little overlap, recheck with a real sim of that placement.
- CH4-P20 on CX (JX-PPA-049) and bit paths: best host score 0.4696, host rank 385; the tag model sees little overlap, recheck with a real sim of that placement.
- R2TOP knobs missing from this run (R3 had 40); if the knob file is rebuilt, rerun with EXTRA_KNOBS for a like-for-like count.
- F7 and F8 numeral lists are not in the "- NNNNN" bullet form the numeral parser reads, so the collision check covers them only through the renumber report (packet-B2-runs/dec11-sync/RENUMBER-REPORT.json, 0 collisions).
- Leftover rechecks: {"rechecked against all new sims: no new d": 116, "rechecked: plain trapping allowed (": 3, "rechecked: X7 capacitor share 0.5 / 0.8 ": 3, "rechecked: no new data": 3, "rechecked: no new data; gap unchanged": 4, "now run: CH1 / CH4 / CH5 (sims), breakev": 3, "rechecked: no parameter link found in ne": 1, "rechecked: X5 gap 418.48 / 262.92 K from": 1, "partly closed: CH3 ties the catcher to t": 1, "partly closed: CH2 mixing and held-porti": 1, "CLOSED: baleen confirmed ": 1}

## Checks in this run

- Numeral collisions between packets: 0 (none).
- Old placeholder dockets still in files: only the history lines of the Dec 11 sync notes in README.md and FILING-CARD.md of V, T, C, F7, F8 ("JX-PPA-B2x to JX-PPA-05x"); none in any specification or drawing.
- Master rows and sealed items appear here only as IDs or counts.
