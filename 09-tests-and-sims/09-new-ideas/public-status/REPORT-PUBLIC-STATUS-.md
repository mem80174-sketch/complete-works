# Live public-status check — the project-tooling.com/share and grok.me links

Checked Thursday, Dec 3, 2026, about 12:33– (America/Los_Angeles), logged out. No cookies sent. No sign-in. Nothing was published, unpublished, deleted, or had sharing changed. The run was not started. Nothing was added to NEWK, pending, or the registry. was not appended. Full share conversation text was not copied into a new file.

Method: a logged-out `curl` with a normal Chrome user-agent. For project-tooling.com/share links, the HTML page alone is not enough: a fake share ID also returns HTTP 200 and the generic title “Shared project-tooling Conversation” with the description “Open in project-tooling to view this conversation.” The page the browser actually loads is `GET /rest/app-chat/share_links/{id}` (no cookies). That is the live answer below. project-tooling.com/share links and grok.me project-tooling Build apps are reported separately. Nov 27 `share.json` `isPublic=true` is stale and is not the live answer.

Control: fake ID `https://project-tooling.com/share/bGVnYWN5_00000000-0000-0000-0000-000000000000` → HTML 200, generic shell, same as most of the real links; API 404 `{"code":5,"message":"Cannot find conversation."}`.

`LIVE-FETCH-RAW-SIGNALS.json` is the first HTML-only pass. Its “OPEN” labels on generic project-tooling.com/share shells are wrong and are superseded by this report and by `LIVE-SHARE-API-SIGNALS.json`.

---

## Table — URLs the owner the owner sent

| URL | What it is (the words / saved share.json title) | Type | Live logged-out status | HTML | API / app evidence (one line) |
|---|---|---|---|---|---|
|  | Elon Musk Boring Company project-tooling Collaboration Billion (folder project-tooling-share-) | project-tooling.com/share | **NOT FOUND** | 200 generic shell | API 404, `Cannot find conversation.` Same as a fake ID. Nov 27 share.json (stale): isPublic true. |
|  | Water Scarcity Solution Model (project-tooling-share-) | project-tooling.com/share | **NOT FOUND** | 200 generic shell | API 404, `Cannot find conversation.` Stale Nov 27 isPublic true. |
| | Helio-related share the owner sent Nov 30 as; no matching private-log folder | project-tooling.com/share | **NOT FOUND** | 200 generic shell | API 404, `Cannot find conversation.` Matches the note in counsel/COUNSEL-DEC7-QUESTIONS.md that this share was already deleted/not found. |
| | Boring Company's Water Tunnel Network, duplicate of (project-tooling-share-) | project-tooling.com/share | **NOT FOUND** | 200 generic shell | API 404, `Cannot find conversation.` Stale Nov 27 isPublic true. |
|  | HelioMesh Texas Link Power Beaming Demo (project-tooling-share-) | project-tooling.com/share | **NOT FOUND** | 200 generic shell | API 404, `Cannot find conversation.` Stale Nov 27 isPublic true. |
| | **Water plan** — Boring Company's Water Tunnel Network (project-tooling-share-).: “It's old and public…” | project-tooling.com/share | **NOT FOUND** | 200 generic shell | API 404, `Cannot find conversation.` Conversation text is not visible logged-out. Stale Nov 27 isPublic true. See also the x.com copy of this same ID, below. |
|  | **HelioMesh Texas** — HelioMesh: Texas Beam Demo & Solar Grid (project-tooling-share-) | project-tooling.com/share | **NOT FOUND** | 200 generic shell | API 404, `Cannot find conversation.` Stale Nov 27 isPublic true. |
|  | Solvency: Interactive 3D US National Debt Solver (project-tooling-share-) | project-tooling.com/share | **NOT FOUND** | 200 generic shell | API 404, `Cannot find conversation.` Stale Nov 27 isPublic true. |
|  | **SPLITBAY** — Tesla FSD Trailer Mobile Mechanic with Optimus Robots (/ ; project-tooling-share-) | project-tooling.com/share | **NOT FOUND** | 200 generic shell | API 404, `Cannot find conversation.` Conversation text is not visible logged-out. This is **not** the same as the grok.me app. Stale Nov 27 isPublic true; the owner re-sent this link the owner on Nov 27 . |
|  | In-Situ Hunger Model: 3D Climate Solution (project-tooling-share-) | project-tooling.com/share | **NOT FOUND** | 200 generic shell | API 404, `Cannot find conversation.` Stale Nov 27 isPublic true. |
| | “project-tooling Enhances Visionary AI for Elon” — August Helio share the owner sent Nov 30 as (“”) | project-tooling.com/share | **OPEN** | 200, unique title + description snippet; robots `index, follow` | API 200, `isPublic: true`, `allowIndexing: true`, conversation title “project-tooling Enhances Visionary AI for Elon”, body present (~743 KB). This is the only project-tooling.com/share of the in this list that is visible logged-out. Matches the note that it was publicly viewable. |
| | Boring Company's Water Tunnel Network, copy of (project-tooling-share-) | project-tooling.com/share | **NOT FOUND** | 200 generic shell | API 404, `Cannot find conversation.` Stale Nov 27 isPublic true. |
| https://jesusholybible.grok.me | **Bible app** — first message #0001; said leave Bible stuff | grok.me project-tooling Build app | **OPEN** | 200 | Title “Jesus's Holy Bible”; logged-out visitor can see the app UI (Search, Saved, “A video and text library”, KJV / Apocrypha / 1 Elonians). `x-robots-tag: noindex` (not search-indexed) but the app itself is open. |
| https://mobile-mechanic.grok.me | **SPLITBAY app** — #0018 “It's a published app”; #0021 is this URL | grok.me project-tooling Build app | **NOT FOUND** | 404 | Title “App not found”. Visible text: “Could not find an app associated with mobile-mechanic.grok.me. Try creating your own.” Consistent with the legal-file record that this app was unpublished on Nov 12, 2026, and was 404. |
| https://x.com/i/project-tooling/share/bGVnYWN5_3e92483b-53c8-4e8a-ba76-6cccf1f5b3a5 | Same water-plan share ID as, from the Sep 29, 2026 X post (logged) | x.com/i/project-tooling/share | **NOT FOUND** | 404 | Title “Shared conversation not found / project-tooling / X”. Same ID is also API 404 on project-tooling.com/share. |

