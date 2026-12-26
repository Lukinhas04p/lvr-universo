import numpy as np,scipy.signal as sg,scipy.io.wavfile as wav
from timeline import *
S=48000
def read(p):
 s,a=wav.read(p+'.wav');assert s==S
 return a.astype('f')/32768
def k(t):return round(t*S)
mix=np.zeros((k(161),2),'f')
def add(a,t,gain,fade=.06):
 x=a[:len(mix)-k(t)].copy()
 x*=gain/(np.max(np.abs(x))+.00001)
 l=min(len(x)//2,k(fade));x[:l]*=np.linspace(0,1,l)[:,None];x[-l:]*=np.linspace(1,0,l)[:,None]
 mix[k(t):k(t)+len(x)]+=x
m=read('score');n=read('32');g=read('guard');fx=read('40')
for p in [m,n,g,fx]:print(p.shape,p.min(),p.max())
t=np.arange(len(m))/S
m*=np.interp(t,[0,3,26,29,36,38,52,55,72,75,83,85,92,94,102,107,122,124,130,133,142,145],[0,.23,.25,.78,.65,.23,.37,.21,.21,.89,.89,.29,.26,.95,.8,.29,.26,.88,.52,.68,.47,0])[:,None]
add(m,0,.52);add(n[:k(25.7)],4,.68)
for a,b,at in [(0,5.45,54.9),(10.7,17.4,63.9)]:
 x=g[k(a*1.101):k(b*1.101)]
 if a>0:x=g[k(12.75):k(20.6)];at=64.5
 add(x,at,.71)
 for i in range(1,7):add(x,at+.085*i,.114*.65**(i-1))
def cue(t,a,b,l=.4,s=1):
 x=fx[k(a):k(b)]
 if s!=1:x=sg.resample_poly(x,100,round(s*100),axis=0)
 add(x,t,l,.4 if a>=35 else .025)
for p in [(32,.1,4.8,.34),(37,.4,4.7,.27),(45.9,10,12,.21),(47,5,9.8,.35),(51,20,22,.33),(54.8,5,9,.42,.76),(75,10,11.6,.22),(76.48,19.97,22.2,.68),(78.4,16.5,17.25,.54),(80,15.4,16.4,.36),(81.93,22.2,23.48,.58),(83.19,5,9,.6),(92.97,15.18,16.95,.43),(94.8,20,22,.5),(96.94,15.5,16.3,.55),(97,20,22.4,.67),(100.36,30,34.7,.52),(104,.1,4.8,.21,.8),(110,25,29.7,.15,.76),(122.94,25,29.8,.47),(123,20,22.1,.49,.73),(133,30,34.8,.38,.69),(136.4,22.2,24.7,.44),(139.2,30,34.7,.45,.9),(140.3,20,22,.53),(144.7,30,34.5,.78),(145,5,9,.71,.68),(149.3,35,39.97,.17,.85),(155.1,35.15,39.93,.11,.98),(159,20,21.9,.23,.85)]:cue(*p)
rng=np.random.default_rng(74)
for f,a,b,h in [(400,2,55,.062),(145,46,145,.05),(90,132,146,.23),(560,148,161,.037)]:
 x=sg.sosfilt(sg.butter(3,[42,f],fs=S,btype='band',output='sos'),rng.normal(size=(k(b-a),2)),axis=0)
 add(x,a,h,1.3)
for at in [75.6,78.4,79.2,81.7,82.6,93.6,94.8,96.7,100.35,128,129.5,143.9]:
 x=sg.sosfilt(sg.butter(2,1300,fs=S,output='sos'),rng.standard_normal((k(.54),2)),axis=0)
 add(x*np.hanning(len(x))[:,None]**3,at,.16)
from voz import dub
dub(mix,read,k,add,np)
wav.write('mix.wav',S,(np.tanh(mix*1.4)*31500).astype('int16'))
def stamp(t):
 return '00:%02d:%02d,%03d'%(t//60,t%60,round(t*1000)%1000)
with open('prod/Ryan.srt','w') as out,open('prod/Falas_Ryan.txt','w') as R:
 for i,(a,b,c,v) in enumerate(subs):
  out.write(f'{i+1}\n{stamp(a)} --> {stamp(b)}\n{v}\n\n')
  if c=='R': R.write(f'{stamp(a)[3:-1]} – {stamp(b)[3:-1]}    {v}\n\n')
