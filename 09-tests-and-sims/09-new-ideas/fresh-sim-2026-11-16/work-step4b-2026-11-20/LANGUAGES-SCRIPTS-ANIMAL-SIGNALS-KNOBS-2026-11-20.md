# LANGUAGES, SCRIPTS, COMPUTER / MACHINE CODES AND ANIMAL SIGNALS AS STEP-4b KNOBS , 2026-11-20 11:08 (America/Los_Angeles)

The words : ""

**Framing.** These are representation / encoding options, not claims of inventing languages; every script, language and animal signal named here is public. Measured parts use this machine's real Unicode database and real encoders (character counts, bits per character, UTF-8 bytes, base-N encodings, zlib); the rest are stand-in models, worst / middle / best. Tests: 9/9 pass (`lang/s4b_languages.py`). Ran as its own sim and loop; not inserted into the running combine rounds.

## 1. Human and old scripts, machine codes: density (MEASURED)

| Script / code | Symbols (Unicode, measured) | Bits per character | UTF-8 bytes per character | Bits per stored byte |
|---|---|---|---|---|
| human: Latin basic (a-z) | 26 | 4.70 | 1 | 4.70 |
| human: Greek | 56 | 5.81 | 2 | 2.90 |
| human: Cyrillic | 64 | 6.00 | 2 | 3.00 |
| human: Hebrew | 27 | 4.75 | 2 | 2.38 |
| human: Arabic | 42 | 5.39 | 2 | 2.70 |
| human: Devanagari | 91 | 6.51 | 3 | 2.17 |
| human: Hangul syllables | 11,172 | 13.45 | 3 | 4.48 |
| human: CJK unified (basic block) | 20,992 | 14.36 | 3 | 4.79 |
| human: Thai | 68 | 6.09 | 3 | 2.03 |
| human: Ethiopic | 346 | 8.43 | 3 | 2.81 |
| human: Cherokee | 86 | 6.43 | 3 | 2.14 |
| human: Japanese kana | 185 | 7.53 | 3 | 2.51 |
| old: Runic | 86 | 6.43 | 3 | 2.14 |
| old: Ogham | 26 | 4.70 | 3 | 1.57 |
| old: Gothic | 27 | 4.75 | 4 | 1.19 |
| old: Linear B | 211 | 7.72 | 4 | 1.93 |
| old: Egyptian hieroglyphs | 1,072 | 10.07 | 4 | 2.52 |
| old: Cuneiform | 922 | 9.85 | 4 | 2.46 |
| old: Phoenician | 28 | 4.81 | 4 | 1.20 |
| old: Old Italic | 39 | 5.29 | 4 | 1.32 |
| machine: binary | 2 | 1.00 | 1 | 1.00 |
| machine: hex | 16 | 4.00 | 1 | 4.00 |
| machine: base64 | 64 | 6.00 | 1 | 6.00 |
| machine: byte (0-255) | 256 | 8.00 | 1 | 8.00 |

Reading: big scripts (CJK about 21,000 characters, Hangul 11,172, Egyptian hieroglyphs about 1,070, cuneiform about 920) carry 10-14 bits per CHARACTER, but every one costs 3-4 bytes in UTF-8, so per stored BYTE none beats plain bytes (8 bits) or even base64 (6). Old scripts are the worst per byte (4-byte UTF-8).

## 2. Encoding 1 KB of data (MEASURED)

| Alphabet | Characters | Bytes | Characters vs base64 | Bytes vs base64 |
|---|---|---|---|---|
| machine: base64 | 1366 | 1366 | 1.00 | 1.00 |
| machine: hex | 2048 | 2048 | 1.50 | 1.50 |
| human: CJK unified (basic block) | 586 | 1758 | 0.43 | 1.29 |
| human: Hangul syllables | 631 | 1893 | 0.46 | 1.39 |
| old: Egyptian hieroglyphs | 820 | 3280 | 0.60 | 2.40 |
| old: Cuneiform | 911 | 3644 | 0.67 | 2.67 |
| human: Latin basic (a-z) | 2048 | 2048 | 1.50 | 1.50 |

