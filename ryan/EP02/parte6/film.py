import cv2 as cv,numpy as np,math,sys
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
cv.setNumThreads(1)
W,H=1280,720
imgs={}
for i in range(27):
 if not __import__("os").path.exists(str(i)+".png"):continue
 a=cv.imread(str(i)+'.png');h,w=a.shape[:2];w//=2;h//=3
 for j in range(6):
  y=(j//2)*h;x=(j%2)*w
  imgs[i*6+j+1]=a[y+6:y+h-6,x+6:x+w-6]
a=cv.imread("guardiao.webp");h,w=a.shape[:2];imgs[163]=a[h//2+7:-6,6:w//2-7]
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
cuts=[tuple(map(float,line.split())) for line in open('cuts') if line.strip()]+[(594,0,1,1)]
def shot(t):
 global im
 i=max(j for j,row in enumerate(cuts[:-1]) if t>=row[0])
 a,n,z,Z,*pos=cuts[i];n=int(n);x,y=pos or (.5,.5)
 v=t-a;u=v/(cuts[i+1][0]-a);p=.37*u+.63*u*u*(3-2*u)
 if n in [2,3,4,5] and 14<t<19.6:z+=.12
 if n in [8,26]:
  for at in [54.51,55.06,55.49,200.41,200.98,202.52]:
   if at<t<at+.23:y+=.032*math.sin((t-at)*47)*math.exp(-9*(t-at))
 if n in [25,37,39,42,107,108]:y+=.006*math.sin(12*v)
 if n in (3,4,5,7,10,12,19,21,25,28,37,42,52,53,54,59,60,94,108):
  x+=(-1 if i%2 else 1)*.12*(p-.5)
 if n==163:y+=.017*math.sin(29*v)*math.exp(-v*2.5)
 im=frame(n,y+.035*(p-.5),z+(Z-z)*p,x+(.071 if i%2 else -.071)*(p-.5))
 if n in (14,18,61,62,65,94,53,60,108):
  for j in range(8):
   bx=int(W*(.09+.079*v+.03*j));by=int(H*(.14+.018*abs(j-4)+.024*math.cos(j+v)))
   b=round(6*math.sin(6*v+j));cv.polylines(im,[np.int32([[bx-8,by-b],[bx,by],[bx+8,by-b]])],False,(45,34,47),2,cv.LINE_AA)
 if n in (26,163):
  for q,r,s,d,e in pts[:72]:
   t0=(v+q*.7)%.66
   if t0>.49:continue
   def sp(k):return (int(625+(s-.5)*1640*k),int(505-r*1110*k+649*k*k))
   cv.line(im,sp(t0),sp(t0+.026),(75,186+58*e,255),1+int(d*2),cv.LINE_AA)
 if n in [39,37,42,38]:
  for q,r,s,d,e in pts[:100]:
   xx=int((q*W+v*86)%W);yy=int((r*H-v*193)%H)
   cv.circle(im,(xx,yy),int(e*2),(31,97+88*s,254),-1,cv.LINE_AA)
 if n in (8,10,14,12,53,18,20,25,60,94,11,19,7,1,5,2,3,4,6,117):
  for q,r,s,d,e in pts[42:54]:
   xx=int((q*1670+v*(53+92*s)+45*math.sin(t+r*6))%1670)-100;yy=int((r*850+(29+35*d)*t+50*math.sin(t+s*7))%850)-65
   if 207<xx<1073 and 65<yy<535:continue
   cv.ellipse(im,(xx,yy),(int(3+9*d),max(1,int(abs(4*math.cos(t*3+s*5))))),180*math.sin(t+s*9),0,360,(25,98+65*e,169),-1,cv.LINE_AA)
 for q,r,s,d,e in pts[:33]:
  xx=int((q*W+(12+18*d)*t+15*math.sin(t+r*9))%W);yy=int((r*H-(7+16*s)*t)%H)
  cv.circle(im,(xx,yy),int(1.65*e),(124,198,246),-1,cv.LINE_AA)
 for l,r,caption in [(.15,3.6,'Dois dias depois'),(150.72,154.64,'Valéris'),(231.85,235.75,'Palácio de Valéris')]:
  if l<t<r:
   k=min(1,(t-l)*2.2,(r-t)*2.2)
   im[46:117,:400]=im[46:117,:400]*(1-k*.78)
   txt(caption,33,80,1,(196,226,255),k,200)
 if 94.05<t<116.89 or 331.21<t<350.7:
  size=int(48*min(1,v*6 if n in [134,38] and v<.16 else 1));im[:size]=0;im[720-size:]=0
 for l,r,name,words in subs:
  if l<=t<r:
   w=min(W-40,title(words,35,0).shape[1]+48);x=(W-w)//2
   im[574:670,x:W-x]=im[574:670,x:W-x]*.15
   txt(name,17,594,0,gold);txt(words,35,633)
 if t<.55:im=cv.convertScaleAbs(im,alpha=t/.55)
 if t>591.75:im=cv.convertScaleAbs(im,alpha=max(0,(593.9-t)/2.15))
 return im
if 'check' in sys.argv:
 b=[cv.resize(shot((row[0]+cuts[i+1][0])/2),(203,114)) for i,row in enumerate(cuts[:-1]) if float(sys.argv[2])<=row[0]<float(sys.argv[3]) and row[1] in imgs]
 while len(b)%5:b.append(b[-1])
 cv.imwrite('/tmp/review6.jpg',np.vstack([np.hstack(b[j:j+5]) for j in range(0,len(b),5)]))
else:
 for j in range(int(sys.argv[1])*24,int(sys.argv[2])*24):sys.stdout.buffer.write(shot(j/24).tobytes())
