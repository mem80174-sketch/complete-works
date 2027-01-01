# Owner-only kill command and dead-man safeguard

**INTERNAL DESIGN NOTE — NOT A FILING, NOT LEGAL ADVICE, NOT TO BE SENT OR PUBLISHED.**

Nothing in this document has been filed, submitted to the USPTO, sent to anyone, published, or paid for. It describes a standard owner-only safeguard architecture for the AI and related systems. The first intended application is the Syldrun demo / sample, once a filing is on record and counsel and the owner have given an explicit go. The same architecture is meant to apply across all of the AI and systems, as the owner directed.

A corresponding enabling description has been added to the counsel-review Syldrun draft (`09-new-ideas/SYLDRUN-PROVISIONAL-DRAFT-2026-11-20.md`, section 5.28 and FIG. 22). This file is the standalone design write-up. It is not a modification of the optical-memory / computing-package claims drafts (`CLAIMS-DRAFT-v9.md`, `v10`, `v11`, or earlier). Those files were not edited.

**Inventor (as recorded):** the project  
**Draft date:** 20 November 2026 (America/Los_Angeles)  
**Status:** internal design note only

---

## 1. What this is, and who it is for

project asked for a kill command that **solely the owner can give**, so the owner can terminate a demo or any running instance if someone is trying to hack it, physically steal it, or otherwise take it. The owner then said required ****: both a manual owner-only kill and an automatic dead-man / heartbeat timer, designed in as a standard safeguard, not only a Syldrun demo feature. The owner also asked whether the code can trigger from the **screen unlock**, so the owner can punch in a kill code there. The owner then confirmed that they will do a **test / confirm** path, so the owner can verify the real kill code, the real duress code, and the dead-man actually work **without wiping a live unit**. The owner also asked whether the codes can  The owner only presses one of three numbers — two plus the **normal code, which would not change**. The owner then directed that the code be **built in on the phone**, that the manager / pop-up-screen part be handled for the owner, and that the digits be **1 = normal, 4 = kill, 7 = duress**.

This note specifies that architecture honestly, using well-known security-engineering techniques. It is a design for counsel and the owner to review. It is not a claim that any of this has already been built, tested, or proven, and it is not a claim of a 100% unbreakable stop.

---

## 2. Attribution (please read; this matters for rights)

**What is project’s direction (the words, to be treated as the requirement):**

- A kill command that solely the owner can give, to terminate the demo or anything ever, if it (or similar). Source:, 20 November 2026.
- required both the manual kill and the automatic dead-man, and required that safeguard in all of the AI, for everything. Source:, 20 November 2026.
- The code should be able to trigger from the screen unlock, so the owner can punch in a kill code there. Source:, 20 November 2026, verbatim: “.”
- A test / confirm path so the owner can verify that the real kill code, the real duress code, and the dead-man actually work, without wiping a live unit. Source:, 20 November 2026, verbatim: “.”
- Codes The owner only presses one of three.” Source:, 20 November 2026, verbatim: “.”
- The code built in on the phone, with the manager / pop-up-screen part handled for the owner, and the digits 1 = normal, 4 = kill, 7 = duress. Source:, 20 November 2026, verbatim: “.”

**What is public / standard security engineering (not the novel invention).** The methods used below to *carry out* that direction are well-known: signed commands and public-key signatures; passphrase / key combinations and password-based key derivation; hardware-backed key storage (TPM-style or secure-enclave); encryption at rest and zeroization of a sealing key to make a stolen copy unreadable; heartbeat / dead-man / lease timers; remote wipe; lock-screen credential entry; duress or emergency PINs that look like a normal unlock while starting a silent alarm or wipe; and dry-run, staging, or test-harness modes that report a simulated result instead of a destructive action, including distinct test versus production builds and short-lived signed tokens; and password managers, autofill, PIN prefixes or suffixes, one-digit or one-tap mode selectors, and hardware-token or secure-enclave injection of a mode secret. Those are common techniques. They are used here as illustrative enablement so a skilled person can actually build what requested for. They should not be described, marketed, or claimed as if the owner invented “a kill switch,” “a remote wipe,” “a dead-man timer,” “a duress PIN,” “a password manager,” or “a one-digit mode selector” in the abstract.

