"""Camera QA shots and non-operational educational lab scene dressing."""
from math import sin, pi
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from engine.canvas import Stage, Prop
from assets.hardware import hardware, instrument, sample

NOTES = {
    'CAM024':'Chuyển nét giữa hai mẫu · Hiệu ứng mô phỏng',
    'CAM027':'Bám khóa chủ thể · Tiêu cự và khoảng cách cố định',
    'SC028':'Minh họa một thời đoạn · Không phải tái dựng địa hình',
    'SC039':'Bàn kính hiển vi · Đèn chiếu vùng đặt mẫu',
    'SC040':'Bàn phân tích ánh sáng · Bố trí minh họa',
}


def slide(u):
    return (-1.22 + 2.44*u, .30+.25*sin(pi*u), .52*sin(pi*u))


def camera_parameters(n,u):
    if n==24:
        return (.5,1.28,6.9), (0,.04,0), 38
    if n==27:
        x,y,z=slide(u)
        return (x+1.47,y+1.45,z+5.9), (x,y,z), 40
    raise ValueError(n)


def focus_amount(t):
    u=max(0,min(1,(t-.16)/.68))
    return u*u*(3-2*u)


def camera_stage(n,size,t,q):
    backdrop='lab' if n==24 else 'space'
    s=Stage(size,eye=q.eye,target=q.target,up=q.up,fov=q.fov,near=q.near,
            far=q.far,seed=7124+n,backdrop=backdrop,time=t)
    if n==24:
        # Two disjoint painted layers; no screen-space blur hole across both objects.
        props=[((.94,.01,-1.12),.82,22),((-1.05,.17,1.03),.72,23)]
        bg=np.asarray(s.image)
        # Copy so composing one layer cannot contaminate extraction of the other.
        clean=s.image.copy()
        u=focus_amount(t)
        for (center,scale,kind),blur in zip(props,(1-u,u)):
            layer=Stage(size,eye=q.eye,target=q.target,up=q.up,fov=q.fov,near=q.near,
                        far=q.far,seed=7124+n,backdrop=backdrop,time=t)
            p=Prop(layer,center,scale)
            p.box((0,-.59,0),(1.22,.14,.70),(43,71,93))
            sample(p,kind)
            layer.finish()
            mask=Image.fromarray((np.any(np.asarray(layer.image)!=bg,axis=2)*255).astype('uint8'))
            rad=blur*size[0]*.009
            s.image.paste(layer.image.filter(ImageFilter.GaussianBlur(rad)),(0,0),
                          mask.filter(ImageFilter.GaussianBlur(rad)))
        return s
    u=t*t*(3-2*t)
    hardware(Prop(s,slide(u),.91),7)
    s.sphere((1.37,1.53,-4.2),.72,((39,64,78),(161,188,208)),'crater',289)
    s.sphere((-1.76,-.45,-2.2),.35,((63,74,93),(108,142,156)),'rock',289)
    s.finish()
    return s


def terrain_image(size):
    w,h=size
    x,y=np.meshgrid(np.linspace(0,1,w),np.linspace(0,1,h))
    gl=np.exp(-((x-.71)**2*10+(y-.42)**2*37))
    g=np.random.default_rng(281)
    noise=g.random((h,w))*3
    im=Image.fromarray(np.uint8(np.stack([15+y*38+gl*137+noise,22+y*38+gl*64+noise,36+y*33+gl*28+noise],axis=-1)))
    d=ImageDraw.Draw(im)
    def layer(points,color):
        d.polygon([(round(a*w),round(b*h)) for a,b in points],fill=color)
    layer([(0,.55),(.14,.48),(.31,.52),(.43,.46),(.52,.49),(.65,.44),(.76,.53),(1,.50),(1,1),(0,1)],(55,54,64))
    layer([(.49,.57),(.62,.49),(.66,.47),(.69,.47),(.81,.54),(.97,.57),(1,.66),(1,1),(.55,1)],(66,47,48))
    layer([(.64,.51),(.68,.48),(.70,.49),(.66,.53),(.61,.56),(.71,.59),(.58,.64),(.65,.66),(.52,.74),(.57,.82),(.52,.79),(.46,.74),(.60,.66),(.52,.64),(.66,.59),(.57,.56)],(171,78,41))
    layer([(0,.57),(.17,.56),(.32,.59),(.43,.64),(.55,.71),(.44,.82),(0,.86)],(32,45,57))
    for j in range(23):
        p=.58+j*.010; start=.021+.013*(j%4)
        end=.23+(p-.58)*.58+.055*sin(j*.55)
        d.line([(start*w,p*h),(end*w,(p+.008)*h)],fill=(48+j%5,63+j%7,69+j%8),width=max(1,int(h/365)))
    layer([(0,.68),(.12,.67),(.26,.72),(.42,.82),(0,1)],(20,27,39))
    layer([(1,.66),(.87,.64),(.75,.68),(.70,.72),(.81,.82),(1,1)],(31,27,38))
    return im


def lab_scene(n,size,t):
    if n==28:
        return terrain_image(size)
    s=Stage(size,eye=(3.1,2.38,6.8),target=(0,.13,0),fov=42,seed=2234+n,backdrop='lab',time=t)
    p=Prop(s)
    p.box((0,-.56,0),(5.35,.22,2.70),(66,91,112))
    for xpos in (-1.63,0,1.63):
        p.box((xpos,.70,-1.66),(1.49,1.34,.15),(36,60,80))
        p.box((xpos,1.38,-1.54),(1.20,.065,.07),(115,166,185))
    if n==39:
        g=Prop(s,(-.28,.02,.26),1.26)
        # Microscope silhouette: independent stand, eyepiece, objectives, stage and illuminator.
        g.box((0,-.31,0),(1.25,.16,1.02),(102,131,150))
        g.box((-.31,.21,-.22),(.20,1.10,.23),(183,203,211))
        g.box((-.09,.70,-.16),(.61,.22,.26),(172,197,207))
        for j in range(6):
            g.box((.14+j*.024,.76+j*.065,-.14+j*.049),(.22,.091,.21),(77,112,132))
        g.box((.27,1.13,.10),(.21,.078,.23),(38,59,77))
        g.box((.14,.50,-.12),(.44,.064,.30),(57,86,108))
        for off,length in [(-.12,.17),(.11,.25)]:
            g.box((.14+off,.47-length/2,-.10),(.099,length,.10),(116,148,163))
        g.box((.13,.05,-.06),(.82,.063,.63),(69,92,108))
        g.box((.13,.10,-.07),(.45,.019,.24),(142,187,194))
        g.box((.13,-.20,-.07),(.23,.05,.23),(230,218,157))
        g.line([(.13,-.17,-.07),(.13,.11,-.07)],(218,228,170),2)
        for j in range(4):
            p.box((.67+j*.24,-.41,.73),(.19,.022,.37),(129,175,193))
    else:
        instrument(Prop(s,(-.53,.02,.14),1.29),13)
        p.box((1.31,.07,-.57),(.96,.69,.16),(29,49,67))
        p.box((1.31,.10,-.469),(.80,.51,.018),(80,128,143))
        p.line([(1.01,.02,-.448),(1.13,.06,-.448),(1.24,.21,-.448),
                (1.45,.11,-.448),(1.63,.16,-.448)],(206,240,211),2)
        p.box((1.31,-.32,-.55),(.47,.06,.48),(72,91,104))
    s.finish()
    return s.image
