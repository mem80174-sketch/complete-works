# 055 Security hardware

## Versions retained

- Nov 18 to 22, related containment ideas: rerouting shadows and interceptors, export to a drive, permanent double-wall bubbles with marked rebuilding, and a human-key device.
- Nov 24 and Nov 30, intercepting the signal after a button press and sending a hardware counter signal.
- Nov 30, code-gated one-way connection.
- Dec 11, release card, lockbox build, separate upstream roots, lock till we know and timing (to).
- Dec 13, staff cards.
- Dec 20, the six observable mechanisms filed together as security hardware.

## Latest complete design

Six defensive security mechanisms drawn from the Syldrun work. A connection starts one way, out only, after an authorized code, and opens both ways only once the other side checks out. A button-press intercept stops or scrambles the signal after a press before it reaches its function. The first trusted software is built inside three separate lockboxes with separate, unique upstream roots, US-made vetted hardware, two or three confirmations from different people, a shadow on witnesses and many kinds of seal checks. A hand-off stays locked until it is verified, suspect ones go to the security brains, and a copy of the old lock serves as a decoy. Integrity checks follow the golden-ratio timing. Staff access cards carry owner-set rights and are refused once revoked. Related pieces are the delayed release card with a rolling authenticator and the human-key device. Tiers: C, M and P are kept equal, and each mechanism can be used alone or in any combination.

## What is in the filed text

- Filing of 12/21/2026 (64/225,565), T/50.txt:1904-1906: Summary mention.
- Filing of 12/21/2026 (64/225,565), T/50.txt:2112-2157: Part 5, overview, parts, assembly and earlier versions.
- Filing of 12/21/2026 (64/225,565), T/50.txt:2214-2216: Tier options.
- Filing of 12/21/2026 (64/225,565), T/50.txt:2267-2277: Hybrid with the vault bridge.
- Filing of 11/23/2026 (64/205,101), T/15.txt:2-3: Related marking, one-way containment and sealed-bubble hand-off.
- Filing of 12/27/2026 (64/235,581), T/60.txt:883-911: Later security stack with markers, decoys and quarantine.


## Missing or altered

- Staff cards were filed after it was stated that they belong to the sealed on-site making-methods security (to). The parked note says to keep them sealed and never put them in a public filing (04-trade-secrets/trade-secrets-private/PARKED-STAFF-CARDS-DEC13/P26-T38-T39-PARKED.txt). The Dec 20 general release is the basis given for including them, and the Dec 20 summary named only "the security hardware" without mentioning staff cards. On Dec 27 secrets were again to be left out.
- The connection handshake was held for the lawyer on Nov 30 (to). The same general release is what brought it in.
- The filed button-press intercept switch reverses the idea. described stopping the signal after a press, while the filing describes a switch that requires local human confirmation (T/50.txt:2122-2123). The hardware counter signal is not filed.
- The filed handshake is a generic validation before bridging (T/50.txt:2121-2122). The code requirement for higher tiers, the one-way out-only coating and the switch to two-way after evaluation are not described.
- The lockbox is reduced to independent roots (T/50.txt:2123-2124). The portable lockbox that holds the build, the test means, the witnessed build, three builds, US-made vetted sources, two or three confirmations, the shadow and the many seal checks are absent.
- Lock till we know is filed as a zero-gap latch (T/50.txt:2124-2126). Routing to the security brains and the copy of the old lock are only partly reflected.
- The filed staff-card reader omits the owner-set rights, the bar on staff confirming an erase and the potted card from the Dec 13 draft.
- The release card with its one-week to one-month wait and rolling authenticator and the human-key device are not in Part 5.
- The golden-ratio pulse verifier was an optional application of the timing idea after listed whether there was something for timing.
- The containment figures were typed in (03-unfiled/unfiled-sealed-nonsecret-2026-12-20/step4/run_unfiled_nonsecret_step4.py:255-257). The private claim cites tamper protection 1700 to 1708 (03-unfiled/unfiled-sealed-nonsecret-2026-12-20/private-claims/PRIVATE-CLAIMS-MYSTERIUM-UNF-002.md:14), which is the space tug in the bundle (T/50.txt:411).
- The bubbles and marked rebuilding are filed in the Syldrun containment filing (T/15.txt). The internal weak-spot lists stay sealed.

## Assumed values (not measured)

- Given value: Three confirmations on three separate devices for the release card; two to three days at first, then one week to one month; three lockbox builds; at least two or three confirmations from different people.
- Assumed value: The containment fractions of about 0.998 to 0.9999, the handshake times of 0.7 to 4.8 ms, and the Dec 11 stage factors.

## Parts, assembly and drawings

Parts T/50.txt:2130-2136 and assembly T/50.txt:2138-2149. Drawing is page 47 of.

## Scope note

Read all 13 rows tagged to this entry in the source map, searched all rows for lockbox, lock till, staff card, intercept and handshake, and checked ALL-tagged design changes. Quoted 32 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 2950), (row 3829), (row 3830), (row 3831), (row 3832), (row 3833), (row 6298), (row 6299), (row 6342), (row 6347), (row 6787), (row 6788), (row 6789), (row 6790), (row 6792), (row 8093), (row 8097), (row 8100), (row 9417). The remaining sealed Syldrun layers are in dossier 059. Containment is 046 and the later security hooks are 049.

## Test inputs

- Intended purpose: Guard connections, commands, builds, hand-offs and staff access with defensive hardware mechanisms.
- Metric that matters: Share of unauthorized attempts stopped, false holds on legitimate use, and added delay.
- Strongest real-world alternative: A commercial secure element with a hardware security key.
- Versions to test separately: Each of the six mechanisms alone and together, in the original form and in the filed form.
- Combinations from the full day-one set: A request covered for all the security concepts to go into the zero-drift engine. The filing joins these to the vault bridge (T/50.txt:2268-2273). The golden-ratio timing is dossier 043. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 04-trade-secrets/trade-secrets-private/SYLDRUN-V4-CEILING-DEC11/sims/syldrun_v4_ceiling.py; 03-unfiled/unfiled-sealed-nonsecret-2026-12-20/step4/run_unfiled_nonsecret_step4.py; 09-tests-and-sims/fair-retest-2026-12-29/batch3-other/tests/55.py
