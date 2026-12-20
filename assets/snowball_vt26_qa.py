"""Cryogenian and ice teaching assets. Synthesized art, not climate proxy data,
a paleogeographic map, a snow growth forecast, or a fossil photo."""
from functools import lru_cache
from math import pi, cos, sin

import numpy as np
from PIL import Image

from engine.canvas import Stage, Prop, WHITE, ICE, font, tone

LABELS={
    'SC031':'Giả thuyết Trái Đất tuyết cầu · Không phải bản đồ băng cổ',
    'FX016':'Tinh thể nước đá có sáu nhánh · Tăng trưởng minh họa',
    'GEO031':'Đá có vết xước băng hà · Mẫu mô phỏng, không phải mẫu thực địa',
    'GFX027':'Bản đồ nhiệt định tính · Không có số đo nhiệt hay niên đại',
}
SOURCES={
    'SC031':'https://pubmed.ncbi.nlm.nih.gov/9721097/',
    'FX016':'https://www.its.caltech.edu/~atomic/snowcrystals/faqs/faqs.htm',
    'GEO031':'https://www.nps.gov/articles/glacialstriations.htm',
    'GFX027':'https://science.nasa.gov/earth/earth-observatory/earths-albedo-in-decline-5484/',
}


def _mix(a,b,f):
    f=np.asarray(f)[...,None]
    return np.asarray(a)*(1-f)+np.asarray(b)*f


def _text(s,txt,x,y,f=.021,color=WHITE,bold=False,anchor='lm'):
    s.draw.text((x*s.w,y*s.h),txt,font=font(max(7,round(s.w*f)),bold),
                fill=color,anchor=anchor)


