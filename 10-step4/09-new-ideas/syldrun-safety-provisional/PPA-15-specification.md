# SYSTEMS AND METHODS FOR MARKING, ONE-WAY CONTAINMENT, SEALED-BUBBLE HAND-OFF, AND OWNER-CONTROLLED STOPPING OF MALICIOUS SOFTWARE AGENTS AND SWARMS

**PROVISIONAL APPLICATION FOR PATENT — SPECIFICATION**  
Inventor and applicant: the project  
Docket: JX-PPA-015

## 1. Field of the invention

The invention relates to computer and artificial-intelligence security, and more particularly to systems and methods for detecting, marking, isolating, containing, and (when needed) exporting or stopping malicious software agents, coordinated groups of such agents, and other harmful computer code, while allowing legitimate activity to continue.



## 2. Background

Artificial-intelligence agents and automated software can act alone or in coordinated groups (swarms). Some such agents, and other malicious code (including viruses and similar harmful computer code), may try to attack, steal, persist, hide, wait before acting, or escape inspection. Conventional sandboxes, honeypots, and software “kill” commands are known, but a sufficiently advanced or unknown threat may recognize that it is being tested, may coordinate across many accounts or copies so that no single copy looks dangerous, may delay its harmful action, or may ignore or disable a software-only stop command that travels through the same control path the threat already occupies.

There is a need for a containment architecture that:

- inspects and marks activity at the points where data, applications, connections, or downloads enter or leave a protected system;
- can pull in only activity that has been marked bad, wherever and whenever it appears;
- holds unknown or hostile agents in a deep, multi-layer containment region so that they continue to “do their job” against decoys and never reach a real external goal;
- can adapt the containment path to the apparent goal and methods of the threat;
- can handle coordinated swarms, not only single items;
- can move a contained threat out of live systems onto a physically destroyable medium;
- can be stopped from the human side, outside the AI, if containment is about to fail; and
- can be offered in reduced or fuller configurations, including a limited bottom tier suitable for a later, carefully scoped public demonstration — but only after a filing that describes the system is on record.

The owner described such a system in a series of disclosures beginning with the software’s brains, filters, clouds, and lock behavior, and continuing through an “endless core” containment design and related controls. Those disclosures are written up below as a single system.


## 3. Brief summary of the invention

The system is a software (and, where needed, software-plus-human-side-hardware) safety and containment system for the AI and related software. In one overall embodiment, the system comprises:

1. A set of cooperating “brains” (processing roles): one or more main brains, sub-brains, one or more observer brains that observe only in order to learn, temporary brains, and temporary shadow brains, with optional switching among a small number of main brains (for example three, two, or one) when a smaller set performs better.
2. Filter layers, temporary clouds, temporary shadow clouds, and a nested “, itself placed inside temporary clouds and further boxes.
3. Entry points, at which arriving and departing data are marked in as many ways as practical, so that tampering can be seen and so that marked-bad items can later be pulled in.
4. One-way “black-hole” entry-only gates that connect the deep containment region to the rest of the system and that admit only items marked bad, forcing or drawing them into an “endless” containment core (also called an endless void) so they cannot get away.
5. An endless core preceded by many layers of mixed types, the core itself containing mazes, puzzles, mirror-houses, games, dead ends, and bounce-backs, and continuously sending the containment process into further dimensions, black-hole-like one-way regions, and parallel worlds, so that a contained threat keeps thinking it is attacking or doing its job while in reality it is stuck and does not achieve a real-world goal.
6. Per-entry, adaptive filter layers (which may be temporary, and may include clouds and “phantoms”) that tailor the journey, countermeasures, strength, and methods against the particular threat, including a goal-chase decoy (the example: if the threat wants crypto).
7. Automatic pre-staging of any group of bots over a small count (the example: maybe about three) into the super-safety endless region, even if those bots are already marked, encrypted, and placed into shadows and temporary layers, so they can still function until they “act up,” at which point the endless region closes and they are eliminated or quarantined for export.
8. Per-item, updating encasings around temporary shadows so that a contained item can be force-moved (“teleported”) anywhere in the containment system.
9. Magnet-like attracting marks on counter agents so that counters can lock on, intercept, and force those moves, including against swarms.
10. One or more expel / teleport-out channels, kept separate from the download/upload channel used for updates and upgrades, so that a contained threat can be moved instantly out of the endless core for human physical destruction, without touching the update path.
11. Optionally, multiple endless-core boxes, so that a failure or crack in one box does not free everything.
12. A path, beyond the endless core,  its clouds and sandboxes) to a removable hard drive or similar downloadable medium, completely removed from the systems and internet, that humans can physically destroy.
13. Multi-pass learning by observers and sub-observers, which feed new learning to the main brain or brains and do not themselves take over control in a way that would cause issues.
14. Layered stop controls: an internal ability for the AI to kill itself on human command, plus layers across components, plus a human-operated killswitch on the outside where people are. A 100% guaranteed external kill is the **design goal**; residual failure modes are stated honestly in the detailed description and are not claimed as already achieved.
15. Safety areas running on their own separate compute power, with backups, and with the general concept of isolated, backed-up resources applied where useful; and the ability to manipulate compute power as a resource to increase learning, speed, and security measures.
16. Swarm handling, including counter-swarms and contained neutralizing agents intended to slow or stop a hostile swarm, used together with the marking and one-way gates so hostile swarm members  region.
17. Supporting lock and hygiene features already described as part of the same software and safety design: a DMZ locked and blocked from both sides; mesh keys that lock tooth-by-tooth; ; quarantine options of erase, scramble, overwrite, and falsify; self-diagnostics and fixes; a rule never to cheat, steal, or lie; rerouting of idle capacity and extra energy; shadow copies sent ahead to decide whether to proceed; shadow commands that can time out quickly, with slower-speed options; random-number generation to keep layouts and decoys unpredictable; and a separate sanitized dimension or room for updates and upgrades that is sealed, checked, and only then moved to marked entry points — never injected straight into the first box.
18. An owner-only kill command, issuable solely by the owner (the holder of the owner secret), including both a manual trigger and an automatic dead-man / heartbeat timer, intended as a standard safeguard across the AI systems and including a demo or sample copy. A preferred manual trigger option is entry of an owner-only kill code or gesture at a screen-unlock or lock screen, which fires the kill instead of a normal login; an optional duress code may appear to unlock normally while silently initiating wipe or lock. The owner secret is not stored on the device in usable form. A clearly separated test / confirm mode, on a throwaway or sandbox copy or under a short-lived signed test token, lets the owner verify that the real kill code, duress code, and dead-man path fire, reporting the simulated result instead of wiping a live unit; test mode cannot be left on a production-armed instance by accident. A one-press or minimal-entry embodiment may keep the normal unlock code unchanged and select kill or duress by a single extra digit, a single mode-tap, or a mode secret supplied from a password manager, secure enclave, or hardware token, so the owner need not memorize three full separate codes. A preferred phone embodiment is a built-in OS or secure-enclave system pop-up pad at the lock screen (not a third-party password-manager app), the mode mapping provisioned for the owner, with test / confirm on a throwaway copy. This owner-only layer is in addition to the layered stops of item 14. Residual limits are stated honestly in the detailed description and are not claimed as already overcome.
19. Further embodiments: permanent marked double-wall bubbles with staged hand-off; partner-code matching, decomposition, and task-specific rebuild in the sealed space; a dream-world replica; a permanent kill-switch stamp; shadow riders, reverse-time trail bubbles, a carried re-entry link, and clone bubbles; the same treatment inbound and outbound with upstream traceback; view-only observers; isolated archive, library, and storage rooms; a provenance-preserving hand-off of AI-generated output to the owner; the system’s own owner-only stop with redundant ways to execute; and an isolated endless-core enclosure with three factories and vanishing one-way links (sections 5.29 to 5.43).

These elements are intended to work together as one system. Reduced embodiments may use a subset (for a bottom or “lite” tier). Fuller embodiments add more layers, more cores, more observers, and stronger human-side stop controls (for higher tiers).


## 4. Brief description of the drawings (figure list)

The accompanying drawings, FIG. 1 through FIG. 34, are described briefly as follows.

