# COMPATIBILITY-BRIDGING GPU SOFTWARE PLATFORM WITH A SEALED-ZONE INSTRUCTION TRANSLATOR, TIERED HYBRID UNLOCK, AND WHOLE-DIFFERENCE ROUNDING

**PROVISIONAL APPLICATION FOR PATENT**

Inventor and applicant: the project. No co-inventor.  
Docket: JX-PPA-014

## Cross-reference and government interest

None. This application was not made with U.S. government support.

## Technical field

This disclosure relates to software platforms that let programs written for an existing graphics-processing-unit (GPU) or accelerator programming platform run on a different, native platform, and more particularly to a hybrid software package that carries both an existing-platform execution path and a native execution path, a sealed matching zone in which instructions of the two sides are translated without either side seeing the other, a rounding rule that keeps vendor-identical answers while retaining the exact remainder, and a tiered product ladder in which use of the existing platform is progressively limited.

## Background (public, not the invention)

Accelerator programming platforms are known. One widely used example is CUDA, a trademark of NVIDIA Corporation, which provides a programming language extension, a compiler, a runtime and driver, libraries, and tools, and on which machine-learning frameworks and many applications depend. A program written for such a platform is generally tied to that vendor's hardware and software stack.

Also known, standing alone: binary translation and instruction-mapping tables; source-to-source porting tools; confidential-computing enclaves; standard ciphers such as AES; server-based software licensing and unlock tokens; code obfuscation by shuffling, decoys, and junk steps; redundant or lockstep execution; job schedulers that order work by size or duration; wavelength-division and time-slot coding; error-free transformations used in compensated summation; and round-half-to-even arithmetic. Each of these, by itself, is public background and is not claimed as the invention.

A developer community that has years of habits, code, and tools built on an existing platform will not move to a new platform that requires a complete rewrite, even if the new platform is better. There is a need for a platform that works with the existing platform and with the new one at the same time, that keeps familiar parts while the rest is reinvented, that gives the same answers number for number, and that moves users across in steps.

## Summary

The software platform described here is a replacement for an existing accelerator programming platform. It is released as a ladder of packages rather than one product. In each package a hybrid carries all of the existing-platform ("vendor") path and all of the native ("pure") path. Execution starts on the vendor path. The native path lines up in parallel in encrypted form. An unlock, run from the platform owner's servers, enables native portions according to the user's tier. As the tier rises, use of the vendor path is progressively limited and the native share grows, so that users switch over while their existing work keeps running. A pure version from the floor up is also provided, so that even free tiers can switch.

Translation between the two sides happens in a sealed matching zone that is locked and blocked from both sides. Vendor-side and native-side representations enter encrypted, are matched inside the zone without being visible to anything or anyone, and then exit. In embodiments the zone is entered with two or more keys, each tooth of each key being held in its own locked box with its own code, so that the teeth unlock only inside the zone and then mesh. A one-way relay variant wipes the vendor-side copy in the zone to a placeholder, lets the native side take over the placeholder only after the wipe completes, erases the previous vendor instruction, and continues on to the application. A bypass variant goes directly without the zone.

Vendor-identical answers are kept by a whole-difference rounding rule: any rounding goes to the vendor side as a rounded total, while the native side takes the difference back in whole, so that the exact value equals the vendor result plus the retained difference.

The platform is sold in four pieces matched to user level: a guide for beginners, test kits for PC "elite" users, a tool for mid-level companies and products, and the translator for the top tiers, experts, and large companies. The translator is the core piece; building it lets the other pieces follow from it.

## Brief description of the drawings

FIG. 1 is a block diagram of the overall system: application, vendor side, sealed matching zone, native side, processor, and unlock servers.

FIG. 2 shows the tier ladder with bottom, middle, and top bands, the four product pieces, and the vendor share decreasing while the native share increases.

FIG. 3 is a flow chart of starting on the vendor path, lining up the native path in parallel while encrypted, requesting the unlock, and enabling native portions by tier.

