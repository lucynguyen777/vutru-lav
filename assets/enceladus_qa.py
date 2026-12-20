"""Original Enceladus teaching assets. NASA articles informed the qualitative
design; neither images nor measured maps are reproduced. Not CFD or a flyby
reconstruction. The same procedural south-polar grooves seed the plume.
"""
from functools import lru_cache
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from engine.canvas import Stage, Prop, ICE, WHITE, font, tone


LABELS = {
    'PL011':'Băng và rãnh cực nam · Bề mặt minh họa',
    'SC018':'Tàu Cassini và cột phun ở cực nam · Minh họa, không theo tỷ lệ',
    'FX009':'Hạt băng trong dòng hơi nước · Chuyển động minh họa',
    'GEO005':'Vỏ băng, đại dương và đá · Mặt cắt minh họa, không theo tỷ lệ',
}
SOURCES = (
    'https://science.nasa.gov/mission/cassini/science/enceladus/',
    'https://science.nasa.gov/resource/hidden-activity/',
)
GROOVES = (-.28,-.10,.09,.27)
LABEL_LINE = (143,192,224)


def _groove(x, g):
    return g+.053*np.sin(12*x+4*g)+.10*x


def _screen(x, v, front, tilt, roll):
    y = v*np.cos(tilt)+front*np.sin(tilt)
    depth = front*np.cos(tilt)-v*np.sin(tilt)
    return x*np.cos(roll)-y*np.sin(roll), x*np.sin(roll)+y*np.cos(roll),depth


@lru_cache(maxsize=1)
def _basins():
    rng = np.random.default_rng(9910)
    xyz = rng.normal(size=(54,3))
    xyz /= np.linalg.norm(xyz, axis=1, keepdims=True)
    return xyz, rng.uniform(.026,.136,54), rng.uniform(.044,.127,54)


@lru_cache(maxsize=1)
def _fracture_noise_basis():
    rng=np.random.default_rng(977)
    vectors=rng.normal(size=(24,3))
    vectors/=np.linalg.norm(vectors,axis=1,keepdims=True)
    return vectors,rng.uniform(0,math.tau,24)


def _multiband(x,y,z):
    vec,phases=_fracture_noise_basis()
    value=np.zeros_like(x)
    for level,f in enumerate((5.,12.,28.,61.,140.,314.)):
        for j in range(4):
            idx=level*4+j
            a,b,c=vec[idx]*f
            value += .23*(.54**level)*np.sin(a*x+b*y+c*z+phases[idx])
    return value


def _paint_globe(image, cx, cy, radius, time, tilt, roll):
    lo, hi = max(0,math.floor(cx-radius-1)), min(image.width,math.ceil(cx+radius+1))
    top, bottom = max(0,math.floor(cy-radius-1)), min(image.height,math.ceil(cy+radius+1))
    if lo>=hi or top>=bottom:
        return
    fy, fx = np.mgrid[top:bottom,lo:hi].astype(np.float32)
    u, v = (fx-cx)/radius,(cy-fy)/radius
    rr = np.hypot(u,v)
    dep = np.sqrt(np.maximum(0,1-rr*rr))
    x0 = u*np.cos(roll)+v*np.sin(roll)
    y0 = -u*np.sin(roll)+v*np.cos(roll)
    y = y0*np.cos(tilt)-dep*np.sin(tilt)
    z0 = y0*np.sin(tilt)+dep*np.cos(tilt)
    yaw = .08*np.sin(time*.29)
    x = x0*np.cos(yaw)+z0*np.sin(yaw)
    z = z0*np.cos(yaw)-x0*np.sin(yaw)
    noise = _multiband(x,y,z)
    base = .59+.18*noise+.041*np.sin(12*x+8*y+19*z)
    age = np.clip((y+.95)*4,0,1)
    for (a,b,c), r, amp in zip(*_basins()):
        if (b*np.sin(tilt)<-.02 and c < -.38):
            continue
        d = np.sqrt(np.maximum(2-2*(a*x+b*y+c*z),0))/r
        ring = np.exp(-((d-1)/.14)**2)*(.67+.29*np.cos(1.6+np.arctan2(y-b,x-a)))
        bowl = np.maximum(1-d*d,0)**1.7
        base += (ring*.92-bowl*1.21)*amp*age
    shadow = .10+.90*np.maximum(-.66*u+.32*v+.68*dep,0)**.68
    south = np.clip((-y-.70)*9,0,1)
    side_grooves = 0.
    for g in GROOVES:
        depth = np.abs(z-_groove(x,g))
        outline = np.exp(-depth*25)+.56*np.exp(-depth*72)
        ext = np.clip((.57-np.abs(x))*9,0,1)
        side_grooves += outline*ext
    blue_cracks = np.clip(side_grooves*south*.63,0,.91)
    base = np.clip(base+.07*south,0,1)
    low = np.array((65,93,127))
    high = np.array((237,246,248))
    rgb = (low+(high-low)*base[...,None])*(1-blue_cracks[...,None])+np.array((40,103,134))*blue_cracks[...,None]
    rgb *= shadow[...,None]
    aa = np.clip((1-rr)*radius+.5,0,1)
    image.paste(Image.fromarray(np.uint8(np.clip(rgb,0,255))),(lo,top),Image.fromarray(np.uint8(aa*255)))


