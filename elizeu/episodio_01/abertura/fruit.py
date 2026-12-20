import bpy as b,math,sys,random,os
from math import *
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
S=b.context.scene;S.render.engine='CYCLES';S.cycles.samples=5;S.cycles.max_bounces=1;S.cycles.use_denoising=False;S.render.resolution_x=960;S.render.resolution_y=540;S.render.resolution_percentage=100;S.render.film_transparent=True;S.render.image_settings.color_mode='RGBA';S.view_settings.look='AgX - Medium High Contrast'
S.world=b.data.worlds.new('sky');S.world.use_nodes=True;S.world.node_tree.nodes['Background'].inputs[0].default_value=(.21,.11,.18,1)
def mat(name,rgb,metal=0):
 m=b.data.materials.new(name);m.use_nodes=True;T=m.node_tree;N=T.nodes;L=T.links.new;p=N['Principled BSDF'];p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=.36 if metal else .76
 tex=N.new('ShaderNodeTexNoise');tex.inputs['Scale'].default_value=22;tex.inputs['Detail'].default_value=5;co=N.new('ShaderNodeTexCoord');L(co.outputs['Object'],tex.inputs[0]);r=N.new('ShaderNodeValToRGB');a,d=r.color_ramp.elements;a.position=.34;d.position=.67;a.color=(*[x*.19 for x in rgb],1);d.color=(*rgb,1);L(tex.outputs[0],r.inputs[0]);L(r.outputs[0],p.inputs[0]);n=N.new('ShaderNodeBump');n.inputs['Strength'].default_value=.36;n.inputs['Distance'].default_value=.004;L(tex.outputs[0],n.inputs['Height']);L(n.outputs[0],p.inputs['Normal']);return m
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
def sun(p,power,color):
 a=b.data.lights.new('light','SUN');a.energy=power;a.color=color;a.angle=.045;o=obj('light',a,None,p);o.rotation_euler=(-Vector(p)).to_track_quat('-Z','Y').to_euler()
sun((-3,2,2),12,(1,.44,.13));sun((-3,-3,4),4,(1,.69,.41));sun((3,-1,2),2,(.44,.56,1))
cam=obj('lens',b.data.cameras.new('lens'),None,(0,-4,1));S.camera=cam;cam.data.lens=48
S.render.resolution_x=S.render.resolution_y=280;S.cycles.samples=28
cam.data.type='ORTHO';cam.data.ortho_scale=2.85;cam.location=(0,-8,1.45);cam.rotation_euler=(-cam.location).to_track_quat('-Z','Y').to_euler()
f=joint();skin=mat('apple',(.61,.003,.003));p=skin.node_tree.nodes['Principled BSDF'];p.inputs['Roughness'].default_value=.29
def shape(i,t,x,y,z):
 q=1+.028*cos(5*t)*abs(z)
 return (x*q,y*q,z-.27*exp(-12*(x*x+y*y))*z)
loft(f,[(.92*sin(a*pi/48),cos(a*pi/48)*(1+.14*sin(a*pi/48)),cos(a*pi/48)*(1+.14*sin(a*pi/48))) for a in range(-24,25)],skin,n=64,custom=shape)
line(f,(0,0,.6),(-.12,0,1.17),.043,mat("stem",(.12,.038,.008)))
for i in range(48):
 t=i/24
 f.rotation_euler=(.14*sin(6*t),.12+6.15*max(0,1-t/1.78)**1.67+.19*sin(17*t)*exp(-3*abs(1.78-t)),.25)
 S.render.filepath=os.path.abspath('fruit/%03d.png'%i);b.ops.render.render(write_still=True)
