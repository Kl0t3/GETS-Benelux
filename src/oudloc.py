"""Historische locomotieven (1920-1963). Stoomlocs op basis van GETS-modellen (GPL v2); type 12 en de elektrische/diesellocs zelf gemaakt."""
from verf import *; from eigen import bron,grid,plak,glad; from oud import panto,buffers,ventil,DG,DG2,CR,GOUD; from hergebruik import D,houd,rek
BORD=(88,4,16); ZW=(32,32,32)
def wielen(m,xs,r=5.2,kl=D1,y0=14,y1=17.4,rand=D4,frame=D3,zf=(5,9)):
    X,Y,Z=grid(m)
    for x in xs:
        d=(X-x)**2+(Z-r)**2; q=(d<r*r)&(Y>y0)&(Y<y1); m.o[q]=1; m.c[q]=rand; m.c[q&(d<(r-1.3)**2)]=kl; m.c[q&(d<2.2)]=GR2
    if frame:
        a,b=min(xs)-r-1,max(xs)+r+1; q=(X>a)&(X<b)&(Y>y1)&(Y<19.4)&(Z>zf[0])&(Z<zf[1]); m.o[q]=1; m.c[q]=frame
        for x in xs: q=(np.abs(X-x)<2)&(Y>18)&(Y<20.4)&(Z>r-2.2)&(Z<r+1.8); m.o[q]=1; m.c[q]=GR3
        q=(X>a+1)&(X<b-1)&(Y<y0)&(Z>3)&(Z<10); m.o[q]=1; m.c[q]=ZW
def ondervloer(m,a,b,z0=8.5,z1=13,kl=D3,hw=19):
    X,Y,Z=grid(m); q=(X>a)&(X<b)&(Y<hw)&(Z>z0)&(Z<z1); m.o[q]=1; m.c[q]=kl
def schort(v,a,b): v.band(a,b,8,12.6,D3)
def leuning(m,x,z0,z1,y=19.6,kl=GR1): X,Y,Z=grid(m); q=(np.abs(X-x)<.6)&(np.abs(Y-y)<.7)&(Z>z0)&(Z<z1); m.o[q]=1; m.c[q]=kl
RUIT=(48,52,84)
def ns1200():
    """NS 1200 (1951), 18,085 m over de buffers. Indeling nagemeten op een zijfoto van 1251, neus en kleuren naar foto's van 1202"""
    L=180; C=L/2; m=Model(L=L); X,Y,Z=grid(m); v=V(m,21); K,K2,K3=(0,36,132),(0,24,108),(0,52,160); a=np.minimum(X,L-X); y=Y/19.8
    hw=19.8-glad((Z-42)/7.6)**2*5.4
    neus=(Z<41.6-y**5*2.4)&(a>6+glad((Z-34)/7.6)**2.2*3.2+y**4*5.4)
    kap=(Z<49.4-(Y/18)**3.4*2.6)&(a>np.interp(Z,[40,41.6,47.6,49.4],[20.4,21.4,25.6,29])+y**3*3.4)
    b=(Y<hw)&(Z>13)&(neus|kap); m.o[b]=1; m.c[b]=K; ondervloer(m,8,L-8,10,14,D3,18)
    m.c[b&(Z>47.4)&(Y<13)]=(68,76,92)
    A=np.minimum(v.X,L-v.X); zz=lambda q,kl,d=2,my=20:v.zij(q,kl,d=d,maxy=my)
    # schort tussen de draaistellen en op de hoeken
    s=(np.abs(X-C)<14+glad((Z-8)/6)*4)&(Y<19.6)&(Y>16)&(Z>7.6)&(Z<14); m.o[s]=1; m.c[s]=K2
    s=(a>5)&(a<9.6)&(Y<19.4)&(Z>7.6)&(Z<17); m.o[s]=1; m.c[s]=K2
    zz((v.Z>23)&(v.Z<25),CR); zz((v.Z>13)&(v.Z<14.2),K2,1)
    # zijruit met schuine voorkant, deur met treden en stangen
    w=lambda o:(A>21.6+o+(v.Z-38)*.42)&(A<35-o)&(v.Z>37.6+o)&(v.Z<46.8-o); zz(w(0),GR2); zz(w(1),RUIT); zz(w(1)&(np.abs(A-29.6)<.6),GR2)
    d=lambda o:(A>36.6+o)&(A<43.6-o)&(v.Z>13.6+o)&(v.Z<46-o); zz(d(0)&~d(.9),K2,1); zz((A>37.4)&(A<42.8)&(v.Z>14)&(v.Z<18.4),GR2,1)
    for x in (36,44.2): zz((np.abs(A-x)<.5)&(v.Z>15)&(v.Z<39)&~((v.Z>23)&(v.Z<25)),K3,1)
    # luchtroosters: boven een groot, eronder twee kleine met een luikje ertussen
    for p,q,z0,z1 in ((45,72,37,45),(45,55.6,30,36),(60.4,72,30,36)): r=(A>p)&(A<q)&(v.Z>z0)&(v.Z<z1); zz(r,GR3); zz(r&(A>p+1)&(A<q-1)&(v.Z>z0+1)&(v.Z<z1-1),D3); zz(r&(A>p+1)&(A<q-1)&(v.Z>z0+1)&(v.Z<z1-1)&(((A-p).astype(int)%2)==0),D1)
    zz((A>56.8)&(A<59.4)&(v.Z>31.4)&(v.Z<34.6),D4); zz((A>13.4)&(A<16)&(v.Z>32.6)&(v.Z<36),D4)
    v.tekst('1201',int(C)-7,28,CR); zz((np.abs(v.X-C)<8)&(v.Z>8.6)&(v.Z<13)&((np.abs((v.X-C)%5.4)<.9)),K3,1)
    for x in (20,45,74): zz((np.abs(A-x)<.5)&(v.Z>14)&(v.Z<23),K2,1)
    F,H=v.YF,v.ZF
    for ach in (False,True):
        k=lambda c,kl,d=2,vf=L-24:v.voor(c,kl,d=d,vanaf=vf,achter=ach)
        r=lambda o:(H>41.8+o)&(H<48-o)&(F<16-(H-42)*.45-o)&(F>.5+o*.5); k(r(0),K2,3,L-40); k(r(.8),RUIT,3,L-40)
        # bies zakt naar het midden, met een punt
        bg=24-8.6*np.exp(-(F/5.4)**1.35); k(np.abs(H-bg)<1.15+.7*np.exp(-F/3),CR,3)
        for q,z,rr in ((12.4,20.4,7.4),(11.6,36.6,4.2)): e=(F-q)**2+(H-z)**2; k(e<rr,K2); k(e<rr*.62,GR1); k(e<rr*.36,LAMP if z<30 else GR2)
        k((F<4.6)&(F>3.8)&(H>15)&(H<38),K2,1); k((F<2.4)&(H>31)&(H<37)&((H.astype(int)%2)==0),GR2,1); k((((F<4)&(np.abs(H-28.6)<1))|((F<1.4)&(np.abs(H-28.6)<2.6))),GOUD,1)
        e_=X if ach else L-X; q=(e_>4)&(e_<8)&(Y<19)&(Z>9.6)&(Z<15.4); m.o[q]=1; m.c[q]=ROOD; q=(np.abs(e_-5.4)<.6)&(np.abs(Y-6.6)<.6)&(Z>15)&(Z<39); m.o[q]=1; m.c[q]=K2
        q=m.o&(e_<9)&(Z>8)&(Z<14)&(Y<5); m.c[q]=D3; buffers(m,kl=D2,z=12.6,voor=not ach)
    relief(m,{K:(K2,K3)},licht=.42,donker=.76)
    draaistel(m,(20.6,44,67.5),6.6); draaistel(m,(L-67.5,L-44,L-20.6),6.6)
    q=(np.abs(X-C)<13)&(Y<15)&(Z>4)&(Z<12); m.o[q]=1; m.c[q]=D3
    q=(np.abs(X-C)<17)&(Y<6)&(Z>48)&(Z<50.6); m.o[q]=1; m.c[q]=D2; m.c[q&((X.astype(int)%4)==0)]=D1
    panto(m,35,h=16,basisz=48); panto(m,L-55,h=3,basisz=48); return m.prep()
def ns2200():
    """NS 2200 (1955), 14,01 m over de buffers. Cabine aan het uiteinde, smalle huif met loopplanken; naar foto's van 2225, 2278 en 2299"""
    L=148; m=Model(L=L); X,Y,Z=grid(m); v=V(m,22); K,K2,K3=(84,28,16),(64,20,8),(108,44,28)
    cab=(X>6+(Y/19.6)**4*2.4+glad((Z-44)/4)**2*1.6)&(X<29.6)&(Y<19.6-glad((Z-39)/9)**2.2*5.4)&(Z>16)&(Z<47.8-(Y/17.6)**2.4*3.6)
    huif=(X>29)&(X<141-(Y/14)**5*2-glad((Z-42)/4.4)**2*1.6)&(Y<14-glad((Z-40)/6)**2.2*4)&(Z>16)&(Z<46.2-(Y/14)**3*1.8)
    fr=(X>6)&(X<142)&(Y<19.8)&(Z>14.4)&(Z<18.4); b=cab|huif|fr; m.o[b]=1; m.c[b]=K; ondervloer(m,8,L-8,9.6,14.6,D4,17)
    m.c[cab&(Z>45)]=(100,96,96) if False else D1
    zz=lambda q,kl,d=2,my=20:v.zij(q,kl,d=d,maxy=my); hf=(v.X>30)&(v.X<140)
    # hoekschorten met treden
    for x0,x1 in ((6,17),(L-17,L-6)):
        q=(X>x0)&(X<x1)&(Y<19.8)&(Y>15.6)&(Z>6.4)&(Z<16)&((X-x0<np.interp(Z,[6,15],[7,11])) if x0<20 else (x1-X<np.interp(Z,[6,15],[7,11]))); m.o[q]=1; m.c[q]=K
        for z in (8.5,12): zz((v.X>x0+2.5)&(v.X<x1-3)&(np.abs(v.Z-z)<1),D4,1)
    zz((v.Z>16)&(v.Z<17)&(v.X>17)&(v.X<L-17),K2,1)
    # bies over de hele lengte, tweede korte bies met punt bij de neus
    zz((v.Z>27)&(v.Z<29)&(v.X>6)&(v.X<140),CR); zz((np.abs(v.Z-33)<1.05*np.clip((v.X-126)/6,0,1))&(v.X>126)&(v.X<141),CR)
    # roosters en kastdeuren
    for i in range(8):
        x=34+i*8.4; zz((v.X>x)&(v.X<x+6.6)&(v.Z>32)&(v.Z<41)&(((v.X-x).astype(int)%2)==0),(32,4,0),1); zz((v.X>x)&(v.X<x+6.6)&(np.abs(v.Z-36.5)<.6),K3,1)
        if i in (2,3): zz((v.X>x)&(v.X<x+6.6)&(v.Z>19)&(v.Z<26)&(((v.X-x).astype(int)%3)<2),K2,1)
    for x in (33,49.8,66.6,83.4,101,112,123,132): zz((np.abs(v.X-x)<.5)&hf&(v.Z>19)&(v.Z<42)&~((v.Z>27)&(v.Z<29)),K2,1)
    # cabine: deur met ruit, zijruit, nummer
    v.raam(9,16.6,33,43); v.raam(19.4,27.6,33,43); zz((np.abs(v.X-8)<.5)&(v.Z>18)&(v.Z<43)&~((v.Z>27)&(v.Z<29)),K2,1); zz((np.abs(v.X-17.8)<.5)&(v.Z>18)&(v.Z<43)&~((v.Z>27)&(v.Z<29)),K2,1); v.tekst('2201',9,20,CR)
    q=cab&(X>28)&(Z>35)&(Z<43)&(Y>14.4)&(Y<17.6); m.c[q]=RUIT
    F,H=v.YF,v.ZF
    for ach in (False,True):
        k=lambda c,kl,d=2:v.voor(c,kl,d=d,vanaf=L-12,achter=ach); e_=X if ach else L-X; rand=14 if not ach else 19.4
        bg=28-10.2*np.exp(-(F/(4.4 if not ach else 6))**1.3); k((np.abs(H-bg)<1.1+.8*np.exp(-F/2.6))&(H>17.6),CR)
        if not ach:
            bg=33-6*np.exp(-(F/4.4)**1.3); k(np.abs(H-bg)<1.1+.4*np.exp(-F/2.6),CR)
            for q,z,rr in ((9,21.4,7),(9.4,42,3),(0,43,4)): e=(F-q)**2+(H-z)**2; k(e<rr,D3); k(e<rr*.5,LAMP if z!=42 else GR2)
        else:
            r=lambda o:(F>7+o)&(F<16-o)&(H>33.6+o)&(H<43.4-o); k(r(0),K2); k(r(.9),RUIT)
            for q,z,rr in ((11,20.6,7),(9,45,2.4)): e=(F-q)**2+(H-z)**2; k(e<rr,D3); k(e<rr*.5,LAMP)
        k((np.abs(H-(38.6+F*.32))<.9)&(F<5)|(F<1.6)&(H>35.4)&(H<39.6),GR1,1)
        q=(e_>4.4)&(e_<7.6)&(Y<19.6)&(Z>9)&(Z<18); m.o[q]=1; m.c[q]=ROOD; q=(e_>4)&(e_<9)&(Y<6)&(Z>9)&(Z<13.6); m.o[q]=1; m.c[q]=D3; buffers(m,kl=D2,z=13,voor=not ach)
    relief(m,{K:(K2,K3)},licht=.42,donker=.78)
    # leuningen langs de loopplank en bij de neus
    q=(X>31)&(X<136)&(np.abs(Y-19.2)<.6)&(np.abs(Z-25.5)<.6); m.o[q]=1; m.c[q]=K3
    for x in (46,62,78,94,110,125,136): leuning(m,x,18,26,y=19.2,kl=K3)
    leuning(m,142.6,9,31,y=19.2,kl=K3); q=(np.abs(X-142.6)<.6)&(Y>15)&(Y<19.4)&(np.abs(Z-30.5)<.6); m.o[q]=1; m.c[q]=K3
    # dak: koelkap bij de cabine, uitlaat
    q=(X>32)&(X<63)&(Y<8.4)&(Z>44)&(Z<49.6); m.o[q]=1; m.c[q]=GR3; m.c[q&(Z>48.4)]=GR2; m.c[q&((X<33)|(X>62)|(np.abs(X-47.5)<.6))]=D1
    q=(np.abs(X-70)<2.4)&(Y<3)&(Z>44)&(Z<49); m.o[q]=1; m.c[q]=D3
    for x in (84,100,116): q=((X-x)**2+Y**2<9)&(Z>44)&(Z<47.4); m.o[q]=1; m.c[q]=K2
    draaistel(m,(28,55.5),5.8); draaistel(m,(92.5,120),5.8); q=(X>63.5)&(X<84.5)&(Y<17)&(Z>4)&(Z<14); m.o[q]=1; m.c[q]=D3; m.c[q&(np.abs(X-74)<.6)]=D5; return m.prep()
