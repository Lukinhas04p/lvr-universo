import numpy as np
from scipy.io.wavfile import read,write
from scipy.signal import resample_poly, butter,sosfilt
from functools import lru_cache
S=48000;T=304
mix=np.zeros((S*T,2),np.float32);subs=[]
@lru_cache(None)
def wave(n):
 sr,a=read(n+'.wav');assert sr==S
 return a.astype(np.float32)/32768
def add(n,start,l,r,db,fade=.03,speed=100,voice=False):
 a=wave(n)[round(l*S):round(r*S)].copy()
 if speed!=100:a=resample_poly(a,100,speed,axis=0)
 if voice:a=sosfilt(butter(2,78,fs=S,btype='highpass',output='sos'),a,axis=0)
 v=round(start*S);a=a[:len(mix)-v];m=min(len(a)//2,int(fade*S))
 a*=10**(db/20)/(np.mean(a**2)**.5+1e-7)
 a[:m]*=np.linspace(0,1,m)[:,None];a[-m:]*=np.linspace(1,0,m)[:,None]
 mix[v:v+len(a)]+=a
 if voice and 107<start<135:
  for lag,g in [(.067,.075),(.099,.046),(.17,.032),(.28,.018)]:
   k=v+int(lag*S);mix[k:k+len(a)]+=a*g
lines=[(float(line.split()[0]),line.strip().split(' ',1)[1]) for line in open('ryan.txt')]
last=0
for end,offset in [(4.8,1),(14.7,8),(23.3,14),(54.8,18),(83.75,23),(101.2,58),(107.35,61),(148.55,68),(161.8,78),(174.83,84),(177.6,87),(182.42,91),(202.82,95)]:
 add('ryan',last+offset,last,end,-21,.021,100,True)
 rows=[(t,w) for t,w in lines if last<=t<end]
 for j,(t,w) in enumerate(rows):
  stop=rows[j+1][0] if j+1<len(rows) else end
  subs.append([t+offset,stop+offset,'RYAN',w])
 last=end
def say(n,start,l,r,*lines):
 name='REI DE VALÉRIS' if n=='king' else 'CAPITÃO'
 add(n,start,l,r,-21,.028,100,True)
 for i,(t,words) in enumerate(lines):
  subs.append([start+t-l,start+(lines[i+1][0] if i+1<len(lines) else r)-l,name,words])
say('convite',6,.13,5.91,(.3,'Não.'),(1.86,'O rei quer conhecer o homem'),(3.68,'que derrotou o guardião.'))
say('mesa',23.48,9.51,13.94,(9.69,'O senhor é o convidado de honra'),(12.12,'no jantar de amanhã.'))
say('cap',38,13.14,16.14,(13.31,'Posso perguntar que planos são esses?'))
say('cap',73.55,16.51,20.25,(16.75,'Se preferir, direi que o encontrei de partida.'))
say('cap',108,20.62,26.69,(20.8,'Majestade, encontrei o rapaz.'),(23.58,'Ele agradeceu o convite, mas não virá.'))
say('king',114.65,.54,5.92,(.72,'Não virá?'),(2.31,'E o que pode haver de mais urgente'),(4.1,'que sentar à minha mesa?'))
say('cap',120.47,26.78,30.8,(26.97,'Perguntei.'),(28,'Disse que precisava consertar uma cerca.'))
say('king',124.95,7.06,15.35,(7.2,'Uma cerca…'),(8.76,'Capitão, reúna os homens.'),(11.21,'Se ele não vem à minha mesa,'),(13.46,'eu vou à porta dele.'))
say('cap',133.44,33.18,36.69,(33.36,'Senhor, ele não parecia ter medo.'))
say('king',137.37,15.41,18.6,(15.61,'Quero ver se sustenta a recusa diante de mim.'))
say('king',169.88,20.19,24.91,(20.38,'Cuidado, rapaz.'),(22.15,'Já tolerei o bastante do seu desrespeito.'))
say('king',217.1,25,34.36,(25.17,'Um duelo.'),(26.43,'Se vencer o meu campeão,'),(28.07,'dou meia-volta e levo meus homens comigo.'),(30.69,'Se perder, vai me servir.'),(33.19,'Aceita?'))
say('king',241.43,36.31,40.46,(36.57,'Escolhi um homem que não preciso'),(38.4,'mandar golpear duas vezes.'))
say('king',259.21,40.76,42.45,(40.93,'Onde está sua espada?'))
say('king',265.02,42.45,45.76,(42.58,'Vá buscá-la.'),(44.52,'Eu espero.'))
say('king',274.25,46.09,47.78,(46.31,'Um graveto?'))
subs.sort()
import json
json.dump(subs,open('subs.json','w'),ensure_ascii=False)
def tc(t):
 m,f=divmod(round(1000*t),1000);return '00:%02d:%02d,%03d'%(m//60,m%60,f)
with open('Recusa.srt','w') as f:
 for i,(l,r,n,w) in enumerate(subs):
  if i:assert l>=subs[i-1][1]-.001
  print(i+1,tc(l)+' --> '+tc(r),n+'\n'+w+'\n',sep='\n',file=f)
for n,at,points in [('scoreA',0,[(0,.05),(1,.75),(20,.78),(38,.93),(52,.65),(96,.68),(106,.7),(107.8,1.55),(110,.8),(134,.72),(140,1.6),(142,.6),(150,.53),(156,.5),(160,0)]),('scoreB',156,[(0,0),(3,.93),(5,1.6),(7,.71),(27,.68),(57,.72),(61,1.13),(63,.67),(69,.72),(75,.95),(90,.68),(107,.6),(113,.71),(128,.77),(141,.66),(143,1.3),(146,1.65),(148,0)])]:
 a=wave(n)
 rms=np.sqrt(np.mean(a.reshape(-1,S,2)**2,axis=(1,2)))
 g=.021/np.maximum(.005,np.sqrt(np.convolve(rms**2,np.ones(7)/7,'same')))
 for i in range(len(rms)):
  t=np.arange(S)/S+i
  b=(at+i)*S
  mix[b:b+S]+=a[i*S:i*S+S]*(np.interp(t,*zip(*points))*np.interp(t,np.arange(len(g))+.5,g))[:,None]
for st in [0,14,35,70,95,142,191,233,269,282]:add('passos',st,35.1,39.9,-42,.64)
for st in [*range(0,105,6),*range(142,296,6)]:add('fx',st,13,20.45,-43,.98)
for st in [96,106.3,126.55,159.65,230,241,269.3]:add('passos',st,.11,3.94,-33,.2)
for st in [107.02,139.8]:add('passos',st,5.09,8.4,-33,.2)
for st,l,r,db in [(136.9,1,10,-34),(147,0,17,-31),(163,1,6,-36),(179,7,10,-38),(196,1,5,-39),(220,5,9,-37),(246,1,4,-37)]:add('foley',st,l,r,db,.66)
for st in [43.4,103.4,270.85,293.1]:add('fx',st,0,.83,-35,.1)
add('passos',238.91,15.02,15.48,-30,.045)
add('passos',252.8,15.12,15.44,-30,.05)
mix[-S:]*=np.linspace(1,0,S)[:,None]
write('mix.wav',S,np.int16(np.tanh(mix)*31600))
