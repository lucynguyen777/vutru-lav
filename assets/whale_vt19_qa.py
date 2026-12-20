"""Illustrative whale and fossil morphology for VT19; no measured specimen is copied."""
from math import cos, sin, pi

import numpy as np
from PIL import Image, ImageDraw

from engine.canvas import Stage, Prop, font, tone

LABELS={
    'BIO017':'Dáng phục dựng · Lông, màu da và dáng chạy chưa biết chắc',
    'BIO018':'Dáng phục dựng · Kiểu màng chân và tư thế bơi là minh họa',
    'BIO019':'Dáng phục dựng · Vây đuôi và màu da không bảo tồn đầy đủ',
    'BIO020':'Dạng cá voi tấm sừng khái quát · Không phải một mẫu vật đo thật',
    'GEO013':'Xương hóa thạch minh họa · Không phải mẫu vật bảo tàng',
    'GFX016':'Chi trước tương đồng · Các sơ đồ không theo cùng tỷ lệ',
    'SC034':'Các nhánh để đối chiếu · Không phải chuỗi tổ tiên trực tiếp',
}
LIGHT=np.array([-.42,.72,.55])
FOSSIL=(202,185,153)
SKY=(145,203,211)
TAN=(162,126,88)
MUD=(168,149,115)
BASIL=(102,158,158)
WHALE=(97,158,184)
COLORS=((228,175,102),(104,196,212),(179,155,207))

# x, body-center y, vertical radius, width radius. All profiles are scene units.
PAK=[(-1.56,.30,.066,.08),(-1.40,.35,.09,.11),(-1.28,.43,.16,.154),
     (-1.09,.39,.195,.169),(-.93,.27,.21,.186),(-.65,.14,.31,.23),
     (-.37,.10,.354,.258),(.01,.08,.31,.238),(.39,.11,.30,.214),
     (.76,.15,.285,.236),(.91,.15,.19,.158),(1.08,.17,.09,.083),
     (1.34,.221,.065,.062),(1.59,.26,.043,.040),(1.80,.272,.020,.018)]
AMB=[(-1.86,.10,.083,.091),(-1.56,.115,.10,.13),(-1.39,.18,.20,.198),
     (-1.10,.145,.26,.229),(-.76,.07,.32,.277),(-.35,.055,.355,.32),
     (.08,.04,.36,.321),(.61,.034,.30,.277),(.94,.05,.236,.211),
     (1.15,.062,.14,.138),(1.42,.089,.101,.106),(1.76,.173,.062,.076),(2.03,.207,.017,.022)]
BAS=[(-2.46,.05,.058,.07),(-2.21,.08,.091,.11),(-1.96,.18,.17,.148),
     (-1.65,.168,.22,.218),(-1.38,.102,.263,.243),(-1.00,.063,.32,.289),
     (-.54,.038,.35,.30),(-.05,.056,.304,.271),(.43,.055,.258,.231),
     (.82,.092,.24,.195),(1.19,.065,.195,.141),(1.62,.052,.162,.12),
     (1.99,.025,.101,.072),(2.26,.0,.055,.054),(2.44,-.044,.046,.045)]
MOD=[(-2.39,.03,.048,.08),(-2.19,.09,.143,.16),(-1.96,.09,.24,.25),
     (-1.61,.03,.36,.34),(-1.17,.008,.445,.38),(-.58,-.018,.462,.435),
     (.06,-.008,.41,.385),(.67,.02,.31,.28),(1.24,.07,.204,.18),
     (1.70,.11,.120,.109),(2.04,.13,.070,.057),(2.28,.13,.054,.046)]


def fin_mesh(p, edge, mid, color):
    for i,(a,b) in enumerate(zip(edge,edge[1:]+edge[:1])):
        p.poly([a,b,mid],tone(color,.81+.11*sin(i*.65)))
    p.line([*edge,edge[0]],tone(color,.66))