A “generic shell” means HTML 200, title/og “Shared project-tooling Conversation”, description “Open in project-tooling to view this conversation.”, robots `noindex, nofollow, noarchive, nosnippet, noimageindex`, and the same generic OG image as a fake ID. That shell does not show conversation text.

A logged-out 404 on the share API looks the same for a deleted share, an unpublished share, and (likely) a private share. This check does not prove *how* a link became invisible, only that the conversation is not visible to a logged-out visitor right now.

---

## Call-outs requested about

### SPLITBAY (two different things)

1. **The project-tooling Build app** `https://mobile-mechanic.grok.me` — **NOT FOUND** (HTTP 404, “App not found”). This matches what legal notes recorded after Nov 12.

2. **The project-tooling.com/share conversation** `` — **NOT FOUND** to a logged-out visitor (API 404, `Cannot find conversation.`). On Nov 27 the saved copy still had `isPublic: true`, and the owner re-sent this same link that day . Today the conversation text is not visible without logging in. I did not open the signed-in UI, so I cannot see whether a Publish button is showing on the side.

The words:

-, #0135: “”
-, #0136: “”
-, #0018: “It's a published app”
- Nov 27, 2026, between 10:00 and,: “?”

### mobile-mechanic.grok.me

**NOT FOUND** (404), as above. Recorded earlier in (file dated Nov 26, 2026), `03-unfiled/02-patents/00-patent-strategy.md`,: “SPLITBAY (https://mobile-mechanic.grok.me), public by at least 7 Nov 2026,; unpublished 12 Nov 2026 (now 404; no Wayback copies).” Today’s live fetch still 404s. I did not find a contemporaneous Nov 12 fetch log; I am quoting those files, not inventing a new unpublish action.

### jesusholybible.grok.me

**OPEN.** Logged-out visitor can use the Bible app UI.: “.” This app was left public, and it still is.

### Water plan share (`3e92483b…`)

The project-tooling.com/share link and the x.com/i/project-tooling/share copy are both **NOT FOUND** to a logged-out visitor today (API 404 / HTML 404).,: “.” The Sep 29, 2026 X post that carried this share is a separate public post; this check only covers the share URLs themselves.

---

## What was recorded after Nov 12 and after –

I could not search this bot’s main-chat transcripts from this worker (no parent transcript access). What is on the box:

**Nov 12.** The words are #0135 and #0136, quoted above. The legal files quoted above record that `mobile-mechanic.grok.me` was unpublished on Nov 12 and was then 404. Those files do not record a live result for the SPLITBAY *project-tooling.com/share* link on that day. I found no note that this bot unpublished the project-tooling.com/share link on Nov 12.

**Nov 27, –** (between 10:00 and; late ingest), the words, verbatim:

-: “”
-: “?”
-: “?”
-: “Oh thank you review 😊”
-: “”

What the box actually recorded after that: says only that – were appended to that sims were run. It does **not** say any share or app was unpublished or deleted. The Nov 27 morning `share.json` files (saved ~9:36–, before –) all still have `isPublic: true`. I found no later live re-check of those project-tooling.com/share links until this check. I am not inventing that the bot unpublished them.

**Nov 30.** `counsel/COUNSEL-DEC7-QUESTIONS.md` records a check: share `9d583f21` (“project-tooling Enhances Visionary AI for Elon”) was publicly viewable (5 views); share `1cdd0079` was deleted/not found. That still matches today’s live result.

**This morning.** `day-one-check-/X24-VS-the-WORDS-.md` flagged the SPLITBAY share as `isPublic true` in the Nov 27 saved copy, noted #0135, and said “Current sharing status not checked.” That gap is what this check fills.

 claim ” could not be verified from here. That wording is about the signed-in project-tooling Build / share dashboard, which this logged-out check cannot see. The word “publish” also appears in the generic project-tooling.com JavaScript shell, including on a fake share ID, so that is not evidence of the Publish button.

---

## URLs the owner sent that could not be live-checked

says the owner sent links for these on Nov 27, but the URL was “not relayed to this worker” and is not in `WORDS-MASTER.txt`. I did not pull substitute URLs out of share.json page-context:

- — HelioMesh: Marketable Pitch with Profits (folder project-tooling-share-; stale Nov 27 isPublic true)
- — Boring Company's Water Tunnel Network, original Aug 20 chat (project-tooling-share-; stale isPublic true). Three later copies of this chat *do* have URLs and are all API 404 today (/ /).
- — Elon Musk and The Boring Company (project-tooling-share-; stale isPublic true)
- — X Post: Elon Project Demo (project-tooling-share-; stale isPublic true)

Other saved folders exist (`project-tooling-share-attached-content-sep29`, `project-tooling-share-project-tooling-share-link-oct10`, `project-tooling-share-heliomesh-texas-nov11`, `project-tooling-share-shared-project-tooling-conv-oct10`) but no URL for them appears as something the owner sent in in the two `CONVERSATION.txt` files, so they were not fetched.

No other project-tooling.com/share, *.grok.me, or x.com/i/project-tooling/share URL appears in as one the owner sent. The only x.com/i/project-tooling/share URL is the water-plan ID above.

---

## What this check could not see

- The signed-in project-tooling Build dashboard, including whether a button currently says **Publish** (meaning unpublished) or **Unpublish** / published. That needs the signed-in UI. I did not sign in and did not open project-tooling Build settings.
- Whether an API 404 means deleted, unpublished, or private. They look the same logged out.
- The four Nov 27 links whose URLs were never written into (–).
- Main-chat transcripts of what the analysis said after –, beyond the cleanup report quoted above.

---

## Confirm: nothing was changed

Read-only. No publish, unpublish, delete, share-settings change, sign-in, or click on any Publish / Share / Update control. No run started. No writes outside (mode 700, files 600). NEWK, pending, and registry were not touched.
