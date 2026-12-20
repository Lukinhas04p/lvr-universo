import bpy as b,json,numpy as np
s=b.context.scene
floor=b.data.objects['Piso da galeria'];level=floor.location.z+max(v.co.z for v in floor.data.vertices);res={};pano=b.data.objects['Manto']
for nome,primeiro,ultimo,periodo,apoio in [('passo',145,240,24,.57),('corrida',241,312,18,.37)]:
 grupos={};minimos=[];piso=[]
 for i in range(primeiro,ultimo+1):
  s.frame_set(i);graph=b.context.evaluated_depsgraph_get()
  cap=pano.evaluated_get(graph)
  co=np.empty(len(cap.data.vertices)*3,'f');cap.data.vertices.foreach_get('co',co)
  M=np.array(cap.matrix_world)
  minimos.append(float(min(co.reshape(-1,3)@M[2,:3]+M[2,3])))
  for lado in [-1,1]:
   ph=(i-primeiro)/periodo+(.5 if lado<0 else 0)
   if ph%1>=apoio:continue
   pe=s.objects['Pe '+str(lado)]
   grupos.setdefault((lado,int(ph)),[]).append(np.array(pe.matrix_world.translation))
   piso.append(min((o.matrix_world@v.co).z-level for o in pe.children for v in o.data.vertices))
 res[nome]={'apoios_amostrados':len(piso),'desvio_maximo_horizontal_mm':round(1000*max(np.linalg.norm(np.ptp(np.array(g)[:,:2],axis=0)) for g in grupos.values()),3),'altura_minima_barra_mm':round(1000*min(minimos),3),'folga_sola_mm':[round(1000*min(piso),3),round(1000*max(piso),3)]}
print(res)
json.dump(res,open('../estudo/apoios.json','w'),indent=2)
