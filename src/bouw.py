"""Maakt van elk model een .vox, rendert die met GoRender (instellingen en palet van BRETS) en schrijft de NML.
Gebruik: python bouw.py sprites <set...> | python bouw.py koop | python bouw.py nml   (omgevingsvariabele GORENDER = pad naar renderobject.exe)"""
import sys,os; sys.path.insert(0,'.')
import numpy as np,subprocess; from PIL import Image
HIER=os.path.abspath('.').replace('\\','/'); GOR=os.environ.get('GORENDER','renderobject.exe'); VOX='../Voxels'; os.makedirs(VOX,exist_ok=True)
G='../gfx'; os.makedirs(G,exist_ok=True); os.makedirs('../lang',exist_ok=True)
SETS=dict(virm_kop=('virm','kop',0),virm_mid=('virm','mid',0),virm_pan=('virm','kop',1),virm_pan6=('virm','mid',1),vir2_kop=('virm','kop',0,2),vir2_mid=('virm','mid',0,2),vir2_pan6=('virm','mid',1,2),icm_kop=('icm','kop',0),icm_mid=('icm','mid',0),icm_pan=('icm','kop',1),icm_mb=('icm','mb',0),icm_a=('icm','a',0),sng_kop=('sng','kop',0),sng_mid=('sng','mid',0),sng_pan=('sng','mid',1),sng_pan4=('sng','mid4',1),flirt_kop=('flirt','kop',0),flirt_mid=('flirt','mid',0),flirt_pan=('flirt','mid',1),slt_kop=('slt','kop',0),slt_mid=('slt','mid',0),slt_pan=('slt','mid',1),
 icng_kop=('icng','kop',0),icng_mid=('icng','mid',0),icng_pan=('icng','mid',1),icng_ein=('icng','ein',0),icng_twd=('icng','twd',0),icng_c2=('icng','twd',1),icn2_kop=('icng','kop',0,2),icn2_mid=('icng','mid',0,2),icn2_pan=('icng','mid',1,2),icn2_ein=('icng','ein',0,2),icn2_twd=('icng','twd',0,2),icn2_c2=('icng','twd',1,2),am08_kop=('am08','kop',None),am08_mid=('am08','mid',None),kiss_kop=('kiss','kop',None),kiss_mid=('kiss','mid',None),
 ns1600=('ns1600',),ns6400=('huifloc','ns6400'),hld77=('huifloc','hld77'),hle28=('traxx','nmbs'),cfl4000=('traxx','cfl'))
SETS.update(mat24_kop=('mat24','kop',0),mat24_pan=('mat24','kop',1),mat24_mid=('mat24','mid',0),mat34_kop=('mat34','kop',None),mat34_mid=('mat34','mid',None),mat36_kop=('mat36','kop',0),mat36_pan=('mat36','kop',1),mat36_mid=('mat36','mid',0),
 de2_kop=('de2','kop',None),mat54_kop=('mat54','kop',0),mat54_mid=('mat54','mid',0),mat54_pan=('mat54','kop',1),mat64_kop=('mat64','kop',0),mat64_pan=('mat64','kop',1),am35_kop=('am35','kop',0),am35_pan=('am35','kop',1),am35_mid=('am35','mid',0),
 ns1200=('ns1200',),ns2200=('ns2200',),hle22=('hle22',),hld55=('bnloc','nmbs'),cfl1800=('bnloc','cfl'),cfl3600=('cfl3600',),**{k:(k,) for k in ('ns3700','t3700','t64','tt64','t81','tt81','ns6300','cfl5500','tt5500','nm12','tt12')})
