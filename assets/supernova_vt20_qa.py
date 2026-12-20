"""VT20: natural stellar explosion illustrations, remnant shells and diagrams."""
from functools import lru_cache

import numpy as np
from PIL import Image, ImageDraw
from engine.canvas import font

LABELS = {
    'SC012': 'Siêu tân tinh suy sụp lõi minh họa · Không phải quan sát',
    'AST011': 'Tàn dư tổng hợp · Màu quy ước, không phải ảnh Cassiopeia A',
    'SC049': 'Điểm và sai số giả lập · Không phải dữ liệu của một ngôi sao',
    'GFX033': 'Đối chiếu hình thái định tính · Không khớp dữ liệu quan sát',
}
WHITE=(228,239,252)
BLUE=(137,202,237)
GOLD=(255,188,119)
NAVY=(9,18,34)


def _text(draw,pos,words,size,color=WHITE,bold=True,anchor='la'):
    draw.text(pos,words,font=font(size,bold),fill=color,anchor=anchor)


def _paint(b,rgb,amount):
    return b*(1.-amount[...,None])+amount[...,None]*np.minimum(rgb,255.)


@lru_cache(maxsize=3)
def _sky(w,h):
    y,x=np.mgrid[:h,:w].astype(np.float32)
    xn=(x-w*.50)/(h*.48)
    yn=(y-h*.47)/(h*.48)
    falloff=np.exp(-.23*(xn*xn+yn*yn))
    k=np.empty((h,w,3),dtype=np.float32)
    k[:]=np.array([5.,8.,18.])+falloff[...,None]*np.array([11.,14.,26.])
    rng=np.random.default_rng(2049)
    for i in range(330):
        sx,sy=rng.integers(0,w),rng.integers(0,h)
        lum=rng.uniform(8,92)
        k[sy,sx]+=lum
        if lum>80 and 2<sx<w-2 and 2<sy<h-2:
            k[sy-1:sy+2,sx]+=lum*.21
            k[sy,sx-1:sx+2]+=lum*.13
    return k


def _nebula(kind,width,height,time):
    y,x=np.mgrid[:height,:width].astype(np.float32)
    x=(x-(.52 if kind=='remnant' else .53)*width)/height
    y=(y-.48*height)/height
    if kind=='remnant':
        x,y=x*1.12,y*1.12
    angle=np.arctan2(y,x)
    r=np.hypot(x,y)
    sky=_sky(width,height)
    t=float(np.clip(time,0.,1.))
    if kind=='flash':
        front=.196+t*.133
        asym=.012*np.sin(7*angle+.8)+.020*np.cos(3*angle-.6)+.006*np.sin(29*angle)
        wave=np.exp(-((r-front-asym)/.015)**2)
        gas=np.exp(-((r-front*.65-asym)/.078)**2)
        clump=.67+.17*np.sin(18*angle+53*r)+.16*np.sin(25*angle-108*r)
        sky=_paint(sky,np.array([95,65,172]),.77*gas*clump)
        sky=_paint(sky,np.array([249,111,59]),.82*wave*clump)
        wings=.62+.18*np.sin(31*angle+39*r)+.18*np.cos(19*angle-71*r)
        angular=np.exp(-r**2/(.15+.014*t)**2)
        sky=_paint(sky,np.array([234,140,101]),.68*angular*wings)
        flash=np.exp(-r**2/(.029+.022*t)**2)
        glow=np.exp(-r**2/.108**2)
        sky=_paint(sky,np.array([254,205,138]),.67*glow)
        sky=_paint(sky,np.array([255,245,221]),.985*flash)
    else:
        # Synthetic uneven shell with layered filaments, not a catalog object.
        root=.333+.032*np.sin(3*angle)+.018*np.sin(7*angle+.5)+.015*np.cos(12*angle+1.4)
        jitter=.014*np.sin(25*angle+56*r)+.008*np.cos(49*angle-50*r)
        cloud=np.exp(-((r-root-jitter)/.062)**2)
        sky=_paint(sky,np.array([83,63,156]),.80*cloud)
        filament=np.zeros_like(r)
        for i in range(6):
            target=root+(.018*i-.050)+.009*np.sin((9+i*2)*angle+.8*i)
            ribbon=np.exp(-((r-target-jitter)/(.0027+i*.0009))**2)
            clump=(.53+.40*np.cos((16+i)*angle+.55*i))*(.73+.21*np.sin(41*angle+85*r))
            filament+=ribbon*clump*.48
        sky=_paint(sky,np.array([232,123,93]),np.clip(filament,0,.92))
        shock=np.exp(-((r-root-.035+.009*np.sin(17*angle))/.0034)**2)
        sky=_paint(sky,np.array([116,210,235]),.72*shock*(.60+.36*np.sin(9*angle)))
        inside=np.exp(-((r-root*.69+.036*np.cos(5*angle))/.068)**2)
        at=.28+.28*np.cos(14*angle+68*r)+.25*np.sin(11*angle-58*r)
        sky=_paint(sky,np.array([127,87,153]),np.clip(.63*inside*at,0,1))
    return Image.fromarray(np.uint8(np.clip(sky,0,255)))


