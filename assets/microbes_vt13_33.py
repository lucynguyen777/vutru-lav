"""Reusable microbial forms and schematic cutaways; no microscope image or measured scale."""
from math import sin, cos, pi
import numpy as np
from PIL import Image, ImageDraw
from engine.canvas import Stage, Prop, font, WHITE, ICE, MINT, GOLD

LABELS = {
    'BIO004':'Dạng sợi minh họa · Không phải ảnh kính hiển vi',
    'BIO001':'Giả thuyết về LUCA · Hình thái chưa biết',
    'BIO026':'Minh họa tế bào nhân thực · Không theo tỉ lệ',
    'SC029':'Quần xã vi sinh minh họa · Không phải mẫu nước thật',
    'SC069':'Đối chiếu hình thái · Không theo tỉ lệ thật',
    'CAM005':'Siêu cận cảnh · Tiến máy thật, tiêu cự cố định',
}
CYAN = ((22,74,66),(76,181,139),(186,233,177))
GOLDEN = ((85,57,36),(186,133,75),(244,201,118))
PURPLE = ((49,40,100),(120,98,169),(203,175,228))


def filament(prop, length=12):
    """One example of filamentous cyanobacteria; transverse cell boundaries."""
    for j in range(length):
        x=(j-(length-1)/2)*.225
        y=.15*sin(j*.51)
        z=.14*cos(j*.37)
        prop.sphere((x,y,z),.138,CYAN,'rock',seed=110+j,flatten=.93)
        # Make the surface granular without obscuring the individual cell divisions.
        for i in range(3):
            a=2*pi*i/3+.5*j
            prop.dot((x+.06*cos(a),y+.075*sin(a),z+.11),.008,(147,209,153))


def microbe_shape(prop, kind):
    if kind=='filament':
        filament(prop)
    elif kind=='rod':
        prop.sphere((0,0,0),.48,GOLDEN,'rock',seed=61,flatten=.36)
        for i in range(8):
            prop.dot((-.30+i*.08,.035*sin(i),.09),.016,(244,200,126))
    elif kind=='coccus':
        for i in range(4):
            a=i*2*pi/4
            prop.sphere((.22*cos(a),.22*sin(a),.04*sin(2*a)),.18,CYAN,'rock',seed=80+i)
    elif kind=='euk':
        prop.sphere((0,0,0),.66,PURPLE,'glass',seed=101,flatten=.84)
        prop.sphere((.16,.03,.54),.24,GOLDEN,'glass',seed=101)
        for i in range(12):
            a=i*2.4
            r=.12+.031*i
            prop.dot((r*cos(a),r*sin(a),.44),.031,(157,187,216))


def water_particles(stage, seed, amount, bounds=(-2.8,2.8)):
    """Static seed and world-space placement keep depth and parallax consistent."""
    rng=np.random.default_rng(seed)
    for x,y,z,r in rng.uniform((bounds[0],-1.5,-4,.005),(bounds[1],1.5,1.3,.028),size=(amount,4)):
        stage.dot((x,y,z),r,(57,111,115) if z<-.8 else (95,153,150))


def micro_pose(t):
    u=max(0,min(1,t))
    u=u*u*(3-2*u)
    return ((-.66+.83*u,.12+.08*u,2.85-.62*u),(-.50+.78*u,.03,.10),28)


def micro_camera(size,time,view=None):
    eye,target,fov=micro_pose(time) if view is None else (view.eye,view.target,view.fov)
    s=Stage(size,eye=eye,target=target,fov=fov,near=.04,seed=4311,backdrop='water',time=time)
    # A single chain stays central, crossed by separate distant particles for true depth.
    filament(Prop(s,(0,.08,.08),.84))
    filament(Prop(s,(-.25,-.38,-1.15),.77),9)
    water_particles(s,4311,145)
    s.finish()
    return s


