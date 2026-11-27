import numpy as np
from PIL import Image, ImageDraw, ImageFont
from crop import blocks
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def content_top(a):
    bl=blocks(a); t=bl[0]
    def left(b): return np.where((a[b[0]:b[1]]<200).any(0))[0].min()
    tl=left(t); cut=t[1]; H=a.shape[0]
    for b in bl[1:3]:
        if b[0]<0.2*H and (b[1]-b[0])<0.05*H and abs(left(b)-tl)<20: cut=b[1]
        else: break
    nxt=[b for b in bl if b[0]>=cut]
    return max(cut, nxt[0][0]-12), tl
def retitle(src, dst, title, manual=None):
    im=Image.open(src).convert('RGB'); a=np.asarray(im.convert('L'))
    t0=blocks(a)[0]; color=tuple(int(x) for x in np.asarray(im)[t0[0]:t0[1]].reshape(-1,3)[a[t0[0]:t0[1]].reshape(-1).argmin()])
    if manual:  # (white-out box, cut row)
        ImageDraw.Draw(im).rectangle(manual[0], fill='white'); top=manual[1]; tl=np.where((a[t0[0]:t0[1]]<200).any(0))[0].min()
    else:
        top, tl = content_top(a)
    body=im.crop((0,top,im.width,im.height))
    font=ImageFont.truetype(F, 28); bb=font.getbbox(title)
    band=24+(bb[3]-bb[1])+22
    out=Image.new('RGB',(im.width, band+body.height),'white')
    ImageDraw.Draw(out).text((tl, 24-bb[1]), title, font=font, fill=color)
    out.paste(body,(0,band)); out.thumbnail((1000,1100)); out.save(dst, quality=84)