def _anchors(cx,cy,radius,tilt,roll,time):
    # The chosen samples lie on the same analytic curves used by _paint_globe.
    # Positive z marks the lower projected portion of the face for this tilt.
    yaw=.08*np.sin(time*.29)
    for g,(p,q) in zip(GROOVES,[(-.49,-.29),(-.42,-.21),(-.27,.26),(.17,.46)]):
        for x in (p,q):
            z = _groove(x,g)
            y = -np.sqrt(1-x*x-z*z)
            x0 = x*np.cos(yaw)-z*np.sin(yaw)
            z0 = z*np.cos(yaw)+x*np.sin(yaw)
            sx,sy,depth = _screen(x0,y,z0,tilt,roll)
            if depth > 0:
                yield np.array((cx+radius*sx,cy-radius*sy)), np.array((sx,-sy)),depth


@lru_cache(maxsize=15)
def _particles(seed):
    rng = np.random.default_rng(seed)
    return rng.uniform(0,1,320),rng.normal(0,.9,320),rng.uniform(.35,1,320)


def _plume(image, jets, speed, scale, time, *, clip=None):
    """Soft forward-scattering envelope plus discrete drifting highlights."""
    if not jets:
        return
    ox, oy = np.meshgrid(np.arange(image.width,dtype=np.float32),np.arange(image.height,dtype=np.float32))
    plume = np.zeros_like(ox)
    for source,direction,seed,length,amp in jets:
        unit = np.asarray(direction,dtype=float)
        unit /= max(np.linalg.norm(unit),1e-6)
        ux,uy = unit
        along = ((ox-source[0])*ux+(oy-source[1])*uy)/scale
        cross = ((ox-source[0])*(-uy)+(oy-source[1])*ux)/scale
        alongp = np.maximum(along,0)
        width = .010+.16*alongp+.026*alongp**1.3
        lag = .058*alongp**1.75*np.sin(seed*7.0)
        fade = np.exp(-2.6*alongp/max(.1,length))*np.clip((length*1.19-alongp)/(.39*length),0,1)
        boost = 1+.095*np.sin(speed*time*3.8+alongp*24.0+seed)
        plume += .49*amp*np.exp(-.5*((cross-lag)/width)**2)*fade*boost*(along>0)
        plume += .16*amp*np.exp(-.5*((cross-lag)/(width*2.6))**2)*fade*(along>0)
    if clip is not None:
        x,y,r = clip
        allowed = np.clip(np.hypot(ox-x,oy-y)-r+.6,0,1)
        plume *= allowed
    else:
        allowed = None
    base = np.asarray(image,dtype=np.float32)
    alpha = np.minimum(plume,.65)[...,None]
    image.paste(Image.fromarray(np.uint8(np.clip(base+alpha*np.array((110,157,196)),0,255))))
    sparkle = Image.new('L',image.size)
    pen = ImageDraw.Draw(sparkle)
    for source,direction,seed,length,amp in jets:
        norm = direction/max(np.linalg.norm(direction),1e-6)
        normal=np.array((-norm[1],norm[0]))
        phase,side,mag = _particles(seed)
        along=((phase+time*speed*(.22+.09*mag))%1)*length
        cross=side*(.011+.078*along)
        off=source+scale*(along[:,None]*norm+cross[:,None]*normal)
        power = np.uint8(np.clip(140*amp*mag*(1-along/length)**1.6,5,255))
        for (x,y),strength,mass in zip(off,power,mag):
            rad = max(.45,scale*.004*mass)
            if 0<=x<image.width and 0<=y<image.height:
                pen.ellipse((x-rad,y-rad,x+rad,y+rad),fill=int(strength))
    details = np.asarray(sparkle.filter(ImageFilter.GaussianBlur(max(.22,scale*.0013))),np.float32)/255
    if allowed is not None:
        details *= allowed
    base=np.asarray(image,np.float32)
    image.paste(Image.fromarray(np.uint8(np.clip(base+details[...,None]*np.array((107,158,210)),0,255))))


