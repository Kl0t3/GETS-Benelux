"""Treinen op basis van voxelmodellen uit GETS (GPL v2, GarlicBread42 e.a.), overgeschilderd en waar nodig verlengd."""
from verf import *
D='gets_voxels/'
def houd(m,keep):
    m.o=m.o[keep]; m.c=m.c[keep]; m.i=m.i[keep]; m.L=len(keep); return m
def midden(m,L):
    a=(L-m.L)//2
    if a<=0: return m
    for n in ('o','c','i'):
        q=getattr(m,n); z=np.zeros((L,)+q.shape[1:],q.dtype); z[a:a+m.L]=q; setattr(m,n,z)
    m.L=L; return m
def basis(n,laad,keep=None,deuren=()):
    m=load(f'{D}{n}.vox',L=1)
    if keep is not None: houd(m,keep)
    if laad:
        q=load(f'{D}{laad}.vox',L=1); 
        if keep is not None: houd(q,keep)
        mag=q.o&(q.c[...,0]>230)&(q.c[...,1]<30)&(q.c[...,2]>230); m.open=np.zeros_like(m.o)
        for a,b in deuren:
            r=slice(a,b); g=~mag[r]; g[:,:,:8]=0; g[:,:,39:]=0; g[:,8:-8]&=q.o[r][:,8:-8]; m.o[r]=np.where(g,q.o[r],m.o[r]); m.c[r]=np.where(g[...,None],q.c[r],m.c[r])
    return m
def am08(deel,laad=False):
    n={'kop':'front','eind':'back','mid':'middle'}[deel]; keep=None
    dr=((49,82),(139,172)) if deel!='mid' else ((49,82),(164,197))
    m=basis(f'BR_460_{n}_ODEG',f'BR_460_{n}_ODEG_loading' if laad else None,keep,dr); v=V(m); g=(212,214,218); e=deel=='eind'
    X=m.L-v.X if e else v.X
    allesvan(m,lambda c:blauw(c),g); allesvan(m,helder,g)
    v.zij((v.Z>31)&(v.Z<45),g,waar=lambda c:((c[:,1]>c[:,0]+15)&(c[:,1]>c[:,2]))|((c[:,0]>150)&(c[:,2]<110)))
    v.zij((v.Z>10)&(v.Z<14.2),(20,44,124),waar=is_(g),d=3); v.zij((v.Z>33.8)&(v.Z<35.2)&(X>6)&(X<196),(176,180,188),waar=is_(g),d=1)
    v.zij((v.Z>9)&(v.Z<38),(252,80,0),waar=is_(D3),d=2) if False else None
    for a,b in dr: v.zij((X>a if not e else v.X>a)&((v.X<b) if e else (X<b))&(v.Z>10)&(v.Z<36),ROOD,waar=is_(D3))
    if deel!='mid':
        XX=(m.L-1-np.arange(m.L) if e else np.arange(m.L))[:,None,None]+.5; Z=(np.arange(m.H)+.5)[None,None]; k=(XX>216-(Z-20)*.55)&(Z>18.5); w=m.o&is_(g)(m.c)
        m.c[w&k]=GEEL; m.c[w&(XX>219)&(Z<=18.5)]=(116,120,132)
        v.tekst('08',150 if not e else 70,38,(20,44,124)) if False else None
        k=(np.abs(m.c-np.array((56,96,72))).sum(-1)<60)&(XX>200)&m.o; m.c[k]=(20,44,124)
    return m.prep()