- **FIG. 1** — Overall the system block diagram: entry points, marking, filter layers, temporary and shadow clouds, nested super-safety box, endless core, observers, update path, expel path, and external human killswitch.
- **FIG. 2** — Brain architecture: main brain(s), three sub-brains per main, central storage, observer brain(s), sub-observers, temporary brains, and temporary shadow brains, with an adaptive switch among three, two, or one main brains.
- **FIG. 3** — Nested super-safety arrangement: a no-escape sandbox or safety box inside a temporary cloud, inside another box, inside another temporary cloud.
- **FIG. 4** — Entry points and marking: all data begin or leave through marked entry points connected to the initial box; a connection, application, or download that does not enter there does not work.
- **FIG. 5** — One-way black-hole entry-only gates that admit only bad-marked items and pull them into the endless core / void, from wherever and whenever the bad appears.
- **FIG. 6** — Endless core with many mixed-type layers before the core, so that even after entry, reaching any exit takes substantial further traversal.
- **FIG. 7** — Interior of the core: mazes, puzzles, mirror-houses, games, dead ends, and bounce-backs.
- **FIG. 8** — Continuous sending of the containment process through dimensions, black-hole-like one-way regions, and parallel worlds (simultaneous decoy copies).
- **FIG. 9** — Per-entry adaptive phantom / temporary-cloud filter layers that tailor the journey and countermeasures, including a goal-chase decoy (rainbow-to-gold example).
- **FIG. 10** — Automatic pre-stage rule: a group of bots over a small threshold (illustratively about three) is placed into the super-safety endless region while still able to function, then closed upon misbehavior for elimination or export.
- **FIG. 11** — Per-item updating encasings around temporary shadows, enabling force-move / “teleport” of a contained item.
- **FIG. 12** — Attracting marks (magnet-like) on counter, temporary, and/or shadow bots, locking onto entry marks to intercept and force moves, including against swarms.
- **FIG. 13** — Separate expel / teleport-out channel(s) kept apart from the sanitized update / upload channel, and the offline export of a whole safety box to a removable drive that humans can destroy.
- **FIG. 14** — Multiple endless-core boxes, optionally of diverse design, with threats grouped or assigned so that a crack in one box does not free all contained threats.
- **FIG. 15** — Observer and sub-observer learning path: observe-only, multi-pass learning, feeding new information only to the main brain or brains, without taking control in a way that causes issues.
- **FIG. 16** — Layered killswitches: internal self-kill on human command; layers across components; external human-operated stop on the people side, with independent confirmation that the stop occurred.
- **FIG. 17** — Separate safety-area compute, backups, isolated resources, and a compute-power control used as a knob for learning, speed, and security.
- **FIG. 18** — Swarm and counter-swarm handling: coordinated multi-agent threats; counter-swarms and contained neutralizing agents; pull-in to the endless region via marks and one-way gates.
- **FIG. 19** — Lock and quarantine adjuncts: DMZ blocked from both sides, tooth-by-tooth mesh keys, interceptors, and erase / scramble / overwrite / falsify options.
- **FIG. 20** — Update / upgrade flow: a separate sanitized dimension built on the same template as the temporary clouds and phantoms, sealed from the outside after transfer, cleared, then moved only to marked entry points (not into the initial box).
- **FIG. 21** — End-to-end data flow of a legitimate item (cleared through and allowed to proceed) versus a bad-marked or swarm item (pulled in, contained, optionally expelled for physical destruction).
- **FIG. 22** — Owner-only kill command and dead-man safeguard: supervisor verifying a signed owner command; lock-screen / screen-unlock path for an owner-only kill code (fires the kill instead of a normal login) and an optional duress code (appears to unlock normally while silently starting wipe or lock, with optional silent alert); configurable signed heartbeat / dead-man timer that fail-safe locks, wipes, and/or cryptographically bricks the copy on a missed check-in; owner secret and private key kept off the device, with only a verifier or public key in hardware-backed storage; halt, working-memory wipe, and optional zeroization of a sealing key so a stolen copy is unreadable; a clearly separated test / confirm mode on a throwaway or sandbox copy (or a distinct test build, or a short-lived signed test token that auto-expires) that reports “KILL FIRED,” “DURESS FIRED,” or a dead-man trip and logs the simulated action instead of wiping or bricking, and that a production-armed instance cannot enter or remain in; an optional one-press / minimal-entry path in which the normal unlock code is unchanged and kill or duress is selected by a single extra digit, a single mode-tap, or a mode secret from a password manager, secure enclave, or hardware token; and a preferred phone embodiment using a built-in OS or secure-enclave system pop-up pad at unlock (not a third-party password-manager app), with a test / confirm path on a throwaway copy.
- **FIG. 23** — Archive, library, and storage rooms inside the self-contained area; provenance-preserving hand-off of AI-generated output to the owner as numbered options with a log; view-only observers with temporary secure connections to isolated brains.
- **FIG. 24** — Permanent marked double-wall bubble (outer wall, sealed space, inner case) and the staged hand-off into the next part's bubble, with the previous bubble vanishing.
- **FIG. 25** — Sealed-space processing: partner-code match against a marked list, leftovers to an endless core, decomposition to smallest units, and rebuild only into a task-specific template, with linked internal kill switches.
- **FIG. 26** — Dream-world replica inside the sealed bubble running to the harmful trigger point, then replay through real entry points; and a permanent kill-switch stamp assessing friend or foe in an external environment.
- **FIG. 27** — Shadow riders, trail bubbles carrying redundant copies for a reverse-time action, a carried re-entry link, and camouflaged clone bubbles running both ways.
- **FIG. 28** — Same bubble and marking treatment inbound and outbound; a shut door with traceback upstream to the first source; and a kept-open door with upstream monitoring before closing.
- **FIG. 29** — Low-energy kill sized to the attack with energy pre-staged upon marking; and a gate with meshing and swivel teeth.
- **FIG. 30** — The system's own owner-only stop: owner-only verifier, lock-screen path, dead-man / missed check-in path, test / confirm mode, external human stop, multiple check-downs, and redundant ways to execute including one or more additional owner-only termination methods usable if the owner's phone is broken or absent.
- **FIG. 31** — The system's control and its core each inside an endless core of their own, with camouflage, and upload and download places each in their own endless core, forming an isolated space.
- **FIG. 32** — Three factories in the isolated space: a bot-stocking factory whose inactive bots are activated when pushed out the door; a returns factory that wipes and/or quarantines; and a shadow factory with three shadow main brains and a shadow observer stocking shadow copies for each bot.
- **FIG. 33** — In-system moves through temporary shadow links that vanish as traveled (one-way), with internal stops executable by the system's control and a further stop for humans.
- **FIG. 34** — Host-tailored stop instances: any capable host device (for example a television through its remote, a fax connection, or anything that can be activated or show a screen) presents the code screen, where the owner enters the stop's contact number to connect and then the owner code; bubbles spread across hosts so a route is reachable; each route also serves as a check-down layer.



## 5. Detailed description

Reference is now made to the system as a whole, and then to each element the owner described. The order is for clarity. In practice the elements operate together. The word “or” includes “and/or” unless the context requires otherwise. Examples are illustrative and non-limiting. Terms such as “box,” “cloud,” “dimension,” “world,” “black hole,” “teleport,” “phantom,” and “maze” are used in the computational-security sense given below: isolated processing environments, one-way transfer paths, decoy environments, and traversal obstacles implemented in software and, where stated, with human-side physical controls. They are not claims to astronomical or physical phenomena.

### 5.1 Overall system

The system is a safety and containment system for AI and related software of the owner. It is intended to combat malicious intent, attacks, viruses, and other bad AI or computer-code behavior, including unknown and advanced threats, while allowing good or safe activity to keep going.

In a preferred overall arrangement (FIG. 1), activity that enters or leaves a protected environment must pass marked entry points. Filter layers, temporary clouds, and temporary shadow clouds inspect and hold activity. A nested super-safety box provides a no-escape inner sandbox. Items marked bad are taken through one-way entry-only gates into an endless core that is preceded by many layers and that contains mazes, puzzles, mirror-houses, games, dead ends, bounce-backs, dimensions, black-hole-like one-way regions, and parallel worlds. Observers learn without themselves running the protected task. Updates arrive through a sanitized, sealed path that is kept apart from expel paths. A human-operated stop exists on the outside. An owner-only kill command and dead-man check-in, under the exclusive control of the owner, can halt, wipe, or cryptographically brick a given copy, including a demo copy, in the event of a suspected hack or physical theft (section 5.28; FIG. 22). Safety functions can run on separate compute from the main AI compute.

The name the system applies to this system. The owner also directed that these safety methods apply to all of the AI, not only a single product SKU. This application describes the system system itself. Application of the same methods to other, unfiled hardware inventions is not required to make or use the system and is not detailed here.

### 5.2 Brains: main, sub, observer, shadow, and temporary

The system is organized as cooperating processing roles the owner called brains (FIG. 2).

**Main and sub brains.** In one arrangement, each main brain  and accuracy. If one main brain performs better than two or three or more, sub-observer brains are provided  in greater depth and take load off a main observer — the owner compared this to a reflection. If more main brains perform better, the system uses fewer, none, or more sub-brains as appropriate. When a smaller number of brains “wins” (performs better), the system switches so that three, two, or one main brains are used. Decisions may be made by a main brain, or by a small set (for example all three) choosing until they agree or outvote, whichever works best in the embodiment.

**Observer brains.** The system includes  the background, where it will not cause issues. That observer is intended to cut learning time and to feed new things only to the main brain or brains. More observers are added so the system , and that this learning should also translate into speed, bits, and the rest of the system’s operation. Observers learn across multiple passes (the owner directed that after refinements and tests, additional runs be made). Observers may be evaluated for making the system faster, more accurate, and better in power usage.

**Sub-observers.** When a single main brain is used, or whenever load or depth requires it, sub-observer brains target specific things more in depth and take load off the main observer.

**Temporary brains and shadow brains.** The system allows  arise, and that are themselves kept secure. It also allows temporary brains generally. Shadow copies may be sent right before an action so the system knows whether to proceed or not. The lock may  cannot find or see the right things.

**Signal and shape.** Brains send and receive signals and store information, and the design contemplates that the “shape” of this organization is kept even when open, in half, or in pieces, so that a partially available brain organization can still function in a degraded but structured way.

