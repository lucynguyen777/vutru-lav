"""Titan teaching assets: original procedural weather, camera and dune analog.

The landscape is invented; no Cassini/Huygens image, mapped dune or in-situ
composition measurements are reproduced. All liquid shown is on the surface.
"""
from functools import lru_cache
import math
import numpy as np
from PIL import Image, ImageDraw

from engine.canvas import Stage, Prop, WHITE, ICE, font, tone
from assets.mars_vt08_qa import _quads

LABELS={
    'CAM023':'Bờ hồ hydrocarbon giả lập · Máy trượt ngang, chân trời giữ cân bằng',
    'FX011':'Mây và màn sương Titan · Hiệu ứng minh họa, không phải dự báo',
    'GEO006':'Mẫu dựng trầm tích cồn cát · Thành phần không được tái tạo định lượng',
}
SOURCES={
    'CAM023':'https://science.nasa.gov/saturn/moons/titan/facts/',
    'FX011':'https://science.nasa.gov/saturn/moons/titan/facts/',
    'GEO006':'https://science.nasa.gov/solar-system/planets/saturn/saturn-moons/revealing-titans-rugged-surface/',
}
CLOUDS=((.00,.28,.27,.079),(.26,.32,.24,.053),(.57,.35,.25,.045),(.79,.225,.30,.056),(1.12,.32,.26,.060))
LIGHT=(250,205,143)


def _mix(a,b,m):
    u=np.asarray(m)[...,None]
    return np.asarray(a)*(1-u)+np.asarray(b)*u


@lru_cache(maxsize=1)
def _noise_params():
    rng=np.random.default_rng(11521)
    return rng.uniform(0,math.tau,(4,6,2))


def _breakup(x,y):
    params=_noise_params()
    value=np.zeros(np.broadcast_shapes(x.shape,y.shape))
    for k,rate in enumerate((12,27,63,149)):
        for direction,phase in params[k]:
            value+=.069*(.57**k)*np.sin(rate*np.cos(direction)*x+rate*np.sin(direction)*y+phase)
    return value


def _density(x,y,t):
    # Two drifting shears, stretched horizontally as photographed cloud streaks
    # can look from a distance. Artist's optical depths, not gas transport.
    x=x-.039*t
    edge=_breakup(x,y*1.5)
    value=np.zeros(np.broadcast_shapes(x.shape,y.shape),dtype=np.float32)
    for j,(cx,cy,rx,ry) in enumerate(CLOUDS):
        xx=(x-cx)/rx
        y0=cy+.019*np.sin(8*x+j*1.96)+.013*np.cos(20*x+j*.61)
        yy=(y-y0)/ry
        weight=np.exp(-(xx**4+(yy**2)))*np.clip(.79+edge,0,1)
        value += weight
    fine=np.clip(.13+_breakup(x+.91,y*1.77),0,.35)
    fine*=np.exp(-((y-.11)/.075)**2)
    return value+fine


def _sky(size,t,density=1.):
    w,h=size
    y,x=np.ogrid[:1:complex(0,h),:1:complex(0,w)]
    glow=np.exp(-((x-.24)/.56)**2)*np.exp(-((y-.48)/.40)**2)
    horizon=.21+.60*np.exp(-((y-.54)/.41)**2)+.07*glow
    rgb=_mix((75,44,46),(242,177,104),horizon)
    density_map=_density(x,y,t)*density
    offset=_density(x-.006,y+.013,t)*density
    shape=np.clip(1.-np.exp(-density_map*1.24),0,.84)
    edge=np.clip((offset-density_map)*.56,0,.30)
    rgb=_mix(rgb,(97,60,63),shape*.78)
    rgb=_mix(rgb,LIGHT,edge*.65)
    dither=.88*np.sin(419*x+376*y)+.45*np.cos(559*x-626*y)
    rgb+=dither[...,None]
    return Image.fromarray(np.uint8(np.clip(rgb,0,255)))


