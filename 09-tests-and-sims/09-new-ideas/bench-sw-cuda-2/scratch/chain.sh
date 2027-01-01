cd /workspace/legal/09-new-ideas/bench-sw-cuda-
export HF_HUB_OFFLINE=1 HF_HOME=/workspace/kvbench-hf
/workspace/kvbench-venv/bin/python step4/bench2_recall.py > logs/t2_recall.log 2>&1
/workspace/kvbench-venv/bin/python step4/bench1_quant.py --part gsm --n 64 --only KV2,KV2+catch1%,KV3,KV3+catch1%,K4V2,KV4,KV2+catch4%,K4V2+catch1%,K3V2+catch1% > logs/t1_gsm_rest.log 2>&1
echo CHAIN-DONE >> logs/t1_gsm_rest.log
