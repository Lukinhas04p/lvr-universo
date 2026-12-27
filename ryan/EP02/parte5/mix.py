import numpy as np
from scipy.io.wavfile import read,write
from scipy.signal import resample_poly, butter,sosfilt
from functools import lru_cache
S=48000;T=164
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
 if voice and n!='ryan':
  for lag,g in [(.085,.075),(.135,.036)]:
   k=v+int(lag*S);mix[k:k+len(a)]+=a*g
def say(n,start,l,r,*lines):
 role={'ryan':'RYAN','campeao':'CAMPEÃO','soldado':'SOLDADO','guarda':'SOLDADO','rei':'REI DE VALÉRIS'}[n]
 add(n,start,l,r,-21 if n not in ['guarda','soldado'] else -22,.018,100,True)
 for j,(t,words) in enumerate(lines):
  stop=lines[j+1][0] if j+1<len(lines) else r
  subs.append([start+t-l,start+stop-l,role,words])
def ry(*args):say('ryan',*args)
ry(.68,0,4.12,(.16,'Pode começar.'),(1.66,'Prometo que não vou sair muito daqui.'))
say('soldado',5.1,.18,3.78,(.32,'Aposto duas moedas que ele não dura três golpes.'))
say('rei',9.02,.17,2.28,(.27,'Comecem!'))
ry(15.92,4.12,10.47,(4.22,'[risada]'),(5.74,'Essa passou perto!'),(7.6,'Quer dizer… relativamente perto.'))
say('guarda',25.66,.16,3.24,(.35,'Já foram quatro. Vai contando as moedas.'))
ry(29,10.47,15.74,(10.6,'Você sempre anuncia seus golpes com o ombro'),(13.54,'ou hoje é uma ocasião especial?'))
say('rei',34.94,2.78,6.38,(2.9,'Pare de perseguir esse moleque!'),(4.89,'Feche a guarda!'))
ry(44.75,15.74,18.1,(15.82,'Olha só… aprendeu.'))
say('soldado',47.29,4.17,7.96,(4.4,'É impressão minha ou ele tá de olhos fechados?'))
say('guarda',51.02,3.86,7.77,(4.04,'Repara nos pés dele.'),(5.96,'Nem saiu do círculo.'))
say('campeao',55.19,.24,3.21,(.53,'Fique parado!'))
ry(58.48,18.1,25.55,(18.25,'[risada] Calma, homem!'),(20.76,'Quem recusou o jantar fui eu.'),(22.95,'Parece que foi você que ficou ofendido.'))
say('rei',66.55,6.73,11.21,(6.88,'Ele está rindo de você!'),(8.75,'Acabe com isso!'))
say('campeao',74.56,4.15,6.97,(4.48,'Agora eu te peguei!'))
ry(78.24,25.55,32.79,(25.72,'Hum… então era isso que estava preparando.'),(29.74,'Boa tentativa. De verdade.'))
ry(86.15,32.79,37.69,(32.94,'Lembra do que eu disse sobre a sua mão direita?'),(36.06,'Continua tensa.'))
ry(101.32,37.69,44.14,(37.81,'Pronto. Acabou.'),(39.92,'Se isso aqui fosse uma lâmina,'),(42.31,'você já estaria morto.'))
say('campeao',109.06,7.84,13.67,(8.09,'Eu me rendo.'),(10.75,'A vitória é sua.'))
ry(115.53,44.14,48.72,(44.26,'Pode se levantar.'),(45.76,'Não há vergonha alguma em perder uma luta.'))
ry(121.85,48.72,57,(48.89,'Agora… perder pra um graveto…'),(52.46,'Bom, essa parte eu deixaria de fora'),(55,'quando fosse contar a história.'))
say('soldado',131,8.73,14.02,(8.99,'Como é que eu vou explicar em casa'),(11.24,'que perdi meu soldo pra um graveto?'))
ry(138.05,57,62.62,(57.12,'Majestade…'),(58.4,'Acredito que seus homens tenham'),(60.53,'uma longa caminhada pela frente.'))
say('rei',145.46,15.26,18.83,(15.42,'Capitão, faça os homens voltarem.'))
ry(154.04,62.62,67.75,(62.73,'Ah, e pode ficar com o graveto.'),(65.77,'Tenho uma árvore inteira.'))
subs.sort()
import json
json.dump(subs,open('subs.json','w'),ensure_ascii=False)
def tc(t):
 m,f=divmod(round(1000*t),1000);return '00:%02d:%02d,%03d'%(m//60,m%60,f)
with open('Duelo.srt','w') as f:
 for i,(l,r,n,w) in enumerate(subs):
  if i:assert l>=subs[i-1][1]-.001
  print(i+1,tc(l)+' --> '+tc(r),n+'\n'+w+'\n',sep='\n',file=f)
# Música e ambiente
a=wave('score')
rms=np.sqrt(np.mean(a.reshape(-1,S,2)**2,axis=(1,2)))
g=.023/np.maximum(.0055,np.sqrt(np.convolve(rms**2,np.ones(7)/7,'same')))
for i in range(T):
 t=i+np.arange(S)/S
 gain=np.interp(t,[0,3,10.5,11.5,15,16,22,23,25,26,38,39,44,45,54,70,71,74,75,78,86,91,92,97,100,113,135,137,139,148,151,153,154,159,160,164],[0,.72,.75,1.55,1.43,.78,.72,1.5,1.45,.7,.75,1.58,1.63,.76,.77,.72,1.54,1.3,.68,.66,.75,.87,1.3,1.52,.95,.79,.67,1.05,.79,.78,1.53,1,.8,1,1.37,0])
 mix[i*S:(i+1)*S]+=a[i*S:(i+1)*S]*(np.interp(t,np.arange(len(g))+.5,g)*gain)[:,None]
for t in range(0,160,6):add('fx',t,13,20.4,-43 if t<100 else -40,.96)
for t in [1,102,119,135,155]:add('passos',t,35.1,39.9,-43,.6)
for t,v in [(11.07,-27),(21.75,-31),(38.2,-28),(52,-34),(69.91,-31),(90.83,-28),(97.05,-27),(119.7,-33),(148.89,-32)]:
 add('sfx',t,7,9.28,v,.1)
for t in [11.41,12.21,23.87,39.5,42.8,71.25,73.6,91.27,93.47,97.3,120,149,151]:
 add('passos',t,2.18,2.89,-28,.05,99)
for j,t in enumerate([13.31,14.55,22.75,24.22,39.04,40.36,41.4,43.46,57.48,61.13,64.41,71.38,72.33,73.31,77.51,91.74,93.03,95.63]):
 l,r=[(0,.67),(1.49,2.17),(3.33,3.98),(4.72,5.39)][j%4]
 add('sfx',t-.09,l,r,-29 if t in [61.13,64.41] else -24,.015,[103,87,100,92,108][j%5])
for t in [14.38,22.57,40,42.11,57.56,71.12,78,92,95.36,120.38,156.44]:
 add('sfx',t,20.59,21.36,-32,.074,110)
for t in [24.48,43.97,73.64]:add('sfx',t,13.56,16.18,-30,.017,94)
add('sfx',98.3,27.17,33.42,-30,.045)
add('passos',94.01,15.1,15.46,-27,.023)
add('passos',97.52,5.02,7.61,-28,.08,94)
add('fx',155.5,0,.81,-34,.1)
add('foley',149.25,2.8,9.45,-34,1)
mix[-S:]*=np.linspace(1,0,S)[:,None]
write('mix.wav',S,np.int16(np.tanh(mix)*31500))