def hle22():
    """NMBS reeks 22 (1954). Maten van het schema op Belrail: 18,00 m over de buffers, draaistellen 8,60 m uit elkaar, asafstand 3,45 m, wielen 1,262 m, dak op 3,755 m"""
    L=180; C=L/2; m=Model(L=L); X,Y,Z=grid(m); v=V(m,23); G,G2,G3=(32,72,44),(16,52,24),(56,96,72); LG,LG2,LG3=(96,136,108),(76,116,88),(120,164,136); S=(252,212,0); a=np.minimum(X,L-X); y=Y/19.8
    prof=np.interp(Z,[5,9,14,20,29,40,44,46,47.6],[8,6.4,6,6.4,8.6,11.8,13.6,16,22]); hw=np.where(Z<29,19.8,19.8-(Z-29)/12*.8-glad((Z-41)/6)**2*4.6)
    b=(Y<hw)&(Z>11)&(Z<47.8-(Y/18)**3.2*2.8)&(a>prof+y**3.4*4.6); m.o[b]=1; m.c[b]=G; m.c[b&(Z>29)]=LG; m.c[b&(Z>45)]=(100,104,100) if False else GR3; ondervloer(m,8,L-8,9,12,D3,18.4)
    s=(a<27)&(a>prof+y**3.4*4.6)&(Y<19.6)&(Y>15.4)&(Z>6.4)&(Z<13)&(a<np.interp(Z,[6.4,12],[15,24])); m.o[s]=1; m.c[s]=G2
    A=np.minimum(v.X,L-v.X); zz=lambda q,kl,d=2,my=20:v.zij(q,kl,d=d,maxy=my)
    zz((v.Z>28)&(v.Z<30),S); zz((v.Z>13)&(v.Z<15),S); zz((v.Z>11)&(v.Z<12.4),G2,1)
    for x in (47.5,76.5): e=((A-x)/3.3)**2+((v.Z-35.4)/3.9)**2; zz(e<1.0,D3); zz(e<.56,RUIT)
    # deur met smalle ruit en stangen
    d=lambda o:(A>16.6+o)&(A<24.4-o)&(v.Z>15.4+o)&(v.Z<41.4-o); zz(d(0)&~d(.9)&~((v.Z>28)&(v.Z<30)),G2,1); r=lambda o:(A>18+o)&(A<23-o)&(v.Z>30.8+o)&(v.Z<40.6-o); zz(r(0),D3); zz(r(.9),RUIT)
    for x in (15.4,25.6): zz((np.abs(A-x)<.5)&(v.Z>16)&(v.Z<36)&~((v.Z>28)&(v.Z<30)),GR1,1)
    # luchtroosters in de dakrand, zoals op de tekening
    for p,q in ((36,59),(64,90.1)): r=(A>p)&(A<q)&(v.Z>41)&(v.Z<45.2); zz(r,D1); zz(r&(((A-p)%5)>1)&(v.Z>41.8)&(v.Z<44.6),D4)
    v.tekst('2201',int(C)-7,18,S)
    for x in (34,57,68): zz((np.abs(A-x)<.5)&(v.Z>15)&(v.Z<28),G2,1)
    F,H=v.YF,v.ZF
    for ach in (False,True):
        k=lambda c,kl,d=2:v.voor(c,kl,d=d,vanaf=L-30,achter=ach); e_=X if ach else L-X
        k((H>28)&(H<30),S,3); k((H>13)&(H<15)&(F>3.6),S,3)
        r=lambda o:(H>31.4+o)&(H<42.4-o)&(F<16.6-(H-31)*.16-o)&(F>.5+o*.5); k(r(0),D3,3); k(r(.9),RUIT,3)
        for q,z,rr,kl in ((10.4,20.4,8,LAMP),(14.4,23.4,5.4,LAMP)): e=(F-q)**2+(H-z)**2; k(e<rr,GR2,3); k(e<rr*.5,kl,3)
        k((F<4.6)&(np.abs(H-24)<1.4)&((F.astype(int)%2)==0),S,1)
        q=(e_>12)&(e_<19)&(Y**2+(Z-47.4)**2<6.4); m.o[q]=1; m.c[q]=GR3; f=q&(e_<13.4); m.c[f&(Y**2+(Z-47.4)**2<3.4)]=LAMP
        q=(e_>5)&(e_<9)&(Y<17)&(Z>7)&(Z<12); m.o[q]=1; m.c[q]=D3; buffers(m,kl=D2,z=13,voor=not ach)
    relief(m,{G:(G2,G3),LG:(LG2,LG3)},licht=.42,donker=.77)
    draaistel(m,(30.5,64.8),7.4); draaistel(m,(L-64.8,L-30.5),7.4)
    q=(np.abs(X-C)<13)&(((Y/17)**2+((Z-8.4)/4.6)**2)<1); m.o[q]=1; m.c[q]=D2; m.c[q&((np.abs(np.abs(X-C)-7)<.6))]=D4
    q=(np.abs(X-C)<44)&(Y>8)&(Y<13)&(Z>45)&(Z<48.6); m.o[q]=1; m.c[q]=GR2; m.c[q&((X.astype(int)%5)==0)]=GR3
    panto(m,38,h=16,basisz=46); panto(m,L-58,h=3,basisz=46); return m.prep()
def draaistel(m,xs,r=5.8,kl=(56,56,60)):
    """draaistel met wielen, raam, aslagers en veren"""
    X,Y,Z=grid(m); a,b=min(xs)-r-2.5,max(xs)+r+2.5
    q=(X>a+2)&(X<b-2)&(Y<13)&(Z>3.4)&(Z<11); m.o[q]=1; m.c[q]=ZW
    for x in xs:
        d=(X-x)**2+(Z-r)**2; q=(d<r*r)&(Y>13)&(Y<17); m.o[q]=1; m.c[q]=D4; m.c[q&(d<(r-1.1)**2)]=D1; m.c[q&(d<(r-2.6)**2)]=D3
    boog=7.4+np.min([np.abs(X-x) for x in xs],0).clip(0,8)*-.16
    q=(X>a)&(X<b)&(Y>17)&(Y<19)&(Z>boog)&(Z<10.8)&(Z>7.2+glad((a+5-X)/5)*2+glad((X-b+5)/5)*2-1.4); m.o[q]=1; m.c[q]=kl
    for x in xs:
        q=(np.abs(X-x)<2.4)&(Y>17)&(Y<20.2)&(Z>r-2.4)&(Z<r+3); m.o[q]=1; m.c[q]=(92,92,96); m.c[q&(np.abs(X-x)<1.2)&(np.abs(Z-r)<1.2)]=GR2
        for s in (-1,1): q=(np.abs(X-x-s*4.4)<1.3)&(Y>17)&(Y<19.4)&(Z>r-2)&(Z<9); m.o[q]=1; m.c[q]=(100,104,112); m.c[q&(Z.astype(int)%2==0)]=D3
def bnloc(land):
    """NMBS reeks 55 (1961, naar foto's van 5528) en CFL 1800 (1963, naar foto's van 1806 en 1814): zelfde loc, andere kleuren"""
    nm=land=='nmbs'; L=198; m=Model(L=L); X,Y,Z=grid(m); v=V(m,24 if nm else 25); S=(252,212,0); K,K2,K3=((32,72,44),(16,52,24),(56,96,72)) if nm else (BORD,(64,0,4),(112,16,32)); y=Y/19.8; a=np.minimum(X,L-X)-5
    # neus: vrijwel rechtop tot de gordellijn, dan een richel en de schuine voorruit
    prof=np.interp(Z,[9,11,14,20,27,31.5,34,34.8,36.4,43.8,46,47.4,48.4],[2.6,1.4,.5,0,0,.7,2.4,7,8.4,14,18.5,24,31]); hw=np.where(Z<34.8,19.8,19.2-(Z-34.8)/9*2.8-glad((Z-43.8)/4.6)**1.6*7)
    b=(Y<hw)&(Z>11)&(Z<48.4-(Y/17)**2.8*3)&(a>prof+np.where(Z<34.8,y**3.6*5.5,y**2.8*7)); m.o[b]=1; m.c[b]=K; ondervloer(m,6,L-6,9,12,D3,18.6)
    if nm: m.c[m.o&(Z>45.4)]=(100,104,100)
    # beschildering opzij
    if nm: v.band(0,L,33.4,35,S,maxy=19); v.band(0,L,24.6,26.6,S,maxy=19); v.band(0,L,11,13,(52,60,72),maxy=19)
    else: v.band(0,L,24.8,34,S,maxy=19); v.band(0,L,20.8,23,S,maxy=19); v.band(0,L,14.2,15.8,S,maxy=19)
    A=np.minimum(v.X,L-v.X)-5
    # luchtroosters boven de gordellijn, met een donker vak
    g=(v.X>35.4)&(v.X<L-35.4)&(v.Z>36.2)&(v.Z<44); v.zij(g,K2,maxy=20); v.zij(g&((v.Z-36)%3>1),K3 if nm else (136,32,52),maxy=20)
    for x in (35.4,50,66,82,98,114,130,L-35.4): v.band(x-.7,x+.7,36.2,44,K,maxy=20)
    v.band(131,150,36.8,43.4,D3,maxy=20); v.band(140,141,36.8,43.4,K2,maxy=20)
    # cabine: schuine zijruit in tweeen, deur eronder
    w=lambda o:(A>10.6+o+(v.Z-36)*.6)&(A<29.4-o)&(v.Z>35.4+o)&(v.Z<44-o); v.zij(w(0),K2,maxy=20); v.zij(w(1)&(np.abs(A-21.6)>.6),(48,52,84),maxy=20)
    dm=lambda o:(A>18+o)&(A<26.5-o)&(v.Z>13+o)&(v.Z<33.2-o); ring=dm(0)&~dm(.9); v.zij(ring,K2,d=1,maxy=20); v.zij((np.abs(A-16.6)<.5)&(v.Z>14)&(v.Z<31),GR1,d=1,maxy=20); v.zij((np.abs(A-28)<.5)&(v.Z>14)&(v.Z<31),GR1,d=1,maxy=20)
    for x in (54,86,107,141): d=(v.X-x)**2+(v.Z-30)**2; v.zij(d<13.5,K2 if not nm else D4); v.zij(d<8.6,(48,52,84))
    v.band(96,97,13.4,33,K2,d=1); v.band(113,114,13.4,33,K2,d=1)
    if nm: v.tekst('5528',30,28,CR)
    else: v.tekst('1806',34,16,S); v.tekst('CFL',150,16,S)
    for ach in (False,True):
        k=lambda c,kl,d=2,vf=L-40:v.voor(c,kl,d=d,vanaf=vf,achter=ach); F,H=v.YF,v.ZF
        ruit=lambda o:(H>36.2+o)&(H<43.6-o)&(F<15.4-(H-36)*.3-o)&(F>.5+o*.5); k(ruit(0),K2,3); k(ruit(.9),(48,52,84),3)
        if nm:
            k((H>33.4)&(H<35),S); k((np.abs(H-(25.6-np.clip(19.6-F,0,6)*1.0))<1.1)&(F>13.5),S)      # gele lijn duikt naar de lampen
            k((np.abs(H-(26.6-F*.72))<1.15)&(F<9.5),S); k((F<5.6)&(H>18.4)&(H<23.4),K2); k((F<4.8)&(H>19.6)&(H<22.2)&((F.astype(int)%2)==0),CR)      # punt met het nummer
            for q in (10.4,14.8): d=(F-q)**2+(H-18.8)**2; k(d<8,S); k(d<4.8,GR2); k(d<2.6,LAMP)
            k((H>11)&(H<13),(52,60,72)); hz=30.6
        else:
            k((H>24.8)&(H<34),S); k((H>34-7.5*np.exp(-F/2.6))&(H<35.8),K); k(H<24.8,K)
            bg=21.9-10*np.exp(-F/4.4); k((H>bg+3)&(H<27)&(H>14),S); k((H>bg+1.1)&(H<bg+3.1),K); k((np.abs(H-bg)<1.25+.8*np.exp(-F/3)),S); k((H>14.2)&(H<15.8),S); k((F<1.7)&(H>11.6)&(H<17),S); k((H>14.2)&(H<34)&(F>19),K,1) if False else None
            d=(F-12.4)**2+(H-18.6)**2; k(d<8.6,K2); k(d<6.2,GR1); k(d<3,LAMP); hz=33
        d=F**2+(H-hz)**2; k(d<6.6,K2); k(d<3.6,LAMP); q=m.o&((X>L-12) if not ach else (X<12))&(Z<11.6); m.c[q]=D3
        buffers(m,z=12,voor=not ach)
    q=m.o&((X>L-6.4)|(X<6.4))&(Z>8)&(Z<14.4)&(Y<8); m.c[q]=D3
    relief(m,{K:(K2,K3)},licht=.42,donker=.76)
    for xs in ((27,44,61),(L-61,L-44,L-27)): draaistel(m,xs,5.9)
    q=(X>76)&(X<L-76)&(Y<17.6)&(Z>3.6)&(Z<10.4); m.o[q]=1; m.c[q]=D2; m.c[q&(np.abs(X-L/2)>20)]=D3; m.c[q&(np.abs(X-L/2)<.8)]=D4
    for x in (70,92,114): q=((X-x)**2+Y**2<30)&(Z>46)&(Z<49.6); m.o[q]=1; m.c[q]=D1; m.c[q&((X-x)**2+Y**2<13)]=D3
    q=(X>50)&(X<58)&(Y<3)&(Z>46)&(Z<50); m.o[q]=1; m.c[q]=D3
    return m.prep()
