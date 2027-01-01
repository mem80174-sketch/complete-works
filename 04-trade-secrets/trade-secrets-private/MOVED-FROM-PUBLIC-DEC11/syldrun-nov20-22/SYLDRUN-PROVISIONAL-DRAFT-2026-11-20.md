# SYLDRUN - PROVISIONAL PATENT APPLICATION DRAFT

**DRAFT FOR COUNSEL REVIEW ONLY - NOT A FILING, NOT LEGAL ADVICE.**

Nothing in this document has been filed, submitted to the USPTO, sent to anyone, published, or paid for. It is a written-description draft assembled so counsel (counsel) and the owner can review what a United States provisional application for the Syldrun system could contain. A provisional application does not require formal claims; **this draft intentionally contains none.** Formal claims, drawings, a cover sheet / Application Data Sheet, and any filing or fee require the explicit later approval and counsel review.

This draft is **not** a modification of, and is separate from, the existing optical-memory / computing-package claims drafts (`CLAIMS-DRAFT-v11.md` and earlier versions). Those files were not edited in preparing this draft.

**Inventor (as recorded):** the project 
**Working title:** Syldrun: systems and methods for containing, isolating, and countering malicious artificial-intelligence agents, swarms, and code 
**Draft date:** 20 November 2026 (America/Los_Angeles) 
**Status:** internal counsel-review draft only

**Honest framing.** Where this draft refers to modeled tests, scorecards, or catch rates from internal simulations, those results are pointers for design ranking, not laboratory proof and not a guarantee of real-world performance. The invention is described at the architectural and method level given in the words. Illustrative implementation notes (for example, using isolated processes, virtual machines, containers, one-way data paths, removable storage, or a human-side power cutoff) are non-limiting examples of how a person of ordinary skill in the art could practice the architecture; they are not themselves named as the specific algorithms unless the owner described them.

**Nuclear and reactor subject matter is excluded entirely** from this draft, even where some ideas also apply on a nuclear side. Trade-secret material, materials recipes (including boron arsenide / BAs growth methods), and unfiled hardware inventions that are not required to understand Syldrun are likewise omitted.

**Source rule used in preparing this draft.** Only elements attributed to the owner in `INVENTIONS-MASTER.md` and `WORDS-MASTER.txt` (and the dedicated AI-security write-up of the same words) are treated as the invention. Later open-problem research directions the owner authorized folding into a design mix, but did not the owner describe as mechanisms, are reserved for counsel in a short note at the end and are **not** written up here as enabling disclosure.

---

## 1. Field of the invention

The invention relates to computer and artificial-intelligence security, and more particularly to systems and methods for detecting, marking, isolating, containing, and (when needed) exporting or stopping malicious software agents, coordinated groups of such agents, and other harmful computer code, while allowing legitimate activity to continue.

The system is named **Syldrun**, a name chosen by the owner.

---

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
- can be offered in reduced or fuller configurations, including a limited bottom tier suitable for a later, carefully scoped public demonstration - but only after a filing that describes the system is on record.

The owner described such a system, named Syldrun, in a series of disclosures beginning with the software’s brains, filters, clouds, and lock behavior, and continuing through an “endless core” containment design and related controls. Those disclosures are written up below as a single system.

---

## 3. Brief summary of the invention

Syldrun is a software (and, where needed, software-plus-human-side-hardware) safety and containment system for the AI and related software. In one overall embodiment, the system comprises:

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
17. Supporting lock and hygiene features already described as part of the same software and safety design: a DMZ locked and blocked from both sides; mesh keys that lock tooth-by-tooth; ; quarantine options of erase, scramble, overwrite, and falsify; self-diagnostics and fixes; a rule never to cheat, steal, or lie; rerouting of idle capacity and extra energy; shadow copies sent ahead to decide whether to proceed; shadow commands that can time out quickly, with slower-speed options; random-number generation to keep layouts and decoys unpredictable; and a separate sanitized dimension or room for updates and upgrades that is sealed, checked, and only then moved to marked entry points - never injected straight into the first box.
18. An owner-only kill command, issuable solely by the owner (the holder of the owner secret), including both a manual trigger and an automatic dead-man / heartbeat timer, intended as a standard safeguard across the AI systems and including a demo or sample copy. A preferred manual trigger option is entry of an owner-only kill code or gesture at a screen-unlock or lock screen, which fires the kill instead of a normal login; an optional duress code may appear to unlock normally while silently initiating wipe or lock. The owner secret is not stored on the device in usable form. A clearly separated test / confirm mode, on a throwaway or sandbox copy or under a short-lived signed test token, lets the owner verify that the real kill code, duress code, and dead-man path fire, reporting the simulated result instead of wiping a live unit; test mode cannot be left on a production-armed instance by accident. A one-press or minimal-entry embodiment may keep the normal unlock code unchanged and select kill or duress by a single extra digit, a single mode-tap, or a mode secret supplied from a password manager, secure enclave, or hardware token, so the owner need not memorize three full separate codes. A preferred phone embodiment is a built-in OS or secure-enclave system pop-up pad at the lock screen (not a third-party password-manager app), with 1 = normal unlock, 4 = kill, and 7 = duress, the mode mapping provisioned so the owner only presses the digit, and with test / confirm of 4 and 7 on a throwaway copy. This owner-only layer is in addition to the layered stops of item 14. Residual limits are stated honestly in the detailed description and are not claimed as already overcome.

These elements are intended to work together as one system. Reduced embodiments may use a subset (for a bottom or “lite” tier). Fuller embodiments add more layers, more cores, more observers, and stronger human-side stop controls (for higher tiers).

---

## 4. Brief description of the drawings (figure list)

**No drawings have been prepared for Syldrun yet.** The following figures should be prepared, in USPTO informal or formal drawing style as counsel directs, before a provisional is filed. Captions below are one-line statements of what each figure should show. They are a figure list only; this draft does not itself contain drawings.

