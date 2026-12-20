"""Civil astronomical photometry assets: illustrative optics and simulated flux.

No recording, flight hardware drawings, or NASA images are reproduced. The
graphic uses a numerical integral over a circular stellar disk with linear limb
darkening and a single illustrative opaque disk crossing it.
"""
from functools import lru_cache
from math import pi, cos, sin, sqrt

import numpy as np
from PIL import Image

from engine.canvas import Stage, Prop, ICE, WHITE, GOLD, font, tone
from assets.space_gear_qa import ring


LABELS={
    'EQ014':'Máy quang trắc minh họa · Không phải bản vẽ thiết bị TESS',
    'GFX009':'Dữ liệu mô phỏng · Trục thời gian và độ sáng tương đối',
    'SC086':'Cùng một lần quá cảnh minh họa · Hình học và độ sáng được đồng bộ',
}
SOURCES=(
    'https://science.nasa.gov/exoplanets/whats-a-transit/',
    'https://science.nasa.gov/exoplanets/tess-spacecraft/cameras/',
    'https://science.nasa.gov/citizen-science/exoplanet-watch/how-to-contribute/how-to-analyze-your-data/',
)
P=.124
B=.42
V=.352
LIMB=.56
OUTER_CONTACT=sqrt((1+P)**2-B**2)/V
INNER_CONTACT=sqrt((1-P)**2-B**2)/V
FAR=4.2
PALE=(195,214,230)
CURVE=(125,218,235)
SAMPLES=(216,172,127)
GRID=(54,76,103)


@lru_cache(maxsize=2)
def _annuli(limb):
    n=768
    r=(np.arange(n,dtype=float)+.5)/n
    i=(1-limb)+limb*np.sqrt(1-r*r)
    weight=r*i
    return r,weight,float(weight.sum())


def flux_model(hours,*,k=P,b=B,limb=LIMB):
    """Relative bolometric-like display brightness, not a fit to a star."""
    t=np.asarray(hours,dtype=float)
    shape=t.shape
    d=np.hypot(V*t.reshape(-1),b)
    r,wt,denom=_annuli(limb)
    # At center (d=0), use the limiting covered part of the annulus.
    dd=np.maximum(d[:,None],1e-12)
    cos_theta=(r*r+dd*dd-k*k)/(2*r*dd)
    angle=np.arccos(np.clip(cos_theta,-1,1))/pi
    if not k:
        angle.fill(0)
    out=np.clip(1-np.sum(angle*wt,axis=1)/denom,0,1)
    return out.reshape(shape)


@lru_cache(maxsize=1)
def _series():
    time=np.linspace(-FAR,FAR,230)
    y=100*flux_model(time)
    tx=np.linspace(-FAR,FAR,39)
    no=np.random.default_rng(25).normal(0,.065,tx.shape)
    return time,y,tx,100*flux_model(tx)+no


def _text(stage,s,x,y,frac=.02,*,fill=WHITE,bold=False,anchor='lm'):
    stage.draw.text((stage.w*x,stage.h*y),s,font=font(max(7,round(stage.w*frac)),bold),fill=fill,anchor=anchor)