def kiss(deel,laad=False,panto=False):
    n={'kop':'front','eind':'back','mid':'middle1'}[deel]; m=basis(f'BR_4110_{n}',f'BR_4110_{n}_loading' if laad else None,None,((40,95),(132,186)) if deel!='mid' else ((34,74),(156,197))); v=V(m); e=deel=='eind'; X=m.L-v.X if e else v.X
    g=(212,214,218); allesvan(m,lambda c:rood(c)&(c[...,0]>150),g); allesvan(m,helder,g)
    v.zij((v.Z>49.2)&(v.Z<54)&(X<205),ROOD,waar=lambda c:c.min(-1)>120); v.zij((v.Z>4)&(v.Z<9),ROOD,waar=is_(DAK,DAK2),d=2)
    if laad:
        deuren=((38,57),(167,186)) if deel!='mid' else ((36,54),(176,194))
    else: deuren=((58,76),(148,166)) if deel!='mid' else ((55,73),(158,176))
    for a,b in deuren: v.zij((v.X>a)&(v.X<b)&(v.Z>8)&(v.Z<31),ROOD,waar=is_(g,(232,232,232)))
    v.zij((v.Z>9)&(v.Z<40)&(X>160),g,waar=is_(DAK))
    if deel!='mid':
        XX=(m.L-1-np.arange(m.L) if e else np.arange(m.L))[:,None,None]+.5; Z=(np.arange(m.H)+.5)[None,None]; ay=np.abs(np.arange(m.W)+.5-m.W/2)[None,:,None]
        zw=m.o&(m.c.max(-1)<70); lic=m.o&is_(g)(m.c)
        m.c[zw&(XX>188)&(Z>33)&((ay>9.5)|(Z>47))]=ROOD; m.c[lic&(XX>221-(Z-10)*.42)&(Z>9)]=ROOD; m.c[lic&(XX>214)&(Z>17)&(Z<25)&(ay<10)]=g
        v.zij((X>198)&(X<206-(v.Z-10)*.0)&(v.Z>45),ROOD,waar=is_(g))
        v.tekst('CFL',178 if not e else 38,15,ROOD); v.tekst('2301',199 if not e else 13,13,D2)
    else: v.tekst('CFL',128,28,ROOD)
    XX=np.arange(m.L)[:,None,None]+.5; Z_=(np.arange(m.H)+.5)[None,None]; Y_=np.abs(np.arange(m.W)+.5-m.W/2)[None,:,None]
    if deel!='mid':      # tekening CFL 2300: de kopbak heeft geen stroomafnemer maar een dicht dak over de techniekruimte
        for x in range(2,40): m.o[x,:,50:]=m.o[70,:,50:]; m.c[x,:,50:]=m.c[70,:,50:]
        for x in (20,38): k=m.o&(np.abs(XX-x)<.6)&(Z_>50); m.c[k]=DAK2
        k=m.o&(XX>4)&(XX<19)&(Z_>56)&(Y_<9)&((XX.astype(int)%3)==0); m.c[k]=DAK2
    if panto:      # middenbak: aan elk uiteinde een laag dakdeel met een stroomafnemer, een uitgeklapt en een neer
        from eigen import pantograaf; H0=m.H; p=68-H0
        if p>0: m.o=np.pad(m.o,((0,0),(0,0),(0,p))); m.c=np.pad(m.c,((0,0),(0,0),(0,p),(0,0))); m.i=np.pad(m.i,((0,0),(0,0),(0,p))+((0,0),)*(m.i.ndim-3)); m.H=68; Z_=(np.arange(m.H)+.5)[None,None]
        m.o[(((XX>2)&(XX<33))|((XX>m.L-33)&(XX<m.L-2)))&(Z_>50.4)&m.o]=0
        for a,b in ((2,33),(m.L-33,m.L-2)): k=m.o&(XX>a)&(XX<b)&(Z_>49.4); m.c[k]=DAK2; q=(XX>a)&(XX<b)&(Y_<17)&(Z_>48)&(Z_<50.4); m.o|=q; m.c[np.broadcast_to(q,m.o.shape)]=DAK
        pantograaf(m,0,50); L_=m.L
        q=(XX>L_-28)&(XX<L_-8)&(((np.abs(Y_-6)<1))|((Y_<8)&((np.abs(XX-L_+26)<1)|(np.abs(XX-L_+10)<1))))&(Z_>51)&(Z_<53); m.o|=q; m.c[np.broadcast_to(q,m.o.shape)]=D3
        q=((np.abs(XX-L_+24)<1)|(np.abs(XX-L_+12)<1))&(np.abs(Y_-6)<1)&(Z_>49.6)&(Z_<51.4); m.o|=q; m.c[np.broadcast_to(q,m.o.shape)]=(140,60,40)
        q=(XX>L_-26)&(XX<L_-9)&(np.abs(Y_-np.interp(XX,[L_-26,L_-9],[1,5]))<.9)&(Z_>53)&(Z_<54.4); m.o|=q; m.c[np.broadcast_to(q,m.o.shape)]=D3; q=(np.abs(XX-L_+27)<1)&(Y_<11)&(Z_>53)&(Z_<55); m.o|=q; m.c[np.broadcast_to(q,m.o.shape)]=D4
    return m.prep()
