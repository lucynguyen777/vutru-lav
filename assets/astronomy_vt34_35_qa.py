"""Original astronomy teaching assets: clouds, Proxima b, a hypothetical
candidate, a receive-only radio telescope, and simulated signal review."""
from functools import lru_cache
from math import pi, cos, sin

import numpy as np
from PIL import Image, ImageDraw

from engine.canvas import Stage, Prop, WHITE, ICE, GOLD, font, tone


LABELS={
    'SC067':'Dải mây và xoáy khí trên Sao Mộc · Minh họa, không phải ảnh Juno',
    'SC083':'Phổ thời gian–tần số mô phỏng · Một vệt hẹp không chứng minh có sự sống',
    'PL023':'Ngoại hành tinh đã phát hiện · Màu và địa hình chưa được chụp trực tiếp',
    'PL024':'Hành tinh giả thuyết · Chưa phát hiện, vị trí và hình dạng chưa xác định',
    'EQ012':'Kính thu vô tuyến minh họa · Không phải bản sao một đài quan sát',
}
SOURCES={
    'SC067':'https://science.nasa.gov/jupiter/jupiter-facts/',
    'SC083':'https://www.nature.com/articles/s41550-021-01508-8',
    'PL023':'https://www.eso.org/public/news/eso1629/',
    'PL024':'https://science.nasa.gov/solar-system/planet-x/',
    'EQ012':'https://www.seti.org/about/faq/',
}
PROXIMA_CATALOG='https://science.nasa.gov/exoplanet-catalog/proxima-centauri-b/'
PROXIMA_PERIOD=11.2
PROXIMA_DISTANCE=.04856
REFLECTOR_CURVATURE=.385
FEED_FOCUS=1./(4*REFLECTOR_CURVATURE)


def _mix(a,b,f):
    f=np.asarray(f)[...,None]
    return np.asarray(a)*(1-f)+np.asarray(b)*f


def _text(s,txt,x,y,f=.020,color=WHITE,bold=False,anchor='lm'):
    s.draw.text((x*s.w,y*s.h),txt,font=font(max(7,round(s.w*f)),bold),fill=color,anchor=anchor)


