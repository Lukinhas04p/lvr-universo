import cv2 as cv,numpy as np,math,sys
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
cv.setNumThreads(1)
W,H=1280,720
imgs={}
for i in range(12):
 if not __import__("os").path.exists(str(i)+".png"):continue
 a=cv.imread(str(i)+'.png');h,w=a.shape[:2];w//=2;h//=3
 for j in range(6):
  y=(j//2)*h;x=(j%2)*w
  imgs[i*6+j+1]=a[y+6:y+h-6,x+6:x+w-6]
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
import json
subs=json.load(open('subs.json'))
cuts=[tuple(map(float,line.split())) for line in open('cuts') if line.strip()]+[(164,0,1,1)]
def shot(t):
 global im
 i=max(j for j,row in enumerate(cuts[:-1]) if t>=row[0])
 a,n,z,Z,*pos=cuts[i];n=int(n);x,y=pos or (.5,.5)
 v=t-a;u=v/(cuts[i+1][0]-a);p=.37*u+.63*u*u*(3-2*u)
 if n not in imgs:raise RuntimeError(str(n))
 action=n in (1,2,3,4,5,9,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25,39,40,41)
 if action:
  p=(1-(1-u)**3)*.75+.25*u
  if n in (1,10,16,21,24,25):
   x+=.024*math.sin(v*63)*math.exp(-7*v);y+=.042*math.cos(v*64)*math.exp(-7*v)
 if 37<=n<=42:im=frame(n,.5,1.01)
 else:im=frame(n,y+.04*(p-.5),z+(Z-z)*p,x+(.11 if i%2 else -.11)*(p-.5))
 if action and v<.32 and n not in (10,25):
  for k,(q,r,s,d,e) in enumerate(pts[:34]):
   theta=6.283*q
   f=1-((v*3+s)%1)*.45
   dx,dy=math.cos(theta)*855,math.sin(theta)*549
   def radial(m):return (round(640+dx*m),round(360+dy*m))
   if f>.63:cv.line(im,radial(f),radial(f+.04+d*.3),(124,212,254) if k%3 else (39,15,35),1,cv.LINE_AA)
 if n==10:
  for q,r,s,d,e in pts[:75]:
   life=(.19+.6*d)
   if v>life:continue
   vx=(r-.52)*1780;vy=-(130+s*1330)
   def pt(tm):return (int(570+tm*vx),int(514+tm*vy+tm*tm*1060))
   cv.line(im,pt(v),pt(v+.024),(59,179+65*e,255),1+int(2*q),cv.LINE_AA)
 if n in (1,9,16,24) and v<.67:
  for q,r,s,d,e in pts[:50]:
   x1=int(W*q+(q-.5)*630*v);y1=int(620-580*s*v+590*v*v)
   cv.circle(im,(x1,y1),int(4*r),(38,56,90),-1,cv.LINE_AA)
 for q,r,s,d,e in pts[51:80]:
  xx=int((q*W+(18+25*d)*t+15*math.sin(t+r*9))%W);yy=int((r*H-(7+18*s)*t)%H)
  cv.circle(im,(xx,yy),int(1.65*e),(124,198,246),-1,cv.LINE_AA)
 for q,r,s,d,e in pts[85:96]:
  wind=t*100+110*math.sin(t*.43)
  xx=int((q*1670+wind*(.7+s)+55*math.sin(t+r*6))%1670)-100;yy=int((r*850+(29+35*d)*t+50*math.sin(t+s*7))%850)-65
  if 200<xx<1060 and 56<yy<540:continue
  cv.ellipse(im,(xx,yy),(int(3+9*d),max(1,int(abs(4*math.cos(t*3+s*5))))),180*math.sin(t+s*9),0,360,(26,82+69*e,224),-1,cv.LINE_AA)
 if v<.12 and n in (10,21,23,25,40):
  im=cv.convertScaleAbs(im,alpha=1.1,beta=60*(1-v/.12))
 if 91.05<t<95.58:
  h=int(64*min(1,(t-91.05)*4,(95.58-t)*4));im[:h]=0;im[H-h:]=0
 for l,r,name,words in subs:
  if l<=t<r:
   w=min(W-40,title(words,35,0).shape[1]+48);x=(W-w)//2
   im[574:670,x:W-x]=im[574:670,x:W-x]*.15
   txt(name,17,594,0,gold);txt(words,35,633)
 if t<.33:im=cv.convertScaleAbs(im,alpha=t/.33)
 if t>162.28:im=cv.convertScaleAbs(im,alpha=max(0,(163.85-t)/1.57))
 return im
if 'check' in sys.argv:
 b=[cv.resize(shot((row[0]+cuts[i+1][0])/2),(216,121)) for i,row in enumerate(cuts[:-1]) if float(sys.argv[2])<=row[0]<float(sys.argv[3]) and row[1] in imgs]
 while len(b)%5:b.append(b[-1])
 cv.imwrite('/tmp/review5.jpg',np.vstack([np.hstack(b[j:j+5]) for j in range(0,len(b),5)]))
else:
 for j in range(int(sys.argv[1])*24,int(sys.argv[2])*24):sys.stdout.buffer.write(shot(j/24).tobytes())
