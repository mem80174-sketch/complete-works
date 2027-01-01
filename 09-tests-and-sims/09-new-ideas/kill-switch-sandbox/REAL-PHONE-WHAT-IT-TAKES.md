# Real-phone version — what it takes

**Honest bottom line.** A true OS / secure-enclave lock-screen kill (your usual unlock code, then **1** = normal, **4** = kill, **7** = duress, at the real phone lock screen) **cannot be installed in analysis remotely.** It has to be built and set up **on the phone itself**, by you or a developer you trust, and some of it needs privileges an ordinary app does not have. This note does not overclaim. Nothing here has been installed on your phone.

The safe sandbox in this folder is a simulation of the design. It is the right first step. It is not the real phone version.

---

## What “real on my phone” would actually mean

The design calls for a **built-in** pad: an operating-system or secure-enclave credential, plus a small **system** pop-up at unlock, with the 1 / 4 / 7 mapping provisioned so you only press the digit, and with your normal unlock code unchanged.

That is a **lock-screen / credential-level** feature. A normal Android app is not allowed to take over the stock lock screen, read your real unlock PIN from the system, or hook the secure enclave the way the phone vendor’s own unlock path does. There is no honest way for a remote optional to “just put it on the phone” in the background.

---

## What is doable, and by whom

### 1. The sandbox you have now (already done)

- **Who:** Already runnable here, on this computer, not on the phone.
- **What it does:** Lets you try 1, then later 4, then later 7, and see **NORMAL UNLOCK**, **KILL FIRED**, or **DURESS FIRED** without any real wipe.
- **Limit:** Proves the flow only. Not on the phone.

### 2. A companion app you (or a developer) install on the phone

- **Who:** You, or a developer you choose, installing an app on the device. the analysis cannot secretly install an app on your phone.
- **What it can honestly do:** Provide its **own** 1 / 4 / 7 pad inside the app (practice, or a button that tells a *demo instance of your software* to halt and wipe *that app’s* data). Useful as a later practice tool or as a kill for a contained demo.
- **Limit:** This is **not** the real lock screen. If someone picks up the phone and uses the ordinary Android unlock, this app does not automatically see that PIN or fire 4 or 7. It only runs when the app is opened or is otherwise allowed to run after unlock.

### 3. Android device-admin / device-owner (MDM) wipe — partial, blunt stand-in

- **Who:** You or a developer, on the phone, with your permission. Modern Android has tightened legacy “device admin.” A full device wipe usually needs **device owner** (enterprise-style) setup, which often means a special provisioning step and sometimes a factory reset first.
- **What it can honestly do:** An app that has been granted those privileges can **lock** the device or **factory-reset** it. That is a real, destructive wipe of the phone, not a simulation.
- **Limit:** It is not the designed 1 / 4 / 7 pad at the stock lock screen. It is not a silent duress unlock that *looks* like a normal unlock. It is not the Syldrun-style “destroy only the sealing key of one copy.” It is a blunt whole-device wipe. Getting device-owner rights is a serious, visible setup. A bug could wipe the phone when you did not mean to. This should not be turned on casually, especially on your only daily phone.

### 4. Off-the-shelf remote lock / wipe (Find My Device or similar)

- **Who:** You, in your Google account and phone settings. the analysis cannot turn this on for you remotely without access to your account, and should not be given that access as a substitute for the designed pad.
- **What it can honestly do:** If you already (or later) enable Google’s Find My Device (sometimes shown as Find Hub) — or a maker’s equivalent — you can **locate, lock, or wipe** a lost or stolen phone from another signed-in device or a web page, when the phone is online and still tied to that account.
- **Limit:** This is a useful real-world backup for theft. It is **not** a lock-screen 1 / 4 / 7 pad. It is **not** duress-that-looks-like-a-normal-unlock. It needs your Google (or maker) account and a network path. A thief who immediately takes the phone offline, or who you have not set this up for, is outside what it can do. It does not brick a Syldrun demo copy by zeroizing a sealing key.

### 5. A true built-in lock-screen / secure-enclave pad (the full design)

- **Who:** You and/or a developer working **on the phone** (and often on a custom or privileged Android build). Not the analysis, remotely.
- **What it would take:** Work at the OS or privileged-app level — for example a system or signed privileged component, a custom Android build / custom lock screen, or a vendor/OEM-style integration — so the real unlock path can accept your usual code plus the 1 / 4 / 7 digit, keep that mapping in hardware-backed storage, fire kill or duress, and still look like a normal unlock for 7.
- **Limit:** This is real engineering, review, and install-on-device work. It is not something that can be pushed from this chat onto the handset. A buggy custom lock screen can lock you out of your only phone. App-store and phone-maker rules may block unofficial lock-screen replacements. This should be planned carefully, later, and not treated as already built.

A “fake lock screen” overlay or accessibility trick that sits on top of Android and asks for your PIN is **not** a good real version. It is easier to spoof, is the kind of trick malware uses, and is not a secure-enclave unlock path. That approach is not recommended.

---

## What the analysis cannot do

- Cannot secretly install software on your phone.
- Cannot hook your stock Android lock screen or secure enclave from here.
- Cannot provision a real 1 / 4 / 7 pad on the device without you (or a developer, with you) doing install and setup **on the phone**.
- Cannot honestly call any of the off-the-shelf stand-ins (Find My Device, a companion app, a factory reset policy) “the full designed lock-screen kill.”

---

## A sensible order

1. **Now:** Use the safe sandbox here. Start with **1**, then wait, then 4, then 7, when you are ready. That confirms the flow.
2. **When or if you need a real phone capability later:** Decide, with eyes open, among (a) a companion app you install, (b) turning on Find My Device (or equivalent) as a theft backup, (c) a carefully considered device-owner wipe app, and/or (d) true OS-level work with a developer. None of those is done automatically from this sandbox.
3. A production Syldrun demo that actually arms a real kill should still wait on the filing / counsel path already recorded. This note does not arm one.

Nothing in this file has been filed, sent, published, or paid for. Nothing has been installed on your phone.
