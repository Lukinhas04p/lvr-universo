# início e fim no arquivo original, entrada no corte
takes=[
(.10,3.04,37.72),(3.12,5.88,42.58),(5.99,9.56,47.43),
(9.71,13.46,61.08),(13.55,16.74,71.98),
(16.83,18.59,84.93),(18.68,20.99,87.89),(21.08,24.1,90.35),
(24.18,26,108.18),(26.08,29.12,111.24),(29.23,32.05,115.93),
(32.13,34.71,119.49),(34.8,37.98,130.03),(38.04,39.94,140.45)]
def dub(mix,read,k,add,np):
 voice=read('ryan')
 for a,b,t in takes:
  x=voice[k(a):k(b)]
  level=np.sqrt(np.mean(x*x))
  peak=min(.69,.112*np.max(np.abs(x))/level)
  if t>130:peak*=1.08
  add(x,t,peak,.035)
