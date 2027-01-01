"""Zelf gemaakte Benelux-treinen in de modelruimte van GETS. Draaistellen en dakapparatuur komen uit GETS-modellen (GPL v2)."""
from verf import *; from hergebruik import D,houd,rek,diesel; import functools
@functools.lru_cache(None)
def bron(n): return load(f'{D}{n}.vox',L=1)
def grid(m): return np.meshgrid(np.arange(m.L)+.5,np.abs(np.arange(m.W)+.5-m.W/2),np.arange(m.H)+.5,indexing='ij')
def plak(m,n,x0,x1,z0,z1,xd,spiegel=False,ymax=21,kl=None,dz=0):
    s=bron(n); o=s.o[x0:x1,:,z0:z1].copy(); c=s.c[x0:x1,:,z0:z1].copy()
    if spiegel: o=o[::-1]; c=c[::-1]
    y=np.abs(np.arange(m.W)+.5-m.W/2)<ymax; o&=y[None,:,None]; a=max(0,-xd); b=min(x1-x0,m.L-xd)
    if kl: c=kl(c)
    r=(slice(xd+a,xd+b),slice(None),slice(z0+dz,z1+dz)); m.c[r]=np.where(o[a:b][...,None],c[a:b],m.c[r]); m.o[r]|=o[a:b]
def glad(t): return np.clip(t,0,1)
def eind_wand(m,v,kop,achter=True):
    X,Y,Z=grid(m)
    for a in ((True,) if kop else (True,False)):
        e=(X<3.4) if a else (X>m.L-3.4); m.c[e&m.o]=D3; m.c[e&(Y<6.5)&(Z>12)&(Z<36)&m.o]=GR2; r=e&m.o&((Y>16)|(Z>46)); m.o[r]=False
def lichten(v,z,y0,y1,kl=LAMP,h=2.4,**k): v.voor((v.ZF>z)&(v.ZF<z+h)&(v.YF>y0)&(v.YF<y1),kl,vanaf=v.m.L-40,**k)
def open_deur(v,a,b,z0,z1):
    v.band(a+3,b-3,z0+1,z1-1,(92,84,72),d=3); v.band(a+3,b-3,z0+1,z0+8,D2,d=3); v.band(a+3,b-3,z0,z0+1.2,(236,160,24),d=3); v.band(a+3,b-3,z1-3,z1-1,(236,228,196),d=3)

def pantograaf(m,xd,dak):
    """uitgeklapte stroomafnemer uit GETS (BR 460) op een laag dakdeel; de sleepplaat komt op draadhoogte, net als bij de andere treinen"""
    X,Y,Z=grid(m); x=X-xd
    q=(np.abs(x-11)<1.2)|(np.abs(x-23)<1.2); q&=(np.abs(Y-5.5)<1.2)&(Z>dak-.6)&(Z<dak+1.4); m.o[q]=1; m.c[q]=(140,60,40)
    q=(x>9.6)&(x<24.4)&(Z>dak+1)&(Z<dak+2.4)&((np.abs(Y-5.5)<1)|((Y<6)&((np.abs(x-11)<1)|(np.abs(x-23)<1)))); m.o[q]=1; m.c[q]=(88,96,112)
    oud_=m.o.copy(); plak(m,'BR_460_front_ODEG',10,34,52,67,xd+10,ymax=17); arm=m.o&~oud_&(Z>52)
    m.c[arm]=D3; m.c[arm&(Z>63)]=D4      # donker, anders valt hij weg tegen het grijze dak
    dik=(np.abs(Y-1)<1.6)&(Z>54)&(Z<64)&(np.abs(x-(11.5+np.clip(Z-55.5,0,9)*2))<1.7); m.o[dik]=1; m.c[dik]=D3

def staaf(m,x1,z1,x2,z2,y1,y2,r,kl=D3):
    """ronde staaf tussen twee punten, aan beide kanten van het midden (armen van een stroomafnemer)"""
    X,Y,Z=grid(m); t=np.clip(((X-x1)*(x2-x1)+(Z-z1)*(z2-z1))/((x2-x1)**2+(z2-z1)**2),0,1)
    q=(X-x1-t*(x2-x1))**2+(Z-z1-t*(z2-z1))**2+(Y-y1-t*(y2-y1))**2<r*r; m.o[q]=1; m.c[q]=kl
def pijlen(v,x0,x1,z0,z1,kl=WIT):
    """groot NS-logo (twee in elkaar grijpende pijlen) als vlak, nagetekend van de zijfoto van 9528; x0 = (links,rechts) op kant 0, x1 op kant 1, telkens gezien door wie ernaar kijkt"""
    from PIL import Image,ImageDraw
    buiten=[(185,338),(440,150),(661,150),(820,298),(1035,298),(885,150),(1000,150),(1187,338),(995,530),(745,530),(600,400),(550,378),(340,378),(487,530),(378,530)]; gat=[(410,225),(625,225),(800,378),(1035,378),(960,453),(765,453),(570,298),(340,298)]; M=[]; q=8
    for a,b in (x0,x1):
        im=Image.new('L',(v.m.L*q,v.m.H*q)); d=ImageDraw.Draw(im); p=lambda P:[((a+(x-185)/1002*(b-a))*q,(z1-(y-150)/380*(z1-z0))*q) for x,y in P]; d.polygon(p(buiten),fill=255); d.polygon(p(gat),fill=0)
        M.append(np.array(im.resize((v.m.L,v.m.H),Image.BOX)).T>118)
    v.zij(tuple(M),kl,d=1,maxy=21)
def virm(deel,laad=False,panto=False,stijl=1):
    """NS DD-IRM/VIRM. Deuren, ramen, dak, neus en doorsnede opgemeten van het algemeen plan DD-IRM van NS (railwiki.nl; kopbak 27,28 m, tussenbak 26,5 m, hoogte 4,67 m, breedte 3,02 m), kleuren naar foto's van 9557, 9582 en 8731.
    kop met panto: zoals geleverd in 1994, met de stroomafnemer bij de bakovergang; kop zonder: na de verlenging, met een dichte kast op die plek. mid met panto: ABv6, twee stroomafnemers.
    Kant 1 is de zijde van mBvk1 in de tekening, kant 0 die van mBvk2.
    stijl 2: de gemoderniseerde VIRMm in de 'Flow'-kleuren (2021), opgemeten van een zuivere zijfoto van 9528 bij Hedel, kop naar foto's van 9516 en 8736."""
    flow=stijl==2
    kop=deel=='kop'; m=Model(); X,Y,Z=grid(m); L=m.L; v=V(m,3)
    B=(0,52,160); DB=(0,24,108); DG=(204,156,0); DAKG=(100,100,100); KAP=(52,60,72); PLINT=(80,80,80); LICHT=(132,132,132); KZ=(64,64,64) if stijl==1 else D4
    hw=np.interp(Z,[3,8,12,34,41,45,50,54,57,58.4],[19,20.3,20.6,20.5,19.8,18.6,15.4,11.6,8.6,6])
    fr=np.interp(Z,[3,8,13.3,21,25.5,34,43.2,49.8,53.6,55.4,58],[224.5,225.2,226,227,226.8,223.6,219.6,216,214,212,196])-(Y/20.6)**2.8*11 if kop else np.full_like(X,L)
    z0=np.interp(X,[50.5,56.3,181.6,193,215,222,227],[10.4,3.3,3.3,10.4,10.4,5,3.3]) if kop else np.interp(X,[44.4,49.6,181.2,186.4],[10.4,3.3,3.3,10.4])
    body=(Y<hw)&(Z<58)&(Z>z0)&(X<fr); m.o[body]=1; m.c[body]=GEEL
    def vlak(a,b,z1,z2,kl,kant=None,d=3,extra=True):
        k=(v.X>a)&(v.X<b)&(v.Z>z1)&(v.Z<z2)&extra; n=np.zeros_like(k); v.zij(k if kant is None else (k,n) if kant==0 else (n,k),kl,d=d,maxy=21)
    def raam(a,b,z1,z2,rand=KZ,kant=None,kl=None):
        a,b=round(a),round(b); h=(np.minimum(v.X-a,b-v.X)+np.minimum(v.Z-z1,z2-v.Z))>1.2; vlak(a,b,z1,z2,rand,kant,extra=h); vlak(a+1,b-1,z1+1,z2-1,v.ruis() if kl is None else kl,kant)
    def teken(rijen,xr,xl,z,kl,half):
        n=max(map(len,rijen))
        for soort,verf_ in (('#',kl),('o',half)):
            M=[np.zeros((L,m.H),bool) for _ in (0,1)]
            for r,s in enumerate(rijen):
                for k,ch in enumerate(s):
                    if ch==soort: zz=z+len(rijen)-1-r; M[0][xr+k,zz]=1; M[1][xl+n-1-k,zz]=1
            v.zij((M[0],M[1]),verf_,d=1)
    # dak: grijs boven het bovendek, met daaronder een gele strook; aan de bakeinden komt het grijs schuin omlaag tot het blauw
    x1,x2=(46,193) if kop else (36,194); rand=np.interp(v.X,[x1,x1+11,x2-11,x2],[49.4,53,53,49.4]) if not kop else np.interp(v.X,[x1,x1+11,x2-9,x2+2],[49.4,53,53,46])
    if flow:
        DAKG=B; DK=(0,36,132); rand=np.where((v.X<46) if kop else ((v.X>17)&(v.X<37))|((v.X>194)&(v.X<215)),48.6,53)
        # het blauw van het dak loopt voorin met een boog omlaag naar de voordeur en de neus
        if kop: rand=np.where(v.X>130,np.interp(v.X,[130,140,150.8,161.7,167.9,175.7,183.5,191.8,210,227],[53,52.9,52.4,50,46.9,41.6,35.6,33.6,31.6,30]),rand)
    v.zij((v.Z>rand),DAKG,d=4,maxy=21); m.c[body&(Z>53)]=DAKG; m.c[body&(Z>49.5)&(Y<hw-3.5)]=DAKG; m.c[body&(Z>43)&(Z<56)&(Y<hw-3.2)]=(80,80,80) if not flow else DAKG
    for y in (4.5,8.5): m.c[body&(Z>56)&(np.abs(Y-y)<.6)]=(88,88,88) if not flow else (0,24,108)
    vlak(0,L,3,6.8,PLINT if not flow else D3,extra=(v.X>44)&(v.X<192))      # donkere onderrand tussen de draaistellen
    # blauw: band langs het bovendek, los vlak bij de deuren, en voorin een schuine verbinding met de voordeur
    voorrand=(v.X<np.interp(v.Z,[24,37.5],[205.5,205.5])) if kop else True
    if flow:
        # onderaan een donkerblauwe strook, bij de kopbak begint die met een boog; grote witte pijlen, door de ramen onderbroken
        v.zij((v.Z>6.6)&(v.Z<(np.interp(v.X,[56,97,107,116,125],[11.7,11.7,11,9.2,6.6]) if kop else 11.5))&(v.X>(50 if kop else 44))&(v.X<(125 if kop else 187)),DK,d=3,maxy=21)
        if kop: vlak(191.3,206.6,11,40,DK,d=2)
        pijlen(v,(136.4,186.6) if kop else (90,142.8),(185.8,133.7) if kop else (139.8,87),14.8,45.6)
    elif kop:
        vlak(3,181,39.5,49.5,B,extra=v.X<np.interp(v.Z,[37.5,49.5],[193,180]))
        onder=np.interp(v.X,[172,190],[39.5,24.5]); boven=np.interp(v.X,[181,193],[49.5,37.5]); v.zij((v.X>171)&(v.X<206)&(v.Z>onder)&(v.Z<boven),B,d=3,maxy=21)
    else: vlak(3,L-3,39.5,49.5,B)
    if not flow: vlak(3,48 if kop else 38,24.5,36,B)
    if not flow and not kop: vlak(L-38,L-3,24.5,36,B)
    def deur(a,b,w1,w2):
        if flow:
            geel=a>190 and kop; vlak(a,b,12,38.6,GEEL if geel else DK,d=2); c=(a+b)//2; vlak(c,c+1,12,38.6,(64,48,32) if geel else (16,16,64),d=1)
            for w in (w1,w2): raam(w,w+3,25,36,D4)
        else: vlak(a,b,13,39,DG,d=1,extra=((v.X<a+1)|(v.X>b-1)|(v.Z>38))&~((v.Z>24.5)&(v.Z<36))); vlak(a,b,24.5,36,DB,d=1,extra=(v.X<a+1)|(v.X>b-1)); c=(a+b)//2; vlak(c,c+1,13,39,(64,48,32),d=1); [raam(w,w+3,25,36,D3) for w in (w1,w2)]
        vlak(a-1,b+1,10.4,12,D4,d=2)
        if laad: open_deur(v,a-1,b+1,13,38)
    if kop:
        deur(193,205,195,201); deur(34,46,36,42)
        # bovenramen, per kant zoals op de tekening; het eerste raam bij de trap is donker
        for a,b in ((149,163),(133,147),(116.5,130.5),(100,114),(84,98),(67.5,81.5),(165.5,172.5)): raam(a,b,40,48.6,D4,1)
        raam(174.5,181,40,48.6,D3,1,D4)
        for a,b in ((67.8,81.8),(84,98),(100.5,114.5),(116.8,130.8),(133.2,147.2),(149.4,163.4),(165.4,172.4)): raam(a,b,40,48.6,D4,0)
        raam(58.9,65.4,40,48.6,D3,0,D4)
        # onderdek: blauw vlak met ramen, kastdeuren en een zwart schermpje
        if not flow: vlak(65,181,12,27,B,1); vlak(55,174,12,27,B,0)
        for a,b in ((149.4,156),(133,147),(116.5,130.5),(100,114),(84,98),(67.5,81.5)): raam(a,b,13.6,25.4,kant=1)
        for a,b in ((56.4,62),(84,98),(100.5,114.5),(116.8,130.8),(133.2,147.2),(149.4,163.4),(165.4,172.4)): raam(a,b,13.6,25.4,kant=0)
        vlak(157,163,19,26,D4,1); vlak(63,66,19,26,D4,0)
        for a,k in ((165,1),(172,1),(179,1),(67,0),(73,0),(80,0))[3*flow:]: vlak(a,a+1,13,26,DG if flow else DB,k,d=1)
        for a,k in ((166,1),(173,1),(157,1),(67,0),(74,0)): vlak(a,a+5,8,11,DG,k,d=1)
        raam(13,24,26,36.4); vlak(14,23,37,39.4,KZ,d=1)
        if not flow: teken(NSLOGO,84,134,30,B,(104,124,76))
        # cabinedeur met verdiepte handgrepen
        vlak(209,215,13,37.6,DG,d=1,extra=(v.X<210)|(v.X>214)|(v.Z>36.6)); raam(210,214,26,35.6,D3)
        vlak(207,208,14,30,(116,88,28),d=1)
    else:
        deur(24,36,26,32); deur(194,206,195,201)
        R=((54.8,68.8),(71.5,85.5),(88,102),(105.8,119.8),(124,138),(142.5,156.5),(160.8,174.8))
        for a,b in R: raam(a,b,40,48.6,D4)
        if not flow: vlak(52,177,12,27,B)
        for a,b in R[:6]+((160.8,167.8),): raam(a,b,13.6,25.4)
        raam(11.6,17.4,26,36); raam(212.6,218.4,26,36); 
        if not flow: vlak(64,98,28.4,29.4,DB,1,d=1); vlak(132,166,28.4,29.4,DB,0,d=1); teken(NSLOGO,89,130,30,B,(104,124,76))
    def rooster(a,b):      # drie donkere roosters en een licht paneel in de dakschouder
        for i in range(3): s=(b-a)/3; vlak(round(a+i*s),round(a+(i+1)*s)-1,50.2,55,D3,d=2)
    def licht(a,b): vlak(a,b,50.2,55,(132,132,132) if not flow else (68,76,92),d=2)
    rooster(27,45) if kop else (rooster(20,36),rooster(194,210)); licht(8,24) if kop else (licht(7,18),licht(212,223))
    if kop: rooster(194,206)
    # dak bij de bakovergang: kuil met stroomafnemer, of een dichte donkere kast
    def kuil(a,b,op):
        q=(X>a)&(X<b)&(Y<9); m.o[q&(Z>48)]=False; q2=q&(Z>46)&(Z<48)&m.o; m.c[q2]=(64,64,64); s=1 if a<100 else -1; n=(lambda x: x) if s>0 else (lambda x: L-x)
        for y in (3.6,): r=(X>min(n(13),n(38)))&(X<max(n(13),n(38)))&(np.abs(Y-y)<1)&(Z>47.6)&(Z<50); m.o[r]=1; m.c[r]=D3
        for x in (15,36): r=(np.abs(X-n(x))<1.2)&(np.abs(Y-6)<1.2)&(Z>47.6)&(Z<50.4); m.o[r]=1; m.c[r]=(116,68,40)
        if op:
            staaf(m,n(33),49.6,n(20),57,1,1,1.5); staaf(m,n(20),57,n(30),64,3.2,1.6,1.15)
            r=(np.abs(X-n(30))<1.6)&(Y<9.6)&(Z>64)&(Z<65.6)&(Z<66-np.clip(Y-7,0,9)*.7); m.o[r]=1; m.c[r]=D2; r=(np.abs(X-n(30))<3)&(np.abs(Y-5)<.8)&(Z>63.4)&(Z<65.2); m.o[r]=1; m.c[r]=D3
        else:
            r=(X>min(n(16),n(34)))&(X<max(n(16),n(34)))&(Y<1.6)&(Z>50)&(Z<53); m.o[r]=1; m.c[r]=D3; r=(np.abs(X-n(18))<1.6)&(Y<8.6)&(Z>52)&(Z<54); m.o[r]=1; m.c[r]=D2
    if panto: kuil(8,42,True)
    if panto and not kop: kuil(L-42,L-8,False)
    if kop and not panto: m.c[body&(X>8)&(X<42)&(Z>55)&(Y<10)]=D2; q=(np.abs(X-42.5)<.6)&(Z>56)&body; m.o[q]=False
    if kop:
        # donkere kap over de cabine, aan de voorkant in een U onder de ruit
        xb=np.interp(Z,[20.4,23,30,38,44,50,58],[226.4,223.8,219.4,215,211,207,206]); m.c[body&(X>xb)&(Z>20.4)]=KAP if not flow else GEEL
        if flow: m.c[body&(X>205)&(Z>np.interp(X,[205,215,227],[32,31,29.4])+np.clip(Y-12,0,None)*.3)]=B
        VX=L-46; F,H=v.YF,v.ZF; b_=np.interp(H,[29,41],[11.6,13.6])
        v.voor((H>28.6)&(H<41.6)&(F<b_),D4,vanaf=VX,d=3); v.voor((H>29.6)&(H<40.6)&(F<b_-1),(48,52,84),vanaf=VX,d=2); v.voor((H>38.4)&(H<40.6)&(F<b_-1),(88,96,112),vanaf=VX,d=2); v.voor((H>29.6)&(H<30.8)&(F>1.5)&(F<9),D4,vanaf=VX,d=2)
        lichten(v,25.4,0,1.6,kl=(252,252,128),h=2)
        v.voor((H>16.4)&(H<20)&(F>7)&(F<14.6),D2,vanaf=VX,d=2); lichten(v,17.2,11.2,14,h=2.2); lichten(v,17.2,7.6,10.2,(160,0,0),h=2.2)
        v.voor((H>6)&(H<15.4)&(F<8.6)&~((H<8)&(F>7.4)),D5,vanaf=VX,d=4); v.voor((H>8.4)&(H<12.6)&(F<3.4),GR3,vanaf=VX,d=2); q=(X>L-7)&(X<L-1)&(Y<2.2)&(Z>8.6)&(Z<12); m.o[q]=1; m.c[q]=GR3
        m.c[m.o&(X>214)&(Z<5.4)]=KAP
        if flow: v.voor((H>22)&(H<24)&(F<2.6),B,vanaf=VX,d=1)      # klein logo onder de lamp
        for s in (-6.5,6.5):      # twee kappen voor op het dak
            q=(X>207)&(X<212)&(np.abs(np.arange(m.W)+.5-m.W/2-s)[None,:,None]<1.8)&(Z>54)&(Z<56.8); m.o[q]=1; m.c[q]=D2
    eind_wand(m,v,kop); don=lambda c: np.where(c.min(-1,keepdims=True)>120,72,c)
    plak(m,'BR_4110_middle1',10,46,0,10,15 if kop else 12,kl=don); plak(m,'BR_4110_middle1',10,46,0,10,183 if kop else 182,spiegel=True,kl=don)
    return m.prep()

