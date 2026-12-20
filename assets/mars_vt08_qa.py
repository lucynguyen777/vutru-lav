"""Procedural Mars classroom shots; no telemetry, NASA images, or mapped data."""
from functools import lru_cache
from math import cos, sin, pi, exp
import numpy as np
from PIL import Image

from engine.canvas import Stage, Prop, WHITE, ICE, font, tone, unit


LABELS={
    'SC021':'Vách đá phân tầng và khí quyển bụi · Địa hình minh họa',
    'GEO001':'Đá trầm tích phân lớp · Mẫu dựng, không phải ảnh mẫu thật',
    'GEO007':'Hố va chạm đơn giản · Hình thái tổng hợp, không theo tỷ lệ',
    'CAM018':'Bay lên từ Sao Hỏa · Một quỹ đạo máy, không hòa trộn cảnh',
}
SOURCES={
    'GEO001':'https://science.nasa.gov/resource/perseverance-captures-image-of-kodiak/',
    'SC021':'https://science.nasa.gov/resource/perseverance-view-of-the-delta-in-jezero-crater/',
    'GEO007':'https://science.nasa.gov/photojournal/a-young-fresh-crater-in-hellespontus/',
    'CAM018':'https://science.nasa.gov/mars/facts/',
}


def _mix(a,b,t):
    t=np.asarray(t)[...,None]
    return np.asarray(a)*(1-t)+np.asarray(b)*t


