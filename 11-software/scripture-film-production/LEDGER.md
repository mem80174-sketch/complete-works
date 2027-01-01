# Scripture film production ledger

## 2026-11-09 (run 1)
- Created production folder. No prior assets or in-flight generation existed.
- Source: KJV via getBible kjva Genesis 1 (same module as the Bible draft app); sha256 recorded in pilot-script.json.
- Pilot scope: Genesis 1:1–5, two segments (1:1–2, 1:3–5). Manifest follows the app's VerseFilmCatalog/VerseSegment shape (src/lib/verse-film.ts in cloud agent bc-960992af…); both segments status "unproduced", cues empty.
- Storyboard and continuity plan written (storyboard.md).
- Next run: stage 2, narration audio — check what sanctioned text-to-speech/voice capability is available; if none exists, report as a capability blocker needing the decision.

## 2026-11-09 (run 2, ~1:05–) — pilot produced
- Narration: Piper TTS (offline, free), voice en_US-ryan-high, length-scale 1.25; one WAV per verse (output/audio/).
- Footage: 5 GenerateVideo clips, one per verse (6/12/6/8/10 s, 720p, 24 fps), reviewed by frame contact sheets: v1 dark void with glowing young earth forming; v2 dark misty ocean with ripples spreading across the surface; v3 gold light breaking through clouds over the water; v4 light and dark halves of the sky over the sea; v5 dusk to night to first dawn glow over the ocean. No figures or faces. Generated clip audio discarded.
- Mux: each verse's narration placed whole inside its own clip (never cut), soft synthesized pad underneath, 0.35 s fades at verse boundaries. Segments: genesis-1-1-2.mp4 (18.1 s), genesis-1-3-5.mp4 (24.1 s); full pilot 42.2 s plus burned-caption copy.
- Captions: WebVTT per segment + full; long verses split only at sentence/clause boundaries. Verified with silencedetect (cue starts/ends within ~0.06 s of speech) and Whisper base.en transcription (matches KJV text verbatim apart from capitalization/punctuation).
- manifest.json updated (producedCount 2, cues, media, durations); copy at output/verse-films.json.
- Not done: integration into the Bible app's public/media (cloud agent repo) — needs a follow-up in bc-960992af; music is a simple synthesized drone, not composed score; voice is synthetic.