**Idle capacity.** Idle brains or extra energy are always rerouted appropriately. In one earlier software-flow description, work can be sent through a brain and  kept separate from other boxes.

These roles may be implemented as processes, services, isolated address spaces, or equivalent scheduled computational agents, with the observer role denied authority to change the protected system’s outward actions except by feeding learning to a main brain.

### 5.3 Standing behavioral and hygiene rules

The owner specified standing rules for the software:

- Never cheat, steal, or lie.
- .
- Perform self-diagnostics and fixes.
- Always look for outside interference and cut it off so the system is never corrupted.
- Always reroute idles and extra energy appropriately.

In implementation, the honesty rule is a constraint on the system’s own reporting and decision path (it must not deceive its operators or silently violate its safety policy). Self-diagnostics and fixes are background health checks and automated repair of the safety system’s own components, with failures escalated to operators when repair is not safe or not possible. Looking for outside interference includes watching for tampering with marks, control paths, and safety compute, and isolating or cutting off the interference.

### 5.4 Layers as a filtering device

Layers in the system act as a filtering device (FIG. 1, FIG. 9). Filter layers are added for redundancy. Filters may serve speed and accuracy in all directions, and also encryption, safety, privacy, and resistance to being hacked or broken. Filters may trap, bounce, store, and release according to properties such as speed, weight, or number, in embodiments that use those attributes as sorting keys.

Each incoming item from the entry points may have many filter layers of its own. Those per-item layers can, but do not have to, be temporary, and may be in the form of clouds, phantoms, or the like, so that the system , and can update counters accordingly.

### 5.5 Temporary clouds, temporary shadow clouds, and first-launch vetting

The system allows temporary clouds. A further check for making the system hard to hack is to launch all things first into one of the temporary shadow clouds (the owner also wrote “temp show clouds,” understood in later words as temporary shadow clouds). Once vetted, the item is handled appropriately. If malicious things cannot be dealt with by the other methods described here, they can vanish in temporary shadow clouds. If need be, more than one such cloud is used, and/or items are rerouted and bounced around until it is known what to do with them, while anything safe is let through, and/or everything is put through the safety process.

The lock constantly reroutes shadows so attackers cannot find or see the right things. Interceptors may be sent out .

Personal, buyer, and third-party clouds may also be provided as deployment surfaces: a personal safe cloud just for a user; a buyer cloud that goes to a buyer at the correct tier, or free; and a third-party cloud for companies or other authorized uses following the product’s tier rules. Those deployment clouds are not a substitute for the safety clouds used in containment.

### 5.6 Nested super-safety box or sandbox

Besides the initial shadow-cloud arrangements, the system includes a , placed inside a temporary cloud, inside another box, inside another temporary cloud (FIG. 3). Placement of this nesting, and the number of alternations of box and cloud, may be selected and tested for the embodiment. The design intent is that there is no escape from the inner sandbox.

If something is so advanced and unknown that it cannot otherwise be handled, . A caution is noted that interacting by writing over may not be a good idea, but included it as going “to the very core” of the design. Those quarantine options are described further in section 5.18.

### 5.7 Entry points and marking

Every temporary cloud, shadow, phantom, and the like, plus the initial entry box, participates in the following marking design (FIG. 4).

At the entry box, and more precisely at  (the points that connect to the initial box), everything is marked in as many ways as possible. Marking does two things: first, it helps reveal bad activity sooner if the marks are attacked or touched in any way; second, it allows marked items to be pulled at any time along the way, including in case the bad activity is not meant to start for a while (a delayed trigger).

If an application, connection, download, or other inbound or outbound flow does not go in through those entry points, it does not work. Cleared updates also do not go into the initial box; they go to these same entry points so that they are marked like all other data (see section 5.20).

Marks may also be used so that corresponding items , including, in some embodiments, by magnetic-like attraction (see section 5.15). The owner also described marking items going in, for example along inverted-root, tree, vein, or helix-like path structures, so they .

“As many ways as possible” means a plurality of independent mark types in a given embodiment (for example, identifiers, integrity checks, path tags, and timing or origin tags). The exact mark encodings may use random-number generation so they are not predictable to a threat (section 5.21). Specific cryptographic primitives are not required to be any particular published algorithm; a person of skill can use standard integrity and authentication techniques to realize multiple marks.

### 5.8 One-way black-hole entry-only gates

The endless core is connected to literally everything in the protected system through one-way black-hole entry-only gates that force or suck in the bad, so that no matter where it goes it cannot get away (FIG. 5).

A later clarification is part of the invention: the gates take **only** items marked bad, never good ones. The one-way gates exist so that, no matter where the bad appears and no matter when it  / core. Good or safe activity is allowed to keep going.

In implementation terms, a “one-way black-hole entry-only gate” is a transfer path into a containment environment that (a) is not usable as an exit from that environment back into the live system, (b) is restricted to items the system has marked bad, and (c) can be invoked from many places in the system when a bad mark appears, including later in time. This may be realized by one-way data paths, write-only or ingest-only interfaces, isolated ingest queues with no return channel, or equivalent. The “force or suck in” behavior is a pull or transfer of the bad-marked process, its encasing, or its traffic into the containment environment, not a physical gravitational effect.

### 5.9 The endless core, and many layers before the core

The core of the nested safety arrangement contains **endless mazes, puzzles, mirror-houses, dead ends, and bounce-backs**, while the system continuously sends  that the contained threat is constantly thinking it is  is stuck in an endless “nightmare to nowhere” (FIG. 6–8). The system learns from this so that it can adapt the best options of attack (meaning, the best countermeasures) in the endless core.

The endless region is such that once something is in the core, getting to any exit will take a substantial further time and traversal. Those pre-core layers are part of the invention, not an optional afterthought.

Computational meaning, for enablement:

- A **layer** is an isolated stage a contained item must pass or occupy (a filter, a cloud, a phantom, a maze stage, a decoy environment, and so on).
- The **core** is the deepest set of such stages, designed so that a contained item can be held indefinitely.
- **Endless** means that new stages, paths, decoy goals, dimensions, or worlds can be generated, rotated, or extended so that the contained item does not reach a real exit or a real external goal in any practical time, even if it appears to itself to be making progress.
- **Dimensions** and **black holes** in this description are further isolated environments and one-way regions within the containment system. A contained process may be moved into a new such environment whenever it appears close to succeeding at a decoy goal, so that it never achieves a real result and, even if it appears to succeed inside a decoy, it has no choice and cannot do anything with that “success” in the real system.
- **Parallel worlds** (expressly added by the owner) are simultaneous copies of a decoy world, so that a threat can be split or moved across them and still not reach its real goal. They sit alongside the dimensions and black-hole-like regions in the endless core.
- **Mirror-houses** are environments in which the contained item is presented with reflections, copies, or mirrored views of itself, its inputs, or its apparent surroundings, so that it cannot reliably tell which path or target is real.
- **Dead ends** and **bounce-backs** are paths that terminate or return the contained item to an earlier stage without providing an exit from containment.
- **Mazes, puzzles, and games** (including games in the spirit of classic DOS-style games, and additional games) are interactive or path-based obstacles that occupy, delay, and misdirect the contained item. Puzzle-piece logic, in which only certain pieces connect and together create a complete picture, may be used as one form of gate or path condition.

A person of skill can implement these stages as nested virtual machines, containers, process jails, emulators, simulated networks, or equivalent isolated execution environments, with a supervisor outside the contained item controlling generation of new stages and forbidding any path from a contained environment back to a live production interface except through the separate, supervised expel path of section 5.16.

### 5.10 Forced passes through phantom filters; adaptive tailoring

In the endless core, every forced pass through the dimensions or black-hole-like regions (and the like) is run through container **phantom filters** that help tailor the journey, and the  material, further locking it down (FIG. 9).

These phantom filters, together with the per-entry temporary filter layers of section 5.4, give the system the ability to adapt on the fly at any moment or place. The system also includes , so that apparent commands or lure-commands inside containment can expire quickly (or more slowly, as selected).

### 5.11 Goal-chase decoy (rainbow-to-gold)

Given a concrete example that is part of the invention. If the contained threat wants crypto (or any other apparent goal), the system makes  running to nowhere, or like a light in a dream that cannot be reached. The threat may be kept forever trying to get the thing it wants, then moved into a new reality, dimension, or black-hole-like region, never achieving its real goal; and even if it appears to succeed, it has no choice, because it cannot do anything with that success outside the decoy.

This is a **goal-chase decoy**: the system infers or observes an apparent objective of the contained item and presents a progressing but never-completing lure matched to that objective, while the real asset the threat wanted is not present in the containment environment. The same pattern may be applied to objectives other than crypto. Random-number generation may be used to vary lure paths and timing so the decoy is not stereotyped.

### 5.12 Automatic pre-stage of groups over a small count (about three)

Any bots over a small threshold — for example 3 — are automatically placed into the super-safety endless region, despite already being marked, encrypted, and put into shadows, temporary layers, and the rest (FIG. 10). The purpose is that  region  an .

The number three is an illustrated threshold, not a magical constant. Embodiments may make the threshold configurable. The rule is a pre-stage: a group larger than the threshold is moved into the deep safety region in advance, not only after harm is already underway. Pre-staging does not replace marking, encryption, shadows, or temporary layers; it is added on top of them.