FIG. 4 shows the sealed matching zone entered by keys whose teeth are each held in a locked box with its own code, and the meshing inside the zone.

FIG. 5 shows the one-way relay (wipe to placeholder, takeover after the wipe, erase previous, continue to the application) and the direct bypass and thin-wall alternatives.

FIG. 6 shows the whole-difference rounding rule and the zero-and-restamp variant.

FIG. 7 shows the branching ("veins") routing with steered tags and loop links, the short path and long path with assigned delays, and the short-path shadow command table with timers.

FIG. 8 shows the brains: one to three main brains, the background observer brain, sub-observer brains, temporary shadow brains, the boxes, and job routing by strength of task and duration.

FIG. 9 shows the software layers acting as filters in the priority order runtime/driver, hardware floor, compiler, applications, libraries, language, each running the named checks and bouncing faulty items back.

FIG. 10 shows instruction handling: too big for the format, too small for the format, not-a-number, compare-and-jump, and store/load with arithmetic.

FIG. 11 shows the memory with a sealed cloud copy and the personal, buyer, third-party, and temporary clouds.

FIG. 12 shows the coder view: vendor parts visible, native parts only in locked, shuffled rooms with feigned rooms, and the encasing shield on the wire.

FIG. 13 shows the processor-side flow in which the processor receives vendor or application instructions, encrypted shadow copies pass both ways, and the lowest hybrid is plugged into existing frameworks and applications.

## Detailed description

The following describes embodiments. Reference numerals refer to the drawings. Words such as "may," "in some embodiments," and "for example" mean the feature is optional. Any combination of the features described may be used. Implementation examples labeled as known are non-limiting ways a person of ordinary skill could practice the architecture.

### 1. Overall system (FIG. 1)

A system 100 includes an application 102 written for an existing accelerator platform, a vendor side 104 that understands the existing platform's instructions, a native side 106 that implements the platform, a sealed matching zone 108 between them, a processor 110 (a GPU, CPU, or other accelerator, including the chips), and unlock servers 112 operated by the platform owner. The servers 112 hold a list 114 of the items on the vendor side, so that the native side knows how to encrypt and transfer each one.

The platform's purpose is to replace the existing platform, not only to coexist with it. It must work with current software and with the native platform, so that users can work on both; it must be better, so that users want to switch; and familiar parts, habits, and cores stay as long as they do not compromise performance, while the rest is reinvented, so that learning the new platform is more like an add-on than a whole new game.

The commands given to the system in embodiments are: never take other parties' data, only keep its own; always protect all data; do all math and move data in the best ways available; turn the vendor instruction into the native answer; reason about and weigh tasks and sort them in priority order; always save and back up without sacrificing speed or optimization; update, learn, and improve itself; look for outside interference and cut it off so that nothing corrupts; reroute idle capacity and extra energy appropriately; never cheat, steal, or lie; run self-diagnostics and fixes; and .

### 2. Tier ladder and the four pieces (FIG. 2)

The platform is released as a ladder of packages 200. The ladder has at least two bottom tiers 202, at least four middle tiers 204, and at least three top tiers 206. The software tiers follow the tiers of the hardware they run on, with the hardware tier numbers dictating the number of software tiers, and the software versions follow the hardware generations.

- Bottom tiers 202 carry a starter hybrid and a free pure version, and the **guide** 210 for beginners. They are free.
- The first middle tier is free, to help the jump. Middle tiers 204 carry middle hybrids built for middle-tier hardware and **test kits** 212 for PC "elite" users, whose kits match the middle-tier progression. The remaining middle tiers are paid at rising prices.
- Upper tiers carry the **tool** 214 for mid-level companies and products.
- Top tiers 206 carry the full native platform and the **translator** 216 for experts and large companies. Higher tiers may be kept secret and offered under non-disclosure agreements and contracts.

