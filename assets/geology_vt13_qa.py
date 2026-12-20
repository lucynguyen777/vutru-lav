"""Original educational geological facies, stromatolite specimen and context presets."""
from math import sin, cos, pi

import numpy as np

from engine.canvas import font, Stage, Prop, tone

LABELS={
    'GEO009':'Mặt cắt minh họa · Không phải mẫu vật hoặc ảnh hiển vi thật',
    'SC030':'Khoảng 2,4 tỷ năm trước · Sơ đồ định tính, không phải địa điểm thật',
    'SC038':'Kệ và bàn mẫu đá minh họa · Không theo kích thước thật',
    'CAM020':'Camera trượt ngang · Địa tầng minh họa, không dùng để định tuổi',
}
IRON = [(105,60,54),(170,84,64),(126,72,61),(78,78,85),(164,91,64),
        (95,72,77),(153,114,97),(192,112,75),(86,79,83),
        (158,90,69),(188,124,92),(137,105,102)]
MAT = [(139,117,81),(84,83,69),(158,137,95),(109,92,72),
       (182,154,100),(103,91,69),(167,148,111),(91,98,83),
       (145,128,94),(115,96,71),(191,169,127),(105,103,83)]
STEEL=(88,117,142)
EDGE=(177,206,218)
CREAM=(223,217,189)
INK=(35,46,58)


def part(p,x,y,z,scale):
    return Prop(p.stage,p.point((x,y,z)),p.scale*scale)


def layer_edge(x,n,style):
    if style=='mat':
        # Broad nested domes. The arch amplitude increases upward as the stacks grow.
        arches=sum(a*np.exp(-((x-c)/w)**2) for c,w,a in ((-.89,.40,.88),(.04,.52,1.0),(.88,.37,.75)))
        return -.56+n*.072+(.050+n*.027)*arches+.019*sin(8*x+.62*n)
    # Slightly uneven depositional laminae, no faulting.
    return -.87+n*.134+.065*sin(1.04*x+.31)+.026*sin(3.2*x+n*.31)+.018*cos(5*x+.62*n)


def laminated(p,style,extent,z=.46,depth=.64,seed=467):
    lo,hi=extent
    count=12
    columns=38 if style=='mat' else 84
    edges=np.linspace(lo,hi,columns+1)
    colors=MAT if style=='mat' else IRON
    heights=np.asarray([[layer_edge(float(x),n,style) for x in edges] for n in range(count+1)])
    rng=np.random.default_rng(seed)
    for j in range(columns):
        x,xx=edges[j:j+2]
        for n in range(count):
            a,b=heights[n,j:j+2]
            aa,bb=heights[n+1,j:j+2]
            level=.99+.038*cos(j*.42+n*.62)+.033*sin(n*.45+j*.76)
            p.poly([(x,a,z),(xx,b,z),(xx,bb,z),(x,aa,z)],tone(colors[n],level))
            p.poly([(x,a,z-depth),(xx,b,z-depth),(xx,bb,z-depth),(x,aa,z-depth)],
                   tone(colors[n],.70+.08*sin(j)))
            lf=.64+.19*(style=='mat')
            if n%3!=0:
                p.line([(x,aa+.001,z+.003),(xx,bb+.001,z+.003)],tone(colors[n],lf))
        a,b=heights[-1,j:j+2]
        y=-depth+.018*sin(xx*6)
        p.poly([(x,a,z),(xx,b,z),(xx,b-.068,z+y),(x,a-.068,z+y)],
               tone(colors[-1],1.03+.15*cos(j*.42)))
    for k in (0,columns):
        x=edges[k]
        for n in range(count):
            a,b=heights[n:n+2,k]
            p.poly([(x,a,z),(x,b,z),(x,b-.063,z-depth),(x,a-.063,z-depth)],tone(colors[n],.68))
    for _ in range(180 if style=='mat' else 320):
        x=float(rng.uniform(lo+.03,hi-.03))
        i=int(rng.integers(count))
        yy=layer_edge(x,i,style)+rng.uniform(.022,.065)
        length=rng.uniform(.017,.08)
        p.line([(x,yy,z+.006),(x+length,yy+.006*cos(i),z+.006)],tone(colors[i],rng.uniform(.72,1.23)))


def stromatolite(p):
    laminated(p,'mat',(-1.48,1.47),.50,.93,seed=929)
    # Small pedestal under the display rock; no claimed sample size.
    p.box((0,-.64,.04),(3.25,.13,1.15),STEEL)


def shoreline(p):
    # Tile the ground so an opaque foreground polygon cannot swallow the far face.
    for xa in np.linspace(-9,8,18):
        for za in np.linspace(-1.55,3.11,15):
            p.poly([(xa,-.991,za),(xa+1.01,-.991,za),
                    (xa+1.01,-.991,za+.343),(xa,-.991,za+.343)],(78,66,70))


def early_oxygen(p):
    # A marine margin and iron/silica banding as a didactic association, not an outcrop survey.
    p.poly([(-14,-.93,-1.4),(14,-.93,-1.4),(13,-.95,-11),(-13,-.95,-11)],(58,100,107))
    for j in range(25):
        z=-2.0-j*.31
        p.line([(x,-.925,z+.045*sin(j*.8+x*.63)) for x in np.linspace(-11,11,14)],tone((111,157,156),.73+.11*cos(j)))
    for k in range(2):
        z=-12+k*.47
        ridges=[(x,-.69+.30*cos(x*.87+k)+.10*cos(x*3+k),z) for x in np.linspace(-20,20,42)]
        p.poly([(-20,-2.3,z),*ridges,(20,-2.3,z)],tone((109,126,130),.77+k*.18))
    laminated(p,'iron',(-3.35,3.30),.20,1.57,seed=517)
    shoreline(p)
    for j in range(21):
        x=-4+j*.37; z=.85+.43*sin(j*2.61)
        if x>2.8 or x<-3.2 or z>.46:
            k=.12+.043*cos(j*1.6)
            p.poly([(x-k,-.98,z),(x,-.90,z-k*.41),(x+k,-.98,z),(x+.02,-.975,z+k*.60)],
                    tone(IRON[j%12],.86))


