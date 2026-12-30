"""Historische treinstellen (1924-1966), zelf gemaakt in de modelruimte van GETS; draaistellen uit GETS-modellen (GPL v2)."""
from verf import *; from eigen import bron,grid,plak,glad,eind_wand,lichten,open_deur
DG=(32,72,44); DG2=(16,52,24); CR=(244,220,176); GOUD=(212,156,32)
def basis(L,hw,top,fr,kl,dak,dz,z0=8,bog=((6,49),),zt=0):
    """kast: hw en top zijn arrays, fr = voorkant; kl kastkleur, dak dakkleur vanaf hoogte dz"""
    m=Model(L=L); X,Y,Z=grid(m); bo=np.zeros_like(X,bool)
    for a,b in bog: bo|=(X>a)&(X<b)
    body=(Y<hw(Z))&(Z<top(Y))&(Z>np.where(bo,10,z0))&(X<fr(X,Y,Z)); m.o[body]=1; m.c[body]=kl; m.c[body&((Z>dz)|((Y<hw(Z)-3)&(Z>dz-5)))]=dak
    return m,V(m,L+int(dz)),X,Y,Z
def stellen(m,xs):
    for x,sp in xs: plak(m,'BR_4110_middle1',5,50,0,9,x,spiegel=sp)
def panto(m,x,h=20,kl=(100,100,100),spiegel=False,basisz=None):
    """ruitvormige stroomafnemer"""
    X,Y,Z=grid(m); top=int(np.argwhere(m.o[x+8]).max(0)[1]) if basisz is None else basisz; W=m.W
    def ln(p,q,k):
        n=int(max(abs(q[i]-p[i]) for i in range(3))*2)+1
        for t in np.linspace(0,1,n):
            i,j,l=[int(round(p[a]+(q[a]-p[a])*t)) for a in range(3)]
            if 0<=i<m.L and 0<=j<W and 0<=l<m.H: m.o[i,j,l]=1; m.c[i,j,l]=k
    z=top+2; h=min(h,m.H-2-z)
    for y in (14,27):
        ln((x,y,z),(x+20,y,z),(88,96,112)); ln((x+2,y,z),(x-3,y+(2 if y<20 else -2),z+h//2),kl); ln((x-3,y+(2 if y<20 else -2),z+h//2),(x+9,y+(3 if y<20 else -3),z+h),kl); ln((x+18,y,z),(x+23,y+(2 if y<20 else -2),z+h//2),kl); ln((x+23,y+(2 if y<20 else -2),z+h//2),(x+11,y+(3 if y<20 else -3),z+h),kl)
        for q in (x+2,x+18): ln((q,y,top),(q,y,z),(140,60,40))
    ln((x+10,9,z+h),(x+10,32,z+h),D4); ln((x+12,9,z+h),(x+12,32,z+h),D4)
def ventil(m,xs,kl=GR2):
    X,Y,Z=grid(m)
    for x in xs:
        t=np.argwhere(m.o[x]).max(0)[1]; q=(np.abs(X-x-.5)<2)&(np.abs(Y-4)<1.6)&(Z>t-2)&(Z<t+1.6); m.o[q]=1; m.c[q]=kl
def buffers(m,kl=ROOD,z=12.5,voor=True):
    X,Y,Z=grid(m); L=m.L; a=(X>L-5) if voor else (X<5); d=(Y-12.5)**2+(Z-z)**2
    q=a&(d<2.2); m.o[q]=1; m.c[q]=D3; q=((X>L-1.6) if voor else (X<1.6))&(d<9); m.o[q]=1; m.c[q]=D4

def mat24(deel,laad=False,panto_=False):
    """Blokkendoos (1924), bak 19,80 m: motorrijtuig met kop, of tussenrijtuig. Kleuren en kop naar foto's van museumstel mBD 9107 en Ces 8104 en van C 9030"""
    kop=deel!='mid'; L=198; RM,RM2,RM3=(196,180,136),(176,156,108),(204,204,168); G3=(56,96,72); fr=(lambda X,Y,Z:L-5-(Y/20)**2*1.6) if kop else (lambda X,Y,Z:np.full_like(X,L))
    m,v,X,Y,Z=basis(L,lambda Z:19.6-glad((Z-41)/7)**2*6,lambda Y:48.6-(Y/19.6)**2.4*5.6,fr,DG,RM,42.5,bog=((5,51),(147,193)))
    m.c[m.o&(Z>41.4)&(Z<43.6)&(Y>12)]=RM2; v.band(0,L,24,25,DG2,d=1); v.band(0,L,10,12,DG2,d=1); v.band(0,L,39.6,41.4,DG2,d=1)
    # dubbele deuren aan de uiteinden, rij hoge ramen ertussen
    dr=((5,21),(162,178)) if kop else ((5,21),(177,193))
    for a,b in dr: v.band(a,b,11,41,DG2); v.band(a+1,b-1,12,40,DG,d=1); (open_deur(v,a,b,11,40) if laad else None); v.raam(a+1.6,(a+b)/2-.4,26,38.6,rand=DG2); v.raam((a+b)/2+.4,b-1.6,26,38.6,rand=DG2); v.band((a+b)/2-.5,(a+b)/2+.5,12,40,DG2,d=1); v.band((a+b)/2-3,(a+b)/2-2,20,24,GR1,d=1); v.band((a+b)/2+2,(a+b)/2+3,20,24,GR1,d=1)
    n,p=(9,15.2) if kop else (9,16.9)
    for i in range(n): x=24+i*p; v.raam(x,x+12.4,26,39.2,rand=DG2); v.band(x+1,x+11.4,35.2,36.2,DG2,d=1); v.band(x-1.9,x-.9,12,24,DG2,d=1) if i%3==0 else None
    v.tekst('3',88,17,CR)
    if kop: v.band(180.4,181.4,12,41,DG2,d=1); v.raam(183,190.6,26,38.6,rand=DG2); v.band(182,191.4,12,13,DG2,d=1)
    # onderkasten en lichte treeplanken onder de deuren
    q=(X>58)&(X<92)&(Y>11)&(Y<17.4)&(Z>3.6)&(Z<9); m.o[q]=1; m.c[q]=D3; m.c[q&((X.astype(int)%6)==0)]=D1; q=(X>104)&(X<136)&(Y>11)&(Y<17)&(Z>4.4)&(Z<9); m.o[q]=1; m.c[q]=D2
    stellen(m,((6,False),(147,True))); ventil(m,range(20,180,22),RM2)
    for a,b in ((4,24),((160,192) if kop else (174,194))):
        for z in (4.6,8.4): q=(X>a)&(X<b)&(Y>18.4)&(Y<20.6)&(np.abs(Z-z)<.7); m.o[q]=1; m.c[q]=GR1
    if kop:
        VX=L-12; F,H=v.YF,v.ZF; k=lambda c,kl,d=3:v.voor(c,kl,d=d,vanaf=VX)
        k((H>25)&(H<39.6)&(F>1.4)&(F<14.6),DG2); k((H>26)&(H<38.6)&(F>2.4)&(F<13.6),(48,52,84)); k((H>35.4)&(H<37)&(F>3.4)&(F<12.6),(80,80,116)); k((H>40.4)&(H<45.4-(F/14)**2*1.6)&(F>2.4)&(F<13.6),CR); k(((F-8)**2+(H-42.6)**2<1.6),D3,1)
        k((F<.9)&(H>19)&(H<46),DG2,1); k((F>16)&(F<18.4)&(H>35)&(H<39)&((H.astype(int)%2)==0),CR,1)
        k((H>13)&(H<17.6),(196,0,0)); e=(F-13.4)**2+(H-21)**2; k(e<8,GR2); k(e<4,LAMP); k((H<11.6),D3); buffers(m,kl=D3)
    if panto_: panto(m,32); panto(m,144)
    if panto_: q=(X>66)&(X<128)&(Y<7)&(Z>47)&(Z<50.6)&((Y>5.8)|(Z<49)|((X.astype(int)%6)<2)); m.o[q]=1; m.c[q]=RM2; m.c[q&(Z>49.6)]=RM3
    eind_wand(m,v,kop); return m.prep()
def stroomkop(L,z1,z2,diep,rond=8,mach=2.4):
    """gestroomlijnde kop: recht tot z1, daarboven naar achter tot 'diep' op z2"""
    return lambda X,Y,Z:L-1.5-glad((Z-z1)/(z2-z1))**1.7*diep-(Y/20.2)**mach*rond-glad((13-Z)/6)*3
def stroomneus(L,A=14.5):
    """kop van Mat '34 en '36, naar foto's: voorwand bijna rechtop en rond in bovenaanzicht, pas boven de ruiten een koepel"""
    return lambda X,Y,Z:L-1.5-np.interp(Z,[4,8,11,14,20,26,30,36,40,43,45,46.5,47],[7,3,1,.4,0,.5,1.2,2.8,5,9,13.5,20,26])-(Y/20.2)**2.7*A
def stroomgezicht(m,v,L,K,R,ZG,rand):
    """beschildering van de kop: rode band met drie lampjes, kleine losse ruiten, twee koplampen, rode band onder, cabinedeur"""
    VX=L-40; X,Y,Z=grid(m); f=(v.X>L-27)
    v.voor((v.ZF>36.4)&(v.ZF<42.4),R,vanaf=VX); v.zij(f&(v.Z>36.4)&(v.Z<42.4),R,maxy=20); v.voor((v.ZF>10.6)&(v.ZF<14),R,vanaf=VX); v.zij(f&(v.Z>10.6)&(v.Z<14),R,maxy=20)
    m.c[m.o&(X>L-46)&(Z>42.4)]=ZG; m.c[m.o&(X>L-27)&(Z<10.6)]=ZG
    for a,b in ((-1,2.6),(3.4,7.6)): v.voor((v.ZF>26.4)&(v.ZF<35.6)&(v.YF>a)&(v.YF<b),rand,vanaf=VX); v.voor((v.ZF>27.2)&(v.ZF<34.8)&(v.YF>a+(0 if a<0 else .8))&(v.YF<b-.8),(48,52,84),vanaf=VX)
    v.voor((v.ZF>26.8)&(v.ZF<35.4)&(v.YF>9.6)&(v.YF<13.8),rand,vanaf=VX); v.voor((v.ZF>27.8)&(v.ZF<34.4)&(v.YF>10.5)&(v.YF<13),(48,52,84),vanaf=VX)
    v.zij((v.X>L-20)&(v.X<L-12)&(v.Z>26.8)&(v.Z<35.4),rand,maxy=20); v.zij((v.X>L-19)&(v.X<L-13)&(v.Z>27.8)&(v.Z<34.4),(48,52,84),maxy=20)
    d=(v.YF-9)**2+(v.ZF-20.4)**2; v.voor(d<8.4,GR2 if K!=(200,200,200) else GR3,vanaf=VX); v.voor(d<4.4,LAMP,vanaf=VX)
    v.voor((v.YF<1.4)&(np.abs(v.ZF-39.2)<1.4),LAMP,vanaf=VX); v.voor((np.abs(v.YF-6)<1.4)&(np.abs(v.ZF-39.2)<1.4),(216,216,216),vanaf=VX)
    v.band(L-37,L-28,11.6,39.6,GR3 if K==(200,200,200) else DG2,d=1); v.band(L-36,L-29,12.4,38.8,K,d=1); v.raam(L-35,L-30,26,36.6,rand=rand)
    q=(X>L-9)&(X<L-1)&(Y<3)&(Z>6)&(Z<10.6); m.o[q]=1; m.c[q]=ROOD
def mat34(deel,laad=False):
    """DE3 (1934): zilvergrijs met rode biezen"""
    kop=deel!='mid'; L=214; G=(200,200,200); R=(196,0,0); ZG=(184,184,184); fr=stroomneus(L) if kop else (lambda X,Y,Z:np.full_like(X,L))
    m,v,X,Y,Z=basis(L,lambda Z:20.2-glad((Z-35)/13)**2*8.5,lambda Y:47-(Y/20.2)**2.6*4,fr,G,ZG,42.4,bog=((6,50),(L-60,L-14)) if kop else ((0,28),(L-28,L)))
    v.band(0,L,8,10.6,ZG); v.band(0,L,10.6,11.8,R,d=1); v.band(0,L,40.4,41.6,R,d=1)
    dr=((28,42),(150,164)) if kop else ((24,38),(L-38,L-24))
    for i in range(7 if kop else 9): v.raam((46 if kop else 42)+i*14.6,(58 if kop else 54)+i*14.6,24.5,36.5,rand=(120,120,120))
    v.raam(6,14,24.5,36.5); v.raam(16,25,24.5,36.5)
    for a,b in dr: v.deur(a,b,11.8,37.6,G,ramen=(14,2),frame=GR3,midden=GR3); open_deur(v,a,b,11.8,37.6) if laad else None
    stellen(m,((5,False),(L-61,True)) if kop else ((-22,True),(L-23,False))); ventil(m,range(24,L-50,26),GR2)
    for a,b in ((60,96),(112,140)): q=(X>a)&(X<b)&(Y<6)&(Z>45)&(Z<48.4); m.o[q]=1; m.c[q]=GR3; m.c[q&((X.astype(int)-a)%4==1)]=D1
    if kop: stroomgezicht(m,v,L,G,R,ZG,GR3)
    q=m.o&(Z<9.6)&(m.c.min(-1)>210); m.c[q]=(100,100,100)
    eind_wand(m,v,kop); return m.prep()

def mat36(deel,laad=False,panto_=False):
    """Stroomlijnmaterieel (1936), zoals treinstel 252 in het Spoorwegmuseum: donkergroen met rode biezen, zilvergrijs dak en onderkant"""
    kop=deel!='mid'; L=230; R=(196,0,0); ZG=(168,168,168); fr=stroomneus(L,15.5) if kop else (lambda X,Y,Z:np.full_like(X,L))
    m,v,X,Y,Z=basis(L,lambda Z:20.2-glad((Z-35)/13)**2*8.5,lambda Y:47-(Y/20.2)**2.6*4,fr,DG,ZG,42.4,bog=((6,50),(L-60,L-14) if kop else (L-50,L-6)))
    v.band(0,L,8,10.6,ZG); v.band(0,L,10.6,11.8,R,d=1); v.band(0,L,40.4,41.6,R,d=1)
    dr=((30,46),(104,120),(172,186)) if kop else ((30,46),(108,124),(184,200))
    for a,n in ((49,4),(123,3 if kop else 4)): [v.raam(a+i*13.6,a+11.8+i*13.6,24.5,36.5,rand=(168,168,168)) for i in range(n)]
    v.raam(7,17,24.5,36.5,rand=(168,168,168)); v.raam(19,28,24.5,36.5,rand=(168,168,168)); (None if kop else v.raam(204,218,24.5,36.5,rand=(168,168,168)))
    for a,b in dr: v.deur(a,b,11.8,38,DG,ramen=(14,2),frame=DG2,midden=DG2); open_deur(v,a,b,11.8,38) if laad else None
    stellen(m,((5,False),(L-61 if kop else L-51,True))); ventil(m,range(20,L-60,24),GR2)
    if kop: stroomgezicht(m,v,L,DG,R,ZG,(200,200,200))
    q=m.o&(Z<9.6)&(m.c.min(-1)>200); m.c[q]=(100,100,100)
    if panto_: panto(m,60); panto(m,150)
    eind_wand(m,v,kop); return m.prep()

def de2(deel,laad=False):
    """Blauwe Engel (1953)"""
    L=230; BL=(52,112,132); m,v,X,Y,Z=basis(L,lambda Z:20.2-glad((Z-36)/12)**2*8,lambda Y:47-(Y/20.2)**2.8*4.5,lambda X,Y,Z:L-1.5-np.interp(Z,[4,8,12,18,26,37,41,43.5,45.5,47],[7,3,.8,0,.3,1.6,2.4,6,12,20])-(Y/20.2)**3*11,BL,(116,116,116),42,bog=((0,24),(L-60,L-14)))
    v.band(0,L,8,10.4,GR2); v.band(0,L,10.4,13,(24,80,108),d=1); v.band(0,L,40.4,41.6,CR,d=1)
    dr=((24,40),(108,124),(178,192))
    for a,n in ((43,5),(127,4)): [v.raam(a+i*12.6,a+11+i*12.6,24.5,37,rand=(148,148,148)) for i in range(n)]
    v.raam(5,13,24.5,37,rand=GR2); v.raam(14.4,22.4,24.5,37,rand=GR2); v.band(195,203,11.4,38.8,(24,80,108),d=1); v.band(196,202,12.4,38,BL,d=1); v.raam(196.6,201.4,26,37,rand=GR2); v.zij((v.X>206)&(v.X<215)&(v.Z>26)&(v.Z<37),GR2,maxy=20); v.zij((v.X>207)&(v.X<214)&(v.Z>27)&(v.Z<36),(48,52,84),maxy=20)
    for a,b in dr: v.deur(a,b,10.6,38.6,BL,ramen=(14,2),frame=(40,96,120),midden=(24,80,108)); open_deur(v,a,b,10.6,38.6) if laad else None
    stellen(m,((-22,True),(L-61,True))); ventil(m,range(30,80,22),GR2)
    q=(X>96)&(X<150)&(Y<10-glad((np.abs(X-123)-20)/8)*4)&(Z>45)&(Z<53-glad((np.abs(X-123)-18)/9)*5); m.o[q]=1; m.c[q]=GR3; m.c[q&((X.astype(int)%5)==0)&(Z>47)]=D1
    VX=L-34
    # ruiten los van elkaar: twee middenruiten, schuine zijruit; daaronder het vleugelwiel en de lampen
    vak=lambda a,b,o:(v.ZF>26.4+o)&(v.ZF<37.4-o)&(v.YF>a+(0 if a<0 else o))&(v.YF<b-o)
    v.voor(vak(-1,8.6,0),GR2,vanaf=VX,d=3); v.voor(vak(-1,8.6,1)&(v.YF>.6),(48,52,84),vanaf=VX,d=3)
    v.voor((v.ZF>26.4)&(v.ZF<37.4)&(v.YF>9.6+(v.ZF-26.4)*.12)&(v.YF<15.6),GR2,vanaf=VX,d=3); v.voor((v.ZF>27.4)&(v.ZF<36.4)&(v.YF>10.8+(v.ZF-26.4)*.12)&(v.YF<14.7),(48,52,84),vanaf=VX,d=3)
    v.voor((np.abs(v.ZF-24.2-v.YF*.12)<.8)&(v.YF<6),(216,216,216),vanaf=VX,d=1); v.voor((v.YF<1.4)&(np.abs(v.ZF-23.6)<1.4),(216,216,216),vanaf=VX,d=1)
    d_=(v.YF-10.4)**2+(v.ZF-18.6)**2; v.voor(d_<7.4,GR2,vanaf=VX); v.voor(d_<3.6,LAMP,vanaf=VX); v.voor((v.ZF>10.4)&(v.ZF<13),(24,80,108),vanaf=VX); v.voor((v.ZF<10.4),GR2,vanaf=VX)
    for y in (6.4,): v.voor((np.abs(v.YF-y)<1.3)&(np.abs(v.ZF-39.4)<1.2),LAMP,vanaf=VX)
    m.c[m.o&(m.c.max(-1)-m.c.min(-1)<8)&(Z>42.2)&(np.abs(m.c[...,0]-116)<6)&(Y<20)]=(148,148,148); m.c[m.o&(X>L-26)&(Z>42.2)]=(148,148,148); q=m.o&(Z<9.6)&(m.c.min(-1)>180); m.c[q]=(100,100,100)
    q=(X>L-7)&(Y<3)&(Z>6)&(Z<10); m.o[q]=1; m.c[q]=ROOD; eind_wand(m,v,True); return m.prep()
def neuskop(L,neus,hoog,ruit):
    """'hondekop': uitstekende neus tot hoogte 'hoog', cabineruit erachter"""
    def f(X,Y,Z):
        laag=L-1.5-(Y/20.2)**2.2*11-glad((Z-22)/(hoog-22))**2.4*neus-glad((14-Z)/7)*4
        return np.where(Z<hoog,laag,L-1.5-neus-(Y/20.2)**2.4*9-(Z-hoog)*ruit)
    return f
def mat54(deel,laad=False,panto_=False):
    """Hondekop (1956), zoals treinstel 766: lange uitstekende neus, vlakke vrij steile voorruit, creme snor die naar opzij spits toeloopt"""
    kop=deel!='mid'; L=230; G=(32,72,44)
    def terug(Y,Z):     # gemeten op een zijfoto
        y=Y/20.2
        neus=np.interp(Z,[4,8,11,14,17,21,25,28,30.5,32.5,34.8],[8,5.5,3,1.4,.4,0,.8,2.8,6,10,16])+y**2.9*(11+6*glad((Z-22)/11))
        ruit=np.interp(Z,[34.8,42,45,46.9,47.5],[16,21,24.5,29,34])+np.interp(Y,[0,6.6,14.5,20.2],[0,0,5.5,15])
        return np.where(Z<34.8,neus,np.maximum(ruit,16+y**2.9*17+(Z-34.8)*.35))
    fr=lambda X,Y,Z:L-1.5-terug(Y,Z) if kop else np.full_like(X,L)
    m,v,X,Y,Z=basis(L,lambda Z:20.2-glad((Z-36)/12)**2*8,lambda Y:47.5-(Y/20.2)**2.8*4.5,fr,G,(100,100,100),42,bog=((6,50),(L-64,L-18) if kop else (L-50,L-6)))
    v.band(0,L,8,10.6,D3); v.band(0,L,10.6,11.8,CR,d=1); v.band(0,L,40.4,41.4,CR,d=1)
    dr=((26,40),(164,178)) if kop else ((26,40),(108,122),(190,204))
    for a,n in (((44,9),) if kop else ((44,4),(126,4))): [v.raam(a+i*13.2,a+11.4+i*13.2,24.5,36.5,rand=(148,148,148)) for i in range(n)]
    v.raam(6,14,24.5,36.5,rand=GR2); v.raam(15.4,24,24.5,36.5,rand=GR2); (None if kop else v.raam(208,221,24.5,36.5,rand=GR2))
    for a,b in dr: v.deur(a,b,11.8,38.4,G,ramen=(14,2),frame=DG2,midden=DG2); open_deur(v,a,b,11.8,38.4) if laad else None
    stellen(m,((5,False),(L-65 if kop else L-51,True))); ventil(m,range(16,L-70,22),GR2)
    if kop:
        VX=L-60; F=fr(X,Y,Z)
        v.band(182,190,12,39,DG2,d=1); v.band(183,189,12.8,38.2,G,d=1); v.raam(183.6,188.4,26,37,rand=GR2)      # cabinedeur
        ruit=m.o&(X>F-3.4)&(X>L-56)
        for a,b,z1 in ((-1,5.9,41.8),(7,14.4,41.4)):
            q=ruit&(Y>a)&(Y<b)&(Z>35.4)&(Z<z1); m.c[q]=GR2; q=ruit&(Y>a+(0 if a<0 else .9))&(Y<b-.9)&(Z>36.3)&(Z<z1-.9); m.c[q]=(48,52,84)
        w=lambda o:(v.X>L-37+o+glad((v.Z-35)/5.6)**2*2)&(v.X<L-26-o-(v.Z-35)*.6)&(v.Z>35+o)&(v.Z<41-o); v.zij(w(0),GR2,maxy=20); v.zij(w(1),(48,52,84),maxy=20)
        m.c[m.o&(X>L-38)&(Z>41.8)&(Z<44)&(X>F-4)]=G; v.voor((v.ZF>43)&(v.ZF<44.2),CR,vanaf=VX,d=2); m.c[m.o&(X>L-72)&(Z>44.2)]=(100,100,100)
        # creme snor: vol op de neus, naar opzij een punt
        v.voor((v.ZF>14.6)&(v.ZF<22)&(v.YF<20),CR,vanaf=L-14,d=3); v.zij((v.X>L-34)&(v.Z<22)&(v.Z>14.6+glad((L-8-v.X)/26)*7.4),CR,maxy=20)
        for y,z,r,kl in ((9.6,19,9.5,D3),(9.6,19,5,LAMP)): v.voor((v.YF-y)**2+(v.ZF-z)**2<r,kl,vanaf=VX,d=3)
        v.voor(v.YF**2+(v.ZF-18)**2<7,D3,vanaf=VX,d=2); v.voor((v.YF<1.4)&(np.abs(v.ZF-18)<.9),CR,vanaf=VX,d=2)
        d=(v.YF*.8)**2+((v.ZF-28.6)*1.4)**2; v.voor(d<4.6,GR2,vanaf=VX,d=2); v.voor(d<1.3,LAMP,vanaf=VX,d=2)
        q=(Y<18.4)&(X>L-24)&(X<F)&(Z>4+glad((L-12-X)/12)*6)&(Z<10.6); m.o[q]=1; m.c[q]=D3; v.voor((v.ZF<10.6),D3,vanaf=VX,d=4)
        q=(X>L-9)&(X<L-3)&(Y<3)&(Z>7)&(Z<12); m.o[q]=1; m.c[q]=ROOD
    q=m.o&(Z<9.6)&(m.c.min(-1)>150); m.c[q]=(100,100,100)
    if panto_: panto(m,70)
    eind_wand(m,v,kop); return m.prep()

def mat64(deel,laad=False,panto_=False,groen=False):
    """Mat '64 (Plan T en Plan V, 'apekop'): geel met grijze deuren en drie lichtblauwe banen, of het oorspronkelijke groen met een creme band"""
    kop=deel!='mid'; L=230; K=(32,72,44) if groen else GEEL; GR=(68,76,92); BB=(88,168,240)
    def terug(Y,Z):     # hoe ver de kop terugwijkt vanaf de punt, gemeten op een zijfoto
        y=Y/20.2; hk=9+5*glad((Z-24)/10)
        kap=np.interp(Z,[4,8,11,14,17,22,25.5,29.3,31.8,33.4,34.6],[7,4.5,2.6,1.2,.3,0,.5,2,5.2,9,13])+y**3.2*hk     # uitstekende motorkap
        ruit=np.interp(Z,[34.6,41.9,45,46.9,47.5],[13,18,21.5,26,31])+np.interp(Y,[0,7,15,20.2],[0,0,4.2,14])          # vlakke voorruit met schuine zijruiten
        return np.where(Z<34.6,kap,np.maximum(ruit,13+y**3.2*14+(Z-34.6)*.4))
    def fr(X,Y,Z): return L-1.5-terug(Y,Z) if kop else np.full_like(X,L)
    m,v,X,Y,Z=basis(L,lambda Z:20.2-glad((Z-36)/12)**2*8,lambda Y:47.5-(Y/20.2)**2.8*4.5,fr,K,(80,80,80),42.4,bog=((6,50),(L-66,L-20) if kop else (L-50,L-6)))
    v.band(0,L,8,10.8,(52,60,72))
    if groen: v.band(0,L,17,22.4,CR); v.band(0,L,10.8,11.8,CR,d=1); v.band(0,L,40.8,41.8,CR,d=1)
    else:
        # drie banen, vanaf elke kant gezien als '/'
        a0=94 if kop else 128; c=lambda k:a0+k*13+3; R_=np.zeros((L,m.H),bool); L_=R_.copy()
        for k in range(3): R_|=np.abs(v.X-c(k)-(v.Z-26)*.24)<4.1; L_|=np.abs(v.X-c(k)+(v.Z-26)*.24)<4.1
        z=(v.Z>11)&(v.Z<41.4); v.zij((R_&z,L_&z),BB)
    dr=((38,54),(140,156)) if kop else ((38,54),(176,192))
    wi=([(8,19),(22,33)]+[(59+i*13.2,70.6+i*13.2) for i in range(6)]+[(160,171)]) if kop else ([(8,19),(22,33)]+[(59+i*14.4,71.6+i*14.4) for i in range(8)]+[(197,208),(211,222)])
    for a,b in wi: v.raam(a,b,24,37,rand=(100,100,100))
    for a,b in dr: v.deur(a,b,10.8,38.6,K if groen else GR,ramen=(13,2),frame=DG2 if groen else (52,60,72),midden=DG2 if groen else (32,32,32)); open_deur(v,a,b,10.8,38.6) if laad else None
    stellen(m,((5,False),(L-67 if kop else L-51,True))); ventil(m,range(16,L-74,20),GR2)
    if kop:
        v.band(187,195,11.4,38.6,DG2 if groen else (152,112,20),d=1); v.band(188,194,12,38,K,d=1); v.raam(188.6,193.4,27,37); (v.band(188,194,17,22.4,CR,d=1) if groen else None)
        if groen: v.tekst('NS',172,17,D4)
        else: v.tekst('NS',172,14,D4,schaal=1)
        VX=L-60; F=fr(X,Y,Z); ruit=m.o&(X>F-3.4)&(X>L-52)&(Z>34.6)&(Z<42.6)
        # voorruit in drie delen en een driehoekig zijruitje, met kastkleurige stijlen
        def vak(a,b,z0,z1): return ruit&(Y>a)&(Y<b)&(Z>z0)&(Z<z1)
        for a,b,z0,z1 in ((-1,6.3,35.2,41.7),(7.4,14.8,35.2,41.3)):
            m.c[vak(a,b,z0,z1)]=D3; m.c[vak(a+(0 if a<0 else .8),b-.8,z0+.9,z1-.9)]=(48,52,84)
        w=lambda o:(v.X>L-33+o+glad((v.Z-35)/5.6)**2*3)&(v.X<L-22-o-(v.Z-35)*.75)&(v.Z>34.8+o)&(v.Z<41-o); v.zij(w(0),D3,maxy=20); v.zij(w(1),(48,52,84),maxy=20)
        m.c[m.o&(X>L-34)&(Z>41.6)&(Z<44.2)&(X>F-4)]=K; m.c[m.o&(X>L-70)&(Z>44.2)]=(80,80,80)
        if groen: v.voor((v.ZF>43)&(v.ZF<44.2),CR,vanaf=L-60,d=2)
        # donkergrijze kap onder de neus, loopt naar achteren op
        q=(Y<18.6)&(X>L-27)&(X<F)&(Z>4+glad((L-13-X)/14)*6)&(Z<11); m.o[q]=1; m.c[q]=(52,60,72)
        # lampenbalk met rooster, middenlamp, kap en koppeling
        bl=(v.ZF>16.6)&(v.ZF<22.6)&(v.YF<18.6); v.voor(bl,CR if groen else GR,vanaf=VX,d=4); v.voor((v.ZF>17.6)&(v.ZF<21.6)&(v.YF<8.6)&((v.ZF.astype(int)%2)==0),(148,148,148) if not groen else (184,152,92),vanaf=VX,d=2)
        for y,kl in ((11.4,LAMP),(15.2,(196,0,0))): d=(v.YF-y)**2+(v.ZF-19.6)**2; v.voor(d<4.6,D4,vanaf=VX,d=3); v.voor(d<2.4,kl,vanaf=VX,d=3)
        d=(v.YF*.8)**2+((v.ZF-29.4)*1.5)**2; v.voor(d<4.6,D4,vanaf=VX,d=2); v.voor(d<1.3,LAMP,vanaf=VX,d=2)
        v.voor((v.ZF<12.4),(52,60,72),vanaf=VX,d=5); v.voor((v.ZF>8)&(v.ZF<15.6)&(v.YF<7.4),D4,vanaf=VX,d=4); q=(X>L-9)&(X<L-3)&(Y<3.2)&(Z>9)&(Z<14.4); m.o[q]=1; m.c[q]=ROOD
    if panto_: panto(m,16 if kop else 100)
    q=m.o&(Z<10)&(m.c.min(-1)>150); m.c[q]=(100,100,100)
    eind_wand(m,v,kop); return m.prep()
def am35(deel,laad=False,panto_=False):
    """NMBS AM 35 (1935): blauw met beige"""
    kop=deel!='mid'; L=230; BL=(24,56,136) if False else (0,52,160); BL=(16,64,96) if False else (12,36,104); BL=(0,36,132); fr=(lambda X,Y,Z:L-4-(Y/20)**2.4*9-glad((Z-26)/22)**2*4) if kop else (lambda X,Y,Z:np.full_like(X,L))
    m,v,X,Y,Z=basis(L,lambda Z:20-glad((Z-38)/10)**2*8,lambda Y:47.5-(Y/20)**2.6*5,fr,BL,(132,132,132),42,bog=((15,59),(L-60,L-14) if kop else (L-59,L-15)))
    v.band(0,L,23,41,CR); v.band(0,L,8,10.4,D3); v.band(0,L,22,23.2,GOUD,d=1)
    dr=((26,40),(104,118),(178,192)) if kop else ((26,40),(108,122),(190,204))
    for a,n in ((43,4),(121,4) if kop else (125,4)): [v.raam(a+i*14.6,a+13+i*14.6,25,37,rand=(96,60,8)) for i in range(n)]
    v.raam(6,14.4,25,37); v.raam(15.4,24,25,37); (v.raam(196,205,26,37) if kop else v.raam(207,221,25,37))
    dk=np.where((v.Z>23)[...,None],np.array(CR,np.float32),np.array(BL,np.float32))
    for a,b in dr: v.deur(a,b,10.6,39,dk,ramen=(14,2),frame=(40,40,60),midden=GR3); open_deur(v,a,b,10.6,39) if laad else None
    stellen(m,((14,False),(L-61 if kop else L-60,True))); ventil(m,range(20,L-60,24),GR3)
    if kop:
        VX=L-26; v.voor((v.ZF>23)&(v.ZF<41),CR,vanaf=VX)
        for a,b in ((-1,4.6),(6.2,11.2),(12.6,17)): v.voor((v.ZF>26)&(v.ZF<38)&(v.YF>a)&(v.YF<b),D3,vanaf=VX); v.voor((v.ZF>27)&(v.ZF<37)&(v.YF>a+(0 if a<0 else .9))&(v.YF<b-.9),(48,52,84),vanaf=VX)
        lichten(v,16,10,14); v.voor((v.YF<1.6)&(np.abs(v.ZF-41.6)<1.4),LAMP,vanaf=VX); buffers(m); v.voor((v.ZF<11),D3,vanaf=VX)
    if panto_: panto(m,40); panto(m,150)
    eind_wand(m,v,kop); return m.prep()