def _box(s,rect,fill=(18,33,55)):
    a,b,c,d=rect
    s.draw.rounded_rectangle((s.w*a,s.h*b,s.w*c,s.h*d),radius=max(3,s.w//87),
                fill=fill,outline=(49,77,103),width=max(1,s.w//690))


def _leader(s,txt,x,y,pt,col=ICE,f=.020):
    x1,y1=pt; x2,y2=x*s.w,y*s.h
    end=(x2-s.w*.012,y2)
    s.draw.line((pt,((x1+x2)*.5,y2),end),fill=col,width=max(1,s.w//830))
    r=max(1,s.w*.0022)
    s.draw.ellipse((x1-r,y1-r,x1+r,y1+r),fill=WHITE)
    _text(s,txt,x,y,f,col,True)


@lru_cache(maxsize=3)
def _vectors(seed):
    rng=np.random.default_rng(seed)
    return rng.uniform(0,2*pi,(5,4,2))


def _turbulence(u,v,seed):
    field=np.zeros_like(u)
    for i,(freq,row) in enumerate(zip((7.4,15.1,31,74,163),_vectors(seed))):
        for a,b in row:
            field += .20*(.47**i)*np.sin(freq*(u*cos(a)+v*sin(a))+b)
    return field


def draw_jovian_clouds(s):
    w,h=s.w,s.h
    cx,cy,z=s.project((-.49,-1.87,-.48))
    if z<s.near:
        return s
    r=s.scale*3.52/z
    sy,sx=np.mgrid[:h,:w].astype(np.float32)
    u=(sx-cx)/r; v=(cy-sy)/r
    rv=np.hypot(u,v)
    depth=np.sqrt(np.maximum(1.-rv**2,0.))
    lat=np.arcsin(np.clip(v,-1,1))
    lon=np.arctan2(u,depth)+s.time*.045
    gust=_turbulence(lon,lat,6705)
    y=lat+.040*np.sin(4.2*lon+.9*gust)+.046*gust
    # Annular local swirl smoothly advects the contours rather than stamping
    # a colored disk. Position/time and color are illustrative, not Juno data.
    storm_x=lon-.27; storm_y=lat-.51
    a,b=storm_x/.30,storm_y/.135
    radius=np.hypot(a,b)
    ang=np.arctan2(b,a)+.99*np.exp(-(radius/.82)**2)
    twist=np.exp(-(radius/1.31)**6)
    ym=y*(1-twist)+(.51+.135*radius*np.sin(ang))*twist
    stripes=.42+.153*np.sin(18.3*ym+.78*np.sin(4.*lon)-.61)+.124*np.sin(40*ym+.65*gust)
    strands=.048*np.sin(83*ym-3.4*lon+gust*8)+.08*gust
    tone0=np.clip(stripes+strands,.025,.985)
    rgb=_mix((120,76,66),(247,229,188),tone0)
    hot=(.45+.32*np.sin(11*radius+ang+.8*gust))*np.exp(-(radius/.91)**5)
    rgb=_mix(rgb,(206,115,81),np.clip(hot,0,.71))
    shaded=.075+.925*np.maximum(-.55*u+.41*v+.714*depth,0)**.70
    rgb*=shaded[...,None]
    glow=np.exp(-np.maximum(rv-1,0)/.024)*np.clip(shaded,.13,1)*(rv>=1)
    old=_mix(np.asarray(s.image),(212,145,104),glow*.64)
    aa=np.clip((1-rv)*r+.60,0,1)
    s.image.paste(Image.fromarray(np.uint8(np.clip(_mix(old,rgb,aa),0,255))))
    if w>=620:
        _text(s,'Nhìn từ trên đỉnh mây',.06,.095,.030,bold=True)
        if .09<cx/w<.72 and 0<cy/h<1.6:
            _leader(s,'Xoáy khí quyển',.70,.333,(cx+r*.24,cy-r*.482),(247,181,139),.020)
            _leader(s,'Các dải mây',.73,.530,(cx+r*.46,cy-r*.26),ICE,.020)
    return s


def proxima_prop(prop):
    stage=prop.stage
    x,y,z=stage.project(prop.point((0,0,0)))
    if z>stage.near:
        stage.queue.append((z,_rock_proxima,(stage.image,x,y,stage.scale*1.08*prop.scale/z,stage.time)))


def _proxima_star(stage,cx,cy,r,time):
    w,h=stage.w,stage.h
    yy,xx=np.mgrid[:h,:w].astype(np.float32)
    x=(xx-cx)/r; y=(yy-cy)/r
    rr=np.hypot(x,y)
    lum=np.exp(-np.maximum(rr-1,0)*.85)
    glow=np.exp(-np.maximum(rr-1,0)*.285)
    old=np.asarray(stage.image)
    old=np.uint8(np.clip(old+lum[...,None]*np.array((110,22,5))+glow[...,None]*np.array((23,4,1)),0,255))
    fine=.70+.14*_turbulence(x+.03*time,y,3512)+.08*np.sin(3*x+4*y+time) + .095*np.maximum(1-rr*rr,0)
    fire=_mix((163,24,8),(255,208,135),np.clip(fine,0,1))
    rr0=np.clip((1-rr)*r+.58,0,1)
    stage.image.paste(Image.fromarray(np.uint8(np.clip(_mix(old,fire,rr0),0,255))))


def proxima_stage(size,time):
    w,h=size
    stage=Stage(size,seed=3511,backdrop='space',time=time)
    _proxima_star(stage,w*.135,h*.29,h*.080,time)
    p=stage.draw
    x0,y0=w*.323,h*.455
    # Sizes and separation purposely compressed to make both visible.
    _rock_proxima(stage.image,x0,y0,h*.226,time)
    _box(stage,(.542,.181,.941,.703))
    _text(stage,'PHÁT HIỆN QUA VẬN TỐC XUYÊN TÂM',.563,.238,.0145,ICE,True)
    _text(stage,'Một vòng quanh sao',.568,.331,.021,(169,197,222))
    _text(stage,f'{PROXIMA_PERIOD:.1f} ngày Trái Đất'.replace('.',','),.568,.386,.026,WHITE,True)
    p.line((w*.568,h*.446,w*.911,h*.446),fill=(60,82,111),width=max(1,w//820))
    _text(stage,'Bán trục lớn quỹ đạo xấp xỉ',.568,.500,.020,(169,197,222))
    _text(stage,f'{PROXIMA_DISTANCE:.3f} AU'.replace('.',','),.568,.556,.026,WHITE,True)
    _text(stage,'Số liệu quỹ đạo: NASA Science',.568,.646,.016,ICE)
    _text(stage,'Hình minh họa; không theo tỷ lệ.',.073,.73,.017,(169,197,222))
    return stage


def draw_unknown_disc(im,cx,cy,r):
    # Deliberately unresolved dashed mask, not even a visible-light concept.
    d=ImageDraw.Draw(im)
    tint=(71,91,137)
    d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(20,27,52))
    for j in range(0,360,12):
        d.arc((cx-r,cy-r,cx+r,cy+r),j,j+7,fill=tint,width=max(1,im.width//650))


def world_hypothetical(p):
    s=p.stage
    x,y,z=s.project(p.point((0,0,0)))
    if s.near<z<s.far:
        s.queue.append((z,draw_unknown_disc,(s.image,x,y,s.scale*p.scale/z)))


def unknown_stage(size,time):
    w,h=size
    stage=Stage(size,seed=2450,backdrop='space',time=time)
    draw_unknown_disc(stage.image,w*.302,h*.420,h*.251)
    _text(stage,'?',.302,.428,.121,(170,195,228),True,'mm')
    _box(stage,(.537,.197,.939,.683))
    _text(stage,'CHƯA ĐƯỢC PHÁT HIỆN',.560,.263,.021,(246,190,128),True)
    _text(stage,'Một giả thuyết về Hệ Mặt Trời xa.',.560,.349,.018,WHITE)
    _text(stage,'Các quỹ đạo xa có thể gợi ý',.560,.443,.017,(173,204,231))
    _text(stage,'câu hỏi, không thay cho ảnh phát hiện.',.560,.491,.017,(173,204,231))
    _text(stage,'Không khẳng định vị trí hoặc kích thước.',.560,.602,.016,(177,203,225))
    return stage


def _rock_proxima(im,cx,cy,r,t):
    r=max(1,r)
    l,rim=max(0,int(cx-r-1)),min(im.width,int(cx+r+2))
    top,b=max(0,int(cy-r-1)),min(im.height,int(cy+r+2))
    if l>=rim or top>=b:
        return
    yy,xx=np.mgrid[top:b,l:rim].astype(np.float32)
    u=(xx-cx)/r; v=(cy-yy)/r
    rad=np.hypot(u,v)
    q=np.sqrt(np.maximum(1-rad*rad,0))
    lon=np.arctan2(u,q)+.14*np.sin(.81*t)
    lat=np.arcsin(np.clip(v,-1,1))
    dust=_turbulence(lon,lat,3511)
    exposed=np.sin(lon*6+lat*10+1.4*np.sin(lon*2.6))*dust
    y=.52+.49*dust+.094*np.sin(lon*10+lat*13)+.13*exposed
    for i,(a,c,s) in enumerate(((-.47,.20,.135),(.20,.22,.172),(.26,-.42,.09),(-.29,-.35,.087))):
        rr=np.hypot(lon-a,lat-c)/s
        rr*=1+.054*np.cos(4*np.arctan2(lat-c,lon-a)+i)
        y+=.112*np.exp(-((rr-1)/.14)**2)-.19*np.maximum(1-rr*rr,0)
    shade=.115+.885*np.maximum(-.71*u+.28*v+.64*q,0)**.73
    rgb=_mix((52,30,39),(230,159,111),np.clip(y,0,1))*shade[...,None]
    alpha=np.clip((1-rad)*r+.55,0,1)
    im.paste(Image.fromarray(np.uint8(np.clip(rgb,0,255))),(l,top),Image.fromarray(np.uint8(alpha*255)))


def _dish_point(a,b,c):
    # Tilt around x; used both for the mesh and the annotation.
    return (a,b*.67+c*.743+.66,-b*.743+c*.67)


def draw_radio_dish(p):
    # Smooth parabolic reflector facing obliquely upward, receiver and yoke.
    # Platform dimensions are artistic; no station location inferred.
    point=_dish_point
    edge=.82
    circles=[]
    for r in (.05,.17,.30,.44,.56,.67,edge):
        z=r*r*REFLECTOR_CURVATURE
        circles.append([point(r*cos(t),r*sin(t),z) for t in np.linspace(0,2*pi,64,endpoint=False)])
    # Panel boundaries are radial, not a solid capped disc.
    for j,(a,b) in enumerate(zip(circles,circles[1:])):
        for i in range(64):
            k=(i+1)%64
            light=.72+.19*sin(i*pi/32+.64)+.05*cos(i*.37)
            p.poly((a[i],a[k],b[k],b[i]),tone((185,212,227),light))
    for j in (1,3,5,6):
        row=circles[j]
        p.line((*row,row[0]),(150,182,200) if j<6 else (223,233,239),3 if j==6 else 1)
    for i in range(0,64,7):
        p.line([a[i] for a in circles],(130,161,180),1)
    p.box((0,-.52,0),(.68,.16,.62),(75,100,126))
    p.box((0,-.24,0),(.25,.49,.24),(119,151,173))
    for side in (-1,1):
        q=side*.38
        p.line([(0,-.08,0),(q,.11,-.35),(q,.44,-.28)],(120,157,181),5)
        p.line([(q,.17,-.37),point(side*.52,0.,.044)],(167,186,201),3)
    # Feed remains at the marked focus; three fine braces distinguish it
    # from a laser beam or a dish that transmits.
    feed=point(0,0,FEED_FOCUS)
    p.box(feed,(.097,.13,.088),(222,161,83))
    for a in (.12,2.22,4.31):
        p.line((point(.73*cos(a),.73*sin(a),.205),feed),(225,192,147),2)


def radio_stage(size,time):
    w,h=size
    stage=Stage(size,eye=(2.84,1.92,6.42),target=(.39,.36,-.80),fov=34,
                seed=3512,backdrop='space',time=time)
    # A small invented array emphasizes multiple collecting apertures.
    props=[Prop(stage,center,scale) for center,scale in
           (((-1.28,.05,.75),1.25),((.93,.13,-1.47),.80),((2.0,.14,-3.08),.62))]
    for prop in props:
        draw_radio_dish(prop)
    ground = [(x,-.614,-.82) for x in np.linspace(-3.4,3.4,28)]
    stage.line(ground,(56,74,98),1)
    stage.finish()
    if w>=580:
        _text(stage,'Cụm kính thu vô tuyến thụ động',.061,.118,.031,bold=True)
        r2=.22**2+.34**2
        a,b,_=stage.project(props[1].point(_dish_point(.22,-.34,REFLECTOR_CURVATURE*r2)))
        _leader(stage,'Mặt phản xạ parabol',.69,.267,(a,b),ICE,.019)
        a,b,_=stage.project(props[1].point(_dish_point(0,0,FEED_FOCUS)))
        if a/w<.66 and .16<b/h<.70:
            _leader(stage,'Bộ thu ở tiêu điểm',.66,.635,(a,b),(239,182,115),.019)
        _text(stage,'Không phải bố trí một đài thật.',.56,.754,.016,(157,196,225))
    return stage


@lru_cache(maxsize=8)
def _spectrum(panel):
    rng=np.random.default_rng(3450+panel)
    h,w=110,129
    yy,xx=np.mgrid[:h,:w]
    sky=rng.random((h,w))*.31+.14
    spectral=.052*np.cos(xx*.17)**2+.033*np.sin(yy*.55+xx*.11)
    base=sky+spectral
    # Both directions share a narrow, drifting example line. Other example
    # lines/noise differ; these are synthetic pixels, not BLC1 measurements.
    locus=(w*.37+yy*.27+.026*(yy-52)**2/26)
    width=1.06 if panel==0 else .91
    narrow=np.exp(-((xx-locus)/width)**2)*(0.67+.13*np.cos(yy*.17))
    other=np.exp(-((xx-(101-yy*.14+panel*8))/1.7)**2)*(.08+.06*np.cos(yy*.13+.64*panel))
    result=np.clip(base+other+narrow,0,1)
    return result


def _signal_panel(stage,index,rect):
    a,b,c,d=rect
    w,h=stage.w,stage.h
    x0,y0,x1,y1=round(a*w),round(b*h),round(c*w),round(d*h)
    field=_spectrum(index)
    shadow=_mix((15,22,50),(49,131,163),np.clip(field*1.42,0,1))
    thermal=_mix(shadow,(249,198,107),np.clip((field-.63)*2.75,0,1))
    img=Image.fromarray(np.uint8(np.clip(thermal,0,255)))
    stage.image.paste(img.resize((x1-x0,y1-y0),Image.Resampling.BILINEAR),(x0,y0))
    stage.draw.rectangle((x0,y0,x1,y1),outline=(70,105,133),width=max(1,w//1050))
    yy=.49
    px=x0+(x1-x0)*(.37+yy*110*.27/129+.026*(yy*110-52)**2/(26*129))
    py=y0+(y1-y0)*yy
    r=max(2,w*.005)
    stage.draw.arc((px-r*2,py-r*2,px+r*2,py+r*2),42,316,fill=(245,198,111),width=max(1,w//920))


def analysis_room(stage):
    _box(stage,(.044,.065,.953,.777))
    _text(stage,'Một vệt lặp lại ở cả hai hướng quan sát',.070,.128,.031,bold=True)
    _text(stage,'Về phía mục tiêu',.145,.206,.020,WHITE,True)
    _text(stage,'Đổi hướng để đối chiếu',.559,.206,.020,WHITE,True)
    _signal_panel(stage,0,(.145,.248,.475,.566))
    _signal_panel(stage,1,(.559,.248,.889,.566))
    _text(stage,'Thời gian ↓',.131,.355,.014,ICE,anchor='rm')
    _text(stage,'Kênh tần số',.475,.602,.014,ICE,anchor='rm')
    _text(stage,'Kênh tần số',.889,.602,.014,ICE,anchor='rm')
    _text(stage,'Vệt hẹp giống nhau → cần kiểm tra nhiễu vô tuyến.',.070,.677,.020,(249,195,121),True)
    _text(stage,'Một dấu hiệu để rà soát, không đủ để kết luận nguồn phát.',.070,.722,.018,(175,204,231))
    return stage
