"""VT17 diagrams and a civilian observatory control room, built without external artwork."""
from colorsys import hsv_to_rgb
from math import log10, sin

import numpy as np
from PIL import Image, ImageDraw

from engine.canvas import Stage, Prop, font, tone

LABELS = {
    'GFX008': 'Thang bước sóng logarit · Ranh giới các dải là gần đúng',
    'GFX010': 'Độ sâu quá cảnh tổng hợp · Không phải số liệu từ Webb',
    'SC042': 'Phòng điều khiển dân sự minh họa · Không mô phỏng giao diện ESO',
    'SC045': 'Hai trục khác nhau · Dữ liệu tổng hợp, không phải quan sát thật',
}
C = 299792458.0
# Microwaves are a sub-band of radio, shown separately to match conventional diagrams.
BANDS = (
    ('Vô tuyến',1e-1,1e2,(65,126,177)),
    ('Vi ba',1e-3,1e-1,(60,139,157)),
    ('Hồng ngoại',700e-9,1e-3,(201,110,66)),
    ('Khả kiến',380e-9,700e-9,(220,191,112)),
    ('Tử ngoại',1e-8,380e-9,(133,105,169)),
    ('Tia X',1e-11,1e-8,(99,103,168)),
    ('Gamma',1e-13,1e-11,(156,105,145)),
)
BG=(12,26,44)
PANEL=(19,38,59)
LINE=(67,98,122)
PAPER=(223,237,239)
SOFT=(148,184,203)
WATER=(103,201,219)
CARBON=(254,187,106)
VIOLET=(157,145,239)


def wavelength_index(wavelength):
    """Long wavelengths left, short wavelengths right; 10^2 m through 10^-13 m."""
    return (2-log10(wavelength))/15


def frequency_hz(wavelength_m):
    return C/wavelength_m


def absorb_depth(wavelength):
    """Synthetic peaks illustrate longer atmospheric absorption path, not line by line physics."""
    x=np.asarray(wavelength)
    base=1.18+.006*np.sin(x*6.2)
    for center,sigma,amp in [(1.4,.11,.11),(1.9,.14,.09),(2.7,.19,.09),(4.3,.16,.25)]:
        base=base+amp*np.exp(-((x-center)/sigma)**2/2)
    return base


def light_curve(t,depth):
    """Schematic transit of a gas giant on normalized time; no physical retrieval."""
    x=np.asarray(t)
    smooth=np.clip((.64-abs(x))/.24,0,1)
    smooth=smooth*smooth*(3-2*smooth)
    return 1-depth*smooth


