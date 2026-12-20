"""VT09 CPU 3D preview models. Illustrative; no NASA imagery or meshes reused."""
from functools import lru_cache
from math import cos, sin, pi, sqrt

import numpy as np

from engine.canvas import Stage, Prop, font, tone
from assets.space_gear_qa import hoop, revolved

LABELS = {
    'PL015': 'Bennu minh họa · Không phải ảnh từ OSIRIS-REx',
    'GEO002': 'Mẫu mô phỏng · Không theo tỷ lệ hoặc kết quả xét nghiệm',
    'EQ015': 'Khoang trả mẫu OSIRIS-REx · Sơ đồ tháo rời, không theo tỷ lệ',
    'SC058': 'Trường giả lập · Khoảng cách bị nén, không phản ánh mật độ thật',
    'SC079': 'Phỏng dựng tủ găng khí nitơ · Không phải phòng JSC thật',
    'CAM004': 'Cận cảnh mẫu mô phỏng · Camera tiến gần, tiêu cự cố định',
}
LIGHT=np.array([-.51,.72,.47])


def shaded_mesh(p, vertices, faces, base, seed):
    rng=np.random.default_rng(seed)
    eye=np.asarray(p.stage.eye)
    for indices in faces:
        v=vertices[list(indices)]
        normal=np.cross(v[1]-v[0],v[2]-v[0])
        l=np.linalg.norm(normal)
        if l<1e-9:
            continue
        centroid=v.mean(axis=0)
        normal/=l
        if normal@centroid<0:
            normal=-normal
        if normal@(eye-p.point(centroid))<=0:
            continue
        light=.37+.69*max(0,float(normal@LIGHT))
        p.poly(v,tone(base,light*rng.uniform(.78,1.23)))


@lru_cache(maxsize=28)
def rubble_mesh(seed,sides=12,steps=8,top=False):
    rng=np.random.default_rng(seed)
    vs=[]; faces=[]
    ph=rng.uniform(0,2*pi)
    for i in range(steps+1):
        y=-1+2*i/steps
        for j in range(sides):
            a=(j+.31*(i%2))*2*pi/sides
            if top:
                # Continuous pinched poles and a distinctly wider equatorial ridge.
                radial=max(.056,(1-.40*abs(y)**.82)*sqrt(max(0,1-y*y)))
            else:
                radial=max(.045,sqrt(max(0,1-y*y)))
            spectral=.96+.08*sin(3*a+ph+2*y)+.08*cos(5*a-ph+4*y)+.035*sin(7*a+8*y)
            perturb=rng.uniform(.935,1.06) if top else rng.uniform(.86,1.13)
            vs.append((radial*spectral*perturb*cos(a),y*.82+rng.uniform(-.052,.052),radial*spectral*perturb*sin(a)))
    for i in range(steps):
        for j in range(sides):
            k=(j+1)%sides
            a,b,c,d=i*sides+j,i*sides+k,(i+1)*sides+k,(i+1)*sides+j
            faces.extend(((a,b,d),(b,c,d)) if (i+j)%2 else ((a,b,c),(a,c,d)))
    return np.asarray(vs),faces


def articulated(prop, center, scale=1):
    return Prop(prop.stage,prop.point(center),prop.scale*scale)


def rock(p,seed,color=(135,126,115),size=(1,1,1),phase=0,sides=8,steps=5):
    verts,faces=rubble_mesh(seed,sides,steps)
    s,c=sin(phase),cos(phase)
    m=np.array([[c,0,s],[0,1,0],[-s,0,c]])
    shaded_mesh(p,(verts*size)@m.T,faces,color,seed+7)


def bennu(p):
    phase=p.stage.time*.34
    v,faces=rubble_mesh(615,45,28,True)
    mat=np.array([[cos(phase),0,sin(phase)],[0,1,0],[-sin(phase),0,cos(phase)]])
    shaded_mesh(p,v@mat.T,faces,(124,121,116),105)
    # Boulders follow near-surface model vertices, not mapped to individual observed boulders.
    rng=np.random.default_rng(305)
    for i in rng.choice(np.arange(45,28*45),100,replace=False):
        pos=v[i]@mat.T
        normal=pos/np.linalg.norm(pos)
        if normal@(p.stage.eye-p.point(pos))<.12:
            continue
        r=float(rng.uniform(.012,.059))
        q=articulated(p,pos,r)
        rock(q,int(i),(150,141,126),(1,.55,1.08),i*.33+phase,6,3)


