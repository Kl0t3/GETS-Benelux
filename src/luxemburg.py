"""Luxemburgse treinstellen: de railbus Z 151 van Uerdingen (1951) en de Coradia Stream HC, reeksen 2400 en 2450 (2024 en 2026). Maten in decimeters, zie de klasse Bak in belgie.py."""
from belgie import *
from oudloc import BORD,wielen
def z150(deel='kop',laad=False):
    """Railbus Z 151-160: twee assen op 4,50 m, deuren achter beide cabines. Lengte, asafstand en breedte van rail.lu; ramen en deuren teruggerekend uit een foto van Z 151 (gelijke raamsteek), voorkant naar foto's van rail.lu"""
    GR=(200,200,200); DK=(184,184,184); LG=(168,168,168)
    b=Bak(98,True,BORD,DK,25.6,31,(),top=37.4,f0=0,N=18,prof=[(4,1.6),(8,.6),(13,0),(17.6,.3),(21,1.4),(25,2.8),(26,2.6),(27.6,4),(29,7),(30.2,11.5),(31,18)],hoek=lambda Y,h:(Y/20.2)**3*7,knik=25,smal=7,bol=5,hb=4.6,L=98)
    m,v,X,Y,Z=b.m,b.v,b.X,b.Y,b.Z; L=b.L; F,H=v.YF,v.ZF/b.sz; h_=v.Z/b.sz
    b.band(17.4,25.8,GR); b.voor((H>17.4)&(H<25.8),GR); b.band(17.4,18.4,LG,d=1); b.voor((H>17.4)&(H<18.4),LG); m.c[m.o&(Z>25.6*b.sz)]=DK; b.band(25.4,26.2,(132,132,132),d=1)
    b.ramen([(23.9,33),(36.9,48.3),(49.4,60.7),(61.8,73.1)],18.6,25.2,GR3,balk=3)
    for a,e,pa in ((12.6,20.4,0),(77.6,85.4,1)):      # vouwdeuren met twee smalle ruiten
        p,q=[round(t) for t in b.iv(a,e)]; v.vlak(p,q,5*b.sz,25.4*b.sz,GR3,d=1)
        v.vlak(p+1,q-1,5.6*b.sz,17.4*b.sz,BORD); v.vlak(p+1,q-1,17.4*b.sz,24.8*b.sz,GR); w=(q-p-2)/2
        for i in (0,1): c=p+1+w*(i+.5); v.vlak(round(c-1.4),round(c+1.4),18.4*b.sz,24.2*b.sz,GL)
        v.vlak(round(p+1+w),round(p+1+w)+1,5.6*b.sz,24.8*b.sz,GR3,d=1); (open_deur(v,p,q,5.4*b.sz,24.6*b.sz) if laad else None); v.vlak(p,q,4*b.sz,5*b.sz,D2,d=1)
    # gebogen hoekruit en twee voorruiten, zilveren Y op de neus
    v.zij((v.X>b.x(11.4))&(v.X<b.x(6))&(h_>18.6)&(h_<25),GR3,maxy=21); v.zij((v.X>b.x(10.6))&(v.X<b.x(6.4))&(h_>19.2)&(h_<24.4),(64,64,100),maxy=21)
    b.voor((F>.9)&(F<12.4)&(H>18.6)&(H<25),GR3); b.voor((F>1.7)&(F<11.6)&(H>19.2)&(H<24.4),GL); b.voor((F>13.2)&(F<20)&(H>18.6)&(H<25),GR3); b.voor((F>14)&(F<19.4)&(H>19.2)&(H<24.4),(64,64,100)); b.voor((F>4)&(F<8)&(H>21)&(H<24),(80,80,116),d=1)
    b.voor((F<1.1+np.clip(H-15,0,3)*1.5)&(H>8)&(H<18),GR2); b.voor((F<4.4)&(H>5.4)&(H<9),GR1); b.voor((F<3.4)&(H>6.1)&(H<8.3),D4)
    for y,h,kl in ((12,13,LAMP),): lamp(b,y,h,GR1,6.4,2.6,GR1); lamp(b,y,h,kl,3,1.8,kl)
    t=(np.abs(Y-12)<3)&(np.abs(Z-9.8*b.sz)<1.5)&(X>L-6)&(X<b.fr(X,Y,Z)+2.4); m.o[t]=1; m.c[t]=(232,232,232)      # witte rubberblokken
    b.voor((F<1.2)&(H>25.2)&(H<27),LAMP,d=2)
    t=(np.abs(X-(L-5-(Y/20.2)**3*5))<1)&(Y<15)&(np.abs(Z-3.6)<.8); m.o[t]=1; m.c[t]=D2      # baanruimer
    xs=(round(b.x(71.5)),round(b.x(26.5))); wielen(m,xs,r=5,frame=D3,zf=(4.4,7.4)); b.onder([(30,42,3.6,D3),(46,62,3.2,D2),(13,20,4,D3),(78,85,4,D3)])
    b.getal(23.2,11.8,'2',(252,188,0)); b.getal(74.8,11.8,'2',(252,188,0)); b.getal(33.6,12.4,'CFL',(252,188,0)); b.getal(33.6,7.4,'151',(252,188,0)); b.lamel(46,52,12,16,(64,0,4),(112,16,32))
    b.paddestoel(44,GR2,1.6,3.4,0); b.paddestoel(30,GR2,2,1.6,4); b.paddestoel(66,GR2,2,1.6,-4); b.dakvlak(10,88,12.4,13.2,(148,148,148))
    return b.dubbel(19)