def rondneus(land):
    """NMBS reeks 52 (1955, toen type 202) en CFL 1600 (1955): dezelfde loc van Anglo-Franco-Belge met de ronde neus van General Motors. Vorm en verdeling opgemeten van het zijaanzicht (1 voxel = 1 dm),
    voorkant naar foto's van 202.020, 1602, 1603 en 1604. A = afstand tot de punt, F = afstand tot het midden, H = hoogte in dm"""
    nm=land=='nmbs'; L=180; m=Model(L=L); X,Y,Z=grid(m); v=V(m,31 if nm else 32); k=1.14; S=(252,212,0); K,K2,K3=((32,72,44),(16,52,24),(56,96,72)) if nm else (BORD,(64,0,4),(112,16,32)); DKL=(88,92,88) if nm else K
    h=Z/k; a=np.minimum(X,L-X)-1.5
    prof=np.interp(h,[3,8,13,14,20,27,31,33,34,35,36.4,39,41,42.4,43,43.6],[2.5,1,0,.6,.9,1.6,2.6,4.2,6.4,10.6,12,13.4,14.6,17,22,40]); y=np.clip(Y/20.2,0,1)
    plan=np.where(h<34.4,11.5*(1-np.sqrt(np.clip(1-(y*.95)**2,0,1))),9*(1-np.sqrt(np.clip(1-(y*1.0)**2,0,1))))      # de neus is van boven gezien een halve ellips
    hw=20-glad((h-34.4)/9)**1.7*5.5-np.where((h>34.4)&(a<30),glad((h-34.4)/6)*1.6,0)
    b=(Y<hw)&(Z>13*k-.6)&(Z<43.4*k-(Y/17)**2.6*4.4)&(a>prof+plan); m.o[b]=1; m.c[b]=K
    rok=(Y<19.4-np.clip(13-h,0,9)*.25)&(h>3.4+np.clip(a-12,0,30)*.55)&(h<13.4)&(a>prof+plan*.9)&(a<26); m.o[rok]=1; m.c[rok]=K if nm else K; ondervloer(m,14,L-14,10.6,14.6,(52,52,52),18.6)
    h_=v.Z/k; A=np.minimum(v.X,L-v.X)-1.5; z=lambda q,kl,**o:v.zij(q&(A>8.4),kl,**({'maxy':21}|o))      # niet op de punt: daar schildert de voorkant
    m.c[m.o&(h>38.4)&(a>20)]=DKL
    # opzij: banen, ribben, roosters, patrijspoorten, deuren
    if nm: z((h_>25)&(h_<28),S); z((np.abs(h_-13.7)<.7),(212,168,40)); z((h_>25)&(h_<28)&(A>35)&(A<47),K)
    else: z((h_>24.6)&(h_<29),S); z((np.abs(h_-22.9)<.7),S); z((np.abs(h_-13.7)<.7),S)
    for q in (16.6,19,21.2): z((np.abs(h_-q)<.45)&(A>34),K2,d=1)
    g=(A>37.4)&(h_>30)&(h_<35); z(g,K2); z(g&((v.Z.astype(int)%2)==0),(40,48,44) if nm else (48,12,20),d=1)
    for x in (51,67,83,97,113,129): z((np.abs(v.X-x)<.6)&(h_>30)&(h_<35),K,d=1)
    for x in (50,84.5,103.5,129.5): d=(v.X-x)**2+(v.Z-26.6*k)**2; z(d<11,K2); z(d<6.4,GR2); z(d<2.6,(64,64,100))
    for q in (91,97): z((np.abs(v.X-q)<.55)&(h_>14.4)&(h_<29.6),K2,d=1)
    dm=(A>25.4)&(A<32.4)&(h_>14.6)&(h_<38); z(dm&((A<26.4)|(A>31.4)|(h_>37)),K2,d=1)
    for q in (24.6,33.2): z((np.abs(A-q)<.55)&(h_>15)&(h_<33),GR1,d=1)
    z((A>27.2)&(A<30.8)&(h_>32)&(h_<37.2),(48,52,84)); z((A>17.4+(h_-33)*.35)&(A<24)&(h_>32.4)&(h_<37.4),D4); z((A>18.4+(h_-33)*.35)&(A<23)&(h_>33.2)&(h_<36.6),(48,52,84))
    for q in (40,62,118): z((np.abs(v.X-q)<2)&(h_>22)&(h_<23.6),K2,d=1)
    z((A>27)&(A<31)&(h_>17)&(h_<19),D4,d=1); v.tekst('202001' if nm else 'CFL',64 if nm else 88,round(16.6*k),(244,220,176) if nm else S); (v.tekst('1603',107,28,K) if not nm else None)
    LV=((' ','..#...#..','###.#.###','.#######.','...###...','....#....'))[1:]
    for ach in (False,True):
        F,H=v.YF,v.ZF/k; q=lambda c,kl,d=3,vf=26: v.voor(c,kl,d=d,vanaf=L-vf,achter=ach)
        # voorruiten in een V met een stijl in het midden
        r=lambda o:(H>33.2+o*.9)&(H<40.6-o*.8-F*.06)&(F>.7+o*.3)&(F<14.6-(H-33)*.42-o); q(r(0),K2,3,34); q(r(.9),(48,52,84),3,34); q(r(2.4)&(F>5)&(F<9),(80,80,116),1,34)
        if nm:
            bi=np.interp(H,[13.4,20.5,25,27,28],[2.4,3.8,5.8,8.4,11]); bu=np.interp(H,[13.4,18.6,22.5,24.6,25.4],[4.2,6.4,8.6,11.5,24]); q((H>13.4)&(H<28)&(F>bi)&(F<bu),S); q((H>13)&(H<14.4),(212,168,40)); q((H<13)&(H>3),K)
            for i,rij in enumerate(LV):
                for j,ch in enumerate(rij):
                    if ch=='#': q((np.abs(F-abs(j-4))<.51)&(np.abs(v.ZF-(32*k-i))<.5),S,2)
        else:
            bi=np.interp(H,[13.4,20,24,26,29],[1.5,5,7.6,9,11]); bu=np.interp(H,[13.4,18,21.6,24,25],[4.2,6.8,9.6,13,24]); q((H>13.4)&(H<29)&(F>bi)&(F<bu),S)
            li=np.interp(H,[13.4,19.4,22.4],[6.8,11.6,17]); lu=np.interp(H,[13.4,17.6,20.4],[9,14.6,26]); q((H>13.4)&(H<22.8)&(F>li)&(F<lu),S); z((A<24)&(h_<23.5)&(h_>22-(24-A)*.18),S); q((H>13)&(H<14.4),S)
        d=(F-13)**2+(v.ZF-20*k)**2; q(d<12 if nm else d<11,K2); q(d<7.4,GR1); q(d<3.4,LAMP)
        d=F**2+(v.ZF-32.4*k)**2; (q(d<4.6,K2) if not nm else None); (q(d<2.4,LAMP) if not nm else q(F<0,K)); buffers(m,z=13,voor=not ach)
        if ach: q(F<0,K)
        w=m.o&(((X>L-2.6) if not ach else (X<2.6)))&(Y<6)&(h>5)&(h<12); m.c[w]=D3
    if not nm:      # nummer op beide neuzen
        from verf import FONT
        for ach in (False,True):
            xx=m.o.argmax(0) if ach else L-1-m.o[::-1].argmax(0); s_=1 if ach else -1; y0=m.W//2+(-8 if ach else 7)
            for o,ch in enumerate('1603'):
                for i,bits in enumerate(FONT[ch]):
                    for j in range(3):
                        if bits>>(2-j)&1: jj,zz=y0+s_*(o*4+j),33-i; m.c[xx[jj,zz],jj,zz]=S
    relief(m,{K:(K2,K3)},licht=.42,donker=.76)
    for xs in ((16,35.5,55),(L-55,L-35.5,L-16)): draaistel(m,xs,5.7)
    for x in (28.8,L-28.8):      # opstapladder onder de cabinedeur
        t=(np.abs(np.abs(X-x)-2.6)<.6)&(Y>18.6)&(Y<20.4)&(h>4.6)&(h<13); m.o[t]=1; m.c[t]=(212,168,40) if nm else GR1; t=(np.abs(X-x)<2.6)&(Y>18.6)&(Y<20.4)&(np.abs(h-5.2)<.5); m.o[t]=1; m.c[t]=(212,168,40) if nm else GR1
    t=(X>64)&(X<78)&(Y<17.8)&(Z>4.4)&(Z<12); m.o[t]=1; m.c[t]=D3; m.c[t&((X.astype(int)%5)==0)]=D4; t=(X>79)&(X<108)&(Y<18)&(Z>3.4)&(Z<12); m.o[t]=1; m.c[t]=D2; m.c[t&((np.abs(X-93)<.7)|(Z<4.6))]=D4; t=(X>108)&(X<113)&(Y<16)&(Z>6)&(Z<12); m.o[t]=1; m.c[t]=D3
    # dak: roosters boven de motor, twee koelventilatoren, uitlaten, tyfoons
    def dakvak(p,q_,w,z2,kl,rib=0): t=(X>p)&(X<q_)&(Y<w)&(Z>46)&(Z<z2); m.o[t]=1; m.c[t]=kl; (m.c.__setitem__(t&(Z>z2-1.4)&((X.astype(int)%rib)==0),D4) if rib else None)
    dakvak(38,56,11,50.4,(64,64,64),2); dakvak(60,76,9,50,(76,80,76) if nm else K2,0); dakvak(112,140,9.4,50,(76,80,76) if nm else K2,0)
    for x in (67,121,132): t=((X-x)**2+Y**2<26)&(Z>46)&(Z<51); m.o[t]=1; m.c[t]=D2; m.c[t&((X-x)**2+Y**2<12)]=D4; m.c[t&(((X-x)**2+Y**2)<1.6)]=GR3
    for x in (86,98): t=(np.abs(X-x)<3)&(Y<3.4)&(Z>46)&(Z<51.4); m.o[t]=1; m.c[t]=(52,52,52); m.c[t&(np.abs(X-x)<1.6)&(Y<2)]=D5
    for x in (28,L-28): t=(np.abs(X-x)<2.4)&(np.abs(Y-3)<.9)&(Z>46)&(Z<51); m.o[t]=1; m.c[t]=GR2
    return m.prep()
def cfl3600():
    """CFL 3600 (1958). Maten van de tekening op rail.lu (15,20 m over de buffers, draaistellen 8,20 m uit elkaar, asafstand 3,20 m, breedte 2,90 m, hoogte 3,695 m); indeling en kleuren naar foto's van 3602, 3609 en 3610"""
    L=148; C=L/2; m=Model(L=L); X,Y,Z=grid(m); v=V(m,26); S=(252,212,0); K,K2,K3=BORD,(64,0,4),(112,16,32); a=np.minimum(X,L-X); c=np.abs(X-C)
    raam_=(a>6)&(Y<20)&(Z>11)&(Z<np.interp(a,[6,19.6],[18.2,20.4]))
    neus=(Y<15.4-glad((Z-31.5)/5)**2*3.4)&(Z>15)&(Z<np.interp(a,[8,45],[34.8,36.2])-(Y/15.4)**4*1.4)&(a>7.6+np.interp(Z,[15,30,33,35,36.4],[0,.6,1.8,3.6,6.4])+(Y/15.4)**5*1.6)
    kast=(c<29)&(Y<19.4-glad((Z-29.5)/5)**2*3.4)&(Z>18)&(Z<np.interp(c,[14,19,25,28,29],[35.4,35,33.2,30.6,27]))
    hl=np.interp(Z,[30,45],[14.2,10.2]); cab=(c<hl)&(Y<19.4-glad((Z-34)/9)*1.6-glad((Z-42.6)/3.2)**2*3.6)&(Z>18)&(Z<45.8-(Y/18)**3*1.4)
    b=raam_|neus|kast|cab; m.o[b]=1; m.c[b]=K
    A=np.minimum(v.X,L-v.X); D_=np.abs(v.X-C); zz=lambda q,kl,d=2:v.zij(q,kl,d=d,maxy=20)
    # raam: gele baan met schuin begin, kijkgaten en de onderbreking bij de deur
    zz((v.Z>13)&(v.Z<18)&(A>18+(v.Z-13)*.7),S); zz((v.Z>11)&(v.Z<12),K2,1); zz((np.abs(v.Z-19.5)<.6)&(A>20),K3,1)
    for x in (32,44,56,L-44,L-32): zz((v.X-x)**2+(v.Z-15.5)**2<2.9,D4)
    zz((v.Z>30)&(v.Z<32)&(A>8)&(D_>29.4),S)
    for p,q_,z0,z1,st in ((23.6,27.4,26,32,2),(28.8,37,20.8,32,2)):
        r=(A>p)&(A<q_)&(v.Z>z0)&(v.Z<z1); zz(r,D4); zz(r&(((A-p)%4<1)|((v.Z-z0)%4<1)),K3)
    for x in (13,20,41): zz((np.abs(A-x)<.5)&(v.Z>20.6)&(v.Z<34)&~((v.Z>30)&(v.Z<32)),K2,1)
    for i in range(4): zz((np.abs(D_-(16.4+i*3))<.9)&(v.Z>21.6)&(v.Z<29)&(np.abs(v.Z-25.5)>.6),D4,1)
    # cabine: twee ruiten en een deur met ruit per kant, treden eronder
    for p,q_ in ((-8.8,-3.6),(-2.6,2),(3,8.4)): zz((v.X>C+p)&(v.X<C+q_)&(v.Z>34)&(v.Z<41.6),K2); zz((v.X>C+p+.9)&(v.X<C+q_-.9)&(v.Z>35)&(v.Z<40.8),(48,52,84))
    zz((v.X>C+2)&(v.X<C+9.2)&(v.Z>12)&(v.Z<42.6)&((v.X<C+2.9)|(v.X>C+8.4)|(v.Z>41.8)),K2,1); zz((v.X>C+2.6)&(v.X<C+8.8)&(v.Z>12)&(v.Z<18.4),K2,3)
    v.tekst('CFL',int(C)-11,26,S); zz((np.abs(v.X-C-1.4)<.5)&(v.Z>21)&(v.Z<33),GR1,1); zz((np.abs(v.X-C-9.8)<.5)&(v.Z>21)&(v.Z<33),GR1,1)
    vr=m.o&cab&(c>hl-1.8)&(Z>37)&(Z<43)&(Y<17)&(Y>3); m.c[vr]=(48,52,84); m.c[vr&(np.abs(Y-10)<.6)]=K2
    for ach in (False,True):
        k=lambda q,kl,d=2:v.voor(q,kl,d=d,vanaf=L-20,achter=ach); F,H=v.YF,v.ZF
        k((np.abs(H-(20.6+F*.86))<1.05)&(F<13.4)&(H<32),S); k((H>30)&(H<32)&(F>12.4)&(F<16),S); k((F<5.4)&(H>27.4)&(H<30.4)&((F.astype(int)%2)==0),CR)
        d=(F-9.2)**2+(H-21.4)**2; k(d<8,GR2); k(d<4,LAMP); k((H>13)&(H<17)&(F>9)&(F<14),K2,1); buffers(m,z=12.8,voor=not ach)
        e_=X if ach else L-X
        q=(np.abs(e_-6.8)<.6)&(np.abs(Y-18.4)<.6)&(Z>17)&(Z<27); m.o[q]=1; m.c[q]=GR1; q=(np.abs(e_-6.8)<.6)&(Y<19)&(Y>16)&(np.abs(Z-26.4)<.6); m.o[q]=1; m.c[q]=GR1
        q=m.o&(e_<8)&(Z>9)&(Z<14.6)&(Y<7); m.c[q]=D3
    relief(m,{BORD:((64,0,4),(112,16,32))},licht=.42,donker=.75)
    draaistel(m,(18.4,49.4),6.6); draaistel(m,(L-49.4,L-18.4),6.6)
    q=(c<11.8)&(Y<17)&(Z>3.6)&(Z<11.4); m.o[q]=1; m.c[q]=D2; m.c[q&(np.abs(c-6)<.6)]=D4
    # draagframe: steekt vanaf de cabine over de neuzen, met schoren; stroomafnemers 4,80 m uit elkaar
    q=(c>9)&(c<32)&(np.abs(Y-8.4)<.8)&(Z>43.4)&(Z<44.8); m.o[q]=1; m.c[q]=D2
    for x in (15,23.4,31.4): q=(np.abs(c-x)<.8)&(Y<9)&(Z>43.4)&(Z<44.8); m.o[q]=1; m.c[q]=D2
    q=(c>13)&(c<19)&(np.abs(Y-8.4)<.8)&(np.abs(Z-(37.4+(c-13)*1.05))<.9); m.o[q]=1; m.c[q]=D2
    panto(m,int(C+23.4)-10,h=16,basisz=45); panto(m,int(C-23.4)-10,h=3,basisz=45); return m.prep()
# ---- stoom -------------------------------------------------------------------
def stoom(n,fase): return load(f'{D}{n}_anim{fase+1}.vox',L=1)
def tint(m,regels):
    """regels: [(masker(kleur)->bool, basis-rgb, referentie)]: herkleurt met behoud van de schaduwtinten"""
    c=m.c.copy()
    for f,kl,ref in regels:
        k=m.o&f(c); s=np.clip(c.max(-1)/ref,.55,1.5)[...,None]; m.c=np.where(k[...,None],np.clip(np.array(kl)*s,0,255),m.c)
olijf=lambda c:(c[...,0]>c[...,2]+10)&(np.abs(c[...,0]-c[...,1])<14)&(c[...,0]<110)&(c[...,1]>c[...,2]+8)
roodk=lambda c:(c[...,0]>50)&(c[...,1]<.36*c[...,0])&(c[...,2]<.36*c[...,0])
messing=lambda c:(c[...,0]>120)&(c[...,1]>55)&(c[...,1]<.8*c[...,0])&(c[...,2]<.5*c[...,0])
def pruis(m,kast,onder,platen=None,voor=True):
    """Pruisische GETS-stoomloc overschilderen: kast en onderstel, rode bufferbalk, adelaars en Duitse platen weg"""
    X,Y,Z=grid(m); L=m.L; c0=m.c.copy(); k=m.o&messing(c0)&(Y>8); m.c[k]=platen or kast; c1=m.c.copy()
    balk=m.o&(np.array(roodk(c0)))&((X>L-17) if voor else (X<9))&(Z>9)&(Z<16.6)&(Y<20.5)
    for f,kl,ref in ((olijf,kast,72),(roodk,onder,150)):
        q=m.o&f(c1); sch=np.clip(c1.max(-1)/ref,.6,1.45)[...,None]; m.c=np.where(q[...,None],np.clip(np.array(kl)*sch,0,255),m.c)
    m.c[balk]=ROOD
def bufferbalk(m,L,z0=10,z1=16,achter=False,kl=ROOD):
    X,Y,Z=grid(m); q=m.o&((X>L-7) if not achter else (X<4))&(Z>z0)&(Z<z1)&(Y<20); m.c[q&(m.c.max(-1)>40)]=kl
NSG=(28,68,40); ZWT=(46,46,48); OND=(42,42,44)
def wiel(m,x,rx,rz,kl=D5,rand=(100,100,100),spaak=(80,80,80),n=6,hoek=0,y0=12,y1=15.2,contra=None):
    """spaakwiel; ovaal in voxels zodat het op het scherm rond is"""
    X,Y,Z=grid(m); d=((X-x)/rx)**2+((Z-rz)/rz)**2; q=(d<1)&(Y>y0)&(Y<y1); m.o[q]=1; m.c[q]=rand; m.c[q&(d<.86)]=D3; k=q&(d<.7); m.c[k]=kl
    m.c[k&(np.abs(np.sin((np.arctan2((Z-rz)/rz,(X-x)/rx)-hoek)*n))<.38)]=spaak; m.c[q&(d<.06)]=rand
    if contra is not None: m.c[k&(((X-x)/rx*np.cos(hoek)+(Z-rz)/rz*np.sin(hoek))<-.5)]=contra
