"""VT07 CPU illustrations, sourced concepts with synthetic image data."""
from functools import lru_cache
from math import pi

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from engine.canvas import font

LABELS = {
    'SC009': 'Minh họa các giai đoạn · Không theo tỷ lệ',
    'SC044': 'Hai thang thời gian · Các giá trị xấp xỉ',
    'AST018': 'Nhiệt độ tương đối, dữ liệu giả lập · Không phải bản đồ Planck',
    'AST019': 'Mạng minh họa, không phải khảo sát hoặc mô phỏng vật lý',
    'GFX002': 'Quy đổi 13,8 tỷ năm thành 365 ngày · Các mốc xấp xỉ',
}
INK = (10, 17, 35)
LIGHT = (228, 241, 252)
ICE = (123, 201, 243)
GOLD = (255, 184, 108)
LINE = (62, 99, 140)


def _note(draw, x, y, words, points, bold=False, color=LIGHT, anchor='la'):
    draw.text((x,y),words,fill=color,font=font(points,bold),anchor=anchor)


def _back(size):
    w,h=size
    y=np.arange(h,dtype=np.float32)[:,None,None]/max(1,h-1)
    top=np.array([10,17,35])
    bottom=np.array([18,37,59])
    return Image.fromarray(np.broadcast_to((top*(1-y)+bottom*y).astype(np.uint8),(h,w,3)).copy())


def _cmb(w,h):
    """True Mollweide inverse projection; synthetic field on the sphere."""
    yy, xx = np.ogrid[-1:1:complex(h),-1:1:complex(w)]
    root=np.sqrt(np.maximum(1.-yy**2,1e-9))
    valid=xx**2+yy**2<=1.0
    longitude=np.pi*xx/root
    lat=np.arcsin(np.clip((2*np.arcsin(yy)+2*yy*root)/np.pi,-1,1))
    xx3=np.cos(lat)*np.cos(longitude)
    yy3=np.cos(lat)*np.sin(longitude)
    zz3=np.sin(lat)
    rng=np.random.default_rng(2007)
    v=np.zeros((h,w),dtype=np.float32)
    for scale,weight,count in ((6,.65,8),(18,.66,12),(40,.51,15),(88,.26,12)):
        for axis,phase in zip(rng.normal(size=(count,3)),rng.uniform(0,pi*2,count)):
            k=scale*axis/np.linalg.norm(axis)
            v+=weight/np.sqrt(count)*np.sin(k[0]*xx3+k[1]*yy3+k[2]*zz3+phase)
    v=np.clip(.50+.29*v,0,1)
    stops=[0,.24,.50,.76,1]
    palette=[[26,56,173],[34,123,183],[201,218,221],[235,126,70],[193,48,56]]
    out=np.stack([np.interp(v,stops,channel) for channel in np.transpose(palette)],axis=-1)
    return Image.fromarray(np.concatenate((out,valid[...,None]*255),axis=-1).astype(np.uint8))


def _early(im):
    d=ImageDraw.Draw(im)
    config=[(52,'Plasma nóng','Ánh sáng tán xạ liên tục'),(447,'Khoảng 380.000 năm','Ánh sáng truyền tự do'),(842,'Thời kỳ tối','Chưa có sao phát sáng')]
    w,h=386,300
    y,x=np.ogrid[0:1:complex(h),0:1:complex(w)]
    waves=(np.sin(12*x+8*y)+np.sin(23*x-14*y)+np.cos(42*x+38*y))/3
    for index,(left,heading,sub) in enumerate(config):
        if index==0:
            grain=np.random.default_rng(7).random((h,w))
            dust=.52+.38*waves+.10*grain
            cloud=np.stack((108+148*dust,33+119*dust,33+58*dust),axis=-1)
            panel=Image.fromarray(np.clip(cloud,0,255).astype(np.uint8))
        elif index==1:
            cloud=.47+.42*waves
            panel=Image.fromarray(np.stack((40+75*cloud,54+68*cloud,84+65*cloud),axis=-1).astype(np.uint8))
            sky=_cmb(328,164)
            panel.paste(sky,(29,68),sky)
        else:
            cloud=np.clip(.41+.39*waves,0,1)
            panel=Image.fromarray(np.stack((8+11*cloud,14+18*cloud,26+28*cloud),axis=-1).astype(np.uint8))
        im.paste(panel,(left,155))
        d.rectangle((left,155,left+w,455),outline=LINE,width=2)
        _note(d,left,479,heading,29,True)
        _note(d,left,524,sub,23,color=ICE)
    _note(d,52,47,'Từ plasma nóng đến thời kỳ tối',46,True)
    _note(d,53,107,'So sánh ba giai đoạn; màu là quy ước minh họa.',25,color=ICE)


