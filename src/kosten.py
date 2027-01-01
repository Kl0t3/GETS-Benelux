"""Economische waarden gelijk aan GETS: per trein een GETS-tegenhanger; prijs en jaarkosten schalen bij locs met pk x km/u en bij treinstellen met zitplaatsen.
Schrijft economie.json: {trein: [prijs, kosten per jaar, trekkrachtcoefficient of null, levensduur, laadsnelheid of null, tegenhanger]}. De GETS-waarden staan in gets_reference.json (uitgelezen uit GETS 0.6 in het spel, standaardinstellingen)."""
import re,json
U=json.load(open('gets_reference.json',encoding='utf-8')); src=open('bouw.py',encoding='utf-8').read(); T=[l.split('|') for l in re.search(r"T=\[l\.split\('\|'\) for l in '''(.*?)'''",src,re.S).group(1).splitlines()]
def vind(p):
    q=[u for n,u in U.items() if re.search(p,n)]; assert q,p; return min(q,key=lambda u:(len(u['n']),u['n']))
LOC=dict(ns3700=r'^KPEV P 8 DRG',t64=r'^KPEV P 8 DRG',t64p=r'^KPEV P 8 DRG',t81=r'^KPEV G 8\.1 DRG',t81p=r'^KPEV G 8\.1 DRG',ns6300=r'^DRG/DB BR 85',nm12=r'^DRG BR 01\.10',cfl5500=r'^DRG BR 52',
 ns1200=r'^DB E 41/141',hle22=r'^DB E 41/141',cfl3600=r'^DB E 40/140',ns1600=r'^DB BR 111$',hle28=r'^DB BR 185\.2 "Traxx 2"$',cfl4000=r'^DB BR 185\.2 "Traxx 2"$',
 ns2200=r'^DB V100/BR 211/212$',hld55=r'^DB V160/BR 216$',cfl1800=r'^DB V160/BR 216$',ns6400=r'^Vossloh G 1700',hld77=r'^Vossloh G 1700',hld52=r'^DB V160/BR 216$',cfl1600=r'^DB V160/BR 216$')
STEL=dict(mat24=r'^DRG/DB ET 65 Four',mat34=r'^DRG/DB SVT 137 "Bauart Ham',am35=r'^DRG/DB ET 31 4-part',mat36=r'^DRG/DB ET 31 3-part',de2=r'^DB VT 12\.5 Three',mat54=r'^DB ET 30$',
 mat64=r'^DB ET 30$',mat64g=r'^DB ET 30$',mat64t=r'^DB ET 30$',mat64tg=r'^DB ET 30$',icm3=r'^BR 460 .*3-part',icm4=r'^BR 460 .*4-part',icmm3=r'^BR 460 .*3-part',icmm4=r'^BR 460 .*4-part',
 **dict.fromkeys(('sgm2','sgm3','sgmm2','sgmm3','am86','am86m'),r'^DB BR 420$'),**dict.fromkeys(('am54','am56','am62','am66','am73','am75','am75r','am75m'),r'^DB ET 30$'),mw43=r'^DB VT 137 025$',mw43r=r'^DB VT 137 025$',z150=r'^DB VT 98 ',m7_4=r'^DB BR 445 Four',m7_6=r'^DB BR 445 Six',cfl2400=r'^DB BR 445 .*Three part',cfl2450=r'^DB BR 445 Six',**dict.fromkeys(('am80','am80b','am80m','am96'),r'^BR 460 .*3-part'),mw41=r'^DB BR 642 ',virm4=r'^DB BR 445 Four',virm6=r'^DB BR 445 Six',virm4f=r'^DB BR 445 Four',virm6f=r'^DB BR 445 Six',cfl2300=r'^DB BR 445 .*Three part',am08=r'^BR 460 .*3-part',sng3=r'^BR 428 .*3-part',sng4=r'^BR 428 .*4-part',flirt3=r'^BR 428 .*3-part',flirt4=r'^BR 428 .*4-part',slt4=r'^BR 428 .*4-part',slt6=r'^BR 428 .*4-part',icng5=r'^DB BR 4110 ',icng5b=r'^DB BR 4110 ',icng8=r'^DB BR 4010 ',icng8b=r'^DB BR 4010 ')
LEVEN=dict(**dict.fromkeys(('am54','am56','am62','am66','am73','am75','am75r','am75m'),40),mat64=40,mat64g=40,mat64t=40,mat64tg=40)      # als BR 420: treinstellen uit de jaren zestig
TREK=dict(sng3=143,sng4=179,flirt3=200,flirt4=200,slt4=127.5,slt6=170)      # aanzettrekkracht in kN in plaats van die van de GETS-tegenhanger. FLIRT: datablad Stadler. SLT-6: grafiek in Zheleznye dorogi mira 2009-3 en tabel A.1 in het onderzoek van TU Delft (2017); SLT-4: zelfde kracht per motor, 6 in plaats van 8 motoren. SNG: geen opgave gevonden, berekend als leeg gewicht x versnelling van 1,3 m/s2 (Wikipedia)
uit={}
for t in T:
    k=t[0]; kmh,pk,ton,pl=int(t[3]),int(t[4]),int(t[5]),int(t[6])
    if k in LOC:
        g=vind(LOC[k]); f=1 if k.startswith(('t64','t81')) else pk*kmh/(g['pk']*g['kmh']); uit[k]=[round(g['prijs']*f),round(g['jaar']*f),round(g['te']*g['ton']/ton,4) if k.startswith('t81') else None,g['leven'],None,g['n']]
    else:
        g=vind(STEL[k]); n=len(t[9].split()); nd=n*len(t[8].split(',')); s=round(pl/nd)*nd; f=s/g['cap']; uit[k]=[round(g['prijs']*f),round(g['jaar']*f),round(TREK[k]/ton/9.81,3) if k in TREK else round(g['te'],3),LEVEN.get(k,g['leven']),g['laad'],g['n']]
json.dump(uit,open('economie.json','w'),indent=0)
for t in T: q=uit[t[0]]; print(f"{t[1][:44]:44} £{q[0]:6} j{q[1]:5} TE {float(t[7]):.3f}->{q[2]} leven {q[3]} laad {q[4]} <- {q[5][:40]}")
