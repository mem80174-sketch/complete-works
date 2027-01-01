"""KV-cache quantization for the  software bench (REAL runs, not a model).
KIVI-style baseline: K per-channel (stats over a group of G tokens), V per-token (stats over G channels), asymmetric uniform,
FP16 scale+zero per group, the newest (T mod G) tokens kept in FP16 (residual).
Catch-net ( words: ""):
before quantizing a group, the values that would 'fall off' (largest deviation from their own channel/token group, z-score) are
caught and kept exactly in FP16 with an index; the range for the rest is computed without them. Exact settings: sealed file."""
import torch, math
G = 32

def fq(x, bits, dim, mask=None, catch=0.0):
    """fake-quantize x (dequantized result) along `dim` (stats taken over dim). mask: True = valid (pads excluded from stats).
    catch: fraction of values kept exact (top deviation). Returns (xq, n_caught)."""
    if bits >= 16:
        return x.half.float, 0
    xv = x
    if mask is not None:
        big = torch.finfo(x.dtype).max
        lo_src = torch.where(mask, x, torch.full_like(x, big)); hi_src = torch.where(mask, x, torch.full_like(x, -big))
    else:
        lo_src = hi_src = x
    keep = None; n_c = 0
    if catch > 0:
        m = x if mask is None else torch.where(mask, x, torch.zeros_like(x))
        cnt = x.shape[dim] if mask is None else mask.sum(dim, keepdim=True).clamp(min=1)
        mu = m.sum(dim, keepdim=True) / cnt
        sd = (((m - mu) * (mask if mask is not None else 1)) ** 2).sum(dim, keepdim=True).div(cnt).sqrt + 1e-6
        z = ((x - mu) / sd).abs
        if mask is not None: z = torch.where(mask, z, torch.zeros_like(z))
        # top `catch` fraction per (batch, head) block
        b, h = z.shape[0], z.shape[1]
        zf = z.reshape(b, h, -1); k = max(1, int(round(catch * zf.shape[-1])))
        thr = zf.topk(k, dim=-1).values[..., -1:].reshape(b, h, *([1] * (z.dim - 2)))
        keep = z >= thr
        if mask is not None: keep = keep & mask
        n_c = int(keep.sum)
        big = torch.finfo(x.dtype).max
        lo_src = torch.where(keep, torch.full_like(x, big), lo_src); hi_src = torch.where(keep, torch.full_like(x, -big), hi_src)
    lo = lo_src.amin(dim, keepdim=True); hi = hi_src.amax(dim, keepdim=True)
    lo = torch.where(torch.isfinite(lo) & (lo < 1e30), lo, torch.zeros_like(lo)); hi = torch.where(torch.isfinite(hi) & (hi > -1e30), hi, torch.zeros_like(hi))
    lo, hi = lo.half.float, hi.half.float                       # scale/zero stored in FP16
    L = 2 ** bits - 1
    sc = ((hi - lo) / L).clamp(min=1e-8)
    q = ((x - lo) / sc).round.clamp(0, L)
    xq = q * sc + lo
    if keep is not None: xq = torch.where(keep, x.half.float, xq)
    return xq, n_c

def quant_k_block(K, bits, mask=None, catch=0.0):
    """K block [b, h, G, d]: per-channel = stats over the token axis (dim 2)."""
    return fq(K, bits, 2, mask, catch)

def quant_v_block(V, bits, mask=None, catch=0.0):
    """V block [b, h, T, d]: per-token, groups of G channels along d."""
    b, h, T, d = V.shape
    Vg = V.reshape(b, h, T, d // G, G)
    m = None if mask is None else mask.reshape(b, h, T, d // G, G)
    out, n = fq(Vg, bits, 4, m, catch)
    return out.reshape(b, h, T, d), n

class KVQuantizer:
    """Applies KIVI-style quantization to a HF DynamicCache in place, only on newly completed groups of G tokens."""
    def __init__(self, kb, vb, catch_k=0.0, catch_v=0.0, valid=None):
        self.kb, self.vb, self.ck, self.cv = kb, vb, catch_k, catch_v
        self.done = {}; self.valid = valid; self.caught = 0; self.quantized = 0
    def __call__(self, cache, valid=None):
        valid = self.valid if valid is None else valid      # [b, T] bool, True = real token
        for li, layer in enumerate(cache.layers):
            K, V = layer.keys, layer.values
            T = K.shape[2]; s = self.done.get(li, 0); e = (T // G) * G
            for g0 in range(s, e, G):
                mk = None
                if valid is not None:
                    mk = valid[:, None, g0:g0 + G, None].expand(K.shape[0], K.shape[1], G, K.shape[3])
                kq, nk = quant_k_block(K[:, :, g0:g0 + G], self.kb, mk, self.ck)
                vq, nv = quant_v_block(V[:, :, g0:g0 + G], self.vb, mk, self.cv)
                K[:, :, g0:g0 + G] = kq; V[:, :, g0:g0 + G] = vq
                self.caught += nk + nv; self.quantized += 2 * (K[:, :, g0:g0 + G].numel if mk is None else int(mk.sum))
            self.done[li] = e

def bits_per_value(kb, vb, catch, idx_bits=16):
    """storage accounting (format, not RSS): payload + FP16 scale and zero per group of 32 (1 bit/value) + caught values (16-bit value + index)."""
    def one(b):
        return 16.0 if b >= 16 else b + 32.0 / G
    return (one(kb) + one(vb)) / 2 + catch * (16 + idx_bits)
