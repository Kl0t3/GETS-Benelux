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

def virm(deel,laad=False,panto=False):
    kop=deel!='mid'; m=Model(); X,Y,Z=grid(m); L=m.L
    hw=20.6-glad((Z-39)/18)**1.8*9; top=58-(Y/20.6)**3*4; low=(X<31)|((not kop)&(X>L-31)); top=np.where(low,50-(Y/20.6)**3*3,top)
    t=glad((Z-20)/38); fr=L-1.5-t**1.55*24-(Y/20.6)**2.6*(6+6*t)-glad((12-Z)/8)*3 if kop else np.full_like(X,L)
    bo=((X>7)&(X<50))|((X>180 if not kop else X>174)&(X<223 if not kop else X<214)); z0=np.where(bo,9.2,4.5); body=(Y<hw)&(Z<top)&(Z>z0)&(X<fr); m.o[body]=1; m.c[body]=GEEL; v=V(m,3)
    m.c[body&((Z>52)|((Y<hw-3)&(Z>46)))]=DAK; m.c[body&low&(Z>46)]=DAK
    B=NSBL; e=178 if kop else 196
    # de blauwe baan: bovendek -> schuin omlaag -> balkonhoogte, over de deuren heen en door naar de volgende bak
    def baan(x):
        lo=np.full_like(x,39.5); hi=np.full_like(x,51.5); t=glad((x-47)/11); lo=np.where(x<58,24+t*15.5,lo); hi=np.where(x<58,37.4+t*14.1,hi)
        if kop: t=glad((183-x)/13); lo=np.where(x>170,23.5+t*16,lo); hi=np.where(x>170,37.4+t*14.1,hi)
        else: t=glad((183-x)/11); lo=np.where(x>172,24+t*15.5,lo); hi=np.where(x>172,37.4+t*14.1,hi)
        return lo,hi
    lo,hi=baan(v.X); blauw_=(v.Z>lo)&(v.Z<hi)&(v.X>3)&(v.X<(199 if kop else L-3)); v.zij(blauw_,B); v.band(62,152,13.5,27,B)
    dk=np.where(blauw_[...,None],np.array(B,np.float32),np.array(GEEL,np.float32))
    for i in range(8): v.raam(61+i*13.6,72.4+i*13.6,41,50)
    for i in range(7): v.raam(65+i*12.2,76+i*12.2,15,25.5)
    for a in ((5,),(5,199))[not kop]: [v.raam(a+i*9.2,a+8.4+i*9.2,25.5,35.5) for i in range(3)]
    dr=((34,50),(178,194)) if kop else ((34,50),(180,196))
    for a,b in dr: v.deur(a,b,12.5,38,dk); open_deur(v,a,b,12.5,38) if laad else None
    v.band(0,L,4.4,9.6,(116,88,12),waar=is_(GEEL)); v.band(52,176,10,11,(200,152,0),waar=is_(GEEL),d=1); v.band(52,62,28.4,29.4,(212,164,0),waar=is_(GEEL),d=1); v.band(60,160,28.4,29.4,(212,164,0),waar=is_(GEEL),d=1)
    v.tekst('NS',64,31,B); v.tekst('2',171 if kop else 173,30,WIT) if False else None
    for a in (100,106,112,118): v.band(a,a+4,6,7.2,GR1,d=1)
    for a in (156,162): v.band(a,a+5,14,22,(204,156,0),d=1)
    plak(m,'BR_4110_middle1',5,50,0,9,6); plak(m,'BR_4110_middle1',5,50,0,9,172 if kop else L-51,spiegel=True)
    # dak: apparatuur van de KISS op de lage delen, luchtkoeling op het hoge deel
    pantograaf(m,0,50) if panto else plak(m,'BR_4110_middle1',160,200,58,59,4,ymax=0.1)
    for a in ((3,),(3,L-29) if not panto else (L-29,))[not kop]:
        for i in range(3): q=(np.abs(X-a-4-i*8)<2)&(Y>3)&(Y<7)&(Z>49)&(Z<52+i%2); m.o[q]=1; m.c[q]=(108,116,132)
    for a,b in ((58,86),(104,136),(150,170)):
        q=(X>a)&(X<b)&(Y<8)&(Z>57)&(Z<59.6); m.o[q]=1; m.c[q]=(108,116,132); q&=((X.astype(int)-a)%4==1)&(Y<6); m.c[q]=DAK2
    if kop:
        ed=fr-X; mz=20.5+glad((Y-11)/9)**1.6*16; k=m.o&(ed<11+glad((Z-22)/30)*13)&(Z>mz)&(X>150); m.c[k]=(52,60,72); m.c[m.o&(X>188)&(Z>50)]=(52,60,72)
        v.voor((v.ZF>28)&(v.ZF<45)&(v.YF<14.5-(v.ZF-28)*.12),D5); 
        r=v.ruis(); v.voor((v.ZF>29)&(v.ZF<44)&(v.YF<13.5-(v.ZF-28)*.12),(40,52,72)); v.voor((v.ZF>41.5)&(v.ZF<43.6)&(v.YF<11),(100,124,140)); v.voor((v.ZF>31)&(v.ZF<35)&(np.abs(v.YF-5)<1),D5)
        lichten(v,17,9,13); lichten(v,17,5.5,8,(196,0,0)); lichten(v,23,0,1.6); v.voor((v.ZF>7)&(v.ZF<16)&(v.YF<8),D4); v.voor((v.ZF>9)&(v.ZF<13)&(v.YF<3),GR3); v.voor((v.ZF<7),D2)
        v.band(198,204,14,37,(204,156,0),d=1); v.raam(198.5,203.5,24,36)
    eind_wand(m,v,kop); return m.prep()

