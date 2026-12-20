"""Procedural civilian astronomy hardware: Paranal, Juno, Galileo, MRO, Curiosity."""
from math import cos, sin, pi

import numpy as np

from engine.canvas import Stage, Prop, tone
from assets.space_gear_qa import cell_panel, dish, foil_bus, hoop, revolved, SILVER, WHITE, DARK, BLUE, GOLD

LABELS = {
    'EQ010': 'Phỏng dựng Paranal · Bố trí minh họa, không phải bản đồ thực địa',
    'EQ016': 'Minh họa Juno · Ba cánh pin ở trạng thái triển khai',
    'EQ017': 'Minh họa Galileo · Ăng-ten chính không bung hết',
    'EQ018': 'Minh họa MRO · Không theo tỷ lệ kỹ thuật',
    'EQ019': 'Minh họa Curiosity · Không phải ảnh viễn thám Sao Hỏa',
}


def dome(p, x, z, y):
    # Four Unit Telescope enclosures, roof and slit; not moveable small ATs.
    p.box((x,y-.034,z),(.62,.09,.61),(125,128,142))
    for zz in (z-.24,z+.24):
        p.line([(x-.30,y-.066,zz),(x+.30,y-.066,zz)],(170,175,188))
    c=(x,y,z)
    revolved(p,c,1,[(0,.255),(.30,.255),(.34,.262),(.53,.262),(.60,.24),(.66,.12)],(223,220,205),segments=24)
    # Dark observing slit in the far upper enclosure and blue optics within.
    p.box((x-.025,y+.48,z+.270),(.23,.28,.036),(26,33,48))
    p.box((x-.026,y+.472,z+.283),(.15,.20,.015),(38,53,72))
    p.dot((x+.018,y+.485,z+.297),.038,(104,151,184))
    for j in range(5):
        p.line([(x-.239,y+.12+j*.044,z+.12),(x-.239,y+.12+j*.044,z-.12)],(150,154,166))
    p.box((x+.219,y+.101,z+.136),(.08,.21,.07),(149,155,165))


def paranal(p):
    o=[(-2.12,-1.12,-1.01),(-1.42,-1.095,-1.54),(1.29,-1.068,-1.31),(1.86,-1.098,-.71),
       (2.02,-1.08,.80),(1.30,-1.092,1.25),(-1.70,-1.12,1.37),(-2.24,-1.12,.34)]
    # Deliberately tile the plateau: a single face sorts in front of rear domes.
    rows=[(-1.51,-1.35,1.26),(-1.01,-2.12,1.71),(-.71,-2.15,1.86),
          (.34,-2.24,1.95),(.80,-1.99,2.02),(1.25,-1.77,1.30)]
    for (z0,l0,r0),(z1,l1,r1) in zip(rows,rows[1:]):
        for j in range(7):
            a,b=j/7,(j+1)/7
            p.poly([(l0+a*(r0-l0),-1.12,z0),(l0+b*(r0-l0),-1.12,z0),
                    (l1+b*(r1-l1),-1.12,z1),(l1+a*(r1-l1),-1.12,z1)],
                   (143,121,117))
    foot=[(x*1.17,y-.37,z*1.17) for x,y,z in o]
    for i in range(len(o)):
        j=(i+1)%len(o)
        p.poly([o[i],o[j],foot[j],foot[i]],[(89,68,72),(111,85,78),(124,97,83),(105,80,83)][i%4])
    # Plateau paths are for spatial context only, not optical links.
    p.line([(-2.15,-1.08,.03),(1.69,-1.072,.03),(1.84,-1.079,.59)],(193,168,150),3)
    p.line([(-.96,-1.075,-1.26),(-.96,-1.075,.76),(.55,-1.07,.76)],(174,145,130),3)
    for x,z in ((-1.36,-.63),(-.44,-.37),(.57,-.46),(1.51,-.55)):
        dome(p,x,z,-1.06)
    p.box((.82,-.98,.64),(.83,.16,.42),(194,188,178))
    p.box((.82,-.894,.64),(.92,.028,.50),(165,158,155))
    p.box((-.96,-.98,.92),(.62,.17,.29),(179,173,167))
    # Low auxiliary structures show the site at telescope scale.
    for i in range(7):
        x,z=(-1.84+i*.42, .29+.10*cos(i))
        if i in (1,5):
            p.box((x,-1.036,z),(.14,.076,.12),(182,182,176))
        p.line([(x,-1.067,z-.42),(x+.13,-1.067,z-.42)],(204,174,153))


