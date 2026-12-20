"""VT27: explanatory binary black-hole and gravitational-wave graphics."""
from functools import lru_cache
from math import cos, pi, sin

import numpy as np
from PIL import Image, ImageDraw
from engine.canvas import Stage, font

LABELS = {
    'AST009': 'Cặp hố đen minh họa · Vùng tối và biến dạng nền là quy ước',
    'SC004': 'Ba giai đoạn định tính · Không theo tỷ lệ, không phải mô phỏng số',
    'CAM015': 'Máy quay lướt qua hai hố đen · Điểm ngắm cố định',
    'GFX017': 'Tín hiệu giả lập, không phải dữ liệu LIGO/GWOSC',
}
ICE=(140,219,247)
WHITE=(225,241,255)
GOLD=(255,183,118)
PURPLE=(195,146,242)
LINE=(64,105,145)
INK=(8,15,30)


def _note(d,xy,caption,size,col=WHITE,bold=True,anchor='la'):
    d.text(xy,caption,font=font(size,bold),fill=col,anchor=anchor)


def merger_flyby_pose(time):
    u=float(np.clip(time,0.,1.))
    u=u*u*(3.-2.*u)
    return (-4.0+8.0*u,1.80+.57*u,7.48-.86*sin(pi*u)),(0.,.07,0.),39.,(0.,1.,0.)


def phase_model(name):
    if name=='first':
        return (((-.96,0.,-.14),.44),((.79,0.,.20),.36))
    if name=='near':
        return (((-.46,0.,-.19),.44),((.37,0.,.31),.36))
    if name=='last':
        return (((0.,0.,0.),.57),)
    raise ValueError(name)


@lru_cache(maxsize=4)
def _world_sky(w,h):
    y,x=np.mgrid[:h,:w].astype(np.float32)
    return x,y


def _mix(background,colors,alpha):
    return background*(1-alpha[...,None])+np.asarray(colors)*alpha[...,None]