**What was offered as an option and then included at the request.** The dead-man / heartbeat timer was proposed as the other half of “it all,” and accepted it. A **duress code** (a second lock-screen secret that looks like a normal unlock but silently starts wipe/lock, optionally with a silent alert) is a known public technique, included here as one optional way to use the lock-screen path requested for. A **test / confirm** mode (a throwaway or sandbox copy, or a distinct test build or short-lived signed test token, that exercises the real codes and the dead-man path but only reports and logs a simulated result) was included after confirmed they would do that test confirm. Dry-run and staging modes are known public techniques. A **one-press / minimal-entry** mode (usual unlock code unchanged; kill or duress selected by a single extra digit, a single mode-tap, or a mode secret from a password manager, secure enclave, or hardware token) was included from request. A preferred **built-in phone lock-screen pad** — an OS or secure-enclave credential plus a small system pop-up pad at unlock, with 1 = normal, 4 = kill, and 7 = duress, and with the mode mapping provisioned so the owner only presses the digit — was included from request. That “built-in” path is **not** a third-party password-manager app (a password-manager app generally cannot autofill on a locked phone). Password managers, autofill, lock-screen pads, and mode selectors are known public techniques. Counsel should review inventorship of those embodiments before any filing language treats a particular implementation as the invention. The intended novelty discussion, if any, belongs to *the* combination and requirements (owner-exclusive authority over the demos and AI instances, including a lock-screen punch-in, applied as a standard safeguard across the systems, alongside the existing layered Syldrun stops) — not to the generic tools.

No separate trade-secret implementation recipe is being reserved in `04-trade-secrets/trade-secrets-private` at this time, because this design uses standard public techniques. If a distinctive, non-public method is later designed and required it kept secret, it should go only in that private folder and should not be filed or published without the explicit OK.

---

## 3. Threat model

The safeguard is meant to cover at least:

1. **Remote hack.** Someone compromises a running demo or other instance over the network, or through a malicious input, and tries to keep it running, copy it, or disable an ordinary in-band “quit” command.
2. **Physical theft.** Someone steals the laptop, phone, or other device that holds a running or powered-off copy, including a sample or bait demo, and tries to use it, image the disk, or extract keys and data.

It is **owner-only**: only project (the holder of the owner secret / key) can issue a valid manual kill or satisfy a valid heartbeat check-in. The owner secret is not stored on the protected device in usable form.

It does **not** magically cover every attack. Limits are in section 10.

---

## 4. Architecture at a glance

Think of three cooperating controls, plus a clearly separated **test / confirm** mode, plus the existing Syldrun layered stops (internal self-kill, component layers, and a human-side external cutoff) already described in the Syldrun draft section 5.24:

| Control | What it does | When it helps |
|---|---|---|
| **Manual owner kill** | project fires a secret, authenticated command. The instance immediately halts, wipes working memory and keys, and can cryptographically brick that copy. | the owner knows something is wrong, or the owner is present and can act (including punching a kill code at the lock screen). |
| **Lock-screen / unlock trigger** (one way to fire the manual kill) | At the lock or unlock screen, a special owner-only kill code or gesture fires the kill **instead of** a normal login. An optional **duress** code looks like a normal unlock to an observer, but silently starts wipe/lock in the background and may send a silent alert. A **one-press / minimal-entry** option keeps the usual unlock code unchanged and selects normal, kill, or duress with a single extra digit, a single mode-tap, or a built-in pad. The preferred phone embodiment is a built-in OS / secure-enclave system pop-up pad at unlock (not a third-party password-manager app): **1 = normal, 4 = kill, 7 = duress**. | Physical coercion, a device being taken in front of the owner, or a stolen device the owner can still reach at the lock screen; the owner should not have to memorize three full separate codes. |
| **Dead-man / heartbeat timer** | If the instance does not receive a valid **signed** check-in from project within a set interval, it auto-locks, wipes, and/or bricks itself. | the owner is unavailable, the device has already been stolen, or a remote attacker is trying to keep a copy alive without the owner. |
| **Test / confirm mode** (not a fourth kill; a safe way to verify the three controls) | On a throwaway / sandbox copy or a distinct test build, entering the *real* kill or duress code, or letting the dead-man trip, reports “KILL FIRED,” “DURESS FIRED,” or “DEAD-MAN FIRED” and logs the simulated action instead of wiping or bricking. | required to confirm the real codes and the heartbeat path actually work, without wiping a live unit. |