def icm(deel,laad=False,panto=False,nieuw=False):
    """Koploper. nieuw=False: zoals geleverd (blauw recht afgesneden, cabinedeur, zwarte naad in de doorloopkop); nieuw=True: ICMm (blauw met ronde voorkant, dichte kop, koersbord)"""
    kop=deel!='mid'; m=Model(); X,Y,Z=grid(m); L=m.L; GY=(100,104,112); SK=(52,60,72); B=(0,52,160)
    hw=20.6-glad((Z-39)/9)**2*8; top=48-(Y/20.6)**2.6*5.5
    # neus: bijna recht van voren, ronde hoeken, onderaan de kap iets terug
    fr=L-3-(Y/20.6)**3.4*10-glad((Z-40)/9)**2*7-glad((11-Z)/7)**1.5*5 if kop else np.full_like(X,L)
    bo=((X>7)&(X<50))|((X>180)&(X<(221 if kop else 223))); z0=np.where(bo,9.4,6.5)
    if kop: z0=np.where(X>L-14,3.6,np.where(X>L-34,3.6+(L-14-X)*.29,z0))
    body=(Y<hw)&(Z<top)&(Z>z0)&(X<fr); m.o[body]=1; m.c[body]=GEEL; v=V(m,5)
    m.c[body&((Z>43)|((Y<hw-3)&(Z>40)))]=GY
    e=(214 if nieuw else 207) if kop else L-4; b=(v.X>4)&(v.X<e)&(v.Z>22.6)&(v.Z<41)
    if kop and nieuw: b&=(v.X<e-10)|(((v.X-e+10)/10)**2+((v.Z-31.8)/9.2)**2<1)
    v.zij(b,B); v.band(0,L,6,10,GR3,waar=is_(GEEL)); v.band(0,L,10,11,(204,156,0),waar=is_(GEEL),d=1)
    dr=((8,24),(168,184)) if kop else ((8,24),(206,222))
    for i in range(8 if kop else 10): v.raam(30+i*17,45+i*17,26,37.6)
    dk=np.where(((v.Z>22.6)&(v.Z<41))[...,None],np.array(B,np.float32),np.array(GEEL,np.float32))
    for a,b in dr: v.deur(a,b,10.5,40.4,dk,ramen=(13,3),midden=(12,40,110),frame=(30,44,84)); v.band(a,b,10.5,22.6,(150,112,0),waar=is_((30,44,84),(12,40,110)))
    for a,b in dr: open_deur(v,a,b,10.5,40.4) if laad else None
    if kop: v.tekst('NS',148,14,B if nieuw else D4)
    elif nieuw: v.tekst('NS',100,14,B)
    plak(m,'BR_4110_middle1',5,50,0,9,6); plak(m,'BR_4110_middle1',5,50,0,9,L-51,spiegel=True)
    for a in (60,96,126) if kop else (30,66,102,138,174):
        q=(X>a)&(X<a+16)&(Y<7)&(Z>47)&(Z<49.4); m.o[q]=1; m.c[q]=(120,124,132); m.c[q&((X.astype(int)-a)%4==1)]=DAK2
    if panto: plak(m,'BR_460_front_ODEG',5,60,46,67,3,ymax=17)
    if kop:
        # verhoogde cabine: ruit schuin naar achteren, daarna loopt de kap lang en flauw af naar het dak
        zt=57.4-glad((196-X)/52)**1.35*10.4; cr=L-13-glad((Z-45)/12)*13-(Y/14)**2.4*5; br=15.2-glad((Z-46)/11)*5.4
        ch=(Y<br)&(Z>40)&(Z<zt-(Y/14)**3*2)&(X>144)&(X<cr); m.o[ch]=1; m.c[ch]=GY
        gl=ch&(Z>48.6)&(Z<55.4); voor=X>cr-2.8
        m.c[gl&voor]=(48,52,84); m.c[gl&voor&((np.abs(Y-3.6)<.6)|(Y>br-1.4))]=GY
        zij_=gl&(Y>br-2.2)&(X>191)&(X<cr-3.4)&~voor; m.c[zij_]=(48,52,84); m.c[zij_&(np.abs(X-199-(55-Z)*.3)<.8)]=GY
        q=(X>150)&(X<166)&(Y>9)&(Z>45)&(Z<48)&ch; m.c[q&(X.astype(int)%2==0)]=DAK2
        # kop: gele platen met naden, roosters hoog, lampen laag, donkergrijze kap met koppelingsopening
        VX=L-50; v.voor((v.ZF>13)&(v.ZF<42)&(np.abs(v.YF-9)<.6),(196,150,0),vanaf=VX,d=1)
        if not nieuw: v.voor((v.ZF>12.6)&(v.ZF<43)&(v.YF<.9),D4,vanaf=VX,d=2)
        v.voor((v.ZF>34)&(v.ZF<37.6)&(v.YF>11.4)&(v.YF<15.8),D4,vanaf=VX)
        v.voor((v.ZF>14.8)&(v.ZF<21)&(v.YF>11.4)&(v.YF<15.6),D3,vanaf=VX); lichten(v,18.2,12.2,14.8,h=2.2); lichten(v,15.4,12.2,14.8,(196,0,0),h=1.8)
        m.c[m.o&(X>L-40)&(Z<13.2-np.clip((L-14-X)*.18,0,9))&(Z>3)&(Y>6)]=SK; v.voor((v.ZF<13),SK,vanaf=VX,d=5); v.voor((v.ZF>4.6)&(v.ZF<11.6)&(v.YF<8),D4,vanaf=VX,d=4)
        q=(X>L-9)&(X<L-1)&(Y<2.4)&(Z>6)&(Z<10); m.o[q]=1; m.c[q]=GR3
        q=m.o&(X>L-22)&(Y<1.4)&(Z>43)&(Z<46.4)&(X>fr-3); m.c[q]=LAMP
        if nieuw: v.band(195,209,35.4,39.6,D3); v.raam(187.4,192.6,27,37)
        else:     # cabinedeur met ruitje en lichte handgrepen
            v.deur(193,202,10.5,40.4,dk,ramen=(12,3),midden=B,frame=(30,44,84)); v.band(193,202,10.5,22.6,(150,112,0),waar=is_((30,44,84),(12,40,110)),d=1); v.band(196.6,198.4,10.8,40,dk,d=1,waar=is_((30,44,84))) if False else None
            for a in (190.4,203.6): v.band(a,a+1.1,15,31,(148,148,148),d=1)
    eind_wand(m,v,kop); return m.prep()

