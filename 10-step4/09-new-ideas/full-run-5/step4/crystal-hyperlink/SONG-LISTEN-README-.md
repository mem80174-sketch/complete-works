# Listen-ready song tracks (/)

project asked to hear it. These three tracks are the listening copies. Each is 60 seconds, mono, 44100 Hz, 16-bit WAV plus an MP3 (lame VBR quality 2), peak normalised to about -3 dBFS, with 0.5 s fades and no clipping. Nothing sealed is in the audio or in this README. A month marker is recorded only as 7 (the month). No birth date. Heartbeat and breathing figures are published rhythm values in Hz only: no health use and no health claims.

Older 24 s files SONG-AUDIBLE-.wav and SONG-AUDIBLE-FORWARD-INVERSE-.wav are kept on disk and were not overwritten. Use the LISTEN files below.

## Paths

1. Best chord
2. Forward plus inverse (crab canon, plus a quieter interval inversion)
3. Full SYMPHONY-ASSEMBLY (crab helix, percussion, tuner-on locked pitches, holdgate releases)

## Octave mapping (ratios stay exact)

Each physical tone is multiplied by an integer power of two so it sits in the hearing range. Because the factor is exactly 2^k, every ratio is unchanged.

| Voice | Physical tone | k | Audible frequency | Polarity |
|---|---|---|---|---|
| 5.82 Hz ELF | 582/100 Hz | 10 | 5959.68 Hz | positive |
| 7.83 Hz Schumann F1 | 783/100 Hz | 10 | 8017.92 Hz | negative (anti-phase) |
| Schumann F2 | 143/10 Hz | 9 | 7321.6 Hz | positive |
| Schumann F3 | 208/10 Hz | 9 | 10649.6 Hz | positive |
| 528 Hz colour | 528 Hz | 4 | 8448 Hz | positive |
| 1 Hz rhythm endpoint (Hz only) | 1 Hz | 8 | 256 Hz (pitched percussion) | soft; tempo stays 1.00 Hz |
| 1/3 Hz rhythm endpoint (Hz only) | 1/3 Hz | 10 | 341.333... Hz | positive |

Inversion in track 2 is around the geometric mean of the mapped 5.82 and 7.83 tones, pivot = sqrt(5959.68 * 8017.92) Hz, then whole-octave adjustments to stay audible. f_inv = pivot^2 / f.

Percussion tempos (track 3, mid-layer): 1.00 Hz hits (lower published resting heartbeat-rhythm endpoint, AHA 60-100 /min as Hz only) and a quieter 0.25 Hz pulse (inside the published 0.167-0.333 Hz breathing-rhythm interval). The pitched click is 1 * 2^8 = 256 Hz. No health use.

Holdgates in track 3 are a soft stacked delay-line (hold 0.5 s, 1.0 s, 3.0 s), rotating which gate is open each 10 s phrase (six phrases: 3, then another 3). This is a sample-and-hold / delay-line colour, not a stored-light experiment.

The tracks are the tuner-on versions: every voice is locked to the exact rational target above. A 10 K water-path temperature drop would otherwise walk a water-path voice by about 35 cents (Bilaniuk and Wong 1993 scale); the tuner holds it.

## Safe listening

Peak is about -3 dBFS. Start at a moderate volume. These are mid/high stacked tones and can sound bright on headphones.
