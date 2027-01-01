import csv, os
H=os.path.dirname(os.path.abspath(__file__))
n='043'; nm='Probe stack and golden-ratio timing'; p=H+'/RESULT.md'
R=[
('Offset tracer probe with back-tracing and third hit','matches standard practice','1 am structure needs about 99 GeV electrons at backscatter; 7.8 GeV gives 13 am','SLAC deep inelastic scattering','99 GeV per electron for 1 am','Point-target scattering; no detector design'),
('Echo chamber with prism split, light knots and enclosing crystals','matches standard practice','1.7 am/rtHz on a 2 kW bench cavity','Cavity interferometer 1.6 am/rtHz','Same mirrors and power on both sides','First-order noise model'),
('HyperID fluid computer as trigger and measurer with hybrid senses','depends on an unmeasured property','Wired compute about even; hybrid senses 1.3x SNR; 1 pm needs 2.5 microkelvin over 1 mm','Standard 2.5D package and multichannel detectors','Extra channel at 0.46 of main SNR for 10 percent','Channel strengths assumed'),
('Pull-up and retrace-and-plot','matches standard practice','Cavity turns 1 am into 0.6 pm of path, but SNR saturates; map sharpness set by probe','Interferometer and tomography','None beyond probe blur','Ideal lever'),
('Staged cone probe with fan-out and LightGate','mixed','Solid tip ends near 100 pm; LightGate lifts delivered light 42 to 62 percent in SiN','STM/AFM and multibeam SEM','Passive mirror recycling beats switched LightGate','Refire assumes light can re-enter aperture'),
('Tagged and braille-stacked readout','loses','Tags are atom sized; 1 am localization needs 4e14 electrons','Localization microscopy','Drift must stay below 1 am','Ideal averaging'),
('Entanglement readout, insert detector and waves','mixed','Squeezing 1.4 to 3x; insert grain 1 nm to 1 um; no amplification from reverse entanglement','Squeezed-light interferometry','Loss under about 1 percent for 100-photon entanglement','Strange metal has no known mechanism'),
('Ceramic chip with light from below and stacked images','matches standard practice','About 23 pm with electron readout; atoms vibrate about 5 pm','Electron ptychography under 20 pm','Electron or X-ray beam required','Coating response unmeasured'),
('3D golden-ratio timing','mixed','No clashes on 16 routes; 3D generalized golden 0.84 touches vs grid 0.62; spurs -1 to -6 dB vs random -22 to -26 dB','Even slots, bit-reversed, Sobol, random dither','Unknown or growing route count','Assumed pulse width and jitter'),
('Golden-ratio timing with split path','mixed','Cancellation -15.8 dB vs -16.2 dB best ratio; paired branch sums collide','Mach-Zehnder and Herschel-Quincke','Ratio near 2 for cancellation','Ideal lossless paths'),
('As-filed coarse and fine stage','matches standard practice','Same layout as commercial scanning probe microscopes','Commercial AFM','None','Filed text has no probe detail'),
('Combined latest design','mixed','0.28 am/rtHz displacement; structure about 23 pm on a bench or 13 am with a 7.8 GeV accelerator','Same parts on a standard interferometer and ptychography','About 99 GeV for 1 am structure','Gains come from public parts'),
]
with open(H+'/SUMMARY.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow('n,name,version,outcome,key_result,baseline,break_even,limits,path'.split(','))
    for r in R: w.writerow([n,nm,*r,p])