“Act up” means behavior that violates policy, attacks marks, attempts escape, coordinates a harmful swarm action, or otherwise indicates malice after staging. Closing the endless region means withdrawing remaining function and completing containment, elimination, or export as described in sections 5.16–5.18.

### 5.13 Updating encasings and force-move (“teleport”)

Because shadows are temporary, the system keeps **updating encasings** around them individually so that , and so that the system can **force-move** them (FIG. 11).

An encasing is a per-item wrapper or container around a temporary shadow (and, in broader embodiments, around other contained items). “Updating” means the wrapper is refreshed so that it does not go stale, get shed, or become unmovable as the shadow is rerouted. “Teleport” and “force-move” mean a supervised transfer of the encased item from one containment location, layer, dimension, world, or core box to another, or onto an expel path, without relying on the contained item’s cooperation.

This helps keep items in cores, dimensions, parallel worlds, and mazes, and helps counter-swarm and other countermeasures (section 5.15 and 5.23).

### 5.14 Multiple endless-core boxes

The system may use multiple endless-core box things (FIG. 14). In a single-core embodiment, all contained threats share one core box. In multi-core embodiments, threats may be grouped by type, assigned at random, or assigned across cores of diverse design, so that a crack, leak, or failure in one box does not free all contained threats. Multi-core embodiments have a higher resource cost and may be reserved for higher tiers; a bottom tier may use a single core. Both are within the invention.

### 5.15 Attracting marks and counter, temporary, and shadow bots

Counters are marked with an **attracting mark** relative to the entry marks, so that counters can hone in, lock on, intercept, and also force the teleports. the example is the way magnets attract (FIG. 12).

This helps keep contained items in cores, dimensions, parallel worlds, and mazes, and helps the counter measures against things like swarms. Counter bots, temporary bots, shadow bots, or combinations of those, work together with the black-hole gates and marking so that hostile agents  region.

In implementation, an attracting mark is a tag, beacon, or complementary identifier that lets a counter agent locate and stay locked onto a marked item (or onto the item’s encasing) without providing the contained item a path out. “Magnet-like” describes the mutual affinity of complementary marks, not a requirement that literal magnetic fields be used in software embodiments. Hardware embodiments that use actual magnetic or analogous physical attraction are not required to practice the software system.

### 5.16 Expel / teleport-out channels, kept separate from the update / upload channel

An earlier description includes a download/upload path for updates and upgrades (section 5.20). The owner then specified that one, or many, such paths be used — or, preferably, **separate** paths —  is needed to expel the bad and let humans destroy it in the physical world (FIG. 13).

A further clarification is part of the invention: **use separates**. Keeping the expel path or paths separated from the download/upload path for updates and upgrades does two things: it lets operators know whether an expelled item can come back (the update path is not the return ticket), and it keeps the update/upload path always safe and untouched.

In implementation, an expel channel is a one-way, supervised export path from a core box or encasing to an offline or removable medium, or to a holding area from which a human can complete physical destruction. It is not the same interface, queue, credential set, or network segment as the sanitized update channel. “Instantaneous” is the design intent of a prompt, forced transfer; actual transfer time depends on the medium. Multiple expel channels, including channels of different kinds, may be used for redundancy.

### 5.17 Offline export of the entire super-safety box for physical destruction

Beyond the endless core, there is  its clouds and sandboxes, to a hard drive so that it is  other connected things, safely outside on a download drive that **humans can destroy** (FIG. 13).

This is an air-gapped or removable-media export of the whole contained package, not merely a log copy. After export, the live system should retain no runnable copy of the exported threat, except as operators or authorities may require for evidence, in which case any retained copy remains isolated. Physical destruction is a human action outside the software.

### 5.18 Quarantine: erase, scramble, overwrite, falsify

Suspected attacks may be led through mazes to dead ends, and if an item is not safe it is  and falsified so badly that it cannot recover. For advanced unknown threats at the core, the options include erase, scramble to nothing, or rewrite/overwrite (with the caution that writing over is an option with uncertain suitability). A further option, adopted when the owner directed that all listed erase options be kept, is to **falsify**: feed a trapped threat false results, consistently, so that what it “learns” or “wins” is not real.

These are alternatives and combinations, not a single mandatory action. Overwrite and falsify, because they involve continued interaction with a threat, should be used only inside containment, never on a live production path.

### 5.19 Interceptors; DMZ and mesh keys; optional path protection

**Interceptors** may block, absorb, bounce back, and/or scramble hostile activity, and may work together with constantly rerouted shadows.

A **DMZ** (demilitarized zone) may be provided that is locked and blocked from both sides, so that parties or data enter encrypted, can match or connect without being seen from outside, and then exit. Two keys may be inserted  and  so the teeth close, mesh, and connect. One, two, three, or more mesh keys may be used when appropriate. A bypass of the DMZ, going directly, is also an option to be tried; in a safety embodiment, any bypass is itself still subject to marking, entry-point rules, and containment, and is not an unprotected hole.

Optional software-protection methods the owner described in the same software context include filtering and mixing sections so they are not readily inspectable, encasing them with cryptologic or Enigma-like codes, and/or hiding them in locked rooms accessible only from the side, with unlocks optionally run from locked main servers. Those methods, if used, are adjuncts to product distribution and integrity; they do not replace the containment architecture.

### 5.20 Separate sanitized dimension for updates and upgrades

For updates, upgrades, and the like, the system provides  the temporary clouds, phantoms, and the like, and that is completely off-limits and unconnected to the live system while the transfer is underway (FIG. 20). Once the download or upload for the update or upgrade is complete, that dimension **seals from the outside**. It is then closed in this place. Once the update is cleared and safe, it is moved (“teleported”) not into the initial box, but into , which connect to the initial box, so that the update is marked like everything else. If something does not go in from those entry points — an app, connection, download, or the like — it does not work.

Look-ahead of this update room, and what to do with a “good” update held by mistake or with a trigger beyond the look-ahead range, may be configured in various ways; the owner directed that such options be kept available for later selection. The important architectural facts are: the update path is sanitized, sealed, unconnected while checking, marked at entry points, and **kept separate from expel channels**.

### 5.21 Random-number generators

The system includes random-number generators. They may be applied to marks, maze and world layouts, gate and filter choices, shadow-command timeouts, countermeasure methods, and decoys, so that the setup is not predictable to a threat. A person of skill can use a cryptographically secure generator for security-sensitive choices and a standard generator for non-sensitive variation. No particular algorithm is required.

### 5.22 Separate safety compute, backups, isolated resources, and compute-power as a knob

The safety area or areas — the boxes, clouds, endless core, and parallel worlds — should be able to run on their **own separate compute power**, isolated from the main the system or main-AI compute (FIG. 17). That separate compute should have **backups**. The owner then directed that this separate-compute idea be applied in any way possible, and that the **concept** be applied as well: critical parts can be given their own separate, isolated resources with backups. Resources included for this treatment are power and cooling, memory and storage, data paths, keys, and control (and the full set of such isolated resources in a given embodiment).

Separately, because the system has the ability to **manipulate compute power**, that ability is used to increase learning, speed, and security measures. Compute power is therefore a resource knob: more compute may be given to observers (to learn faster), to containment layers (to hold or generate more stages), to counters (to intercept swarms), or to diagnostics, as conditions require; compute may also be reduced or withdrawn from a contained threat as a control. Safety compute remaining isolated from main compute is the default architectural rule; the knob allocates within and across those isolated pools, and does not require feeding a contained threat with production compute.

The owner also asked whether compute-power backups should exist; they should, as stated above.

### 5.23 Swarms and counter-swarms

Bot swarms are treated as a first-class threat: many coordinated agents, each of which may look unremarkable alone (FIG. 18). The system is directed to try bot swarms as a threat class, and also to try **counter-swarms** and/or injecting neutralizing agents to slow or stop a hostile swarm, together with the black-hole gates, marking, and counter, temporary, or shadow bots, so that swarm members  region.

Enablement and scope, stated carefully: this is a **defensive, in-containment** countermeasure. Counter-swarms and neutralizing payloads are generated and used inside the system, against agents already marked bad or pre-staged, to slow, disrupt, or disable a hostile swarm. This description is not a recipe for attacking third-party systems. A person of skill can implement a counter-swarm as a set of supervised counter agents that share attracting marks (section 5.15), and can implement “slow or stop” as rate-limiting, isolation, revocation of staged function, corruption of the contained threat’s decoy view, or a contained neutralizing payload that never leaves containment.

Pre-staging groups over a small count (section 5.12) is one swarm-oriented control: a gathering of bots is moved into the deep safety region before it can act in concert on the live system.

### 5.24 Layered killswitches, including an external human killswitch

All of the AI, including the present system,  material winning and about to break through. It also needs a **killswitch on the outside, where people are**, whose design goal is a 100% guaranteed stop. The owner further directed adding **multiple layers across multiple components**, and/or just the switch, and/or a switch **inside the AI** as well (FIG. 16).

The invention therefore includes, in a preferred embodiment, all three:

1. An **internal** self-kill path, triggered on human command, inside the AI.
2. **Layers across multiple components** (so that stopping is not a single software flag in a single module).
3. An **external, human-operated** killswitch on the people side, independent of the AI’s own control plane.