All three kill controls belong in the standard design. The lock-screen path is a *trigger option* for the manual kill, not a replacement for a signed out-of-band command or for the dead-man timer. Test / confirm mode is how those controls are verified; it must stay strictly separated from production arming (section 8).

A simple way to picture a preferred embodiment:

1. A **sealing key** (or wrapping key) in hardware-backed storage encrypts the instance’s sensitive state at rest (program state, keys, logs, model or demo assets that should not be useful if stolen).
2. The device holds only an **owner public key** (or a password verifier). project keeps the matching private key and/or passphrase off the device, for example on a separate token, a separate phone, or in the head plus a token.
3. A small **supervisor** — as independent of the AI’s own control plane as the platform allows — verifies owner commands, runs the heartbeat watchdog, and is the component that can halt the instance and zeroize the sealing key.
4. On a valid kill, or on a missed check-in, that supervisor: stops execution; wipes volatile memory so far as the platform allows; zeroizes the sealing key (the “brick”); and optionally emits a record or alert on a channel that does not depend on the killed instance still being honest.

---

## 5. Manual kill

### 5.1 What “instant” means here

Once a command is authenticated as project’s, the supervisor should, as soon as it can:

1. **Halt execution** of that AI or demo instance, including child processes and workloads it controls.
2. **Wipe working memory and in-memory keys** so far as the platform allows (zeroize key buffers, then tear down the process).
3. **Optionally cryptographically brick that copy**, by zeroizing the sealing / wrapping key so encrypted state at rest cannot be decrypted, even if someone later removes the drive and images it.
4. **Optionally record that the kill happened** on a separate, already-exported or owner-held channel. The killed instance must not be the only source of confirmation (a compromised instance can lie and say it stopped).

“Instant” means “immediately on acceptance of a valid command,” not a magical guarantee that every electron has already forgotten the data. Wiping and unmounting take a short time. That race is a real residual limit (section 9).

### 5.2 How only the owner can fire it

Preferred authentication is a **strong passphrase plus a key the owner holds**, used to produce a **signed command**. Practical, standard patterns:

- An Ed25519 / ECDSA (or similarly standard) **signature** over the command (“kill instance X, counter N, time T”), verified against the owner public key on the device. The private key never lives in usable form on the protected device.
- Or a high-entropy passphrase run through a memory-hard **key-derivation function**, used to unwrap a key in the enclave or to authenticate the command. The device stores a verifier or a wrapped key, not the passphrase.
- A hardware token or a separate owner device is the preferred place for the private key, especially if the protected device may already be compromised.

A short shared password typed *on the suspect machine* and checked by the AI process itself is **not** sufficient as the only method. If the instance is already hacked, it can ignore that password, log it, or fake a shutdown. That is why a signed command verified by a supervisor outside the AI, and why the external human-side cutoff in Syldrun section 5.24, still matter.

### 5.3 Trigger options (all can coexist)

**(a) Signed command from a separate owner device or hardware token.** Best when the copy may already be compromised, because project does not have to type the secret on the suspect machine.

**(b) Passphrase / key combo at an owner console.** Useful when on record a trusted console. Still better if the console is not the compromised device.

**(c) Screen-unlock / lock-screen kill code or gesture** (request). Described in section 6.

A preferred build includes (a) and (c) at minimum, plus the dead-man in section 7. Console entry (b) is optional but easy to add.

---

## 6. Lock-screen / screen-unlock trigger, and optional duress code

### 6.1 Kill code at unlock (instead of a normal login)

The lock screen (or an equivalent boot / unlock prompt) accepts a special **owner-only kill code** or gesture that is *not* the normal unlock secret. If that kill code is entered:

- The device does **not** proceed into a normal unlocked session.
- The supervisor authenticates the code and fires the same halt / wipe / optional-brick path as any other manual kill.
- The visible result should be a clear locked, wiped, or powered-down state — not an ordinary home screen — so project can see that the kill path ran. (This is the opposite of the duress path below.)

The same idea can be applied to a phone, tablet, or laptop lock screen, and, where the platform allows it, to a pre-boot unlock prompt. project uses Android, so a first embodiment can sit at the Android lock screen, but the design is not limited to one operating system.

### 6.2 Optional duress code (looks like a normal unlock)

