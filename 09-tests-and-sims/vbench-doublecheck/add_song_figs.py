import re,subprocess,os
R='/workspace/vbench-repo/companion/'
P=R+'music/SONG-GUIDE.md'
s=open(P).read()
assert 'Listen and look' not in s
def dur(f):
    d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',R+'music/'+f],capture_output=True,text=True).stdout)
    return f'{d:.0f} s'
def fig(path,cap):
    assert os.path.exists(os.path.normpath(os.path.join(R+'music',path))),path
    return f'![{cap}]({path})\n\n*{cap}* (`{path.replace("../","")}`)\n'
def block(mp3s,figs):
    play='; '.join(f'`{m}` ({dur(m)})' for m in mp3s)
    out=f'\n**Listen and look.** Play: {play}.\n\n'+'\n'.join(fig(p,c) for p,c in figs)
    return out
F='../figures/'
plan={
'### 3.1 ':(['PUBLIC-CHORD.mp3'],[(F+'spectrogram-CHORD.png','Spectrogram of the in-tune chord: seven steady lines, each one a row of the voices table.')]),
'### 3.2 ':(['PUBLIC-FORWARD-INVERSE.mp3'],[(F+'spectrogram-FORWARD-INVERSE.png','Spectrogram of the crab canon: the material forward and time-reversed, with the quieter inversion.')]),
'### 3.3 ':(['PUBLIC-SYMPHONY.mp3'],[(F+'spectrogram-SYMPHONY.png','Spectrogram of the full symphony: the cosmic voices, the 1 Hz / 0.25 Hz pulse and the schematic GW150914 chirp.')]),
'### 3.4 ':(['PUBLIC-CHORD-FIBNEG.mp3','PUBLIC-FORWARD-INVERSE-FIBNEG.mp3','PUBLIC-SYMPHONY-FIBNEG.mp3'],[
  (F+'spectrogram-CHORD-FIBNEG.png','Spectrogram of the chord with Fibonacci pitches and negative arms.'),
  (F+'spectrogram-FORWARD-INVERSE-FIBNEG.png','Spectrogram of the crab canon on the Fibonacci / negative-arm material.'),
  (F+'spectrogram-SYMPHONY-FIBNEG.png','Spectrogram of the symphony with Fibonacci pitches (F-numbered lines) and negative arms.')]),
'### 3.5 ':(['PUBLIC-COMPOSE-EQUATION.mp3','PUBLIC-COMPOSE-EQUATION-INVERSE.mp3'],[
  (F+'spectrogram-COMPOSE-EQUATION.png','Spectrogram of the written musical equation, forward.'),
  (F+'spectrogram-COMPOSE-EQUATION-INVERSE.png','Spectrogram of the written musical equation, inverse.'),
  ('SPECTROGRAM-COMPOSE-EQUATION.png','The original spectrogram of the equation rendering, kept from the first release.')]),
'### 3.6 ':(['PUBLIC-BAO-REWIND.mp3'],[
  (F+'spectrogram-BAO-REWIND.png','Annotated spectrogram of BAO-REWIND: rewind (0-8 s), hold (8-10 s), replay (10-18 s) and residual scan (18-22 s). The two slides make the V-shaped "arms".'),
  (F+'speech-segments-markers.png','Speech-like windows: where the sound most resembles talking (green windows; dashed box = best window when none passes). The first panel pair is BAO-REWIND.')]),
'### 3.6A ':(['PUBLIC-BAO-HOLD-0-ARMS-UP.mp3','PUBLIC-BAO-HOLD-1-LEVEL.mp3','PUBLIC-BAO-HOLD-2-ARMS-DOWN-1.5.mp3','PUBLIC-BAO-HOLD-3-ARMS-DOWN-2.mp3','PUBLIC-BAO-HOLD-4-ARMS-DOWN-3.mp3','PUBLIC-BAO-HOLD-LEVER-FADER.mp3'],[
  (F+'hold-lever-stacked-steps.png','The five hold steps stacked: as the hold rises the arms go from up, to level, to down, while the residual-scan pings stay put. Sonification design test, not a physics measurement.'),
  (F+'spectrogram-BAO-HOLD-0-ARMS-UP.png','Step 0 (offset 0): arms angle up, as in the original track.'),
  (F+'spectrogram-BAO-HOLD-1-LEVEL.png','Step 1 (+1 octave): arms close to level.'),
  (F+'spectrogram-BAO-HOLD-2-ARMS-DOWN-1.5.png','Step 2 (+1.5 octaves): arms start to slope down.'),
  (F+'spectrogram-BAO-HOLD-3-ARMS-DOWN-2.png','Step 3 (+2 octaves): arms slope further down.'),
  (F+'spectrogram-BAO-HOLD-4-ARMS-DOWN-3.png','Step 4 (+3 octaves): steepest downward arms.'),
  (F+'spectrogram-BAO-HOLD-LEVER-FADER.png','The 36 s lever/fader track: the hold slides up and down like a fader and the arms see-saw with it.')]),
'### 3.7 ':(['PUBLIC-STEM-BAO-NOTE.mp3'],[(F+'spectrogram-STEM-BAO-NOTE.png','Spectrogram of the sound-horizon note: 320.3 Hz and its harmonics, decaying.')]),
'### 3.8 ':(['PUBLIC-TRACK-MOON-SONG.mp3'],[
  (F+'spectrogram-TRACK-MOON-SONG.png','Spectrogram of the Apollo 12 impact record, sped up 270 times.'),
  (F+'static-bass-buzz-diagnosis.png','Where the static and the bass buzz come from: waveform, modulation spectrum, band power and the clipping check.')]),
'### 3.9 ':(['PUBLIC-STEM-BIG-SMALL-12s.mp3','PUBLIC-STEM-BUBBLES-12s.mp3','PUBLIC-STEM-ELEMENT-CHORD-12s.mp3','PUBLIC-STEM-HARMONICA-12s.mp3','PUBLIC-STEM-MIST-12s.mp3'],[
  (F+'spectrogram-STEM-BIG-SMALL-12s.png','BIG-SMALL solo: very high and very low tones gated once per second.'),
  (F+'spectrogram-STEM-BUBBLES-12s.png','BUBBLES solo: the Minnaert bubble chorus.'),
  (F+'spectrogram-STEM-ELEMENT-CHORD-12s.png','ELEMENT-CHORD solo: spectral lines of H, O, Si, He and Au mapped to audible pitch.'),
  (F+'spectrogram-STEM-HARMONICA-12s.png','HARMONICA solo: just-intonation harmonics on the 93.12 Hz tonic.'),
  (F+'spectrogram-STEM-MIST-12s.png','MIST solo: cloud-chamber percussion with a mist bed (the rain or waterfall sound).'),
  (F+'ping-raster-12s-stems.png','Every ping in the five 12-second solos, detected from the mp3 and compared with the schedule in the equation (the "radar" beeps).')]),
}
lines=s.split('\n'); out=[]; pending=None
for ln in lines:
    if (ln.startswith('### ') or ln.startswith('## ') or ln=='---') and pending:
        out.append(pending); pending=None
    for k,v in plan.items():
        if ln.startswith(k): pending=block(*v)
    out.append(ln)
