
# VAULT PHYSICAL BRIDGE: ROTATING TURRET vs NON-ROTATING QUICK-CONNECT (ref-item)

PRIVATE - TRADE SECRET - DO NOT SHARE.. Prompt, Dec 11, 2026.
Every number is tagged [PUBLISHED], [MODELED], [DERIVED] or [ASSUMED]. Full-precision values are printed; nothing is rounded. Every [MODELED] figure is a paper result that needs bench testing. No claim text is written here.
Baseline posture: platform risen, facing perpendicular (90 deg) to both the ingress port and the vault port, both shutters closed, both links unpowered. Never more than one port open or powered at a time.

## 1. Rise platform: motor and manual quick-crank

| Mass case | Screw | Load N | Lead angle rad | Friction angle rad | Self-locks | Efficiency | Screw torque N*m | Collar torque N*m | Crank torque N*m | Hand force N | vs assumed limit | Handle turns | Rev/s | Seconds up |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A turret | fine_4mm_lead_selflocking | `215.7463` [DERIVED] | `0.1266425375883779` [DERIVED] | `0.14888994760949725` [DERIVED] | True | `0.4503478478921916` [MODELED] | `0.3049828283581087` [MODELED] | `0.025889556` [MODELED] | `0.3308723843581087` [MODELED] | `2.757269869650906` [MODELED] | below | `62.5` [DERIVED] | `1.0` [ASSUMED] | `62.5` [MODELED] |
| A turret | quick_16mm_lead_4start | `215.7463` [DERIVED] | `0.4013735019791403` [DERIVED] | `0.14888994760949725` [DERIVED] | False | `0.6918263926008696` [MODELED] | `0.7941203854845551` [MODELED] | `0.025889556` [MODELED] | `0.8200099414845551` [MODELED] | `6.833416179037959` [MODELED] | below | `15.625` [DERIVED] | `1.5` [ASSUMED] | `10.416666666666666` [MODELED] |
| B slide | fine_4mm_lead_selflocking | `137.29309999999998` [DERIVED] | `0.1266425375883779` [DERIVED] | `0.14888994760949725` [DERIVED] | True | `0.4503478478921916` [MODELED] | `0.1940799816824328` [MODELED] | `0.016475172` [MODELED] | `0.2105551536824328` [MODELED] | `1.7546262806869402` [MODELED] | below | `62.5` [DERIVED] | `1.0` [ASSUMED] | `62.5` [MODELED] |
| B slide | quick_16mm_lead_4start | `137.29309999999998` [DERIVED] | `0.4013735019791403` [DERIVED] | `0.14888994760949725` [DERIVED] | False | `0.6918263926008696` [MODELED] | `0.5053493362174442` [MODELED] | `0.016475172` [MODELED] | `0.5218245082174442` [MODELED] | `4.348537568478702` [MODELED] | below | `15.625` [DERIVED] | `1.5` [ASSUMED] | `10.416666666666666` [MODELED] |

Inputs: stroke `0.25` [ASSUMED] m, masses `22.0` [ASSUMED] kg (A) and `14.0` [ASSUMED] kg (B), thread friction `0.15` [ASSUMED], collar friction `0.02` [ASSUMED] at radius `0.006` [ASSUMED] m, handle radius `0.12` [ASSUMED] m, hand-force limit `60.0` [ASSUMED] N, g `9.80665` [PUBLISHED] m/s^2.
Reading: the 4 mm lead thread holds the platform by itself when the crank is released (self-locks); the 16 mm quick lead does not self-lock, so the quick-crank option needs a ratchet or brake pawl to hold height. That is an honest tradeoff: faster rise versus an extra holding part.
Motor rise: `0.02` [ASSUMED] m/s gives `12.5` [DERIVED] s per rise. Shaft power on the 4 mm screw: A `9.581318130408711` [MODELED] W, B `6.097202446623725` [MODELED] W (before motor and gear losses).

### 1b. Turning effort (Mode A rotation, Mode B coupler cam)

