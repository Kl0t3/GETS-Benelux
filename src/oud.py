"""Historische treinstellen (1924-1966), zelf gemaakt in de modelruimte van GETS; draaistellen uit GETS-modellen (GPL v2)."""
from verf import *; from eigen import bron,grid,plak,glad,eind_wand,lichten,open_deur,staaf
DG=(32,72,44); DG2=(16,52,24); CR=(244,220,176); GOUD=(212,156,32)
def basis(L,hw,top,fr,kl,dak,dz,z0=8,bog=((6,49),),zt=0):
    """kast: hw en top zijn arrays, fr = voorkant; kl kastkleur, dak dakkleur vanaf hoogte dz"""
    m=Model(L=L); X,Y,Z=grid(m); bo=np.zeros_like(X,bool)
    for a,b in bog: bo|=(X>a)&(X<b)
    body=(Y<hw(Z))&(Z<top(Y))&(Z>np.where(bo,10,z0))&(X<fr(X,Y,Z)); m.o[body]=1; m.c[body]=kl; m.c[body&((Z>dz)|((Y<hw(Z)-3)&(Z>dz-5)))]=dak
    return m,V(m,L+int(dz)),X,Y,Z
def stellen(m,xs):
    don=lambda c: np.where(c.min(-1,keepdims=True)>120,72,c)
    for x,sp in xs: plak(m,'BR_4110_middle1',10,46,0,9,x+(4 if sp else 5),spiegel=sp,kl=don)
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

def schort(m,v,a,b,kl=D3,z=4.4,naad=11):
    """doorlopende afscherming onder de vloer, tussen de draaistellen, met schuine uiteinden en naden"""
    X,Y,Z=grid(m); q=(X>a+(10-Z))&(X<b-(10-Z))&(Y<19.6-np.clip(10-Z,0,9)*.55)&(Z>z)&(Z<10.6)&~m.o; m.o[q]=1; m.c[q]=kl; m.c[q&((X.astype(int)%naad)==0)]=D4
def mat24(deel,laad=False,panto_=False):
    """Blokkendoos (1924), bak 19,80 m, als stoptrein mBD + Cec + mC. Maten van de NS-tekeningen type I, IV en V (NS materieelalbum, via railwiki.nl).
    kop met panto_: mBD met bagageruimte en tweede klas; kop: mC, derde klas; mid: Cec. Eerste kleuren, creme boven en groen onder, zoals BD 9006 in Haarlem (Het Utrechts Archief 151648);
    tot 1928 had een motorrijtuig maar een stroomafnemer, op die foto boven het draaistel bij de cabine"""
    kop=deel!='mid'; bd=kop and panto_; L=198; RM,RM2,RM3=(196,180,136),(176,156,108),(204,204,168); G3=(56,96,72); fr=(lambda X,Y,Z:L-5-(Y/20)**2*1.6) if kop else (lambda X,Y,Z:np.full_like(X,L))
    m,v,X,Y,Z=basis(L,lambda Z:19.6-glad((Z-41)/7)**2*6,lambda Y:48.6-(Y/19.6)**2.4*5.6,fr,DG,RM,42.5,bog=((11,57),(141,187)))
    m.c[m.o&(Z>41.4)&(Z<43.6)&(Y>12)]=RM2; v.band(0,L,24,25,DG2,d=1); v.band(0,L,10,12,DG2,d=1); v.band(0,L,39.6,41.4,DG2,d=1)
    # dubbele deuren aan de uiteinden, rij hoge ramen ertussen
    v.vlak(0,L,25,39.6,CR)
    dr=((7,22),(116,131)) if bd else ((7,22),(168,183)) if kop else ((7,22),(176,191))
    for a,b in dr:
        c=(a+b)/2; v.band(a,b,11,41,DG2); v.band(a+1,b-1,12,40,DG,d=1); (open_deur(v,a,b,11,40) if laad else None); v.raam(a+1.6,c-.4,26,38.6,rand=DG2); v.raam(c+.4,b-1.6,26,38.6,rand=DG2); v.band(c-.5,c+.5,12,40,DG2,d=1); v.band(c-3,c-2,20,24,GR1,d=1); v.band(c+2,c+3,20,24,GR1,d=1)
    for a,b in ((26,38),(44,56),(62,74),(81.5,93.5),(99.5,111.5)) if bd else tuple((a,a+10) for a in ((26.9,42.5,58.7,74.8,91,106.8,123,138.2,153.2) if kop else (25.5,41.9,57.2,73.8,90,105.3,131.2,146.8,161.9))): v.venster(a,b,26,39.2,(128,68,8),balk=4)
    for a in (23,78,114,132,179) if bd else (23.5,72,120,166) if kop else (71,129): v.band(a-.5,a+.5,12,24,DG2,d=1)
    if bd:      # bagageruimte: dubbele deur en een smal raam
        v.venster(141,147,26,38,(128,68,8)); v.vlak(155,172,11,41,DG2,d=1); v.vlak(156,171,12,40,DG,d=1); v.vlak(163,164,12,40,DG2,d=1); [v.venster(a,a+5,26.6,36,(128,68,8)) for a in (157,165)]
    if deel=='mid': v.venster(120,126,26,39.2,(128,68,8),balk=4); q=(X>117.6)&(X<127.8)&(Y<9)&(Z>46)&(Z<50); m.o[q]=1; m.c[q]=RM2      # toilet met de waterbak op het dak
    for a in (39,95) if bd else (38,149) if kop else (38,158): v.tekst('2' if bd else '3',a,17,CR)
    if kop: v.vlak(183,190,11,41,DG2,d=1); v.vlak(184,189,12,40,DG,d=1); v.venster(184,189,25,38.6,(128,68,8))
    # onderkasten en lichte treeplanken onder de deuren
    q=(X>58)&(X<92)&(Y>11)&(Y<17.4)&(Z>3.6)&(Z<9); m.o[q]=1; m.c[q]=D3; m.c[q&((X.astype(int)%6)==0)]=D1; q=(X>104)&(X<136)&(Y>11)&(Y<17)&(Z>4.4)&(Z<9); m.o[q]=1; m.c[q]=D2
    stellen(m,((11,False),(142,True))); ventil(m,(22,52,140) if kop else (28,62,96,150,176),RM2)
    for a,b in ((3,25),((150,195) if bd else (168,195) if kop else (174,195)),*(((114,133),) if bd else ())):
        for z in (5.6,8.8): q=(X>a)&(X<b)&(Y>18.4)&(Y<20.6)&(np.abs(Z-z)<.7); m.o[q]=1; m.c[q]=GR1
    if kop:
        VX=L-12; F,H=v.YF,v.ZF; k=lambda c,kl,d=3:v.voor(c,kl,d=d,vanaf=VX)
        k((H>25)&(H<41),CR,2); k((H>25)&(H<39.6)&(F>1.4)&(F<14.6),(128,68,8)); k((H>26)&(H<38.6)&(F>2.4)&(F<13.6),(48,52,84)); k((H>35.4)&(H<37)&(F>3.4)&(F<12.6),(80,80,116)); k((H>40.4)&(H<45.4-(F/14)**2*1.6)&(F>2.4)&(F<13.6),CR); k(((F-8)**2+(H-42.6)**2<1.6),D3,1)
        k((F<.9)&(H>19)&(H<46),DG2,1); k((F>16)&(F<18.4)&(H>35)&(H<39)&((H.astype(int)%2)==0),CR,1)
        k((H>13)&(H<17.6),(196,0,0)); e=(F-13.4)**2+(H-21)**2; k(e<8,GR2); k(e<4,LAMP); k((H<11.6),D3); buffers(m,kl=D3)
    if kop: panto(m,153); q=(X>66)&(X<128)&(Y<7)&(Z>47)&(Z<50.6)&((Y>5.8)|(Z<49)|((X.astype(int)%6)<2)); m.o[q]=1; m.c[q]=RM2; m.c[q&(Z>49.6)]=RM3
    eind_wand(m,v,kop); return m.prep()
