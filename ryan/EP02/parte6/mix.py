import numpy as np
from scipy.io.wavfile import read,write
from scipy.signal import resample_poly, butter,sosfilt
from functools import lru_cache
S=48000;T=594
mix=np.zeros((S*T,2),np.float32);subs=[]
@lru_cache(5)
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
 if voice and start>230:
  for lag,g in [(.067,.075),(.099,.046),(.17,.032),(.28,.018)]:
   k=v+int(lag*S);mix[k:k+len(a)]+=a*g
lines=[(float(line.split()[0]),line.strip().split(' ',1)[1]) for line in open('ryan.txt')]
t=0;last=0
def wait(sec):
 global t
 t=round(t+sec,3)
def ry(end,pause=.52):
 global last
 rows=[(a,w) for a,w in lines if last<=a<end]
 add('ryan',t,last,end,-21,.017,100,True)
 for i,(a,w) in enumerate(rows):
  stop=rows[i+1][0] if i+1<len(rows) else end
  subs.append([t+a-last,t+stop-last,'RYAN',w])
 wait(end-last+pause);last=end
def say(n,l,r,*rows,rate=100,pause=.55):
 role={'pao':'PADEIRO','guarda':'GUARDA'}.get(n,'CALEAN')
 add(n,t,l,r,-21,.027,rate,True)
 for i,(a,w) in enumerate(rows):
  stop=rows[i+1][0] if i+1<len(rows) else r
  subs.append([t+(a-l)*100/rate,t+(stop-l)*100/rate,role,w])
 wait((r-l)*100/rate+pause)