def shade(p, rings, color, light=LIGHT):
    for u,v in zip(rings,rings[1:]):
        pts=np.asarray([*zip(u,u[1:]+u[:1],v[1:]+v[:1],v)])
        normals=np.cross(pts[:,1]-pts[:,0],pts[:,2]-pts[:,0])
        lengths=np.linalg.norm(normals,axis=1)
        center=(np.mean(u,axis=0)+np.mean(v,axis=0))*.5
        for i,quad in enumerate(pts):
            if lengths[i] < .000000001:
                continue
            n=normals[i]/lengths[i]
            surface=quad.mean(axis=0)
            if np.dot(n,surface-center)<0:
                n=-n
            if np.dot(n,p.stage.eye-p.point(surface))<=0:
                continue
            g=max(0,float(n@light))
            illumination=.54+.67*g+.034*sin(i*.64)
            p.poly(quad,tone(color,illumination))
    a,b=np.mean(rings[0],axis=0),np.mean(rings[-1],axis=0)
    axis=b-a
    if np.dot(p.stage.eye-p.point(a),axis)<0:
        p.poly(rings[0],tone(color,.76))
    if np.dot(p.stage.eye-p.point(b),axis)>0:
        p.poly(rings[-1],tone(color,.64))


def flow(x, amplitude, time):
    """Vertical rather than fish-style horizontal spine/tail excursion."""
    u=max(0.,(x+.64)/3.1)
    return amplitude*u*u*sin(3.9*x-5.4*time)


def body(p, profile, color, amplitude=0):
    mesh=[]
    for x,y,ry,rz in profile:
        y+=flow(x,amplitude,p.time)
        mesh.append([(x,y+ry*cos(a),rz*sin(a)) for a in np.linspace(0,2*pi,18,endpoint=False)])
    shade(p,mesh,color)


def tube(p, points, radii, color, sample=10):
    rings=[]
    for i,((x,y,z),r) in enumerate(zip(points,radii)):
        direction=np.subtract(points[min(len(points)-1,i+1)],points[max(i-1,0)])
        direction=np.asarray(direction)/np.linalg.norm(direction)
        under=np.cross(direction,(1,0,0)) if abs(direction[0])<.88 else np.cross(direction,(0,1,0))
        under/=np.linalg.norm(under)
        over=np.cross(direction,under)
        c=np.array((x,y,z))
        rings.append([tuple(c+r*(under*cos(a)+over*sin(a))) for a in np.linspace(0,2*pi,sample,endpoint=False)])
    shade(p,rings,color)


def feet(p,x,y,z,width,length,color,web=False):
    for j in range(4):
        u=z+width*(j/3-.5)
        tube(p,[(x+.06,y,u*.98),(x-.02,y-.022,u),(x-length*(1-.05*abs(j-1.5)),y-.01,u+.023*(j-1.5))],
             [width*.20,width*.15,width*.11],color,7)
    if web:
        p.poly([(x+.04,y+.004,z),(x-length*.87,y+.002,z-width*.55),
                (x-length*.89,y+.002,z+width*.55)],tone(color,.77))


def land_legs(p,swim):
    color=MUD if swim else TAN
    for s in (-1,1):
        t=p.time*5.7+(0 if s>0 else pi)
        for i,x in enumerate((-.69,.69)):
            d=(.092 if swim else .10)*sin(t+pi*i)
            if swim:
                front=i==0
                points=[(x,-.02,s*.248),(x+(.14 if front else -.08)+d,-.211,s*.39),
                        (x+(.12 if front else .21)+d,-.387+.063*cos(t),s*.478),
                        (x+(.06 if front else .25)+d,-.435+.053*cos(t),s*.492)]
                tube(p,points,[.173,.107,.075,.056],color)
                feet(p,*points[-1],.163 if front else .22,.12 if front else .26,color,web=True)
            else:
                front=i==0
                points=[(x,-.02,s*.167),(x+(.092 if front else -.058)+d,-.263,s*.218),
                        (x+(-.07 if front else .23)+d,-.512+.04*cos(t),s*.239),
                        (x+(-.15 if front else .18)+d,-.702+.05*cos(t),s*.240)]
                tube(p,points,[.129 if front else .17,.09,.054,.046],color)
                feet(p,*points[-1],.11,.11,tone(color,.61))