METAL=(180,199,211)
STEEL=(88,112,129)
DARK=(30,43,50)
SHELL=(150,103,65)
GRAIN=(155,149,137)
GRAIN_DARK=(93,89,87)


def samples(p, tray=True):
    if tray:
        p.box((0,-.39,0),(2.59,.17,1.72),(70,83,90))
        for i in range(8):
            for j in range(6):
                x,z=-1.17+i*.293, -.76+j*.254
                p.poly([(x,-.268,z),(x+.294,-.268,z),(x+.294,-.268,z+.255),(x,-.268,z+.255)],(80,96,104))
        for x in (-1.23,1.23):
            p.box((x,-.26,0),(.14,.18,1.64),METAL)
        for z in (-.79,.79):
            p.box((0,-.26,z),(2.40,.18,.11),METAL)
    for i,(x,z,s) in enumerate(((-.68,-.118,.35),(.27,-.29,.29),(.64,.18,.23),(-.16,.07,.19),(-.42,.34,.12),(.02,.43,.085))):
        rock(articulated(p,(x,-.267+.72*s,z),s),615+i,
             GRAIN if i%3==1 else tone(GRAIN_DARK,1.17+i%3*.09),(1,.76,.80),i*.71)
    rng=np.random.default_rng(1661)
    for j in range(79):
        x,z=rng.uniform((-1.03,-.66),(1.06,.66))
        r=rng.uniform(.005,.046)**1.02
        p.poly([(x-r,-.27,z-r*.31),(x-r*.17,-.27+r*.32,z+r*.70),(x+r,-.27,z+r*.30)],
               tone(GRAIN_DARK,.81+.52*rng.random()))


def capsule(p):
    # Documentary exploded abstraction: broad heatshield, internal canister, tapered backshell.
    revolved(p,(-1.54,-.38,0),1,[(-.30,.34),(-.23,.59),(-.15,.68),(.00,.73),(.096,.73),(.143,.69)],SHELL,segments=45)
    for y,r in ((-.280,.47),(-.222,.61),(-.145,.69),(.072,.741)):
        hoop(p,(-1.54,-.38+y,0),r,axis=1,color=(187,135,88))
    revolved(p,(0,-.23,0),1,[(-.31,.39),(-.27,.41),(.23,.41),(.28,.395)],METAL,segments=36)
    for y in (-.51,-.438,-.30,-.049,.06):
        hoop(p,(0,y,0),.415,axis=1,color=(116,150,168),width=2)
    p.box((0,.077,0),(.31,.05,.122),STEEL)
    revolved(p,(1.48,-.35,0),1,[(-.13,.73),(-.045,.72),(.18,.53),(.43,.34),(.48,.28)],(192,181,165),segments=43)
    hoop(p,(1.48,-.47,0),.734,axis=1,color=(119,111,103),width=2)
    for i in range(12):
        a=i*pi/6
        p.line([(1.48+.70*cos(a),-.39,.70*sin(a)),(1.48+.36*cos(a),.059,.36*sin(a))],(145,135,125))
    for x in (-.82,.61):
        for j in range(4):
            p.line([(x+j*.058,-.631,0),(x+j*.058+.035,-.631,0)],(113,166,181),2)


def dispersed(p):
    for i,(x,y,z,s) in enumerate(((-1.99,-.37,.66,.42),(1.58,.52,-1.8,.27),(.21,-.95,-.96,.20),(2.83,-.75,-2.8,.27),
                                  (-2.17,.88,-2.8,.19),(1.63,-.14,1.8,.43),(-.21,1.03,-4.5,.22),(3.30,.93,-6.2,.35),
                                  (-3.76,.21,-6.7,.32),(1.46,1.04,-7.4,.22),(-1.50,-1.43,-5.44,.29))):
        rock(articulated(p,(x,y,z),s),800+i,(151,142,130),(1,.73,1.14),.42*i+.28*p.stage.time)
    bennu(articulated(p,(.13,.07,-.25),1.15))