Lower and commercial tiers may be free and military and private tiers may carry the better versions. Access may be gated by region 218; for example, free bottom tiers may be offered worldwide; the first free middle tier may be free abroad only where that does not jeopardize things, and otherwise paid abroad; and the upper and top tiers may be offered domestically only, with exceptions for allies or others under special agreements and the required approvals. The region rules are kept flexible so that custom packages can be tailored. Preferred customers who bought a prior version may be offered a swap for an extra payment that is less than the full amount. Packages may be sold, rented, or licensed.

Within the hybrids the vendor share 220 is progressively limited as the tier rises, and the native share 222 grows, so that users move over. Because the native platform is also better and runs other work better, users have a further reason to move. The step from the first middle tier onward is the main step: learning the hybrids and then the free pure version eases the transition.

### 3. Hybrid start, parallel line-up, and unlock (FIG. 3)

Each hybrid contains all of the vendor path and all of the native path, and is programmed to split them appropriately for each tier. At step 302 execution starts on the vendor path. At step 304 the native path lines up in parallel while encrypted. At step 306 the hybrid takes the original known values and encrypts them, and encrypts the normal vendor path, shielding it so that coders cannot go further. At step 308 the hybrid requests an unlock from the servers 112; all unlocks run from the platform owner's main servers, where everything is locked. At step 310, if the unlock is granted for the user's tier, the native portions for that tier are enabled. At step 312 the hybrid decrypts only what is needed and runs it. At step 314 the application is eventually switched over to the native platform: it opens on the vendor path and the unlock moves it to the native path. An unlock may, in one known implementation, be a signed, expiring, revocable per-user token.

### 4. Sealed matching zone with keys (FIG. 4)

The sealed matching zone 108 is locked and blocked from both sides. Representations from the vendor side 402 and the native side 404 enter encrypted, match freely inside the zone without anything or anyone seeing, and then exit.

In embodiments two keys 406, 408 are inserted into the zone. Each key has teeth 410, and each tooth goes in with its own code, locked in a box 412. When the boxes enter the zone they unlock safely, and the teeth of one key connect to the teeth of the other so that the teeth close, mesh, and connect. More than two keys may be used ("multi-key"): one, two, three, or more keys may be meshed as appropriate or best for the case. With three keys, any two may mesh. Keys may be arranged on an x-axis and a y-axis, and clock-and-gear arrangements may be used, and all combinations may be tried and the best chosen.

Instructions may be matched using numbered identifiers given in a fixed order (for example primes, or odds and evens in order) so that the zone knows how to match or use equations. The identifiers may be carried in any of the codes: binary ones and zeros, primes, odds and evens, the alphabet, Braille, Roman numerals, tiny tally lines, or dots, alone or combined, including codes chosen so that no rounding is left. In one implementation, when the vendor changes its list, existing identifiers are kept and new names are added, so that the servers' list stays current and the same answers are returned.

Alternative carriers inside the zone include colour, light frequency, sound, vibration, flashes, and ones and zeros; light may go in as coloured light whose frequency is the matcher, or normal light may go in and be split into a spectrum (the reverse). Bouncing in the manner of radar, sonar, or spectra; prism-angle reflection so that energy hits only the correct places or sensors; vanishing-ink principles in which metals, electrons, or fields move a mark; puzzle pieces in which only certain pieces connect to form a total picture; inverted roots, tree veins, or helices in which each item is marked going in and finds its partner on pre-planned paths or by magnetic means; organic and periodic-table or molecular layouts such as a nautilus shell, whole, split, or sliced; golden-ratio and pi spacing; information assigned as weights; game boards and their rules such as checkers, chess, go, mahjong, dominoes, Connect 4, mazes, and early computer games; and the way brains send, receive, and store signals, including their shape even when open, halved, or in pieces, are further embodiments. In one embodiment, game-rule completion checks (for example domino end-matching and mahjong set completion) are applied to matched words to catch damaged slots.

### 5. One-way relay, bypass, and thin wall (FIG. 5)

