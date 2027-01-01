import subprocess,os
M='repo-path/vbench-repo/companion/music/'
rows=[
('PUBLIC-CHORD.mp3','The in-tune chord: seven published frequencies (Schumann resonances, the 5.82 Hz tonic, 528 Hz) in exact ratio.','3.1','spectrogram-CHORD.png'),
('PUBLIC-FORWARD-INVERSE.mp3','Crab canon: the chord material forward plus time-reversed, with a quieter interval inversion.','3.2','spectrogram-FORWARD-INVERSE.png'),
('PUBLIC-SYMPHONY.mp3','The full public symphony: cosmic voices, a 1 Hz / 0.25 Hz pulse, a schematic GW150914 chirp.','3.3','spectrogram-SYMPHONY.png'),
('PUBLIC-CHORD-FIBNEG.mp3','The chord with Fibonacci pitches and negative (conjugate) arms.','3.4','spectrogram-CHORD-FIBNEG.png'),
('PUBLIC-FORWARD-INVERSE-FIBNEG.mp3','The crab canon on the Fibonacci / negative-arm material.','3.4','spectrogram-FORWARD-INVERSE-FIBNEG.png'),
('PUBLIC-SYMPHONY-FIBNEG.mp3','The symphony with Fibonacci pitches and negative arms.','3.4','spectrogram-SYMPHONY-FIBNEG.png'),
('PUBLIC-COMPOSE-EQUATION.mp3','The written musical equation, rendered forward (stereo).','3.5','spectrogram-COMPOSE-EQUATION.png'),
('PUBLIC-COMPOSE-EQUATION-INVERSE.mp3','The written musical equation, inverse (stereo).','3.5','spectrogram-COMPOSE-EQUATION-INVERSE.png'),
('PUBLIC-BAO-REWIND.mp3','Rewind, hold, replay and residual scan of a clustering-test twin (mock data, sonification only).','3.6','spectrogram-BAO-REWIND.png'),
('PUBLIC-BAO-HOLD-0-ARMS-UP.mp3','Hold-lever step 0 (offset 0): arms up, same as BAO-REWIND.','3.6A','spectrogram-BAO-HOLD-0-ARMS-UP.png'),
('PUBLIC-BAO-HOLD-1-LEVEL.mp3','Hold-lever step 1 (+1 octave): arms close to level.','3.6A','spectrogram-BAO-HOLD-1-LEVEL.png'),
('PUBLIC-BAO-HOLD-2-ARMS-DOWN-1.5.mp3','Hold-lever step 2 (+1.5 octaves): arms slope down.','3.6A','spectrogram-BAO-HOLD-2-ARMS-DOWN-1.5.png'),
('PUBLIC-BAO-HOLD-3-ARMS-DOWN-2.mp3','Hold-lever step 3 (+2 octaves): arms slope further down.','3.6A','spectrogram-BAO-HOLD-3-ARMS-DOWN-2.png'),
('PUBLIC-BAO-HOLD-4-ARMS-DOWN-3.mp3','Hold-lever step 4 (+3 octaves): steepest downward arms.','3.6A','spectrogram-BAO-HOLD-4-ARMS-DOWN-3.png'),
('PUBLIC-BAO-HOLD-LEVER-FADER.mp3','Lever/fader: the hold slides up and down and the arms see-saw with it.','3.6A','spectrogram-BAO-HOLD-LEVER-FADER.png, hold-lever-stacked-steps.png'),
('PUBLIC-STEM-BAO-NOTE.mp3','The sound-horizon note: the early-universe acoustic scale shifted up 64 octaves (320.3 Hz).','3.7','spectrogram-STEM-BAO-NOTE.png'),
('PUBLIC-TRACK-MOON-SONG.mp3','Apollo 12 impact seismogram, sped up 270 times (22.05 kHz).','3.8','spectrogram-TRACK-MOON-SONG.png, static-bass-buzz-diagnosis.png'),
('PUBLIC-STEM-BIG-SMALL-12s.mp3','Solo: the "big" hydrogen and Cs-133 lines next to "small" H-alpha and H-beta.','3.9','spectrogram-STEM-BIG-SMALL-12s.png, ping-raster-12s-stems.png'),
('PUBLIC-STEM-BUBBLES-12s.mp3','Solo: Minnaert bubble chorus.','3.9','spectrogram-STEM-BUBBLES-12s.png, ping-raster-12s-stems.png'),
('PUBLIC-STEM-ELEMENT-CHORD-12s.mp3','Solo: spectral lines of H, O, Si, He and Au as a chord.','3.9','spectrogram-STEM-ELEMENT-CHORD-12s.png, ping-raster-12s-stems.png'),
('PUBLIC-STEM-HARMONICA-12s.mp3','Solo: just-intonation harmonica on the 93.12 Hz tonic.','3.9','spectrogram-STEM-HARMONICA-12s.png, ping-raster-12s-stems.png'),
('PUBLIC-STEM-MIST-12s.mp3','Solo: cloud-chamber percussion with a mist bed.','3.9','spectrogram-STEM-MIST-12s.png, ping-raster-12s-stems.png'),
]
files=sorted(f for f in os.listdir(M) if f.endswith('.mp3'))
assert sorted(r[0] for r in rows)==files,(set(files)^set(r[0] for r in rows))
tot=0;L=[]
for f,what,sec,figs in rows:
    o=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration:stream=sample_rate,channels','-of','default=nw=1',M+f],capture_output=True,text=True).stdout
    d=dict(l.split('=') for l in o.split)
    sz=os.path.getsize(M+f); tot+=sz
    ch={'1':'mono','2':'stereo'}[d['channels']]
    figl=', '.join(f'`../figures/{x.strip}`' for x in figs.split(','))
    L.append(f"| `{f}` | {float(d['duration']):.1f} s | {ch}, {int(d['sample_rate'])/1000:g} kHz | {sz/1e6:.2f} MB | {what} | {sec} | {figl} |")
hdr=f'''# Track index: every audio file in this release

the project, with the AI assistant review (Project-tooling Bot)

{len(rows)} mp3 files, {tot/1e6:.2f} MB in total (the largest is under 1.3 MB). Lengths, channels and sample rates were read from each file with `ffprobe`. "Section" is the section of `SONG-GUIDE.md` that explains the track; the figures are in `../figures/`. The audio and figures are licensed CC BY 4.0 (see `../../LICENSE-MEDIA.md`). These are sonifications of published numbers and mock data, not measurements.

| File | Length | Format | Size | What it is | Section | Figure(s) |
|---|---|---|---|---|---|---|
'''
open(M+'TRACKS.md','w').write(hdr+'\n'.join(L)+'\n\nAll tracks together are shown in `../figures/everything-overlay-time-frequency.png` and `everything-stacked-time-frequency.png`; the space maps are listed in `SONG-GUIDE.md` section 3.10.\n')
print(len(rows),tot)