assert pending is None
s='\n'.join(out)
maps='''### 3.10 All tracks together: overlays and the space maps

These pictures put every track's pings and sounds in one place. The sky and distance maps use real catalogue positions and distances. The white-side maps are a **HYPOTHESIS** layer drawn from the sketch note's geometry; they carry real computed residuals, but the white side itself is not a measured thing. Details: `../science-notes/PING-MAP.md`.

'''+'\n'.join(fig(p,c) for p,c in [
 (F+'everything-overlay-time-frequency.png','All tracks overlaid on one time-frequency plot: spectral ridges and pings.'),
 (F+'everything-stacked-time-frequency.png','The same, stacked track by track.'),
 (F+'space-sky-our-side.png','Sky map, our side: sources with real sky positions (Mollweide), each marked with the sound it became.'),
 (F+'space-distance-ladder.png','The same sources against distance, log scale, from catalogue values.'),
 (F+'space-3d-log-distance.png','The same sources in 3D, with log distance.'),
 (F+'space-white-side-mirror.png','White-side mirror map (HYPOTHESIS): the points mirrored through the sketch geometry, carrying the real rounding residuals and negative values.'),
 (F+'space-overlay-our-plus-white.png','Our side and the white side overlaid (HYPOTHESIS layer on top of real positions).'),
 (F+'space-stacked-white-over-our.png','The white side stacked above our side, as in the sketch (HYPOTHESIS layer).'),
 (F+'residuals-white-side-panel.png','The residuals alone: equal-temperament cents, Fibonacci conjugate arm, voice polarity, mp3 against wav, BAO slice. Real computed values only.'),
 (F+'illustration-interlocking-sides.png','Illustration, HYPOTHESIS, not data: interlocking halves, our side and the white side, with the gravity nucleus and three entanglement links.')])+'''
### 3.11 Science figures that travel with the guides

These two are not tied to a track but are part of the same release.

'''+'\n'.join(fig(p,c) for p,c in [
 (F+'feeding-test-sensitivity.png','Feeding test twin: how small a per-split energy shortfall each lab platform could detect. A sensitivity curve, not a result about nature.'),
 ('../science-notes/hidden-force-atlas/HIDDEN-FORCE-ATLAS.png','Hidden-force atlas (draft): published exclusion limits for hidden-force couplings against range.')])+'\n'
# insert 3.10/3.11 before section 4 heading; also fix the stale count
s=s.replace('\n## 4. Tests, with numbers','\n'+maps+'\n---\n\n## 4. Tests, with numbers',1)
old='All 16 listening copies are in this folder.'
assert old in s
s=s.replace(old,'All 22 listening copies are in this folder: the 16 original tracks and the six hold-lever renders of section 3.6A. `TRACKS.md` lists every file with its length and its figure, and each section below ends with the file to play and its pictures.')
open(P,'w').write(s)
print('ok')
