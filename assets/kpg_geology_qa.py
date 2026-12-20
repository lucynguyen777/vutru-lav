"""VT16 gallery: procedural geology illustrations of one natural impact."""
from functools import lru_cache
from math import pi

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from engine.canvas import font

LABELS = {
    'SC076': 'Địa tầng minh họa · Không phải mặt lộ địa chất cụ thể',
    'GEO008': 'Mẫu K–Pg minh họa · Độ dày và màu không đại diện mọi địa điểm',
    'GEO029': 'Mặt cắt giản lược · Không theo tỷ lệ, không phải dữ liệu khoan',
    'FX017': 'Đá văng từ va chạm tự nhiên · Không mô phỏng định lượng',
}
CREAM=(243,232,213)
BLUE=(144,200,228)
GOLD=(247,180,114)

def _text(d,xy,words,size,fill=CREAM,bold=True,anchor='la'):
    d.text(xy,words,font=font(size,bold),fill=fill,anchor=anchor)

def _gradient(w,h,top,bottom):
    blend=np.arange(h)[:,None,None]/max(1,h-1)
    colors=np.array(top)*(1-blend)+np.array(bottom)*blend
    return np.broadcast_to(colors,(h,w,3)).copy()

@lru_cache(maxsize=5)
def _strata(w,h,seed,line_fraction):
    x,y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
    rng=np.random.default_rng(seed)
    boundary=h*line_fraction + .011*h*np.sin(x*.014) + .005*h*np.sin(x*.038+1.)
    cut=y-boundary
    layer=np.abs(np.sin(y*.033+x*.004 + .38*np.sin(x*.024)))
    grain=rng.normal(0.,1.,(h,w))
    fractured=(np.sin(x*.017+.1*np.sin(y*.14)+.025*y)+np.cos(x*.04-y*.03))*.5
    lam=.6*np.cos(y*.13+.44*np.sin(x*.035))+.27*np.cos(x*.11+y*.23)
    older=np.array([124,100,80],dtype=np.float32)+(layer*.31+fractured*.10+lam*.10)[...,None]*[54,48,39]
    younger=np.array([134,132,122],dtype=np.float32)+(layer*.27+fractured*.15+lam*.13)[...,None]*[62,53,45]
    clay=np.array([123,62,46],dtype=np.float32)+(grain*.12+layer*.13)[...,None]*[55,42,33]
    rock=np.where((cut>3)[...,None],older,younger)
    rock=np.where(((cut>=-5)&(cut<=3))[...,None],clay,rock)
    incline=.92+.13*np.sin(x*.024+.26*np.sin(y*.019))
    rock=rock*incline[...,None]+grain[...,None]*3.7
    return Image.fromarray(np.clip(rock,0,255).astype(np.uint8))

def _strata_card(board,macro):
    d=ImageDraw.Draw(board)
    if macro:
        _text(d,(48,37),'Nhận diện lớp ranh giới K–Pg',43)
        _text(d,(50,97),'Khoảng 66 triệu năm trước · Không nhận diện iridi bằng mắt.',24,BLUE)
        sample=_strata(748,401,1806,.53)
        board.paste(sample,(49,156))
        d.rectangle((48,155,798,558),outline=(132,108,91),width=2)
        data=((767,253,857,244,'Trầm tích trẻ hơn',CREAM),
              (767,371,857,363,'Lớp ranh giới mỏng',GOLD),
              (767,482,857,471,'Trầm tích cổ hơn',CREAM))
        for ax,ay,bx,by,tag,col in data:
            d.line((ax,ay,bx-14,by+10),fill=col,width=2)
            d.ellipse((ax-4,ay-4,ax+4,ay+4),fill=col)
            _text(d,(bx,by),tag,28,col)
    else:
        _text(d,(51,36),'Đọc thời gian qua vách đá',44)
        _text(d,(53,97),'Các lớp xếp chồng: cổ hơn ở dưới trong mặt cắt không đảo lộn.',25,BLUE)
        w,h=750,414
        sample=_strata(w,h,6616,.56)
        # Asymmetrical outcrop silhouette and shaded side plane.
        mask=Image.new('L',sample.size)
        ImageDraw.Draw(mask).polygon([(0,102),(73,59),(140,65),(201,23),(294,30),(342,12),(442,27),(482,6),
                 (598,20),(669,38),(740,30),(750,414),(0,414)],fill=255)
        d.polygon([(145,224),(59,301),(59,559),(145,560),(145,439),(146,226)],fill=(66,59,57))
        board.paste(sample,(139,145),mask)
        d.line((722,379,815,364,907,364),fill=GOLD,width=2)
        d.ellipse((717,374,727,384),fill=GOLD)
        _text(d,(915,350),'Ranh giới K–Pg',32,GOLD)
        _text(d,(915,401),'Màu sắc chỉ minh họa.',22,BLUE,False)
        _text(d,(915,447),'Ngoài thực địa cần',21,CREAM,False)
        _text(d,(915,481),'đối chiếu mẫu và vị trí.',21,CREAM,False)