def stangen(m,xs,drijf,xk,rx,rz,fase,zc,kl=(148,148,148)):
    """koppelstang langs alle drijfwielen en drijfstang van as 'drijf' naar de kruiskop bij xk (hoogte zc); vier standen"""
    import math; X,Y,Z=grid(m); h=fase*math.pi/2; sx,sz=.42*rx*math.cos(h),.42*rz*math.sin(h)
    q=(X>min(xs)+sx-2)&(X<max(xs)+sx+2)&(np.abs(Z-rz-sz)<1.1)&(Y>15.2)&(Y<16.6); m.o[q]=1; m.c[q]=kl
    for x in xs: q=(np.abs(X-x-sx)<1.5)&(np.abs(Z-rz-sz)<1.6)&(Y>15.2)&(Y<17); m.o[q]=1; m.c[q]=GR1
    x1=drijf+sx; k_=xk+sx; t=np.clip((X-x1)/(k_-x1),0,1); q=(X>x1)&(X<k_)&(np.abs(Z-((rz+sz)*(1-t)+t*zc))<1.05)&(Y>16.4)&(Y<17.8); m.o[q]=1; m.c[q]=kl
    q=(np.abs(X-k_)<2)&(np.abs(Z-zc)<2)&(Y>14.6)&(Y<18); m.o[q]=1; m.c[q]=GR3
    return h
SG,SG2,SG3=(32,72,44),(16,52,24),(56,96,72); KOP=(196,128,108); MES=(212,156,32)
def ns3700(fase=0):
    """NS 3700 "Jumbo" (1910), met tender 18,48 m. Maten van de fabrieksfoto van 3816 (drijfwielen 1,85 m als maat), kleuren naar de 3737 in het Spoorwegmuseum"""
    L=132; m=Model(L=L,H=60); X,Y,Z=grid(m); v=V(m,31); K,K2,K3=SG,SG2,SG3; y=Y; zz=lambda q,kl,d=2,my=20:v.zij(q,kl,d=d,maxy=my)
    q=(X>6)&(X<122)&(Y<10.6)&(Z>7)&(Z<20); m.o[q]=1; m.c[q]=ZW
    # ketel, rookkast, Belpaire-vuurkist met vlakke bovenkant
    q=(X>48)&(X<94)&((Y/10.8)**2+((Z-36)/9.4)**2<1); m.o[q]=1; m.c[q]=K
    q=(X>91)&(X<109.6)&(((Y/11.4)**2+((Z-36)/10.2)**2<1)|((Y<8)&(Z>19)&(Z<34))); m.o[q]=1; m.c[q]=D3
    q=(X>22)&(X<49.6)&(Y<11.6-glad((Z-41)/6)**2*2.4)&(Z>19)&(Z<46.6); m.o[q]=1; m.c[q]=K
    # loopplank met verlaagd voorstuk en gele rand, spatborden over de drijfwielen
    q=(Y<18.6)&(((X>16)&(X<119)&(Z>18.4)&(Z<20.4))|((X>=117)&(X<124)&(Z>14.6)&(Z<20.4))); m.o[q]=1; m.c[q]=D3
    zz((v.Z>18.4)&(v.Z<19.4)&(v.X>27)&(v.X<118),K3,1)
    W=(21,42.5,65)
    for x in W[1:]: e=((X-x)/10.6)**2+((Z-11.5)/14.4)**2; q=(e<1)&(Y>11)&(Y<16.4)&(Z>20); m.o[q]=1; m.c[q]=K; m.c[q&(e>.86)]=MES
    # cabine met twee ruiten per kant en een gebogen dak
    q=(X>7)&(X<25)&(Y<18.6)&(Z>14.6)&(Z<45)&((Y>16.4)|(X>23)); m.o[q]=1; m.c[q]=K; q=(X>9)&(X<23.4)&(Y<16.4)&(Z>14.6)&(Z<17); m.o[q]=1; m.c[q]=ZW
    q=(X>11)&(X<22)&(Y<12)&(Z>17)&(Z<38); m.o[q]=1; m.c[q]=ZW; q=(X>10)&(X<12)&(Y<4)&(np.abs(Z-24)<2.6); m.o[q]=1; m.c[q]=(228,144,4)
    # wielen
    h=fase*np.pi/2
    for x in W: wiel(m,x,9.7,11.4,hoek=h,n=5,contra=D2)
    for x in (113,89.6): wiel(m,x,4.9,5.8,n=4,y0=11.4,y1=14.4)
    # cilinder tussen de loopwielen, met leibaan
    q=((Z-13.4)/4.8)**2+((Y-14.4)/4)**2<1; q&=(X>96)&(X<108.6); m.o[q]=1; m.c[q]=D2; m.c[q&((X<97.2)|(X>107.4))]=GR3
    q=(X>97)&(X<107)&(Y>10)&(Y<16)&(Z>16)&(Z<19); m.o[q]=1; m.c[q]=D3
    q=(X>79)&(X<97)&(np.abs(Z-15.6)<.6)&(Y>14)&(Y<17); m.o[q]=1; m.c[q]=GR2
    stangen(m,W,W[1],84,9.7,11.4,fase,12.6)
    relief(m,{K:(K2,K3),D3:(D4,D2)},licht=.43,donker=.75)
    # ketelbanden in messing, handrail, stoomleiding, luchtketel en Westinghouse-pomp
    kt=(v.Z>26)&(v.Z<46.4)
    for x in (63,77.5): zz((np.abs(v.X-x)<.6)&kt,K2,1)
    zz((np.abs(v.X-92.4)<.7)&kt,MES,1); zz((np.abs(v.X-49.5)<.6)&(v.Z>21),K2,1); zz((np.abs(v.Z-38.5)<.6)&(v.X>28)&(v.X<108),GR1,1)
    q=(X>66)&(X<87)&(((Y-13)/3.2)**2+((Z-25)/3.6)**2<1); m.o[q]=1; m.c[q]=K; m.c[q&((X<67.2)|(X>85.8)|(np.abs(X-76.5)<.6))]=K3
    for x in (57,60.6): q=(X-x)**2+(Y-14)**2<3.2; q&=(Z>20)&(Z<33); m.o[q]=1; m.c[q]=K2; m.c[q&(np.abs(Z-26.5)<1)]=K3; m.c[q&(Z>31.8)]=KOP
    q=(X>54)&(X<92)&(np.abs(Z-30.4)<.6)&(np.abs(Y-12)<1); m.o[q]=1; m.c[q]=KOP
    # nummerplaat, ruiten met roodbruine lijst, kastlijnen
    v.raam(8.4,14.2,33,43.2,rand=(108,44,28)); v.raam(15.8,22,33,43.2,rand=(108,44,28)); e=((v.X-15)/4.4)**2+((v.Z-26)/2.3)**2; zz(e<1,MES,1); zz(e<.62,D4,1); zz((e<.5)&(np.abs(v.Z-26)<.8)&((v.X.astype(int)%2)==0),MES,1)
    zz((v.X>8)&(v.X<24)&(v.Z>16)&(v.Z<31)&((v.X<9)|(v.X>23)|(v.Z<17)),D4,1)
    dak=(X>-4)&(X<26)&(Y<19.2)&(Z>43.6)&(Z<51.4-(Y/19.2)**2.2*6.8); m.o[dak]=1; m.c[dak]=D3; m.c[dak&((X>25)|(Y>18))]=D1
    # koperen dom, veiligheidskleppen, schoorsteen met koperen kraag, lampen
    e=((X-68.7)/5)**2+(Y/6)**2; q=(e<1-glad((Z-50.4)/3.4)**2*.7)&(Z>42)&(Z<53.6); m.o[q]=1; m.c[q]=MES; m.c[q&(Z>51.6)]=(232,184,16); m.c[q&(Z<46.4)]=(184,120,24); m.c[q&(X<65.6)&(Z<51)]=(184,120,24)
    e=((X-33)/3)**2+(Y/4)**2; q=(e<1)&(Z>45)&(Z<51); m.o[q]=1; m.c[q]=K2; m.c[q&(Z>49.4)]=MES
    e=((X-98)/2.9)**2+(Y/3.8)**2; q=(e<1)&(Z>44)&(Z<57); m.o[q]=1; m.c[q]=D4; q=(((X-98)/3.7)**2+(Y/4.8)**2<1)&(Z>54)&(Z<57); m.o[q]=1; m.c[q]=KOP; m.c[q&(Z>56)&(((X-98)/2.4)**2+(Y/3.1)**2<1)]=D5
    q=(X>108)&(X<112)&(Y**2/7+(Z-48)**2/9<1); m.o[q]=1; m.c[q]=MES; m.c[q&(X>111)&(Y**2/7+(Z-48)**2/9<.5)]=LAMP
    # rookkastdeur
    f=m.o&(X>108)&(X<110)&(Z>24); r=(Y/11.4)**2+((Z-36)/10.2)**2; m.c[f&(r>.72)]=D2; m.c[f&(r<=.72)]=D4; m.c[f&(np.abs(Z-40.5)<.6)&(Y<8)]=GR1; m.c[f&(Y**2/3+(Z-35)**2/4<1)]=GR1
    # bufferbalk met nummer, lampen
    q=(X>122)&(X<126.6)&(Y<18.8)&(Z>10)&(Z<16.6); m.o[q]=1; m.c[q]=ROOD; v.voor((v.ZF>12.4)&(v.ZF<14.6)&(v.YF<6)&((v.YF.astype(int)%2)==0),CR,d=1,vanaf=118)
    for z in (20.4,): q=(X>119)&(X<124)&(((Y-12.6)/2.6)**2+((Z-z)/3.1)**2<1); m.o[q]=1; m.c[q]=MES; m.c[q&(X>123)&(((Y-12.6)/2.6)**2+((Z-z)/3.1)**2<.5)]=LAMP
    buffers(m,kl=D2,z=13); q=(X>0)&(X<8)&(Y<13)&(Z>9)&(Z<14); m.o[q]=1; m.c[q]=D3; m=verleng(m,8); return m.prep()
def t3700(fase=0):
    """drieassige tender van de 3700, maten van de foto van 3748"""
    L=66; m=Model(L=L,H=60); X,Y,Z=grid(m); v=V(m,39); K,K2,K3=SG,SG2,SG3; zz=lambda q,kl,d=2,my=20:v.zij(q,kl,d=d,maxy=my)
    b=(X>5.4)&(X<62.6)&(Y<18.8)&(Z>16)&(Z<36); m.o[b]=1; m.c[b]=K
    lo=np.interp(Z,[36,38,41,46],[8,11,13,14]); hi=np.interp(Z,[36,38,41,46],[62.6,58,55,53.6]); t=(X>lo)&(X<hi)&(Y<17.2-glad((Z-36)/9)*1.6)&(Z>=36)&(Z<45.4); m.o[t]=1; m.c[t]=K
    g=t&(X>18)&(X<52)&(Y<13.6)&(Z>42); m.o[g]=0; kol=(X>18)&(X<52)&(Y<13.6)&(Z>38)&(Z<46.6-((X-38)/16)**2*3+np.sin(X*1.7)*np.cos(Y*1.9)*.9); m.o[kol]=1; m.c[kol]=(16,16,16); m.c[kol&(np.sin(X*2.3+Y*1.7)>.7)]=D3
    zz((v.X>7.4)&(v.X<61)&(v.Z>18)&(v.Z<34.6)&((v.X<8.4)|(v.X>60)|(v.Z<19)|(v.Z>33.6)),D4,1)
    for x in (20.5,34.5,48.5): zz((np.abs(v.X-x)<.5)&(v.Z>19)&(v.Z<33.6),K2,1)
    v.tekst('NS',30,25,CR); relief(m,{K:(K2,K3)},licht=.43,donker=.76)
    q=(X>5)&(X<62)&(Y<12)&(Z>5)&(Z<16); m.o[q]=1; m.c[q]=ZW; q=(X>5)&(X<63)&(Y>15.4)&(Y<18)&(Z>9.4)&(Z<16.4); m.o[q]=1; m.c[q]=D3
    for x in (12.4,33,53.4):
        wiel(m,x,5.8,6.8,n=4,y0=12,y1=15); q=(np.abs(X-x)<2.2)&(Y>15)&(Y<19)&(Z>4.4)&(Z<10); m.o[q]=1; m.c[q]=D1; m.c[q&(np.abs(X-x)<1)&(np.abs(Z-7)<1)]=GR2
        q=(np.abs(X-x)<6)&(Y>17)&(Y<19)&(Z>12.6-np.abs(X-x)*.25)&(Z<14.6-np.abs(X-x)*.25); m.o[q]=1; m.c[q]=D1
    q=(X>3)&(X<6)&(Y<18.8)&(Z>10)&(Z<16.6); m.o[q]=1; m.c[q]=ROOD; q=m.o&(X<4.6)&(Y<5)&(Z<16)&(Z>9); m.c[q]=D3; v.voor((v.ZF>30)&(v.ZF<32)&(v.YF<5)&((v.YF.astype(int)%2)==0),CR,d=1,vanaf=0,achter=True)
    buffers(m,kl=D2,z=13,voor=False); q=(X>61)&(X<66)&(Y<13)&(Z>9)&(Z<14); m.o[q]=1; m.c[q]=D3; return m.prep()
def t64(fase=0,kpev=0):
    """Pruisische P8 uit GETS, in de kleuren van de bewaarde 64.169: groen, zwarte rookkast, rode rand langs de loopplank, messing ketelbanden"""
    if kpev: return stoom('BR_38_10_KPEV',fase).prep()      # zoals afgeleverd in 1919: ongewijzigd uit GETS
    m=stoom('BR_38_10_KPEV',fase); pruis(m,(32,72,44),(42,42,44)); X,Y,Z=grid(m); v=V(m,32); k=m.o&(X>98)&(m.c[...,1]>m.c[...,0]+8)&(Z>17); m.c[k]=np.clip(m.c[k].max(-1,keepdims=True)*.62,24,72)*np.ones(3)
    kt=m.o&(X>28)&(X<98)&(Z>27)&(m.c[...,1]>m.c[...,0]+8)
    for x in (44,58,72,86,97): m.c[kt&(np.abs(X-x)<.6)]=(148,120,40)
    k=m.o&(X<30)&(Z>43.6)&(m.c[...,1]>m.c[...,0]+8); m.c[k]=m.c[k].max(-1,keepdims=True)*np.array((.86,.9,.88))
    v.zij((v.Z>17.6)&(v.Z<19)&(v.X>8)&(v.X<112),ROOD,d=1,waar=lambda c:c.max(-1)<120); v.tekst('64',12,24,(232,184,16)); v.voor((np.abs(v.ZF-30)<1.2)&(v.YF<5)&((v.YF.astype(int)%2)==0),(232,184,16),d=1,vanaf=100); return m.prep()
def tt64(fase=0,kpev=0):
    m=load(D+'Tender_22T215_KPEV.vox',L=1)
    if kpev: return m.prep()
    pruis(m,(32,72,44),OND,voor=False); return m.prep()