def c24(deel,laad=False):
    """Coradia Stream HC van de CFL. k1: dubbeldekskopbak met eerste klas (gele rand); k2: kopbak tweede klas; pan: enkeldeks motorbak met stroomafnemer; dd: dubbeldeksmiddenbak van de 2450.
    Opgemeten van foto's opzij van 2410: perspectief teruggerekend met de gelijke raamsteek, schaal uit de asafstand van 2,40 m op de bak; middenbakken naar foto's van 2410, 2411 en 2454. Kleuren via palet_kiss.json"""
    kop=deel in('k1','k2'); dd=deel!='pan'; W=283 if kop else 266 if deel=='dd' else 254
    WT=(216,216,216); RD=(196,0,0); DR=(128,0,0); DZ=(92,0,0); ZW=(32,32,36); ZL=(184,184,184); BL=(88,96,112); WD=(224,224,224)
    prof=[(3,7),(5,4.6),(8,1.8),(12,.6),(19,0),(22,1.6),(24,3.4),(26,7.4),(32,13.6),(38,20),(41,25),(43,31),(44,40),(45.4,46)]
    b=Bak(W,kop,WT,WD,37,45.6,(57.3,246) if kop else (37,229) if deel=='dd' else (37,217),top=57,f0=0,N=41,prof=prof,hoek=lambda Y,h:(Y/20.2)**2.8*8,knik=31,smal=9,bol=4,hb=8.4,L=246,vloer=(79,222,2.4) if kop else (62,204,2.4) if deel=='dd' else (62,192,2.4))
    m,v,X,Y,Z=b.m,b.v,b.X,b.Y,b.Z; L=b.L; F,H=v.YF,v.ZF/b.sz; h_=v.Z/b.sz; sp=lambda p:W-p
    if not dd: b.verlaag(-3,W+3,36.8,(68,72,76))
    b.band(2,10.4,RD); b.band(2,3.4,DZ,d=1)
    # dubbeldeks deel: wit schuin dak met een grijze rug; daarbuiten een laag dak met apparatuur
    if dd:
        da,de=(78,232) if kop else (34,232); b.dakvlak(da,de,9,20,WD); b.dakvlak(da,de,-1,9.4,BL); b.dakvlak(da,de,-1,.6,(68,76,92)); b.dakvlak(da,de,8.4,9.6,(132,132,132))
        for q in range(int(da)+14,int(de)-8,22): b.dakvlak(q,q+1.2,-1,9.4,(68,76,92))
        b.verlaag(de,W+4,36.8,(68,72,76),schuin=(.55,0))
        if kop: b.verlaag(41.5,da,36.8,(68,72,76),schuin=(0,.3))
        else: b.verlaag(-4,da,36.8,(68,72,76),schuin=(0,.55))
    b.band(33,36.8,RD,d=3)
    def band_(a,e,h1,h2,r,rand=ZW): k=lambda o:(v.X>min(b.x(a),b.x(e))+o)&(v.X<max(b.x(a),b.x(e))-o)&(h_>h1+o*.8)&(h_<h2-o*.8); hk=(np.minimum(v.X-min(b.x(a),b.x(e)),max(b.x(a),b.x(e))-v.X)+np.minimum(v.Z-h1*b.sz,h2*b.sz-v.Z))>1.6; v.zij(k(0)&hk,rand,d=3,maxy=21); (v.zij(k(1),ZW,d=3,maxy=21) if rand!=ZW else None); b.ramen(r,h1+1.4,h2-1.4,(48,48,52),balk=0)
    def deur(a,e):
        b.band(3.4,29.6,(232,232,232),a-1.6,e+1.6); b.deur(a,e,4.6,28.4,RD,DZ,2,(10.6,25),DZ,laad); p,q=b.iv(a,e); [v.vlak(round(x),round(x)+2,11*b.sz,25*b.sz,ZW) for x in (p+(q-p)*.24,p+(q-p)*.66)] if not laad else None; b.beeld(('#','#'),(a+e)/2,30.4,ZW)
    def eindraam(a,e): band_(a,e,16.6,29.4,[(a+1.8,(a+e)/2-1),((a+e)/2+1,e-1.8)])
    def bord(p,c='2'): b.band(18.6,27.4,GR1,p-1.8,p+1.8,d=1); b.beeld(('##.','..#','.#.','###') if c=='2' else ('.#','##','.#','.#'),p,23.6,ZW); b.beeld(('##','##'),p,20,(40,96,184))
    dr={'k':((88.3,103.8),(217.5,232.3)),'d':((50.7,65.5),(200.5,215.3)),'p':((50.7,65.5),(188.5,203.3))}['k' if kop else 'd' if dd else 'p']
    for a,e in dr: deur(a,e)
    if dd:
        c0=113.2 if kop else 86; C=[c0+10.7+24.5*i for i in range(4)]; r=[(c-9.4,c+9.4) for c in C]
        band_(c0,c0+94.2,28.4,40.6,r,GB if deel=='k1' else ZW); band_(c0,c0+94.2,7.6,21.6,r)
        for c in C: b.ramen([(c-9.4,c+9.4)],9,20.2,(48,48,52),balk=4 if c==C[0] else 0)
    else: band_(74,180,10.6,24,[(76+26*i,100+26*i) for i in range(4)]); b.band(8,28,(92,156,52),181,186.4); b.band(24.4,28,(92,156,52),172,186.4); b.ramen([(160,166)],25.4,30,D3)
    if kop: eindraam(242.6,278); bord(235.6); bord(84.8,'1' if deel=='k1' else '2')
    else: eindraam(5,41); eindraam(W-41,W-5); bord(47.6); bord(W-47.6)
    b.getal(W-24,11.4,'CFL',RD) if deel=='pan' else None
    b.opschrift(130,176,5.2,LGR)
    def machine(a,e,w,z,kl,rib=2): b.kist(a,e,w,z,kl,rib,z1=42)
    if kop:
        machine(43,76,13,54.6,ZL,0); b.dakvlak(44,75,-1,6,(148,148,148)); [b.dakvlak(q,q+1,-1,13,GR3) for q in (52,62)]; b.lamel(56,65,38,42.6,GR2,D2); b.kist(66,72,8,55.4,D2,2,z1=50)
        machine(238,254,12,54,(132,132,132),0); machine(256,270,13,52.4,(68,72,76),3); machine(272,281,9,50.6,D2,2)
    elif deel=='dd':
        for a,e,w,z,kl in ((4,12,9,50.6,D2),(14,28,13,52.4,(68,72,76)),(238,252,13,52.4,(68,72,76)),(254,262,9,50.6,D2)): machine(a,e,w,z,kl,3)
    else:
        for a,e,w,z,kl,rb in ((56,68,12,52,(132,132,132),3),(70,92,13,54.6,(68,72,76),2),(94,104,8,51.4,(100,104,112),0),(106,128,13,54.6,(68,72,76),2),(130,150,13,53.4,(88,92,96),4),(152,172,13,54.6,(68,72,76),2),(174,190,10,51.4,(116,116,116),3),(194,210,12,52.4,(68,72,76),3),(214,234,9,50.6,(132,132,132),0),(238,250,11,52,(68,72,76),3)): machine(a,e,w,z,kl,rb)
        for q in (80,117,162): b.paddestoel(q,D4,4.4,1.2)
        eenarm(m,round(b.x(45)),46.4,True,rug=True); b.buis(52,230,15,GR2)
    if kop:
        P=lambda h:np.interp(h,[q[0] for q in prof],[q[1] for q in prof]); vp=b.vp
        # rood front tot de naad achter de cabine; zwart vlak om de voorruit dat doorloopt langs de zijkant
        rond=lambda d: vp<d
        v.zij(rond(41.7)&(h_>2)&(h_<45),RD,maxy=21); m.c[m.o&(X>b.x(41))&(Z>34*b.sz)]=RD
        v.zij((vp>41.7)&(vp<60-np.clip(h_-12,0,9)*.9)&(h_>2)&(h_<22),RD,maxy=21); v.zij((vp>41.7)&(vp<76)&(h_>29.6)&(h_<37)&(h_>29.6+np.clip(vp-58,0,30)*.5),RD,maxy=21)
        v.zij((vp>50.6)&(vp<66)&(h_>17)&(h_<29.8)&(h_>17+np.clip(54-vp,0,9)*.4),ZW,maxy=21)
        for p0,p1,kl in ((66,70,(64,64,64)),(70,74,(100,100,100)),(74,78,(148,148,148)),(78,82,(184,184,184))): v.zij((vp>p0)&(vp<=p1)&(h_>17)&(h_<29.8),kl,maxy=21)
        v.zij((vp>69)&(vp<79)&(h_>23.4)&(h_<25.8),D4,maxy=21); v.zij((vp>54)&(vp<62)&(h_>19)&(h_<28.4),GL,maxy=21)
        v.zij((vp>42.2)&(vp<50.4)&(h_>9)&(h_<31),DZ,maxy=21); v.zij((vp>43.4)&(vp<49.4)&(h_>10)&(h_<30),RD,maxy=21); v.zij((vp>44.4)&(vp<48.6)&(h_>23.4)&(h_<28.6),ZW,maxy=21); v.vlak(b.x(43.2),b.x(43.2)+1,10*b.sz,29*b.sz,GR1,d=1); v.vlak(b.x(50),b.x(50)+1,10*b.sz,29*b.sz,GR1,d=1)
        gr=lambda h:np.interp(h,[17,20,24,30,36.4],[41.6,37,31,37,41.6])      # schuine voorrand van het zwarte zijvlak
        v.zij((h_>20.6+np.clip(30-vp,0,30)*.05)&(h_<35.4-np.clip(vp-28,0,20)*.2)&(vp<41.4)&(h_>np.interp(vp,[0,8,20,30,41.4],[24.4,25,25.6,24.4,20.4])),ZW,maxy=21)
        VL=46
        b.voor((H>2)&(H<46),RD,d=4,vanaf=VL); r=lambda o:(H>22.6+np.clip(F-3,0,20)*.24+o)&(H<38.4-o*.7-np.clip(F-9,0,20)*.3); b.voor(r(0),ZW,d=4,vanaf=VL)
        b.voor((H>25.4)&(H<37.6)&(F<13.6-np.clip(H-30,0,9)*.25),(44,48,64),d=3,vanaf=VL); b.voor((H>27)&(H<33.4)&(F<11.4),GL,d=3,vanaf=VL); b.voor((H>28)&(H<32)&(F>3)&(F<9),(80,80,116),d=1,vanaf=VL); b.voor((H>35)&(H<36.8)&(F<9),(252,136,0),d=2,vanaf=VL); b.voor((np.abs(H-26-F*.75)<.6)&(F<8),D4,d=1,vanaf=VL)
        b.voor((H>39.6)&(H<42.6)&(F<(42.8-H)*1.5),ZW,d=3,vanaf=VL); b.voor((H>40)&(H<41.4)&(F<1.2),LAMP,d=2,vanaf=VL); b.voor((H>39.8)&(H<42)&(F>6)&(F<10)&((F.astype(int)%2)==0),DZ,d=1,vanaf=VL)
        k=(F>9.6)&(H>17.6+np.clip(13-F,0,9)*.1)&(H<23-np.clip(13-F,0,9)*.9); b.voor(k,ZW,d=3); v.zij((vp<P(h_)+17-(23-h_)*1.1)&(h_>18)&(h_<22.4),ZW,maxy=21); lamp(b,13.4,20,LAMP,6,3,GR2)
        b.voor((H>4.6)&(H<16.4-np.clip(F-7,0,9)*.5)&(F<10.4),D5,d=5); b.voor((H<4.6)&(F<18),D3,d=4); koppeling(b,10.6,GR2); b.voor((H>10)&(H<12)&(F>2.6)&(F<5),GR3,d=3)
        b.voorgetal(16.6,'2410',WIT); q=(vp>18)&(vp<25)&(h_>11)&(h_<15); v.zij(q,DZ,d=1,maxy=21); v.zij((vp>19)&(vp<24)&(h_>11.8)&(h_<14.2),RD,d=1,maxy=21)
    b.getal(72,11.4,'CFL',RD) if kop else None
    b.draaistellen()
    return b.klaar()