def _cloud_billboard(stage, px,py,rad,t):
    w,h=stage.image.size
    rx=rad*1.66; ry=rad*.78
    l,r=max(0,math.floor(px-rx)),min(w,math.ceil(px+rx)+1)
    a,b=max(0,math.floor(py-ry)),min(h,math.ceil(py+ry)+1)
    if l>=r or a>=b:
        return
    yy,xx=np.mgrid[a:b,l:r].astype(np.float32)
    x=(xx-px)/(2*rx)+.5
    y=(yy-py)/(2*ry)*.60+.29
    density=_density(x,y,t)
    hard=np.clip((1-((xx-px)/rx)**2)**2,0,1)*np.clip(1-((yy-py)/ry)**2,0,1)**1.8
    alpha=np.clip((1-np.exp(-1.45*density))*hard*192,0,255).astype(np.uint8)
    slant=np.clip(1.8*(_density(x-.019,y+.027,t)-density),0,.66)
    rgb=np.uint8(_mix((74,49,60),(233,161,94),slant))
    stage.image.paste(Image.fromarray(rgb),(l,a),Image.fromarray(alpha))


def draw_clouds(prop):
    s=prop.stage
    x,y,z=s.project(prop.point((0,0,0)))
    if s.near<z<s.far:
        s.queue.append((z,_cloud_billboard,(s,x,y,s.scale*prop.scale/z,s.time)))


def camera_values(time):
    u= min(1,max(0,time))
    u=u*u*(3-2*u)
    offset=-1.85+3.7*u
    return (offset,.54,5.7),(offset-.18,.51,-3.9),45.


def _shore(z):
    return -.95+.52*np.sin(z*.73)+.22*np.sin(z*1.62)+.10*np.cos(z*3.44)


def _terrain(x,z):
    # A synthetic coastal shelf on the right and gentle highlands on the far
    # shore. Near foreground cobbles provide parallax against those highlands.
    delta=(x-_shore(z))
    shore=.16*np.tanh((delta-.23)*2.7)
    near=np.maximum(delta-.38,0)
    land=np.minimum(near,.7)*.19
    w=np.clip(delta*1.4,0,1)
    ribs=w*(.016*np.sin(15*x-9*z)+.009*np.sin(31*x+21*z))
    hill=0.
    for a,b,wx,wz,h in ((-5.9,-12.0,6.4,3.4,1.24),(.15,-13.5,5.2,2.5,1.41),
                        (6.1,-12.2,4.4,3.7,1.06),(8.6,-8.7,3.8,3.4,.63)):
        r=((x-a)/wx)**2+((z-b)/wz)**2
        hill=np.maximum(hill,h*np.maximum(1-r,0)**1.79)
    return shore+land+ribs+hill


def _lake(stage,origin):
    # Each screen ray intersects the same horizontal lake plane. Highlights
    # stay in world space as the camera tracks laterally.
    w,h=stage.w,stage.h
    yy,xx=np.mgrid[:h,:w].astype(np.float32)
    u=(xx-w*.5)/stage.scale
    v=(h*.46-yy)/stage.scale
    dy=stage.forward[1]+stage.right[1]*u+stage.up[1]*v
    dist=-origin[1]/np.minimum(dy,-.0001)
    px=origin[0]+dist*(stage.forward[0]+stage.right[0]*u+stage.up[0]*v)
    pz=origin[2]+dist*(stage.forward[2]+stage.right[2]*u+stage.up[2]*v)
    stripes=.55+.45*np.cos(41*pz+5*np.cos(px*3)+.6*np.sin(24*px)+stage.time*1.5)
    wave=(.24*stripes+.34*np.cos(6*pz+px*2.5)+.09*np.sin(px*17-pz*12))*.9
    sparkle=np.exp(-((px+3.7)/3.9)**2)*.55
    amt=np.clip(.32+wave*.18+sparkle*.64,0,1)
    ambience=np.clip((dist-3.7)/27,0,.67)
    rgb=_mix((56,47,49),(169,115,83),amt)
    rgb=_mix(rgb,(201,139,88),ambience)
    visible=(dy<-.003)&(dist<32)
    old=np.asarray(stage.image)
    stage.image.paste(Image.fromarray(np.uint8(np.where(visible[...,None],rgb,old))))


