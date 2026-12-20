"""Educational Hubble diagram and Moon views, independent from observed images."""
from math import cos, sin, pi
import numpy as np
from PIL import Image, ImageDraw
from engine.canvas import Stage, ICE, WHITE, font
from assets.stellar_views import uneven_texture

LABELS={
    'GFX018':'Điểm giả lập · Hệ số 70 chỉ dùng minh họa, không phải số đo mới',
    'PL009':'Quang cảnh thủ tục · Không phải ảnh hoặc bản đồ địa hình',
    'GFX024':'Pha do phần sáng nhìn thấy; nhật thực cần thẳng hàng gần nút quỹ đạo',
}


def put(im,x,y,s,f=.021,*,bold=True,color=WHITE,anchor='la'):
    ImageDraw.Draw(im).text((x*im.width,y*im.height),s,font=font(max(7,round(f*im.width)),bold),
                           anchor=anchor,fill=color)


def hubble(im):
    w,h=im.size; d=ImageDraw.Draw(im)
    X=lambda x:(.106+.62*x/200)*w
    Y=lambda y:(.689-.43*y/14000)*h
    put(im,.066,.083,'Định luật Hubble–Lemaître',.031)
    put(im,.107,.201,'Vận tốc lùi biểu kiến (km/s)',.016,color=ICE)
    for x in range(0,201,50):
        d.line((X(x),Y(0),X(x),Y(14000)),fill=(60,82,103),width=1)
        put(im,X(x)/w,.72,str(x),.014,color=ICE,anchor='mm',bold=False)
    for y in range(0,14001,3500):
        d.line((X(0),Y(y),X(200),Y(y)),fill=(58,81,102),width=1)
        put(im,.094,Y(y)/h,format(y,',').replace(',',' '),.014,color=ICE,anchor='rm',bold=False)
    d.line((X(0),Y(0),X(200),Y(14000)),fill=(113,210,224),width=max(2,w//460))
    d.line((X(0),Y(14000),X(0),Y(0),X(200),Y(0)),fill=ICE,width=max(1,w//900))
    put(im,.57,.771,'Khoảng cách (Mpc)',.015,color=ICE,anchor='mm')
    for x,delta in ((15,325),(32,-567),(51,347),(66,-880),(90,670),(117,-580),(139,410),(163,-840),(189,420)):
        y=x*70+delta; cx,cy=X(x),Y(y); r=max(2,w//330)
        d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(251,175,107))
    put(im,.765,.259,'v ≈ H₀ × d',.030)
    put(im,.765,.348,'H₀ minh họa:',.018,color=ICE)
    put(im,.765,.403,'70 km/s/Mpc',.020)
    put(im,.765,.512,'Gần hơn',.017,color=ICE)
    put(im,.765,.577,'Xa hơn',.017,color=ICE)
    put(im,.86,.512,'→ chậm',.017,bold=False)
    put(im,.86,.577,'→ nhanh',.017,bold=False)
    return im


def moon_face(image,cx,cy,r,angle=1.12,detail=True):
    w,h=image.size
    l=max(0,int(cx-r)); t=max(0,int(cy-r)); rr=min(w,int(cx+r+1)); b=min(h,int(cy+r+1))
    yy,xx=np.ogrid[t:b,l:rr]
    x,y=(xx-cx)/r,(yy-cy)/r
    q=np.hypot(x,y)
    z=np.sqrt(np.maximum(0,1-q*q))
    cosi=np.clip(cos(angle)*z - sin(angle)*x,0,1)
    ground=.68+.32*uneven_texture(x,y,6,21)+.18*uneven_texture(x,y,31,9)+.065*uneven_texture(x,y,95,98)
    if detail:
        for ax,ay,rx,ry in ((-.37,-.15,.38,.24),(-.51,.14,.40,.36),(.21,-.20,.29,.24),(.40,-.041,.19,.18),(.13,-.49,.17,.12)):
            brown=np.hypot((x-ax)/rx,(y-ay)/ry) +.45*uneven_texture(x,y,9,63)
            ground-=.31*np.exp(-1.4*brown**4)
        for ax,ay,ra in ((-.17,.47,.071),(-.29,.07,.21),(.26,.31,.16),(-.60,.36,.12),(.51,-.44,.10),(.59,.31,.13),(-.47,-.52,.13)):
            c=np.hypot(x-ax,y-ay)/ra
            ground+=.10*np.exp(-((c-.99)/.19)**2)-.13*np.exp(-(c/.76)**3)
            th=np.arctan2(y-ay,x-ax)
            ground+=.025*np.maximum(np.sin(5*th+.3)*np.sin(8*th+.3),0)*np.exp(-((c-2)/1.5)**2)
    rgb=(ground*(.035+.965*cosi**.64))[...,None]*np.array([218,221,222])
    alpha=np.clip((1-q)*r*255,0,255).astype(np.uint8)
    image.paste(Image.fromarray(np.clip(rgb,0,255).astype(np.uint8)),(l,t),Image.fromarray(alpha))


def draw_moon(p):
    stage=p.stage
    x,y,z=stage.project(p.center)
    if stage.near<z<stage.far:
        stage.queue.append((z,moon_face,(stage.image,x,y,stage.scale*1.15*p.scale/z)))


def lunar_stage(size,time):
    s=Stage(size,eye=(.1,.4,5.7),target=(.64,.15,0),fov=37,seed=219,time=time)
    from engine.canvas import Prop
    draw_moon(Prop(s,(0,.40,0),1.0))
    s.finish()
    put(s.image,.598,.294,'Mặt Trăng',.040)
    put(s.image,.598,.391,'Vùng tối trên phần sáng:',.019,color=ICE)
    put(s.image,.598,.446,'đồng bằng bazan minh họa',.019,color=ICE,bold=False)
    put(s.image,.598,.531,'Phần khuất sáng nằm sau đường phân pha.',.014,color=ICE,bold=False)
    return s


def phases(im):
    w,h=im.size
    put(im,.066,.075,'Vì sao ta thấy các pha khác nhau?',.030)
    put(im,.067,.143,'Góc nhìn minh họa ở Bắc bán cầu; pha không do bóng Trái Đất.',.017,color=ICE,bold=False)
    for i,(phi,label) in enumerate(((pi,'Trăng mới'),(-pi/2,'Thượng huyền'),(0,'Trăng tròn'),(pi/2,'Hạ huyền'))):
        x=(.18+.215*i)
        moon_face(im,x*w,.342*h,.087*h,phi,False)
        put(im,x,.465,label,.018,anchor='mm')
    d=ImageDraw.Draw(im)
    d.line((w*.066,h*.518,w*.934,h*.518),fill=(51,80,111),width=max(1,w//640))
    put(im,.07,.564,'Trăng mới thường đi lệch đường thẳng do quỹ đạo nghiêng.',.017,color=ICE)
    put(im,.07,.622,'Nhật thực chỉ xảy ra khi Mặt Trăng ở giữa Mặt Trời và Trái Đất',.018)
    put(im,.07,.674,'và đứng đủ gần nút quỹ đạo để bóng chạm Trái Đất.',.018,bold=False)
    return im


def moon_hubble_image(key,size,time):
    if key=='PL009':
        return lunar_stage(size,time).image
    im=Stage(size,seed=903,time=time).image
    if key=='GFX018':
        return hubble(im)
    if key=='GFX024':
        return phases(im)
    raise ValueError(key)
