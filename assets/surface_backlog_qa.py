"""Illustrative surface compositions, not measured topography or color."""
from math import cos, sin, pi
import numpy as np
from PIL import Image, ImageDraw
from engine.canvas import font

INFO = {
    61: ("Io", "Miệng núi lửa và vật liệu núi lửa",
         "Minh họa màu và địa hình", (173, 138, 72), (63, 44, 34)),
    62: ("Callisto", "Hố va chạm và cấu trúc nhiều vòng",
         "Minh họa, không định vị Valhalla", (141, 128, 119), (56, 48, 52)),
    63: ("Triton", "Địa hình băng và các vệt tối",
         "Minh họa vệt bề mặt, không mô phỏng vòi phun", (170, 191, 195), (94, 103, 131)),
    65: ("Mặt Trăng", "Cao nguyên có hố va chạm và vùng biển tối",
         "Minh họa, không phải bản đồ địa hình", (137, 138, 143), (58, 61, 71)),
}


def relief(n, x, y):
    """Height and optional color masks; x and y are normalized design coords."""
    rng = np.random.default_rng(n)
    h = np.zeros_like(x+y)
    for k in range(1, 8):
        v = 2**(k-1)
        t, p, q = rng.uniform(0, 2*pi, 3)
        h += .033/v**.88*np.sin(v*(cos(t)*x+sin(t)*y)+p)*np.cos(v*(x*.3-y*.82)+q)
    basin = np.zeros_like(h)
    rings = np.zeros_like(h)
    if n in (61, 62, 65, 64):
        if n == 61:
            key = [(-.43,.05,.37),(.59,-.27,.23),(.96,.27,.13)]
        elif n == 62:
            key = [(-.13,-.10,.31),(.82,.36,.27),(-.91,-.29,.19)]
        elif n == 65:
            key = [(-.68,.42,.34),(-.25,-.27,.23),(.96,.32,.21)]
        else:
            key = [(0,.03,.24)]
        if n != 61:
            key += list(zip(rng.uniform(-1.3,1.3,24),rng.uniform(-.66,.79,24),rng.uniform(.036,.11,24)))
        for a,b,r in key:
            v = np.hypot(x-a,(y-b)*1.32)/r
            profile = -.61*np.exp(-v**4)+.38*np.exp(-((v-1)/.21)**2)
            h += r*.36*profile
            basin = np.maximum(basin, np.exp(-v**5)*min(1,3*r))
        if n == 62:
            z = np.hypot(x+.13,(y+.10)*1.32)/.31
            for k in (1.4,1.83,2.25): rings+=np.exp(-((z-k)/.10)**2)
            h += .038*rings
        if n == 65:
            b=np.exp(-(((x-.51)/.71)**2+((y+.14)/.48)**2)*1.7)
            basin=np.maximum(basin*.32,b)
            h*=1-.48*b
    if n==63:
        for a,b in rng.uniform((-1.2,-.8),(1.2,.8),(36,2)):
            cr=np.exp(-((x-a)**2+1.7*(y-b)**2)/.018)
            h-=.035*cr
        for a,b in [(-.48,.35),(.08,.08),(.62,-.21)]:
            dx=x-a; dy=y-b
            plume=np.exp(-((dy-dx*.48)/(.022+.10*np.maximum(0,dx)))**2)*np.exp(-np.maximum(0,dx)*4)*np.clip(dx*58,0,1)
            basin=np.maximum(basin,plume*.80)
    return h,basin,rings


