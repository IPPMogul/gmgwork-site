import numpy as np, sys
from PIL import Image
def blocks(a):
    ink=(a<200).sum(1)>0; out=[];i=0;n=len(ink)
    while i<n:
        if ink[i]:
            j=i
            while j<n and ink[j]: j+=1
            out.append((i,j)); i=j
        else: i+=1
    return out
def crop(src,dst):
    im=Image.open(src).convert('RGB'); a=np.asarray(im.convert('L'))
    H=a.shape[0]; bl=blocks(a)
    def left(b): cols=np.where((a[b[0]:b[1]]<200).any(0))[0]; return cols.min()
    t=bl[0]; tl=left(t); cut=t[1]
    for b in bl[1:3]:
        if b[0]<0.2*H and (b[1]-b[0])<0.05*H and abs(left(b)-tl)<20: cut=b[1]
        else: break
    nxt=[b for b in bl if b[0]>=cut]
    top=max(cut, nxt[0][0]-12) if nxt else cut
    im=im.crop((0,top,im.width,H)); im.thumbnail((1000,1100)); im.save(dst,quality=84)
