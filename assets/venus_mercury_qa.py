"""VT15: procedural Venus cloud limb, Mercury crater terrain and teaching boards.
These are original qualitative images, not NASA imagery, topographic or climate
data. Mercury and Venus temperature figures in the board are NASA summaries.
"""
from math import pi, sin, cos, hypot
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw

from engine.canvas import Stage, WHITE, ICE, font, tone
from assets.mars_vt08_qa import _quads

LABELS={
    'SC022':'Lớp mây dày che bề mặt · Minh họa, không phải ảnh quỹ đạo',
    'SC066':'Hố, vành hố và tia vật liệu va chạm · Địa hình tổng hợp',
    'SC084':'Số xấp xỉ từ NASA · Cực trị Sao Thủy và nhiệt độ bề mặt Sao Kim',
    'GFX025':'Bức xạ Mặt Trời và hồng ngoại · Sơ đồ định tính, mũi tên không theo tỷ lệ',
}
SOURCES={
    'SC022':'https://science.nasa.gov/venus/venus-facts/',
    'SC066':'https://science.nasa.gov/mercury/facts/',
    'SC084':'https://science.nasa.gov/venus/venus-facts/',
    'GFX025':'https://science.nasa.gov/climate-change/faq/what-is-the-greenhouse-effect/',
}
MERCURY_COLD=-180
MERCURY_HOT=430
VENUS_SURFACE=467


def _mix(a,b,t):
    t=np.asarray(t)[...,None]
    return np.asarray(a)*(1-t)+np.asarray(b)*t


@lru_cache(maxsize=1)
def _directions():
    rng=np.random.default_rng(6105)
    return rng.uniform(0,2*pi,(5,4,2))


def _cloud_pattern(a,b):
    scale=(9,21,41,83,193)
    total=np.zeros_like(a)
    for i,(f,row) in enumerate(zip(scale,_directions())):
        for theta,phase in row:
            total += .19*(.57**i)*np.sin(f*(a*np.cos(theta)+b*np.sin(theta))+phase)
    return total


