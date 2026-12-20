import bpy as b,math,sys,random,os
from math import *
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
S=b.context.scene;S.render.engine='CYCLES';S.cycles.samples=5;S.cycles.max_bounces=1;S.cycles.use_denoising=False;S.render.resolution_x=960;S.render.resolution_y=540;S.render.resolution_percentage=100;S.render.film_transparent=True;S.render.image_settings.color_mode='RGBA';S.view_settings.look='AgX - Medium High Contrast'
S.world=b.data.worlds.new('sky');S.world.use_nodes=True;S.world.node_tree.nodes['Background'].inputs[0].default_value=(.37,.34,.52,1)
def mat(name,rgb,metal=0):
 m=b.data.materials.new(name);m.diffuse_color=(*rgb,1);m.use_nodes=True;T=m.node_tree;N=T.nodes;L=T.links.new;p=N['Principled BSDF'];p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=.36 if metal else .76
 tex=N.new('ShaderNodeTexNoise');tex.inputs['Scale'].default_value=22;tex.inputs['Detail'].default_value=5;co=N.new('ShaderNodeTexCoord');L(co.outputs['Object'],tex.inputs[0]);r=N.new('ShaderNodeValToRGB');a,d=r.color_ramp.elements;a.position=.34;d.position=.67;a.color=(*[x*.19 for x in rgb],1);d.color=(*rgb,1);L(tex.outputs[0],r.inputs[0]);L(r.outputs[0],p.inputs[0]);n=N.new('ShaderNodeBump');n.inputs['Strength'].default_value=.36;n.inputs['Distance'].default_value=.004;L(tex.outputs[0],n.inputs['Height']);L(n.outputs[0],p.inputs['Normal']);return m
steel=mat('gunmetal',(.24,.23,.26),.78);edge=mat('silver',(.6,.51,.4),.77);bronze=mat('brass',(.6,.32,.09),.8);red=mat('wine',(.47,.009,.017));dark=mat('black',(.013,.009,.016));hide=mat('belt',(.093,.035,.019));black=mat('void',(.0001,.0001,.0001));black.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=0
def obj(name,data,par,pos):
 o=b.data.objects.new(name,data);S.collection.objects.link(o);o.parent=par;o.location=pos;return o
def joint(par=None,pos=(0,0,0)):return obj('bone',None,par,pos)
def mesh(par,v,f,m,pos=(0,0,0),smooth=False):
 a=b.data.meshes.new(m.name);a.from_pydata(v,[],f);a.materials.append(m);o=obj(m.name,a,par,pos)
 for p in a.polygons:p.use_smooth=smooth
 return o
def loft(par,rows,m,pos=(0,0,0),n=24,custom=None,smooth=True):
 v=[];f=[]
 for j,(z,w,d) in enumerate(rows):
  for i in range(n):
   t=i*tau/n;x=w*sin(t);y=-d*cos(t);v.append(custom(j,t,x,y,z) if custom else (x,y,z))
   k=j*n+i;l=j*n+(i+1)%n
   if j:f.append((k-n,l-n,l,k))
 f.extend([tuple(reversed(range(n))),tuple(range(len(v)-n,len(v)))])
 return mesh(par,v,f,m,pos,smooth)
def ball(par,pos,w,d,h,m,n=12):
 return loft(par,[(h*sin(i*pi/8),w*cos(i*pi/8),d*cos(i*pi/8)) for i in range(-4,5)],m,pos,n)
