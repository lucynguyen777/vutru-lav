"""VT10: CPU-only lensing exercises; textures and source positions are synthetic."""
from functools import lru_cache

import numpy as np
from PIL import Image, ImageDraw

from engine.canvas import Stage, font

LABELS = {
    'CAM029': 'Hai góc của cùng sơ đồ đường tia · Không theo tỷ lệ',
    'SC008': 'Cụm thiên hà minh họa · Không phải ảnh quan sát',
    'SC055': 'Minh họa thấu kính cụm · Không khớp dữ liệu một cụm thật',
    'FX018': 'So sánh định tính · Cùng nguồn nền và góc nhìn',
}
COOL = (139,214,255)
GOLD = (255,193,119)


def _grid(width,height):
    yy,xx=np.mgrid[:height,:width].astype(np.float32)
    return (xx-(width-1)/2)/(height/2), (yy-(height-1)/2)/(height/2)


def lens_coordinates(x,y,strength,core=.096):
    """Circular softened lens: dimensionless coordinates, not observed masses."""
    scale=1-strength**2/(x*x+y*y+core**2)
    return x*scale,y*scale


def _profile(x,y,cx,cy,sx,sy,angle,knots=0):
    a,b = x-cx,y-cy
    cu,su=np.cos(angle),np.sin(angle)
    u,v=(cu*a+su*b)/sx,(-su*a+cu*b)/sy
    r=np.sqrt(u*u+v*v)
    out=.73*np.exp(-.78*r**1.3)+.27*np.exp(-7*r*r)
    if knots:
        wave=.48+.52*np.cos(1.5*np.arctan2(v,u)+4*r)
        out*=1.-knots*wave*np.minimum(1,r)
    return out


@lru_cache(maxsize=5)
def _cluster(width,height,seed):
    x,y=_grid(width,height)
    rng=np.random.default_rng(seed)
    canvas=np.zeros((height,width,3),dtype=np.float32)
    for row in ((-.14,-.08,.095,.066,.6,207),(.10,.10,.072,.051,-.5,170),
                (-.36,.16,.067,.049,-.9,155),(.35,-.32,.060,.038,.6,174)):
        cx,cy,sx,sy,angle,m=row
        c=_profile(x,y,cx,cy,sx,sy,angle)
        canvas+=c[...,None]*np.array([m,m*.79,m*.57],dtype=np.float32)
    for i in range(63):
        cx,cy=rng.normal(0.,[.84,.49]) if i<29 else rng.uniform([-2.25,-1],[2.25,1])
        sx=rng.uniform(.018,.065)*(0.58 if i>29 else 1.0)
        sy=sx*rng.uniform(.44,.85)
        angle=rng.uniform(-np.pi,np.pi)
        power=rng.uniform(29,119)*(0.52 if i>29 else 1.0)
        c=_profile(x,y,cx,cy,sx,sy,angle,knots=.16 if i%6==0 else 0.)
        col=np.array([1,.78,.56] if i%7 else [.66,.81,1.],dtype=np.float32)
        canvas+=power*c[...,None]*col
    for i,(fx,fy) in enumerate(zip(rng.integers(width,size=240),rng.integers(height,size=240))):
        canvas[fy,fx]+=rng.uniform(5,34)*(1.6 if i%52==0 else 1.0)
    p=np.exp(-1.17*(x*x+y*y))
    return canvas + (p*.75 + .25)[...,None]*np.array([11,13,25],dtype=np.float32)


def _source_image(x,y,strength,offset=0):
    u,v=lens_coordinates(x,y,strength)
    sky=np.zeros((*x.shape,3),dtype=np.float32)
    for cx,cy,sx,sy,theta,power,col in (
            (.076+offset,.084,.045,.027,-.79,254,[.36,.79,1.]),
            (-.168-offset*.20,.089,.036,.023,.40,222,[1.,.42,.39]),
            (-.145,-.223,.053,.023,-.1,217,[.42,.69,1.]),
            (.208,-.285,.022,.015,.54,160,[.51,.94,1.])):
        f=_profile(u,v,cx,cy,sx,sy,theta,knots=.25)
        sky+=power*f[...,None]*np.array(col,dtype=np.float32)
    return sky


def _rgba(rgb):
    return Image.fromarray(np.clip(rgb,0.,255.).astype(np.uint8))


def _label(d,xy,words,size,fill=COOL,anchor='la'):
    d.text(xy,words,fill=fill,font=font(size,True),anchor=anchor)


def _diagram(width,height,offset):
    x,y=_grid(width,height)
    bg=np.full((height,width,3), (9,18,33), dtype=np.float32)
    # Both panes have one identical field of background sources.
    sizes=(.0,.54)
    out=[]
    for strength in sizes:
        pane=_rgba(bg+_source_image(x,y,strength,offset))
        d=ImageDraw.Draw(pane)
        cx=(width-1)/2
        cy=(height-1)/2
        w,h=width*.017,height*.027
        d.line((cx-w,cy,cx+w,cy),fill=(121,102,133),width=1)
        d.line((cx,cy-h,cx,cy+h),fill=(121,102,133),width=1)
        out.append(pane)
    return out


