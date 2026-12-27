"""12fpsの絵(コマ撮り風の2コマ打ち)に、24fpsの粒子文字・字幕・光のにじみ・粒子感を重ねて書き出す。
usage: python post.py FRAMES_DIR sound.wav out.mp4 FONT_DIR [--still t,t,..]"""
import numpy as np, sys, os, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.ndimage import gaussian_filter
src,wav,out,fd=sys.argv[1:5]; W,H,Y0,PH=1280,720,72,576; FPS=24; rng=np.random.default_rng(1)
F=lambda s,b='ExtraBold': ImageFont.truetype(f'{fd}/ShipporiMincho-{b}.ttf',s)
ez=lambda x: np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))
class Text:   # 文字を点の集まりにし、散った状態から字形へ集める
    def __init__(s,chars,size,t0,step,out_t,dens=.55,px=2):
        s.t0,s.o,s.px=t0,out_t,px; P=[];D=[]
        for k,(c,x,y) in enumerate(chars):
            im=Image.new('L',(size*2,size*2)); ImageDraw.Draw(im).text((size,size),c,font=F(size),fill=255,anchor='mm'); ys,xs=np.nonzero(np.array(im)>110)
            m=rng.random(len(xs))<dens; P.append(np.stack([xs[m]-size+x,ys[m]-size+y],1)); D.append(np.full(m.sum(),k*step)+rng.random(m.sum())*.28)
        s.P=np.concatenate(P).astype(float); s.D=np.concatenate(D); n=len(s.P); a=rng.random(n)*6.283; r=size*(.4+2.0*rng.random(n)**2)
        s.S=np.stack([np.cos(a)*r,np.sin(a)*r+size*.5],1); s.c=.72+.38*rng.random(n); s.ph=rng.random(n)*6.28; s.v=np.stack([rng.normal(0,34,n)+22,-rng.random(n)*85-8],1)
    def draw(s,L,t):
        if t<s.t0 or t>s.o+1.1: return
        u=np.clip((t-s.t0-s.D)/.62,0,1); e=1-(1-u)**3; p=s.P+s.S*(1-e)[:,None]+np.stack([np.sin(t*3+s.ph),np.cos(t*2.6+s.ph)],1)*.35
        al=np.clip(u*3,0,1)*s.c*(1+.22*np.sin(t*7+s.ph*3))
        w=np.clip((t-s.o-s.ph*.05)/.75,0,1); p=p+s.v*(w**1.5)[:,None]; al=al*(1-w)
        x=p[:,0].astype(int); y=p[:,1].astype(int)
        for dx in range(s.px):
            for dy in range(s.px):
                X,Y=x+dx,y+dy; ok=(X>=0)&(X<W)&(Y>=0)&(Y<PH); np.maximum.at(L,(Y[ok],X[ok]),al[ok])
vert=lambda s,x,y,z: [(c,x+(z*.28 if c in '、。' else 0),y+i*z*1.04-(z*.28 if c in '、。' else 0)) for i,c in enumerate(s)]
def horiz(s,cx,y,z,sp=1.02): return [(c,cx+(i-(len(s)-1)/2)*z*sp,y) for i,c in enumerate(s)]
TX=[Text(vert('その夜、',1120,95,48),48,.35,.13,3.75),Text(vert('町の灯りが、',1040,95,48),48,1.0,.12,3.75),Text(vert('消えました。',960,130,48),48,1.85,.12,3.75),
    Text(horiz('さいごの、ひとつ',640,150,92),92,19.5,.13,99,.62)]
SUB=[(4.9,6.1,'……もう、まっくら。'),(6.2,8.25,'のこったのは、これだけ。'),(8.95,11.55,'ひとつあれば、じゅうぶんです。'),(12.65,14.4,'ともれーっ！'),(21.3,23.6,'絵・動き・音楽・効果音　すべてコード')]
vy,vx=np.mgrid[0:PH,0:W]; vig=1-.30*np.clip((((vx-W/2)/(W/2))**2+((vy-PH/2)/(PH/2))**2)/2,0,1)**1.3; cache={}
def base(i):
    if i not in cache: cache.clear(); cache[i]=np.asarray(Image.open(f'{src}/f{i:04d}.png').convert('RGB').resize((W,PH),Image.LANCZOS),np.float32)/255
    return cache[i]
def frame(n):
    t=n/FPS; im=base(min(287,n//2)).copy()
    hi=np.clip(im-.62,0,1)*(im.max(2,keepdims=True)>.68); s=hi[::4,::4]; g=np.stack([gaussian_filter(s[...,c],3)+.8*gaussian_filter(s[...,c],10) for c in range(3)],-1)
    g=np.stack([np.asarray(Image.fromarray(g[...,c]).resize((W,PH),Image.BILINEAR)) for c in range(3)],-1); im=1-(1-im)*(1-np.clip(g*np.array([1.0,.72,.42]),0,1))
    im=np.clip(im+.10*(im-.42)*(1-im)*im*4,0,1); im*=vig[...,None]
    if t>19.3: k=ez((t-19.3)/1.2)*.42*np.exp(-((vy-150)/115.)**2); im*=(1-k)[...,None]
    L=np.zeros((PH,W),np.float32); [x.draw(L,t) for x in TX]
    if L.any(): gl=gaussian_filter(L,7); im=im*(1-np.clip(L,0,1)[...,None]*.95)+np.clip(L,0,1.2)[...,None]*np.array([1,.86,.55])+gl[...,None]*np.array([.62,.34,.09])
    im+=np.random.default_rng(n).normal(0,.011,(PH,W,1)); im*=ez(t/.5)*(1-ez((t-23.3)/.65))
    fr=Image.new('RGB',(W,H)); fr.paste(Image.fromarray((np.clip(im,0,1)*255).astype(np.uint8)),(0,Y0)); d=ImageDraw.Draw(fr)
    for a,b,x in SUB:
        if a<=t<b: v=int(245*min(1,(t-a)/.12,(b-t)/.12)); d.text((W/2,H-35),x,font=F(25,'Bold'),fill=(v,v,v),anchor='mm')
    return fr
if '--still' in sys.argv:
    for t in sys.argv[-1].split(','): frame(int(float(t)*FPS)).save(f'{out}_{float(t):05.2f}.png')
else:
    from multiprocessing import Pool
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',wav,'-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',out],stdin=subprocess.PIPE)
    with Pool(4) as q:
        for f in q.imap(frame,range(24*FPS),chunksize=8): p.stdin.write(f.tobytes())
    p.stdin.close(); print('ffmpeg',p.wait())
