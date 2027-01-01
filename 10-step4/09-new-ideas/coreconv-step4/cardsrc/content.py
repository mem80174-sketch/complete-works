card('green','Winning core A: colour-decode core',[
('What it is','Your CPU core, built from your own pieces. Light carries the instructions; electronics at the diodes make the yes/no calls.'),
('1. Fetch','Instructions travel on your light paths. The ones used most ride the short path (TwinPath).'),
('2. Decode by colour','Each instruction is a colour code: 2 colours lit out of 16 or more, ids in prime order. A glass/crystal/quartz prism sends each colour to its own diode. The diode row reads which instruction it is.'),
('3. Execute with your rules','Split too-big values into equal parts, grow small ones. Add, subtract, multiply, divide (7 / 0 = 0). Compare lower/equal/higher and jump. Store and load.'),
('4. Registers','HoldGates hold each value and fire only when it changes.'),
('5. Timing','Several lasers surround the core, each with its own time slot and amount. Opaque or deflecting parts sit where pulses would overlap. Equal-length "sun gear" spokes carry the clock.'),
('6. Brain','Syldrun runs it: re-fires any bad colour read, tunes the timing, splits work across endless virtual cores, and keeps each job walled off.')])
card('green','Winning converter Z: catalytic-style',[
('What it is','One body that does all three jobs (SerDes, DAC, ADC), built like a catalytic converter: a honeycomb of many small lanes side by side.'),
('Analog to digital','The incoming signal steers light through a crystal prism. The beam lands on one diode in a row; that diode number is the value. Short timed laser pulses take the snapshots and a HoldGate holds each one.'),
('Digital to analog','Several lasers, each with a bigger or smaller amount, add together on one diode to make the smooth output.'),
('Before and after the gate','Split the signal into lanes, pass them side by side, put it back together (reinstater). Joints use tapered funnels so light passes through cleanly.'),
('Feedback','Syldrun works like the oxygen sensor on a modern car converter: it checks the output and fixes timing, amounts and codes on every pass.')])
card('yellow','What tested well and what is still open',[
('Green: tested','5 of 5 test programs ran right on your rules. Colour decode stayed right at weak, medium and strong light; weak light only costs re-fires. 18 Lean proofs check. Baffles cut pulse overlap about 10x to 1000x. No energy from nothing (0 breaks).'),
('Yellow: open until built','Clock speed, energy per operation, converter accuracy, prism steering range, laser matching. These stay OPEN until measured.'),
('Red: honest limits','Making the yes/no call in light alone takes far too much power, so the diodes do it electronically. The analog part of the converter moves into the prism and laser pulses; it does not disappear. Lean checks logic and math, not physics.'),
('Next','PPA-17 for core + converter looks worth filing. Nothing is built or filed until you say go.')])
