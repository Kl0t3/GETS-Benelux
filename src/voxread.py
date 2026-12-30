import struct,numpy as np
def read(fn):
    b=open(fn,'rb').read(); assert b[:4]==b'VOX '; p=8; sizes=[];xyz=[];pal=None;trn={};shp={};grp={}
    def dic(q):
        n=struct.unpack_from('<i',b,q)[0]; q+=4; d={}
        for _ in range(n):
            l=struct.unpack_from('<i',b,q)[0]; k=b[q+4:q+4+l]; q+=4+l; l=struct.unpack_from('<i',b,q)[0]; d[k.decode('latin1')]=b[q+4:q+4+l].decode('latin1'); q+=4+l
        return d,q
    end=len(b); p+=12
    while p<end:
        i=b[p:p+4]; n,m=struct.unpack_from('<ii',b,p+4); q=p+12
        if i==b'SIZE': sizes.append(struct.unpack_from('<iii',b,q))
        elif i==b'XYZI': c=struct.unpack_from('<i',b,q)[0]; xyz.append(np.frombuffer(b,np.uint8,c*4,q+4).reshape(-1,4))
        elif i==b'RGBA': pal=np.frombuffer(b,np.uint8,1024,q).reshape(256,4)
        elif i==b'nTRN':
            nid=struct.unpack_from('<i',b,q)[0]; a,r=dic(q+4); ch,_,lay,nf=struct.unpack_from('<iiii',b,r); r+=16; f={}
            if nf: f,r=dic(r)
            trn[nid]=(ch,f,a)
        elif i==b'nGRP': nid=struct.unpack_from('<i',b,q)[0]; a,r=dic(q+4); c=struct.unpack_from('<i',b,r)[0]; grp[nid]=struct.unpack_from('<%di'%c,b,r+4)
        elif i==b'nSHP': nid=struct.unpack_from('<i',b,q)[0]; a,r=dic(q+4); c=struct.unpack_from('<i',b,r)[0]; shp[nid]=struct.unpack_from('<i',b,r+4)[0]
        p=q+n+m
    return sizes,xyz,pal,trn,grp,shp
if __name__=='__main__':
    import glob,os
    for f in sorted(glob.glob('gets_voxels/*.vox')):
        s,x,p,t,g,h=read(f); print(os.path.basename(f),s,[len(q) for q in x],'pal',p is not None,'trn',[(k,v[0],v[1]) for k,v in t.items()][:6],h)
