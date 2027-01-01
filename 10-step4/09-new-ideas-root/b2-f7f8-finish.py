import sys, json, subprocess, re
sys.path.insert(0,'/workspace/legal/09-new-ideas/released-four-dec10')
from finish_packet import finish
B='/workspace/legal/09-new-ideas/'
T7=open(B+'packet-B2-anatomy-sensing/src/PPA-B2F7-spec.md').read().split('## TITLE\n')[1].split('\n')[0]
T8=open(B+'packet-B2-see-through-relay/src/PPA-B2F8-spec.md').read().split('## TITLE\n')[1].split('\n')[0]
out={}
out['F7']=finish(B+'packet-B2-anatomy-sensing','JX-PPA-B2F7 (proposed)','F7 anatomy',T7,'PPA-B2F7-specification.pdf','PPA-B2F7-drawings.pdf',16)
out['F8']=finish(B+'packet-B2-see-through-relay','JX-PPA-B2F8 (proposed)','F8 see-through relay',T8,'PPA-B2F8-specification.pdf','PPA-B2F8-drawings.pdf',12)
print(json.dumps(out,indent=1))