zlib on a 4 KB random payload rendered each way (MEASURED): base64 (ASCII): 5464 chars, 5464 bytes, zlib 4154 bytes; CJK base-2^14: 2341 chars, 7023 bytes, zlib 5064 bytes; Hangul base-2^13: 2521 chars, 7563 bytes, zlib 5233 bytes; hex: 8192 chars, 8192 bytes, zlib 4723 bytes. Compression cannot shrink random data below its size; the script only changes the wrapper.

**Where this HELPS:** channels limited by CHARACTER count, not bytes (some message fields, QR text modes, display IDs): CJK packing cuts characters to about 0.43x of base64. Short IDs / names / numbering: 4-character IDs give 456,976 names in a-z vs about 1.9e+17 in CJK (more distinct short names; harder to type). **Where it does NOT help:** storage, bandwidth, compression (more bytes, not fewer).

## 3. Security: obfuscation by script (stand-in, honest)

Rewriting a secret or key into an exotic or ancient script adds **0 bits** against an attacker who knows the scheme (tested); it only slows an attacker who does not know it, once (worst / mid / best one-off slowdown: x1.0 / x1.6 / x2.5). Key strength comes from random symbols drawn from a large set: a random key drawn from a bigger alphabet does carry more bits per CHARACTER (that is the same result as the keyboard-symbol sim N4), so mixed-script alphabets help only where key LENGTH in characters is the limit.

## 4. Animal signals: small, well-separated alarm sets (stand-in Monte Carlo)

| Case | Best alarm set (symbols x repeats) | Error | Bits per use | 64-symbol set, 1 send: error |
|---|---|---|---|---|
| worst | M2x5 | 0.0326 | 0.20 | 0.956 |
| mid | M2x5 | 0.0008 | 0.20 | 0.932 |
| best | M2x3 | 0.0001 | 0.33 | 0.887 |

Reading: animal-style alarm systems (vervet 3 calls, prairie dog about 10, chickadee combinatorial) show the public rule that a few well-separated symbols, repeated, survive noise. Useful for killswitch / quarantine alarm signalling inside Syldrun and the control layers (fewer symbols, repeats). Not new: it is ordinary signalling theory. The honeybee waggle dance (direction x duration = an analogue vector code) and whale / bird song grammars are listed as decoy / puzzle grammar sources only.

## 5. Syldrun decoys, mazes, puzzles, goal-chase content (stand-in)

| Case | Best setting | Attacker busy-time multiplier | Realism loss | 16 families OUT of place: realism loss |
|---|---|---|---|---|
| worst | 16 fam, in-place | x2.19 | 0.00 | 0.56 |
| mid | 16 fam, in-place | x2.81 | 0.00 | 0.38 |
| best | 16 fam, in-place | x3.94 | 0.00 | 0.23 |

Reading: drawing maze / puzzle / goal-chase content from many language families (human, ancient, programming, machine, animal-song grammars) lowers how much an adaptive attacker can transfer between layers (busy time x2.2 / x2.8 / x3.9 with 16 families vs 1, stand-in). BUT in a mirror-house that must look like the real deployment, out-of-place scripts make the decoy look fake (realism loss up to 0.6 worst). Rule: use the variety inside puzzles / mazes / goal-chase; keep mirror-houses in the language of the real system.

Computer and machine languages (C, Python, Java, JavaScript, Rust, Go, COBOL, Fortran, Lisp, Haskell, SQL, x86 asm (mnemonics), ARM asm, RISC-V asm, WebAssembly ops): useful as decoy-code variety (honeypot binaries and scripts in many languages / instruction sets) and for the translator / matcher in Syldrun; no density or security gain.

## 6. Verdict per family

| Family | Helped | Did not help |
|---|---|---|
| Human scripts (modern) | character-limited channels and short IDs / names (CJK / Hangul); decoy / puzzle variety | storage, bandwidth, compression; security by obscurity |
| Old / ancient scripts | puzzle / maze / goal-chase variety; human-readable naming of tiers if required a theme | density per byte (worst of all: 4-byte UTF-8); realism in mirror-houses |
| Computer languages | decoy-code variety; translator / matcher coverage | density, security |
| Machine codes | plain bytes remain the densest storage; hex / base64 for transport | nothing new |
| Animal signals | alarm signalling design (few symbols, repeats); grammar sources for puzzles | data density (tiny repertoires) |

Nuclear side: the alarm-signalling result applies equally to the private nuclear control layer (noted in the private folder only).
