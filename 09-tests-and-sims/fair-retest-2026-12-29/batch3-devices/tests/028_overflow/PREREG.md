# Overflow lane, written before running
System: 8 primary lanes plus 4 overflow lanes woken at queue 12 and slept at queue 4, 2-cycle wake.
Baselines with the same 12 lanes: always on; standard per-lane idle power gating that turns off any lane with no work (same 2-cycle wake); clock gating of idle lanes.
Traffic: bursty arrivals with mean 6, 7.5 and 9 per cycle, 20000 cycles.
Metric: lane-cycles powered and mean queue. Static power proportional to powered lane-cycles.
Pass: at least 10 percent fewer powered lane-cycles than the best baseline at no more than 10 percent higher mean queue.