"""Verlengt een model van 230 naar 246 voxels: GETS geeft rijtuigen van ruim 26 meter lengte 15 (4,7,4) in plaats van 14.
Er komen zestien kolommen bij, gelijkmatig over de bak verdeeld en telkens op een effen plek (de wand tussen twee ramen), zodat ramen, deuren, draaistellen en stroomafnemers hun vorm houden.
De neus en het bakeinde blijven voxel voor voxel gelijk."""
import numpy as np
from gv import Model
def plaatsen(m,neus,extra=16,staart=8):
    """kolommen die verdubbeld worden; neus = aantal voxels aan de voorkant dat gelijk moet blijven"""
    L=m.L; c=np.where(m.o[...,None],m.c,-90.).astype(np.float32); v=np.abs(c[1:]-c[:-1]).sum(-1)/255; v[:,:,:10]*=3; v[:,:,48:]*=2; prijs=v.sum((1,2))      # verschil met de volgende kolom; onderstel en dak tellen zwaarder
    o=m.o[:,:,10:47]; W=m.W; y=W-1-o[:,::-1].argmax(1); x_,z_=np.meshgrid(np.arange(L),np.arange(10,47),indexing='ij'); k=m.c[x_,y,z_]; gelijk=(np.abs(k[:,None]-k[None]).mean((2,3))<9).sum(1)      # hoe vaak komt deze kolom voor: wand wel, deur of raamrand niet
    a,b=staart,L-neus; r=(b-a)/extra; uit=[]
    for i in range(extra):
        j=np.arange(int(a+i*r),min(int(a+(i+1)*r),L-2)); j=j[j>(uit[-1]+1 if uit else -1)]; mid=a+(i+.5)*r; uit.append(int(j[(prijs[j]+60/np.maximum(gelijk[j],1)+np.abs(j-mid)*.1).argmin()]))
    return uit
def rek(m,pl):
    i=np.sort(np.concatenate([np.arange(m.L),pl])); n=Model(len(i),m.W,m.H); n.o=m.o[i].copy(); n.c=m.c[i].copy(); return n
