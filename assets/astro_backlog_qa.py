"""Five procedural educational compositions; no photometric or survey data."""
from math import cos, sin, tau
import numpy as np
from PIL import Image, ImageDraw
from engine.canvas import font

NOTES = {
    46:'Cấu trúc Trái Đất · Mặt cắt không theo tỷ lệ',
    51:'Hai sao quay quanh khối tâm chung · Sơ đồ',
    53:'Quasar · Nguồn sáng từ vật chất bồi tụ',
    54:'Hệ minh họa · Không theo tỷ lệ hoặc dữ liệu đo',
    56:'Minh họa cụm sao cầu · Không phải ảnh quan sát',
}
COLORS=((79,145,176),(175,81,50),(232,147,66),(253,225,170))
BG=(10,18,33)


def backdrop(n,size):
    w,h=size
    Y,X=np.ogrid[:h,:w]
    v=np.exp(-8*((X/w-.53)**2+(Y/h-.40)**2))
    a=np.array(BG)+v[...,None]*np.array((10,17,27))
    im=Image.fromarray(a.astype('uint8'))
    d=ImageDraw.Draw(im)
    rng=np.random.default_rng(n)
    if n!=46:
        for x,y,b in rng.uniform((0,0,10),(w,h*.81,80),(250,3)):
            d.point((x,y),fill=(int(b*.72),int(b*.86),int(b)))
    return im


def binary_positions(theta):
    # Illustrative circular binary, in projection; heavier star has shorter track.
    return ((-.58*cos(theta),-.58*sin(theta)),(1.0*cos(theta),1.0*sin(theta)))


def glows(im, lights):
    h,w=im.height,im.width
    Y,X=np.ogrid[:h,:w]
    a=np.array(im,dtype=np.float32)
    for x,y,r,c in lights:
        q=((X-x)**2+(Y-y)**2)/max(1,r*r)
        k=.46*np.exp(-1.6*q)+.76*np.exp(-13*q)
        a+=k[...,None]*c
    return Image.fromarray(np.clip(a,0,255).astype('uint8'))