A **duress** (or emergency) code is a *second*, distinct secret. When it is entered at the lock screen:

- To an observer or attacker standing nearby, the device **behaves like a successful normal unlock** (ordinary UI, no “kill accepted” message, no obvious wipe animation).
- In the background, the supervisor **silently** starts lock, wipe, and/or brick of the sensitive instance (and, where policy says so, of owner data on that device).
- It may **optionally send a silent alert** on a separate channel (a pre-set owner inbox, a second device, or a similar out-of-band path).

Honest limits on the silent alert: it can fail if the device is offline, if radios are off, removed, or jammed, or if the environment blocks transmission. A preferred design **starts the wipe or lock immediately and does not wait** for the alert to succeed. The alert is a best-effort extra, not a condition of the kill.

Duress / emergency PINs are a known public technique (alarm systems, some password managers, some phone builds). They are included here as an optional way to use the lock-screen path, not as a new kind of invention.

### 6.3 Honest security notes for codes and the lock screen

- **Entropy.** The normal unlock, kill, and duress *intents* must be distinct. They need not be three full separate codes: see the one-press / minimal-entry mode in section 6.4, which keeps the usual unlock code unchanged. The usual code is still the main secret and should stay strong. A short, easily guessed PIN is a weak sole factor for a kill that bricks a device. A long code or a code plus a token is much stronger. Gestures and short patterns are often lower-entropy than a typed code and are easier to shoulder-surf or lift from screen smudges.
- **Throttle and lockout.** Failed attempts should be slowed and capped so an attacker cannot try codes at high speed. Tradeoffs: a harsh lockout can be used to lock project out (denial of service); a weak throttle lets someone guess; and the policy must be explicit about whether too many failures *themselves* trigger a wipe (sometimes wanted on a demo device, often unwanted on project’s only daily-driver phone).
- **Not stored in usable form.** The device may store verifiers (hashes, wrapped keys, public keys) in hardware-backed storage. It must not store the kill code, duress code, unlock secret, or private signing key in plaintext or in any form that a disk image or ordinary app can use.
- **Trusted path.** A fake lock screen (a prompt drawn by malware to harvest the code) is a known attack. A software-only overlay cannot be fully trusted on an already-compromised OS. Mitigations include using the platform’s real lock screen / hardware-backed unlock UI, and a secure attention step where the platform has one. This residual risk is why a signed command from a *separate* token still matters, and why the dead-man still matters.
- **Biometrics.** A fingerprint or face unlock is a poor *sole* kill or duress factor. It is not a secret only project holds, and it can be coerced. Biometrics may still be used for ordinary daily unlock if required them. The kill and duress secrets should be knowledge and/or a token the owner holds.
- **Already-unlocked or imaged devices.** If a thief takes a device that is already unlocked, or removes the storage and never uses the lock screen, punching a code at unlock never happens. In those cases the dead-man, the out-of-band signed kill, encryption at rest, and zeroization of the sealing key are the controls that still have a chance to help.
- **Logging.** Unlock, kill, and duress entry must not be written to ordinary key logs, screenshots, accessibility feeds, or crash dumps.

The lock-screen path is one layer. It does not replace the external human-side cutoff, the signed out-of-band command, or the dead-man timer.

### 6.4 One-press / minimal-entry mode

project asked whether the codes can  The owner only presses one of three numbers — two plus the normal code, which would not change (verbatim: “”).

**Rule: the normal unlock code stays exactly as it is and does not have to change.** the owner should not have to memorize three full separate codes.

**User experience:** “my usual code + one choice,” where the choice is:

- normal unlock,
- kill, or
- duress.

The “one choice” can be any of the following, and more than one can be offered in the same embodiment:

1. **A single extra digit** (one of two or three numbers) typed with the usual code; or
2. **A single mode-tap** (a lock-screen control, a hardware-token button, or a similar one-press selector); or
3. **A mode secret supplied by a password manager, the phone’s secure enclave, or a hardware token**, auto-filled or injected, so the owner types only the usual code (and, if required, still picks one of the three in the manager or on the token).