def stroomneus(L,A=13):
    """kop van Mat '34 en '36, opgemeten van een zijfoto van koprijtuig 616 (Het Utrechts Archief 160670): voorwand loopt licht naar achteren, boven de ruiten een koepel"""
    return lambda X,Y,Z:L-1.5-np.interp(Z,[4,8,11,14,18,24.4,32.2,38.2,41.6,44.8,46.3,47],[7,3,1,.4,0,1.2,3.6,6.8,10.5,16.5,23,28])-(Y/20.2)**2.7*A
def stroomgezicht(m,v,L,K,R,ZG,rand):
    """beschildering van de kop: rode band met drie lampjes, ruiten, twee koplampen, rode band onder, cabinedeur, lichte schort onder de neus"""
    VX=L-40; X,Y,Z=grid(m); f=(v.X>L-18.4)
    v.voor((v.ZF>36.4)&(v.ZF<42.4),R,vanaf=VX); v.zij(f&(v.Z>36.4)&(v.Z<42.4),R,maxy=21); v.voor((v.ZF>10.6)&(v.ZF<14),R,vanaf=VX); v.zij(f&(v.Z>10.6)&(v.Z<14),R,maxy=21)
    m.c[m.o&(X>L-46)&(Z>42.4)]=ZG
    q=(Y<18.6)&(X>L-26)&(X<L-3-(Y/20.2)**2.7*12)&(Z>4.6+np.clip(X-(L-12),0,9)*.5+np.clip(L-20-X,0,9))&(Z<10.6); m.o[q]=1; m.c[q]=ZG
    for a,b in ((-1,2.6),(3.4,7.6)): v.voor((v.ZF>26.4)&(v.ZF<35.6)&(v.YF>a)&(v.YF<b),rand,vanaf=VX); v.voor((v.ZF>27.2)&(v.ZF<34.8)&(v.YF>a+(0 if a<0 else .8))&(v.YF<b-.8),(48,52,84),vanaf=VX)
    v.voor((v.ZF>26.8)&(v.ZF<35.4)&(v.YF>9.6)&(v.YF<14.2),rand,vanaf=VX); v.voor((v.ZF>27.8)&(v.ZF<34.4)&(v.YF>10.5)&(v.YF<13.4),(48,52,84),vanaf=VX)
    v.zij((v.X>L-16)&(v.X<L-9)&(v.Z>26.8)&(v.Z<35.4),rand,maxy=21); v.zij((v.X>L-15)&(v.X<L-10)&(v.Z>27.8)&(v.Z<34.4),(48,52,84),maxy=21)
    d=(v.YF-9)**2+(v.ZF-20.4)**2; v.voor(d<8.4,GR2 if K!=(200,200,200) else GR3,vanaf=VX); v.voor(d<4.4,LAMP,vanaf=VX)
    v.voor((v.YF<1.4)&(np.abs(v.ZF-39.2)<1.4),LAMP,vanaf=VX); v.voor((np.abs(v.YF-6)<1.4)&(np.abs(v.ZF-39.2)<1.4),(216,216,216),vanaf=VX)
    v.vlak(L-27,L-18,11.6,41.6,GR3 if K==(200,200,200) else DG2,d=1); v.vlak(L-26,L-19,12.4,40.6,K,d=1); v.venster(L-25,L-20,25,38,rand)
    q=(X>L-9)&(X<L-1)&(Y<3)&(Z>6)&(Z<10.6); m.o[q]=1; m.c[q]=ROOD
def stroomkast(L,kop,K,ZG,R,bog,A=13):
    """gemeenschappelijke bak van Mat '34 en '36: dunne rode biezen, licht dak en lichte schorten"""
    fr=stroomneus(L,A) if kop else (lambda X,Y,Z:np.full_like(X,L))
    m,v,X,Y,Z=basis(L,lambda Z:20.2-glad((Z-35)/13)**2*8.5,lambda Y:47-(Y/20.2)**2.6*4,fr,K,ZG,42.4,bog=bog); v.band(0,L,8,10.6,ZG); v.band(0,L,10.6,11.6,R,d=1); v.band(0,L,41.2,42.4,R,d=1); return m,v,X,Y,Z
def stroomdeur(m,v,a,b,K,rand,laad=False,glas=True):
    a,b=round(a),round(b); v.vlak(a,b,9,40,rand,d=1); v.vlak(a+1,b-1,9.6,39.2,K,d=1); c=(a+b)//2; w=3 if b-a<13 else 4; v.vlak(c,c+1,9.6,39.2,rand,d=1)
    if glas: [v.venster(s,s+w,24,38,rand) for s in (c-w,c+1)]
    if laad: open_deur(v,a,b,9.6,38.6)
    v.vlak(a,b,7.6,8.8,GR3,d=1)
def mat34(deel,laad=False):
    """DE3 (1934): zilvergrijs met rode biezen. kop: Bk, deuren en ramen teruggerekend uit de fabrieksfoto van stel 1 (Het Utrechts Archief 164437); mid: CDo met de machinekamer, naar dezelfde foto, 161976 en de NS-zijtekening op railwiki.nl, die ook de neus en de ramen van de Bk bevestigt (verschil hoogstens 2 voxels)"""
    kop=deel!='mid'; L=214; G=(200,200,200); R=(196,0,0); ZG=(184,184,184); KZ=(120,120,120)
    m,v,X,Y,Z=stroomkast(L,kop,G,ZG,R,((0,24),(L-67,L-23)) if kop else ((0,24),(L-24,L)))
    schort(m,v,22,L-64 if kop else L-22,ZG,naad=27)
    if kop:
        for a,b in ((170.6,183.6),(151.6,164.6),(132.6,145.6),(113.4,126.4),(73.8,86.8),(54.8,67.8),(35.8,48.8),(16.6,29.6)): v.venster(a,b,24.4,38,KZ,balk=5)
        v.venster(6,11,24.4,38,KZ); stroomdeur(m,v,94,106,G,GR3,laad)
    else:
        for a,b in ((44.8,58.6),(26.6,40.4),(8.4,22.2)): v.venster(a,b,24.4,38,KZ,balk=5)
        for a in (77,188.4,200): v.venster(a,a+5.4,24.4,38,KZ)
        stroomdeur(m,v,160,177,G,GR3,laad); stroomdeur(m,v,62,71,G,GR3)
        for a,b,z1,z2 in ((84,98,12,30),(108,122,12,30),(132,150,18,34)): v.vlak(a,b,z1,z2,GR2,d=1); v.vlak(a+1,b-1,z1+1,z2-1,G,d=1)
        k_=(v.X>110)&(v.X<120)&(v.Z>14)&(v.Z<28)&(v.Z.astype(int)%2==0); v.zij(k_,GR2,d=1)
        for a in (88,104,120,140): q=(np.abs(X-a)<2.2)&(Y<2.6)&(Z>45)&(Z<51); m.o[q]=1; m.c[q]=GR3; m.c[q&(Z>50)]=D2      # uitlaten van de twee dieselmotoren
    stellen(m,((-22,True),(L-67,True)) if kop else ((-22,True),(L-23,False))); ventil(m,(40,96,152) if kop else (30,190),GR2)
    if kop: stroomgezicht(m,v,L,G,R,ZG,GR3)
    q=m.o&(Z<9.6)&(m.c.min(-1)>210); m.c[q]=(100,100,100)
    eind_wand(m,v,kop); return m.prep()

