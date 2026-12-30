"""Eén afbeelding per trein: hele trein van opzij en de kop schuin, in GETS-schaal, 3x vergroot"""
import sys,os,re; sys.path.insert(0,'.')
from bouw import T,tmpl,G,BAKLEN; from PIL import Image,ImageDraw,ImageFont
U='../docs/trains'; os.makedirs(U,exist_ok=True); f=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',26); l=tmpl(4)
spr=lambda c,v:(lambda b:Image.open(f"{G}/{c.rstrip('~')}_0_4x_32bpp.png").convert('RGBA').crop((b[0],b[1],b[0]+b[2],b[1]+b[3])))(l[v])
for n,t in enumerate(sorted(T,key=lambda t:int(t[2]))):
    d=[int(q) for q in t[8].split(',')]; ca=t[9].split(); L=[sum(BAKLEN.get(c.rstrip('~'),d))*16 for c in ca]; tot=sum(L); s=2 if tot>700 else 3
    a=Image.new('RGBA',(tot+40,76),(0,0,0,0)); x=20+tot
    for j,c in enumerate(ca): x-=L[j]; q=spr(c,6 if '~' in c else 2); a.alpha_composite(q,(x+L[j]//2-q.width//2,6))
    k=[spr(ca[0],v) for v in (3,5,1,4,0)]+([spr(ca[1],3)] if ca[1:] and '~' not in ca[1] else []); W=max((tot+40)*s,sum(q.width+12 for q in k)*3+20); o=Image.new('RGBA',(W,60+76*s+190*3),(104,132,84,255)); dr=ImageDraw.Draw(o); dr.text((20,12),t[1],font=f,fill=(255,255,255)); a=a.resize((a.width*s,a.height*s),0); o.alpha_composite(a,(0,50)); x=20
    for q in k: q=q.resize((q.width*3,q.height*3),0); o.alpha_composite(q,(x,60+76*s)); x+=q.width+36
    naam=t[2]+"-"+re.sub(r'[^A-Za-z0-9]+','-',t[1]).strip('-'); o.convert('RGB').save(f'{U}/{n+1:02d}-{naam}.png')
print(sorted(os.listdir(U)))