| Quantity | Value |
|---|---|
| Turret inertia kg*m^2 | `0.06000000000000001` [DERIVED] |
| Seconds per 90 deg move, motor, trapezoid | `3.5235987755982987` [MODELED] |
| Motor torque for accel N*m | `0.11000000000000001` [MODELED] |
| Manual worm ratio and efficiency | `30.0` [ASSUMED] and `0.4` [ASSUMED] |
| Manual handle torque N*m | `0.0051666666666666675` [MODELED] |
| Manual hand force N at 0.12 m handle | `0.04305555555555556` [MODELED] |
| Manual handle turns per 90 deg | `7.5` [DERIVED] |
| Manual seconds per 90 deg at 1.5 rev/s | `5.0` [MODELED] |
| Detent lock pin seconds per move | `0.5` [ASSUMED] |

Mode B coupler cam lever: insertion force `20.0` [ASSUMED] N plus spring `10.0` [ASSUMED] N over `0.012` [ASSUMED] m stroke, lever travel `0.12` [ASSUMED] m, cam efficiency `0.8` [ASSUMED]: hand effort `3.75` [MODELED] N per throw, `1.5` [ASSUMED] s per throw.

## 2. Transfer speed and cycle time

| Link | Line Gbps | Efficiency | Link GB/s | Drive cap GB/s | Effective GB/s | GB/min | Link bring-up s |
|---|---|---|---|---|---|---|---|
| A_optical_10G | `10.0` [ASSUMED] | `0.92` [ASSUMED] | `1.1500000000000001` [MODELED] | `2.0` [ASSUMED] | `1.1500000000000001` [MODELED] | `69.00000000000001` [MODELED] | `2.0` [ASSUMED] |
| B_usb32gen2_pins | `9.696969696969697` [DERIVED] | `0.85` [ASSUMED] | `1.0303030303030303` [MODELED] | `2.0` [ASSUMED] | `1.0303030303030303` [MODELED] | `61.81818181818181` [MODELED] | `1.0` [ASSUMED] |
| B_usb4_40G_pins | `40.0` [ASSUMED] | `0.8` [ASSUMED] | `4.0` [MODELED] | `2.0` [ASSUMED] | `2.0` [MODELED] | `120.0` [MODELED] | `1.0` [ASSUMED] |

USB 3.2 Gen 2 line `10.0` [PUBLISHED] Gbps with 128b/132b gives `9.696969696969697` [DERIVED] Gbps of payload line rate. The 40 Gbps row is limited by the `2.0` [ASSUMED] GB/s drive cap, not the link.
Sequence A: rise, turn to ingress, open, link up, receive, close, wipe, turn through perpendicular to vault, open, link up, send, close, wipe, turn to perpendicular, lower (4 quarter-turn moves of `4.023598775598298` [MODELED] s each including lock pin, so `16.094395102393193` [MODELED] s of rotation). Sequence B: rise, extend ingress coupler, link up, receive, retract, wipe, dead-zone dwell `0.5` [ASSUMED] s, extend vault coupler, link up, send, retract, wipe, lower. Other times: shutter `1.2` [ASSUMED] s, wipe `1.5` [ASSUMED] s, coupler `1.0` [ASSUMED] s.

### 2b. Seconds per full cycle and effective GB/min (payload received then sent)

