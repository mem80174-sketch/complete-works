# FUTURE-LOG rules  — keep the whole chain in the files

Standing rule for every new idea, version, part, combo or improvement from now on, so the full chain (down to just-under-market, equal, and up to the best) stays logged and ready to patent.

## 1. Log it the same turn
Add one line to `CHAIN-LEDGER-.csv` (back up the file first) with:
- **ID**: next free item number (#378, #379 …) for a new item; for a version of an existing item use `#<item>-v<n>`; parts `#<item>-p<n>`; combos `CMB-<items joined by +>`.
- **Plain name** next to the number.
- **The words**: quoted exactly, with tNNNNu and date and time (America/Los_Angeles). Never "no words".
- **Tier**: C (just under / equal to today's market), M (equal / a bit over), P (best). Lesser tiers are kept, never replaced.
- **Chain**: which item it improves (up the chain) or feeds (down the chain).
- **Test**: the sim or test ID that chose it (bench tests never block logging).
- **Filed status**: FILED (app no. + quote), GENERAL (app no. + the general wording), or GAP.
- **Bundle**: next open packet (see 3) or SEALED / HOLD.
- **Public?**: any share link, post or demo, with date (starts a 1-year US clock).
- **optional design choices** go in a separate column, labelled "option (project to accept/reject)".

## 2. Check coverage
Run `work/coverage2.py` against `work/filed-text/` (add the text of every new filing there). Hand-check anything it calls GAP or GENERAL. Background and prior-art sentences don't count as coverage.

## 3. Keep a running packet
Gaps go into the next open packet (next docket after JX-PPA-033; the next "PN-9" family set), built with `work/gen/` in the same style: incorporation by reference of every filed app, the words per section, parts with numerals, drawings, assembly, C/M/P modes, optional claims, claim-review sheet, prior-art check with real fetched references only, filing card. Keep each packet ≤ 100 sheets (size fee starts above 100).

## 4. File on a trigger
File the open packet when any of these happens: before any public post, share link, demo, pitch or sale of the item; when it reaches about 90 sheets; or monthly. Re-check fees on the USPTO fee schedule each time.

## 5. Twelve-month clock
Each provisional expires 12 months after its filing date. Keep a list of every filing date; the nonprovisional (or PCT) must claim them before then.

## 6. Always out
Sealed, military and nuclear items; PN-5; anything on HOLD. Never put claim text into a public web search.

## 7. Approval is taken in chat
project approves claims in chat, not by ticking boxes ("",). Every claim-review sheet records the chat words, date and time, and marks each claim APPROVED / CHANGED / DROPPED (via chat). Log the approval in the ledger "bundle" column.

## 8. Picks and versions go in with their source
Every adopted pick and chain version goes into the next packet with: numeral, host it fits, tier (lesser tiers kept), assembly step, the words with tid and date, the test or sim that chose it, a family prior-art reference fetched by general-term search, and a group figure. If the words can't be found in the words index, mark it VERIFY and hold it — never fill in words.

## 9. Sheet budget
Fill each packet to just under 100 sheets and open a companion packet for the rest ($65 per filing is cheaper than $90 per extra 50 sheets). Next free docket after this run: JX-PPA-036.

## Update: export / secrecy screen before every packet
Before any new packet is built, screen every entry (name, the quoted words, host, and the sim that chose it) for: space power beaming / HelioMesh, space platforms / orbit / lunar, launch / re-entry / propulsion / rocket, qubit / trapped-ion / quantum, crypto, directed energy, nuclear-adjacent, warship-like structures, and shield / intercept items. Matches go to a HELD packet for counsel, not into a filing (project). Specs never print "(UNFILED DRAFT)", "optional design choice … not the words", or any sealed / secret / nuclear / military listing. Section 11 is titled "Optional implementations". **Next free docket: JX-PPA-037.**
