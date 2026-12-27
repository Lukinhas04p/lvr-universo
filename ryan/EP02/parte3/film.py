import cv2 as cv,numpy as np,math,sys
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
cv.setNumThreads(1)
W,H=1280,720
imgs={}
for i in range(6):
 if len(sys.argv)==3 and i not in {0:[0],1:[1,2,4,5],2:[3,4],3:[4,5]}[int(sys.argv[1])]:continue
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
orbit=cv.VideoCapture('orbit.mp4')
cuts=[(0,0,1,1),(10,1,1,1.14),(11.8,2,1.16,1,.38,.52),(16.38,3,1.04,1.17),(21.95,3,1.6,1.32,.46,.46),(25.66,4,1.03,1.24),(30.9,5,1,1.39,.5,.35),(33.9,6,1.29,1.97,.5,.1),(35.6,7,1,1.19),(38.65,8,1.03,1.16,.5,.36),(40.92,10,1.03,1.27,.51,.42),(43.78,11,1.22,1),(45.27,12,1,1.2),(48.68,13,1.04,1.14),(53.97,9,1.03,1.13),(56.23,12,1.26,1.08),(58,31,1.16,1),(62.15,32,1.03,1.19),(65.52,33,1.09,1.02,.42,.33),(68.43,33,1.55,1.66,.68,.63),(71.1,13,1.26,1.11),(73.76,11,1.1,1.23,.67,.47),(75.19,34,1.05,1.25),(79.09,12,1.03,1.16),(83.1,35,2.29,2.18,.787,.69),(87.36,14,1.18,1),(89.32,15,1,1.12),(93.3,8,1.32,1.09,.5,.34),(95.47,9,1.13,1),(98.13,12,1.2,1.03),(99.67,36,1,1.17),(103.03,16,1.46,1.51,.405,.39),(107.1,25,1.77,1.92,.5,.74),(110,13,1.13,1.02),(113.18,17,1,1.14),(117,15,1.14,1),(121.51,16,1.53,1.48,.409,.4),(124.28,8,1.15,1.3,.48,.33),(127.31,18,1,1.14),(131,19,1.17,1,.62,.3),(134.97,20,1.13,1,.43,.3),(138.84,25,2,1.74,.5,.74),(140.98,20,1.05,1.17,.53,.31),(144.58,21,1,1.14),(146.63,22,1.14,1),(148.55,23,1.08,1.24),(150.03,24,1.2,1,.47,.26),(153.3,26,1,1.17),(156.05,27,1.93,1.76,.51,.8),(158.12,29,1.02,1.1,.48,.38),(161.28,36,1.28,1.16),(162.21,30,1,1.1,.5,.37),(168,0,1,1)]
def shot(t):
 global im
 i=max(i for i,row in enumerate(cuts[:-1]) if row[0]<=t)
 a,n,z,Z,*pos=cuts[i];x,y=pos or (.5,.5)
 v=t-a;u=v/(cuts[i+1][0]-a);p=.38*u+.62*u*u*(3-2*u)
 if n==0:
  if 'check' in sys.argv:orbit.set(1,round(t*24))
  ok,im=orbit.read();assert ok
 else:
  if n in (10,19,22,23):y+=.016*math.sin(v*15);x+=.011*math.sin(v*9)
  if n in (32,34):y+=.017*math.sin(v*42)*math.exp(-v);x+=.014*math.sin(v*58)*math.exp(-v)
  if n==16:im=frame(n,y,z+(Z-z)*p,.45+.013*(p-.5))
  elif n==35:im=frame(n,y,z+(Z-z)*p,x)
  else:im=frame(n,y+.045*(p-.5),z+(Z-z)*p,x+(.095 if i%2 else -.095)*(p-.5))
  if n in (1,2,5,24):
   for j in range(7):
    bx=int(W*(.07+.078*v+.038*j));by=int(H*(.14+.027*abs(j-3)+.023*math.cos(j+v)))
    b=round(5*math.sin(6*v+j));cv.polylines(im,[np.int32([[bx-7,by-b],[bx,by],[bx+7,by-b]])],False,(43,33,45),2,cv.LINE_AA)
 for q,r,s,d,e in pts[:44 if n!=34 else 140]:
  xx=int((q*W+(8+16*d)*t+15*math.sin(t+r*9))%W);yy=int((r*H-(7+16*s)*t)%H)
  if n==34:yy=int((r*H+v*(220+250*s))%H)
  cv.circle(im,(xx,yy),int((6 if n==34 else 1.6)*e),(40,55,67) if n==34 else (96,185,240),-1,cv.LINE_AA)
 if t<6.4:
  k=min(1,t*2,(6.4-t)*2);im[514:678]=(im[514:678]*(1-k*.78))
  txt('T E R R A S   E T E R N A S',19,555,0,gold,k);txt('VALÉRIS',71,609,1,(215,237,255),k)
 if 150.1<t<153.3:
  k=min(1,(t-150.1)*3,(153.3-t)*3);im[548:660]=im[548:660]*(1-k*.76)
  txt('Ruínas do Círculo',47,598,1,(210,234,255),k)
 for l,r,name,words in subs:
  if l<=t<r:
   w=min(W-40,title(words,35,0).shape[1]+48);x=(W-w)//2
   im[574:670,x:W-x]=im[574:670,x:W-x]*.15
   txt(name,17,594,0,gold);txt(words,35,633)
 if t>166:im=cv.convertScaleAbs(im,alpha=(168-t)/2)
 if t<.5:im=cv.convertScaleAbs(im,alpha=t*2)
 return im
if 'check' in sys.argv:
 b=[cv.resize(shot((row[0]+cuts[i+1][0])/2),(240,135)) for i,row in enumerate(cuts[:-1])]
 while len(b)%5:b.append(b[-1])
 cv.imwrite('/tmp/review3.jpg',np.vstack([np.hstack(b[j:j+5]) for j in range(0,len(b),5)]))
else:
 bounds=[0,855,3144,3680,4032]; seq=range(4032) if len(sys.argv)==1 else range(*bounds[int(sys.argv[1]):int(sys.argv[1])+2])
 for j in seq:sys.stdout.buffer.write(shot(j/24).tobytes())
