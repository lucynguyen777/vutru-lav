"""VT37/38 heliophysics and planetary-science illustrations made on CPU."""
from math import cos, pi, sin

import numpy as np
from PIL import Image, ImageDraw
from engine.canvas import Stage, font

LABELS = {
    'FX006': 'Luồng plasma minh họa · Không biểu diễn mật độ hay tốc độ thật',
    'SC015': 'Môi trường liên sao minh họa · Không phải dữ liệu đo',
    'SC059': 'Các ranh giới khác nhau · Không theo tỷ lệ',
    'FX001': 'Hạt bụi được phóng đại để thấy rõ · Không đại diện mật độ thật',
    'SC085': 'Thoát khí quyển Sao Hỏa · Sơ đồ định tính',
}
ICE=(142,213,247)
GOLD=(255,181,104)
WHITE=(229,244,254)
INK=(9,17,32)
LINE=(68,103,150)

def _note(d,xy,s,size,color=WHITE,bold=True,anchor='la'):
    d.text(xy,s,font=font(size,bold),fill=color,anchor=anchor)

def _arrow(d,points,color,width=3,head=12):
    d.line(points,fill=color,width=width)
    a,b=(np.array(q,dtype=float) for q in points[-2:])
    v=(b-a)/np.linalg.norm(b-a)
    ortho=np.array([-v[1],v[0]])
    d.polygon([tuple(b),tuple(b-head*v+head*.54*ortho),tuple(b-head*v-head*.54*ortho)],fill=color)

def _haze(img,field,color):
    mask=Image.fromarray(np.uint8(np.clip(field,0,1)*255))
    img.paste(color,(0,0,*img.size),mask)