def cutaway(size,nucleus=False):
    """Original CPU-rendered cut section: lipids, cytoplasm, DNA and ribosomes.
    Not intended to reconstruct an actual cell membrane structure at molecular scale.
    """
    w,h=size
    s=Stage(size,seed=1701,backdrop='lab')
    cy=h*.407
    cx=w*.38
    rx=w*(.27 if nucleus else .29)
    ry=h*(.30 if nucleus else .25)
    yy,xx=np.ogrid[:h,:w]
    u=(xx-cx)/rx
    v=(yy-cy)/ry
    r2=u*u+v*v
    r=np.sqrt(r2)
    light=np.sqrt(np.clip(1-r2,0,1))
    texture=(np.sin(31*u+6*v)*np.cos(36*v)+np.sin(69*u+31*v))*.5
    grad=np.clip(.39+.47*light-.21*u-.23*v+.035*texture,0,1)
    low=np.array((22,59,76) if nucleus else (30,73,69))
    high=np.array((103,170,191) if nucleus else (104,156,123))
    rgb=low+(high-low)*grad[...,None]
    membrane=np.clip(1-abs(r-.963)/.033,0,1)
    rgb=rgb*(1-membrane[...,None])+np.array((173,215,220) if nucleus else (172,217,164))*membrane[...,None]
    mask=np.uint8((r<=1)*255)
    im=s.image
    im.paste(Image.fromarray(np.uint8(rgb)),(0,0),Image.fromarray(mask))
    d=ImageDraw.Draw(im)
    rng=np.random.default_rng(1313)
    for _ in range(150):
        x,y=rng.uniform(-.88,.88,2)
        if x*x+y*y>.83:continue
        if nucleus and ((x+.18)/.44)**2+((y+.04)/.50)**2<1:continue
        r0=rng.uniform(.0018,.0035)*w
        X,Y=cx+rx*x,cy+ry*y
        d.ellipse((X-r0,Y-r0,X+r0,Y+r0),fill=(143,196,173) if not nucleus else (157,187,201))
    width=max(1,w//240)
    if nucleus:
        nx,ny=cx-rx*.18,cy-ry*.04
        nrx,nry=rx*.43,ry*.48
        d.ellipse((nx-nrx,ny-nry,nx+nrx,ny+nry),fill=(69,66,111),outline=(200,177,228),width=width)
        d.ellipse((nx-nrx*.93,ny-nry*.93,nx+nrx*.93,ny+nry*.93),outline=(130,117,185),width=width)
        d.ellipse((nx-nrx*.27,ny-nry*.27,nx+nrx*.27,ny+nry*.27),fill=(183,131,194))
        for k in range(7):
            t=np.linspace(0,2*pi,80)
            d.line([(nx+nrx*(.61*cos(a+.65*k)+.07*cos(4*a)),ny+nry*(.52*sin(a+.4*k)+.07*sin(3*a))) for a in t],fill=(122,112,176),width=width)
        for a,b in ((.54,-.29),(.5,.38),(-.55,.52)):
            x,y=cx+rx*a,cy+ry*b
            ax,ay=rx*.19,ry*.12
            d.ellipse((x-ax,y-ay,x+ax,y+ay),fill=(155,91,66),outline=(243,184,117),width=width)
            d.line([(x-ax*.76+i*ax*.19,y+ay*.53*sin(i*pi*.85)) for i in range(9)],fill=(250,195,135),width=width)
        labels=[('Nhân có màng bao',(nx+nrx*.7,ny-nry*.35),.18),('Ty thể',(cx+rx*.60,cy+ry*.38),.40),('Màng tế bào',(cx+rx*.89,cy+ry*.35),.62)]
    else:
        # No nucleus: a deliberately schematic, unbounded genetic material region.
        t=np.linspace(0,2*pi,250)
        d.line([(cx+rx*(.49*cos(a)+.10*cos(9*a)),cy+ry*(.43*sin(a)+.15*sin(7*a))) for a in t],fill=(252,195,116),width=width*2)
        d.ellipse((cx+rx*.53-width,cy+ry*.35-width,cx+rx*.53+width,cy+ry*.35+width),fill=(143,196,173))
        labels=[('Vật chất di truyền',(cx+rx*.36,cy-ry*.28),.18),('Ribosome',(cx+rx*.53,cy+ry*.35),.40),('Màng tế bào',(cx+rx*.91,cy+ry*.31),.62)]
    for title,(x,y),pos in labels:
        X=w*.70;Y=h*pos
        d.line(((x,y),(w*.67,Y),(X,Y)),fill=ICE,width=width)
        d.ellipse((x-width*1.5,y-width*1.5,x+width*1.5,y+width*1.5),fill=WHITE)
        d.text((X+w*.012,Y),title,font=font(max(9,w//43),True),fill=WHITE,anchor='lm')
    return s


def stand_cyan(size,time):
    s=Stage(size,eye=(.22,.45,4.8),target=(0,0,0),fov=30,seed=1304,backdrop='water',time=time)
    filament(Prop(s,(0,.12,.1),1.2),14)
    filament(Prop(s,(-.33,-.54,-.63),.63),10)
    filament(Prop(s,(.36,.52,-1.4),.47),9)
    water_particles(s,1304,115)
    s.finish()
    w,h=size
    s.draw.text((w*.07,h*.10),'Dạng sợi gồm nhiều tế bào nối tiếp',font=font(max(10,w//44),True),fill=WHITE)
    s.draw.text((w*.07,h*.155),'Vi khuẩn lam thực hiện quang hợp tạo oxy',font=font(max(9,w//53)),fill=ICE)
    return s


def community(size,time,comparative):
    s=Stage(size,eye=(.05,.50,6.0),target=(0,0,0),fov=37,seed=3329,backdrop='water',time=time)
    if comparative:
        # Explicitly arranged as comparative figures rather than a field of relative sizes.
        microbe_shape(Prop(s,(-1.66,.21,0),.72),'filament')
        microbe_shape(Prop(s,(.08,.12,0),.95),'rod')
        microbe_shape(Prop(s,(1.61,.12,0),1.04),'euk')
        water_particles(s,3329,75)
        s.finish()
        w,h=size
        for x,t in ((.25,'Dạng sợi'),(.525,'Dạng que'),(.76,'Nhân thực')):
            s.draw.text((w*x,h*.70),t,font=font(max(10,w//42),True),fill=WHITE,anchor='mm')
    else:
        # Stratified depth of field, physically positioned particles and soft distant cells.
        for i,(x,y,z,scale,kind) in enumerate([
            (-1.33,.27,-.2,.88,'filament'),(.88,.19,-.3,1.0,'euk'),
            (-.25,-.40,.45,.7,'rod'),(1.60,-.48,-.70,.70,'coccus'),
            (-1.7,-.61,-1.2,.47,'rod'),(.15,.68,-1.1,.43,'coccus'),
            (1.25,.77,-1.8,.38,'rod'),(-.5,.69,-2.3,.45,'euk'),
        ]):
            microbe_shape(Prop(s,(x,y,z),scale),kind)
        water_particles(s,3329,240)
        s.finish()
        w,h=size
        s.draw.text((w*.07,h*.08),'Nhiều dạng vi sinh vật cùng hiện diện',font=font(max(10,w//43),True),fill=WHITE)
    return s


def render_micro(key,size,time):
    if key=='BIO004': return stand_cyan(size,time)
    if key=='BIO001': return cutaway(size)
    if key=='BIO026': return cutaway(size,True)
    if key in ('SC029','SC069'): return community(size,time,key=='SC069')
    raise ValueError(key)