def _web(im):
    w,h=im.size
    rng=np.random.default_rng(812)
    nodes=np.array([[.15,.19],[.30,.49],[.15,.63],[.39,.17],[.57,.29],[.47,.59],
                    [.65,.67],[.79,.48],[.85,.16],[.89,.67],[.63,.13],[.12,.43],
                    [.57,.46],[.81,.35],[.37,.72],[.72,.23],[.28,.22],[.56,.74]])
    px=nodes*[w,h]
    edges=set()
    for i in range(len(nodes)):
        clos=np.argsort(np.linalg.norm((nodes-nodes[i])*[1,1.2],axis=1))[1:3]
        edges.update(tuple(sorted((i,int(j)))) for j in clos)
    glow=Image.new('L',(w,h))
    gd=ImageDraw.Draw(glow)
    light=Image.new('RGB',(w,h))
    ld=ImageDraw.Draw(light)
    for i,j in sorted(edges):
        a,b=px[i],px[j]
        v=b-a
        ortho=np.array([-v[1],v[0]])/np.linalg.norm(v)
        bends=rng.uniform(-36,36)
        ts=np.linspace(0,1,70)
        spine=a+ts[:,None]*v+np.sin(pi*ts)[:,None]*bends*ortho
        gd.line([tuple(p) for p in spine],fill=125,width=7)
        for _ in range(660):
            t=rng.uniform()
            point=a+t*v+np.sin(pi*t)*bends*ortho+rng.normal(0,5.5,2)
            strength=int(np.clip(rng.gamma(2.8,20),30,165))
            ld.point(tuple(point),fill=(strength//2,strength,strength))
    for idx,(x,y) in enumerate(px):
        radius=14 if idx in (1,4,6,7,12) else 6
        gd.ellipse((x-radius,y-radius,x+radius,y+radius),fill=225)
        for _ in range(155 if radius==14 else 48):
            xx,yy=np.array([x,y])+rng.normal(0,radius*.61,2)
            tint=int(rng.integers(95,240))
            ld.point((xx,yy),fill=(tint*4//5,tint,min(255,tint+18)))
    im.paste((46,143,207),(0,0,w,h),glow.filter(ImageFilter.GaussianBlur(14)))
    im.paste((89,174,219),(0,0,w,h),glow.filter(ImageFilter.GaussianBlur(4)).point(lambda g:g//4))
    im.paste(light,(0,0),light.convert('L'))
    d=ImageDraw.Draw(im)
    for center, end, label in [((.65,.67),(.69,.73),'Cụm thiên hà'),
                               ((.22,.55),(.13,.72),'Sợi'),
                               ((.37,.38),(.37,.34),'Vùng rỗng')]:
        a,b=[(x*w,y*h) for x,y in (center,end)]
        if label != 'Vùng rỗng':
            d.line((a,b),fill=GOLD,width=1)
        _note(d,b[0],b[1]+3,label,25,color=GOLD,anchor='mt')


def _timeline(im, calendar=False):
    d=ImageDraw.Draw(im)
    if calendar:
        _note(d,54,61,'Lịch vũ trụ trong một năm',50,True)
        _note(d,54,127,'Một ngày tương đương khoảng 37,8 triệu năm.',27,color=ICE)
        mos=('Th1','Th2','Th3','Th4','Th5','Th6','Th7','Th8','Th9','Th10','Th11','Th12')
        for i,item in enumerate(mos):
            col,row=i%6,i//6
            x,y=54+197*col,194+91*row
            chosen=i in (0,8,11)
            d.rounded_rectangle((x,y,x+177,y+67),radius=12,fill=(35,61,92) if chosen else (25,44,70),
                                outline=GOLD if chosen else LINE,width=2)
            _note(d,x+88,y+34,item,29,True,GOLD if chosen else LIGHT,'mm')
        cards=(('Ngày 1/1','Big Bang; CMB khoảng','14 phút sau mốc đầu'),
               ('Đầu tháng 9','Hệ Mặt Trời hình thành','khoảng 4,6 tỷ năm trước'),
               ('Hết ngày 31/12','Hiện tại',''))
        for i,card in enumerate(cards):
            x=54+i*394
            d.line((x,399,x+350,399),fill=LINE,width=2)
            _note(d,x,424,card[0],31,True,color=GOLD)
            _note(d,x,473,card[1],24)
            _note(d,x,507,card[2],24)
        return
    _note(d,54,46,'13,8 tỷ năm và 1 tỷ năm đầu',48,True)
    _note(d,54,116,'Tổng quan (tỷ năm kể từ Big Bang)',25,True,color=ICE)
    for y,l,r in ((235,80,1198),(485,80,1198)):
        d.line((l,y,r,y),fill=LINE,width=4)
    d.rectangle((80,223,161,247), fill=(55,120,163))
    d.line((80,250,80,294,161,294,161,250),fill=ICE,width=2)
    _note(d,176,271,'1 tỷ năm đầu: xem trục bên dưới',24,color=ICE)
    for x,label in ((80,'0'),(825,'≈9,2: Hệ Mặt Trời'),(1198,'≈13,8: hiện tại')):
        d.ellipse((x-7,228,x+7,242), fill=GOLD)
        _note(d,x,212,label,24,anchor='rb' if x==1198 else 'mb',color=GOLD)
    _note(d,54,337,'Phóng đại tỷ năm đầu (triệu năm kể từ Big Bang)',25,True,color=ICE)
    d.ellipse((73,478,87,492),fill=GOLD)
    _note(d,79,508,'0',23)
    _note(d,85,417,'≈0,38: bức xạ nền được giải phóng',24,color=GOLD)
    d.line((84,454,84,475),fill=GOLD,width=2)
    d.line((192,472,192,499),fill=ICE,width=2)
    _note(d,193,509,'Sao đầu tiên có thể xuất hiện sớm từ ≈100 triệu năm*',24)
    _note(d,1198,508,'1.000',23,anchor='ra')
    _note(d,55,554,'*Khoảng minh họa, thời điểm chưa xác định chính xác.',19,color=ICE)


@lru_cache(maxsize=5)
def _base(key):
    im=_back((1280,720))
    if key=='AST018':
        sky=_cmb(971,486)
        im.paste(sky,(76,62),sky)
        d=ImageDraw.Draw(im)
        for i,c in enumerate(((34,123,183),(201,218,221),(235,126,70))):
            d.rectangle((1090,206+39*i,1141,231+39*i),fill=c)
        _note(d,1154,205,'Lạnh hơn',20)
        _note(d,1154,244,'Mốc giữa',20)
        _note(d,1154,283,'Ấm hơn',20)
    elif key=='AST019':
        _web(im)
    elif key=='SC009':
        _early(im)
    else:
        _timeline(im,key=='GFX002')
    return im


def early_universe_image(key,size,time=.4):
    """Static scientific graphics at a fixed epoch; time does not alter data."""
    src=_base(key)
    return src.copy() if size==src.size else src.resize(size, Image.Resampling.LANCZOS)
