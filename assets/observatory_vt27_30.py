"""Observer tools and evidence views; all plotted measurements here are synthetic."""
from math import sin,cos,pi
import numpy as np
from PIL import Image, ImageDraw
from engine.canvas import Stage, Prop, ICE, WHITE, font
from assets.stellar_views import star

LABELS={
    'EQ011':'Minh họa giao thoa kế chữ L · Không phải bản vẽ lắp đặt LIGO',
    'CAM025':'Pan ngang trên hai nhánh · Máy đứng yên, khóa tiêu cự',
    'SC068':'Khí quyển giả lập · Màu và độ dày không phải số đo',
    'SC088':'Phòng đọc giả lập · Các vệt phổ và điểm số đều là ví dụ',
    'GFX020':'Điểm và thanh sai số sinh từ mã · Không phải phép đo',
    'GFX028':'Mũi tên chỉ chiều dòng nước · Sơ đồ định tính, không theo tỉ lệ',
    'GFX034':'Hai phân bố chuẩn minh họa · Không phải xác suất về thiên thể cụ thể',
}


def put(im,x,y,s,fs=.021,*,color=WHITE,bold=True,anchor='la'):
    return ImageDraw.Draw(im).text((im.width*x,im.height*y),s,anchor=anchor,
                                   font=font(max(8,round(fs*im.width)),bold),fill=color)


def draw_ligo(p):
    """Diorama with perpendicular arms and functional locations, not an optical design."""
    p.box((.0,-.28,-.91),(5.55,.13,4.22),(49,72,87))
    p.box((.0,-.152,.0),(4.36,.139,.32),(119,146,153))
    p.box((-1.55,-.151,-1.05),(.34,.138,2.30),(110,140,153))
    p.box((-1.55,.013,.0),(.65,.305,.66),(137,170,174))
    p.box((2.14,.03,0),(.26,.33,.60),(173,192,188))
    p.box((-1.55,.035,-2.18),(.60,.335,.26),(163,186,184))
    p.box((-2.25,.004,0),(.40,.25,.46),(173,114,76))
    p.box((-1.55,.013,.64),(.34,.21,.30),(98,155,157))
    p.line([(-2.21,.213,0),(-1.55,.234,0),(2.12,.234,0)],(238,134,91),3)
    p.line([(-1.55,.234,-2.18),(-1.55,.234,.61)],(238,134,91),3)
    for x in (-.80,-.10,.60,1.30):
        p.line([(x,.14,-.18),(x,.14,.18)],(215,226,214),1)
    for z in (-.45,-.92,-1.39,-1.86):
        p.line([(-1.72,.14,z),(-1.40,.14,z)],(215,226,214),1)