def _binary_frame(size,eye,target,fov,phase,marker=False,grid=False):
    w,h=size
    stage=Stage(size,eye=eye,target=target,fov=fov,seed=2717,time=.42)
    xx,yy=_world_sky(w,h)
    objects=[]
    for c,r in phase_model(phase):
        x,y,z=stage.project(c)
        objects.append((x,y,z,r*stage.scale/z))
    vx=(xx-w/2)/h
    vy=(yy-h*.46)/h
    cloud=np.exp(-((vy*.83+vx*.27)/.19)**2)
    waves=.67+.16*np.sin(39*vx-9*vy+.8*np.cos(42*vy))+.11*np.cos(62*vy+39*vx)
    plate=np.asarray(stage.image).astype(np.float32)
    plate=_mix(plate,np.array([97,116,178],dtype=np.float32),.23*cloud*waves)
    samplex,sampley=xx.copy(),yy.copy()
    for x,y,z,r in objects:
        dx,dy=xx-x,yy-y
        dist2=(dx*dx+dy*dy)/max(1,r*r)
        map_scale=.14*np.exp(-dist2*.25)/(dist2+.33)
        samplex-=dx*map_scale
        sampley-=dy*map_scale
    lon=np.clip(np.rint(samplex),0,w-1).astype(int)
    lat=np.clip(np.rint(sampley),0,h-1).astype(int)
    base=plate[lat,lon]
    if grid:
        # Conceptual map of propagating distortions, not the strain at a detector.
        rgrid=np.hypot(vx,1.35*vy)
        gradient=np.exp(-((rgrid-.41)/.32)**2)*(0.6+.40*np.cos(2*np.arctan2(vy,vx)))
        delay={'first':.22,'near':.35,'last':1.1}[phase]
        gain={'first':.20,'near':.70,'last':.54}[phase]
        angle=np.arctan2(vy,vx)
        ripple=28*rgrid-delay+.11*np.sin(2*angle)
        signal=np.exp(-((np.sin(ripple))/.19)**2)
        base=_mix(base,np.array([119.,140.,210.],dtype=np.float32),gain*gradient*signal)
    for x,y,z,r in sorted(objects,key=lambda o:-o[2]):
        u,v=(xx-x)/r,(yy-y)/r
        p=np.hypot(u,v)
        a=np.arctan2(v,u)
        rim=np.exp(-((p-1.05)/.085)**2)
        plume=.63+.30*np.cos(a+.77)+.07*np.cos(5*a)
        base=_mix(base,np.array([188.,169.,245.],dtype=np.float32),np.clip(.83*rim*plume,0.,.89))
        disk=np.clip((.985-p)*r+.5,0.,1.)
        base=_mix(base,np.array([2.,5.,13.],dtype=np.float32),disk)
    im=Image.fromarray(np.clip(base,0,255).astype(np.uint8))
    if marker:
        d=ImageDraw.Draw(im)
        mx,my,_=stage.project((0.,-1.21,-.58))
        r=max(5,w//134)
        d.ellipse((mx-r,my-r,mx+r,my+r),outline=ICE,width=max(1,w//700))
        d.line((mx-r*1.8,my,mx+r*1.8,my),fill=ICE,width=max(1,w//800))
        d.line((mx,my-r*1.8,mx,my+r*1.8),fill=ICE,width=max(1,w//800))
        if w>=640:
            _note(d,(w*.044,h*.08),'Lướt ngang, giữ hướng nhìn vào tâm cặp',w//37,WHITE)
            _note(d,(w*.044,h*.154),'Dấu tròn là mốc cố định để đọc góc máy.',w//48,ICE,False)
    return im


def _sequences(im):
    d=ImageDraw.Draw(im)
    _note(d,(47,36),'Ba giai đoạn hợp nhất hố đen',43)
    _note(d,(48,97),'Hình hai vùng tối và các gợn là minh họa hình học.',25,ICE)
    for i,(phase,title,desc) in enumerate((('first','1 · Tiến gần','Hai hố đen quay quanh nhau.'),
              ('near','2 · Hợp nhất','Hai chân trời nhập lại.'),
              ('last','3 · Ổn định','Hố đen mới dao động tắt dần.'))):
        left=48+i*405
        im.paste(_binary_frame((373,278),(1.14,1.15,5.64),(0.,.07,0.),46,phase,grid=True),
                 (left,151))
        d.rectangle((left,151,left+373,429),outline=LINE,width=2)
        _note(d,(left,461),title,29,GOLD if i==1 else WHITE)
        _note(d,(left,514),desc,21,ICE,False)


def illustrative_chirp(t):
    """Toy trace with phase-increasing inspiral and damped oscillation."""
    t=np.asarray(t,dtype=float)
    p=np.minimum(t,.69)
    cycles=4.*p+17.*p**2
    amp=.118+1.72*p**3
    ring_t=np.maximum(0,t-.69)
    ring_amp=(.118+1.72*.69**3)*np.exp(-17.*ring_t)
    cycles=np.where(t<=.69,cycles,4*.69+17.*.69**2+24.*ring_t)
    return np.where(t<=.69,amp,ring_amp)*np.sin(2*pi*cycles)


def _wave_card(im):
    d=ImageDraw.Draw(im)
    _note(d,(47,35),'Sóng hấp dẫn: đọc dạng tín hiệu “chirp”',44)
    _note(d,(50,101),'Đồ thị dựng để minh họa, không đo được từ thiết bị.',24,ICE)
    l,r,top,bottom=82,1199,199,485
    middle=(top+bottom)/2
    labels=(.0,.48,.69,1.)
    a=tuple(l+t*(r-l) for t in labels)
    for i in range(3):
        d.rectangle((a[i],top,a[i+1],bottom),fill=((18,35,63),(26,34,64),(21,34,54))[i])
        d.line((a[i],top,a[i],bottom),fill=LINE,width=1)
    d.rectangle((l,top,r,bottom),outline=LINE,width=2)
    d.line((l,middle,r,middle),fill=(92,127,158),width=1)
    t=np.linspace(0.,1.,1400)
    waves=illustrative_chirp(t)
    d.line([(l+x*(r-l),middle-y*171) for x,y in zip(t,waves)],fill=GOLD,width=3)
    for i,name in enumerate(('Tiến gần','Hợp nhất','Dao động tắt dần')):
        _note(d,((a[i]+a[i+1])/2,170),name,24,(ICE,GOLD,PURPLE)[i],True,'mb')
    _note(d,(l,504),'Biến thiên tương đối · trục không có đơn vị',22,ICE,False)
    _note(d,(r,504),'Thời gian minh họa →',22,WHITE,True,'ra')
    _note(d,(l,550),'Tham khảo phát hiện quan sát: GW150914 (LIGO/GWOSC).',19,WHITE,False)


def merger_image(key,size,time=.4):
    w,h=size
    if key in ('AST009','CAM015'):
        eye,target,fov,_=merger_flyby_pose(time) if key=='CAM015' else ((1.5,1.31,6.4),(0.,.05,0.),34.,(0.,1.,0.))
        im=_binary_frame((w,h),eye,target,fov,'first',marker=key=='CAM015')
        if key=='AST009' and w>=640:
            d=ImageDraw.Draw(im)
            _note(d,(w*.043,h*.074),'Hai vùng tối trong nền bị biến dạng',w//35,WHITE)
            _note(d,(w*.043,h*.147),'Viền sáng chỉ để đọc hình; không phải đĩa bồi tụ.',w//50,ICE,False)
        return im
    im=Image.new('RGB',(1280,720),INK)
    if key=='SC004':
        _sequences(im)
    else:
        _wave_card(im)
    return im if im.size==size else im.resize(size,Image.Resampling.LANCZOS)
