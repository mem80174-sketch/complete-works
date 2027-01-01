import torch
from kvq import *
torch.manual_seed(0)
x = torch.randn(2, 2, 32, 64); x[0, 0, 5, 3] = 40
for b in (8, 4, 3, 2):
    e0 = (quant_k_block(x, b)[0] - x).pow(2).mean().item(); e1 = (quant_k_block(x, b, catch=0.01)[0] - x).pow(2).mean().item()
    v0 = (quant_v_block(x, b)[0] - x).pow(2).mean().item(); v1 = (quant_v_block(x, b, catch=0.01)[0] - x).pow(2).mean().item()
    print(b, round(e0, 5), round(e1, 5), round(v0, 5), round(v1, 5)); assert e1 < e0 and v1 < v0
assert (quant_k_block(x, 16)[0] - x).abs().max() < 0.05
m = torch.ones_like(x, dtype=torch.bool); m[:, :, :4] = False
xp = x.clone(); xp[:, :, :4] = 1e4
a = quant_k_block(xp, 3, m)[0][:, :, 4:]; bq = quant_k_block(x[:, :, 4:], 3)[0]
print('mask ok', (a - bq).abs().max().item()); assert (a - bq).abs().max() < 1e-4
print('bits', bits_per_value(2, 2, 0), bits_per_value(2, 2, 0.01), bits_per_value(4, 2, 0))
