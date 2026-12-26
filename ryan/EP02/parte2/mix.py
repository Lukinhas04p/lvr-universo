import numpy as np,scipy.io.wavfile as wav,scipy.signal as sg
S=48000
def read(f):return wav.read(f+'.wav')[1].astype('f')/32768
def k(t):return round(t*S)
m=read('score');fx=read('fx');birds=read('old')
mix=np.zeros_like(m)
def add(x,t,vol,fade=.12):
 y=x.copy()[:len(mix)-k(t)];y*=vol/(np.max(np.abs(y))+.000001)
 l=min(k(fade),len(y)//2)
 y[:l]*=np.linspace(0,1,l)[:,None];y[-l:]*=np.linspace(1,0,l)[:,None]
 mix[k(t):k(t)+len(y)]+=y
add(m,0,.55,1.1)
def put(x,a,b,t,l,fade=.12,rate=1):
 y=x[k(a):k(b)]
 if rate!=1:y=sg.resample_poly(y,100,round(rate*100),axis=0)
 add(y,t,l,fade)
for t,v,r in [(0,.12,.96),(16,.06,.84),(87,.07,1),(100,.08,.72),(110,.064,1.1),(135,.04,.83)]:put(birds,35.15,39.9,t,v,.6,r)
for a,b,t,v,r in [(0,3.9,0,.19,1),(1.1,2.9,6,.09,.82),(4,5.4,42,.056,1.25),(0,.82,48,.13,1.4),(4,4.4,49,.09,1),(1,2,59,.15,1.3),(.15,.8,60,.18,1.5),(0,1,67,.08,1.3),(8,11.8,76,.105,1.03),(24,30,112.9,.21,1),(29,31,121,.17,.85),(30,31,133.9,.15,1),(0,2,137,.08,.88)]:put(fx,a,b,t,v,.045,r)
for t in [85,91,97,103,109,115,121,127,133,139,145,151]:put(fx,13,20.5,t,.13 if t<104 else .042,1.45)
for t in [132,136,140,144,148,152]:put(fx,31.15,36,t,.047,.84)
for t in [115.1,115.63,116.15,117.17,117.64]:
 put(fx,3.96,4.39,t,.29,.02,1.2)
mix[-k(2):]*=np.linspace(1,0,k(2))[:,None]
wav.write('mix.wav',S,(np.tanh(mix*1.3)*31000).astype('int16'))