def desiro_dak(m,knip,panto,kop,licht=1.35):
    """dakapparatuur en onderstel van de Desiro, op maat geknipt"""
    kl=lambda c:np.clip(c*licht+8,0,235)
    n='BR_460_front_ODEG'
    if panto: plak(m,n,5,75,45,67,4,ymax=17,kl=kl)
    if not kop: plak(m,n,95,165,45,54,m.L-98,ymax=17,kl=kl,spiegel=True)
    s=100 if panto else 20; plak(m,n,95,95+min(75,m.L-s-(45 if kop else 25)),45,54,s-10 if not panto else s-18,ymax=17,kl=kl)
def onderstel(m,x2): 
    plak(m,'BR_460_middle_ODEG',10,54,0,10,6); plak(m,'BR_460_middle_ODEG',10,54,0,10,x2,spiegel=True)

def sng(deel,laad=False,panto=False):
    kop=deel!='mid'; m=Model(L=198); X,Y,Z=grid(m); L=m.L; BL=(20,72,196); W=(228,230,234)
    hw=20.6-glad((Z-37)/11)**2*7; top=47-(Y/20.6)**3*5; t=glad((Z-17)/32)
    fr=L-6-t**1.35*19-(Y/20.6)**2.4*(6+5*t)-glad((11-Z)/7)*2 if kop else np.full_like(X,L)
    x2=L-(62 if kop else 50); bo=((X>5)&(X<51))|((X>x2-1)&(X<x2+45)); z0=np.where(bo,10,5.5); body=(Y<hw)&(Z<top)&(Z>z0)&(X<fr); m.o[body]=1; m.c[body]=BL; v=V(m,7)
    m.c[body&((Z>43.5)|((Y<hw-3)&(Z>39)))]=(132,140,152); v.band(0,L-(50 if kop else 0),40.5,42.4,W,waar=is_(BL))
    # witte baan onderaan die naar de kop toe oploopt, gele dorpel
    op=13.5+glad((v.X-(L-92))/70)**2*9 if kop else np.full_like(v.X,13.5); v.zij((v.Z<op)&(v.Z>8),W,waar=is_(BL)); v.band(0,L-(26 if kop else 0),8,10.8,GEEL,waar=is_(W,BL)); v.band(52,x2-2,5.5,8,D2)
    dr=((58,77),(118,137)) if kop else ((44,63),(132,151)); wi=((8,25),(28,45),(82,97),(100,114)) if kop else ((8,24),(27,41),(68,86),(89,107),(110,127),(156,172),(175,190))
    for a,b in wi: v.raam(a,b,20,35)
    if kop: v.raam(141,156,21,35)
    for a,b in dr: v.deur(a,b,9,38,GEEL,midden=(120,92,0)); open_deur(v,a,b,9,38) if laad else None
    v.tekst('NS',26 if kop else 92,14 if False else 38 if False else 14,W) if False else None
    onderstel(m,x2)
    desiro_dak(m,0,panto,kop)
    if kop:
        ed=fr-X; VX=L-60
        m.c[m.o&(X>L-60)&(Z>38)&(X<L-14)]=BL; m.c[m.o&(X>L-46)&(ed<5.4)&(Z>15)]=GEEL; m.c[m.o&(X>L-46)&(X<L-14)&(ed<9.5)&(Z>30)&(Y>9)]=GEEL; m.c[m.o&(X>L-46)&(X<L-22)&(Z>44)&(Y<15)&(ed>3)]=(68,76,92)                                    # kap en stijlen blauw
        # witte wang: loopt van de koplamp schuin omhoog om het cabineraam en omlaag naar de dorpel
        wang=(v.X>L-52)&(v.X<L-1)&(v.Z>9)&(v.Z<13.5+glad((v.X-(L-52))/20)*10); v.zij(wang,W,maxy=22); v.zij((v.X>L-47-(v.Z-20)*.3)&(v.X<L-16-(v.Z-20)*.62)&(v.Z>20)&(v.Z<40),W)
        q=(v.X>L-43.5-(v.Z-22)*.3)&(v.X<L-20-(v.Z-22)*.62)&(v.Z>23)&(v.Z<37.5); v.zij(q,D4); q=(v.X>L-42-(v.Z-22)*.3)&(v.X<L-21.5-(v.Z-22)*.62)&(v.Z>24.4)&(v.Z<36.2); v.zij(q,v.ruis())
        v.voor((v.ZF>14)&(v.ZF<22.5)&(v.YF>12),W,vanaf=VX,d=4)
        # voorruit met donkere rand, bestemmingsbord, blauw paneel met logo
        r_=15.6-(v.ZF-22)*.10; v.voor((v.ZF>22.5)&(v.ZF<46.5)&(v.YF<r_),D4,vanaf=VX); v.voor((v.ZF>24)&(v.ZF<39.5)&(v.YF<r_-1.5),(44,60,88),vanaf=VX); v.voor((v.ZF>36.8)&(v.ZF<39)&(v.YF<11),(104,124,150),vanaf=VX); v.voor((v.ZF>41)&(v.ZF<44)&(v.YF<8.4),(228,160,30),vanaf=VX)
        v.voor((v.ZF>14.5)&(v.ZF<23.5)&(v.YF<12),GEEL,vanaf=VX,d=3); v.voor((v.ZF>18)&(v.ZF<20)&(v.YF<3.4),BL,vanaf=VX,d=1)
        v.voor((v.ZF>17)&(v.ZF<22)&(v.YF>11)&(v.YF<17.6),D4,vanaf=VX); lichten(v,18,12,15.4)
        b=m.o&(X>L-34)&(Z<14.5-glad((L-12-X)/20)*6); m.c[b]=D3; v.voor((v.ZF>7)&(v.ZF<13)&(v.YF<7),D5,vanaf=VX)
        q=(X>L-7)&(Y<2.2)&(Z>8.5)&(Z<12); m.o[q]=1; m.c[q]=GR2
    eind_wand(m,v,kop); return m.prep()

