# PRIVATE - held rows #318, #322 
PRIVATE. Held for counsel (export / secrecy-order review). Do not share. Sim only.

```
{
 "318": {
  "before": {
   "hex_floor_drop_pct": 13.4,
   "ring_R_m": {
    "worst": 21.2,
    "mid": 37.8,
    "best": 223.6
   }
  },
  "modes": {
   "C 8 sides": 7.6,
   "M 12 sides": 3.4,
   "P curved floor modules ('')": 0.0
  },
  "physics": "1 g still needs ~224 m radius at 2 rpm (g = w^2 R): physics-bound"
 },
 "322": {
  "before": {
   "fill_h": {
    "worst": 3.53,
    "mid": 2.16,
    "best": 1.44
   }
  },
  "modes": {
   "pass-through for bulk power, store only as a minutes buffer (library verdict)": "avoids the store round-trip loss: +[17.6, 11.1, 5.3] % more delivered (worst/mid/best)"
  },
  "physics": "storage never adds energy; physics-bound"
 }
}
```

- #318: curved floor modules (words) remove the 13.4% floor gravity change of a 6-sided ring; ring size for 1 g is physics-bound. Call: STACK AT CONVERSION once counsel clears the held packet (no deadline set; unfiled).
- #322: pass-through beats fill-then-send for bulk power by 5-18%; physics-bound (storage adds no energy). Call: NOT WORTH IT.
