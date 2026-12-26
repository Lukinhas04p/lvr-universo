from timing import *
import cv2 as cv,numpy as np,math,sys
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
cv.setNumThreads(1)
W,H=1280,720
imgs={}
for i in range(5):
 if i in (2,3) and "first" in sys.argv:continue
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
cuts=[(0,1,1.4,1,.61,.32),(3.85,2,1,1.11,.48,.4),(7.85,3,1.19,1,.53,.33),(12,1,1.65,1.75,.62,.27),(15.25,25,1.01,1.28),(19,26,1,1.09),(22.85,25,1.68,1.48,.45,.49),(26.5,4,1.2,1),(30.8,5,1,1.16,.61,.4),(34.9,5,1.62,1.78,.62,.34),(38.5,26,1.2,1.05,.35,.35),(42.55,6,1.2,1),(44.8,27,1,1.2,.52,.34),(47.75,8,1.02,1.23),(51.65,9,1,1.1),(56.5,9,1.55,1.63,.46,.37),(59.35,28,1.16,1),(60.55,10,1.22,1.46,.57,.43),(64.83,11,1.1,1.22,.35,.37),(67.95,12,1.32,1.05,.42,.46),(71.85,7,1.12,1,.48,.38),(76.25,13,1,1.19),(80.12,14,1.31,1),(84,13,1.53,1.33,.44,.6),(87.5,15,1.18,1),(90.55,16,1.24,1,.71,.36),(95.93,17,1,1.14),(100,16,1.44,1.25,.45,.68),(103.98,18,1.06,1.18,.43,.60),(106.4,18,1.35,1.48,.65,.64),(110.7,19,1.17,1),(114.96,20,1.04,1.22),(118.2,21,1.18,1),(122,21,1.55,1.42,.55,.57),(124.75,22,1.02,1.32),(128.85,29,1,1.16,.46,.37),(132.8,30,1.16,1),(136.8,23,1.04,1.18),(141.7,24,1.22,1),(145.15,23,1.42,1.55,.45,.37),(150.65,24,1.17,1),(156,0,1,1)]
def shot(t):
 global im
 i=max(i for i,row in enumerate(cuts[:-1]) if row[0]<=t)
 a,n,z,Z,*pos=cuts[i];x,y=pos or (.5,.5)
 v=t-a;u=v/(cuts[i+1][0]-a);p=u*u*(3-2*u)
 if n==20:
  for at in [115.1,115.63,116.15,117.17,117.64]:
   if at<t<at+.16:y+=.035*math.sin(41*(t-at))
 im=frame(n,y+.04*(p-.5),z+(Z-z)*p,x+(.09 if i%2 else -.09)*(p-.5))
 if n in [16,24]:
  for j in range(7):
   bx=int(W*(.08+.073*v+.034*j));by=int(H*(.21+.021*abs(j-3)+.022*math.cos(j+v)))
   b=round(5*math.sin(6*v+j));cv.polylines(im,[np.int32([[bx-7,by-b],[bx,by],[bx+7,by-b]])],False,(43,33,45),2,cv.LINE_AA)
 for q,r,s,d,e in pts[:46]:
  xx=int((q*W+(8+16*d)*t+15*math.sin(t+r*9))%W);yy=int((r*H-(7+16*s)*t)%H)
  cv.circle(im,(xx,yy),int(1.5*e),(96,185,240),-1,cv.LINE_AA)
 if t>87:
  for q,r,s,d,e in pts[:9]:
   xx=int((q*1550+t*49+50*math.sin(t+r*6))%1550)-100;yy=int((r*780+(31+35*d)*t)%780)-30
   cv.ellipse(im,(xx,yy),(int(3+7*d),max(1,int(abs(4*math.cos(t*3+s*5))))),180*math.sin(v*.01+t+s*9),0,360,(32,110+64*e,225 if t>132 else 135),-1,cv.LINE_AA)
 for l,r,words in subs:
  if l<=t<r:
   w=min(W-40,title(words,35,0).shape[1]+48);x=(W-w)//2
   im[574:670,x:W-x]=im[574:670,x:W-x]*.15
   txt('RYAN',17,594,0,gold);txt(words,35,633)
 if t>154: im=cv.convertScaleAbs(im,alpha=(156-t)/2)
 return im
if 'check' in sys.argv:
 b=[cv.resize(shot((row[0]+cuts[i+1][0])/2),(232,130)) for i,row in enumerate(cuts[:-1])]
 while len(b)%5:b.append(b[-1])
 cv.imwrite('/tmp/review2.jpg',np.vstack([np.hstack(b[j:j+5]) for j in range(0,len(b),5)]))
else:
 for j in (range(1830) if "first" in sys.argv else range(1830,3744) if "last" in sys.argv else range(3744)):sys.stdout.buffer.write(shot(j/24).tobytes())
