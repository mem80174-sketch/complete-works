# Pass, addendum 8 

##: scan the orbit instead of averaging it
The words: "".

Model: ORBIT-SCAN-.json. It scans one full orbit hour by hour, using sliding windows of 1 hour, 6 hours, 1 day and 7 days. It also checks every lunar-octant × hour-of-day cell.

**Search size and threshold**
- 35,061 windows tested.
- To pass the look-elsewhere correction, a window needs a local z of 6.74 (5 sigma global).

**Result: no window survives, including any "works only there" window**
- Best window: a 24-hour window on day 322 of the orbit, local z 4.0. That is noise.

**What a real signal would need**
- A 3-hour effect in the Dec 21 priority window would have to be at least 3.9e-11 m/s2 to stand out (with noise of 1e-11 m/s2 per hour).
