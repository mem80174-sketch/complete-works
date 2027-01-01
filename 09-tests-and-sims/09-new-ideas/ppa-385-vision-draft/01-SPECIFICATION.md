**PROVISIONAL APPLICATION FOR PATENT — SECRET-FREE DRAFT, NOT FILED. FOR COUNSEL REVIEW ONLY.** Inventor and applicant: the project, California. Micro-entity. Docket: [TO BE ASSIGNED].

# SYSTEMS AND METHODS FOR CHANGE-DRIVEN VISUAL PERCEPTION BY AN ARTIFICIAL-INTELLIGENCE SYSTEM, WITH REQUIRED PRIVACY, NON-MILITARY-USE, ANTI-DEEPFAKE AND LIMITED-SURVEILLANCE SAFEGUARDS

## STATEMENT REGARDING FEDERALLY SPONSORED RESEARCH OR DEVELOPMENT

[0001] Not applicable.

## TECHNICAL FIELD

[0002] The present disclosure relates to artificial-intelligence systems that perceive video and live visual input, and more particularly to selecting which frames or regions are processed based on change, to a perception module usable either as a plug-in or as a built-in part of an AI system, and to safeguards that are required parts of the perception pipeline.

## BACKGROUND

[0003] AI assistants commonly cannot perceive video directly. They rely on a separate model that converts the video into a text description, and the analysis then works from that description. This adds delay and cost and loses detail, and it makes the optional work depend on a second system.

[0004] Multimodal models that interpret images and video exist. Processing every frame of a video is expensive, and most frames in many videos repeat what came before.

[0005] Systems that perceive visual input also raise concerns about privacy, use for military targeting, creation or passing-on of deceptive synthetic media ("deepfakes"), and mass surveillance. In known systems these concerns are usually addressed, if at all, by policy or by outside terms of use rather than as required structural parts of the perception pipeline.

[0006] There is a need for a visual-perception system for an AI that (a) spends processing only where the scene actually changes, (b) can be attached to an AI control layer as a plug-in or built into it, and (c) cannot operate unless a set of safeguards is active.

## SUMMARY

[0007] In one aspect, a system comprises a visual input, a change-detection stage, a frame-selection stage, a perception model, a control layer, and a safeguard stage. The change-detection stage compares incoming visual data with a retained reference and produces a change measure. The frame-selection stage holds the perception model's attention on the current scene state until the change measure meets a criterion and then selects the frames or regions that changed. The perception model produces a scene representation from the selected data. The control layer receives the scene representation and uses it in its own reasoning and actions. The safeguard stage comprises a privacy-by-design safeguard, a non-military-use safeguard, a deepfake safeguard and a limited-surveillance safeguard, and the system is configured so that the scene representation is not provided to the control layer unless each safeguard is active.

[0008] In another aspect, the perception module is a plug-in that the control layer calls when it needs to see, or alternatively is built into the control layer so that the safeguards operate inside it. In a further aspect, a method performs the above steps. In a further aspect, a computer-readable medium stores instructions for the method.

[0009] An object of the disclosure is that an AI system be capable of seeing and watching things directly, in the way people do, rather than only through a separate system's written description of what was seen.

## BRIEF DESCRIPTION OF THE DRAWINGS

[0010] FIG. 1 is a block diagram of a system 100 with a plug-in perception module.

[0011] FIG. 2 is a block diagram of a system 200 with a built-in perception module.

[0012] FIG. 3 is a block diagram of the change-detection and frame-selection stages.

[0013] FIG. 4 is a block diagram of the safeguard stage and its four safeguards.

[0014] FIG. 5 is a flow chart of a method, steps S1 to S8.

[0015] FIG. 6 is a block diagram of deployment options (on-device, local computer, remote computing resources).

## DETAILED DESCRIPTION

### Overview

[0016] The embodiments below are examples. Terms such as "about" are used in their ordinary sense. No performance figure is stated or implied unless it is expressly labelled as an estimate, and estimates depend on the scene, the model and the hardware.

### Visual input

[0017] A visual input 110 supplies video files, a stream from a camera, a screen capture, or a sequence of still images. The input may be a recording supplied by a user or a live source under the user's control. The input is divided into frames or regions of frames (for example tiles).

### Change detection and frame selection (hold-until-change)

[0018] A change-detection stage 120 keeps a reference representation of the current scene state. The reference may be a prior frame, a running average, a set of region summaries, or an internal scene representation produced earlier by the perception model. For each incoming frame, stage 120 computes a change measure, for example a per-region pixel difference, a difference between compact feature vectors, a motion estimate, or a combination.

[0019] A frame-selection stage 130 applies a hold-until-change rule: while the change measure stays below a criterion, the system holds the existing scene representation and does not send new frames to the perception model. When the change measure meets the criterion, stage 130 selects the frames or regions that changed (the "pick-the-frames-that-change" step) and forwards only those to the perception model. The criterion may be a fixed threshold, an adaptive threshold, a threshold per region, or a value set by the control layer according to the task. A periodic refresh frame may be forwarded after a maximum hold time, so that slow drift is not missed. The control layer may also request a full-rate view for a period when a task needs it.