KPEV=((64,60,12),(48,44,4),(80,76,20))      # tinten waarmee GETS de Pruisische locs schildert
def t81(fase=0,kpev=0):
    """NMBS type 81 (Pruisische G 8.1), met tender 18,29 m. Maten van de tekening uit Die Lokomotive (1916) op loco-info.com: loc 10,88 m, assen 1,57/1,56/1,57 m, wielen 1,35 m, ketelhart 2,70 m, schoorsteen 4,25 m; kleuren naar het Maerklin-model van 81.340 (jaren vijftig)"""
    L=114; m=Model(L=L,H=60); X,Y,Z=grid(m); v=V(m,34); K,K2,K3=KPEV if kpev else (SG,SG2,SG3); FR=(92,0,0) if kpev else ZW; BD=K2 if kpev else (148,120,40); zz=lambda q,kl,d=2,my=20:v.zij(q,kl,d=d,maxy=my)
    q=(X>24)&(X<104)&(Y<10.6)&(Z>7)&(Z<22); m.o[q]=1; m.c[q]=FR
    # ketel, vuurkist met ronde bovenkant, rookkast
    q=(X>23)&(X<87)&((Y/11.6)**2+((Z-33.5)/10.2)**2<1); m.o[q]=1; m.c[q]=K
    q=(X>22)&(X<44)&(Y<11.6)&(Z>21)&(Z<33.5); m.o[q]=1; m.c[q]=K
    q=(X>86)&(X<102.4)&(((Y/12.2)**2+((Z-33.7)/10.9)**2<1)|((Y<8)&(Z>20)&(Z<30))); m.o[q]=1; m.c[q]=D3
    # loopplank, vooraan verlaagd plateau met de bufferbalk
    q=(Y<18.8)&(X>23)&(X<101)&(Z>19.8)&(Z<22); m.o[q]=1; m.c[q]=D3; q=(Y<18.8)&(X>100)&(X<108)&(Z>15.6)&(Z<17.6); m.o[q]=1; m.c[q]=D3
    # machinistenhuis: twee ruiten per kant, achter open
    q=(X>7)&(X<24.6)&(Y<18.8)&(Z>17)&(Z<45)&((Y>16.6)|(X>22.6)); m.o[q]=1; m.c[q]=K; q=(X>9)&(X<23)&(Y<16.6)&(Z>17)&(Z<19); m.o[q]=1; m.c[q]=ZW
    q=(X>12)&(X<22.8)&(Y<12)&(Z>18)&(Z<40); m.o[q]=1; m.c[q]=ZW; q=(X>11)&(X<13)&(Y<4)&(np.abs(Z-26)<2.6); m.o[q]=1; m.c[q]=(228,144,4)
    W=(34.1,49.6,64.9,80.4); h=fase*np.pi/2
    for x in W: wiel(m,x,6.7,8.4,hoek=h,n=5,contra=((92,0,0) if kpev else D3) if x!=W[1] else ((128,0,0) if kpev else D2),y0=11.6,y1=15,**(dict(kl=(60,0,0),spaak=(160,0,0)) if kpev else {}))
    # cilinder (groen), kruiskop, schaarbeweging
    q=(X>88.6)&(X<100.4)&(Y>9)&(Y<18.8-glad((Z-17)/5)*2-glad((9-Z)/5)*2)&(Z>4.6)&(Z<20); m.o[q]=1; m.c[q]=K
    q=(X>74)&(X<89)&(np.abs(Z-14.2)<.7)&(Y>14)&(Y<17.4); m.o[q]=1; m.c[q]=GR2; q=(X>71)&(X<74)&(Y>13)&(Y<17.4)&(Z>12)&(Z<20); m.o[q]=1; m.c[q]=D1; q=(X>56)&(X<72)&(np.abs(Z-17.4)<.7)&(Y>15.4)&(Y<17); m.o[q]=1; m.c[q]=GR3
    stangen(m,W,W[1],76,6.7,8.4,fase,11.4,kl=(148,148,148) if kpev else (160,0,0))
    # hoofdluchtketel onder het huis
    q=(X>11)&(X<24.6)&(((Y-12)/6)**2+((Z-10.4)/4.6)**2<1); m.o[q]=1; m.c[q]=D2; m.c[q&((X<12)|(X>23.4)|(np.abs(X-17.6)<.6))]=D4
    for z in (8.4,12.6): q=(X>5.4)&(X<10.4)&(Y>15.6)&(Y<18.8)&(np.abs(Z-z)<.7); m.o[q]=1; m.c[q]=D1
    relief(m,{K:(K2,K3),D3:(D4,D2)},licht=.43,donker=.75)
    # rode rand langs de loopplank en onder het huis, cilinderdeksels
    zz((v.Z>19.8)&(v.Z<21)&(v.X>24.6)&(v.X<101),ROOD,1); zz((v.Z>17)&(v.Z<18.2)&(v.X>7)&(v.X<24.6),ROOD,1); zz((v.X>88.6)&(v.X<100.4)&(v.Z>5)&(v.Z<19)&((v.X<89.8)|(v.X>99.2)),K2,1); zz(((v.X-94.5)/2.2)**2+((v.Z-12)/2.6)**2<1,K3,1)
    # messing ketelbanden, handrail, leidingen
    kt=(v.Z>23)&(v.Z<44.4)
    for x in (34,44.9,54,64.8,75,86): zz((np.abs(v.X-x)<.6)&kt,BD,1,18)
    zz((np.abs(v.Z-38.5)<.6)&(v.X>26)&(v.X<100),K3,1,18); zz((np.abs(v.Z-30.5)<.6)&(v.X>28)&(v.X<44),D3,1)
    # luchtketel en luchtpomp op de loopplank
    q=(X>28)&(X<39)&(((Y-15)/2.8)**2+((Z-24.8)/3)**2<1); m.o[q]=1; m.c[q]=D3; m.c[q&((X<29.2)|(X>37.8))]=GR3
    q=(((X-46.6)/2.4)**2+((Y-14.6)/2.8)**2<1)&(Z>21)&(Z<36); m.o[q]=1; m.c[q]=D3; m.c[q&((np.abs(Z-28)<1)|(Z>35))]=GR3
    q=(np.abs(X-93.4)<2)&(Y>10)&(Y<15.6)&(Z>21)&(Z<30.6); m.o[q]=1; m.c[q]=D2
    # twee vierkante zandkasten met de stoomdom ertussen
    for x in (48.6,70): q=(np.abs(X-x)<3.5+.7*(Z>48.8))&(Y<5+.8*(Z>48.8))&(Z>41)&(Z<50.2); m.o[q]=1; m.c[q]=K; m.c[q&(Z>48.8)]=K3; m.c[q&(Z<44.6)]=K2
    e=((X-59.3)/4.2)**2+(Y/5.8)**2; q=(e<1-glad((Z-48.6)/3.6)**2*.7)&(Z>41)&(Z<52.2); m.o[q]=1; m.c[q]=K; m.c[q&(Z>50.4)]=K3; m.c[q&(Z<44.6)]=K2
    q=(np.abs(X-28.6)<2)&(Y<3)&(Z>42)&(Z<49.6); m.o[q]=1; m.c[q]=K2; m.c[q&(Z>48.4)]=MES; q=(np.abs(X-36)<.8)&(Y<1)&(Z>42)&(Z<48); m.o[q]=1; m.c[q]=MES
    # schoorsteen met Belgische schuine rand
    e=((X-96.4)/2.5)**2+(Y/3.4)**2; q=(e<1)&(Z>42)&(Z<53); m.o[q]=1; m.c[q]=D4; q=(((X-96.4)/3.2)**2+(Y/4.2)**2<1)&(Z>51.4)&(Z<53.4); m.o[q]=1; m.c[q]=D2; m.c[q&(Z>52.4)&(((X-96.4)/2)**2+(Y/2.8)**2<1)]=D5
    # ruiten, ovale nummerplaat, klinknagels, dak
    v.raam(8.6,14.6,31.4,42.4,rand=K2); v.raam(16,22.4,31.4,42.4,rand=K2); e=((v.X-15.6)/4.4)**2+((v.Z-26)/2.4)**2 if not kpev else np.maximum(np.abs(v.X-15.6)/4.4,np.abs(v.Z-26)/1.8); zz(e<1,MES,1); zz(e<.62,D4,1); zz((e<.5)&(np.abs(v.Z-26)<.8)&((v.X.astype(int)%2)==0),MES,1); zz((np.abs(v.Z-22.5)<.6)&(v.X>14)&(v.X<17.4),MES,1)
    if kpev: zz((v.X>8.4)&(v.X<23)&(v.Z>19)&(v.Z<30.6)&((v.X<9.4)|(v.X>22)|(v.Z<20)|(v.Z>29.6)),(160,0,0),1)      # rode sierbies
    dak=(X>-2.4)&(X<27)&(Y<19.2)&(Z>43.4)&(Z<52.4-(Y/19.2)**2.2*7); m.o[dak]=1; m.c[dak]=D3; m.c[dak&((X>26)|(Y>18.2)|(np.abs(X-12)<.5))]=D2; q=(X>10)&(X<17)&(Y<4)&(Z>51)&(Z<53.6); m.o[q]=1; m.c[q]=D2
    # rookkastdeur met messing nummer, lampen, bufferbalk met rood middenstuk
    r=(Y/12.2)**2+((Z-33.7)/10.9)**2; f=m.o&(X>101)&(X<103)&(Z>24)&(r<1.02); m.c[f]=D4; m.c[f&(r>.78)]=D2; m.c[f&(np.abs(Z-39.4)<.6)&(Y<7)]=GR3; m.c[f&(np.abs(Z-30.5)<1.2)&(Y<5)&((Y.astype(int)%2)==0)&(not kpev)]=MES; m.c[f&(Y**2/2+(Z-35)**2/3<1)]=GR2
    q=(X>104)&(X<108.6)&(Y<18.8)&(Z>10)&(Z<16.4); m.o[q]=1; m.c[q]=ROOD
    q=(X>102)&(X<106.4)&(((Y-12.6)/2.4)**2+((Z-20.4)/2.9)**2<1); m.o[q]=1; m.c[q]=GR3; m.c[q&(X>105.4)&(((Y-12.6)/2.4)**2+((Z-20.4)/2.9)**2<.55)]=LAMP
    buffers(m,kl=D2,z=13); q=(X>1)&(X<8)&(Y<5)&(Z>10)&(Z<13); m.o[q]=1; m.c[q]=D3; m=verleng(m,8); return m.prep()
def tt81(fase=0,kpev=0):
    """drieassige tender 17.610, maten van dezelfde foto; hij is 74 voxels lang en steekt dus 8 voorbij de eigen lengte onder het huis van de loc"""
    L=74; m=Model(L=L,H=60); X,Y,Z=grid(m); v=V(m,42); K,K2,K3=KPEV if kpev else (SG,SG2,SG3); FR=(92,0,0) if kpev else ZW; FR2=(128,0,0) if kpev else D3; zz=lambda q,kl,d=2,my=20:v.zij(q,kl,d=d,maxy=my)
    b=(X>8.2)&(X<60)&(Y<18.8)&(Z>15.4)&(Z<33.2); m.o[b]=1; m.c[b]=K
    t=(X>19)&(X<62)&(Y<15.6)&(Z>=33)&(Z<42.4); m.o[t]=1; m.c[t]=K if kpev else D3; q=(X>59.4)&(X<67)&(Y<18.6)&(Z>15.4)&(Z<42.4)&((Y>15.4)|(X<62.4)|(Z<17)); m.o[q]=1; m.c[q]=K if kpev else D3
    g=(X>21)&(X<59)&(Y<13.4)&(Z>39.6)&(Z<43); m.o[g]=0; kol=(X>21)&(X<59)&(Y<13.4)&(Z>37)&(Z<45.6-((X-40)/18)**2*4+np.sin(X*1.7)*np.cos(Y*1.9)*.9); m.o[kol]=1; m.c[kol]=(16,16,16); m.c[kol&(np.sin(X*2.3+Y*1.7)>.7)]=D3
    for x in (25.4,42): zz((np.abs(v.X-x)<.5)&(v.Z>16)&(v.Z<32.4),K2,1)
    zz((np.abs(v.Z-np.interp(v.X,[30,36,50,53],[30,30,24.4,24.4]))<.6)&(v.X>30)&(v.X<60),K2,1); zz((np.abs(v.Z-31.5)<.6)&((v.X.astype(int)%3)==0)&(v.X<60),K2,1)
    relief(m,{K:(K2,K3),D3:(D4,D2)},licht=.43,donker=.76); zz((v.X>51)&(v.X<58)&(v.Z>17.4)&(v.Z<19.6)&((v.X.astype(int)%2)==0)&(not kpev),MES,1)
    if kpev: zz((v.X>10)&(v.X<58)&(v.Z>17)&(v.Z<30.4)&((v.X<11)|(v.X>57)|(v.Z<18)|(v.Z>29.4)),(160,0,0),1)
    # raam met uitsparingen, drie assen op ongelijke afstand, veren
    q=(X>7)&(X<66)&(Y<12)&(Z>5)&(Z<15.6); m.o[q]=1; m.c[q]=FR; q=(X>8)&(X<66)&(Y>15.4)&(Y<17.6)&(Z>8)&(Z<15.8); m.o[q]=1; m.c[q]=FR2
    for a,b_ in ((21.6,28.6),(39,51)): q=(X>a)&(X<b_)&(Y>15.4)&(Y<18)&(Z>8)&(Z<12.4); m.o[q]=0
    for x in (16.6,33.7,57):
        wiel(m,x,5,6.2,n=4,y0=12,y1=15.2,**(dict(kl=(60,0,0),spaak=(160,0,0)) if kpev else {})); q=(np.abs(X-x)<2.2)&(Y>15)&(Y<18.8)&(Z>4)&(Z<9.4); m.o[q]=1; m.c[q]=D1; m.c[q&(np.abs(X-x)<1)&(np.abs(Z-6.4)<1)]=GR2
        q=(np.abs(X-x)<5.4)&(Y>17)&(Y<18.8)&(np.abs(Z-(12.6-np.abs(X-x)*.25))<1); m.o[q]=1; m.c[q]=D1
    zz((v.X>57)&(v.X<66)&(v.Z>14)&(v.Z<15.4),ROOD,1)
    q=(X>4)&(X<8.4)&(Y<18.8)&(Z>10)&(Z<16.2); m.o[q]=1; m.c[q]=ROOD if kpev else D3; F,H=v.YF,v.ZF; k=lambda c,kl:v.voor(c,kl,d=1,vanaf=L-20,achter=True)
    for y in (12,16): k((np.abs(F-y)<.6)&(H>17)&(H<33),GR3)
    k((F>12)&(F<16)&(H>17)&(H<33)&((H.astype(int)%4)==0),GR3); q=(X>5.6)&(X<9)&(((Y-7)/2.4)**2+((Z-21)/2.9)**2<1); m.o[q]=1; m.c[q]=GR3; m.c[q&(X<6.8)&(((Y-7)/2.4)**2+((Z-21)/2.9)**2<.55)]=LAMP
    buffers(m,kl=D2,z=13,voor=False); q=(X>1.4)&(X<6)&((Y-12.5)**2+(Z-13)**2<4.4); m.o[q]=1; m.c[q]=D2; q=(X>65)&(X<72)&(Y<5)&(Z>10)&(Z<13); m.o[q]=1; m.c[q]=D3
    n=Model(L=L+8,H=60); n.o[8:8+L]=m.o; n.c[8:8+L]=m.c; return n.prep()      # midden op 33 van de 66
