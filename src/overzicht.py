"""Overzicht van alle treinen op jaartal: elke trein in een eigen vak, met de naam onder de trein."""
import sys; sys.path.insert(0,'.')
from bouw import T,tmpl,G,BAKLEN; from PIL import Image,ImageDraw,ImageFont
f=ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',20); fj=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',19); l=tmpl(4); R=[]
W=1900; M=16; HV=136; o=Image.new('RGB',(W,8000),(38,46,34)); dr=ImageDraw.Draw(o)
for t in sorted(T,key=lambda t:int(t[2])):
    d=[int(q) for q in t[8].split(',')]; ca=t[9].split(); L=[sum(BAKLEN.get(c.rstrip('~'),d))*16 for c in ca]; tot=sum(L); im=Image.new('RGBA',(tot+60,92),(0,0,0,0)); x=30+tot
    for j,c in enumerate(ca):   # rijrichting rechts: voorste bak rechts
        x-=L[j]; b=l[6 if '~' in c else 2]; s=Image.open(f"{G}/{c.rstrip('~')}_0_4x_32bpp.png").convert('RGBA').crop((b[0],b[1],b[0]+b[2],b[1]+b[3])); im.alpha_composite(s,(x+L[j]//2-b[2]//2,20))
    R.append((t[1],t[2],im))
def breed(n,j,im): return max(im.width-20,int(dr.textlength(n,font=f)+dr.textlength('   '+j,font=fj))+36)
rijen=[[]]; x=M
for r in R:
    b=breed(*r)
    if x+b+M>W and rijen[-1]: rijen.append([]); x=M
    rijen[-1].append((r,b)); x+=b+M
y=M
for rij in rijen:
    extra=(W-M-sum(b+M for _,b in rij))//len(rij) if len(rij)>1 else 0; extra=min(extra,60); x=M
    for (n,j,im),b in rij:
        b+=extra; dr.rounded_rectangle((x,y,x+b,y+HV),10,fill=(104,132,84)); dr.rounded_rectangle((x,y+HV-34,x+b,y+HV),10,fill=(62,78,52)); dr.rectangle((x,y+HV-34,x+b,y+HV-20),fill=(62,78,52))
        o.paste(im,(x+(b-im.width)//2,y+2),im); w=dr.textlength(n,font=f); w2=dr.textlength('   '+j,font=fj); tx=x+(b-w-w2)/2
        dr.text((tx,y+HV-32),n,font=f,fill=(255,255,255)); dr.text((tx+w,y+HV-31),'   '+j,font=fj,fill=(252,212,90)); x+=b+M
    y+=HV+M
o=o.crop((0,0,W,y)); o.save('../docs/overview.png'); print(o.size,len(R),'treinen')