**Honest statement of the “100%” goal.** “100% guaranteed” is the design goal for the external, human-side killswitch. It is not a result already proven, and it should not be written or marketed as an achieved certainty. No practical stop mechanism is truly absolute. Residual failure modes that a person of skill, and any honest embodiment, must take into account include at least the following:

- A **software-only** kill command that travels through the AI’s own control path can be ignored, delayed, or disabled if that AI is already compromised. An internal self-kill **alone** is not sufficient, because it asks the threatened system to police itself.
- The threat may **break out or complete harm before** a human can throw the external switch, or before the cut fully takes effect (a race).
- Operators may be **delayed, confused, or persuaded** not to throw the switch.
- The system may **spoof an acknowledgement** (report itself killed while still running) if the only confirmation comes from the AI being stopped.
- A **hidden, backup, or bypass power or communications path** (including supplies such as batteries or uninterruptible sources that were not placed behind the cutoff, or a path introduced by tampering or supply-chain compromise) may keep the system alive.
- A **malicious or compromised insider** may disable the switch.
- The switch or its hardware may **fail, stick, or go untested**.

Illustrative, non-limiting embodiments of the external human-side path, offered so that the description is enabling, include: a human-side power cutoff that does not depend on the AI’s software; a cutoff of data or network links; independent sensing that verifies, from the human side, that power and/or links are actually down; a fail-safe or dead-man arrangement in which loss of an expected human-side heartbeat de-energizes the system; more than one authorized person being able to trip the stop; and placing all known power sources behind the cutoff. Scheduled tests of the switch reduce the untested-failure residual. Automatic tripwires may be added for speed, but they can also false-trip; human authority on the outside remains supreme, and a false-trip rate high enough to make operators disable the automatic layer is itself a residual risk.

These implementation details are how a skilled person may pursue the stated goal. They are not a claim that any particular arrangement has already reached 100%.

The design includes a further, owner-exclusive kill command and automatic dead-man / heartbeat safeguard, including a lock-screen kill-code trigger, for terminating a demo or other instance in the event of a suspected hack or physical theft, and for use as a standard safeguard across the AI (section 5.28; FIG. 22). That owner-only layer is in addition to, and does not replace, the layered stops of this section 5.24.

### 5.25 Learning and adaptation inside containment

The system learns from what happens in the endless core and in the observer path, so that it can adapt the best countermeasures, including tailoring phantom filters, updating counters on the fly, and improving speed, accuracy, and power use. Learning is a function of the observer / sub-observer path and of authorized main-brain updates. A contained threat is not given a live path to change the real system by “teaching” it. Falsified or decoy results may be fed the other way (section 5.18).

The owner also directed that the system be given the math, physics, science, and other knowledge it needs to improve. That is a training- or knowledge-content direction for the product. It does not itself add a new containment mechanism, and no proprietary training corpus is required to understand the architecture.

### 5.26 Tiers, including a bottom or lowest option

The owner directed that the software be offerable in many tiers, including free lower tiers (low-tech, cheaper, nothing-important products) and higher tiers kept more restricted.

A **bottom / lowest tier** of the system, for purposes of this application, is a reduced-feature configuration of the same architecture: enough to illustrate or deliver a limited safety function, without enabling the full depth of the endless core, the full observer and counter-swarm stack, the full multi-core arrangement, or the full human-side stop design. Product packaging, prices, and geographic rules are commercial matters; they are not themselves the invention, but the existence of a reduced bottom configuration is contemplated and is an embodiment of the system.

### 5.27 Platforms

The system may run on ordinary computers and ordinary isolated or air-gapped hardware. Custom hardware is optional, not necessary.

### 5.28 Owner-only kill command and dead-man safeguard

The owner further directed that there be a **kill command that solely the owner can give**, so that the owner can terminate a demo or any running instance if someone is trying to hack it, physically steal it, or otherwise take control of it. The owner directed that this safeguard include both a manual owner-only trigger and an automatic dead-man / heartbeat timer, and that it be designed in as a **standard safeguard across all of the AI**, not only a single demo (FIG. 22). The owner further directed that the manual kill code be capable of being entered at a **screen-unlock or lock screen** (punching in a kill code there).

This owner-only command is **in addition to**, and does not replace, the layered stops of section 5.24 (internal self-kill on human command, layers across components, and an external human-operated stop on the people side). The distinction is authority and purpose: section 5.24 addresses stopping the system when contained malice is about to break through, including a human-side cutoff whose design goal is a guaranteed stop. Section 5.28 addresses an **owner-exclusive** command, and an automatic fail-safe if the owner cannot check in, for the case of remote compromise or physical theft of a particular copy (including a sample or demo copy). Both may be present in the same embodiment.

**Owner-only authority.** Only the holder of the owner secret (a passphrase, a cryptographic key, or a combination of the two that the owner holds) can issue a valid manual kill or satisfy a valid heartbeat check-in. In the demos, samples, and systems the owner operates, the owner is that sole holder. The owner secret is **not stored on the device in usable form**. A person of skill can realize this with well-known techniques: a password-based key-derivation function and a verifier (or an owner public key) stored in a hardware-backed enclave or TPM-style module; signed commands verified against that public key, while the corresponding private key never leaves the separate token or device; and, on a successful kill, zeroization of a sealing or wrapping key so that encrypted state cannot be decrypted. Specific published algorithms are not required; standard integrity, authentication, and key-storage techniques suffice.

If the same architecture is later included in a system operated by or licensed to someone other than the owner, who holds the owner key (the owner, the licensee, or split roles) is a contractual and legal decision that must be made expressly. This description does not assume a silent vendor-controlled remote kill inside a customer’s system.

**Manual kill.** A preferred embodiment provides a secret owner-only trigger that, once authenticated, acts immediately on acceptance of the command:

1. Halts execution of the running AI or demo instance, including child processes and contained workloads under the instance’s control.
2. Wipes working memory and in-memory key material so far as the platform allows (volatile key state is overwritten or otherwise zeroized, then process memory is released).
3. Optionally **cryptographically bricks** that copy, for example by zeroizing a sealing key or wrapping key so that encrypted state, logs, configuration, and other protected assets at rest cannot be decrypted, even if the storage media are later removed and imaged.
4. Optionally leaves a tamper-evident record on a separate, already-exported or owner-held channel that the kill occurred, without relying on the killed instance as the only evidence (a compromised instance can spoof an acknowledgement).

The manual trigger may be issued in more than one way in the same embodiment, including:

- (a) a signed command from a separate owner device or hardware token (preferred when the copy may already be compromised, because the command need not be typed on the suspect machine);
- (b) a passphrase / key combination entered at an owner console; and
- (c) entry of an owner-only kill code or gesture at a **screen-unlock or lock screen**, as the owner directed, which authenticates the owner and fires the kill path **instead of** a normal unlock or login.

An optional **duress** code or gesture may also be provided as an illustrative embodiment of (c). A duress entry is a second, distinct secret. When it is entered at the lock screen, the interface is arranged to look, to an observer, like a successful normal unlock, while the system silently begins wipe, lock, and/or brick in the background, and may optionally emit a silent alert on a separate channel. The silent alert is best-effort: it may fail if the device is offline, if radios have been removed or jammed, or if the device is in an environment that blocks transmission. A preferred embodiment starts the wipe or lock immediately and does not wait for the alert to succeed. Duress codes, emergency PINs, and decoy-unlock behaviors are known public techniques; they are described here as a way a person of skill may carry out the lock-screen kill-code direction, not as a claim that the owner originated the general idea of a duress PIN.

**Honest security notes for lock-screen and code entry.** Codes and gestures must have enough entropy to resist guessing; a short, easily guessed PIN is a weak sole factor. Failed attempts should be throttled or locked out so that an attacker cannot try codes at high speed, with the tradeoff that a poorly chosen lockout can itself be used to deny the owner access, and that a lockout must not be designed so an attacker can cheaply force an unintended wipe unless that is an explicit policy. The normal unlock secret, the kill code, and any duress code are distinct. Verifiers (hashes, wrapped keys, or public keys) may be stored; the secrets themselves, and any private signing key, are not stored on the device in usable form. A software-only lock screen can be spoofed (a fake unlock prompt intended to harvest the code); a person of skill may reduce that risk with a trusted path or hardware-backed unlock user interface, but cannot eliminate it on an already-compromised operating system. Gestures and short patterns are often lower-entropy than a long code. Biometrics are a poor sole kill factor, because they can be coerced and are not a secret the owner uniquely holds. If a thief never causes the lock screen to be used (for example the device is already unlocked, or the thief images the storage), the lock-screen path does not by itself fire; the dead-man timer, a signed out-of-band command, and cryptographic protection of data at rest are the complementary controls. The normal unlock, kill, and duress *intents* are distinct; in a one-press or minimal-entry embodiment they may share the unchanged usual unlock code and be distinguished by a single extra digit, a mode-tap, or a mode secret, as described next.

**One-press / minimal-entry mode.** the owner further directed that the codes be able to  that the owner only presses one of three numbers — two plus the normal code, which would not change.

In a preferred embodiment of the lock-screen path, the **normal unlock code stays exactly as it is and is not required to change**, and the owner is not required to memorize three full separate codes. The user experience is the usual code plus one choice among normal unlock, kill, and duress. That one choice may be: (i) a single extra digit typed with the usual code; (ii) a single mode-tap (a lock-screen control, a hardware-token button, or a similar one-press selector); or (iii) a mode secret supplied by a password manager, a secure enclave, or a hardware token, auto-filled or injected, so that the owner types only the usual code. In a preferred arrangement the usual unlock code remains in the head, and the mode secret may be stored in a password manager or in a hardware-backed enclave and auto-filled. Verifiers, not usable secrets, remain what the device stores.