def juno(p):
    # Near-triangular deployed array configuration on hexagonal avionics vault.
    revolved(p,(0,0,0),1,[(-.43,.48),(-.31,.55),(.25,.55),(.37,.43)],(147,141,128),segments=6)
    foil_bus(p,(0,.13,0),(.61,.57,.60))
    revolved(p,(0,0,0),1,[(.47,.32),(.49,.43),(.57,.54),(.58,.53)],WHITE,segments=32)
    p.dot((0,.608,0),.046,(110,122,138))
    for j in range(5):
        p.box((.381,.13-j*.073,.124),(.026,.042,.17),(167+j*8,166+j*6,147+j*6))
    for k in range(3):
        a=(k-.14)*2*pi/3
        def xy(r,v,y=.035):
            return (r*cos(a)-v*sin(a),y,r*sin(a)+v*cos(a))
        p.line([xy(.46,0),xy(2.56,0)],WHITE,3)
        for strip in range(3):
            start=.62+strip*.66; end=start+.622
            for col in range(6):
                u=start+(end-start)*col/6
                v=u+(end-start)*.94/6
                for row in range(2):
                    d=-.22+row*.225; e=d+.207
                    p.poly([xy(u,d),xy(v,d),xy(v,e),xy(u,e)],tone(BLUE,.85+.09*((strip+col+row)%4)),(127,166,199))
            p.line([xy(start,-.235),xy(end,-.235),xy(end,.227),xy(start,.227),xy(start,-.235)],SILVER)
        if k==1:
            p.line([xy(2.54,0,.06),xy(3.04,0,.075)],SILVER,2)
            p.dot(xy(3.03,0,.09),.053,DARK)


def galileo(p):
    # Failure-era form: asymmetric partly opened mesh antenna; no full bowl.
    revolved(p,(0,0,0),2,[(-1.03,.28),(-.87,.46),(-.29,.54),(.19,.54),(.38,.44)],(179,142,92),segments=16)
    for z in (-.85,-.68,-.35,-.19,.14):
        hoop(p,(0,0,z),.548 if z>-.44 else .475,color=(232,180,104),width=2)
    p.line([(0,0,.34),(0,0,1.56)],(202,203,190),4)
    lengths=(.70,.78,.77,.75,.64,.53,.40,.32,.20,.14,.14,.21,.35,.46,.50,.61,.67,.73)
    web_mid=[]; web_rim=[]
    for j,r in enumerate(lengths):
        a=j*pi/9
        extension=[(r*.11*cos(a),r*.11*sin(a),.46),(r*.52*cos(a),r*.52*sin(a),.83),(r*cos(a),r*sin(a),1.43)]
        p.line(extension,(180,175,158),2)
        web_mid.append(extension[1]); web_rim.append(extension[2])
    for j in range(18):
        p.line([web_mid[j],web_mid[(j+1)%18]],(118,115,110))
        p.line([web_rim[j],web_rim[(j+1)%18]],(170,167,154))
    revolved(p,(0,0,1.49),2,[(0,.09),(.13,.12),(.16,.08)],SILVER,segments=20)
    # Scientific booms and a pair of simplified power-system silhouettes.
    for side in (-1,1):
        p.line([(side*.31,-.18,-.78),(side*.97,-.35,-.88)],(185,182,172),4)
        revolved(p,(side*.97,-.35,0),2,[(-1.30,.10),(-1.19,.15),(-.48,.15)],DARK,segments=18)
        for j in range(6):
            hoop(p,(side*.97,-.35,-1.17+j*.11),.163,color=(138,148,153))
    a,b=(.44,.17,-.40),(2.10,.93,-.60)
    q=np.linspace(a,b,10)
    p.line(q,SILVER,2); p.line(q+(.018,.073,.008),SILVER)
    for j in range(9):
        p.line([q[j],q[j]+(.018,.073,.008),q[j+1]],(129,148,158))
    p.box(b,(.15,.17,.16),DARK)


def mro(p):
    foil_bus(p,(0,0,-.10),(1.41,.83,.90))
    p.box((.02,.17,.36),(.52,.36,.19),DARK)
    revolved(p,(.05,.16,0),2,[(.35,.18),(.51,.22),(.58,.22)],(36,52,64),segments=24)
    p.dot((.05,.16,.591),.157,(9,20,39))
    p.dot((.02,.18,.609),.045,(64,111,157))
    p.box((-.39,-.17,.38),(.28,.27,.15),SILVER)
    # Dish on stand; camera payload faces toward Mars in the mission.
    p.line([(0,.33,-.11),(0,.93,-.10)],SILVER,5)
    dish(p,(0,1.03,.02),.66)
    for s in (-1,1):
        p.line([(s*.65,.01,.06),(s*2.28,.04,.06)],SILVER,4)
        for a,b in ((.85,1.55),(1.59,2.29)):
            cell_panel(p,s*a,s*b,-.47,.54,.043,tilt=-.21,cols=5)
    for j in range(3):
        p.box((-.49+j*.38,-.365,.4),(.16,.14,.18),(169,177,183))