def rock_scene(n,size):
    w,h=size
    xx,yy=np.meshgrid(np.linspace(-1.36,1.36,w),np.linspace(-.7,.78,h))
    k=1.0 if n!=65 else -1.0
    z,b,r=relief(n,xx,yy)
    sy,sx=np.gradient(z, yy[1,0]-yy[0,0],xx[0,1]-xx[0,0])
    light=np.clip((-.86*k*-sx-.29*-sy+.44)/np.sqrt(1+sx*sx+sy*sy),-.30,1)
    if n==61:
        # Sulfur-rich tones are illustrative, not a mineral abundance map.
        b=np.clip(b*.85+.18*np.sin(xx*7+yy*5)**2,0,1)
    if n==62: b=np.clip(b*.43-.35*r,0,1)
    c=np.asarray(INFO[n][3]); d=np.asarray(INFO[n][4])
    surface_noise = np.zeros_like(z)
    rng=np.random.default_rng(150+n)
    for g,a in ((12,11),(34,7),(109,3),(280,2)):
        seed=Image.fromarray(rng.integers(0,256,(g,g),dtype=np.uint8))
        field=np.asarray(seed.resize(size,Image.Resampling.BICUBIC),dtype=float)/127.5-1
        surface_noise+=field*a
    surf=(c+(d-c)*b[...,None])*(.57+.78*light[...,None])+surface_noise[...,None]
    if n==61:
        # One discontinuous dark flow apron, distinct from the round impact profiles.
        sx0=xx+.43
        sy0=yy-.05-.20*np.sin(4*sx0)
        apron=np.exp(-((sy0-.15*sx0)/(.028+np.maximum(0,sx0)*.12))**2)
        apron*=np.clip(sx0*12,0,1)*np.exp(-np.maximum(sx0,0)*3)
        apron*=.7+.3*np.sin(42*xx+11*yy)**2
        surf=surf*(1-apron[...,None]*.44) + apron[...,None]*np.array((78,19,7))
    vign=1-.21*(xx**2/1.86+yy**2/.62)
    surf=np.uint8(np.clip(surf*vign[...,None]*1.18,0,255))
    return Image.fromarray(surf)


def split_small(size):
    w,h=size; im=Image.new("RGB",size,(11,18,25))
    rng=np.random.default_rng(64)
    Y,X=np.ogrid[:h,:w]
    for cx,cy,r,dwarf in [(w*.275,h*.397,h*.27,True),(w*.727,h*.397,h*.283,False)]:
        x=(X-cx)/r;y=(Y-cy)/r
        m=x*x+y*y<1 if dwarf else abs(x)*.92+abs(y)*1.18<1+.024*np.sin(23*x+17*y)
        z=np.sqrt(np.maximum(0,1-x*x-y*y))
        _,b,_=relief(64,np.broadcast_to(x,size[::-1]),np.broadcast_to(y,size[::-1]))
        grain=rng.normal(0,3,(h,w)) + 6*np.cos(17*x+50*y)*np.sin(24*x-37*y)
        light=np.clip(-.62*x-.4*y+.68*z,.04,1)
        a=np.array(im); color=np.array((163,155,148) if dwarf else (130,123,115))
        rgb=color*(.33+.74*light[...,None])+grain[...,None]-38*b[...,None]
        if dwarf:
            salt=np.exp(-((x+.11)/.053)**2-((y-.12)/.035)**2)+.75*np.exp(-((x-.045)/.035)**2-((y-.18)/.022)**2)
            rgb+=104*salt[...,None]
        else:
            for i in range(140):
                u,v=rng.uniform(-.9,.9,2); q=rng.uniform(.012,.035)
                if abs(u)*.92+abs(v)*1.18+q*2<.99:
                    rr=((x-u)/q)**2+((y-v)/(q*.68))**2
                    rgb+=np.exp(-rr)[...,None]*(19 if i%2 else -26)
        a[m]=np.uint8(np.clip(rgb,0,255))[m]; im=Image.fromarray(a)
    d=ImageDraw.Draw(im)
    for x0,t in [(w*.275,'CERES'),(w*.727,'RYUGU')]:
        d.text((x0,h*.731),t,font=font(max(11,w//55),True),fill=(209,222,233),anchor='mm')
    return im


def scene(n,size):
    w,h=size
    if n==64:
        im=split_small(size)
        name='Hai vật thể nhỏ: Ceres và Ryugu'
        sub='Ceres: vùng sáng chứa muối   |   Ryugu: gờ xích đạo và nhiều tảng đá'
        note='Minh họa độc lập; không đặt cùng tỷ lệ'
    else:
        im=rock_scene(n,size);name,sub,note,*_=INFO[n]
    d=ImageDraw.Draw(im)
    # Reserve a dedicated caption block; captions do not cover the focal terrain.
    y=round(.788*h);d.rectangle((0,y,w,h),fill=(10,18,27))
    d.line((.045*w,y,.955*w,y),fill=(147,163,180),width=max(1,w//700))
    d.text((.045*w,.82*h),name,font=font(max(13,w//34),True),fill=(245,244,237))
    d.text((.045*w,.895*h),sub,font=font(max(10,w//56)),fill=(216,225,234))
    d.text((.955*w,.969*h),note,font=font(max(9,w//76)),fill=(175,194,209),anchor='rb')
    return im