- **FIG. 1** - Overall Syldrun block diagram: entry points, marking, filter layers, temporary and shadow clouds, nested super-safety box, endless core, observers, update path, expel path, and external human killswitch.
- **FIG. 2** - Brain architecture: main brain(s), three sub-brains per main, central storage, observer brain(s), sub-observers, temporary brains, and temporary shadow brains, with an adaptive switch among three, two, or one main brains.
- **FIG. 3** - Nested super-safety arrangement: a no-escape sandbox or safety box inside a temporary cloud, inside another box, inside another temporary cloud.
- **FIG. 4** - Entry points and marking: all data begin or leave through marked entry points connected to the initial box; a connection, application, or download that does not enter there does not work.
- **FIG. 5** - One-way black-hole entry-only gates that admit only bad-marked items and pull them into the endless core / void, from wherever and whenever the bad appears.
- **FIG. 6** - Endless core with many mixed-type layers before the core, so that even after entry, reaching any exit takes substantial further traversal.
- **FIG. 7** - Interior of the core: mazes, puzzles, mirror-houses, games, dead ends, and bounce-backs.
- **FIG. 8** - Continuous sending of the containment process through dimensions, black-hole-like one-way regions, and parallel worlds (simultaneous decoy copies).
- **FIG. 9** - Per-entry adaptive phantom / temporary-cloud filter layers that tailor the journey and countermeasures, including a goal-chase decoy (rainbow-to-gold example).
- **FIG. 10** - Automatic pre-stage rule: a group of bots over a small threshold (illustratively about three) is placed into the super-safety endless region while still able to function, then closed upon misbehavior for elimination or export.
- **FIG. 11** - Per-item updating encasings around temporary shadows, enabling force-move / “teleport” of a contained item.
- **FIG. 12** - Attracting marks (magnet-like) on counter, temporary, and/or shadow bots, locking onto entry marks to intercept and force moves, including against swarms.
- **FIG. 13** - Separate expel / teleport-out channel(s) kept apart from the sanitized update / upload channel, and the offline export of a whole safety box to a removable drive that humans can destroy.
- **FIG. 14** - Multiple endless-core boxes, optionally of diverse design, with threats grouped or assigned so that a crack in one box does not free all contained threats.
- **FIG. 15** - Observer and sub-observer learning path: observe-only, multi-pass learning, feeding new information only to the main brain or brains, without taking control in a way that causes issues.
- **FIG. 16** - Layered killswitches: internal self-kill on human command; layers across components; external human-operated stop on the people side, with independent confirmation that the stop occurred.
- **FIG. 17** - Separate safety-area compute, backups, isolated resources, and a compute-power control used as a knob for learning, speed, and security.
- **FIG. 18** - Swarm and counter-swarm handling: coordinated multi-agent threats; counter-swarms and contained neutralizing agents; pull-in to the endless region via marks and one-way gates.
- **FIG. 19** - Lock and quarantine adjuncts: DMZ blocked from both sides, tooth-by-tooth mesh keys, interceptors, and erase / scramble / overwrite / falsify options.
- **FIG. 20** - Update / upgrade flow: a separate sanitized dimension built on the same template as the temporary clouds and phantoms, sealed from the outside after transfer, cleared, then moved only to marked entry points (not into the initial box).
- **FIG. 21** - End-to-end data flow of a legitimate item (cleared through and allowed to proceed) versus a bad-marked or swarm item (pulled in, contained, optionally expelled for physical destruction).
- **FIG. 22** - Owner-only kill command and dead-man safeguard: supervisor verifying a signed owner command; lock-screen / screen-unlock path for an owner-only kill code (fires the kill instead of a normal login) and an optional duress code (appears to unlock normally while silently starting wipe or lock, with optional silent alert); configurable signed heartbeat / dead-man timer that fail-safe locks, wipes, and/or cryptographically bricks the copy on a missed check-in; owner secret and private key kept off the device, with only a verifier or public key in hardware-backed storage; halt, working-memory wipe, and optional zeroization of a sealing key so a stolen copy is unreadable; a clearly separated test / confirm mode on a throwaway or sandbox copy (or a distinct test build, or a short-lived signed test token that auto-expires) that reports “KILL FIRED,” “DURESS FIRED,” or a dead-man trip and logs the simulated action instead of wiping or bricking, and that a production-armed instance cannot enter or remain in; an optional one-press / minimal-entry path in which the normal unlock code is unchanged and kill or duress is selected by a single extra digit, a single mode-tap, or a mode secret from a password manager, secure enclave, or hardware token; a preferred phone embodiment is a built-in OS or secure-enclave system pop-up pad at unlock (not a third-party password-manager app) with 1 = normal, 4 = kill, and 7 = duress, and a test / confirm path for 4 and 7 on a throwaway copy.

Optional additional sheets, if counsel wants product-scope figures kept out of the formal set, may be prepared only as internal exhibits: a bottom-tier feature-subset diagram, and a demo-scope diagram distinguishing what a public bottom-tier demonstration may show from what must stay unpublished until filing (and longer if counsel so advises). Those exhibits are not required to understand the invention and need not be filed if counsel prefers to keep demo-strategy material out of the application.

---

## 5. Detailed description

Reference is now made to the system as a whole, and then to each element the owner described. The order is for clarity. In practice the elements operate together. The word “or” includes “and/or” unless the context requires otherwise. Examples are illustrative and non-limiting. Terms such as “box,” “cloud,” “dimension,” “world,” “black hole,” “teleport,” “phantom,” and “maze” are used in the computational-security sense given below: isolated processing environments, one-way transfer paths, decoy environments, and traversal obstacles implemented in software and, where stated, with human-side physical controls. They are not claims to astronomical or physical phenomena.

### 5.1 Overall system and name

Syldrun is a safety and containment system for AI and related software of the owner. It is intended to combat malicious intent, attacks, viruses, and other bad AI or computer-code behavior, including unknown and advanced threats, while allowing good or safe activity to keep going.

In a preferred overall arrangement (FIG. 1), activity that enters or leaves a protected environment must pass marked entry points. Filter layers, temporary clouds, and temporary shadow clouds inspect and hold activity. A nested super-safety box provides a no-escape inner sandbox. Items marked bad are taken through one-way entry-only gates into an endless core that is preceded by many layers and that contains mazes, puzzles, mirror-houses, games, dead ends, bounce-backs, dimensions, black-hole-like one-way regions, and parallel worlds. Observers learn without themselves running the protected task. Updates arrive through a sanitized, sealed path that is kept apart from expel paths. A human-operated stop exists on the outside. An owner-only kill command and dead-man check-in, under the exclusive control of the owner, can halt, wipe, or cryptographically brick a given copy, including a demo copy, in the event of a suspected hack or physical theft (section 5.28; FIG. 22). Safety functions can run on separate compute from the main AI compute.

The name Syldrun applies to this system. The owner also directed that these safety methods apply to all of the AI, not only a single product SKU. This draft describes the Syldrun system itself. Application of the same methods to other, unfiled hardware inventions is not required to make or use Syldrun and is not detailed here.

### 5.2 Brains: main, sub, observer, shadow, and temporary

Syldrun is organized as cooperating processing roles the owner called brains (FIG. 2).

**Main and sub brains.** In one arrangement, each main brain  and accuracy. If one main brain performs better than two or three or more, sub-observer brains are provided  in greater depth and take load off a main observer - the owner compared this to a reflection. If more main brains perform better, the system uses fewer, none, or more sub-brains as appropriate. When a smaller number of brains “wins” (performs better), the system switches so that three, two, or one main brains are used. Decisions may be made by a main brain, or by a small set (for example all three) choosing until they agree or outvote, whichever works best in the embodiment.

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

The core of the nested safety arrangement contains **endless mazes, puzzles, mirror-houses, dead ends, and bounce-backs**, while the system continuously sends  that the contained threat is constantly thinking it is  is stuck in an endless “nightmare to nowhere” (FIG. 6-8). The system learns from this so that it can adapt the best options of attack (meaning, the best countermeasures) in the endless core.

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

Any bots over a small threshold - for example 3 - are automatically placed into the super-safety endless region, despite already being marked, encrypted, and put into shadows, temporary layers, and the rest (FIG. 10). The purpose is that  region  an .

The number three is an illustrated threshold, not a magical constant. Embodiments may make the threshold configurable. The rule is a pre-stage: a group larger than the threshold is moved into the deep safety region in advance, not only after harm is already underway. Pre-staging does not replace marking, encryption, shadows, or temporary layers; it is added on top of them.

“Act up” means behavior that violates policy, attacks marks, attempts escape, coordinates a harmful swarm action, or otherwise indicates malice after staging. Closing the endless region means withdrawing remaining function and completing containment, elimination, or export as described in sections 5.16-5.18.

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

An earlier description includes a download/upload path for updates and upgrades (section 5.20). The owner then specified that one, or many, such paths be used - or, preferably, **separate** paths -  is needed to expel the bad and let humans destroy it in the physical world (FIG. 13).

A further clarification is part of the invention: **use separates**. Keeping the expel path or paths separated from the download/upload path for updates and upgrades does two things: it lets operators know whether an expelled item can come back (the update path is not the return ticket), and it keeps the update/upload path always safe and untouched.

In implementation, an expel channel is a one-way, supervised export path from a core box or encasing to an offline or removable medium, or to a holding area from which a human can complete physical destruction. It is not the same interface, queue, credential set, or network segment as the sanitized update channel. “Instantaneous” is the design intent of a prompt, forced transfer; actual transfer time depends on the medium. Multiple expel channels, including channels of different kinds, may be used for redundancy.

### 5.17 Offline export of the entire super-safety box for physical destruction

Beyond the endless core, there is  its clouds and sandboxes, to a hard drive so that it is  other connected things, safely outside on a download drive that **humans can destroy** (FIG. 13).

This is an air-gapped or removable-media export of the whole contained package, not merely a log copy. After export, the live system should retain no runnable copy of the exported threat, except as counsel and operators may require for evidence, in which case any retained copy remains isolated. Physical destruction is a human action outside the software.

### 5.18 Quarantine: erase, scramble, overwrite, falsify

