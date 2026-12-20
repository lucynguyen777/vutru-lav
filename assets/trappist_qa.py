"""Procedural illustrations of TRAPPIST-1, not a sky map or planetary imagery."""
from math import cos, sin, tau
import numpy as np
from PIL import Image, ImageDraw
from engine.canvas import Stage, Prop, ICE, WHITE, font
from assets.stellar_views import star, uneven_texture

PERIODS=(1.51,2.42,4.05,6.10,9.21,12.35,18.77)
DISTANCES=(.01154,.01580,.02227,.02925,.03849,.04683,.06189)
MARKERS=((248,143,88),(246,183,107),(170,201,216),(106,194,200),
         (139,182,246),(180,163,232),(218,192,244))
LABELS={
    'PL016':'Bề mặt đá minh họa · Chưa có ảnh bề mặt phân giải',
    'PL017':'Màu và địa hình giả lập · Không suy ra khí quyển từ ảnh',
    'SC023':'Hệ sao lùn đỏ giả lập · Kích thước và khoảng cách được nén',
    'SC043':'Hình học quá cảnh minh họa · Không phải số đo Webb',
    'CAM021':'Trên mặt phẳng quỹ đạo · Chu kỳ gần đúng, bán kính vẽ tượng trưng',
    'GFX011':'Vùng ôn hòa không đồng nghĩa có nước, khí quyển hay sự sống',
    'GFX023':'Khoảng cách quỹ đạo trung bình gần đúng · Không phải khoảng cách tức thời',
}


def text(im,x,y,txt,*,f=.019,anchor='la',color=WHITE,bold=True):
    ImageDraw.Draw(im).text((x*im.width,y*im.height),txt,
                            font=font(max(7,round(im.width*f)),bold),fill=color,anchor=anchor)


def orbital_angle(index, days):
    return (2.48+index*1.03 + tau*days/PERIODS[index]) % tau


def rock_disc(image,cx,cy,r,n):
    """Generate visibly solid illustrative terrain with different coarse features."""
    l=max(0,int(cx-r)); t=max(0,int(cy-r))
    rr=min(image.width,int(cx+r)+1); b=min(image.height,int(cy+r)+1)
    if l>=rr or t>=b:
        return
    yy,xx=np.ogrid[t:b,l:rr]
    x,y=(xx-cx)/r,(yy-cy)/r
    q=np.hypot(x,y)
    z=np.sqrt(np.maximum(0,1-q*q))
    surface=.53+.62*uneven_texture(x,y,5,n)+.28*uneven_texture(x,y,18,n+171)
    surface+=.14*uneven_texture(x,y,59,n+63)
    if n==16:
        craters=((-0.51,-.24,.15),(.03,-.32,.22),(-.18,.29,.09),(.33,.36,.16),(.25,-.48,.08))
    else:
        craters=((-0.08,-.29,.20),(.38,.25,.13),(-.36,.18,.15),(-.35,-.61,.10),(.4,-.35,.09))
        plate=np.sin(3.4*x+3*y)+.21*np.sin(15*y-3.8*x)
        surface-=.16*np.exp(-(plate/.11)**2)
    for ax,ay,radius in craters:
        c=np.hypot(x-ax,y-ay)/radius
        surface+=.12*np.exp(-((c-1)/.14)**2)-.30*np.exp(-(c/.74)**4)
    shade=np.clip(-.38*x-.30*y+.86*z,.12,1)
    tone=np.clip(surface,0,1)
    dark,light=((58,49,65),(220,152,126)) if n==16 else ((59,53,58),(189,170,144))
    rgb=(np.array(dark)+(np.array(light)-dark)*tone[:,:,None])*shade[:,:,None]
    alpha=Image.fromarray(np.clip((1-q)*r*255,0,255).astype(np.uint8))
    image.paste(Image.fromarray(np.clip(rgb,0,255).astype(np.uint8)),(l,t),alpha)


def world_planet(p,n):
    stage=p.stage
    x,y,z=stage.project(p.center)
    if stage.near < z < stage.far:
        stage.queue.append((z,rock_disc,(stage.image,x,y,stage.scale*1.22*p.scale/z,n)))


def stage_for_planet(n,size,time):
    s=Stage(size,eye=(.09,.27,6.28),target=(.57,-.05,0),fov=38,time=time,seed=182)
    world_planet(Prop(s,(.0,.14,0),1),n)
    s.finish()
    if n==16:
        text(s.image,.59,.31,'TRAPPIST-1 b',f=.029)
        text(s.image,.59,.391,'Hành tinh trong cùng',color=ICE)
        text(s.image,.59,.453,'Một vòng ~1,51 ngày Trái Đất',color=ICE,bold=False)
    else:
        text(s.image,.59,.31,'TRAPPIST-1 c',f=.029)
        text(s.image,.59,.391,'Hành tinh thứ hai',color=ICE)
        text(s.image,.59,.453,'Một vòng ~2,42 ngày Trái Đất',color=ICE,bold=False)
    return s


