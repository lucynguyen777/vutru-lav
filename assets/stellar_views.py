"""Original explanatory stellar and geologic views; no measurement maps imported."""
from math import cos, sin
import numpy as np
from PIL import Image, ImageDraw
from engine.canvas import Stage, ICE, WHITE, font

LABELS={
    'CAM017':'Dolly vào cùng một Mặt Trời · Tiêu cự cố định, quỹ đạo sơ đồ',
    'AST001':'Quang cầu sinh từ mã · Vết đen không theo ngày quan sát',
    'AST004':'Ảnh tổng hợp · Lớp khí sao không có ranh giới cứng như sơ đồ',
    'AST005':'Sao lùn trắng minh họa · Không phải ảnh phân giải bề mặt',
    'SC011':'Minh họa một sao như Mặt Trời · Kích cỡ không theo tỉ lệ',
    'SC014':'Sơ đồ quỹ đạo và vị trí tượng trưng · Không theo tỉ lệ',
    'GFX012':'Sơ đồ tổng quát cho sao giống Mặt Trời, không áp cho mọi sao',
    'GFX014':'Thang tuyến tính, mở rộng Liên đại Hiển Sinh ở hàng dưới',
}


def write(im, x, y, txt, fs=.033, *, bold=True, fill=WHITE, anchor='la'):
    return ImageDraw.Draw(im).text((x*im.width,y*im.height),txt,
            font=font(max(8,round(fs*im.width)),bold),fill=fill,anchor=anchor)


def uneven_texture(x,y,frequency,seed):
    """Interpolated deterministic lattice noise; combine scales, not stripes."""
    u,v=x*frequency,y*frequency
    ix,iy=np.floor(u),np.floor(v)
    fx,fy=u-ix,v-iy
    fx=fx*fx*(3-2*fx)
    fy=fy*fy*(3-2*fy)
    def hash_at(dx,dy):
        a=np.sin((ix+dx)*87.525+(iy+dy)*67.301+seed)*12359.372
        return a-np.floor(a)
    top=hash_at(0,0)*(1-fx)+hash_at(1,0)*fx
    bottom=hash_at(0,1)*(1-fx)+hash_at(1,1)*fx
    return top*(1-fy)+bottom*fy-.5


def star(im, x, y, rad, family, time=.4):
    w,h=im.size
    xx=x*w; yy=y*h; r=rad*h
    l,b,rr,t=max(0,int(xx-2*r)),max(0,int(yy-2*r)),min(w,int(xx+2*r)+1),min(h,int(yy+2*r)+1)
    py,px=np.ogrid[b:t,l:rr]
    u,v=(px-xx)/r,(py-yy)/r
    q=np.hypot(u,v)
    z=np.sqrt(np.maximum(0,1-q*q))
    a=np.arctan2(v,u)
    vapor=.5+.5*np.cos(9*a+2*q)*np.sin(13*a-2*q)
    lon=np.arctan2(u,z)
    lat=np.arcsin(np.clip(v,-1,1))
    if family=='sun':
        mix=.36*uneven_texture(lon,lat,82,59)+.23*uneven_texture(lon,lat,43,24)
        mix+=.19*uneven_texture(lon,lat,9,13)
        shade=np.zeros_like(q)
        for sx,sy,rx,ry in ((.35,-.23,.098,.056),(.44,-.18,.066,.042),(-.25,.13,.056,.043),(-.18,.105,.022,.018)):
            sf=(u-sx)**2/rx**2+(v-sy)**2/ry**2
            shade+=.60*np.exp(-sf*2.1)+.29*np.exp(-sf*.51)
        color=np.array([255,170,54])
    elif family=='giant':
        mix=.67*uneven_texture(lon,lat,4.9,23)+.33*uneven_texture(lon,lat,12,51)
        mix+=.20*uneven_texture(lon,lat,26,70)
        shade=.28*np.maximum(0,uneven_texture(lon,lat,7,79))
        color=np.array([242,102,40])
    else:
        mix=np.zeros_like(q)
        shade=np.zeros_like(q)
        color=np.array([200,227,252])
    base=np.asarray(im.crop((l,b,rr,t)),dtype=float).copy()
    falloff=np.exp(-np.clip(q-.94,0,None)*(7 if family=='giant' else 14))
    surrounding=(q>=.93)*falloff*(.44+.41*vapor)
    if family=='dwarf':
        surrounding=np.exp(-q*6.)+.07*np.exp(-q*2.7)
    out=base+surrounding[:,:,None]*color*[.43,.50,.64]
    disc=(.52+.59*z)*np.clip(1+mix-shade,.22,1.42)
    softened=np.clip((1.014-q)*r,0,1)[...,None]
    out=out*(1-softened)+disc[...,None]*color*softened
    im.paste(Image.fromarray(np.clip(out,0,255).astype(np.uint8)),(l,b))