def face(p,mode):
    x,y,z={'pak':(-1.302,.486,.139),'amb':(-1.493,.213,.147),'bas':(-1.944,.191,.151),'modern':(-1.769,.149,.353)}[mode]
    p.dot((x,y,z),.037 if mode!='pak' else .043,(50,41,29))
    p.dot((x-.008,y+.012,z+.021),.012,(227,219,177))
    lines={
        'pak':[(-1.543,.314,.083),(-1.385,.279,.11),(-1.225,.273,.136)],
        'amb':[(-1.832,.096,.083),(-1.57,.027,.117),(-1.355,-.018,.169)],
        'bas':[(-2.433,.053,.081),(-2.18,-.008,.131),(-1.90,-.022,.174)],
        'modern':[(-2.37,.014,.083),(-2.17,-.032,.175),(-1.92,-.113,.268),(-1.75,-.16,.322)],
    }
    p.line(lines[mode],(47,52,52),2)
    if mode=='modern':
        for s in (-1,1):
            p.line([(-1.31,.365,s*.082),(-1.17,.424,s*.074)],(39,80,104),2)


def pakicetus(p):
    land_legs(p,False); body(p,PAK,TAN); face(p,'pak')
    for s in (-1,1):
        fin_mesh(p,[(-1.113,.545,s*.129),(-1.104,.665,s*.119),
                    (-.959,.530,s*.145),(-.98,.499,s*.160)],(-1.034,.545,s*.154),TAN)


def ambulocetus(p):
    land_legs(p,True); body(p,AMB,MUD,.20); face(p,'amb')


def fluke(p,tip,time,amp,span,color):
    y=flow(tip,amp,time)
    for side in (-1,1):
        fin_mesh(p,[(tip-.25,y,.018*side),(tip-.10,y+.011,span*.47*side),
                    (tip+.10,y-.038,span*side),(tip+.125,y-.025,span*.63*side),
                    (tip+.021,y+.004,span*.10*side)],(tip-.009,y+.032,span*.41*side),color)


def swimmer(p,modern,skeleton=False):
    data,color,amp=(MOD,WHALE,.13) if modern else (BAS,BASIL,.23)
    if skeleton:
        return skeletal(p,True,curved=False)
    for s in (-1,1):
        x=-.88 if modern else -1.09
        fin_mesh(p,[(x-.24,-.217,s*.26),(x+.19,-.269,s*.25),(x+.62,-.448,s*.58),
                    (x+.28,-.432,s*.71),(x-.14,-.272,s*.34)],
                 (x+.13,-.315,s*.40),color)
        if not modern:
            xx=1.71
            tube(p,[(xx,-.08,s*.092),(xx-.047,-.17,s*.124),(xx+.06,-.232,s*.168),
                    (xx+.132,-.234,s*.17)],[.045,.039,.026,.015],BASIL,8)
    body(p,data,color,amp)
    if not modern:
        # Redraw the visible portion of reduced hind limb outside the body.
        tube(p,[(1.72,-.10,.13),(1.66,-.17,.168),(1.79,-.232,.193),(1.83,-.235,.193)],
             [.037,.038,.024,.015],BASIL,8)
    else:
        fin_mesh(p,[(.92,.31,.000),(1.18,.477,.005),(1.49,.51,.012),
                     (1.42,.421,.012),(1.58,.227,.012)],(1.32,.372,.039),WHALE)
    fluke(p,data[-1][0],p.time,amp,.48 if not modern else .82,color)
    face(p,'modern' if modern else 'bas')