def scene(n,size):
    w,h=size
    s=min(h,w*.68)
    im=backdrop(n,size)
    d=ImageDraw.Draw(im)
    def txt(x,y,t,col=(214,231,245),a='lm',bold=False):
        d.text((w*x,h*y),t,fill=col,font=font(max(10,round(w*.020)),bold),anchor=a)
    def circle(x,y,r,c):
        d.ellipse((x-r,y-r,x+r,y+r),fill=c)
    if n==46:
        x,y,r=w*.36,h*.414,s*.324
        radii=(1,.92,.60,.225)
        for z,c in zip(radii,COLORS):
            circle(x,y,r*z,c)
        # Construction repeats a band only in depth; markers target its exposed cross-section.
        for j,((name,q),c) in enumerate(zip((('Vỏ',.96),('Manti',.77),('Lõi ngoài',.47),('Lõi trong',.12)),COLORS)):
            ty=h*(.20+.135*j)
            angle=(-.66,-.24,-.12,.85)[j]
            xx=x+r*q*cos(angle); yy=y+r*q*sin(angle)
            d.line([(xx,yy),(.765*w,ty)],fill=(174,189,201),width=max(1,w//640))
            circle(xx,yy,max(2,w*.0037),(230,238,241))
            d.rounded_rectangle((w*.775,ty-h*.012,w*.789,ty+h*.012),radius=2,fill=c)
            txt(.805,ty/h,name,bold=True)
    elif n==51:
        x,y,rx,ry=w*.49,h*.40,w*.29,h*.22
        for z,c in [(.58,(140,100,73)),(1.,(64,117,157))]:
            d.ellipse((x-rx*z,y-ry*z,x+rx*z,y+ry*z),outline=c,width=max(1,w//640))
        q=binary_positions(-.62)
        lights=[(x+rx*p[0],y+ry*p[1],s*r,c) for p,r,c in zip(q,(.119,.077),((251,169,84),(102,179,249)))]
        im=glows(im,lights);d=ImageDraw.Draw(im)
        for xx,yy,r,c in lights:
            circle(xx,yy,r*.23,tuple(min(255,j+42) for j in c))
        d.line([(x-7,y),(x+7,y)],fill=(234,244,250),width=2)
        d.line([(x,y-7),(x,y+7)],fill=(234,244,250),width=2)
        txt(.49,.48,'Khối tâm',a='mm')
        txt(.235,.69,'Sao nặng hơn',(249,181,110),a='mm')
        txt(.745,.69,'Sao nhẹ hơn',(136,200,251),a='mm')
    elif n==53:
        Y,X=np.ogrid[:h,:w]
        dx=(X-w*.435)/s; dy=(Y-h*.405)/s
        u=.966*dx-.258*dy; v=.258*dx+.966*dy
        radius=np.sqrt(u*u+(v/.25)**2)
        ring=np.exp(-((radius-.217)/.10)**2)*np.exp(-abs(v)*4)
        ring*=.71+.25*np.cos(np.arctan2(v/.25,u)-1.2)
        glare=np.exp(-(u*u+v*v)/.016)*.25
        host=np.exp(-(u*u+(v*1.75)**2)/.46)*.35
        a=np.array(im,dtype=float)+ring[...,None]*np.array((263,147,69))+glare[...,None]*np.array((226,220,210))+host[...,None]*np.array((92,70,108))
        im=Image.fromarray(np.uint8(np.clip(a,0,255)));d=ImageDraw.Draw(im)
        txt(.69,.35,'Vùng bồi tụ sáng',bold=True)
        d.line([(w*.542,h*.365),(w*.665,h*.35)],fill=(205,170,136),width=max(1,w//640))
        txt(.69,.45,'Thiên hà chủ mờ hơn',(172,186,215))
    elif n==54:
        x,y,r=w*.43,h*.33,s*.066
        companion=(w*.266,h*.49,s*.11)
        im=glows(im,[(x,y,s*.17,(87,151,253)),(*companion[:2],s*.235,(119,56,53))]);d=ImageDraw.Draw(im)
        for z,c in [(1,(202,103,71)),(.86,(218,124,83)),(.57,(231,143,96))]:
            circle(*companion[:2],companion[2]*z,c)
        for factor in (1.0,.9,.8,.69,.55,.36):
            c=tuple(round(244-factor*65*t) for t in (1,.54,.12))
            circle(x,y,r*factor,c)
        txt(.61,.31,'Sao lùn trắng',bold=True)
        d.line([(x+r*1.15,y),(w*.58,h*.31)],fill=(161,205,247),width=max(1,w//640))
        txt(.61,.435,'Tàn dư sao nhỏ, đặc',(172,195,221))
        txt(.266,.66,'Sao đồng hành minh họa',(228,170,142),a='mm')
    elif n==56:
        rng=np.random.default_rng(561)
        x,y,rad=w*.45,h*.402,s*.249
        lights=[(x,y,rad*1.41,(61,67,101)),(x,y,rad*.66,(68,57,44))]
        im=glows(im,lights);d=ImageDraw.Draw(im)
        for k in range(1800):
            theta=rng.uniform(0,tau)
            r=rad*min(1.72,rng.rayleigh(.52))
            xx=x+r*cos(theta); yy=y+.82*r*sin(theta)
            bright=int(rng.uniform(69,234))
            color=(bright,min(255,int(bright*.91)+10),min(255,int(bright*.82)+20)) if k%4==0 else (int(bright*.83),int(bright*.93),bright)
            circle(xx,yy,max(.45,s*(.0008+.0025*(k%19==0))),color)
        txt(.735,.39,'Lõi dày sao',bold=True)
        d.line([(w*.486,h*.410),(w*.710,h*.390)],fill=(137,155,186),width=max(1,w//640))
    else:
        raise ValueError(n)
    return im
