import bpy as b,numpy as np,os
S=b.context.scene
O=[o for o in S.objects if o.type=='MESH' and o.users_collection[0]==S.collection];O.sort(key=lambda o:o.name!='Manto')
P=['gunmetal','silver','brass','wine','black','belt','void','ivory','apple']
V=[];F=[]
for j,o in enumerate(O):
 m=o.data;i=len(V)
 V.extend([(*v.co,j) for v in m.vertices])
 F.extend([(*[k+i for k in f.vertices],P.index(m.materials[f.material_index].name)) for f in m.loop_triangles])
with open('geo.bin','wb') as file:
 def put(x,t='f'):np.array(x,dtype=t).tofile(file)
 n=len(O[0].data.vertices)
 put([len(V),len(F),len(O),n,S.frame_end],'i');put(V);put(F,'i')
 for fr in range(1,S.frame_end+1):
  S.frame_set(fr)
  g=b.context.evaluated_depsgraph_get()
  p=np.empty(n*3,'f');O[0].evaluated_get(g).data.vertices.foreach_get('co',p)
  put(p);put([o.matrix_world for o in O]);put(S.camera.matrix_world.inverted());put([S.camera.data.ortho_scale])
import json
from mathutils import Vector
Q=[]
for fr in range(1,S.frame_end+1):
 S.frame_set(fr)
 def project(x):
  p=S.camera.matrix_world.inverted()@x
  return [round(800+1600*p.x/S.camera.data.ortho_scale,2),round(450-1600*p.y/S.camera.data.ortho_scale,2)]
 def point(name,z=0):return project(S.objects[name].matrix_world@Vector((0,0,z)))
 joints=[point('Pelve'),point('Tronco',.441),point('Elmo')]
 for sign in [' -1',' 1']:
  joints.extend([point('Braco'+sign),point('Cotovelo'+sign),point('Cotovelo'+sign,-.3),point('Coxa'+sign),point('Joelho'+sign),point('Pe'+sign)])
 Q.append(joints)
json.dump(Q,open('../estudo/pontos.json','w'),separators=(',',':'))
