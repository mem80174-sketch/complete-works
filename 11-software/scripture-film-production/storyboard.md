# Genesis 1:1–5 pilot — storyboard and continuity plan

Label on every segment: "Artistic dramatization. Visuals are imagined illustrations, not literal scripture evidence."
Source: KJV (kjva module, getBible API v2), see pilot-script.json. Narration is verbatim, whole verses only, natural pace (~150 wpm), never sped up or clipped.

## Continuity rules
- Style: photoreal cosmic/natural cinematography, no human or bodily depiction of God; divine action shown only through light, wind and water.
- Palette: total black, deep blue-black water, then warm gold-white light. Slow camera moves; no text burned into video (captions come from cues).
- Music: low sustained pads under narration (-18 dB or lower relative to voice), swell only in gaps between verses.
- Each shot ~6–10 s. Audio and captions run unbroken across shot cuts; a verse never ends at a cut mid-word.

## Segment 1 — genesis-1-1-2 (v1–2, est. ~19 s)
- Shot 1A (v1): Formless dark void; faint distant glow begins, then the suggestion of a sphere/earth forming. Slow push-in.
- Shot 1B (v2, first clause): Dark, featureless churning deep ocean in near darkness, mist over the surface.
- Shot 1C (v2, second clause, same continuous narration): Low camera skimming the dark water; a wind ripples across the surface in a moving line ("Spirit of God moved upon the face of the waters"). No figure.

## Segment 2 — genesis-1-3-5 (v3–5, est. ~25 s)
- Shot 2A (v3): Same dark water; sudden soft radiant light breaks across the scene, illuminating the waves.
- Shot 2B (v4): Wide view, light and darkness separating into two clearly divided regions across the horizon.
- Shot 2C (v5): Slow time passage: golden light (Day) fading into deep blue night and back to first dawn glow ("evening and the morning were the first day"). Hold 2 s silence/music at end.

## Production stages (one per scheduled run)
1. [done 2026-11-09] Verified source text, script, storyboard, manifest skeleton.
2. Narration audio for both segments (whole verses), measure real cue timings.
3. Generate shots 1A–1C, review each with video review before use.
4. Generate shots 2A–2C, review.
5. Assemble segments with ffmpeg (shots cut to audio length; audio/captions unbroken), test playback, fill manifest media/cues, mark ready.
6. Report reviewed pilot plus next-phase requirements to project.