def curiosity(p):
    # Six wheels with spaced chevron grousers and geometrically distinct camera head.
    p.box((-.16,-.12,0),(1.96,.45,1.20),(209,203,190))
    p.box((-.14,.119,-.01),(1.84,.059,1.21),(162,148,125))
    for s in (-1,1):
        for i,x in enumerate((-1.07,-.15,.84)):
            z=s*.82
            revolved(p,(x,-.52,z),2,[(-.135,.235),(-.105,.274),(.118,.274),(.144,.241)],(83,87,94),segments=26)
            for j in range(18):
                a=j*2*pi/18
                pts=[(x+.280*cos(a+d),-.52+.280*sin(a+d),z+w) for d,w in [(-.09,-.107),(.045,0),(-.09,.110)]]
                p.line(pts,(149,159,162),2)
            hoop(p,(x,-.52,z+s*.154),.181,color=(151,153,144),width=2)
            p.dot((x,-.52,z+s*.168),.078,(163,155,139))
            p.line([(x,-.47,z-s*.09),(x+.30,-.25,z-s*.14),(.26,-.037,s*.61)],(159,172,173),4)
    p.box((.55,.52,.06),(.12,.94,.14),SILVER)
    p.box((.55,1.01,.07),(.46,.20,.26),(191,181,160))
    p.box((.55,1.15,.10),(.25,.24,.22),WHITE)
    p.dot((.55,1.16,.226),.083,DARK)
    p.dot((.55,1.17,.243),.035,(103,142,171))
    for x in (.40,.70):
        p.dot((x,1.016,.211),.057,DARK)
        p.dot((x+.01,1.03,.225),.02,(74,120,156))
    p.box((-.71,.165,.26),(.30,.14,.36),WHITE)
    p.box((-.38,.164,-.31),(.37,.10,.36),DARK)
    p.box((.14,.173,-.30),(.35,.10,.27),GOLD)
    revolved(p,(-.95,.06,-.12),0,[(-.48,.153),(-.39,.205),(.22,.205)],SILVER,segments=24)
    for j in range(11):
        a=j*2*pi/11
        p.line([(-1.37,.06+.208*cos(a),-.12+.208*sin(a)),(-.81,.06+.208*cos(a),-.12+.208*sin(a))],WHITE,2)
    arm=[(.57,-.12,.58),(1.05,-.22,.65),(1.49,.056,.76),(1.85,-.15,.87)]
    p.line(arm,(124,128,130),8)
    p.line([(x,y+.02,z+.013) for x,y,z in arm],WHITE,4)
    for x,y,z in arm[1:3]:
        p.dot((x,y,z+.05),.082,DARK)
        p.dot((x,y,z+.079),.041,SILVER)
    p.box((1.90,-.19,.89),(.28,.21,.29),(108,118,124))
    p.box((1.94,-.15,1.03),(.17,.13,.069),WHITE)


BUILDERS={10:paranal,16:juno,17:galileo,18:mro,19:curiosity}
CAMS={
    10:((2.37,2.55,6.25),(0,-.72,0),37,'amber'),
    16:((.9,4.85,5.9),(0,-.25,.28),43,'space'),
    17:((2.5,2.2,6.5),(.28,.12,0),34,'space'),
    18:((1.7,2.7,6.4),(0,.33,0),38,'space'),
    19:((3.63,2.10,6.18),(.12,-.15,0),37,'mars'),
}


def expedition_stage(n,size,time):
    eye,target,fov,backdrop=CAMS[n]
    x,y,z=eye
    a=.54*(time-.40)
    stage=Stage(size,eye=(x*cos(a)+z*sin(a), y,z*cos(a)-x*sin(a)),target=target,
                fov=fov,seed=260+n,backdrop=backdrop,time=time)
    p=Prop(stage)
    if n==10:
        # Dusk silhouette invented, not a reprojection of Paranal topography.
        for row, col in enumerate(((68,52,61),(79,58,61),(103,75,69))):
            line=[(x,.07*sin(x*2+row)+.25*sin(x*1.19-row)+.17*row-1.12,-6+row*.54)
                  for x in np.linspace(-12,12,57)]
            p.poly([(-12,-3,-6+row*.54),*line,(12,-3,-6+row*.54)],col)
    if n==19:
        p.poly([(-24,-.809,-27),(-24,-.809,21),(24,-.809,21),(24,-.809,-27)],(129,82,61))
        p.poly([(-1.43,-.802,-.85),(1.05,-.802,-.90),(2.04,-.802,.70),(-1.35,-.802,1.13)],(91,60,52))
        for j in range(137):
            x,z=stage.rng.uniform((-7,-10),(7,4))
            if abs(x-.3)<1.75 and abs(z)<1.34:
                continue
            l=stage.rng.uniform(.035,.14)
            p.poly([(x-l,-.80,z),(x+.13*l,-.77,z-l*.67),(x+l,-.80,z),(x-.18*l,-.803,z+l*.44)],
                   tone((173,113,84),.77+j%6*.04))
    BUILDERS[n](p)
    stage.finish()
    return stage