def ns6300(fase=0):
    """NS 6300 (1930), 2'D2', 17,385 m. Maten en kleuren van de fabrieksfoto en de ingekleurde plaat van 6303, neus naar 6317 in het Spoorwegmuseum"""
    L=164; m=Model(L=L); X,Y,Z=grid(m); v=V(m,35); K,K2,K3=SG,SG2,SG3; zz=lambda q,kl,d=2,my=20:v.zij(q,kl,d=d,maxy=my)
    q=(X>8)&(X<152)&(Y<10.6)&(Z>7)&(Z<24); m.o[q]=1; m.c[q]=ZW
    # ketel, lange Belpaire-vuurkist, rookkast
    q=(X>84)&(X<127)&((Y/11.8)**2+((Z-35.4)/11.2)**2<1); m.o[q]=1; m.c[q]=K
    q=(X>62)&(X<86.6)&(Y<13.6-glad((Z-41)/6)**2*3)&(Z>np.interp(X,[70,86.6],[21,27]))&(Z<47.4); m.o[q]=1; m.c[q]=K
    q=(X>126)&(X<144.6)&(((Y/12.4)**2+((Z-36)/12.2)**2<1)|((Y<9)&(Z>20)&(Z<34))); m.o[q]=1; m.c[q]=D3
    # loopplank; voor daalt hij schuin naar de bufferbalk
    q=(Y<18.8)&(X>62)&(X<152)&(Z>21.4)&(Z<23.4); m.o[q]=1; m.c[q]=D3; q=(Y<18.8)&(X>=150)&(X<158)&(np.abs(Z-np.interp(X,[150,154,158],[22.4,18.6,15.4]))<1.5); m.o[q]=1; m.c[q]=D2
    # waterbak met kolenbak erboven, cabine
    q=(X>4.6)&(X<np.interp(Z,[14,22,30],[41,38,35]))&(Y<18.8)&(Z>14)&(Z<33.4); m.o[q]=1; m.c[q]=K
    q=(X>9.6)&(X<26)&(Y<17-glad((Z-34)/12)*1.6)&(Z>=33.4)&(Z<45.6); m.o[q]=1; m.c[q]=K; g=(X>11)&(X<25)&(Y<13)&(Z>41); m.o[g]=0; kol=(X>11)&(X<25)&(Y<13)&(Z>38)&(Z<44.6+np.sin(X*1.7)*np.cos(Y*1.9)*.9); m.o[kol]=1; m.c[kol]=(16,16,16); m.c[kol&(np.sin(X*2.3+Y*1.7)>.7)]=D3
    cab=(X>24.6)&(X<63.4)&(Y<18.8)&(Z>21)&(Z<46.4); m.o[cab]=1; m.c[cab]=K; q=(X>40)&(X<63)&(Y<18.8)&(Z>13.4)&(Z<=21)&(X<np.interp(Z,[13,21],[48,54])); m.o[q]=1; m.c[q]=K
    W=(51.7,67.4,83.6,100); h=fase*np.pi/2
    for x in W: wiel(m,x,7.4,9.6,hoek=h,n=5,contra=D2,y0=11.6,y1=15)
    for x in (16,35.5,125.4,146.7): wiel(m,x,4.6,5.8,n=4,y0=11.6,y1=14.6)
    # grote cilinder met het stoomkanaal erboven
    q=(X>131.6)&(X<142)&(((Z-12.6)/6)**2+((Y-14)/5)**2<1); m.o[q]=1; m.c[q]=D2; m.c[q&((X<132.8)|(X>140.8))]=GR3; q=(X>132.6)&(X<140.6)&(Y>11)&(Y<18)&(Z>13)&(Z<24.6); m.o[q]=1; m.c[q]=D2
    q=(X>112)&(X<132)&(np.abs(Z-14.4)<.7)&(Y>14)&(Y<17.4); m.o[q]=1; m.c[q]=GR2
    stangen(m,W,W[3],118,7.4,9.6,fase,11.4)
    relief(m,{K:(K2,K3),D3:(D4,D2)},licht=.43,donker=.75)
    kt=(v.Z>25)&(v.Z<48)
    zz((np.abs(v.X-126)<.7)&kt,MES,1); zz((np.abs(v.X-98.6)<.6)&kt,D3,1); zz((np.abs(v.X-111.4)<.6)&kt,D3,1); zz((np.abs(v.X-86.4)<.6)&kt,K2,1); zz((np.abs(v.Z-41.5)<.6)&(v.X>66)&(v.X<144),GR2,1)
    q=(X>79)&(X<111)&(np.abs(Z-np.interp(X,[79,111],[34,27]))<.8)&(Y>11.6)&(Y<14); m.o[q]=1; m.c[q]=GR1
    # luchtketel onder de loopplank, twee pompen
    q=(X>57)&(X<82)&(((Y-16)/2.8)**2+((Z-19)/3.2)**2<1); m.o[q]=1; m.c[q]=D1; m.c[q&((X<58.2)|(X>80.8)|(np.abs(X-65)<.6)|(np.abs(X-74)<.6))]=GR3
    for x in (89.6,98.4): q=((X-x)/2.2)**2+((Y-14.4)/2.8)**2<1; q&=(Z>23)&(Z<34.6); m.o[q]=1; m.c[q]=D3; m.c[q&((np.abs(Z-28.6)<1)|(Z>33.4))]=GR3
    # cabine-indeling: grote zijruit, deur met stangen en treden, nummerplaat, gele lijnen
    zz((v.X>34.6)&(v.X<53.4)&(v.Z>34.4)&(v.Z<44.6),D4); zz((v.X>35.6)&(v.X<43)&(v.Z>35.4)&(v.Z<43.6),RUIT); zz((v.X>44)&(v.X<52.4)&(v.Z>35.4)&(v.Z<43.6),RUIT)
    e=((v.X-54.4)/4.2)**2+((v.Z-29.6)/2.4)**2; zz(e<1,MES,1); zz(e<.62,D4,1); zz((e<.5)&(np.abs(v.Z-29.6)<.8)&((v.X.astype(int)%2)==0),MES,1)
    for x in (41.6,47.4): zz((np.abs(v.X-x)<.5)&(v.Z>14)&(v.Z<34),GR1,1)
    for z in (9,12.6): q=(X>42)&(X<47)&(Y>16)&(Y<18.8)&(np.abs(Z-z)<.7); m.o[q]=1; m.c[q]=GR3
    zz((v.X>6)&(v.X<34)&(v.Z>15.4)&(v.Z<32)&((v.X<7)|(v.X>33)|(v.Z<16.4)|(v.Z>31)),(60,88,48),1); zz((v.X>27)&(v.X<62)&(v.Z>23)&(v.Z<33)&((v.X<28)|(v.X>61)|(v.Z<24))&~((v.X>40)&(v.X<49)),(60,88,48),1)
    dak=(X>24)&(X<66)&(Y<19)&(Z>45)&(Z<52.6-(Y/19)**2.2*6.4); m.o[dak]=1; m.c[dak]=(84,28,16); m.c[dak&((X<25)|(X>65)|(Y>18))]=(108,44,28); q=(X>43)&(X<52)&(Y<5)&(Z>51)&(Z<54); m.o[q]=1; m.c[q]=(64,20,8)
    # dom, veiligheidskleppen, schoorsteen, lampen
    e=((X-106.8)/4.6)**2+(Y/6)**2; q=(e<1-glad((Z-50)/3.4)**2*.6)&(Z>43)&(Z<53); m.o[q]=1; m.c[q]=K; m.c[q&(Z>51)]=K3
    q=(np.abs(X-71)<3)&(Y<3)&(Z>46)&(Z<51); m.o[q]=1; m.c[q]=MES
    e=((X-133.6)/2.8)**2+(Y/3.8)**2; q=(e<1)&(Z>46)&(Z<53.6); m.o[q]=1; m.c[q]=D4; q=(((X-133.6)/3.6)**2+(Y/4.8)**2<1)&(Z>51.4)&(Z<54); m.o[q]=1; m.c[q]=KOP; m.c[q&(Z>53)&(((X-133.6)/2.4)**2+(Y/3.2)**2<1)]=D5
    q=(X>143.6)&(X<148)&(Y**2/7+(Z-46.6)**2/9<1); m.o[q]=1; m.c[q]=GR2; m.c[q&(X>147)&(Y**2/7+(Z-46.6)**2/9<.55)]=LAMP
    f=m.o&(X>143.6)&(X<145)&(Z>24); r=(Y/12.4)**2+((Z-36)/12.2)**2; m.c[f&(r>.8)&(r<1)]=D1; m.c[f&(r<=.8)]=D4; m.c[f&(np.abs(Z-41.5)<.6)&(Y<8)]=GR1; m.c[f&(Y**2/3+(Z-37)**2/4<1)]=GR1
    # windleiplaten met ronde bovenhoek
    ho=np.where(X>150,((X-150)/4)**2+(np.maximum(Z-36.4,0)/4)**2<1,True); q=(X>129)&(X<154)&(Z>22)&(Z<40.4)&(Y>17.2)&(Y<18.8)&ho; m.o[q]=1; m.c[q]=D3; zz((v.X>129)&(v.X<154)&(v.Z>22)&(v.Z<40.6)&((v.Z>39.4)|(v.X<130)),GR3,1)
    for x in (133,139.6,146): zz((v.X>x)&(v.X<x+3)&(v.Z>24)&(v.Z<26.4),D5,1)
    q=(X>157)&(X<160)&(Y<18.8)&(Z>10)&(Z<16.6); m.o[q]=1; m.c[q]=ROOD; v.voor((v.ZF>12.4)&(v.ZF<14.6)&(v.YF<6)&((v.YF.astype(int)%2)==0),CR,d=1,vanaf=154)
    q=(X>153)&(X<158.4)&(((Y-12.6)/2.6)**2+((Z-19.6)/3.1)**2<1); m.o[q]=1; m.c[q]=GR1; m.c[q&(X>157.4)&(((Y-12.6)/2.6)**2+((Z-19.6)/3.1)**2<.55)]=LAMP
    # achterkant: ladder, lampen, bufferbalk
    q=(X>2.6)&(X<6)&(Y<18.8)&(Z>10)&(Z<16); m.o[q]=1; m.c[q]=ROOD; F,H=v.YF,v.ZF; k=lambda c,kl:v.voor(c,kl,d=1,vanaf=L-20,achter=True)
    k((np.abs(F-14)<.6)&(H>17)&(H<33),GR3); k((np.abs(F-10)<.6)&(H>17)&(H<33),GR3); k((F>10)&(F<14)&(H>17)&(H<33)&((H.astype(int)%4)==0),GR3); k((F-5)**2/7+(H-20)**2/8<1,LAMP)
    buffers(m,kl=D2,z=13); buffers(m,kl=D2,z=13,voor=False); return m.prep()
def cfl5500(fase=0):
    """CFL 5500 (1948, Baureihe 42). Maten van het zijaanzicht van 42 1592 op The-Blueprints (23,00 m met tender), kleuren naar foto's van CFL 5519"""
    L=164; m=Model(L=L,H=60); X,Y,Z=grid(m); v=V(m,36); K,K2,K3=D3,D4,D1; zz=lambda q,kl,d=2,my=20:v.zij(q,kl,d=d,maxy=my)
    q=(X>30)&(X<150)&(Y<10.6)&(Z>7)&(Z<18); m.o[q]=1; m.c[q]=D5
    # ketel, rookkast en vuurkist met schuine onderkant
    q=(X>40)&(X<122)&((Y/13.4)**2+((Z-39.8)/12.2)**2<1); m.o[q]=1; m.c[q]=K
    q=(X>120.6)&(X<146.8)&((Y/14)**2+((Z-39.8)/12.8)**2<1); m.o[q]=1; m.c[q]=K2
    q=(X>39)&(X<70)&(Y<13.2)&(Z>np.interp(X,[39,58,70],[17,17,28]))&(Z<41); m.o[q]=1; m.c[q]=K
    # smalle loopplank naast de vuurkist en de ketel, trede naar het voorplateau
    q=(Y<18.6)&(Y>11)&(X>39)&(X<121)&(Z>27.4)&(Z<29.2); m.o[q]=1; m.c[q]=K; zz((v.X>39)&(v.X<121)&(v.Z>28)&(v.Z<29.4),GR3,1)
    q=(Y<18.6)&(X>136)&(X<156)&(Z>15.4)&(Z<17.4); m.o[q]=1; m.c[q]=K
    for i in range(4): q=(X>121+i*4)&(X<126+i*4)&(Y>13)&(Y<18)&(np.abs(Z-(26.4-i*2.8))<.8); m.o[q]=1; m.c[q]=D1
    W=(45.6,62.1,79.4,97.4,115); h=fase*np.pi/2
    for x in W: wiel(m,x,7.5,8.8,hoek=h,n=5,contra=D3,y0=11.6,y1=15,rand=GR3)
    wiel(m,142,4.6,5.5,n=4,y0=11.6,y1=14.6)
    # cilinder met stoompijp, kruiskop, omkeerbeweging
    q=(X>126.6)&(X<136)&(Y>9)&(Y<18.8-glad((Z-22)/6)*3)&(Z>4.6)&(Z<29); m.o[q]=1; m.c[q]=K; m.c[q&((X<127.8)|(X>134.8))]=D1; zz(((v.X-131.2)/2.4)**2+((v.Z-11.4)/2.8)**2<1,D1,1)
    q=(X>106)&(X<127)&(np.abs(Z-14.6)<.8)&(Y>14)&(Y<17.4); m.o[q]=1; m.c[q]=GR2; q=(X>105)&(X<108)&(Y>13)&(Y<17.4)&(Z>12)&(Z<27.4); m.o[q]=1; m.c[q]=D1
    q=(X>84)&(X<120)&(np.abs(Z-np.interp(X,[84,106,120],[17,20,19]))<.7)&(Y>15.4)&(Y<17); m.o[q]=1; m.c[q]=GR3
    stangen(m,W,W[2],112,7.5,8.8,fase,11.4,kl=(160,0,0))
    # machinistenhuis: open achterkant, gebogen dak
    q=(X>12.6)&(X<40)&(Y<18.8)&(Z>21.6)&(Z<47)&((Y>16.4)|(X>37.4)|(Z<23.6)); m.o[q]=1; m.c[q]=D2; q=(X>26)&(X<38)&(Y<13)&(Z>23)&(Z<42); m.o[q]=1; m.c[q]=D5
    q=(X>16)&(X<40)&(Y<16)&(Y>12)&(Z>14)&(Z<22); m.o[q]=1; m.c[q]=K2
    for z in (10,14.6): q=(X>13.4)&(X<19.4)&(Y>15.6)&(Y<18.8)&(np.abs(Z-z)<.8); m.o[q]=1; m.c[q]=D1
    relief(m,{K:(K2,(64,64,64)),D2:(D3,D1),K2:(D5,D2)},licht=.43,donker=.75)
    zz((v.X>14)&(v.X<18.8)&(v.Z>24)&(v.Z<44),K2); v.raam(20.4,29.6,34.6,44.4,rand=GR3); v.tekst('5519',21,26,(252,212,0))
    for x in (13.6,19.4): zz((np.abs(v.X-x)<.5)&(v.Z>22)&(v.Z<40),GR3,1)
    dak=(X>11)&(X<41.4)&(Y<19.2)&(Z>45.4)&(Z<53.6-(Y/19.2)**2.2*6.6); m.o[dak]=1; m.c[dak]=K; m.c[dak&((X<12)|(X>40.4)|(Y>18.2)|(np.abs(X-26)<.5))]=D1; q=(X>25)&(X<35)&(Y<6)&(Z>52)&(Z<55); m.o[q]=1; m.c[q]=D2
    # ketelbanden, waspluggen, handrail, leidingen
    kt=(v.Z>29.6)&(v.Z<53)
    for x in (71.6,97,109,120.6): zz((np.abs(v.X-x)<.6)&kt,GR3 if x<120 else GR2,1)
    zz((np.abs(v.Z-43.5)<.6)&(v.X>46)&(v.X<119),GR3,1); [zz((np.abs(v.X-x)<.9)&(np.abs(v.Z-47)<.9),GR3,1) for x in (45.6,49.8,54,58.2,62.4)]
    # zandkoepel met zandpijpen, stoomdom, fluit, schoorsteen
    b_=np.interp(Z,[46,50.6,54.6],[5,7.4,7.4]); q=(np.abs(X-84.8)<b_)&(Y<np.interp(Z,[46,50.6,54.6],[10,8,6.4]))&(Z>45)&(Z<54.8); m.o[q]=1; m.c[q]=D2; m.c[q&(Z>53.6)]=D1; m.c[q&(np.abs(np.abs(X-84.8)-b_)<1)]=D1
    q=(((X-97.4)/6)**2+(Y/6)**2<1)&(Z>48)&(Z<54.4); m.o[q]=1; m.c[q]=D2; m.c[q&(Z>53.4)]=D1; q=((X-69)**2+Y**2<3)&(Z>50)&(Z<56); m.o[q]=1; m.c[q]=MES
    for s in (-1,1): zz((np.abs(v.X-84.8-s*(1.5+(46-v.Z)*.42))<.6)&(v.Z>30)&(v.Z<46),D1,1)
    e=((X-130.4)/3.5)**2+(Y/4.4)**2; q=(e<1)&(Z>50)&(Z<55); m.o[q]=1; m.c[q]=D2; m.c[q&(Z>54)]=D1; m.c[q&(e<.42)&(Z>54)]=D5
    # voedingspomp en twee luchtketels
    q=(((X-82.4)/3.2)**2+((Y-15.6)/3)**2<1)&(Z>19)&(Z<37.4); m.o[q]=1; m.c[q]=D2; m.c[q&((np.abs(Z-29)<1)|(Z>36.4)|(np.abs(Z-24)<.6))]=GR3
    for x in (87.4,92.8): q=(((X-x)/2.6)**2+((Z-19.4)/3)**2<1)&(Y>10)&(Y<17.6); m.o[q]=1; m.c[q]=D1; m.c[q&(Y>16.6)]=GR3
    # windleiplaten: los naast de rookkast, bovenrand iets naar binnen
    yp=18.8-glad((Z-39)/7)**2*2.4; q=(X>126.6)&(X<153.4)&(Z>31.8)&(Z<45.2)&(np.abs(Y-yp)<.8); m.o[q]=1; m.c[q]=D1; m.c[q&((X<127.6)|(X>152.4)|(Z>44)|(Z<33))]=GR3
    for x in (131,146): q=(np.abs(X-x)<.8)&(np.abs(Z-38)<.8)&(Y>12)&(Y<18.6); m.o[q]=1; m.c[q]=D1
    # rookkastdeur, lampen, plateau en bufferbalk
    r=(Y/14)**2+((Z-39.8)/12.8)**2; f=m.o&(X>145.4)&(X<148)&(Z>27)&(r<1); m.c[f]=D4; m.c[f&(r>.8)]=D1; m.c[f&(Y<.8)&(np.abs(Z-39)<5)]=GR3; m.c[f&(np.abs(Z-39)<.8)&(Y<5)]=GR3
    q=(X>146)&(X<149.4)&(Y**2/6.4+(Z-50)**2/8<1); m.o[q]=1; m.c[q]=GR3; m.c[q&(X>148.4)&(Y**2/6.4+(Z-50)**2/8<.6)]=LAMP
    q=(X>147)&(X<151)&((Y-10.6)**2/6+(Z-20.6)**2/8<1); m.o[q]=1; m.c[q]=GR3; m.c[q&(X>150)&((Y-10.6)**2/6+(Z-20.6)**2/8<.6)]=LAMP; q=(X>140)&(X<148)&(Y<9)&(Z>16)&(Z<27.6)&(X<np.interp(Z,[17,27],[148,144])); m.o[q]=1; m.c[q]=K2
    q=(X>154.6)&(X<158)&(Y<18.8)&(Z>10)&(Z<16.8); m.o[q]=1; m.c[q]=ROOD; v.voor((v.ZF>12.2)&(v.ZF<15)&(v.YF<6)&(v.YF>1)&((v.YF.astype(int)%2)==0),WIT,d=1,vanaf=150)
    q=(X>140)&(X<155)&(np.abs(Y-10)<1.6)&(Z>10)&(Z<15.6); m.o[q]=1; m.c[q]=K2
    buffers(m,kl=D2,z=13); rnd=(Y-12.5)**2+(Z-13)**2; q=m.o&(X>L-2); m.c[q&(rnd>5)]=WIT; m.c[q&(rnd<=5)]=D3; q=(X>2)&(X<14)&(Y<5)&(Z>10)&(Z<13); m.o[q]=1; m.c[q]=K2; return m.prep()
