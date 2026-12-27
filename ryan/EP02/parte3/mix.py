import numpy as np
from scipy.io.wavfile import read,write
from scipy.signal import resample_poly, butter,sosfilt
from functools import lru_cache
S=48000;T=168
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
 if voice and 41<start<130:
  for lag,g in [(.067,.075),(.099,.046),(.17,.032),(.28,.018)]:
   k=v+int(lag*S);mix[k:k+len(a)]+=a*g
def say(n,start,l,r,*lines):
 name,speed={'nar':('NARRADOR',100),'men':('MENSAGEIRO',104),'coroa':('REI DE VALÉRIS',89),'knight':('CAPITÃO',100)}[n]
 add(n,start,l,r,-21,.028,speed,True)
 def time(t):return start+(t-l)*100/speed
 for i,(t,words) in enumerate(lines):
  subs.append([time(t),time(lines[i+1][0] if i+1<len(lines) else r),name,words])
say('nar',6.6,.25,5.1,(.44,'Em Terras Eternas, até quem nunca viu Valéris'),(3.29,'conhece a sua moeda.'))
say('nar',11.68,5.21,10,(5.4,'A cada maré, o porto recebia'),(7.58,'sal, seda e especiarias.'))
say('nar',16.5,10.1,15.67,(10.3,'Ao meio-dia, já se podia atravessar a praça'),(13.25,'sem pôr os pés no chão.'))
say('nar',22,15.73,19.41,(15.96,'Bastava que a multidão escolhesse o rumo.'))
say('nar',25.73,19.65,24.89,(19.9,'De cada carga que passava pelos portões,'),(22.67,'o rei recebia uma parte.'))
say('nar',31,24.98,29.85,(25.15,'Com o ouro, ergueu a fortaleza mais alta do reino.'))
say('nar',36.2,29.98,33.7,(30.15,'Depois, mandou elevar o trono.'))
say('men',43,.3,5.8,(.5,'Majestade!'),(1.87,'Dizem no cais que um rapaz loiro'),(3.52,'venceu o guardião de Valnorath!'))
say('coroa',48.9,.22,6.65,(.4,'No cais, um peixe ganha um palmo'),(2.65,'a cada vez que muda de boca.'),(5,'Quem viu o combate?'))
say('men',56.35,6.24,10.88,(6.44,'Meu irmão, senhor.'),(8,'Ele levou o rapaz de barco até a garganta.'))
say('men',60.85,10.9,15.65,(11,'Na volta, ouviu um estrondo.'),(13.41,'Abriu-se uma fenda na encosta.'))
say('men',65.5,15.7,21.33,(15.91,'Pela fenda, viu o loiro de pé,'),(18.72,'e o guardião caído aos pés dele.'))
say('coroa',71.28,6.72,8.78,(6.95,'E viu o rapaz sair?'))
say('men',73.95,21.68,26.46,(21.9,'Não, senhor.'),(23.34,'A montanha desabou logo depois.'))
say('men',79.25,26.7,30.82,(26.86,'Mas ontem o mesmo rapaz voltou ao cais.'))
say('men',83.35,30.87,34.97,(31,'Foi pagar a travessia.'),(32.63,'Meu irmão tinha levado ele a crédito.'))
say('coroa',88,8.91,15.27,(9.23,'Escapa de uma montanha'),(10.69,'e volta pra acertar uma dívida.'),(13,'Isso, sim, me custa acreditar.'))
say('coroa',95.56,15.32,17.45,(15.55,'Que brasão ele usava?'))
say('men',98.28,35.76,40.54,(35.97,'Uma árvore dentro de um círculo, senhor.'),(38.76,'Ele trazia no peito.'))
say('coroa',103.35,19.14,27.6,(19.37,'Capitão, leve o barqueiro aos ourives.'),(22.73,'Que ele desenhe o que viu.'),(24.82,'E descubra quem ainda usa esse selo.'))
say('knight',113.35,.24,3.96,(.4,'Devo trazê-lo sob escolta, majestade?'))
say('coroa',117.2,29.06,35.5,(29.24,'Se eu quisesse um prisioneiro, mandaria a guarda.'),(33.14,'Convide-o para a minha mesa.'))
say('coroa',124.46,35.58,41.14,(35.83,'Quero saber como ele venceu.'),(38.1,'E se há mais alguém capaz de fazer o mesmo.'))
say('knight',136.4,4.26,8.84,(4.43,'O velho ourives reconheceu a árvore'),(6.86,'das Ruínas do Círculo.'))
say('knight',141,8.87,12.88,(9,'Disse que o caminho começa aqui.'),(11.12,'Por onde se sobe?'))
say('knight',158,13.71,17.12,(13.93,'Venho em nome do rei de Valéris.'))
say('knight',162.1,18.95,22.66,(19.13,'Foi você que venceu o guardião de Valnorath?'))
import json
json.dump(subs,open('subs.json','w'),ensure_ascii=False)
def tc(t):
 m,f=divmod(round(1000*t),1000);return '00:%02d:%02d,%03d'%(m//60,m%60,f)
with open('Valeris.srt','w') as f:
 for i,(l,r,n,w) in enumerate(subs):
  if i:assert l>=subs[i-1][1]-.001
  print(i+1,tc(l)+' --> '+tc(r),n+'\n'+w+'\n',sep='\n',file=f)
add('amb',10.5,.1,9.8,-36,1.2);add('amb',19,.1,9.6,-37,1.5)
add('passos',39.9,0,4.99,-28,.1,121);add('passos',35.25,5.03,8,-32,.07)
add('amb',58.4,40,45,-38,.6);add('amb',62.25,20,22.7,-33,.16);add('amb',75.2,20,25,-28,.27)
add('amb',79.4,.2,8,-40,1)
add('amb',131,.1,8,-37,.7)
for t in [131.3,145.6,148.1]:
 for j in range(4):add('passos',t+j*.55,2.24,3.1,-30,.09,130+j*3)
add('amb',135.2,42.4,49.6,-39,.8);add('amb',148.1,39.94,48,-33,.65);add('amb',155.1,42.1,49.8,-37,1)
add('passos',153.4,.1,4.8,-30,.18)
m=wave('music');g=np.interp(np.arange(len(m))/S,[0,1,5,6.7,32,36,39,42,44,59,76,96,109,117,125,130,132,136,144,146,154,159,165,166,167.95],[0,1,1,.39,.42,.45,.45,.95,.45,.49,.42,.4,.44,.41,.36,.29,.9,.29,.28,.91,.85,.39,.34,.7,0])
mix+=m*g[:,None]*.061/np.mean(m**2)**.5
write('mix.wav',S,np.int16(np.tanh(mix)*31200))