wait(2.65);ry(51.99,2.24);ry(66.7,.62);ry(78.75,1.33);ry(141.65,4.24);ry(163.2,.34)
say('pao',.125,2.26,(.21,'Três moedas de prata.'))
ry(171.24,.32)
say('pao',2.36,6.85,(2.52,'Se levar o padeiro,'),(4.19,'amanhã quem faz o pão?'),pause=.16)
ry(188.62,2.25);ry(192.33,.24)
say('guarda',2.54,4.65,(2.71,'Tem hora marcada com o rei?'))
ry(204.18,.35)
say('guarda',6.14,8.75,(6.25,'O rapaz do graveto? Pode entrar.'),pause=4.63)
ry(209.31)
say('real',.22,4.97,(.4,'Da última vez que nos vimos,'),(2.07,'você parecia satisfeito em me ver partir.'),rate=98)
ry(226.82,.32)
say('real',5.61,9.16,(5.87,'E agora? Veio me desafiar de novo?'),rate=98)
ry(238.01,.67)
say('rei',10.81,15.99,(10.95,'Queria saber se os homens do cais exageravam.'),(14.03,'Eu tive a minha resposta.'),rate=97)
ry(263,.95)
say('rei',22.29,25.54,(22.48,'Estamos em guerra.'),rate=98)
ry(266,.57)
say('rei',25.82,31.74,(25.99,'Com a Facção da Cinza.'),(27.9,'Já tomaram duas das estradas'),(29.6,'que abastecem a capital.'),rate=98)
ry(294.78)
say('rei',31.91,38.76,(32.09,'Ontem, comprei de volta o trigo'),(34.45,'que roubaram dos meus próprios celeiros.'),(36.84,'Pelo triplo do preço.'),rate=98)
ry(305.59)
say('rei',38.92,44.64,(39.09,'As muralhas protegem a cidade.'),(41.56,'Não posso estendê-las até a última aldeia.'),rate=98,pause=.45)
say('rei',48.29,50.64,(48.49,'Preciso de heróis.'),rate=98)
ry(314.14)
say('coroa',.14,6.47,(.25,'Eu precisava ver o que faria'),(2,'com um homem vencido aos seus pés.'),(4.53,'Você o ajudou a se levantar.'),rate=96)
ry(325.1)
say('real2',7.48,11.46,(7.66,'Dos vinte que convoquei,'),(9.5,'quinze já lutam pelo inimigo.'),rate=98)
ry(332.54)
say('real2',11.47,15.03,(11.58,'Eles conhecem cada trilha, cada posto de guarda.'),rate=98)
ry(348.71,.83)
say('real2',15.39,23.16,(15.55,'Um deles me escreveu.'),(17.24,'Disse que ainda morreria por Valéris,'),(20.19,'mas que por mim nem voltaria a montar.'),rate=98)
ry(362.67,.6)
say('real2',24.93,29.08,(25.12,'É fácil falar de governo'),(26.9,'quando não se tem súditos.'),rate=98)
ry(377.48,1.32);ry(395.96,.49)
say('real2',29.44,34.17,(29.63,'Se a estrada da serra cair,'),(31.79,'nem a sua montanha estará a salvo.'),rate=98)
ry(412.18,.45)
say('coroa',43,45.32,(43.16,'Eu já tenho soldados.'),rate=96,pause=.15)
say('real2',37.96,46.98,(38.12,'Preciso de alguém que esses homens aceitem ouvir.'),(42.67,'Alguém que teve coragem de me dizer não.'),rate=98)
ry(431.23,1.42)
say('real3',.27,23.87,(.37,'Pois bem.'),(2.31,'Cem mil moedas de ouro!'),(5.45,'E terras aqui em Valéris, em seu nome.'),(9.41,'Para o seu refúgio,'),(11.21,'madeira de lei, ferro e pedra.'),(14.5,'Tudo por minha conta.'),(16.96,'Cumpra a sua parte e terá o bastante'),(20.13,'para erguer uma cidade inteira'),(21.88,'aos pés daquela montanha.'))
print(t)
subs.sort()
import json
json.dump(subs,open('subs.json','w'),ensure_ascii=False)
def tc(t):
 m,f=divmod(round(1000*t),1000);return '00:%02d:%02d,%03d'%(m//60,m%60,f)
with open('Coroa.srt','w') as f:
 for i,(l,r,n,w) in enumerate(subs):
  if i:assert l>=subs[i-1][1]-.001
  print(i+1,tc(l)+' --> '+tc(r),n+'\n'+w+'\n',sep='\n',file=f)
for n,at,points in [('mus0',0,[(0,.1),(1,1.3),(2.8,.73),(51,.78),(54.8,1.19),(57,.7),(79,.68),(85,.48),(92,.84),(142,.78),(147,1.15),(151,0)]),('mus1',147,[(0,0),(3,1.43),(6,.76),(47,.72),(60,.85),(83,.7),(86,1.5),(89,.7),(143,.73),(153,0)]),('mus2',293,[(0,0),(6,.7),(18,.67),(23,1),(28,.67),(35,1.06),(40,.76),(90,.68),(103,.83),(140,.72),(156,0)]),('mus3',435,[(0,0),(10,.68),(47,.65),(53,.96),(55,.68),(116,.73),(125,.63),(129,.96),(136,.78),(151,.94),(153,1.56),(156,1.6),(159,0)])]:
 a=wave(n)
 rms=np.sqrt(np.mean(a.reshape(-1,S,2)**2,axis=(1,2)))
 g=.021/np.maximum(.004,np.sqrt(np.convolve(rms**2,np.ones(7)/7,'same')))
 for i in range(len(rms)):
  time=np.arange(S)/S+i
  b=(at+i)*S
  mix[b:b+S]+=a[i*S:(i+1)*S]*(np.interp(time,*zip(*points))*np.interp(time,np.arange(len(g))+.5,g))[:,None]
for st in [0,9,24,40,51,69,84,115,133,146,481,497,576,588]:add('passos',st,35.1,39.9,-41,.57)
for st in [*range(0,150,6),481,495,514,574,586]:add('fx',st,13,20.45,-43,.98)
for st in [87,146,153,207,232,563]:add('passos',st,.12,4.08,-32,.23)
for st in [4,33,44.8,118,127,294,445.8,449,560]:add('fx',st,0,.87,-36,.11)
for st in [54.45,55,55.43]:add('fx',st,3.96,4.44,-28,.036)
for st in [12.6,16.95,36.8,53.3,78.1,486.65]:add('fx',st,30.1,30.95,-35,.057,113)
add('ruidos',62.6,36.4,40.88,-39,.78)
for j,st in enumerate(range(149,212,8)):add('amb',st,.1,9.75,-37 if j in (0,1) else -40,.96,101 if j%2 else 98)
add('ruidos',191.67,14,15.46,-32,.034)
add('ruidos',195.27,21.03,26.05,-33,.4)
add('ruidos',200.14,27.9,31.17,-35,.12)
for st in [96,195.27,249,294,332,347,498]:add('foley',st,.45,5.92,-36,.86)
for st in [231,310.95]:add('passos',st,5.05,8.1,-33,.06)
for st in [336,345]:add('amb',st,21.1,24.86,-37,.61)
add('amb',574,41,47.38,-40,.62)
mix[-S:]*=np.linspace(1,0,S)[:,None]
write('mix.wav',S,np.int16(np.tanh(mix)*31600))