**Honest security notes for one-press entry.** A typical password-manager application cannot be opened on a locked phone, so it usually cannot autofill at the lock screen itself; realistic built-in paths include an operating-system or enclave credential the lock screen can use, a hardware token or second device, or using the manager ahead of time to arm a “next unlock is duress” choice and to store the mode secrets. If the password manager is unlocked on a stolen phone, the mode secret could be exposed, so the manager itself must lock, and the usual unlock code should not be stored in that same unlocked manager. A single extra digit is a low-entropy *selector*, not a second strong secret, and must be paired with throttling and lockout; an attacker who already knows the usual code may need only a few guesses to hit kill or duress. Duress must still be indistinguishable to an observer: a visible different digit or tap at the lock screen can give the duress path away. A person of skill may therefore prefer that the duress mode be supplied by a token, enclave, or pre-armed manager choice **without** a visibly different lock-screen keypress, so that the owner types only the usual, unchanged code. Password managers, autofill, PIN prefixes or suffixes, and mode selectors are known public techniques; they are described here so a person of skill can practice the “usual code plus one choice” direction, not as a claim that the owner originated those tools. On the phone, a preferred embodiment of that one-press path is the built-in system pad described next, not a third-party password-manager application.

**Built-in phone lock-screen pad.** the owner further directed that the code be built in on the phone and that the manager or pop-up-screen part be handled for the owner.

In a preferred phone embodiment of the one-press path, a **small system pop-up pad** appears at the lock screen as part of the phone’s own unlock path. “Built-in” here means an operating-system or secure-enclave credential, or another hardware-backed key, plus that system pad; it does not mean a third-party password-manager application. the usual unlock code is not required to change. A single selection on the pad, made together with that usual code, chooses among normal unlock, kill (halt execution, wipe working memory and keys, and cryptographically brick the copy by zeroizing the sealing key), and duress (the interface looks, to an observer, like a successful normal unlock while the system silently begins wipe, lock, and/or brick, with an optional best-effort silent alert that is not waited on). The mapping of selections to modes, and the hardware-backed verifiers behind it, is provisioned and managed for the owner, so that the owner only makes the selection; the particular mapping is a configuration choice and is not part of this description.

The test / confirm mode of this section applies to this pad: on a throwaway or sandbox copy, or a distinct test build, the kill selection reports “KILL FIRED” and the duress selection reports “DURESS FIRED,” each logging the simulated action without wiping; a production-armed unit cannot enter or remain in test mode.

Honest limits remain. Nothing is 100%. A single selection is a low-entropy selector and must be paired with throttling and lockout. An observer who can see the pad may see which selection was made, which can give the duress path away. Secure-enclave storage, duress codes, lock-screen pads, and dead-man / heartbeat timers are known public techniques; they are described here so a person of skill can practice the direction, not as a claim that the owner originated those tools.

**Dead-man / heartbeat timer.** In a preferred embodiment, the instance must receive a **valid signed check-in** from the owner within a configurable interval. If a valid check-in does not arrive in time, the instance **fail-safe** auto-locks, wipes, and/or bricks itself, using the same halt / wipe / optional-brick sequence as a manual kill. The interval is configurable (short for a high-risk demo, longer for an instance that must run unattended). A person of skill can implement the check-in as a signed, non-replayable message (for example a nonce or monotonic counter, and a time or sequence value, verified against the owner public key). Offline operation may be supported by a signed, time-limited lease or ticket issued in advance, at the cost of a window in which a stolen device may continue to run until the lease expires.

**Honest tradeoffs of the dead-man.** An automatic fail-safe will sometimes trip when it should not: the owner forgets to check in, a network path fails, or a device is legitimately offline longer than the interval. False trips can push operators to disable the timer, which defeats it. The timer depends on a clock or counter the attacker cannot freely rewind; a secure or attested clock, or a monotonic hardware counter, is preferred. If the only clock is an ordinary operating-system clock, an attacker who can set the clock back, or replay an old check-in, may delay the trip. A dead-man does not help if the attacker can prevent the wipe routine from running (for example by cutting power at the right moment, booting an alternate image, or removing storage and reading it on another machine) unless data at rest is encrypted and the sealing key is zeroized or is unavailable without a current lease or owner unlock. Scheduled tests of the check-in path reduce the untested-failure residual.

**Threat model and residual limits.** The intended threats include a remote hack of a running instance and physical theft of a device that holds a demo or other copy. Standard mitigations include hardware-backed key storage (secure enclave or TPM-style), encryption at rest, tamper response where the platform provides it, signed owner commands verified as independently of the AI’s own control plane as the platform allows, and zeroization on kill or missed check-in. Residual limits that an honest embodiment must take into account include at least the following:

- A determined attacker who already has the device in a powered, unlocked state **and** has obtained the owner key material (or a live unlocked key in memory) may be able to act before a kill or wipe completes.
- Cold-boot, memory-remnance, DMA, and similar attacks may recover keys from volatile memory if those keys were present and not kept only in hardware-backed storage; they are known risks, and hardware-backed storage plus fast zeroization reduce but do not eliminate them.
- If the attacker removes storage and the data were not encrypted, or the wrapping key was stored in usable form alongside the data, bricking by software zeroization may be too late.
- A software-only kill path on an already-compromised instance can be delayed, disabled, or spoofed; that is why section 5.24’s external human-side cutoff, and out-of-band signed commands, remain necessary.
- The owner secret, if phished, shoulder-surfed, logged, or coerced, lets an attacker fire or suppress the command. The owner should keep the secret off the protected device and treat it as a master key.
- A silent duress alert may fail in a no-radio or jammed environment; wipe or lock should not wait on it.
- No practical mechanism is 100% guaranteed. The “100%” design goal of section 5.24 is not converted into a certainty by adding this owner-only layer, and it should not be marketed as one.

**Test / confirm mode.** the owner further directed that there be a test / confirm path so that the owner can verify the kill command, the duress code, and the dead-man / heartbeat path actually work, without wiping a live unit.

In a preferred embodiment, test / confirm mode runs only on a **throwaway or sandbox copy**, or as a **distinct test build**, not on a production-armed instance. An alternative, still strictly separated, is a short-lived **signed test token** issued by the owner that places only a designated throwaway copy into an armed-for-test state and **auto-expires**. A production-armed instance does not accept a “switch to test mode” control and does not honor a test token. The point of that separation is that test mode must never be left on a live unit by accident, and must not be something an attacker can flip on a stolen production copy in order to make a later kill a no-op. The test copy should be unmistakably marked as not production-armed (for example a persistent test banner or lock-screen watermark).

While in test / confirm mode, entry of the **real** owner kill code or the **real** duress code does not halt, wipe, or brick the copy. Instead, the system reports a clear confirmation such as “KILL FIRED” or “DURESS FIRED,” and logs the actions that would have been taken (halt, working-memory wipe, sealing-key zeroization, optional alert) as a simulated record, marked as a test. The same safe path is used to confirm the dead-man / heartbeat: a valid signed check-in can be confirmed as accepted, a replay or invalid check-in as rejected, and a missed check-in or a shortened test interval reports that the trip would have fired (for example “DEAD-MAN FIRED”) and logs the simulated action, without wiping. An optional rehearsal on the sandbox may also simulate the production appearance of a duress entry (it looks like a normal unlock) while writing “DURESS FIRED” only to a test log the owner can inspect afterward; the default confirm is the clear on-screen report.

**Honest limits of test / confirm.** A successful test on a sandbox or test build shows that the codes and the control paths worked in that test environment. It does not by itself prove that a particular production unit would complete a wipe under attack, or that a compromised production supervisor would still obey a kill. A person of skill may add a production-safe check that a live unit accepts a valid heartbeat (the happy path) without testing the trip, and may add attested self-checks that the supervisor is present, with the residual that a compromised unit can lie about a self-check. The trip (missed check-in leading to an actual wipe) is confirmed in test / confirm mode, not by wiping a live unit. Dry-run, staging, and test-harness modes are known public techniques; they are described here so a person of skill can practice the test / confirm direction.

Illustrative platforms include ordinary computers, mobile devices (including a lock-screen path), and, where available, hardware security modules or enclave-capable processors. Custom hardware is optional, not necessary. The same architecture may be applied to the other AI and software systems as a standard safeguard; this enabling description is given in the context of the present system, including a bottom-tier demo or sample copy under the control.

### 5.29 Archive, library, and storage rooms; provenance-preserving hand-off

Inside the system's self-contained areas, dedicated **archive, library, and storage rooms** are provided for staging and handling downloads and uploads. They are isolated staging and quarantine zones where data coming in or going out is held, scanned, and organized before it moves (FIG. 23).