def glovebox(p):
    outer=(149,174,184); edge=(184,213,216); glass=(29,61,76)
    p.box((0,-1.04,0),(4.33,.21,1.80),STEEL)
    p.box((-.75,-.73,-.01),(2.63,.61,1.60),outer)
    p.box((-.75,-.44,-.019),(2.72,.12,1.71),METAL)
    p.box((-.70,.26,-.55),(2.57,1.37,.16),(119,143,153))
    p.box((-.70,.91,-.07),(2.65,.13,1.16),outer)
    for x in (-2.05,.59):
        p.box((x,.24,-.08),(.13,1.29,1.10),outer)
    # Side panel, dry interior, and front rails; glass omitted for clearer view inside.
    p.poly([(.50,-.38,.46),(.50,-.38,-.55),(.50,.85,-.55),(.50,.85,.46)],glass)
    p.box((-.72,-.335,.00),(2.47,.061,.95),(138,163,174))
    p.box((-.72,.838,-.08),(2.33,.065,.14),(204,227,230))
    samples(articulated(p,(-.80,-.210,.02),.39))
    p.box((-.86,-.21,-.40),(.61,.29,.14),edge)
    for j in range(5):
        p.line([(x,.14+j*.062,-.456) for x in (-1.81,-.79)],(148,182,193),2)
    for x in (-1.25,-.28):
        c=(x,.065,.51)
        revolved(p,c,2,[(0,.222),(.028,.240),(.047,.233)],(183,195,197),segments=27,caps=False)
        hoop(p,(x,.065,.573),.192,color=(227,234,232),width=2)
        p.poly([(x+.193*cos(i*pi/16),.065+.193*sin(i*pi/16),.574) for i in range(32)],(40,66,81))
        p.line([(x-.12,.10,.576),(x-.043,-.04,.576),(x+.13,-.08,.576)],(125,151,166),3)
    for y in (-.406,.88):
        p.box((-.74,y,.521),(2.56,.073,.074),edge)
    p.box((1.41,-.64,-.38),(1.08,.90,.95),STEEL)
    p.box((1.40,-.16,-.31),(1.11,.10,.90),outer)
    p.box((1.42,.40,-.48),(.80,.55,.14),outer)
    p.box((1.42,.40,-.39),(.72,.43,.047),DARK)
    for j,(size,color) in enumerate(zip((.42,.29,.53),((121,195,208),(111,173,142),(148,187,193)))):
        p.line([(1.17,.51-j*.103,-.35),(1.17+size,.51-j*.103,-.35)],color,2)
    for x in (1.12,1.40,1.72):
        p.dot((x,-.14,.15),.025,(133,191,165))
    p.box((-.72,-.70,.86),(2.52,.062,.088),edge)
    p.line([(.4,-.84,-.81),(.82,-.84,-.74),(1.04,-.37,-.60)],(119,166,181),2)


PROP_BUILDERS={('PL',15):bennu,('GEO',2):samples,('EQ',15):capsule}
KEY_BUILDERS={'PL015':bennu,'GEO002':samples,'EQ015':capsule,'SC058':dispersed,'SC079':glovebox,'CAM004':samples}
CAMS={
    'PL015':((.65,.56,4.80),(0,.01,0),34,'space'),
    'GEO002':((1.69,2.31,3.85),(0,-.15,0),40,'lab'),
    'EQ015':((.48,2.59,5.45),(0,-.13,0),35,'lab'),
    'SC058':((.31,.86,5.75),(0,0,0),37,'space'),
    'SC079':((2.8,1.88,6.30),(0,-.24,0),38,'lab'),
}


def macro_pose(time):
    """Camera slides diagonally in real 3D toward the principal rock, not a digital crop."""
    t=float(np.clip(time,0,1))
    t=t*t*(3-2*t)
    return ((-.64+.23*(1-t),.85-.16*t,2.27-.63*t),(-.59,-.13,-.20),32)


def bennu_camera(key,time):
    if key=='CAM004':
        eye,target,fov=macro_pose(time)
        backdrop='lab'
    else:
        eye,target,fov,backdrop=CAMS[key]
        a=(time-.4)*.38
        x,y,z=eye
        eye=(x*cos(a)+z*sin(a),y,z*cos(a)-x*sin(a))
    return eye,target,fov,backdrop


def populate_bennu(key,stage):
    KEY_BUILDERS[key](Prop(stage))
    stage.finish()
    return stage


def bennu_stage(key,size,time):
    eye,target,fov,backdrop=bennu_camera(key,time)
    stage=Stage(size,eye=eye,target=target,fov=fov,seed=252,backdrop=backdrop,time=time)
    populate_bennu(key,stage)
    if key=='EQ015' and size[0]>=600:
        for x,name in ((-1.54,'Tấm chắn nhiệt'),(0,'Hộp mẫu kín'),(1.48,'Vỏ sau')):
            u,_,_=stage.project((x,-.39,0))
            stage.draw.text((u,stage.h*.718),name,font=font(max(12,stage.w//61),True),fill=(178,221,226),anchor='mm')
    return stage
