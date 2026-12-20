import bpy as b,json
from mathutils import Vector
s=b.context.scene;out=[]
for i in range(865,961):
 s.frame_set(i)
 points=[]
 for z in [.151,1.012]:
  v=s.camera.matrix_world.inverted()@s.objects['Espada'].matrix_world@Vector((0,0,z))
  points.append([v.x/s.camera.data.ortho_scale*16/9,-v.y/s.camera.data.ortho_scale*16/9])
 out.append(points)
json.dump(out,open('cache/lamina.json','w'))