def draw_enceladus(prop):
    s=prop.stage
    x,y,z=s.project(prop.point((0,0,0)))
    if max(s.near,prop.scale)<z<s.far:
        s.queue.append((z,_paint_globe,(s.image,x,y,s.scale*prop.scale/z,s.time,1.05,-.32)))


def draw_plume_prop(prop):
    s=prop.stage
    origin = s.project(prop.point((0,-.66,0)))
    tip = s.project(prop.point((.30,.91,.10)))
    if s.near < min(origin[2],tip[2]) and max(origin[2],tip[2]) < s.far:
        o = np.asarray(origin[:2]); direction = np.asarray(tip[:2])-o
        scale = np.linalg.norm(direction)
        jets = [(o+np.array((x*scale,0.0)), direction+np.array((x*scale,.0)),25+i,.94,.75)
                for i,x in enumerate((-.19,-.06,.05,.14))]
        s.queue.append((origin[2],_plume,(s.image,jets,.53,scale,s.time)))


def _label(draw,w,h,txt,x,y,point,*,side=1,small=False):
    f=font(max(8,w//(58 if small else 49)),not small)
    origin = (w*x,h*y)
    other = (origin[0] - side*w*.015, origin[1])
    turn = ((point[0]+other[0])*.5,other[1])
    draw.line((tuple(point),turn,other),fill=LABEL_LINE,width=max(1,w//900))
    r=max(1,w*.0022)
    px,py=point
    draw.ellipse((px-r,py-r,px+r,py+r),fill=WHITE)
    draw.text(origin,txt,font=f,fill=WHITE,anchor='lm' if side==1 else 'rm')


def populate_scene(stage):
    # World-coordinate Cassini; custom camera remains effective. Globe profile
    # and projected jets are anchored together for every framing.
    from engine.studio import draw_asset
    w,h=stage.w,stage.h
    x,y,z=stage.project((-.83,.61,0))
    moon_r=stage.scale*1.17/max(stage.near,z)
    tilt, roll = 1.37, 1.13
    _paint_globe(stage.image,x,y,moon_r,stage.time,tilt,roll)
    anchors=list(_anchors(x,y,moon_r,tilt,roll,stage.time))
    # Pick the nearer limb traces; the visible columns remain spatially
    # tied to those surface grooves and never paint over the visible disk.
    jets=[]
    for i,(point,d,depth) in enumerate(anchors):
        if depth>.87:
            continue
        vector = .86*d+np.array((.18,.05))
        jets.append((point,vector,19+i,1.23+.27*np.sin(i*3.7),1.15))
    _plume(stage.image,jets,.47,moon_r,stage.time)
    cx,cy,cz=stage.project((1.33,-.43,.52))
    if w>=580 and all(.02<q<.98 for q in (cx/w,cy/h)):
        dx,dy=cx*.83,cy+h*.104
        stage.draw.arc((dx-w*.20,dy-h*.060,dx+w*.25,dy+h*.145),195,340,fill=(79,123,149),width=max(1,w//1200))
    draw_asset(Prop(stage,(1.33,-.43,.52),.56),'EQ',4)
    stage.finish()
    if w>=640 and .31<x/w<.69 and .19<y/h<.44:
        if jets:
            point = max((j[0] for j in jets),key=lambda p:p[0])
            _label(stage.draw,w,h,'Rãnh và cột phun',.63,.17,point)
        _label(stage.draw,w,h,'Cassini',.77,.434,(cx+w*.021,cy-h*.015))
    return stage


def _profile(q):
    return (.283+.025*np.cos(q*6.2)+.010*np.sin(q*27),
            .435+.036*np.cos(q*5.3+.51)+.011*np.sin(q*16),
            .588+.018*np.sin(q*9.5)+.021*np.cos(q*17),
            .713+.008*np.cos(q*7))


def draw_section_prop(p):
    # Layers in stage space for use as a reusable freestanding teaching prop.
    xs=np.linspace(-1.55,1.55,42)
    edges=(.59-(np.array(_profile((xs+1.55)/3.1))-.29)*2.66)
    colors=((142,187,207),(30,104,146),(74,65,78))
    for k,col in enumerate(colors):
        for j in range(len(xs)-1):
            a,b=xs[j:j+2]
            u,v=edges[k,j:j+2]
            d,e=edges[k+1,j:j+2]
            p.poly(((a,d,.46),(b,e,.46),(b,v,.46),(a,u,.46)),col)
            if k==0:
                p.poly(((a,u,.46),(b,v,.46),(b,v,-.61),(a,u,-.61)),tone(col,1.13))
            if j==len(xs)-2:
                p.poly(((b,e,.46),(b,e,-.61),(b,v,-.61),(b,v,.46)),tone(col,.69))
        p.line([(x,y,.48) for x,y in zip(xs,edges[k])],tone(col,1.23),2)
    for i,base in enumerate((-.46,-.11,.30)):
        points=[]
        for d in np.linspace(0,1,24):
            points.append((base+.18*np.sin(5*d+i*.9),-.02+d*.71,.49))
        p.line(points,ICE,3)
        p.line((points[-4],points[-1],(points[-1][0]+.10,points[-1][1]-.11,.49)),WHITE,2)


def _draw_cutaway(stage):
    w,h=stage.w,stage.h
    x0,x1 = w*.085,w*.631
    q = np.linspace(0,1,192)
    xx=x0+(x1-x0)*q
    outer,sea,bed,base=(h*y for y in _profile(q))
    pen=stage.draw
    palettes=(((189,220,231),(106,157,186)),((32,120,158),(22,65,109)),
              ((106,83,88),(49,45,61)))
    for k, (upper,lower) in enumerate(zip((outer,sea,bed),(sea,bed,base))):
        a,b=palettes[k]
        for j in range(31):
            low=j/31; hi=(j+1)/31
            p1=upper*(1-low)+lower*low
            p2=upper*(1-hi)+lower*hi
            clr=tuple(int(c+(d-c)*low) for c,d in zip(a,b))
            pen.polygon(list(zip(xx,p1))+list(zip(xx[::-1],p2[::-1])),fill=clr)
        offset=(w*.032,h*.042)
        bez=np.array(((x1,upper[-1]),(x1,lower[-1])))
        pen.polygon([tuple(t) for t in (*bez,bez[1]+offset,bez[0]+offset)],fill=tone(b, .8))
        pen.line(list(zip(xx,upper)),fill=tone(a, 1.09),width=max(1,w//650))
    for pct in (.18,.42,.67,.81):
        pen.line(list(zip(xx,outer*(1-pct)+sea*pct+h*.002*np.sin(89*q+pct*3))),
                 fill=(110,159,187),width=max(1,w//1250))
    for pct in (.30,.55,.81):
        pen.line(list(zip(xx,sea*(1-pct)+bed*pct+h*.003*np.sin(28*q+pct))),
                 fill=(62,135,171),width=max(1,w//1500))
    rng=np.random.default_rng(911)
    for i0,p in zip(rng.integers(0,len(q),170),rng.uniform(.09,.91,170)):
        x=xx[i0]; y=(1-p)*bed[i0]+p*base[i0]
        r=rng.uniform(.002,.006)*h
        pen.ellipse((x-r,y-r,x+r,y+r),fill=(121,99,99) if p<.4 else (92,76,86))
    sources=[]
    for i,k in enumerate((.32,.41,.47,.58)):
        idx=np.argmin(abs(q-k))
        qx=xx[idx]
        y0,y1=outer[idx],sea[idx]+h*.052
        pts=[(qx+(y-y0)/(y1-y0)*w*(.016*np.sin((y-y0)/(y1-y0)*9+i)+.009*np.cos(3*i)),
              y) for y in np.linspace(y0,y1,31)]
        pen.line(pts,fill=(38,97,130),width=max(3,w//129))
        pen.line(pts,fill=(123,207,228),width=max(1,w//380))
        px,py=pts[12]
        pen.polygon(((px,py-h*.012),(px-w*.004,py+h*.003),(px+w*.005,py+h*.002)),fill=WHITE)
        sources.append((np.array(pts[0]),np.array((-.13+i*.073,-1.)),111+i,.68+.08*i,.72))
    _plume(stage.image,sources,.39,h*.27,stage.time)
    for label, proportion, y, lhs in (
            ('Dòng phun ra ngoài',.92,.146,.535),
            ('Vỏ băng và khe nứt',.51,.341,.586),
            ('Đại dương mặn',.52,.505,.595),
            ('Lõi đá',.59,.666,.595)):
        k=np.argmin(abs(q-lhs))
        layer_y=y*h
        if proportion==.92:
            layer_y=y*h+h*.041
        _label(pen,w,h,label,.714,y,(xx[k],layer_y))
    return stage


def stage_for_asset(key,size,time):
    if key == 'SC018':
        stage=Stage(size,eye=(.03,.14,7.05),target=(0,.08,0),fov=40,seed=618,
                    backdrop='space',time=time)
        return populate_scene(stage)
    w,h=size
    stage=Stage(size,seed=618,backdrop='space' if key!='GEO005' else 'lab',time=time)
    if key=='PL011':
        tilt,roll=1.19,-.52
        cx,cy,r=w*.465,h*.415,h*.342
        _paint_globe(stage.image,cx,cy,r,time,tilt,roll)
        if w>=590:
            anchors=[p for p,d,z in _anchors(cx,cy,r,tilt,roll,time) if z<.86]
            if anchors:
                point=max(anchors,key=lambda p:p[0])
                _label(stage.draw,w,h,'Các rãnh cực nam',.71,.567,point)
    elif key=='FX009':
        # Isolated material/particle test: cross-section edge with four vents,
        # backlit against sky. Keeping origins legible makes the proof reusable.
        xx=np.linspace(w*.13,w*.83,120)
        yy=h*(.684+.014*np.sin(xx*22/w)+.010*np.cos(xx*50/w))
        draw=stage.draw
        draw.polygon(list(zip(xx,yy))+[(w*.83,h*.755),(w*.13,h*.755)],fill=(42,67,89))
        draw.line(list(zip(xx,yy)),fill=(117,156,181),width=max(1,w//600))
        jets=[]
        for i,x in enumerate((.30,.405,.51,.61)):
            idx=np.argmin(abs(xx-w*x)); pt=np.array((xx[idx],yy[idx]))
            d=np.array((-.30+i*.155,-1.))
            jets.append((pt,d,33+i,.81+.14*np.cos(i*3),1.03))
        _plume(stage.image,jets,.38,h*.60,time)
        if w>=590:
            _label(draw,w,h,'Hạt băng khuếch tán',.71,.293,(w*.56,h*.372))
            _label(draw,w,h,'Miệng khe nứt',.79,.585,jets[3][0])
    elif key=='GEO005':
        _draw_cutaway(stage)
    else:
        raise ValueError(key)
    return stage
