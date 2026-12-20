"""Original artist concepts for TRAPPIST-1 d through h (not mapped surfaces).

The scene does not infer terrain, color, atmosphere, ice, water or life. Numeric
radii and orbital periods are the NASA Science Exoplanet Catalog summaries.
"""
from dataclasses import dataclass
from functools import lru_cache
from math import pi

import numpy as np
from PIL import Image, ImageDraw

from engine.canvas import Stage, WHITE, ICE, font
from assets.trappist_qa import MARKERS


@dataclass(frozen=True)
class OrbitalConcept:
    tag: str
    radius: float
    days: float
    ordinal: int
    low: tuple
    high: tuple
    cue: str
    seed: int

    @property
    def source(self):
        return f'https://science.nasa.gov/exoplanet-catalog/trappist-1-{self.tag}/'


CONCEPTS={
    18: OrbitalConcept('d',.788,4.0,3,(56,41,40),(242,180,128),'ringed',4218),
    19: OrbitalConcept('e',.920,6.1,4,(37,41,42),(202,192,162),'grooved',4229),
    20: OrbitalConcept('f',1.045,9.2,5,(59,47,66),(210,179,190),'rugged',4290),
    21: OrbitalConcept('g',1.129,12.4,6,(42,48,64),(202,205,211),'banded',4221),
    22: OrbitalConcept('h',.755,18.8,7,(49,43,37),(194,175,141),'rippled',4232),
}
LABELS={f'PL{n:03d}':'Màu và địa hình giả lập · Không suy ra khí quyển, nước hay sự sống'
        for n in CONCEPTS}
SOURCES={f'PL{n:03d}':m.source for n,m in CONCEPTS.items()}
WEBB_SOURCE='https://science.nasa.gov/mission/webb/science-overview/science-explainers/what-is-webb-revealing-about-the-trappist-1-system/'


def _mix(a,b,t):
    t=np.asarray(t)[...,None]
    return np.asarray(a)*(1-t)+np.asarray(b)*t


@lru_cache(maxsize=8)
def _vectors(seed):
    rnd=np.random.default_rng(seed)
    vec=rnd.normal(size=(24,3))
    vec/=np.linalg.norm(vec,axis=1,keepdims=True)
    return vec,rnd.uniform(0,2*pi,24)


def _noise(x,y,z,seed):
    dirs,phase=_vectors(seed)
    t=np.zeros_like(x)
    for octave,f in enumerate((3.8,9.5,23.5,57.0,133.0,309.0)):
        for i in range(4):
            idx=4*octave+i
            a,b,c=dirs[idx]*f
            t+=.308*(.52**octave)*np.sin(a*x+b*y+c*z+phase[idx])
    return t


@lru_cache(maxsize=5)
def _craters(n):
    spec=CONCEPTS[n]
    rng=np.random.default_rng(spec.seed+3)
    sizes={
        'ringed': (36,.20,.31),
        'grooved': (14,.09,.12),
        'rugged': (31,.13,.21),
        'banded': (18,.16,.17),
        'rippled': (42,.10,.14),
    }
    count, anchor1, anchor2=sizes[spec.cue]
    points=rng.normal(size=(count,3))
    points/=np.linalg.norm(points,axis=1,keepdims=True)
    large=((-0.25,.28,.927),(.19,-.22,.956))
    points[:2]=large
    points/=np.linalg.norm(points,axis=1,keepdims=True)
    radius=np.exp(rng.uniform(np.log(.020),np.log(.114),count))
    radius[:2]=(anchor1,anchor2)
    return points,radius,rng.uniform(.54,1.03,count)


def _paint_surface(x,y,z,n):
    spec=CONCEPTS[n]
    noise=_noise(x,y,z,spec.seed)
    fine=_noise(x,y,z,spec.seed+10)
    height=.023*noise+.012*fine
    mask=.52+.30*noise
    if spec.cue=='ringed':
        shape=.15*np.sin(8*x+9*z)+.094*np.sin(19*y-11*x)
        mask+=shape
    elif spec.cue=='grooved':
        warped=.64*np.sin(5*y+3*x)+.25*np.sin(9*x+5*z)+.16*fine
        furrows=np.exp(-(np.sin(9*y-4.6*x+warped)/.14)**2)
        height-=furrows*.012
        mask+=.14*np.cos(4*z-2*x)-.26*furrows
    elif spec.cue=='rugged':
        rough=np.sin(13*x+6*y+1.7*noise)*np.sin(17*z-9*x+noise)
        rubble=np.abs(rough)**.40
        height+=.015*rubble
        mask+=.29*(rubble-.52)+.12*np.cos(15*x+12*y)
    elif spec.cue=='banded':
        warped=.55*np.sin(4*x+2*z)+.25*np.sin(z*11+y*2)
        band=np.sin(6*y+7*x+warped)
        ridge=np.exp(-((band-.88)/.14)**2)
        height+=.013*ridge
        terraces=np.tanh(2.3*np.cos(9.2*y+7*x+warped+.3*noise))
        fold=.19*terraces-.095*ridge+.066*np.sin(18*x+21*z-14*y)
        mask+=fold
    else:
        warped=4.2*noise+3.7*x
        lay=np.sin(17*z+8*x-10*y+warped)
        crest=np.exp(-((lay-.62)/.19)**2)
        height+=.006*crest
        mask+=.12*crest-.18*np.cos(9*x+11*y-8*z)
    for j,((a,b,c),r,q) in enumerate(zip(*_craters(n))):
        if c<-.55:
            continue
        d=np.sqrt(np.maximum(2-2*(a*x+b*y+c*z),0.))/r
        phi=np.arctan2(y-b,x-a)
        crag=1+.049*np.cos(phi*5+j*.69)+.020*np.sin(phi*9+j)
        d*=crag
        base=np.maximum(1-d*d,0.)**1.16
        ring=np.exp(-((d-.98)/.13)**2)
        fill=np.exp(-((d-1.08)/.25)**2)
        height+=q*(.013*ring-.041*base)*np.sqrt(r/.13)
        mask+=q*(.120*ring+.043*fill-.17*base)
        if (n==18 and j in (1,8)) or (n==22 and j==0):
            streak=np.exp(-((d-1.26)/.84)**2)*(.5+.5*np.cos(phi*13+.61*np.cos(phi*9)))**7
            mask+=.17*streak*(d>1.02)
    return np.clip(mask,.05,.98),height