def mat36(deel,laad=False,panto_=False):
    """Stroomlijnmaterieel (1936), driewagenstel 601-637: donkergroen met rode biezen, aluminiumkleurig dak en schorten.
    Deuren, ramen en stroomafnemers van de NS-zijtekening van het driewagenstel (bakken 306-308) op railwiki.nl. kop: Bk; kop met panto_: CDk met bagageruimte; mid: Ce met de ingeklapte reservestroomafnemer.
    De gestroomlijnde verhoging onder de stroomafnemer achter de cabine naar foto's van 616 en 619 (Het Utrechts Archief 160670 en 168836)."""
    kop=deel!='mid'; L=230; R=(196,0,0); ZG=(168,168,168); KZ=(168,168,168); cd=kop and panto_
    m,v,X,Y,Z=stroomkast(L,kop,DG,ZG,R,((12,56),(L-67,L-23) if kop else (L-56,L-12))); schort(m,v,52,L-64 if kop else L-52,ZG,naad=23)
    if cd:
        for i in range(8): a=116.4-i*14.3; v.venster(a,a+11.2,24.4,38,KZ,balk=5)
        v.venster(141.6,146.8,24.4,38,KZ); stroomdeur(m,v,130,140,DG,DG2,laad); stroomdeur(m,v,4,13,DG,DG2,laad); stroomdeur(m,v,174,191,DG,DG2)
    elif kop:
        for a,b in ((183.2,196.4),(165.6,178.8),(147.6,160.8),(129.7,142.9),(73,86.2),(54.5,67.7),(36,49.2),(17.1,30.3)): v.venster(a,b,24.4,38,KZ,balk=5)
        v.venster(104,111,24.4,38,KZ); stroomdeur(m,v,89,99,DG,DG2,laad); stroomdeur(m,v,116.6,126,DG,DG2,laad); stroomdeur(m,v,5,14,DG,DG2)
    else:
        for a0 in (18.4,136):
            for i in range(5): v.venster(a0+i*15.9,a0+12.2+i*15.9,24.4,38,KZ,balk=5)
        for a in (5,97,123,216): stroomdeur(m,v,a,a+9,DG,DG2,laad)
        v.venster(111.6,118.6,24.4,38,KZ); panto(m,192,h=5,kl=(64,64,64))      # reservestroomafnemer
    stellen(m,((11,False),(L-67 if kop else L-56,True))); ventil(m,range(24,146 if kop else 212,30),GR2)
    if kop:
        stroomgezicht(m,v,L,DG,R,ZG,(200,200,200))
        bult=np.interp(X,[152,162,197,208],[46,50.4,50.4,46])-(Y/12.5)**2.4*3.4; q=(X>152)&(X<208)&(Y<13)&(Z>43)&(Z<bult); m.o[q]=1; m.c[q]=ZG
        panto(m,170,kl=(64,64,64))
    q=m.o&(Z<9.6)&(m.c.min(-1)>200); m.c[q]=(100,100,100)
    eind_wand(m,v,kop); return m.prep()

def de2(deel,laad=False):
    """Blauwe Engel (1953): blauw met oranje banden. Neus, deuren en ramen opgemeten van de NS-zijtekening (bak 118 BCk) op railwiki.nl, gecontroleerd met foto's van motorrijtuig 21 en DE2 61 (Het Utrechts Archief 151186 en 151332); kleuren naar motorrijtuig 41"""
    L=230; BL=(52,112,132); OR=(252,80,0); DAK_=(200,200,200); RND=(216,216,216)
    m,v,X,Y,Z=basis(L,lambda Z:20.2-glad((Z-36)/12)**2*8,lambda Y:46.4-(Y/20.2)**2.8*4.5,lambda X,Y,Z:L-1.5-np.interp(Z,[4,8,12,18,24,27,30,33,36.4,39,40.2,41.5,42.8,44.1,45.4,46.4],[7,3,.6,0,.5,1.2,2,2.8,4,5.8,7.1,8.8,10.7,15,20.8,28])-(Y/20.2)**3*11,BL,DAK_,42,bog=((0,24),(L-67,L-23)))
    v.band(0,L,8,10.4,GR2); v.band(0,L,10.4,11.4,OR,d=1); v.band(0,L,41,42,OR,d=1); schort(m,v,22,L-64,(148,148,148),naad=9)
    for a,b in ((185.6,197.8),(169.6,181.8),(154,166.2),(138.4,150.6),(122.8,135),(106.6,118.8),(66,78),(50.3,62.3),(34.6,46.6),(19,31),(8.6,14.6)): v.venster(a,b,24.4,37.6,RND,balk=5)
    v.vlak(201,210,11.4,41,(24,80,108),d=1); v.vlak(202,209,12.4,40.2,BL,d=1); v.venster(203,208,25,37.6,RND)
    v.vlak(85,100,9,39.6,(24,80,108),d=1); v.vlak(86,99,9.6,38.8,BL,d=1); v.vlak(92,93,9.6,38.8,(24,80,108),d=1); [v.venster(s,s+4,24,37.6,GR2) for s in (88,93)]; (open_deur(v,85,100,9.6,38.8) if laad else None); v.vlak(85,100,7.4,8.8,GR3,d=1)
    v.venster(212,217,26,37,RND)
    stellen(m,((-22,True),(L-67,True))); ventil(m,(30,120,176),GR2)
    for a in (64,): q=((X-a)**2+Y**2<30)&(Z>44)&(Z<48); m.o[q]=1; m.c[q]=(216,216,216); q=((X-a)**2+Y**2<5)&(Z>47)&(Z<50.4); m.o[q]=1; m.c[q]=D2      # uitlaat in een lage ronde kap
    VX=L-34; f=v.X>210
    # oranje band boven de ruiten en onder om de neus
    v.zij(f&(v.Z>38)&(v.Z<42),OR,maxy=21); v.voor((v.ZF>38)&(v.ZF<42),OR,vanaf=VX,d=3); v.zij(f&(v.Z>10.4)&(v.Z<14.4),OR,maxy=21); v.voor((v.ZF>10.4)&(v.ZF<14.4),OR,vanaf=VX,d=3)
    # ruiten: gedeelde middenruit, schuine zijruit; daaronder het vleugelwiel, de oranje punt en de lampen
    vak=lambda a,b,o:(v.ZF>26.4+o)&(v.ZF<37.4-o)&(v.YF>a+(0 if a<0 else o))&(v.YF<b-o)
    v.voor(vak(-1,8.6,0),RND,vanaf=VX,d=3); v.voor(vak(-1,8.6,1)&(v.YF>.6),(48,52,84),vanaf=VX,d=3)
    v.voor((v.ZF>26.4)&(v.ZF<37.4)&(v.YF>9.6+(v.ZF-26.4)*.12)&(v.YF<16.4),RND,vanaf=VX,d=3); v.voor((v.ZF>27.4)&(v.ZF<36.4)&(v.YF>10.8+(v.ZF-26.4)*.12)&(v.YF<15.4),(48,52,84),vanaf=VX,d=3)
    v.voor((v.ZF>14)&(v.ZF<22)&(v.YF<(22-v.ZF)*.34),OR,vanaf=VX,d=2)
    v.voor((np.abs(v.ZF-24.2-v.YF*.12)<.8)&(v.YF<6),(216,216,216),vanaf=VX,d=1); v.voor((v.YF<1.4)&(np.abs(v.ZF-23.6)<1.4),(216,216,216),vanaf=VX,d=1)
    d_=(v.YF-10.4)**2+(v.ZF-18.6)**2; v.voor(d_<7.4,GR2,vanaf=VX); v.voor(d_<3.6,LAMP,vanaf=VX); v.voor((v.ZF<10.4),(148,148,148),vanaf=VX)
    for y in (6.4,): v.voor((np.abs(v.YF-y)<1.3)&(np.abs(v.ZF-40)<1.2),LAMP,vanaf=VX)
    m.c[m.o&(X>L-34)&(Z>42.2)]=DAK_
    q=(Y<18.6)&(X>L-26)&(X<L-3-(Y/20.2)**3*11)&(Z>4.6+np.clip(X-(L-12),0,9)*.5+np.clip(L-20-X,0,9))&(Z<10.4); m.o[q]=1; m.c[q]=(148,148,148)
    q=m.o&(Z<9.6)&(m.c.min(-1)>180); m.c[q]=(100,100,100)
    q=(X>L-7)&(Y<3)&(Z>6)&(Z<10); m.o[q]=1; m.c[q]=ROOD; eind_wand(m,v,True); return m.prep()