Suspected attacks may be led through mazes to dead ends, and if an item is not safe it is  and falsified so badly that it cannot recover. For advanced unknown threats at the core, the options include erase, scramble to nothing, or rewrite/overwrite (with the caution that writing over is an option with uncertain suitability). A further option, adopted when the owner directed that all listed erase options be kept, is to **falsify**: feed a trapped threat false results, consistently, so that what it “learns” or “wins” is not real.

These are alternatives and combinations, not a single mandatory action. Overwrite and falsify, because they involve continued interaction with a threat, should be used only inside containment, never on a live production path.

### 5.19 Interceptors; DMZ and mesh keys; optional path protection

**Interceptors** may block, absorb, bounce back, and/or scramble hostile activity, and may work together with constantly rerouted shadows.

A **DMZ** (demilitarized zone) may be provided that is locked and blocked from both sides, so that parties or data enter encrypted, can match or connect without being seen from outside, and then exit. Two keys may be inserted  and  so the teeth close, mesh, and connect. One, two, three, or more mesh keys may be used when appropriate. A bypass of the DMZ, going directly, is also an option to be tried; in a safety embodiment, any bypass is itself still subject to marking, entry-point rules, and containment, and is not an unprotected hole.

Optional software-protection methods the owner described in the same software context include filtering and mixing sections so they are not readily inspectable, encasing them with cryptologic or Enigma-like codes, and/or hiding them in locked rooms accessible only from the side, with unlocks optionally run from locked main servers. Those methods, if used, are adjuncts to product distribution and integrity; they do not replace the containment architecture.

### 5.20 Separate sanitized dimension for updates and upgrades

For updates, upgrades, and the like, the system provides  the temporary clouds, phantoms, and the like, and that is completely off-limits and unconnected to the live system while the transfer is underway (FIG. 20). Once the download or upload for the update or upgrade is complete, that dimension **seals from the outside**. It is then closed in this place. Once the update is cleared and safe, it is moved (“teleported”) not into the initial box, but into , which connect to the initial box, so that the update is marked like everything else. If something does not go in from those entry points - an app, connection, download, or the like - it does not work.

Look-ahead of this update room, and what to do with a “good” update held by mistake or with a trigger beyond the look-ahead range, may be configured in various ways; the owner directed that such options be kept available for later selection. The important architectural facts are: the update path is sanitized, sealed, unconnected while checking, marked at entry points, and **kept separate from expel channels**.

### 5.21 Random-number generators

The system includes random-number generators. They may be applied to marks, maze and world layouts, gate and filter choices, shadow-command timeouts, countermeasure methods, and decoys, so that the setup is not predictable to a threat. A person of skill can use a cryptographically secure generator for security-sensitive choices and a standard generator for non-sensitive variation. No particular algorithm is required.

### 5.22 Separate safety compute, backups, isolated resources, and compute-power as a knob

The safety area or areas - the boxes, clouds, endless core, and parallel worlds - should be able to run on their **own separate compute power**, isolated from the main Syldrun or main-AI compute (FIG. 17). That separate compute should have **backups**. The owner then directed that this separate-compute idea be applied in any way possible, and that the **concept** be applied as well: critical parts can be given their own separate, isolated resources with backups. Resources included for this treatment are power and cooling, memory and storage, data paths, keys, and control (and the full set of such isolated resources in a given embodiment).

Separately, because the system has the ability to **manipulate compute power**, that ability is used to increase learning, speed, and security measures. Compute power is therefore a resource knob: more compute may be given to observers (to learn faster), to containment layers (to hold or generate more stages), to counters (to intercept swarms), or to diagnostics, as conditions require; compute may also be reduced or withdrawn from a contained threat as a control. Safety compute remaining isolated from main compute is the default architectural rule; the knob allocates within and across those isolated pools, and does not require feeding a contained threat with production compute.

The owner also asked whether compute-power backups should exist; they should, as stated above.

### 5.23 Swarms and counter-swarms

Bot swarms are treated as a first-class threat: many coordinated agents, each of which may look unremarkable alone (FIG. 18). The system is directed to try bot swarms as a threat class, and also to try **counter-swarms** and/or injecting neutralizing agents to slow or stop a hostile swarm, together with the black-hole gates, marking, and counter, temporary, or shadow bots, so that swarm members  region.

Enablement and scope, stated carefully: this is a **defensive, in-containment** countermeasure. Counter-swarms and neutralizing payloads are generated and used inside the system, against agents already marked bad or pre-staged, to slow, disrupt, or disable a hostile swarm. This description is not a recipe for attacking third-party systems. A person of skill can implement a counter-swarm as a set of supervised counter agents that share attracting marks (section 5.15), and can implement “slow or stop” as rate-limiting, isolation, revocation of staged function, corruption of the contained threat’s decoy view, or a contained neutralizing payload that never leaves containment.

Pre-staging groups over a small count (section 5.12) is one swarm-oriented control: a gathering of bots is moved into the deep safety region before it can act in concert on the live system.

### 5.24 Layered killswitches, including an external human killswitch

All of the AI, including Syldrun,  material winning and about to break through. It also needs a **killswitch on the outside, where people are**, whose design goal is a 100% guaranteed stop. The owner further directed adding **multiple layers across multiple components**, and/or just the switch, and/or a switch **inside the AI** as well (FIG. 16).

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

The owner also directed that Syldrun be given the math, physics, science, and other knowledge it needs to improve. That is a training- or knowledge-content direction for the product. It does not itself add a new containment mechanism, and no proprietary training corpus is required to understand the architecture.

### 5.26 Tiers, including a bottom or lowest option

The owner directed that the software be offerable in many tiers, including free lower tiers (low-tech, cheaper, nothing-important products) and higher tiers kept more restricted, with legal terms such as NDAs, contracts, and licenses as appropriate. noted the free bottom tiers are worldwide (with other geographic and military/private rules for higher tiers to be decided with counsel and, where needed, government). The owner also said the owner would slow-release Syldrun, so that people are drawn in and kept wanting more, and that only top clients would know they have more options, under NDAs, contracts, and licenses.

A **bottom / lowest tier** of Syldrun, for purposes of this draft, is a reduced-feature configuration of the same architecture: enough to illustrate or deliver a limited safety function, without enabling the full depth of the endless core, the full observer and counter-swarm stack, the full multi-core arrangement, or the full human-side stop design. Section 6 specifies what a **public demonstration** of that very bottom option may show, and what must be withheld. Product packaging, prices, and geographic rules are commercial matters; they are not themselves the invention, but the existence of a reduced bottom configuration is contemplated and is an embodiment of the system.

### 5.27 What is not required to practice the invention

The following are expressly **not** required to make or use Syldrun as described here, and are not part of this disclosure: nuclear or reactor apparatus; materials-growth recipes (including boron arsenide / BAs methods); the unfiled optical-memory, chip, vehicle, or other hardware inventions, except insofar as a generic computer or ordinary isolated compute is needed to run the software; and any trade-secret process recipe.

Syldrun may run on ordinary computers and ordinary isolated or air-gapped hardware. Custom hardware is optional, not necessary.

### 5.28 Owner-only kill command and dead-man safeguard

The owner further directed that there be a **kill command that solely the owner can give**, so that the owner can terminate a demo or any running instance if someone is trying to hack it, physically steal it, or otherwise take control of it. The owner directed that this safeguard include both a manual owner-only trigger and an automatic dead-man / heartbeat timer, and that it be designed in as a **standard safeguard across all of the AI**, not only a single Syldrun demo (FIG. 22). The owner further directed that the manual kill code be capable of being entered at a **screen-unlock or lock screen** (punching in a kill code there).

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

**One-press / minimal-entry mode.** the owner further directed that the codes be able to  that the owner only presses one of three numbers - two plus the normal code, which would not change.

In a preferred embodiment of the lock-screen path, the **normal unlock code stays exactly as it is and is not required to change**, and the owner is not required to memorize three full separate codes. The user experience is the usual code plus one choice among normal unlock, kill, and duress. That one choice may be: (i) a single extra digit typed with the usual code; (ii) a single mode-tap (a lock-screen control, a hardware-token button, or a similar one-press selector); or (iii) a mode secret supplied by a password manager, a secure enclave, or a hardware token, auto-filled or injected, so that the owner types only the usual code. In a preferred arrangement the usual unlock code remains in the head, and the mode secret may be stored in a password manager or in a hardware-backed enclave and auto-filled. Verifiers, not usable secrets, remain what the device stores.

