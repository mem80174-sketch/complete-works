"""Test 1 (REAL): KV-cache quantization 16/8/4/3/2 bits, KIVI-style vs + catch-net. Qwen2.5-0.5B-Instruct, CPU, fp32 compute."""
import os, sys, json, time, re, math, random, argparse
os.environ.setdefault('HF_HOME', '/workspace/kvbench-hf')
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM, DynamicCache
from datasets import load_dataset
from kvq import KVQuantizer, bits_per_value, G
torch.set_num_threads(int(os.environ.get('NT', '6')))
MID = 'Qwen/Qwen2.5-0.5B-Instruct'
CONFIGS = [  # name, kb, vb, catch (applied to both K and V)
    ('FP16', 16, 16, 0.0), ('KV8', 8, 8, 0.0), ('KV4', 4, 4, 0.0), ('K4V2', 4, 2, 0.0), ('KV3', 3, 3, 0.0), ('KV2', 2, 2, 0.0),
    ('KV3+catch1%', 3, 3, 0.01), ('KV2+catch1%', 2, 2, 0.01), ('KV2+catch2%', 2, 2, 0.02), ('KV2+catch4%', 2, 2, 0.04),
    ('K4V2+catch1%', 4, 2, 0.01), ('K3V2+catch1%', 3, 2, 0.01), ('KV3+catch2%', 3, 3, 0.02),
    ('K3V2', 3, 2, 0.0), ('K4V3', 4, 3, 0.0), ('K2V3', 2, 3, 0.0)]
tok = AutoTokenizer.from_pretrained(MID); model = AutoModelForCausalLM.from_pretrained(MID, dtype=torch.float32).eval()

def ppl(cfg, n_win=16, L=1024, chunk=G):
    name, kb, vb, c = cfg
    text = '\n\n'.join(load_dataset('Salesforce/wikitext', 'wikitext-2-raw-v1', split='test')['text'])
    ids = tok(text, return_tensors='pt').input_ids[0]
    step = (len(ids) - L) // n_win
    X = torch.stack([ids[i * step:i * step + L] for i in range(n_win)])
    cache = DynamicCache(); q = KVQuantizer(kb, vb, c, c)
    nll = 0.0; cnt = 0; correct = 0
    with torch.no_grad():
        for s in range(0, L, chunk):
            x = X[:, s:s + chunk]
            out = model(x, past_key_values=cache, use_cache=True)
            cache = out.past_key_values
            if s + chunk < L:
                tgt = X[:, s + 1:s + chunk + 1]; lg = out.logits[:, :tgt.shape[1]]
            else:
                tgt = X[:, s + 1:]; lg = out.logits[:, :tgt.shape[1]]
            if s >= chunk:   # score only tokens that see a quantized context
                lp = torch.log_softmax(lg.float(), -1).gather(-1, tgt[..., None])[..., 0]
                nll -= lp.sum().item(); cnt += tgt.numel(); correct += (lg.argmax(-1) == tgt).sum().item()
            q(cache)
    return dict(ppl=math.exp(nll / cnt), next_token_acc=correct / cnt, tokens=cnt, windows=n_win, L=L,
                caught_frac=(q.caught / q.quantized if q.quantized else 0.0))

def extract(s):
    m = re.findall(r'\\boxed\{([^}]*)\}', s)
    t = m[-1] if m else (re.findall(r'-?[\d,]*\.?\d+', s) or [''])[-1]
    t = t.replace(',', '').replace('$', '').strip()
    try: return float(re.findall(r'-?\d*\.?\d+', t)[0])
    except Exception: return None

def gsm(cfg, n=64, bs=8, max_new=320, seed=0):
    name, kb, vb, c = cfg
    ds = load_dataset('openai/gsm8k', 'main', split='test')
    idx = random.Random(seed).sample(range(len(ds)), n)
    tok.padding_side = 'left'
    res = []; gen_tokens = 0; t0 = time.time(); caught = quant = 0
    for b0 in range(0, n, bs):
        batch = [ds[i] for i in idx[b0:b0 + bs]]
        prompts = [tok.apply_chat_template([{'role': 'user', 'content': ex['question'] + '\nPlease reason step by step, and put your final answer within \\boxed{}.'}], tokenize=False, add_generation_prompt=True) for ex in batch]
        enc = tok(prompts, return_tensors='pt', padding=True)
        ids, am = enc.input_ids, enc.attention_mask
        valid = am.bool()
        q = KVQuantizer(kb, vb, c, c)
        cache = DynamicCache(); done = torch.zeros(len(batch), dtype=torch.bool); outs = [[] for _ in batch]
        pos = (am.cumsum(-1) - 1).clamp(min=0)
        with torch.no_grad():
            out = model(ids, attention_mask=am, position_ids=pos, past_key_values=cache, use_cache=True)
            cache = out.past_key_values; q(cache, valid)
            for t in range(max_new):
                nt = out.logits[:, -1].argmax(-1)
                for r in range(len(batch)):
                    if not done[r]:
                        outs[r].append(int(nt[r])); gen_tokens += 1
                        if int(nt[r]) in (tok.eos_token_id, tok.convert_tokens_to_ids('<|im_end|>')): done[r] = True
                if done.all(): break
                am = torch.cat([am, torch.ones(len(batch), 1, dtype=am.dtype)], 1); valid = am.bool()
                pos = pos[:, -1:] + 1
                out = model(nt[:, None], attention_mask=am, position_ids=pos, past_key_values=cache, use_cache=True)
                cache = out.past_key_values; q(cache, valid)
        caught += q.caught; quant += q.quantized
        for ex, o in zip(batch, outs):
            pred = extract(tok.decode(o, skip_special_tokens=True)); gold = float(ex['answer'].split('####')[-1].replace(',', '').strip())
            res.append(dict(pred=pred, gold=gold, ok=(pred is not None and abs(pred - gold) < 1e-6)))
        print(f'  {name} {b0 + len(batch)}/{n} acc so far {sum(r["ok"] for r in res) / len(res):.3f} {time.time() - t0:.0f}s', flush=True)
    return dict(acc=sum(r['ok'] for r in res) / n, n=n, seed=seed, per_q=[r['ok'] for r in res], gen_tokens=gen_tokens, secs=time.time() - t0,
                caught_frac=(caught / quant if quant else 0.0), max_new=max_new)

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--part', default='ppl'); ap.add_argument('--n', type=int, default=64)
    ap.add_argument('--only', default=''); a = ap.parse_args()
    outp = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', f'RESULTS-T1-{a.part.upper()}' + os.environ.get('OUTSUF', '') + '.json')
    R = json.load(open(outp)) if os.path.exists(outp) else {}
    order = [c for n in a.only.split(',') for c in CONFIGS if c[0] == n] if a.only else CONFIGS
    for cfg in order:
        if cfg[0] in R: continue
        t = time.time()
        r = ppl(cfg) if a.part == 'ppl' else gsm(cfg, n=a.n)
        r.update(bits=bits_per_value(cfg[1], cfg[2], cfg[3]), kb=cfg[1], vb=cfg[2], catch=cfg[3], secs_total=time.time() - t)
        R[cfg[0]] = r; json.dump(R, open(outp, 'w'), indent=1); os.chmod(outp, 0o600)
        print(cfg[0], {k: v for k, v in r.items() if k != 'per_q'}, flush=True)
