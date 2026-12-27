"""音楽と効果音を波形計算だけで作る。usage: python sound.py out.wav"""
import numpy as np, sys
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
SR=48000; D=24.0; N=int(SR*D); rng=np.random.default_rng(3); L=np.zeros(N+SR*6); R=L.copy(); wet=np.zeros((2,len(L)))
def put(x,t,g=1,pan=0,rv=.3):
    i=int(t*SR); x=x[:max(0,len(L)-i)]; a=(pan+1)*np.pi/4
    for k,(B,c) in enumerate(((L,np.cos(a)),(R,np.sin(a)))): B[i:i+len(x)]+=x*g*c; wet[k,i:i+len(x)]+=x*g*c*rv
f=lambda m:440*2**((m-69)/12)
T=lambda d:np.arange(int(d*SR))/SR
def filt(x,lo=None,hi=None):
    if hi: x=sosfilt(butter(2,hi,'low',fs=SR,output='sos'),x)
    if lo: x=sosfilt(butter(2,lo,'high',fs=SR,output='sos'),x)
    return x
def box(m,d=2.6):   # オルゴール
    t=T(d); w=f(m)*2*np.pi*t; return (np.sin(w)*np.exp(-t*2.4)+.35*np.sin(w*3.01)*np.exp(-t*6)+.16*np.sin(w*5.43)*np.exp(-t*13))*np.minimum(1,t/.002)
def strings(m,d,a=.5):
    t=T(d+.8); x=np.zeros_like(t)
    for q in(-.09,-.03,.04,.1): p=2*np.pi*f(m+q)*t+.004*f(m)/5*np.sin(2*np.pi*5.2*t+q*30)+q*50; x+=sum(np.sin(k*p)/k**1.35 for k in range(1,9))
    return filt(x/4,hi=3800)*np.minimum(1,t/a)*np.clip((d+.8-t)/.8,0,1)
def bell(m,d=5):
    t=T(d); return sum(a*np.sin(2*np.pi*f(m)*r*t)*np.exp(-t*k) for r,a,k in((.5,.5,.7),(1,1,.9),(1.19,.55,1.3),(1.5,.35,1.6),(2,.5,2),(2.74,.25,3),(4.07,.12,5)))*np.minimum(1,t/.003)
def noise(d): return rng.standard_normal(int(d*SR))
# 風
w=noise(D); w=filt(w,180,700); e=np.interp(np.arange(N)/SR,[0,1.5,12,14.9,16,24],[0,1,1,.5,.25,.2])*(.75+.25*np.sin(np.arange(N)/SR*1.3)); put(w*e,0,.055,-.3,.2); put(np.roll(w,9999)*e,0,.055,.3,.2)
# 足音 (雪)
for k in range(8): 
    d=T(.17); x=filt(noise(.17),700,4200)*np.exp(-d*22)*(1+.8*np.sign(np.sin(d*760))); put(x,.2+k*.449,.05,-.3+k*.05,.1)
# 静かな前半: イ短調のオルゴール
for t,m in((.5,76),(1.1,72),(1.7,69),(2.9,74),(3.5,71),(4.9,72),(5.5,76),(6.1,81),(7.3,79),(7.9,76),(8.9,77),(9.5,76),(10.1,72),(10.9,74),(11.4,76)): put(box(m),t,.13,.15*np.sin(m),.6)
for t,d,ms in((2.0,2.6,(45,57)),(4.6,3.8,(41,53,60)),(8.5,3.4,(38,53,57)),(11.9,2.8,(40,52,56,59))): [put(strings(m,d,1.0),t,.045,(-1)**k*.35,.5) for k,m in enumerate(ms)]
# フクロウ
for t,d in((8.8,.18),(9.06,.42)): q=T(d); put(np.sin(2*np.pi*(390-40*q/d)*q)*np.sin(np.pi*q/d)**.7,t,.10,.35,.5)
for t in(9.95,10.12): q=T(.1); put(filt(noise(.1),500,2500)*np.sin(np.pi*q/.1),t,.06,.35)
# ともれ! 盛り上げ
q=T(2.6); u=q/2.6; put(filt(noise(2.6),900,7000)*u**3,12.3,.10,0,.4)
for k in range(14): put(box(64+[0,4,7,12][k%4]+12*(k//8),1.2),12.6+2.2*(k/14)**.75,.03+.006*k,(-1)**k*.4,.5)
q=T(.7); put(filt(noise(.7),200,2600)*np.exp(-q*5)*np.minimum(1,q/.04),12.95,.14,.2)   # 炎
# 点灯
q=T(1.8); put(np.sin(2*np.pi*(46*q+30*(1-np.exp(-q*9))/9))*np.exp(-q*2.6),14.85,.5,0,.3); put(filt(noise(2.5),2500)*np.exp(-T(2.5)*2.2),14.85,.05,0,.7)
for k,t in enumerate(14.95+2.0*np.linspace(0,1,17)**.8): q=T(.05); put(np.sin(2*np.pi*(1900+130*(k%5))*q)*np.exp(-q*90),t,.10,-.8+1.6*((k*7)%17)/16,.4)
# 後半: ハ長調 F-G-Em-Am-F-G-C
bt=.6; t0=14.9
for k,(ch,b) in enumerate((((60,64,67,72),36),((59,62,67,74),43),((60,64,69,76),45),((57,60,65,72),41),((59,62,67,74),43),((60,64,67,76),36))):
    t=t0+k*2*bt*1.06; d=1.27 if k<5 else 2.6; [put(strings(m,d,.12),t,.062,(-1)**j*.45,.6) for j,m in enumerate(ch)]; put(strings(b,d,.05),t,.13,0,.2); put(strings(b+12,d,.05),t,.08,0,.3)
    for j in range(4 if k<5 else 1): put(box(ch[j%4]+12,1.6),t+j*.318,.07,(-1)**j*.5,.6)
for t,m,d in((14.9,79,.9),(15.86,76,.3),(16.17,79,1.2),(17.44,84,.9),(18.4,83,.3),(18.72,81,1.2),(19.99,83,.6),(20.63,79,.6),(21.26,84,2.4)): put(strings(m,d,.07),t,.10,.1,.7); put(box(m+12,2.4),t,.06,-.1,.7)
for t in(14.95,17.44,19.99,21.26): put(bell(60),t,.13,.1,.8)
for k in range(9): put(box(96+[0,4,7,12,16][k%5],1.5),21.9+k*.09,.035,-.6+k*.15,.8)
# 残響
n=int(2.6*SR); ir=rng.standard_normal((2,n))*np.exp(-np.arange(n)/SR*2.5); O=[]
for k,B in enumerate((L,R)): ir[k]=filt(ir[k],250,5200); ir[k]/=np.sqrt((ir[k]**2).sum()); O.append(B+.75*fftconvolve(wet[k],ir[k])[:len(B)])
o=np.stack(O,1)[:N]; o=np.tanh(o/np.abs(o).max()*1.7); o*=np.interp(np.arange(N)/SR,[0,.15,22.9,24],[0,1,1,0])[:,None]; o*=.89/np.abs(o).max(); wavfile.write(sys.argv[1],SR,(o*32767).astype(np.int16))
print('peak',np.abs(o).max(),'rms/s',[round(float(np.sqrt((o[int(a*SR):int((a+2)*SR)]**2).mean())),3) for a in range(0,24,2)])
