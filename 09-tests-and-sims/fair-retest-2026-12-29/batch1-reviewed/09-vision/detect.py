import cv2, numpy as np, onnxruntime as ort, glob, os, sys, time
cv2.setNumThreads(1)
D=os.path.dirname(os.path.abspath(__file__)); data=os.path.join(D,'..','data')
so=ort.SessionOptions(); so.intra_op_num_threads=2; so.inter_op_num_threads=1
sess=ort.InferenceSession(os.path.join(data,'yolox_s.onnx'),so,providers=['CPUExecutionProvider'])
inp=sess.get_inputs()[0].name
grids=[];strides=[]
for s in (8,16,32):
    n=640//s; xv,yv=np.meshgrid(np.arange(n),np.arange(n))
    g=np.stack((xv,yv),2).reshape(-1,2); grids.append(g); strides.append(np.full((n*n,1),s))
grids=np.concatenate(grids); strides=np.concatenate(strides)
def det(img):
    r=min(640/img.shape[0],640/img.shape[1])
    im=cv2.resize(img,(int(img.shape[1]*r),int(img.shape[0]*r)),interpolation=cv2.INTER_LINEAR)
    pad=np.full((640,640,3),114,np.uint8); pad[:im.shape[0],:im.shape[1]]=im
    x=pad.transpose(2,0,1)[None].astype(np.float32)
    o=sess.run(None,{inp:x})[0][0]
    sc=o[:,4]*o[:,5]
    m=sc>0.3
    xy=(o[m,:2]+grids[m])*strides[m]; wh=np.exp(o[m,2:4])*strides[m]
    b=np.concatenate([xy-wh/2,wh],1)/r; sc=sc[m]
    keep=cv2.dnn.NMSBoxes(b.tolist(),sc.tolist(),0.3,0.45)
    keep=np.array(keep).reshape(-1)
    return np.concatenate([b[keep],sc[keep,None]],1) if len(keep) else np.zeros((0,5))
os.makedirs(os.path.join(D,'cache'),exist_ok=True)
for sq in sys.argv[1:]:
    root=os.path.join(data,'mot','MOT17','train',sq)
    out=os.path.join(D,'cache',sq+'.npz')
    if os.path.exists(out): continue
    fs=sorted(glob.glob(root+'/img1/*.jpg'))
    dets=[]; small=[]
    t=time.time()
    for f in fs:
        img=cv2.imread(f)
        dets.append(det(img))
        small.append(cv2.resize(cv2.cvtColor(img,cv2.COLOR_BGR2GRAY),(320,180),interpolation=cv2.INTER_AREA))
    small=np.array(small)
    np.savez_compressed(out,small=small,dets=np.array(dets,dtype=object))
    print(sq,len(fs),time.time()-t,flush=True)