def mat54(deel,laad=False,panto_=False):
    """Hondekop (1956), vierwagenstel zoals 766. Neus, deuren, ramen en draaistellen opgemeten van de NS-zijtekening van ElD4 plan P (bakken 338-341) op railwiki.nl, de stand van de voorruit ook van een zijfoto van 379 en 336 (Het Utrechts Archief 151703).
    kop: Bk; kop met panto_: BDk met bagageruimte. Elke kopbak heeft twee stroomafnemers, een vlak achter de cabine en een bij de bakovergang; de tussenbakken hebben er geen."""
    kop=deel!='mid'; L=230; G=(32,72,44); bd=kop and panto_
    def terug(Y,Z):
        y=Y/20.2
        neus=np.interp(Z,[4,8,11,14,17.6,22,24.8,27.2,29.6,30.8,32,33.2,34.6],[8,5.5,3,1.2,0,.4,1.3,2.6,5,7.6,11.2,15,19.4])+y**2.9*(11+6*glad((Z-22)/11))
        ruit=np.interp(Z,[34.6,36,40,43.5,45.3,46.5,47.5],[19.4,20.6,23.6,26.2,30,33.4,38])+np.interp(Y,[0,6.6,14.5,20.2],[0,0,4,11])
        return np.where(Z<34.6,neus,np.maximum(ruit,19.4+y**2.9*13+(Z-34.6)*.3))
    fr=lambda X,Y,Z:L-1.5-terug(Y,Z) if kop else np.full_like(X,L)
    c1,c2=(25,182) if kop else (32,198); DAK_=(132,132,132)
    m,v,X,Y,Z=basis(L,lambda Z:20.2-glad((Z-36)/12)**2*8,lambda Y:47.5-(Y/20.2)**2.8*4.5,fr,G,DAK_,42,bog=((c1-22,c1+22),(c2-22,c2+22)))
    v.band(0,L,8,10.6,D3); v.band(0,L,10.6,11.8,CR,d=1); v.band(0,L,40.4,41.4,CR,d=1); schort(m,v,c1+18,c2-18)
    def ramen(l): [v.venster(a,b,25,38,(148,148,148),balk=5) for a,b in l]
    def smal(l): [v.venster(a,b,25.4,37.6,(148,148,148)) for a,b in l]
    def deur(a,b,breed=False):
        a,b=round(a),round(b); v.vlak(a,b,8.6,39.4,DG2); v.vlak(a+1,b-1,9.4,38.6,G); c=(a+b)//2; v.vlak(c,c+1,9.4,38.6,DG2,d=1); w=4 if b-a>12 else 3
        for s in (c-1-w,c+2): v.venster(s,s+w,24,37,D3)
        if laad and not breed: open_deur(v,a,b,9.6,38.6)
        v.vlak(a,b,7.4,8.6,GR3,d=1)
    if bd:
        ramen(((27,37.8),(42,52.8),(56.4,67.2),(71.4,82.2),(86,96.8))); smal(((122.5,127.5),(141,146),(175.4,180.4))); deur(8,20); deur(104,116); deur(152,169,True)
    elif kop:
        ramen(((26.4,37),(41.4,52),(56,66.6),(71,81.6),(85.6,96.2),(100.3,110.9),(114.6,121.8),(159,169.6),(173.6,184.2))); smal(((125.8,130.4),)); deur(7,20); deur(142,155)
        v.vlak(124,132,38.6,40.2,WIT,d=1)
    else:
        ramen(((29.6,42.8),(49.8,63),(70.2,83.4),(90.5,103.7),(126,139.2),(146.4,159.6),(166.7,179.9),(187,200.2))); smal(((112.7,117.9),)); deur(8,21); deur(208,221)
    plak(m,'BR_4110_middle1',10,46,0,9,c1-18); plak(m,'BR_4110_middle1',10,46,0,9,c2-18,spiegel=True); m.c[m.o&(Z<9.4)&(m.c.min(-1)>120)]=D1
    ventil(m,range(56,162,26) if kop else range(20,212,27),(100,100,100))
    for y in (-10,10): q=(X>16)&(X<(184 if kop else 214))&(np.abs(np.arange(m.W)+.5-m.W/2-y)[None,:,None]<.6)&(Z>45)&(Z<47.6); m.o[q]=1; m.c[q]=GR3      # leidingen langs het dak
    if kop:
        VX=L-60; F=fr(X,Y,Z)
        v.vlak(186,193,9.4,39.4,DG2,d=1); v.vlak(187,192,10.4,38.6,G,d=1); v.venster(187,192,26,37.6,GR2); v.vlak(194,199,24,30,DG2,d=1)      # cabinedeur en het luik ernaast
        ruit=m.o&(X>F-3.4)&(X>L-48)
        for a,b,z1 in ((-1,5.9,41.6),(7,14.4,41.2)):
            q=ruit&(Y>a)&(Y<b)&(Z>34.4)&(Z<z1); m.c[q]=GR2; q=ruit&(Y>a+(0 if a<0 else .9))&(Y<b-.9)&(Z>35.3)&(Z<z1-.9); m.c[q]=(48,52,84)
        w=lambda o:(v.X>194.6+o+np.clip(v.Z-36,-3,0)*-.9)&(v.X<204.2-o-(v.Z-33)*.5)&(v.Z>33+o)&(v.Z<40.6-o); v.zij(w(0),GR2,maxy=21); v.zij(w(1),(48,52,84),maxy=21)
        m.c[m.o&(X>L-42)&(Z>41.8)&(Z<44)&(X>F-4)]=G; v.voor((v.ZF>43)&(v.ZF<44.2),CR,vanaf=VX,d=2); m.c[m.o&(X>L-72)&(Z>44.2)]=DAK_
        for s in (-5.4,5.4):      # twee lampen boven de voorruit
            q=(X>199.6)&(X<203.2)&((np.arange(m.W)+.5-m.W/2-s)[None,:,None]**2+(Z-44.4)**2<2.2); m.o[q]=1; m.c[q]=GR3; m.c[q&(X>202.2)]=(216,216,216)
        # creme snor: vol op de neus, naar opzij een punt; daaronder de creme lijn
        v.voor((v.ZF>14)&(v.ZF<21)&(v.YF<20),CR,vanaf=L-13,d=3); v.zij((v.X>197.4)&(v.Z<20.9)&(v.Z>20.9-(v.X-197.4)/20*6.9),CR,maxy=21); v.zij((v.X>200)&(v.Z<11.8)&(v.Z>10.2),CR,maxy=21); v.voor((v.ZF>10.2)&(v.ZF<11.8),CR,vanaf=VX,d=2)
        for y,z,r_,kl in ((9.6,17.4,9.5,D3),(9.6,17.4,5,LAMP)): v.voor((v.YF-y)**2+(v.ZF-z)**2<r_,kl,vanaf=VX,d=3)
        v.voor(v.YF**2+(v.ZF-17)**2<7,D3,vanaf=VX,d=2); v.voor((v.YF<1.4)&(np.abs(v.ZF-17)<.9),CR,vanaf=VX,d=2)
        d=(v.YF*.8)**2+((v.ZF-27.4)*1.4)**2; v.voor(d<4.6,GR2,vanaf=VX,d=2); v.voor(d<1.3,LAMP,vanaf=VX,d=2)
        q=(Y<18.4)&(X>L-24)&(X<F)&(Z>4+glad((L-12-X)/12)*6)&(Z<10.2); m.o[q]=1; m.c[q]=D3; v.voor((v.ZF<10.2),D3,vanaf=VX,d=4)
        q=(X>L-9)&(X<L-3)&(Y<3)&(Z>7)&(Z<12); m.o[q]=1; m.c[q]=ROOD
        panto(m,166,kl=(64,64,64)); panto(m,12,h=5,kl=(64,64,64))
    eind_wand(m,v,kop); return m.prep()