def _space(size,t,is_dust):
    w,h=size
    t=float(np.clip(t,0,1))
    stage=Stage(size,eye=(0.,.16,7.4),fov=39,seed=3708)
    im=stage.image
    yy,xx=np.ogrid[0:1:complex(h),0:1:complex(w)]
    plume=.36+.21*np.sin(xx*12-yy*11)+.15*np.cos(xx*24+yy*7)
    mask=plume*np.exp(-((yy-.43-.13*np.sin(xx*3))/ .26)**2)
    _haze(im,mask*.60,(57,87,125) if not is_dust else (73,63,96))
    d=ImageDraw.Draw(im)
    rng=np.random.default_rng(3716)
    if not is_dust:
        for i in range(9):
            y=.29+i*.039
            path=[]
            for x in np.linspace(.075,.92,91):
                path.append((x*w,(y+.016*sin(8*x+1.14*i)+.011*sin(17*x)) * h))
            d.line(path,fill=(38+i*4,86+i*5,131+i*4),width=max(1,w//1100))
    for j in range(145 if is_dust else 72):
        x,y,depth=rng.uniform(.065,.94),rng.uniform(.235,.77),rng.uniform(.06,1.)
        slow=.045*(depth+.16)
        x=(x+t*slow)%1.
        y=y*t*.024+y
        rad=(.5+2.66*depth**2)*(w/1280)
        a=rng.random()*2*pi+t*.3
        vg=round(53+depth*109)
        color=(vg,round(vg*.87),round(vg*.74)) if is_dust else (int(vg*.64),int(vg*.88),vg)
        polygon=[(x*w+rad*cos(k*pi/3+a),y*h+rad*sin(k*pi/3+a)*(.68+.26*depth)) for k in range(6)]
        d.polygon(polygon,fill=color)
    if w>=640:
        main='Hạt bụi liên sao' if is_dust else 'Bên ngoài nhật quyển'
        sub='Hạt gần trôi nhanh hơn trong góc nhìn minh họa.' if is_dust else 'Khí, plasma và bụi giữa các sao; không phải chân không tuyệt đối.'
        _note(d,(.043*w,.078*h),main,w//33)
        _note(d,(.044*w,.155*h),sub,w//53,ICE,False)
        if not is_dust:
            _note(d,(.046*w,.72*h),'Dải màu là quy ước, không phải dòng vật chất đã đo.',w//57,ICE,False)
    return im

def _wind(size,time):
    w,h=size
    t=float(np.clip(time,0,1))
    stage=Stage(size,seed=3806)
    x,y=np.meshgrid(np.arange(w,dtype=np.float32)/w,np.arange(h,dtype=np.float32)/h)
    r=np.hypot((x+.167)*w/h,y-.48)
    # Solar limb is an off-screen sphere, with outward streamlines on the card.
    corona=np.exp(-((r-.55)/.12)**2)
    _haze(stage.image,corona*.60,(201,77,28))
    granules=.061*np.sin(225*x+22*y+2*np.cos(110*y))+.053*np.cos(126*x-77*y)+.026*np.sin(149*y-314*x)
    planet=np.clip((.53-r)*h,0.,1.)
    _haze(stage.image,planet,(236,112,48))
    _haze(stage.image,planet*(.22+granules),(255,193,101))
    d=ImageDraw.Draw(stage.image)
    all_paths=[]
    for a in np.linspace(-.39,.49,13):
        u=np.linspace(.62,1.89,60)
        xx=-.167+u*np.cos(a+.09*(u-.62))*(h/w)
        yy=.48+u*np.sin(a+.09*(u-.62))
        all_paths.append((xx,yy))
        d.line(list(zip(xx*w,yy*h)),fill=(104,86,121) if abs(a)>.12 else (146,123,154),width=1)
    rng=np.random.default_rng(3806)
    for xx,yy in all_paths:
        for j in range(13):
            pre=rng.uniform(0.,1.)+t*.28
            index=int((pre%1.)*(len(xx)-1))
            px,py=xx[index]*w,yy[index]*h
            big=rng.uniform(0.,1.)>.88
            radius=max(.38,w/(520 if big else 1100))
            col=GOLD if j%3==0 else ICE
            d.ellipse((px-radius,py-radius,px+radius,py+radius),fill=col)
    if w>=640:
        d.rounded_rectangle((w*.032,h*.060,w*.53,h*.203),radius=max(7,w//100),fill=INK)
        d.rounded_rectangle((w*.414,h*.694,w*.887,h*.769),radius=max(7,w//100),fill=INK)
        _note(d,(w*.043,h*.075),'Plasma tuôn ra từ Mặt Trời',w//35)
        _note(d,(w*.044,h*.153),'Gió Mặt Trời gồm các hạt mang điện.',w//51,ICE,False)
        _note(d,(w*.430,h*.715),'Đường và chấm màu chỉ minh họa hướng lan ra.',w//55,WHITE,False)
    return stage.image


def _heliosphere(im):
    d=ImageDraw.Draw(im)
    _note(d,(48,39),'Qua nhật mãn chưa phải rời Hệ Mặt Trời',43)
    _note(d,(49,100),'Ranh giới plasma và vùng vật thể buộc bởi hấp dẫn là hai chuyện khác nhau.',24,ICE)
    d.rounded_rectangle((50,157,793,542),radius=16,outline=LINE,fill=(12,30,59),width=2)
    d.rounded_rectangle((838,157,1231,542),radius=16,outline=LINE,fill=(14,33,58),width=2)
    # A conceptual small sun on the inside, offset nose and diffuse tail.
    head=[]
    for a in np.linspace(0,2*pi,140):
        r=1+.24*cos(a)
        head.append((404+247*r*cos(a),341+119*r*sin(a)))
    d.polygon(head,fill=(28,59,91))
    d.line(head,fill=ICE,width=2)
    d.ellipse((420,328,446,354),fill=GOLD)
    _arrow(d,[(515,319),(576,296),(627,272),(724,245)],GOLD,4,17)
    d.ellipse((669,251,677,259),fill=WHITE)
    _note(d,(612,207),'Voyager 1',24,GOLD)
    _note(d,(79,170),'Mặt cắt nhật quyển',24)
    _note(d,(503,484),'Nhật mãn (heliopause)',22,ICE)
    d.line((182,493,278,468,425,353),fill=GOLD,width=2)
    _note(d,(74,484),'Mặt Trời',21,GOLD)
    _note(d,(860,171),'Xa hơn nhiều',24)
    _note(d,(860,224),'Đám mây Oort',36,GOLD)
    _note(d,(860,290),'Vùng giả thuyết của các',22,WHITE,False)
    _note(d,(860,324),'thiên thể băng ở rất xa.',22,WHITE,False)
    _note(d,(860,398),'Vượt nhật mãn không có',22,ICE,False)
    _note(d,(860,431),'nghĩa đã vượt vùng này.',22,ICE,False)
    _note(d,(71,562),'Voyager 1 vào không gian liên sao năm 2012; mũi tên chỉ hướng, không phải quỹ đạo.',20,WHITE,False)

def _mars_escape(im):
    d=ImageDraw.Draw(im)
    _note(d,(49,39),'Sao Hỏa có thể mất khí quyển thế nào?',42)
    _note(d,(50,100),'Hai cơ chế minh họa; đây không phải bản đồ dòng đo từ MAVEN.',24,ICE)
    x0,y0,r=482,384,121
    d.ellipse((x0-r-16,y0-r-16,x0+r+16,y0+r+16),outline=(109,123,155),width=4)
    d.ellipse((x0-r,y0-r,x0+r,y0+r),fill=(161,84,61),outline=(228,150,108),width=3)
    d.arc((x0-r+5,y0-r+8,x0+r-6,y0+r-2),90,234,fill=(235,157,115),width=5)
    for y in (234,260,284):
        _arrow(d,[(90,y),(185,y),(321,y+8)],GOLD,3,11)
    _note(d,(89,192),'Gió Mặt Trời',27,GOLD)
    _arrow(d,[(476,265),(536,205),(642,207),(731,231)],ICE,4,13)
    _arrow(d,[(564,303),(648,340),(728,394)],(211,151,248),4,13)
    for x,y,c in ((478,264,ICE),(564,303,(211,151,248))):
        d.ellipse((x-5,y-5,x+5,y+5),fill=c)
    _note(d,(743,206),'Ion có thể bị cuốn đi',29,ICE)
    _note(d,(743,252),'Trường điện từ ảnh hưởng hạt mang điện.',21,WHITE,False)
    _note(d,(743,365),'Va chạm làm bật hạt',29,(211,151,248))
    _note(d,(743,411),'Hạt tới có thể làm bật nguyên tử trung hòa.',21,WHITE,False)
    _note(d,(457,520),'Sao Hỏa',24,WHITE)
    _note(d,(68,554),'Mũi tên chỉ cơ chế, không biểu thị tốc độ, hướng đo hay độ dày khí quyển.',19,ICE,False)

def interstellar_image(key,size,time=.4):
    if key=='FX006':
        return _wind(size,time)
    if key in ('SC015','FX001'):
        return _space(size,time,key=='FX001')
    board=Image.new('RGB',(1280,720),INK)
    if key=='SC059':
        _heliosphere(board)
    else:
        _mars_escape(board)
    return board if board.size==size else board.resize(size,Image.Resampling.LANCZOS)
