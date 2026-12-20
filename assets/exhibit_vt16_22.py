"""Procedural paleo exhibit, field instrument prop, and evidence comparison board."""
from math import sin,cos,pi,tau
import numpy as np
from PIL import ImageDraw
from engine.canvas import Stage, Prop, ICE, WHITE, font

LABELS={
    'CAM026':'Tilt từ nhãn tới sọ · Máy ở nguyên vị trí, tiêu cự cố định',
    'BIO053':'Dáng, sừng và diềm cổ minh họa · Màu da không xác định',
    'SC035':'Triceratops phục dựng · Cây cối và sông là bối cảnh tổng hợp',
    'SC041':'Phòng trưng bày giả lập · Mẫu sọ không phải hiện vật chụp',
    'GEO033':'Đạo cụ minh họa quang phổ phản xạ · Không phải số đo',
    'GFX035':'Bảng lập luận minh họa · Một dấu hiệu không đủ kết luận',
}


def words(im,x,y,line,fs=.024,*,bold=True,fill=WHITE,anchor='la'):
    ImageDraw.Draw(im).text((im.width*x,im.height*y),line,fill=fill,
                             font=font(max(8,round(fs*im.width)),bold),anchor=anchor)


def toned(rgb,g):
    return tuple(round(max(0,min(255,c*g))) for c in rgb)


def shell(p,center,axes,color,detail=22):
    """Ellipsoid tri/quad shell in local units, with fixed directional shading."""
    ox,oy,oz=center
    a,b,c=axes
    mer=np.linspace(-pi/2,pi/2,13)
    lon=np.linspace(0,tau,detail+1)
    def loc(u,v):
        return (ox+a*cos(u)*cos(v),oy+b*sin(u),oz+c*cos(u)*sin(v))
    for i,(m,n) in enumerate(zip(mer,mer[1:])):
        h=(m+n)/2
        for j,(v,w) in enumerate(zip(lon,lon[1:])):
            l=(v+w)/2
            light=.67+.36*max(0, .63*sin(h)+.42*cos(h)*sin(l)-.40*cos(h)*cos(l))
            texture=1+.05*sin(2.43*i+6.66*j)*sin(1.52*i+2.72*j)
            p.poly([loc(m,v),loc(m,w),loc(n,w),loc(n,v)],toned(color,light*texture))


def horn(p,start,end,radius,color):
    a,b=np.array(start,float),np.array(end,float)
    unit=(b-a)/np.linalg.norm(b-a)
    v=np.cross(unit,(0,0,1)); v/=np.linalg.norm(v)
    u=np.cross(unit,v)
    base=[tuple(a+radius*(cos(x)*v+sin(x)*u)) for x in np.linspace(0,tau,12,endpoint=False)]
    for i,x in enumerate(base):
        p.poly([x,base[(i+1)%len(base)],tuple(b)],toned(color,.75+.25*(1+sin(i*.53))/2))


def skull(p,bone):
    cream=(218,207,179) if bone else (131,123,75)
    horn_color=(219,201,163) if bone else (188,172,116)
    shell(p,(-1.11,.51,0),(.18,.59,.49),cream)
    shell(p,(-1.46,.19,0),(.48,.28,.31),cream)
    shell(p,(-1.84,.067,0),(.18,.11,.20),toned(cream,.76),16)
    for k in (-1,1):
        z=k*.205
        p.dot((-1.48,.38,z*1.38),.043 if not bone else .082,(27,40,38))
        horn(p,(-1.53,.445,z),(-2.01,.696,z*k*.04+z),.103,horn_color)
    horn(p,(-1.87,.267,0),(-2.09,.472,0),.079,horn_color)


def triceratops(p):
    back=(139,130,85); flank=(151,137,94)
    shell(p,(.06,.036,0),(1.18,.59,.52),back)
    shell(p,(-.66,.14,0),(.64,.46,.51),flank)
    shell(p,(.53,.055,0),(.64,.53,.53),back)
    for side in (-1,1):
        for x,delta in ((-.63,-.075),(.73,.06)):
            z=side*.35
            shell(p,(x,-.39,z),(.212,.361,.168),flank,18)
            shell(p,(x+delta,-.75,z*1.21),(.129,.224,.128),back,18)
            shell(p,(x+delta-.037,-.963,z*1.23),(.174,.082,.138),back,16)
    shell(p,(.92,.04,-.02),(.83,.20,.20),back,20)
    horn(p,(1.46,.041,-.005),(2.20,-.18,-.11),.111,back)
    skull(p,False)


def herb_stage(size,time,in_land=False):
    s=Stage(size,eye=(-3.1,1.90,7.88) if in_land else (-2.58,1.45,6.90),
            target=(.05,-.10,0) if in_land else (.52,-.01,0),fov=43 if in_land else 40,
            seed=1603,backdrop='land' if in_land else 'lab',time=time)
    p=Prop(s)
    if in_land:
        p.poly([(-13,-1.08,-16),(13,-1.08,-16),(13,-1.08,6),(-13,-1.08,6)],(62,125,96))
        p.poly([(-7,-1.065,-6),(8,-1.065,-6),(7.6,-1.065,-3.6),(-4,-1.065,-3.6)],(71,110,133))
        rng=np.random.default_rng(782)
        for i in range(47):
            x=rng.uniform(-9,10);z=rng.uniform(-11,-3.9);h=rng.uniform(.38,1.7)
            p.line([(x,-1.03,z),(x,-1.03+h,z+.11)],(91,94,58),2)
            r=.16+.25*h
            p.sphere((x,-.89+h,z+.11),r,((55,107,76),(131,159,99)),'rock',i)
        for i in range(31):
            x=rng.uniform(-6,6); z=rng.uniform(-2,3.2)
            if abs(x)<2.0 and -.6<z<.7:
                continue
            h=rng.uniform(.14,.55)
            for k in (-1,0,1):
                p.line([(x,-1.067,z),(x+k*h*.3,-.99+h*.45,z),(x+k*h*.8,-1.02+h,z-.12)],(121,154,90),2)
    else:
        p.box((0,-1.12,0),(5.20,.13,1.75),(71,94,105))
    triceratops(p)
    s.finish()
    if in_land:
        words(s.image,.052,.074,'Bãi bồi cuối kỷ Phấn Trắng',.031)
        words(s.image,.054,.146,'Bối cảnh sinh thái minh họa',.017,bold=False,fill=ICE)
    else:
        words(s.image,.68,.247,'Triceratops',.026)
        words(s.image,.681,.318,'Hai sừng trên mắt',.017,bold=False,fill=ICE)
        words(s.image,.681,.372,'và một sừng mũi',.017,bold=False,fill=ICE)
    return s