When work goes from the vendor side to the native side and then to the application, and the native side does not need to send to the vendor side at the same time, a one-way relay 500 may be used. At 502 the vendor-side item enters the zone. At 504 it is wiped to placeholder ones and zeros. At 506 the native side, a very short time later, takes over the placeholder, only after the wipe completes. At 508 the previous vendor item is erased. At 510 the item continues on its way to the application.

In a bypass embodiment 520, the zone is bypassed and the two sides connect directly. In a thin-wall embodiment 530, the two sides pass a thin but highly secure wall carrying their entire codes; each side's code is encrypted once it passes the line and goes directly to the other side, so that all processes can be applied while the two sides stay on opposite sides and remain encrypted, and . In a shoot-through embodiment 540, items fire directly through each other  the shortest options; they hit each other while encrypting, and as they pass through they swap or decrypt (or the reverse), swapping places while remaining encoded. In a volley embodiment 542, the two sides send , and the paths may bounce prism-like or split long and short to compensate timing.

### 6. Whole-difference rounding (FIG. 6)

To give answers identical to the vendor platform, the platform applies a rounding rule 600. Any rounding goes to the vendor side as a rounded total 602, and the native side takes the difference 604 back in whole. The exact value 606 equals the vendor-side result plus the retained difference. The rounding may use odds and evens or round up and down. Padding needed for the vendor side is that vendor-side rounding; it is added only to the next slot, or only to one side of a split. In one implementation the vendor-side total is formed with the same rounding rule and order as the vendor's arithmetic (for example round-half-to-even in sequence), and per-step errors are captured with a known error-free transformation, so the retained difference is exact.

In a zero-and-restamp variant 610, all values are set to zero and restamped.

Values may also be remembered by speed: each side is split into bits on a long path and a short path, with values assigned so that they arrive correctly at speed. Usage is optimized without losing speed.

### 7. Routing and timing (FIG. 7)

Matched items are routed through a branching ("veins") tree 700 whose branches carry a steered tag 702 and a loop link 704 at each hop. A short path 706 carries the faster and more common items and a long path 708 carries the rest, each with assigned delays 710 so that items arrive correctly. A value may be held until the instruction changes.

The short path carries a shadow table 712 of commands with no fixed upper size ("infinite shadow number of commands"), so that any short command can happen at once while the rest are sent the other way. If needed, small timers 714 put on shadow commands make them expire or return to the short side. Timer length follows how sensitive the information or request is, and shadow commands can fade or vanish. Timers may be decided by the main brain, or by all main brains choosing until they agree or outvote. Shadows and layouts are encrypted when they enter, so that nothing is seen, cracked, hacked, or stolen.

### 8. Brains and job routing (FIG. 8)

The native side has main brains 800 at the top. In embodiments there are three, which delegate work to a shared job area 802 (a sphere, a Venn diagram, or boxes, or the reverse) that sends work to smaller units 804, which filter back when idle; high-priority tasks stay with the central or side brains. If fewer main brains do better, the system switches to three, two, or one. A brain 806 observes only, learning in the background where it causes no issues, and  or brains; this shortens learning, and the observers learn over repeated runs to become faster, more accurate, and better in power use. If one main brain does better than several, sub-observer brains 808 are made for the smaller units so they can target specific things in more depth, taking load off the main observer; if more main brains do better, fewer, no, or more sub brains are used. Temporary shadow brains 810 may be created for any need and are secured.

A job router 812 decides which jobs go to a brain by strength of task plus duration, or strength of task times duration; both may be tried and the better chosen. A big job may be linked to the brain, filtered through it, and sent back to its box 814, which is then no longer idle and stays separate from the other boxes. The system reasons about and weighs tasks, sorts them in priority order, and waits only where priorities order the commands.

### 9. Layers as filters (FIG. 9)

The software stack has layers, for example applications (1), libraries (2), language (3), compiler (4), runtime and driver (5), and hardware floor (6). The layers are given priority from top down in the order , and more layers, for example a quick-dump layer, may be added if beneficial. The layers act as filters 900: each  902 incorrect or faulty items, and filters for speed and for accuracy in all directions, encryption, safety, privacy, and resistance to hacking and breaking. The order of checks may be tailored to each task, with one fixed order kept where it applies better. Idle capacity and extra energy are rerouted appropriately.

