import numpy as np, scipy.signal as sg, scipy.io.wavfile as wav
R=48000;N=21*R;t=np.arange(N)/R;g=np.random.default_rng(317);pi=np.pi
def noise(a,b):
 z=sg.sosfilt(sg.butter(2,[a,b],fs=R,btype='band',output='sos'),g.normal(size=N));return z/z.std()
def env(a,b):return np.clip((t-a)/(b-a),0,1)
def tone(f):return np.sin(t*2*pi*f)
amb=noise(70,400)*(.013+.004*np.sin(3*t))+.003*noise(500,3000)+.014*tone(79.3)
score=sum(np.sin(2*pi*t*f+.73*np.sin(t*1.7))*v for f,v in [(55,.061),(82.41,.046),(110.25,.037),(164.8,.016),(220.8,.01)])*(.5+.45*env(4,12))
score+=.025*(tone(231)+tone(232))*env(6,12)*env(13,11.9)+.018*(tone(261.63)+tone(329.63))*env(13,17)
fx=t*0;metal=noise(840,6800);stone=noise(60,350)
def hit(track,at,amp,freq,d,texture=None):
 j=round(at*R);n=min(N-j,int(d*R*7));u=t[:n]
 track[j:j+n]+=amp*np.exp(-u/d)*(np.sin(2*pi*freq*u) if texture is None else texture[j:j+n])*np.minimum(1,u*700)
for x in np.arange(2,6,.5):
 hit(fx,x,.18,78,.063);hit(fx,x,.065,0,.074,stone);hit(fx,x+.033,.04,0,.065,metal)
 for f in [821,1164,2907]:hit(fx,x+.037,.014,f+g.uniform(-50,50),.077)
for a in [6.31,7.11,8.04]:
 hit(fx,a,.32,116,.123);hit(fx,a,.096,0,.08,stone);hit(fx,a+.02,.055,572,.22);hit(fx,a,.085,0,.024,metal)
 for h in [1,2,3]:
  hit(fx,a+.124*h,.1/h,143,.095);hit(fx,a+.131*h,.021/h,854,.16)
for a in [10.94,12.34,13.35,14.23,14.99]:
 hit(fx,a,.29,58,.124);hit(fx,a+.158,.18,75,.078)
for a,w in [(8.98,.185),(15.84,.26),(17.414,.137),(18.47,.14)]:
 fx+=np.exp(-((t-a)/w)**2)*(.058*noise(120,930)+.017*metal)
for a in [17.49,18.52]:
 for f in [48,72,118,1672,2614]:hit(fx,a,.167 if f<200 else .027,f,.51)
 hit(fx,a,.126,0,.26,stone)
score+=env(18.45,18.56)*(.067*tone(73.42)+.058*tone(146.8)+.025*tone(220.0)+.021*tone(349.228))
mix=0
for i,(name,a) in enumerate([('Ambiente',amb),('Trilha',score),('Efeitos',fx)]):
 a=a*env(0,.43)*env(21,19.45)*(1-.89*env(10.4,10.7)*env(11.3,10.96))
 z=np.stack([a+.084*np.roll(a,4531),a+.093*np.roll(a,6897)],axis=1)
 mix+=z
 wav.write('../som/'+name+'.wav',R,(np.clip(z,-1,1)*31000).astype('int16'))
wav.write('cache/mix.wav',R,(np.tanh(1.66*mix)*30200).astype('int16'))
