from scipy.io.wavfile import read,write
from scipy.signal import butter,sosfilt
import numpy as np, re, json, math
from functools import lru_cache
S=48000
@lru_cache(12)
def wav(n):
 sr,a=read(n+'.wav'); assert sr==S,(n,sr)
 if a.ndim==1:a=np.repeat(a[:,None],2,axis=1)
 return a.astype(np.float32)/32768
a=open('silence.log').read()
ends=[float(x) for x in re.findall('silence_start: ([0-9.]+)',a)][1:]
starts=[float(x) for x in re.findall('silence_end: ([0-9.]+)',a)][:len(ends)]
# raw voice clauses, original take at 100% speed.
R=[
(0,0,"Uma oferta bastante generosa, Majestade.",1),(1,1,"Admito que conseguiu despertar meu interesse.",1),
(2,3,"Muito bem. Temos um acordo.",3),(4,4,"Mas eu também tenho algumas condições.",3),
(5,6,"Aceito missões, desde que tenha liberdade para decidir como executá-las.",3),(7,7,"Nunca fui muito bom em obedecer.",1),
(8,8,"Capitão?",1),(9,9,"Espero que não esteja pensando em colocar um exército inteiro sob meu comando.",3),
(10,12,"Prefiro um grupo pequeno, com pessoas competentes e de minha confiança.",5),
(13,15,"Um homem preparado vale mais do que cem que precisam receber ordens para pensar.",5),
(16,17,"Excelente. Parece que finalmente encontramos algo em que concordamos.",6),
(18,20,"Agora, se me permite, tenho assuntos de extrema importância para resolver.",1),
(21,21,"Preciso encontrar uma taverna.",3),
(22,23,"Um hidromel, por gentileza. Do melhor que tiver.",10),
(24,25,"Até agora, estava esperando apenas uma bebida.",14),(26,26,"Mas confesso que a noite acaba de ficar mais interessante.",15),
(27,27,"Ryan. Ryan Lincon.",14),(28,28,"E qual seria o nome da responsável pelo melhor atendimento de Valéris?",15),
(29,30,"Costuma fazer tantas perguntas aos seus clientes ou devo me sentir privilegiado?",14),
(31,32,"Perigoso, eu? Que injustiça.",14),(33,35,"Estou sentado, pagando minhas bebidas e apreciando uma ótima companhia.",17),
(36,37,"A propósito, você sempre trabalha até tão tarde?",15),
(38,38,"Seria uma pena terminar uma noite tão agradável sem conhecer um pouco mais sobre você.",17),
(39,40,"Ora, cavalheiros… há tantas mesas disponíveis.",21),(41,41,"Por que escolheram justamente a minha?",21),
(42,42,"Não estou procurando confusão.",21),(43,43,"Hoje foi um dia surpreendentemente produtivo.",20),
(44,45,"Olhe, estou tentando causar uma boa impressão.",21),(46,46,"Vocês poderiam colaborar.",21),
(47,47,"Ah… meu hidromel.",23),(48,48,"Agora ficou pessoal.",24),
(49,50,"Vamos, um de cada vez.",25),(51,51,"Tenham um pouco de consideração pelo mobiliário.",26),
(52,53,"Por favor, cuidado com a mesa!",27),(54,54,"Eu ainda pretendo sair daqui com dinheiro suficiente para outra bebida.",28),
(55,55,"Costumam ser sempre tão hospitaleiros por aqui?",31),
(56,57,"Quanto aos estragos, pode acrescentar à minha conta.",33),(58,58,"Recentemente consegui um emprego.",33),
(59,60,"Então… onde estávamos antes dessa pequena interrupção?",34),
(61,63,"Sua casa? Bem, seria indelicado da minha parte recusar um convite tão gentil.",36),
(64,65,"Ah… que noite interessante.",39),(66,67,"Bom… chega de diversão.",40),(68,68,"É hora de agir.",41)]
# Each turn's subtitle and panel follow the actual measured phrases.
groups=[(0,1),(2,3),(4,5),(6,7),(8,8),(9,9),(10,10),(11,11),(12,12),(13,13),(14,15),(16,17),(18,18),(19,20),(21,21),(22,22),(23,24),(25,26),(27,28),(29,29),(30,30),(31,32),(33,34),(35,35),(36,37),(38,38),(39,39),(40,40),(41,41),(42,42)]
t=0;subs=[];clips=[];shots=[];marks={}
def shot(n,dt=0,kind='auto'):
 global t;shots.append([round(t+dt,3),n,kind])