### 10. Instruction handling (FIG. 10)

When a value is too big for a format 1002, it is split into equal parts so that it fits. When too small 1004, it is grown to the correct bit size. The processor divides, multiplies, adds, or subtracts by zero, one, or the correct number. When an item is not a number 1006, it is named by one of the codes, for example letters, colours, or dots, and is made into the correct rounder to be returned, or passed on as native or as the application's, to increase speed, lower power use, and keep accuracy. Division by zero may return zero in one embodiment, or another value where testing shows it is better.

For compare-and-jump 1008, the processor compares lower, equal, and higher values and jumps the line of code to the appropriate place, as delegated by the correct brain. For store and load 1010, the processor stores to and loads from memory and also a cloud server directly, and then adds, subtracts, multiplies, divides, or converts to ones and zeros or another of the codes, for example Braille, odds or evens, or multiple numbers.

### 11. Memory and clouds (FIG. 11)

A memory 1100 keeps the user's data with a sealed copy in a cloud 1102 and falls back to it on load. The cloud may be a personal safe cloud 1104 just for the user; a buyer cloud 1106 ; or a third-party cloud 1108  the commercial, military, and private logic. Temporary clouds 1110 are allowed.

### 12. Coder view and shield (FIG. 12)

To protect the native platform, sections may be filtered and mixed so coders cannot see them, encased in cipher-type codes, or hidden in locked rooms 1202 that open only to the native side. Vendor parts 1204 remain visible. On the wire, a shield 1206 encases items with a keyed code, shuffles and swaps them, and may insert false positives or feigned items 1208, then runs or decrypts only what is needed. In practice the encasing may use a standard cipher (public); historical rotor or puzzle ciphers are mentioned only as analogies.

### 13. Processor flow and framework hook (FIG. 13)

In a processor embodiment 1300, the chips receive the vendor or application instructions 1302, and the native instructions go to the vendor side encrypted 1304, all encrypted so that things can still run; or shadow copies of both platforms 1306 are created and passed along so that each side has the other's instructions. The vendor instruction turns into the native answer.

To reach users without a rewrite, the lowest hybrid 1310 may be plugged into existing frameworks and applications 1312.

### 14. Relationship to other control roles

The same native platform may also act as a control layer for hardware (cooling, power, burst, prefetch, and routing timing) and may carry a separate safety and containment system. Those roles are described separately and are not required by this disclosure.

### 15. Development and test notes

An end-to-end software model of the translator described in sections 3 to 12 has been built and tested by the direction on general-purpose processors in worst, middle, and best cases. Model parameters were assumptions, the vendor side was simulated, and the cryptography used in the model was a stand-in. These were internal tests, not hardware measurements, and no performance figure is asserted in this application.

## Claims (optional for a provisional)

1. A computer-implemented method of running work written for an existing accelerator programming platform, comprising: providing a hybrid package that contains both a vendor execution path for the existing platform and a native execution path for a second platform; starting execution on the vendor execution path; lining up the native execution path in parallel in encrypted form; requesting an unlock from a server of the second platform's owner; enabling portions of the native execution path according to a tier of a user; and translating instructions between the two paths in a sealed matching zone that is blocked from both paths, wherein vendor-side and native-side representations enter the sealed matching zone encrypted, are matched within it without being exposed to either path, and then exit.

2. The method of claim 1, wherein a share of execution on the vendor execution path is progressively limited, and a share on the native execution path is increased, as the tier rises.

3. The method of claim 1, wherein the sealed matching zone is entered with at least two keys, each tooth of each key being held in a locked box with its own code, and wherein the boxes unlock within the zone and the teeth of the keys mesh.

4. The method of claim 3, wherein the number of keys is selected per case from one, two, three, or more, and wherein with three keys any two may mesh.