def traxx(soort,laad=False):
    m=load(D+'BR_185_2.vox',L=1); v=V(m); c0=m.L/2; dx=np.abs(v.X-c0); r=lambda c:rood(c)&(c[...,0]>140); wt=lambda c:c.min(-1)>160
    XX=np.abs(np.arange(m.L)+.5-c0)[:,None,None]; Z=(np.arange(m.H)+.5)[None,None]; ay=np.abs(np.arange(m.W)+.5-m.W/2)[None,:,None]; R=m.o&r(m.c)&(Z<51)
    if soort=='nmbs':
        T=(120,164,136); g=(200,204,208); m.c[R]=T; v.zij((dx<50)&(v.Z>20)&(v.Z<36),T,waar=wt); v.zij((dx<49+(v.Z-15)*.08)&(v.Z<44),g,waar=is_(T),d=3); v.zij((dx<98)&(v.Z>10)&(v.Z<15.5),GR3,waar=is_(DAK))
        for a in (False,True):
            k=lambda z0,z1,y,kl,w=is_(T):v.voor((v.ZF>z0)&(v.ZF<z1)&(v.YF<y),kl,vanaf=m.L-26,waar=w,achter=a)
            k(20,34,16,(232,228,216)); k(14.5,20,20,ROOD); k(20,30,16,(232,228,216),wt); k(22,27,16,(232,228,216),lambda c:rood(c))
        v.tekst('2806',26,19,D4) if False else v.tekst('2806',118,20,D3)
    else:
        g=(216,218,222); m.c[R]=ROOD; v.zij((dx<50)&(v.Z>20)&(v.Z<36),ROOD,waar=wt); v.zij((dx<67-(v.Z-15)*.35)&(v.Z>17)&(v.Z<43.2),g,waar=is_(ROOD,DROOD),d=3); v.zij((dx<60)&(v.Z>43)&(v.Z<48.5),ROOD,waar=is_(DAK),d=2)
        for a in (False,True):
            k=lambda z0,z1,y,kl,w=is_(ROOD):v.voor((v.ZF>z0)&(v.ZF<z1)&(v.YF<y),kl,vanaf=m.L-26,waar=w,achter=a)
            k(20.5,34,15.5,(232,232,232)); k(20,30,16,(232,232,232),wt); k(22,25,7,ROOD,helder)
        v.tekst('CFL',94,21,ROOD); v.tekst('4015',40,17,WIT) if False else None
    v.zij((dx<9)&(v.Z>17)&(v.Z<20),(200,204,208) if soort=='nmbs' else g,waar=lambda c:(c.min(-1)>150)&(c.max(-1)<213)&(np.ptp(c,-1)<3)) if False else None
    return m.prep()
def rek(m,plek):
    """plek: [(x, aantal extra plakken)]"""
    k=[]; 
    for x in range(m.L): k+= [x]*(1+sum(n for p,n in plek if p==x))
    return houd(m,np.array(k))
def diesel(soort,laad=False):
    m=load(D+'BR_1002_DB.vox',L=1)
    if soort=='ns6400': rek(m,[(33,6),(100,10)]); cab=(48,69); 
    else: rek(m,[(33,12),(52,6),(100,14)]); cab=(54,81)
    L=m.L; XX=(np.arange(L)+.5)[:,None,None]; Z=(np.arange(m.H)+.5)[None,None]; v=V(m); R=m.o&rood(m.c); zw=np.array(m.c[...,0]/196.)[...,None]
    incab=(XX>cab[0])&(XX<cab[1])
    if soort=='ns6400': kap=np.array((76,80,92)); cb=np.array(GEEL); rk=(244,188,0); eind=GEEL
    else: kap=np.array((204,204,198)); cb=np.array((228,228,228)); rk=(244,188,0); eind=GEEL
    wit=m.o&(m.c.min(-1)>175)&(Z<28); m.c[wit]=rk; m.c[m.o&is_(BLG,GR1)(m.c)&((XX<16)|(XX>L-16))]=(220,168,0)
    b=np.clip(m.c[...,0]/160.,.62,1.08)[...,None]; m.c=np.where(R[...,None],np.where(incab[...,None],cb,kap)*b,m.c)
    if soort=='ns6400': v.tekst('NS',cab[0]+7,24,D5); v.tekst('6401',cab[0]+3,17,D5)
    else:
        v.zij((v.X>cab[0])&(v.X<cab[1])&(v.Z>14)&(v.Z<18.5),(24,60,140)); v.tekst('7784',cab[0]+6,22,D3)
        v.zij((v.Z>32.6)&(v.Z<33.8)&((v.X<cab[0])|(v.X>cab[1])),(190,40,30),maxy=14)
    for a in (False,True): v.voor((v.ZF>15)&(v.ZF<38)&(v.YF<18),eind,d=2,vanaf=L-28 if a is False else L-28,waar=is_(tuple(kap*.62),tuple(kap),tuple(kap*.8)) if False else (lambda c:(np.abs(c/np.maximum(c.max(-1,keepdims=True),1)-kap/kap.max()).sum(-1)<.12)&(c.max(-1)>45)),achter=a)
    return m.prep()
