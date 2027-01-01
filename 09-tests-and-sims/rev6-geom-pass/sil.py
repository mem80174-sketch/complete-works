import bpy, sys, os, json
import numpy as np
src='/workspace/legal/private-concepts/rev7-controller-real3d-2026-12-12/rev7_controller_blender.py'
sys.dont_write_bytecode=True
code=open(src).read().split('\nfor k in (["rear"')[0]
g={'__name__':'notmain','__file__':src}
exec(compile(code,src,'exec'),g)
sc=g['setup'](); cf,ch,xe,xr,mn,mx=g['build_all']()
dg=bpy.context.evaluated_depsgraph_get()
groups={}
for o in bpy.data.objects:
  if o.type!='MESH' or o.name in ('bore_cutter','sweep'): continue
  oe=o.evaluated_get(dg)
  pts=[tuple(oe.matrix_world @ v.co) for v in oe.data.vertices]
  base=o.name[:-2] if o.name.endswith('_L') else o.name
  side='L' if o.name.endswith('_L') else 'R'
  groups.setdefault((base,side),[]).extend(pts)
def hull(P):
  pts=sorted(set(map(tuple,np.round(np.array(P),3))))
  def cr(o,a,b): return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
  lo=[]
  for p in pts:
    while len(lo)>=2 and cr(lo[-2],lo[-1],p)<=0: lo.pop()
    lo.append(p)
  up=[]
  for p in reversed(pts):
    while len(up)>=2 and cr(up[-2],up[-1],p)<=0: up.pop()
    up.append(p)
  return [list(p) for p in lo[:-1]+up[:-1]]
out={}
for (b,s),P in groups.items():
  P=np.array(P)
  out['%s|%s'%(b,s)]=dict(front=hull(P[:,[0,2]]), side=hull(P[:,[1,2]]), top=hull(P[:,[0,1]]))
json.dump(dict(mn=list(mn),mx=list(mx),parts=out),open('rev7_silhouettes.json','w'))
print('ok',len(out))