SETS.update(kiss_pan=('kiss','mid',1),icmm_kop=('icm','kop',0,1),icmm_mid=('icm','mid',0,1),icmm_pan=('icm','kop',1,1),icmm_mb=('icm','mb',0,1),icmm_a=('icm','a',0,1),mat64_mid=('mat64','mid',0),mat64_mpa=('mat64','mid',1),mat6g_kop=('mat64','kop',0,1),mat6g_pan=('mat64','kop',1,1),mat6g_mid=('mat64','mid',0,1),mat6g_mpa=('mat64','mid',1,1))
SETS.update(**{f'{p}_{d}':('sgm',q,x,y) for p,y in (('sgm',0),('sgmm',1)) for d,q,x in (('kop','kop',0),('pan','kop',1),('mid','mid',0))})
BE={f'am96_{d}':('am96',d,None) for d in ('bx','pan','ax')}|{f'am80{st}_{d}':('am80',f'{d}_{st}',None) for st in 'rmn' for d in ('pan','bx','b')}|{f'am86{st}_{d}':('am86',f'{d}_{st}',None) for st in 'rn' for d in ('pan','bx')}|{f'am62{st}_{d}':('am62',f'{d}_{st}',None) for st in 'grn' for d in ('pan','ad')}|{f'am75{st}_{d}':('am75',f'{d}_{st}',None) for st in 'orn' for d in ('ax','pan','b','bx')}|{f'mw41_{d}':('mw41',d,None) for d in ('ab','b')}
BE.pop('am80r_b'); BE|={f'am5{j}_{d}':('am54',f'{d}_{st}',None) for j,st in ((4,'g'),(6,'s')) for d in ('pan','b')}|{f'mw43{st}':('mw43',st,None) for st in 'gr'}|{f'm7_{d}':('m7',d,None) for d in ('pan','b','ab','bdx')}; SETS.update(BE)      # Belgische treinstellen, zie belgie.py
LU={f'c24_{d}':('c24',d,None) for d in ('k1','k2','pan','dd')}|{'z150':('z150','kop',None)}; SETS.update(LU)      # Luxemburgse treinstellen, zie luxemburg.py
SETS.update(hld52=('rondneus','nmbs'),cfl1600=('rondneus','cfl'))
SETS.update(t64p=('t64',1),tt64p=('tt64',0,1),t81p=('t81',1),tt81p=('tt81',0,1))
STOOM=('ns3700','t64','t81','t64p','t81p','ns6300','cfl5500','nm12')      # vier standen van de drijfstangen
LOC=('ns1600','ns6400','hld77','hle28','cfl4000','ns1200','ns2200','hle22','hld55','cfl1800','cfl3600','t3700','tt64','tt81','tt64p','tt81p','tt5500','tt12','hld52','cfl1600')
standen=lambda n:(0,1,2,3) if n in STOOM else (0,) if n in LOC else (0,1)
OUD=set(list(SETS)[list(SETS).index('mat24_kop'):])
LANG={**{n:46 for n in SETS if n.startswith(('virm_','vir2_','icm_','icmm_','kiss_','am08_'))},**{n:40 for n in SETS if n.startswith(('sgm_','sgmm_')) or n in('mat64_kop','mat64_pan','mat6g_kop','mat6g_pan')}}      # rijtuigen van ruim 26 m die op 230 voxels gemaakt zijn; getal = lengte van de neus die gelijk blijft
for n in LANG:
    if '_kop' not in n and n not in('virm_pan','icm_pan','icmm_pan','sgm_pan','sgmm_pan','mat64_pan','mat6g_pan'): LANG[n]=8      # middenbak
PLEK={}
def maak(n,laad):
    if n not in LANG: return bak(n,laad)
    import rek
    if n not in PLEK: PLEK[n]=rek.plaatsen(bak(n,0),LANG[n])      # zelfde plekken in beide standen van de deuren
    return rek.rek(bak(n,laad),PLEK[n])
def bak(n,laad):
    import eigen,hergebruik,oud,oudloc,belgie,luxemburg; q=SETS[n]; f=getattr(belgie if n in BE else luxemburg,q[0]) if n in BE or n in LU else next(getattr(x,q[0]) for x in ((oudloc,oud) if (n in OUD or q[0]=='huifloc') and not n.startswith(('icm','kiss')) else (eigen,hergebruik)) if hasattr(x,q[0]))
    if n in STOOM: return f(int(laad),*q[1:])
    if n in LOC: return f(*q[1:])
    if n in OUD and n not in LOC: return f(q[1],bool(laad)) if q[2] is None else f(q[1],bool(laad),bool(q[2]),*[bool(x) for x in q[3:]])
    return f(q[1],laad) if q[2] is None else f(q[1],laad,panto=bool(q[2]),**(dict(stijl=q[3]) if len(q)>3 else {}))
# vakken van GoRender (zelfde als GETS) en het ankerpunt van een rijtuig met het midden op het voertuig
VAK=[(8,45,-3,-29),(36,31,-20,-18),(62,17,-31,-13),(36,31,-14,-18)]*2
def tmpl(sc):
    x=0;l=[]
    for w,h,ox,oy in VAK: l.append((x*sc,0,w*sc,h*sc,ox*sc,oy*sc)); x+=w+8
    return l
def pal8(im,_c={}):
    if not _c:
        from nml.palette import raw_palette_data as R
        raw=R[0] if isinstance(R[0],(list,tuple,bytes,bytearray)) else R; p=np.array(raw).reshape(-1,3)[:256]; bad=set([0])|set(range(0x50,0x58))|set(range(0xC6,0xCE))|set(range(0xD7,0x100)); _c['p']=p; _c['g']=np.array([i for i in range(256) if i not in bad])
    p,g=_c['p'],_c['g']; a=np.array(im); f=a[...,:3].reshape(-1,1,3).astype(int); q=g[((f-p[g][None].astype(int))**2*np.array([3,6,2])).sum(-1).argmin(1)].reshape(a.shape[:2]); q[a[...,3]==0]=0
    o=Image.fromarray(q.astype(np.uint8),'P'); o.putpalette(p.astype(np.uint8).tobytes()); return o