def orbit_stage(stage, *, paper=False):
    days=stage.time*1.32
    theta=np.linspace(0,tau,112)
    for i, color in enumerate(MARKERS):
        radius=(.38+.28*i) if paper else (.60+.48*i)
        stage.line([(radius*cos(a),0,radius*sin(a)) for a in theta],tuple(int(.36*c) for c in color))
        ang=orbital_angle(i,days)
        stage.dot((radius*cos(ang),0,radius*sin(ang)),.041+(i in (0,1))*.022,color)
    stage.finish()
    x,y,d=stage.project((0,0,0))
    star(stage.image,x/stage.w,y/stage.h,stage.scale*.16/d/stage.h,'giant')
    return stage


def angled_view(size,time):
    s=Stage(size,eye=(1.5,5.43,8.16),target=(0,0,0),fov=42,time=time,seed=818)
    orbit_stage(s)
    text(s.image,.062,.10,'Bảy hành tinh quanh sao lùn đỏ',f=.031)
    text(s.image,.062,.171,'Từ trong ra ngoài: b · c · d · e · f · g · h',color=ICE,bold=False)
    return s.image


def transit_view(im):
    w,h=im.size
    d=ImageDraw.Draw(im)
    text(im,.08,.10,'Quá cảnh: hành tinh đi qua đĩa sao',f=.031)
    star(im,.30,.45,.219,'giant')
    d.line((w*.08,h*.465,w*.545,h*.465),fill=(134,130,161),width=max(1,w//850))
    for i,x in enumerate((.20,.29,.39)):
        r=(.025 if i==1 else .023)*h
        d.ellipse((x*w-r,.465*h-r,x*w+r,.465*h+r),fill=(17,20,29) if i==1 else None,outline=ICE)
    # A representative inset flux dip, not a curve imported from observations.
    d.line((w*.60,h*.29,w*.60,h*.615,w*.92,h*.615),fill=ICE,width=max(1,w//720))
    xs=np.linspace(.613,.915,200)
    z=np.clip((.073-np.abs(xs-.764))/.024,0,1)
    dy=z*z*(3-2*z)
    d.line(list(zip(xs*w,(.375+.155*dy)*h)),fill=(114,212,224),width=max(2,w//480))
    text(im,.62,.28,'Độ sáng',color=ICE,f=.016)
    text(im,.90,.64,'Thời gian',color=ICE,f=.016,anchor='ra')
    text(im,.08,.735,'Ba vị trí của cùng một hành tinh; đồ thị không dùng số liệu đo',color=ICE,f=.017,bold=False)
    return im


def habitat_view(im):
    w,h=im.size
    d=ImageDraw.Draw(im)
    text(im,.075,.10,'Không quá nóng, không quá lạnh?',f=.033)
    for x,c in ((.08,(127,61,47)),(.36,(48,110,91)),(.64,(53,79,119))):
        d.rounded_rectangle((x*w,.35*h,(x+.267)*w,.54*h),radius=max(4,w//100),fill=c)
    for x,a,b in ((.21,'Gần sao','Nhận nhiều nhiệt'),(.495,'Vùng ôn hòa','Nếu có điều kiện phù hợp'),(.77,'Xa sao','Nhận ít nhiệt')):
        text(im,x,.41,a,f=.026,anchor='mm')
        text(im,x,.495,b,color=ICE,f=.017,anchor='mm',bold=False)
    d.line((w*.09,h*.617,w*.893,h*.617),fill=ICE,width=max(1,w//520))
    text(im,.892,.655,'Xa sao hơn →',color=ICE,f=.019,anchor='ra')
    text(im,.08,.716,'Còn phải xét khí quyển, áp suất và nguồn nước.',color=ICE,f=.019,bold=False)
    return im


def distance_view(im):
    w,h=im.size
    d=ImageDraw.Draw(im)
    text(im,.075,.09,'Khoảng cách quỹ đạo trong hệ TRAPPIST-1',f=.032)
    text(im,.075,.164,'Đơn vị AU · 1 AU ≈ khoảng cách trung bình Trái Đất–Mặt Trời',
         color=ICE,f=.017,bold=False)
    f=lambda a:(.142+.75*a/.065)*w
    for j in range(7):
        x=f(j*.01)
        d.line((x,.237*h,x,.682*h),fill=(44,72,95),width=1)
        text(im,x/w,.710,f'{j*.01:.2f}'.replace('.',','),anchor='mm',f=.015,color=ICE)
    for i,(r,color) in enumerate(zip(DISTANCES,MARKERS)):
        y=(.258+.059*i)*h
        x=f(r)
        d.line((f(0),y,x,y),fill=color,width=max(2,w//260))
        d.ellipse((x-4*w/1280,y-4*w/1280,x+4*w/1280,y+4*w/1280),fill=color)
        text(im,.105,y/h,chr(ord('b')+i),anchor='mm',f=.019)
    return im


def trappist_image(key,size,time=.4):
    if key=='SC023':
        return angled_view(size,time)
    im=Stage(size,seed=813,time=time).image
    if key=='SC043':
        return transit_view(im)
    if key=='GFX011':
        return habitat_view(im)
    if key=='GFX023':
        return distance_view(im)
    raise ValueError(key)