def gallery(size,time,view=None):
    eye,target,fov=((-2.7,1.62,6.88),(-.54,.14,0),44) if view is None else (view.eye,view.target,view.fov)
    s=Stage(size,eye=eye,target=target,fov=fov,seed=1641,backdrop='lab',time=time)
    p=Prop(s)
    p.poly([(-9,-.81,-4),(9,-.81,-4),(9,-.81,7),(-9,-.81,7)],(69,97,107))
    p.box((0,1.52,-2.87),(11,4.3,.18),(52,83,98))
    for x in (-2.75,2.95):
        p.box((x,.39,-1.86),(1.09,.66,.45),(105,139,147))
        p.box((x,-.32,-1.84),(1.2,.69,.59),(55,81,99))
    p.box((-.88,-.41,0),(4.17,.50,1.69),(57,83,91))
    p.box((-.88,-.139,0),(4.19,.045,1.71),(134,153,153))
    p.box((-.78,.071,0),(.09,.36,.09),(113,115,108))
    skull(Prop(s,(.48,.12,.02),1.04),True)
    p.box((.48,-.017,.53),(.79,.038,.34),(193,202,189))
    p.line([(.19,.004,.552),(.72,.004,.552)],(70,101,101),2)
    p.line([(.26,.004,.621),(.66,.004,.621)],(70,101,101),2)
    s.finish()
    words(s.image,.056,.085,'Trưng bày sọ Triceratops',.031)
    words(s.image,.057,.154,'Mô hình, không phải hiện vật chụp',.016,bold=False,fill=ICE)
    return s


def spectrometer(p):
    p.box((0,.14,0),(1.26,.78,.52),(86,139,145))
    p.box((.50,.08,-.028),(.30,.38,.27),(128,164,165))
    p.box((.805,.075,-.038),(.40,.22,.22),(66,91,106))
    p.box((-.055,-.565,.045),(.34,.78,.33),(61,92,102))
    p.box((-.074,.16,.282),(.80,.43,.036),(14,30,46))
    p.box((-.074,.16,.306),(.72,.35,.021),(21,58,77))
    vals=[.09,.126,.116,.076,.144,.19,.187,.13,.147,.22,.24,.215]
    p.line([(-.38+i*.057,y+.016,.322) for i,y in enumerate(vals)],(138,232,226),3)
    for i in range(3):
        p.dot((-.24+i*.12,-.099,.281),.028,(204,225,204))


def field_kit(size,time):
    s=Stage(size,eye=(1.32,.92,5.92),target=(.15,-.07,0),fov=40,seed=2233,backdrop='lab',time=time)
    p=Prop(s)
    p.box((0,-1.02,0),(4.7,.22,2.2),(93,126,133))
    p.sphere((1.21,-.645,.22),.37,((93,75,66),(164,144,113)),'rock',11,flatten=.72)
    spectrometer(Prop(s,(-.37,.03,.17),1.37))
    s.finish()
    words(s.image,.053,.092,'Máy đọc phổ phản xạ',.030)
    words(s.image,.054,.164,'Màn hình và mẫu đá giả lập',.018,bold=False,fill=ICE)
    return s


def evidence_board(size,time):
    s=Stage(size,seed=2235,backdrop='board',time=time)
    w,h=size; d=s.draw
    words(s.image,.063,.088,'Một vệt tối có đủ để nhận dạng đá?',.030)
    rows=(('Quan sát','Vệt hấp thụ xuất hiện','ở một vùng bước sóng.',(102,182,219)),
          ('Giả thuyết','Có thể là dấu hiệu','của một nhóm khoáng vật.',(225,168,110)),
          ('Kiểm chứng','Đối chiếu nhiều đặc trưng,','xét hỗn hợp và sai số.',(107,211,175)))
    for i,(label,a,b,col) in enumerate(rows):
        x=.065+.302*i
        d.rounded_rectangle((x*w,.233*h,(x+.269)*w,.633*h),radius=max(4,w//96),
                            fill=(20,41,61),outline=col[0:3],width=max(1,w//900))
        words(s.image,x+.020,.293,label,.024,fill=col)
        words(s.image,x+.020,.403,a,.017,bold=False)
        words(s.image,x+.020,.467,b,.017,bold=False)
    words(s.image,.065,.700,'Giữ giả thuyết mở nếu còn cách giải thích khác.',.019,bold=False,fill=ICE)
    return s


def exhibit_stage(key,size,time):
    if key in ('SC035','BIO053'):
        return herb_stage(size,time,key=='SC035')
    return {'SC041':gallery,'GEO033':field_kit,'GFX035':evidence_board}[key](size,time)
