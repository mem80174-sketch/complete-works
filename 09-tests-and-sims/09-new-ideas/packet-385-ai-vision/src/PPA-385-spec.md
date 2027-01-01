# PROVISIONAL APPLICATION FOR PATENT

**Docket:** MYSTERIUM-VIS-001 · **Inventor:** the project, California · **Status:** LAWYER-HELD packet, built Dec 11, 2026 for counsel review; not filed, not signed, not sent

## TITLE
Systems and methods for change-driven visual perception by an artificial-intelligence system, usable as a plug-in or built in, with required privacy, non-military-use, anti-deepfake and limited-surveillance safeguards

## 1. CROSS-REFERENCE TO RELATED APPLICATIONS
This application incorporates by reference in their entirety the following U.S. provisional applications of the same inventor:
- PPA-1: U.S. Provisional Application No. 64/204,907
- PPA-2: U.S. Provisional Application No. 64/204,951
- PPA-3: U.S. Provisional Application No. 64/204,976
- PPA-4: U.S. Provisional Application No. 64/204,991
- PPA-5: U.S. Provisional Application No. 64/205,008
- PPA-6: U.S. Provisional Application No. 64/205,021
- PPA-14: U.S. Provisional Application No. 64/205,094
- PPA-15: U.S. Provisional Application No. 64/205,101
- PPA-16: U.S. Provisional Application No. 64/205,358
- PPA-17: U.S. Provisional Application No. 64/206,028
- PPA-18: U.S. Provisional Application No. 64/206,175
- PPA-19: U.S. Provisional Application No. 64/209,179
- PPA-20A: U.S. Provisional Application No. 64/209,196
- PPA-20B: U.S. Provisional Application No. 64/209,206
- PPA-20C: U.S. Provisional Application No. 64/209,170
- PPA-20D: U.S. Provisional Application No. 64/209,236
- PPA-FS-A: U.S. Provisional Application No. 64/205,038
- PPA-FS-B: U.S. Provisional Application No. 64/205,050
- PPA-FS-C: U.S. Provisional Application No. 64/205,061
- PPA-FS-D: U.S. Provisional Application No. 64/205,065
- PPA-FS-E: U.S. Provisional Application No. 64/205,075
- PPA-FS-F: U.S. Provisional Application No. 64/205,084
- PPA-FS-G: U.S. Provisional Application No. 64/205,090
- PN-3: U.S. Provisional Application No. 64/209,221
- PN-4: U.S. Provisional Application No. 64/209,213
- PN-6: U.S. Provisional Application No. 64/209,228
- PN-7: U.S. Provisional Application No. 64/209,246
- PN-8A: U.S. Provisional Application No. 64/209,401
- PN-8BC: U.S. Provisional Application No. 64/209,404
- PN-8D: U.S. Provisional Application No. 64/209,407
- PN-8E1: U.S. Provisional Application No. 64/209,409
- PN-8E2: U.S. Provisional Application No. 64/209,410
- PN-9A: U.S. Provisional Application No. 64/210,233
- PN-9B: U.S. Provisional Application No. 64/210,235

The computing hardware, optical links and work units of these applications may host the stages described here, as described there (section 6.11, stage C4); this application adds nothing to their construction. Reference numerals in this application are 12700-12799.

## 2. FIELD
[0001] The present disclosure relates to artificial-intelligence systems that perceive video and live visual input, and more particularly to selecting which frames or regions are processed based on change, to a perception module usable either as a plug-in or as a built-in part of an AI system, and to safeguards that are required parts of the perception pipeline.

## 3. BACKGROUND
[0002] AI assistants commonly cannot perceive video directly. They rely on a separate model that converts the video into a text description, and the analysis then works from that description. This adds delay and cost and loses detail, and it makes the optional work depend on a second system.

[0003] Multimodal models that interpret images and video exist. Processing every frame of a video is expensive, and most frames in many videos repeat what came before. Public methods sample frames at fixed or adaptive intervals, rank frames by activity, or prune image tokens of patches that did not move; edge devices that blur faces and plates before media leaves the device, and provenance records for media, are also public. These are cited only.

[0004] Systems that perceive visual input also raise concerns about privacy, use in armed conflict, creation or passing-on of deceptive synthetic media ("deepfakes"), and mass surveillance. In known systems these concerns are usually addressed, if at all, by policy or by outside terms of use rather than as required structural parts of the perception pipeline.

[0005] There is a need for a visual-perception system for an AI that (a) spends processing only where the scene actually changes, (b) can be attached to an AI control layer as a plug-in or built into it, and (c) cannot operate unless a set of safeguards is active.

