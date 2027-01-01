# Stubs and open items (closed from the words, 6:10 PM 18 Nov 2026)

Private. Status after (the past words answer the "partly" items; message relayed by the parent, wording not supplied) and (persisted observer learning). Nothing here is a design of mine: each closure
uses only the recorded words (verbatim in the brief, Section 8F) and every stand-in amount is labeled (A). A "reading" is how I turned the words into software; each is flagged so the owner can overrule it.
**Counts (items 1 to 19): 18 closed at the software level, 0 partly, 1 open (item 10, prices: market based, the to set).** Hardware forms on silicon (loop topology, erase mechanism, tooth shapes, tile rules in hardware) are hardware, not software, and are not claimed by this build.

| # | Item | Status | The words that close it | Where in the code | Reading (flagged) |
|---|---|---|---|---|---|
| 1 | Command list and ID order | CLOSED | ; (load, store, add, subtract, multiply, divide, convert); wait; compare and jump; fixed order by use, most used first | `swstack/commands.py`, `translator/codes.py` (`instruction_list`) | Classes named, most used first; default use order is a stand-in (A) |
| 2 | What each listed item becomes (OS-A 1) | CLOSED |,  | `registry.py` (`handler_for`), `commands.py`, `memory.py` (`run_class`, `JumpBounced`) | Class handler, else passed on as apps; compare on non-numbers per card 4 |
| 3 | Same answers when a vendor changes its list (OS-A 2) | CLOSED | 12:16 PM ; "I take the difference back in whole" | `registry.py` (`update_vendor_list`, `identical_answers`) | IDs never move; new names get the next ID; dropped names stay retired but resolvable |
| 4 | Division, overflow, conversion | CLOSED |, / | `translator/rounding.py` (`convert_format`), `translator/overflow.py`, `translator/nonnum.py` | Too big: equal parts, no cap; too small: bit size; in range: correct rounder, whole difference kept; non-number: the code (dots) |
| 5 | Shielding on the wire | CLOSED | "secret ";  | `translator/shield.py`, `translator/pipeline.py` | Keyed encase + shuffle/swap + feigned slots; a DMZ translator uses it by default; stand-in crypto, not for real use |
| 6 | OS-B what the coder sees | CLOSED | "... " | `open_items.py` (`coder_view`, `open_room`) | Vendor parts visible; pure parts only in locked, shuffled rooms plus feigned rooms |
| 7 | OS-C which jobs go to the brain | CLOSED | ;  | `open_items.py` (`JobRouter`, `job_score`) | Plus and times both built; the mode that ranked recent true work better wins; big = top third (A) |
| 8 | OS-D tier locks | CLOSED | "an unlock that enables the other tiers... " | `tiers.py` (`UnlockServer`, `verify_unlock`) | Signed, expiring, revocable per-user token; servers unreachable means refused (fail closed); stand-in crypto |
| 9 | OS-E what runs where; how a hybrid splits | CLOSED | ;  | `open_items.py` (`hybrid_split`, `run_on_tier`) | Starts on CUDA; unlock enables pure; share n/10 by tier (A); the layer order 5 6 4 1 2 3 first |
| 10 | Prices | **OPEN** | "based on markets", the to set | `tiers.py` (`price_for`) | Only free/paid coded; `price_for` raises TODO(project) |
| 11 | Key-mesh family; reading of "any 2 of 3" | CLOSED | two keys, tooth lock per box; ;  | `translator/dmz.py` | Count adaptive 1 to 6; 3 keys = any 2 mesh; complement default, pair-sum selectable, ranked per profile; per-tooth lock is a stand-in |
| 12 | Short-path size (TwinPath) | CLOSED | ; timers | `translator/shadows.py`, `timers.py` | Unbounded shadow table; timers by main brain or all 3 |
| 13 | Loop topology of the veins | CLOSED (software) | the veins and loop idea (software behaviour) | `translator/veins.py` | Primary or loop link per hop; silicon topology is hardware |
| 14 | Tile rules for domino and mahjong checks | CLOSED (software) | the domino/mahjong check ideas | `translator/checks.py` | Rules catch every single-slot damage in the tests; silicon form is hardware |
| 15 | Placeholder pattern and erase for the relay | CLOSED (software) | "... erasing the previous Cuda" | `translator/relay.py` | Alternating 0/1, software buffers; silicon erase is hardware |
| 16 | Which suites sit in which middle kit | CLOSED | brief 8C ""; 9:48 AM test kits "match the middle-tier progression", S4 free | `kits/__init__.py` | One step deeper per middle tier (the delegation) |
| 17 | What the tool does | CLOSED | 9:48 AM "Tool: for mid level companies and products" | `tool/__init__.py` | Tier access, kits, unlock check, learning runs, translate demo; payment not enforced (prices open) |
| 18 | The pure (floor-up) version | CLOSED | (layer order 5 6 4 1 2 3, extra layers if beneficial), layers as filters, named checks both ways, fixed order where better; /"Tailored to each task" relayed | `backend.py` (`PureBackend`), `layers.py` (`all_checks_chain`, `chain_for_task`) | Every layer runs all six checks in a per-task order; whole sums rounded once; faults bounced; about 6x filter work of one check per layer (measured) |
| 19 | The software name | CLOSED | "1 Gleiryn" | README and brief only | Software name now Syldrun (the rename,; earlier pick Gleiryn is retired), never in patent or claims text; the platform label in brief section 7 stays the |

## Not implemented on purpose (not in the settled winner list)
- Item 21 (the thin wall, bypass versus shoot-through): results were still being added by the other worker; not part of the settled winner.
- Colour/carrier matching, game routes, key families other than the two named rules, ink, golden-ratio/pi spacing, nautilus: tested in the model, not part of the winning setup.
- Qubits did not enter the match path.

## Brief-versus-request note for you
- The brief (sections 5 and 6A) lists the **tool** as a paid piece from S7 up; the 9:40 AM words said "guide and or tool for free". The code follows the brief's later plan (tool paid, S7+) and does not enforce payment locally. Say if you want the tool free.

## Closed earlier (5:20 to 5:35 PM, 18 Nov)
- adaptive main-brain count (3 / 2 / 1; fixed 3 stays the default), card 1 pad (next slot only; spread or one side by case), timer decider (main brain or all 3 by vote), mesh key count (1 to 6 by case), not-a-number code (dots; every code and combo tested).
- (Superseded by the 6:10 PM counts at the top: 18 closed, 0 partly, 1 open = prices.)