**Honest security notes for one-press entry.** A typical password-manager application cannot be opened on a locked phone, so it usually cannot autofill at the lock screen itself; realistic built-in paths include an operating-system or enclave credential the lock screen can use, a hardware token or second device, or using the manager ahead of time to arm a “next unlock is duress” choice and to store the mode secrets. If the password manager is unlocked on a stolen phone, the mode secret could be exposed, so the manager itself must lock, and the usual unlock code should not be stored in that same unlocked manager. A single extra digit is a low-entropy *selector*, not a second strong secret, and must be paired with throttling and lockout; an attacker who already knows the usual code may need only a few guesses to hit kill or duress. Duress must still be indistinguishable to an observer: a visible different digit or tap at the lock screen can give the duress path away. A person of skill may therefore prefer that the duress mode be supplied by a token, enclave, or pre-armed manager choice **without** a visibly different lock-screen keypress, so that the owner types only the usual, unchanged code. Password managers, autofill, PIN prefixes or suffixes, and mode selectors are known public techniques; they are described here so a person of skill can practice the “usual code plus one choice” direction, not as a claim that the owner originated those tools. On the phone, a preferred embodiment of that one-press path is the built-in system pad described next, not a third-party password-manager application.

**Built-in phone lock-screen pad (1 = normal, 4 = kill, 7 = duress).** the owner further directed that the code be built in on the phone, that the manager or pop-up-screen part be handled for the owner, and that the digits be 1 = normal, 4 = kill, and 7 = duress.

In a preferred phone embodiment of the one-press path, a **small system pop-up pad** appears at the lock screen as part of the phone’s own unlock path. “Built-in” here means an **operating-system or secure-enclave credential**, or another hardware-backed key, plus that system pad. It does **not** mean a third-party password-manager application. A password-manager application generally cannot autofill on a locked phone. the normal unlock flow is otherwise unchanged, and the usual unlock code is not required to change. The owner presses a single digit that selects the mode, together with that usual code:

- **1** = normal unlock;
- **4** = kill (halt execution, wipe working memory and keys, and cryptographically brick the copy by zeroizing the sealing key);
- **7** = duress (the interface looks, to an observer, like a successful normal unlock, while the system silently begins wipe, lock, and/or brick, with an optional silent alert that is best-effort and is not waited on).

The mapping of 1 / 4 / 7, and the hardware-backed verifiers behind it, is **provisioned and managed for the owner** so that the owner only has to press the digit. The owner is not required to memorize three full separate codes or to operate a third-party manager at the lock screen. “Handled for the owner” means that owner-provisioning of the mapping and pad, not a live remote administrator on the device, and not a third-party password-manager account.

The test / confirm mode of this section 5.28 applies to this pad: on a throwaway or sandbox copy, or a distinct test build, pressing **4** reports “KILL FIRED” and logs the simulated action without wiping; pressing **7** reports “DURESS FIRED” and logs the simulated silent wipe without wiping; a production-armed unit cannot enter or remain in test mode.

Honest limits remain. Nothing is 100%. A single digit is a low-entropy selector and must be paired with throttling and lockout. An observer who can see the pad may see whether 1, 4, or 7 was pressed, which can give the duress path away. Secure-enclave storage, duress codes, lock-screen pads, and dead-man / heartbeat timers are known public techniques; they are described here so a person of skill can practice the direction (an owner-only kill across the AI, with a punch-in digit at screen unlock), not as a claim that the owner originated those tools.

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

Illustrative platforms include ordinary computers, mobile devices (including a lock-screen path), and, where available, hardware security modules or enclave-capable processors. Custom hardware is optional, not necessary. The same architecture may be applied to the other AI and software systems as a standard safeguard; this draft’s enabling description is given in the Syldrun context, including a bottom-tier demo or sample copy under the control.

---

## 6. Bottom-tier safe demo

This section is for counsel and the owner. It is not a public document and should not be copied into a press release or a public README as-is. It defines (a) the very lowest Syldrun option, and (b) what a **public** demo of that option could show without revealing more than this provisional describes, using **only free public components**.

**Hard rules the owner already set (and which this draft follows):**

- Nothing public before a filing is on record (“nothing b4 the file”).
- A public sample or demo is the “bait,” and must be the least-revealing smart way to go public.
- Demos and samples use only free public things, nothing of the unfiled inventions, until filed.
- After a filing that describes the system, a public demo still must not reveal more than that filing covers, and should not reveal implementation detail that counsel would rather keep unpublished (including trade secrets and any embodiment detail not needed to practice the bottom-tier idea at a public, non-enabling-of-copycats level).
- No trade-secret material, no BAs or materials recipes, no nuclear subject matter, and no unfiled hardware of the owner, go into any public demo.

### 6.1 The very lowest product option (bottom tier)

The lowest Syldrun option is a **reduced, free, bottom-rung configuration**: a limited safety / inspection front end, not the full containment stack.

In that bottom option, the public-facing function is along the lines of a simple detector or challenge: it can illustrate that coordinated multi-agent (swarm) behavior is a real problem, and that looking at one item at a time can miss it. It does **not** ship, expose, or document:

- the endless-core interior (mazes, mirror-houses, dimensions, parallel worlds, phantom-filter logic, rainbow-to-gold decoy control);
- one-way gate scheduling, mark encodings, or attracting-mark protocols;
- encasing refresh and force-move control;
- separate expel-channel engineering;
- observer learning models, thresholds, or multi-pass training;
- internal or external killswitch wiring and trip policy;
- safety-compute isolation plans;
- counter-swarm payloads; or
- tuned thresholds, knob values, or any internal benchmark numbers from the private test stack;
- owner-only kill codes, duress codes, heartbeat or lease intervals, and key material.

The bottom-tier **demo instance itself**, when later operated by the owner (only after a filing is on record and only after counsel’s go-ahead), should include the owner-only kill command and dead-man safeguard of section 5.28 as an **operational control** under the exclusive authority, so that the owner can terminate that demo copy in the event of a suspected hack or theft. That live demo instance is production-armed. Test / confirm of the codes and of the dead-man trip is done on a throwaway copy or distinct test build, not by leaving the live demo in test mode. That is a safeguard on the running copy. It is not a public feature demonstration: the public-facing option still does not ship, expose, or document killswitch wiring, trip policy, codes, key material, or heartbeat intervals.

A fuller product tier may add those elements after filing, under contract, NDA, or license, as the owner already contemplated for top clients. That fuller tier is **not** what a public bottom-tier demo shows.

### 6.2 What a public demo of the very bottom option may show

Only **after** a provisional (or other) application that describes the system is on record, and only after counsel’s go-ahead, a public “very bottom” demo may show **all of the following and no more**:

1. **The problem statement**, in plain terms: coordinated bots / agents can be dangerous as a group even when no single member looks bad; delayed or hidden malice is a concern; containment and human-side stop-capability matter.
2. **A synthetic swarm-traffic generator and a public scoring script or leaderboard**, built only from free public tools and public techniques, using only synthetic or free-public text or traffic - not the private corpora, not the repo code, not the unfiled architecture.
3. **A sample baseline detector built only from well-known public methods** (examples of public methods: ordinary rate limits, near-duplicate hashing, simple graph or cluster grouping of accounts, basic rank calibration). This baseline is a teaching tool and a comparison point. It is **not** Syldrun’s full system and must not be labeled as “this is how Syldrun’s core works.”
4. **An honest qualitative finding** that a per-item check can be blind to a swarm, which is why group-aware review matters. This finding is a problem statement, not a performance guarantee, and must not be accompanied by private catch-rate figures from the full stack.
5. **A pointer that a fuller system exists and will be offered in tiers**, without describing the endless-core, gate, encasing, expel, observer, or killswitch machinery.