| Payload GB | A optical s | A GB/min | B USB3.2 s | B GB/min | B 40G s | B 40G GB/min | A minus B(USB3.2) s | A time as multiple of B(USB3.2) |
|---|---|---|---|---|---|---|---|---|
| `1.0` [ASSUMED] | `54.6335255371758` [MODELED] | `1.0982267647943118` [MODELED] | `36.44117647058823` [MODELED] | `1.6464891041162228` [MODELED] | `35.5` [MODELED] | `1.6901408450704225` [MODELED] | `18.192349066587568` [MODELED] | `1.4992250752735894` [MODELED] |
| `10.0` [ASSUMED] | `70.28569945021928` [MODELED] | `8.536587167706248` [MODELED] | `53.911764705882355` [MODELED] | `11.129296235679215` [MODELED] | `44.5` [MODELED] | `13.48314606741573` [MODELED] | `16.37393474433693` [MODELED] | `1.3037172838556768` [MODELED] |
| `100.0` [ASSUMED] | `226.80743858065406` [MODELED] | `26.454158812195942` [MODELED] | `228.61764705882354` [MODELED] | `26.244693168660746` [MODELED] | `134.5` [MODELED] | `44.60966542750929` [MODELED] | `-1.8102084781694714` [MODELED] | `0.9920819389865223` [MODELED] |
| `1000.0` [ASSUMED] | `1792.024829885002` [MODELED] | `33.481678936251306` [MODELED] | `1975.6764705882354` [MODELED] | `30.369344826046177` [MODELED] | `1034.5` [MODELED] | `57.999033349444176` [MODELED] | `-183.6516407032334` [MODELED] | `0.9070436665935728` [MODELED] |

Note: A (optical) and B (USB 3.2) have different link speeds, so the gap mixes rotation cost and link speed. Same-link comparison (A with the USB 3.2 rate swapped in, 100 GB payload): A `245.01204216121673` [MODELED] s versus B `228.61764705882354` [MODELED] s, difference `16.39439510239319` [MODELED] s, which is the pure cost of turning plus shutters.

## 3. Simultaneous-bridge and cross-exposure probability

Fault tree. 'Both engaged' means both ports open (Mode A shutters) or both couplers extended (Mode B) at the same moment, which is the cross-exposure event. 'Live bridge' also needs a data path through the platform.
| Quantity | Mode A rotating turret | Mode B quick-connect |
|---|---|---|
| Stuck-engaged per element per cycle | `2e-06` [ASSUMED] | `5e-06` [ASSUMED] |
| Detection fraction | `0.999` [ASSUMED] | `0.999` [ASSUMED] |
| Cam interlock fail given first stuck | `0.0001` [ASSUMED] | `0.0001` [ASSUMED] |
| Controller gate fail given first stuck | `0.001` [ASSUMED] | `0.001` [ASSUMED] |
| Common-cause hold-both per cycle | `1e-09` [ASSUMED] | `1e-09` [ASSUMED] |
| Extra layer after both engaged | rotation lock `0.001` [ASSUMED] times head geometry `0.01` [ASSUMED] | drive power/data gate `0.01` [ASSUMED] |
| Sequential fault path per cycle | `4.000000000000004e-16` [MODELED] | `1.000000000000001e-15` [MODELED] |
| Both engaged per cycle (cross-exposure) | `1.0000004e-09` [MODELED] | `1.000001e-09` [MODELED] |
| Live bridge per cycle | `1.0000004000000001e-14` [MODELED] | `1.000001e-11` [MODELED] |
| Wave-3 physical canal lock per cycle | `1.02e-09` [DERIVED] | `1.02e-09` [DERIVED] |
| Live bridge as fraction of Wave-3 per cycle | `9.803925490196079e-06` [MODELED] | `0.00980393137254902` [MODELED] |
| Ratio B live over A live |  | `1000.00059999976` [MODELED] |

### 3b. Per year (cycles per year)

| Cycles per year | A both engaged | A live bridge | B both engaged | B live bridge | Wave-3 physical canal (same-year scale) | Wave-3 data canal per year |
|---|---|---|---|---|---|---|
| `1000` [ASSUMED] | `9.999999004997666e-07` [MODELED] | `1.0000003999950051e-11` [MODELED] | `1.000000500499167e-06` [MODELED] | `1.0000009950049901e-08` [MODELED] | `1.0199994803203762e-06` [DERIVED] | `6e-09` [DERIVED] |
| `20000` [DERIVED] | `1.9999808011173137e-05` [MODELED] | `2.0000007998000102e-10` [MODELED] | `1.9999820010933148e-05` [MODELED] | `2.0000018000096136e-07` [MODELED] | `2.0399791931818725e-05` [DERIVED] | `6e-09` [DERIVED] |
| `100000` [ASSUMED] | `9.999504021265776e-05` [MODELED] | `1.0000003995000047e-09` [MODELED] | `9.999510020665808e-05` [MODELED] | `1.0000005000041666e-06` [MODELED] | `0.00010199479822887819` [DERIVED] | `6e-09` [DERIVED] |
| `1000000` [ASSUMED] | `0.0009995005667247088` [MODELED] | `1.000000395000001e-08` [MODELED] | `0.0009995011661250088` [MODELED] | `9.999960000116668e-06` [MODELED] | `0.0010194799773425775` [DERIVED] | `6e-09` [DERIVED] |