[0020] In some embodiments the frames selected are only changed regions, and unchanged regions are carried forward from the held representation. In some embodiments the criterion is lowered when the control layer indicates a task of high interest and raised when it indicates low interest.

### Perception model

[0021] A perception model 140 receives the selected data and produces a scene representation. The scene representation may be text, structured data (objects, positions, actions, events with time stamps), embeddings, or a combination. The perception model may be a multimodal neural network, a video-understanding model, a set of separate vision models, or any combination. It may run on a user's device, on a local computer, or on remote computing resources (FIG. 6). The scene representation may be updated incrementally, so that the representation reflects the scene as it changes.

### Control layer and the two integration forms

[0022] A control layer 150 is the part of an AI system that decides what the system does, for example a language-model-based assistant, an agent, a planner, or a controller. In the plug-in form (FIG. 1) the perception module 160 is separate from the control layer and is called through an interface when the control layer needs to see: the control layer sends a request (for example, "watch this recording and report how the pattern changes") and receives a scene representation. In the built-in form (FIG. 2) the perception module is part of the control layer, shares its memory, and the safeguard stage sits inside the control layer's own processing path. Either form may use the same change-detection and frame-selection stages. A system may offer both forms, for example starting with the plug-in form and later using the built-in form.

[0023] In either form the control layer can use the scene representation to reason, answer questions about what was seen, take notes, compare scenes over time, or decide on actions, in the manner of a person who has watched the video, rather than working from a second system's written description of it.

### Safeguard stage (required elements)

[0024] A safeguard stage 170 (FIG. 4) lies between the perception model and the control layer, and also governs what may be stored or sent onward. The stage comprises four safeguards, each of which is a required element of the system. The system is configured so that its output is withheld unless all four are active, and so that a safeguard cannot be disabled by a request made through the visual input or by the control layer's ordinary instructions.

[0025] **Privacy by design (171).** Processing is carried out on the user's device or local computer where available. Faces, bodies, license plates, screens showing personal data and other personal identifiers of people not party to the session are redacted or blurred before the scene representation is formed or stored, or are replaced by generic labels. Raw frames are not retained by default, and a scene representation is retained only for a limited time or until the session ends unless the user chooses otherwise. Data sent to remote computing resources is limited to the selected frames or regions after redaction.

[0026] **No military use (172).** The system is made available under terms and technical configuration limiting it to civilian use. The safeguard may include declared-use checks at set-up, refusal of tasks that identify, track or target people or equipment for use in weapons or in armed conflict, and a license condition forbidding military and weapons use. Whether any of these elements are enforced in technical configuration, in license terms, or both, is a choice of embodiment.

[0027] **Deepfake safeguards (173).** The system does not generate or alter likenesses of real people. Where it passes visual material onward, it carries provenance information for the material (for example origin and a record of changes), checks incoming material for provenance information first, and may apply a detector for synthetic or manipulated material second. Material found to be synthetic or of unknown provenance may be labelled in the scene representation as such.

[0028] **Limited surveillance (174).** The system operates only in sessions owned or authorized by the user supplying the visual input. It does not identify bystanders by face or other biometric features, does not track individuals across separate sessions or locations, and does not combine its outputs into a database of persons. The system may limit session length, number of sources, or retention, and may log sessions for the user to review.

[0029] The four safeguards are described together because, in the disclosed system, perception capability and its safeguards are one system. A given embodiment may implement each safeguard by different technical means. Further safeguards may be added.

### Method

[0030] FIG. 5 shows a method: S1 receive visual input; S2 compute a change measure against a retained reference; S3 hold the existing scene representation while the measure is below a criterion; S4 when the measure meets the criterion, select the changed frames or regions; S5 apply the privacy, non-military-use, deepfake and limited-surveillance safeguards; S6 form or update the scene representation with the perception model; S7 provide the scene representation to the control layer; S8 the control layer acts on it, and the process repeats.

[0031] Steps S5 and S6 may be ordered so that redaction occurs before the perception model sees the data, after it, or both.

### Deployment

[0032] FIG. 6: the stages may run entirely on a user's device; on a local computer under the user's control; on remote computing resources, with the safeguard stage running locally before any data leaves the user's control; or split between these. Hardware such as a camera, an accelerator chip or a graphics processor may speed the stages, but the method does not depend on a particular hardware.

### Uses

[0033] Examples: an optional that watches a user-supplied recording and describes how a process changes over time; a home or office assistant that watches a user's own screen; a lab assistant that watches an experiment for changes; accessibility aids that describe surroundings to a user; a robot or vehicle control layer operating in a civilian setting. These examples are non-limiting but are subject to the safeguards above.

### Variations

[0034] The change criterion, the reference, the perception model, the way the safeguards are enforced, and the integration form may each be varied. Features of different embodiments may be combined. The terms "video" and "visual input" include audio-visual input where an audio track accompanies the video, in which case the same safeguards apply to the audio track.

[0035] The above description is of examples. Counsel may add further embodiments, variations and fallback positions before any filing.

## ABSTRACT (see 04-ABSTRACT.md)