def _crater_card(board):
    d=ImageDraw.Draw(board)
    _text(d,(52,35),'Mặt cắt một miệng hố dạng vòng đỉnh',44)
    _text(d,(52,96),'Dựa trên địa chất Chicxulub · Màu phân lớp theo quy ước.',26,BLUE)
    # A deeply buried, filled crater: same surface overlies external and internal rocks.
    x=np.linspace(80,1197,480)
    u=(x-638.)/575.
    bowl=303+130*np.exp(-7*u*u)
    ring=78*(np.exp(-((u-.27)/.10)**2)+np.exp(-((u+.27)/.10)**2))
    bed=bowl-ring
    base=[(float(a),float(b)) for a,b in zip(x,bed)]
    roof=[(float(a),float(b)) for a,b in zip(x,256+13*np.exp(-4*u*u))]
    middle=[(float(a),float(b)) for a,b in zip(x,(np.array([r[1] for r in roof])*.43+bed*.57))]
    bottom=[(float(a),float(b)) for a,b in zip(x,506+13*np.cos(7*u))]
    d.polygon(base+bottom[::-1],fill=(103,83,75))
    d.polygon(middle+base[::-1],fill=(164,110,74))
    d.polygon(roof+middle[::-1],fill=(91,119,125))
    d.polygon([(80,203),(1197,203)]+roof[::-1],fill=(128,156,146))
    for layer in (base,middle,roof,bottom):
        d.line(layer, fill=(201,178,143),width=2)
    d.line((80,204,1197,204),fill=(177,215,201),width=3)
    notes=(((210,166),'Trầm tích phủ',((285,189),(298,220)),CREAM),
           ((549,166),'Vòng đỉnh',((617,189),(599,222),(473,300)),GOLD),
           ((918,552),'Đá nền',((946,544),(962,442)),CREAM),
           ((64,551),'Mảnh đá va chạm',((250,549),(296,520),(591,402)),GOLD))
    for pos,txt,leader,color in notes:
        d.line(leader,fill=color,width=2)
        ax,ay=leader[-1]
        d.ellipse((ax-3,ay-3,ax+3,ay+3),fill=color)
        _text(d,pos,txt,25,color)

def _ejecta(board,time):
    w,h=board.size
    t=float(np.clip(time,0,1))
    rng=np.random.default_rng(6616)
    d=ImageDraw.Draw(board)
    glaze=Image.new('L',(w,h))
    haze=ImageDraw.Draw(glaze)
    for i in range(95):
        spread=rng.uniform(-1,1)
        elev=rng.uniform(.05,1.)
        x=w*.49 + spread*w*(.07+.21*t)*elev
        y=h*.645-h*elev*(.09+.37*t) + rng.normal(0.,10)
        radius=rng.uniform(10,38)
        haze.ellipse((x-radius,y-radius,x+radius,y+radius),fill=int(rng.uniform(110,193)))
    board.paste((165,123,100),(0,0,w,h),glaze.filter(ImageFilter.GaussianBlur(28)))
    x=np.arange(w,dtype=np.float32)
    floor=h*.695+8*np.sin(x*.018)+7*np.cos(x*.045)
    terrain=[(float(a),float(b)) for a,b in zip(x,floor)]
    d.polygon(terrain+[(w,h),(0,h)],fill=(61,54,54))
    d.line(terrain,fill=(145,112,88),width=2)
    for i in range(124):
        angle=rng.uniform(-1.48,1.48)
        lift=rng.uniform(.12,1.)
        sx=w*.49 + np.sin(angle)*w*(.075+.265*t)*lift
        sy=h*.68 - np.cos(angle)*h*(.12+.49*t-.13*t*t)*lift
        radius=rng.uniform(1.7,8.8)*(1+rng.random()*.3)
        phase=rng.random()*pi+1.65*t
        poly=[(float(sx+radius*np.cos(j*pi*2/5+phase)*rng.uniform(.63,1.1)),
               float(sy+radius*np.sin(j*pi*2/5+phase)*rng.uniform(.65,1.15))) for j in range(5)]
        m=int(rng.uniform(65,173))
        d.polygon(poly,fill=(m,int(m*.77),int(m*.59)))
        d.line(poly[:3],fill=(min(252,m+37),m,int(m*.76)),width=1)
    _text(d,(50,43),'Mảnh đá và bụi bị hất lên',44)
    _text(d,(52,114),'Ejecta: hỗn hợp vật liệu văng khỏi vùng va chạm tự nhiên.',25,BLUE)

def kpg_image(key,size,time=.4):
    base=Image.fromarray(_gradient(1280,720,(21,26,38),(47,38,42)).astype(np.uint8))
    if key in ('SC076','GEO008'):
        _strata_card(base,key=='GEO008')
    elif key=='GEO029':
        _crater_card(base)
    else:
        _ejecta(base,time)
    return base if size==base.size else base.resize(size,Image.Resampling.LANCZOS)
