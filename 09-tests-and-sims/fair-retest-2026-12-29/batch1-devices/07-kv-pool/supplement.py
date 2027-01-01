# Supplementary: pool used as a prefix store fetched once per request, not read every decode step.
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
b=327680
# recompute cost: 2 FLOP per parameter per token, 70e9 params, 989e12 dense bf16 FLOP/s (H100)
rec=2*70e9/989e12
R={'recompute_s_per_token':rec}
for link in (64e9,400e9):
    f=b/link
    R[f'fetch_s_per_token_{int(link/1e9)}GBs']=f
    R[f'fetch_over_recompute_{int(link/1e9)}']=f/rec
json.dump(R,open('supplement.json','w'),indent=1); print(R)
