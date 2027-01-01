"""Attention with (a) causal+padding mask, (b) optional per-sequence eviction keep-mask [b,q,Lk], (c) capture of head/layer-averaged
attention both WITHOUT eviction (accF, 'full' row = what the model would attend to) and WITH eviction (accM = what it actually attends)."""
import torch
from transformers import AttentionInterface
STATE = dict(keep=None, valid=None, capture=False, accM=None, accF=None, n=0)
def reset(keep=None, valid=None, capture=False):
    STATE.update(keep=keep, valid=valid, capture=capture, accM=None, accF=None, n=0)
def ctl2(module, query, key, value, attention_mask, scaling=None, dropout=0.0, **kw):
    b, h, q, d = query.shape; rep = h // key.shape[1]
    k = key.repeat_interleave(rep, 1); v = value.repeat_interleave(rep, 1)
    s = torch.matmul(query, k.transpose(2, 3)) * (scaling if scaling is not None else d ** -0.5)
    Lk = k.shape[2]; off = Lk - q
    base = torch.ones(q, Lk, dtype=torch.bool).tril(off)[None].expand(b, q, Lk)
    if STATE['valid'] is not None: base = base & STATE['valid'][:, None, :Lk]
    diag = torch.zeros(q, Lk, dtype=torch.bool); ar = torch.arange(q); diag[ar, ar + off] = True
    base = base | diag[None]
    neg = float('-inf')
    wF = torch.softmax(s.masked_fill(~base[:, None], neg), -1)
    if STATE['keep'] is None:
        wM = wF
    else:
        allow = (base & STATE['keep'][:, -q:, :Lk]) | diag[None]
        wM = torch.softmax(s.masked_fill(~allow[:, None], neg), -1)
    if STATE['capture']:
        f = wF.mean(1); m = wM.mean(1)
        STATE['accF'] = f if STATE['accF'] is None else STATE['accF'] + f
        STATE['accM'] = m if STATE['accM'] is None else STATE['accM'] + m
        STATE['n'] += 1
    return torch.matmul(wM, v).transpose(1, 2).contiguous(), None
AttentionInterface.register('ctl2', ctl2)
def captured():
    n = STATE['n']; return STATE['accF'] / n, STATE['accM'] / n