In a preferred arrangement, the usual unlock code stays **in the head**. On the phone, the preferred way to make the one choice is the **built-in OS / secure-enclave lock-screen pad** of section 6.5 (1 = normal, 4 = kill, 7 = duress), not a third-party password-manager app. A password-manager app generally cannot autofill on a locked phone. The mode mapping is provisioned and managed for the owner so the owner only presses the digit. The lock-screen verifier still does not store any of these secrets in usable form; it stores verifiers in hardware-backed storage, as already described. Test / confirm mode (section 8) should exercise this same path — including digits 4 and 7 on a throwaway copy — so the owner can confirm it without wiping a live unit.

**Honest notes on password managers and “built-in” autofill.** A typical password-manager *app* cannot be opened on a locked phone, so it usually cannot autofill at the lock screen itself. Realistic “built-in” paths are: an operating-system or secure-enclave credential that the lock screen can use; a hardware token or a second device; or using the password manager ahead of time (for example, on an already-trusted device, to arm “the next unlock is duress”) and to *store* the mode secrets so the owner can review them when the phone is unlocked. If the password manager is **unlocked on a stolen phone**, the mode secret could be exposed — so the manager itself must lock, and the usual unlock code should remain only in the head, not stored in that same unlocked manager. A hardware token or enclave that requires a presence press is stronger than an already-unlocked software manager.

**Low entropy of a single extra digit.** One of two or three numbers is a very small secret (about one or two bits). It is a *selector*, not a second strong password. It must be paired with throttling and lockout so an attacker cannot try all the extra digits quickly. If someone already knows, or has shoulder-surfed, the usual unlock code, they may only need a few guesses to hit kill or duress. That is a real limit of this convenience mode. The usual code remains the main secret and should stay strong. An accidental extra-digit typo could also fire kill or duress; a short confirm on the *kill* path is optional. There should be no extra visible confirm on the duress path, because that would give it away.

**Duress must still be indistinguishable to an observer.** If the extra choice is a *visible* different digit or a visibly different tap at the lock screen, a person standing nearby may see which one the owner pressed, and the duress path stops being silent. Masking the extra digit (dots) helps only a little; a nearby observer may still see the key. Making all three paths the same length and timing (always “usual code + one hidden choice”) also helps only a little. Better for real duress concealment: the mode comes from a password manager, secure enclave, or hardware token **without a visible different lock-screen keypress** — the owner types only the usual code, which does not change, and the token or a pre-armed “next unlock is duress” choice supplies the mode silently.

Password managers, autofill, PIN prefixes or suffixes, and mode selectors are known public techniques. They are described here so a skilled person can build the “usual code + one choice” experience requested for, not as a claim that the owner invented them.

### 6.5 Built-in phone lock-screen pad (1 = normal, 4 = kill, 7 = duress)

project further directed that the code be **built in on the phone**, that the manager / pop-up-screen part be handled for the owner, and that the digits be **1 = normal, 4 = kill, 7 = duress** (verbatim: “.”).

This is the preferred phone embodiment of the one-press / minimal-entry mode in section 6.4.

**What “built-in” means, honestly.** It means an **OS or secure-enclave credential**, or another hardware-backed key, plus a **small system pop-up pad at unlock** — a lock-screen entry pad that is part of the phone’s own unlock path, not a third-party app overlaid on top. It does **not** mean a third-party password-manager app. A password-manager app generally cannot autofill on a locked phone, because the phone is locked and the app cannot be opened. The earlier “password manager or something built in” request  is therefore carried out here by this built-in OS / enclave pad, not by a password-manager app at the lock screen.

**What the owner does.** The normal unlock flow is otherwise **unchanged**. At the lock screen, a small system pad pops up. The owner presses a single digit that selects the mode, together with the usual unlock code (which does not change and stays in the head):

- **1** = normal unlock
- **4** = kill — halt execution, wipe working memory and keys, and brick that copy by destroying (zeroizing) the sealing key
- **7** = duress — looks, to an observer, like a normal unlock, but silently wipes / locks / bricks and may send an optional silent alert (the wipe does not wait for the alert)

**What is provisioned / managed for the owner.** The mapping of 1 / 4 / 7, and the hardware-backed verifiers behind it, is **provisioned and managed for the owner** so that the owner only has to press the digit. The owner does not have to memorize three full separate codes, or operate a third-party manager at the lock screen. “Handled for the owner” here means the system’s owner-provisioning of that mapping and pad — not a live remote administrator sitting on the phone, and not a third-party password-manager account.

