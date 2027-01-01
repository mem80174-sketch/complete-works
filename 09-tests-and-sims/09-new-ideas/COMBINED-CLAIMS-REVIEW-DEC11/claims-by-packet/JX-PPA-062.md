# JX-PPA-062 - AI vision change-gate that holds the scene until change, with required safeguards

Folder: packet-385-ai-vision  
Phase 3 combined claim set, Fri Dec 11, 2026 (PT). Draft for the review; nothing filed or signed.  
Claims: 24 (independent 2: 1, 18; independent-form claims that refer to another claim 1: 20; dependent 21)  
Spec 11 pages + drawings 7 sheets = 18 pages

Build chain in the claims:
- Tier 1, today's equipment: claims 21 (plug-in on an ordinary computer, whole-frame differencing, commercial model, blur before storage)
- Tier 2, intermediate upgrades: claims 23 (per-task criterion, redaction before data leaves the device), 24 (local accelerator, incremental scene), 5-9
- Tier 3, most advanced: claims 3, 22 (built-in form; the computing units)

Changed or added in Phase 3: claims 21, 23, 24

## Claims

1. A system for visual perception by an artificial-intelligence system, comprising: a visual input configured to supply video or live visual data; a change-detection stage configured to compare the visual data with a retained reference and to produce a change measure; a frame-selection stage configured to hold a current scene representation while the change measure is below a criterion and, when the change measure meets the criterion, to select frames or regions of the visual data that changed, the frame-selection stage forwarding to the perception model only the changed frames or regions and carrying unchanged regions forward from the held scene representation; a perception model configured to produce an updated scene representation from the selected frames or regions; a control layer configured to receive the scene representation and to use it in reasoning or action; and a safeguard stage comprising a privacy-by-design safeguard, a no-military-use safeguard, a deepfake safeguard and a limited-surveillance safeguard, the safeguard stage acting on the selected frames or regions before they reach the perception model or before data leaves control of a user, wherein the system is configured to withhold the scene representation from the control layer unless each of the four safeguards is active.

2. The system of claim 1, wherein the perception model is a plug-in module that the control layer calls through an interface when the control layer requires visual perception.

3. The system of claim 1, wherein the perception model is built into the control layer and the safeguard stage operates within a processing path of the control layer.

4. The system of claim 1, wherein the system supports both a plug-in form and a built-in form of the perception model, using the same change-detection stage and frame-selection stage.

5. The system of claim 1, wherein the retained reference is one of a prior frame, a running average, a set of region summaries, and a scene representation previously produced by the perception model.

6. The system of claim 1, wherein the frame-selection stage forwards a refresh frame after a maximum hold time even when the change measure is below the criterion.

7. The system of claim 1, wherein the criterion is set by the control layer according to a task of the control layer.

8. The system of claim 1, wherein the visual data are divided into tiles, the carried-forward unchanged regions are tiles kept in a shared scene log, and the frame-selection stage recalls a logged tile set when a returning background matches it.

9. The system of claim 1, wherein the control layer can request a full-rate view of the visual data for a period.

10. The system of claim 1, wherein the privacy-by-design safeguard redacts or replaces personal identifiers of persons not party to a session before the scene representation is formed or stored, and does not retain raw frames by default.

11. The system of claim 10, wherein the privacy-by-design safeguard causes processing to occur on a device or computer under control of a user where available, and limits data sent to remote computing resources to redacted selected frames or regions.

12. The system of claim 1, wherein the no-military-use safeguard comprises at least one of a license condition limiting use to civilian purposes and a refusal of tasks that identify, track or target people or equipment for use in weapons or armed conflict.

13. The system of claim 1, wherein the deepfake safeguard comprises refusing to generate or alter likenesses of real people, and checking provenance information of incoming visual material before applying a detector for synthetic or manipulated material.

14. The system of claim 13, wherein material of unknown or synthetic provenance is labelled as such in the scene representation.

15. The system of claim 1, wherein the limited-surveillance safeguard restricts operation to sessions authorized by a user supplying the visual input, and prevents identification of bystanders by biometric features and tracking of individuals across separate sessions.

16. The system of claim 1, wherein the system is configured such that a safeguard cannot be disabled by content of the visual data or by ordinary instructions to the control layer.

17. The system of claim 1, wherein the stages run on a device of a user, on a computer under control of the user, on remote computing resources with the safeguard stage running before data leaves control of the user, or a combination thereof.

18. A method of visual perception by an artificial-intelligence system, comprising: receiving visual data; computing a change measure against a retained reference; holding a scene representation while the change measure is below a criterion; when the change measure meets the criterion, selecting changed frames or regions and carrying unchanged regions forward from the held scene representation; applying a privacy-by-design safeguard, a no-military-use safeguard, a deepfake safeguard and a limited-surveillance safeguard to the selected frames or regions before they reach a perception model or before data leaves control of a user; updating the scene representation with the perception model using the selected frames or regions; and providing the scene representation to a control layer only if each safeguard is active.

19. The method of claim 18, wherein the perception model is called by the control layer as a plug-in, and the method further comprises the control layer using the scene representation to compare scenes over time or to answer questions about the visual data.

20. A non-transitory computer-readable medium storing instructions that, when executed by a processor, cause the processor to perform the method of claim 18.

21. The system of claim 1, wherein, in a first build stage using today's equipment, the system is in a plug-in form on an ordinary computer, the change measure is whole-frame differencing against the prior frame with a fixed criterion and a refresh timer, the perception model is a commercially available multimodal model, and the privacy-by-design safeguard blurs faces and plates before storage with session-only retention.

22. The system of claim 1, wherein the stages run on the computing units of the incorporated applications, with the safeguard stage on the user side of any link.

23. The system of claim 8, wherein, in an intermediate build stage, the criterion is set by the control layer per task and redaction occurs before any data leaves the device.

24. The system of claim 11, wherein the perception model runs on the user's own device or local computer with an accelerator and forms the scene representation incrementally.