def cycle(im):
    d=ImageDraw.Draw(im)
    w,h=im.size
    write(im,.065,.085,'Sao giống Mặt Trời tiến hóa thế nào?')
    xs=(.184,.499,.813)
    fam=('sun','giant','dwarf')
    rg=(.106,.16,.053)
    y=.409
    for i,(cx,rad,f) in enumerate(zip(xs,rg,fam)):
        star(im,cx,y,rad,f)
        if i==2:
            for k,stroke in enumerate(((34,75,107),(56,114,142),(75,147,175))):
                theta=np.linspace(0,2*np.pi,122)
                radius=(.081+k*.010)*h*(1+.10*np.sin(3*theta)+.047*np.cos(7*theta))
                pts=list(zip(w*cx+radius*np.cos(theta),y*h+radius*np.sin(theta)*.86))
                d.line(pts,fill=stroke,width=max(1,w//820))
        if i<2:
            write(im,cx+.154,y,'→',.027,fill=ICE,anchor='mm')
    for i,(title,notes) in enumerate((
        ('Dãy chính','Hợp nhất hydro ở lõi'),
        ('Sao khổng lồ đỏ','Các lớp ngoài nở rộng'),
        ('Sao lùn trắng','Lõi còn lại, nguội dần'),
    )):
        write(im,xs[i],.646,title,.022,anchor='mm')
        write(im,xs[i],.710,notes,.016,bold=False,fill=ICE,anchor='mm')
    return im


def giant_scene(im,time):
    """Expose 3 selectable illustrative epochs rather than assign a real clock."""
    w,h=im.size
    if time<.26:
        star(im,.366,.43,.159,'sun')
        name='Dãy chính'
        sub=('Lõi hợp nhất hydro.', 'Nguyên mẫu không theo thời gian thực.')
    elif time<.67:
        star(im,.366,.43,.28,'giant')
        name='Sao phồng lên'
        sub=('Lớp ngoài mở rộng.', 'Lõi vẫn nằm bên trong đĩa sáng.')
    else:
        y,x=np.ogrid[:h,:w]
        X=(x-w*.366)/(h*.295)
        Y=(y-h*.43)/(h*.265)
        q=np.hypot(X,Y)
        a=np.arctan2(Y,X)
        rgb=np.asarray(im,dtype=float).copy()
        shell=np.exp(-((q-.74-.075*np.cos(3*a)-.025*np.sin(11*a))/.085)**2)
        shell*=.62+.28*np.cos(2*a)*np.sin(4*a)
        rgb+=shell[...,None]*[49,135,175]
        im=Image.fromarray(np.clip(rgb,0,255).astype(np.uint8))
        star(im,.366,.43,.037,'dwarf')
        name='Lõi còn lại'
        sub=('Khí vỏ tản ra.', 'Lõi nguội dần thành sao lùn trắng.')
    write(im,.62,.306,name,.033)
    for i,text in enumerate(sub):
        write(im,.62,.400+.047*i,text,.017,bold=False,fill=ICE)
    return im


def system_view(im):
    w,h=im.size
    d=ImageDraw.Draw(im)
    c=(w*.425,h*.425)
    labels=('Thủy','Kim','Đất','Hỏa','Mộc','Thổ','Thiên Vương','Hải Vương')
    palette=((147,140,137),(225,184,104),(97,181,217),(221,126,78),(236,176,127),(220,190,140),(134,203,208),(101,139,229))
    qs=(.072,.107,.145,.183,.264,.328,.384,.442)
    for i,r in enumerate(qs):
        rx=r*w*.786; ry=r*h*.72
        d.ellipse((c[0]-rx,c[1]-ry,c[0]+rx,c[1]+ry),outline=(51,88,107),width=max(1,w//780))
        a=(2.58,3.05,2.11,1.35,.45,4.23,5.0,5.50)[i]
        x,y=c[0]+rx*cos(a),c[1]+ry*sin(a)
        rdot=max(1,(3.6+3*(i in (4,5)))*w/1280)
        d.ellipse((x-rdot,y-rdot,x+rdot,y+rdot),fill=palette[i])
    rng=np.random.default_rng(144)
    for a,r in zip(rng.uniform(0,6.283,370),rng.uniform(.201,.239,370)):
        d.point((c[0]+r*w*.786*cos(a),c[1]+r*h*.72*sin(a)),fill=(139,112,98))
    star(im,.425,.425,.048,'sun')
    write(im,.048,.077,'Hệ Mặt Trời nhìn từ xa',.032)
    for i,label in enumerate(labels):
        x=.81*w; y=(.206+.061*i)*h
        r=max(1,w//115)
        d.ellipse((x-r,y-r,x+r,y+r),fill=palette[i])
        write(im,.831,.206+.061*i,label,.016,bold=False,anchor='lm')
    write(im,.057,.737,'Dải chấm: vành đai tiểu hành tinh giữa Sao Hỏa và Sao Mộc',.016,fill=ICE,bold=False)
    return im


def geology(im):
    w,h=im.size
    d=ImageDraw.Draw(im)
    write(im,.07,.073,'Dòng thời gian địa chất Trái Đất')
    palettes=((99,69,138),(138,74,118),(56,100,128),(52,147,119))
    def bar(top, edges, names, ticks, colors):
        for lo,hi,word,c in zip(edges,edges[1:],names,colors):
            a=(.085+.83*lo)*w; b=(.085+.83*hi)*w
            d.rectangle((a,top*h,b,(top+.115)*h),fill=c)
            write(im,.085+.83*(lo+hi)/2,top+.058,word,.016,anchor='mm')
        for frac,label in zip(edges,ticks):
            x=.085+.83*frac
            d.line((x*w,(top+.12)*h,x*w,(top+.152)*h),fill=ICE,width=max(1,w//850))
            write(im,x,top+.18,label,.016,fill=ICE,anchor='mm')
    write(im,.085,.21,'Toàn cảnh · Tỷ năm trước',.018,fill=ICE)
    norm=lambda age,span: 1-age/span
    ages=(4.54,4.031,2.5,.5388,0.)
    bar(.265,tuple(norm(x,4.54) for x in ages),
        ('Hỏa Thành','Thái Cổ','Nguyên Sinh','Hiển Sinh'),
        ('~4,54','4,03','2,5','0,539','Nay'),palettes)
    write(im,.085,.52,'Mở rộng Hiển Sinh · Triệu năm trước',.018,fill=ICE)
    bar(.575,tuple(norm(x,538.8) for x in (538.8,251.9,66,0.)),
        ('Cổ Sinh','Trung Sinh','Tân Sinh'),('~539','~252','66','Nay'),
        ((52,147,119),(42,125,146),(98,76,177)))
    return im


def solar_approach(stage):
    """One world-space target; keep the same Sun throughout the camera move."""
    w,h=stage.image.size
    for rad,color in ((1.52,(46,73,92)),(2.24,(51,87,105)),(3.14,(43,72,95))):
        theta=np.linspace(0,2*np.pi,145)
        stage.line([(rad*cos(a),-.18,rad*sin(a)) for a in theta],color)
    stage.finish()
    x,y,z=stage.project((0.,.05,0.))
    star(stage.image,x/w,y/h,.64*stage.scale/z/h,'sun')
    return stage


def stellar_view(key,size,time=.4):
    im=Stage(size,seed=714,backdrop='space').image
    if key=='GFX014':
        return geology(im)
    if key=='GFX012':
        return cycle(im)
    if key=='SC011':
        return giant_scene(im,time)
    if key=='SC014':
        return system_view(im)
    if key=='AST001':
        star(im,.405,.421,.313,'sun',time)
        write(im,.633,.309,'Quang cầu',.029)
        write(im,.634,.384,'Vết đen mát hơn',.019,fill=ICE,bold=False)
        write(im,.634,.429,'vùng bao quanh',.019,fill=ICE,bold=False)
        d=ImageDraw.Draw(im);w,h=size
        d.line((w*.441,h*.373,w*.558,h*.408,w*.622,h*.408),fill=ICE,width=max(1,w//700))
    elif key=='AST004':
        star(im,.407,.419,.298,'giant',time)
        write(im,.635,.308,'Khổng lồ đỏ',.029)
        write(im,.635,.382,'Lớp ngoài giãn nở',.019,fill=ICE,bold=False)
        write(im,.635,.426,'và nguội hơn',.019,fill=ICE,bold=False)
    else:
        star(im,.363,.389,.100,'dwarf',time)
        write(im,.562,.342,'Lõi sao cô đặc',.029)
        write(im,.562,.416,'Không còn hợp nhất hạt nhân',.017,fill=ICE,bold=False)
        write(im,.562,.460,'ổn định như sao dãy chính',.017,fill=ICE,bold=False)
    return im
