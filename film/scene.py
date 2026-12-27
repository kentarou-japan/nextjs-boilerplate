"""さいごの、ひとつ — フェルト人形の短編。絵も動きも全部このコードから出る。
usage: python scene.py OUTDIR [--frames a,b,c | --range s e] [--scale 100] [--spp 20]"""
import bpy, math, sys, os, argparse, random
import numpy as np
from mathutils import Vector, Matrix, noise
ap=argparse.ArgumentParser(); ap.add_argument('out'); ap.add_argument('--frames'); ap.add_argument('--range',nargs=2,type=int)
ap.add_argument('--scale',type=int,default=100); ap.add_argument('--spp',type=int,default=20); ap.add_argument('--threads',type=int,default=0)
A=ap.parse_args(); FPS=12; TOTAL=288
rng=random.Random(7); nr=np.random.default_rng(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; col=sc.collection
def clamp(x,a=0,b=1): return max(a,min(b,x))
def ease(x): x=clamp(x); return x*x*(3-2*x)
def back(x): x=clamp(x); return 1+2.2*(x-1)**3+1.2*(x-1)**2
def mix(a,b,t): return a+(b-a)*t
def V(*a): return Vector(a)
def aim(o,d,st=1):
    q=V(0,0,-1).rotation_difference(Vector(d).normalized()); o.rotation_mode='QUATERNION'; o.rotation_quaternion=q; o.scale=(1,1,st); return q

# ---------- materials ----------
def grp_nodes(g): return g.nodes, g.links
def make_look():
    g=bpy.data.node_groups.new('Look','ShaderNodeTree'); n,l=grp_nodes(g)
    g.interface.new_socket('Color',in_out='INPUT',socket_type='NodeSocketColor')
    for s,t in(('Color','NodeSocketColor'),('Mask','NodeSocketFloat'),('Edge','NodeSocketFloat')): g.interface.new_socket(s,in_out='OUTPUT',socket_type=t)
    i=n.new('NodeGroupInput'); o=n.new('NodeGroupOutput'); geo=n.new('ShaderNodeNewGeometry')
    ln=n.new('ShaderNodeVectorMath'); ln.operation='LENGTH'; l.new(geo.outputs['Position'],ln.inputs[0])
    R=n.new('ShaderNodeValue'); R.name='R'; R.outputs[0].default_value=-10
    sub=n.new('ShaderNodeMath'); sub.operation='SUBTRACT'; l.new(R.outputs[0],sub.inputs[0]); l.new(ln.outputs['Value'],sub.inputs[1])
    mr=n.new('ShaderNodeMapRange'); mr.interpolation_type='SMOOTHSTEP'; mr.inputs['From Max'].default_value=1.4; l.new(sub.outputs[0],mr.inputs['Value'])
    bw=n.new('ShaderNodeRGBToBW'); l.new(i.outputs[0],bw.inputs[0])
    tint=n.new('ShaderNodeMix'); tint.data_type='RGBA'; tint.blend_type='MULTIPLY'; tint.inputs[0].default_value=1
    l.new(bw.outputs[0],tint.inputs[6]); tint.inputs[7].default_value=(.80,.88,1.0,1)
    m=n.new('ShaderNodeMix'); m.data_type='RGBA'; l.new(mr.outputs[0],m.inputs[0]); l.new(tint.outputs[2],m.inputs[6]); l.new(i.outputs[0],m.inputs[7])
    ab=n.new('ShaderNodeMath'); ab.operation='ABSOLUTE'; l.new(sub.outputs[0],ab.inputs[0])
    e=n.new('ShaderNodeMapRange'); e.interpolation_type='SMOOTHSTEP'; e.inputs['From Max'].default_value=.7; e.inputs['To Min'].default_value=1; e.inputs['To Max'].default_value=0; l.new(ab.outputs[0],e.inputs['Value'])
    l.new(m.outputs[2],o.inputs[0]); l.new(mr.outputs[0],o.inputs[1]); l.new(e.outputs[0],o.inputs[2]); return g
def make_fog():
    g=bpy.data.node_groups.new('Fog','ShaderNodeTree'); n,l=grp_nodes(g)
    g.interface.new_socket('S',in_out='INPUT',socket_type='NodeSocketShader'); g.interface.new_socket('S',in_out='OUTPUT',socket_type='NodeSocketShader')
    i=n.new('NodeGroupInput'); o=n.new('NodeGroupOutput'); c=n.new('ShaderNodeCameraData'); lp=n.new('ShaderNodeLightPath')
    k=n.new('ShaderNodeMath'); k.operation='MULTIPLY'; k.name='K'; k.inputs[1].default_value=-.03; l.new(c.outputs['View Distance'],k.inputs[0])
    ex=n.new('ShaderNodeMath'); ex.operation='EXPONENT'; l.new(k.outputs[0],ex.inputs[0])
    s=n.new('ShaderNodeMath'); s.operation='SUBTRACT'; s.inputs[0].default_value=1; l.new(ex.outputs[0],s.inputs[1])
    mu=n.new('ShaderNodeMath'); mu.operation='MULTIPLY'; l.new(s.outputs[0],mu.inputs[0]); l.new(lp.outputs['Is Camera Ray'],mu.inputs[1])
    em=n.new('ShaderNodeEmission'); em.name='E'; ms=n.new('ShaderNodeMixShader'); l.new(mu.outputs[0],ms.inputs[0]); l.new(i.outputs[0],ms.inputs[1]); l.new(em.outputs[0],ms.inputs[2]); l.new(ms.outputs[0],o.inputs[0]); return g
LOOK=make_look(); FOG=make_fog(); M={}
def mat(name,c,rough=.9,bump=.35,bs=60,sheen=.35,hero=False,metal=0,emit=None,var=.18,coat=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; n,l=m.node_tree.nodes,m.node_tree.links; p=n['Principled BSDF']; out=n['Material Output']
    tc=n.new('ShaderNodeTexCoord'); nz=n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=bs; nz.inputs['Detail'].default_value=3; l.new(tc.outputs['Object'],nz.inputs['Vector'])
    hs=n.new('ShaderNodeHueSaturation'); hs.inputs['Color'].default_value=(*c,1)
    mr=n.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value=1-var; mr.inputs['To Max'].default_value=1+var; l.new(nz.outputs[0],mr.inputs[0]); l.new(mr.outputs[0],hs.inputs['Value'])
    colr=hs.outputs[0]
    if not hero:
        g=n.new('ShaderNodeGroup'); g.node_tree=LOOK; l.new(colr,g.inputs[0]); colr=g.outputs[0]
        if emit:
            p.inputs['Emission Color'].default_value=(*emit,1); a=n.new('ShaderNodeMapRange'); a.inputs['To Min'].default_value=.012; a.inputs['To Max'].default_value=1.9; l.new(g.outputs[1],a.inputs[0]); l.new(a.outputs[0],p.inputs['Emission Strength'])
        else:
            p.inputs['Emission Color'].default_value=(1,.5,.12,1); a=n.new('ShaderNodeMath'); a.operation='MULTIPLY'; a.inputs[1].default_value=.55; l.new(g.outputs[2],a.inputs[0]); l.new(a.outputs[0],p.inputs['Emission Strength'])
    elif emit: p.inputs['Emission Color'].default_value=(*emit,1); p.inputs['Emission Strength'].default_value=6
    l.new(colr,p.inputs['Base Color']); p.inputs['Roughness'].default_value=rough; p.inputs['Metallic'].default_value=metal
    p.inputs['Sheen Weight'].default_value=sheen; p.inputs['Coat Weight'].default_value=coat
    if bump: b=n.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump; b.inputs['Distance'].default_value=.012; l.new(nz.outputs[0],b.inputs['Height']); l.new(b.outputs[0],p.inputs['Normal'])
    f=n.new('ShaderNodeGroup'); f.node_tree=FOG; l.new(p.outputs[0],f.inputs[0]); l.new(f.outputs[0],out.inputs[0])
    m.cycles.emission_sampling='NONE'; M[name]=m; return m
mat('skin',(.93,.62,.45),.75,.12,90,.25,True,var=.05); mat('hair',(.018,.03,.095),.85,.5,70,.5,True)
mat('coat',(.86,.47,.06),.95,.6,45,.6,True); mat('knit',(.85,.8,.68),.95,.5,80,.5,True); mat('boot',(.22,.09,.04),.6,.2,40,.1,True)
mat('red',(.7,.06,.05),.9,.4,60,.4,True); mat('eye',(.012,.012,.03),.08,0,1,0,True,var=0,coat=1); mat('iris',(.33,.13,.03),.1,0,1,0,True,var=0,coat=1)
mat('white',(1,1,1),.3,0,1,0,True,emit=(1,1,1),var=0); M['white'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=1.0
mat('mouth',(.3,.03,.03),.5,0,1,0,True); mat('lip',(.42,.12,.08),.6,0,1,0,True); mat('blush',(.95,.36,.28),.9,.15,90,.2,True,var=.05)
mat('brass',(.85,.52,.14),.28,.1,30,0,True,metal=1); mat('flame',(1,.5,.1),.5,0,1,0,True,emit=(1,.42,.08)); M['flame'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=14
mat('owl',(.86,.8,.7),.95,.7,55,.7,True); mat('owl2',(.42,.27,.17),.95,.7,55,.6,True); mat('amber',(.95,.5,.04),.12,0,1,0,True,coat=1); mat('beak',(.9,.4,.07),.5,.1,40,0,True)
mat('snow',(.86,.9,1),.85,.5,14,.3,var=.04); mat('stone',(.25,.2,.19),.85,.6,12,.1,var=.35); mat('plaster',(.8,.58,.36),.95,.5,18,.1); mat('plaster2',(.72,.36,.24),.95,.5,18,.1); mat('plaster3',(.55,.62,.45),.95,.5,18,.1)
mat('beam',(.13,.06,.035),.8,.5,22,.1); mat('roof',(.33,.11,.075),.85,.6,16,.1); mat('win',(.05,.06,.08),.25,0,1,0,emit=(1,.40,.085),var=0)
mat('iron',(.035,.035,.045),.45,.2,30,0,metal=.6); mat('bulb',(.4,.4,.42),.3,0,1,0,emit=(1,.48,.13),var=0); mat('pine',(.05,.2,.1),.95,.8,30,.4); mat('wood',(.34,.17,.08),.8,.5,20,.1)
mat('hill',(.2,.26,.42),1,.3,2,0); mat('gskin',(.9,.64,.5),.8,.12,90,.2); 
for k,c in enumerate([(.16,.3,.5),(.55,.13,.12),(.2,.36,.22),(.5,.36,.14),(.36,.18,.4)]): mat(f'g{k}',c,.95,.6,45,.5)
mat('flake',(1,1,1),.8,0,1,0,True,emit=(.8,.88,1),var=0); M['flake'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.35
mat('paper',(1,.6,.2),.8,0,1,0,True,emit=(1,.36,.06),var=0); M['paper'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=1.7
mat('moon',(1,1,.9),1,0,1,0,True,emit=(1,.95,.8),var=0); M['moon'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=1.6

# ---------- mesh builder ----------
class B:
    def __init__(s): s.v=[]; s.f=[]; s.m=[]; s.mats=[]; s.n=0
    def add(s,v,f,m,T=None):
        v=np.asarray(v,float)
        if T is not None: T=np.array(T); v=v@T[:3,:3].T+T[:3,3]
        if m not in s.mats: s.mats.append(m)
        k=s.mats.index(m); s.v.append(v); s.f+= [[i+s.n for i in q] for q in f]; s.m+=[k]*len(f); s.n+=len(v); return s
    def grid(s,P,m,closeu=False,closev=False,T=None):
        a,b=P.shape[:2]; f=[]
        for i in range(a-(not closeu)):
            for j in range(b-(not closev)): f.append([i*b+j,((i+1)%a)*b+j,((i+1)%a)*b+(j+1)%b,i*b+(j+1)%b])
        return s.add(P.reshape(-1,3),f,m,T)
    def ball(s,c,r,m,rot=None,n=20,disp=0,ds=6):
        r=(r,)*3 if np.isscalar(r) else r; th=np.linspace(1e-3,math.pi-1e-3,n); ph=np.linspace(0,2*math.pi,int(n*1.6),endpoint=False)
        d=np.stack([np.sin(th)[:,None]*np.cos(ph),np.sin(th)[:,None]*np.sin(ph),np.repeat(np.cos(th)[:,None],len(ph),1)],-1); P=d*np.array(r)
        if disp:
            for i in np.ndindex(P.shape[:2]): P[i]*=1+disp*noise.noise(Vector(d[i]*ds)+Vector(c)*3)
        T=Matrix.Translation(c)@(rot.to_4x4() if rot else Matrix()); return s.grid(P[:, ::-1],m,closev=True,T=T)
    def lathe(s,prof,m,c=(0,0,0),n=28,fold=0,k=7):
        p=np.array(prof,float); ph=np.linspace(0,2*math.pi,n,endpoint=False); w=1+fold*np.cos(k*ph)[None]*np.linspace(1,0,len(p))[:,None]
        P=np.stack([p[:,0:1]*np.cos(ph)*w,p[:,0:1]*np.sin(ph)*w,np.repeat(p[:,1:2],n,1)],-1)+np.array(c); return s.grid(P,m,closev=True)
    def rope(s,path,r,m,tw=9,amp=.26,strands=3,n=12,cap=True,sub=1):
        p=np.array(path,float)
        if sub>1:
            from scipy.interpolate import CubicSpline
            u=np.linspace(0,1,len(p)); p=CubicSpline(u,p)(np.linspace(0,1,(len(p)-1)*sub+1))
        r=np.broadcast_to(np.asarray(r,float),(len(p),)) if np.ndim(r)==0 or len(r)==len(p) else np.interp(np.linspace(0,1,len(p)),np.linspace(0,1,len(r)),r)
        t=np.gradient(p,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]+1e-9; seg=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]
        a=np.array([0,0,1.]) if abs(t[0][2])<.9 else np.array([1.,0,0]); N=np.zeros_like(p); x=np.cross(t[0],a)
        for i in range(len(p)): x=x-t[i]*np.dot(x,t[i]); x/=np.linalg.norm(x); N[i]=x
        Bn=np.cross(t,N); ph=np.linspace(0,2*math.pi,n,endpoint=False)
        rr=r[:,None]*(1-amp+amp*2*np.abs(np.cos((ph[None]*strands-tw*strands*seg[:,None]/(np.mean(r)*6.28)*.35)/2)))
        if cap: e=np.ones(len(p)); e[0]=e[-1]=.05; rr=rr*e[:,None]
        P=p[:,None]+rr[...,None]*(N[:,None]*np.cos(ph)[None,:,None]+Bn[:,None]*np.sin(ph)[None,:,None]); return s.grid(P,m,closev=True)
    def tube(s,path,r,m,n=10,sub=1): return s.rope(path,r,m,amp=0,n=n,sub=sub)
    def box(s,c,d,m,rot=None):
        x,y,z=[q/2 for q in d]; v=[(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),(-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z)]
        return s.add(v,[[0,3,2,1],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]],m,Matrix.Translation(c)@(rot.to_4x4() if rot else Matrix()))
    def mesh(s,name,smooth=True):
        me=bpy.data.meshes.new(name); me.from_pydata(np.concatenate(s.v).tolist(),[],s.f)
        for m in s.mats: me.materials.append(M[m])
        me.polygons.foreach_set('material_index',s.m); me.polygons.foreach_set('use_smooth',[smooth]*len(s.f)); me.update(); return me
    def obj(s,name,parent=None,loc=(0,0,0),smooth=True,bevel=0):
        return inst(name,s.mesh(name,smooth),parent,loc,bevel=bevel)
def inst(name,me,parent=None,loc=(0,0,0),rz=0,sc_=1,bevel=0):
    o=bpy.data.objects.new(name,me); col.objects.link(o); o.location=loc; o.rotation_euler=(0,0,rz); o.scale=(sc_,)*3
    if parent: o.parent=parent
    if bevel: b=o.modifiers.new('b','BEVEL'); b.width=bevel; b.segments=2
    return o
def empty(name,parent=None,loc=(0,0,0)): return inst(name,None,parent,loc)
def dirv(az,el): return V(math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el))   # az=0,el=0 -> 正面(-Y)
def on(az,el,R): d=dirv(az,el); return V(d.x*R[0],d.y*R[1],d.z*R[2])
def facing(d): return d.to_track_quat('-Y','Z').to_matrix()

# ---------- 主人公 ----------
class Child:
    def __init__(s):
        s.root=empty('child'); b=B(); R=(.43,.40,.39)
        b.lathe([(.02,.2),(.33,.2),(.35,.23),(.33,.3),(.28,.5),(.22,.7),(.17,.8),(.02,.83)],'coat',fold=.05)
        b.rope([(.345*math.cos(a),.345*math.sin(a),.23) for a in np.linspace(0,6.3,60)],.034,'knit',tw=5,cap=False)
        for x in(-.11,.11): b.tube([(x,0,.25),(x,0,.08)],.07,'boot'); b.ball((x,-.04,.06),(.09,.14,.07),'boot')
        for z in(.62,.5,.38): b.ball((0,-.235-(.62-z)*.3,z),(.026,.02,.026),'brass',n=10)
        s.body=b.obj('body',s.root)
        s.neck=empty('neck',s.root,(0,0,.82)); s.scarf=B()
        for k,(z,r) in enumerate(((.0,.2),(.055,.185))): s.scarf.rope([(r*math.cos(a),r*.95*math.sin(a),z+.012*math.sin(3*a)) for a in np.linspace(0,6.3,70)],.052,'red',tw=6,amp=.2,cap=False)
        for x in(.07,.115,.16): s.scarf.rope([(x,-.19,-.02),(x+.01,-.25,-.1),(x+.02,-.29,-.24),(x+.02,-.31,-.36)],.03,'red',tw=6,sub=6)
        s.scarf.obj('scarf',s.neck)
        s.head=empty('head',s.neck,(0,0,.4)); h=B(); h.ball((0,0,0),R,'skin',n=36)
        h.ball(on(0,-.16,R)*1.0,(.028,.024,.022),'skin',n=12)
        for x in(-1,1): h.ball(on(x*.62,-.30,R)*.975,(.062,.017,.042),'blush',facing(dirv(x*.62,-.30)),n=14); h.ball((x*.425,.02,-.05),(.04,.05,.07),'skin',n=12)
        # 毛糸の髪
        Rh=np.array(R)*1.075
        def lock(az,e0,e1,r,lift=0,curl=.0,sw=0):
            pts=[]
            for u in np.linspace(0,1,9):
                el=mix(e0,e1,u); az2=az+sw*u*u; d=dirv(az2,max(el,-.35)); k=1+lift*u; p=np.array(d)*Rh*k
                if el<-.35: p[2]=Rh[2]*math.sin(-.35)-(-.35-el)*.33; p[:2]*=1-curl*(-.35-el)
                pts.append(p)
            h.rope(pts,[r*.7,r,r,r*.95,r*.45],'hair',tw=8,amp=.3,sub=5)
        for az in np.linspace(.92,2*math.pi-.92,31): lock(az+rng.uniform(-.03,.03),1.5,-.95+rng.uniform(-.08,.08),.05,.03,.35)
        for az in np.linspace(.96,2*math.pi-.96,22): lock(az,1.45,-.7,.055,-.03,.3)
        for i,az in enumerate(np.linspace(-.92,.92,13)): lock(az*1.0,1.5,.36+.1*abs(az)*-1.6+rng.uniform(-.03,.03),.047,.02,0,.10*(1 if az>-.25 else -1))
        h.rope([(0,0,.40),(.02,-.01,.48),(.07,-.03,.53),(.13,-.03,.52)],[.03,.028,.012],'hair',sub=6); h.rope([(0,0,.40),(-.03,.02,.47),(-.09,.02,.5)],[.03,.024,.012],'hair',sub=6)
        # 星の髪留め
        d=dirv(.72,.62); T=Matrix.Translation(on(.72,.62,R)*1.2)@facing(d).to_4x4(); st=[(0,-.02,0)]+[((.075 if k%2==0 else .035)*math.sin(k*math.pi/5),0,(.075 if k%2==0 else .035)*math.cos(k*math.pi/5)) for k in range(10)]
        h.add(st,[[0,1+(k+1)%10,1+k] for k in range(10)],'brass',T); h.obj('headmesh',s.head)
        s.eyes=[];s.brows=[]
        for x in(-1,1):
            d=dirv(x*.40,-.06); e=empty('eye',s.head,on(x*.40,-.06,R)*.985); e.rotation_euler=facing(d).to_euler(); g=empty('eg',e); b=B()
            b.ball((0,0,0),(.076,.024,.1),'eye',n=26); b.ball((0,-.011,-.03),(.052,.018,.055),'iris',n=20); b.ball((0,-.0155,-.002),(.034,.0175,.045),'eye',n=16)
            b.ball((-.024,-.030,.040),(.022,.007,.027),'white',n=12); b.ball((.026,-.031,-.036),(.011,.005,.013),'white',n=10); b.obj('eyeball',g)
            l=B(); l.tube([(-.082,-.004,.012),(-.06,-.02,.075),(0,-.028,.104),(.06,-.02,.075),(.082,-.004,.012)],[.004,.011,.013,.011,.004],'eye',sub=5)
            l.tube([(x*.07,-.016,.06),(x*.105,-.012,.082)],[.009,.003],'eye'); lash=l.obj('lash',e)
            br=B(); br.rope([(-.055,0,-.008),(0,-.006,.008),(.055,0,-.006)],[.008,.014,.008],'hair',sub=4); bo=br.obj('brow',s.head,on(x*.40,.33,R)*1.02); bo.rotation_euler=facing(dirv(x*.4,.33)).to_euler(); s.brows.append((bo,x,bo.rotation_euler.copy(),bo.location.copy())); s.eyes.append((g,lash))
        me=empty('mouth',s.head,on(0,-.42,R)*.99); me.rotation_euler=facing(dirv(0,-.42)).to_euler()
        s.mline=B().tube([(-.035,0,.004),(0,-.006,-.006),(.035,0,.004)],.0075,'lip',sub=5).obj('ml',me)
        s.mopen=B().ball((0,0,0),(.05,.014,.05),'mouth',n=18).ball((0,-.008,-.028),(.032,.01,.018),'blush',n=12).obj('mo',me)
        s.arms=[]
        for x in(-1,1):
            a=empty('arm',s.root,(x*.16,0,.72)); b=B(); b.tube([(0,0,0),(x*.03,0,-.1),(x*.04,0,-.26)],[.075,.085,.092],'coat',n=16,sub=4)
            b.rope([(x*.04+.082*math.cos(q),.082*math.sin(q),-.265) for q in np.linspace(0,6.3,30)],.028,'knit',tw=5,cap=False)
            b.ball((x*.04,0,-.345),(.06,.066,.075),'knit',n=16); b.ball((x*-.015,-.03,-.325),(.028,.028,.045),'knit',n=12); b.obj('armm',a); s.arms.append(a)
        s.lan=empty('lan',s.root); L=B()
        L.lathe([(.001,-.36),(.085,-.36),(.09,-.33),(.07,-.31),(.001,-.31)],'brass'); L.lathe([(.09,-.13),(.075,-.10),(.03,-.06),(.02,-.03),(.001,-.02)],'brass')
        for k in range(4): q=k*math.pi/2+.78; L.tube([(.07*math.cos(q),.07*math.sin(q),-.32),(.07*math.cos(q),.07*math.sin(q),-.12)],.007,'brass',n=8)
        L.tube([(.045*math.sin(q),0,-.012+.04*math.cos(q)) for q in np.linspace(0,6.3,24)],.008,'brass',n=8); L.obj('lanm',s.lan)
        s.fl=B().lathe([(.001,-.055),(.026,-.035),(.03,-.01),(.016,.03),(.001,.07)],'flame',n=14).obj('flame',s.lan,(0,0,-.25))
        ld=bpy.data.lights.new('ll','POINT'); ld.color=(1,.5,.17); ld.shadow_soft_size=.07; s.light=bpy.data.objects.new('ll',ld); col.objects.link(s.light); s.light.parent=s.lan; s.light.location=(0,-.03,-.23)
        s.fl.visible_shadow=False
    def pose(s,t,loc=(0,0,0),rz=0,yaw=0,nod=0,tilt=0,blink=0,brow=0,mouth=0,aL=(-.15,0,-1),aR=(.5,-.5,-.6),sL=1,sR=1,glow=1,bob=0):
        s.root.location=(loc[0],loc[1],loc[2]+bob); s.root.rotation_euler=(0,0,rz); s.head.rotation_euler=(nod,tilt,yaw)
        for g,l in s.eyes: g.scale=(1,1,mix(1,.06,blink)); g.location.z=mix(0,-.03,blink); l.location.z=mix(0,-.105,blink); l.scale=(1,1,mix(1,.55,blink))
        for o,x,r,p in s.brows: o.rotation_euler=r.copy(); o.rotation_euler.rotate_axis('Y',-x*brow*.45); o.location=p+V(0,0,-.02*max(brow,0))
        s.mline.hide_render=mouth>.08; s.mopen.hide_render=mouth<=.08; s.mopen.scale=(mix(.6,1.25,mouth),1,max(.05,mouth*1.3))
        aim(s.arms[0],aL,sL); k=aim(s.arms[1],aR,sR)   # 腕は向きベクトルと伸びで決め、ランタンは手先から常に真下へ下げる
        s.lan.location=V(.16,0,.72)+k@V(.04,-.02,-.385*sR)+V(0,-.03,0); s.lan.rotation_euler=(.09*math.sin(t*3.1),.1*math.sin(t*2.3),0)
        f=1+.16*noise.noise(V(t*5,0,0)); s.fl.scale=(f,f,(1+.35*noise.noise(V(0,t*6,0)))*mix(.8,1.5,clamp(glow-1))); s.light.data.energy=15*glow*f

# ---------- フクロウ ----------
class Owl:
    def __init__(s):
        s.root=empty('owl'); b=B(); b.ball((0,0,.2),(.19,.17,.22),'owl',n=30,disp=.03)
        for r,z in enumerate((.10,.17,.24)):
            for k in range(-2,3):
                az=(k+.5*(r%2))*.36; q=on(az,(z-.2)/.24,(.19,.17,.22)); b.ball((q.x,q.y,q.z+.2),(.03,.012,.034),'owl2',facing(dirv(az,0)),n=10)
        for x in(-.07,.07):
            for k in(-1,0,1): b.ball((x+k*.025,-.12,.0),(.014,.035,.014),'beak',n=10)
        b.obj('ob',s.root); s.head=empty('oh',s.root,(0,0,.42)); h=B(); R=(.2,.18,.165); h.ball((0,0,0),R,'owl',n=30,disp=.03)
        s.lids=[]
        for x in(-1,1):
            d=dirv(x*.46,.02); q=facing(d); p=on(x*.46,.02,R); h.ball(p*.95,(.098,.03,.1),'owl2',q,n=20,disp=.05,ds=9); h.ball(p*1.03,(.083,.026,.085),'owl',q,n=20)
            h.tube([(x*.1,-.12,.12),(x*.15,-.08,.2),(x*.17,-.05,.25)],[.035,.024,.004],'owl2')
            e=empty('oe',s.head,p*1.11); e.rotation_euler=q.to_euler(); B().ball((0,0,0),(.058,.022,.058),'amber',n=20).ball((0,-.009,0),(.036,.019,.038),'eye',n=16).ball((-.014,-.026,.016),(.012,.005,.013),'white',n=10).obj('oem',e); s.lids.append(e)
            w=empty('ow',s.root,(x*.17,0,.3)); B().ball((x*.02,.01,-.11),(.045,.1,.15),'owl2',n=18,disp=.05).obj('owm',w); setattr(s,'wL' if x<0 else 'wR',w)
        h.obj('ohm',s.head); s.beak=B().ball((0,0,0),(.026,.04,.036),'beak',n=12).obj('bk',s.head,(0,-.195,-.045))
        # 毛糸のナイトキャップ
        c=B()
        for k in range(13): u=k/12; r=.15*(1-u)**.8+.012; x=.13*u*u; z=.10+.24*u-.10*u*u; c.rope([(x+r*math.cos(a),.015+r*math.sin(a),z) for a in np.linspace(0,6.3,40)],.019,'red' if k%4<2 else 'knit',tw=6,cap=False)
        c.ball((.15,.015,.245),.036,'knit',n=14,disp=.25,ds=12); c.obj('cap',s.head)
    def pose(s,loc,rz=0,yaw=0,tilt=0,beak=0,blink=0,wing=0,bob=0):
        s.root.location=(loc[0],loc[1],loc[2]+bob); s.root.rotation_euler=(0,0,rz); s.head.rotation_euler=(0,tilt,yaw)
        for e in s.lids: e.scale=(1,1,mix(1,.07,blink))
        s.beak.rotation_euler=(-beak*.5,0,0); s.beak.scale=(1,1,1+beak*.5); s.wL.rotation_euler=(0,wing*1.3,0); s.wR.rotation_euler=(0,-wing*1.3,0)

# ---------- 町 ----------
def house(w,h,d,pl,seed):
    r=random.Random(seed); b=B(); fh=h/2; b.box((0,0,h/2),(w,d,h),pl); b.box((0,-d/2-.04,.18),(w+.08,.12,.36),'stone')
    y=-d/2-.03; tk=.12
    for z in(.38,fh,h-.04): b.box((0,y,z),(w+.1,.12,tk),'beam')
    n=3 if w<3 else 4; xs=np.linspace(-w/2+.05,w/2-.05,n+1)
    for x in xs: b.box((x,y,h/2+.1),(tk,.11,h-.3),'beam')
    door=r.randrange(n)
    for fl in(0,1):
        for i in range(n):
            x=(xs[i]+xs[i+1])/2; z=fl*fh+fh*.55+.12; ww=(xs[1]-xs[0])*.58; hh=fh*.5
            if fl==0 and i==door: b.box((x,y,.75),(ww*1.15,.1,1.3),'wood'); b.ball((x+ww*.35,y-.08,.75),.04,'iron',n=8); b.box((x,y-.02,1.22),(ww*.7,.1,.22),'win'); continue
            b.box((x,y+.0,z),(ww,.06,hh),'win')
            for q in(-1,1): b.box((x+q*ww/2,y-.03,z),(.06,.1,hh+.08),'beam'); b.box((x,y-.03,z+q*hh/2),(ww+.06,.1,.06),'beam')
            b.box((x,y-.03,z),(.035,.08,hh),'beam'); b.box((x,y-.03,z),(ww,.08,.035),'beam'); b.box((x,y-.1,z-hh/2-.02),(ww+.14,.16,.07),'snow')
    rh=w*.55; hw=w/2+.18; b.add([(-w/2,-d/2,h),(w/2,-d/2,h),(0,-d/2,h+rh*.96),(-w/2,d/2,h),(w/2,d/2,h),(0,d/2,h+rh*.96)],[[0,1,2],[4,3,5]],pl)
    b.box((0,y,h+rh*.32),(w*.6,.1,tk),'beam'); b.box((0,y,h+rh*.45),(tk,.1,rh*.9),'beam'); b.box((0,y-.02,h+rh*.36),(.42,.1,.46),'win')
    for q in(-.21,0,.21): b.box((q,y-.05,h+rh*.36),(.04,.08,.5),'beam')
    for sx in(-1,1):
        L=math.hypot(hw,rh+.1); an=math.atan2(rh+.1,hw); rot=Matrix.Rotation(sx*an,3,'Y'); c=V(sx*hw/2,0,h+rh/2-.02); b.box(c,(L,d+.5,.1),'roof',rot)
        us=np.linspace(-1,1,22); vs=np.linspace(-1,1,16); P=np.zeros((22,16,3))
        for i,u in enumerate(us):
            for j,vv in enumerate(vs):
                th=.2*(max(0,(1-abs(u)**8)*(1-abs(vv)**8)))**.5*(1+.5*noise.noise(V(u*3+seed,vv*3,sx))); q=rot@V(u*L/2*1.0,vv*(d+.46)/2,.05+th); P[i,j]=c+q
        b.grid(P[:, ::-1],'snow')
    cx=r.choice((-1,1))*w*.27; b.box((cx,d*.15,h+rh*.75),(.36,.36,1.1),'stone'); b.ball((cx,d*.15,h+rh*.75+.57),(.24,.24,.12),'snow',n=12); return b
def world_build():
    n=90; r=np.r_[0,np.geomspace(.4,90,n)]; ph=np.linspace(0,2*math.pi,96,endpoint=False); P=np.zeros((len(r),96,3))
    for i,a in enumerate(r):
        for j,p in enumerate(ph):
            x,y=a*math.cos(p),a*math.sin(p); P[i,j]=(x,y,.10*noise.noise(V(x*.5,y*.5,0))+.025*noise.noise(V(x*2.2,y*2.2,3))-.03)
    B().grid(P,'snow',closev=True).obj('ground')
    b=B()  # 石畳
    for iy in range(-32,34):
        cx=1.1*math.sin(iy*.12)
        for ix in range(-4,5):
            if rng.random()<.1+.45*(abs(ix)>3): continue
            b.ball((cx+ix*.31+(iy%2)*.15,iy*.27,.0),(.145,.12,.062),'stone',n=8)
    b.obj('cobble')
    pls=['plaster','plaster2','plaster3']; meshes=[house(w,h,2.6,pls[i%3],i).mesh(f'h{i}',False) for i,(w,h) in enumerate(((2.8,3.3),(3.3,3.0),(2.5,3.8),(3.0,3.5),(3.6,3.2)))]
    k=0
    for rad,a0,a1,cnt,s in((9.2,-14,194,11,1.0),(13.6,-8,188,14,1.12),(18.2,0,180,17,1.2)):
        for a in np.linspace(a0,a1,cnt):
            q=math.radians(a+rng.uniform(-2,2)); 
            if rad<17 and abs(a-90)<(7 if rad<10 else 4): k+=1; continue
            inst('house',meshes[k%5],None,(rad*math.cos(q),rad*math.sin(q),-.05),q-math.pi/2,s*rng.uniform(.94,1.06),bevel=.018); k+=1
    # 鐘の塔
    t=B(); t.box((0,0,4.5),(2.4,2.4,9),'plaster')
    for z in(.3,3,6,8.9): t.box((0,0,z),(2.65,2.65,.22),'beam')
    for x in(-1.2,1.2):
        for y in(-1.2,1.2): t.box((x,y,4.5),(.2,.2,9),'beam'); t.box((x*.8,y*.8,9.8),(.22,.22,1.8),'beam')
    for z in(2,4.6): t.box((0,-1.22,z),(.55,.06,1),'win')
    t.lathe([(.001,0),(.8,0),(.85,.03),(.85,.06)],'beam',n=36); t.lathe([(.55,9.25),(.5,9.4),(.33,9.75),(.28,10.1),(.001,10.25)],'brass')
    t.box((0,0,10.72),(2.9,2.9,.18),'beam'); t.add([(-1.5,-1.5,10.8),(1.5,-1.5,10.8),(1.5,1.5,10.8),(-1.5,1.5,10.8),(0,0,14.2)],[[0,1,4],[1,2,4],[2,3,4],[3,0,4]],'roof')
    t.add([(-1.3,-1.3,11.35),(1.3,-1.3,11.35),(1.3,1.3,11.35),(-1.3,1.3,11.35),(0,0,14.45)],[[0,1,4],[1,2,4],[2,3,4],[3,0,4]],'snow'); t.ball((0,-1.24,7.4),(.8,.06,.8),'win',n=26)
    for q in range(12): a=q*math.pi/6; t.ball((.66*math.sin(a),-1.31,7.4+.66*math.cos(a)),.045,'beam',n=8)
    t.box((0,-1.33,7.65),(.06,.04,.5),'beam'); t.box((.18,-1.33,7.4),(.36,.04,.06),'beam'); t.obj('tower',None,(0,11.8,0),False,.02)
    # 街灯
    b=B(); b.lathe([(.16,0),(.16,.12),(.08,.2),(.05,.4),(.045,2.5),(.1,2.56),(.12,2.6)],'iron'); b.lathe([(.10,2.62),(.16,3.0),(.001,3.02)],'bulb',n=8); b.lathe([(.22,3.0),(.12,3.14),(.02,3.24),(.001,3.3)],'iron',n=8); b.ball((0,0,3.12),(.19,.19,.08),'snow',n=12); lm=b.mesh('lamp')
    global LAMPS; LAMPS=[]
    for x,y in((-3.4,1.2),(3.5,1.6),(-2.4,5.4),(2.7,5.8),(-6.2,3.6),(6.3,3.4)):
        inst('lamp',lm,None,(x,y,0)); d=bpy.data.lights.new('lp','POINT'); d.color=(1,.56,.22); d.shadow_soft_size=.18; o=bpy.data.objects.new('lp',d); col.objects.link(o); o.location=(x,y-.25,2.8); LAMPS.append((o,math.hypot(x,y),62))
    for a in range(20,170,25): q=math.radians(a); d=bpy.data.lights.new('hw','POINT'); d.color=(1,.5,.18); d.shadow_soft_size=.6; o=bpy.data.objects.new('hw',d); col.objects.link(o); o.location=(6.6*math.cos(q),6.6*math.sin(q),2.0); LAMPS.append((o,7.2,42))
    # もみの木
    b=B(); b.tube([(0,0,0),(0,0,.6)],.13,'wood')
    for k in range(6):
        z=.5+k*.5; r=1.05*(1-k/6.6); b.lathe([(.05,z),(r,z-.05),(r*.95,z+.05),(r*.4,z+.5),(.02,z+.75)],'pine',fold=.12,k=9); b.lathe([(r*.98,z+.05),(r*.72,z+.27),(r*.38,z+.56),(.02,z+.8)],'snow',fold=.16,k=9)
        for j in range(9): q=j*.7+k; b.ball((r*1.0*math.cos(q),r*1.0*math.sin(q),z+.0),.055,'bulb',n=8)
    tr=b.mesh('tree'); [inst('tree',tr,None,(x,y,0),x,s) for x,y,s in((-4.6,5.6,1.15),(5.0,6.0,1.0),(-7.4,-2,1.2),(7.8,-2.4,1.3),(0.2,8.4,.8))]
    # 電球の飾り線
    b=B()
    for (x0,y0),(x1,y1) in(((-3.4,1.2),(-2.4,5.4)),((3.5,1.6),(2.7,5.8)),((-2.4,5.4),(2.7,5.8)),((-6.2,3.6),(-3.4,1.2)),((3.5,1.6),(6.3,3.4))):
        p=[(mix(x0,x1,u),mix(y0,y1,u),3.0-.55*4*u*(1-u)) for u in np.linspace(0,1,15)]; b.tube(p,.01,'iron',n=5); [b.ball((x,y,z-.05),.045,'bulb',n=8) for x,y,z in p[1:-1]]
    b.obj('string')
    # 屋台
    b=B()
    for x in(-.8,.8):
        for y in(-.45,.45): b.box((x,y,.95),(.08,.08,1.9),'wood')
    b.box((0,0,.45),(1.7,1,.85),'wood'); b.box((0,0,.9),(1.85,1.15,.07),'beam')
    for i in range(9): b.box((-.9+i*.225,-.1,1.95),(.225,1.5,.05),'plaster' if i%2 else 'g1',Matrix.Rotation(.28,3,'X'))
    for i in range(14): b.ball((-.7+(i%7)*.23,-.3+(i//7)*.25,1.0),.085,['plaster','g3','g1'][i%3],n=10)
    b.obj('stall',None,(4.3,4.2,0),False).rotation_euler=(0,0,-.55)
    b=B()  # 遠くの丘
    for i in range(16): a=math.radians(rng.uniform(5,175)); b.ball((55*math.cos(a),55*math.sin(a),-3),(rng.uniform(12,20),8,rng.uniform(7,12)),'hill',n=16)
    b.obj('hills'); global MOON; MOON=B().ball((0,0,0),1.5,'moon',n=24).obj('moon',None,(-21,58,27))
    global GUYS; GUYS=[]
    for k,(x,y,rz,s) in enumerate(((-2.1,2.6,.5,1.25),(-3.2,3.3,.7,1.05),(2.2,3.2,-.5,1.3),(3.0,2.5,-.9,.9),(-1.3,5.0,.2,1.2),(1.2,5.5,-.2,1.1),(4.9,2.9,-1,1.2),(-5.0,2.0,.9,1.2))):
        r=empty('guy',None,(x,y,0)); r.rotation_euler=(0,0,rz); r.scale=(s,)*3; c=f'g{k%5}'; b=B()
        b.lathe([(.02,.18),(.27,.18),(.26,.4),(.2,.8),(.14,1.0),(.02,1.04)],c,fold=.05); [b.tube([(q,0,.22),(q,0,.05)],.06,'beam') for q in(-.09,.09)]; [b.ball((q,-.04,.04),(.07,.12,.05),'beam',n=10) for q in(-.09,.09)]
        b.ball((0,0,1.22),(.25,.24,.24),'gskin',n=22); [b.ball((q*.09,-.225,1.22),(.024,.012,.034),'iron',n=10) for q in(-1,1)]; b.ball((0,-.25,1.17),.022,'gskin',n=8); b.tube([(-.035,-.232,1.105),(0,-.236,1.095),(.035,-.232,1.105)],.007,'beam')
        hc=f'g{(k+2)%5}'
        for i in range(9): u=i/8; r2=.258*math.cos(u*1.45); b.rope([(r2*math.cos(a),r2*math.sin(a),1.29+.2*math.sin(u*1.5)) for a in np.linspace(0,6.3,36)],.027,hc,tw=6,cap=False)
        b.ball((0,0,1.55),.065,'plaster',n=12,disp=.25,ds=10); b.rope([(.16*math.cos(a),.16*math.sin(a),1.0) for a in np.linspace(0,6.3,40)],.05,hc,tw=6,cap=False); b.obj('guym',r); arms=[]
        for q in(-1,1): a=empty('ga',r,(q*.14,0,.93)); B().tube([(0,0,0),(q*.03,0,-.2),(q*.03,0,-.36)],[.055,.065,.07],c,sub=3).ball((q*.03,0,-.42),.06,'gskin',n=12).obj('gam',a); arms.append(a)
        GUYS.append((arms,math.hypot(x,y),k))
    b=B(); b.box((0,0,.4),(.2,.2,.8),'wood'); b.ball((0,0,.82),(.17,.17,.07),'snow',n=14); global POST; POST=b.obj('post',None,(.95,.1,0),True)
class Swarm:
    def __init__(s,name,mesh,n):
        s.me=bpy.data.meshes.new(name); s.me.vertices.add(n); s.n=n; s.o=inst(name,s.me); s.o.instance_type='VERTS'; s.o.show_instancer_for_render=False; c=inst(name+'c',mesh,s.o); s.child=c
    def set(s,P): s.me.vertices.foreach_set('co',np.asarray(P,float).ravel()); s.me.update()
C=Child(); O=Owl(); world_build()
fl=[Swarm(f'snow{i}',B().ball((0,0,0),r,'flake',n=6).mesh('fl'),n) for i,(r,n) in enumerate(((.013,1100),(.02,700),(.03,260)))]
fseed=[(nr.random((f.n,3)),nr.random((f.n,3))) for f in fl]; BOX=np.array([18,18,10.])
def snow(t,cam):
    c=np.array([cam[0],cam[1]+7,max(cam[2],4)])
    for f,(a,b) in zip(fl,fseed):
        p=a*BOX+np.stack([.35*np.sin(t*(.6+b[:,0])+b[:,1]*6),.3*np.cos(t*(.5+b[:,1])+b[:,2]*6),-t*(.55+.5*b[:,2])],1); lo=c-BOX/2; p=(p-lo)%BOX+lo; d=np.linalg.norm(p-np.array(cam),axis=1); p[d<.7]=(0,0,-20); f.set(p)
pl=B(); pl.lathe([(.001,-.13),(.1,-.13),(.125,.0),(.12,.1),(.07,.15),(.001,.155)],'paper',n=10); SKY=Swarm('sky',pl.mesh('pl'),420); sa=nr.random((420,5))
def lanterns(t0,t):   # t: 打ち上げからの秒
    if t<=0: SKY.set(np.full((420,3),-50.)); return
    r=2+15*np.sqrt(sa[:,0]); an=sa[:,1]*6.283; st=sa[:,2]*4.2+r*.05; u=np.maximum(0,t-st); z=1.0+u*(1.3+1.1*sa[:,3])+.12*u*u
    P=np.stack([r*np.cos(an)*(1+.02*u)+.3*np.sin(u+sa[:,4]*6),r*np.sin(an)*.8+3+.3*np.cos(u*.8+sa[:,4]*9),z],1); P[u<=0]=(0,0,-50); SKY.P=P; SKY.set(P)

# ---------- 光とカメラ ----------
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; n,l=w.node_tree.nodes,w.node_tree.links; bg=n['Background']; tc=n.new('ShaderNodeTexCoord'); sp=n.new('ShaderNodeSeparateXYZ'); l.new(tc.outputs['Generated'],sp.inputs[0]); cr=n.new('ShaderNodeValToRGB'); l.new(sp.outputs[2],cr.inputs[0]); l.new(cr.outputs[0],bg.inputs[0]); RAMP=cr.color_ramp; RAMP.elements[0].position=.0; RAMP.elements[1].position=.55
def area(loc,to,size,c):
    d=bpy.data.lights.new('a','AREA'); d.size=size; d.color=c; o=bpy.data.objects.new('a',d); col.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
KEY=area((-7,-6,11),(0,2,0),6,(.66,.8,1)); RIM=area((3.5,4.2,4),(0,0,1),2.2,(.62,.78,1)); FILL=area((-2.5,-4,2.2),(0,0,1.1),3,(.85,.9,1))
cd=bpy.data.cameras.new('c'); CAM=bpy.data.objects.new('c',cd); col.objects.link(CAM); sc.camera=CAM; cd.dof.use_dof=True; cd.sensor_width=36; cd.clip_end=300
def cam(p,to,lens,focus,f,roll=0):
    CAM.location=p; CAM.rotation_euler=(Vector(to)-Vector(p)).to_track_quat('-Z','Y').to_euler(); CAM.rotation_euler.rotate_axis('Z',roll); cd.lens=lens; cd.dof.focus_distance=focus; cd.dof.aperture_fstop=f
def sky(warm):
    a=np.array; m=lambda x,y: tuple(mix(a(x),a(y),warm))+(1,)
    RAMP.elements[0].color=m((.095,.115,.15),(.085,.075,.17)); RAMP.elements[1].color=m((.035,.05,.085),(.016,.03,.105))
    e=FOG.nodes['E'].inputs[0]; e.default_value=m((.075,.095,.13),(.085,.07,.14))
def blinkf(t,times): return max([0]+[clamp(1-abs(t-q)/.13) for q in times])

SH=[(0,4.5),(4.5,8.5),(8.5,12),(12,14.5),(14.5,18.5),(18.5,24)]
def frame(i):
    t=i/FPS; s=max(k for k,(a,b) in enumerate(SH) if t>=a); u=t-SH[s][0]; q=clamp(u/(SH[s][1]-SH[s][0]))
    R=-10; warm=0; T0=14.9; br=.007*math.sin(t*3.2); bg.inputs[1].default_value=1.15; KEY.data.energy=520; RIM.data.energy=55; FILL.data.energy=22; FOG.nodes['K'].inputs[1].default_value=-.028; POST.location=(.95,.1,0); MOON.hide_render=s<4; g=1.
    O.root.hide_render=False; op=(.95,.05,.86)
    if s==0:
        wk=clamp(u/3.6); st=math.sin(u*7); x=mix(-.75,.05,ease(wk)); on_=wk<1
        C.pose(t,(x,mix(1.7,.2,wk),0),rz=-.25*(1-wk),bob=.03*abs(st)*on_,yaw=.35*math.sin(u*1.1),nod=.05,aL=(-.35,.35*st*on_,-1),aR=(.75,-.55,-.35),brow=-.5,blink=blinkf(u,(1.5,3.2)),glow=1.5)
        O.pose((op),rz=.2,yaw=.3*math.sin(u)); p=V(mix(-1.7,-.9,ease(q)),mix(-6.4,-5.4,q),mix(1.5,1.3,q)); cam(p,(mix(.5,.35,q),2,mix(1.75,1.35,q)),30,6.2,2.2)
    elif s==1:
        C.pose(t,(0,0,br),yaw=mix(.28,-.05,ease(u/1.6)),nod=mix(.17,-.02,ease((u-1.3)/1.0)),tilt=.05*math.sin(u),brow=-.9,blink=blinkf(u,(.9,2.9)),aL=(.1,-.45,-.45),aR=(.02,-.9,.42),sL=1,sR=1.12,mouth=(.33+.22*math.sin(u*13)) if 1.75<u<3.35 else 0,glow=.85)
        O.pose(op,rz=-.35,yaw=-.35+.1*math.sin(u),blink=blinkf(u,(2.4,))); cam((mix(.46,.26,q),mix(-3.35,-2.95,q),1.12),(mix(.10,.05,q),0,mix(.96,.99,q)),50,mix(2.95,2.55,q),1.4); RIM.data.energy=80
    elif s==2:
        tk=.55<u<2.75; C.pose(t,(0,0,br),rz=.45,yaw=.5,nod=.0,brow=-.35,blink=blinkf(u,(2.0,)),aL=(-.2,-.3,-1),aR=(.35,-.75,.0),glow=1.1)
        O.pose(op,rz=-.12,yaw=.12+.3*math.sin(u*1.4)*(u>2.6),tilt=.22*ease((u-.4)/.5)*(1-ease((u-2.6)/.4)),beak=(.5+.5*math.sin(u*17)) if tk else 0,blink=blinkf(u,(.4,3.0)),wing=.35*ease((u-1.4)/.3)*(1-ease((u-2.5)/.4)),bob=.012*abs(math.sin(u*7))*tk)
        cam((mix(1.25,1.12,q),mix(-2.05,-1.85,q),1.28),(.70,.1,1.19),50,mix(1.95,1.78,q),1.0); FILL.data.energy=30
    elif s==3:
        up=back(u/.55) if u>.45 else -.12*ease(u/.45); up=back((u-.45)/.4) if u>.45 else up; g=mix(1,2.4,ease((u-.9)/1.3)); ar=V(.4,-.8,-.25).lerp(V(.78,-.42,.72),max(-.15,up))
        C.pose(t,(0,0,-.03*(u<.45)+br),yaw=-.05,nod=mix(.12,-.22,clamp(up)),brow=.75,mouth=(.85+.12*math.sin(u*30)) if .7<u<2.2 else 0,blink=clamp(1-abs(u-.35)/.2),aL=(-.75,.1,-.6),aR=ar,sR=mix(1,1.45,clamp(up)),glow=g)
        POST.location=(1.35,.35,0); O.pose((1.35,.3,.86),rz=-.2,yaw=-.45,wing=.8*(math.sin(u*14)*.5+.5)*(u>.7)); sh=.012*(u>.7); cam((-.42+sh*noise.noise(V(t*9,0,0)),mix(-2.75,-2.3,q),.62+sh*noise.noise(V(0,t*9,0))),(.24,0,mix(1.05,1.16,ease(u/.9))),30,2.35,1.3)
    elif s==4:
        R=max(0,(u-.35))**1.55*4.6 if u>.35 else -2; warm=ease((u-.7)/2.3); lanterns(0,t-17.0)
        C.pose(t,(0,0,br+.035*abs(math.sin(u*6))*(u>1.6)),rz=math.pi+.12,yaw=.12*math.sin(u*2),nod=-.12,aL=V(-.3,0,-1).lerp(V(-.8,-.1,.75),ease((u-1.5)/.5)),sL=mix(1,1.4,ease((u-1.5)/.5)),aR=(.8,-.1,.8),sR=1.5,glow=2.0)
        POST.location=(-1.15,.1,0); O.pose((-1.15,.05,.86),rz=math.pi+.4,yaw=.2,wing=.7*(math.sin(u*13)*.5+.5)*(u>1.2)); cam((mix(-.35,-.15,q),mix(-3.3,-5.4,ease(q)),mix(1.25,1.75,ease(q))),(0,2.6,mix(1.75,2.25,ease(q))),26,mix(4.2,6.4,q),2.4)
    else:
        R=60; warm=1; C.pose(t,(0,0,0),rz=math.pi,aR=(.8,0,.8),aL=(-.8,0,.8),glow=2); O.pose(op,rz=math.pi); e=ease(q)
        cam((mix(-2,-.6,e),mix(-15,-19.5,e),mix(7.6,10.5,e)),(0,11,mix(7.0,11.4,e)),30,26,8)
        FOG.nodes['K'].inputs[1].default_value=-.014
    if s<4: lanterns(0,-1)
    elif s==5: lanterns(0,t-16.2)
    KEY.data.energy*=mix(1,.62,warm); bg.inputs[1].default_value=mix(.95,.95,warm)
    LOOK.nodes['R'].outputs[0].default_value=R; sky(warm)
    for o,d,e in LAMPS: k=clamp((R-d)/1.5); o.data.energy=e*k*(1.6 if s==5 else 1); o.hide_render=k<=0
    for arms,d,k in GUYS:
        a=back((R-d-1)/3.5) if R>d+1 else 0; w_=.14*math.sin(t*8+k)
        for A_,x in zip(arms,(-1,1)): aim(A_,V(x*.32,-.05,-1).lerp(V(x*(.75+w_),-.25,.75),clamp(a)),1+.15*clamp(a))
    snow(t,CAM.location)
    if s==4 and t>17: P=SKY.P; P[np.linalg.norm(P-np.array(CAM.location),axis=1)<5]=(0,0,-50); SKY.set(P)   # カメラ直前のランタンは消す

# ---------- render ----------
sc.render.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; cy.samples=A.spp; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.06; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.denoising_prefilter='FAST'
cy.max_bounces=3; cy.diffuse_bounces=2; cy.glossy_bounces=2; cy.transmission_bounces=1; cy.sample_clamp_indirect=3; cy.caustics_reflective=cy.caustics_refractive=False; cy.use_light_tree=True
sc.render.use_persistent_data=True; sc.render.resolution_x=1280; sc.render.resolution_y=576; sc.render.resolution_percentage=A.scale; sc.render.image_settings.file_format='PNG'
if A.threads: sc.render.threads_mode='FIXED'; sc.render.threads=A.threads
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.75
os.makedirs(A.out,exist_ok=True); import time
fr=[int(x) for x in A.frames.split(',')] if A.frames else sorted(range(*(A.range or (0,TOTAL))),key=lambda i:(0 if i%4==0 else 1 if i%2==0 else 2,i))
for i in fr:
    p=os.path.join(os.path.abspath(A.out),f'f{i:04d}.png')
    if os.path.exists(p) and not A.frames: continue
    t0=time.time(); frame(i); cy.seed=i; sc.render.filepath=p+'.tmp.png'; bpy.ops.render.render(write_still=True); os.replace(p+'.tmp.png',p); print('FRAME',i,round(time.time()-t0,1),flush=True)