def eenarm(m,x,z,op=True,kl=(64,48,48),rug=False):
    """eenarmige stroomafnemer (Faiveley) op het dak; x = begin van het frame, 30 voxels lang, knie aan de hoge kant (rug=True: aan de lage kant); op=False is ingeklapt"""
    X,Y,Z=grid(m)
    def blok(a,b,y0,y1,z0,z1,k): q=(X>a)&(X<b)&(Y>=y0)&(Y<y1)&(Z>z0)&(Z<z1); m.o[q]=1; m.c[q]=k
    for a in (x+2,x+24): blok(a,a+2,5,7,z-1,z+2,(116,68,40))
    blok(x,x+28,4.4,6,z+1,z+2.4,kl); blok(x,x+1.4,0,6,z+1,z+2.4,kl); blok(x+26.6,x+28,0,6,z+1,z+2.4,kl)
    w=(lambda a:2*x+28-a) if rug else (lambda a:a)
    if op: staaf(m,w(x+12),z+2,w(x+25),z+9,1,1,1.4,kl); staaf(m,w(x+25),z+9,w(x+9),z+16.4,3,1.6,1.05,kl); a,h=w(x+9),z+16.4
    else: staaf(m,x+12,z+2.6,x+26,z+3.6,1,1,1.3,kl); staaf(m,x+26,z+3.6,x+5,z+4.6,3,1.6,1,kl); a,h=x+5,z+4.6
    for d in (-1.5,1.5): blok(a+d-.8,a+d+.8,0,9.4,h-.4,h+1.2,kl)
