"""Schilderhulp: schildert op de buitenkant van een voxelmodel (zijkanten, neus, dak) in de tekenstijl van GETS."""
import numpy as np
from gv import Model,load
WIT=(232,232,232);LGR=(216,216,216);GR1=(184,184,184);GR2=(148,148,148);GR3=(116,116,116);D1=(80,80,80);D2=(64,64,64);D3=(48,48,48);D4=(32,32,32);D5=(16,16,16)
DAK=(88,96,112);DAK2=(68,76,92);ROOD=(196,0,0);DROOD=(160,0,0);RAAM=((36,40,68),(48,52,84),(64,64,100));GEEL=(252,196,0);NSBL=(20,56,150);LAMP=(252,252,128);BLG=(156,160,172)
F={'0':'757557','1':'262227'}
FONT={k:v for k,v in {'A':(2,5,7,5,5),'B':(6,5,6,5,6),'C':(3,4,4,4,3),'F':(7,4,6,4,4),'L':(4,4,4,4,7),'N':(6,5,5,5,5),'S':(3,4,2,1,6),'0':(7,5,5,5,7),'1':(2,6,2,2,7),'2':(7,1,7,4,7),'3':(7,1,3,1,7),'4':(5,5,7,1,1),'5':(7,4,7,1,7),'6':(7,4,7,5,7),'7':(7,1,2,2,2),'8':(7,5,7,5,7),'9':(7,5,7,1,7)}.items()}
NSLOGO=('..o###.......','.#o...#...#..','#o.....#..o#.','####.#.####.#','.#o..#.....o#','..#...#...o#.','.......###o..')
class V:
    def __init__(s,m,seed=1): s.m=m; s.rng=np.random.default_rng(seed); s.X,s.Z=np.meshgrid(np.arange(m.L)+.5,np.arange(m.H)+.5,indexing='ij'); s.YF,s.ZF=np.meshgrid(np.abs(np.arange(m.W)+.5-m.W/2),np.arange(m.H)+.5,indexing='ij')
    def kant(s):
        o=s.m.o; return [(1,s.m.W-1-o[:,::-1].argmax(1)),(-1,o.argmax(1))],o.any(1)
    def zij(s,mask,kl,d=2,waar=None,maxy=16):
        """mask[x,z] of (rechts,links); kl kleur of array [x,z,3]; waar(kleur)->bool beperkt tot bestaande kleur"""
        ks,a=s.kant(); mm=mask if isinstance(mask,tuple) else (mask,mask); W=s.m.W
        for (t,y),k in zip(ks,mm):
            diep=(W-1-y) if t>0 else y; q=np.argwhere(k&a&(diep<maxy))
            if not len(q): continue
            x,z=q.T; y0=y[x,z]
            if waar is not None: g=waar(s.m.c[x,y0,z]); x,z,y0=x[g],z[g],y0[g]
            for i in range(d):
                yy=np.clip(y0-t*i,0,W-1); g=s.m.o[x,yy,z]; s.m.c[x[g],yy[g],z[g]]=(np.asarray(kl)[x[g],z[g]] if np.ndim(kl)>1 else kl)
    def voor(s,mask,kl,d=3,vanaf=180,waar=None,achter=False):
        """mask[|y|,z] op de neus (of achterkant)"""
        o=s.m.o; a=o.any(0); x=(o.argmax(0) if achter else s.m.L-1-o[::-1].argmax(0)); q=np.argwhere(mask&a&((x<s.m.L-vanaf) if achter else (x>vanaf)))
        if not len(q): return
        y,z=q.T; x0=x[y,z]
        if waar is not None: g=waar(s.m.c[x0,y,z]); y,z,x0=y[g],z[g],x0[g]
        for i in range(d):
            xx=np.clip(x0+(i if achter else -i),0,s.m.L-1); g=s.m.o[xx,y,z]; s.m.c[xx[g],y[g],z[g]]=kl
    def ruis(s):
        r=s.rng.random((s.m.L,s.m.H)); 
        for _ in range(2): r=(r+np.roll(r,1,0)+np.roll(r,-1,0)+np.roll(r,1,1)+np.roll(r,-1,1)+np.roll(r,(1,1),(0,1)))/6
        r=(r.argsort(axis=None).argsort().reshape(r.shape))/r.size; return np.where((r<.45)[...,None],RAAM[0],np.where((r<.82)[...,None],RAAM[1],RAAM[2])).astype(np.float32)
    def raam(s,x0,x1,z0,z1,rand=D4,r=1.2):
        X,Z=s.X,s.Z; dx=np.maximum(np.maximum(x0-X,X-x1),0); k=(X>x0)&(X<x1)&(Z>z0)&(Z<z1)
        hoek=(np.minimum(X-x0,x1-X)+np.minimum(Z-z0,z1-Z))<r; s.zij(k&~hoek,rand); b=(X>x0+1)&(X<x1-1)&(Z>z0+1)&(Z<z1-1); s.zij(b,s.ruis())
    def band(s,x0,x1,z0,z1,kl,**k): s.zij((s.X>x0)&(s.X<x1)&(s.Z>z0)&(s.Z<z1),kl,**k)
    def deur(s,x0,x1,z0,z1,kl,ramen=(15,4),frame=D4,midden=GR2,glas=True):
        s.band(x0,x1,z0,z1+1,frame); s.band(x0+2,x1-2,z0+1,z1-1,kl); c=(x0+x1)/2; s.band(c-1,c+1,z0+1,z1-1,midden)
        if glas:
            w=(x1-x0-6)/2
            for a in (x0+3,c+1): s.raam(a,a+w-(0 if w<6 else .0),z0+ramen[0],z1-ramen[1],rand=D3)
    BREED={'N':(4,(9,13,11,9,9))}
    def tekst(s,t,x,z,kl,schaal=1):
        """x = linkerkant gezien vanaf elke zijde"""
        R=np.zeros((s.m.L,s.m.H),bool); L=R.copy(); G=[s.BREED.get(ch,(3,FONT.get(ch,(0,)*5))) for ch in t]; n=(sum(w+1 for w,_ in G)-1)*schaal; o=0
        for w,g in G:
            for r,b in enumerate(g):
                for k in range(w):
                    if b>>(w-1-k)&1:
                        for a in range(schaal):
                            for e in range(schaal): u=(o+k)*schaal+a; zz=z+(4-r)*schaal+e; R[x+u,zz]=1; L[x+n-1-u,zz]=1
            o+=w+1
        s.zij((R,L),kl,d=1)
    def vlak(s,a,b,z1,z2,kl,kant=None,d=2,extra=True):
        """rechthoek op beide zijkanten, of op een kant (0 = de kant waar de neus naar rechts wijst, 1 = de andere)"""
        k=(s.X>a)&(s.X<b)&(s.Z>z1)&(s.Z<z2)&extra; n=np.zeros_like(k); s.zij(k if kant is None else (k,n) if kant==0 else (n,k),kl,d=d,maxy=21)
    def venster(s,a,b,z1,z2,rand=D4,kant=None,balk=0,kl=None):
        """raam met afgeronde hoeken; balk = hoogte van het bovenste schuif- of klapdeel"""
        a,b=round(a),round(b); h=(np.minimum(s.X-a,b-s.X)+np.minimum(s.Z-z1,z2-s.Z))>1.2; s.vlak(a,b,z1,z2,rand,kant,extra=h); s.vlak(a+1,b-1,z1+1,z2-1,s.ruis() if kl is None else kl,kant)
        if balk: s.vlak(a+1,b-1,z2-balk,z2-balk+1,rand,kant,d=1)
    def nslogo2(s,xr,xl,z,kl=D5,half=(116,88,28)):
        """pijlenlogo op een eigen plek per kant: xr op kant 0, xl op kant 1"""
        for soort,verf in (('#',kl),('o',half)):
            R=np.zeros((s.m.L,s.m.H),bool); L=R.copy()
            for r,rij in enumerate(NSLOGO):
                for k,ch in enumerate(rij):
                    if ch==soort: R[xr+k,z+6-r]=1; L[xl+12-k,z+6-r]=1
            s.zij((R,L),verf,d=1)
    def nslogo(s,x,z,kl=D5,half=(116,88,28)):
        """pijlenlogo van NS, 13 x 7 voxels, op beide kanten leesbaar; x = linkerkant gezien vanaf elke zijde, half = mengkleur voor de schuine stukjes"""
        for soort,verf in (('#',kl),('o',half)):
            R=np.zeros((s.m.L,s.m.H),bool); L=R.copy()
            for r,rij in enumerate(NSLOGO):
                for k,ch in enumerate(rij):
                    if ch==soort: R[x+k,z+6-r]=1; L[x+12-k,z+6-r]=1
            s.zij((R,L),verf,d=1)
def is_(*kl):
    K=[np.array(k) for k in kl]
    return lambda c:np.any([np.abs(c-k).sum(-1)<8 for k in K],0)
def helder(c): return c.min(-1)>195
def blauw(c): return (c[...,2]>150)&(c[...,0]<60)
def rood(c): return (c[...,0]>85)&(c[...,1]<60)&(c[...,2]<60)
def allesvan(m,f,kl):
    g=m.o&f(m.c); m.c[g]=kl