def _box(s,rect):
    a,b,c,d=rect
    s.draw.rounded_rectangle((s.w*a,s.h*b,s.w*c,s.h*d),radius=max(3,s.w//82),
                fill=(18,32,51),outline=(52,77,102),width=max(1,s.w//690))


def _leader(s,txt,x,y,q,frac=.021):
    gx,gy=q; x0,y0=x*s.w,y*s.h
    s.draw.line(((gx,gy),((gx+x0)/2,y0),(x0-s.w*.011,y0)),fill=(158,196,216),width=max(1,s.w//810))
    r=max(1,s.w*.0022)
    s.draw.ellipse((gx-r,gy-r,gx+r,gy+r),fill=WHITE)
    _text(s,txt,x,y,frac,bold=True)


@lru_cache(maxsize=4)
def _cloud_vectors(seed):
    rng=np.random.default_rng(seed)
    vectors=rng.normal(size=(24,3))
    vectors/=np.linalg.norm(vectors,axis=1,keepdims=True)
    return vectors,rng.uniform(0,2*pi,24)


def _grain(x,y,z,seed):
    p,phases=_cloud_vectors(seed)
    out=np.zeros_like(x)
    for k,f in enumerate((4.2,10.,24.1,56.6,127.,255.)):
        for i in range(4):
            idx=4*k+i
            a,b,c=p[idx]*f
            out+=.268*(.50**k)*np.sin(a*x+b*y+c*z+phases[idx])
    return out


def _glaciated_globe(im,x0,y0,radius,phase,partial=False):
    l=max(0,int(x0-radius*1.2)); r=min(im.width,int(x0+radius*1.2)+1)
    t=max(0,int(y0-radius*1.2)); b=min(im.height,int(y0+radius*1.2)+1)
    if l>=r or t>=b:
        return
    yy,xx=np.mgrid[t:b,l:r].astype(np.float32)
    u=(xx-x0)/radius;v=(y0-yy)/radius
    rr=np.hypot(u,v)
    zz=np.sqrt(np.maximum(0,1-rr**2))
    tilt=.25
    rot=.19*np.sin(.8*phase)
    lat=v*np.cos(tilt)+zz*np.sin(tilt)
    q=zz*np.cos(tilt)-v*np.sin(tilt)
    x=u*np.cos(rot)+q*np.sin(rot)
    z=q*np.cos(rot)-u*np.sin(rot)
    rough=_grain(x,lat,z,3105)
    fine=_grain(x,lat,z,3160)
    dlat=np.arcsin(np.clip(lat,-1,1))
    lon=np.arctan2(x,z)
    # No present-day continental mask is used; the albedo pattern is art.
    lead=np.sin(18*lon+12*dlat+.88*rough+1.4*np.sin(4*lon+3*lat))
    split=np.exp(-np.abs(lead)*20)*.15
    ice=np.clip(.66+.29*rough+.105*fine+.066*np.sin(6*lon+7*dlat)-split,0,1)
    col=_mix((73,119,157),(234,243,246),ice)
    if partial:
        ice_edge=np.clip((abs(dlat)-.255+.19*rough)*12.5+.34,0,1)
        col=_mix((43,87,128),col,ice_edge)
    sun=np.maximum(0,-.43*u+.41*v+.80*zz)
    col*=(.16+.84*sun**.65)[...,None]
    air=(np.exp(-np.maximum(rr-1,0)/.029)*np.clip(sun,0,1))*(rr>=1)*.37
    old=np.asarray(im.crop((l,t,r,b)))
    old=_mix(old,(113,177,230),air)
    alpha=np.clip((1-rr)*radius+.60,0,1)
    im.paste(Image.fromarray(np.uint8(np.clip(_mix(old,col,alpha),0,255))),(l,t))


def snowball_scene(stage):
    w,h=stage.w,stage.h
    cx,cy,dep=stage.project((-1.10,.05,0))
    if dep>stage.near:
        _glaciated_globe(stage.image,cx,cy,stage.scale*1.68/dep,stage.time)
    _box(stage,(.591,.184,.934,.684))
    _text(stage,'Kịch bản băng phủ rộng',.612,.239,.022,bold=True)
    _text(stage,'Không dùng bản đồ châu lục hiện đại.',.612,.314,.0165,ICE)
    _text(stage,'Băng phản xạ nhiều ánh sáng hơn.',.612,.375,.017,WHITE)
    _text(stage,'Mức độ phủ băng vẫn được tranh luận.',.612,.435,.0162,ICE)
    # A small alternate state illustrates uncertainty rather than modelling
    # the geography of Earth at a particular Cryogenian date.
    _glaciated_globe(stage.image,w*.675,h*.55,h*.063,stage.time,partial=True)
    _text(stage,'Kịch bản có vùng biển hở',.725,.549,.0139,WHITE,bold=True)
    _text(stage,'Hình minh họa',.725,.594,.0137,ICE)
    return stage


def flake_segments(time):
    """Return sixfold-symmetric 3D path segments grown from a seed."""
    t=min(1,max(0,float(time)))
    extent=.185+.85*(1-(1-t)**1.25)
    segments=[]
    for k in range(6):
        theta=pi*k/3
        u=np.array([cos(theta),0.,sin(theta)])
        segments.append((np.zeros(3),extent*u,'trunk'))
        for j,d in enumerate((.23,.35,.48,.59,.69,.79,.88)):
            growth=np.clip((extent-d)/.28,0,1)
            if not growth:
                continue
            for sgn in (-1,1):
                a=theta+sgn*pi/3
                direction=np.array([cos(a),0.,sin(a)])
                width=(.224-.111*d)*growth*(1+.11*np.sin(j*1.81))
                origin=d*u
                edge=origin+width*direction
                segments.append((origin,edge,'major'))
                for eu in (.45,.73):
                    anchor=origin+eu*width*direction
                    for ds in (-1,1):
                        b=a+ds*pi/3
                        branch=np.array([cos(b),0.,sin(b)])
                        segments.append((anchor,anchor+.075*growth*(1-eu*.42)*branch,'minor'))
    return segments


def draw_ice_crystal(p):
    for a,b,tag in flake_segments(p.time):
        c={'trunk':(197,234,247),'major':(141,207,236),'minor':(101,175,214)}[tag]
        edge={'trunk':6,'major':3,'minor':1}[tag]
        p.line((a,b),tone(c,.56),edge+3)
        p.line((a+.007,b+.007),c,edge)
    hexagon=[(.116*cos(k*pi/3),.002,.116*sin(k*pi/3)) for k in range(6)]
    p.poly(hexagon,(135,209,235),outline=(219,241,248))


def crystal_stage(size,time):
    s=Stage(size,eye=(0,4.65,.05),target=(.355,0,0),up=(0,0,-1),fov=33,
            seed=2616,backdrop='board',time=time)
    p=Prop(s,(-.29,0,0),.985)
    draw_ice_crystal(p)
    s.finish()
    _text(s,'Một dạng tinh thể sáu nhánh',.591,.266,.0205,bold=True)
    _text(s,'Mô hình tăng trưởng từ tâm',.599,.347,.020,ICE)
    _text(s,'Không phải mọi tinh thể đều giống nhau.',.591,.432,.015,WHITE)
    _text(s,'Tốc độ trong hình được rút gọn.',.599,.495,.016,ICE)
    return s


def _top(x,z):
    return .415+.034*np.sin(2.5*x+.9*z)+.036*np.cos(4.9*z+x*1.15)+.017*np.sin(8*z-3.6*x)


def _rockmask(x,z):
    return (abs(x+.014*np.sin(13*z))/1.59)**7+(abs(z-.022*np.sin(15*x))/.89)**6<1.


def draw_striated_rock(p):
    # Deterministic, sectioned specimen. Lines follow smoothed rock top.
    xs=np.linspace(-1.62,1.62,43)
    zs=np.linspace(-.905,.905,27)
    rng=np.random.default_rng(2631)
    q=[[(x,float(_top(x,z)),z) for x in xs] for z in zs]
    valid=np.asarray([[_rockmask(x,z) for x in xs] for z in zs],bool)
    cells=valid[:-1,:-1]&valid[1:,:-1]&valid[:-1,1:]&valid[1:,1:]
    for j in range(len(zs)-1):
        for i in range(len(xs)-1):
            a,b=xs[i:i+2];c,d=zs[j:j+2]
            if not cells[j,i]:
                continue
            idx=[(j,i),(j,i+1),(j+1,i+1),(j+1,i)]
            vertices=[q[ii][kk] for ii,kk in idx]
            tint=.78+.10*np.sin(i*.76+j*.32)+.06*rng.random()
            p.poly(vertices,tone((172,162,149),tint))
            for k,(dj,di) in enumerate(((-1,0),(0,1),(1,0),(0,-1))):
                r,c=j+dj,i+di
                if 0<=r<cells.shape[0] and 0<=c<cells.shape[1] and cells[r,c]:
                    continue
                start,end=vertices[k],vertices[(k+1)%4]
                p.poly((start,end,(end[0]*.93,-.54+.035*cos(i*.44),end[2]*.91),
                        (start[0]*.93,-.54+.035*cos(i*.44),start[2]*.91)),
                       tone((118,109,101),.79+.09*sin(k+i*.19)))
    for i,k in enumerate(np.linspace(-.77,.78,27)):
        k+=rng.normal(0,.019)
        points=[]; lighten=[]
        for x in np.linspace(-1.61,1.61,125):
            z=k+.16*x+.018*np.sin(2.7*x+i*.46)+.007*np.cos(9*x+i*.37)
            e=float(_top(x,z))
            if _rockmask(x,z) and abs(z)<.817 and max(-1.48,-1.42-i*.018)<x<min(1.46,1.52-i*.018):
                points.append((x,e+.020,z))
                lighten.append((x,float(_top(x,z-.016))+.023,z-.016))
        if len(points)>1:
            c=tone((66,61,59),rng.uniform(.91,1.27))
            p.line(points,c,2 if i%5 else 3)
            p.line(lighten,(175,173,159),1)
    for i in range(225):
        x,z=rng.uniform(-1.54,1.54),rng.uniform(-.83,.83)
        if _rockmask(x,z):
            p.dot((x,float(_top(x,z))+.008,z),rng.uniform(.003,.014),tone((111,103,94),rng.uniform(.71,1.18)))


def rock_stage(size,time):
    s=Stage(size,eye=(2.62,3.40,5.26),target=(.38,-.09,0),fov=36,seed=2631,
            backdrop='lab',time=time)
    p=Prop(s,(-.32,0,0),.98)
    draw_striated_rock(p)
    for j in range(10):
        x=-1.07+j*.10
        c=(207,219,224) if j%2 else (61,85,108)
        p.poly(((x,-.52,1.17),(x+.1,-.52,1.17),(x+.1,-.52,1.35),(x,-.52,1.35)),c)
    s.finish()
    if s.w>=560:
        for j in (0,5,10):
            px,py,_=s.project(p.point((-1.07+.1*j,-.52,1.17)))
            s.draw.text((px,py-6),str(j),font=font(max(8,s.w//74),True),fill=WHITE,anchor='ms')
        _text(s,'Thước của mẫu mô phỏng (cm)',.068,.739,.015,ICE)
        a,b,q=s.project(p.point((.54,float(_top(.54,.28))+.02,.28)))
        _leader(s,'Các vết xước gần song song',.665,.246,(a,b),frac=.018)
    return s


def chill_field(lats,periods):
    """Dimensionless educational coldness, no paleotemperatures or dates."""
    latitude=np.asarray(lats,dtype=float)
    u=np.asarray(periods,dtype=float)
    ramp=np.exp(-((u-.53)/.255)**4)
    polar=.24+.55*np.abs(np.sin(latitude*pi/180))**.94
    return np.clip(.14+polar*.53+.50*ramp-.13*(u>.8)*((u-.80)/.20),0,1)


def heat_stage(s):
    w,h=s.w,s.h
    _box(s,(.048,.070,.952,.779))
    _text(s,'Kịch bản khí hậu theo vĩ độ và giai đoạn',.074,.131,.032,bold=True)
    _text(s,'Vĩ độ',.074,.218,.020,ICE)
    xs,ys=.171,.268
    xa,ya=.913,.584
    lx,ty,rx,by=round(w*xs),round(h*ys),round(w*xa),round(h*ya)
    latitude=np.linspace(90,-90,by-ty)[:,None]
    step=np.linspace(0,1,rx-lx)[None,:]
    cold=chill_field(latitude,step)
    tint=np.uint8(_mix((224,165,110),(76,134,194),cold))
    s.image.paste(Image.fromarray(tint),(lx,ty))
    for v,term in ((90,'90° B'),(45,'45° B'),(0,'0°'),(-45,'45° N'),(-90,'90° N')):
        pos=ys+(ya-ys)*(90-v)/180
        s.draw.line((w*xs,pos*h,w*xa,pos*h),fill=(130,155,172),width=1)
        _text(s,term,.151,pos,.015,ICE,anchor='rm')
    for i,text in enumerate(('Trước khi băng lan','Băng lan rộng','Giai đoạn ấm lên')):
        pos=xs+(i+.5)*(xa-xs)/3
        _text(s,text,pos,.623,.018,WHITE,bold=True,anchor='mm')
        if i:
            px=w*(xs+i*(xa-xs)/3)
            s.draw.line((px,ty,px,by),fill=(214,227,236),width=max(1,w//940))
    left,right=int(w*.56),int(w*.795)
    strip=np.uint8(_mix((224,165,110),(76,134,194),np.linspace(0,1,right-left)[None,:]))
    s.image.paste(Image.fromarray(np.repeat(strip,max(3,int(h*.022)),axis=0)),(left,int(h*.688)))
    _text(s,'Tương đối ấm',left/w-.013,.700,.013,ICE,anchor='rm')
    _text(s,'Tương đối lạnh',right/w+.013,.700,.013,ICE)
    _text(s,'Băng tăng → phản xạ tăng → bề mặt dễ lạnh thêm.',.074,.746,.017,WHITE)
    return s


def standalone(key,size,time):
    if key=='FX016':
        return crystal_stage(size,time)
    if key=='GEO031':
        return rock_stage(size,time)
    if key=='GFX027':
        return heat_stage(Stage(size,seed=2627,backdrop='board',time=time))
    raise ValueError(key)


def embed_heat(board):
    original=standalone('GFX027',(730,420),.4).image.crop((34,27,697,327))
    w,h=max(1,round(board.w)),max(1,round(board.h))
    original.thumbnail((w,h),Image.Resampling.LANCZOS)
    board.image.paste(original,(round(board.x+(w-original.width)/2),round(board.y+(h-original.height)/2)))