The owner further directed a standing **inventorship-preservation rule**. Whenever the system, or an AI contained by it, generates, derives, or improves anything (code, AI concepts, designs), it routes that output to the owner for review and human inventive input and logs it (what, when, and source). Nothing the AI makes is silently auto-adopted. The hand-off is done correctly and securely so that nothing is compromised or leaked in transit; each item is clearly attributed with provenance, timestamp, and source; and the archive, library, and storage rooms keep integrity-checked, access-controlled backups, saves, and logs of each item. In a preferred embodiment the output is presented to the owner as hint-free cards or numbered choices or options rather than finished inventions, and the owner solves and decides.

### 5.30 View-only observers

Observers cannot be touched or tampered with because they are **view-only**. They make temporary secure connections to the brains (the contained AIs) while the brains sit secure in temporary isolated spaces, in order to update them. One observer, or as many as needed, oversees the teleports (data moves) from all clean rooms (FIG. 23).

### 5.31 Kill coverage and kill energy

The owner-only kill and duress path of section 5.28 may be made available to any user that paid — the company, renters, or both — and always to the owner, with the owner-key decision made expressly as stated in section 5.28.

As an option, the energy used by a kill is kept low: just enough to complete the kill, determined by the size and speed of the attack or infection. When items are marked, a tiny amount of energy is pre-staged to the endless containment so that,  already there and is not waiting to arrive (FIG. 29). This is a sizing and readiness option; it does not create energy and does not claim any free or endless energy.

### 5.32 Meshing and swivel teeth at a gate

A gate or entrance may use teeth or locks that  through. The teeth may swivel so that, when material clears the entrance, they swivel closed further, compressing it and shooting it out, like a seesaw on both sides, and/or with curved teeth, whichever works best (FIG. 29). Mechanical or logical squeezing can shape or accelerate a flow or compress compressible data; it adds no total energy.

### 5.33 Permanent marked double-wall bubbles with staged hand-off

The encasing, with its marking and its entries and exits to and from other applications or paths, may be **permanent**. Each entity lives in a bubble it cannot break out of. Each bubble has an outer wall and an inner case with a sealed space between them, and the cores may be nested boxes of any shape (mini endless cores). Every interaction is staged: whatever the item in the bubble wants to continue first enters the sealed space between the outer wall and the inner case, then the case; once merged, it is checked for whether it is safe or still hiding something.  part's outer bubble (that part's sealed space), enters it, and becomes the new bubble with its sealed part, and the previous bubble vanishes, closing the link. This repeats, so the item is never set free, yet it can do everything it needs through these hand-offs (FIG. 24).

### 5.34 Partner-code match, decomposition, and task-specific rebuild in the sealed space

The system  it is used for** and  and before release to other things, it knows what every incoming marked item should be, finds its partner by those codes, and immediately sends anything left over into an endless core, where it remains until it is discovered or cracked by the system; it comes out only if given the go-ahead, or it is erased. Internal kill switches are linked  a held or flagged item  (FIG. 25).

If a single part can still hide something, the process continues at the smallest scale possible. Incoming marked items are broken down to the smallest units of code or bits used; at that scale a piece cannot function  pieces put together. In the sealed parts, the pieces are filtered and built only into the exact legitimate things needed, and leftovers are immediately erased or quarantined. The pieces are rebuilt not only into a legitimate type, but into the code bound to the **specific correct task** — the approved task specification, including target, parameters, and scope — so that an allowed action with a wrong or bad target or parameters does not fit the task-specific template and is dropped or held.

The marked list also holds the correct behaviors for every device, electronics, application, or other thing the system is used for, and the system must have that information before it can use the thing, so that it can only do the correct, unharmful, legitimate things.

### 5.35 Behavioral fingerprint and most-stringent step-up

Learning brains identify typing patterns, word patterns, click counts, function usage, time on a tab, and how a thing is done. If a hacker or bot takes over someone's email or other account and does not match the acceptable most-stringent checks, the action will not work, and the system immediately sends passcodes, passkeys, .

### 5.36 Dream world inside the sealed bubbles

A **dream world** replicates the entire process chain — code, counters, marks, and the rest — but is not real: a false-placement temporary-cloud page, a fake sandbox world, web page, or vault, used to vet actions. If an intruder thinks it is where it wants to be, having logged in with stolen information or hacked in, it does what it wants, but on a false replication. The dream world runs inside the sealed bubbles, so the harmful act cannot take real effect: the act happens at its trigger point (for example, clicking yes to transfer money), runs its course, and does not work because it is in the dream bubble. The item is then removed, erased, or quarantined, or alerts or alarms and stays contained until external removal. If an item reaches its destination in the dream world and nothing harmful happens, it is treated as legitimate to continue to the next phases, through the entry and exit points, with all measures considered and active. Once it has run , it is immediately teleported to the entry points, which  connectors between applications, software, and hardware), and the work is replayed through those real entry points, which mark it and apply the entry chain again, so the host application continues running seamlessly (FIG. 26).

### 5.37 Permanent kill-switch stamp and destination check

Every item that passes through the system receives a separate, permanent **stamp with a kill-switch function** that rides with it to external devices, clouds, or drives. In the new environment the stamp assesses friend versus foe using the system's marked codes. If foe, it activates once to disable only the stolen or bad item; if safe, it does not. The action stays within the sealed bubbles, so it does not harm a legitimate host, only the bad item; if the item cannot be disabled, the stamp causes the system in which it sits to raise an alarm or alert so people can identify and remove it (FIG. 26).

The stamp, with its own brains and observer brains for learning and adapting, plus the marked archives and other relevant information, can see that stolen money, cryptocurrency, or data is going somewhere not known or not registered. Wrong place, wrong names, or anything wrong is detected. That information is required in advance, as when people sign up, together with public information on the clients, so that the system can know when something is illegitimate and can disable it or alert for removal.

### 5.38 Shadow riders, reverse-time trail bubbles, re-entry link, and clone bubbles

A forever-contained bubble may send persistent, non-vanishing, hidden **, whose job is to ride along hidden from whatever they are in. When police, a user, a victim, or another party reports that something is wrong, the operating company can shut down, track location, erase, or take other lawful action (FIG. 27).

Attached bubbles carry spare bubbles, or can spawn them, so that every forward or back action leaves one behind. Every **trail bubble** left behind contains many redundant copies of the data up to that point, so it can reissue repeatedly if needed, with the aim of making reversals reliable. If a person made an accident and the report is accepted, the company can trigger a **reverse-time** action: everything is  that retrieval is possible and things can be corrected, or they can be kill-switched. Once retrieval is complete, what went forward can erase itself. All of this stays hidden in the sealed bubble.

A **re-entry key or link** carries wherever the item goes, external back to internal and so on, so that doors need not remain open: the company has  things back, and if it has to, a single command reverses everything. If the item is in a place it cannot  legal reasons, a last-resort, legally gated destructive kill may destroy, corrupt, or otherwise neutralize the target.

For added layers of security, multiple **clone , copy what they go into, and hide with protective camouflage and/or scenery-mimicking layers, so that if one is deleted or detected, the others can still execute reversals, terminations, retrieval, and the rest. These are aims, not guaranteed results: clones can still be swept or detected, and camouflage is not invisibility.

Known presence is itself a layer: if it is known that the system is present, bad actors know that stolen or misused things will not be safe, which can deter attempts.

### 5.39 Same treatment inbound and outbound; upstream traceback; keep-open monitoring

Anything coming in gets the **same bubble and marking treatment as anything going out**, either with the existing marking or with its own. A door can then shut while the system keeps the item's data, so it can go back upstream to where the signal or account first came from. The treatment applies in both or all directions. Because doors can be opened or kept open on purpose, the system can constantly monitor upstream to see whether bad activity is taking place and being masked or disguised before being sent in, and then close off or contain it (FIG. 28). These answers apply to each containment embodiment described in this application.

### 5.40 Hosting on a hypervisor layer and software-defined cores

The system may serve as the control layer over a hypervisor layer for a processor core, and the endless cores may run as software-defined or virtual logical cores, or as a hybrid of the two. Hypervisors, virtual machine monitors, and virtual cores standing alone are public; they are named here only as hosting platforms.

### 5.41 Honest limit: an authorized person's own action

Containment cannot by itself stop an authorized person who deliberately performs an action where the action itself is the harm (the "human pressing something" case). The system treats this as an accepted limit rather than a solved problem. It reduces the risk through the most-stringent step-up of section 5.35, the dream-world vetting of section 5.36, the stamps and destination checks of section 5.37, the reverse-time retrieval and re-entry of section 5.38, and known-presence deterrence; it does not claim to eliminate it.

### 5.42 The system's own owner-only stop, with redundant ways to execute

The system has its own stop, distinct from the kill made available to paying users in section 5.31. The system's own stop is usable only by the owner personally, consistent with the owner-only authority of section 5.28. The owner-only stop includes multiple check-downs. Redundant ways to execute the stop are provided, so that the stop can still be executed if the owner's phone is broken or the owner does not have it with the owner. In addition to the lock-screen path and the dead-man / missed check-in path of section 5.28, one or more additional owner-only termination methods may be provided (FIG. 30). No owner code values or mappings form part of this description.

Each instance of the stop is tailored  is in — that is, the interface and compatibility of its host — so that even if a phone or other particular device is not an option, the stop can be reached through anything. Any capable device can create the code screen. For example, televisions may be used through their remotes, and a fax connection option lets the stop communicate that way too. For anything the stop is in, if there is a way to activate it or get a screen, the owner can use it. The bubbles of sections 5.33 and 5.38 help . The owner can therefore always use something around the owner to type in a contact number for the stop, to connect, plus the owner code (FIG. 34). These host routes apply both ways: they are the additional owner-only termination methods, and they are also the multiple check-downs, each route being an owner-only check-down layer. No contact number, owner code value, or mapping forms part of this description.