**Test / confirm.** On a throwaway / sandbox copy or distinct test build (section 8), pressing **4** reports “KILL FIRED” and logs the simulated halt / wipe / brick, without doing it. Pressing **7** reports “DURESS FIRED” and logs the simulated silent wipe and optional alert, without doing it. Pressing **1** still performs a normal test-copy unlock. A production-armed phone cannot be left in this test mode.

**Honest limits (unchanged in kind).** Nothing is 100%. A single digit is a low-entropy selector and must be paired with throttling and lockout; someone who already knows the usual unlock code may need only a few guesses to hit 4 or 7. An observer who can see the pad may see whether the owner pressed 1, 4, or 7, which can give the duress path away; masking the digit helps only a little. A secure enclave, a duress code, a lock-screen pad, and a dead-man heartbeat are standard public techniques. What is project’s is the **direction**: an owner-only kill across all the AI, with a punch-in digit at screen unlock (here, 1 / 4 / 7 on a built-in phone pad).



---

## 7. Dead-man / heartbeat timer

### 7.1 Fail-safe rule

The running instance (more precisely, the supervisor) must receive a **valid signed check-in** from project within a **configurable interval**. If that check-in does not arrive in time, the supervisor auto-locks, wipes, and/or bricks the copy, using the same sequence as a manual kill.

“Fail-safe” here means: **missing a check-in causes a lock**, not “missing a check-in leaves the system running.” That is the point of a dead-man control.

The interval should be configurable, for example:

- Short (minutes to a few hours) for a high-risk public demo or a device that might walk away.
- Longer for an instance that must run unattended.
- A signed, time-limited **offline lease** (a ticket project issues in advance, good until time T) for a demo that will be legitimately offline. When the lease expires with no new ticket, the fail-safe trips.

### 7.2 How a check-in should work

A person of skill can implement a check-in as a signed, non-replayable message: instance identifier, a monotonic counter or nonce, and a time or sequence value, verified against project’s public key. Replays of an old check-in must not reset the timer. A preferred design uses a hardware-backed or attested clock, or a monotonic hardware counter, so an attacker cannot simply turn the clock backward.

project can satisfy the heartbeat from the same owner token or separate device the owner uses for a manual kill, without having to unlock the protected device.

### 7.3 Honest tradeoffs

- **False trips.** If the owner forgets to check in, or a network path dies, a legitimate instance will lock or wipe. Too many false trips tempt people to disable the timer, which defeats it. The interval and alerting (“check-in due in 30 minutes”) should be chosen so the owner can actually live with them.
- **Offline operation.** A demo in a room with no network cannot receive a fresh check-in. The offline lease solves that, at the cost of a window during which a stolen device keeps running until the lease ends. There is no way around that tradeoff without a periodic check-in or a secure clock that expires the lease locally.
- **Clock and replay attacks.** If the only clock is an ordinary OS clock, an attacker who can set it back, freeze it, or replay an old check-in may delay the trip. That is why a secure or attested clock, or a monotonic counter, matters, and why check-ins must be non-replayable.
- **Power-cut and alternate-boot attacks.** If an attacker cuts power at the right moment, boots a different operating system, or pulls the storage, a software wipe may never run. Encryption at rest, with the sealing key in hardware-backed storage and *not* useful without a current lease or an owner unlock, is what still protects the data in that case. If data were left unencrypted, the dead-man cannot un-steal them.
- **Testing.** The check-in and trip path should be tested on a schedule. An untested dead-man is a residual failure mode. That scheduled confirm is done in the safe test / confirm mode of section 8, not by wiping a live unit.

---

## 8. Test / confirm mode

project confirmed they will do a **test / confirm** path (“.”). The point is simple and important: the owner should be able to verify that the **real** kill code, the **real** duress code, and the dead-man / heartbeat path actually work, **without wiping or bricking a live unit**.

### 8.1 Where it may run — and where it must not

Test / confirm mode runs only on:

- a **throwaway or sandbox copy** that does not hold live production data or production sealing keys in a form that a mistaken wipe could destroy something the owner cares about; or
- a **distinct test build** (a separate binary or image, clearly marked, that is not a production-armed unit and cannot be “flipped” into production without a new, signed production build).