def comparison_panels(size,time):
    """Two actual camera projections of the same illustrative lens geometry."""
    width,height=size
    target=(0.,0.,0.)
    t=float(np.clip(time,0.,1.))
    source=(-2.3,.17,0.)
    observer=(2.3,0.,0.)
    palette=((142,217,252), (255,186,103))
    for idx,(tag,view) in enumerate((('Nhìn ngang',(-.25,2.2,7.9)),
                                    ('Góc xiên',(-2.+.45*t,3.9,7.15)))):
        stage=Stage(size,eye=view,target=target,seed=369,time=t,backdrop='space')
        angles=np.linspace(0,np.pi*2,75)
        stage.line([(0.,.88*np.cos(q),.88*np.sin(q)) for q in angles],(65,123,166),2)
        stage.line([source,observer],(77,89,119),1)
        for i,path in enumerate(((0.,.62,.75),(0.,-.66,-.72))):
            stage.line([source,path,observer],palette[i],3)
        for pos,col,r in ((source,COOL,6),((0,0,0),GOLD,9),(observer,(219,239,248),6)):
            p=stage.project(pos)
            if p is not None:
                x,y=p[:2]
                stage.draw.ellipse((x-r,y-r,x+r,y+r),fill=col)
        _label(stage.draw,(20,17),tag,27)
        yield stage.finish()


def _camera_card():
    im=Image.new('RGB',(1280,720),(10,19,35))
    d=ImageDraw.Draw(im)
    _label(d,(52,34),'Cùng đường tia, hai góc quan sát',44,(231,242,255))
    _label(d,(52,99),'Mô hình minh họa mặt phẳng thấu kính mỏng; không phải quỹ đạo đo.',24)
    return im,d


def lensing_image(key,size,time=.4):
    bw,bh=1280,720
    max_offset=.043
    t=float(np.clip(time,0.,1.))
    offset=max_offset*(t-.4)
    if key=='CAM029':
        im,d=_camera_card()
        for i,pane in enumerate(comparison_panels((564,381),t)):
            x,y=55+607*i,150
            im.paste(pane,(x,y))
            d.rounded_rectangle((x-1,y-1,x+564,y+381),radius=7,outline=(72,114,161),width=2)
        _label(d,(55,548),'Lam: nguồn nền',23,COOL)
        _label(d,(441,548),'Vàng: tâm thấu kính',23,GOLD)
        _label(d,(853,548),'Trắng: người quan sát',23,(231,242,255))
    elif key=='FX018':
        im=Image.new('RGB',(bw,bh),(10,19,35))
        d=ImageDraw.Draw(im)
        _label(d,(51,31),'Ánh sáng bị bẻ cong như thế nào?',43,(231,242,255))
        _label(d,(51,94),'Hai khung giữ nguyên nguồn phía sau; chỉ đổi tác động thấu kính.',25)
        panel_w,panel_h=564,379
        for i,(tile,tag) in enumerate(zip(_diagram(panel_w,panel_h,offset),
                ('Không áp dụng thấu kính','Có thấu kính hấp dẫn'))):
            x,y=55+607*i,150
            im.paste(tile,(x,y))
            d.rounded_rectangle((x-1,y-1,x+panel_w,y+panel_h),radius=7,outline=(72,114,161),width=2)
            _label(d,(x+15,y+17),tag,27,GOLD if i else COOL)
        _label(d,(57,547),'Dấu +: tâm mô hình, không phải thiên thể phát sáng.',22)
    else:
        width,height=bw,587
        x,y=_grid(width,height)
        is_lens=key=='SC055'
        field=_cluster(width,height,622 if is_lens else 511).copy()
        if is_lens:
            field+=_source_image(x,y,.58,offset)
        im=Image.new('RGB',(bw,bh),(10,19,35))
        im.paste(_rgba(field),(0,0))
        d=ImageDraw.Draw(im)
        if is_lens:
            _label(d,(52,54),'Cung sáng từ thiên hà nền',30)
            d.line((296,95,420,152,577,172),fill=COOL,width=2)
            d.ellipse((573,168,581,176),fill=COOL)
            _label(d,(840,449),'Cụm tiền cảnh',30,GOLD)
            d.line((828,465,762,416,672,333),fill=GOLD,width=2)
        else:
            _label(d,(53,53),'Các thiên hà tập trung gần nhau',29,GOLD)
            d.line((328,101,489,134,559,261),fill=GOLD,width=2)
            d.ellipse((555,257,563,265),fill=GOLD)
    return im if size==(bw,bh) else im.resize(size, Image.Resampling.LANCZOS)
