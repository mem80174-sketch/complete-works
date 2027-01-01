"""Custom attention for Test 2: causal attention plus an optional per-query keep mask; captures head-averaged attention."""
import torch
from transformers import AttentionInterface
STATE = dict(keep=None, capture=False, acc=None, nlayers=0)
def ctl_attention(module, query, key, value, attention_mask, scaling=None, dropout=0.0, **kw):
    b, h, q, d = query.shape; kvh = key.shape[1]; rep = h // kvh
    k = key.repeat_interleave(rep, 1); v = value.repeat_interleave(rep, 1)
    s = torch.matmul(query, k.transpose(2, 3)) * (scaling if scaling is not None else d ** -0.5)
    Lk = k.shape[2]; off = Lk - q
    causal = torch.ones(q, Lk, dtype=torch.bool).tril(off)
    allow = causal if STATE['keep'] is None else (causal & STATE['keep'][-q:, :Lk])
    s = s.masked_fill(~allow, float('-inf'))
    w = torch.softmax(s.float(), -1).to(query.dtype)
    if STATE['capture']:
        m = w.mean(1)[0]
        STATE['acc'] = m if STATE['acc'] is None else STATE['acc'] + m
        STATE['nlayers'] += 1
    o = torch.matmul(w, v).transpose(1, 2).contiguous()
    return o, None
AttentionInterface.register('ctl', ctl_attention)