An **armed-for-test flag** may be used to start that throwaway copy, but only as a **short-lived signed test token** issued by project. The token auto-expires. Renewing it requires a fresh signed token on record. It is not a sticky setting.

**Hard separation from production.** A production-armed instance (including a live Syldrun demo or sample, once one is running) must **not** have a “switch this to test mode” control, and must **not** honor a test token. If an attacker could put a stolen live unit into test mode, a later kill would become a no-op — the opposite of the safeguard. Test mode must never be leave-on-able on a live unit by accident, which is why a distinct test build, or a throwaway copy started with an expiring signed token, is required, and why a production unit refuses both.

The test copy should be unmistakable: a persistent banner or lock-screen watermark such as “TEST / CONFIRM MODE — NOT ARMED.” Test logs must be marked as test records so they cannot be mistaken for a real kill.

### 8.2 What happens when the owner enters the real codes

In test / confirm mode, the **same authentication path** is used (the real kill code, the real duress code, the one-press “usual code + one choice” path of section 6.4, or the built-in phone pad of section 6.5, and the same verifiers or owner public key). The *effect* is what changes. On that pad, **4** reports “KILL FIRED” and **7** reports “DURESS FIRED,” without wiping a live unit:

- Entering the real kill code does **not** halt, wipe, or brick the copy. The system reports **“KILL FIRED”** and logs the actions that would have been taken (halt, working-memory wipe, sealing-key zeroization, optional record or alert) as a simulated, test-marked record.
- Entering the real duress code does **not** silently wipe the copy. The system reports **“DURESS FIRED”** and logs the simulated silent wipe/lock and whether a silent alert would have been attempted.
- An optional rehearsal on the sandbox may also simulate the production *appearance* of duress (it looks like a normal unlock) while writing “DURESS FIRED” only to a test log the owner can inspect afterward, so the owner can confirm both that the code is recognized and that the silent appearance behaves as intended. The **default** confirm is the clear on-screen report, so the owner knows the path fired.

Wrong codes are still rejected and throttled, the same way they would be on a live unit. A successful confirm means the real secret was recognized, not that a dummy test password was used.

### 8.3 Periodic confirm of the dead-man / heartbeat

The same safe path is used to confirm the heartbeat:

- A valid signed check-in reports that it was accepted (for example “CHECK-IN ACCEPTED”) and that the timer reset.
- A replayed or invalid check-in is rejected and logged as such.
- A missed check-in, or a shortened test interval, reports **“DEAD-MAN FIRED”** (or “HEARTBEAT TRIP FIRED”) and logs the simulated lock / wipe / brick, without doing it.

The owner can run this periodically on the throwaway copy or test build. That is the scheduled test the dead-man needs.

On a **production-armed** unit the owner may still confirm the happy path — that a live check-in was accepted — because that is an ordinary check-in, not a wipe. The owner should **not** test the actual trip (missed check-in → real wipe) on a live unit. That trip is confirmed in test / confirm mode.

### 8.4 Honest limits of test / confirm

- A successful test on a sandbox or test build shows that the codes and the control paths worked **in that test environment**. It does not by itself prove that a particular production unit would complete a wipe under attack, or that a compromised production supervisor would still obey a kill.
- A production unit can offer a limited self-check that the supervisor process is present, with the residual that a compromised unit can lie about a self-check.
- A leftover test copy that is later mistaken for a live unit is a hazard (its “kill” will not really kill). Clear marking, auto-expiry of test tokens, and never mixing test copies with live data reduce that risk.
- If the test copy were allowed to use production sealing keys or production data, a bug that accidentally took the real effect would be a real wipe. The throwaway copy should not be loaded with irreplaceable production state.
- Dry-run, staging, and test-harness modes are known public techniques. They are described here so a skilled person can build the test / confirm path requested for, not as a claim that the owner invented dry-run testing.

---

## 9. Applying this to all of the AI, not only the Syldrun demo

project directed that this be a standard safeguard “into all AI for everything.” The architecture above is written that way: any of the AI systems or demos can run under the same supervisor pattern (owner-signed kill, lock-screen trigger option, dead-man lease, encryption at rest, zeroize-to-brick).