def icm(deel,laad=False,panto=False,nieuw=False):
    """Koploper, naar foto's op Wikimedia Commons (zijaanzicht van beide koppen: 'Cab End Changes'; 4075, 4084, 4013) en de gegevens en bakindeling op railwiki.nl.
    deel: kop, mid (AB), mb (2e klas) of a (1e klas). panto=True is de motorkopbak: twee stroomafnemers bij de bakovergang en daar een brede deur. nieuw=True is ICMm: dichte kop, rond blauw, koersbord, blauw logo.
    De cabinedeur zit alleen aan de rechterkant van de kop (kant 0), net als in het echt."""
    kop=deel=='kop'; m=Model(); X,Y,Z=grid(m); L=m.L; v=V(m,5); YS=np.broadcast_to((np.arange(m.W)+.5-m.W/2)[None,:,None],X.shape)
    B=(0,52,160); DB=(0,24,108); DG=(204,156,0); DAKK=(116,116,116); KAP=(100,100,100); STROOK=(80,80,80); ONDER=(48,48,48); SCH=(64,64,64); NAAD=(64,48,32) if nieuw else (48,48,48)
    hw=20.6-glad((Z-39)/9)**2*8; top=48-(Y/20.6)**2.6*5.5
    fr=np.interp(Z,[3.5,10,14,36,42,44,46.4,48.6,50.3],[225.4,226.6,227,227,226.6,226,223.8,220.4,214.6])-(Y/20.6)**3.4*10 if kop else np.full_like(X,L)
    z0=np.interp(X,[204,209,216.7,222.6,227],[9.6,8.4,5.7,4,4.2]) if kop else np.full_like(X,9.6)
    body=(Y<hw)&(Z<top)&(Z>z0)&(X<fr); m.o[body]=1; m.c[body]=GEEL
    m.c[body&((Z>43)|((Y<hw-3)&(Z>40)))]=DAKK; m.c[body&(Z<11.5)]=STROOK
    def vlak(a,b,z1,z2,kl,kant=None,d=2,extra=True):
        k=(v.X>a)&(v.X<b)&(v.Z>z1)&(v.Z<z2)&extra; n=np.zeros_like(k); v.zij(k if kant is None else (k,n) if kant==0 else (n,k),kl,d=d,maxy=21)
    def raam(a,b,z1,z2,rand,kant=None,balk=False):      # raam met ronde hoeken; balk = de stijl onder het klapraam
        h=(np.minimum(v.X-a,b-v.X)+np.minimum(v.Z-z1,z2-v.Z))>1.2; vlak(a,b,z1,z2,rand,kant,extra=h); vlak(a+1,b-1,z1+1,z2-1,v.ruis(),kant)
        if balk: vlak(a+1,b-1,z2-4,z2-3,rand,kant,d=1)
    def teken(rijen,xr,xl,z,kl,half):      # patroon op een eigen plek per kant, op beide kanten leesbaar (# = verf, o = halve tint)
        n=max(map(len,rijen))
        for soort,verf_ in (('#',kl),('o',half)):
            M=[np.zeros((L,m.H),bool) for _ in (0,1)]
            for r,s in enumerate(rijen):
                for k,ch in enumerate(s):
                    if ch==soort: zz=z+len(rijen)-1-r; M[0][xr+k,zz]=1; M[1][xl+n-1-k,zz]=1
            v.zij((M[0],M[1]),verf_,d=1)
    # blauwe band
    if not kop: vlak(3,L-3,23,41,B)
    elif nieuw: v.zij((v.X>3)&(v.Z>23)&(v.Z<41)&((v.X<209.5)|(((v.X-209.5)/8.4)**2+((v.Z-32)/9.1)**2<1)),B,maxy=21)
    else: v.zij((v.X>3)&(v.X<209)&(v.Z>23)&(v.Z<41)&~((v.X>208)&(v.Z<24)),B,maxy=21)
    def deur(a,b):      # zwenkdeur van twee vleugels in de kleur van de bak, met smalle hoge ruitjes
        vlak(a,b,11,41,DG,d=1,extra=(v.X<a+1)|(v.X>b-1)); vlak(a,b,23,41,DB,d=1,extra=(v.X<a+1)|(v.X>b-1)|(v.Z>40)); c=(a+b)//2
        vlak(c,c+1,11,41,NAAD,d=1); w=3; p,q=a+1+(c-a-1-w)//2,c+1+(b-c-2-w+1)//2
        for s in (p,q): raam(s,s+w,26,38,D3)
        vlak(a,b,9,11,D4,d=1)
        if laad: open_deur(v,a-1,b+1,10.5,40.4)
    KZ=(100,100,100) if nieuw else D4
    def ramen(x,stap,w,n): [raam(x+round(i*stap),x+round(i*stap)+w,25,38,KZ,balk=not nieuw) for i in range(n)]
    KAST=(132,132,132) if not nieuw else D4
    if kop:
        if panto: deur(14,27)
        else: deur(19,29); raam(9,15,27,37,KZ)
        deur(172,183); ramen(32,17.6,14,8); raam(185,190,27,38,KZ)
        teken(NSLOGO,(50 if panto else 34),150,13,B if nieuw else D5,(104,124,76) if nieuw else (116,88,28))
        # cabinedeur, alleen rechts: ruitje, grepen en treden
        vlak(195,202,12,41,DB,0,d=1,extra=(v.X<196)|(v.X>201)|(v.Z>40)); vlak(195,202,12,23,DG,0,d=1,extra=(v.X<196)|(v.X>201)); raam(197,200,27,38,D3,0)
        for a in (193,203): vlak(a,a+1,15,33,D3,0,d=1)
        if nieuw: vlak(204,211,35,40,D5,0); vlak(205,210,37,38,(252,108,0),0,d=1); vlak(196,207,35,40,D5,1); vlak(198,205,37,38,(252,108,0),1,d=1)
        else: vlak(204,208,37,40,GR1,0); vlak(203,207,36,40,GR1,1)
    else:
        deur(20,30); deur(200,210); raam(10,16,27,37,KZ); raam(214,220,27,37,KZ); ramen(34,16.4,13,10); teken(NSLOGO,36,182,13,B if nieuw else D5,(104,124,76) if nieuw else (116,88,28))
        # eerste klas: in de oude kleuren een donkere streep onder het blauw, over het hele eersteklasdeel
        if not nieuw and deel in ('mid','a'): vlak(116 if deel=='mid' else 34,197,20,21,DB,d=1); vlak(116 if deel=='mid' else 34,197,41,42,DB,d=1)
    # onder de vloer: kasten tussen de draaistellen, met tussenruimte
    for i,(a,b,h) in enumerate(((60,78,4),(80,98,3.4),(101,112,5),(114,134,3.6),(137,150,4.4),(152,166,3.8)) if kop and panto or deel=='mb' else ((66,84,4.2),(90,100,5),(108,128,3.8),(140,158,4.4))):
        q=(X>a)&(X<b)&(Y<17.4)&(Z>h)&(Z<9.8); m.o[q]=1; m.c[q]=ONDER if i%2 else (64,64,64); m.c[q&(Y>16.4)&((X<a+1)|(X>b-1)|(Z>8.6))]=D4
    don=lambda c: np.where(c.min(-1,keepdims=True)>120,72,c)
    plak(m,'BR_4110_middle1',10,46,0,9,17,kl=don); plak(m,'BR_4110_middle1',10,46,0,9,174 if kop else L-53,spiegel=True,kl=don)
    # dak: lage ventilatiekappen in het midden, roosters in de dakrand boven de deuren
    for a in range(62 if panto else 20,148 if kop else 212,21):
        q=(X>a)&(X<a+6)&(Y<4)&(Z>47)&(Z<49); m.o[q]=1; m.c[q]=(100,100,100)
    def rooster(a,b,kl=(88,88,88)): k=(v.X>a)&(v.X<b)&(v.Z>43)&(v.Z<46); v.zij(k,(64,64,64),d=2,maxy=21); v.zij(k&(v.X.astype(int)%2==0),(148,148,148),d=1,maxy=21)
    if kop and panto: rooster(14,27); rooster(31,46)
    else: rooster(18,30)
    if not kop: rooster(200,212)
    if kop:
        # verhoogde cabine: steile voorruit, achter de cabine loopt de kap in een lange flauwe helling af naar het dak
        zt=np.interp(X,[150,160.6,172.4,184.2,197.5,203,210.3,214.6],[46,48,51,54.2,56.6,57.4,57.4,50.4]); br=np.interp(Z,[42,46,48,51,57],[20,17.6,15.6,13.6,9.4]); schuin=np.clip(Y-br+4.2,0,None)**2*.14
        ch=(Y<br)&(Z>43)&(Z<zt-schuin)&(X>149)&(X<fr); m.o[ch]=1; m.c[ch]=KAP
        m.c[m.o&(X>149)&(Z>43)&(X<227)&~ch&(Y<hw)]=KAP
        # de helling bestaat uit treden van een voxel; de voet van elke trede valt donker uit, dus die krijgt een lichtere tint
        hg=np.where(m.o.any(2),m.H-1-m.o[:,:,::-1].argmax(2),0); voet=np.zeros_like(hg,bool); voet[150:197]=(hg[151:198]>hg[150:197])|(hg[149:196]>hg[150:197]); xx,yy=np.nonzero(voet&(np.abs(YS[:,:,0])<15)); m.c[xx,yy,hg[xx,yy]]=DAKK
        vr=np.interp(Z,[50.4,57.4],[214.6,210.3])-(Y/9)**2*1.6      # vlak van de voorruit
        gl=ch&(Z>50.6)&(Z<56.4); voor=gl&(X>vr-2.4)&(Y<br-1.2); m.c[voor]=RAAM[1]; m.c[voor&(np.abs(Y)<.6)]=RAAM[0]; m.c[voor&(Z>54.4)]=RAAM[2]
        zr=(v.Z>51)&(v.Z<56)&(v.X>197)&(v.X<np.interp(v.Z,[50.4,57.4],[214.6,210.3])-1)&(np.abs(v.X-201.5)>.6)&(np.abs(v.X-206.5)>.6); v.zij(zr,v.ruis(),d=2,maxy=21)      # drie zijruiten
        for a,b in ((173,184),(162,168)):      # roosters in de flank van de kap
            k=(v.X>a)&(v.X<b)&(v.Z>43)&(v.Z<47); v.zij(k,(64,64,64),d=2,maxy=21); v.zij(k&(v.X.astype(int)%2==0),(88,88,88),d=1,maxy=21)
        q=(X>213)&(X<219)&(np.abs(YS+5)<1.1)&(Z>48)&(Z<50.6); m.o[q]=1; m.c[q]=D2; q&=(X>217); m.c[q]=LAMP      # derde frontsein
        # kop: middendeel met naden, rooster hoog op de hoek, lampen laag, donker schort met de koppelingsopening
        VX=46; F,H=v.YF,v.ZF
        v.voor((H>13)&(H<42)&(np.abs(F-9.5)<.6),DG,vanaf=L-VX,d=1)
        if not nieuw: v.voor((H>13)&(H<43)&(F<.9),D4,vanaf=L-VX,d=2)
        v.voor((H>37)&(H<40)&(F>14)&(F<18),D4,vanaf=L-VX,d=2); v.voor((H>38)&(H<39)&(F>14.6)&(F<17.4),D1,vanaf=L-VX,d=1)
        v.voor((H>17)&(H<24)&(F>13)&(F<17),D4,vanaf=L-VX,d=2); lichten(v,20.4,13.8,16.4,h=2.8); lichten(v,18,13.8,16.4,(196,0,0) if not nieuw else (176,184,196),h=2); v.voor((H>15)&(H<16)&(F>12)&(F<18),D3,vanaf=L-VX,d=1)
        sr=np.interp(X,[190,205,217,222,227],[11.5,11.8,12.6,14.6,15]); m.c[body&(X>186)&(Z<sr)&(Y>9)]=SCH; v.voor((H<13),SCH,vanaf=L-VX,d=5)
        v.voor((H>4)&(H<13.4)&(F<9.5),D5,vanaf=L-VX,d=5)
        q=(X>L-10)&(X<L-3)&(Y<5)&(Z>6.6)&(Z<11.4); m.o[q]=1; m.c[q]=D1; q=(X>L-6)&(X<L)&(Y<2.2)&(Z>7.4)&(Z<10.6); m.o[q]=1; m.c[q]=GR3
        if panto:
            # laag donker plateau met een ingeklapte en een opgezette stroomafnemer, knie naar de cabine
            q=(X>10)&(X<53)&(Y<11)&(Z>46)&(Z<48.8); m.o[q]=1; m.c[q]=(64,64,64); m.c[q&(Y>10)]=D3
            for a,b,y in ((17,34,3.6),(35,47,4.4)): q=(X>a)&(X<b)&(np.abs(Y-y)<1)&(Z>48.6)&(Z<50.4); m.o[q]=1; m.c[q]=D3
            for x in (19,45): q=(np.abs(X-x)<1.1)&(np.abs(Y-7)<1.1)&(Z>48.6)&(Z<50.6); m.o[q]=1; m.c[q]=(116,68,40)
            q=(X>18)&(X<33)&(Y<1.4)&(Z>49.6)&(Z<51.4); m.o[q]=1; m.c[q]=D3; q=(np.abs(X-20)<1.6)&(Y<9)&(Z>50.4)&(Z<51.8); m.o[q]=1; m.c[q]=D2
            def arm(x1,z1,x2,z2,y1,y2,r):      # staaf tussen twee punten, aan beide kanten van het midden
                t=np.clip(((X-x1)*(x2-x1)+(Z-z1)*(z2-z1))/((x2-x1)**2+(z2-z1)**2),0,1); d2=(X-x1-t*(x2-x1))**2+(Z-z1-t*(z2-z1))**2+(Y-y1-t*(y2-y1))**2
                q=d2<r*r; m.o[q]=1; m.c[q]=D3
            arm(41,49.6,49,56.4,1,1,1.5); arm(49,56.4,38.6,64,3.2,1.6,1.15)
            q=(np.abs(X-38)<1.6)&(Y<9.6)&(Z>64)&(Z<65.6)&(Z<66-np.clip(Y-7,0,9)*.7); m.o[q]=1; m.c[q]=D2; q=(np.abs(X-38)<3)&(np.abs(Y-5)<.8)&(Z>63.4)&(Z<65.2); m.o[q]=1; m.c[q]=D3
    eind_wand(m,v,kop); return m.prep()
