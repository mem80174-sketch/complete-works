cd /workspace/legal/09-new-ideas/bench-sw-cuda-
while ! grep -q "^KV3+catch1% {" logs/t1_gsm_rest.log; do sleep 3; done
kill 669120