def lab(p):
    # Optical inspection bench, display slab and reference drawers; no lab procedure.
    p.box((0,-1.19,-.17),(5.02,.18,2.85),(67,90,109))
    p.box((0,-.85,-.14),(4.98,.16,2.30),(129,151,156))
    for x in (-1.77,1.77):
        p.box((x,-1.0,-.10),(.13,.46,1.80),STEEL)
    p.box((0,-.58,-1.27),(4.38,.63,.18),(85,111,134))
    for j in range(4):
        x=-1.62+j*1.07
        p.box((x,-.51,-1.14),(.88,.40,.15),(126,151,171))
        p.box((x,-.44,-1.025),(.25,.064,.06),EDGE)
    stromatolite(part(p,(-.63),-.33,.29,.64))
    # Angle-poise lamp used as a visual cue, without equipment specifications.
    p.box((-1.88,-.727,-.48),(.41,.10,.42),STEEL)
    p.line([(-1.89,-.679,-.48),(-1.91,.33,-.55),(-1.31,.69,-.46),(-.81,.55,-.30)],EDGE,5)
    p.box((-.78,.51,-.333),(.63,.17,.41),(215,224,216))
    p.box((-.78,.406,-.333),(.55,.034,.33),(245,220,160))
    # Comparison rack: abbreviated red/gray iron formation and unbanded control chip.
    p.box((1.47,-.64,.16),(1.19,.24,.95),STEEL)
    laminated(part(p,1.42,-.27,.16,.38),'iron',(-1.10,1.10),.45,.57,seed=195)
    for j in range(2):
        x=1.21+j*.45
        p.box((x,-.717,.79),(.28,.052,.21),CREAM)
        p.line([(x-.10,-.686,.80),(x+.10,-.686,.80)],INK,2)
    p.box((1.48,-.50,-.72),(1.18,.54,.18),(117,149,167))
    p.box((1.48,-.47,-.611),(1.05,.40,.045),INK)
    for y,color in [(0,(205,101,80)),(1,(127,143,158)),(2,(209,136,91)),(3,(137,153,165))]:
        p.line([(1.13,-.32-y*.086,-.56),(1.78,-.32-y*.086,-.56)],color,3)


def outcrop(p):
    p.poly([(-8,-.92,-2),(-8,-.92,7),(8,-.92,7),(8,-.92,-2)],(68,62,66))
    laminated(p,'iron',(-4.94,4.94),.03,1.12,seed=411)
    for j in range(21):
        x=-4.6+j*.44; z=.65+.15*sin(j*1.51)
        p.poly([(x-.16,-.907,z),(x-.05,-.856,z-.06),(x+.12,-.908,z+.08)],tone(IRON[j%12],.75))


SCENES={30:early_oxygen,38:lab}
CAMS={
    30:((2.23,1.76,6.36),(0,-.22,-.26),41,'water'),
    38:((2.11,2.10,6.82),(0,-.51,-.30),41,'lab'),
}


def geology_scene(n, size, time, eye=None,target=(0,0,0),fov=None,up=(0,1,0),near=.08,far=180):
    default_eye,default_target,default_fov,backdrop=CAMS[n]
    return Stage(size,eye=default_eye if eye is None else eye,
                 target=default_target if eye is None else target,fov=fov or default_fov,
                 up=up,near=near,far=far,seed=600+n,backdrop=backdrop,time=time)


def populate_scene(stage,n):
    SCENES[n](Prop(stage))
    stage.finish()
    if n==38 and stage.w>=550:
        for x,y,text in ((.08,.16,'Mặt cắt stromatolite'),(.64,.16,'Đá sắt phân dải')):
            stage.draw.text((stage.w*x,stage.h*y),text,font=font(stage.w//57),fill=(190,221,225))
    if n==30 and stage.w>=550:
        stage.draw.text((stage.w*.044,stage.h*.080),'Đá sắt phân dải',font=font(stage.w//39,True),fill=(222,235,228))
        stage.draw.text((stage.w*.044,stage.h*.144),'Dấu vết địa hóa · Không tự xác định nồng độ oxy',
                        font=font(stage.w//60),fill=(178,214,210))
    return stage


def specimen_stage(size,time):
    eye=(1.48+.64*(time-.4),1.59,4.33)
    stage=Stage(size,eye=eye,target=(0,-.004,0),fov=34,seed=609,backdrop='lab',time=time)
    stromatolite(Prop(stage))
    stage.finish()
    if stage.w>=550:
        stage.draw.text((stage.w*.045,stage.h*.079),'Các lớp chồng lên nhau theo thời gian',
                        font=font(stage.w//46,True),fill=(221,230,219))
    return stage


def strata_pose(time):
    t=max(0,min(1,time)); u=t*t*(3-2*t)
    x=-1.59+3.12*u
    return (x,.89,4.76),(x+.32,-.25,.08),34


def camera_stage(size,time,view):
    stage=Stage(size,eye=view.eye,target=view.target,fov=view.fov,up=view.up,
                near=view.near,far=view.far,seed=620,backdrop='amber',time=time)
    outcrop(Prop(stage))
    stage.finish()
    return stage