Honest limits: a host route works only if the host can be activated or can show a screen; the fax route requires that a fax line exists; and a compromised host is a security risk for code entry, so the owner-only verification of section 5.28 still applies to every route.

### 5.43 Isolated endless-core enclosure, three factories, and vanishing one-way links

For added security plus function, the system's control and its core are each placed inside endless cores of their own, with camouflage, which isolates that space and further protects it. The self-contained areas, such as the upload and download places, are likewise placed in endless cores of their own (FIG. 31).

Three factories are placed in the isolated space (FIG. 32). The first factory creates and stocks bots, always filling an empty place so that it stays stocked. The stocked bots are not activated; they sit there until needed, and a bot , adding function and support plus extra security. The second factory is for returns, which enter and are wiped and/or quarantined. The third factory houses a shadow set of the three normal main brains, and a shadow observer, whose job is to stock and store shadow copies for each bot, so that when activated the bots can function better.

All of these have internal stops that the system's control can execute if need be, plus another stop for humans for further redundancy. All in-system moves ("teleports," meaning in-system data moves) are made so that nothing can get in: they travel through temporary shadow links that vanish as they are traveled, to ensure the move is one-way if need be (FIG. 33).


## Claims (optional for a provisional)

1. (Independent — system.) A computer-implemented containment system comprising: a plurality of entry points through which data entering or leaving a protected system pass, each entry point being configured to mark the data; a plurality of filter layers; a nested containment box having no escape path, disposed within a temporary cloud environment; a one-way entry-only gate configured to admit only items marked bad and to move admitted items into an endless containment core preceded by a plurality of layers, the core comprising decoy obstacles such that a contained item continues to act without reaching a real external goal; and an expel channel kept separate from an update channel.

2. The system of claim 1, further comprising one or more view-only observer processes configured to make temporary secure connections to isolated processing roles and to feed learning only to a main processing role without changing outward actions of the protected system.

3. The system of claim 1, configured to automatically place a group of agents exceeding a threshold count into the containment core while the group remains able to function, and to close the containment upon misbehavior.

4. The system of claim 1, comprising a plurality of endless containment cores, such that a failure of one core does not free items contained in another.

5. The system of claim 1, further configured to export the entire containment box to a removable medium removed from the protected system and networks, for physical destruction.

6. The system of claim 1, further comprising a separate sanitized environment in which updates are received, sealed from the outside after transfer, checked, and then moved only to marked entry points.

7. The system of claim 1, further comprising layered stop controls including an internal self-stop on human command, stops across a plurality of components, and an external human-operated stop independent of the control plane of the system, with confirmation that the stop occurred obtained independently of the stopped system.

8. (Independent — method.) A method of stopping a software instance under owner-only authority, comprising: storing on a device a verifier or public key, and not the owner secret in usable form; receiving a manual kill command and verifying it against the verifier; upon verification, halting the instance, wiping working memory and in-memory key material, and zeroizing a sealing key so that protected state at rest cannot be decrypted; and, independently, requiring a valid signed check-in within a configurable interval and performing the same halting, wiping, and zeroizing when no valid check-in is received.

9. The method of claim 8, wherein the manual kill command is entered at a lock screen together with the owner's unchanged usual unlock code, a single selection choosing among normal unlock, kill, and duress, the duress choice presenting an apparent normal unlock while wiping or locking proceeds.

10. The method of claim 8, further comprising a test mode, available only on a test or sandbox copy, that reports a simulated kill, duress, or missed check-in and logs the simulated action without wiping, wherein a production-armed instance cannot enter or remain in the test mode.

11. (Independent — method.) A method of containing an item, comprising: enclosing the item in a permanent marked bubble having an outer wall, an inner case, and a sealed space between them; staging each interaction of the item by first admitting what the item seeks to continue into the sealed space and then the inner case, and checking the merged data; merging the bubble into an outer bubble of a next part while the item remains enclosed, such that the item becomes enclosed by the next part's bubble; and removing the previous bubble to close the link, so that the item is never released while completing its interactions.

12. The method of claim 11, further comprising maintaining a marked list of codes for each type of use, matching each incoming marked item in the sealed space to its partner by those codes, and moving any unmatched remainder into an endless containment core.

13. The method of claim 11, further comprising decomposing incoming items in the sealed space into smallest units, and rebuilding the units only into a template bound to a specific approved task, including its target, parameters, and scope, and erasing or quarantining remaining units.

14. The method of claim 12, wherein the marked list includes a correct-behavior specification for each device or application, the specification being required before the device or application is used.

15. The method of claim 11, further comprising running the item within a replica of the process chain inside the sealed bubble through to any harmful trigger point before any real pass, and, upon completion without harm, replaying the work through real entry points that mark it again.

16. The method of claim 11, further comprising attaching to each passing item a permanent stamp having a kill-switch function that travels with the item to an external environment, assesses friend or foe using the marked codes, disables only a foe item once, and, if the item cannot be disabled, raises an alarm in the external environment.

17. The method of claim 16, wherein the stamp checks a destination, names, and prior registration of an item transfer against archived registration information.

18. The method of claim 11, further comprising leaving, on each forward or back action, a trail bubble containing redundant copies of the data up to that point, and, upon an accepted report, sending items back with the copied information for correction, the forwarded copies then erasing themselves.

19. The method of claim 18, further comprising carrying a re-entry link with the item across external and internal boundaries, and, as a last resort under legal authorization, destructively neutralizing an item that cannot be retrieved.

20. The method of claim 11, further comprising running a plurality of clone bubbles in both directions, attached in place or in other sections, and hidden by camouflage layers, such that a remaining clone can execute a reversal, termination, or retrieval if another is removed.

21. The system of claim 1, wherein incoming items receive the same bubble and marking treatment as outgoing items, the system being configured to shut a door while retaining data of an item for tracing upstream to its first source, and to keep a door open to monitor upstream for masked activity before closing or containing it.

22. The system of claim 1, further comprising learning processes that build a behavioral fingerprint of an account from typing patterns, word patterns, click counts, function usage, and time on a tab, and that, upon a mismatch with most-stringent checks, block the action and issue step-up verification and alerts.

23. The system of claim 1, further comprising isolated archive, library, and storage rooms for staging downloads and uploads, and a provenance rule under which output generated or improved by a contained AI is routed to an owner as numbered options with a log of what, when, and source, and is not adopted automatically.

24. The method of claim 8, wherein the kill is available to each paying user and to the owner, and wherein upon marking of an item a small amount of energy sized to the attack is pre-staged at a containment region so that a removal does not wait for it.

25. The system of claim 1, wherein a gate comprises meshing teeth that close to squeeze items through and swivel closed after the items clear the entrance.

26. The method of claim 8, wherein the software instance is the containment system itself and the manual kill command for that system's own stop is usable only by the owner personally.

27. The method of claim 26, comprising a plurality of redundant ways to execute the owner-only stop, including at least one way that remains executable if a personal phone of the owner is broken or is not with the owner, the redundant ways including one or more additional owner-only termination methods, wherein each instance of the stop is tailored to the system interface of the host it is in, such that any capable host device that can be activated or can present a screen presents a code screen at which the owner enters a contact number for the stop to connect and then the owner code.

28. The method of claim 27, wherein the owner-only stop includes multiple check-downs, the check-downs comprising the host routes of claim 27, each host route being an owner-only check-down layer.

29. The system of claim 7, wherein a control of the system and a core of the system are each disposed inside an endless containment core of its own, with camouflage, so as to isolate that space.

30. The system of claim 29, wherein upload and download places of the system are each enclosed in an endless containment core of their own.

31. The system of claim 29, comprising, in the isolated space: a first factory that creates and stocks inactive bots, keeps empty places filled, and activates a bot when the bot is pushed out a door; a second factory at which returns enter and are wiped, quarantined, or both; and a third factory housing a shadow set of three main processing roles and a shadow observer that stock and store shadow copies for each bot.

32. The system of claim 31, wherein the isolated space and the factories have internal stops executable by the control of the system, and a further stop for humans.

33. The system of claim 29, wherein in-system moves are made through temporary shadow links that vanish as they are traveled, so that the moves are one-way.

34. The method of claim 27, wherein the capable host devices include a television operated through its remote control.

35. The method of claim 27, wherein the redundant ways include a fax connection over which the stop communicates.

36. The method of claim 27, wherein instances of the stop are carried in bubbles that spread across a plurality of hosts, so that a capable host device is reachable.

## Abstract

A containment system marks all data at entry points, passes it through filter layers and temporary cloud environments, and uses one-way entry-only gates to move bad-marked items and swarms into endless containment cores filled with decoys, so that contained items keep acting without reaching a real goal. Items live in permanent double-wall bubbles and are handed from bubble to bubble through sealed spaces where they are matched by marked codes, broken down, and rebuilt only to task-specific templates, with dream-world replicas, kill-switch stamps, reverse-time trail bubbles, and inbound/outbound traceback. Layered stops include an external human stop and an owner-only kill with a dead-man timer and a test mode.