**Who is “the owner” in a later licensed product.** For *the* demos, samples, and systems the owner operates, the owner is the sole keyholder (“solely I can give”). If the same design is later built into software that a customer or licensee operates, **who holds the owner key is a contractual and legal decision that must be made expressly** — project, the customer, or split roles (for example, the customer can kill their instance; project cannot silently kill a customer’s production system). This design does **not** assume a silent vendor backdoor in a customer’s system. That would be a serious trust, contract, and possibly regulatory problem, and it should not be slipped in as a default. The technical mechanism stays the same; the keyholder is a policy choice.

Syldrun-specific placement:

- The **running** Syldrun bait / sample demo, when it is eventually operated (only after a filing is on record, and only with counsel’s and project’s go-ahead), should include this safeguard under the exclusive control, so the owner can terminate that copy if it is hacked or stolen.
- The **public** face of that bottom-tier demo still must not show kill wiring, trip policy, codes, key material, or heartbeat intervals. The safeguard is operational, not a feature to demonstrate. A live demo instance is production-armed. Test / confirm of the codes and the dead-man trip is done on a throwaway copy or distinct test build (section 8), not by leaving the live demo in test mode.

US-only release of the bait, for now, is a distribution decision the owner already recorded. It does not change the kill-switch design.

---

## 10. Honest limits (no magic)

Standard mitigations worth using: hardware-backed key storage (secure enclave or TPM-style); encryption at rest; tamper response where the platform actually provides it; signed owner commands verified off the AI’s own control plane; zeroization on kill or missed check-in; throttle / lockout on code entry; a trusted lock-screen path where the platform has one; and the external human-side power or link cutoff already described for Syldrun.

Even with all of that, residual limits include at least:

- A determined attacker who already has the device **powered and unlocked** *and* has obtained the owner key material (or a live unwrapped key in memory) may act before a wipe finishes.
- **Cold-boot**, memory remnance, DMA, and similar attacks can sometimes recover keys from volatile memory if those keys were present and were not kept only in hardware-backed storage. Hardware-backed storage and fast zeroization reduce this risk. They do not make it zero.
- If storage is removed and the data were **not** encrypted, or the wrapping key was stored in usable form next to the data, a software brick may be too late.
- A **software-only** kill on an already-compromised instance can be delayed, disabled, or faked. That is why the external human-side cutoff, and out-of-band signed commands, remain necessary. No software kill is a 100% guarantee.
- If the owner secret is **phished, shoulder-surfed, logged, or coerced**, an attacker can fire or suppress the command. The secret should be kept off the protected device and treated like a master key.
- A **fake lock screen** can harvest a kill or duress code.
- A **silent duress alert** can fail in a no-radio or jammed environment.
- The dead-man can **false-trip**, or can be delayed by clock or replay tricks if the clock is weak.
- **No practical mechanism is 100% guaranteed.** Adding this owner-only layer does not convert the “100% stop” *design goal* already stated in the Syldrun draft into a certainty. It should not be marketed as one.

---

## 11. What is not in this note

- No source code, no concrete passphrase, no key material, and no selected interval values (those are operational choices project can set later).
- No filing, sending, publishing, or payment.
- No change to existing claims drafts or their checksums.
- Nuclear / reactor subject matter, materials recipes (including BAs methods), and other unfiled hardware inventions are out of scope here.
- This is not a complete product build plan, a penetration test, or a guarantee.

---

## 12. Sources

| Direction | Source (America/Los_Angeles) |
|---|---|
| Kill command that solely the owner can give; terminate the demo or anything ever in case of hack or physical theft (or similar) |, 20 November 2026 |
| “” — manual plus dead-man, standard safeguard across the AI |, 20 November 2026 |
| Kill code triggerable from screen unlock: “” |, 20 November 2026 |
| Test / confirm path so the real kill code, duress code, and dead-man can be verified without wiping a live unit: “.” |, 20 November 2026 |
| Codes The owner only presses one of three numbers, two plus the normal code which would not change: “.” |, 20 November 2026 |
| Built-in on the phone, with the manager / pop-up-screen part handled for the owner, and digits 1 = normal, 4 = kill, 7 = duress: “.” |, 20 November 2026 |

Related, already in the Syldrun draft: layered stops, including an internal self-kill on human command and a human-side external killswitch whose design goal is a 100% stop (–; draft section 5.24, FIG. 16). This note does not replace that work.

---

*End of internal design note. Not a filing. Not legal advice. Nothing herein is authorized to be submitted, sent, published, or paid for.*
