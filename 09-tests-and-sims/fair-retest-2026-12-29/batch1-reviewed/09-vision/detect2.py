import cv2, numpy as np, onnxruntime as ort, glob, os, sys, subprocess
cv2.setNumThreads(1)
D=os.path.dirname(os.path.abspath(__file__)); os.chdir(D)
so=ort.SessionOptions(); so.intra_op_num_threads=2; so.inter_op_num_threads=1
sess=ort.InferenceSession('../data/yolox_s.onnx',so,providers=['CPUExecutionProvider']); inp=sess.get_inputs()[0].name
g=[];s=[]
for st in (8,16,32):
    n=640//st; xv,yv=np.meshgrid(np.arange(n),np.arange(n)); g.append(np.stack((xv,yv),2).reshape(-1,2)); s.append(np.full((n*n,1),st))
g=np.concatenate(g); s=np.concatenate(s)
def det(img):
    r=min(640/img.shape[0],640/img.shape[1]); im=cv2.resize(img,(int(img.shape[1]*r),int(img.shape[0]*r)))
    pad=np.full((640,640,3),114,np.uint8); pad[:im.shape[0],:im.shape[1]]=im
    o=sess.run(None,{inp:pad.transpose(2,0,1)[None].astype(np.float32)})[0][0]
    cl=o[:,5:].argmax(1); sc=o[:,4]*o[np.arange(len(o)),5+cl]; m=sc>0.4
    xy=(o[m,:2]+g[m])*s[m]; wh=np.exp(o[m,2:4])*s[m]; b=np.concatenate([xy-wh/2,wh],1)/r; sc=sc[m]
    k=np.array(cv2.dnn.NMSBoxes(b.tolist(),sc.tolist(),0.4,0.45)).reshape(-1)
    return np.concatenate([b[k],sc[k,None]],1) if len(k) else np.zeros((0,5))
os.makedirs('cache2',exist_ok=True)
clips=sorted(glob.glob('/workspace/x-*.mp4'))+['/workspace/aorus-z990.mp4','/workspace/extropic.mp4','/workspace/logicnlab-led.mp4']+sorted(glob.glob('/workspace/xvid/*.mp4'))
for c in clips:
    out='cache2/'+os.path.basename(c)[:-4]+'.npz'
    if os.path.exists(out): continue
    raw=subprocess.run(['ffmpeg','-v','error','-t','40','-i',c,'-vf','fps=10,scale=640:360','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
    fr=np.frombuffer(raw,np.uint8).reshape(-1,360,640,3)
    if len(fr)<100: continue
    dets=[det(f) for f in fr]
    small=np.array([cv2.resize(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),(320,180),interpolation=cv2.INTER_AREA) for f in fr])
    np.savez_compressed(out,small=small,dets=np.array(dets,dtype=object))
    print(c,len(fr),np.mean([len(d) for d in dets]),flush=True)
