import cv2 as cv,numpy as np,math,sys,os,json
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
cv.setNumThreads(1)
W,H=1280,720
imgs={}
def sheet(path,base):
 if not os.path.exists(path):return
 a=cv.imread(path);h,w=a.shape[:2];h//=3;w//=2
 for j in range(6):
  y=j//2*h;x=j%2*w
  imgs[base+j]=a[y+3:y+h-3,x+3:x+w-3]
for i in range(7):sheet(f'{i}.png',6*i+1)
for i,k in enumerate([5,7,8,4,3]):sheet(f'../'+('p6' if os.path.isdir('../p6') else 'parte6')+f'/{k}.png',43+6*i)
# Alternative views taken from the preceding episode part, same clothes and same throne room.
cuts=json.load(open('shots.json'));subs=json.load(open('subs.json'));marks=json.load(open('marks.json'))
more=[]
for i,(t,n,kind) in enumerate(cuts):
 end=cuts[i+1][0] if i+1<len(cuts) else marks['end']
 if end-t>4.35 and t<marks['credits']:
  alt={1:46,2:47,3:54,4:50,5:51,6:55,10:18,11:16,12:17,13:16,14:15,15:14,17:12,19:20,20:19,21:24,25:26,26:27,27:25,28:30,31:32,32:31,33:18,34:17,35:36,36:35,41:42}.get(n,n)
  more.append([round(t+(end-t)*.54,3),alt,'detail'])
cuts=sorted(cuts+more,key=lambda r:r[0])
# crop positions for the panoramic contact-sheet art. Wide two-shots have full letterbox framing.
wide={3,5,6,7,8,9,12,15,17,19,20,21,22,25,26,27,28,29,30,31,33,34,35,36,37,38,42}
focus={1:.35,2:.56,4:.52,10:.43,11:.5,13:.4,14:.59,16:.49,18:.52,23:.55,24:.51,32:.5,39:.5,40:.51,41:.5}
rng=np.random.default_rng(35);pts=rng.uniform(size=(90,5))
@lru_cache(None)
def font(size,style):
 f=['montserrat/Montserrat_700Bold','playfair-display/PlayfairDisplay_700Bold','montserrat/Montserrat_400Regular'][style]
 return ImageFont.truetype('/usr/share/fonts/truetype/artifacts/'+f+'.ttf',size)
@lru_cache(None)
def mask(s,size,style):
 f=font(size,style);w=round(f.getlength(s))+18
 a=Image.new('L',(w,size*2));ImageDraw.Draw(a).text((w/2,size),s,255,font=f,anchor='mm');return np.asarray(a)
def text(im,s,size,y,style=0,col=(245,246,255),alpha=1):
 a=mask(s,size,style);h,w=a.shape
 if w>W-50:return text(im,s,size-1,y,style,col,alpha)
 x=(W-w)//2;y=y-h//2
 m=a[:,:,None]*(alpha/255);im[y:y+h,x:x+w]=(1-m)*im[y:y+h,x:x+w]+m*col
def crop(a,ww,hh,z,x,y):
 h,w=a.shape[:2];s=max(ww/w,hh/h)*z;cx=np.clip(x*w,ww/2/s,w-ww/2/s);cy=np.clip(y*h,hh/2/s,h-hh/2/s)
 return cv.warpAffine(a,np.float32([[s,0,ww/2-s*cx],[0,s,hh/2-s*cy]]),(ww,hh),borderMode=cv.BORDER_REPLICATE)