def icng(deel,laad=False,panto=False,stijl=1):
    """stijl 1: gele deuren, blauwe raamband (3110); stijl 2: blauw dak, blauwe deuren, groot wit logo (3314)"""
    kop=deel!='mid'; m=Model(); X,Y,Z=grid(m); L=m.L; BL=(24,60,160); ZW=(28,34,44)
    hw=20.6-glad((Z-37)/11)**2*7; top=48-(Y/20.6)**3*5; t=glad((Z-16)/33)
    fr=L-1.5-t**1.25*33-(Y/20.6)**2.4*(10+4*t)-glad((12-Z)/8)*3 if kop else np.full_like(X,L)
    x2=L-(66 if kop else 50); bo=((X>5)&(X<51))|((X>x2-1)&(X<x2+45)); z0=np.where(bo,10,5.5); body=(Y<hw)&(Z<top)&(Z>z0)&(X<fr); m.o[body]=1; m.c[body]=GEEL; v=V(m,9)
    m.c[body&((Z>43.5)|((Y<hw-3)&(Z>39)))]=(76,84,100) if stijl==1 else BL
    v.zij((v.Z>39)&(v.Z<44.5)&(v.X<(L-46 if kop else L)),BL,waar=is_(GEEL))
    wi=[(8,24),(27,43),(68,84),(87,103),(106,122)] if kop else [(8,24),(27,40),(68,84),(87,103),(106,122),(125,141),(144,160),(190,204),(207,222)]
    dr=((47,62),(128,143)) if kop else ((44,62),(168,186))
    if stijl==1:
        v.band(3,(L-84 if kop else L-3),19,35.5,BL,waar=is_(GEEL))
        if kop: v.zij((v.X>=L-86)&(v.X<L-56)&(v.Z<35.5)&(v.Z>19-glad((v.X-(L-84))/26)*9)&(v.X<L-58-(v.Z-10)*.35),BL,waar=is_(GEEL))      # golf omlaag achter de cabine
    for a,b in wi: v.raam(a,b,20,34.5)
    if kop: v.raam(L-83,L-70,21,34.5)
    for a,b in dr: v.deur(a,b,9.5,38,GEEL if stijl==1 else BL,midden=(120,92,0) if stijl==1 else (12,36,110)); open_deur(v,a,b,9.5,38) if laad else None
    v.band(0,L-(30 if kop else 0),8,11,D3,waar=is_(GEEL,BL)); v.band(52,x2-2,5.5,8,D2)
    if stijl==1: v.tekst('NS',(L-58) if kop else 110,13,D3)
    elif kop:   # groot wit NS-logo (twee schuine pijlen) achter de cabine
        for q0,kant in ((0,1),(14,-1)):
            c=v.X-(L-84)-q0; k=(np.abs((c-7)*.95-kant*(v.Z-23)*.0-np.abs(v.Z-23)*(-.8 if kant>0 else .8))<2.6)&(v.Z>13)&(v.Z<33); v.zij(k,WIT,waar=is_(GEEL),d=1)
    onderstel(m,x2); desiro_dak(m,0,panto,kop,licht=1.1)
    if kop:
        ed=fr-X; VX=L-60
        m.c[m.o&(X>L-66)&(X<L-20)&(Z>40)&(Y>-1)&((Z>43.5)|(Y<14))]=GEEL if stijl==1 else BL
        if stijl==2: m.c[m.o&(X>L-66)&(ed<30)&(Z>36)]=BL
        k=m.o&(X>L-62)&(X<L-40)&(Z>43.8)&(Y<9)&((X.astype(int)%4)==0); m.c[k]=D2                                    # roosters boven de cabine
        r_=16.4-(v.ZF-25)*.10; v.voor((v.ZF>25)&(v.ZF<44.5)&(v.YF<r_),ZW,vanaf=VX); v.voor((v.ZF>27)&(v.ZF<40.5)&(v.YF<r_-2),(44,60,88),vanaf=VX); v.voor((v.ZF>37.6)&(v.ZF<39.8)&(v.YF<10.5),(110,130,156),vanaf=VX); v.voor((v.ZF>41.2)&(v.ZF<43.4)&(v.YF<7),(236,170,30),vanaf=VX)
        v.voor((v.ZF>45.6)&(v.YF<2),LAMP,vanaf=VX,d=2)
        p=(v.X>L-50+(36-v.Z)*.2)&(v.X<L-27-(v.Z-26)*.85+4)&(v.Z>25.5)&(v.Z<38); v.zij(p,ZW,maxy=20); v.zij((v.X>L-48+(36-v.Z)*.2)&(v.X<L-31-(v.Z-26)*.85+2)&(v.Z>27.4)&(v.Z<36),v.ruis())
        v.band(L-58,L-52,12,37,(196,150,0),d=1) if stijl==1 else None
        k=m.o&(Z>17.6)&(Z<23.5)&(Y>9.5)&(ed<9.5)&(X>L-34); m.c[k]=ZW; lichten(v,19.4,11,15,h=2.8)
        v.voor((v.ZF>8.5)&(v.ZF<17.5)&(v.YF<9.4),D4); v.voor((v.ZF>10)&(v.ZF<14)&(v.YF<3.4),GR3); v.voor((v.ZF<8),D3,d=4); v.voor((v.ZF>19.6)&(v.ZF<21.4)&(v.YF<3.2),D3,d=1); q=(X>L-5)&(Y<2.2)&(Z>9.5)&(Z<13); m.o[q]=1; m.c[q]=GR2
    eind_wand(m,v,kop); return m.prep()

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
    v.tekst('1601',60 if False else L//2+22,18,D3); v.tekst('NS',L//2-46,18,D3); v.band(L/2-10,L/2+10,20.4,21.4,(196,150,0),d=1)
    v.band(24,L-24,11,13,(96,102,114),d=1,waar=is_(GY))
    for a in (False,True):
        k=lambda c,kl,d=2:v.voor(c,kl,d=d,vanaf=L-34,achter=a)
        k((v.ZF>29.5)&(v.ZF<44.5)&(v.YF<18.5),D4,3); 
        k((v.ZF>31)&(v.ZF<43)&(v.YF<17)&(v.YF>.9),(44,56,84)); k((v.ZF>40)&(v.ZF<42)&(v.YF<16)&(v.YF>2),(96,112,140)); k((v.ZF>44.5)&(v.ZF<46.5),GY)
        k((v.ZF>19)&(v.ZF<23.6)&(v.YF>9)&(v.YF<17.5),D3); k((v.ZF>20)&(v.ZF<22.6)&(v.YF>14)&(v.YF<16.6),LAMP); k((v.ZF>20)&(v.ZF<22.6)&(v.YF>10)&(v.YF<12.6),(212,212,180)); k((v.ZF>25)&(v.ZF<27.6)&(v.YF<1.6),LAMP); k((v.ZF>19.4)&(v.ZF<21)&(v.YF<5),D3)
        k((v.ZF>14)&(v.ZF<15.2),(196,150,0),1)
    return m.prep()