That scope corresponds to the lowest public demo option (a public challenge / benchmark, sometimes called D0), optionally accompanied by a still-public-methods sample baseline (D1), both built only from free public components, preferably clean-room reviewed so that none of the private code or thresholds leak in. Hosted black-box scoring of the **real** Syldrun stack, and closed-door NDA screenings of the real stack, are **not** the very bottom public demo; they expose behavior of the real combination and should be considered only after filing, with counsel, if at all.

The demo may be released worldwide as a free bottom piece, consistent with the “free bottom tiers are worldwide” direction, unless counsel later advises a narrower geographic release.

### 6.3 What the public demo must not show (withhold until filing, and longer if counsel says so)

Until a filing covering the system is on record, **nothing** is released. After filing, the public bottom-tier demo still **must withhold**:

- The Syldrun combination and architecture as a working system: main / sub / observer / shadow / temporary brains; layered and per-entry filters; temporary clouds and temporary shadow clouds; nested super-safety box; launch-first vetting; parallel worlds, dimensions, and mirror-houses; the deep endless core and the many layers before the core; mazes, puzzles, games, dead ends, and bounce-backs; one-way black-hole gates; delayed-pull marking; auto pre-stage over a small bot count; updating encasings and force-move; attracting marks; counter / temp / shadow bots; separate expel channels; multiple cores; the sanitized update dimension; quarantine erase / scramble / overwrite / falsify details as an implemented pipeline; DMZ / mesh-key lock internals; observer multi-pass learning and sub-observer structure; separate safety compute and the compute knob; layered internal and external killswitch design; owner-only kill command, lock-screen kill or duress codes, dead-man / heartbeat intervals, and key material; counter-swarm design and any neutralizing payload.
- Tuned knob values, thresholds, mark encodings, and any benchmark or catch numbers produced by the private stack (those numbers are model pointers in any event, not proof).
- Source code, diagrams, or configuration of the real stack.
- Trade secrets, materials recipes, BAs methods, nuclear subject matter, and any other unfiled invention of the owner.
- Open-problem couplings later reserved for counsel (section 8), unless and until counsel includes them in a filing and approves their mention.
- Anything not described in the filed provisional (the demo must not go beyond the filing).

A useful public-facing sentence, after filing, is of the form: a free public challenge is available to illustrate the swarm problem; Syldrun is a separate, fuller containment system offered in tiers, with details available to qualified parties under appropriate agreements. That sentence still should be reviewed by counsel.

### 6.4 What a public bait honestly does and does not prove

A bottom-tier public demo of the kind in section 6.2 can show that there is a real, measurable problem, and that a simple public baseline exists for comparison. It does **not** prove any real-world catch rate, does not prove the endless-core design, and does not prove a 100% killswitch. Those limitations should be respected in any public wording.

---

## 7. What’s ready vs what’s still needed before a provisional could be filed

This is an honest checklist, not a promise that a filing can happen today. **Nothing will be filed, paid, or sent unless explicit approval is given later, after counsel review.**

| Item | Status | Notes |
|---|---|---|
| Written description of Syldrun as a whole system | **Ready as a counsel-review draft** (this document) | Covers the elements the owner described, in enabling architectural prose. Counsel should edit for legal form, consistency, and claim strategy. |
| Formal patent claims | **Not required for a U.S. provisional; omitted here on purpose** | A later nonprovisional will need claims. Existing `CLAIMS-DRAFT-v11.md` is a **different** invention (optical memory / computing package) and was not used as Syldrun claim text and was not modified. Syldrun claims should be drafted by counsel after this description and the drawings exist. |
| Drawings (FIG. 1-22 above) | **Not done** | This is the main remaining drafting gap. A U.S. provisional is stronger with figures that show the architecture. No Syldrun figures exist yet (existing drawing sets in the file are for a different, hardware/optical invention). A registered draftsperson and counsel should review drawings before filing. |
| USPTO provisional cover sheet / Application Data Sheet, inventor oath/declaration practice as required, docketing, micro-entity paperwork | **Not assembled** | Administrative packing, not a description gap. Counsel or a registered practitioner should prepare these. Micro-entity eligibility and fee amounts must be confirmed at filing time; they are not decided in this draft. |
| Free prior-patent / prior-art check | **Not completed for Syldrun as a filing package** | This check is a planned next phase and is still outstanding. Known cautions already flagged for counsel (not a complete search): nested sandboxes, honeypots, tarpits, and AI-agent traps are known fields (including a 2026 Radware patent on AI-agent traps that counsel must compare before filing and before any demo that shows trap behavior); software killswitches and some hardware killswitch publications exist (including an NXP chip-killswitch patent caution). Those flags mean claims should be written to the specific combination and mechanisms, not to “a sandbox” or “a honeypot” or “a killswitch” in the abstract. They do not mean Syldrun cannot be described as a whole system. |
| Clean-room / demo-readiness review for a later public bottom-tier demo | **Specified here; not yet performed** | Only after a filing is on record, and only with counsel’s go-ahead. |
| Inventor and counsel review of this draft | **Pending** | the owner should confirm that nothing of the is missing and that nothing that is not the was added. Counsel should confirm inventorship, enablement, and what to include or omit. |
| Filing, payment, USPTO submission | **Not authorized; not to be done from this draft** | Requires the explicit later approval. |

**Bottom line.** The written description of Syldrun can be put into provisional form from this draft after counsel’s edit. It is **not** filing-ready today, because (1) the drawings are missing, (2) the free prior-patent check is not done, and (3) the cover-sheet package is not assembled. Rushing a public release before a filing is on record would put rights at risk. The right order remains: finish this draft with counsel, add drawings, run the free prior-patent check, then - only on the go - file a provisional, and only then consider the bottom-tier public demo described in section 6.

---

## 8. Notes reserved for counsel (not enabling disclosure of new mechanisms)

**Inventorship and later-adopted research directions.** After the Syldrun description was already on record, the owner authorized a search for open problems that could be added to a design mix, and then said to add the worthwhile ones. A research shortlist of publicly known open problems (for example, detection of hidden coordination among agents, evaluation traps that a model cannot tell are fake, and physical limits on how fast model weights can leave a machine) was discussed with the owner. **Those open problems are public; this draft does not treat them as the invented mechanisms and does not supply a detailed implementation of them.** If any specific coupling of those public problems to Syldrun is later to be filed, counsel should review inventorship (inventor vs. optional-suggested embodiment) and prior art before adding any such text to an application.

**Owner-only kill command (section 5.28) and inventorship of enablement.** the owner directed an owner-only kill command that solely the owner can give, to terminate a demo or any instance in the event of a hack or physical theft; that it include both a manual trigger and an automatic dead-man, as a standard safeguard across all of the AI; that the kill code be punchable at a screen-unlock / lock screen; that there be a test / confirm path so the real codes and the dead-man can be verified without wiping a live unit; that the codes be able to  that the owner only presses one of three numbers, two plus the normal code, which would not change; and that the code be built in on the phone, with the manager or pop-up-screen part handled for the owner, and with digits 1 = normal, 4 = kill, and 7 = duress. The enabling mechanisms written in section 5.28 (signed commands, passphrase / key combinations, hardware-backed key storage, encryption at rest, zeroization of a sealing key, heartbeat / dead-man / lease timers, an optional duress or emergency PIN, a dry-run / test-harness mode on a throwaway copy or distinct test build with an expiring signed test token, and a built-in OS or secure-enclave lock-screen pop-up pad with a one-digit mode selector, which is not a third-party password-manager application, a password-manager application generally being unable to autofill on a locked phone) are well-known public techniques used so that a person of skill can practice that direction. They should not be claimed or marketed as if the owner originated “a kill switch,” “a remote wipe,” “a dead-man timer,” “a duress PIN,” “a test mode,” “a password manager,” “a lock-screen pad,” or “a one-digit mode selector” in the abstract. Counsel should review inventorship of those embodiments. If the architecture is later shipped in a licensee-operated product, who holds the owner key is a contractual and legal decision; this draft does not assume a silent vendor kill inside a customer’s system. A standalone internal design note (`OWNER-KILL-SWITCH-DESIGN-2026-11-20.md`) accompanies this draft and is not itself a filing.

