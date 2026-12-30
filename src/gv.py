"""Voxelmodel -> sprites, met projectie en belichting gemeten aan GETS (BR 4110).
Modelruimte: x = lengte (voor = hoog), y = breedte (rechterkant = hoog), z = hoogte; 230 x 42 x 67 voor een rijtuig van ~26,5 m."""
import numpy as np, struct
from PIL import Image
BOX=[(32,180),(144,124),(248,68),(144,124)]
#        lengte->x  breedte->x lengte->y breedte->y hoogte  oorsprong
AF=[(0.,.771,.4715,0.,.785,3.35,3.0),(.4835,.4625,.2425,.2595,.658,-8.2,14.1),(.969,0.,0.,.367,.7185,0.,8.46),(.481,.511,.2415,.2245,.662,17.,14.7)]
YR=[108,76,56,76]   # rij in het vak waar het wereldpunt van het voertuig ligt
Lz=np.array([.5*np.cos(np.radians(40)),.866*np.cos(np.radians(40)),np.sin(np.radians(40))])
def blur(a):
    for ax in range(3):
        n=a.shape[ax]; p=np.pad(a,[(2,2) if i==ax else (0,0) for i in range(3)],mode='edge'); s=lambda o:np.take(p,range(2+o,2+o+n),axis=ax); a=(s(-2)+2*s(-1)+3*s(0)+2*s(1)+s(2))/9
    return a
class Model:
    def __init__(m,L=230,W=42,H=67): m.L,m.W,m.H=L,W,H; m.c=np.zeros((L,W,H,3),np.float32); m.o=np.zeros((L,W,H),bool)
    def prep(m):
        o=np.pad(m.o,1); n=np.stack(np.gradient(-blur(o.astype(np.float32))),-1)[1:-1,1:-1,1:-1]; n=n/np.maximum(np.linalg.norm(n,axis=-1,keepdims=True),1e-6)
        P=[];C=[];N=[]; k=(np.arange(3)+.5)/3; u,v=[q.ravel() for q in np.meshgrid(k,k)]
        for ax in range(3):
            for s in (-1,1):
                e=m.o&~np.roll(o,-s,axis=ax)[1:-1,1:-1,1:-1]; idx=np.argwhere(e)
                if not len(idx): continue
                f=np.zeros((9,3)); a,b=[i for i in range(3) if i!=ax]; f[:,a]=u; f[:,b]=v; f[:,ax]=1 if s>0 else 0
                P.append((idx[:,None,:]+f[None]).reshape(-1,3)); C.append(np.repeat(m.c[e],9,0)); fn=np.zeros(3); fn[ax]=s; nn=n[e]*.75+fn*.35; nn/=np.linalg.norm(nn,axis=1,keepdims=True); N.append(np.repeat(nn,9,0))
        m.P=np.concatenate(P)-np.array([m.L/2,m.W/2,0]); m.C=np.concatenate(C); m.N=np.concatenate(N); return m
    def render(m,v,sc=1.,S=3,cx=0.):
        """cx: verschuiving langs de trein in voxels"""
        a=np.deg2rad(v*45); f=np.array([np.sin(a),-np.cos(a)]); r=np.array([np.cos(a),np.sin(a)]); A=AF[v%4]; sg=lambda q:0. if abs(q)<1e-9 else np.sign(q)
        x,y,z=m.P[:,0]+cx,m.P[:,1],m.P[:,2]
        gx=sg(f[0])*A[0]*x+sg(r[0])*A[1]*y; gy=sg(f[1])*A[2]*x+sg(r[1])*A[3]*y-A[4]*z
        G=np.stack([f[0]*m.N[:,0]+r[0]*m.N[:,1],f[1]*m.N[:,0]+r[1]*m.N[:,1],m.N[:,2]],1); dep=(f[1]*x+r[1]*y)*.866+z*.5
        w,h=[int(q*sc) for q in BOX[v%4]]; oxr,oyr=round(A[5]/4)*4,round(A[6]/4)*4
        ix=np.floor((gx+BOX[v%4][0]/2+A[5]-oxr)*sc*S).astype(int); iy=np.floor((gy+YR[v%4]+A[6]-oyr)*sc*S).astype(int)
        ok=(ix>=0)&(iy>=0)&(ix<w*S)&(iy<h*S)&(G[:,1]*.866+G[:,2]*.5>-.25); i=(iy*(w*S)+ix)[ok]; o=np.argsort(dep[ok],kind='stable')
        sh=.645+.478*np.clip(G[ok]@Lz,0,1); col=m.C[ok]*sh[:,None]; i=i[o]
        B=np.zeros((w*S*h*S,3),np.float32); al=np.zeros(w*S*h*S,np.float32); B[i]=col[o]; al[i]=1
        B=B.reshape(h,S,w,S,3).sum((1,3)); q=al.reshape(h,S,w,S); n=q.sum((1,3)); B/=np.maximum(n,1)[...,None]
        return Image.fromarray(np.dstack([np.clip(B,0,255),np.where(n>=.45*S*S,255,0)]).astype(np.uint8),'RGBA')
def offs(v,sc=1.):
    A=AF[v%4]; return int((-BOX[v%4][0]/2+round(A[5]/4)*4)*sc),int((-YR[v%4]+round(A[6]/4)*4)*sc)
def load(fn,L=230,shift=0):
    from voxread import read
    s,x,p,*_=read(fn); l,W,H=s[0]; m=Model(max(l,L),W,H); q=x[0].astype(int); a=(m.L-l)//2+shift; m.i=np.zeros((m.L,W,H),np.uint8); m.pal=p
    m.i[q[:,0]+a,W-1-q[:,1],q[:,2]]=q[:,3]; m.o=m.i>0; m.c=np.where(m.o[...,None],p[np.maximum(m.i,1)-1,:3],0).astype(np.float32); return m
