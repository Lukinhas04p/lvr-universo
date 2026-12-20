import numpy as np,scipy.signal as s,scipy.io.wavfile as w
R=48000;N=53*R;pi=np.pi;t=np.arange(N)/R;g=np.random.default_rng(414)
def fade(a,b):return np.clip((t-a)/(b-a),0,1)
def noise(l,h):
 z=s.sosfilt(s.butter(2,[l,h],fs=R,btype='band',output='sos'),g.normal(size=N));return z/z.std()
def signal(at,z,pan=0,echo=False):
 j=int(round(at*R));n=min(len(z),N-j)
 if n<1:return
 track[j:j+n,0]+=z[:n]*(1-pan)**.5;track[j:j+n,1]+=z[:n]*(1+pan)**.5
 if echo:signal(at+.153,z*.183,-pan);signal(at+.291,z*.086,pan)
def hit(at,f,vol,d,pan=0,texture=None,echo=False):
 u=t[:int(R*d*6)]
 y=texture[g.integers(0,R):][:len(u)] if texture is not None else np.sin(2*pi*f*u)
 signal(at,y*np.exp(-u/d)*vol*np.clip(u*830,0,1),pan,echo)
track=np.zeros((N,2));breeze=noise(80,550);cloth=noise(260,1700);grit=noise(550,4900);low=noise(55,250)
def rush(at,d,vol,src,pan=0):
 n=int(d*R);j=g.integers(0,R*4);signal(at,src[j:j+n]*np.sin(pi*np.arange(n)/n)**2*vol,pan)
for i in [-1,1]:
 signal(0,(breeze*.009+noise(250,1800)*.003)*(.77+.19*np.sin(t*1.5+i)+.88*fade(45,47)),i*.64)
# Ondas distantes da feira, sem palavras.
for j in range(195):
 a=g.uniform(2.4,45);d=g.uniform(.26,1.16);v=g.uniform(114,298);u=t[:int(R*d)]
 phase=np.cumsum(v*(1+.062*np.sin(u*11+j)+.04*np.cos(u*26)))*2*pi/R
 env=np.sin(u*pi/d)**2*(.55+.4*np.sin(u*22+j))
 z=sum(np.sin(phase*k)/k for k in range(1,6))
 signal(a,.0064*z*env*(1 if a<22 else .55 if a<34 else .21),g.uniform(-.88,.88))
for at in [.56,.84,1.18,2.47,2.76,5.91,6.34,15.11,18.66,25.95,28.65,32.91]:
 u=t[:int(R*.22)];f=g.uniform(1800,2800)+560*np.sin(u*19)+177*np.cos(54*u)
 signal(at,.026*np.sin(np.cumsum(f)*2*pi/R)*np.sin(pi*u/.22)**2,g.uniform(-.9,.9))
for a in np.arange(3.12,8.38,.5).tolist()+[8.7,9.37,10.07,13.89,21.84,22.48,22.96,23.44,23.94,25.15,25.79,26.5]:
 hit(a,89,.096,.049);hit(a,0,.069,.044,texture=low);hit(a+.012,0,.036,.049,texture=grit);rush(a-.087,.25,.012,cloth)
for a in [14.82,15.11,15.39,15.65]:
 hit(a,152,.043,.046,.42);hit(a,0,.027,.035,.42,grit)
for a,d in [(2.8,.52),(5,.91),(6.32,.44),(8.57,.48),(9,.59),(10.41,.36),(13.41,.78),(16.33,.41),(16.9,.36),(17.29,.34),(18.65,.38),(19.49,.37),(21.65,.76),(24,.68),(27,.46),(31,.48),(35.3,.46),(39.2,.6)]:
 rush(a,d,.033,cloth)
for a,v,p in [(11.947,.14,.43),(12.323,.081,.17),(12.55,.044,.05),(12.79,.028,0)]:
 hit(a,158,v,.039,p);hit(a,0,v*.49,.037,p,cloth)
rush(12.31,.9,.015,breeze)
for a in [47.22,48.11,49.18]:
 hit(a,123,.24,.135,echo=True);hit(a,0,.13,.085,texture=low,echo=True);hit(a,.0,.045,.022,texture=cloth,echo=True)
hit(50.02,54,.17,.61,echo=True)
fx=track;track=np.zeros_like(fx)
def note(a,f,d,v,p):
 u=t[:int(d*R)];amp=np.sin(np.minimum(u*12,1)*pi/2)*np.exp(-3.5*u/d)*np.minimum(1,(d-u)*5)
 z=sum(np.sin(2*pi*u*f*k+.003*np.sin(u*17))*amp**(1+k*.16)/k**1.34 for k in [1,2,3,4])
 signal(a,z*v,p,True)
for j,b in enumerate([146.83,130.81,98,110,146.83,174.61,130.81,110,146.83,130.81,98]):
 a=.2+2*j;note(a,b,3.32,.048,-.22)
 for i,r in enumerate([1.5,2,2.5 if j%4 in [1,3] else 2.4,2]):
  note(a+i*.5,b*r,1.78,.022+(i==1)*.009,.22)
for i,f in enumerate([587.33,659.26,698.46,880,783.99,659.26,587.33,523.25,440,392,440,523.25,587.33]):note(13.75+i*.625,f,1.81,.022,.24)
for at,f,d in [(0,73.41,9),(7,55,8),(14,73.41,9),(21,65.4,8),(25,55,10),(29,73.41,10),(33,55,15),(38,58.27,10),(43,110,5),(49.78,73.41,4)]:
 u=t[:int(R*d)]
 for m in [1,1.5,2.005,3]:
  z=np.sin(2*pi*u*f*m+.26*np.sin(u*4))*np.sin(pi*u/d)**.8*.036/m
  signal(at,z,g.uniform(-.6,.6))
for a,f in [(28,440),(31,392),(34,349.23),(39,293.66),(42,277.18),(50,293.66),(50.6,440)]:
 note(a,f,2.9,.019,.12)
music=track;env=(fade(0,.6)*fade(53,52.09))[:,None]
for n,b in [('ambiente',fx),('musica',music),('mix',fx+music)]:w.write('ep/'+n+'.wav',R,(np.tanh(b*2.55)*env*31300).astype('int16'))