class Board:
    def __init__(self,size):
        self.w,self.h=size
        yy,xx=np.ogrid[:self.h,:self.w]
        glow=.54+.32*np.exp(-(((xx-self.w*.50)/self.w)**2+((yy-self.h*.31)/self.h)**2)*2.45)
        self.image=Image.fromarray(np.uint8(np.array(BG)+glow[...,None]*np.array([7,13,22])))
        self.d=ImageDraw.Draw(self.image)

    def p(self,x,y):
        return x*self.w,y*self.h

    def box(self,x,y,w,h,color,outline=None):
        self.d.rounded_rectangle((*self.p(x,y),*self.p(x+w,y+h)),radius=max(2,self.w//145),
                                 fill=color,outline=outline,width=max(1,self.w//740))

    def line(self,coords,color=LINE,width=1):
        self.d.line([self.p(x,y) for x,y in coords],fill=color,width=max(1,round(width*self.w/1280)))

    def text(self,x,y,value,size=.019,color=PAPER,bold=False,anchor='lm'):
        self.d.text(self.p(x,y),value,font=font(max(7,round(size*self.w)),bold),fill=color,anchor=anchor)

    def dots(self,x,y,r,color=SOFT):
        xx,yy=self.p(x,y); rr=max(1,r*self.w)
        self.d.ellipse((xx-rr,yy-rr,xx+rr,yy+rr),fill=color)


def em_spectrum(size):
    b=Board(size)
    b.text(.055,.105,'Ánh sáng không chỉ có phần mắt nhìn thấy',.029,bold=True)
    b.text(.055,.173,'Bước sóng λ  dài → ngắn   ·   Tần số f = c/λ  thấp → cao trong chân không',.016,SOFT)
    x0,w=.08,.86
    def dot(wave):
        return x0+w*wavelength_index(wave)
    y0,h=.322,.112
    b.box(.058,.238,.912,.301,PANEL)
    for j,(name,short,long,color) in enumerate(BANDS):
        xa,xb=dot(long),dot(short)
        b.d.rectangle((*b.p(xa,y0),*b.p(xb,y0+h)),fill=color)
        if j not in (3,4):
            b.text((xa+xb)/2,.286,name,.015,bold=True,anchor='mm')
        elif j==4:
            b.text((xa+xb)/2+.019,.286,name,.015,bold=True,anchor='mm')
    for m,label in [(1e2,'10²'),(1,'1'),(1e-2,'10⁻²'),(1e-4,'10⁻⁴'),(1e-6,'10⁻⁶'),(1e-8,'10⁻⁸'),(1e-10,'10⁻¹⁰'),(1e-12,'10⁻¹²')]:
        x=dot(m)
        b.line([(x,.434),(x,.457)],PAPER)
        b.text(x,.487,label,.013,SOFT,anchor='mm')
    b.text(.937,.487,'m',.015,SOFT,anchor='mm')
    a,c=dot(700e-9),dot(380e-9)
    # Break the leaders above and below the tick-label row. The axis values
    # and endpoints stay unchanged, but the 10⁻⁶ superscript stays clear.
    for edge,target in ((a,.45),(c,.93)):
        b.line([(edge,.430),(edge,.460)],CARBON,2)
        b.line([(edge,.514),(edge,.528),(target,.597)],CARBON,2)
    b.box(.07,.581,.90,.193,PANEL)
    b.text(.092,.628,'Ánh sáng khả kiến',.019,bold=True)
    b.text(.092,.681,'Dải nhỏ · ô bên phải phóng to',.013,SOFT)
    b.text(.092,.729,'Vi ba thuộc nhóm sóng vô tuyến.',.011,SOFT)
    for i in range(260):
        q=i/260
        color=tuple(round(255*z) for z in hsv_to_rgb(.77*q,.78,.94))
        b.d.rectangle((*b.p(.45+.48*q,.611),*b.p(.45+.48*(i+1)/260,.680)),fill=color)
    b.text(.452,.724,'~700 nm · đỏ',.013,SOFT)
    b.text(.93,.724,'~380 nm · tím',.013,SOFT,anchor='rm')
    return b.image


def panel_axes(b,rect,xmarks,ymarks,xlabel,ylabel,title,tiny=False):
    x,y,w,h=rect
    b.box(x,y,w,h,PANEL)
    b.text(x+.030,y+.065,title,.019 if not tiny else .016,bold=True)
    l,top,r,bot=x+.073,y+.14,x+w-.030,y+h-.084
    b.text(l,top-.040,ylabel,.013 if not tiny else .012,SOFT)
    for pt,val in ymarks:
        yy=bot-(bot-top)*pt
        b.line([(l,yy),(r,yy)])
        b.text(l-.010,yy,val,.011,SOFT,anchor='rm')
    for pt,val in xmarks:
        xx=l+pt*(r-l)
        b.line([(xx,top),(xx,bot)])
        b.text(xx,bot+.021,val,.012,SOFT,anchor='mm')
    b.line([(l,top),(l,bot),(r,bot)],SOFT,1.2)
    b.text((l+r)/2,bot+.056,xlabel,.013,SOFT,anchor='mm')
    return l,top,r,bot


def spectrum_panel(b,rect,tiny=False):
    def xnorm(x):
        return (x-1)/4
    def ynorm(y):
        return (y-1.12)/.37
    panels=panel_axes(b,rect,[(xnorm(i),str(i)) for i in range(1,6)],
             [(ynorm(i),str(i).replace('.',',')) for i in (1.15,1.25,1.35,1.45)],
             'Bước sóng (µm)','Ánh sáng bị che (%)','Phổ truyền qua',tiny)
    l,t,r,bot=panels
    def point(x,y):
        return l+(r-l)*xnorm(x),bot-(bot-t)*ynorm(y)
    xx=np.linspace(1,5,301)
    yy=absorb_depth(xx)
    b.line([point(x,y) for x,y in zip(xx,yy)],(112,175,200),2.4)
    for j,x in enumerate(np.linspace(1.02,4.98,53)):
        a,c=point(x,absorb_depth(x)+.014*sin(j*2.89))
        b.dots(a,c,.0028,(220,230,223))
    markings=[(1.4,'H₂O',WATER,.180),(4.3,'CO₂',CARBON,.020)]
    for xx,name,color,gap in markings:
        xx,yy=point(xx,float(absorb_depth(xx)))
        b.line([(xx,yy-.008),(xx,yy-.035),(xx+.018,yy-.047)],color,1.2)
        b.text(xx+.023,yy-.046-gap*.07,name,.016,color,True)
    return panels


def atmosphere_spectrum(size):
    b=Board(size)
    b.text(.052,.090,'Khí quyển để lại dấu vết trong phổ',.031,bold=True)
    b.text(.052,.153,'Ngoại hành tinh đi qua trước sao: khí hấp thụ mạnh ở một số bước sóng.',.016,SOFT)
    spectrum_panel(b,(.055,.199,.890,.492))
    b.text(.065,.735,'Đỉnh cao hơn: ánh sáng sao bị chặn nhiều hơn ở bước sóng đó.',.016,CARBON,bold=True)
    b.text(.065,.777,'Vạch và điểm đo giả lập; không suy ra thành phần của một hành tinh thật.',.014,SOFT)
    return b.image


def dual_chart(size):
    b=Board(size)
    b.text(.049,.102,'Từ đường cong ánh sáng đến phổ truyền qua',.031,bold=True)
    b.text(.049,.170,'Lặp phép đo độ sâu quá cảnh ở nhiều bước sóng để so sánh mức ánh sáng bị chặn.',.016,SOFT)
    l,t,r,bot=panel_axes(b,(.048,.226,.437,.524),
             [(0,'Trước'),(.5,'Giữa'),(1,'Sau')],
             [(0,'0,982'),(.5,'0,991'),(1,'1,000')],
             'Thời gian tương đối','Thông lượng chuẩn hóa','Đường cong ánh sáng',True)
    def point(tau,flux):
        return l+(r-l)*(tau+1)/2,bot-(bot-t)*(flux-.982)/.018
    xx=np.linspace(-1,1,101)
    for depth,color in [(0.0118,WATER),(0.0143,CARBON)]:
        yy=light_curve(xx,depth)
        b.line([point(a,z) for a,z in zip(xx,yy)],color,3)
    b.line([(.145,.776),(.169,.776)],WATER,2)
    b.text(.177,.776,'1,0 µm',.012,WATER)
    b.line([(.274,.776),(.298,.776)],CARBON,2)
    b.text(.305,.776,'4,3 µm',.012,CARBON)
    spectrum_panel(b,(.515,.226,.437,.524),True)
    return b.image


def monitor(p,x,y,z,w,h,mode,t=0):
    dark=(11,25,40)
    p.box((x,y,z),(w+.073,h+.069,.074),(94,122,143))
    front=z+.044
    p.poly([(x-w/2,y-h/2,front),(x+w/2,y-h/2,front),
            (x+w/2,y+h/2,front),(x-w/2,y+h/2,front)],dark)
    def pos(u,v):
        return (x+(u-.5)*w,y+(v-.5)*h,front+.008)
    for mul in (.2,.4,.6,.8):
        p.line([pos(.09,mul),pos(.90,mul)],(41,68,90))
        p.line([pos(mul,.17),pos(mul,.9)],(41,68,90))
    if mode==0:
        a=np.linspace(-1,1,39)
        for dep,color,offset in ((.58,WATER,0),(.70,CARBON,.015)):
            b=light_curve(a,dep)
            p.line([pos(.1+.80*(u+1)/2,.87-.66*(1-v)+offset) for u,v in zip(a,b)],color,2)
    elif mode==1:
        a=np.linspace(1,5,55)
        p.line([pos(.10+.8*(u-1)/4,.20+1.89*(v-1.12)) for u,v in zip(a,absorb_depth(a))],WATER,2)
    elif mode==2:
        arc=np.arange(0,2*np.pi+.2,.2)
        p.line([pos(.5+.34*np.cos(u),.52+.34*np.sin(u)) for u in arc],SOFT)
        p.line([pos(.5+.21*np.cos(u),.52+.21*np.sin(u)) for u in arc],WATER)
        p.dot(pos(.50+.22*np.cos(t),.52+.21*np.sin(t)),.021,CARBON)
    else:
        for j in range(6):
            p.line([pos(.12,.84-j*.114),pos(.13+(.59 if j%2==0 else .47),.84-j*.114)],
                   SOFT if j%2==0 else WATER,2)
            p.dot(pos(.88,.84-j*.114),.008,(128,200,158))


def desk(p,x,z,t):
    p.box((x,-.63,z),(2.23,.13,.93),(105,134,149))
    for a in (-.97,.97):
        p.box((x+a,-.85,z),(.13,.52,.82),(66,91,113))
    for j in range(2):
        px=x-.49+j*.98
        p.box((px,-.493,z-.24),(.36,.065,.24),(68,94,112))
        p.box((px,-.330,z-.23),(.095,.33,.075),(141,173,189))
        monitor(p,px,-.085,z-.24,.74,.45,j,t)
        p.box((px,-.489,z+.237),(.57,.058,.17),(47,65,84))
        for k in range(10):
            xx=px-.25+k*.055
            p.line([(xx,-.456,z+.176),(xx,-.456,z+.295)],(127,159,175))
    p.box((x-.17,-.29,z+.97),(.51,.54,.13),(76,102,128))
    p.box((x-.17,-.56,z+.849),(.58,.13,.42),(88,118,141))
    p.box((x-.17,-.86,z+.849),(.11,.47,.10),(52,75,100))
    p.box((x-.17,-1.077,z+.849),(.68,.08,.57),(41,65,88))


def control_room(stage):
    p=Prop(stage)
    p.box((0,-1.15,-.22),(5.77,.14,3.84),(69,95,116))
    for x in np.linspace(-2.59,2.59,10):
        p.box((x,-.05,-1.98),(.582,2.22,.15),(81,104,124))
    p.box((-2.80,-.03,-1.17),(.12,2.19,1.60),(78,101,126))
    p.box((2.82,-.25,-1.48),(.12,1.72,1.07),(63,87,110))
    p.box((0,1.10,-1.34),(5.76,.14,1.57),(88,117,136))
    p.box((0,1.15,-.68),(4.88,.071,.11),(164,210,222))
    for x in (-1.74,0,1.74):
        p.box((x,.19,-1.80),(1.59,1.17,.071),(59,76,98))
    for j,x in enumerate((-1.73,0,1.73)):
        monitor(p,x,.30,-1.72,1.36,.70,[2,1,3][j],stage.time*.78+.30)
        p.box((x,-.29,-1.72),(1.15,.11,.036),(120,148,160))
    for j,x in enumerate((-1.12,1.13)):
        desk(p,x,-.12-.22*j,stage.time)
    stage.finish()
    if stage.w>=550:
        stage.draw.text((stage.w*.070,stage.h*.123),'Điều hướng kính',font=font(stage.w//64),fill=SOFT)
        stage.draw.text((stage.w*.532,stage.h*.097),'Phổ và chất lượng quan sát',font=font(stage.w//64),fill=SOFT)
    return stage


def room_stage(size,time,eye=None,target=(0,0,0),fov=None,up=(0,1,0),near=.08,far=180):
    default=(2.24+.48*(time-.4),1.95,7.09)
    return Stage(size,eye=default if eye is None else eye,target=(0,-.33,-.31) if eye is None else target,
                 fov=fov or 45,up=up,near=near,far=far,seed=1742,backdrop='lab',time=time)


def spectra_image(key,size):
    return {'GFX008':em_spectrum,'GFX010':atmosphere_spectrum,'SC045':dual_chart}[key](size)