def fossil_bone(p,a,b,width,color=FOSSIL):
    m=(np.asarray(a)+np.asarray(b))/2
    tube(p,[tuple(a),tuple(m),tuple(b)],[width,width*.68,width*.85],color,8)


def skeletal(p,modern,curved=False):
    # Skeleton stylized: broad skull/rostrum, vertebrae and ribs, foreflipper bones.
    x0=-1.82 if modern else -1.77
    depth=.05 if curved else .22
    for s in (-1,1):
        focal=x0-.10
        p.poly([(focal-.47,.16,depth*s),(focal-.14,.261,depth*s),
                (focal+.23,.257,depth*s),(focal+.43,.117,depth*s),
                (focal+.31,-.115,depth*s),(focal-.38,-.009,depth*s)],
               tone(FOSSIL,.84+.11*s),tone(FOSSIL,.55))
        p.line([(focal-.49,-.045,depth*s+.01),(focal-.14,-.133,depth*s+.01),
                (focal+.24,-.181,depth*s+.01),(focal+.39,-.093,depth*s+.01)],FOSSIL,3)
        p.dot((focal+.148,.143,depth*s+.014),.047,(81,72,62))
        for j in range(8 if not modern else 3):
            xx=focal-.34+j*.064
            p.line([(xx,.016,depth*s+.015),(xx+.011,-.005 if modern else -.031,depth*s+.015)],FOSSIL)
    for j in range(23):
        x=-1.51+j*.169
        y=.120-.064*max(0,x)/2+.045*sin(x)
        r=.061-.028*j/22
        p.box((x,y,0),(r*2.26,r*1.04,r*1.42),FOSSIL)
        if j<12:
            rad=.325*sin((j+1)*pi/15)**.67
            for side in (-1,1):
                rib=[(x+(.181 if modern else .16)*(1-cos(a)),y-rad*sin(a),side*rad*.71*(1-cos(a))*.78)
                     for a in np.linspace(.17,2.15,15)]
                p.line(rib,tone(FOSSIL,1 if side>0 else .77),max(1,p.stage.w//375))
    for side in (-1,1):
        q=[(-1.10,.08,side*.218),(-.96,-.21,side*.304),(-.72,-.29,side*.377)]
        fossil_bone(p,*q[:2],.074)
        fossil_bone(p,q[1],q[2],.043)
        fossil_bone(p,(-.96,-.16,side*.311),(-.74,-.236,side*.362),.041)
        for j in range(5):
            a=q[2]
            b=(-.38+.043*j,-.339-.034*j,side*(.439-.016*j))
            p.line([a,b],FOSSIL,2)
            for t in (.30,.55,.77):
                c=tuple(np.asarray(a)*(1-t)+np.asarray(b)*t)
                p.dot(c,.012,FOSSIL)
        if not modern:
            a=(1.62,-.035,side*.057); b=(1.60,-.111,side*.122); c=(1.75,-.143,side*.193)
            fossil_bone(p,a,b,.026); fossil_bone(p,b,c,.024)
        else:
            p.line([(1.48,-.093,side*.095),(1.63,-.128,side*.112)],(210,157,100),2)


def fossil_tray(p):
    p.box((0,-.51,0),(4.73,.16,1.48),(112,119,113))
    for x in (-2.36,2.36):
        p.box((x,-.414,0),(.095,.15,1.48),(164,164,141))
    for z in (-.71,.71):
        p.box((0,-.414,z),(4.76,.15,.068),(164,164,141))
    skeletal(Prop(p.stage,p.point((-.17,-.086,-.04)),p.scale*.89),False,curved=True)
    p.box((1.11,-.298,.48),(.83,.052,.22),(223,217,191))
    for i in range(5):
        x=.82+i*.14
        p.line([(x,-.264,.445),(x,-.264,.525)],(79,78,64))
    p.line([(.80,-.262,.542),(1.48,-.262,.542)],(79,78,64))


def modern_view(p):
    swimmer(p,True)


def basilosaurus(p):
    swimmer(p,False)


BUILDS={17:pakicetus,18:ambulocetus,19:basilosaurus,20:modern_view}
GEOS={13:fossil_tray}
CAMS={
    17:((.13,1.16,5.48),(0,-.065,0),35,'land'),
    18:((.16,1.45,5.74),(0,-.039,0),36,'water'),
    19:((.28,1.61,6.74),(0,-.026,0),36,'water'),
    20:((.06,2.20,6.60),(0,-.014,0),38,'water'),
    13:((1.64,2.76,5.50),(0,-.13,0),39,'lab'),
}


def undersea(stage):
    p=Prop(stage)
    for j in range(6):
        x=-3.6+j*1.35
        p.poly([(x,1.23,-3.39),(x+.16,1.23,-3.39),(x+1.31,-1.38,-4.04),
                (x+1.03,-1.38,-4.04)],(24,65+j*2,80+j*2))
    for j in range(30):
        x=-4.05+j*.28
        y=-.42+.53*sin(j*2.39)
        z=-1.18-.05*(j%7)
        p.dot((x,y,z),.006+.003*(j%4),(106,162,169))


def plate(n,size,time):
    eye,target,fov,bg=CAMS[n]
    stage=Stage(size,eye=eye,target=target,fov=fov,seed=1910+n,backdrop=bg,time=time)
    p=Prop(stage)
    if n==17:
        for j in range(-7,8):
            p.line([(j*.45,-.705,-1.53),(j*.45+.4,-.705,-2.40)],(82,103,92))
        p.poly([(-6,-.762,-4),(6,-.762,-4),(6,-.762,10),(-6,-.762,10)],(89,114,97))
        p.poly([(-1.4,-.756,-.34),(1.71,-.756,-.31),(1.96,-.756,.49),(-1.36,-.756,.52)],(70,92,81))
    elif n!=13:
        undersea(stage)
    (GEOS if n==13 else BUILDS)[n](p)
    stage.finish()
    if n==13 and stage.w>=560:
        stage.draw.text((stage.w*.05,stage.h*.086),'Bộ xương dạng Basilosaurus · Vạch tham chiếu tương đối',
                        font=font(max(11,stage.w//55)),fill=SKY)
    return stage


def contrast_modern(size,time):
    w,h=size
    whole=Stage(size,seed=1992,backdrop='water',time=time)
    pelvis_px=None
    for i,is_bone in enumerate([False,True]):
        half=Stage((w//2 if i==0 else w-w//2,h),eye=(.08,2.20,7.24),seed=892+i,
                   target=(0,-.05,0),fov=43,backdrop='water' if not is_bone else 'lab',time=time)
        if not is_bone:
            undersea(half)
        if is_bone:
            p=Prop(half,(-.23,0,0),.91)
            skeletal(p,True)
            px,py,_=half.project(p.point((1.55,-.10,.11)))
            pelvis_px=(w//2+px,py)
        else:
            modern_view(Prop(half,(0,0,0),.91))
        half.finish()
        whole.image.paste(half.image,(0 if i==0 else w//2,0))
    d=whole.draw
    d.line((w//2,h*.11,w//2,h*.74),fill=(75,121,146),width=1)
    if w>=800:
        px,py=pelvis_px
        d.text((px+w*.060,py+h*.113),'Phần xương chậu nhỏ',font=font(max(10,w//88)),
               fill=(222,171,119),anchor='rm')
        d.line((px,py,px+w*.013,py+h*.073,px+w*.029,py+h*.073),fill=(222,171,119),width=max(1,w//700))
    for i,name in enumerate(('Hình thể ngoài','Sơ đồ xương')):
        d.text((w*(.25+.50*i),h*.685),name,font=font(max(10,w//53),True),fill=SKY,anchor='mm')
    return whole


def compare_limb(size):
    w,h=size
    im=Image.new('RGB',size,(13,27,44)); d=ImageDraw.Draw(im)
    def text(x,y,s,a=.019,color=(224,235,230),bold=False,anchor='mm'):
        d.text((x*w,y*h),s,font=font(max(8,round(w*a)),bold),fill=color,anchor=anchor)
    def mark(x,z,rr,color):
        xx,yy=x*w,z*h; q=rr*w
        d.ellipse((xx-q,yy-q,xx+q,yy+q),fill=color)
    def segment(points,color,line):
        d.line([(x*w,y*h) for x,y in points],fill=color,width=max(2,int(line*w)))
    text(.50,.089,'Cùng nhóm xương, khác cách vận động',.033,bold=True)
    text(.50,.158,'So sánh chi trước của hai nhánh cá voi, không cùng tỷ lệ',.015,color=SKY)
    for i,(x,title) in enumerate(((.070,'Pakicetus: chi trước đi trên cạn'),(.535,'Cá voi hiện đại: chi trước thành vây'))):
        d.rounded_rectangle((w*x,h*.223,w*(x+.395),h*.681),radius=max(3,w//155),
                            fill=(23,45,66),outline=(56,92,113),width=1)
        text(x+.197,.28,title,.016,bold=True)
        y1,y2=((.434,.559) if i==0 else (.414,.485))
        a=(x+.16,.343); b=(x+.193,y1)
        c1=(x+.211,y2); c2=(x+.231,y2-.008)
        if i:
            outline=[(x+.125,.343),(x+.164,.326),(x+.219,.392),(x+.294,.498),
                     (x+.327,.611),(x+.263,.626),(x+.190,.528),(x+.131,.456)]
            d.polygon([(u*w,v*h) for u,v in outline],fill=(33,73,91),outline=(91,145,163))
        segment([a,b],COLORS[0],.013)
        segment([b,c1],COLORS[1],.008)
        segment([(b[0]+.012,b[1]-.003),c2],COLORS[1],.006)
        for xy in (a,b,c1,c2):
            mark(*xy,.005, (216,224,220))
        for j in range(5):
            f=j-2
            bend=(x+.229+f*.013,y2+.035)
            q=(x+.242+f*.015,y2+.077+.006*(j%2))
            if i:
                bend=(x+.217+f*.012,y2+.056)
                q=(x+.251+f*.013,y2+.136+.008*(j%3))
            segment([c1,bend,q],COLORS[2],.004)
            for s in ((.50,.80) if i else (.70,)):
                mark(bend[0]*(1-s)+q[0]*s,bend[1]*(1-s)+q[1]*s,.0032,(211,191,228))
    for x,s,c in zip((.17,.46,.73),('Xương cánh tay','Hai xương cẳng tay','Đốt ngón'),COLORS):
        mark(x-.028,.749,.008,c); text(x-.010,.75,s,.016,c,True,anchor='lm')
    return im


def evolution_scene(stage):
    w,h=stage.w,stage.h
    tiles=[(17,'Pakicetus'),(18,'Ambulocetus'),(19,'Basilosaurus'),(20,'Cá voi hiện đại')]
    tile_h=int(h*.408)
    for i,(n,title) in enumerate(tiles):
        x=(i%2)*w//2; y=(i//2)*tile_h
        sub=plate(n,(max(1,w//2),max(1,h//2)),stage.time)
        tile=sub.image.resize((w//2,tile_h),Image.Resampling.LANCZOS)
        # Reserve the bottom of each panel for its label, before the shared footer.
        stage.image.paste(tile,(x,y))
        stage.draw.text((x+w*.049,y+h*.055),title,font=font(max(10,w//57),True),fill=(223,236,235))
    stage.draw.line((w//2,h*.027,w//2,h*.811),fill=(82,129,145),width=1)
    stage.draw.line((w*.03,tile_h,w*.97,tile_h),fill=(82,129,145),width=1)
    return stage
