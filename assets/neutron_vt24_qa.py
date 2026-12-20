"""VT24: schematic dipoles, rotating pulsar and true CPU polar camera orbit."""
from math import asin, cos, pi, sin, sqrt

import numpy as np
from PIL import Image, ImageDraw

from engine.canvas import Stage, font

LABELS = {
    'AST006': 'Pulsar minh họa · Hai chùm phát xạ, không theo tỷ lệ',
    'AST026': 'Magnetar minh họa · Màu và mật độ đường từ không phải số đo',
    'SC013': 'Chùm phát xạ quét qua hướng nhìn · Xung minh họa',
    'SC052': 'Lưỡng cực giản lược · Đường sức là quy ước, không phải vật chất',
    'CAM012': 'Quỹ đạo qua vùng cực · Tiêu cự cố định, không theo tỷ lệ',
}
GOLD=(252,180,100)
ICE=(110,213,248)
WHITE=(223,242,253)
VIOLET=(219,131,253)
AXIS=(127,156,204)


def polar_pose(time):
    t=float(np.clip(time,0.,1.))
    t=t*t*(3.-2.*t)
    a=.32+2.54*t
    radius=8.45
    return (0.,radius*sin(a),radius*cos(a)),(0.,0.,0.),43.,(1.,0.,0.)


def field_line(shell,azimuth,surface=.62,count=63):
    """Vacuum dipole schematic r=L sin²(theta); both ends meet the star."""
    theta=np.linspace(asin(sqrt(surface/shell)),pi-asin(sqrt(surface/shell)),count)
    r=shell*np.sin(theta)**2
    return np.stack((r*np.sin(theta)*cos(azimuth),r*np.cos(theta),r*np.sin(theta)*sin(azimuth)),axis=1)


def _alignment(tilt,phase):
    ct,st,cp,sp=cos(tilt),sin(tilt),cos(phase),sin(phase)
    yrot=np.array(((cp,0.,sp),(0.,1.,0.),(-sp,0.,cp)))
    zrot=np.array(((ct,-st,0.),(st,ct,0.),(0.,0.,1.)))
    return yrot @ zrot


def _note(draw,xy,words,size,fill=WHITE,bold=True,anchor='la'):
    draw.text(xy,words,font=font(size,bold),fill=fill,anchor=anchor)


def _sphere_halo(stage,cx,cy,glow,color):
    x0,y0=int(cx-2*glow),int(cy-2*glow)
    d=max(2,int(glow*4)+1)
    x,y=np.meshgrid(np.arange(d)+x0,np.arange(d)+y0)
    alpha=(np.exp(-((x-cx)**2+(y-cy)**2)/glow**2)*145).astype(np.uint8)
    stage.image.paste(color,(x0,y0,x0+d,y0+d),Image.fromarray(alpha))