def lichter(c): return np.clip(c*1.3+8,0,235)
def jakobs(m,hoog,kl=None):
    """half jakobsdraaistel (asafstand 2,7 m) onder de lage of hoge x-kant van een bak, met een raam dat doorloopt naar de volgende bak; kl=lichter voor een motordraaistel"""
    X,Y,Z=grid(m); L=m.L; plak(m,'BR_460_middle_ODEG',30,54,0,10,L-24 if hoog else 0,spiegel=hoog,kl=kl); e=(L-X) if hoog else X
    q=(e<9)&(Y>15.4)&(Y<18.6)&(Z>4.4)&(Z<7.6); m.o[q]=1; m.c[q]=D1; q=(e<4)&(Y>14.6)&(Y<17.6)&(Z>7.4)&(Z<10); m.o[q]=1; m.c[q]=GR3
def dakkast(m,a,b,h,hw=11,schuin=2,kl=(68,72,76),top=(108,112,116)):
    """kast op het dak met schuine zijkanten, naden en een lichter deksel"""
    X,Y,Z=grid(m); s=np.clip(Z-47,0,None)/max(h-47,1); q=(X>a+s*schuin)&(X<b-s*schuin)&(Y<hw-s*schuin)&(Z>45)&(Z<h); m.o[q]=1; m.c[q]=kl
    d=q&(Z>h-1.1); m.c[d]=top; m.c[d&(((X-a).astype(int)%9)==8)]=kl; m.c[d&(np.abs(X-(a+b)/2)<2.6)&(Y<3.4)&(b-a>=24)]=D3
def dakunit(m,a,b,h,hw=10,kl=(104,108,112),top=(138,142,146),fans=1):
    """dakunit met ventilatorroosters, zoals de airco's op de NS FLIRT"""
    dakkast(m,a,b,h,hw,schuin=1,kl=kl,top=top)
    if not fans or b-a<10: return
    X,Y,Z=grid(m); d=m.o&(X>a+1.4)&(X<b-1.4)&(Z>h-1.5)&(Y<hw-1.2); stap=(b-a-4)/fans
    for i in range(fans):
        c=a+2+stap*(i+.5); q=d&(np.abs(X-c)<max(1.7,stap*.27))&(Y<3.5); m.c[q]=(40,44,48)
        m.c[d&(np.abs(X-c)<max(2.3,stap*.34))&(Y<4.3)&~q]=(118,122,126)
def dakgoot(m,a,b):
    X,Y,Z=grid(m); q=m.o&(X>a)&(X<b)&(Y>12.2)&(Y<14.4)&(Z>44.2)&(Z<47.4); m.c[q]=(86,90,94)
def panto_dicht(m,a,dak):
    """ingeklapte stroomafnemer: frame, liggende armen en twee isolatoren"""
    X,Y,Z=grid(m)
    q=(X>a)&(X<a+24)&(Y<8.2)&(Z>dak)&(Z<dak+1.1); m.o[q]=1; m.c[q]=(78,82,86)
    q=(X>a+2)&(X<a+22)&(np.abs(Y-3.6)<1.15)&(Z>dak+.8)&(Z<dak+2.1); m.o[q]=1; m.c[q]=(46,50,54)
    for x in (a+5,a+18):
        q=(np.abs(X-x)<1.15)&(np.abs(Y-6.2)<1.15)&(Z>dak)&(Z<dak+2.5); m.o[q]=1; m.c[q]=(128,72,48)
