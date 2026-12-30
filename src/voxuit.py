"""Slaat een model op als MagicaVoxel-bestand, met het palet van GETS (TTD-palet)."""
import struct,numpy as np
from voxread import read
PAL=read('gets_voxels/BR_4110_front.vox')[2].copy()
# .vox-nummer v = TTD-kleur v-2; bedrijfskleuren (80-87, 198-205), roze en knipperkleuren (215+) niet gebruiken
MAG=np.array([v for v in range(3,217) if not(80<=v-2<=87 or 198<=v-2<=205)])
_g=PAL[MAG-1,:3].astype(int)
def index(c):
    u,inv=np.unique(np.clip(np.round(c),0,255).astype(int).reshape(-1,3),axis=0,return_inverse=True)
    d=((u[:,None,:]-_g[None])**2*np.array([3,5,2])).sum(-1); return MAG[d.argmin(1)][inv.ravel()]
def schrijf(m,fn):
    q=np.argwhere(m.o); i=index(m.c[m.o])
    if hasattr(m,'i') and m.i.shape==m.o.shape:       # ongewijzigde GETS-voxels houden hun eigen paletnummer
        oud=m.i[m.o]; zelfde=(oud>0)&(np.abs(PAL[np.maximum(oud,1)-1,:3].astype(float)-m.c[m.o]).sum(-1)<1); i=np.where(zelfde,oud,i)
    xyz=np.column_stack([q[:,0],m.W-1-q[:,1],q[:,2],i]).astype(np.uint8)
    ch=lambda n,b:n+struct.pack('<ii',len(b),0)+b
    body=ch(b'SIZE',struct.pack('<iii',m.L,m.W,m.H))+ch(b'XYZI',struct.pack('<i',len(xyz))+xyz.tobytes())+ch(b'RGBA',PAL.tobytes())
    open(fn,'wb').write(b'VOX '+struct.pack('<i',150)+b'MAIN'+struct.pack('<ii',0,len(body))+body)