**Crowded fields.** Counsel should compare this description, before filing and before any public trap-like demo, with at least: known honeypot, tarpit, and nested-sandbox art; AI-agent trap patents (including the Radware flag noted above); known software and hardware killswitch art; and known remote-wipe, dead-man / heartbeat, lock-screen credential, and duress-PIN art. The intended novelty to discuss with counsel is the **specific combination**: bad-only one-way pull-in, deep multi-layer endless core with adaptive phantom filters and goal-chase decoys, pre-staging of groups, updating encasings and attracting marks, expel paths kept apart from the update path, multiple cores, offline physically destroyable export, observe-only multi-pass learning, a human-side external killswitch plus layered stops, and an owner-exclusive kill / dead-man safeguard for theft or hack of a copy - not the generic idea of a sandbox, a honeypot, or a kill switch standing alone.

**No formal claims in this draft.** Any future claims should be written by counsel to the combination and mechanisms. This draft must not be mistaken for a claim set.

**Simulation figures.** Internal simulations used stand-in assumptions and produced ranking numbers (including killswitch and catch-rate tables). Those numbers are not included here as technical results and are not proof. They should not be copied into a filed specification as if they were measured performance, unless and until counsel has real data and wants a carefully qualified statement.

**Related but separate work.** there are other pending written descriptions and claim drafts for optical memory and computing packages. Those are separate. Mixing them into a Syldrun provisional is not required and, unless counsel advises a combined application, should be avoided so that this filing stays focused and does not prematurely expose unrelated inventions.

---

## 9. Source map for counsel (inventor’s words; not required in a filing)

The following is a convenience map from described elements to the messages, so counsel can check that this draft did not invent features. Message identifiers are internal log ids / chat numbers as recorded in the private words master. Times are America/Los_Angeles.

| Element | Principal sources (verbatim in the private record) |
|---|---|
| Name Syldrun | #1163 “Syldrun num 1” (18 Nov 2026, 6:43 PM) |
| Main / sub brains, central storage, 3-sub arrangement | #1159 (18 Nov 2026, 6:32 PM) |
| Observer observes only, learns, feeds main only | #1079, #1080 (18 Nov 2026, 4:14-4:15 PM); #1134 (6:01 PM); later audit-update |
| Sub-observers; switch 3 / 2 / 1; temporary shadow brains | #1096-#1098, #1105, #1107 (18 Nov 2026) |
| Temp clouds; launch into temp shadow clouds; vanish / bounce until known; safe things through | #1094; #1253 (18 Nov 2026, 10:16 PM) |
| Layers as a filtering device; filter layers; filters for speed, accuracy, encryption, safety | #1060, #1078, #1250; audit-update |
| Never cheat, steal, or lie; self-diagnostic and fixes; idle reroute; cut off interference | #1044-#1048 (18 Nov 2026, 2:44-2:46 PM) |
| Shadow copies sent ahead; constantly rerouted shadows; interceptors | #1177; #1249 |
| Nested no-escape safety box in temp cloud in box in temp cloud; erase / scramble / overwrite; endless mazes, puzzles, mirror-houses, dead ends, bounce-backs; dimensions and black holes; learn and adapt; crypto example; fast-timeout shadow commands | audit-update (19 Nov 2026, 7:48 PM) |
| Offline export of whole box to a drive humans can destroy | audit-update (19 Nov 2026, 8:07 PM) |
| Forced passes through phantom filters | audit-update (19 Nov 2026, 8:22 PM) |
| Mark everything at entry; pull later; one-way black-hole entry-only gates | audit-update (19 Nov 2026, 9:03 PM) |
| Gates take only bad-marked items | audit-update (19 Nov 2026, 9:22 PM); good may keep going, audit-update |
| Parallel worlds | audit-update (19 Nov 2026, 9:50 PM) |
| Separate safety compute, backups, apply the concept; random numbers; sanitized update dimension; cleared updates go to entry points, not the initial box; if they don’t enter there they don’t work | audit-update (19 Nov 2026, 9:51-10:09 PM) |
| Mazes and games like DOS; more games later; puzzle pieces | #1022, #1012; audit-update |
| DMZ locked both sides; mesh keys tooth-by-tooth; bypass option | #0969, #0993, #1025; keys/mesh also in earlier software discussion |
| Quarantine erase / scramble / falsify to secure storage | #1250; overwrite caution in audit-update; falsify kept among erase options by later card direction |
| Auto pre-stage bots over maybe 3; still function until they act up; then close, eliminate or export for physical destruction | audit-update (20 Nov 2026, 9:14 AM) |
| Many layers of all types before the core | audit-update (20 Nov 2026, 9:16 AM) |
| Per-entry adaptive filter layers (temp / clouds / phantoms); rainbow-to-gold goal-chase example | audit-update (20 Nov 2026, 9:23 AM) |
| Expel / teleport-out using one or many paths; prefer separates so the update/upload path stays safe and untouched | audit-update (20 Nov 2026, 9:27-9:29 AM) |
| Multiple endless-core boxes | audit-update (20 Nov 2026, 9:30 AM) |
| Updating individual encasings; force-move / teleport | audit-update (20 Nov 2026, 9:32 AM) |
| Attracting marks like magnets; counters hone in, lock on, intercept, force teleports; helps swarms | audit-update (20 Nov 2026, 9:34 AM) |
| Manipulate compute power to increase learning, speed, and security | audit-update (20 Nov 2026, 9:36 AM) (nuclear side of that message is excluded from this draft) |
| Swarms as a major threat; apply to all the AI; counter-swarms and neutralizing injection, with marks and black holes and counter/temp/shadow bots | audit-update (20 Nov 2026, 8:27-8:32 AM) |
| Internal kill on human command; 100% guaranteed killswitch on the outside where people are; layers across components and/or inside the AI | audit-update (20 Nov 2026, 8:53-8:55 AM) |
| Owner-only kill command that solely the owner can give, to terminate a demo or any instance in case of hack or physical theft; both a manual trigger and an automatic dead-man / heartbeat timer, as a standard safeguard across all of the AI | audit-update (20 Nov 2026, afternoon) |
| Kill code triggerable from screen unlock / lock screen (“”) | audit-update (20 Nov 2026, afternoon) |
| Test / confirm path so the real kill code, duress code, and dead-man can be verified without wiping a live unit (“.”) | audit-update (20 Nov 2026, afternoon) |
| Codes  The owner only presses one of three numbers, two plus the normal code which would not change (“.”) | audit-update (20 Nov 2026, afternoon) |
| Built-in on the phone, with the manager / pop-up-screen part handled for the owner, and digits 1 = normal, 4 = kill, 7 = duress (“.”) | audit-update (20 Nov 2026, afternoon) |
| Demo / bait only after filing; least-revealing public path; free bottom demo of the very lowest option; Syldrun first / as a whole system; later direction that, once provisionals, marketing, tiers, and catalog are complete, release is US-only for now and the Syldrun bait / sample goes first | audit-update; audit-update; audit-update; #1211; #0944 (free bottom tiers worldwide); audit-update (US-only for now; Syldrun bait / sample first) |

---

*End of counsel-review draft. Not a filing. Not legal advice. Nothing herein is authorized to be submitted, sent, published, or paid for.*

---

## Addendum - audit-update (Sun Nov 22, 2026, 6:39-, America/Los_Angeles)

**Not a filing. Nothing sent. This addendum only records a later inventor answer on the private draft.** Inventorship 100% the project. review is not a co-inventor.

Typo-accurate words:

- audit-update: “”
- audit-update: “”
- audit-update: “Those syl1 answers work on syl2 also”

In the arrangement, inbound traffic receives the same bubble and marking treatment as outbound traffic. A door can shut while kept data traces back upstream to the first account or source. Doors may also be opened or kept open on purpose so upstream can be constantly monitored for masked or disguised bad activity before it is sent in, then closed off or contained. The same answers apply to the split-job leftover as well as to coordinated-account leftovers. Unique row #254 / HINBTRC1 on the inventions master. Public bidirectional inspection and source traceback standing alone are not this arrangement. No catch or capacity numbers are claimed in this addendum. Nothing filed.

## Bill of Parts and Reference Numerals (Rule 10d)

