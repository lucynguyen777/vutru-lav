"""Procedural still illustrations, intentionally not observational imagery."""
import numpy as np
from PIL import Image, ImageDraw
from engine.canvas import font

INFO = {
    3: ("Sao khối lượng lớn", "Ví dụ sao nóng sáng xanh trắng; không phải mọi giai đoạn tiến hóa"),
    13: ("Cụm sao", "Một cụm dày và một cụm thưa trong bố cục so sánh"),
    16: ("Cụm thiên hà", "Nhiều thiên hà trong cùng một hệ hấp dẫn"),
    21: ("Tiền sao", "Lỗ hổng phía trên và dưới đĩa bụi, nhìn gần cạnh"),
    22: ("Sao lùn nâu", "Dải mây minh họa, không lấy màu từ phép đo"),
}


def dust(rng, size):
    out = np.zeros(size[::-1], dtype=float)
    for b, a in ((9,.40),(22,.29),(55,.17),(124,.09)):
        base = Image.fromarray(rng.integers(0,256,(b,b),dtype=np.uint8))
        out += a * (np.asarray(base.resize(size,Image.Resampling.BICUBIC))/255.-.5)
    return out


def scene(n,size):
    w,h=size
    rng=np.random.default_rng(n+440)
    x,y=np.meshgrid(np.linspace(-w/h/2,w/h/2,w),np.linspace(-.5,.5,h))
    f=dust(rng,size)
    cloud=np.exp(-((x+.32+y*.6)**2*2.2+(y+.14)**2*3)) * (.17+f)**2
    a=np.zeros((h,w,3),dtype=float)+[5,9,17]+cloud[...,None]*[112,135,193]
    def add(b,c):
        a[:]+=b[...,None]*np.asarray(c)
    def star(sx,sy,r,amp=1,warm=False):
        rgb=(243,205,153) if warm else (169,210,252)
        span = 28*r
        ix = np.searchsorted(x[0], (sx-span, sx+span))
        iy = np.searchsorted(y[:,0], (sy-span, sy+span))
        patch = np.s_[iy[0]:iy[1],ix[0]:ix[1]]
        k=np.hypot(x[patch]-sx,y[patch]-sy)
        a[patch] += (amp*(.77*np.exp(-(k/r)**2)+.23*np.exp(-k/(4*r))))[...,None]*rgb
    if n==3:
        u,v=x-.18,y+.109
        rr=np.hypot(u,v)
        rad=.235
        mu=np.sqrt(np.clip(1-(rr/rad)**2,0,1))
        edge=np.clip((rad-rr)*h,0,1)
        grain=1+1.62*f+.055*np.sin(121*u+36*f)*np.cos(108*v+38*f)
        glow=np.exp(-rr*7.3)
        add(glow,(43,86,160))
        add(edge*(.46+.52*mu)*grain,(116,185,251))
        add(np.exp(-((u+.055)**2*9+(v+.035)**2*18))*edge*mu,(58,64,80))
        for j in range(11):
            t=j*2*np.pi/11
            add(.10*np.exp(-abs(rr-rad)*26)*np.clip(np.cos(np.arctan2(v,u)*3+t),0,1)**8,(21,48,100))
    elif n==13:
        add(.38*np.exp(-3.4*np.hypot(x+.42,y+.105)/.29),(55,65,111))
        for center,tight,count in [(-.43,.137,570),(.43,.245,103)]:
            for j in range(count):
                u,v=rng.normal(0,1,2)*tight
                v*=.70
                if abs(u)<.36 and -.33<v<.285:
                    star(center+u,v-.115,rng.uniform(.0012,.0038),rng.uniform(.16,.93),j%4==0)
    elif n==16:
        for i in range(28):
            u,v=rng.normal(.012,.34),rng.normal(-.1,.18)
            if abs(u)>.76 or not -.402<v<.28: continue
            t=rng.uniform(-np.pi,np.pi)
            d1=(x-u)*np.cos(t)+(y-v)*np.sin(t)
            d2=(y-v)*np.cos(t)-(x-u)*np.sin(t)
            s=(.12 if i==3 else rng.uniform(.020,.068))
            ratio=rng.uniform(.32,.78)
            q=np.hypot(d1,d2/ratio)/s
            phi=np.arctan2(d2/ratio,d1)
            rgb=(224,176,120) if i%3 else (118,181,241)
            if i%4==0:
                disk=(.53+.47*np.cos(phi*2+6*q)**5)*np.exp(-q*1.45)*(q<2)
            else:
                disk=.65*np.exp(-(q*1.74)**1.45)
            add(disk,rgb)
            add(np.exp(-(q*3.5)**2),(132,118,93))
    elif n==21:
        u,v=x+.06,y+.09
        k=np.abs(v);theta=np.arctan2(v,u)
        # Scattered cavity walls separate from the dark edge-on disk.
        width=.035+.72*k
        wisps=np.clip(.61+2.0*f+.2*np.cos(14*theta+21*k),0,1.2)
        lobes=np.exp(-((np.abs(u)-width)/(.061+.09*k))**2)*np.exp(-4*k)*np.clip(k*42,0,1)
        add(.88*lobes*(v<0)*wisps,(74,162,233))
        add(.95*lobes*(v>=0)*wisps,(230,119,73))
        lane=np.exp(-((v+.014*np.sin(9*u))/(.010+.036*np.exp(-u*u*22)))**2)*np.exp(-u*u*47)
        a*=1-.84*lane[...,None]
        add(np.exp(-(u*u*1510+v*v*1800))*.55,(245,135,64))
    else:
        u,v=x-.10,y+.09
        rr=np.hypot(u,v)
        rad=.239
        z=np.sqrt(np.clip(1-(rr/rad)**2,0,1))
        facing=np.clip(.42-.63*u/rad-.26*v/rad+.38*z,.09,1)
        band=.56+.16*np.sin((v+.54*u*u)*107+24*f)+.1*np.sin(176*v+37*f)
        edge=np.clip((rad-rr)*h,0,1)
        add(np.exp(-abs(rr-rad)*47)*.25,(109,48,27))
        add(edge*facing*np.clip(band+f,.26,1),(242,155,92))
    for j in range(55):
        sx,sy=rng.uniform((-.84,-.48),(.84,.322))
        if n in (3,22) and np.hypot(sx-(.18 if n==3 else .10),sy+.10)<.25: continue
        star(sx,sy,rng.uniform(.0008,.0022),rng.uniform(.18,.62),j%5==0)
    im=Image.fromarray(np.uint8(np.clip(a,0,255)))
    d=ImageDraw.Draw(im)
    d.rectangle((0,round(h*.825),w,h),fill=(9,15,24))
    d.line((.045*w,.825*h,.955*w,.825*h),fill=(116,139,163),width=1)
    title,sub=INFO[n]
    d.text((.045*w,.85*h),title,font=font(max(12,w//34),True),fill=(245,246,248))
    d.text((.045*w,.919*h),sub,font=font(max(8,w//60)),fill=(218,227,235))
    if n==13:
        for u,label in ((.263,"CỤM DÀY"),(.742,"CỤM THƯA")):
            d.text((u*w,.762*h),label,font=font(max(9,w//69),True),fill=(191,209,222),anchor="mm")
    d.text((.955*w,.977*h),"Minh họa, không cùng tỷ lệ",font=font(max(7,w//82)),fill=(160,181,201),anchor="rb")
    return im