def wait(d,n=None,kind='auto'):
 global t
 if n is not None:shot(n,kind=kind)
 t+=d
def insert(n,l,r,entries,panels,space=.38):
 global t
 l=max(0,l);clipstart=t
 clips.append((n,t,l,r,-20.3))
 for (a,b,s),p in zip(entries,panels):
  start=t+a-l; end=t+b-l
  if start>t+.12:shots.append([round(start-.1,3),p,'auto'])
  else:shot(p)
  subs.append([round(start,3),round(end+.10,3),{'ryan':'RYAN','rei':'CALEAN','bar':'LYSANDRA'}[n],s])
 t+=r-l+space
def ryan(g,space=.38):
 i,j=groups[g];r=R[i:j+1]
 e=[(starts[a],ends[b],s) for a,b,s,p in r]
 insert('ryan',e[0][0]-.10,e[-1][1]+.15,e,[p for a,b,s,p in r],space)
def king(l,r,es,ps,space=.4): insert('rei',l,r,es,ps,space)
def bar(l,r,es,ps,space=.4): insert('bar',l,r,es,ps,space)
wait(2.6,43);ryan(0);ryan(1)
king(.26,2.52,[(.37,1.01,'Condições?'),(1.89,2.38,'Eu o escuto.')],[4,2])
ryan(2)
king(3.94,12.40,[(4.06,6.5,'Cada capitão de Valéris recebe sua missão.'),(7.27,9.57,'A maneira de cumpri-la cabe a ele.'),(10.91,12.26,'Você também será um capitão.')],[2,4,2])
ryan(3);ryan(4);ryan(5)
king(13.62,16.94,[(13.74,15.25,'Escolha poucos homens, então.'),(15.63,16.78,'Contanto que sejam capazes.')],[2,4])
wait(.55,6)
king(18.33,23.83,[(18.45,19.32,'Terá essa liberdade.'),(20.01,21.74,'Os recursos estarão à sua disposição.'),(22.47,23.67,'Parta quando estiver pronto.')],[2,5,6])
ryan(6);ryan(7);wait(1.0,4);ryan(8)
wait(2.7,7);marks['tavern']=t;wait(3.0,8);wait(3.2,9);wait(2.0,10)
ryan(9)
bar(.21,3.85,[(.32,1.65,'O melhor da casa.'),(2.22,3.70,'Você está esperando alguém?')],[11,12])
ryan(10)
bar(5.09,8.80,[(5.22,8.63,'Você fala assim com todas as mulheres que servem hidromel?')],[13])
ryan(11)
bar(9.89,11.63,[(10.02,11.48,'Meu nome é Lysandra.')],[16])
ryan(12)
bar(14.80,19.06,[(14.94,18.93,'Só faço perguntas aos sujeitos que parecem esconder uma boa história.')],[13])
bar(20.24,21.98,[(20.37,21.83,'Você parece perigoso.')],[16])
ryan(13);ryan(14)
bar(23.03,25.92,[(23.17,24.81,'Até o último cliente ir embora.'),(25.39,25.76,'Por quê?')],[13,16])
ryan(15);wait(1.5,16);marks['arrive']=t;wait(2.25,19);wait(2.0,20)
bar(27.02,31.80,[(27.14,29.38,'Roderic, deixe o rapaz em paz.'),(29.85,31.63,'Ele está pagando pela bebida.')],[11,20])
ryan(16);wait(1.5,19);ryan(17);wait(1.0,20);ryan(18);marks['spill']=t;wait(1.0,22);wait(1.4,23);ryan(19);wait(.65,24);ryan(20);marks['fight']=t
wait(.7,25,'action');wait(.65,26,'hit');wait(.95,27,'action');wait(.7,25,'action')
ryan(21);wait(.6,26,'hit');wait(.75,27,'action');wait(.55,28,'hit')
ryan(22);wait(.65,28,'hit');wait(.7,30,'action');wait(.8,29,'action');wait(1.1,30,'hit')
marks['fightend']=t
bar(32.89,35.64,[(33.01,33.97,'Pelos deuses!'),(34.46,35.50,'Minha taverna!')],[32,31])
bar(36.80,41.57,[(36.93,41.41,'Você acabou com três homens sem derrubar a própria cadeira.')],[32])
ryan(23);ryan(24)
bar(42.69,45.48,[(42.83,43.60,'Emprego?'),(44.13,45.33,'Espero que pague bem.')],[32,34]);ryan(25)
bar(46.65,51.36,[(46.78,47.80,'Estou fechando.'),(48.27,49.64,'Minha casa fica logo ali.'),(50.37,51.2,'Quer me acompanhar?')],[34,35,36])
ryan(26)
marks['night']=t
wait(3.6,35);wait(2.7,36);wait(2.8,37);marks['dawn']=t
wait(4.2,38);wait(2.0,39);ryan(27);ryan(28);wait(.9,42);ryan(29);wait(4.3,42);marks['credits']=t
wait(9.0,0);T=math.ceil(t);marks['end']=T
mix=np.zeros((T*S,2),np.float32)
def add(n,at,l,r,db,fade=.07,outfade=None):
 data=wav(n)[round(l*S):round(r*S)].copy();v=round(at*S);data=data[:len(mix)-v]
 if len(data)==0:return
 rms=np.mean(data**2)**.5
 data*=10**(db/20)/(rms+1e-7)
 f=min(int(fade*S),len(data)//2);e=min(int((outfade if outfade is not None else fade)*S),len(data)//2)
 if f:data[:f]*=np.linspace(0,1,f)[:,None]
 if e:data[-e:]*=np.linspace(1,0,e)[:,None]
 mix[v:v+len(data)]+=data
for n,at,l,r,db in clips:
 add(n,at,l,r,db,.04)
 # mild matched room reflection
for i in range(len(shots)-1):
 pass
# score and environment
tb=marks['tavern'];fight=marks['fight'];night=marks['night'];dawn=marks['dawn']
add('palace',0,54,54+tb+1,-35,1.4,2.1)
for at in np.arange(tb,night-1,120):
 dur=min(130,night-at+1)
 add('taberna',at,0,dur,-33,1.3,1.5)
for at in np.arange(tb,night-1,30):
 dur=min(35,night-at)
 add('ambiente',at,0,dur,-39,1.0,1.4)
add('ambiente',marks['spill']-.1,38,41.5,-29,.12,.4)
add('briga',fight,0,min(32,marks['fightend']-fight+1),-26,.08,.4)
add('ending',night,95,95+min(45,T-night),-31,1.7,3)
add('passos',night,0.1,4,-36,.25)
add('passos',dawn-1,35,40,-40,1)
mix[-S:]*=np.linspace(1,0,S)[:,None]
write('mix.wav',S,np.int16(np.tanh(mix)*32000))
json.dump(subs,open('subs.json','w'),ensure_ascii=False,indent=2)
json.dump(shots,open('shots.json','w'),ensure_ascii=False,indent=2)
json.dump(marks,open('marks.json','w'),indent=2)
def stamp(s):
 m=round(s*1000);h,m=divmod(m,3600000);mi,m=divmod(m,60000);se,m=divmod(m,1000);return f'{h:02}:{mi:02}:{se:02},{m:03}'
with open('Final.srt','w') as f:
 for i,(l,r,n,w) in enumerate(subs,1):f.write(f'{i}\n{stamp(l)} --> {stamp(r)}\n{n}: {w}\n\n')
print('duration',T,marks)