Z={'1x':(1,0),'2x':(2,0),'4x':(4,0)}
def rustig(fn):
    """8bpp: knipperende paletkleuren vervangen door de dichtstbijzijnde gewone kleur"""
    im=Image.open(fn); a=np.array(im); p=np.array(im.getpalette()).reshape(-1,3).astype(int); goed=np.array([i for i in range(1,215) if not(80<=i<=87 or 198<=i<=205)]); lut=np.arange(256)
    for i in range(215,255): lut[i]=goed[((p[goed]-p[i])**2*np.array([3,6,2])).sum(-1).argmin()]
    import json; std=[c for e in json.load(open('brets/ttd_palette.json'))['entries'] for c in e[:3]]
    o=Image.fromarray(lut[a].astype(np.uint8),'P'); o.putpalette(std); o.save(fn)
def sprites(n):
    from voxuit import schrijf
    for st in standen(n):
        fn=f'{VOX}/{n}_{st}.vox'; schrijf(maak(n,st),fn)
        r=subprocess.run([GOR,'-overwrite','-m',HIER+'/brets/manifest.json','-palette',HIER+('/palet_turquoise.json' if n=='hle28' else '/palet_cfl.json' if n in('cfl1800','cfl3600','cfl1600','z150') else '/palet_hld55.json' if n in('hld55','hld52') else '/palet_type12.json' if n in('nm12','tt12') else '/palet_nsgroen.json' if n.startswith(('mat6g','mat54')) else '/palet_nsblauw.json' if n.startswith('icm_') else '/palet_kiss.json' if n.startswith(('kiss','c24')) else '/palet_nmbs.json' if n in BE else '/brets/ttd_palette.json'),'-s','1,2,4','-o',os.path.abspath(f'{G}/{n}_{st}').replace('\\','/'),f'{HIER}/{fn}'],capture_output=True,text=True); assert r.returncode==0,r.stderr
        rustig(f'{G}/{n}_{st}_1x_8bpp.png')