def ligo_stage(size,time,view=None):
    eye,target,fov=((-2.72,3.70,6.21),(0,.01,-.73),44) if view is None else (view.eye,view.target,view.fov)
    s=Stage(size,eye=eye,target=target,fov=fov,seed=2711,backdrop='lab',time=time)
    draw_ligo(Prop(s))
    s.finish()
    put(s.image,.058,.088,'LIGO: so sánh ánh sáng qua hai nhánh',.029)
    if s.w>=560:
        for anchor,label in (((2.14,.35,0),'Gương đầu nhánh'),((-1.55,.37,-2.18),'Gương đầu nhánh')):
            x,y,z=s.project(anchor)
            dx=(-s.w*.044 if anchor[0]<0 else s.w*.038)
            dy=-s.h*.045
            s.draw.line((x,y,x+dx,y+dy),fill=ICE,width=max(1,s.w//900))
            put(s.image,(x+dx)/s.w,(y+dy-10)/s.h,label,.014,color=ICE,anchor='mb')
    put(s.image,.058,.768,'Hai nhánh vuông góc · 4 km mỗi nhánh ở LIGO thật',.017,bold=False,color=ICE)
    return s


def atmosphere(size,time):
    w,h=size
    s=Stage(size,seed=2868,backdrop='space',time=time)
    im=s.image
    star(im,.319,.43,.239,'sun')
    yy,xx=np.ogrid[:h,:w]
    cx,cy,rad=.363*w,.43*h,.122*h
    q=np.hypot(xx-cx,yy-cy)/rad
    accum=np.asarray(im,dtype=float).copy()
    halo=np.exp(-((q-1.05)/.076)**2)
    accum+=halo[:,:,None]*[54,120,144]
    alpha=np.clip((1.-q)*rad,0,1)
    accum=accum*(1-alpha[...,None])+alpha[...,None]*np.array([17,28,49])
    s.image=Image.fromarray(np.clip(accum,0,255).astype(np.uint8))
    d=ImageDraw.Draw(s.image); s.draw=d
    put(s.image,.052,.087,'Ánh sao xuyên qua rìa khí quyển',.031)
    put(s.image,.598,.294,'Ánh qua tầng khí',.024)
    put(s.image,.599,.358,'Một số bước sóng',.018,color=ICE,bold=False)
    put(s.image,.599,.407,'bị hấp thụ mạnh hơn.',.018,color=ICE,bold=False)
    d.line(((cx+rad*.5,cy-rad*.923),(w*.515,h*.382),(w*.585,h*.382)),fill=(161,220,230),width=max(1,w//720))
    put(s.image,.599,.511,'Ánh bị vật thể che',.023)
    put(s.image,.599,.573,'Đĩa tối là hành tinh trước sao.',.017,color=ICE,bold=False)
    d.line(((cx+rad*.56,cy+rad*.02),(w*.51,h*.515),(w*.583,h*.515)),fill=(145,166,185),width=max(1,w//720))
    return s


def probability(x,mean,sigma):
    if sigma<=0:
        raise ValueError('sigma must be positive')
    return np.exp(-.5*((x-mean)/sigma)**2)/(sigma*np.sqrt(2*pi))


def axes(im,tag,xt,yt):
    w,h=im.size; d=ImageDraw.Draw(im)
    put(im,.060,.083,tag,.030)
    for i in range(6):
        y=(.237+i*.083)*h
        d.line((w*.107,y,w*.733,y),fill=(53,79,101))
    for i in range(7):
        x=(.107+i*.1043)*w
        d.line((x,h*.237,x,h*.652),fill=(53,79,101))
    d.line((w*.107,h*.237,w*.107,h*.652,w*.733,h*.652),fill=ICE,width=max(1,w//800))
    put(im,.108,.177,yt,.016,color=ICE)
    put(im,.730,.708,xt,.016,color=ICE,anchor='ra')
    return d


def error_board(size,time):
    s=Stage(size,seed=3020,backdrop='board',time=time)
    im=s.image; w,h=size
    d=axes(im,'Sai số và mô hình đối chiếu','Thời điểm (quy ước)','Tín hiệu (quy ước)')
    x=np.linspace(0,1,80); y=.24+.51*x+.09*np.sin(x*3.5)
    px=lambda q:(.107+q*.626)*w
    py=lambda q:(.652-q*.415)*h
    d.line(list(zip(px(x),py(y))),fill=(98,207,222),width=max(2,w//420))
    for i,(e,e2) in enumerate(((.09,.026),(.12,-.035),(.086,.071),(.097,-.061),(.076,.031),(.115,-.045),(.07,.030))):
        xx=.08+.14*i
        yy=.24+.51*xx+.09*sin(xx*3.5)+e2
        a,b=px(xx),py(yy)
        d.line((a,py(yy-e),a,py(yy+e)),fill=(223,166,112),width=max(2,w//650))
        for v in (py(yy-e),py(yy+e)):
            d.line((a-4*w/1280,v,a+4*w/1280,v),fill=(223,166,112),width=max(1,w//850))
        r=max(2,w//370)
        d.ellipse((a-r,b-r,a+r,b+r),fill=(250,184,118))
    put(im,.768,.285,'Điểm giả lập',.018,color=(250,184,118))
    put(im,.768,.371,'Thanh sai số ví dụ',.016,bold=False)
    put(im,.768,.441,'Đường mô hình',.018,color=(98,207,222))
    put(im,.768,.534,'Không phải phép đo',.016,color=ICE,bold=False)
    return s


def density_board(size,time):
    s=Stage(size,seed=3034,backdrop='board',time=time)
    im=s.image;w,h=size
    d=axes(im,'Hai kịch bản có bất định','Giá trị (quy ước)','Mật độ xác suất')
    x=np.linspace(-4.2,4.3,250)
    data=((-.72,.88,(105,206,218)),(.86,1.17,(243,167,99)))
    px=lambda q:(.107+(q+4.2)/8.5*.626)*w
    py=lambda q:(.652-q/.51*.415)*h
    for mean,sigma,color in data:
        pdf=probability(x,mean,sigma)
        d.line(list(zip(px(x),py(pdf))),fill=color,width=max(2,w//410))
    put(im,.771,.278,'Kịch bản A',.018,color=data[0][2])
    put(im,.771,.355,'Kịch bản B',.018,color=data[1][2])
    put(im,.771,.476,'Diện tích dưới mỗi',.016,bold=False,color=ICE)
    put(im,.771,.525,'đường cong bằng 1.',.016,bold=False,color=ICE)
    put(im,.108,.752,'Hai phân bố có thể chồng lấp; một giá trị không quyết định được kịch bản.',.015,bold=False,color=ICE)
    return s


def reading_room(size,time):
    s=Stage(size,eye=(2.65,1.28,6.57),target=(-.35,.17,-.58),fov=45,time=time,seed=3088,backdrop='lab')
    p=Prop(s)
    p.box((0,1.23,-2.34),(9.6,4.4,.16),(59,84,105))
    p.poly([(-7,-.83,-3),(7,-.83,-3),(7,-.83,7),(-7,-.83,7)],(77,103,113))
    p.box((0,-.40,.07),(4.9,.15,1.27),(99,134,142))
    for x in (-1.70,-.04,1.62):
        p.box((x,.19,-.44),(1.48,1.00,.19),(44,73,92))
        p.box((x,.21,-.324),(1.31,.85,.049),(15,36,53))
        p.box((x,-.23,-.42),(.18,.25,.26),(100,128,136))
        for j in range(4):
            y=-.04+j*.14
            p.line([(x-.55,y,-.285),(x+.54,y,-.285)],(53,96,120),1)
        pts=[(x-.54+.065*i,.09+.16*sin(.69*i+x)+.04*cos(i*2.2),-.280) for i in range(18)]
        p.line(pts,(118,217,222) if x<0 else (246,176,123),2)
    p.box((.53,-.30,.41),(.80,.045,.24),(147,175,166))
    s.finish()
    put(s.image,.055,.094,'Phòng đọc dữ liệu kính viễn vọng',.032)
    put(s.image,.056,.165,'Chia màn hình để so tín hiệu, phổ và mô hình',.017,bold=False,color=ICE)
    return s


def water_cycle(size,time):
    s=Stage(size,seed=3228,backdrop='board',time=time)
    im=s.image; d=s.draw; w,h=size
    pix=lambda xy:(xy[0]*w,xy[1]*h)
    def poly(points,fill):
        d.polygon([pix(xy) for xy in points],fill=fill)
    def arrow(points,color):
        pts=[np.array(pix(a)) for a in points]
        d.line([tuple(q) for q in pts],fill=color,width=max(2,w//330))
        tail=pts[-1]-pts[-2]
        direction=tail/np.linalg.norm(tail)
        turn=np.array((-direction[1],direction[0]))
        end=pts[-1]; back=end-direction*w*.012
        d.polygon([tuple(end),tuple(back+turn*w*.006),tuple(back-turn*w*.006)],fill=color)
    put(im,.063,.082,'Nước luân chuyển giữa biển, đất và khí quyển',.029)
    poly(((.065,.489),(.248,.489),(.352,.483),(.418,.444),(.492,.471),(.584,.304),(.643,.373),
          (.703,.435),(.819,.453),(.934,.494),(.934,.746),(.065,.746)),(106,89,69))
    poly(((.332,.489),(.352,.483),(.418,.444),(.492,.471),(.584,.304),(.643,.373),
          (.703,.435),(.819,.453),(.934,.494),(.934,.525),(.332,.525)),(83,127,104))
    poly(((.065,.465),(.167,.461),(.227,.474),(.327,.471),(.363,.488),(.369,.560),(.065,.563)),(48,111,146))
    poly(((.312,.664),(.416,.651),(.566,.657),(.674,.642),(.797,.652),(.870,.667),
          (.84,.705),(.712,.721),(.533,.707),(.398,.714),(.310,.691)),(54,103,132))
    for x,y,r in ((.376,.213,.063),(.425,.194,.066),(.495,.222,.058),(.539,.223,.04)):
        d.ellipse(((x-r)*w,(y-r*.72)*h,(x+r)*w,(y+r*.72)*h),fill=(107,138,159))
    sky=(148,221,231)
    water=(118,202,248)
    arrow(((.200,.453),(.199,.337),(.245,.237),(.347,.210)),sky)
    arrow(((.497,.25),(.521,.314),(.548,.382)),sky)
    arrow(((.698,.412),(.637,.454),(.519,.485),(.364,.498)),water)
    arrow(((.776,.482),(.764,.552),(.748,.643)),water)
    arrow(((.689,.679),(.528,.677),(.365,.666),(.313,.566)),water)
    put(im,.074,.344,'Bốc hơi',.018,color=sky)
    put(im,.365,.157,'Ngưng tụ',.017)
    put(im,.556,.254,'Mưa',.019,color=sky)
    put(im,.510,.511,'Dòng chảy mặt',.016,color=water)
    put(im,.798,.553,'Thấm',.018,color=water)
    put(im,.493,.686,'Dòng nước ngầm',.016,color=WHITE,anchor='mm')
    return s


def observation_stage(key,size,time):
    return {'EQ011':ligo_stage,'SC068':atmosphere,'SC088':reading_room,
            'GFX020':error_board,'GFX028':water_cycle,'GFX034':density_board}[key](size,time)