def frame(t):
 i=max(j for j,row in enumerate(cuts) if t>=row[0]);a,n,k=cuts[i];v=t-a;end=cuts[i+1][0] if i+1<len(cuts) else marks['end'];u=min(1,v/max(.1,end-a));p=u*u*(3-2*u)
 im=np.zeros((H,W,3),np.uint8)
 if n and n in imgs:
  art=imgs[n];iswide=n in wide and art.shape[1]/art.shape[0]>2.15
  if k=='action' or k=='hit':iswide=True
  if iswide:
   hh=478;z=1.005+.06*p;xx=.5+(.023 if i%2 else -.023)*(p-.5);yy=.5
   if k=='hit':xx+=math.sin(43*v)*.035*math.exp(-v*7);yy+=math.sin(31*v)*.035*math.exp(-v*7);z+=.05*math.exp(-v*8)
   top=88;im[top:top+hh]=crop(art,W,hh,z,xx,yy)
  else:
   z=1.04+.15*(p if i%2 else 1-p);xx=focus.get(n,.5)+.06*(p-.5)*(1 if i%2 else -1);yy=.5+.04*(p-.5)
   im=crop(art,W,H,z,xx,yy)
  if k=='hit' and v<.11:
   im=cv.convertScaleAbs(im,alpha=1+(.11-v)*1.25,beta=8*(1-v/.11))
  # Lamp dust and suspended tavern particles.
  for q,r,s,d,e in pts[:25]:
   x=int((q*W+(14+14*d)*t+12*math.sin(t+r*6))%W);y=int((r*H-(5+13*s)*t)%H)
   if iswide and not (90<y<564):continue
   if 280<x<980 and 160<y<480:continue
   cv.circle(im,(x,y),int(1+e), (85,152,226),-1,cv.LINE_AA)
  if marks['tavern']<=t<=marks['tavern']+6:
   if t<marks['tavern']+3.2:
    z=min(1,(t-marks['tavern'])*3,(marks['tavern']+3.2-t)*3)
    text(im,'Valéris • Ao anoitecer',29,52,1,(184,211,255),z)
 elif n!=0:
  raise RuntimeError(f'missing panel {n} at {t}')
 for l,r,name,words in subs:
  if l<=t<r:
   lines=[words]
   if len(words)>54:
    ws=words.split();p=min(range(1,len(ws)),key=lambda k:abs(len(' '.join(ws[:k]))-len(' '.join(ws[k:]))))
    lines=[' '.join(ws[:p]),' '.join(ws[p:])]
   wid=max(mask(s,32,0).shape[1] for s in lines)+45;wid=min(W-40,wid);x=(W-wid)//2
   top=570 if len(lines)==2 else 598
   im[top:690,x:W-x]=(im[top:690,x:W-x]*.18).astype(np.uint8)
   text(im,name,17,top+13,0,(112,186,240));text(im,lines[0],32,top+47,0)
   if len(lines)>1:text(im,lines[1],32,top+82,0)
 if n==0:
  v=t-marks['credits']
  if v<4.3:
   a=min(1,v*1.3,(4.3-v)*1.3)
   text(im,'ENTRE REINOS E RUÍNAS',54,280,1,(150,202,246),a)
   text(im,'Ryan Lincon retornará.',31,365,0,(235,235,240),a)
  else:
   v-=4.3; a=min(1,v*2,(marks['end']-t)*2)
   text(im,'LvR STUDIOS',45,240,1,(72,83,232),a)
   text(im,'História, roteiro e voz de Ryan • Lucas Vinicius',25,315,2,alpha=a)
   text(im,'Artes, vozes adicionais e edição com auxílio de IA',23,358,2,alpha=a)
   text(im,'Criamos mundos. Contamos lendas.',24,445,1,(150,202,246),a)
 if t<.55:im=cv.convertScaleAbs(im,alpha=t/.55)
 if marks['credits']-.85<t<marks['credits']:im=cv.convertScaleAbs(im,alpha=(marks['credits']-t)/.85)
 return im
if sys.argv[1]=='check':
 lo,hi=map(float,sys.argv[2:4]);th=[]
 for j,(t,n,k) in enumerate(cuts):
  if lo<=t<hi and (n in imgs or not n):
   end=cuts[j+1][0] if j+1<len(cuts) else marks['end'];th.append(cv.resize(frame((t+end)/2),(240,135)))
 if th:
  while len(th)%4:th.append(np.zeros_like(th[0]))
  cv.imwrite('/tmp/p7-review.jpg',np.vstack([np.hstack(th[i:i+4]) for i in range(0,len(th),4)]))
else:
 for i in range(round(float(sys.argv[1])*24),round(float(sys.argv[2])*24)):sys.stdout.buffer.write(frame(i/24).tobytes())