def mat64(deel,laad=False,panto_=False,groen=False):
    """Mat '64 (Plan T en Plan V, 'apekop'): geel met grijze deuren en drie lichtblauwe banen, of het oorspronkelijke groen met een creme band.
    Neus, ramen, deuren en draaistellen opgemeten van de NS-zijtekeningen van ElD2 401-438 (bakken 336 en 337) en ElD4 Plan T (348-351) op railwiki.nl. De neus houdt zijn ware vorm (hoogteschaal), de rest van de bak is gelijkmatig ingekort.
    kop: Bk; kop met panto_: ABDk van Plan V met bagagedeur en twee eenarmige stroomafnemers naast elkaar; mid met panto_: BD van Plan T met beide stroomafnemers; mid: AB zonder"""
    kop=deel!='mid'; L=230; K=(32,72,44) if groen else GEEL; GR=(68,76,92); BB=(88,168,240)
    def terug(Y,Z):     # hoe ver de kop terugwijkt vanaf de punt, rij voor rij gemeten op de zijtekening
        y=Y/20.2; hk=9+5*glad((Z-24)/10)
        kap=np.interp(Z,[4,8,11,16,24,27,29.3,30.6,31.7,32.8,34,34.6],[5.4,2.4,1.2,0,0,.7,1.9,3.2,5.2,8.5,11.6,12.8])+y**3.2*hk     # uitstekende motorkap
        ruit=np.interp(Z,[34.6,36.3,38.6,40.9,43.3,44.4,45.6,46.7,47.5],[12.8,14.1,15.6,17.2,18.9,20.1,21.8,24.3,30])+np.interp(Y,[0,7,15,20.2],[0,0,2.8,9])          # vlakke voorruit met schuine zijruiten
        return np.where(Z<34.6,kap,np.maximum(ruit,12.8+y**3.2*11+(Z-34.6)*.4))
    def fr(X,Y,Z): return L-1.5-terug(Y,Z) if kop else np.full_like(X,L)
    c1,c2=(28,187) if kop else (32,198)      # hart van de draaistellen
    m,v,X,Y,Z=basis(L,lambda Z:20.2-glad((Z-36)/12)**2*8,lambda Y:47.5-(Y/20.2)**2.8*4.5,fr,K,(80,80,80),42.4,bog=((c1-22,c1+22),(c2-22,c2+22)))
    v.band(0,L,8,10.8,(52,60,72)); abk=kop and panto_
    dr=((51,62),(137,148)) if abk else ((51,62),(154,165)) if kop else ((164,175),) if panto_ else ((55,66),(156,167))
    wi=(((6.4,16.4),(21,31),(35.5,45.5),(69,79),(86.3,96.3),(104.3,114.3),(122,132)) if abk else ((6.4,16.4),(21,31),(35.5,45.5),(80.5,90.5),(95,105),(109.5,119.5),(124,134),(138.5,148.5),(170.5,180.5),(185,195)) if kop else
        ((80,91),(99,110),(116,127),(133,144),(182,193),(197.5,208.5),(212,223)) if panto_ else ((7,18),(22.5,33.5),(37,48),(72.5,83.5),(91.5,102.5),(110,121),(128.5,139.5),(175,186),(193,204),(212,223)))
    if groen: v.vlak(0,L,17,22.4,CR); v.vlak(0,L,10.8,11.8,CR,d=1); v.vlak(0,L,40.8,41.8,CR,d=1)
    else:
        # drie schuine banen, vanaf elke kant gezien als '/'
        R_=np.zeros((L,m.H),bool); L_=R_.copy(); z=(v.Z>10.8)&(v.Z<42.4)
        for c in (95,111,127) if abk else (72,88.5,104.5) if kop else (113,130,147): R_|=np.abs(v.X-c-(v.Z-26)*.26)<5.6; L_|=np.abs(v.X-c+(v.Z-26)*.26)<5.6
        v.zij((R_&z,L_&z),BB,maxy=21)
    KZ=(100,100,100) if groen else D3
    for a,b in wi: v.venster(a,b,24,37.4,KZ,balk=5)
    for a,b in ((70,75),) if kop and not abk else ((153,158),) if abk else ((149.5,154.5),(62.5,67.5),(50.5,55.5),(11.5,16.5)) if panto_ else ((145,149.5),): v.venster(a,b,24,37,KZ)      # smalle ramen van toilet, bagageruimte en dienstruimte
    if kop and not abk: v.vlak(69,76,38.2,40.2,WIT if groen else GR1,d=1)      # bestemmingsbord boven het toiletraam
    if abk or not kop and panto_:      # bagagedeur in de kastkleur
        a,b=(179,191) if abk else (26,41); c=(a+b)//2; v.vlak(a,b,11.8,39.2,DG2 if groen else (152,112,20),d=1); v.vlak(a+1,b-1,12.6,38.4,K,d=1); v.vlak(c,c+1,12.6,38.4,DG2 if groen else (152,112,20),d=1); [v.venster(e,e+3,24,36.6,D3) for e in (c-4,c+2)]; (v.vlak(a+1,b-1,17,22.4,CR,d=1) if groen else None)
    for a,b in dr:      # dubbele vouwdeur met hoge smalle ruiten
        v.vlak(a,b,9.4,39.4,DG2 if groen else (52,60,72)); v.vlak(a+1,b-1,10,38.6,K if groen else GR); v.vlak((a+b)//2,(a+b)//2+1,10,38.6,DG2 if groen else D3,d=1)
        for s in (a+1,b-4): v.venster(s,s+3,22,37,D3)
        if laad: open_deur(v,a-1,b+1,10,38.6)
        v.vlak(a-1,b+1,7.6,8.8,GR3,d=1)
    plak(m,'BR_4110_middle1',10,46,0,9,c1-18); plak(m,'BR_4110_middle1',10,46,0,9,c2-18,spiegel=True); m.c[m.o&(Z<9.4)&(m.c.min(-1)>120)]=D1
    for i,(a,b,h) in enumerate(((68,84,4),(88,106,3.6),(110,122,5),(126,146,4),(150,164,4.6))):      # kasten en luchtketels onder de vloer
        q=(X>a)&(X<b)&(Y<17)&(Z>h)&(Z<9); m.o[q]=1; m.c[q]=D3 if i%2 else (64,48,32); m.c[q&(Y>16)&((X<a+1)|(X>b-1))]=D4
    ventil(m,(70,112,154) if kop else (72,114,144),(100,100,100))
    for a,b in dr: k_=(v.X>a-2)&(v.X<b)&(v.Z>43)&(v.Z<46); v.zij(k_&(v.Z.astype(int)%2==0),(148,148,148),d=1,maxy=21)      # roosters in de dakrand
    if not groen: v.nslogo2(20,180 if not abk else 163,13) if kop else v.nslogo2(45 if panto_ else 20,197,13); (v.nslogo2(180 if not abk else 163,20,13) if kop else None)
    if kop:
        v.vlak(197,204,11.4,38.6,DG2 if groen else (152,112,20),d=1); v.vlak(198,203,12,38,K,d=1); v.venster(198,203,24,36.4,D3); (v.vlak(198,203,17,22.4,CR,d=1) if groen else None)
        for a in (196,204): v.vlak(a,a+1,14,30,GR1 if groen else (116,88,28),d=1)
        VX=L-60; F=fr(X,Y,Z); ruit=m.o&(X>F-3.4)&(X>L-52)&(Z>34.6)&(Z<42.6)
        # voorruit in drie delen en een driehoekig zijruitje, met kastkleurige stijlen
        def vak(a,b,z0,z1): return ruit&(Y>a)&(Y<b)&(Z>z0)&(Z<z1)
        for a,b,z0,z1 in ((-1,6.3,35.2,41.7),(7.4,14.8,35.2,41.3)):
            m.c[vak(a,b,z0,z1)]=D3; m.c[vak(a+(0 if a<0 else .8),b-.8,z0+.9,z1-.9)]=(48,52,84)
        w=lambda o:(v.X>205+o+glad((v.Z-35)/5.6)**2*2)&(v.X<212.6-o-(v.Z-34)*.7)&(v.Z>33.8+o)&(v.Z<40.6-o); v.zij(w(0),D3,maxy=20); v.zij(w(1),(48,52,84),maxy=20)
        m.c[m.o&(X>L-34)&(Z>41.6)&(Z<44.2)&(X>F-4)]=K; m.c[m.o&(X>L-70)&(Z>44.2)]=(80,80,80)
        if groen: v.voor((v.ZF>43)&(v.ZF<44.2),CR,vanaf=L-60,d=2)
        # donkergrijze kap onder de neus, loopt naar achteren op
        q=(Y<18.6)&(X>L-27)&(X<F)&(Z>4+glad((L-13-X)/14)*6)&(Z<11); m.o[q]=1; m.c[q]=(52,60,72)
        # lampenbalk met rooster, middenlamp, kap en koppeling
        bl=(v.ZF>16.6)&(v.ZF<22.6)&(v.YF<18.6); v.voor(bl,CR if groen else GR,vanaf=VX,d=4); v.voor((v.ZF>17.6)&(v.ZF<21.6)&(v.YF<8.6)&((v.ZF.astype(int)%2)==0),(148,148,148) if not groen else (184,152,92),vanaf=VX,d=2)
        for y,kl in ((11.4,LAMP),(15.2,(196,0,0))): d=(v.YF-y)**2+(v.ZF-19.6)**2; v.voor(d<4.6,D4,vanaf=VX,d=3); v.voor(d<2.4,kl,vanaf=VX,d=3)
        d=(v.YF*.8)**2+((v.ZF-29.4)*1.5)**2; v.voor(d<4.6,D4,vanaf=VX,d=2); v.voor(d<1.3,LAMP,vanaf=VX,d=2)
        v.voor((v.ZF<12.4),(52,60,72),vanaf=VX,d=5); v.voor((v.ZF>8)&(v.ZF<15.6)&(v.YF<7.4),D4,vanaf=VX,d=4); q=(X>L-9)&(X<L-3)&(Y<3.2)&(Z>9)&(Z<14.4); m.o[q]=1; m.c[q]=ROOD
    if abk: eenarm(m,11,47,True,rug=True); eenarm(m,34,47,False)      # voeten naast elkaar, knieen naar buiten
    elif panto_: eenarm(m,6,47,True,rug=True); eenarm(m,194,47,False)
    eind_wand(m,v,kop); return m.prep()
def am35(deel,laad=False,panto_=False):
    """NMBS AM 35 (1935): blauw met creme. Deuren en ramen teruggerekend uit de twee fabrieksfoto's van de NMBS op Commons (motorrijtuig-bagagerijtuig en gemengd tussenrijtuig), kleuren naar het stel in Train World.
    Beide eindrijtuigen zijn motorrijtuigen met twee stroomafnemers."""
    kop=deel!='mid'; L=230; BL=(0,52,160); DBL=(0,24,108); RND=(184,152,92); fr=(lambda X,Y,Z:L-4-(Y/20)**2.4*9-glad((Z-26)/22)**2*4) if kop else (lambda X,Y,Z:np.full_like(X,L)); c1,c2=(42,186) if kop else (40,190)
    m,v,X,Y,Z=basis(L,lambda Z:20-glad((Z-38)/10)**2*8,lambda Y:47.5-(Y/20)**2.6*5,fr,BL,(100,100,100),42,bog=((c1-22,c1+22),(c2-22,c2+22)))
    v.vlak(0,L,24,41.4,CR); v.band(0,L,8,10.4,D3); v.vlak(0,L,23,24,D1,d=1); v.vlak(0,L,41,42.4,(64,64,64),d=1)
    def ramen(l): [v.venster(a,b,25.4,37,RND,balk=5) for a,b in l]
    def deur(a,b,w=3,open_=True):
        a,b=round(a),round(b); v.vlak(a,b,9,39.6,DBL,d=1); v.vlak(a+1,b-1,9.6,38.8,BL,d=1); c=(a+b)//2; v.vlak(c,c+1,9.6,38.8,DBL,d=1); [v.venster(q,q+w,24,37,D3) for q in (c-w,c+1)]
        if laad and open_: open_deur(v,a,b,9.6,38.6)
        v.vlak(a-1,b+1,7.4,8.8,GR3,d=1)
    if kop:
        ramen(((12.4,23.6),(28.2,39.4),(44.1,55.3),(60,71.2),(75.8,87),(91.3,99.3),(135.5,146.8),(151,162.6),(166.5,172.7))); v.venster(123,131.4,25.4,37,RND,kl=(184,184,184)); deur(106,117); deur(181,194,4,False)
        v.vlak(204,212,9.6,39.6,DBL,d=1); v.vlak(205,211,10.4,38.8,BL,d=1); v.venster(205.6,210.4,24.4,37.4,D3); v.venster(215,221,25.4,37.6,D3)
    else:
        ramen(((17,28.2),(36.1,47.3),(55.1,66.3),(73.8,85),(92,102),(138.6,150),(154.3,165.6),(170,181.6),(185.7,197.2),(201.4,213))); v.venster(126,134.4,25.4,37,RND,kl=(184,184,184)); deur(109,120); deur(4,13,2,False); deur(217,226,2,False)
    for i,(a,b,h) in enumerate(((66,84,4),(88,104,3.4),(108,126,4.6),(130,150,3.8))):      # apparatuur onder de vloer
        q=(X>a)&(X<b)&(Y<17)&(Z>h)&(Z<9); m.o[q]=1; m.c[q]=D3 if i%2 else D2; m.c[q&(Y>16)&((X<a+1)|(X>b-1))]=D4
    stellen(m,((c1-23,False),(c2-22,True))); ventil(m,range(70,160,22) if kop else range(20,214,24),(64,64,64))
    if kop:
        VX=L-26; v.voor((v.ZF>24)&(v.ZF<41),CR,vanaf=VX); v.voor((v.ZF>23)&(v.ZF<24),D1,vanaf=VX,d=1)
        for a,b in ((-1,4.6),(6.2,11.2),(12.6,17)): v.voor((v.ZF>26)&(v.ZF<38)&(v.YF>a)&(v.YF<b),D3,vanaf=VX); v.voor((v.ZF>27)&(v.ZF<37)&(v.YF>a+(0 if a<0 else .9))&(v.YF<b-.9),(48,52,84),vanaf=VX)
        for r_,kl in ((6.6,D3),(3.2,LAMP)): v.voor((v.YF-11)**2+(v.ZF-17.4)**2<r_,kl,vanaf=VX,d=3)
        buffers(m); v.voor((v.ZF<11),D3,vanaf=VX)
        panto(m,176,kl=(64,64,64)); panto(m,34,h=5,kl=(64,64,64))
    # klassecijfers in creme, kabel op isolatoren, luchthappers, hoorn en lamp op het dak (archieffoto's van stel 8 en 11 op mmfl58.be)
    for x,t in ((214,'3'),(174,'3'),(145,'3'),(64,'3'),(18,'3')) if kop else ((32,'2'),(96,'2'),(146,'2'),(202,'2')): v.tekst(t,x,15,CR)
    T_=lambda x:int(np.argwhere(m.o[x,m.W//2-12]).max()); W2=m.W//2
    for x in range(64 if kop else 14,172 if kop else 218):
        t=T_(x); m.o[x,W2-12,t+2]=1; m.c[x,W2-12,t+2]=(116,116,116)
        if x%14==0: m.o[x,W2-12,t+1]=1; m.c[x,W2-12,t+1]=(140,60,40)
    for x0,x1,w_ in ((74,92,6),(112,130,5),(140,152,6)) if kop else ((40,52,5),(104,122,6),(176,188,5)): q=(X>x0)&(X<x1)&(Y<w_)&(Z>44)&(Z<49.2); m.o[q]=1; m.c[q]=(80,80,80); m.c[q&(Z>48)&((X.astype(int)%2)==0)]=D3
    if kop: q=((X-206)**2+Y**2<7)&(Z>44)&(Z<50.4); m.o[q]=1; m.c[q]=D2; q=(np.abs(X-212)<.8)&(Y<2.4)&(Z>44)&(Z<50.6); m.o[q]=1; m.c[q]=D3
    eind_wand(m,v,kop); return m.prep()

def sgm(deel,laad=False,panto_=False,mod=False):
    """Stadsgewestelijk Materieel ('Sprinter', Plan Y, 1975): geel met donkergrijze deuren en drie blauwe banen; mod = gemoderniseerd (SGMm, 2003): wit met blauwe raamband, gele band en gele deuren.
    Kop gemeten van een zuivere zijfoto van 2961, ramen en deuren daarvan en teruggerekend uit Het Utrechts Archief 151833 en een foto van 2994 op de brug bij Driel; de neus op ware vorm (hoogteschaal), de rest gelijkmatig ingekort.
    kop met panto_: ABk/Bk1 met de twee eenarmige stroomafnemers; kop: Bk; mid: AB van de driewagenstellen (2 deuren per kant, na de modernisering 3)"""
    kop=deel!='mid'; L=230; GR=(68,76,92); DK=(80,80,80); BB=(72,128,232); BL=(20,56,150); K=(232,232,232) if mod else GEEL
    prof=lambda Z:np.interp(Z,[4,5.4,6.3,7.9,10.1,13,15.9,17.7,21.9,23.8,27.9,32.3,33.8,38,41.5,42.5,44,44.7,45.5,46.3,47.1,47.6],[9.4,7.7,6.1,5,3.8,2.5,.9,0,0,.6,2,3.4,4.6,5.8,6.9,7.4,8.2,9,11.5,14.4,17.8,21.5])
    fr=lambda X,Y,Z:L-1.5-prof(Z)-(Y/20.2)**3.2*(6+3*glad((Z-26)/10)) if kop else np.full_like(X,L)
    c1,c2=(33,189) if kop else (36,194)
    m,v,X,Y,Z=basis(L,lambda Z:20.2-glad((Z-38)/10)**2*7,lambda Y:47.5-(Y/20.2)**2.8*4.5,fr,K,DK,42.5,bog=((c1-22,c1+22),(c2-22,c2+22)))
    v.band(0,L,8,13,BL if mod else GR)
    dr=((14,27),(95,108),(186,198)) if kop else ((18,30),(95,107),(162,174)) if mod else ((18,30),(162,174))
    w4=((32.5,44),(48,59.5),(63,74.5),(78.4,89.9)); w5=((113,124.4),(127.4,138.8),(142,153.4),(156.2,167.6),(170.6,182)); t4=((40.4,50.4),(53.5,63.5),(66.6,76.6),(79.7,89.7)); e3=((111,123.6),(127.8,140.4),(144.6,157.2)); e2=((178,191.6),(196.6,210.2))
    if mod:
        v.band(0,L,13,18,(252,188,0)); v.band(0,L,41.4,42.5,BL,d=1)
        for w in (w4,w5) if kop else (t4,e3,e2): v.vlak(w[0][0]-1.6,w[-1][1]+1.6,25,38.4,BL)
        if not kop: [v.vlak(w[0][0]-1.6,w[-1][1]+1.6,z,z+1,BL,d=1) for w in (e3,e2) for z in (22.2,39.6)]      # eerste klas
    else:
        R_=np.zeros((L,m.H),bool); L_=R_.copy(); z=(v.Z>13)&(v.Z<42.5)      # drie schuine banen, vanaf elke kant gezien als '/'
        for c in (147.7,161.9,176.3) if kop and panto_ else (53.7,68.7,84.1) if kop else (45,58.5,72): R_|=np.abs(v.X-c-(v.Z-31)*.3)<5.4; L_|=np.abs(v.X-c+(v.Z-31)*.3)<5.4
        v.zij((R_&z,L_&z),BB,maxy=21)
        for a,b in ((31,91),) if kop and panto_ else ((93,211),) if not kop else (): v.vlak(a,b,40,41,BL,d=1)      # blauwe lijn boven de eerste klas
    RD=D3 if mod else D4
    for a,b in (w4+w5) if kop else t4+e3+e2+(() if mod else ((94.6,107),)): v.venster(a,b,26 if mod else 25,37.3,RD,balk=4)
    if not kop: v.venster(7,11,25.4,36.4,RD); v.venster(216,220,25.4,36.4,RD,kl=GR1)
    DEUR,NAAD=((252,188,0),(80,72,48)) if mod else (GR,(44,48,60))
    for a,b in dr:      # dubbele zwenkdeur met hoge smalle ruiten
        c=(a+b)//2; v.vlak(a,b,12,40,NAAD); v.vlak(a+1,b-1,12.6,39,DEUR); v.vlak(c,c+1,12.6,39,NAAD,d=1)
        for e in (a+2,b-5): v.venster(e,e+3,24.4,36.8,D3)
        if laad: open_deur(v,a,b,12.6,39)
        v.vlak(a,b,8,9.2,GR3,d=1)
    plak(m,'BR_4110_middle1',10,46,0,9,c1-18); plak(m,'BR_4110_middle1',10,46,0,9,c2-18,spiegel=True); m.c[m.o&(Z<9.4)&(m.c.min(-1)>120)]=D1
    for i,(a,b,h) in enumerate(((60,78,3.8),(81,92,5),(97,116,3.8),(119,138,4.4),(141,160,4))):      # apparatuurkasten onder de vloer
        q=(X>a)&(X<b)&(Y<17.4)&(Z>h)&(Z<9); m.o[q]=1; m.c[q]=((96,88,72),D3,(112,104,88),D2,(96,88,72))[i]; m.c[q&(Y>16.4)&((X<a+1)|(X>b-1))]=D4
    lg=dict(kl=(24,64,152),half=(132,148,188)) if mod else {}
    v.nslogo2(*((143,143) if mod else (34,34) if panto_ else (168,168)) if kop else (62,62) if mod else (184,184),18 if mod else 16,**lg)
    # roosters in de dakrand, remweerstanden in een lage kooi, stroomafnemers
    for a,b in ((170.6,181.6),(186.6,198.4),(20,30),(92,102)) if kop else ((30,40),(110,120),(190,200)): k_=(v.X>a)&(v.X<b)&(v.Z>42.8)&(v.Z<46); v.zij(k_,D2,d=1,maxy=21); v.zij(k_&((v.X.astype(int)%2)==0),D4,d=1,maxy=21)
    if kop:
        q=(X>93)&(X<167)&(Y<11)&(Z>45)&(Z<49.6); m.o[q]=1; m.c[q]=(100,104,112); q=(X>95)&(X<163)&(Y<10)&(Z>49.5)&(Z<53)&((Y>8.8)|(Z>51.8)&((X.astype(int)%5)<1))&((Z>51.8)|((X.astype(int)%10)<1)); m.o[q]=1; m.c[q]=D2
        if mod: q=(X>180)&(X<194.6-np.clip(Z-48,0,9)*.9)&(Y<11.5)&(Z>45)&(Z<53); m.o[q]=1; m.c[q]=D2; m.c[q&(Y>10.4)&(X<188)&((X.astype(int)%2)==0)]=D4      # koeling van de cabine
        if panto_: eenarm(m,35,47,True); eenarm(m,64,47,False)
        kop_sgm(m,v,X,Y,Z,L,K,DK,GR,BL,mod,fr)
    else: ventil(m,(48,84,128,166,206),(100,100,100))
    eind_wand(m,v,kop); return m.prep()
def kop_sgm(m,v,X,Y,Z,L,K,DK,GR,BL,mod,fr):
    """cabinedeur, ruiten, lampen en beschildering van de kop van de SGM"""
    VX=L-34; F=fr(X,Y,Z); voor=m.o&(X>F-3.6)&(X>L-44); G_=(48,52,84)
    if mod:      # blauw om de ruiten, aan de zijkant schuin oplopend naar de daklijn
        lijn=np.interp(v.X,[201.8,204.9,207.5,214.5,219.2,221.5,226.5,230],[41.5,40.6,39,33.9,30.4,28.8,27.8,27.8]); v.zij((v.X>201.8)&(v.Z>lijn)&(v.Z<43.4),BL,maxy=21); v.voor((v.ZF>27.8)&(v.ZF<45),BL,vanaf=VX,d=4)
        v.voor((v.ZF>13)&(v.ZF<18),(252,188,0),vanaf=VX,d=4); q=(Y<19)&(X>L-18)&(X<F)&(Z>4.6)&(Z<13); m.c[m.o&q]=BL
    v.voor(v.ZF<13,BL if mod else GR,vanaf=L-17,d=4)
    # kap onder de neus
    q=(Y<18.6)&(X>L-27)&(X<F)&(Z>4.8+glad((L-15-X)/10)*6)&(Z<13)&~m.o; m.o[q]=1; m.c[q]=BL if mod else GR
    r_=(152,112,20) if not mod else GR2; v.vlak(204,210,13,40,r_,d=1); v.vlak(205,209,13.8,39.2,K,d=1); v.venster(205,209,28.6,36.8,D3); [v.vlak(a,a+1,14,31,r_,d=1) for a in (202,211)]
    if mod: v.vlak(205,209,13.8,18,(252,188,0),d=1)
    # drie grote ruiten in een zwarte rand: de buitenste lopen om de hoek
    zk=m.o&(X>L-20)&(Z>33)&(Z<42.8)&(X>213.4+np.clip(36-Z,0,3)*.9+np.clip(Z-39.4,0,4)*1.1)&((X>F-3.6)|(Y>14)); m.c[zk&(Y>8.4)]=D4; m.c[zk&(Y>9.4)&(Z>34)&(Z<41.8)&(X>214.6+np.clip(36-Z,0,3)*.9+np.clip(Z-39.4,0,4)*1.1)]=G_
    m.c[voor&(Y<8)&(Z>33)&(Z<42.8)]=D4; m.c[voor&(Y<7)&(Z>34)&(Z<41.8)]=G_; m.c[voor&(Y<5)&(Y>1)&(Z>38)&(Z<41)]=(64,64,100)
    if not mod: m.c[m.o&(X>L-24)&(X>F-5)&(Z>42.7)&(Z<45.4)]=K      # gele rand boven de ruiten
    m.c[m.o&(X>L-60)&(Z>(44.6 if mod else 45.4))]=DK
    d=v.YF**2+(v.ZF-30.4)**2; v.voor(d<5,D4 if not mod else GR2,vanaf=VX,d=2); v.voor(d<2,LAMP,vanaf=VX,d=2)
    # lampen twee aan twee, rooster ertussen, koppeling
    for y,kl in ((8.9,LAMP),(12.5,(196,0,0))): d=(v.YF-y)**2+(v.ZF-19.8)**2; v.voor(d<5.4,BL if mod else D4,vanaf=VX,d=3); v.voor(d<2.2,kl,vanaf=VX,d=3)
    v.voor((v.YF<5)&(v.ZF>17.6)&(v.ZF<22),GR1 if mod else D4,vanaf=VX,d=2); v.voor((v.YF<4.4)&(v.ZF>18)&(v.ZF<21.8)&((v.ZF.astype(int)%2)==0),GR2 if mod else D2,vanaf=VX,d=2)
    v.voor((v.YF<7)&(v.ZF>6)&(v.ZF<14),D4,vanaf=VX,d=4); q=(X>L-9)&(X<L-2)&(Y<3.2)&(Z>9)&(Z<14.6); m.o[q]=1; m.c[q]=D2; m.c[q&(Z>12.6)]=ROOD