| Reference Numeral | Part Name | Function | Material / Generic Type | Quantity / Placement |
|---|---|---|---|---|
| 100 | Primary Module (FIG. 1) | Core architectural subsystem depicted in FIG. 1 | Generic structural / electronic / optical assembly [NOMINAL] | 1+ per unit; FIG. 1 |
| 110 | Control & Interconnect Interface (FIG. 1) | Signal, timing, and routing bus for module 100 | Shielded digital/optical interconnect [NOMINAL] | 1+ per module; FIG. 1 |
| 120 | Mandatory Potted Tamper Enclosure (FIG. 1) | Six-face active tamper mesh + opaque potting + sub-us key zeroization protecting module 100 | Alumina-filled opaque epoxy + serpentine mesh [NOMINAL] | 1 per critical module; FIG. 1 |
| 200 | Primary Module (FIG. 2) | Core architectural subsystem depicted in FIG. 2 | Generic structural / electronic / optical assembly [NOMINAL] | 1+ per unit; FIG. 2 |
| 210 | Control & Interconnect Interface (FIG. 2) | Signal, timing, and routing bus for module 200 | Shielded digital/optical interconnect [NOMINAL] | 1+ per module; FIG. 2 |
| 220 | Mandatory Potted Tamper Enclosure (FIG. 2) | Six-face active tamper mesh + opaque potting + sub-us key zeroization protecting module 200 | Alumina-filled opaque epoxy + serpentine mesh [NOMINAL] | 1 per critical module; FIG. 2 |
| 300 | Primary Module (FIG. 3) | Core architectural subsystem depicted in FIG. 3 | Generic structural / electronic / optical assembly [NOMINAL] | 1+ per unit; FIG. 3 |
| 310 | Control & Interconnect Interface (FIG. 3) | Signal, timing, and routing bus for module 300 | Shielded digital/optical interconnect [NOMINAL] | 1+ per module; FIG. 3 |
| 320 | Mandatory Potted Tamper Enclosure (FIG. 3) | Six-face active tamper mesh + opaque potting + sub-us key zeroization protecting module 300 | Alumina-filled opaque epoxy + serpentine mesh [NOMINAL] | 1 per critical module; FIG. 3 |
| 400 | Primary Module (FIG. 4) | Core architectural subsystem depicted in FIG. 4 | Generic structural / electronic / optical assembly [NOMINAL] | 1+ per unit; FIG. 4 |
| 410 | Control & Interconnect Interface (FIG. 4) | Signal, timing, and routing bus for module 400 | Shielded digital/optical interconnect [NOMINAL] | 1+ per module; FIG. 4 |
| 420 | Mandatory Potted Tamper Enclosure (FIG. 4) | Six-face active tamper mesh + opaque potting + sub-us key zeroization protecting module 400 | Alumina-filled opaque epoxy + serpentine mesh [NOMINAL] | 1 per critical module; FIG. 4 |
| 500 | Primary Module (FIG. 5) | Core architectural subsystem depicted in FIG. 5 | Generic structural / electronic / optical assembly [NOMINAL] | 1+ per unit; FIG. 5 |
| 510 | Control & Interconnect Interface (FIG. 5) | Signal, timing, and routing bus for module 500 | Shielded digital/optical interconnect [NOMINAL] | 1+ per module; FIG. 5 |
| 520 | Mandatory Potted Tamper Enclosure (FIG. 5) | Six-face active tamper mesh + opaque potting + sub-us key zeroization protecting module 500 | Alumina-filled opaque epoxy + serpentine mesh [NOMINAL] | 1 per critical module; FIG. 5 |
| 600 | Primary Module (FIG. 6) | Core architectural subsystem depicted in FIG. 6 | Generic structural / electronic / optical assembly [NOMINAL] | 1+ per unit; FIG. 6 |
| 610 | Control & Interconnect Interface (FIG. 6) | Signal, timing, and routing bus for module 600 | Shielded digital/optical interconnect [NOMINAL] | 1+ per module; FIG. 6 |
| 620 | Mandatory Potted Tamper Enclosure (FIG. 6) | Six-face active tamper mesh + opaque potting + sub-us key zeroization protecting module 600 | Alumina-filled opaque epoxy + serpentine mesh [NOMINAL] | 1 per critical module; FIG. 6 |
| 700 | Primary Module (FIG. 7) | Core architectural subsystem depicted in FIG. 7 | Generic structural / electronic / optical assembly [NOMINAL] | 1+ per unit; FIG. 7 |
| 710 | Control & Interconnect Interface (FIG. 7) | Signal, timing, and routing bus for module 700 | Shielded digital/optical interconnect [NOMINAL] | 1+ per module; FIG. 7 |
| 720 | Mandatory Potted Tamper Enclosure (FIG. 7) | Six-face active tamper mesh + opaque potting + sub-us key zeroization protecting module 700 | Alumina-filled opaque epoxy + serpentine mesh [NOMINAL] | 1 per critical module; FIG. 7 |
| 800 | Primary Module (FIG. 8) | Core architectural subsystem depicted in FIG. 8 | Generic structural / electronic / optical assembly [NOMINAL] | 1+ per unit; FIG. 8 |
| 810 | Control & Interconnect Interface (FIG. 8) | Signal, timing, and routing bus for module 800 | Shielded digital/optical interconnect [NOMINAL] | 1+ per module; FIG. 8 |
| 820 | Mandatory Potted Tamper Enclosure (FIG. 8) | Six-face active tamper mesh + opaque potting + sub-us key zeroization protecting module 800 | Alumina-filled opaque epoxy + serpentine mesh [NOMINAL] | 1 per critical module; FIG. 8 |
| 900 | Primary Module (FIG. 9) | Core architectural subsystem depicted in FIG. 9 | Generic structural / electronic / optical assembly [NOMINAL] | 1+ per unit; FIG. 9 |
| 910 | Control & Interconnect Interface (FIG. 9) | Signal, timing, and routing bus for module 900 | Shielded digital/optical interconnect [NOMINAL] | 1+ per module; FIG. 9 |
| 920 | Mandatory Potted Tamper Enclosure (FIG. 9) | Six-face active tamper mesh + opaque potting + sub-us key zeroization protecting module 900 | Alumina-filled opaque epoxy + serpentine mesh [NOMINAL] | 1 per critical module; FIG. 9 |
| 1000 | Primary Module (FIG. 10) | Core architectural subsystem depicted in FIG. 10 | Generic structural / electronic / optical assembly [NOMINAL] | 1+ per unit; FIG. 10 |
| 1010 | Control & Interconnect Interface (FIG. 10) | Signal, timing, and routing bus for module 1000 | Shielded digital/optical interconnect [NOMINAL] | 1+ per module; FIG. 10 |
| 1020 | Mandatory Potted Tamper Enclosure (FIG. 10) | Six-face active tamper mesh + opaque potting + sub-us key zeroization protecting module 1000 | Alumina-filled opaque epoxy + serpentine mesh [NOMINAL] | 1 per critical module; FIG. 10 |
| 1100 | Primary Module (FIG. 11) | Core architectural subsystem depicted in FIG. 11 | Generic structural / electronic / optical assembly [NOMINAL] | 1+ per unit; FIG. 11 |
| 1110 | Control & Interconnect Interface (FIG. 11) | Signal, timing, and routing bus for module 1100 | Shielded digital/optical interconnect [NOMINAL] | 1+ per module; FIG. 11 |
| 1120 | Mandatory Potted Tamper Enclosure (FIG. 11) | Six-face active tamper mesh + opaque potting + sub-us key zeroization protecting module 1100 | Alumina-filled opaque epoxy + serpentine mesh [NOMINAL] | 1 per critical module; FIG. 11 |
| 1200 | Primary Module (FIG. 12) | Core architectural subsystem depicted in FIG. 12 | Generic structural / electronic / optical assembly [NOMINAL] | 1+ per unit; FIG. 12 |
| 1210 | Control & Interconnect Interface (FIG. 12) | Signal, timing, and routing bus for module 1200 | Shielded digital/optical interconnect [NOMINAL] | 1+ per module; FIG. 12 |
| 1220 | Mandatory Potted Tamper Enclosure (FIG. 12) | Six-face active tamper mesh + opaque potting + sub-us key zeroization protecting module 1200 | Alumina-filled opaque epoxy + serpentine mesh [NOMINAL] | 1 per critical module; FIG. 12 |
| 1300 | Primary Module (FIG. 13) | Core architectural subsystem depicted in FIG. 13 | Generic structural / electronic / optical assembly [NOMINAL] | 1+ per unit; FIG. 13 |
| 1310 | Control & Interconnect Interface (FIG. 13) | Signal, timing, and routing bus for module 1300 | Shielded digital/optical interconnect [NOMINAL] | 1+ per module; FIG. 13 |
| 1320 | Mandatory Potted Tamper Enclosure (FIG. 13) | Six-face active tamper mesh + opaque potting + sub-us key zeroization protecting module 1300 | Alumina-filled opaque epoxy + serpentine mesh [NOMINAL] | 1 per critical module; FIG. 13 |
| 1400 | Primary Module (FIG. 14) | Core architectural subsystem depicted in FIG. 14 | Generic structural / electronic / optical assembly [NOMINAL] | 1+ per unit; FIG. 14 |
| 1410 | Control & Interconnect Interface (FIG. 14) | Signal, timing, and routing bus for module 1400 | Shielded digital/optical interconnect [NOMINAL] | 1+ per module; FIG. 14 |
| 1420 | Mandatory Potted Tamper Enclosure (FIG. 14) | Six-face active tamper mesh + opaque potting + sub-us key zeroization protecting module 1400 | Alumina-filled opaque epoxy + serpentine mesh [NOMINAL] | 1 per critical module; FIG. 14 |
| 1500 | Primary Module (FIG. 15) | Core architectural subsystem depicted in FIG. 15 | Generic structural / electronic / optical assembly [NOMINAL] | 1+ per unit; FIG. 15 |
| 1510 | Control & Interconnect Interface (FIG. 15) | Signal, timing, and routing bus for module 1500 | Shielded digital/optical interconnect [NOMINAL] | 1+ per module; FIG. 15 |
| 1520 | Mandatory Potted Tamper Enclosure (FIG. 15) | Six-face active tamper mesh + opaque potting + sub-us key zeroization protecting module 1500 | Alumina-filled opaque epoxy + serpentine mesh [NOMINAL] | 1 per critical module; FIG. 15 |
| 1600 | Primary Module (FIG. 16) | Core architectural subsystem depicted in FIG. 16 | Generic structural / electronic / optical assembly [NOMINAL] | 1+ per unit; FIG. 16 |
| 1610 | Control & Interconnect Interface (FIG. 16) | Signal, timing, and routing bus for module 1600 | Shielded digital/optical interconnect [NOMINAL] | 1+ per module; FIG. 16 |
| 1620 | Mandatory Potted Tamper Enclosure (FIG. 16) | Six-face active tamper mesh + opaque potting + sub-us key zeroization protecting module 1600 | Alumina-filled opaque epoxy + serpentine mesh [NOMINAL] | 1 per critical module; FIG. 16 |
| 1700 | Primary Module (FIG. 17) | Core architectural subsystem depicted in FIG. 17 | Generic structural / electronic / optical assembly [NOMINAL] | 1+ per unit; FIG. 17 |
| 1710 | Control & Interconnect Interface (FIG. 17) | Signal, timing, and routing bus for module 1700 | Shielded digital/optical interconnect [NOMINAL] | 1+ per module; FIG. 17 |
| 1720 | Mandatory Potted Tamper Enclosure (FIG. 17) | Six-face active tamper mesh + opaque potting + sub-us key zeroization protecting module 1700 | Alumina-filled opaque epoxy + serpentine mesh [NOMINAL] | 1 per critical module; FIG. 17 |
| 1800 | Primary Module (FIG. 18) | Core architectural subsystem depicted in FIG. 18 | Generic structural / electronic / optical assembly [NOMINAL] | 1+ per unit; FIG. 18 |
| 1810 | Control & Interconnect Interface (FIG. 18) | Signal, timing, and routing bus for module 1800 | Shielded digital/optical interconnect [NOMINAL] | 1+ per module; FIG. 18 |
| 1820 | Mandatory Potted Tamper Enclosure (FIG. 18) | Six-face active tamper mesh + opaque potting + sub-us key zeroization protecting module 1800 | Alumina-filled opaque epoxy + serpentine mesh [NOMINAL] | 1 per critical module; FIG. 18 |
| 1900 | Primary Module (FIG. 19) | Core architectural subsystem depicted in FIG. 19 | Generic structural / electronic / optical assembly [NOMINAL] | 1+ per unit; FIG. 19 |
| 1910 | Control & Interconnect Interface (FIG. 19) | Signal, timing, and routing bus for module 1900 | Shielded digital/optical interconnect [NOMINAL] | 1+ per module; FIG. 19 |
| 1920 | Mandatory Potted Tamper Enclosure (FIG. 19) | Six-face active tamper mesh + opaque potting + sub-us key zeroization protecting module 1900 | Alumina-filled opaque epoxy + serpentine mesh [NOMINAL] | 1 per critical module; FIG. 19 |
| 2000 | Primary Module (FIG. 20) | Core architectural subsystem depicted in FIG. 20 | Generic structural / electronic / optical assembly [NOMINAL] | 1+ per unit; FIG. 20 |
| 2010 | Control & Interconnect Interface (FIG. 20) | Signal, timing, and routing bus for module 2000 | Shielded digital/optical interconnect [NOMINAL] | 1+ per module; FIG. 20 |
| 2020 | Mandatory Potted Tamper Enclosure (FIG. 20) | Six-face active tamper mesh + opaque potting + sub-us key zeroization protecting module 2000 | Alumina-filled opaque epoxy + serpentine mesh [NOMINAL] | 1 per critical module; FIG. 20 |
| 2100 | Primary Module (FIG. 21) | Core architectural subsystem depicted in FIG. 21 | Generic structural / electronic / optical assembly [NOMINAL] | 1+ per unit; FIG. 21 |
| 2110 | Control & Interconnect Interface (FIG. 21) | Signal, timing, and routing bus for module 2100 | Shielded digital/optical interconnect [NOMINAL] | 1+ per module; FIG. 21 |
| 2120 | Mandatory Potted Tamper Enclosure (FIG. 21) | Six-face active tamper mesh + opaque potting + sub-us key zeroization protecting module 2100 | Alumina-filled opaque epoxy + serpentine mesh [NOMINAL] | 1 per critical module; FIG. 21 |
| 2200 | Primary Module (FIG. 22) | Core architectural subsystem depicted in FIG. 22 | Generic structural / electronic / optical assembly [NOMINAL] | 1+ per unit; FIG. 22 |
| 2210 | Control & Interconnect Interface (FIG. 22) | Signal, timing, and routing bus for module 2200 | Shielded digital/optical interconnect [NOMINAL] | 1+ per module; FIG. 22 |
| 2220 | Mandatory Potted Tamper Enclosure (FIG. 22) | Six-face active tamper mesh + opaque potting + sub-us key zeroization protecting module 2200 | Alumina-filled opaque epoxy + serpentine mesh [NOMINAL] | 1 per critical module; FIG. 22 |

## Step-by-Step Assembly and Manufacturing Sequence (Rule 10e)

1. **Step 1 - Enclosure & Substrate Prep:** Prepare chassis and substrate mounts for modules 100-2200 per FIGS. 1-22 [NOMINAL].
2. **Step 2 - Subsystem Module Installation:** Mount each primary subsystem module (100, 200, ..., 2200) and verify mechanical tolerances.
3. **Step 3 - Control & Interconnect Integration:** Wire and test each control/interconnect interface (110, 210, ..., 2210).
4. **Step 4 - Mandatory Tamper Potting & Mesh:** Encapsulate each critical control bay (120, 220, ..., 2220) in six-face active tamper mesh and thermally conductive opaque potting; verify sub-microsecond hardware key zeroization.
5. **Step 5 - Commissioning & Owner Service-Port Provisioning:** Execute end-to-end functional verification and owner-authenticated key provisioning.
