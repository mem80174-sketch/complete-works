import bpy, sys, os, json
src='/workspace/legal/private-concepts/rev7-controller-real3d-2026-12-12/rev7_controller_blender.py'
sys.dont_write_bytecode=True
code=open(src).read().split('\nfor k in (["rear"')[0]
g={'__name__':'notmain','__file__':src}
exec(compile(code,src,'exec'),g)
sc=g['setup'](); cf,ch,xe,xr,mn,mx=g['build_all']()
print('OVERALL', tuple(round(v,3) for v in mn), tuple(round(v,3) for v in mx), 'depth', round(mx.y-mn.y,3), 'width', round(mx.x-mn.x,3), 'height', round(mx.z-mn.z,3))
for o in sorted(bpy.data.objects,key=lambda o:o.name):
  if o.type!='MESH': continue
  dg=bpy.context.evaluated_depsgraph_get(); oe=o.evaluated_get(dg)
  pts=[oe.matrix_world @ v.co for v in oe.data.vertices]
  if not pts: continue
  print('%-28s %5d x %8.2f %8.2f y %8.2f %8.2f z %8.2f %8.2f'%(o.name,len(pts),min(p.x for p in pts),max(p.x for p in pts),min(p.y for p in pts),max(p.y for p in pts),min(p.z for p in pts),max(p.z for p in pts)))