## 4. SUMMARY
[0006] In one aspect, a system comprises a visual input, a change-detection stage, a frame-selection stage, a perception model, a control layer, and a safeguard stage. The change-detection stage compares incoming visual data with a retained reference and produces a change measure. The frame-selection stage holds the perception model's attention on the current scene state until the change measure meets a criterion and then selects the frames or regions that changed. The perception model produces a scene representation from the selected data. The control layer receives the scene representation and uses it in its own reasoning and actions. The safeguard stage comprises a privacy-by-design safeguard, a no-military-use safeguard, a deepfake safeguard and a limited-surveillance safeguard, and the system is configured so that the scene representation is not provided to the control layer unless each safeguard is active.

[0007] In another aspect, the perception module is a plug-in that the control layer calls when it needs to see, or alternatively is built into the control layer so that the safeguards operate inside it. In a further aspect, a method performs the above steps. In a further aspect, a computer-readable medium stores instructions for the method.

[0008] An object of the disclosure is that an AI system be capable of seeing and watching things directly, in the way people do, rather than only through a separate system's written description of what was seen.

[0009] Two versions are described: a version that works today with normal, existing equipment (section 6.10), and a version that uses the computing units of the incorporated applications, for when they are built. A build chain joins them in stages C0 to C4 (section 6.11, FIG. 7), and every lower stage remains available.

## 5. BRIEF DESCRIPTION OF THE DRAWINGS
[0010] FIG. 1 is a block diagram of a system 12700 with a plug-in perception module.

[0011] FIG. 2 is a block diagram of a system 12701 with a built-in perception module.

[0012] FIG. 3 is a block diagram of the change-detection and frame-selection stages.

[0013] FIG. 4 is a block diagram of the safeguard stage and its four safeguards.

[0014] FIG. 5 is a flow chart of a method, steps S1 to S8.

