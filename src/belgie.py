"""Belgische treinstellen van 1954 tot 2021: AM54 en AM56, AM62/66/73 (klassiek), AM75, AM80 (Break), AM86, AM96, de motorwagens reeks 43 en 41 en de M7-dubbeldekker.
Maten van de technische fiches op mmfl58.be (baklengte, draaistellen, hoogte, gewicht, plaatsen); plaats van ramen, deuren en neusprofiel opgemeten van de zijaanzichten van MLG (10 pixels per meter, in de app HyperRail);
koppen en kleuren naar foto's op mmfl58.be; logo's, nummers, roosters, dakapparatuur en andere kleine details naar zijfoto's en foto's van bovenaf op Wikimedia Commons. Alle maten hieronder zijn in decimeters vanaf de voorkant en boven de rail; Bak rekent ze om naar voxels.
Draaistellen uit GETS-modellen (GPL v2)."""
from oud import *
from verf import FONT
BX=(112,16,32); BXD=(88,4,16); GB=(252,212,0); NW=(216,216,216); NB=(0,36,132); NR=(224,0,0); NRD=(160,0,0); GN=(32,72,44); GND=(16,52,24); OR=(252,108,0); ORD=(204,136,8); GG=(152,192,168); GL=(48,52,84)
class Bak:
    """W = lengte in dm, H = hoogte van het dak in dm, top = hoogte in voxels; N = lengte van de neus die zijn ware vorm houdt, f0 = plaats van de punt; prof = [(hoogte, afstand)] van de neus"""
    def __init__(s,W,kop,kl,dak,hd,H,c,top=47.5,f0=0,N=0,prof=None,hoek=None,knik=35,smal=8,bol=4.5,hb=8,L=230,vloer=None):
        s.L=L; s.f0=f0; s.prof=prof; s.sz=sz=top/H; s.kop=kop; k=sz
        if kop: tt=(W-1.5-N); e=L-1.5-(N-f0)*k; s.x=lambda p:L-1.5-(p-f0)*k if p<=N else e*(1-(p-N)/tt)
        else: s.x=lambda p:L*(1-p/W)
        if kop: h_,p_=zip(*sorted(prof)); fr=lambda X,Y,Z:L-1.5-(np.interp(Z/sz,h_,p_)-f0)*k-hoek(Y,Z/sz)
        else: fr=lambda X,Y,Z:np.full_like(X,L)
        s.c=[s.x(q) for q in c]; s.fr=fr
        s.m,s.v,s.X,s.Y,s.Z=basis(L,lambda Z:20.2-glad((Z-knik*sz)/(top+.5-knik*sz))**2*smal,lambda Y:top-(Y/20.2)**2.8*bol,fr,kl,dak,hd*sz,z0=hb*sz,bog=[(q-22,q+22) for q in s.c])
        s.glasdak=hd*sz; s.vp=(L-1.5-s.v.X)/k+f0      # vp = afstand tot de punt in dm, voor schuine vlakken bij de neus
        if kop and N: s.vp=np.where(s.v.X<e,N+(1-s.v.X/e)*tt,s.vp)
        if vloer: p,q=s.iv(*vloer[:2]); t=(s.X>p+(hb*sz-s.Z)*.35)&(s.X<q-(hb*sz-s.Z)*.35)&(s.Y<19.9)&(s.Z>vloer[2]*sz)&(s.Z<10.6)&~s.m.o; s.m.o[t]=1; s.m.c[t]=kl      # lage vloer tussen de draaistellen
    def iv(s,a,b): p,q=s.x(a),s.x(b); return (min(p,q),max(p,q))
    def band(s,h1,h2,kl,a=None,b=None,d=2):
        p,q=(0,s.L) if a is None else s.iv(a,b); s.v.vlak(p,q,h1*s.sz,h2*s.sz,kl,d=d)
    def ramen(s,l,h1,h2,rand,balk=0,kl=None,kant=None):
        for a,b in l: p,q=s.iv(a,b); s.v.venster(p,q,h1*s.sz,h2*s.sz,rand,balk=balk,kl=kl,kant=kant)
    def deur(s,a,b,h1,h2,kl,naad,n=2,ruit=None,rand=D3,laad=False,drempel=True):
        """deur met n vleugels; ruit = (onder, boven) in dm"""
        v=s.v; p,q=s.iv(a,b); p,q=round(p),round(q); z1,z2=h1*s.sz,h2*s.sz; v.vlak(p,q,z1,z2,naad); v.vlak(p+1,q-1,z1+.6,z2-1,kl); w=(q-p-2)/n
        for i in range(n):
            o=p+1+i*w; (v.vlak(round(o),round(o)+1,z1+.6,z2-1,naad,d=1) if i else None)
            if ruit:
                u=o+(.5 if i else 0)+w/2; r=1 if w<5.5 else 1.6 if w<8 else 2.6; g=[round(u-r),round(u+r)]
                if r==1: v.vlak(g[0],g[1],ruit[0]*s.sz,ruit[1]*s.sz,GL)
                else: v.venster(g[0]-(r<2),g[1]+(r<2) if r<2 else g[1],ruit[0]*s.sz,ruit[1]*s.sz,rand)
        if laad: open_deur(v,p,q,z1+.6,z2-1)
        if drempel: v.vlak(p,q,z1-1.4,z1,GR3,d=1)
    def onder(s,l):
        X,Y,Z=s.X,s.Y,s.Z
        for a,b,h,kl in l: p,q=s.iv(a,b); t=(X>p)&(X<q)&(Y<17.4)&(Z>h*s.sz)&(Z<10)&~s.m.o; s.m.o[t]=1; s.m.c[t]=kl; s.m.c[t&(Y>16.4)&((X<p+1)|(X>q-1))]=D4
    def draaistellen(s):
        for i,q in enumerate(sorted(s.c)): plak(s.m,'BR_4110_middle1',10,46,0,9,round(q-18),spiegel=bool(i))
        t=s.m.o&(s.Z<9.4)&(s.m.c.min(-1)>120); s.m.c[t]=D1
    def voor(s,mask,kl,d=3,vanaf=34): s.v.voor(mask,kl,d=d,vanaf=s.L-vanaf)
    def dakkast(s,a,b,w,h,kl,rib=0):
        p,q=s.iv(a,b); t=(s.X>p)&(s.X<q)&(s.Y<w)&(s.Z>44)&(s.Z<h); s.m.o[t]=1; s.m.c[t]=kl
        if rib: s.m.c[t&((s.X.astype(int)%rib)==0)]=D3
    def rooster(s,a,b,h1,h2,kl=D2): p,q=s.iv(a,b); k=(s.v.X>p)&(s.v.X<q)&(s.v.Z>h1*s.sz)&(s.v.Z<h2*s.sz); s.v.zij(k&((s.v.X.astype(int)%2)==0),kl,d=1,maxy=21)
    def klaar(s): eind_wand(s.m,s.v,s.kop); return s.m.prep()
    def dubbel(s,K):
        """motorwagen met aan beide kanten een cabine: de voorste K voxels een halve slag gedraaid aan de achterkant"""
        m=s.m; m.o[:K]=m.o[-K:][::-1,::-1]; m.c[:K]=m.c[-K:][::-1,::-1]; return m.prep()
    def verlaag(s,a,b,h,kl,schuin=(0,0)):
        """lager dakdeel tussen a en b; schuin = helling van de overgang aan de kant van a en van b"""
        p,q=s.iv(a,b); z=h*s.sz; t=(s.X>p-(s.Z-z)*schuin[1])&(s.X<q+(s.Z-z)*schuin[0])&(s.Z>z); s.m.o[t]=0; k=s.m.o&(s.X>p)&(s.X<q)&(s.Z>z-2.2)&(s.Y<17.4); s.m.c[k]=kl
    # kleine details, nagekeken op zijfoto's en foto's van bovenaf op Wikimedia Commons
    def beeld(s,rijen,p,h,kl,kant=None):
        """pixelpatroon op beide kanten, overal goed leesbaar; p = midden, h = onderkant in dm"""
        w=len(rijen[0]); x=round(s.x(p)-w/2); z=round(h*s.sz); R=np.zeros((s.L,s.m.H),bool); L=R.copy()
        for i,rij in enumerate(rijen):
            for k,ch in enumerate(rij):
                if ch=='#' and 0<=x+k<s.L: R[x+k,z+len(rijen)-1-i]=1; L[x+w-1-k,z+len(rijen)-1-i]=1
        nul=np.zeros_like(R); s.v.zij((R if kant!=1 else nul,L if kant!=0 else nul),kl,d=1,maxy=21)
    def logo(s,p,h,kl,kant=None,klein=False): s.beeld(KLOGO if klein else BLOGO,p,h,kl,kant)
    def bordjes(s,l,h,kl):
        """bordjes met de klasse, naast de ramen"""
        for p in l: s.beeld(('###','#.#','###','###') if kl==WIT else ('##.','..#','.#.','###'),p,h,kl)
    def getal(s,p,h,t,kl): s.v.tekst(t,round(s.x(p)-(4*len(t)-1)/2),round(h*s.sz),kl)
    def opschrift(s,a,b,h,kl,n=3):
        """rijtje kleine letters en tekens op de onderrand"""
        p,q=s.iv(a,b); x=np.arange(s.L); k=(x>p)&(x<q)&(((x*x*7+x*5+n)%11)<5); z=round(h*s.sz); M=np.zeros((s.L,s.m.H),bool); M[k,z]=1; s.v.zij(M,kl,d=1,maxy=21)
    def lamel(s,a,b,h1,h2,rand,diep):
        """rooster met lijst"""
        p,q=s.iv(a,b); p,q=round(p),round(q); z1,z2=round(h1*s.sz),round(h2*s.sz); v=s.v; v.vlak(p,q,z1,z2,rand,d=1); v.zij((v.X>p+1)&(v.X<q-1)&(v.Z>z1+1)&(v.Z<z2-1)&((v.X.astype(int)%2)==0),diep,d=1,maxy=21)
    def rok(s,l,kl,z=5.4,hb=9.6):
        """verlaagde rand onder de deuren, met schuine uiteinden"""
        X,Y,Z=s.X,s.Y,s.Z
        for a,b in l: p,q=s.iv(a,b); t=(X>p-3+(hb-Z)*.9)&(X<q+3-(hb-Z)*.9)&(Y>15)&(Y<19.9)&(Z>z)&(Z<hb+1)&~s.m.o; s.m.o[t]=1; s.m.c[t]=kl
    def treden(s,a,b,hs=(4.4,6.6),kl=GR2):
        p,q=s.iv(a,b); X,Y,Z=s.X,s.Y,s.Z
        for h in hs: t=(X>p)&(X<q)&(Y>18)&(Y<20.6)&(np.abs(Z-h*s.sz)<.7); s.m.o[t]=1; s.m.c[t]=kl
        t=((np.abs(X-p-1)<.7)|(np.abs(X-q+1)<.7))&(Y>18)&(Y<20)&(Z>hs[0]*s.sz)&(Z<10); s.m.o[t]=1; s.m.c[t]=D2
    def dakvlak(s,a,b,y0,y1,kl,om=0,van=0):
        """verf op de bovenkant van het dak tussen |y| = y0 en y1; om = alleen elke om-de strook in de lengte (ribbels)"""
        p,q=s.iv(a,b); m=s.m; H=m.H; T=H-1-m.o[:,:,::-1].argmax(2); yy=np.abs(np.arange(m.W)+.5-m.W/2); xs=np.arange(s.L)+.5
        k=(xs[:,None]>p)&(xs[:,None]<q)&(yy[None]>y0)&(yy[None]<y1)&(T>36)
        if om: k&=((yy.astype(int)-van)%om==0)[None]
        for d in range(2): i,j=np.nonzero(k); m.c[i,j,T[i,j]-d]=kl
    def ribbels(s,a,b,y1,licht,donker,y0=-1,om=3): s.dakvlak(a,b,y0,y1,licht); s.dakvlak(a,b,y0,y1,donker,om=om,van=1)
    def paddestoel(s,p,kl=GR2,r=3.2,h=2.6,y=0):
        X,Y,Z=s.X,s.Y,s.Z; c=s.x(p); t=int(np.argwhere(s.m.o[int(c),s.m.W//2]).max()); q=((X-c)**2+(Y-y)**2<r*r)&(Z>t)&(Z<t+1+h); s.m.o[q]=1; s.m.c[q]=kl; s.m.c[q&(Z<t+2)]=D2
    def goot(s,a,b,w,diep,kl):
        """verdiept middendeel van het dak"""
        p,q=s.iv(a,b); t=(s.X>p)&(s.X<q)&(s.Y<w)&(s.Z>47.5-diep); s.m.o[t]=0; s.dakvlak(a,b,-1,w,kl)
    def kist(s,a,b,w,z2,kl,rib=2,y0=-1,z1=40):
        """apparatuurkast op het dak met koelribben"""
        p,q=s.iv(a,b); t=(s.X>p)&(s.X<q)&(s.Y>y0)&(s.Y<w)&(s.Z>z1)&(s.Z<z2); s.m.o[t]=1; s.m.c[t]=kl
        if rib: s.m.c[t&(s.Z>z2-1.6)&((s.X.astype(int)%rib)==0)]=D3
    def buis(s,a,b,y,kl=GR3):
        """kabelbuis over het dak"""
        p,q=s.iv(a,b); m=s.m; T=m.H-1-m.o[:,:,::-1].argmax(2); xs=np.arange(s.L)
        for j in range(m.W):
            if abs(abs(j+.5-m.W/2)-y)<.55:
                for i in xs[(xs>p)&(xs<q)]: m.o[i,j,T[i,j]+1]=1; m.c[i,j,T[i,j]+1]=kl
    def voorgetal(s,h,t,kl,dy=0,vanaf=34):
        """nummer op de voorkant, leesbaar van voren; dy = verschuiving"""
        m=s.m; W=m.W; a=m.o.any(0); x0=m.L-1-m.o[::-1].argmax(0); z=round(h*s.sz); y=W//2+(4*len(t)-1)//2+dy
        for o,ch in enumerate(t):
            for i,bits in enumerate(FONT[ch]):
                for k in range(3):
                    j,zz=y-o*4-k,z+4-i
                    if bits>>(2-k)&1 and 0<=j<W and a[j,zz] and x0[j,zz]>m.L-vanaf: m.c[x0[j,zz],j,zz]=kl; m.c[x0[j,zz]-1,j,zz]=kl
KLOGO=('.###.','#...#','#.#.#','#...#','.###.')
NG=(100,100,100)      # grijs van logo's en nummers in de New Look
BLOGO=('.#####.','#.##..#','#.#.#.#','#.##..#','#.#.#.#','#.##..#','.#####.')
def lamp(b,y,h,kl,r=5,i=2.2,rand=D4): d=(b.v.YF-y)**2+(b.v.ZF-h*b.sz)**2; b.voor(d<r,rand); b.voor(d<i,kl)
def koppeling(b,z=11,kl=D2):
    X,Y,Z=b.X,b.Y,b.Z; L=b.L; q=(X>L-10)&(X<L-1)&(Y<3.2)&(Z>z-3)&(Z<z+3); b.m.o[q]=1; b.m.c[q]=kl
def cijfer(b,p,h,t,kl): b.v.tekst(t,round(b.x(p)),round(h*b.sz),kl)

# ---------------------------------------------------------------- AM96
def am96(deel,laad=False):
    """AM96 (1996): drie bakken van 26,40 m met de dikke rubberen rand om de kop. bx: Bx; pan: B met twee stroomafnemers; ax: ADx met deur voor rolstoelen en eerste klas"""
    kop=deel!='pan'; RB=(48,48,48); BD=(100,100,100)
    b=Bak(264,kop,NW,(148,148,148),31,40,(36.5,223.5) if kop else (40,224),prof=[(0,0),(40,0)],hoek=lambda Y,h:(np.clip(Y-13,0,9)/7.2)**2.4*3,knik=31,smal=7,L=246)
    m,v,X,Y,Z=b.m,b.v,b.X,b.Y,b.Z; L=b.L
    b.band(4,9,GR3); b.band(9,12,NB); b.band(31,32.4,GR1,d=1)
    b.ribbels(24 if kop else 3,238 if kop else 261,17.6,(168,168,168),(132,132,132))
    if kop:
        W=[(68+20*i,83+20*i) for i in range(8)]+[(228,235)]
        if deel=='bx': b.band(20,29,BD,18,43); b.band(20,29,BD,68,235); b.ramen([(28,43)]+W,20,29,D2); b.ramen([(45,50)],23.4,28,GR3)
        else:
            b.band(20,29,BD,76,235); b.ramen([(76,83)]+W[1:],20,29,D2); b.ramen([(70,76)],23.4,27.6,GR3); b.deur(25,41,5.5,30.6,NW,GR2,1,(14,28.6),GR3,laad=False); b.band(30.4,31.2,GB,62,238,d=1)
        b.ramen([(9.4,18.4)],19.6,29,D3); v.vlak(b.x(13.8),b.x(13.8)+1,20.6*b.sz,28*b.sz,D3,d=1); dr=((51,62),(238,249))
    else:
        b.band(20,29,BD,35,230); b.ramen([(35+20*i,50+20*i) for i in range(10)],20,29,D2); dr=((15,26),(238,249))
    for a,e in dr: b.deur(a,e,6.4,31,NR,NRD,1,(15.4,29),(112,16,32),laad)
    sk=(X>b.c[1]+21)&(X<b.c[0]-21)&(Y<19.4-np.clip(9-Z,0,9)*.5)&(Z>3.4)&(Z<10.6)&~m.o; m.o[sk]=1; m.c[sk]=GR3; m.c[sk&((X.astype(int)%24)==0)]=D2; m.c[sk&(Z<5)]=D1      # doorlopende schort
    for a,e in ((29,40),(45,51),(70,81),(90,101),(130,141),(170,181),(210,221)) if kop else ((40,51),(80,91),(120,131),(160,171),(210,221)): b.lamel(a,e,32.6,36.6,(100,100,100),D3)
    for a,e in ((84,92),(118,132),(160,168)): b.lamel(a,e,4.2,8.4,D1,D4)      # luiken in de schort
    b.rok([(8,19)] if kop else [(4,13),(251,260)],GR2,5.6)
    b.logo(105 if kop else 110,13.2,NG); b.opschrift(*((103,152) if deel=='bx' else (134,178) if kop else (106,146)),10.2,LGR); b.getal(65 if kop else 30.6,24,'1' if deel=='ax' else '2',NG); (None if kop else b.getal(234,24,'2',NG))
    if kop: b.getal(15.4,13,'447',NG)
    b.draaistellen()
    if kop:
        r=(X>L-7.2)&(X<L-.4-(np.clip(Y-12,0,10)/8)**2*3-(np.clip(Z-40,0,9)/8)**2*3)&(Y<21-glad((Z-36)/12)**2*7)&(Z>4)&(Z<48.6-(Y/20.2)**3*5); m.o[r]=1; m.c[r]=RB; m.c[m.o&(X>L-7.2)]=RB
        u=(X>L-4.6)&(Y<10.6)&(Z>17)&(Z<41.4); m.o[u]=False      # het deurvak ligt dieper dan de rand
        F,H=v.YF,v.ZF; q=(F<10.6)&(H>17)&(H<41.4); b.voor(q,GB,d=2,vanaf=14); b.voor(q&(F<9.4)&(H>27.4)&(H<40.4),GL,d=2,vanaf=14); b.voor((F<1)&(H>38)&(H<40),LAMP,d=2,vanaf=14); b.voor((F<9.4)&(F>6.4)&(H>25)&(H<26.4),D4,d=2,vanaf=14)
        for h,kl in ((19.8,LAMP),(23.6,D3)): b.voor((F-8.4)**2+(H-h)**2<1.8,kl,d=2,vanaf=14)
        b.voorgetal(16.6,'447',D4,vanaf=14); b.voor((np.abs(H-27.2)<.6)&(F<9.4),D4,d=1,vanaf=14); b.voor((F<8)&(H>5)&(H<15),D4,d=5,vanaf=14); koppeling(b,10.5)
    else: eenarm(m,round(b.x(228)),47,True); eenarm(m,round(b.x(228))-29 if b.x(228)>29 else 1,47,False)
    return b.klaar()

# ---------------------------------------------------------------- AM80 Break
def am80(deel,laad=False):
    """AM80-82-83 'Break' (1981). deel_stijl; deel: pan = ABDx met stroomafnemer en bagageruimte, bx = Bx, b = middenrijtuig van 1991; stijl: r = bordeauxrood, m = Memling, n = New Look"""
    deel,st=deel.split('_'); kop=deel!='b'; K,DK,KZ={'r':(BX,(132,132,132),GR1),'m':((184,184,184),(132,132,132),WIT),'n':(NW,(148,148,148),GR2)}[st]; BR=(116,68,40) if st!='n' else None
    prof=[(5,8),(8,5.5),(13,4),(15,3),(16,2),(18,2),(21,3),(24,4),(27,5),(30,6),(33,7),(35,8),(36,9),(37,10),(38,11),(39,13),(40,15),(41,18.5),(42,24)]
    b=Bak(252 if kop else 248,kop,K,DK,36,41,(36,218) if kop else (33.5,214.6),top=47.8,f0=2,N=20,prof=prof,hoek=lambda Y,h:(Y/20.2)**3.4*(6.5-np.clip(h-24,0,12)*.12),knik=33,smal=7.5)
    m,v,X,Y,Z=b.m,b.v,b.X,b.Y,b.Z; L=b.L; h1,h2=19,30
    if st=='r': b.band(15,18,WIT); b.band(8,9,BXD)
    elif st=='m': b.band(11,14,NB); b.band(14,15,NR); b.band(8,11,GR3)
    else: b.band(8,11,NB); b.band(34.4,35.2,GR2,d=1)
    DL,DN=((BX,BXD) if st=='r' else (K,GR3) if st=='m' else (NR,NRD))
    if deel=='pan':
        w1=[(72,85),(91,104),(110,123),(129,142)]; w2=[(168,181),(185,198),(202,215),(219,232)]; b.ramen(w1+w2,h1,h2,KZ,balk=5); b.ramen([(45,54)],h1,h2,KZ,balk=5 if st!='n' else 0,kant=1 if st=='r' else None); (b.logo(49,20,WIT,kant=0) if st=='r' else None)
        b.deur(24,39,10.6,31,K,GR2 if st!='r' else BXD,2,(20,29),D3); b.deur(58,66.5,7.6,32,DL,DN,1,(19.6,29.4),D3,laad); dr=((148,163),); b.band(31.4,32.4,GB,67,147,d=1)
    elif deel=='bx': b.ramen([(24,37),(41,54),(58,71),(96,109),(113,126),(130,143),(147,160),(185,198),(202,215),(219,232)],h1,h2,KZ,balk=5); dr=((76,91),(165,180))
    else: b.ramen([(10,17),(20,33),(37,50),(54,67),(92,105),(109,122),(126,139),(143,156),(198,211),(215,228)],h1,h2,KZ,balk=5); dr=((72,87),(161,176))
    for a,e in dr: b.deur(a,e,7.6,32,DL,DN,2,(19.6,29.4),D3,laad)
    if st=='m':      # Memling: rode driehoekjes onder de deuren en een rood-blauwe punt bij de bakovergang
        for a,e in (((58,66.5),) if deel=='pan' else ())+dr: p=b.x((a+e)/2); w=(e-a)*.44; v.zij((np.abs(v.X-p)<w-(v.Z/b.sz-14)*1.05)&(v.Z>14*b.sz)&(v.Z<20*b.sz),NR,maxy=21)
        for einde in ((0,) if kop else (0,1)): u=(v.X-3)/b.sz if not einde else (L-3-v.X)/b.sz; h=v.Z/b.sz; v.zij((u<13-np.abs(h-21)*1.2)&(h>14)&(h<29),NR,maxy=21); v.zij((u<14-np.abs(h-12)*.95)&(h>9)&(h<20.6),NB,maxy=21)
    b.onder([(74,144,3.4,D3)] if deel=='pan' else [(64,72,3.6,D3),(93,163,3.4,D3),(184,191,3.6,D3)] if deel=='bx' else [(56,67,5,D2),(95,113,3.6,D3),(133,153,3.6,D3),(182,193,5,D2)])
    b.draaistellen()
    # dak: verdiept midden met apparatuur tussen twee schuine randen
    e0,e1=(25,249) if kop else (4,244); b.goot(e0,e1,10.4,2.6,(84,84,84)); b.dakvlak(e0,e1,10.4,14.4,(184,184,184) if st!='m' else (168,168,168)); b.dakvlak(e0,e1,10.2,11.2,(116,116,116))
    for p in (60,100,140,180) if kop else (48,90,132,176): b.dakvlak(p,p+1.4,10.4,17,(100,100,100))
    for a,e,w,z,kl in ((28,42,8.6,49.4,(100,100,100)),(50,84,7,48.6,(116,116,116)),(92,116,8.6,49.6,(80,80,80)),(124,162,7.4,48.8,(100,100,100)),(170,202,8.6,49.4,(80,80,80)))+(() if deel=='pan' else ((210,240,7.4,48.6,(116,116,116)),)): b.kist(a,e,w,z,kl,2 if z>49 else 4)
    for a,e in ((140,160),) if deel=='pan' else ((63,103),(152,192)) if deel=='bx' else ((76,84),(166,174)): b.lamel(a,e,36.8,39.4,(116,116,116),D3)
    T_=dict(r=WIT,m=(252,252,252),n=NG)[st]; b.bordjes(((88,126,183.4) if deel=='pan' else (56,111,145.4,200) if deel=='bx' else (52,107,141,213)),26.6 if st!='n' else 25,T_)
    b.opschrift(*((98,118) if st=='r' else (94,138)),9.4,LGR); (b.treden(26,37) if deel=='pan' else None)
    if st=='n': b.logo(240,21.4,NG) if kop else b.logo(184,21.4,NG)
    if kop:
        F,H=v.YF,v.ZF/b.sz; VL=34
        # cabineruit opzij
        t=(v.X<b.x(10)-(v.Z/b.sz-22)*.35)&(v.X>b.x(20))&(v.Z>21.4*b.sz)&(v.Z<31*b.sz); v.zij(t,KZ,maxy=21); i=(v.X<b.x(11.4)-(v.Z/b.sz-22)*.35)&(v.X>b.x(19))&(v.Z>22.4*b.sz)&(v.Z<30*b.sz); v.zij(i,GL,maxy=21)
        v.vlak(b.x(21.6),b.x(21.6)+1,9*b.sz,36*b.sz,BXD if st=='r' else GR2,d=1)
        if st!='r': m.c[m.o&(X>b.x(22))&(Z>36.4*b.sz)]=DK
        else: m.c[m.o&(X>b.x(21.4))&(Z>34*b.sz)]=BX
        if st=='m': v.zij((v.X>b.x(21))&(v.X>b.x(8)-(v.Z/b.sz-22)*.35)&(v.Z>21*b.sz)&(v.Z<34*b.sz),(252,188,0),maxy=21); v.zij((v.X>b.x(22))&(v.Z>31.6*b.sz)&(v.Z<34*b.sz),(252,188,0),maxy=21)
        ruit=(H>25)&(H<34); b.voor((H>24.4)&(H<34.6)&(F<18.6),D4 if st!='m' else (252,188,0)); b.voor(ruit&(F>.9)&(F<17.6),GL); b.voor((H>24)&(H<34.6)&(F<.9),D4 if st!='r' else BX)
        if st=='r': b.voor((H>20.2)&(H<23.2)&(F<16.6),GB); b.voor((H>14)&(H<18.2)&(F<20.6),GB,d=4); v.zij((v.X>b.x(21.4))&(v.Z>14.4*b.sz)&(v.Z<18*b.sz),GB,maxy=21)
        elif st=='m': b.voor((H>14.4)&(H<24.6)&(F<(H-14)*1.55),(252,164,0)); b.voor((H>14)&(H<15)&(F>1),NR); b.voor((H>11)&(H<14),NB); b.voor(H<11,GR3,vanaf=16)
        else: b.voor((H>14.6)&(H<24)&(F<17.4),GB); b.voor(H<11,NB,d=4,vanaf=16)
        for y,kl in ((9.6,LAMP),(14,(224,0,0) if st=='n' else GR1)): lamp(b,y,16.4,kl,4.4,1.9)
        q=(Y<17.6)&(X>L-20)&(X<b.fr(X,Y,Z))&(Z>4.4+glad((L-9-X)/9)*5)&(Z<10)&~m.o; m.o[q]=1; m.c[q]=BX if st=='r' else NB if st=='n' else GR3
        b.voor((F<7.4)&(H>6)&(H<13),D4,d=4); koppeling(b,11.5)
    if deel=='pan': eenarm(m,round(b.x(233)),47,True,rug=True)
    if kop:
        b.voorgetal(14 if st=='r' else 17.4 if st=='m' else 16.6,{'r':'320','m':'414','n':'380'}[st],D4 if st!='n' else (80,80,80)); b.dakvlak(18.6,23,-1,13,D1); b.dakvlak(18.6,23,-1,13,D3,om=2)
        if st=='n': b.getal(14.6,11.8,'380',NG); b.kist(26,36,9.6,51.2,(132,132,132),0)
        for z in (3.6,6.2):      # baanruimer van buizen
            t=(Y>6.4)&(Y<17)&(np.abs(Z-z)<.7)&(np.abs(X-(L-4-(Y/20.2)**3.4*6+(z-3.6)*.3))<1); m.o[t]=1; m.c[t]=GR2 if st=='n' else GR3
        t=(Y>6.4)&(Y<17)&((Y.astype(int)%3)==0)&(Z>3)&(Z<9)&(np.abs(X-(L-4-(Y/20.2)**3.4*6))<1); m.o[t]=1; m.c[t]=GR2 if st=='n' else GR3
    return b.klaar()

# ---------------------------------------------------------------- AM86
def am86(deel,laad=False):
    """AM86-89 (1988), bijnaam 'Duikbril' naar de rand om de voorruit. pan: motorrijtuig; bx: stuurstandrijtuig; stijl r = bordeauxrood, n = New Look"""
    deel,st=deel.split('_'); rd=st=='r'; K=BX if rd else NW; DK=BX if rd else (184,184,184); KZ=GR1 if rd else GR2
    prof=[(3,7),(8,5),(13,4),(22,4),(24,3),(35,3),(37,4),(38,5),(39,7),(39.8,14),(41,20)]
    b=Bak(263,True,K,DK,32.5,39.4,(36,227),top=46.8,f0=3,N=10,prof=prof,hoek=lambda Y,h:(Y/20.2)**4*5.5,knik=31,smal=7,L=246)
    m,v,X,Y,Z=b.m,b.v,b.X,b.Y,b.Z; L=b.L; F,H=v.YF,v.ZF/b.sz
    if rd: b.band(15,18,WIT); b.band(8,9.4,BXD)
    else: b.band(8,11,NB); b.band(31.6,32.5,GR2,d=1)
    w=[(25,38),(41,54),(77,90),(93,106),(109,122),(125,138),(141,154),(157,170),(173,186),(209,222),(225,238)]+([(241,254)] if deel=='bx' else []); b.ramen(w,19,29,KZ); b.ramen([x for i,x in enumerate(w) if i in (0,4,7,10)],19,29,KZ,balk=4); b.ramen([(10,19)],20.4,29,D3)
    v.vlak(b.x(14.6),b.x(14.6)+1,21*b.sz,28.4*b.sz,D3,d=1)
    for a,e in ((56,75),(188,207)): b.deur(a,e,6.4,31,BX if rd else NR,BXD if rd else NRD,2,(18.6,29),D3,laad); (b.rooster(a+2,e-2,12.6,17.6,WIT) if rd else None)
    b.band(29.8,30.8,GB,207,256,d=1)
    b.onder([(84,128,3.6,D3),(128,194,3.2,D3)] if deel=='pan' else [(76,83,4,D3),(115,133,3.8,D3),(175,181,4,D3)]); b.draaistellen()
    # dak: vlak grijs midden met ribbels, schuine zijkanten in de kastkleur met roosters
    b.ribbels(16,260,12.8,(132,132,132) if rd else (116,116,116),(92,92,92) if rd else (84,84,84)); b.dakvlak(15,16,-1,20,D1)
    for a,e in ((22,35),(56,69),(139,152),(155,168),(222,235)) if deel=='pan' else ((56,69),(89,103),(189,202)): b.lamel(a,e,32.8,37,BXD if rd else (148,148,148),D2)
    b.paddestoel(36,D2,1.2,3); b.paddestoel(72); b.paddestoel(150); (b.paddestoel(196) if deel=='bx' else None)
    b.rok([(54,77),(186,209)],BX if rd else NB); b.bordjes((39.6,91.6,171.6,223.6),25.4,WIT if rd else NG); b.opschrift(116,140,9.2,LGR); b.opschrift(20,26,8.8,LGR,1)
    if deel=='pan': b.logo(247,20.6,WIT if rd else NG)
    b.getal(21 if rd else 19,10 if rd else 12.6,'926' if rd else '917',WIT if rd else NG); v.vlak(b.x(9.6),b.x(9.6)+1,9*b.sz,38*b.sz,BXD if rd else D2,d=1)
    # voorkant: grote ruit in een ronde rand
    r=lambda o:((np.clip(F-11.4,0,20)/(7.4-o))**2.4+(np.abs(H-28.6)/(7.2-o*.86))**2.4)<1; el=lambda o:r(o)|((F<=11.4)&(np.abs(H-28.6)<7.2-o*.86))
    if not rd: b.voor((H>11)&(H<39.6),GB,d=4); v.zij((v.X>b.x(9.4))&(v.Z>11*b.sz),GB,maxy=21); m.c[m.o&(X>b.x(12))&(Z>31*b.sz)]=GB
    b.voor(el(0),WIT if rd else GR3,d=3); b.voor(el(1.4),D4,d=3); b.voor(el(2.3),GL,d=3); b.voor((F<.8)&el(1.4),D4,d=3); b.voor(el(2.3)&(F>6)&(F<12)&(H>29)&(H<32.6),(64,64,100),d=1)
    if rd:
        v.zij((np.abs(v.Z/b.sz-(16.5+np.clip((v.X-b.x(20))/b.sz,0,15)*.34))<1.5)&(v.X>b.x(20)),WIT,maxy=21); v.zij((v.X>b.x(19))&(v.Z>13.5*b.sz)&(v.Z<18*b.sz)&(np.abs(v.Z/b.sz-(16.5+np.clip((v.X-b.x(20))/b.sz,0,15)*.34))>1.5),BX,maxy=21)
        b.voor((H>13.4)&(H<17.4),GB,d=4); v.zij((v.X>b.x(6.4))&(v.Z>13.4*b.sz)&(v.Z<17.4*b.sz),GB,maxy=21); b.voor((H>10)&(H<12.4)&(F>8.6),GB,d=4)
    else: b.voor((H>13.4)&(H<17.2),GR2,d=4); b.voor(H<11,NB,d=4,vanaf=16)
    for y,kl in ((10,LAMP),(14,(224,0,0) if not rd else GR1)): lamp(b,y,15.4,kl,4.2,1.9)
    b.voorgetal(13.4,'926' if rd else '917',D4 if rd else GB); p,q=b.iv(4.6,8.8); k=(v.X>p)&(v.X<q)&(v.Z>21.6*b.sz)&(v.Z<29*b.sz); i=(v.X>p+1)&(v.X<q-1)&(v.Z>21.6*b.sz+1)&(v.Z<29*b.sz-1); v.zij(k&~i,BXD if rd else (212,156,32),d=1,maxy=21)      # luik naast de voorruit
    q=(Y<18)&(X>L-18)&(X<b.fr(X,Y,Z)+1)&(Z>3.6)&(Z<9.6)&((Y>8)|(Z<5))&~m.o; m.o[q]=1; m.c[q]=BX if rd else NB; b.voor((F<7.6)&(H>5)&(H<12),D4,d=4); koppeling(b,11)
    if deel=='pan': eenarm(m,round(b.x(226))-4,46.4,True)
    return b.klaar()

# ---------------------------------------------------------------- klassieke stellen
def am62(deel,laad=False):
    """Klassiek tweewagenstel (AM62, 66 en 73). pan: Bx met stroomafnemer; ad: ABDx met bagageruimte; stijl g = groen (1962), r = bordeauxrood (jaren 80), n = gemoderniseerd in New Look (2000)"""
    deel,st=deel.split('_'); K,DK,KZ={'g':(GN,(80,80,80),(184,184,184)),'r':(BX,(116,116,116),GR1),'n':(NW,(132,132,132),GR2)}[st]; KD={'g':GND,'r':BXD,'n':GR2}[st]; GL_=(244,220,76) if st=='g' else GB
    prof=[(0,5),(8,4),(35,4),(36,5),(37,6),(38,9),(39,20)]
    b=Bak(232,True,K,DK,33,37.9,(36.5,200.5) if deel=='pan' else (37,201),top=46.4,f0=4,N=0,prof=prof,hoek=lambda Y,h:(np.clip(Y-8,0,13)/12.2)**2.6*4.6,knik=31,smal=7.5,bol=5)
    m,v,X,Y,Z=b.m,b.v,b.X,b.Y,b.Z; L=b.L; F,H=v.YF,v.ZF/b.sz; h1,h2=20,31
    b.band(12,13,KD if st!='n' else NW,d=1)
    if st=='r': b.band(15,18,WIT)
    if st=='n': b.band(11,14.6,NB); b.band(14.6,15.6,NR,d=1); b.band(8,11,GR3)
    smal=[(4.6,7.6)]
    if deel=='pan': w=[(19,34),(35,50),(67.4,82),(83.4,98),(99.4,114),(115.4,130),(131.4,146),(147.4,162),(163.4,178),(196,211),(212,227)]; dr=((50,67),(178,195))
    else: w=[(10,18),(73,91),(92,110),(111,129),(130,145),(146,161),(162,177),(195.6,210),(211.6,226)]; dr=((176.6,194.4),)
    b.ramen(w,h1,h2,KZ,balk=4)
    DL,DN=(NR,NRD) if st=='n' else (K,KD)
    for a,e in dr: b.deur(a,e,8,32.4,DL,DN,4,(21,30.4),laad=laad)
    if deel=='ad':
        b.ramen([(58,69)],h1,h2,KZ,kl=GR1); b.deur(45,54.6,8,32.4,DL,DN,2,(21,30.4),laad=laad); b.deur(22,39.6,11.6,32.4,K,KD,4,(21,30.4)); b.band(32,33,GL_,46 if st=='n' else 54,129,d=1)
    b.onder([(72,79,6.6,D3),(87,99,5,D2),(117,172,3.4,D3)] if deel=='pan' else [(66,98,4.4,D3),(113,125,4.4,D3),(150,166,5,D2)])
    b.draaistellen(); ventil(m,[round(b.x(q)) for q in ((105,153) if deel=='pan' else (28,79,151,208))],GR3 if st!='g' else D2)
    # voorkant: overgangsdeur in een lijst, twee ruiten, koplampen met gele snorren
    b.ramen(smal,20.6,30.6,KZ); g=(Y<6.8)&(X>L-4)&(X<L+.2)&(Z>12*b.sz)&(Z<33.6*b.sz); m.o[g]=1; m.c[g]=K if st!='n' else (132,132,132); m.c[g&(Y>5.6)]=KD if st=='g' else D2
    b.voor((F<5)&(H>13)&(H<32.6),K if st=='g' else GB); b.voor((F<2.6)&(H>20.6)&(H<30.8),D3); b.voor((F<1.8)&(H>21.4)&(H<30),GL)
    b.voor((F>8.4)&(F<17)&(H>20)&(H<30.6),KZ); b.voor((F>9.4)&(F<16)&(H>21)&(H<29.6),GL)
    b.voor((H>31.8)&(H<33)&(F>6.8),GL_); v.zij((v.X>b.x(13))&(v.Z>32*b.sz)&(v.Z<33*b.sz),GL_,d=1,maxy=21)
    if st=='g':
        for h in (14.2,16.8,19.4): b.voor((np.abs(H-h)<.45)&(F>11.4),GL_,d=2); v.zij((v.X>b.x(11.5-(h<16)*2))&(np.abs(v.Z/b.sz-h)<.45),GL_,d=1,maxy=21)
        lamp(b,13.6,16.8,LAMP,5,2.6,GR1)
    else:
        t=(lambda h:(h>11.6)&(h<19)) if st=='n' else (lambda h:((h>15.2)&(h<19))|((h>11.4)&(h<14.4))); b.voor(t(H)&(F>6.8),GB,d=3); h_=v.Z/b.sz; v.zij((v.X>b.x(17.4)+(h_-15)*1.1)&t(h_),GB,maxy=21)
        if st=='n': v.zij((v.X>b.x(17.4))&(np.abs(v.Z/b.sz-15.4)<.5),WIT,maxy=21); b.voor((np.abs(H-15.6)<.7)&(F>6.8),WIT,d=2)
        if st=='r': b.voor((F<6)&(H>10.6)&(H<13),GB)
        for h,kl in ((17.6,LAMP),(13.6,(196,0,0))): lamp(b,13.4,h,kl,4.6,2)
    buffers(m,kl=D3,z=11.4); b.voor((F<5.6)&(H>7)&(H<12),D3,d=3); koppeling(b,10)
    # dak: kasten met koelribben, kabelbuis, luchthappers
    dk={'g':(64,64,64),'r':(84,84,84),'n':(116,116,116)}[st]
    for a,e,w in ((27,42,7.4),(70,80,5),(110,126,6.4),(150,160,5)) if deel=='pan' else ((26,40,7.4),(84,94,5),(126,140,6.4),(176,186,5),(206,216,5)): b.kist(a,e,w,48.6,dk)
    b.buis(44,222,11.4,GR3 if st!='g' else D1); b.dakvlak(6,228,13.6,14.6,D1 if st=='g' else (132,132,132)); (b.kist(12,22,9,49.8,(132,132,132),0) if st=='n' else None); b.paddestoel(48,D2,2,2)
    if deel=='pan': panto(m,round(b.x(199))-10) if st=='g' else eenarm(m,round(b.x(199))-8,45.6,True)
    kr=K if st!='n' else GR3; b.rok([(49,68),(177,196)] if deel=='pan' else [(44,56),(176,195)],kr); b.treden(*((7,14) if deel=='pan' else (23,38)))
    b.bordjes((34.6,82.8,162.8,211.6) if deel=='pan' else (72,110,162,211),26.8,WIT if st=='r' else NG if st=='n' else (168,184,172)); b.opschrift(104,124,9.6,LGR if st!='g' else (168,184,172))
    if st=='r': b.getal(10.6,15.2,'642',D4); (b.logo(42.2,23,WIT,klein=True) if deel=='ad' else None); b.voorgetal(13.4,'642',D4)
    if st=='n': b.getal(10.6,15.6,'701',(80,80,80)); (b.logo(12.4,21.6,NG) if deel=='pan' else None); b.voorgetal(13.4,'701',(80,80,80))
    return b.klaar()

# ---------------------------------------------------------------- AM75
def am75(deel,laad=False):
    """AM75-76-77 (1975), vierdelig, bijnaam 'Varkensneus'. ax: ADx eerste klas; pan: B met twee stroomafnemers; b: B; bx: Bx. stijl o = grijsgroen met oranje (1975), r = bordeauxrood, n = New Look"""
    deel,st=deel.split('_'); kop=deel in('ax','bx'); K,DK,KZ={'o':(GG,(80,80,80),GR2),'r':(BX,(132,132,132),GR1),'n':(NW,(148,148,148),GR2)}[st]; KD={'o':(120,164,136),'r':BXD,'n':GR2}[st]
    prof=[(0,8),(8,5),(13,4),(16,3),(18,2),(23,2),(24,4),(25,6),(27,7),(29,8),(31,9),(33,10),(35,11),(36,12),(37,13),(38,14),(39,15),(40,18),(41,28)]
    b=Bak(252 if kop else 244,kop,K,DK,36,40,(45,217.5) if kop else (33,209),top=46.8,f0=2,N=20,prof=prof,hoek=lambda Y,h:(Y/20.2)**3.6*5,knik=33,smal=7.5)
    m,v,X,Y,Z=b.m,b.v,b.X,b.Y,b.Z; L=b.L; h1,h2=20,30
    if st=='r': b.band(16,19,WIT); b.band(8,9,BXD)
    elif st=='o': b.band(12,19,OR)
    else: b.band(8,11,NB)
    if deel=='ax': w=[(81+20*i,97+20*i) for i in range(7)]; b.ramen([(51,58)],h1,h2,KZ,balk=3); dr=((65,77),(221,233)); n=1; b.deur(32,44,10,34.6,K,KD,1,(21,30),D3)
    elif deel=='bx': w=[(38,52),(55,69),(72,86),(105,119),(122,136),(139,153),(189,203),(206,220),(223,237)]; dr=((88,103),(172,187)); n=2
    else: w=[(14,28),(31,45),(48,62)]+[(98,112),(115,129),(132,146)]+([(149,163)] if deel=='pan' else [(81,95)])+[(182,196),(199,213),(216,230)]; dr=((64,79),(165,180)); n=2
    b.ramen(w,h1,h2,KZ,balk=4)
    if st=='o':
        for a,e in dr: b.band(8,35,OR,a-2.4,e+2.4)
    DL,DN={'o':(OR,(172,52,12)),'r':(BX,BXD),'n':(NR,NRD)}[st]
    for a,e in dr: b.deur(a,e,8,34.6,DL,DN,n,(20.6,31) if n==2 else (21,30),D3,laad)
    if deel=='ax': b.band(34,35,GB,66,220,d=1)
    b.onder({'ax':[(97,150,3.2,D3),(156,162,4,D2),(164,174,3.4,D3)],'bx':[(95,148,3.2,D3)],'pan':[(83,92,3.4,D3),(94,112,3.4,D3)],'b':[(132,150,3.4,D3),(152,161,3.4,D3)]}[deel]); b.draaistellen()
    # dak: koelkasten, kabelgoot langs de randen; daarnaast opschriften, logo en klasse
    b.dakvlak(30 if kop else 3,248 if kop else 241,12.6,13.8,(100,100,100)); b.buis(34 if kop else 4,246 if kop else 240,9.6,GR3)
    for a,e,w_,z in {'ax':((38,47,8.6,50),(80,89,7.6,49.4),(130,146,6,48),(196,212,6,48)),'bx':((60,76,6,48),(147,156,7.6,49.4),(173,183,8.6,50),(210,226,6,48)),'pan':((70,90,7,48.4),(110,130,8,49),(150,170,7,48.4)),'b':((30,46,7,48.4),(96,120,8,49),(190,206,7,48.4))}[deel]: b.kist(a,e,w_,z,(116,116,116) if st!='o' else (84,84,84),2 if z>48.2 else 4)
    if st=='n' and kop: b.kist(24,35,9.6,51.6,(132,132,132),0)
    b.rok([(a-1,e+1) for a,e in dr],K if st!='n' else NB); (b.treden(33,43) if deel=='ax' else None)
    b.bordjes({'ax':(99,199),'pan':(46.6,130.6,197.6),'b':(46.6,113.6,197.6),'bx':(70.6,137.6,204.6)}[deel],26.2,WIT if st=='r' else NG if st=='n' else D1); b.opschrift(*((148,174) if kop else (130,156)),9.2 if st!='r' else 9.6,LGR if st!='o' else D2)
    if st!='o': (b.logo(241,21.6,WIT if st=='r' else NG) if deel=='ax' else b.logo(31.6,21.6,WIT if st=='r' else NG) if deel=='bx' and st=='r' else None)
    else: b.logo(54 if deel=='bx' else 241 if deel=='ax' else 88 if deel=='pan' else 156,12.4,GB)
    if kop:
        F,H=v.YF,v.ZF/b.sz
        # cabineruiten opzij
        v.zij((v.X<b.x(13)-(v.Z/b.sz-21)*.45)&(v.X>b.x(19))&(v.Z>21*b.sz)&(v.Z<31.4*b.sz),KZ,maxy=21); v.zij((v.X<b.x(14)-(v.Z/b.sz-21)*.45)&(v.X>b.x(18.2))&(v.Z>22*b.sz)&(v.Z<30.4*b.sz),GL,maxy=21); b.ramen([(20,25)],21.4,31.4,KZ)
        if st=='n': b.band(21,32,K,12,26); b.ramen([(17.4,26)],21.4,31.6,D3); b.lamel(27.2,31.4,21.8,28.4,GR2,D2); b.getal(16.6,15.4,'843',NG)
        m.c[m.o&(X>b.x(30))&(Z>36.6*b.sz)]=DK if st!='r' else BX
        if st=='o': b.voor((H>12)&(H<23.4),OR,d=5); v.zij((v.X>b.x(24))&(v.Z>12*b.sz)&(v.Z<(19+np.clip((v.X-b.x(20))/14,0,1)*4)*b.sz),OR,maxy=21)
        elif st=='r': b.voor((H>15.4)&(H<19),GB,d=4); b.voor((H>11.6)&(H<13.8),GB,d=4); v.zij((v.X>b.x(31))&(v.Z>16*b.sz)&(v.Z<19*b.sz),GB,maxy=21); b.voor((H>35)&(H<36.2),GB,d=2)
        else: b.voor((H>11.6)&(H<23.4)&(F<18.4),GB,d=3); b.voor(H<11,NB,d=4,vanaf=16)
        b.voor((H>24.6)&(H<35)&(F<18.4),D4); b.voor((H>25.6)&(H<34)&(F>1.8)&(F<17.4),GL); b.voor((H>24.6)&(H<35)&(F<1.2),K)
        if st=='n': [lamp(b,y,15.8,kl,5,2.2) for y,kl in ((7.6,LAMP),(12,(196,0,0)))]
        else: d=(np.abs(F-11.4)/3.4)**2+((H-(15.6 if st=='r' else 16.4))*b.sz/2.2)**2; b.voor(d<1.5,D4); b.voor((d<.9)&(F<12.4),LAMP); b.voor((d<.9)&(F>=12.4),(196,0,0) if st=='o' else GR1)
        q=(Y<16)&(np.abs(X-(L-10)-(Z-3)*.5)<1.4)&(Z>2.4)&(Z<9.6); m.o[q]=1; m.c[q]=GR3 if st!='o' else D2; buffers(m,kl=D3,z=10.4); b.voor((F<6)&(H>7)&(H<11.4),D4,d=3); koppeling(b,10.5)
    if kop and st!='o': b.voorgetal(15 if st=='r' else 17,'824' if st=='r' else '843',D4 if st=='r' else (80,80,80))
    if deel=='pan': eenarm(m,round(b.x(52)),46.4,True,rug=True); (eenarm(m,round(b.x(210)),46.4,False) if st!='n' else None)
    return b.klaar()

# ---------------------------------------------------------------- MW41
def mw41(deel,laad=False):
    """Dieselmotorwagen reeks 41 (2001), twee gelijke bakken van 24,80 m; ab heeft de eerste klas"""
    BD=(100,100,100); prof=[(0,5),(9,3),(13,2),(27,2),(31,3),(34,4),(36,5),(38,6),(39,7),(40,8),(41,14)]
    b=Bak(248,True,NW,(148,148,148),32.4,40.4,(40,209.5),top=47.5,f0=2,N=12,prof=prof,hoek=lambda Y,h:(Y/20.2)**4*4.6,knik=31,smal=7)
    m,v,X,Y,Z=b.m,b.v,b.X,b.Y,b.Z; L=b.L; F,H=v.YF,v.ZF/b.sz
    b.band(4,9.6,GR3); b.band(9.6,12.2,NB); b.band(32.4,33.2,D1,d=1)
    b.band(21,30,BD,34.6,216); b.ramen([(35,42)]+[(a-1,a+14) for a in (47,66,85,104,123,142,164,183,202)],21,30,D2); b.ramen([(7.6,14.4)],22.6,30.4,GR2)
    b.deur(15,25,6.4,32,NR,NRD,1,(14,30),D3,laad); b.deur(225,243,6.4,32,NR,NRD,2,(14,30),D3,laad)
    if deel=='ab': b.band(31,32,GB,26,63,d=1)
    sk=(X>b.c[1]+21)&(X<b.c[0]-21)&(Y<19.2-np.clip(9-Z,0,9)*.5)&(Z>3.6)&(Z<11)&~m.o; m.o[sk]=1; m.c[sk]=GR3; m.c[sk&((X.astype(int)%22)==0)]=D2; m.c[sk&(Z<5.4)]=D1
    b.draaistellen()
    b.ribbels(16,246,18.4,(168,168,168),(132,132,132)); b.dakvlak(15,16,-1,20,D1)
    for a,e in ((17,23.4),(25,31),(66,78),(150,162)): b.lamel(a,e,33.6,37.4,(116,116,116),D2)
    b.kist(70,118,10.6,49.4,(116,116,116),3); b.kist(128,186,9.6,49,(132,132,132),5); b.paddestoel(122,D3,2.4,4); b.paddestoel(44,D2,1.2,3); b.paddestoel(60,D2,1.2,3)
    b.lamel(69,79,12.8,18.4,GR2,D1); b.logo(107,13.2,NG); b.opschrift(106,132,10.4,LGR); b.opschrift(150,166,10.4,LGR,5); b.getal(180.4,23,'2',WIT); b.getal(44.4,23,'1' if deel=='ab' else '2',WIT)
    for a,e in ((72,84),(96,112),(140,156)): b.lamel(a,e,4.6,8.8,GR2,D2)      # luiken in de schort
    # geel masker om de voorruit, zwart vak met de bestemming, grijze bumper
    v.zij((v.X>np.interp(v.Z/b.sz,[11,20,28,33,36,41],[b.x(q) for q in (4.6,5,6.2,9.4,12,14)]))&(v.Z>11*b.sz),GB,maxy=21); m.c[m.o&(X>b.x(13.4))&(Z>34.6*b.sz)]=GB
    b.voor((H>10.4)&(H<40.8),GB,d=4); b.voor((H>21.6)&(H<39.8)&(F<15.8),D4,d=3); b.voor((H>22.6)&(H<35.8)&(F<14.8),GL,d=3); b.voor((H>27)&(H<33)&(F>4)&(F<10),(64,64,100),d=1); b.voor((H>37)&(H<38.8)&(F<8),(132,132,132),d=1)
    for y,kl in ((14.6,(196,0,0)),(17.8,LAMP)): lamp(b,y,13,kl,3.6,1.7)
    b.voorgetal(15.4,'4157',(80,80,80),dy=-4); b.voor((np.abs(H-23-np.abs(F-4)*1.1)<.6)&(F<9),D4,d=1)      # nummer en ruitenwissers
    b.voor(H<10.4,GR2,d=4,vanaf=16); b.voor((H>9)&(H<11)&(F>15),NB,d=3); q=(Y<18)&(X>L-16)&(X<L-1.5-(Y/20.2)**4*4.6)&(Z>3.4)&(Z<8.4)&((Y>8)|(Z<5.6))&~m.o; m.o[q]=1; m.c[q]=GR2; b.voor((F<7.6)&(H>5)&(H<13),D4,d=4); koppeling(b,10)
    return b.klaar()

# ---------------------------------------------------------------- AM54 en AM56
def am54(deel,laad=False):
    """AM54 (1954, groen) en AM56 (1956, ongeverfd roestvrij staal met ribbels). pan: motorrijtuig met twee stroomafnemers en eerste klas; b: motorrijtuig met bagageruimte; stijl g = groen, s = staal.
    Ramen, deuren en neus opgemeten van het zijaanzicht, voorkant naar foto's van 069, 111, 128, 130 en 150 op mmfl58.be"""
    deel,st=deel.split('_'); rv=st=='s'; K,DK,KD,KZ=((184,184,184),(132,132,132),(132,132,132),GR3) if rv else (GN,(84,84,84),GND,GR2); nr='150' if rv else '069'
    prof=[(0,5),(8,3.6),(12,3),(33.6,3),(35,4.6),(36,6.4),(37,9.4),(38,20)]
    b=Bak(224,True,K,DK,32.3,38,(39.5,189),top=46.6,f0=3,N=0,prof=prof,hoek=lambda Y,h:(np.clip(Y-7,0,14)/13.2)**2.3*6.5,knik=31,smal=8,bol=5.5)
    m,v,X,Y,Z=b.m,b.v,b.X,b.Y,b.Z; L=b.L; F,H=v.YF,v.ZF/b.sz; h_=v.Z/b.sz
    if rv: v.zij((h_>9)&(h_<19.4)&((v.Z.astype(int)%2)==0),GR2,d=1,maxy=21); v.zij((h_>30.4)&(h_<32.2)&((v.Z.astype(int)%2)==0),GR2,d=1,maxy=21)
    else: b.band(11,12,KD,d=1)
    if deel=='pan': w=[(22,36),(59,73),(77,91),(95,109),(112.6,125),(127.6,140),(142.6,155),(157.6,170),(190.6,203),(205.6,218)]; dr=((38,57),(171,190)); geel=(12,108)
    else: w=[(40.5,54),(67.5,80),(82.5,95),(97.5,110),(112.5,125),(127.5,140),(142.5,155),(157.5,170),(190.5,203),(205.5,218)]; dr=((171,189),); geel=(12,19)
    b.ramen(w,20,30,KZ,balk=3); b.ramen([(12.6,18.4)],20.4,29.4,KZ)
    for a,e in dr: b.deur(a,e,8,31.2,K if not rv else (168,168,168),KD if not rv else GR3,4,(21.4,29.8),laad=laad)
    if deel=='b': b.deur(54.6,65.4,8,31.2,K if not rv else (168,168,168),KD if not rv else GR3,2,(21.4,29.8),laad=laad); b.deur(23,36,11,31.2,K if not rv else (168,168,168),KD if not rv else GR3,4,(21.4,29.8))
    b.band(31.4,32.4,GB if not rv else (252,188,0),*geel,d=1)
    b.onder([(66,94,6,D3),(101,112,4.6,D2),(114,142,5,D3),(151,158,4.6,D2)] if deel=='pan' else [(58,96,6,D3),(98,112,5,D2),(114,125,4.6,D2),(137,145,4.6,D2)]); b.draaistellen()
    # ronde hoekruiten, overgangsdeur, lampen
    v.zij((v.X>b.x(8.2))&(h_>19.6)&(h_<30.6),KZ,maxy=21); v.zij((v.X>b.x(7.2))&(h_>20.6)&(h_<29.6),(100,100,136),maxy=21)
    b.voor((F>6.2)&(H>19.6)&(H<30.8),KZ); b.voor((F>7.2)&(H>20.6)&(H<29.8),(80,80,116)); b.voor((F>8)&(F<12)&(H>24)&(H<29),(100,100,136),d=1)
    b.voor((F<5.4)&(H>11)&(H<32),KD); b.voor((F<4.4)&(H>11.8)&(H<31.2),K); b.voor((F<2.8)&(H>20)&(H<30.4),D3); b.voor((F<1.9)&(H>21)&(H<29.6),GL)
    b.voor((H>31.6)&(H<32.8),GB if not rv else GR2)
    if rv:
        for h in (11.4,13.4,19): b.voor((np.abs(H-h)<.5)&(F>6.6),GR2,d=2)
        for h,kl in ((17,LAMP),(13,(196,0,0))): lamp(b,13.2,h,kl,5,2.2,GR3)
    else:
        for h in (14.6,16.6,18.6): b.voor((np.abs(H-h)<.5)&(F>11),GB,d=2); v.zij((v.X>b.x(13.4-(18.6-h)*.9))&(np.abs(h_-h)<.5),GB,d=1,maxy=21)
        lamp(b,12.6,16.6,GR1,7.6,3.4,GB); lamp(b,12.6,16.6,LAMP,3.4,2,LAMP)
    b.voorgetal(12.6,nr,LGR if not rv else D4); buffers(m,kl=D3,z=11.4); b.voor((F<5.6)&(H>7)&(H<11.4),D3,d=3); koppeling(b,10)
    # dak: luchthappers, twee ruitvormige stroomafnemers op een bok, kabel
    dk=(68,68,68) if not rv else (116,116,116); b.buis(62,222,11.4,D1 if not rv else GR2)
    ventil(m,[round(b.x(q)) for q in ((12,66,82,98,114,130,146,162,206) if deel=='pan' else (70,86,102,118,134,150,166,182,198,214))],GR3 if not rv else GR1)
    if rv: b.dakvlak(6,222,-1,19,(116,116,116),om=4,van=1)
    if deel=='pan': b.kist(20,60,7.4,47.4,dk,0); panto(m,round(b.x(50)),h=4); panto(m,round(b.x(199)))
    else:
        for a,e in ((14,24),(30,40)): b.kist(a,e,7.4,48.6,dk)
    kr=K if not rv else GR3; b.rok([(a-1,e+1) for a,e in dr]+([(53.4,66.6)] if deel=='b' else []),kr); (b.treden(24,35) if deel=='b' else None)
    T_=(168,184,172) if not rv else D1; b.bordjes((74.8,) if deel=='pan' else (),25.6,T_); b.bordjes((156.4,204.4) if deel=='pan' else (81.2,141.2,204.2),25.6,T_); b.opschrift(88,108,9.8,T_); b.getal(30 if deel=='pan' else 46,12.6,nr,T_)
    return b.klaar()

# ---------------------------------------------------------------- motorwagen reeks 43
def mw43(st,laad=False):
    """Dieselmotorwagen type 603, later reeks 43 (1955), met aan beide kanten een cabine. st g = egaal groen zoals afgeleverd, r = rood en geel. Plaats van ramen en deuren teruggerekend uit een foto van 4307 (gelijke raamsteek), voorkant naar foto's van 4333 en 554.14"""
    rd=st=='r'; K,KB,DK=((196,0,0),(252,196,0),(168,168,168)) if rd else (GN,GN,(84,84,84)); KD=(160,0,0) if rd else GND
    b=Bak(225,True,K,DK,32.6,38.5,(33,188),top=46.8,f0=0,N=12,prof=[(0,1),(8,0),(32,0),(33,.8),(34.6,3.4),(36,7),(37.4,12),(38.5,24)],hoek=lambda Y,h:(np.clip(Y-12,0,9)/8.2)**2.4*3.2,knik=31,smal=8,bol=5.5)
    m,v,X,Y,Z=b.m,b.v,b.X,b.Y,b.Z; L=b.L; F,H=v.YF,v.ZF/b.sz; h_=v.Z/b.sz
    if rd: b.band(20,32.8,KB); b.voor((H>20)&(H<32.8),KB)
    else: b.band(31.6,32.7,GB,d=1); b.voor((H>27)&(H<31.7),K); b.voor((H>31.6)&(H<32.7),GB); b.band(19.6,20.4,KD,d=1)
    b.ramen([(14.5,24),(28,37.5),(42,51.5),(75.5,84.5),(90,99),(104.7,113.7),(119.3,128.3),(134,143),(171,180),(187,196.5)],20.6,30,GR2 if not rd else D3,balk=4); b.ramen([(3.4,8.6),(216,221.4)],20.6,30,GR2 if not rd else D3)
    for a,e in ((57.5,67),(152,163)):
        b.deur(a,e,6,32,K,KD,2,(21,30.4),D3,laad)
        if rd:      # de deuren volgen de kleuren van de kast
            p,q=[round(t) for t in b.iv(a,e)]; k=(v.X>p+1)&(v.X<q-1)&(h_>20)&(h_<31.2); ruit=(h_>21)&(h_<30.4)&((np.abs(v.X-(p+(q-p)*.3))<1.1)|(np.abs(v.X-(p+(q-p)*.72))<1.1)); (v.zij(k&~ruit,(252,172,0),d=1,maxy=21) if not laad else None)
    b.rok([(56,68.5),(150.5,164.5)],K,z=6); b.treden(58,66.5); b.treden(152.5,162.5)
    b.onder([(74,98,3.6,D3),(102,124,4.4,D2),(130,148,3.6,D3)]); b.draaistellen()
    # voorkant: twee grote ruiten, twee lampen in een gele ring met vleugels
    b.voor((F>1.6)&(F<17.4)&(H>20.4)&(H<30.4),D3); b.voor((F>2.6)&(F<16.4)&(H>21.2)&(H<29.6),GL); b.voor((F>5)&(F<10)&(H>24)&(H<28),(64,64,100),d=1)
    for h in (14.4,16.2,18): b.voor((np.abs(H-h)<.5)&(F>15),GB,d=2); v.zij((v.X>b.x(11.6-(18-h)*.9))&(np.abs(h_-h)<.5),GB,d=1,maxy=21)
    if rd:
        o=lambda r:(np.clip(np.abs(F-12)-2.2,0,30)/r)**2+((H-16.8)*b.sz/r)**2; b.voor(o(3.7)<1,GB); b.voor(o(2.7)<1,K); lamp(b,9.9,16.8,LAMP,3.6,2.2); lamp(b,14.2,16.8,(160,0,0),3.6,1.8); b.voor((F<1.8)&(H>16.6)&(H<19),(160,0,0),d=3)
        b.voorgetal(11.2,'4307',WIT); b.getal(21,14.6,'4307',WIT)
    else: lamp(b,12,16.8,GR1,8,3.6,GB); lamp(b,12,16.8,LAMP,3.6,2,LAMP); b.voorgetal(11.2,'60307',(244,220,176)); b.getal(33,14.6,'60307',(244,220,176))
    buffers(m,kl=D3,z=10.6); b.voor((F<5)&(H>6.6)&(H<10.4),D3,d=3); koppeling(b,9.6)
    # dak: ronde luchthappers, radiateur, uitlaat
    b.dakvlak(4,221,13.4,14.4,(132,132,132) if rd else D1); kv=GR1 if rd else GR3
    for q,y in ((17,0),(40,3),(70,0),(92,-4),(118,4),(146,0),(176,-4),(203,0)): b.paddestoel(q,kv,2.6,2.2,y)
    b.kist(100,112,6.4,48.6,GR3 if rd else D1); b.paddestoel(128,D3,1.6,4,-6)
    b.bordjes((72,149),26,D4 if rd else (168,184,172)); b.opschrift(84,104,10.4,LGR if rd else (168,184,172)); (b.logo(70,12.6,GB,klein=True) if rd else None)
    return b.dubbel(15)

# ---------------------------------------------------------------- M7
TWEE=('..####..','.##..##.','##....##','......##','......##','.....##.','....##..','...##...','..##....','.##.....','##......','########')
EEN=('..##','.###','##.#','...#','...#','...#','...#','...#','...#','...#','...#','...#')
def m7(deel,laad=False):
    """M7-dubbeldekker (2020, motorwagens sinds augustus 2021). pan: Bmx, motorwagen met cabine en twee stroomafnemers; b: tweede klas; ab: eerste klas boven; bdx: stuurstandrijtuig met plaats voor fietsen en rolstoelen.
    Verdeling opgemeten van de zijaanzichten van MLG (ab, b, bdx) en van het zijaanzicht van de Bmx op mmfl58.be; neus naar de maattekening van het stuurstandrijtuig en foto's van 76005, 76067 en 75007; dak naar foto's van bovenaf opzij"""
    kop=deel in('pan','bdx'); W=dict(pan=242,bdx=269,b=268,ab=267)[deel]; RG=(148,148,148); RL=(176,176,176); RD=(116,116,116); ZW=(40,40,40)
    prof=[(3,3.4),(6,1.8),(9,.4),(17,0),(20,1),(23,2),(26,3.2),(28,4.2),(30,5.2),(32,6.2),(34,7.4),(36,9),(38,10.4),(40,12.2),(42,14.4),(44,17.2),(45.4,20.4),(46.4,26)]
    b=Bak(W,kop,NW,RL,42,46.5,(37.5,206) if deel=='pan' else (34.5,233.5) if kop else (34,234),top=58,f0=0,N=26,prof=prof,hoek=lambda Y,h:(Y/20.2)**3.2*6.4,knik=29,smal=8.6,bol=4,hb=8.2,L=230 if deel=='pan' else 246,vloer=(56,186,3.2) if deel=='pan' else (55,214,3.2) if kop else (53,215,3.2))
    m,v,X,Y,Z=b.m,b.v,b.X,b.Y,b.Z; L=b.L; F,H=v.YF,v.ZF/b.sz; h_=v.Z/b.sz; fl=(57,185) if deel=='pan' else (56,213) if kop else (54,214)
    b.band(3,5.2,ZW,*fl); b.band(5.2,7.2,NB,*fl); b.band(7.2,8.4,NW,*fl); b.opschrift(fl[0]+60,fl[0]+96,6,LGR)
    b.ribbels(28 if kop else 3,W-3,18,RL,RG)
    eind=((60,96),) if deel=='pan' else ((26,54),(214,267)) if kop else ((1,52),(215,266))      # grijze kappen over de installaties aan de bakeinden
    for a,e in eind: b.band(37.4,46,RG,a,e,d=3); b.dakvlak(a,e,-1,19,RG); b.dakvlak(a,e,-1,19,RD,om=3,van=1); b.band(37.4,38.2,RD,a,e,d=1)
    for a,e in dict(pan=((64,76),(80,92)),bdx=((32,44),(222,234),(240,250)),b=((6,18),(28,40),(222,234),(244,256)),ab=((6,18),(28,40),(222,234),(244,256)))[deel]: b.lamel(a,e,39.4,44,(132,132,132),D2); b.dakvlak(a,e,-1,7,D1); b.dakvlak(a,e,-1,7,D3,om=2)
    def boven(l): b.ramen(l,31.6,40.8,GR2)
    def onder_(l,a,e): b.band(12.2,20.8,GR2,a,e); b.ramen(l,12.2,20.8,GR3,balk=0); b.ramen(l[::3],12.2,20.8,GR3,balk=4)
    if deel=='pan':
        boven([(107.6,122.4),(125,139.8),(142.4,157.2)]); onder_([(99.5,114),(117,131),(134.6,148.6),(151,157.4)],98.6,158)
        dr=((69.4,80.6),(167,178.2)); n=1; cij=((89.6,'2'),(188,'2')); lg=125
        b.ramen([(22.6,28.6)],25.4,31,GR3); v.vlak(b.x(25.6),b.x(25.6)+1,26.4*b.sz,30*b.sz,GR2,d=1)
        for a,e,h1,h2 in ((34,46,14,31),(47,55,14,31),(196,207,13,30),(209,222,13,30),(84,92,9,16)): b.band(h1,h2,LGR,a,e,d=1); b.band(h1+.9,h2-.9,NW,a+.9,e-.9,d=1); b.lamel(a+2.4,e-2.4,h1+2,h1+5.4,GR1,GR3)      # deuren van de technische ruimte
    elif deel=='bdx':
        boven([(69.6,76)]+[(80+17*i,93+17*i) for i in range(7)]+[(199,205)]); onder_([(97.6,110),(114.6,127),(131.6,144),(148.6,161)],97.4,161); b.ramen([(199,205)],12.2,20.4,GR2)
        dr=((70,83),(224,249)); cij=((61,'2'),(215,'2')); lg=137; b.ramen([(22,33),(40,46)],25.2,31.6,GR2)
        b.beeld(FIETS7,186,13.4,GR2); b.beeld(ROLST,171,13.4,GR2)
    else:
        ab=deel=='ab'
        if ab: boven([(59,65)]+[(69+19*i,84+19*i) for i in range(7)]); onder_([(69+19*i,84+19*i) for i in range(7)]+[(202.4,208)],69,208); b.band(30,31,GB,59,199,d=1); cij=((61.6,'2'),(212.4,'2'))
        else: boven([(59,65)]+[(68+17*i,81+17*i) for i in range(8)]); onder_([(69+17*i,82+17*i) for i in range(8)]+[(205.4,211)],69,211); cij=((61.6,'2'),(213.6,'2'))
        dr=((22,47),(221,246)) if not ab else ((22,47),(220,245)); lg=134; b.ramen([(248,260)],20.6,28.6,GR2,balk=4); b.opschrift(249,258,14,GR2)
    for i,(a,e) in enumerate(dr):
        laag=kop and (i==0 or deel=='pan'); b.deur(a,e,5.4 if laag else 8,29.4 if laag else 32.8,NR,NRD,1 if laag else 2,(12.4,27) if laag else (15.6,30.6),(112,16,32),laad)
        b.band(33.6 if not laag else 30.4,34.4 if not laag else 31,GR1,a-9,e+9,d=1)
    for p,c in cij: b.beeld(TWEE if c=='2' else EEN,p,18.4,GR2)
    (b.beeld(EEN,57,30.6,GR2),b.beeld(EEN,204.6,30.6,GR2)) if deel=='ab' else None
    b.logo(lg,22.6,NG); b.getal(12 if not kop else 24,9.4,dict(pan='76067',bdx='75007',b='004',ab='010')[deel],NG); b.draaistellen()
    if deel=='pan':      # laag dak met de stroomafnemers, en een laag stuk achter de cabine
        b.verlaag(162,246,37.6,(132,132,132),schuin=(.5,0)); b.verlaag(33,59,38.4,(132,132,132),schuin=(0,0))
        b.kist(36,56,12,54,(68,72,76),3,z1=44); b.kist(38,46,8,56.4,(100,100,100),0,z1=44); b.kist(224,238,12,52.4,(68,72,76),3,z1=44)
        eenarm(m,round(b.x(215)),46.6,True,rug=True); eenarm(m,round(b.x(190))+1,46.6,False); b.buis(163,222,12.6,GR2)
    else:
        for q in (120,150): b.paddestoel(q,GR2,1.4,2)
    if kop:
        P=lambda h:np.interp(h,[q[0] for q in prof],[q[1] for q in prof]); vp=b.vp; VL=34
        # geel masker dat om de hoek loopt, donkere ruit met het grijze kapje erboven, grijze onderkant
        v.zij((vp<P(h_)+15.5-np.clip(h_-32,0,20)*.3)&(h_>14-np.clip(vp-6,0,20)*.2)&(h_<42),GB,maxy=21); v.zij((vp<27.6)&(h_>37)&(h_<41.6),GB,maxy=21); b.lamel(18.6,25,38,41,(212,156,32),D2)
        b.voor((H>13)&(H<42),GB,d=4); t=m.o&(X>b.x(30))&(Z>41.6*b.sz); m.c[t]=(88,88,92); t&=(X<b.x(26))&(Y<16); m.c[t]=RD
        r=lambda o:(H>21.4+o+np.clip(F-6,0,20)*.42)&(H<46)&(F<15.8-np.clip(H-34,0,20)*.42-o); b.voor(r(0),D4,d=3); b.voor(r(1.6)&(H<36.4),GL,d=3); b.voor(r(3.4)&(H<33)&(F>2)&(F<9),(80,80,116),d=1)
        b.voor((H>36.8)&(H<38.4)&(F<7.4),(252,136,0),d=2); d=F**2+((H-42)*b.sz)**2; b.voor(d<9,GR3,d=2); b.voor(d<3.4,LAMP,d=2); b.voor((np.abs(H-24.6-F*.7)<.5)&(F<9),D4,d=1)
        b.voor((H>11.6)&(H<20.4)&(F>12.6),GR1,d=4); v.zij((vp<P(h_)+10.4)&(h_>11.6)&(h_<18.6),GR1,maxy=21)
        lamp(b,15.4,17.8,LAMP,5.4,2.6); lamp(b,15.8,14,(196,0,0),3,1.4)
        t=m.o&(vp_(b)<P(Z/b.sz)+13)&(Z<12.4*b.sz); m.c[t]=GR3; b.voor((H<12.6)&(F<9.4),D4,d=4)
        for h in (8.6,10.4): b.voor((np.abs(H-h)<.6)&(F>10)&(F<16.6),GR1,d=3); b.voor((np.abs(H-h-.9)<.4)&(F>10)&(F<16.6),D3,d=3)
        b.voor((H>11.4)&(H<12.6)&(F>9.6)&(F<17),GB,d=2); b.voor((H<5)&(F<18),GR2,d=3); koppeling(b,11,GR3)
        d=F**2+((H-16.4)*b.sz)**2; b.voor((d<9)&(d>4),NG,d=1); b.voor(d<1.6,NG,d=1)
    return b.klaar()
def vp_(b): return (b.L-1.5-b.X)/b.sz+b.f0
FIETS7=('...##....##','....#...#..','..#######..','...#..#.#..','.##.#.#.##.','#..##.##..#','#..#...#..#','.##.....##.')
ROLST=('..##...','..##...','..#....','..####.','.#.#..#','#...#.#','#...#.#','.###..#')