5. The method of claim 1, further comprising a one-way relay in which a vendor-side item in the zone is wiped to a placeholder, the native side takes over the placeholder only after the wipe completes, the previous vendor-side item is erased, and the item continues to an application.

6. The method of claim 1, wherein in at least one mode the sealed matching zone is bypassed and the paths connect directly.

7. The method of claim 1, wherein any rounding is supplied to the vendor side as a rounded total and the native side retains the difference in whole, such that an exact value equals the vendor-side result plus the retained difference.

8. The method of claim 7, wherein padding required by the vendor side is that rounding and is added only to a next slot or only to one side of a split.

9. The method of claim 1, wherein instructions are given numbered identifiers in a fixed order and carried in at least one code selected from binary, primes, odds and evens, alphabet, Braille, Roman numerals, tally lines, and dots.

10. The method of claim 1, further comprising routing matched items on a short path for more common items and a long path for the rest with assigned delays so that items arrive correctly, the short path holding a shadow table of commands without a fixed upper size, and optional timers that expire shadow commands or return them to the short side, the timer length depending on sensitivity.

11. The method of claim 1, further comprising, for a value too big for a format, splitting it into equal parts that fit; for a value too small, growing it to the correct bit size; and for an item that is not a number, naming it with one of said codes and returning it through a correct rounder.

12. The method of claim 1, further comprising routing jobs to a main brain , sending a big job through the brain and back to its box, and returning smaller units to a shared job area when idle.

13. The method of claim 12, further comprising selecting a number of main brains from three, two, or one according to which does better, and an observer brain that learns in the background and feeds only the main brain or brains.

14. The method of claim 1, wherein layers of a software stack act as filters in a priority order of runtime and driver, hardware floor, compiler, applications, libraries, and language, each filter checking speed, accuracy, encryption, safety, privacy, and resistance to hacking, and bouncing back faulty items.

15. The method of claim 1, wherein a coder view shows vendor parts and keeps native parts only in locked, shuffled rooms together with feigned rooms, and items on the wire are encased, shuffled, swapped, and mixed with feigned items before only what is needed is decrypted.

16. The method of claim 1, wherein the tiers comprise at least two bottom tiers carrying a guide, at least four middle tiers carrying test kits of which the first middle tier is free, and at least three top tiers carrying a translator, and wherein access to at least some tiers is gated by region.

17. The method of claim 1, further comprising storing to and loading from memory and directly from a cloud, the cloud being at least one of a personal cloud for the user, a buyer cloud by tier, a third-party cloud following the tiers, and a temporary cloud.

18. The method of claim 1, wherein the server holds a list of items on the vendor side, and the native side uses the list to encrypt and transfer each item.

19. The method of claim 1, wherein a lowest-tier hybrid is plugged into an existing framework or application.

20. A system comprising one or more processors and memory storing instructions that, when executed, perform the method of any of claims 1 to 19.

21. A non-transitory computer-readable medium storing instructions that, when executed by one or more processors, perform the method of any of claims 1 to 19.

22. A processor arrangement that receives vendor or application instructions for an existing accelerator platform and passes native instructions to the vendor side encrypted, or creates encrypted shadow copies of both platforms passed along so that each side has the other's instructions, wherein the vendor instruction is turned into a native answer through a sealed matching zone as recited in claim 1.

## Abstract

A software platform replaces an existing accelerator programming platform while working with it. Hybrid packages carry both a vendor path and a native path. Execution starts on the vendor path while the native path lines up in parallel, encrypted. An unlock from the owner's servers enables native portions by tier, and the vendor share is progressively limited as tiers rise. Instructions are translated in a sealed zone, blocked from both sides, entered with keys whose teeth are each held in locked boxes, or by a one-way relay that wipes to a placeholder before takeover. Any rounding goes to the vendor side as a total and the native side keeps the whole difference, so answers stay vendor-identical. Routing, brains, layer filters, clouds, and a four-piece ladder (guide, test kits, tool, translator) are described.