[0015] FIG. 6 is a block diagram of deployment options (on the user's device, a local computer, remote computing resources).

[0016] FIG. 7 is a diagram of the build chain, stages C0 to C4, from today's equipment to the units.

## 6. DETAILED DESCRIPTION

### 6.1 Overview
[0017] The embodiments below are examples. Terms such as "about" are used in their ordinary sense. No performance figure is stated or implied unless it is expressly labelled as an estimate, and estimates depend on the scene, the model and the hardware.

### 6.2 Visual input (FIG. 1)
[0018] A visual input 12710 supplies video files, a stream from a camera, a screen capture, or a sequence of still images. The input may be a recording supplied by a user or a live source under the user's control. The input is divided into frames or regions of frames (for example tiles).

### 6.3 Change detection and frame selection, hold-until-change (FIG. 3)
[0019] A change-detection stage 12720 keeps a retained reference 12721 of the current scene state. The reference may be a prior frame, a running average, a set of region summaries, or an internal scene representation produced earlier by the perception model. For each incoming frame, stage 12720 computes a change measure 12722, for example a per-region pixel difference, a difference between compact feature vectors, a motion estimate, or a combination.

[0020] A frame-selection stage 12730 applies a hold-until-change rule: while the change measure stays below a criterion, the system holds the existing scene representation and does not send new frames to the perception model. When the change measure meets the criterion, stage 12730 selects the frames or regions that changed (the "pick-the-frames-that-change" step) and forwards only those to the perception model. The criterion may be a fixed threshold, an adaptive threshold, a threshold per region, or a value 12732 set by the control layer according to the task. A refresh timer 12731 forwards a periodic refresh frame after a maximum hold time, so that slow drift is not missed. The control layer may also request a full-rate view for a period when a task needs it.

[0021] In some embodiments the frames selected are only changed regions, and unchanged regions are carried forward from the held representation. In some embodiments the criterion is lowered when the control layer indicates a task of high interest and raised when it indicates low interest.

### 6.4 Perception model
[0022] A perception model 12740 receives the selected data and produces a scene representation 12741. The scene representation may be text, structured data (objects, positions, actions, events with time stamps), embeddings, or a combination. The perception model may be a multimodal neural network, a video-understanding model, a set of separate vision models, or any combination. It may run on a user's device, on a local computer, or on remote computing resources (FIG. 6). The scene representation may be updated incrementally, so that the representation reflects the scene as it changes.

### 6.5 Control layer and the two integration forms (FIG. 1, FIG. 2)
[0023] A control layer 12750 is the part of an AI system that decides what the system does, for example a language-model-based assistant, an agent, a planner, or a controller. In the plug-in form (FIG. 1, system 12700) the perception module 12760 is separate from the control layer and is called through an interface 12761 when the control layer needs to see: the control layer sends a request (for example, "watch this recording and report how the pattern changes") and receives a scene representation. In the built-in form (FIG. 2, system 12701) the perception module is part of the control layer, shares its memory 12751, and the safeguard stage sits inside the control layer's own processing path ahead of its reasoning and action part 12752. Either form may use the same change-detection and frame-selection stages. A system may offer both forms, for example starting with the plug-in form and later using the built-in form.

[0024] In either form the control layer can use the scene representation to reason, answer questions about what was seen, take notes, compare scenes over time, or decide on actions, in the manner of a person who has watched the video, rather than working from a second system's written description of it.

### 6.6 Safeguard stage, required elements (FIG. 4)
[0025] A safeguard stage 12770 lies between the perception model and the control layer, and also governs what may be stored or sent onward. The stage comprises four safeguards, each of which is a required element of the system. An all-active check 12775 passes its output to a gate 12776 on the path to the control layer, and the system is configured so that its output is withheld unless all four are active, and so that a safeguard cannot be disabled by a request made through the visual input or by the control layer's ordinary instructions.

[0026] **Privacy by design (12771).** Processing is carried out on the user's device or local computer where available. Faces, bodies, license plates, screens showing personal data and other personal identifiers of people not party to the session are redacted or blurred before the scene representation is formed or stored, or are replaced by generic labels. Raw frames are not retained by default, and a scene representation is retained only for a limited time or until the session ends unless the user chooses otherwise. Data sent to remote computing resources is limited to the selected frames or regions after redaction.

[0027] **No military use (12772).** The system is made available under terms and technical configuration limiting it to civilian use. The safeguard may include declared-use checks at set-up, refusal of tasks that identify, track or target people or equipment for use in armed conflict or in weapons, and a license condition forbidding military and weapons use. Whether any of these elements are enforced in technical configuration, in license terms, or both, is a choice of embodiment.

[0028] **Deepfake safeguards (12773).** The system does not generate or alter likenesses of real people. Where it passes visual material onward, it carries provenance information for the material (for example origin and a record of changes, such as a public content-credential manifest), checks incoming material for provenance information first, and may apply a detector for synthetic or manipulated material second. Material found to be synthetic or of unknown provenance may be labelled in the scene representation as such.

[0029] **Limited surveillance (12774).** The system operates only in sessions owned or authorized by the user supplying the visual input. It does not identify bystanders by face or other biometric features, does not track individuals across separate sessions or locations, and does not combine its outputs into a database of persons. The system may limit session length, number of sources, or retention, and may log sessions for the user to review.

[0030] The four safeguards are described together because, in the disclosed system, perception capability and its safeguards are one system. A given embodiment may implement each safeguard by different technical means. Further safeguards may be added.

### 6.7 Method (FIG. 5)
[0031] FIG. 5 shows a method: S1 receive visual input; S2 compute a change measure against a retained reference; S3 hold the existing scene representation while the measure is below a criterion; S4 when the measure meets the criterion, select the changed frames or regions; S5 apply the privacy, no-military-use, deepfake and limited-surveillance safeguards; S6 form or update the scene representation with the perception model; S7 provide the scene representation to the control layer; S8 the control layer acts on it, and the process repeats.

[0032] Steps S5 and S6 may be ordered so that redaction occurs before the perception model sees the data, after it, or both.

### 6.8 Deployment (FIG. 6)
[0033] The stages may run entirely on a user's device 12780; on a local computer 12781 under the user's control; on remote computing resources 12782, with the safeguard stage running locally before any data leaves the user's control so that only redacted selected frames or regions 12783 are sent; or split between these. Hardware such as a camera, an accelerator chip or a graphics processor may speed the stages, but the method does not depend on a particular hardware.

### 6.9 Uses
[0034] Examples: an optional that watches a user-supplied recording and describes how a process changes over time; a home or office assistant that watches a user's own screen; a lab assistant that watches an experiment for changes; accessibility aids that describe surroundings to a user; a robot or vehicle control layer operating in a civilian setting. These examples are non-limiting but are subject to the safeguards above.

### 6.10 Two versions
[0035] **Version A, works today with normal, existing equipment.** An ordinary personal computer, laptop or smartphone with a built-in camera or a camera connected over a wired serial data port or screen capture; a commercially available multimodal model run locally or through a remote service; ordinary frame or region differencing and motion estimates computed with common open video libraries; existing face, body and license-plate detectors used for blurring before anything is stored or sent; a public content-credential reader and signer for provenance; and an ordinary software interface through which an optional calls the perception module as a plug-in. No new hardware is needed for Version A.

[0036] **Version B, with the units, for when they are built.** The same stages run on the computing hardware, optical links and work units of the incorporated applications, as described there, with the safeguard stage kept on the user side of any link. This application adds nothing to the construction of those units.

### 6.11 Build chain (FIG. 7)
[0037] Every stage stays selectable as a buyer option, and each lower stage remains available.
1. **Stage C0, 12790, today's equipment:** plug-in form on an ordinary computer; whole-frame differencing against the prior frame with a fixed criterion and a refresh timer; a commercially available multimodal model; face and plate blurring before storage; session-only retention.
2. **Stage C1:** per-region (tile) selection; criterion set by the control layer per task; redaction always before any data leaves the device; provenance read first, detector second.
3. **Stage C2:** perception model run on the user's own device or local computer with an accelerator; incremental scene representation; refresh timer and full-rate request under control-layer rules.
4. **Stage C3:** built-in form, the perception module sharing memory with the control layer and the safeguard stage inside its processing path; audio tracks under the same safeguards; limits on sources, session length and retention.
5. **Stage C4, 12791, most advanced:** Version B of 6.10, the stages of C3 run on the units of the incorporated applications.


### 6.11A Making and assembly sequence (FIG. 1, FIG. 2, FIG. 3, FIG. 4, FIG. 6)
[0037A] The steps below are the physical making and assembly order of the system. They are separate from the build chain of 6.11, which lists development stages; every stage, from stage C0 12790 to stage C4 12791, uses this same order.
1. **Computing hardware (FIG. 6).** Choose the user's device 12780 or the local computer 12781 under the user's control (processor, memory, storage and, where used, an accelerator chip or graphics processor). Mount the hardware in its housing and fit its power supply.
2. **Visual input (FIG. 1).** Connect the source of the visual input 12710: a camera by cable or short-range link, a screen-capture path, or local storage holding the user's recordings. Confirm that frames or tiles arrive at the device.
3. **Tamper protection (required on this equipment).** Pot the key-store module and the storage that holds the retained reference, the scene representation and session data in potting compound inside the sealed housing, and fit a tamper detector (case switch, mesh or light sensor) that erases the stored key of the device when an opening, drilling or removal attempt is sensed; test the erase path before the housing is closed.
4. **Change detection (FIG. 3).** Load the change-detection stage 12720 into the device, set up the store for the retained reference 12721, and set the change measure 12722 (pixel difference, feature difference, motion estimate or a combination).
5. **Frame selection (FIG. 3).** Load the frame-selection stage 12730 with the refresh timer 12731, and connect its criterion input so that the criterion 12732 is set by the control layer.
6. **Perception model.** Install the perception model 12740 and the store for the scene representation 12741 on the device or local computer.
7. **Safeguard stage (FIG. 4).** Install the safeguard stage 12770 with all four required safeguards: privacy by design 12771, no military use 12772, deepfake safeguard 12773 and limited surveillance 12774. Wire the status output of each safeguard to the all-active check 12775 and the output of the check to the gate 12776, placed on the only path to the control layer. Test that removing or disabling any one safeguard closes the gate 12776.
8. **Plug-in form (FIG. 1).** Package stages 12720, 12730, 12740 and 12770 as the perception module 12760 and connect it to the control layer 12750 through the request and response interface 12761, which gives the system 12700.
9. **Built-in form (FIG. 2).** Alternatively, install the same stages inside the control layer 12750, map them to the shared memory 12751, and place the safeguard stage 12770 ahead of the reasoning and action part 12752, which gives the system 12701. Both forms may be installed on one system.
10. **Remote resources (FIG. 6).** Where remote computing resources 12782 are used, connect them only on the output side of the safeguard stage, and configure the outbound path so that only redacted selected frames or regions 12783 leave the user's control.
11. **Acceptance test.** Run a recorded test scene through the system and check hold-until-change, the refresh timer, redaction before storage and before sending, and that the gate stays closed whenever any safeguard is inactive.

### 6.12 Runs
[0038] The design was walked in a run of Dec 2, 2026 for token load, bystander-privacy layers, a deepfake learning curve and a rule check of the no-military-use gate. Those figures are not stated here; no performance figure is asserted in this application.

### 6.13 Variations
[0039] The change criterion, the reference, the perception model, the way the safeguards are enforced, and the integration form may each be varied. Features of different embodiments may be combined. The terms "video" and "visual input" include audio-visual input where an audio track accompanies the video, in which case the same safeguards apply to the audio track.

[0040] The above description is of examples. Counsel may add further embodiments, variations and fallback positions before any filing.

### 6.14 Reference numerals
| Numeral | Part |
|---|---|
| 12700 | system, plug-in form |
| 12701 | system, built-in form |
| 12710 | visual input |
| 12720 | change-detection stage |
| 12721 | retained reference |
| 12722 | change measure |
| 12730 | frame-selection stage |
| 12731 | refresh timer |
| 12732 | criterion set by the control layer |
| 12740 | perception model |
| 12741 | scene representation |
| 12750 | control layer |
| 12751 | shared memory of the control layer |
| 12752 | reasoning and action part of the control layer |
| 12760 | perception module, plug-in |
| 12761 | request and response interface |
| 12770 | safeguard stage |
| 12771 | privacy-by-design safeguard |
| 12772 | no-military-use safeguard |
| 12773 | deepfake safeguard |
| 12774 | limited-surveillance safeguard |
| 12775 | all-active check |
| 12776 | gate on the path to the control layer |
| 12780 | user's device |
| 12781 | local computer under the user's control |
| 12782 | remote computing resources |
| 12783 | redacted selected frames or regions only |
| 12790 | build chain stage C0 |
| 12791 | build chain stage C4 |

### 6.15 Dec 11, 2026 public combine: radial diamond-shell eye, inner eyes, power, recorders, two-way projection and zoom
[0041] This section adds a hardware visual input for the system of 6.1 to 6.8 (the "shell") and the results of a full public combine and chaos-search sweep. Every figure in this section is a paper value from a seeded, deterministic model run of Dec 11, 2026: [MODELED] is model output, [DERIVED] is arithmetic on published or textbook relations, [ASSUMED] is an input chosen for the sweep and [PUBLISHED] is a figure printed by a named source. No figure is asserted as measured performance; a prototype is needed before any performance statement. Published figures are reference bars only.

[0042] **Shell layout.** The visual input may be a shell of small faceted optical units ("diamonds") around a set of inner eyes. In the preferred layout a radial ring of 8 [MODELED] small uncapped diamonds sits on a golden-angle (Fibonacci) sphere: 7 [MODELED] point their cone tips outward to the wall and 1 [MODELED] points its cone inward to relay light to the inner eyes. The faces come in two sizes in the golden ratio (phi^0.5 and phi^-0.5, phi = 1.618033988749895 [DERIVED]), and the placement is tuned by a logistic chaos map (r = 3.99 [ASSUMED]); the settings found were a cone-out ring tilt of 33.7548 deg, a cone-in ring tilt of 36.8565 deg and a chaos tip jitter of 3.17477 deg [MODELED]. Against the prior single capped diamond with one cone tip: 7 cone tips instead of 1; a share of all directions reachable by a cone tip with +/-10 [ASSUMED] deg tilt of 0.08135 instead of 0.0137 (5.93796x [DERIVED]); depth error 0.000537404 m instead of 0.00084787 m at 1 m and 0.0134351 m instead of 0.0211968 m at 5 m; and 11.2113 instead of 9.83115 eyes seeing each direction on average, with every test direction seen [MODELED]. The logistic-chaos search scored 0.836851 against 0.825083 for a plain grid search, with 36 evaluations against 270 [MODELED]; uncapped sharp-apex diamonds scored 0.807868 against 0.802045 for capped ones [MODELED]. Up-down double diamonds (one above the other, capped or uncapped ends, centred or spaced) and alternating cone-in and cone-out rings of other unit counts remain selectable layouts; the spaced double lowers depth error at 5 m from 0.0220701 m to 0.0177049 m [MODELED].

[0043] **Inner eyes.** Six inner eyes in two triads, 3 normal and 3 flipped (the flipped view is an index remap costing 0.0 ms [DERIVED]), spaced on the axes of an octahedron, still see 0.9983 of the inner screens after a whole triad fails, against 0.0 for three eyes [MODELED], and let the two triads run on separate hardware. One, three or six inner eyes, centred, spaced or stacked, remain selectable.

[0044] **Monochrome faces, prisms and screens.** Some faces may be monochrome (no colour filter). With the sentinel tier monochrome the median brightness signal-to-noise gain is 1.16775x, and with every third wide face monochrome it is 1.29099x, while colour is still seen in every direction [MODELED]. The sentinel faces that stay awake may feed a reverse prism that funnels several faces into one sensor (up to 9 faces per sensor at 4.90874 mrad per pixel against a 5.0 mrad [ASSUMED] limit), while a normal three-way colour-splitting prism sits only on the woken cone tips (2.7x light per colour against a Bayer filter [MODELED]). This hybrid draws 149.25 mW quiet against 618.75 mW with no funnel, and the funnel alone draws 138.75 mW [MODELED]. Thin front screen layers of 0.1 mm [ASSUMED] pass 0.941575 of the light to the back layer with 0.707107 px crosstalk, against 0.711627 and 10.6066 px for 1.5 mm layers [MODELED]; virtual (software) inner screens remain the fastest path.

[0045] **Penetrating channel.** An optional radar layer in the 60 to 64 GHz band with a 4.0 GHz sweep [PUBLISHED, TI IWR6843] gives 0.0374741 m range resolution [DERIVED] and keeps range through smoke, dust and fog where light fails [ASSUMED general radar behaviour]; it does not see through metal. Under the limited-surveillance safeguard of 6.6 it is used for scenes, objects and materials and is not used to image persons through clothing. X-ray (a chest X-ray is about 0.1 mSv [PUBLISHED, RadiologyInfo.org]) and MRI need their own licensed sources or magnets; they stay optional medical or industrial bays whose data are imported and registered to the depth map.

[0046] **Change lanes and shared scene log.** In a 100,000-frame adversarial paper test, the six inner eyes together with slow-creep lanes (a long-baseline cumulative-sum branch per tile, as in the dual-branch timing of MYSTERIUM-VIS-001), neighbour lanes that follow slow movers across tile edges (as in the multi-lane shaping of MYSTERIUM-VIS-001) and a repaired shared scene log gave, at the prior 3.66896x token savings, false memory 0.249933 against 0.375438, slow-creep misses 0.02378 against 0.0363636 and missed events 0.00503841 against 0.00771605 [MODELED]. The shared scene log keeps a snapshot of the last quiet frame, pushes it on every scene change (de-duplicated, 4 kept [ASSUMED]) and recalls a logged tile set when 30 percent of tiles match [ASSUMED]; it recalled 2076 tile-frames at precision 0.987958 and served returning backgrounds on 0.325694 of tiles, against 0 recalls before the repair [MODELED]. A recalled tile set supplies the carried-forward unchanged regions of 6.3.

[0047] **Power.** With all faces always on, the prior shell draws 3480.0 mW [MODELED]. Tiered wake-up (a small sentinel tier awake, the rest woken by change) gives 684.9 mW, the reverse-prism sentinel funnel 226.358 mW, and a 3+3 power controller (two triads of wake votes, waking if either triad votes wake) with a quiet tuner 206.468 mW; tip prisms, blink cleaners and a micro-lane cooling pump add back image quality for a net average of 253.802 mW, 13.7115x lower than 3480.0 mW [MODELED]. With the six inner eyes as physical cameras the full system averages 890.883 mW [MODELED]. Heat reuse is small: at a 5.0 K [ASSUMED] usable gradient the Carnot limit returns at most 4.07797 mW [DERIVED] and a Bi2Te3 thermoelectric module 0.17612 mW [MODELED]. The battery plus supercapacitor store of MYSTERIUM-VIS-001 lets the supply be rated 271.972 mW instead of the 617.158 mW busy peak [MODELED].

[0048] **Recorders and playback.** The system may include a recorder that keeps the changed tiles, the depth map, the shared scene log and a timestamp for every event and tile update in non-volatile memory, so that a scene can be played back in three dimensions over time (3D/4D playback) from the stored changes rather than from full video, together with an event log of what changed, where and when. Recording runs under the privacy-by-design safeguard of 6.6: redaction before storage, no raw frames kept by default, and retention limits set by the user.

[0049] **Two-way streaming and projection.** The link to the control layer may run both ways. Inbound, the system streams the changed-tile feed, the depth map and the scene log to an artificial-intelligence control layer. Outbound, the control layer sends images back to be shown in the room by one or more projectors at the units of the shell or around the room, from one angle or from several angles in combination: playback of recorded scenes, overlays registered to the depth map, structured-light patterns that sharpen depth, and images the control layer generates to show what it has found or made. Projected material generated by the control layer is labelled as generated, and the deepfake safeguard of 6.6 blocks generated or altered likenesses of real people.

[0050] **Zoom.** The outward cone tips may carry zoom optics, either moving-lens optical zoom or electrically tunable liquid lenses, so that a woken tip closes in on a fine spot while the wide faces stay at low power; zoom is woken by the same change gate.

[0051] **Build chain for this section.** Stage V0 (today's equipment): bought cameras or event sensors on a printed or machined faceted mount, a bought 60 to 64 GHz radar module, bought electrically tunable liquid lenses, an ordinary projector and an ordinary computer running the change gate, recorder and safeguards. Stage V1: the radial ring with golden-angle placement, the reverse-prism sentinel funnel and tip prisms, thin screen layers, and the six inner eyes as software views. Stage V2: physical inner eyes in two triads on separate boards, the 3+3 power controller and the store of MYSTERIUM-VIS-001, multi-angle projectors and structured light. Stage V3 (most advanced): the shell built and serviced with the computing units of the incorporated applications. Each stage stays selectable and every lower stage remains available.

### 6.16 Firmware, embedded control, non-volatile memory and signed update path
[0052] Where an embodiment of this application uses electronic control, sensing or computation (here, for example, the change-detection, frame-selection and safeguard stages and the controllers of the shell of 6.15), the control functions may be carried out by firmware on one or more embedded microcontrollers, by a configuration of a field-programmable gate array (FPGA), or by an application-specific integrated circuit (ASIC) with microcode, alone or together with a general-purpose processor.

[0053]
- Non-volatile memory: firmware images, calibration tables, set points and logs are held in non-volatile memory such as flash, EEPROM, ferroelectric RAM, one-time-programmable memory or mask ROM; a small boot stage held in read-only memory starts first and is not rewritten in the field.
- Signed update path: a new firmware image or FPGA configuration is accepted only after the device checks a cryptographic signature over a hash of the image (for example an ECDSA P-256 or Ed25519 signature over a SHA-256 hash) against a public key held in read-only or one-time-programmable memory; a version counter that only counts up blocks a return to an older, superseded image.
- Rollback and safe mode: the memory holds two image slots (A and B); a new image is written to the idle slot, started on trial and kept only if its self-test passes, and otherwise the device returns to the last image that passed. If a self-test fails, a watchdog timer expires or a reading leaves its set range, the device enters a safe mode that puts its actuators in a defined rest state (visual input paused and the scene representation withheld from the control layer) and keeps logging.
- Diagnostics logging: timestamped records of sensor readings, control decisions, faults, resets, update attempts and their signature results are kept in non-volatile memory in a ring buffer and are read out by the owner over a wired service port or the normal data link.
- Build chain: Stage F0 (today's equipment): off-the-shelf microcontroller or programmable-logic boards using the maker's own secure-boot and signed-update features; Stage F1: a dedicated control board with a secure element, A/B image slots and the logging above; Stage F2: an FPGA or ASIC with the control logic and microcode built in and the boot key fused at manufacture; Stage F3 (most advanced): the same firmware functions run on the computing units of the incorporated applications. Each stage stays selectable and every lower stage remains available.

## 7. ABSTRACT
An artificial-intelligence system perceives video or live visual data by holding its current scene representation until a measured change in the data meets a criterion, and then selecting only the frames or regions that changed for processing by a perception model. The perception model is attached to an AI control layer either as a plug-in the control layer calls or as a built-in part of it. A safeguard stage comprising privacy-by-design, no-military-use, deepfake and limited-surveillance safeguards is a required element, and the scene representation is withheld from the control layer unless all four are active. A version works today on ordinary computers and cameras, and a staged build chain leads to the computing units.


### 6.17 Product and scaling tiers
[0054] The system may be supplied in product and scaling tiers. Each tier keeps the change-detection stage 12720, the frame-selection stage 12730, the perception model 12740 and the safeguard stage 12770, and in each tier the scene representation is withheld from the control layer unless all four required safeguards (privacy by design, no military use, deepfake and limited surveillance) are active. Each tier stays selectable, and every lower tier remains available.

[0055] Entry Tier: a single-camera local change-gated edge unit. One camera or other source of visual input 12710 feeds a user's device 12780 or a small local computer, which runs whole-frame or per-region change detection with the refresh timer, processes only changed frames or regions locally, and applies the safeguard stage before any scene representation reaches the control layer.

[0056] Mid Tier: a multi-camera local or hybrid tiled scene-store workstation. Several cameras or screen sources feed a local computer 12781 under the user's control; changed tiles are selected per region and written to the scene-representation store and the shared scene log, and remote computing resources 12782 may be used only for redacted selected frames or regions 12783 after the safeguard stage has run locally.

[0057] Top Tier: a distributed multi-sensor enterprise perception cluster. Many cameras and sensors, including the radial shell and inner eyes of 6.15, feed a cluster of perception nodes that share a scene-representation store; a hardware gate, such as a controllable iris or shutter on each camera or a hardware enable on each sensor path, is held closed until the change-detection stage or the control layer wakes that sensor, and the outputs of all nodes pass through the safeguard stage and its all-active check 12775 and gate 12776 with full compliance with all four required safeguards.

[0058] Three-stage build chain for the tiers. Stage 1 (off-the-shelf existing equipment): the Entry Tier built from an ordinary camera, computer or edge board and software stages, corresponding to Version A and stages C0 and C1 of 6.10 and 6.11. Stage 2 (intermediate upgrades and retrofits): the Mid Tier, adding cameras, an accelerator and the tiled scene-representation store to equipment already in use, corresponding to stages C2 and C3. Stage 3 (advanced integrated build): the Top Tier cluster with hardware sensor gating, signed firmware updates of 6.16 and, when built, the computing units of Version B and stage C4. Each stage stays selectable, and every lower stage remains available.

## MODULAR COMMERCIAL LICENSING TIER OPTIONS

In addition to the technical build-chain stages (C0 through C4), the change-driven AI visual perception system and optional multi-eye radial optical shell disclosed in MYSTERIUM-VIS-001 are organized into modular commercial licensing tier options so software developers, device makers, and enterprise robotics OEMs can license the exact commercial tier suited to their deployment.

| Commercial Licensing Tier | Modular Scope / Licensed Subsystems | Commercial Deployment Profile |
|---|---|---|
| Tier 1 - Entry / Software Plug-In Commercial License | Standalone plug-in perception module (12700, 12760) providing change-detection stage (12720), frame-selection stage (12730), request/response interface (12761), and mandatory safeguard stage (12770) for existing third-party cameras and AI agents. | Software-only integration on user devices (12780) or local computers (12781); cuts vision-model token volume without new camera hardware. |
| Tier 2 - Mid / Built-In Device & Edge Hardware License | Built-in perception architecture (12701) integrated directly with device control layer (12750), shared memory (12751), redacted remote offload (12782, 12783), and tiered wake-up edge vision controllers. | Targeted at consumer electronics, assistive devices, industrial inspection terminals, and commercial robotics. |
| Tier 3 - Top / Full Multi-Eye Optical Shell & System License | Complete hardware-plus-software perception suite combining the change-driven AI vision pipeline (12700-12791) with the multi-eye radial optical shell, reverse-prism sentinels, cone-tip telephoto eyes, and low-power tiered wake-up hardware (Section 6.15). | Full 360-degree depth-sensing and ultra-low-power commercial vision platform for autonomous industrial and civilian systems. |

Mandatory Non-Optional Licensing Safeguards Across All Tiers: Every licensed embodiment across Tiers 1 through 3 must enforce the complete safeguard stage (12770) comprising privacy-by-design (12771), no-military-use (12772), anti-deepfake (12773), limited-surveillance (12774), and the all-active gate (12775, 12776), together with opaque potting, an active key-erasing tamper mesh/detector, and owner-controlled service-port re-keying on physical hardware units.

### Tier-by-Tier Build Chains and Upgrade Paths for the Licensing Tiers

Each licensing tier above is matched to a step-by-step build chain, so a licensee can start with today's commercially available parts and upgrade to the next tier without discarding installed hardware.

| Licensing Tier | Step-by-Step Build Chain | Upgrade Path to Next Tier |
|---|---|---|
| Tier 1 - Entry / Software Plug-In | Build the plug-in perception module (12700, 12760) on an ordinary camera, computer, or edge board, with change detection (12720), frame selection (12730), request/response interface (12761), and the mandatory safeguard stage (12770); corresponds to Stage 1 and stages C0 and C1. | Keep the plug-in interfaces so the module can be built into devices later. |
| Tier 2 - Mid / Built-In Device and Edge Hardware | Integrate the built-in perception architecture (12701) with the device control layer (12750), shared memory (12751), redacted remote offload (12782, 12783), and tiered wake-up edge vision controllers, adding cameras, an accelerator, and the tiled scene-representation store; corresponds to Stage 2 and stages C2 and C3. | Carry the shared scene store and safeguard stage forward to the cluster. |
| Tier 3 - Top / Full Multi-Eye Optical Shell and System | Combine the full pipeline (12700-12791) with the multi-eye radial optical shell, reverse-prism sentinels, cone-tip telephoto eyes, hardware sensor gating, and signed firmware updates; corresponds to Stage 3 and stage C4. | Extend to OEM and retrofit supply of perception modules. |
| Tier 4 - OEM / Retrofit Perception Modules | Supply discrete modules for retrofit into existing cameras, consumer devices, assistive devices, and commercial robots: the plug-in perception module, safeguard-stage module, tiered wake-up edge controller, and multi-eye radial shell sensor modules. | Retrofit modules remain compatible with Tier 1 through Tier 3 systems through the request/response interface (12761) and safeguard stage (12770). |