def box(par,pos,w,d,h,m,r=0):
 o=mesh(par,[(x*w/2,y*d/2,z*h/2) for x in (-1,1) for y in (-1,1) for z in (-1,1)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,pos);o.rotation_euler[1]=r
 a=o.modifiers.new('edges','BEVEL');a.width=min(.004,d*.27);a.segments=2;return o
def band(par,z,w,d,h,m):return loft(par,[(z-h/2,w,d),(z+h/2,w,d)],m)
def line(par,A,B,r,m):
 a=Vector(A);v=Vector(B)-a;o=loft(par,[(0,r,r),(v.length,r,r)],m,a,8);o.rotation_euler=v.to_track_quat('Z','Y').to_euler();return o
root=joint();body=joint(root);head=joint(body,(0,0,.657))
loft(body,[(-.12,.16,.118),(.12,.151,.104),(.32,.19,.14),(.48,.224,.117),(.56,.11,.09)],dark)
for j in range(4):
 z=.045+j*.054;w=.155+j*.012;d=.121+j*.007
 loft(body,[(z,w,d),(z+.009,w+.006,d+.005),(z+.08,w+.013,d)],steel);band(body,z+.008,w+.006,d+.006,.006,edge)
loft(body,[(.219,.183,.148),(.31,.216,.17),(.411,.235,.159),(.51,.165,.115)],steel,custom=lambda j,t,x,y,z:(x,y-.021*max(0,cos(t))**12,z+.053*abs(sin(t)) if j==0 else z))
band(body,.052,.18,.146,.086,hide)
for z in [.017,.087]:band(body,z,.181,.147,.006,bronze)
box(body,(0,-.152,.052),.089,.018,.068,bronze);box(body,(0,-.166,.052),.067,.012,.045,hide)
for i in (-1,1):
 box(body,(i*.13,-.111,.035),.094,.062,.106,hide);box(body,(i*.13,-.146,.061),.096,.018,.044,hide);ball(body,(i*.13,-.157,.052),.009,.004,.009,bronze)
for k in range(4):
 z=.451+k*.017
 loft(body,[(z,.296-.026*k,.191-.014*k),(z+.043,.271-k*.025,.172-k*.014),(z+.079,.189,.134)],red,n=48,custom=lambda j,t,x,y,z:(x,y,z+.018*sin(3*t+k)+.012*sin(6*t+k)-.066*cos(t)))
# Helm under open cloth hood
loft(head,[(-.128,.087,.119),(-.07,.109,.135),(.074,.115,.139),(.13,.089,.108)],steel,n=32)
for z,w,h,m in [(.022,.118,.034,black),(.045,.12,.012,edge),(.001,.118,.007,edge),(-.112,.099,.009,edge)]:
 loft(head,[(z-h/2,w,.144 if z>-.1 else .128),(z+h/2,w,.144 if z>-.1 else .128)],m)
box(head,(0,-.146,-.019),.017,.013,.189,edge)
for s in [-1,1]:
 for j in range(3):
  for i in range(4):
   x=s*(.024+i*.016);z=-.027-j*.023+.003*i;y=-(.138+.08*z)*sqrt(1-(x/.108)**2)
   ball(head,(x,y-.004,z),.0048,.0055,.007,black,8)
 for i in range(3):ball(head,(s*(.027+i*.024),-.145+.006*(i+1)**2,.045),.004,.005,.005,bronze)
def hood(j,t,x,y,z):
 a=1+.044*sin(9*t+j*.4)+.026*cos(15*t)
 return x*a,y*a+.027+.028*max(0,-cos(t)),z-.021*cos(3*t)
# horseshoe cross sections, side to side over helmet
V=[];F=[]
for j,(y,w,h) in enumerate([(.196,.065,.065),(.162,.111,.154),(.079,.156,.199),(-.028,.159,.192),(-.124,.142,.162),(-.175,.123,.12)]):
 for i in range(41):
  t=(i/40-.5)*4.36;u=abs(t);k=len(V);a=1+.035*sin(9*t+j*.45)
  V.append((w*sin(t)*a*(1+.19*u**3/10),y+.069*(u/2.18)**2+.01*sin(4*t),h*cos(t)*a-.108*(u/2.18)**5-(.042*exp(-t*t*5) if j==5 else 0)))
  if i*j:F.append((k-42,k-41,k,k-1))
o=mesh(head,V,F,red,smooth=True);o.modifiers.new('rim','SOLIDIFY').thickness=.011
for i in range(205,245):line(head,V[i],V[i+1],.003,hide)
arms=[];legs=[];digits=[];wrists={}
for s in (-1,1):
 a=joint(body,(s*.234,0,.421));e=joint(a,(0,0,-.30));arms.append((s,a,e))
 ball(a,(0,0,-.135),.075,.076,.19,dark)
 for j in range(3):
  z=-.158+j*.064;w=.089+.01*j
  loft(a,[(z,w,.113),(z+.04,w+.005,.12),(z+.103,w*.86,.105),(z+.16,.03,.044)],steel)
  band(a,z,w+.003,.116,.012,edge)
  for i in (-1,0,1):ball(a,(i*.051,-.12+.019*abs(i),z+.025),.006,.006,.006,bronze)
 ball(e,(0,0,0),.079,.076,.083,steel)
 loft(e,[(-.24,.053,.054),(-.065,.075,.072),(-.032,.064,.066)],steel)
 for j in range(4):band(e,-.224+j*.045,.059+.005*j,.061+.005*j,.012,edge if j%2==0 else hide)
 wrist=joint(e,(0,0,-.245));wrists[s]=wrist;wrist.name='Punho '+str(s)
 ball(wrist,(0,0,-.042),.044,.053,.058,dark)
 ball(wrist,(s*.024,0,-.041),.025,.056,.051,steel)
 for m in range(5):
  pt=wrist
  for h in range(3):
   pt=joint(pt,((-.017*s if m==4 else .013*s),(-.047 if m==4 else (m-1.5)*.023),(-.013 if m==4 else -.077)) if h==0 else (0,0,-l))
   pt.name='Dedo %s.%s.%s'%(s,m,h);digits.append((pt,s,m,h))
   l=(.031,.026,.022)[h]*(.8 if m in [3,4] else 1)
   ball(pt,(0,0,-l*.5),.013,.012,l*.66,steel,7)
   band(pt,-l*.15,.0134,.0124,.003,edge)
 a=joint(root,(s*.098,0,0));e=joint(a,(0,0,-.44));foot=joint(e,(0,0,-.438));legs.append((s,a,e,foot))
 loft(a,[(-.46,.071,.072),(-.2,.09,.096),(.04,.092,.11)],dark)
 for i in range(4):band(a,-.233+i*.054,.101,.113,.048,steel)
 ball(e,(0,-.048,0),.086,.083,.101,steel)
 loft(e,[(-.425,.058,.07),(-.18,.082,.088),(-.061,.077,.09)],steel)
 for j in range(3):band(e,-.355+j*.115,.07+j*.007,.082+j*.006,.023,hide)
 ball(foot,(0,-.047,-.038),.073,.155,.069,hide)
 for j in range(4):ball(foot,(0,-.055-j*.037,-.038-j*.008),.074,.064,.069-j*.01,steel)
import numpy as np
from mathutils import Quaternion,Matrix
ivory=mat('ivory',(.92,.78,.57));fruit=mat('apple',(.8,.018,.014))
for s in [-1,1]:
 for j in range(15):
  t=j/14;y=-.19+.069*abs(t*2-1)**1.25
  box(body,(s*(t-.46)*.355,y+s*.007,.147+t*.314),.054,.021,.043,hide,s*.85)
  if j%3==0:ball(body,(s*(t-.46)*.355,y-.017,.147+t*.314),.005,.005,.005,bronze)
 box(body,(s*.135,-.14,-.121),.108,.037,.24,dark,-s*.19)
 for j in range(3):band(legs[(s+1)//2][1],-.238+.085*j,.102,.115,.008,edge)
# Pano frontal
def grid(w,h,fn,m):
 v=[fn(i/w,j/h) for j in range(h+1) for i in range(w+1)]
 f=[(k-w-2,k-w-1,k,k-1) for k in range(w+2,len(v)) if k%(w+1)]
 return mesh(body,v,f,m)
skirt=grid(16,12,lambda u,v:((u-.5)*(.146+.03*v),-.139-.052*v+.015*sin(19*u),-.01-.29*v+.045*v**5*sin(u*29)),red)
def fabric(u,v,t,wind):
 u=u*2-1
 return (u*(.271+.20*v)+v*(.07+.08*sin(6*v-3*t))+.023*v*sin(15*u+5*t),.116+.41*v+.038*sin(16*u+3*v-3*t)+v*.066*cos(10*u-4*t)+wind*v**1.25,.48-1.245*v+wind*.47*v*v+v**6*(.078*sin(4*u+4*t)+.094*sin(69*u)+.033*sin(48*u)))
cape=grid(48,32,lambda u,v:fabric(u,v,0,0),red);cape.data.materials.append(ivory)
for p in cape.data.polygons:
 i,j=p.index%48,p.index//48
 if (21<=i<27 and 3<=j<18) or (13<=i<35 and 7<=j<10):p.material_index=1
cape.shape_key_add(name='Base')
for w in [0,.61]:
 for n in range(12):
  shape=cape.shape_key_add(name='Vento %s %02d'%(w,n))
  for k,v in enumerate(shape.data):v.co=fabric(k%49/48,k//49/32,n*tau/12,w)
fold=cape.shape_key_add(name='Recolher')
for k,p in enumerate(fold.data):
 v=k//49/32;p.co.y+=.20*v**2;p.co.z+=.316*v**3
sword=joint()
box(sword,(0,0,.12),.305,.04,.036,bronze);band(sword,-.006,.023,.023,.233,hide)
for i in range(10):band(sword,-.106+.022*i,.024,.024,.005,bronze)
ball(sword,(0,0,-.145),.04,.037,.044,bronze)
loft(sword,[(.135,.047,.012),(.82,.032,.012),(1.02,.001,.001)],edge,n=4)
book=joint()
for s in [-1,1]:
 a=joint(book);a.rotation_euler[1]=-s*.35
 box(a,(s*.087,0,0),.174,.236,.041,ivory);box(a,(s*.087,0,-.026),.19,.25,.016,hide)
 for j in range(12):box(a,(s*.085,-.081+j*.015,.022),.129,.003,.003,hide)
 if s==1:box(a,(s*.09,0,-.037),.014,.122,.006,bronze);box(a,(s*.09,.024,-.037),.079,.014,.006,bronze)
apple=joint();ball(apple,(0,0,0),.054,.054,.052,fruit);line(apple,(0,0,.044),(.01,0,.066),.004,hide)
root.name='Pelve';body.name='Tronco';head.name='Elmo';cape.name='Manto';sword.name='Espada';book.name='Biblia';apple.name='Maca'
for s,a,e in arms:a.name='Braco '+str(s);e.name='Cotovelo '+str(s)
for s,a,e,f in legs:a.name='Coxa '+str(s);e.name='Joelho '+str(s);f.name='Pe '+str(s)
S.render.fps=24
S.render.resolution_x=1280;S.render.resolution_y=720
def light(loc,power,color):
 d=b.data.lights.new('Luz','SUN');d.energy=power;d.color=color;o=obj('Luz',d,None,loc);o.rotation_euler=(-Vector(loc)).to_track_quat('-Z','Y').to_euler()
light((-4,-4,5),5,(1,.79,.61));light((2,3,2),9,(1,.35,.10));light((3,-1,2),2,(.41,.57,1))
camera=obj('Camera',b.data.cameras.new('Camera'),None,(0,-5,1));S.camera=camera;camera.data.type='ORTHO'
def key(o,attr):o.keyframe_insert(data_path=attr,frame=frame)
def pose(o,pos,rot=(0,0,0)):
 o.location=pos;o.rotation_euler=rot;key(o,'location');key(o,'rotation_euler')
def ik(a,e,base,target,pole,l1,l2,par=Quaternion()):
 d=Vector(target)-Vector(base);length=min(d.length,l1+l2-.00001);d.normalize()
 p=Vector(pole);p=(p-d*p.dot(d)).normalized()
 c=(length**2+l1**2-l2**2)/(2*length);v=d*c+p*sqrt(max(0,l1*l1-c*c))
 q=Vector((0,0,-1)).rotation_difference(v);r=Vector((0,0,-1)).rotation_difference(d*length-v)
 for o,rot in [(a,par.inverted()@q),(e,q.inverted()@r)]:
  o.rotation_mode='QUATERNION'
  if rot.dot(o.rotation_quaternion)<0:rot.negate()
  o.rotation_quaternion=rot;key(o,'rotation_quaternion')
 return r
def blend(a,b,t):return Vector(a).lerp(Vector(b),t)
def ramp(x):
 x=max(0,min(1,x));return x*x*(3-2*x)
def pulse(a,b,c,d):return ramp((u-a)/(b-a))-ramp((u-c)/(d-c))
# O texto permanece editável para enquadramentos de detalhe em Cycles.
for sign in (-1,1):
 font=b.data.curves.new('Salmo 23','FONT');font.body='Ainda que eu ande pelo vale';font.size=.017;font.extrude=.00012;font.align_x='CENTER';font.align_y='CENTER';font.materials.append(bronze)
 text=obj('Gravura',font,sword,(0,sign*.0123,.485));text.rotation_euler=(pi/2,0,pi/2) if False else Matrix(((0,sign,0),(0,0,sign),(1,0,0))).to_euler()
# Impede que a barra atravesse o piso em coordenadas globais.
mod=cape.modifiers.new('Limite do piso','NODES')
tree=b.data.node_groups.new('Altura minima do pano','GeometryNodeTree');mod.node_group=tree
for d in ['INPUT','OUTPUT']:tree.interface.new_socket(name='Geometry',in_out=d,socket_type='NodeSocketGeometry')
new=tree.nodes.new;link=tree.links.new;entry=new('NodeGroupInput');out=new('NodeGroupOutput')
setp=new('GeometryNodeSetPosition');link(entry.outputs[0],setp.inputs[0]);link(setp.outputs[0],out.inputs[0])
posnode=new('GeometryNodeInputPosition');selfnode=new('GeometryNodeSelfObject');info=new('GeometryNodeObjectInfo');info.transform_space='ORIGINAL';link(selfnode.outputs[0],info.inputs['Object'])
to_world=new('ShaderNodeVectorRotate');to_world.rotation_type='EULER_XYZ';link(posnode.outputs[0],to_world.inputs['Vector']);link(info.outputs['Rotation'],to_world.inputs['Rotation'])
add=new('ShaderNodeVectorMath');add.operation='ADD';link(to_world.outputs[0],add.inputs[0]);link(info.outputs['Location'],add.inputs[1])
sep=new('ShaderNodeSeparateXYZ');link(add.outputs[0],sep.inputs[0]);sub=new('ShaderNodeMath');sub.operation='SUBTRACT';sub.inputs[0].default_value=.012;link(sep.outputs[2],sub.inputs[1])
mx=new('ShaderNodeMath');mx.operation='MAXIMUM';mx.inputs[1].default_value=0;link(sub.outputs[0],mx.inputs[0])
offset=new('ShaderNodeCombineXYZ');link(mx.outputs[0],offset.inputs[2])
inv=new('ShaderNodeVectorRotate');inv.rotation_type='EULER_XYZ';inv.invert=True;link(offset.outputs[0],inv.inputs['Vector']);link(info.outputs['Rotation'],inv.inputs['Rotation']);link(inv.outputs[0],setp.inputs['Offset'])
shots=[('Giro',144),('Passo',96),('Corrida',72),('Esquiva',72),('Maca',96),('Oferta',72),('Oracao',84),('Leitura',84),('Escuta',72),('Salto',72),('Corte',96),('Guarda',72)]
shots.extend([('Sinal',60),('Recuo',60),('Respirar',72),('Medo',84)])
frame=0
for ix,(label,count) in enumerate(shots):
 S.timeline_markers.new(label,frame=frame+1)
 for k in range(count):
  frame+=1;t=k/24;u=k/(count-1);breathe=sin(t*3.2);z=.965+.004*breathe;x=0;lean=.024;twist=0;look=0;tilt=.035+.015*breathe;wind=.06;side=0;ang=.48;scale=2.24;aim=.89
  feet={s:(s*.137,-s*.055,.109) for s in [-1,1]};hands={s:(s*.315,-.105+.01*breathe,z-.159) for s in feet};roll={s:0 for s in feet};ap=bo=sw=(0,0,-9);blade=0
  if ix==0:ang=t*tau/6
  if ix in (1,2):
   run=ix==2;ph=t*(1.333333333 if run else 1);stride=.395 if run else .304;ang=-1.17 if run else -.88;lean=.32 if run else .09;wind=.73 if run else .44
   z=(.88 if run else .93)-(.058 if run else .024)*cos(4*pi*(ph-.095));twist=.142*cos(ph*tau);x=.026*sin(ph*tau)
   for s in feet:
    v=(ph+(.5 if s<0 else 0))%1;contact=.37 if run else .57;r=max(0,(v-contact)/(1-contact));dy=stride*((2*v/contact-1) if v<contact else cos(r*pi))
    lift=sin(pi*r)**1.4*(.32 if run else .135)*(1.38-.83*r)
    feet[s]=(s*.105,dy,.11+lift);roll[s]=-.72*sin(r*pi) if run else -.38*sin(r*pi)
    h=cos(v*tau);hands[s]=(s*.32,(-.245 if run else -.108)+(.37 if run else .284)*h,z+(.125 if run else -.095)-(.197 if run else .063)*h)
  if ix==3:
   a=pulse(.11,.36,.57,.93);x=.30*a;z-=.237*a;side=.36*a;lean=.19*a;ang=-.3;look=-.79*pulse(0,.17,.57,1);wind=.33*a
   feet[1]=(.14+.34*pulse(.02,.29,.79,1),0,.11+.078*(pulse(.04,.13,.13,.26)+pulse(.8,.9,.9,1)))
   hands[-1]=(-.32+x,-.13-.22*a,z-.15+.55*a);hands[1]=(.32+x+.24*a,-.11,z-.15+.19*a)
  if ix in (4,5):
   a=ramp((u-.07)/.39) if ix==4 else 1;g=ramp((u-.51)/.33) if ix==4 else 1;offer=ramp((u-.11)/.51) if ix==5 else 0
   ang=-1.05 if ix==4 else -.32;z=.96-.438*a;lean=.065+.978*a-.835*g-.07*offer;tilt=.4-.17*g-.26*offer;wind=.14;aim=.90-.22*a;scale=2.2 if ix==4 else 1.58
   feet[1]=(.19,-.05-.374*ramp(u/.28) if ix==4 else -.424,.11+(.105*sin(pi*min(1,u/.28)) if ix==4 else 0));feet[-1]=(-.126,.05+.394*a,.11+.096*a);roll[-1]=-1.03*a
   ap=(-.221,-.525+.22*g-.259*offer,.055+.683*g+.052*offer)
   hands[-1]=blend((-.33,-.08,.794),Vector(ap)+Vector((0,.048,.052-.128*g)),ramp((u-.09)/.394) if ix==4 else 1);hands[1]=(.315,-.115-.25*a,z-.156+.221*a)
  if ix in (6,7,8):
   scale=1.39;aim=1.32;ang=.59 if ix==6 else (.6 if ix==8 else -.31)
   if ix==6:
    a=ramp(u/.37);tilt=.55*ramp((u-.25)/.39);lean=.162*a
    for s in feet:hands[s]=blend(hands[s],(s*.049,-.408,1.409+.01*breathe),a)
   if ix==7:
    tilt=.38+.05*sin(3*t);look=.114*sin(4*t);bo=(0,-.399,1.206+.016*breathe)
    for s in feet:hands[s]=(s*.153,-.375,1.21+.016*breathe)
   if ix==8:
    look=-.93*pulse(.145,.31,.69,.96);twist=-.5*pulse(.25,.5,.73,1);tilt=.193-.248*pulse(.11,.26,.78,1);wind=.32
  if ix==9:
   ang=1.1;scale=2.94;aim=1.19;air=max(0,min(1,(u-.29)/.27));h=4*air*(1-air);c=pulse(.05,.205,.205,.31)+pulse(.51,.597,.62,.935)
   z=.955-.321*c+.643*h;lean=.55*c+.25*h;wind=.95*h+.28*c
   for s in feet:
    feet[s]=(s*.153,-s*(.113+.261*h),.11+.846*h);hands[s]=(s*.36,.29*c-.501*h,z-.148+.66*h+.173*c)
  if ix in (10,11):
   ang=-1.26 if ix==10 else -.52;scale=3.08;aim=1.285
   pull=pulse(.09,.39,.405,.52) if ix==10 else 0;cut=pulse(.41,.526,.65,.94) if ix==10 else 0;guard=pulse(.12,.39,.62,.9) if ix==11 else 0
   z=.864-.138*cut-.072*guard;lean=.12+.31*cut;twist=.06+.16*guard;wind=.28+.68*cut
   feet[1]=(.172,-.29-.147*cut,.11);feet[-1]=(-.17,.265,.11)
   sw=(0,-.424-.269*cut-.083*guard,1.16+.527*pull-.387*cut+.274*guard);blade=1.01-2.15*pull+1.038*cut-.82*guard
   for s in feet:hands[s]=Vector(sw)+Vector((s*.044,-s*.059*sin(blade),s*.059*cos(blade)))
  if ix==12:
   a12=a=pulse(.03,.42,.68,.99);hands[-1]=blend(hands[-1],(-.29,-.504,1.50),a);look=-.22*a;ang=-.35;scale=1.58;aim=1.22
  if ix==13:
   a=pulse(.03,.36,.63,1);lean=-.17*a;z-=.155*a;twist=.23*a;tilt=-.15*a;wind=.28
   for s in feet:
    feet[s]=(s*.129,.35*a if s==1 else -.16,.11+(.115*sin(pi*a) if s==1 else 0));hands[s]=blend(hands[s],(s*.235,-.35,1.23),a)
  if ix==14:ang=-.72;lean=.03+.058*sin(pi*u);tilt=.27*sin(pi*u);scale=1.32;aim=1.29
  if ix==15:
   a=pulse(.01,.26,.46,.96);tilt=.26*a-.11*ramp((u-.64)/.32);side=-.06*a;ang=.31;scale=1.49;aim=1.27
   hands[-1]=blend(hands[-1],(-.061+.006*sin(k*2),-.283,1.324+.008*cos(k)),a)
  travel=0
  if ix in (1,2):
   travel=-2*stride*ph/contact
   for s in feet:
    xx,yy,zz=feet[s];feet[s]=(xx,yy,zz)
    z=min(z,zz+sqrt(max(.01,.877**2-(xx-x-s*.098)**2-yy**2)))
   for s in feet:hands[s]=(hands[s][0],hands[s][1],min(hands[s][2],z+.29))
  for s in feet:
   feet[s]=Vector(feet[s])+Vector((0,travel,0));hands[s]=Vector(hands[s])+Vector((0,travel,0))
  pose(root,(x,travel,z));pose(body,(0,0,0),(lean,side,twist));pose(head,(0,0,.657),(tilt,0,look));pose(apple,ap);pose(book,bo,(.61,0,0));pose(sword,sw,(blade,0,0))
  R=body.rotation_euler.to_quaternion()
  for s,a,e in arms:
   q=ik(a,e,root.location+R@a.location,hands[s],(s*.73,.91,-.91),.30,.30,R)
   w=wrists[s];w.rotation_mode='QUATERNION';rot=Quaternion()
   if ix in (10,11):rot=q.inverted()@Quaternion((1,0,0),blade-pi/2)
   if ix==12 and s==-1:rot=q.inverted()@q.slerp(Quaternion((1,0,0),-pi)@Quaternion((0,0,1),pi/2),a12)
   if rot.dot(w.rotation_quaternion)<0:rot.negate()
   w.rotation_quaternion=rot;key(w,'rotation_quaternion')
  for o,s,m,h in digits:
   curl=.32+.05*sin(4*t-.4*m)
   if ix in (2,9,10,11):curl=.95
   if ix in (4,5) and s<0:curl=(.16+.57*ramp((u-.414)/.13)-.37*g) if ix==4 else .36-.27*offer
   if ix==6:curl=.66*ramp(u/.37)
   if ix==7:curl=.39
   if ix==12 and s<0:curl=.34*(1-a12)
   if ix==15:curl+=.56*ramp((u-.53)/.31)
   o.rotation_euler=((.08*(m-1.5)*(1-curl) if m!=4 else -.56) if h==0 else 0,s*((.44,1.41,.94)[h]*curl if m!=4 else (-.71,.86,.84)[h]),0)
   key(o,'rotation_euler')
  for s,a,e,f in legs:
   q=ik(a,e,root.location+a.location,feet[s],(.12*s,-1,0),.44,.438);f.rotation_mode='QUATERNION';f.rotation_quaternion=q.inverted()@Quaternion((1,0,0),roll[s]);key(f,'rotation_quaternion')
  fold.value=ramp((.88-z)/.295)*max(0,1-lean*1.33);key(fold,'value')
  wave=(frame/48*12)%12
  for j,shape in enumerate(cape.data.shape_keys.key_blocks[1:25]):
   shape.value=max(0,1-abs((j-wave+6)%12-6))*(wind if j>=12 else 1-wind);key(shape,'value')
  pos=Vector((5*sin(ang),-5*cos(ang)+travel,aim+.42));pose(camera,pos,(Vector((0,travel,aim))-pos).to_track_quat('-Z','Y').to_euler());camera.data.ortho_scale=scale*16/9;key(camera.data,'ortho_scale')
S.frame_end=frame;S.frame_set(1)
# Cenário modular para blocagem.
setcol=b.data.collections.new('Mina | maquete');S.collection.children.link(setcol)
def beam(p,w,d,h,m,rot=0):
 o=box(None,p,w,d,h,m,rot);S.collection.objects.unlink(o);setcol.objects.link(o)
beam((0,-4,-.072),5,16,.15,dark);setcol.objects[-1].name="Piso da galeria"
for y in range(3,-13,-2):
 for s in [-1,1]:
  beam((1.85*s,y,1.49),.235,.255,3,hide)
  beam((1.54*s,y,2.58),.18,.22,1.084,hide,-s*.77)
  for z in [.27,2.32]:beam((1.85*s,y,z),.26,.274,.12,steel)
 beam((0,y,3.04),4.1,.30,.26,hide)
for s in [-1,1]:beam((2.22*s,-4,1.53),.25,16,3.45,dark)
setcol.hide_render=True;setcol.hide_viewport=True
S.render.film_transparent=False;S.cycles.samples=24;S.cycles.use_denoising=True
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Elizeu_v3.blend'),compress=True)