def _stone(p):
    """One layered solid: contours agree at face boundaries."""
    rng=np.random.default_rng(115)
    theta=np.linspace(0,2*pi,19,endpoint=False)
    jitter=rng.uniform(.79,1.13,len(theta))
    radial=1.04+.055*np.sin(5*theta)
    levels=np.array((-.66,-.48,-.42,-.27,-.23,-.02,.04,.195,.25,.43,.50,.61))
    profile=(.69,.98,1.025,1.074,1.02,1.07,1.10,1.015,1.,.91,.87,.72)
    height=np.array([l+.10*np.sin(theta-.65)*(1+.42*l)+.045*np.cos(3*theta+2.7*l) for l in levels])
    rough=rng.uniform(.86,1.13,(len(levels),len(theta)))
    colors=(
        (109,65,48),(151,92,67),(178,110,86),(136,80,58),(205,143,108),
        (129,76,63),(181,114,87),(160,100,77),(219,160,118),(151,95,77),(181,131,101))
    rings=[]
    for i,(h,r) in enumerate(zip(height,profile)):
        shape=r*jitter*radial*rough[i]
        point=np.stack((1.35*shape*np.cos(theta),h,.88*shape*np.sin(theta)),axis=1)
        rings.append(point)
    for i,(a,b) in enumerate(zip(rings,rings[1:])):
        for j in range(len(theta)):
            k=(j+1)%len(theta)
            light=.64+.45*max(0,sin(theta[j]+.62))+.10*rng.random()
            color=tuple(tone(colors[i],light))
            p.poly((a[j],a[k],b[k],b[j]),color)
            if i in (1,3,5,8):
                p.line((b[j]+(.006,0,.007),b[k]+(.006,0,.007)),tone(color,.86),max(1,p.stage.w//1400))
    top=rings[-1]
    for j in range(len(theta)):
        k=(j+1)%len(theta)
        tint=tone((192,132,99),.91+.23*rng.random())
        p.poly((top[j],top[k],(.10,.66,.03)),tint)
    # Sediment grains seat on actual triangle faces, not above the rock.
    center=np.array((.10,.66,.03))
    for _ in range(205):
        i=rng.integers(len(top))
        ab=np.sort(rng.random(2))
        uvw=np.diff([0,*ab,1])
        xyz=uvw[0]*top[i]+uvw[1]*top[(i+1)%len(top)]+uvw[2]*center
        xyz+=np.array((0.,.006,.008))
        p.dot(xyz,rng.uniform(.006,.015),tone((147,104,82),rng.uniform(.85,1.21)))


def draw_sediment(p):
    _stone(p)


def _crater_surface(x,z):
    radius=np.hypot(x,z)
    theta=np.arctan2(z,x)
    r=radius*(1+.040*np.sin(theta*4)+.023*np.cos(theta*7-1.4))
    bowl=-.57*np.maximum(0,1-r**1.97)
    rim=.242*np.exp(-((r-1.00)/.108)**2)
    apron=.095*np.exp(-((r-1.24)/.34)**2)*(.58+.36*np.cos(theta*7.2+np.sin(theta*9))**2)
    micro=.022*np.sin(x*17+7*z)*np.cos(z*14-x*4)+.010*np.sin(28*x-15*z)
    return -.39+bowl+rim+apron+micro, r


def draw_crater(p):
    x=np.linspace(-1.83,1.83,76)
    zz,xx=np.meshgrid(x,x,indexing='ij')
    height,r=_crater_surface(xx,zz)
    dvz,dvx=np.gradient(height,x,x)
    illum=np.maximum(.13,(.58*dvx+.44*dvz+.685)/np.sqrt(1+dvx**2+dvz**2))
    angle=np.arctan2(zz,xx)
    rough=.05*np.sin(38*zz-20*xx)+.035*np.cos(33*xx+30*zz)
    rays=np.exp(-((r-1.28)/.30)**2)*(.5+.5*np.cos(31*angle+np.cos(12*angle)))**5
    blend=np.clip(.62+.14*np.sin(xx*3.8+zz*2.8)+.09*np.cos(11*zz+8*xx)+rough+.20*rays,0,1)
    colors=_mix((103,69,66),(223,170,131),blend)
    colors=np.uint8(colors*(.52+.54*illum[...,None]))
    # Discard the square corners so the teaching relief has an eroded outline.
    mask=(r[:-1,:-1]<1.79)&(r[:-1,1:]<1.79)&(r[1:,1:]<1.79)&(r[1:,:-1]<1.79)
    grid=np.stack((xx,height,zz),axis=-1)
    pts=p.center+p.scale*grid
    _quads(p.stage,pts,colors,mask)


def _quads(stage,grid,colors,mask=None):
    xyz=grid.reshape(-1,3)-stage.eye
    depth=(xyz @ stage.forward).reshape(grid.shape[:-1])
    denom=np.maximum(stage.near,depth.ravel())
    xy=np.stack((stage.w*.5+stage.scale*(xyz@stage.right)/denom,
                 stage.h*.46-stage.scale*(xyz@stage.up)/denom),axis=1)
    xy=xy.reshape(*depth.shape,2)
    a,b,c,d=depth[:-1,:-1],depth[:-1,1:],depth[1:,1:],depth[1:,:-1]
    keep=(a>stage.near)&(b>stage.near)&(c>stage.near)&(d>stage.near)&((a+b+c+d)*.25<stage.far)
    if mask is not None:
        keep &= mask
    for j,i in zip(*np.nonzero(keep)):
        tr=xy[[j,j,j+1,j+1],[i,i+1,i+1,i]]
        if np.max(tr[:,0])<0 or np.min(tr[:,0])>=stage.w or np.max(tr[:,1])<0 or np.min(tr[:,1])>=stage.h:
            continue
        stage.queue.append(((a[j,i]+b[j,i]+c[j,i]+d[j,i])*.25,stage.draw.polygon,
                            ([tuple(q) for q in tr],tuple(colors[j,i]))))


def _terrain(x,z):
    # Horizontal terrace layers on eroded concentric loci; two separate mesas
    # plus a distant crater wall create real depth rather than a flat overlay.
    waves=.044*np.sin(x*1.8+z*.59)+.027*np.cos(5.3*x-3.3*z)
    dust=.022*np.sin(13*x+11*z)+.012*np.sin(24*z-18*x)
    hill=0
    for cx,cz,sx,sz,amp in ((-1.5,-1.7,3.05,2.14,1.68),(2.85,-4.9,3.35,2.6,1.91),
                           (-3.9,-7.5,3.5,2.7,.95),(5.0,-9.4,5.0,2.1,1.03)):
        rx=(x-cx+.16*np.sin(z*1.7))/sx
        rz=(z-cz+.15*np.sin(x*2.4))/sz
        d=np.clip(1-(abs(rx)**3.4+abs(rz)**2.8)**.46,0,.81)
        rise=amp*(.53*d+.59*np.floor(d*12)/12)
        hill=np.maximum(hill,rise)
    wall=.81*np.exp(-((z+12.2+.56*np.sin(x*.79))/2.3)**2)*(.66+.26*np.cos(x*.7)+.1*np.sin(x*1.8))
    return -.93+hill+wall+waves+dust


def draw_mars_stage(stage):
    w,h=stage.w,stage.h
    for i in range(h):
        clr=_mix((67,63,79),(207,138,99),min(1.,(i/(h*.69))**.79))
        stage.draw.line((0,i,w,i),fill=tuple(np.uint8(clr)))
    x=np.linspace(-19,19,176);z=np.linspace(-21,8,170)
    xx,zz=np.meshgrid(x,z)
    hs=_terrain(xx,zz)
    dvz,dvx=np.gradient(hs,z,x)
    light=np.maximum(.14,(.64*dvx+.48*dvz+.60)/np.sqrt(1+dvx**2+dvz**2))
    bands=np.sin(38*(hs+.028*xx+.022*np.cos(zz*1.16)))
    grit=.030*np.sin(xx*43+zz*22)+.029*np.cos(33*xx-19*zz)
    bands*=.08+.09*np.clip((hs+.87),0,1)
    height=np.clip((hs+.98)/2.1,0,1)
    clr=_mix((124,76,60),(219,150,109),np.clip(.30+.31*height+bands+grit,0,1))
    clr *= (.55+.55*light[...,None])
    depth=(np.stack((xx,hs,zz),axis=-1)-stage.eye)@stage.forward
    fog=np.clip((depth-4.5)/31,0,.61)
    rgb=np.uint8(_mix(clr,(192,124,93),fog))
    grid=np.stack((xx,hs,zz),axis=-1)
    _quads(stage,grid,rgb)
    # Continuous seams projected along terrain cells; not painted as a
    # screen-space grid. Their position follows the strata and camera.
    elevations=hs+.027*xx+.009*np.cos(4*zz)
    slope=np.abs(dvx)+np.abs(dvz)
    active=(hs[:-1,:-1]>-.83)&(slope[:-1,:-1]>.37)
    for j,i in zip(*np.nonzero(active)):
        nodes=grid[[j,j,j+1,j+1],[i,i+1,i+1,i]]
        levels=elevations[[j,j,j+1,j+1],[i,i+1,i+1,i]]
        rgb0=rgb[j,i]
        for q in range(int(np.ceil((levels.min()+1)*10)),int(np.floor((levels.max()+1)*10))+1):
            level=q*.1-1
            clipped=[]
            for n in range(4):
                k=(n+1)%4
                a,b=levels[n],levels[k]
                if min(a,b)<=level<max(a,b):
                    f=(level-a)/(b-a)
                    world=nodes[n]*(1-f)+nodes[k]*f
                    clipped.append(world+np.array((0.,.001,.004)))
            if len(clipped)>=2:
                stage.line(clipped[:2],tone(rgb0,.73 if q%3==0 else .86),max(1,w//950))
    rng=np.random.default_rng(801)
    for a,b,r in zip(rng.uniform(-8,8,205),rng.uniform(-10,7,205),
                     np.exp(rng.uniform(np.log(.017),np.log(.22),205))):
        y=float(_terrain(a,b))
        col=(136,91,79) if rng.random()>.36 else (105,68,57)
        edges=[(a+r*cos(t),y+.012,b+r*sin(t)) for t in np.linspace(0,2*pi,6,endpoint=False)]
        top=(a-r*.19,y+.55*r,b-r*.14)
        for j in range(len(edges)):
            stage.poly((edges[j],edges[(j+1)%len(edges)],top),
                       tone(col,.76+.27*cos(j*1.09-.71)))
    stage.finish()
    return stage


def _leader(stage,x,y,pt,caption):
    d=stage.draw;w=stage.w;h=stage.h
    sx,sy=w*x,h*y
    d.line((tuple(pt),(max(pt[0]+w*.027,sx-w*.074),sy),(sx-w*.012,sy)),
           fill=(178,204,219),width=max(1,w//850))
    a,b=pt; r=max(1,w//580)
    d.ellipse((a-r,b-r,a+r,b+r),fill=WHITE)
    d.text((sx,sy),caption,font=font(max(8,w//54),True),fill=WHITE,anchor='lm')


def standalone(key,size,time):
    if key=='GEO001':
        stage=Stage(size,eye=(2.76,2.10,5.2),target=(.42,.06,0),fov=36,seed=801,backdrop='lab',time=time)
        p=Prop(stage,(-.23,0,0),1)
        draw_sediment(p)
        # True 10:1 teaching scale: one scene unit = 10 cm in this diagram.
        # Tick marks and rock share the same projection and orientation.
        for j in range(12):
            x=-1.14+j*.1
            col=(211,224,225) if j%2 else (66,86,103)
            p.poly(((x,-.63,1.40),(x+.10,-.63,1.40),(x+.10,-.63,1.61),(x,-.63,1.61)),col)
        stage.finish()
        if stage.w>=520:
            u,v,_=stage.project(p.point((-.52,-.63,1.60)))
            stage.draw.text((stage.w*.067,stage.h*.772),'Thước mô hình (cm)',
                            font=font(max(9,stage.w//63)),fill=ICE,anchor='lm')
            for i in (0,4,8,12):
                u,v,_=stage.project(p.point((-1.14+i*.1,-.63,1.40)))
                stage.draw.text((u,v-6),str(i),font=font(max(8,stage.w//75),True),fill=WHITE,anchor='ms')
            a,b,g=stage.project(p.point((.85,.23,.68)))
            _leader(stage,.731,.291,(a,b),'Các lớp trầm tích')
        return stage
    stage=Stage(size,eye=(2.33,4.55,5.14),target=(.36,-.29,0),fov=38,
                seed=807,backdrop='lab',time=time)
    p=Prop(stage,(-.40,0,0),1)
    draw_crater(p)
    stage.finish()
    if stage.w>=550:
        for x,y,q,txt in ((.72,.199,(.17,-.56),'Lòng hố dạng bát'),
                          (.75,.34,(1.04,.04),'Vành hố nhô cao'),
                          (.74,.515,(1.37,.60),'Vật liệu bị bắn ra')):
            a,b=q
            u,v,_=stage.project(p.point((a,float(_crater_surface(a,b)[0]),b)))
            _leader(stage,x,y,(u,v),txt)
    return stage


def ascent_pose_parameters(t):
    t=np.clip(t,0,1)
    u=t*t*(3-2*t)
    # One continuous ascent on a spherical stage. Camera stays outside
    # nominal radius R=3 while pitching from nearly tangent to nadir.
    theta=.14+.34*u
    up=np.array((np.sin(theta),.24+u*.15,np.cos(theta)))
    up=unit(up)
    tangent=unit(np.cross((0.,1.,0.),up))
    alt=.042+10.65*(np.exp(3.5*u)-1)/np.expm1(3.5)
    eye=up*(3+alt)
    tilt=(.196+u*(pi/2-.196))
    look=tangent*np.cos(tilt)-up*np.sin(tilt)
    target=eye+4*look
    # The camera orientation follows a transported tangent. Radial-up would
    # become singular at nadir, so use the actual pitch plane's normal.
    right=unit(np.cross(tangent,up))
    screen_up=unit(np.cross(right,look))
    return tuple(eye),tuple(target),36.,tuple(screen_up)


@lru_cache(maxsize=1)
def _sphere_basis():
    r=np.random.default_rng(703)
    dirs=r.normal(size=(36,3))
    dirs/=np.linalg.norm(dirs,axis=1,keepdims=True)
    return dirs,r.uniform(0,2*pi,36)


def _globe_detail(ux,uy,uz):
    out=np.zeros_like(ux)
    vec,phi=_sphere_basis()
    for level,f in enumerate((4,8.5,21,47,116,278,675,1580,3470)):
        for j in range(4):
            idx=level*4+j
            a,b,c=vec[idx]*f
            out += (.64**level)*.25*np.sin(a*ux+b*uy+c*uz+phi[idx])
    return out


def ascent_stage(size,time,view=None):
    eye,target,fov,up=ascent_pose_parameters(time)
    if view is not None:
        eye,target,fov,up=view.eye,view.target,view.fov,view.up
    stage=Stage(size,eye=eye,target=target,fov=fov,up=up,seed=818,backdrop='space',time=time)
    w,h=size
    sy,sx=np.mgrid[:h,:w].astype('float32')
    px=(sx-w*.5)/stage.scale
    py=(h*.46-sy)/stage.scale
    vx=np.empty((h,w,3),dtype=np.float32)
    for i in range(3):
        vx[...,i]=stage.forward[i]+px*stage.right[i]+py*stage.up[i]
    vx/=np.linalg.norm(vx,axis=-1,keepdims=True)
    eye=np.asarray(eye,np.float32)
    b=np.sum(vx*eye,axis=-1)
    c=eye@eye-9.
    disc=b*b-c
    distance=-b-np.sqrt(np.maximum(disc,0))
    ground=(disc>0)&(distance>=0)&(b<0)
    pos=eye+vx*np.maximum(distance,0)[...,None]
    nx,ny,nz=np.moveaxis(pos/3.,-1,0)
    n=_globe_detail(nx,ny,nz)
    major=np.sin(nx*8.0-ny*4.4+2.7*np.sin(nz*7.8))+np.sin(ny*8.2+nx*3.6)
    streak=n*.55
    rub=np.clip(.53+.40*n+.12*major+.07*np.cos(16*nz+18*ny),0,1)
    color=_mix((83,39,34),(226,141,94),rub)
    light=np.clip((-.30*nx+.46*ny+.83*nz)*.75+.32,.15,1)
    bumps=np.clip(1+1.02*streak,.67,1.31)
    rgb=color*(light*bumps)[...,None]
    # Chord-dependent extinction for the thin atmospheric limb and dusty
    # near horizon. This is teaching art, not radiative-transfer output.
    limb=np.sqrt(np.maximum(eye@eye-b*b,0))
    sky=np.asarray(stage.image,np.float32)
    # For a near-surface camera, upward-looking rays also see local dust.
    # Use a smooth path-length term instead of a hard cutoff at tangency.
    e=np.linalg.norm(eye)
    lower=np.maximum(limb-3.,0)
    tangent_haze=.54*np.exp(-lower/.076)*np.clip(-b/(e*.25)+.46,0,1)
    overhead=.34*np.exp(-(e-3.)/.095)*np.exp(-np.maximum(b/e,0)*5.3)
    scatter=np.clip(tangent_haze+overhead,0,.78)
    air=np.array((205,132,91))
    sky=_mix(sky,air,scatter)
    foreshorten=np.clip(np.sum(pos/3.*(-vx),axis=-1),0,1)
    atmospheric=(.40*np.maximum(1-foreshorten,0)**3.4+.14*np.clip(distance/8,0,1))
    rgb=_mix(rgb,(190,122,88),atmospheric)
    composite=np.where(ground[...,None],rgb,sky)
    stage.image.paste(Image.fromarray(np.uint8(np.clip(composite,0,255))))
    if w>=550:
        stage.draw.text((w*.068,h*.115),'Cao độ tăng · Góc máy liên tục',
                        font=font(max(9,w//53),True),fill=WHITE)
    return stage
