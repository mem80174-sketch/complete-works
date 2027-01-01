import sys,json,hashlib;sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4');import guard_t4448u, loader_t4448u as L
a=L.audit()
W='/workspace/legal/WORDS-MASTER.txt'; b=open(W,'rb').read()
a['words_sha_now']=hashlib.sha256(b).hexdigest(); a['words_size_now']=len(b); a['prefix1062359']=hashlib.sha256(b[:1062359]).hexdigest()[:16]
c=json.load(open('/workspace/legal/09-new-ideas/full-run-/step4/combine-/COMBINE-.json')); a['combine__msgs']=c['msgs']; a['combine__last']=c['last_msgs'][-1]
a['note']='read-only audit of the words log at loop time ( pass); not appended, edited or chmodded; suffixed ids, repeated-id headers and the ===== tNNNNu ===== form are loaded'
json.dump(a,open('/workspace/legal/09-new-ideas/full-run-/scratch/WORDS-LOAD-AUDIT-.json','w'),indent=1,default=str)
print({k:a[k] for k in ('entries_loaded','last_ids','combine__msgs','combine__last','words_size_now','prefix1062359')})