def _leader(stage,txt,tx,ty,point,warm=False):
    w,h=stage.w,stage.h
    gx,gy=point
    x,y=tx*w,ty*h
    col=(251,206,132) if warm else (188,213,223)
    stage.draw.line((point,((gx+x)*.5,y),(x-w*.013,y)),fill=col,width=max(1,w//770))
    r=max(1,w*.0021)
    stage.draw.ellipse((gx-r,gy-r,gx+r,gy+r),fill=WHITE)
    stage.draw.text((x,y),txt,font=font(max(8,w//54),True),fill=WHITE,anchor='lm')


def venus_cloud_limb(stage):
    """Soft cloud opacity and upper-limb scattering in near-orbit framing."""
    w,h=stage.w,stage.h
    px,py,z=stage.project((-.47,-2.15,-.6))
    r=3.37*stage.scale/max(stage.near,z)
    if z<stage.near:
        return stage
    xx,yy=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
    x=(xx-px)/r; y=(py-yy)/r
    rad=np.hypot(x,y)
    dep=np.sqrt(np.maximum(0,1-rad*rad))
    lat=np.arcsin(np.clip(y,-1,1))
    lon=np.arctan2(x,dep)+.09*stage.time
    turbulence=_cloud_pattern(lon,lat)
    curls=np.sin(5*lat + 1.25*np.sin(lon*2.4+lat*.41) + .44*turbulence)
    fine=np.sin(17*lat+3.0*np.sin(lon*2.9-2.2*lat)+.38*np.sin(lon*12.7+lat*22))
    cloud=np.clip(.58+.141*curls+.12*fine+.152*turbulence,0,1)
    angle=np.maximum(-.53*x+.63*y+.56*dep,0)
    energy=.37+.63*angle**.58
    deck=_mix((124,80,53),(249,220,173),cloud)*energy[...,None]
    rim=np.exp(-np.maximum(1-rad,0)/.026)*np.clip(angle,.25,1)
    deck=_mix(deck,(255,229,180),rim*.31)
    space=np.asarray(stage.image)
    glow=np.exp(-np.maximum(rad-1,0)/.026)*np.clip(angle+.37,0,1)*.73
    space=_mix(space,(234,153,74),glow)
    alpha=np.clip((1-rad)*r+.6,0,1)
    stage.image.paste(Image.fromarray(np.uint8(np.clip(_mix(space,deck,alpha),0,255))))
    if w>=600 and .25<px/w<.66:
        stage.draw.text((w*.072,h*.103),'Sao Kim · Nhìn từ phía trên lớp mây',
                        font=font(max(10,w//46),True),fill=WHITE)
        if h*.08 < py-r < h*.72:
            _leader(stage,'Viền khí quyển',.70,.258,(px+r*.55,py-r*.84),warm=True)
        _leader(stage,'Đỉnh mây',.718,.510,(px+r*.39,py-r*.57),warm=True)
    return stage


def _mercury_relief(x,z):
    y=-.76+.077*np.sin(.83*x+.97*z)+.054*np.cos(x*2.1-z*1.03)
    bright=np.zeros(np.broadcast_shapes(np.shape(x),np.shape(z)))
    events=((-.73,-1.08,1.55,.52),(2.22,-4.89,1.27,.41),(-3.05,-4.16,1.31,.40),
            (.62,-5.33,.60,.21),(-1.91,1.80,.41,.19),(2.46,-.68,.37,.15),
            (.69,1.92,.52,.22),(3.42,-2.22,.47,.19),(-2.44,-.02,.30,.12),
            (-2.71,-8.33,1.55,.41),(4.02,-7.47,.90,.34))
    for h,(a,b,r,d) in enumerate(events):
        xx,zz=x-a,z-b
        angle=np.arctan2(zz,xx)
        q=np.hypot(xx,zz)/r*(1+.030*np.sin(6*angle+h)+.017*np.sin(11*angle-.5*h))
        bowl=-d*np.maximum(1-q**2,0)**1.43
        rim=(d*.32)*np.exp(-((q-1)/(.146+.009*np.sin(h)))**2)
        ejecta=d*.13*np.exp(-((q-1.16)/.35)**2)
        y+=bowl+rim+ejecta
        if h in (0,2,4):
            bright+=.22*np.exp(-((q-1.5)/.80)**2)*(.52+.48*np.cos(24*angle+h+.6*np.sin(6*angle)))**5*(q>=.95)
    sand=.008*np.sin(x*8+z*4.91)*np.cos(z*7.5-x*2)+.004*np.sin(z*16+x*17.4)
    return y+sand,bright


def mercury_crater_stage(stage):
    x=np.unique(np.concatenate((np.linspace(-14,14,107),np.linspace(-4,4,116))))
    z=np.unique(np.concatenate((np.linspace(-16,5.68,100),np.linspace(-4,3.3,87))))
    xx,zz=np.meshgrid(x,z)
    y,rays=_mercury_relief(xx,zz)
    dz,dx=np.gradient(y,z,x)
    raw=np.maximum(0,(.73*dx+.425*dz+.534)/np.sqrt(1+dx*dx+dz*dz))
    # Shadow ray on the same local solid: a bright crater rim can block the
    # low sun and shadow adjacent surfaces. No fog or cloud layer.
    shadow=np.ones_like(y)
    for step in (.15,.28,.45,.71,1.02,1.51,2.08):
        alt,_=_mercury_relief(xx-.837*step,zz-.488*step)
        shadow=np.minimum(shadow,np.clip((y+.617*step-alt)*89+.78,0,1))
    gravel=.024*np.sin(43*xx-24*zz)+.017*np.cos(22*xx+39*zz)
    t=np.clip(.43+.12*np.sin(xx*3.8)*np.cos(zz*2.76)+.07*np.sin(17*zz-11*xx)+gravel+rays,0,1)
    rgb=_mix((65,61,60),(205,194,172),t)*(.20+.88*raw*shadow)[...,None]
    pts=np.stack((xx,y,zz),axis=-1)
    _quads(stage,pts,np.uint8(np.clip(rgb,0,255)))
    rng=np.random.default_rng(6641)
    for a,b,s in zip(rng.uniform(-5.,5.,250),rng.uniform(-8.,5.35,250),rng.uniform(.020,.112,250)):
        e,_=_mercury_relief(a,b)
        px=[(a+s*cos(t),float(e)+.015,b+.74*s*sin(t)) for t in np.linspace(0,2*pi,7,endpoint=False)]
        top=(a-.17*s,float(e)+.45*s,b-.12*s)
        for i in range(len(px)):
            stage.poly((px[i],px[(i+1)%len(px)],top),tone((119,113,105),.52+.35*sin(i*.82+.14)))
    stage.finish()
    if stage.w>=640:
        stage.draw.text((stage.w*.074,stage.h*.101),'Địa hình va chạm · Sao Thủy',
                        font=font(max(10,stage.w//46),True),fill=WHITE)
        a,b=1.06,-1.67
        e,_=_mercury_relief(a,b)
        u,v,z=stage.project((a,float(e)+.01,b))
        if 0.23<u/stage.w<.65 and .24<v/stage.h<.77:
            _leader(stage,'Tia vật liệu bật ra',.71,.312,(u,v))
    return stage


def _type(stage,text,x,y,frac=.023,color=WHITE,bold=False,anchor='lm'):
    stage.draw.text((x*stage.w,y*stage.h),text,
                    font=font(max(7,round(stage.w*frac)),bold),fill=color,anchor=anchor)


def _panel(stage):
    w,h=stage.w,stage.h
    s=stage.draw
    s.rounded_rectangle((w*.048,h*.073,w*.95,h*.779),radius=max(4,w//65),fill=(17,32,52),
                       outline=(49,72,95),width=max(1,w//650))
    return s


def _wave_arrow(stage,a,b,color,wave=False,width=None):
    ax,ay=a; bx,by=b
    w,h=stage.w,stage.h
    p0=np.array((ax*w,ay*h)); p1=np.array((bx*w,by*h))
    v=p1-p0
    uv=v/np.linalg.norm(v)
    n=np.array((-uv[1],uv[0]))
    count=64 if wave else 2
    t=np.linspace(0,1,count)
    opts=p0+v*t[:,None]
    if wave:
        opts+=n[None,:]*np.sin(2*pi*3*t[:,None])*(w*.0048)
    head=max(4.,w*.0112)
    pen=stage.draw
    pen.line([tuple(pt) for pt in opts],fill=color,width=width or max(1,w//310))
    pen.polygon((tuple(p1),tuple(p1-head*uv+.58*head*n),tuple(p1-head*uv-.58*head*n)),fill=color)


def greenhouse(stage):
    # One optical-path board, not a budget/scaled model. Atmospheric emission
    # has both up/down components; greenhouse gases do not act as mirrors.
    w,h=stage.w,stage.h
    _panel(stage)
    p=stage.draw
    _type(stage,'Năng lượng đi đâu?',.075,.133,.035,bold=True)
    _type(stage,'Không gian',.080,.269,.020,(151,181,211),bold=True)
    p.rounded_rectangle((w*.075,h*.359,w*.926,h*.51),
                        radius=max(3,w//110),fill=(60,79,107),outline=(88,111,140),width=max(1,w//950))
    _type(stage,'Khí nhà kính',.088,.423,.024,bold=True)
    _type(stage,'Hấp thụ và phát hồng ngoại',.868,.432,.020,(231,240,248),anchor='rm')
    p.rounded_rectangle((w*.075,h*.641,w*.926,h*.729),
                        radius=max(2,w//120),fill=(96,57,43),outline=(149,99,65),width=max(1,w//950))
    _type(stage,'Bề mặt ấm lên và phát hồng ngoại',.50,.688,.023,bold=True,anchor='mm')
    solar=(255,208,111); ir=(244,125,114)
    _wave_arrow(stage,(.325,.211),(.376,.634),solar)
    _wave_arrow(stage,(.504,.637),(.504,.497),ir,wave=True)
    _wave_arrow(stage,(.563,.365),(.563,.210),ir,wave=True)
    _wave_arrow(stage,(.622,.511),(.622,.637),ir,wave=True)
    _type(stage,'Ánh sáng Mặt Trời',.279,.222,.019,solar,anchor='rm')
    _type(stage,'Phát lên không gian',.594,.255,.019,ir)
    _type(stage,'Phát xuống bề mặt',.651,.570,.019,ir)
    # The examples above depict an interaction. Some thermal wavelengths
    # can escape directly; this faint path is not dimensioned quantitatively.
    _wave_arrow(stage,(.896,.637),(.896,.242),(253,168,153),wave=True,width=max(1,w//780))
    _type(stage,'Một phần thoát thẳng',.869,.310,.015,(249,193,186),anchor='rm')
    return stage


def temperature_board(stage):
    w,h=stage.w,stage.h
    p=_panel(stage)
    _type(stage,'Gần Mặt Trời hơn chưa chắc nóng hơn',.075,.136,.034,bold=True)
    _type(stage,'Nhiệt độ bề mặt (°C)',.079,.225,.020,(176,203,231))
    xmin,xmax=.31,.905
    vmin,vmax=-200,500
    x=lambda k: w*(xmin+(xmax-xmin)*(k-vmin)/(vmax-vmin))
    axis=h*.322
    p.line((x(vmin),axis,x(vmax),axis),fill=(93,118,143),width=max(1,w//640))
    for k in range(vmin,vmax+1,100):
        xx=x(k)
        p.line((xx,axis-h*.012,xx,h*.633),fill=(58,80,105),width=max(1,w//980))
        _type(stage,f'{k:+d}' if k else '0',xx/w,.283,.016,(192,208,226),anchor='mm')
    merc_y,venus_y=.425,.572
    _type(stage,'Sao Thủy',.075,merc_y,.024,bold=True)
    _type(stage,'Cực trị ngày và đêm',.075,merc_y+.048,.017,(177,200,225))
    _type(stage,'Sao Kim',.075,venus_y,.024,bold=True)
    _type(stage,'Nhiệt độ xấp xỉ',.075,venus_y+.048,.017,(177,200,225))
    p.line((x(MERCURY_COLD),h*merc_y,x(MERCURY_HOT),h*merc_y),fill=(144,158,190),width=max(2,w//210))
    for value,color in ((MERCURY_COLD,(110,187,235)),(MERCURY_HOT,(242,149,95))):
        dx=x(value);dy=h*merc_y
        r=max(2,w*.0056)
        p.ellipse((dx-r,dy-r,dx+r,dy+r),fill=color)
        _type(stage,f'{value:+d}°',dx/w,merc_y-.050,.020,color,bold=True,anchor='mm')
    dx,dy=x(VENUS_SURFACE),h*venus_y
    r=max(3,w*.0084)
    p.ellipse((dx-r,dy-r,dx+r,dy+r),fill=(246,180,100))
    _type(stage,f'{VENUS_SURFACE}°',dx/w,venus_y+.049,.020,(255,195,124),bold=True,anchor='mm')
    _type(stage,'Sao Kim: khí quyển dày, giàu CO₂, gây hiệu ứng nhà kính rất mạnh.',
          .075,.712,.019,(241,212,167))
    return stage


def diagram_stage(size,time=.4):
    return greenhouse(Stage(size,seed=2515,backdrop='board',time=time))


def embed_greenhouse(board):
    """Let existing Board callers use the improved artwork in any safe rect."""
    source=diagram_stage((720,405)).image.crop((34,27,687,317))
    bw,bh=max(1,round(board.w)),max(1,round(board.h))
    source.thumbnail((bw,bh),Image.Resampling.LANCZOS)
    board.image.paste(source,(round(board.x+(bw-source.width)/2),
                              round(board.y+(bh-source.height)/2)))