def tt5500(fase=0):
    """kuiptender van 42 1592, maten van dezelfde tekening; bak loopt tot boven de koppeling door, daarom steekt hij voorbij de eigen lengte"""
    L=94; m=Model(L=L,H=60); X,Y,Z=grid(m); v=V(m,40); K,K2,K3=D3,D4,D1; zz=lambda q,kl,d=2,my=20:v.zij(q,kl,d=d,maxy=my)
    # halfronde kuip en de kolenbak met schuine achterwand
    b=(X>11.4+(Y/18.8)**6*1.6)&(X<91.4)&(Z>15)&(Z<35.8)&((Y<18.8)&((Z>25)|((Y/18.8)**2+((25-Z)/10)**2<1))); m.o[b]=1; m.c[b]=K
    t=(X>np.interp(Z,[35,51],[44.8,49.6]))&(X<92)&(Y<np.interp(Z,[35,39,51],[17,16,15.4]))&(Z>=35)&(Z<51.2); m.o[t]=1; m.c[t]=K
    g=t&(X>52)&(X<90)&(Y<13)&(Z>47); m.o[g]=0; kol=(X>51)&(X<90)&(Y<13)&(Z>44)&(Z<51.4-((X-70)/19)**2*2+np.sin(X*1.7)*np.cos(Y*1.9)*.9); m.o[kol]=1; m.c[kol]=(16,16,16); m.c[kol&(np.sin(X*2.3+Y*1.7)>.7)]=D3
    for x in (54.4,65,75.4,85.4): q=(np.abs(X-x)<.8)&(Y<18-(Z-36)*.3)&(Y>14)&(Z>35)&(Z<41); m.o[q]=1; m.c[q]=D1
    relief(m,{K:(K2,(64,64,64))},licht=.43,donker=.77)
    zz((np.abs(v.Z-34.5)<.6)&(v.X>12)&(v.X<91),GR3,1); r=(v.X>14)&(v.X<89)&(v.Z>19)&(v.Z<32); zz(r&((v.X<15)|(v.X>88)|(v.Z<20)|(v.Z>31)),MES,1); v.tekst('CFL',72,23,(252,212,0)); zz((np.abs(v.X-40)<.5)&(v.Z>20)&(v.Z<31),K2,1)
    q=(X>20)&(X<36)&(Y<9)&(Z>35)&(Z<37.4); m.o[q]=1; m.c[q]=D2
    # onderstel: raam, kist, twee draaistellen
    q=(X>8)&(X<91)&(Y<14)&(Z>10)&(Z<16.6); m.o[q]=1; m.c[q]=K2; q=(X>62)&(X<73)&(Y>12)&(Y<18)&(Z>13)&(Z<17.6); m.o[q]=1; m.c[q]=D1
    draaistel(m,(22.2,41.6),6,kl=D2); draaistel(m,(66.6,85.8),6,kl=D2)
    q=(X>6)&(X<9.6)&(Y<18.8)&(Z>10)&(Z<16.8); m.o[q]=1; m.c[q]=ROOD
    F,H=v.YF,v.ZF; k=lambda c,kl:v.voor(c,kl,d=1,vanaf=L-20,achter=True)
    for y in (3,7): k((np.abs(F-y)<.6)&(H>17)&(H<35),GR3)
    k((F<7)&(F>3)&(H>18)&(H<35)&((H.astype(int)%4)==0),GR3)
    q=(X>9)&(X<12)&((Y-12.4)**2/5+(Z-21)**2/7<1); m.o[q]=1; m.c[q]=GR3; m.c[q&(X<10)&((Y-12.4)**2/5+(Z-21)**2/7<.6)]=LAMP
    buffers(m,kl=D2,z=13,voor=False); q=(X>1.6)&(X<9)&((Y-12.5)**2+(Z-13)**2<5); m.o[q]=1; m.c[q]=D2; n=Model(L=L+12,H=60); n.o[12:12+L]=m.o; n.c[12:12+L]=m.c; return n.prep()      # 12 voor en 24-12 achter: midden blijft op 41
def huifloc(soort):
    """dieselloc met hoge cabine en twee huiven. NMBS 77 naar het schema op Belrail (15,59 m; draaistellen 7,70 m, asafstand 2,40 m), NS 6400 naar de maten van de MaK DE 6400 (14,40 m; 7,40 en 2,40 m)"""
    B=soort=='hld77'; L=164 if B else 148; m=Model(L=L); X,Y,Z=grid(m); v=V(m,41); zz=lambda q,kl,d=2,my=20:v.zij(q,kl,d=d,maxy=my); GL,GL2,GL3=(252,192,0),(212,156,32),(252,208,0)
    c0,c1,h0,h1,ht,xs=(34.3,59.6,10.6,153.6,42.4,(28.5,54.6,109.8,135.1)) if B else (44.6,69.6,10.4,137.6,41.4,(23.6,48.3,99.7,124.4))
    H,H2,H3=((168,168,168),(132,132,132),(200,200,200)) if B else ((68,76,92),(52,60,72),(88,96,112)); C,C2,C3=((216,216,216),(184,184,184),(232,232,232)) if B else (GL,GL2,GL3)
    # raam met bordessen, huiven, cabine met schuine voor- en achterruit
    q=(X>5.6)&(X<L-5.6)&(Y<20)&(Z>14)&(Z<19); m.o[q]=1; m.c[q]=D3
    hu=(X>h0)&(X<h1)&(Y<13.2-glad((Z-ht+4)/4)**2*1.6)&(Z>18)&(Z<ht); m.o[hu]=1; m.c[hu]=H
    hel=glad((Z-37)/10)*2.6; cab=(X>c0+hel)&(X<c1-hel)&(Y<20.2-glad((Z-37)/10)*2.6)&(Z>18)&(Z<48.4); m.o[cab]=1; m.c[cab]=C
    for a,b in ((h0-.1,h0+(9 if not B else 5)),(h1-(9 if not B else 5),h1+.1)): m.c[hu&(X>a)&(X<b)]=GL      # gele uiteinden
    relief(m,{H:(H2,H3),C:(C2,C3),GL:(GL2,GL3)} if B else {H:(H2,H3),GL:(GL2,GL3)},licht=.43,donker=.77)
    dak=(X>c0-3.4)&(X<c1+3.4)&(Y<20.2-glad((np.abs(X-(c0+c1)/2)-(c1-c0)/2)/3.4)*3)&(Z>47)&(Z<52-(Y/20)**2.4*3); m.o[dak]=1; m.c[dak]=D2; m.c[dak&((Y>18.6)|(X<c0-2.4)|(X>c1+2.4))]=D1
    for x in (c0+6,c1-6): q=(np.abs(X-x)<2)&(np.abs(Y-8)<1.2)&(Z>49)&(Z<52.4); m.o[q]=1; m.c[q]=GR3
    # cabineruiten rondom, deur, nummer
    w=c1-c0; zz((v.X>c0+3.4)&(v.X<c1-3.4)&(v.Z>37)&(v.Z<46.8),D3)
    for a,b in ((4.4,w*.36),(w*.36+1,w*.64),(w*.64+1,w-4.4)): zz((v.X>c0+a)&(v.X<c0+b)&(v.Z>38)&(v.Z<46),RUIT)
    vr=cab&((X<c0+hel+1.6)|(X>c1-hel-1.6))&(Z>ht-3.4 if B else Z>38)&(Z<46.4)&(Y<17.4); m.c[vr]=D3; m.c[vr&(Y<16.4)&(Y>.8)&(Z>39)&(Z<45.6)]=RUIT; vr=cab&((X<c0+hel+1.6)|(X>c1-hel-1.6))&(Z>30)&(Z<40)&(Y<18.4)&(Y>14.2); m.c[vr]=RUIT
    if B: zz((v.X>c0)&(v.X<c1)&(v.Z>19)&(v.Z<24.4),(0,36,132)); v.tekst('7784',int(c0)+5,27,D2); zz((v.X>c0+9)&(v.X<c0+15)&(v.Z>20.4)&(v.Z<23),WIT,1)
    else: v.nslogo(int(c0)+6,29); v.tekst('6401',int(c0)+5,22,D4)
    zz((np.abs(v.X-(c1-3))<.5)&(v.Z>19)&(v.Z<37),D2 if B else GL2,1)
    # huiven: kastdeuren, rode lijn of gele dakrand, roosters bij de radiateur, uitlaat
    in_=lambda a,b:(v.X>a)&(v.X<b)&(v.Z>19)&(v.Z<ht-2.6)
    for x in [h0+11]+[c1+6+i*9.4 for i in range(int((h1-c1-14)/9.4))]: zz((np.abs(v.X-x)<.5)&in_(h0,h1),H2,1)
    if B: zz((np.abs(v.Z-(ht-2))<.7)&(((v.X>h0)&(v.X<c0))|((v.X>c1)&(v.X<h1))),(196,0,0),1)
    for a,b,z0,z1 in ((h1-22,h1-7,24,37),(h0+(6 if B else 10),h0+(13 if B else 18),26,36),(c1+4,c1+16,27,34)): zz((v.X>a)&(v.X<b)&(v.Z>z0)&(v.Z<z1),D3); zz((v.X>a+1)&(v.X<b-1)&(v.Z>z0+1)&(v.Z<z1-1)&((v.Z.astype(int)%2)==0),D1,1)
    top=hu&(Z>ht-1.2)&(Y<11); m.c[top&(m.c[...,2]>40)]=D1 if B else (76,84,100)
    for x in (h1-12,h1-24): q=((X-x)**2/22+Y**2/30<1)&(Z>ht-1.4)&(Z<ht+1.4); m.o[q]=1; m.c[q]=D2; m.c[q&((X-x)**2/22+Y**2/30<.6)]=D4
    q=(np.abs(X-c1-9)<3)&(Y<4)&(Z>ht-1)&(Z<ht+3.4); m.o[q]=1; m.c[q]=D3
    # gele leuningen langs de loopplank en op de bordessen, treden, bufferbalk
    q=(((X>14)&(X<c0))|((X>c1)&(X<L-14)))&(np.abs(Y-19.6)<.6)&((np.abs(Z-32.5)<.6)|(np.abs(Z-26)<.6)); m.o[q]=1; m.c[q]=GL
    for x in [14.4,c0-1.4,c1+1.6,L-14.4]+[c1+1.6+(L-16-c1)*i/5 for i in range(1,5)]: leuning(m,x,19,33,y=19.6,kl=GL)
    for e_ in (X,L-X):
        q=(np.abs(e_-6.4)<.6)&(((np.abs(Y-19.4)<.6)&(Z>9)&(Z<34))|((np.abs(Y-11)<.6)&(Z>19)&(Z<34))|((Y>10.6)&(Y<19.8)&((np.abs(Z-33.4)<.6)|(np.abs(Z-26)<.6)))); m.o[q]=1; m.c[q]=GL
        q=(e_>5)&(e_<8)&(Y<20)&(Z>9)&(Z<19); m.o[q]=1; m.c[q]=D3 if B else GL
        q=(e_>8)&(e_<16)&(Y>14)&(Y<20)&(Z>5)&(Z<14.4)&(e_<np.interp(Z,[5,14],[13,16])); m.o[q]=1; m.c[q]=D3; m.c[q&(Y>18.4)&((np.abs(Z-6.4)<.7)|(np.abs(Z-10.6)<.7))]=GL
    for ach in (False,True):
        k=lambda c,kl,d=2:v.voor(c,kl,d=d,vanaf=L-16,achter=ach); F,H_=v.YF,v.ZF
        r=(np.abs(F-9.5)<2.6)&(np.abs(H_-23)<2.2); k(r,GR3); k((np.abs(F-9.5)<1.7)&(np.abs(H_-23)<1.4),LAMP); k((F<1.7)&(np.abs(H_-38.5)<1.6),LAMP); k((F<7)&(H_>27)&(H_<35),GL2,1); buffers(m,kl=D3,z=13,voor=not ach)
    draaistel(m,xs[:2],6.2); draaistel(m,xs[2:],6.2)
    t0,t1=(67,97) if B else (62.6,85.4); q=(X>t0)&(X<t1)&(Y<18.6)&(Z>3.6)&(Z<14.4); m.o[q]=1; m.c[q]=GR3 if B else D2; m.c[q&((X<t0+1)|(X>t1-1)|(Z<4.6))]=D3
    return m.prep()