def _astronomy_card(key,board,time):
    state='remnant' if key=='AST011' else 'flash'
    board.paste(_nebula(state,1280,582,time),(0,0))
    d=ImageDraw.Draw(board)
    if state=='flash':
        _text(d,(48,44),'Sao khối lượng lớn suy sụp lõi',34)
        _text(d,(49,93),'Lớp ngoài bị đẩy ra; mặt sóng lan rộng.',24,BLUE)
        x=1280*.53
        y=582*.48
        rr=(.196+float(np.clip(time,0,1))*.133)*582
        d.line((971,432,873,421,x+rr*.78,y+rr*.62),fill=GOLD,width=2)
        _text(d,(978,416),'Mặt sóng minh họa',26,GOLD)
    else:
        _text(d,(48,45),'Vỏ vật chất phát sáng',34)
        _text(d,(49,94),'Nhiều sợi mảnh, đứt đoạn.',24,BLUE)
        d.line((944,429,852,409,805,389),fill=GOLD,width=2)
        _text(d,(952,413),'Các dải vật chất',26,GOLD)


def _chart(board):
    d=ImageDraw.Draw(board)
    _text(d,(48,38),'Sai số trên đường cong ánh sáng',43)
    _text(d,(49,99),'Ví dụ tổng hợp lấy ý tưởng từ đường cong kiểu Ia.',24,BLUE)
    l,r,top,bottom=124,964,190,492
    def xy(t,v):
        return l+(t+20)*(r-l)/70,bottom-v*(bottom-top)/1.2
    for v in np.linspace(0,1.2,7):
        _,y=xy(0,v)
        d.line((l,y,r,y),fill=(46,76,109),width=1)
        _text(d,(l-14,y),f'{v:.1f}'.replace('.',','),19,BLUE,False,'rm')
    for t in range(-20,51,10):
        x,_=xy(t,0)
        d.line((x,top,x,bottom),fill=(36,64,96),width=1)
        _text(d,(x,bottom+12),str(t),19,BLUE,False,'mt')
    model=lambda t: np.where(t<=0,np.exp(-.0034*t*t),np.exp(-.053*np.maximum(0,t)))
    times=np.linspace(-19,+50,190)
    d.line([xy(t,v) for t,v in zip(times,model(times))],fill=GOLD,width=3)
    points=[(-15,.08,.035),(-9,-.06,.075),(-3,.04,.065),(4,-.035,.079),(11,.065,.07),
            (19,-.042,.071),(28,.055,.067),(38,-.011,.047),(47,.027,.048)]
    for t,n,e in points:
        v=float(model(t))+n
        xx,yy=xy(t,v)
        pt,pb=xy(t,v+e)[1],xy(t,v-e)[1]
        d.line((xx,pt,xx,pb),fill=BLUE,width=2)
        for u in (pt,pb):
            d.line((xx-5,u,xx+5,u),fill=BLUE,width=2)
        d.ellipse((xx-5,yy-5,xx+5,yy+5),fill=WHITE)
    _text(d,(xy(0,0)[0],542),'Ngày tính từ cực đại',24,WHITE,True,'mt')
    _text(d,(74,145),'Độ sáng tương đối (quy ước)',23,WHITE)
    _text(d,(996,212),'Đường mẫu',27,GOLD)
    _text(d,(996,272),'Điểm giả lập',27,WHITE)
    _text(d,(996,332),'Thanh sai số',27,BLUE)


def _compare(board):
    d=ImageDraw.Draw(board)
    _text(d,(46,29),'Quan sát và mô hình không phải một',42)
    _text(d,(49,92),'Ví dụ so sánh hình thái tàn dư siêu tân tinh.',24,BLUE)
    for rect in ((48,149,615,549),(663,149,1230,549)):
        d.rounded_rectangle(rect,radius=16,fill=(18,35,62),outline=(68,111,153),width=2)
    _text(d,(69,166),'Kết quả quan sát đã công bố',27)
    _text(d,(69,210),'Cassiopeia A',32,GOLD)
    for i,s in enumerate(('• Có nhiều sợi và nút vật chất.','• Chi tiết thấy được tùy bước sóng.',
                           '• Không dùng ảnh nguyên gốc.')):
        _text(d,(70,279+i*52),s,22,WHITE,False)
    _text(d,(69,480),'Nguồn: NASA/Hubble/Webb/Chandra.',21,BLUE)
    _text(d,(685,166),'Ảnh dựng từ hình học và màu giả',26)
    board.paste(_nebula('remnant',519,306,.4),(687,218))
    _text(d,(946,505),'Ảnh tổng hợp, không phải Cassiopeia A.',19,WHITE,True,'mt')


def supernova_image(key,size,time=.4):
    board=Image.new('RGB',(1280,720),NAVY)
    if key in ('AST011','SC012'):
        _astronomy_card(key,board,time)
    elif key=='SC049':
        _chart(board)
    else:
        _compare(board)
    return board if size==board.size else board.resize(size,Image.Resampling.LANCZOS)