def horizon_stage(size,time,view=None):
    eye,target,fov=camera_values(time)
    q=view
    stage=Stage(size,eye=eye if q is None else q.eye,target=target if q is None else q.target,
                fov=fov if q is None else q.fov,up=(0,1,0) if q is None else q.up,
                near=.08 if q is None else q.near,far=180 if q is None else q.far,
                seed=2236,backdrop='amber',time=time)
    stage.image.paste(_sky(size,time,.78))
    _lake(stage,stage.eye)
    x=np.unique(np.concatenate((np.linspace(-19,17,128),np.linspace(-3.1,6.7,112))))
    z=np.unique(np.concatenate((np.linspace(-20,5.48,116),np.linspace(-3,5.48,66))))
    xx,zz=np.meshgrid(x,z)
    y=_terrain(xx,zz)
    dyz,dyx=np.gradient(y,z,x)
    nlight=np.clip((.84+.37*dyx-.45*dyz)/np.sqrt(1+dyx**2+dyz**2),.16,1.)
    pattern=.08*np.cos(xx*17+zz*14)+.042*np.cos(xx*37-zz*23)+.11*np.sin(4.6*zz+xx*5)
    grit=.026*np.cos(xx*22+zz*16)
    tint=np.clip(.40+pattern+grit+.15*np.maximum(0,y-.1),0,1)
    clr=_mix((68,47,49),(171,105,72),tint)
    contact=np.clip((y+.018)*8,0,1)
    clr *= ((.57+.57*nlight)*(.81+.19*contact))[...,None]
    depth=np.stack((xx,y,zz),axis=-1)-stage.eye
    haze=np.clip((depth@stage.forward-4)/31,0,.68)
    colors=np.uint8(_mix(clr,(204,144,91),haze))
    mask=(y[:-1,:-1]>.001)&(y[1:,1:]>.001)&(y[1:,:-1]>-.041)&(y[:-1,1:]>-.041)
    _quads(stage,np.stack((xx,y,zz),axis=-1),colors,mask)
    rng=np.random.default_rng(882)
    for ax,z0,s in zip(rng.uniform(-3.5,8.7,340),rng.uniform(-10.7,5.48,340),rng.uniform(.018,.124,340)**1.19):
        ay=float(_terrain(ax,z0))
        if ay<.035:
            continue
        if rng.random()<.09:
            s*=2.7
        px=tuple((ax+s*np.cos(a),ay+.008,z0+s*.67*np.sin(a)) for a in np.linspace(0,math.tau,8,endpoint=False))
        top=(ax-s*.12,ay+s*.43,z0-s*.16)
        for j in range(len(px)):
            col=tone((123,88,66),.80+.22*np.cos(j*.71-.2))
            stage.poly((px[j],px[(j+1)%len(px)],top),col)
    stage.finish()
    if stage.w>=620:
        stage.draw.text((stage.w*.061,stage.h*.111),'Bờ hồ giả lập · Titan',font=font(max(10,stage.w//43),True),fill=WHITE)
    return stage


def _hatch(x):
    return .60+.055*np.cos(x*2.44)+.057*np.sin(4.3*x)


def draw_dune_sample(p):
    # Grain flow/angle is a generic aeolian analogy; not Titan stratigraphy.
    coords=np.linspace(-1.52,1.52,41)
    top=_hatch(coords)
    oblique=.157*np.sin(.96*coords)+.02*np.sin(8.1*coords)
    ylevels=np.stack((top, .34+oblique, .03+oblique*.6,-.28+oblique*.50,-.58+.013*np.sin(8*coords)))
    colors=((136,108,87),(105,79,69),(156,121,89),(111,92,81))
    face,far=.51,-.49
    for k,c in enumerate(colors):
        for i in range(len(coords)-1):
            a,b=coords[i:i+2]
            y,z=ylevels[k,i:i+2]
            d,e=ylevels[k+1,i:i+2]
            col=tone(c,.96+.017*np.cos(i*.66+k)+.011*np.sin(i*2.3))
            p.poly(((a,d,face),(b,e,face),(b,z,face),(a,y,face)),col)
            if k==0:
                p.poly(((a,y,face),(b,z,face),(b,z-.09,far),(a,y-.09,far)),tone(col,1.21))
            if i==len(coords)-2:
                p.poly(((b,e,face),(b,e-.09,far),(b,z-.09,far),(b,z,face)),tone(col,.66))
        p.line([(x,y,face+.004) for x,y in zip(coords,ylevels[k+1])],tone(c,.82),1)
    # Sparse, layered bands terminate at bounding surfaces rather than
    # continuing across different dune packets.
    for group,k in enumerate((0,1,2,3)):
        for j in range(10):
            stripe=[]
            for x in np.linspace(-1.51,1.51,144):
                top=np.interp(x,coords,ylevels[k])
                bottom=np.interp(x,coords,ylevels[k+1])
                y=-.7+group*.345+j*.049 + ((-.22 if group%2 else .21)*x) + .048*np.sin(x*3.1+group)
                if bottom+.010<y<top-.010:
                    stripe.append((x,y,face+.009))
                elif len(stripe)>1:
                    p.line(stripe,tone(colors[k],.72 if j%3 else 1.32),max(1,p.stage.w//740))
                    stripe=[]
                else:
                    stripe=[]
            if len(stripe)>1:
                p.line(stripe,tone(colors[k],.72),max(1,p.stage.w//990))
    rng=np.random.default_rng(119)
    for _ in range(270):
        x,z=rng.uniform(-1.47,1.47),rng.uniform(far+.022,face-.022)
        y=_hatch(x)-.09*(face-z)/(face-far)
        p.dot((x,y+.007,z),rng.uniform(.004,.012),tone((116,87,71),rng.uniform(.78,1.20)))


def _callout(stage,text,xy,start):
    w,h=stage.w,stage.h
    px,py=start
    x,y=xy[0]*w,xy[1]*h
    stage.draw.line((start,((x+px)/2,y),(x-w*.012,y)),fill=(193,209,213),width=max(1,w//970))
    rr=max(1,w//520)
    stage.draw.ellipse((px-rr,py-rr,px+rr,py+rr),fill=WHITE)
    stage.draw.text((x,y),text,font=font(max(8,w//54),True),fill=WHITE,anchor='lm')


def render_static(key,size,time):
    if key=='FX011':
        stage=Stage(size,seed=2011,backdrop='amber',time=time)
        stage.image.paste(_sky(size,time,1.14))
        w,h=size
        xx=np.linspace(0,w,190)
        for i,(base,amp,clr) in enumerate(((.62,.022,(149,94,68)),(.681,.029,(109,73,64)),(.748,.033,(86,59,58)))):
            q=xx/w
            yy=h*(base+amp*np.sin(q*11+i*.8)+amp*.35*np.cos(q*48+i*.83))
            stage.draw.polygon(list(zip(xx,yy))+[(w,h),(0,h)],fill=clr)
        if w>=600:
            _callout(stage,'Dải mây trôi',(.704,.174),(w*.637,h*.314))
            _callout(stage,'Màn sương vàng',(.71,.501),(w*.580,h*.519))
        return stage
    stage=Stage(size,eye=(2.32,2.05,6.1),target=(.41,.03,0),fov=36,seed=1206,backdrop='lab',time=time)
    p=Prop(stage,(-.21,0,0),1)
    draw_dune_sample(p)
    for j in range(10):
        x=-1.19+j*.10
        color=(206,220,222) if j%2 else (75,96,115)
        p.poly(((x,-.59,1.266),(x+.1,-.59,1.266),(x+.1,-.59,1.40),(x,-.59,1.40)),color)
    stage.finish()
    if stage.w>=560:
        for j in (0,5,10):
            x,y,_=stage.project(p.point((-1.19+j*.10,-.59,1.266)))
            stage.draw.text((x,y-7),str(j),font=font(max(8,stage.w//72),True),fill=WHITE,anchor='ms')
        stage.draw.text((stage.w*.076,stage.h*.744),'Thước mô hình (cm)',
                        font=font(max(8,stage.w//66)),fill=ICE)
        x,y,_=stage.project(p.point((.59,.135,.525)))
        _callout(stage,'Lớp cát xiên mô phỏng',(.690,.343),(x,y))
    return stage