def _paint(image,cx,cy,radius,n,frame):
    # Globe geometry is spherical by design. Orientation changes only as a
    # display convenience; it is not a measured spin axis or spin period.
    spec=CONCEPTS[n]
    l=max(0,int(cx-radius-1)); r=min(image.width,int(cx+radius+2))
    t=max(0,int(cy-radius-1)); b=min(image.height,int(cy+radius+2))
    if r<=l or b<=t:
        return
    yy,xx=np.mgrid[t:b,l:r].astype(np.float32)
    u=(xx-cx)/radius; v=(cy-yy)/radius
    rad=np.hypot(u,v)
    pr=np.sqrt(np.maximum(0,1-rad*rad))
    angle=.22*np.sin(n*.62)+.16*np.sin(frame*.78)
    tilt=.115*np.cos(n*3)
    lat=v*np.cos(tilt)+pr*np.sin(tilt)
    q=pr*np.cos(tilt)-v*np.sin(tilt)
    x=u*np.cos(angle)+q*np.sin(angle)
    z=q*np.cos(angle)-u*np.sin(angle)
    albedo,height=_paint_surface(x,lat,z,n)
    gy,gx=np.gradient(height) if min(height.shape)>1 else (np.zeros_like(height),np.zeros_like(height))
    # Apparent micro-relief on top of general spherical illumination.
    slope=np.clip((gx*.65 + gy*.38)*radius,-.31,.34)*(1-.66*rad**3)
    lambert=np.maximum(0,-.56*u+.385*v+.733*pr+slope)
    luminance=.095+.905*np.minimum(lambert,1)**.74
    rock=_mix(spec.low,spec.high,albedo)
    rgb=np.uint8(np.clip(rock*luminance[...,None],0,255))
    mask=np.uint8(np.clip((1-rad)*radius+.55,0,1)*255)
    image.paste(Image.fromarray(rgb),(l,t),Image.fromarray(mask))


def world_outer(prop,n):
    stage=prop.stage
    x,y,d=stage.project(prop.point((0,0,0)))
    if stage.near<d<stage.far:
        r=(1.22/.981)*CONCEPTS[n].radius*stage.scale*prop.scale/d
        stage.queue.append((d,_paint,(stage.image,x,y,r,n,stage.time)))


def _write(stage,text,x,y,frac=.023,color=WHITE,bold=False,anchor='lm'):
    stage.draw.text((stage.w*x,stage.h*y),text,font=font(max(7,round(stage.w*frac)),bold),
                    fill=color,anchor=anchor)


def _vn_f(value,digits):
    return f'{value:.{digits}f}'.replace('.',',')


def stage_for_outer(n,size,time):
    spec=CONCEPTS[n]
    w,h=size
    stage=Stage(size,seed=2242,backdrop='space',time=time)
    ref=h*.265
    _paint(stage.image,w*.262,h*.412,ref*spec.radius,n,time)
    p=stage.draw
    marker=MARKERS[n-16]
    x0,y0,x1,y1=w*.536,h*.174,w*.934,h*.704
    p.rounded_rectangle((x0,y0,x1,y1),radius=max(4,w//72),fill=(18,32,53),
                        outline=(52,75,96),width=max(1,w//760))
    _write(stage,f'HÀNH TINH THỨ {spec.ordinal:02d} / 07',.563,.224,.018,marker,True)
    _write(stage,'Chu kỳ quỹ đạo',.563,.316,.021,(169,199,223))
    _write(stage,_vn_f(spec.days,1).removesuffix(',0')+' ngày Trái Đất',.563,.369,.026,WHITE,True)
    p.line((w*.563,h*.426,w*.908,h*.426),fill=(55,79,105),width=max(1,w//700))
    _write(stage,'Bán kính',.563,.485,.021,(169,199,223))
    _write(stage,_vn_f(spec.radius,3).rstrip('0')+' lần Trái Đất',.563,.540,.026,WHITE,True)
    _write(stage,'Nguồn số liệu: NASA Science',.563,.632,.019,(169,199,223))
    p.line((w*.079,h*.750,w*.454,h*.750),fill=(52,78,105),width=max(1,w//650))
    _write(stage,'Hình minh họa · Cùng thang bán kính',.085,.727,.016,(177,200,226))
    return stage
