"""VT11 stellar black-hole and safe fly-through, procedural CPU previews."""
from functools import lru_cache
from math import cos, sin

import numpy as np
from PIL import Image, ImageDraw

from engine.canvas import Stage, font

LABELS = {
    'AST028': 'Minh họa đĩa bồi tụ · Không phải ảnh quan sát',
    'CAM016': 'Máy quay lướt ngoài đĩa · Không mô tả hành trình thật',
}
INNER, OUTER = .71, 2.25
HORIZON_PROXY = .62
FOV = 40.


def fly_pose(time):
    """A smooth flyby, entering the wide shot and leaving on the other side.

    Path remains outside the accretion disk's outer radius. The near plane
    guards the projection and does not represent an event horizon.
    """
    u=float(np.clip(time,0.,1.))
    u=u*u*(3.-2.*u)
    radius=9.1-2.5*sin(np.pi*u)**2
    phase=-.67+1.48*u
    return (radius*sin(phase),1.55+1.61*u,radius*cos(phase)), (-.23+.44*u,-.14,0.), FOV, .20, 140.


@lru_cache(maxsize=6)
def _pixel_grid(w,h):
    y,x=np.mgrid[:h,:w].astype(np.float32)
    return x,y


def _disk_color(radius,phi,t):
    radius=np.maximum(radius,INNER)
    flow=phi-.50*t+5*np.log(radius)
    ropes=.14*np.cos(5*flow+18*radius)+.10*np.cos(12*flow+39*radius)+.07*np.sin(15*flow-82*radius)
    tufts=.055*np.sin(39*flow+22*radius)*np.cos(128*radius)+.023*np.cos(90*flow+31*radius)
    temper=np.exp(-1.75*(radius-INNER))
    luminosity=np.clip((.61+ropes+tufts)*(.43+.57*temper),0,1)
    return np.stack((116+175*luminosity,47+198*luminosity,20+161*luminosity),axis=-1)


def _mix(base, colors, alpha):
    return base * (1-alpha[...,None])+np.minimum(255.,colors)*alpha[...,None]


def stellar_hole_image(key,size,time=.4):
    w,h=size
    is_cam=key=='CAM016'
    eye,target,fov,near,far=fly_pose(time) if is_cam else ((2.29,1.89,7.0),(0.,-.12,0.),38.,.20,140.)
    stage=Stage(size,eye=eye,target=target,fov=fov,near=near,far=far,seed=2707,time=time)
    sky=np.asarray(stage.image).astype(np.float32)
    x,y=_pixel_grid(w,h)
    v=(x-w*.5)/stage.scale
    s=-(y-h*.46)/stage.scale
    right,up,forward=(np.asarray(vec,dtype=np.float32) for vec in (stage.right,stage.up,stage.forward))
    dx,dy,dz=(forward[i]+v*right[i]+s*up[i] for i in range(3))
    # Euclidean rays from an actual camera intersect the disk plane. Shadows
    # and the upper luminous arc are qualitative, not GR ray-tracing.
    plane_t=-eye[1]/np.where(np.abs(dy)>1e-6,dy,1e-6)
    wx,wz=eye[0]+plane_t*dx,eye[2]+plane_t*dz
    q=np.hypot(wx,wz)
    r2=dx**2+dy**2+dz**2
    origin_dot=eye[0]*dx+eye[1]*dy+eye[2]*dz
    discr=origin_dot**2-r2*(sum(c*c for c in eye)-HORIZON_PROXY**2)
    sphere_t=(-origin_dot-np.sqrt(np.maximum(discr,0)))/r2
    is_shadow=(discr>=0)&(sphere_t>near)
    xx,yy,center_depth=stage.project((0,0,0))
    px,py=(x-xx)/(stage.scale/center_depth),(y-yy)/(stage.scale/center_depth)
    r=np.hypot(px,py)
    half=np.clip(1.0+.275*px,0.6,1.3)
    glow=np.exp(-(r/2.1)**2)
    sky=_mix(sky,np.array([126.,45.,33.]),.19*glow*half)
    far_upper=np.exp(-((np.sqrt(px**2+((py+.33)/.86)**2)-.93)/.105)**2)
    far_lower=np.exp(-((np.sqrt(px**2+((py-.05)/.64)**2)-.82)/.047)**2)
    upper_mask=np.clip((-py+.02)/.13,0.,1.)
    lower_mask=np.clip(py/.17,0.,1.)
    variations=.73+.12*np.cos(13*px+9*py+.6*time)+.08*np.sin(48*px-15*py)
    sky=_mix(sky,np.array([255.,163.,97.]),.87*far_upper*half*upper_mask*variations)
    sky=_mix(sky,np.array([220.,108.,66.]),.53*far_lower*half*lower_mask)
    limb=np.exp(-((r-.631)/.018)**2)
    sky=_mix(sky,np.array([255.,165.,102.]),.55*limb*(.70+.20*np.sin(3*np.arctan2(py,px))))
    sky=np.where(is_shadow[...,None],np.array([3.,6.,13.]),sky)
    angle=np.arctan2(wz,wx)
    colors=_disk_color(q,angle,time) * half[...,None]
    window=np.clip((q-INNER)/.065,0.,1.)*np.clip((OUTER-q)/.35,0.,1.)
    visibility=(plane_t>=near)&(plane_t<far)&(~is_shadow|(plane_t<sphere_t))
    sky=_mix(sky,colors,window*visibility)
    im=Image.fromarray(np.clip(sky,0.,255.).astype(np.uint8))
    if w>=640 and key=='AST028':
        d=ImageDraw.Draw(im)
        d.line((w*.23,h*.185,w*.37,h*.22,w*.451,h*.244),fill=(255,192,140),width=max(1,w//700))
        d.text((w*.045,h*.12),'Vệt sáng cong minh họa',font=font(w//47,True),fill=(246,191,148))
        d.line((w*.72,h*.63,w*.60,h*.63,w*.555,h*.55),fill=(160,214,245),width=max(1,w//700))
        d.text((w*.73,h*.607),'Đĩa bồi tụ',font=font(w//47,True),fill=(160,214,245))
    return im
