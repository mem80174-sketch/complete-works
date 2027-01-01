# Control layer

Whole system: one package under a changing workload, with control of clock speed and coolant flow. No control rule is filed, so this tests a learning observer and a perfect-foresight upper bound.

## Smart throttle and cooling: mixed
- Result: A tuned standard controller reaches 1.112 work units per kJ. Perfect foresight reaches 1.117, 0.38 percent more, and removes 96 missed speed targets. The learning observer reaches 1.109.
- Baseline: Tuned dynamic voltage and frequency scaling with flow control
- Break-even: Even perfect control pays only if it uses under 2.5 W per package
- Left out: Synthetic workload; one package

## Lookahead traffic control: beats
- Result: Looking 10 ticks ahead cuts mean delay from 0.57 to 0.27 ticks for about 1 percent more energy.
- Baseline: Reactive shoulder lanes
- Break-even: Needs a real preview of arriving work
- Left out: Preview is assumed perfect

## Priority carriers: mixed
- Result: Priority traffic waits 0.00 ticks instead of 0.18; other traffic waits 0.51 instead of 0.48.
- Baseline: First come first served
- Break-even: Standard priority queuing gives the same
- Left out: Starvation handling

## Converter resolution and clock: mixed
- Result: Each extra converter bit doubles its energy. At 16 GHz, 100 fs of clock jitter limits a converter to 6.3 bits.
- Baseline: Fixed-resolution converter
- Break-even: Lowering resolution where it is not needed saves energy
- Left out: No new clock design is specified

## Syldrun brains and observers: depends on an unmeasured property
- Result: No algorithm or power figure exists to run. The perfect-foresight bound above is the most any controller can gain in this model.
- Baseline: Tuned standard controller
- Break-even: Under 2.5 W per package
- Left out: Needs a working controller to measure


Code: test.py in this folder. Inputs: ../common/inputs.json. Raw output: ../raw/.
