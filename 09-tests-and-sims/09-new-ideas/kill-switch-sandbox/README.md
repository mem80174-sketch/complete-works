# Owner-only kill switch — safe sandbox

**This is a throwaway simulation only.** It is not connected to your phone. It cannot wipe, brick, or change any real file, key, or device. The only things it does are print a message and append a line to `sandbox.log` in this same folder.

This lets you try the 1 / 4 / 7 lock-screen pad from the design, at your own pace, the same way the test/confirm mode is supposed to work: you see **KILL FIRED** or **DURESS FIRED** without anything real being wiped.

Do **not** type your real phone unlock code here. The sandbox uses a fake test code: **0000**.

---

## How to run it (one digit at a time)

You asked whether to do 4 and 7 twice in a row. **No — do one at a time.** Start with **1**, then wait until you’re told to try the next.

In a terminal, from this folder:

```bash
cd 09-tests-and-sims/09-new-ideas/kill-switch-sandbox
python3 kill_switch_sandbox.py 1
```

That is the “start with 1” run. After you have seen the result, and only when you’re ready for the next one:

```bash
python3 kill_switch_sandbox.py 4
```

And later:

```bash
python3 kill_switch_sandbox.py 7
```

You can also run it with no number and type `0000` and then the digit when asked:

```bash
python3 kill_switch_sandbox.py
```

---

## What you will see

### 1 — normal unlock (start here)

You should see a **SAFE SANDBOX** banner, then:

- **Result: NORMAL UNLOCK (simulated)**
- A short note that this would just unlock a real phone as usual
- A note that the only real action was printing the message and writing a log line

Nothing is killed or wiped.

### 4 — kill (only when you’re ready for the next one)

You should see:

- **Result: KILL FIRED**
- A list of **simulated** actions that were **not** performed: halt, wipe working memory and keys, brick by destroying the sealing key
- A note that the only real action was printing **KILL FIRED** and writing a log line

No file, key, or device is touched.

### 7 — duress (only when you’re ready)

You should see:

- **Result: DURESS FIRED**
- A list of **simulated** actions that were **not** performed: it would *look* like a normal unlock, but would silently wipe / lock / brick, and might try a silent alert
- A note that the only real action was printing **DURESS FIRED** and writing a log line

No file, key, or device is touched.

If you type some other number, it will say **REJECTED** and still will not wipe anything.

Each run also appends one line to `sandbox.log` in this folder. That log is only a written record of the simulation.

---

## Honest note

This sandbox only proves the **logic and flow** of the design (1 = normal, 4 = kill, 7 = duress, and that test/confirm can report those results without a real wipe).

It is **not** installed on your phone. It does **not** prove that a real device wipe would succeed. A successful sandbox run is not a real kill switch on the phone.

For what it would take to have a real version on your Android phone, see **[REAL-PHONE-WHAT-IT-TAKES.md](REAL-PHONE-WHAT-IT-TAKES.md)** in this same folder. The short version: that cannot be installed remotely from here; it has to be set up on the phone itself, and some of the “true lock-screen / secure-enclave” path is much harder than this sandbox.

---

*Internal, for project only. Not a filing. Not sent to anyone. Not connected to a real phone.*
