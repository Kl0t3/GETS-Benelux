"""Treinen op basis van voxelmodellen uit GETS (GPL v2, GarlicBread42 e.a.), overgeschilderd en waar nodig verlengd."""
from verf import *
D='gets_voxels/'
def houd(m,keep):
    m.o=m.o[keep]; m.c=m.c[keep]; m.i=m.i[keep]; m.L=len(keep); return m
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