def _rotator(stage,mode,t):
    magnet=mode=='AST026'
    diagram=mode=='SC052'
    with_beam=not(magnet or diagram)
    tilt=.56 if with_beam else .37
    phase=2*pi*t if mode=='SC013' else 1.13
    orientation=_alignment(tilt,phase)
    axis=orientation[:,1]
    cx,cy,dist=stage.project((0,0,0))
    radius=.62
    _sphere_halo(stage,cx,cy,stage.scale*.92/dist,(88,30,109) if magnet else (39,74,121))
    if not diagram:
        stage.sphere((0,0,0),radius,((95,43,100),(208,115,201),(255,222,213)) if magnet else
              ((41,75,140),(91,190,232),(227,240,254)),kind='rock',seed=26,phase=phase*.23)
    else:
        stage.sphere((0,0,0),radius,((35,54,84),(67,100,147),(115,149,182)),kind='rock',seed=56)
    if magnet or diagram or mode=='CAM012':
        for i,shell in enumerate((1.03,1.32,1.66,2.03)):
            for j,p in enumerate(np.linspace(0,pi*2,8,endpoint=False)):
                template=field_line(shell,float(p)) @ orientation.T
                if mode=='CAM012':
                    color=(43+i*7,117+i*9,163+i*13)
                elif magnet:
                    color=(108+i*14,56+i*6,142+i*17) if j%2==0 else (117+i*12,67+i*9,167+i*12)
                else:
                    color=(45+i*7,151+i*14,174+i*16)
                stage.line(template,color,max(1,stage.w//1100))
    if with_beam:
        basis_x,basis_z=orientation[:,0],orientation[:,2]
        for sign in (-1,1):
            length=1.82 if mode in ('AST006','CAM012') else 2.12
            for idx,a in enumerate(np.linspace(0,2*pi,16,endpoint=False)):
                spread=cos(a)*basis_x+sin(a)*basis_z
                # Lines show the extent of an illustrative cone, not jets of gas.
                edge=sign*axis*length+spread*.25
                strength=(.45+.48*sin((idx/16)*pi))
                c=(int(61*strength),int(171*strength),int(236*strength))
                stage.line((sign*axis*.62,sign*axis*1.29+spread*.095,edge),c,max(1,stage.w//1260))
            stage.line((sign*axis*.63,sign*axis*1.72,sign*axis*(length-.12)),ICE,max(2,stage.w//500))
            stage.dot(sign*axis*.61,.09,GOLD)
    if mode in ('SC013','SC052','CAM012'):
        # Rotation axis is geometrically separate from the tilted dipole.
        for a in np.arange(-2.26,2.18,.16):
            stage.line(((0,a,0),(0,a+.08,0)),AXIS,1)


def _pulse_card(out,t):
    w,h=out.size
    d=ImageDraw.Draw(out)
    if w<640:
        return
    x,y=w*.62,h*.29
    _note(d,(x,y),'Khi chùm quét qua hướng nhìn',max(12,w//46),ICE)
    _note(d,(x,y+h*.063),'Máy thu ghi một xung.',max(11,w//50),WHITE,False)
    left,right,top,bottom=x,w*.946,h*.47,h*.642
    d.line((left,bottom,right,bottom),fill=AXIS,width=2)
    p=np.linspace(0.,1.,150)
    signal=np.exp(-((p-.57)/.065)**2)
    points=[(left+s*(right-left),bottom-value*(bottom-top)) for s,value in zip(p,signal)]
    d.line(points,fill=GOLD,width=max(2,w//470))
    at=float(np.clip(t,0.,1.))
    xa=left+at*(right-left)
    d.line((xa,bottom,xa,top),fill=WHITE,width=1)
    _note(d,(left,bottom+h*.033),'Một vòng quay minh họa',max(10,w//60),ICE,False)


def neutron_image(key,size,time=.4):
    t=float(np.clip(time,0.,1.))
    w,h=size
    if key=='CAM012':
        eye,target,fov,up=polar_pose(t)
    elif key=='SC013':
        eye,target,fov,up=(2.4,1.45,7.0),(.99,0,0),42.,(0,1,0)
    elif key=='AST026':
        eye,target,fov,up=(2.64,.87,6.92),(0.,-.05,0.),39.,(0,1,0)
    elif key=='SC052':
        eye,target,fov,up=(1.15,.88,6.43),(0.,-.09,0.),38.,(0,1,0)
    else:
        eye,target,fov,up=(1.15,.85,6.43),(0.,-.02,0.),42.,(0,1,0)
    stage=Stage(size,eye=eye,target=target,fov=fov,up=up,seed=2412,time=t)
    _rotator(stage,key,t)
    im=stage.finish()
    d=ImageDraw.Draw(im)
    if key=='SC013':
        _pulse_card(im,t)
    elif w>=640:
        if key=='SC052':
            _note(d,(w*.041,h*.08),'Lưỡng cực từ nghiêng',max(18,w//34),WHITE)
            _note(d,(w*.043,h*.16),'Trục quay nét đứt · Đường sức cong',max(12,w//49),ICE,False)
        if key=='AST026':
            _note(d,(w*.042,h*.08),'Sao neutron có từ trường rất mạnh',max(18,w//38),WHITE)
            _note(d,(w*.043,h*.157),'Vòng màu biểu diễn hình học từ trường.',max(12,w//49),VIOLET,False)
    return im
