from timeline import *
import cv2 as cv,numpy as np,glob,math,sys,os
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
cv.setNumThreads(1)
W,H=1280,720
imgs={int(os.path.basename(p)[:2]):cv.imread(p) for p in sorted(glob.glob('prod/quadros/*jpg'))}
for i,f in enumerate(['Mapas','Chegada','Retorno','Combate']):
 a=cv.imread('prod/arte/'+f+'.webp');h,w=a.shape[:2];w=w//2 if i else w;h//=2
 for j in range(4 if i else 2):
  y=(j//2 if i else j)*h;x=(j%2 if i else 0)*w
  imgs[(63+4*(i-1) if i else 61)+j]=a[y+7:y+h-7,x+7:x+w-7]
def frame(n,y,z,x=.5):
 a=imgs[n];h,w=a.shape[:2];s=max(W/w,H/h)*z;cx=np.clip(w*x,W/2/s,w-W/2/s);cy=np.clip(h*y,H/2/s,h-H/2/s)
 return cv.warpAffine(a,np.float32([[s,0,W/2-s*cx],[0,s,H/2-s*cy]]),(W,H),borderMode=cv.BORDER_REPLICATE)
@lru_cache(None)
def title(v,size,style):
 font=ImageFont.truetype('/usr/share/fonts/truetype/artifacts/'+['montserrat/Montserrat_700Bold','playfair-display/PlayfairDisplay_700Bold','montserrat/Montserrat_400Regular'][style]+'.ttf',size)
 w=round(font.getlength(v))+22
 a=Image.new('L',(w,size*2));ImageDraw.Draw(a).text((w/2,size),v,255,font=font,anchor='mm')
 return np.asarray(a)
def txt(v,size,y,style=0,col=(245,246,255),alpha=1,x=640):
 mask=title(v,size,style);h,w=mask.shape
 if w>W-64:return txt(v,size-1,y,style,col,alpha,x)
 r=im[y-h//2:y+h//2,x-w//2:x-w//2+w];m=mask[:,:,None]*(alpha/255)
 r[:]=r*(1-m)+m*col
gold=(121,193,249)
rng=np.random.default_rng(23);pts=rng.uniform(size=(140,5))
def debris(t,fire=False):
 for a,b,c,d,e in pts[:52]:
  age=t-.9*b
  if age<0:continue
  z=2.8+5*c-age*1.6
  if z<.55:continue
  vx=(a-.5)*8;vy=-2.8+age*age*2.5-1.4*e
  if fire:vx=(a-.5)*age*12;vy=age*(d-.58)*8+age*age*2
  sc=840/z;cx=640+vx*sc;cy=360+vy*sc
  if not(-200<cy<910 and -210<cx<1490):continue
  r=(.04+.15*d)*(.45 if fire else 1);q=age*5+e*15
  vert=np.array([[r*math.cos(q+k*1.57),r*math.sin(q+k*1.57)*.7,r*math.sin(q*2+k)] for k in range(4)]+[[0,0,-r]])
  pp=np.int32((vert[:,:2]+[vx,vy])*840/(vert[:,2:]+z)+[640,360])
  for j in range(4):
   v=int(25+40*e+20*math.sin(q+j*1.57));cv.fillConvexPoly(im,pp[[j,(j+1)%4,4]],(50+v,150+v,255) if fire else (v+4,v,v+7),cv.LINE_AA)
def shot(t):
 global im
 i=max(i for i,p in enumerate(cuts[:-1]) if p[0]<=t)
 a,n,y,Y,z,Z=cuts[i];end=cuts[i+1][0];u=(t-a)/(end-a);p=u*u*(3-2*u);v=t-a
 if n==0: im=np.full((H,W,3),(12,8,9),np.uint8)
 else:
  cy=y+(Y-y)*p;scale=z+(Z-z)*p;cx=.5
  if n==63:cy=.26+.24*p
  if n==70:cx=.38
  if n==74:cx=.39
  if n in (61,62):cx=.46+.06*p if n==61 else .495
  im=frame(n,cy,scale,cx)
  if n in (61,62):
   tilt=.08*(1-p);a1=np.float32([[0,0],[W,0],[0,H],[W,H]]);a2=np.float32([[0,-20],[W,-20],[-tilt*W,H],[W+tilt*W,H]])
   im=cv.warpPerspective(im,cv.getPerspectiveTransform(a1,a2),(W,H),borderMode=cv.BORDER_REPLICATE)
   if t<26:
    angle=t*3.5;rad=round(32+12*math.sin(angle));pt=(640,345 if n==61 else 330)
    cv.circle(im,pt,rad,(67,178,255) if n==61 else (34,45,253),3,cv.LINE_AA);cv.circle(im,pt,6,(190,233,255),-1,cv.LINE_AA)
  if n in (13,15,17,20,21,24,25,30,33,37,54,56):
   # painel lateral para conservar a escala vertical original
   b=imgs[n];im=frame({13:14,15:4,17:18,20:22,21:4,24:22,25:26,30:28,33:32,37:35,54:50,56:49}[n],.35 if n in (15,21,20,24) else .48+.10*p,1.08+.08*p);ww=405;xx=0 if n in (17,24,30,54) else W-ww
   im[:,xx:xx+ww]=cv.resize(b,(ww,H),interpolation=cv.INTER_AREA)
   im[:,(ww if xx==0 else xx-4):(ww+4 if xx==0 else xx)]=gold
  if n in (17,18,24,26,73,37,67,50,54,56,59,8):
   r=int(13*math.exp(-v*4)+4);im=cv.warpAffine(im,np.float32([[1,0,r*math.sin(t*73)],[0,1,r*math.cos(t*95)]]),(W,H),borderMode=cv.BORDER_REFLECT)
   if v<.16:im=cv.convertScaleAbs(im,alpha=1.2-v, beta=80*(1-v/.16))
  if 133<t<145:debris((t-133)%2.5)
  if 123<=t<128:debris((t-123)%2.5,True)
  if 97<=t<99:debris(t-97,True)
  if n==28 or n==73 and t<100 or n==45:
   layer=np.zeros_like(im)
   # Optical axis follows the sigil, two rings rotate independently in space
   ox,oy=(640,365) if n==28 else ((640+int(116*scale),365) if n==73 else (640,380))
   energy=(1-p)**1.5 if n==28 else min(1,5*v)*(1-p*.55)
   for j in range(2):
    ph=np.linspace(0,2*np.pi,65)+v*(2*j-1)*2.2
    radius=(192+44*j)*scale
    angle=.62*math.sin(3*v+j*3)
    X=radius*np.cos(ph);Y=radius*np.sin(ph)*np.cos(angle);D=980+radius*np.sin(ph)*np.sin(angle)
    poly=np.int32(np.column_stack([ox+(X*.84-Y*.54)*980/D,oy+(X*.54+Y*.84)*980/D]))
    for k in range(0,64,8):
     cv.polylines(layer,[poly[k:k+7]],False,(48,156,255),3,cv.LINE_AA)
     cv.circle(layer,poly[k],5,(146,230,255),-1,cv.LINE_AA)
   cv.circle(layer,(ox,oy),int(32+57*energy),(130,220,255),-1,cv.LINE_AA)
   glow=cv.resize(cv.GaussianBlur(cv.resize(layer,(320,180)),(31,31),7),(W,H))
   im=cv.addWeighted(im,.65+.35*energy if n==28 else 1,cv.addWeighted(layer,.7,glow,1.7,0),energy,0)
  for start,dur,ang in [(76.14,.54,1.38),(78.37,.51,-.28),(79.3,.49,.16),(94.7,.52,-.44),(96.68,.45,.08)]:
   if start<t<start+dur:
    progress=(t-start)/dur
    u0=np.linspace(max(0,progress*1.7-.70),min(1,progress*1.7),50)
    X=(u0-.5)*1650;Y=135*np.sin(u0*np.pi)-80
    poly=np.int32(np.column_stack([640+X*np.cos(ang)-Y*np.sin(ang),360+X*np.sin(ang)+Y*np.cos(ang)]))
    for k in range(49):cv.line(im,poly[k],poly[k+1],(85,193,255),1+k//4,cv.LINE_AA)
    cv.polylines(im,[poly],False,(200,255,255),2,cv.LINE_AA)
  if t>29 and t<145 or t>=149:
   for x1,y1,s,b,d in pts[:78]:
    j=int((y1*H-t*(20+32*s))%H);k=int((x1*W+math.sin(t*.7+10*b)*40+t*12)%W)
    cv.circle(im,(k,j),int(1.8*d),(int(70*s),int(105+86*b),int(160+90*b)),-1,cv.LINE_AA)
 if t<4:
  txt('L v R    S T U D I O S',27,190,0,gold);txt('Terras Eternas',83,315,1);txt('E P I S Ó D I O    0 2',20,427,0,gold);txt('História de Lucas Vinicius   •   Imagens e vozes criadas com IA',22,625,2)
 if 4<=t<26 or 32<=t<35 or 149<=t<155:
  label='PEDRA ALTA' if t<16 else 'TERRAS DE VALÉRIS' if t<26 else 'RYAN LINCON' if t<35 else 'RUÍNAS DO CÍRCULO'
  b=title(label,25,0).shape[1];im[62:124,45:75+b]=im[62:124,45:75+b]*.17;im[62:124,45:49]=gold;txt(label,25,92,0,gold,x=60+b//2)
 for l,r,c,words in subs:
  if l<=t<r:
   w=min(W-40,title(words,35,0).shape[1]+48);x=(W-w)//2
   im[574:670,x:W-x]=im[574:670,x:W-x]*.15
   txt(dict(N='NARRADOR',G='GUARDIÃO',R='RYAN')[c],17,594,0,gold);txt(words,35,633)
 if t<4 or 4<=t<4.6 or 149<=t<150:
  im=cv.convertScaleAbs(im,alpha=max(0,min(1,t*2,(4-t)*2) if t<4 else (t-4)/.6 if t<5 else t-149))
 return im
if __name__=='__main__':
 if 'check' in sys.argv:
  b=[cv.resize(shot((row[0]+cuts[i+1][0])/2),(256,144)) for i,row in enumerate(cuts[:-1])]
  while len(b)%5:b.append(b[-1])
  cv.imwrite('/tmp/review.jpg',np.vstack([np.hstack(b[j:j+5]) for j in range(0,len(b),5)]))
 else:
  for j in range(161*24):sys.stdout.buffer.write(shot(j/24).tobytes())
