import os, numpy as np, torch
os.environ['HF_HOME']='/workspace/kvbench-hf'; os.environ['HF_HUB_OFFLINE']='1'; os.environ['HF_DATASETS_OFFLINE']='1'
torch.set_num_threads(4)
from transformers import AutoModelForCausalLM, AutoTokenizer
from datasets import load_dataset
m='Qwen/Qwen2.5-0.5B-Instruct'
tok=AutoTokenizer.from_pretrained(m); model=AutoModelForCausalLM.from_pretrained(m,dtype=torch.float32).eval()
ds=load_dataset('Salesforce/wikitext','wikitext-2-raw-v1',split='test')
text=''.join(ds['text'][:200])
ids=tok(text,return_tensors='pt').input_ids[:,:256]
cap={}; hooks=[]
for L in (0,11,23):
    lay=model.model.layers[L]
    for nm,mod in (('q_proj',lay.self_attn.q_proj),('down_proj',lay.mlp.down_proj)):
        def h(mod,inp,out,key=f'L{L}_{nm}'):
            cap[key]=(inp[0][0].detach().numpy().copy(), mod.weight.detach().numpy()[:64].copy())
        hooks.append(mod.register_forward_hook(h))
with torch.no_grad(): model(ids)
out={}
for k,(x,w) in cap.items():
    out[k+'_x']=x[16:80]; out[k+'_w']=w
np.savez_compressed(os.path.join(os.path.dirname(os.path.abspath(__file__)),'qwen_data.npz'),**out)
print({k:v.shape for k,v in out.items()})