def relief(m,tinten,licht=.47,donker=.70):
    """tinten: {kleur:(donkerder,lichter)}; bolle randen krijgen de lichte tint, binnenhoeken de donkere"""
    o=np.pad(m.o,2).astype(np.float32)
    for ax in range(3): o=sum(np.roll(o,q,ax) for q in range(-2,3))/5
    o=o[2:-2,2:-2,2:-2]; c=m.c.copy()
    for kl,(d,l) in tinten.items():
        k=m.o&(np.abs(c-np.array(kl)).sum(-1)<6); m.c[k&(o<licht)]=l; m.c[k&(o>donker)]=d
def verleng(m,e):
    """zelfde model met e voxels extra ruimte voor en achter, voor een overgang naar de volgende bak"""
    n=Model(L=m.L+2*e,H=m.H); n.o[e:e+m.L]=m.o; n.c[e:e+m.L]=m.c; return n
def balg(m,a,b,hw=13.4,z1=41):
    X,Y,Z=grid(m); q=(X>a)&(X<b)&(Y<hw)&(Z>12)&(Z<z1-(Y/hw)**4*3)&~m.o; m.o[q]=1; m.c[q]=np.where((X.astype(int)%3==0)[...,None],np.float32(D4),np.float32((16,52,24)))[q]
def nm12(fase=0):
    """NMBS type 12 (1939). Maten van het zijaanzicht op The-Blueprints (21,19 m met tender, drijfwielen 2,10 m), details naar foto's van 12.004"""
    import math; L=132; m=Model(L=L,H=60); X,Y,Z=grid(m); v=V(m,37); K,DK,K2,S=(32,72,44),(16,52,24),(56,96,72),(252,212,0)
    q=(X>3)&(X<112)&(Y<11)&(Z>7)&(Z<24); m.o[q]=1; m.c[q]=ZW
    q=(X>13)&(X<108)&((Y/13.8)**2+((Z-36.6)/14)**2<1); m.o[q]=1; m.c[q]=DK; q=(X>13)&(X<84)&(Y<12.6)&(Z>20)&(Z<36); m.o[q]=1; m.c[q]=DK
    # wielen (ovaal in voxels: rond op het scherm)
    hoek=fase*math.pi/2; sx,sz=4.2*math.cos(hoek),5*math.sin(hoek); rx,rz=10.2,12.2; X1,X2=44.2,65.8
    for x in (X1,X2):
        d=((X-x)/rx)**2+((Z-rz)/rz)**2; w=(Y>12)&(Y<15.2); q=w&(d<1); m.o[q]=1; m.c[q]=(100,100,100); m.c[q&(d<.84)]=D3; k=q&(d<.68); m.c[k]=D5
        m.c[k&(np.abs(np.sin((np.arctan2((Z-rz)/rz,(X-x)/rx)-hoek)*6))<.36)]=(80,80,80); m.c[k&((X-x)*-sx/4.2+(Z-rz)*-sz/5>5.4)]=D2; m.c[q&(d<.045)]=(100,100,100)
    for x,a_,b_ in ((18.7,5.8,7.2),(91.5,4.7,5.6),(112.2,4.7,5.6)): d=((X-x)/a_)**2+((Z-b_)/b_)**2; q=(d<1)&(Y>12)&(Y<15.2); m.o[q]=1; m.c[q]=(80,80,80); m.c[q&(d<.7)]=D5; m.c[q&(d<.7)&(np.abs(np.sin(np.arctan2(Z-b_,X-x)*4))<.4)]=D1; m.c[q&(d<.08)]=GR3
    # cilinder en stangen
    q=((Z-17.4)**2+(Y-12.4)**2<18)&(X>88)&(X<106); m.o[q]=1; m.c[q]=D1; m.c[q&((X<89.4)|(X>104.6))]=GR3; q=((Z-22.4)**2+(Y-12)**2<5)&(X>86)&(X<107); m.o[q]=1; m.c[q]=D2; q=(X>84)&(X<112)&(Y<14)&(Z>7)&(Z<13); m.o[q]=1; m.c[q]=ZW
    q=(X>X1+sx-2)&(X<X2+sx+2)&(np.abs(Z-rz-sz)<1.6)&(Y>15.2)&(Y<16.8); m.o[q]=1; m.c[q]=(132,132,132); m.c[q&(np.abs(Z-rz-sz)<.6)&(X>X1+sx+1.6)&(X<X2+sx-1.6)]=(160,0,0)
    x1=X2+sx; t=np.clip((X-x1)/(88-x1),0,1); q=(X>x1)&(X<89)&(np.abs(Z-(rz+sz*(1-t)+t*5.2))<1.1)&(Y>15.4)&(Y<16.8); m.o[q]=1; m.c[q]=(116,116,116)
    # korte cabine, achter open, met schuine overgang naar de ketel
    wand=(X>0)&(X<15.6)&(Y<18.4)&(Z>9)&(Z<45.4)&((Y>16)|(X>13.6)|(Z<13)); m.o[wand]=1; m.c[wand]=K; q=(X>5)&(X<14)&(Y<16)&(Z>12)&(Z<45); m.o[q]=1; m.c[q]=ZW
    ov=(X>15)&(X<22.6)&(Y<18.4-(X-15)*.55)&(Z>30)&(Z<46.4-(X-15)*1.0); m.o[ov]=1; m.c[ov]=K
    # zijbekleding met hoge kuif, wielkast met schuine randen, opening bij de cilinder
    zt=np.interp(X,[0,71,75,79,82.6,86,132],[35.6,35.6,36.6,39.6,43.6,46.2,46.2]); xe=np.interp(Z,[20,32.5,38,41.2,44.4,46.3],[118.4,117.4,115.6,113.4,109.4,104]); hw=18.4-glad((X-98)/21)**2*3.2
    kast_=(Y>hw-2.4)&(Y<hw)&(X>0)&(X<xe)&(Z<zt)&(Z>np.where(X<84,9,3.4)); boog=(Z<25.6-glad((np.abs(X-56.4)-13)/5)**2*3)&(X>np.interp(Z,[9,25.6],[26,38.4]))&(X<np.interp(Z,[9,25.6],[84.6,74])); gat=((X-98)/13.8)**4+((Z-16.2)/7.8)**4<1
    k_=kast_&~boog&~gat; m.o[k_]=1; m.c[k_]=K; dek=(X>16)&(X<82)&(Y<hw)&(Y>9)&(Z>zt-1.4)&(Z<zt); m.o[dek]=1; m.c[dek&(Y<hw-2)]=DK; m.c[dek&(Y>=hw-2)]=K
    # onderste neus en bol neusschild
    y=Y/18.4; o=(X>111)&(X<np.interp(Z,[3,6,9.5,17,23.2],[123.4,125.6,127,127,126.6])-y**2.5*13)&(Y<16.4)&(Z>3.4)&(Z<23.2); m.o[o]=1; m.c[o]=K2
    sch=(X>86)&(X<np.interp(Z,[23,27.5,32.5,38,42.8,46.6,49.4,50.8],[126.4,125.2,123.6,120.6,117,112.6,106,98])-(Y/14.8)**2.3*11.5)&(Y<14.8-glad((Z-26)/25)**2*5.2)&(Z>23.2)&(Z<50.8-(Y/14)**2.6*5); m.o[sch]=1; m.c[sch]=K2
    m.c[sch&(X<xe+1.8)&(Y>8.4)&(Z<zt+1.4)]=D5; m.c[sch&(X<99)&(Z>41)]=DK
    # biezen op de hoogtes van de tekening, vooraan omlaag gebogen
    bocht=glad((v.X-99)/22)**2*6.4
    for z,x0,x9 in ((38.5,84,L),(34.5,1,L),(27.5,1,L),(20.5,1,32)): v.zij((np.abs(v.Z-z+bocht)<.56)&(v.X>x0)&(v.X<x9),S,d=1,maxy=7)
    # ruiten, nummerplaat, fabrieksplaat, luchtroosters
    v.raam(1,8.4,35.8,45.4,rand=DK); v.raam(8.8,15.2,35.8,45.4,rand=DK); q=(v.X>16.2)&(v.X<21)&(v.Z>36.4)&(v.Z<43.6-(v.X-16.2)*1.3); v.zij(q,(48,52,84))
    e=((v.X-7.4)/4)**2+((v.Z-31)/1.8)**2; v.zij(e<1,D4,d=1); v.zij((e<1)&(np.abs(v.Z-31)<.6)&((v.X.astype(int)%2)==0),S,d=1); v.zij((np.abs(v.X-7.4)<2.4)&(np.abs(v.Z-24)<1.1),(128,0,0),d=1)
    for x in (16.5,18.5,20.5): v.zij((np.abs(v.X-x)<.5)&(v.Z>23)&(v.Z<34)&(np.abs(v.Z-27.5)>.6),DK,d=1,maxy=5)
    # plaatnaden en klinknagels
    for x in (15.5,38.5,56.5,83.5): v.zij((np.abs(v.X-x)<.6)&(v.Z>10)&(v.Z<35)&(np.abs(v.Z-34.5)>.6)&(np.abs(v.Z-27.5)>.6)&(np.abs(v.Z-20.5)>.6),DK,d=1,maxy=5)
    v.zij((np.abs(v.Z-10.5)<.6)&(v.X<27)&((v.X.astype(int)%3)==0),DK,d=1,maxy=5); v.zij((np.abs(v.Z-5.5)<.6)&(v.X>86)&(v.X<118)&((v.X.astype(int)%3)==0),DK,d=1,maxy=8)
    # ketel: banden, handrail, leidingen, pomp, domdeksels
    ket=(v.X>23)&(v.X<78)&(v.Z>36.5)
    for x in (26.5,38.5,50.5,62.5,74.5): v.zij((np.abs(v.X-x)<.6)&ket,D3,d=1,maxy=18)
    v.zij((np.abs(v.Z-43.5)<.6)&ket,(100,100,100),d=1,maxy=18); v.zij((np.abs(v.Z-39.5)<.6)&(v.X>24)&(v.X<60),D1,d=1,maxy=18)
    q=(np.abs(X-66)<2.4)&(Y>10)&(Y<16.4)&(Z>35)&(Z<45); m.o[q]=1; m.c[q]=D3; m.c[q&(np.abs(Z-41)<1)]=GR3
    for x,a_ in ((30,9),(47,5),(88,7)): q=((X-x)**2/a_+Y**2/9<1)&(Z>48)&(Z<51.8); m.o[q]=1; m.c[q]=DK
    q=m.o&(Z<12)&(np.abs(m.c-np.array(K)).sum(-1)<6)&(X<84); m.c[q]=DK
    relief(m,{K:(DK,K2),DK:(D5,K),K2:(K,(76,116,88))},licht=.43,donker=.74)
    # sleuf, nummer, lamp, schoorsteen
    F,H=v.YF,v.ZF; k=lambda c,kl,d=2:v.voor(c,kl,d=d,vanaf=L-50); k((np.abs(H-23.2)<.7),K,1); k((F<1.2)&(H>21)&(H<49.6),D5,3)
    for a_ in (2.5,4.5,6.5,7.5): k((np.abs(F-a_)<.6)&(H>29)&(H<32.4),S,1)
    d=F**2+(H-18)**2; k(d<13,D3); k(d<6.4,LAMP); q=((X-101.7)**2/22+Y**2/8<1)&(Z>48)&(Z<52); m.o[q]=1; m.c[q]=D5
    buffers(m,kl=GR3,z=11.6); m=verleng(m,10); X,Y,Z=grid(m)
    # cabinedak steekt over de tender heen
    dak=(X>1.6)&(X<28)&(Y<18.4)&(Z>45.2)&(Z<51-(Y/18.4)**2*5.2); m.o[dak]=1; m.c[dak]=DK; m.c[dak&((X<2.6)|(np.abs(X-10)<.6)|(np.abs(X-19)<.6)|(X>27)|(Y>17.4))]=K; q=(X>12)&(X<18)&(Y<6)&(Z>49.6)&(Z<51.8); m.o[q]=1; m.c[q]=D3
    q=(X>5)&(X<10)&(Y<14)&(Z>9)&(Z<12); m.o[q]=1; m.c[q]=D3; return m.prep()
def tt12(fase=0):
    """drieassige tender 24.604 van 12.004, maten van dezelfde tekening"""
    L=82; m=Model(L=L,H=60); X,Y,Z=grid(m); v=V(m,38); K,DK,S=(32,72,44),(16,52,24),(252,212,0)
    b=(X>6.4+(Y/18.4)**5*2.4)&(X<80.6)&(Y<18.4-glad((13-Z)/4)**2*2.4)&(Z>9)&(Z<np.where(X>24,37,35)-(Y/18.4)**8*1); m.o[b]=1; m.c[b]=K
    t=(X>6.4+glad((Z-41)/6)**2*5)&(X<71.6)&(Y<14.8-glad((Z-40)/7)**2*4.4)&(Z>33)&(Z<47.2-glad((X-66)/6)*1.4); m.o[t]=1; m.c[t&(Z>35)]=DK
    g=t&(X>34)&(X<69)&(Y<9.6); m.o[g&(Z>44)]=0; m.c[g&(Z>40)]=ZW; k=(X>35)&(X<68)&(Y<9.2)&(Z>42)&(Z<46.4-((X-52)/17)**2*2.2+np.sin(X*1.7)*np.cos(Y*1.9)*.8); m.o[k]=1; m.c[k]=(16,16,16); m.c[k&(np.sin(X*2.3+Y*1.7)>.72)]=D3
    for z,x0 in ((34.5,27),(27.5,15),(20.5,15)): v.band(x0,79,z-.56,z+.56,S,d=1)
    for x in (24.5,42.5,60.5): v.zij((np.abs(v.X-x)<.6)&(v.Z>10)&(v.Z<36)&(np.abs(v.Z-34.5)>.6)&(np.abs(v.Z-27.5)>.6)&(np.abs(v.Z-20.5)>.6),DK,d=1)
    v.zij((np.abs(v.Z-11.5)<.6)&((v.X.astype(int)%3)==0),DK,d=1); v.zij((np.abs(v.Z-32.5)<.6)&((v.X.astype(int)%3)==0)&(v.X>24),DK,d=1); v.zij((v.X>66)&(v.X<76)&(v.Z>23)&(v.Z<26)&((v.X.astype(int)%2)==0),S,d=1)
    [v.zij((v.X>9)&(v.X<12)&(np.abs(v.Z-z)<1.4),D4,d=1) for z in (17,24,31)]
    relief(m,{K:(DK,(56,96,72)),DK:(D5,K)},licht=.43,donker=.74); leuning(m,13.6,15,33,y=18.8,kl=GR3)
    # drie assen in een vast raam, met aspotten en bladveren
    q=(X>9)&(X<79)&(Y<12)&(Z>5)&(Z<11); m.o[q]=1; m.c[q]=ZW
    for x in (24.2,44.3,64.8):
        d=((X-x)/5)**2+((Z-6.2)/6.2)**2; q=(d<1)&(Y>12)&(Y<15); m.o[q]=1; m.c[q]=(80,80,80); m.c[q&(d<.72)]=D5; m.c[q&(d<.72)&(np.abs(np.sin(np.arctan2(Z-6.2,X-x)*4))<.4)]=D1
        q=(np.abs(X-x)<2.2)&(Y>15)&(Y<18.4)&(Z>4)&(Z<8.6); m.o[q]=1; m.c[q]=(80,80,80); m.c[q&(np.abs(X-x)<1)&(np.abs(Z-6.2)<1)]=GR2; q=(np.abs(X-x)<6)&(Y>15)&(Y<17.4)&(Z>9.6-np.abs(X-x)*.12)&(Z<10.8); m.o[q]=1; m.c[q]=D3
    q=(X>78)&(X<82)&(Y<16)&(Z>9)&(Z<12); m.o[q]=1; m.c[q]=D3; f=m.o&(X>78.6)&(Z>12); m.c[f&(Y<7)&(Z<34)]=DK; m.c[f&(np.abs(Y-7.5)<.6)&(Z<34)]=GR3; m.c[f&(Y<6)&((Z.astype(int)%6)==0)&(Z<34)]=D3; buffers(m,kl=GR3,z=11.6,voor=False); q=(X>4)&(X<7.4)&(Y<18)&(Z>9)&(Z<14); m.o[q]=1; m.c[q]=D3; return m.prep()