def flirt(deel,laad=False,panto=False):
    """NS FLIRT 3 (Stadler). Plaats van deuren, ramen, neus, draaistellen en dakrand opgemeten van de lijntekening in het Stadler-datablad (flirt_ns_en.pdf, driedelig 63,2 m, vierdelig 80,7 m):
    kopbak = 230 voxels, middenbak 17,5 m = 180 voxels, hoogte 12,8 voxels per meter (4,12 m = 53). Kleurvlakken en dakkasten van de gekleurde zijtekening van Stadler, kop naar foto's van 2211, 2504 en 2515.
    De c-bak (panto) heeft links het toilet: daar 2 ramen tussen de deuren, rechts 3."""
    kop=deel=='kop'; m=Model(L=230 if kop else 180); X,Y,Z=grid(m); L=m.L
    BL=(16,64,168); WIT=(236,236,236); DAK=(156,160,164); WEL=(92,96,102); NEUS=(40,44,50); RUIT=(44,60,88); SK=(40,44,50); KAP=(60,64,70); DRAND=(12,36,100)
    hw=20.4-glad((Z-38)/12)**2*5.5; top=48-(Y/20.4)**3*4.5
    # van het midden van de kopbak tot de cabine is de dakrand hoger; de kasten staan daar verzonken tussen de schouders
    if kop: top=np.where((Y<10.6)&(X<193),top,top+glad((X-96)/8)*(4.4-(Y/20.4)**3*1.5))
    # neus: silhouet van de tekening in het midden, hoeken ronden af over ongeveer 0,8 m
    fr=np.interp(Z,[3,7.3,8.3,10.5,12,17,18.5,21,27,29.2,31.3,35.5,39.7,43.8,48,51.2,52.2,52.8],[212,213,219,222.5,225,225,224,224.3,224,222.5,221,219.5,217.2,215,212,208,205,200])-glad((Y-10.5)/9.5)**1.35*8.0 if kop else np.full_like(X,L)
    z0=np.where((X<18)|((X>L-18)&(not kop)),8.6,7.3)
    if kop: z0=np.where(X>194,3.4+(Y/20.4)**3*2.2,np.where(X>153,10.2,z0))      # wielkast boven het motordraaistel
    body=(Y<hw)&(Z<top)&(Z>z0)&(X<fr); m.o[body]=1; m.c[body]=WIT; v=V(m,11)
    # dak: blauwe rand, lichtgrijze schouder, donkerder middenstuk waar de kasten in staan
    m.c[body&(Z>44)]=BL; m.c[body&(Z>44)&(Y<15.2)]=DAK; m.c[body&(Z>45)&(Y<11.4)]=WEL
    m.c[body&(Z<9)&((X<158)|(not kop))]=SK
    if kop: m.c[body&(X>153)&(X<196)&(Z<np.interp(X,[153,158,163,187,192,196],[7,11,13,13,11,7]))]=D4      # wielkast
    # blauwe raamband met witte lijn erboven; bij de cabine eindigt hij in een lange ronde punt
    blauw=(v.Z>17.6)&(v.Z<41)&(v.X>3)
    if kop: blauw&=(v.X<174)|(np.clip((v.X-174)/16,0,None)**1.7+((v.Z-29.2)/12)**2<1)
    v.zij(blauw,BL)
    v.zij((v.Z>9)&(v.Z<11.3)&(v.X>6)&(v.X<(158 if kop else L-6)),GEEL)
    def deur(a,b):
        xs=[x for x in range(L) if a<x+.5<b]
        if len(xs)%2==0:
            c=(a+b)/2; xs=min((list(range(xs[0]-1,xs[-1]+1)),list(range(xs[0],xs[-1]+2))),key=lambda q:abs((q[0]+q[-1]+1)/2-c))
        n=len(xs); x0,x1=xs[0],xs[-1]+1
        v.band(x0+.1,x1-.1,9.1,40.9,DRAND); v.band(x0+1.1,x1-1.1,10.1,39.9,GEEL)
        naad=xs[n//2]; blad=n//2-1; v.zij((v.X>naad)&(v.X<naad+1)&(v.Z>10)&(v.Z<40),D4,d=1)
        for a0 in (1,n-1-blad):     # smal hoog raam op elke helft, even hoog als de zijramen
            rx=a0+1; v.zij((v.X>xs[rx])&(v.X<xs[rx+4]+1)&(v.Z>20)&(v.Z<36),D4,d=1)
            v.zij((v.X>xs[rx+1])&(v.X<xs[rx+3]+1)&(v.Z>21)&(v.Z<35),v.ruis(),d=1)
        if laad: open_deur(v,x0,x1,9.1,40.9)
    def logo(xm):      # NS-logo van 15 x 5 voxels, per voxel uitgetekend omdat een doorlopende lijn op deze maat dichtloopt
        q=np.zeros((L,m.H),bool)
        for r,t in enumerate(('...####....#...','.##....#....##.','#.......#.....#','.##.....#...##.','....##...###...')):
            for i,ch in enumerate(t): q[xm-7+i,16-r]=ch=='#'
        sp=np.zeros_like(q); sp[xm-7:xm+8]=q[xm-7:xm+8][::-1]; v.zij((q,sp),BL,d=1)
    LAAG,HOOG,EERST=(20,34),(22,34),(24,36)      # boven de draaistellen ligt de vloer hoger, dus ook de ramen
    if kop:
        # kopbak: bakovergang, 2 ramen, deur, 3 ramen, deur, 2 ramen eerste klas, cabinedeur, cabine
        for a,b,(z1,z2) in ((8,21,HOOG),(26,40,LAAG),(62,76,LAAG),(80,94,LAAG),(98,112,LAAG),(134,147,EERST),(152,164,EERST)): v.raam(a,b,z1,z2)
        deur(43,60); deur(114,131)
        v.band(134,164,38,39.2,WIT,d=1)      # witte streep boven de eerste klas
        logo(87)
        v.tekst('1',148,30,WIT); v.tekst('2',76,28,LGR); v.tekst('2',22,28,LGR)
    else:
        rond=((10,23,HOOG),(27,41,LAAG),(138,152,LAAG),(157,170,HOOG)); tussen=((64,78,LAAG),(82,96,LAAG),(101,115,LAAG))
        for a,b,(z1,z2) in rond+tussen: v.raam(a,b,z1,z2)
        if panto: v.zij((np.zeros_like(v.X,bool),(v.X>100)&(v.X<116)&(v.Z>19)&(v.Z<37)),BL,d=2); v.zij((np.zeros_like(v.X,bool),(v.X>99)&(v.X<108)&(v.Z>11.3)&(v.Z<14.6)),LGR,d=1)     # toilet: dichte wand met serviceluik
        deur(45,62); deur(118,135)
        for x in (24,79,153): v.tekst('2',x,28,LGR)
        logo(89)
    if kop:
        VX=L-40; F,H=v.YF,v.ZF
        # cabinedak: donker middenstuk, grijze schouder, blauwe rand
        m.c[m.o&(X>193)&(Y<11.4)&(Z>44)]=KAP
        # voorkant: eerst blauw rondom de ruit, dan ruit, witte band en donkere onderkant
        m.c[m.o&(X>206)&(X>fr-3.6)&(Z>23)&(Y<17.2)]=BL
        m.c[m.o&(X>206)&(Y>=17.2)&(Z<44)]=WIT
        blauw_on=np.interp(F,[0,8,14,20],[23.4,23.9,26.2,28]); glas_on=blauw_on+2.8
        v.voor((H>14)&(H<blauw_on)&(F<20.4),WIT,vanaf=VX,d=4)
        v.voor((H>glas_on)&(H<51)&(F<13.6-glad((H-41)/10)*1.8),D4,vanaf=VX,d=3)
        v.voor((H>glas_on+2.2)&(H<44.4)&(F<12.6-glad((H-41)/10)*1.8),RUIT,vanaf=VX,d=2)
        v.voor((H>40)&(H<41.6)&(F<9),(120,140,160),vanaf=VX,d=2)
        v.voor((H>45.8)&(H<48.4)&(F<6.4),(236,140,30),vanaf=VX,d=2)           # bestemming
        v.voor((H>26.2)&(H<27.6)&(F<2.2),WIT,vanaf=VX,d=1)                    # NS-teken onder de ruit
        # donkergrijze onderkant: golft vanaf de cabinedeur omhoog naar de koplampen
        m.c[m.o&(X>190)&((Y>12)|(Z<13))&(Z<np.interp(X+glad((Y-10.5)/9.5)**1.35*3,[190,196,205,209,212,216,219],[10.4,12.4,13,14.2,16.9,19.8,23]))]=SK
        bumper=np.interp(F,[0,8.4,9.6,14,17,20.4],[18,18.2,20.6,22.2,23,23.8])
        v.voor((H<bumper)&(F<20.4),NEUS,vanaf=VX,d=5)
        v.voor((H>18)&(H<22)&(F>10)&(F<17),D4,vanaf=VX,d=2)
        v.voor((H>18.8)&(H<21.4)&(F>10.8)&(F<14.4),LAMP,vanaf=VX,d=2); v.voor((H>18.8)&(H<21.4)&(F>14.6)&(F<16.4),(196,0,0),vanaf=VX,d=2)
        v.voor((H>10.4)&(H<17)&(F>12.6)&(F<18),D3,vanaf=VX,d=2); v.voor((H>7)&(H<17)&(F<8.4),D4,vanaf=VX,d=3); v.voor((H>11)&(H<15.6)&(F<3.6),GR3,vanaf=VX,d=2)
        q=(X>L-7)&(Y<2.2)&(Z>11.6)&(Z<15.2); m.o[q]=1; m.c[q]=GR2
        # cabinezijraam: schuine achterkant, voorkant helt mee met de voorruit
        def zijruit(o):
            return (v.Z>29.8+o)&(v.Z<40.2-o)&(v.X>np.interp(v.Z,[29.8,40.2],[208,205.2])+o)&(v.X<np.interp(v.Z,[29.8,32.4,39.4,40.2],[215.4,216.2,212,210.8])-o)
        v.zij(zijruit(0),D4,maxy=20); v.zij(zijruit(1.1),v.ruis(),maxy=20)
        # witte cabinedeur met smal raam en twee handstangen
        GN=(188,190,194); v.band(194,201,16,40,GN,d=1,maxy=20); v.band(195,200,17,39,WIT,d=1,maxy=20)
        v.band(195,200,29,38,D4,maxy=20,d=1); v.band(196,199,30,37,v.ruis(),maxy=20,d=1); v.band(195,199,8,10,D5,maxy=20,d=2)
        for x in (192.5,202.5): v.band(x-.5,x+.5,15.6,33,GR2,d=1,maxy=20)
        # dakrand: ventilatiesleuven boven de cabinedeur, licht rooster en donker open vak boven de eerste klas
        rand=m.o&(Y>11.4)&(Z>45)&(Z<51)
        m.c[rand&(X>193)&(X<202)&(X.astype(int)%2==1)&(Y>14.4)&(Y<17.6)]=(32,36,40)
        m.c[rand&(X>124)&(X<135)&(Y<17.4)]=(196,200,204); m.c[rand&(X>129)&(X<130)&(Y<17.4)]=GR3
        m.c[rand&(X>136)&(X<158)&(Y<18.4)]=(30,34,38); m.c[rand&(X>146)&(X<148)&(Y<18.4)]=GR3; m.c[rand&(X>176)&(X<183)&(Z>48)&(Y<17.4)]=(30,34,38)
        # dakkasten naar de tekening, van de bakovergang naar de cabine
        LK=dict(kl=(132,136,140),top=(172,176,180))
        dakunit(m,12,21,50.8,8,fans=0,**LK); dakunit(m,36,47,53.6,10,fans=1); dakunit(m,50,57,50.6,5,fans=0)
        dakunit(m,59,96,52,11,fans=2); dakunit(m,97,107,51.4,10,fans=0,**LK)
        dakkast(m,109,123,50.4,10,schuin=1,kl=(72,76,80),top=(100,104,108)); dakunit(m,124,135,51.6,10,fans=0,**LK)
        dakkast(m,137,157,51.2,10,schuin=1,kl=(64,68,72),top=(88,92,96))
        dakunit(m,159,171,52.8,10,fans=1); dakunit(m,173,183,53.4,10,fans=1); dakunit(m,184,192,53,9,fans=0)
        for s in (-1,1):      # luchtketels naast de kasten
            q=((np.arange(m.W)+.5-m.W/2-s*9.4)[None,:,None]**2+(Z-51)**2<4.6)&(Z>48)&(X>160)&(X<183); m.o[q]=1; m.c[q]=(112,116,120)
        luik=m.o&(X>198)&(X<206)&(Y<6)&(Z>49); m.c[luik]=(36,40,46)
    elif panto:
        LK=dict(kl=(132,136,140),top=(172,176,180))
        panto_dicht(m,4,48); dakunit(m,31,43,51,10,fans=1); dakunit(m,47,59,51.3,10,fans=1)
        dakunit(m,61,96,51.6,11,fans=3); dakunit(m,97,109,51.4,11,fans=0,**LK)
        dakunit(m,113,133,51.2,10,fans=2); dakkast(m,135,143,49.4,8,schuin=1,kl=(72,76,80),top=(100,104,108))
        pantograaf(m,142,48)
    else:
        dakunit(m,62,99,51.6,11,fans=3); dakunit(m,100,109,51.2,10,fans=0,kl=(132,136,140),top=(172,176,180))      # één lange kast, verder een vlak dak
    eind_wand(m,v,kop)
    if kop:
        jakobs(m,False)
        plak(m,'BR_460_middle_ODEG',30,54,0,10,152,spiegel=True,kl=lichter); plak(m,'BR_460_middle_ODEG',10,32,0,10,176,spiegel=True,kl=lichter)   # motordraaistel in twee helften, 2 voxels uit elkaar: asafstand 2,5 m
    else:
        jakobs(m,False); jakobs(m,True)
    return m.prep()

def slt(deel,laad=False,panto=False):
    """NS SLT (Sprinter Lighttrain, Siemens/Bombardier). Plaats van deuren, ramen, wielen, neus en dakverlaging opgemeten van de zijtekeningen op Railwiki (vierdelig 69,36 m, zesdelig 100,54 m):
    kopbak 19,1 m = 198 voxels, middenbak 15,6 m = 166 voxels. Kleurvlakken, kop en dakrand naar foto's van 2408, 2618 en 2640, dakapparatuur naar een luchtfoto van een zesdelig stel.
    kop: motordraaistel onder de cabine. mid: vlak dak met paneel en ventilator. panto: bak met twee stroomafnemers op verlaagde dakdelen."""
    kop=deel=='kop'; m=Model(L=198 if kop else 166); X,Y,Z=grid(m); L=m.L
    BL=(16,64,168); W=(236,236,236); DAK=(148,152,156); WEL=(114,118,122); SK=(56,60,64); RUIT=(40,48,64); ZW=(24,28,34); RAND=(72,76,82)
    hw=20.4-glad((Z-38)/14)**2*5.5; top=52-(Y/20.4)**3*5
    if panto: laag=glad(np.maximum((39-X)/6.5,(X-126.5)/6.5)); top=top-laag*7.2
    # neus: silhouet van de tekening in het midden, van boven gezien een ronde kop
    fr=np.interp(Z,[3,8,13,17.5,20.5,24.2,26.6,30.4,34.1,39,42.8,46.5,49,50.8,52],[190,191.5,192.5,194,195,194.6,193.6,191.5,189.4,185.7,183.5,180.9,178,174.4,168])-glad((Y-7)/13.4)**1.9*11 if kop else np.full_like(X,L)
    z0=np.where((X<18)|((X>L-18)&(not kop)),8.6,7.8)
    if kop: z0=np.where(X>173,3+(Y/20.4)**3*2.4,z0)
    body=(Y<hw)&(Z<top)&(Z>z0)&(X<fr); m.o[body]=1; m.c[body]=W; v=V(m,17)
    # dak: lichtgrijze zijpanelen, midden met de apparatuur donkerder; op de stroomafnemerbak zijn de uiteinden verlaagd
    m.c[body&(Z>46.4)]=DAK; m.c[body&(Z>50)&(Y<11)]=WEL
    if panto: m.c[body&(laag>0)&(Z>top-2)]=(100,104,108); m.c[body&(laag>.95)&(Z>43.4)]=(100,104,108)
    m.c[body&(Z<11)]=RAND
    e=176 if kop else L-4
    v.zij((v.Z>11)&(v.Z<13.6)&(v.X>4)&(v.X<e),GEEL)
    def vlak(a,b):      # blauw raamvlak met licht afgeronde hoeken
        q=(v.X>a)&(v.X<b)&(v.Z>19.6)&(v.Z<39); v.zij(q&~((np.minimum(v.X-a,b-v.X)+np.minimum(v.Z-19.6,39-v.Z))<1.3),BL)
    def deur(a,b):
        xs=[x for x in range(L) if a<x+.5<b]; n=len(xs); x0,x1=xs[0],xs[-1]+1
        v.band(x0+.1,x1-.1,8.9,39.9,RAND); v.band(x0+1.1,x1-1.1,9.9,38.9,GEEL)
        naad=xs[n//2]; blad=n//2-1; v.zij((v.X>naad)&(v.X<naad+1)&(v.Z>9.8)&(v.Z<39),D4,d=1)
        for a0 in (1,n-1-blad):
            rx=a0+1; v.zij((v.X>xs[rx])&(v.X<xs[rx+4]+1)&(v.Z>20)&(v.Z<36),D4,d=1); v.zij((v.X>xs[rx+1])&(v.X<xs[rx+3]+1)&(v.Z>21)&(v.Z<35),v.ruis(),d=1)
        if laad: open_deur(v,x0,x1,8.9,39.9)
    def logo(xm):
        q=np.zeros((L,m.H),bool)
        for r,t in enumerate(('...####....#...','.##....#....##.','#.......#.....#','.##.....#...##.','....##...###...')):
            for i,ch in enumerate(t): q[xm-7+i,18-r]=ch=='#'
        sp=np.zeros_like(q); sp[xm-7:xm+8]=q[xm-7:xm+8][::-1]; v.zij((q,sp),BL,d=1)
    if kop:
        # kopbak: bakovergang, 4 ramen, deur, 2 ramen eerste klas, cabinedeur
        vlak(4,79)
        # voorste blauwe vlak loopt achter de cabine in een punt uit
        v.zij((v.X>101)&(v.Z>np.interp(v.X,[101,169,181],[19.6,19.6,27.6]))&(v.Z<np.interp(v.X,[101,169.5,181],[39,39,29.6])),BL,maxy=18)
        for a,b in ((10,23),(27,40),(44,57),(61,75),(105,124),(129,148)): v.raam(a,b,20.6,34)
        v.band(61.5,74.5,35.6,38,D4,d=1); v.band(105,148,35.8,37.2,W,d=1)
        deur(81,98); logo(126); v.tekst('1',125,28,W); v.tekst('2',57,28,LGR)
    else:
        for a,b in ((4,41),(62,104),(125,162)): vlak(a,b)
        for a,b in ((6,20),(24,38),(65,81),(85,101),(128,142),(146,160)): v.raam(a,b,20.6,34)
        v.band(*((85.5,100.5) if panto else (65.5,80.5)),35.6,38,D4,d=1)
        deur(43,60); deur(106,123); logo(83)
        for x in (20,81,142): v.tekst('2',x,28,LGR)
    if kop:
        VX=L-40; F,H=v.YF,v.ZF
        # dakrand bij de cabine: blauw vlak dat schuin afloopt, met roosters
        m.c[m.o&(Z>46.4)&(Y>11)&(X>108+(Z-46.4)*8)&(X<188)]=BL
        ro=m.o&(Y>11)&(X.astype(int)%6<4); m.c[ro&(X>120)&(X<144)&(((Z>47.6)&(Z<48.6))|((Z>49.6)&(Z<50.6)))]=(28,32,44); m.c[ro&(X>151)&(X<163)&(Z>49.6)&(Z<51)]=(28,32,44)
        m.c[m.o&(X>160)&(Z>46.4)&(Y<12.4)]=(100,104,106)                          # grijze kap boven de voorruit
        # voorkant: blauwe ring om ruit en koplampen, witte rand, donkere onderkant
        m.c[m.o&(X>172)&(X>fr-4)&(Z>20)&(Z<50)&(Y<16.8)]=BL
        m.c[m.o&(X>172)&(Y>=16.8)&(Z<46.4)&(X>fr-6)]=W
        ring=np.interp(F,[0,6,11,14,17],[21.2,21.6,23,25.6,30])
        v.voor((H<ring)&(F<20.4),W,vanaf=VX,d=4)
        v.voor((H>ring+2.8)&(H<31)&(F<12),W,vanaf=VX,d=3)                         # wit vlak met de koplampen
        b_=13.4-glad((H-34)/16)*2.2
        v.voor((H>30.4)&(H<49.4)&(F<b_),ZW,vanaf=VX,d=3); v.voor((H>31.6)&(H<43.6)&(F<b_-1.2),RUIT,vanaf=VX,d=2)
        v.voor((H>40)&(H<41.4)&(F<8.6),(104,120,140),vanaf=VX,d=2); v.voor((H>44.6)&(H<47)&(F<6.4),(236,140,30),vanaf=VX,d=2)
        v.voor((((F-8.5)/2.4)**2+((H-27.6)/2.2)**2<1),GR3,vanaf=VX,d=2); v.voor((((F-8.5)/1.5)**2+((H-27.6)/1.5)**2<1),LAMP,vanaf=VX,d=2)
        v.voor((H>26.6)&(H<28)&(F<3.4),GR2,vanaf=VX,d=1)
        q=m.o&(X>171)&(X<173)&(Y<1.2)&(Z>48); m.c[q]=GR1
        # donkere onderkant: loopt vanaf de cabinedeur met een boog omhoog naar de neus
        m.c[m.o&(X>172)&(Z<np.interp(X+glad((Y-7)/13.4)**1.9*4,[172,176,181,186,190,195],[7.6,10,13,15.4,16.8,17.8]))]=SK
        v.voor((H<18)&(F<20.4),SK,vanaf=VX,d=5); v.voor((H>7.4)&(H<17)&(F<9.4),D5,vanaf=VX,d=4); v.voor((H>10.6)&(H<15.6)&(F<3.8),GR3,vanaf=VX,d=3)
        v.voor(((H>6)&(H<7)|(H>8)&(H<9)|(H>10)&(H<11))&(F>11.6)&(F<16),D4,vanaf=VX,d=2)
        q=(X>L-8)&(Y<2.2)&(Z>11)&(Z<15); m.o[q]=1; m.c[q]=GR2
        # blauwe cabinedeur met smal raam, lichte handstangen en trede eronder
        v.band(160,169,15.8,41.2,GR2,d=1,maxy=18); v.band(161,168,16.8,40.2,BL,d=1,maxy=18); v.band(162,167,29.8,39.4,D4,d=1,maxy=18); v.band(163,166,30.8,38.4,v.ruis(),d=1,maxy=18)
        for x in (158.5,170.5): v.band(x-.5,x+.5,18,33,LGR,d=1,maxy=18)
        v.band(162,166,13.8,15,D5,d=1,maxy=18)
        # dakapparatuur naar de luchtfoto: koelroosters, lichte kast, panelen, ventilator, apparatuur achter de cabine
        dakkast(m,25,59,53.2,10,schuin=1,kl=(96,100,104),top=(168,172,176))
        d=m.o&(Z>52)&(Y<9); k=d&(((X-27)%7.6)<5.6)&(X>27)&(X<57)&(Y>1)&(Y<8); m.c[k]=(52,56,62); m.c[d&(X>25)&(X<59)&(np.abs(X-42)<1.2)]=(168,172,176)
        dakkast(m,60,72,52.8,10,schuin=1,kl=(132,136,140),top=(184,188,192)); dakkast(m,74,100,53,10,schuin=1,kl=(80,84,90),top=(120,124,130))
        dakkast(m,102,119,53,10,schuin=1,kl=(80,84,90),top=(136,140,146)); k=m.o&(Z>52)&((X-108.5)**2+Y**2<17); m.c[k]=(44,48,54)
        dakkast(m,121,157,53.8,9.6,schuin=1,kl=(128,132,136),top=(188,192,196)); k=m.o&(Z>52.6)&(X>127)&(X<146)&(Y<5); m.c[k]=(60,64,70); m.c[k&(X.astype(int)%4==0)]=(132,136,140)
        k=m.o&(Z>52.6)&(X>121)&(X<157)&(Y>6)&(Y<7.4); m.c[k]=(96,100,106)
    elif panto:
        # verlaagde uiteinden met isolatoren; voorste stroomafnemer omhoog, achterste ingeklapt
        for a in (8,20,139,150):
            q=(np.abs(X-a)<1.3)&(np.abs(Y-5.6)<1.3)&(Z>43)&(Z<48.4); m.o[q]=1; m.c[q]=(132,76,52)
        panto_dicht(m,4,47.6); pantograaf(m,127,48)
        for a in (39,126): q=(np.abs(X-a)<1)&(Y<9)&(Z>49)&(Z<52.4); m.c[q&m.o]=D3
        dakkast(m,76,122,53,10,schuin=1,kl=(80,84,90),top=(128,132,138)); k=m.o&(Z>52)&((X-111)**2+Y**2<17); m.c[k]=(44,48,54); dakkast(m,54,75,52.6,10,schuin=1,kl=(80,84,90),top=(140,144,148))
    else:
        dakkast(m,73,120,53,10,schuin=1,kl=(80,84,90),top=(128,132,138)); k=m.o&(Z>52)&((X-110)**2+Y**2<17); m.c[k]=(44,48,54)
        q=((X-133)**2+Y**2<3.4)&(Z>50)&(Z<54); m.o[q]=1; m.c[q]=LGR        # antenne
    eind_wand(m,v,kop)
    if kop: jakobs(m,False); plak(m,'BR_460_middle_ODEG',10,54,0,10,128,spiegel=True,kl=lichter)
    else: jakobs(m,False); jakobs(m,True)
    return m.prep()

def sng(deel,laad=False,panto=False):
    """SNG (CAF Civity). Indeling opgemeten van de zijtekeningen op Railwiki (driedelig 59,5 m, vierdelig 75,7 m): kopbak 21,6 m, middenbak 16,2 m. Kop, kleuren en dak naar foto's van 2334, 2309 en 2708.
    kop: motordraaistel onder de cabine. mid: C-bak met ramen; met panto de B-bak met stroomafnemers en links een dicht stuk. mid4: B-bak van de vierdelige trein, met een jakobsmotordraaistel aan de C-kant."""
    kop=deel=='kop'; m=Model(L=214 if kop else 168); X,Y,Z=grid(m); L=m.L; BL=(20,72,196); W=(228,230,234); ZW=(28,32,40); SK=(64,76,84); RUIT=(44,60,88)
    hw=20.6-glad((Z-37)/11)**2*6; top=48-(Y/20.6)**3*5
    # neus: gemeten op een zuivere zijfoto van 2334
    fr=np.interp(Z,[2,5.5,14,21,27,36,46,48.5],[207.5,212,212.5,211.5,208.5,204,196.6,189.5])-(Y/20.6)**3*8 if kop else np.full_like(X,L)
    bo=(X<24)|((X>138)&(X<181) if kop else X>L-24); z0=np.where(bo,9.4,5.5)
    if kop: z0=np.where(X>187,2.6+(Y/20.6)**4*2,z0)
    body=(Y<hw)&(Z<top)&(Z>z0)&(X<fr); m.o[body]=1; m.c[body]=BL; v=V(m,7)
    # dak: blauwe ronde dakranden, donker midden waar de kasten in staan
    m.c[body&(Z>45)&(Y<9.6)]=(80,84,88)
    e=190 if kop else L
    v.zij((v.Z>40)&(v.Z<42.4)&(v.X<e),W); v.zij((v.Z>10.4)&(v.Z<12.8)&(v.X<e),W); v.zij((v.Z>8)&(v.Z<10.4)&(v.X<e),GEEL); v.band(22,190 if kop else L-22,5.5,8,D2)
    KL,HG=(23,36.4),(19.4,36.4)      # ramen boven de draaistellen zijn lager
    if kop: dr=[(39.7,55.6),(105.8,121.7)]; wi=[(4.8,18.2,KL),(23.2,35.8,HG),(59,71.2,HG),(74.6,86.9,HG),(90,102.6,HG),(125,136.4,HG),(140,153.3,KL),(157.5,171,KL)]
    else: dr=[(39.4,55.6),(108.4,124.8)]; wi=[(4.4,18.4,KL),(23.2,36.2,HG),(59.4,72.6,HG),(76,89.4,HG),(92.6,106,HG),(128.8,142,HG),(147,161,KL)]
    for a,b,(z1,z2) in wi: v.raam(a,b,z1,z2)
    if panto: v.zij((np.zeros_like(v.X,bool),(v.X>73.6)&(v.X<107.2)&(v.Z>18)&(v.Z<38)),BL,d=2)      # links geen ramen: toilet en techniek
    for a,b in dr:      # dubbele gele deuren: dunne zwarte rand, geel om de ramen, gelijke hoge ramen. Plek blijft van de tekening.
        xs=[x for x in range(L) if a<x+.5<b]
        if len(xs)%2==0:     # 16 voxels is te smal voor geel aan beide kanten van het raam; zelfde deur als de middenbak, midden blijft
            c=(a+b)/2; xs=min((list(range(xs[0]-1,xs[-1]+1)),list(range(xs[0],xs[-1]+2))),key=lambda q:abs((q[0]+q[-1]+1)/2-c))
        n=len(xs); x0,x1=xs[0],xs[-1]+1
        v.band(x0+.1,x1-.1,8.4,39.6,D4); v.band(x0+1.1,x1-1.1,9.4,38.6,GEEL)
        naad=xs[n//2]; blad=n//2-1; v.zij((v.X>naad)&(v.X<naad+1)&(v.Z>9.2)&(v.Z<38.8),D4,d=1)
        for a0 in (1,n-1-blad):     # zelfde raam op elke helft: kader van 1 voxel, glas van 3, geel aan beide kanten
            rx=a0+1
            for x in xs[rx:rx+5]:
                v.zij((v.X>x)&(v.X<x+1)&(((v.Z>21)&(v.Z<22))|((v.Z>35)&(v.Z<36))),D4,d=1)
            for x in (xs[rx],xs[rx+4]):
                v.zij((v.X>x)&(v.X<x+1)&(v.Z>21)&(v.Z<36),D4,d=1)
            gx0,gx1=xs[rx+1],xs[rx+3]+1
            v.zij((v.X>gx0)&(v.X<gx1)&(v.Z>22)&(v.Z<35),v.ruis(),d=1)
            for x,z in ((gx0,22),(gx0,34),(gx1-1,22),(gx1-1,34)):   # ronde hoeken
                v.zij((v.X>x)&(v.X<x+1)&(v.Z>z)&(v.Z<z+1),D4,d=1)
        if laad: open_deur(v,x0,x1,8.4,39.6)
    # kasten op het dak: hoog en schuin achter de cabine, naar achteren steeds lager
    if kop:
        dakkast(m,150,174,54,12.6,4); dakkast(m,133,146,52,10); dakkast(m,119,129,51,11); dakkast(m,99,108,51,10); dakkast(m,66,92,50.6,11); dakkast(m,23,43,50,10)
        for s in (-1,1):      # twee ronde hoorns
            q=((np.arange(m.W)+.5-m.W/2-s*3.2)[None,:,None]**2+(Z-50.6)**2<7)&(X>180)&(X<185); m.o[q]=1; m.c[q]=D3; m.c[q&(X>183.8)]=GR2
        q=(np.abs(X-182)<2)&(Y<5)&(Z>46)&(Z<49); m.o[q]=1; m.c[q]=D3
    elif panto:
        q=((X<32)|(X>L-32))&(Y<13)&(Z>46)&(Z<50); m.o[q]=1; m.c[q]=(80,84,88); pantograaf(m,0,50)
        x=X-(L-31); q=(x>1)&(x<29)&(Z>50)&(Z<52.4)&(((np.abs(Y-6)<1)&(Z>51))|((Y<7)&(Z>51)&((np.abs(x-3)<1)|(np.abs(x-27)<1)))|((np.abs(Y-6)<1)&((np.abs(x-5)<1)|(np.abs(x-25)<1)))); m.o[q]=1; m.c[q]=GR3
        q=(x>3)&(x<27)&(np.abs(Y-np.interp(x,[3,27],[4.5,1]))<.9)&(Z>52)&(Z<53.4); m.o[q]=1; m.c[q]=GR2; q=(np.abs(x-4)<1)&(Y<11)&(Z>53)&(Z<54.4); m.o[q]=1; m.c[q]=D4
        dakkast(m,36,54,52,11); dakkast(m,59,90,51,12); dakkast(m,94,103,51.6,9); q=((X-122)/9)**2+(Y/9)**2+((Z-47)/4.6)**2<1; q&=Z>46; m.o[q]=1; m.c[q]=GR3; m.c[q&((X.astype(int)%3)==0)]=D2
    else: dakkast(m,69,99,50.6,11)
    if kop:
        VX=L-60; F,H=v.YF,v.ZF; na=X>190
        m.c[m.o&na&(Z<44.5)]=W; m.c[m.o&na&(Z>np.interp(X,[190,197.6,204,207,212],[41.5,39.5,30.5,23.5,17.6]))]=GEEL
        # blauwe pijl die onder het zijraam in het wit loopt, met een witte lijn erboven
        lijn=np.interp(v.X,[172,199.5],[39.6,22]); v.zij((v.X>=189)&(v.X<199.5)&(v.Z<lijn)&(v.Z>11+(v.X-190)*1.12),BL,maxy=20)
        v.zij((v.X>176)&(v.X<192)&(v.Z>lijn)&(v.Z<40),ZW,maxy=20); v.zij((v.X>172)&(v.X<199.5)&(np.abs(v.Z-lijn)<1.15),W,maxy=20)
        # zijraam van de cabine
        g=lambda o:(v.X>190+o)&(v.X<203.6-o)&(v.Z>np.interp(v.X,[190,201,203.6],[30.6,24,24])+o)&(v.Z<np.interp(v.X,[190,197,203.6],[39.8,37.8,27])-o); v.zij(g(0),ZW,maxy=20); v.zij(g(1.2),v.ruis(),maxy=20)
        # cabinedeur met hoog smal raam en twee handstangen
        v.band(180.6,189.6,11.4,39.4,(16,48,140),d=1); v.zij((v.X>181.4)&(v.X<188.8)&(v.Z>12.2)&(v.Z<np.minimum(38.6,lijn-1.2)),BL,d=1); v.raam(182.2,187.2,27,38.4,rand=D4)
        for x in (179.6,190.2): v.band(x-.6,x+.6,11,33,GR1,d=1)
        # donkergrijze schort: loopt van de deur schuin omhoog naar de neus
        v.zij((v.X>=190)&(v.X<203)&(v.Z>8)&(v.Z<10.4),GEEL,maxy=20)
        m.c[m.o&(X>187)&(Z<np.interp(X+(Y/20.6)**3*4,[187,192,202,212],[8,8.2,9.4,15.4]))]=SK
        v.voor((H>18.4)&(H<45)&(F<np.interp(H,[18.4,24,30,45],[11,16.6,18.6,18.6])),GEEL,vanaf=VX,d=4)
        # voorkant: voorruit, donkere kap met frontsein, gele bogen blijven aan weerszijden staan
        r_=np.interp(H,[23,44],[12,15]); on=24.6-1.6*np.exp(-(F/8)**2); v.voor((H>43)&(F<15),(60,64,72),vanaf=VX,d=6); m.c[m.o&(X>188)&(Z>44)&(Y<15)]=(60,64,72)
        v.voor((H>on)&(H<44)&(F<r_),ZW,vanaf=VX); v.voor((H>on+1.6)&(H<38.6)&(F<r_-1.4),RUIT,vanaf=VX); v.voor((H>36.6)&(H<38.4)&(F<11),(110,130,156),vanaf=VX); v.voor((H>39.6)&(H<42.6)&(F<9),(236,140,30),vanaf=VX)
        v.voor((H>45)&(H<47.6)&(F<5),ZW,vanaf=VX,d=2); v.voor((H>45.6)&(H<47.2)&(F<1.8),LAMP,vanaf=VX,d=2)
        k=m.o&(X>L-24)&(X>fr-4)&(((Y-13.6)/4.6)**2+((Z-21.4-(Y-13.6)*.3)/3.4)**2<1); m.c[k]=ZW; lichten(v,20,11.4,14.2,h=2.8)
        v.voor((H>20.4)&(H<22)&(F<3.6),BL,vanaf=VX,d=1)
        v.voor((H>5.6)&(H<16)&(F<9.4),D4); v.voor((H>9.6)&(H<14.4)&(F<4.4),GR3); q=(X>L-5)&(Y<2.2)&(Z>10)&(Z<13.6); m.o[q]=1; m.c[q]=GR2
    eind_wand(m,v,kop)
    if kop: jakobs(m,False); plak(m,'BR_460_middle_ODEG',10,54,0,10,137,spiegel=True,kl=lichter)
    else: jakobs(m,False,lichter if deel=='mid4' else None); jakobs(m,True,None if panto else lichter)
    return m.prep()

def ns_logo(v,xm,kl,hb=22,z0=12.5,z1=36.5,dik=2.1):
    """groot NS-logo als doorlopende lijn, nagetekend van foto's van de 3314; xm = midden, hb = halve breedte. Van beide kanten gezien goed leesbaar."""
    P=[(-.27,0),(-1,.52),(-.62,1),(-.1,1),(.27,0),(.62,0),(1,.48),(.62,1)]; P=[(a*hb,z0+b*(z1-z0)) for a,b in P]
    def masker(X):
        q=np.zeros_like(X,bool)
        for (a,b),(c,d) in zip(P,P[1:]):
            t=np.clip(((X-a)*(c-a)+(v.Z-b)*(d-b))/((c-a)**2+(d-b)**2),0,1); q|=np.hypot(X-a-t*(c-a),v.Z-b-t*(d-b))<dik
        return q&(v.Z>z0-dik+.6)&(v.Z<z1+dik-.6)
    v.zij((masker(v.X-xm),masker(xm-v.X)),kl,d=1)
def icng(deel,laad=False,panto=False,stijl=1):
    """ICNG (Alstom Coradia Stream), opgemeten van de zijtekeningen op Railwiki (vijfdelig 109,4 m, achtdelig 164,9 m). Kleuren naar foto's van 3226 (stijl 1, 2023) en 3314 (stijl 2, 2024).
    kop: 23,5 m, motordraaistel onder de cabine. mid: 18,2 m, jakobsdraaistel aan beide kanten. ein en twd: 21,2 m, naast de deling in het midden van de trein, met een gewoon draaistel aan de lage x-kant
    en een jakobsdraaistel aan de hoge kant; ein heeft een deur per kant, twd twee. Met panto is mid de bak H/E en twd de bak C2."""
    kop=deel=='kop'; deling=deel in ('ein','twd'); m=Model(L=230 if kop else 214 if deling else 184); X,Y,Z=grid(m); L=m.L; BL=(0,52,160); ZW=(28,34,44); GY=(76,84,100); RUIT=(44,60,88); oud_=stijl==1
    # kast: rechte zijwand, neus loopt van de koppeling schuin naar het dak
    hw=20.6-glad((Z-37)/11)**2*7; top=48-(Y/20.6)**3*5; t=glad((Z-16)/33)
    fr=L-1.5-t**1.25*32-(Y/20.6)**3*(8+2*t)-glad((12-Z)/8)*3 if kop else np.full_like(X,L)
    bo=((X>9)&(X<56) if deling else X<24)|((X>152)&(X<200) if kop else X>L-24); z0=np.where(bo,10,5.5); body=(Y<hw)&(Z<top)&(Z>z0)&(X<fr); m.o[body]=1; m.c[body]=GEEL; v=V(m,9)
    dak=body&((Z>43.5)|((Y<hw-3)&(Z>39))); m.c[dak]=GY if oud_ else BL
    dr={'kop':[(125,143)],'mid':[(130,148)],'ein':[(160.5,179)],'twd':[(66.8,85),(160.5,179)]}[deel]
    wi={'kop':[(7,28),(34.5,52),(57,74.5),(80,97.5),(102.5,120)],'mid':[(8,30),(36,54),(59,77),(82,96 if panto else 100)]+([] if panto else [(105,123)])+[(154,176)],
        'ein':[(8,30),(37.5,60),(66,84),(89.5,107.5),(113,131),(136.5,154.5),(185.5,207.5)],'twd':[(8,30),(37.5,60),(89.5,107.5),(113,131),(136.5,154.5),(185.5,207.5)]}[deel]
    klein=[(147.5,162),(167,181)] if kop else []; bord={'kop':(82,95),'mid':(83,96)}.get(deel,(116,129))
    if oud_:
        v.zij((v.Z>39.4)&(v.Z<44.5)&(v.X<(L-40 if kop else L)),BL,waar=is_(GEEL))
        onder=18.4+glad((v.X-164)/22)**1.6*7 if kop else np.full_like(v.X,18.4); v.zij((v.Z>onder)&(v.Z<34.6)&(v.X<(188 if kop else L)),BL,waar=is_(GEEL))
        v.band(0,196 if kop else L,5,10,GR3,waar=is_(GEEL))
    else:
        if kop:      # blauw zakt achter de cabine schuin omlaag en loopt om de voorruit heen
            m.c[m.o&(Z>np.interp(X,[166,190,L],[43.5,29,28]))&(X>166)]=BL
        v.zij((v.Z>8)&(v.Z<12-(glad((v.X-144)/8)*5 if kop else 0)),BL,waar=is_(GEEL)); v.band(0,196 if kop else L,5,8,D2)
        ns_logo(v,{'kop':168,'mid':79,'ein':110}.get(deel,122),WIT,hb=22 if kop else 24)
    for a,b in wi: v.raam(a,b,19.4,33.4)
    for a,b in klein: v.raam(a,b,22.6,33.4)
    v.band(*bord,36,38.8,D4,d=1); v.band(bord[0]+2,bord[1]-2,36.8,38,(228,144,32),d=1)
    # enkele deuren van 1,6 m met een ruit in het midden
    K=GEEL if oud_ else BL
    for a,b in dr:
        v.band(a,b,9,39.4,D4 if oud_ else (12,36,110)); v.band(a+1.4,b-1.4,10,38.2,K); v.raam((a+b)/2-4,(a+b)/2+4,20.5,34.5,rand=D3)
        if laad: open_deur(v,a,b,9,39.4)
    if deel=='mid' and panto: v.band(100,110,10,33.6,(196,150,0) if not oud_ else (20,40,120),d=1); v.band(101,109,11,32.6,GEEL if not oud_ else BL,d=1,waar=is_((196,150,0),(20,40,120)))      # luik naast het toilet
    # dak: lange rij apparatuur; op de middenbakken met stroomafnemers staat die ertussen
    kl=lambda c:np.clip(c*1.1+8,0,235); n='BR_460_front_ODEG'
    if panto:      # een stroomafnemer omhoog, een omlaag
        if deling: plak(m,n,5,75,45,67,L-74,ymax=17,kl=kl,spiegel=True); plak(m,n,95,165,45,54,66,ymax=17,kl=kl); x=X-32
        else: plak(m,n,5,75,45,67,4,ymax=17,kl=kl); plak(m,n,95,155,45,54,78,ymax=17,kl=kl); x=X-(L-38)
        q=(x>1)&(x<29)&(Z>45)&(Z<50)&(((np.abs(Y-6)<1)&(Z>48))|((Y<7)&(Z>48)&((np.abs(x-3)<1)|(np.abs(x-27)<1)))|((np.abs(Y-6)<1)&((np.abs(x-5)<1)|(np.abs(x-25)<1)))); m.o[q]=1; m.c[q]=GR3
        q=(x>3)&(x<27)&(np.abs(Y-np.interp(x,[3,27],[4.5,1]))<.9)&(Z>50)&(Z<51.4); m.o[q]=1; m.c[q]=GR2; q=(np.abs(x-4)<1)&(Y<11)&(Z>51)&(Z<52.4); m.o[q]=1; m.c[q]=D4
    else:
        for x in {'kop':(8,90),'mid':(14,98)}.get(deel,(26,122)): plak(m,n,95,165,45,54,x,ymax=17,kl=kl)
    if kop:
        VX=L-60; F,H=v.YF,v.ZF
        if oud_: m.c[m.o&(X>L-46)&(X<fr+1)&(Z>39)]=GEEL
        k=m.o&(X>L-46)&(X<L-34)&(Z>44)&(Y>4)&(Y<12)&((Y.astype(int)%3)==0); m.c[k]=D2                      # roosters boven de voorruit
        # cabinedeur en zijruit
        v.band(190,198.4,10.5,39,D4 if oud_ else (12,36,110),d=2); v.band(191,197.4,11.4,38.2,K if oud_ else GEEL,d=2); v.zij((v.X>191)&(v.X<197.4)&(v.Z>28)&(v.Z<38.2),K,d=2); v.raam(192.2,196.4,27,36.6,rand=D3)
        p=lambda o:(v.X>200+o)&(v.Z>28+o*.8)&(v.Z<41-o)&(v.Z<54-(v.X-200)*.72-o); 
        if oud_: v.zij(p(0),ZW,maxy=11.5); v.zij(p(1.3),v.ruis(),maxy=9)
        else:      # klein driehoekig raam met blauw eromheen
            v.zij(p(-1),BL,maxy=9); v.zij(p(1)&(v.Z>30.4),ZW,maxy=4.6); v.zij(p(2.2)&(v.Z>31.6),v.ruis(),maxy=4.6)
        # voorruit; onderrand zakt naar het midden, zoals op de foto van 3203
        r_=(16.6 if oud_ else 14.6)-(H-25)*.10; on=26.2-3.4*np.exp(-(F/9)**2); v.voor((H>on)&(H<44.6)&(F<r_),ZW,vanaf=VX); v.voor((H>on+2.6)&(H<41)&(F<r_-1.8),RUIT,vanaf=VX); v.voor((H>38)&(H<40.2)&(F<10.5),(110,130,156),vanaf=VX); v.voor((H>41.4)&(H<43.4)&(F<7),(236,170,30),vanaf=VX)
        v.voor((H>45.2)&(F<3.4),ZW,vanaf=VX,d=2); v.voor((H>45.8)&(F<2),LAMP,vanaf=VX,d=2)
        # koplampen in donkere druppels
        k=m.o&(Y>9)&(Z>17.4-(Y<12)*0)&(Z<24.4)&(X>fr-4)&(X>L-24)&(((Y-14.5)/6.4)**2+((Z-20.8-(Y-14.5)*.12)/3.6)**2<1); m.c[k]=ZW; lichten(v,19.6,11.6,15,h=2.8)
        v.voor((H>7.5)&(H<17)&(F<9.6),D4); v.voor((H>10)&(H<14.4)&(F<3.6),GR3); v.voor((H<7),D3,d=4); q=(X>L-5)&(Y<2.2)&(Z>10)&(Z<13.6); m.o[q]=1; m.c[q]=GR2
        v.voor((H>18.8)&(H<20.6)&(F<3.4),D3 if oud_ else BL,d=1,vanaf=VX)
        if oud_: v.nslogo(199,16)
    elif oud_: v.nslogo({'mid':81,'ein':103}.get(deel,115),11)
    eind_wand(m,v,kop)
    # draaistellen (na de eindwand, zodat het raam van het jakobsdraaistel doorloopt naar de volgende bak): asafstand 2,7 m onder de overgangen, 2,4 m bij de gewone; motordraaistellen lichter
    b_='BR_460_middle_ODEG'
    if kop: jakobs(m,False); plak(m,b_,10,54,0,10,154,spiegel=True,kl=lichter)
    elif deling: jakobs(m,True); plak(m,b_,10,54,0,10,10,kl=None if panto else lichter)      # C2 heeft hier een loopdraaistel
    else: jakobs(m,False); jakobs(m,True)
    return m.prep()

def ns1600(laad=False):
    """'neus-cassé'-kast op het onderstel en met de stroomafnemers van de TRAXX"""
    m=load(D+'BR_185_2.vox',L=1); o_,c_=m.o.copy(),m.c.copy(); houd(m,np.r_[0:90,108:198]); on=np.r_[0:19,27:98,100:171,179:198]; m.o[:,:,:10]=o_[on][:,:,:10]; m.c[:,:,:10]=c_[on][:,:,:10]      # draaistellen 9,69 m uit elkaar
    X,Y,Z=grid(m); L=m.L; oud=m.o.copy(); GY=(68,74,84)
    weg=(Z>10.5)&(Z<49.6); m.o[weg]=False; m.o[(X<36)&(X>14)&(Z<9)&(Y<17)&(Y>30)]=False
    af=np.minimum(X,L-X)-13.5                                             # afstand vanaf de bufferbalk
    neus=np.where(Z<27,0.5+glad((14-Z)/8)*0+glad((27-Z)/14)*1.8,np.where(Z<30,(Z-27)*2.3+.5,7.2-(Z-30)*.36))+(Y/20.5)**5*3
    dak=Z>45.5; neus=np.where(dak,neus-1.2+(Z-45.5)*1.2,neus)
    hw=20.4-glad((Z-44)/7)**1.6*7; m.c[m.o&rood(m.c)&(Z<20)]=(56,60,68); body=(Y<hw)&(Z>9.5)&(Z<50.6-(Y/20.4)**3*2.5)&(af>neus); m.o[body]=1; m.c[body]=GEEL; v=V(m,11); dx=np.abs(v.X-L/2); DX=np.abs(X-L/2)
    m.c[body&((Z>45.2)|((Y<hw-3)&(Z>42)))]=GY; m.c[body&(Z<15)]=GY
    v.zij((dx<48)&(v.Z>26)&(v.Z<42.5),(44,46,50),d=2); g=((v.X.astype(int)%4)==0); v.zij((dx<47)&(v.Z>27)&(v.Z<41.5)&g,(74,78,84),d=1); v.zij((dx<48.5)&(v.Z>42.4)&(v.Z<43.4),(196,150,0),d=1)
    for s in (-1,1):
        x=L/2+s*57; v.band(x-5,x+5,14.5,43,(196,150,0),d=1); v.band(x-4,x+4,15.5,42,GEEL,d=1); v.raam(x-3.5,x+3.5,30,41); x=L/2+s*67.5; v.raam(x-4.5,x+4.5,30.5,41.5)
    v.tekst('1601',60 if False else L//2+22,18,D3); v.nslogo(L//2-50,17); v.band(L/2-10,L/2+10,20.4,21.4,(196,150,0),d=1)
    v.band(24,L-24,11,13,(96,102,114),d=1,waar=is_(GY))
    for a in (False,True):
        k=lambda c,kl,d=2:v.voor(c,kl,d=d,vanaf=L-34,achter=a)
        k((v.ZF>29.5)&(v.ZF<44.5)&(v.YF<18.5),D4,3); 
        k((v.ZF>31)&(v.ZF<43)&(v.YF<17)&(v.YF>.9),(44,56,84)); k((v.ZF>40)&(v.ZF<42)&(v.YF<16)&(v.YF>2),(96,112,140)); k((v.ZF>44.5)&(v.ZF<46.5),GY)
        k((v.ZF>19)&(v.ZF<23.6)&(v.YF>9)&(v.YF<17.5),D3); k((v.ZF>20)&(v.ZF<22.6)&(v.YF>14)&(v.YF<16.6),LAMP); k((v.ZF>20)&(v.ZF<22.6)&(v.YF>10)&(v.YF<12.6),(212,212,180)); k((v.ZF>25)&(v.ZF<27.6)&(v.YF<1.6),LAMP); k((v.ZF>19.4)&(v.ZF<21)&(v.YF<5),D3)
        k((v.ZF>14)&(v.ZF<15.2),(196,150,0),1)
    return m.prep()

def voorkant(m,mask,kl,d=2,vanaf=180):
    """als V.voor, maar mask[y,z] met de echte y: voor tekst en cijfers die niet gespiegeld mogen worden"""
    o=m.o; x=m.L-1-o[::-1].argmax(0); q=np.argwhere(mask&o.any(0)&(x>vanaf))
    for y,z in q:
        for i in range(d):
            if o[x[y,z]-i,y,z]: m.c[x[y,z]-i,y,z]=kl
def voortekst(m,t,z,kl,d=2):
    """tekst in 3x5 letters midden op de neus, leesbaar voor wie tegen de trein aankijkt"""
    q=np.zeros((m.W,m.H),bool); b=len(t)*4-1; y=m.W//2+b//2
    for ch in t:
        for r,g in enumerate(FONT.get(ch,(0,)*5)):
            for k in range(3):
                if g>>(2-k)&1: q[y-k,z+4-r]=1
        y-=4
    voorkant(m,q,kl,d)

def grijs(c):
    """dakapparatuur van GETS in de grijstinten van het echte dak"""
    l=c.mean(-1,keepdims=True); return np.clip(l*.66+62,0,196)*np.array([1,.99,.96])

def am08(deel,laad=False):
    """NMBS AM08 (Siemens Desiro ML). Verdeling van bakken, deuren en ramen naar de plattegrond en het zijaanzicht in het Desiro-blad van de NMBS (79,9 m, 146,8 t),
    hoogtes, kleuren en kop naar foto's van 08049 en 08052. Kop- en middenbak zijn vrijwel even lang, dus allebei 230 voxels. De neus volgt het Desiro ML-model van GETS (BR 460), net als de dakapparatuur van de kopbak."""
    kop=deel!='mid'; m=Model(); X,Y,Z=grid(m); L=m.L
    GR=(208,208,208); LICHT=(212,212,212); BLW=(20,28,96); KAP=(76,78,82); NEUS=(128,130,132); PLAAT=(116,116,112); RUIT=(56,68,92); SK=(112,112,110); RD=(224,40,16)
    hw=19.8-glad((Z-38.5)/8.5)*5.6; top=np.where(Y<13,45.6,47.4)
    hoek=glad((Y-11)/8.6)**2.1*9.6      # vlakke voorkant met korte ronde hoeken
    fr=np.interp(Z,[3,7,10,14,17,20,23,26,29,32,35,38,41,44,47,49.6],[217,219,220.5,222.5,224,224.4,224,223,221.2,219.4,217.6,215.8,213.4,210.4,206.4,201])-hoek if kop else np.full_like(X,L)
    if kop: top=np.where((X>196)&(Y<15.5),49.8-(Y/15.5)**2*2.4,top)      # dichte kap boven de cabine
    z0=np.where((X<46)|((X>L-46)&(not kop)),9.4,7.4)
    if kop: z0=np.where(X>208,3.6+(Y/20)**3*2,np.where(X>162,9.4,z0))
    body=(Y<hw)&(Z<top)&(Z>z0)&(X<fr); m.o[body]=1; m.c[body]=GR; v=V(m,23)
    m.c[body&(Z>39)&(Y>13)]=LICHT; m.c[body&(Z>44)&(Y<13)]=PLAAT; m.c[body&(Z>46)&(Y<14.4)&(Y>12.6)]=GR3
    v.zij((v.Z>7)&(v.Z<12.4)&(v.X>3)&(v.X<(213 if kop else L-3)),BLW)
    def deur(a,b):      # twee rode deurbladen met elk een smal hoog raam, lichte goot erboven
        xs=[x for x in range(L) if a<x+.5<b]; n=len(xs); x0,x1=xs[0],xs[-1]+1; h=n//2
        v.band(x0+.1,x1-.1,8.9,39,RD,d=3); v.zij((v.X>xs[h])&(v.X<xs[h]+1)&(v.Z>9)&(v.Z<39),(96,16,8),d=1)
        for c in (h//2,h+1+h//2):
            v.zij((v.X>xs[c-1])&(v.X<xs[c+1]+1)&(v.Z>19.9)&(v.Z<36.1)&~((v.X<xs[c-1]+1)&((v.Z<21)|(v.Z>35)))&~((v.X>xs[c+1])&((v.Z<21)|(v.Z>35))),D4,d=1)
            v.zij((v.X>xs[c])&(v.X<xs[c]+1)&(v.Z>21)&(v.Z<35),v.ruis(),d=1)
        v.band(x0-1.9,x1+1.9,39,40,(244,244,244),d=1)
        if laad: open_deur(v,x0,x1,8.9,39)
    def ramen(a,b,n,z1=18,z2=33.6):      # zwarte band met n ruiten
        v.raam(a,b,z1,z2); s=(b-a)/n; v.band(a+1,b-1,z1+1,z2-1,D4)
        for i in range(n): v.raam(round(a+i*s),round(a+(i+1)*s),z1,z2)
    def logo(xm,z):      # ovaal met de B van de NMBS
        q=np.zeros((L,m.H),bool)
        for r,t in enumerate(('..###..','.#...#.','#.##..#','#.#.#.#','#.##..#','#.#.#.#','#.##..#','.#...#.','..###..')):
            for i,ch in enumerate(t): q[xm-3+i,z+8-r]=ch=='#'
        sp=np.zeros_like(q); sp[xm-3:xm+4]=q[xm-3:xm+4][::-1]; v.zij((q,sp),D1,d=1)
    if kop:
        ramen(6,47,2); deur(53,68); ramen(74,146,4); deur(152,167); ramen(174,190,1,18,34.6); v.band(175,189,30,31,D4,d=1)
        v.band(168,193,36.2,38,GEEL,d=1)      # gele streep boven de eerste klas
        v.tekst('2',148,28,GR2); v.tekst('1',169,28,GR2); v.tekst('2',49,28,GR2)
    else:
        for a,b in ((5,46),(184,225)): ramen(a,b,2)
        deur(53,68); deur(162,177); ramen(75,155,4)
        for x in (49,71,157,179): v.tekst('2',x,28,GR2)
    if kop:
        VX=L-40; F,H=v.YF,v.ZF
        # zijruit van de cabine: recht van achteren, naar voren in een lage punt
        q=(v.X>194)&(v.Z<34.8)&(v.Z>np.interp(v.X,[194,198,214],[26,25,18.6]))&(v.X<np.interp(v.Z,[18,26,35],[213.8,209.6,202.6]))
        v.zij(q,D4,maxy=20); v.zij((v.X>195.6)&(v.X<200.6)&(v.Z>26.6)&(v.Z<33.6),v.ruis(),maxy=20)
        logo(201,13)
        # donkergrijze neus: de grens loopt achter de cabine van het dak in een boog naar beneden
        grens=np.interp(Z,[3,8,14,19,27,35,40,44,47],[211,212.4,214.4,215,210.8,203.8,200.6,199,198]); neus=m.o&(X>grens); m.c[neus]=NEUS
        m.c[m.o&(X>196)&(Z>44.6)&(Y<15)]=KAP; m.c[m.o&(X>203)&(Z>46)]=KAP
        # geel: twee flanken naast de ruit en het paneel eronder
        b_=12.6-glad((H-34)/13)*2.6
        m.c[neus&(X>np.maximum(fr+hoek-6.4,grens+3.4))&(Z>20.6)&(Z<48.4)&(Y>9)]=GEEL
        v.voor((H>17.4)&(H<28)&(F<14.4),GEEL,vanaf=VX,d=3)
        v.voor((H>27.4)&(H<47.6)&(F<b_),D4,vanaf=VX,d=3); v.voor((H>28.8)&(H<38.6)&(F<b_-1.4),RUIT,vanaf=VX,d=2); v.voor((H>37.4)&(H<38.6)&(F<b_-1.4),(148,156,164),vanaf=VX,d=2)
        v.voor((H>41)&(H<43.4)&(F<7),(232,112,28),vanaf=VX,d=2); v.voor((H>46)&(H<48.2)&(F<1.6),LAMP,vanaf=VX,d=2)
        v.voor((((F)/2.2)**2+((H-25.6)/1.5)**2<1),GR3,vanaf=VX,d=1)
        # koplampen in een donkere kast, daaronder grijs met geribbelde botskasten en een donkere koppelingsopening
        v.voor((H<17.6)&(F<20.4),SK,vanaf=VX-4,d=5)
        v.voor((H>17)&(H<21.6)&(F>6.4)&(F<14.6),D1,vanaf=VX,d=2)
        for c,k in ((12.4,LAMP),(8.6,GR1)): v.voor((((F-c)/1.5)**2+((H-19.2)/1.5)**2<1),k,vanaf=VX,d=2)
        v.voor((H>4.6)&(H<16.8)&(F<8.6),D5,vanaf=VX,d=4); v.voor((H>16)&(H<18)&(F<5),D3,vanaf=VX,d=2)
        for z in (6,8,10,12,14): v.voor((H>z)&(H<z+1)&(F>10)&(F<17),D2,vanaf=VX,d=2)
        v.voor((H>9.6)&(H<14)&(F<3.6),GR3,vanaf=VX,d=3); q=(X>L-8)&(Y<2.2)&(Z>10)&(Z<14); m.o[q]=1; m.c[q]=GR3
        # dak: kasten en stroomafnemer van de Desiro ML in GETS, in grijs
        plak(m,'BR_460_front_ODEG',0,204,45,67,0,ymax=14,kl=grijs); arm=m.o&(X<36)&(Z>54); m.c[arm]=D3; m.c[arm&(Z>63)]=D4
    else:
        for a in range(8,L-8,9): q=m.o&(np.abs(X-a)<.6)&(Y<12)&(Z>44.4); m.c[q]=(84,84,80)
        dakkast(m,92,154,54.6,12,schuin=4,kl=(96,96,92),top=(132,132,126)); k=m.o&(Z>52.8)&(Y<7)&(((X>100)&(X<116))|((X>130)&(X<146))); m.c[k]=(64,66,66); m.c[k&(X.astype(int)%4==0)]=(120,120,116)
        dakunit(m,58,80,51.4,10,fans=1,kl=(92,92,88),top=(124,124,120)); dakkast(m,170,186,49.4,8,schuin=1,kl=(84,84,82),top=(112,112,108))
        for a in (10,214): q=(np.abs(X-a)<5)&(Y<7)&(Z>45)&(Z<47.6)&(X.astype(int)%2==0); m.o[q]=1; m.c[q]=D2      # kabels bij de bakovergang
    eind_wand(m,v,kop)
    plak(m,'BR_460_middle_ODEG',10,54,0,10,2 if kop else 0,kl=lichter); plak(m,'BR_460_middle_ODEG',10,54,0,10,163 if kop else L-44,spiegel=True,kl=lichter)
    return m.prep()

def stempel(v,rijen,x,z,kl,d=1,half=None):
    """patroon van tekens (# = verf, o = halve tint) op beide zijkanten, van elke kant leesbaar; x = laagste voxel, z = onderste rij"""
    n=max(map(len,rijen))
    for teken,verf_ in (('#',kl),('o',half or kl)):
        R=np.zeros((v.m.L,v.m.H),bool); L=R.copy()
        for r,s in enumerate(rijen):
            for k,ch in enumerate(s):
                if ch==teken: R[x+k,z+len(rijen)-1-r]=1; L[x+n-1-k,z+len(rijen)-1-r]=1
        v.zij((R,L),verf_,d=d)
FIETS=('...##.....##.','....#....#...','....######...','....##..##...','.###.#.#.###.','#...#.#.#...#','#...#...#...#','#...#...#...#','.###.....###.')
CFLOGO=('.###.###.#.....#####','#....#...#....##oo##','#....##..#....#oo##.','#....#...#...##oo##.','.###.#...###.#####..')

def kiss(deel,laad=False,panto=False):
    """CFL 2300 (Stadler KISS, tweede serie met de groene fietsvlakken). Verdeling, hoogtes en kleuren opgemeten van de zijtekening van 2319; kopbak 223 voxels = 26,9 m, hoogte 58 voxels = 4,63 m.
    Voorkant en bovenkant naar foto's van 2316 en 2319. Aan het eind van de bakken ligt het dak lager; op de middenbak staan daar de stroomafnemers. Kleuren via palet_kiss.json."""
    kop=deel!='mid'; m=Model(); X,Y,Z=grid(m); L=m.L
    W=(216,216,216); RD=(196,0,0); DR=(128,0,0); GROEN=(92,156,52); GEELB=(252,196,0); DAKL=(184,184,184); DAKM=(168,168,168); RIB=(148,148,148); BAND=(68,76,92); ZILVER=(200,200,200); LIJST=(68,76,92); RUIT=(52,60,72); LAAG=(100,100,100)
    GLAS=((80,80,116),(100,100,136),(132,132,164)); LIJN=(200,200,200)
    hw=20.8-glad((Z-41)/17)**1.7*9.5; top=58-(Y/12.5)**2.6*3.6; e=28.5 if kop else 25
    laag=(X<e)|((X>L-e)&(not kop)); top=np.where(laag,np.where(Y>13.2,52.2,50),top)
    if not kop: top=np.where(laag&(Y>13.2)&(np.minimum(X,L-X)>17),49,top)      # naast de stroomafnemer is de rode rand lager
    fr=np.interp(Z,[3,8,11,16.5,22,27.4,32.8,38,43.6,47,50.8,53.5,55.3,57,58],[221,224,225,225.6,224.8,223.8,222.5,220.5,218,216,213,209.5,206,201.4,195])-glad((Y-8.5)/12.3)**2*9.5 if kop else np.full_like(X,L)
    z0=np.where(X<115,np.interp(X,[43.4,48.3],[10,3.4]),np.interp(X,[164.2,167.5,200,205.7,209],[3.4,10,11,7,3.4]) if kop else np.interp(L-X,[43.4,48.3],[10,3.4]))
    if kop: z0=np.where(X>209,np.interp(X,[212,214],[3.4,5.4])+(Y/20)**3*1.6,z0)
    body=(Y<hw)&(Z<top)&(Z>z0)&(X<fr); m.o[body]=1; m.c[body]=W; v=V(m,29)
    def glas():
        r=v.rng.random((L,m.H))
        for _ in range(3): r=(r+np.roll(r,1,0)+np.roll(r,-1,0)+np.roll(r,1,1)+np.roll(r,-1,1)+np.roll(r,(1,1),(0,1)))/6
        r=(r.argsort(axis=None).argsort().reshape(r.shape))/r.size; return np.where((r<.3)[...,None],GLAS[0],np.where((r<.8)[...,None],GLAS[1],GLAS[2])).astype(np.float32)
    def ruit_(p,q,a,b,rand=D4,kl=None):      # raam met afgeronde hoeken: cellen p..q-1 en a..b-1
        k=(v.X>p)&(v.X<q)&(v.Z>a)&(v.Z<b); hk=(np.minimum(v.X-p,q-v.X)+np.minimum(v.Z-a,b-v.Z))<1.2
        v.zij(k&~hk,rand); v.zij((v.X>p+1)&(v.X<q-1)&(v.Z>a+1)&(v.Z<b-1),glas() if kl is None else kl)
    def dicht(a,b,z1,z2,kl,**k): v.zij((v.X>a)&(v.X<b)&(v.Z>z1)&(v.Z<z2),kl,**k)
    # dak lichtgrijs met ribbels in de lengte, rode band langs de dakrand, rode onderrand
    m.c[body&(Z>52)]=DAKL; hoog=body&(Z>52)&~laag
    for y in (3.5,7.5,11.5): m.c[hoog&(np.abs(Y-y)<.6)]=DAKM if y<11 else RIB
    m.c[body&laag&(Z>46)&(Y<13.2)]=LAAG
    m.c[body&(Z>46)&(Z<52.2)&(Y>11.4)]=RD; v.zij((v.Z>46)&(v.Z<52.2),RD,d=3)
    v.zij(v.Z<11,RD,d=3); dicht(167,213,10,12,W,d=3) if kop else None; m.c[body&(Z<5)&(Y<15)]=D2
    dicht(0,L,37,38,LIJN,d=1); dicht(0,L,41,42,LIJN,d=1)      # plaatnaden
    def unit(a,b,r0,r1,zijr):      # lichte dakkap met rooster aan het eind van het hoge dak, daaronder een rooster in de rode band
        q=body&~laag&(Z>52.2)&(X>a)&(X<b); m.c[q]=LIJN; m.c[q&((np.abs(X-a)<1)|(np.abs(X-b)<1))]=RIB
        q&=(X>r0)&(X<r1); m.c[q&(Y>4)]=(116,116,116); m.c[q&(Y>4)&(Z.astype(int)%2==0)]=D1
        v.zij((v.X>zijr[0])&(v.X<zijr[1])&(v.Z>46)&(v.Z<52.2),DR,d=1); v.zij((v.X>zijr[0])&(v.X<zijr[1])&(v.Z>47)&(v.Z<51)&(v.X.astype(int)%2==0),(92,0,0),d=1)
    if kop: unit(169.5,184.6,178,184,(175,185)); unit(28.5,44.7,29,35,(29,39))
    else:
        unit(25,41.8,25,32,(25,36)); unit(L-41.8,L-25,L-32,L-25,(L-36,L-25))
    def deur(x0):      # twee deurvleugels van 7 voxels met hoge ramen
        x1=x0+15; dicht(x0,x1,7,35,DR,d=3); dicht(x0+1,x0+7,8,34,RD,d=3); dicht(x0+8,x0+14,8,34,RD,d=3); dicht(x0+7,x0+8,8,34,(92,0,0),d=1)
        for a in (x0+1,x0+9): ruit_(a,a+5,15,32)
        dicht(x0,x1,5,6,D1,d=1)      # treeplank
        if laad: open_deur(v,x0,x1,5,35)
    def groen(a,b,fx): dicht(a,b,11,38,GROEN,d=2); stempel(v,FIETS,fx,27,WIT)
    def banden(a,b,rb,c,d_,ro):
        dicht(a,b,40,51,BAND,d=3); [ruit_(p,q,41,50) for p,q in rb]
        dicht(c,d_,14,26,BAND,d=2); [ruit_(p,q,15,25) for p,q in ro]
    def film(x): dicht(x,x+12,26,31,GR2,d=1); dicht(x+1,x+11,27,30,D5,d=1); stempel(v,('##.#####',),x+2,28,(252,136,0))      # bestemming
    def bordje(x): dicht(x,x+3,27,35,GR1,d=1); dicht(x,x+3,31,34,WIT,d=1); dicht(x,x+3,28,30,(40,96,184),d=1)      # bordje met klasse en fiets naast de deur
    def paneel(x): dicht(x,x+4,20,24,GR1,d=1); dicht(x+1,x+3,21,23,GR2,d=1)      # knoppen naast de deur
    if kop:
        groen(116,164,120)
        banden(60,154,((147,153),(128,139),(113,124),(104,110),(89,100),(74,85),(60,66)),71,143,((133,139),(120,131),(105,116),(90,101),(75,86)))
        deur(143); deur(56); film(76); bordje(160); bordje(51); paneel(160); paneel(50)
        ruit_(170,176,27,37,D3,(88,96,112)); ruit_(34,43,27,37,D3,(88,96,112))
        for p,q,a,b in ((189,198,18,37),(8,17,18,37)): dicht(p,q,a,b,GR2,d=1); dicht(p+1,q-1,a+1,b-1,W,d=1)
        dicht(191,196,20,35,GR1,d=1); v.zij((v.X>191)&(v.X<196)&(v.Z>20)&(v.Z<35)&(v.Z.astype(int)%2==0),GR2,d=1)      # rooster achter de cabine
        dicht(11,14,32,35,GR1,d=1); stempel(v,CFLOGO,168,19,RD,half=(212,52,52)); stempel(v,tuple(' '.join(f'{FONT[c][r]:03b}' for c in '2319').replace('1','#').replace('0','.') for r in range(5)),200,18,RD)
        dicht(133,135,12,13,(252,0,0),d=1); dicht(83,86,12,13,(252,0,0),d=1)
        dicht(8,21,47,51,DR,d=1); v.zij((v.X>8)&(v.X<21)&(v.Z>47)&(v.Z<51)&(v.X.astype(int)%2==0),RD,d=1)
    else:
        groen(47,101,83)
        banden(58,172,((58,65),(74,85),(89,101),(105,117),(120,126),(129,140),(145,156),(165,171)),69,161,((74,85),(89,101),(105,117),(120,126),(129,140),(145,156)))
        dicht(58,172,38,40,GEELB,d=2); deur(54); deur(161); film(105); bordje(50); bordje(178); paneel(48); paneel(178)
        for a,b in ((8,20),(24,36),(194,206),(210,222)): ruit_(a,b,27,37)
        stempel(v,CFLOGO,20,19,RD,half=(212,52,52)); dicht(76,79,12,13,(252,0,0),d=1); dicht(146,149,12,13,(252,0,0),d=1)
    if kop:
        VX=L-46; F,H=v.YF,v.ZF
        # zijruit cabine: donkere lijst, voorkant loopt schuin mee met de neus, twee ruiten
        voor_=np.interp(v.Z,[28,30,34,38,40.6],[219.6,220,219,216.8,213.6])
        k=(v.Z>28)&(v.Z<41)&(v.X>201)&(v.X<voor_); k&=~((v.X<202)&((v.Z<29)|(v.Z>40))); v.zij(k,D3,maxy=21)
        v.zij((v.Z>30)&(v.Z<39)&(v.X>203)&(v.X<208),glas(),maxy=21); v.zij((v.Z>30)&(v.Z<38)&(v.X>211)&(v.X<voor_-2),glas(),maxy=21)
        # smalle zilveren boog langs de voorkant, daarachter de rode boog die boven overloopt in de rode dakband
        zil=np.interp(Z,[25,27.8,34.3,39.6,45.5,50.2,52.3,58],[226,224.6,220.9,217.5,213.7,209,204.4,196]); wit=np.interp(Z,[2,8.5,10.9,14.8,20.7,26.6,32.5,37.9,42,44.9,46.3],[209,210,217.5,219.6,220.4,220.2,219.2,216.4,212.4,208.4,203])
        m.c[m.o&(X>wit)&(Z<52.2)]=RD; m.c[m.o&(X>zil)&(Z>25)]=ZILVER; m.c[m.o&(X>185)&(Z>52.2)&(X<=zil)]=ZILVER
        # voorruit in een donkere lijst die onderaan in een punt uitloopt
        b_=np.interp(H,[27,31,44,53,57],[12.6,12.6,11.2,8.6,7.6]); onderkant=27.2+F*.24
        v.voor((H>onderkant)&(H<58)&(F<b_),LIJST,vanaf=VX,d=3)
        v.voor((H>31)&(H<44)&(F<b_-1.3),RUIT,vanaf=VX,d=2); v.voor((H>41.6)&(H<43)&(F<b_-2.4),(108,116,132),vanaf=VX,d=2); v.voor((H>43.6)&(H<48)&(F<b_-1),D3,vanaf=VX,d=2)
        v.voor((H>44.8)&(H<47)&(F<7.4),(252,136,0),vanaf=VX,d=2); v.voor((H>49)&(H<52.6)&(F<5.2),(52,60,72),vanaf=VX,d=2)
        # rood paneel met CFL, koplampen, botskasten, koppeling
        v.voor((H>6)&(H<onderkant)&((F<16.6)|(H<11)),RD,vanaf=VX,d=3)
        voortekst(m,'CFL',21,WIT)
        v.voor((H>17.6)&(H<21.6)&(F>9.4)&(F<17),D4,vanaf=VX,d=2); v.voor((H>18.4)&(H<20.8)&(F>10.2)&(F<12.4),LAMP,vanaf=VX,d=2); v.voor((H>18.4)&(H<20.8)&(F>13.4)&(F<15.6),LAMP,vanaf=VX,d=2)
        v.voor((H>7.6)&(H<14.6)&(F>10.6)&(F<16.6),GR3,vanaf=VX,d=2)
        for z in (9,11,13): v.voor((H>z)&(H<z+1)&(F>10.6)&(F<16.6),D3,vanaf=VX,d=2)
        v.voor((H>5)&(H<16)&(F<8.6),D5,vanaf=VX,d=4); v.voor((H<6.4)&(F<20.4),D3,vanaf=VX,d=5); v.voor((H>9.6)&(H<14.4)&(F<3.6),GR3,vanaf=VX,d=3)
        q=(X>L-7)&(Y<2.2)&(Z>10)&(Z<14); m.o[q]=1; m.c[q]=GR3
        m.c[m.o&(X>190)&(X<206)&(Z>54)&(Y<8.4)]=(132,132,132)      # cabinedak, met de tyfoons
        for s in (-3.4,0,3.4):
            q=(X>199)&(X<204)&(np.abs(np.arange(m.W)+.5-m.W/2-s)[None,:,None]<1.1)&(Z>55)&(Z<59.4); m.o[q]=1; m.c[q]=D2
        q=((X-7)**2+(Z-52)**2<9.6)&(Y<10)&(Z>49); m.o[q]=1; m.c[q]=(108,116,132); m.c[q&(Y.astype(int)%3==0)]=(88,96,112)      # kabelhaspel aan het bakeind
        q=(X>13)&(X<26)&(Y<8)&(Z>49)&(Z<51.6); m.o[q]=1; m.c[q]=(132,132,132); m.c[q&(X.astype(int)%4==0)]=D1
    else:
        pantograaf(m,-5,50) if panto else None; panto_dicht(m,L-25.5,51)
    eind_wand(m,v,kop)
    don=lambda c: np.where(c.min(-1,keepdims=True)>120,72,c)      # geen lichte bakdelen van het GETS-model meenemen
    plak(m,'BR_4110_middle1',5,47,0,9,5,kl=don); plak(m,'BR_4110_middle1',5,50,0,9,161 if kop else L-50,spiegel=True,kl=don)
    return m.prep()