At `20000` [DERIVED] cycles per year the live-bridge year figure is A `2.0000007998000102e-10` [MODELED] (`0.033333346663333506` [MODELED] of Wave-3's data-canal `6e-09` [DERIVED] per year) and B `2.0000018000096136e-07` [MODELED] (`33.33336333349356` [MODELED] of it). The Wave-3 data canal figure used 1e6 moves per year, so it is not the same cycle count; it is shown for scale only.
Cycles per year `20000` [DERIVED] is the Wave-3 per-year over per-cycle ratio. Year values use 1 - (1 - p)^n computed with log1p and expm1.

### 3c. How large can the common-cause rate be and still match Wave-3 per cycle

| Mode | Max common-cause per cycle for live bridge at most the Wave-3 per-cycle figure |
|---|---|
| A | `0.00010199999999959998` [MODELED] |
| B | `1.01999999e-07` [MODELED] |

Honest limit: the live-bridge figures are dominated by the assumed common-cause term `1e-09` [ASSUMED] and the extra-layer factors. They are assumption-driven fault-tree numbers, not measurements. The comparison that matters is structural: A gets an extra independent layer (it cannot turn to the second port while anything is open, and its heads share one face), B does not, so B depends more on its drive power/data gate.

### 3d. Head geometry check (why the two heads must share one face)

| Head B offset from head A (deg) | Turret angles (of 3600 at 0.1 deg) with both heads aligned | Aligned at 90 deg rest |
|---|---|---|
| 0 | `0` [DERIVED] | none |
| 90 | `0` [DERIVED] | B |
| 180 | `11` [DERIVED] | none |
| 270 | `0` [DERIVED] | none |

The 'Aligned at 90 deg rest' column names which head would point at a port at the rest posture (shutter closed there): offset 90 leaves head B pointing at the vault port at rest, which is why the same-face mount (offset 0) is the design. Ports at 0 deg and 180 deg, alignment window plus or minus `0.5` [ASSUMED] deg. Heads on the same face (offset 0) never align with both ports at once. Heads mounted back to back (offset 180) align with both ports at the same turret angle, which is the bridge to avoid: a build rule, found by this enumeration.

## 4. Optical versus electrical crosstalk, EMI and side-channel leakage


### 4a. Optical stray light into the other port (Mode A)

| State | Coupling to the other port, dB relative to the beam |
|---|---|
| Facing the other port, shutters open (the bridge to prevent) | `0.0` [MODELED] |
| Facing the other port, shutter closed (OD 12.0) | `-120.0` [MODELED] |
| Perpendicular (90 deg), shutters open, off-axis scatter only | `-89.00790135977903` [MODELED] |
| Perpendicular, shutter closed | `-209.00790135977903` [MODELED] |
| Perpendicular, shutter closed, 3 baffle vanes | `-269.007901359779` [MODELED] |

Inputs: receiver solid angle `0.0012566370614359172` [DERIVED] sr (10 mm aperture at `0.25` [ASSUMED] m), off-axis level `1e-06` [ASSUMED] per sr, closed shutter OD `12.0` [ASSUMED], `20.0` [ASSUMED] dB per baffle vane. Going from facing to 90 deg (shutters open) alone changes coupling by `-89.00790135977903` [MODELED] dB.

### 4b. Electrical and RF leakage across the gap

| Path | Value dB | How |
|---|---|---|
| Free-space path loss at 0.25 m, 5 GHz | `34.3859834820445` [DERIVED] | 20*log10(4*pi*d/lambda) |
| Finger-stock seam shielding, slot 0.006 m | `13.973389050885679` [DERIVED] | 20*log10(lambda/(2*slot)) |
| Pattern null at 90 deg rotation | `10.0` [ASSUMED] | assumed |
| Optical window conductive mesh | `40.0` [ASSUMED] | assumed |
| Retracted pin pad capacitive coupling (Mode B) | `-59.072833498365426` [MODELED] | C = eps0*A/g = 3.54167512512e-16 F, 50 ohm both ends |
| Mode A radiated drive-to-drive isolation (sum) | `98.35937253293018` [MODELED] | FSPL + seam + 90 deg null + mesh |
| Mode B radiated isolation (FSPL + seam, no null, no mesh) | `48.35937253293018` [MODELED] | radiated path |
| Mode B gap coupling isolation, retracted pad | `59.072833498365426` [MODELED] | conducted-capacitive path |
| Mode B isolation (weakest of its two paths) | `48.35937253293018` [MODELED] | minimum of the two rows above |

Wavelength `0.0599584916` [DERIVED] m at Nyquist `5000000000.0` [DERIVED] Hz. Mode A has no conductor crossing between the ports and no shared ground through the heads (optical link), so there is no galvanic path at all; Mode B keeps a conductive path whenever a coupler is mated and a shared chassis, ground and VBUS unless isolated. When mated, Mode B is a direct conductor to the staging drive by design.

Side channels not measured here (listed as leftovers): power draw and timing leakage on a shared supply, acoustic coupling of the motor or lock pin, laser-head back-reflection (Mode A), and USB VBUS or ground noise (Mode B).

## 5. Mechanical wear, alignment tolerance, jam and fault modes

| Item | Rating | Uses per cycle | Uses per year at 20000 cycles | Years to rating |
|---|---|---|---|---|
| USB Type-C mating (plug-in drives, either mode) | `10000` [PUBLISHED] | `2` [DERIVED] | `40000` [DERIVED] | `0.25` [MODELED] |
| Pogo quick-connect coupler (Mode B) | `100000` [ASSUMED] | `2` [DERIVED] | `40000` [DERIVED] | `2.5` [MODELED] |
| Geneva or cam index (Mode A, 4 moves) | `2000000` [ASSUMED] | `4` [DERIVED] | `80000` [DERIVED] | `25.0` [MODELED] |

Turret bearing basic life L10 = (C/P)^3 million revolutions with C `4500.0` [ASSUMED] N and P `100.0` [ASSUMED] N: `91125.0` [DERIVED] million revolutions, against `20000` [DERIVED] revolutions per year (1 per cycle).

### 5b. Alignment tolerance

| Item | Mode A optical | Mode B pins |
|---|---|---|
| Tolerance | `5.0` [DERIVED] mrad (photodiode 0.0001 m behind f 0.01 m lens) | `1.5` [ASSUMED] mm lead-in capture |
| Positioning repeatability, 1 sigma | `0.5` [ASSUMED] mrad | `0.15` [ASSUMED] mm |
| Detent worst-case backlash | `3.490658503988659` [ASSUMED] mrad (0.2 deg) | n/a |
| Tolerance to worst-case backlash margin | `1.432394487827058` [DERIVED] | n/a |
| Misalignment chance per mate (two-sided, erfc) | `1.5239706048321186e-23` [MODELED] | `1.5239706048320995e-23` [MODELED] |

The two misalignment figures match only because the assumed tolerance-to-repeatability ratio is 10 sigma for both (5.0/0.5 and 1.5/0.15); they are not independent evidence. A misalignment is a retry, not a security event: the interlock sequence closes and powers down regardless. The optical tolerance is tighter in angle but the Geneva detent leaves a margin of `1.432394487827058` [DERIVED]x on backlash alone; temperature drift of the turret and housing is not modeled and could eat that margin.

### 5c. Jam and fault modes (all behaviors below are the ones the Lean model covers)

| Fault | Mode A result | Mode B result | Lean theorem |
|---|---|---|---|
| Power loss, no jam | spring return closes both shutters, links unpowered | springs retract both couplers, links unpowered | power_loss_fail_closed |
| Shutter or coupler jams closed | that element never opens; the platform can still turn; that side is out of service until repaired | same | jammed_closed_never_opens |
| Shutter or coupler jams open | platform cannot turn away, other side stays closed and unpowered | other coupler cannot extend, slide locked | open_blocks_rotation, open_other_closed |
| Crank or motor stops mid-turn | platform sits between faces, everything closed | cam sits between detents, everything retracted | mid_turn_closed |
| Command tries to jump ingress face to vault face | refused, must pass the perpendicular dead zone closed and unpowered | refused, cam must pass the retracted center | no_direct_jump, dead_zone |
| Jam plus power loss together (double fault) | outside single-fault claim; invariant still holds: never both open | same | step_never_both |

Assumed jam rates per cycle: A `2.5e-05` [ASSUMED] (shutter plus turret), B `0.0001` [ASSUMED] (contact stick or misalign). Expected jams per year at 20000 cycles: A `0.5` [MODELED], B `2.0` [MODELED]. Every jam fails safe in the model; the cost is downtime and a manual service step.

## 6. Head-to-head summary and recommendation

| Metric | Mode A rotating turret (optical) | Mode B quick-connect (pins) | Better |
|---|---|---|---|
| Live bridge per cycle | `1.0000004000000001e-14` [MODELED] | `1.000001e-11` [MODELED] | A |
| Both-engaged exposure per cycle | `1.0000004e-09` [MODELED] | `1.000001e-09` [MODELED] | tied (common-cause term 1e-09 dominates both) |
| Galvanic path through the platform | none while optical | yes while mated | A |
| Optical or RF isolation figure dB (weakest path) | `98.35937253293018` [MODELED] | `48.35937253293018` [MODELED] | A |
| Cycle seconds at 100 GB, same link | `245.01204216121673` [MODELED] | `228.61764705882354` [MODELED] | B |
| Rotation and shutter overhead share of cycle at 100 GB | `0.06691260951004914` [MODELED] | 0 | B |
| Top transfer GB/min | `69.00000000000001` [MODELED] | `120.0` [MODELED] | B (drive-capped) |
| Contact wear years to rating | no contact at the data path | `2.5` [MODELED] pogo, `0.25` [MODELED] USB-C | A |
| Jams per year (assumed rates) | `0.5` [MODELED] | `2.0` [MODELED] | A, but follows from the assumed rates |
| Manual effort | crank `6.833416179037959` [MODELED] N (quick lift), rotation `0.04305555555555556` [MODELED] N, `5.0` [MODELED] s per 90 deg | coupler lever `3.75` [MODELED] N, `1.5` [ASSUMED] s | B |
| Parts count and cost | turret, Geneva, worm, 2 shutters, heads | slide cam, 2 couplers | B |

Recommendation (engineering, from the numbers above):
- Default for the vault bridge: **rotating turret with optical heads (Mode A)**. It wins on the security columns: one more independent layer in the fault tree, no conductor across the ports, a dead-zone move the logic forces, and no contact wear on the data path. Its cost is `16.39439510239319` [MODELED] s of turning and shutter time per cycle at a 100 GB payload, `0.06691260951004914` [MODELED] of the cycle, which shrinks as payloads grow.
- Use **non-rotating quick-connect (Mode B)** where volume and wear matter more than isolation: trusted-format plug-in drives, high cycle counts, or 40 Gbps class links, and where a drive power/data gate is acceptable as the last layer. Its pogo and USB-C wear lives (`2.5` [MODELED] years and `0.25` [MODELED] years at the assumed cycle count) mean a scheduled coupler swap or a sacrificial plug saver.
- Plug-in drives on Mode A: the turret can also take a plugged drive at the ingress face; wear then follows the USB-C row but the turning and dead-zone logic stay the same.
- Both modes use the same interlock logic (the Lean model's position is an angle for A and a cam slide position for B), so a vault can be built with A on the untrusted ingress side and B on a trusted side.

### Build chain (staged versions, for filing material later; no claim text)

| Stage | Version | Parts |
|---|---|---|
| V0 works today | single platform, motorized or hand-cranked lead screw, off-the-shelf USB 3 docks as the pin version, commercial free-space or fiber optical transceiver heads as the optical version | commercial parts only |
| V1 intermediate | Geneva or cam indexed turret with lock pin, dual shutters on one cam, sensors on every element, Lean-checked controller logic | custom cam, worm, sensors |
| V2 advanced | hybrid vault: optical turret on untrusted ingress, quick-connect on trusted side, cross-job ledger and signed state log | custom throughout |

## 7. Machine-checked Lean 4 proof

File lean/VaultBridge.lean, Lean 4.36.0 core only (no Mathlib), same toolchain as Wave-3 CheckTiming.lean. Theorems: `27` [DERIVED]. sorry, admit and axiom lines: `0` [DERIVED]. Compiler output is empty (0 errors, 0 warnings, exit status 0) in lean/LEAN-VERIFY.txt. Source SHA-256 f0245ed28f0b43a2f42b90d85192c1079188ad2df8fcae0299db5c5f26b15042.
Negative controls in LEAN-VERIFY.txt: (1) 'theorem bad : 1 = 2 := by decide' is rejected by Lean; (2) a mutant with the platform-position guards removed from openI and openV fails to compile.
| Required property | Theorems |
|---|---|
| Mutual exclusion: never more than one port or shutter open or powered | mutual_exclusion, never_both_powered, no_direct_path, power_only_when_open, open_only_at_face |
| Mandatory perpendicular dead zone, both directions | no_direct_jump, from_ing_step, dead_zone, dead_zone_back |
| Single fault fail-closed: power loss, jam, crank stop | power_loss_fail_closed, jam_sticky, jammed_closed_never_opens (and _v), open_blocks_rotation (and _v), open_other_closed, mid_turn_closed, crank_stop_changes_nothing, step_never_both |
| No direct ingress-to-vault path in any reachable state | no_direct_path, mutual_exclusion |
| Non-vacuity: receive and send states are reachable | ingress_receive_reachable, vault_send_reachable |

What the proof does not cover: the physical truth of the model (a shutter really is opaque and spring-closed, a sensor really reports position), wear, timing, and double faults. The model has an explicit jam flag but no repair event, so it covers the run from the first jam onward, not a repair procedure; a repair step would need its own proof that it only runs with both sides closed.

## 8. Honest limits and leftovers to watch

- All probabilities in section 3 rest on assumed element rates; the common-cause term dominates. A real build needs fault-injection tests to replace the assumed values.
- Leftover: optical off-axis level at 90 deg (`1e-06` [ASSUMED] per sr) is assumed; the real value depends on the head's sidelobes and housing finish.
- Leftover: the 90 deg pattern null (`10.0` [ASSUMED] dB) and the closed shutter OD are assumed; both need bench measurement.
- Leftover: the quick-crank 16 mm lead does not self-lock; a ratchet or brake pawl is needed, and that part's failure (platform drops while a head is near a port) is not in the Lean model.
- Leftover: Mode B keeps a shared chassis, ground and VBUS unless isolated; ground-noise and supply side channels are not modeled.
- Leftover: temperature drift of the turret and housing against the `5.0` [DERIVED] mrad optical tolerance is not modeled.
- Leftover: data-content risk. The bridge isolates links in time; content still crosses, so each side still inspects what the drive carries (the Wave-3 rule).
- Leftover: a very slow staging-drive carry attack (malware on the carried medium) is outside this hardware model.
