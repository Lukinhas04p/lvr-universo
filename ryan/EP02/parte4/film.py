import cv2 as cv,numpy as np,math,sys
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
cv.setNumThreads(1)
W,H=1280,720
imgs={}
for i in range(14):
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
cuts=[tuple(map(float,line.split())) for line in open('cuts') if line.strip()]+[(304,0,1,1)]
def shot(t):
 global im
 i=max(j for j,row in enumerate(cuts[:-1]) if t>=row[0])
 a,n,z,Z,*pos=cuts[i];n=int(n);x,y=pos or (.5,.5)
 v=t-a;u=v/(cuts[i+1][0]-a);p=.37*u+.63*u*u*(3-2*u)
 if n==18:y+=.041*math.sin(v*38)*math.exp(-v*6)
 if n in [12,11,83,16]:y+=.008*math.sin(v*11);x+=.004*math.sin(v*9)
 if n==58:im=frame(n,y,z+(Z-z)*p,.45+.013*(p-.5))
 else:im=frame(n,y+.036*(p-.5),z+(Z-z)*p,x+(.09 if i%2 else -.09)*(p-.5))
 if n in [50,70,71,82,13,16]:
  for j in range(6):
   bx=int(W*(.04+.094*v+.033*j));by=int(H*(.14+.02*abs(j-3)+.024*math.cos(j+v)))
   b=round(5*math.sin(6*v+j));cv.polylines(im,[np.int32([[bx-7,by-b],[bx,by],[bx+7,by-b]])],False,(43,33,45),2,cv.LINE_AA)
 for q,r,s,d,e in pts[:35]:
  xx=int((q*W+(12+18*d)*t+15*math.sin(t+r*9))%W);yy=int((r*H-(7+16*s)*t)%H)
  cv.circle(im,(xx,yy),int(1.65*e),(124,198,246),-1,cv.LINE_AA)
 if t<106 or t>139:
  for q,r,s,d,e in pts[40:47 if t<140 else 51]:
   xx=int((q*1670+t*(50+s*100)+42*math.sin(t+r*6))%1670)-100;yy=int((r*850+(29+35*d)*t+50*math.sin(t+s*7))%850)-65
   if 240<xx<1040 and 60<yy<560:continue
   cv.ellipse(im,(xx,yy),(int(3+10*d),max(1,int(abs(4*math.cos(t*3+s*5))))),180*math.sin(t+s*9),0,360,(26,91+62*e,212 if t>136 else 125),-1,cv.LINE_AA)
 if 106.66<t<109.18:
  k=min(1,(t-106.66)*4,(109.18-t)*4)
  im[46:111,:405]=im[46:111,:405]*(1-k*.78)
  txt('Palácio de Valéris',31,76,1,(196,226,255),k,204)
 for l,r,name,words in subs:
  if l<=t<r:
   w=min(W-40,title(words,35,0).shape[1]+48);x=(W-w)//2
   im[574:670,x:W-x]=im[574:670,x:W-x]*.15
   txt(name,17,594,0,gold);txt(words,35,633)
 if t>=302.42:im[:]=0
 elif t>297.83:
  j=int(107*min(1,(t-297.83)*1.3));im[:j]=0;im[H-j:]=0
 if t<.4:im=cv.convertScaleAbs(im,alpha=t*2.5)
 return im
if 'check' in sys.argv:
 b=[cv.resize(shot((row[0]+cuts[i+1][0])/2),(240,135)) for i,row in enumerate(cuts[:-1]) if float(sys.argv[2])<=row[0]<float(sys.argv[3])]
 while len(b)%5:b.append(b[-1])
 cv.imwrite('/tmp/review4.jpg',np.vstack([np.hstack(b[j:j+5]) for j in range(0,len(b),5)]))
else:
 for j in range(int(sys.argv[1])*24,int(sys.argv[2])*24):sys.stdout.buffer.write(shot(j/24).tobytes())