def _box(stage,xy,color=(15,30,48)):
    w,h=stage.w,stage.h
    x1,y1,x2,y2=xy
    stage.draw.rounded_rectangle((w*x1,h*y1,w*x2,h*y2),radius=max(3,w//85),
                        fill=color,outline=(57,78,102),width=max(1,w//700))


def _curve(stage,bounds,*,compact=False,active=None,legend=True):
    x1,y1,x2,y2=bounds
    w,h=stage.w,stage.h
    pen=stage.draw
    x=lambda u:(x1+(x2-x1)*(u+FAR)/(2*FAR))*w
    y=lambda f:(y2-(y2-y1)*(f-97.9)/2.34)*h
    fsize=.016 if not compact else .013
    for value in (98,99,100):
        py=y(value)
        pen.line((x(-FAR),py,x(FAR),py),fill=GRID)
        _text(stage,f'{value}%',x1-(.015 if compact else .017),py/h,fsize,fill=PALE,anchor='rm')
    for marker in (-4,-2,0,2,4):
        px=x(marker)
        pen.line((px,y(97.9),px,y(100.20)),fill=GRID)
        _text(stage,('+' if marker>0 else '')+str(marker),px/w,y2+.032,fsize,fill=PALE,anchor='mm')
    pen.line((x(-FAR),y(97.9),x(FAR),y(97.9)),fill=PALE)
    for contact in (-OUTER_CONTACT,OUTER_CONTACT):
        k=x(contact)
        for a in range(int(y(100.22)),int(y(97.9)),max(4,h//40)):
            pen.line((k,a,k,min(int(y(97.9)),a+max(3,h//77))),fill=(131,113,96),width=1)
    tt,flux,tx,synthetic=_series()
    pen.line(list(zip(x(tt),y(flux))),fill=CURVE,width=max(2,w//415),joint='curve')
    if not compact:
        for p,q in zip(tx,synthetic):
            r=max(1.3,w*.00215)
            px,py=x(p),y(q)
            pen.ellipse((px-r,py-r,px+r,py+r),fill=SAMPLES)
        mid=y(100*float(flux_model(0.)))
        pen.line((x(.263),y(100),x(.263),mid),fill=(221,159,101),width=max(1,w//720))
        for cap in (y(100),mid):
            pen.line((x(.19),cap,x(.34),cap),fill=(221,159,101),width=max(1,w//720))
        depth=100*(1-float(flux_model(0.)))
        _text(stage,f'Sụt ~{depth:.2f}%'.replace('.',','),x(.45)/w,(mid+y(100))/(2*h),
              .019,fill=(245,184,120),bold=True)
    if active is not None:
        px=x(active)
        val=y(100*float(flux_model(active)))
        pen.line((px,y(100.24),px,y(97.9)),fill=(241,164,99),width=max(1,w//760))
        r=max(2,w*.005)
        pen.ellipse((px-r,val-r,px+r,val+r),fill=(255,201,119),outline=WHITE,width=max(1,w//950))
    _text(stage,'Giờ so với giữa quá cảnh',x2,y2+.065,fsize,fill=PALE,anchor='rm')
    if legend:
        items=((.115,'••  Mẫu mô phỏng',SAMPLES),(.38,'—  Đường mô hình',CURVE),
               (.66,'┆  Bắt đầu / kết thúc',PALE))
        for xx,txt,c in items:
            _text(stage,txt,xx,.724,.017,fill=c)
    return stage


def curve_stage(stage):
    _box(stage,(.043,.061,.952,.780))
    _text(stage,'Độ sáng giảm khi hành tinh đi qua đĩa sao',.074,.121,.031,bold=True)
    _text(stage,'Độ sáng tương đối (%)',.074,.198,.018,fill=PALE)
    return _curve(stage,(.132,.260,.91,.622))


def _disc(stage,cx,cy,r,active):
    im=stage.image;w,h=im.size
    pad=r*1.34
    l=max(0,int(cx-pad)); b=min(w,int(cx+pad)+1); t=max(0,int(cy-pad)); d=min(h,int(cy+pad)+1)
    yy,xx=np.mgrid[t:d,l:b].astype(np.float32)
    u=(xx-cx)/r; v=(yy-cy)/r
    rr=np.hypot(u,v)
    mu=np.sqrt(np.maximum(0,1-rr**2))
    intensity=(1-LIMB)+LIMB*mu
    pattern=.009*np.sin(19*u+23*v+.9*np.sin(17*v))+.006*np.cos(52*u-38*v)
    for a,y0,r0,q in ((-.56,.34,.15,.054),(.24,-.23,.19,.038),(.53,.12,.097,.041),
                       (-.10,-.51,.13,.038),(.05,.46,.16,.026)):
        pattern-=q*np.exp(-((u-a)**2+(v-y0)**2)/r0**2)
    colors=np.array([255,208,117])*(intensity+pattern)[...,None]+np.array((0.,8.,9.))
    old=np.asarray(im.crop((l,t,b,d)),float)
    halo=np.exp(-np.maximum(rr-1,0)/.08)*np.clip(rr,0,1)
    old=np.uint8(np.clip(old+halo[...,None]*np.array((106,52,12)),0,255))
    alpha=np.clip((1-rr)*r+.55,0,1)[...,None]
    rgb=np.uint8(np.clip((1-alpha)*old+alpha*colors,0,255))
    im.paste(Image.fromarray(rgb),(l,t))
    # Render a continuous sky-plane motion corresponding to flux_model().
    px=cx+r*V*active; py=cy+r*B
    pr=P*r
    stage.draw.ellipse((px-pr,py-pr,px+pr,py+pr),fill=(10,16,27),outline=(67,83,101),width=max(1,w//1080))
    return px,py


def compare_stage(stage):
    w,h=stage.w,stage.h
    _box(stage,(.047,.15,.484,.731))
    _box(stage,(.516,.15,.953,.731))
    _text(stage,'Cùng một lần hành tinh đi ngang qua sao',.052,.085,.028,bold=True)
    _text(stage,'Nhìn từ phía người quan sát',.069,.202,.019,fill=PALE,bold=True)
    _text(stage,'Độ sáng tương đối của sao',.535,.202,.019,fill=PALE,bold=True)
    active=-FAR+2*FAR*min(1,max(0,stage.time))
    cx=w*.263;cy=h*.43;r=h*.159
    b=cy+B*r
    # Paint the transit chord before replacing stellar pixels.
    stage.draw.line((w*.096,b,w*.438,b),fill=(79,101,128),width=max(1,w//1100))
    _disc(stage,cx,cy,r,active)
    _curve(stage,(.587,.303,.921,.596),compact=True,active=active,legend=False)
    _text(stage,'Góc nhìn chiếu lên bầu trời',.069,.675,.016,fill=PALE)
    now=100*float(flux_model(active))
    _text(stage,f'Chỉ báo cam: {now:.2f}%'.replace('.',','),.534,.700,.015,fill=(246,182,128))
    _text(stage,'Hình học và độ sáng đều là mô phỏng, không đại diện một hệ sao cụ thể.',
          .052,.773,.017,fill=PALE)
    return stage


def _cage_section(p,xa,xb,r0,r1):
    a=list(ring((xa,0,0),r0,axis=0,segments=48))
    b=list(ring((xb,0,0),r1,axis=0,segments=48))
    for i in range(len(a)):
        # Opening reveals the lens axis for the cutaway lesson.
        theta=(i+.5)*2*pi/len(a)
        if cos(theta)>.15 and sin(theta)>-.58:
            continue
        j=(i+1)%len(a)
        shade=.78+.17*(sin(theta+.58))
        p.poly((a[i],a[j],b[j],b[i]),tone((115,156,175),shade))


def _annular_support(p,x,inner,outer,col):
    rings=[list(ring((x,0.,0.),r,axis=0,segments=48)) for r in (inner,outer)]
    for i in range(len(rings[0])):
        j=(i+1)%len(rings[0])
        tone0=.76+.22*sin(i*2*pi/48+.23)
        p.poly((rings[1][i],rings[1][j],rings[0][j],rings[0][i]),tone(col,tone0))
    for row in rings:
        p.line([*row,row[0]],tone(col,1.12),2)


def draw_photometer(p):
    """Stylized educational cutaway, not an instrument build specification."""
    support=(155,189,207)
    for x0,x1,y,z in ((-1.42,1.46,-.72,-.57),(-1.42,1.46,-.72,.57)):
        p.box(((x0+x1)*.5,y,z),(x1-x0,.078,.09),(72,108,135))
    for x0 in (-1.30,.06,1.37):
        for z in (-.56,.56):
            p.box((x0,-.60,z),(.13,.26,.09),(98,135,152))
        p.box((x0,-.79,0),(.21,.072,1.37),(90,129,153))
    for xa,xb,r0,r1 in ((-1.51,-1.30,.73,.69),(-1.30,-.47,.69,.64),(-.47,.02,.64,.59),
                         (.02,.61,.59,.52),(.61,1.29,.52,.48)):
        _cage_section(p,xa,xb,r0,r1)
    for x,r,w in ((-1.52,.692,.045),(-1.28,.651,.021),(-.79,.597,.041),
                  (-.31,.553,.040),(.13,.528,.035),(.63,.472,.043),(1.24,.407,.047)):
        _annular_support(p,x,r-w,r+w,support)
    # Suggested curvature cut lines, not a lens prescription.
    for x,r in ((-1.41,.61),(-.59,.555),(.19,.452)):
        for width in (.89,.72):
            points=[(x+.083*(1-abs(cos(a))),r*width*cos(a),r*sin(a))
                    for a in np.linspace(.10,2*pi-.10,64)]
            p.line(points,(100,188,203),1)
    # CCD package shape and four independent tiles. This is a one-camera
    # optical concept, not a replica of the four-camera TESS satellite.
    p.box((1.43,0,0),(.107,.89,.89),(45,95,106))
    p.box((1.499,0,0),(.024,.76,.76),(100,146,144))
    for z in (-.179,.179):
        for y in (-.179,.179):
            p.box((1.516,y,z),(.020,.332,.332),(155,101,167))
            p.poly(((1.536,y-.145,z-.145),(1.536,y+.145,z-.145),
                    (1.536,y+.145,z+.145),(1.536,y-.145,z+.145)),(180,123,187))
    p.box((1.57,0,0),(.068,.94,.94),(103,126,141))
    # Highlight the four tiles on the exposed inner CCD face.
    for y in (-.17,.17):
        for z in (-.17,.17):
            p.poly(((1.366,y-.143,z-.143),(1.366,y-.143,z+.143),
                    (1.366,y+.143,z+.143),(1.366,y+.143,z-.143)),(177,122,168))
    for y0, z0 in ((.43,.17),(.05,.46),(-.32,.08)):
        p.line([(-2.0,y0,z0),(-1.46,y0,z0),(-.47,y0*.79,z0*.79),
                (.47,.40*y0,.40*z0),(1.342,y0*.105,z0*.105)],(248,184,93),2)
        p.dot((1.343,y0*.105,z0*.105),.020,(255,210,128))


def hardware_stage(size,time):
    stage=Stage(size,eye=(-3.0,1.83,6.15),target=(0,-.07,0),fov=34,
                seed=2514,backdrop='lab',time=time)
    prop=Prop(stage,(0,0,0),1.)
    # Slightly different camera angle can be supplied via reusable world prop.
    draw_photometer(prop)
    stage.finish()
    if stage.w>=600:
        _text(stage,'Đo độ sáng sao bằng cảm biến',.061,.09,.028,bold=True)
        w,h=size
        for txt,pose,x,y,col in (
                ('Cụm thấu kính',(-1.14,.48,.29),.071,.257,ICE),
                ('Tia sáng hội tụ',(.18,.22,.25),.400,.701,GOLD),
                ('Cảm biến CCD',(1.36,.11,.20),.768,.277,ICE)):
            px,py,_=stage.project(prop.point(pose))
            bound=(x*w,y*h)
            if txt=='Cụm thấu kính':
                edge=(bound[0]+w*.182,bound[1])
            elif txt=='Tia sáng hội tụ':
                edge=(bound[0]+w*.198,bound[1])
            else:
                edge=(bound[0]-w*.013,bound[1])
            stage.draw.line(((px,py),((px+edge[0])/2,(py+edge[1])/2),edge),fill=col,width=max(1,w//700))
            r=max(1,w*.0027)
            stage.draw.ellipse((px-r,py-r,px+r,py+r),fill=WHITE)
            _text(stage,txt,x,y,.020,fill=col,bold=True)
    return stage


def embed_curve(board):
    """Retain reusable Board routing for older composite scenes."""
    stage=curve_stage(Stage((760,460),seed=2509,backdrop='board',time=.5))
    panel=stage.image.crop((24,25,733,366))
    bw,bh=max(1,round(board.w)),max(1,round(board.h))
    panel.thumbnail((bw,bh),Image.Resampling.LANCZOS)
    board.image.paste(panel,(round(board.x+(bw-panel.width)/2),round(board.y+(bh-panel.height)/2)))
