import bpy, sys, os, runpy
src='/workspace/legal/private-concepts/rev7-controller-real3d-2026-12-12/rev7_controller_blender.py'
sys.dont_write_bytecode=True
os.chdir('/workspace/rev6-geom-pass')
g={'__name__':'notmain','__file__':src}
exec(compile(open(src).read(),src,'exec'),g)
sc=g['setup'](); cf,ch,xe,xr,mn,mx=g['build_all']()
print('OVERALL', tuple(mn), tuple(mx), 'depth', mx.y-mn.y)
for o in bpy.data.objects:
  if o.type!='MESH': continue
  pts=[o.matrix_world @ v.co for v in o.data.vertices]
  if not pts: continue
  print('%-28s %5d x %8.2f %8.2f y %8.2f %8.2f z %8.2f %8.2f'%(o.name,len(pts),min(p.x for p in pts),max(p.x for p in pts),min(p.y for p in pts),max(p.y for p in pts),min(p.z for p in pts),max(p.z for p in pts)))