# id, naam, dienst, km/h, pk, ton, plaatsen, trekkracht-coeff, lengte-delen, samenstelling (~ = omgedraaid), soort
# LET OP: nieuwe treinen altijd ACHTERAAN. De plaats in deze lijst is het treinnummer (1000+plaats) dat savegames onthouden; ertussen zetten verandert treinen in bestaande saves.
T=[l.split('|') for l in '''virm4|NS VIRM (4 cars)|1994|160|2135|229|391|.22|4,7,4|virm_pan virm_mid virm_mid~ virm_pan~|emu|
virm6|NS VIRM (6 cars)|2001|160|3202|349|571|.22|4,7,4|virm_kop virm_mid virm_mid~ virm_pan6 virm_mid~ virm_kop~|emu|virm4
icm3|NS ICM "Koploper" (3 cars)|1983|160|1690|144|226|.22|4,7,4|icm_pan icm_mid icm_kop~|emu|
icm4|NS ICM "Koploper" (4 cars)|1990|160|2535|192|301|.22|4,7,4|icm_pan icm_mb icm_a icm_kop~|emu|icm3
sng3|NS SNG "Civity" (3 cars)|2018|160|2146|110|148|.25|4,5,4|sng_kop sng_pan sng_kop~|emu|
sng4|NS SNG "Civity" (4 cars)|2018|160|3218|138|200|.25|4,5,4|sng_kop sng_pan4 sng_mid sng_kop~|emu|sng3
icng5|NS ICNG (5 cars)|2023|200|3413|199|258|.22|4,6,4|icng_kop icng_pan icng_ein icng_c2~ icng_kop~|emu|
icng8|NS ICNG (8 cars)|2023|200|4546|286|417|.22|4,6,4|icng_kop icng_pan icng_mid icng_twd icng_ein~ icng_mid~ icng_pan~ icng_kop~|emu|icng5
am08|NMBS/SNCB AM08 "Desiro ML" (3 cars)|2012|160|2950|147|280|.25|4,7,4|am08_kop am08_mid am08_kop~|emu|
cfl2300|CFL 2300 "KISS" (3 cars)|2014|160|4023|170|284|.25|4,7,4|kiss_kop kiss_pan kiss_kop~|emu|
ns1600|NS 1600|1981|180|6088|83|0|.32|4,3,4|ns1600|e|
ns6400|NS 6400|1988|120|1582|82|0|.38|3,3,3|ns6400|d|
hld77|NMBS/SNCB 77|1999|100|1542|87|0|.34|4,2,4|hld77|d|
hle28|NMBS/SNCB 28 "Traxx"|2007|140|7510|86|0|.35|4,4,4|hle28|e|
cfl4000|CFL 4000 "Traxx"|2004|140|7510|84|0|.36|4,4,4|cfl4000|e|
icng5b|NS ICNG (5 cars, new livery)|2024|200|3413|199|258|.22|4,6,4|icn2_kop icn2_pan icn2_ein icn2_c2~ icn2_kop~|emu|icng5
icng8b|NS ICNG (8 cars, new livery)|2024|200|4546|286|417|.22|4,6,4|icn2_kop icn2_pan icn2_mid icn2_twd icn2_ein~ icn2_mid~ icn2_pan~ icn2_kop~|emu|icng5
ns3700|NS 3700 "Jumbo" (steam)|1910|110|1350|115|0|.133|8|ns3700 t3700|s|
t64|NMBS/SNCB Type 64 (steam)|1925|100|1180|130|0|.144|8|t64 tt64|s|
t81|NMBS/SNCB Type 81 (steam)|1925|55|1260|115|0|.171|8|t81 tt81|s|
mat24|NS Mat '24 "Blokkendoos" (3 cars)|1924|100|1775|130|200|.2|4,4,4|mat24_pan mat24_mid mat24_kop~|emu|
ns6300|NS 6300 (steam)|1930|90|1600|127|0|.16|4,2,4|ns6300|s|
mat34|NS Mat '34 DE3 (3 cars)|1934|125|820|101|160|.2|4,5,4|mat34_kop mat34_mid mat34_kop~|dmu|
am35|NMBS/SNCB AM35 (4 cars)|1935|120|1298|242|353|.2|4,6,4|am35_pan am35_mid am35_mid~ am35_pan~|emu|
mat36|NS Mat '36 (3 cars)|1936|125|1776|143|192|.2|4,6,4|mat36_pan mat36_mid mat36_kop~|emu|
nm12|NMBS/SNCB Type 12 (steam)|1939|140|2500|150|0|.12|8|nm12 tt12|s|
cfl5500|CFL 5500 (steam)|1948|80|1777|156|0|.2|8|cfl5500 tt5500|s|
ns1200|NS 1200|1951|130|2977|108|0|.184|4,3,4|ns1200|e|
de2|NS DE2 "Blauwe Engel" (2 cars)|1953|120|450|85|133|.2|4,6,4|de2_kop de2_kop~|dmu|
hle22|NMBS/SNCB 22|1954|130|2333|87|0|.36|4,3,4|hle22|e|
ns2200|NS 2200|1955|100|900|72|0|.262|3,3,3|ns2200|d|
mat54|NS Mat '54 "Hondekop" (4 cars)|1956|140|1824|210|280|.22|4,6,4|mat54_pan mat54_mid mat54_mid~ mat54_kop~|emu|
cfl3600|CFL 3600|1958|120|3554|84|0|.35|3,3,3|cfl3600|e|
hld55|NMBS/SNCB 55|1961|120|1924|110|0|.252|4,4,4|hld55|d|
cfl1800|CFL 1800|1963|120|1924|110|0|.252|4,4,4|cfl1800|d|
mat64|NS Mat '64 Plan V (2 cars)|1968|140|681|86|143|.22|4,7,4|mat64_pan mat64_kop~|emu|
mat64g|NS Mat '64 Plan V (2 cars, green)|1966|140|681|86|143|.22|4,7,4|mat6g_pan mat6g_kop~|emu|mat64
mat64t|NS Mat '64 Plan T (4 cars)|1968|140|1877|163|299|.22|4,7,4|mat64_kop mat64_mpa mat64_mid mat64_kop~|emu|
mat64tg|NS Mat '64 Plan T (4 cars, green)|1964|140|1877|163|299|.22|4,7,4|mat6g_kop mat6g_mpa mat6g_mid mat6g_kop~|emu|mat64t
icmm3|NS ICMm "Koploper" (3 cars, modernised)|2007|160|1690|146|255|.22|4,7,4|icmm_pan icmm_mid icmm_kop~|emu|icm3
icmm4|NS ICMm "Koploper" (4 cars, modernised)|2010|160|2535|199|340|.22|4,7,4|icmm_pan icmm_mb icmm_a icmm_kop~|emu|icm3
t64p|NMBS/SNCB Type 64 (steam, Prussian livery)|1919|100|1180|130|0|.144|8|t64p tt64p|s|t64
t81p|NMBS/SNCB Type 81 (steam, Prussian livery)|1919|55|1260|115|0|.171|8|t81p tt81p|s|t81
slt4|NS SLT "Sprinter" (4 cars)|2009|160|2012|129|216|.2|4,4,4|slt_kop slt_pan slt_mid~ slt_kop~|emu|
slt6|NS SLT "Sprinter" (6 cars)|2009|160|2682|176|342|.2|4,4,4|slt_kop slt_mid slt_pan slt_mid~ slt_mid~ slt_kop~|emu|slt4
flirt3|NS FLIRT (3 cars)|2016|160|3419|116|158|.25|4,6,4|flirt_kop flirt_pan flirt_kop~|emu|
flirt4|NS FLIRT (4 cars)|2016|160|4023|137|214|.25|4,6,4|flirt_kop flirt_pan flirt_mid flirt_kop~|emu|flirt3
virm4f|NS VIRMm (4 cars, new livery)|2021|160|2135|235|391|.22|4,7,4|vir2_kop vir2_pan6 vir2_mid~ vir2_kop~|emu|virm4
virm6f|NS VIRMm (6 cars, new livery)|2021|160|3202|349|571|.22|4,7,4|vir2_kop vir2_mid vir2_mid~ vir2_pan6 vir2_mid~ vir2_kop~|emu|virm4
sgm2|NS SGM "Sprinter" (2 cars)|1975|125|1740|105|144|.22|4,7,4|sgm_pan sgm_kop~|emu|
sgm3|NS SGM "Sprinter" (3 cars)|1983|125|1740|142|224|.22|4,7,4|sgm_pan sgm_mid sgm_kop~|emu|sgm2
sgmm3|NS SGMm "Sprinter" (3 cars, modernised)|2003|125|1740|142|164|.22|4,7,4|sgmm_pan sgmm_mid sgmm_kop~|emu|sgm2
sgmm2|NS SGMm "Sprinter" (2 cars, modernised)|2007|125|1740|105|104|.22|4,7,4|sgmm_pan sgmm_kop~|emu|sgm2
am62|NMBS/SNCB AM62 (2 cars, green)|1962|130|999|101|180|.2|4,6,4|am62g_pan am62g_ad~|emu|
am66|NMBS/SNCB AM66 (2 cars, red)|1985|140|1047|101|180|.2|4,6,4|am62r_pan am62r_ad~|emu|am62
am73|NMBS/SNCB AM73 (2 cars, modernised)|2000|140|1047|108|180|.2|4,6,4|am62n_pan am62n_ad~|emu|am62
am75|NMBS/SNCB AM75 (4 cars, orange)|1975|140|1849|220|358|.2|4,6,4|am75o_ax am75o_pan am75o_b am75o_bx~|emu|
am75r|NMBS/SNCB AM75 (4 cars, red)|1985|140|1849|220|358|.2|4,6,4|am75r_ax am75r_pan am75r_b am75r_bx~|emu|am75
am75m|NMBS/SNCB AM75M (4 cars, modernised)|2015|140|1849|220|368|.2|4,6,4|am75n_ax am75n_pan am75n_b am75n_bx~|emu|am75
am80|NMBS/SNCB AM80 "Break" (2 cars)|1981|160|1903|112|171|.2|4,6,4|am80r_pan am80r_bx~|emu|
am80b|NMBS/SNCB AM80 "Break" (3 cars)|1992|160|1903|152|254|.2|4,6,4|am80m_pan am80m_b am80m_bx~|emu|am80
am80m|NMBS/SNCB AM80M "Break" (3 cars, modernised)|2009|160|1903|152|248|.2|4,6,4|am80n_pan am80n_b am80n_bx~|emu|am80
am86|NMBS/SNCB AM86 (2 cars)|1988|120|1047|107|177|.2|4,7,4|am86r_pan am86r_bx~|emu|
am86m|NMBS/SNCB AM86M (2 cars, modernised)|2012|120|1047|107|177|.2|4,7,4|am86n_pan am86n_bx~|emu|am86
am96|NMBS/SNCB AM96 (3 cars)|1996|160|1903|157|212|.2|4,7,4|am96_bx am96_pan am96_ax~|emu|
mw41|NMBS/SNCB MW41 (2 cars)|2001|120|1319|95|150|.2|4,6,4|mw41_ab mw41_b~|dmu|
hld52|NMBS/SNCB 52|1955|120|1696|108|0|.231|4,3,4|hld52|d|
cfl1600|CFL 1600|1955|120|1696|108|0|.231|4,3,4|cfl1600|d|
am54|NMBS/SNCB AM54 (2 cars, green)|1954|130|986|84|171|.2|4,6,4|am54_pan am54_b~|emu|
am56|NMBS/SNCB AM56 (2 cars, stainless steel)|1956|130|986|80|171|.2|4,6,4|am56_pan am56_b~|emu|
mw43|NMBS/SNCB 43 (railcar, green)|1955|90|394|41|99|.2|4,6,4|mw43g|dmu|
mw43r|NMBS/SNCB 43 (railcar, red and yellow)|1972|90|394|41|99|.2|4,6,4|mw43r|dmu|mw43
z150|CFL 150 "Uerdingen" (railbus)|1951|90|108|11|47|.25|6|z150|dmu|
m7_4|NMBS/SNCB M7 (4 cars)|2021|200|4023|243|425|.2|4,7,4|m7_pan m7_b m7_ab m7_bdx~|emu|
m7_6|NMBS/SNCB M7 (6 cars)|2021|200|4023|349|698|.2|4,7,4|m7_pan m7_b m7_ab m7_b m7_ab m7_bdx~|emu|m7_4
cfl2400|CFL 2400 "Coradia" (3 cars)|2024|160|4425|160|334|.25|4,7,4|c24_k1 c24_pan c24_k2~|emu|
cfl2450|CFL 2450 "Coradia" (6 cars)|2026|160|8515|300|692|.25|4,7,4|c24_k1 c24_pan c24_dd c24_dd~ c24_pan~ c24_k1~|emu|cfl2400'''.splitlines()]
BAKLEN={**dict.fromkeys(('mat64_mid','mat64_mpa','mat6g_mid','mat6g_mpa','m7_pan'),(4,6,4)),**dict.fromkeys(('sng_mid','sng_pan','sng_pan4','slt_mid','slt_pan'),(4,2,4)),**dict.fromkeys(('flirt_mid','flirt_pan'),(4,3,4)),**{f'{p}_{d}':q for p in ('icng','icn2') for d,q in dict(mid=(4,3,4),pan=(4,3,4),ein=(4,5,4),twd=(4,5,4),c2=(4,5,4)).items()},'ns3700':(8,),'t3700':(4,),'t64':(8,),'tt64':(5,),'t81':(7,),'tt81':(4,),'t64p':(8,),'tt64p':(5,),'t81p':(7,),'tt81p':(4,),'ns6300':(4,2,4),'cfl5500':(4,2,4),'tt5500':(5,),'nm12':(8,),'tt12':(5,)}
ECO={}  # per trein [prijs, kosten per jaar, trekkracht, leven, laadsnelheid, GETS-tegenhanger]; gemaakt door kosten.py
PRIJS1=1171.8750; JAAR1={'ELECTRIC': 14.0633, 'DIESEL': 15.233, 'STEAM': 16.3976}      # pond per kostenfactor zoals het spel die rekent, voor de verschuiving van basecost
def nml():
    import json
    ECO.update(json.load(open('economie.json')))
    o=['cargotable { PASS, MAIL, TOUR }','railtypetable { ELRL, RAIL }','grf { grfid: "BNL\\01"; name: string(STR_NAME); desc: string(STR_DESC); url: string(STR_URL); version: 100; min_compatible_version: 3; }',
       'train_width_32_px = 1;','traininfo_y_offset = 2;',      # remise en voertuiglijsten: zelfde breedte en hoogte als GETS, anders schuiven de bakken over elkaar
       # kosteninstellingen van GETS overnemen: aankoop 0-4 (2 = standaard), rijkosten 0-5 (3 = standaard), elke stand is een factor 2; zonder GETS de standaard
       'param[10] = 2; param[11] = 3;','if (grf_current_status("SA\\08\\08") || grf_future_status("SA\\08\\08")) {','  param[10] = param["SA\\08\\08", 1]; param[11] = param["SA\\08\\08", 0];','}',
       'basecost { PR_BUILD_VEHICLE_TRAIN: param[10] - 5; PR_RUNNING_TRAIN_STEAM: param[11] - 5; PR_RUNNING_TRAIN_DIESEL: param[11] - 5; PR_RUNNING_TRAIN_ELECTRIC: param[11] - 5; }',
       'switch(FEAT_TRAINS, SELF, snd_mat64, extra_callback_info1) { SOUND_EVENT_START: return sound("sfx/mat64_toeter.wav"); return CB_FAILED; }']
    L=['##grflangid 0x01','STR_NAME :{TITLE}','STR_DESC :Dutch, Belgian and Luxembourg trains in the style and scale of GETS (German Extrazoom Trainset).{}{}Based on GETS by GarlicBread42 and contributors, GPL v2.{}Partly made from GETS voxel models. Rendered with GoRender by Timberwolf (Matt Kimber); render settings and palette from BRETS by Su1phur.','STR_URL :https://github.com/Kl0t3/GETS-Benelux']
    # OpenTTD tekent een deel van lengte L (8-L)//2 eenheden te ver naar achteren (Train::UpdateDeltaXY), en bij een oneven lengte ligt het midden een halve eenheid verder;
    # vooruit(c) geeft de correctie naar voren in halve eenheden, zodat bak c precies tussen zijn buren past
    LEN={}
    for t in T:
        for c in t[9].split():
            q=BAKLEN.get(c.rstrip('~'),tuple(int(u) for u in t[8].split(','))); assert LEN.setdefault(c,q)==q,c
    def vooruit(c): q=LEN[c]; m=len(q)//2; return 2*((8-q[m])//2)+sum(q)-2*(q[m]//2+sum(q[m+1:]))
    U=[(0,-8),(8,-4),(16,0),(8,4),(0,8),(-8,4),(-16,0),(-8,-4)]      # schermverplaatsing per eenheid bij 4x, richting N NO O ZO Z ZW W NW
    for z,(sc,_) in Z.items():
        l=tmpl(sc); sv=lambda v,h:(round(U[v][0]*h/2*sc/4+1e-6),round(U[v][1]*h/2*sc/4+1e-6))
        for s,h in sorted({('r' if '~' in c else '',vooruit(c)) for c in LEN}): o.append(f'template t{s}{h}_{z}() {{\n'+'\n'.join('  [%d,%d,%d,%d,%d,%d]'%(tuple(l[(v+4)%8 if s else v][:4])+(l[v][4]+sv(v,h)[0],l[v][5]+sv(v,h)[1])) for v in range(8))+'\n}')
    used=sorted({c for t in T for c in t[9].split()})
    for c in used:
        n=c.rstrip('~'); r='r' if '~' in c else ''; h=vooruit(c); 
        for st in standen(n):
            k=f's_{n}{r}_{st}'; o.append(f'spriteset({k}, "gfx/{n}_{st}_1x_8bpp.png") {{ t{r}{h}_1x() }}')
            for z,q in (('1x','NORMAL'),('2x','IN_2X'),('4x','IN_4X')): o.append(f'alternative_sprites({k}, ZOOM_LEVEL_{q}, BIT_DEPTH_32BPP, "gfx/{n}_{st}_{z}_32bpp.png") {{ t{r}{h}_{z}() }}')
        if n in STOOM: o.append(f'switch(FEAT_TRAINS, SELF, g_{n}{r}, motion_counter % 4) {{ 0: s_{n}{r}_0; 1: s_{n}{r}_1; 2: s_{n}{r}_2; s_{n}{r}_3; }}')
        elif n not in LOC: o.append(f'spritegroup g_{n}{r} {{ loaded: [s_{n}{r}_0]; loading: [s_{n}{r}_1]; }}')
    o.append('spriteset(s_leeg, "gfx/leeg.png") { [1,1,1,1,0,0] }')
    for i,t in enumerate(T):
        (k,naam,jaar,kmh,pk,ton,pl,te,dl,sam,soort,var)=t; ca=sam.split(); n=len(ca); d=dl.split(','); pl=int(pl); nd=sum(len(BAKLEN.get(c.rstrip('~'),d)) for c in ca); per=round(pl/nd) if pl else 0; L.append(f'STR_{k.upper()} :{naam}')
        g=lambda c:(f's_{c}_0' if c in LOC else 'g_'+c.replace('~','r'))
        o.append(f'spriteset(koop_{k}, "gfx/koop_{k}_1x_8bpp.png") {{ [0,0,62,17,-31,-12] }}\nalternative_sprites(koop_{k}, ZOOM_LEVEL_NORMAL, BIT_DEPTH_32BPP, "gfx/koop_{k}_1x_32bpp.png") {{ [0,0,62,17,-31,-12] }}\nalternative_sprites(koop_{k}, ZOOM_LEVEL_IN_2X, BIT_DEPTH_32BPP, "gfx/koop_{k}_2x_32bpp.png") {{ [0,0,124,34,-62,-24] }}\nalternative_sprites(koop_{k}, ZOOM_LEVEL_IN_4X, BIT_DEPTH_32BPP, "gfx/koop_{k}_4x_32bpp.png") {{ [0,0,248,68,-124,-48] }}')
        # voertuigdelen: per bak een rijtje lengtes; de sprite zit op het middelste deel
        lens=[BAKLEN.get(c.rstrip('~'),tuple(int(q) for q in d)) for c in ca]; start=[sum(len(q) for q in lens[:j]) for j in range(n)]; mid=[a+len(q)//2 for a,q in zip(start,lens)]; plat=[u for q in lens for u in q]; tot=len(plat)
        pan=next((mid[j] for j,c in enumerate(ca) if '_pan' in c),mid[0]); ve={'s':('STEAM',0 if len(lens[0])==1 else 0,-2 if len(lens[0])==1 else 0),'d':('DIESEL',mid[0],0),'dmu':('DIESEL',mid[0],0)}.get(soort,('ELECTRIC',pan,0))
        o.append(f'switch(FEAT_TRAINS, SELF, art_{k}, extra_callback_info1) {{ '+(f'1..{tot-1}: return {k}; ' if tot>1 else '')+'return CB_RESULT_NO_MORE_ARTICULATED_PARTS; }')
        o.append(f'switch(FEAT_TRAINS, SELF, len_{k}, position_in_articulated_veh) {{ '+' '.join(f'{j}: return {u};' for j,u in enumerate(plat))+f' return {plat[0]}; }}')
        o.append(f'switch(FEAT_TRAINS, SELF, ve_{k}, position_in_articulated_veh) {{ {ve[1]}: return visual_effect_and_powered(VISUAL_EFFECT_{ve[0]}, {ve[2]}, DISABLE_WAGON_POWER); return visual_effect_and_powered(VISUAL_EFFECT_DISABLE, 0, DISABLE_WAGON_POWER); }}')
        o.append(f'switch(FEAT_TRAINS, SELF, gfx_{k}, position_in_articulated_veh) {{ '+' '.join(f'{j}: {g(c)};' for j,c in zip(mid,ca))+' s_leeg; }')
        e={'s':'STEAM','d':'DIESEL','dmu':'DIESEL'}.get(soort,'ELECTRIC'); prijs,jaark,tc,leven,laad,_=ECO[k]; cf,rf=round(prijs/PRIJS1*8),round(jaark/JAAR1[e]*4); te=tc or te
        o.append(f'''item(FEAT_TRAINS, {k}, {1000+i}) {{
  property {{ name: string(STR_{k.upper()}); climates_available: ALL_CLIMATES; introduction_date: date({jaar},1,1); model_life: VEHICLE_NEVER_EXPIRES; vehicle_life: {leven}; reliability_decay: 20;
    track_type: {'RAIL' if soort in ('s','d','dmu') else 'ELRL'}; engine_class: ENGINE_CLASS_{e}; speed: {kmh} km/h; power: {pk} hp; weight: {ton} ton; tractive_effort_coefficient: {float(te)};
    {'refittable_cargo_classes: bitmask(CC_PASSENGERS); default_cargo_type: PASS; cargo_capacity: %d; loading_speed: %d;'%(per,laad) if pl else 'refittable_cargo_classes: 0; cargo_capacity: 0;'}
    sprite_id: SPRITE_ID_NEW_TRAIN; misc_flags: bitmask({'TRAIN_FLAG_MU' if pl else ''}); length: 8; running_cost_base: RUNNING_COST_{e}; running_cost_factor: {min(rf,255)}; cost_factor: {min(cf,255)};
    visual_effect_and_powered: visual_effect_and_powered(VISUAL_EFFECT_{e}, 0, DISABLE_WAGON_POWER);{f' variant_group: {var};' if var else ''} }}
  graphics {{ articulated_part: art_{k}; length: len_{k}; visual_effect_and_powered: ve_{k}; cost_factor: return {cf}; running_cost_factor: return {rf}; purchase: koop_{k}; default: gfx_{k};{' sound_effect: snd_mat64;' if k.startswith('mat64') else ''} }}
}}''')
    open('../benelux.nml','w').write('\n'.join(o)); open('../lang/english.lng','w').write('\n'.join(L).replace('{TITLE}','Benelux Add-on for GETS 1.0')+'\n')
    Image.fromarray(np.zeros((4,4),np.uint8),'P').save(f'{G}/leeg.png'); e=Image.open(f'{G}/leeg.png'); pal8(Image.new('RGBA',(4,4),(0,0,0,0))).save(f'{G}/leeg.png')
def koop():
    """aankoopplaatje: kopbak/loc van opzij, zoals het spel die in de lijst toont"""
    for t in T:
        n=t[9].split()[0]
        for z,(sc,_) in Z.items():
            for bp in ('32bpp',)+(('8bpp',) if z=='1x' else ()):
                im=Image.open(f'{G}/{n}_0_{z}_{bp}.png'); l=tmpl(sc)[6]; c=im.crop((l[0],l[1],l[0]+l[2],l[1]+l[3])); o=Image.new(im.mode,(l[2],l[3]),0)
                if im.mode=='P': o.putpalette(im.getpalette())
                o.paste(c,(0,0)); o.save(f'{G}/koop_{t[0]}_{z}_{bp}.png')
if __name__=='__main__':
    if sys.argv[1]=='sprites': [sprites(n) for n in sys.argv[2:]]
    elif sys.argv[1]=='koop': koop()
    else: nml()
