"""Original procedural mission silhouettes. Illustrative, not to scale."""
from math import cos, sin, pi

import numpy as np

from engine.canvas import Prop, Stage, tone

GEAR_IDS = frozenset(('EQ001', 'EQ002', 'EQ004', 'EQ005', 'EQ006'))
SILVER = (170, 195, 210)
WHITE = (226, 234, 232)
DARK = (44, 57, 72)
BLUE = (53, 96, 158)
GOLD = (213, 152, 67)
LIGHT = np.array([-.52, .62, .59])
N = 40


def ring(center, radius, axis=2, segments=N, phase=0):
    a, b = (axis+1)%3, (axis+2)%3
    for j in range(segments):
        v = list(center)
        t = 2*pi*j/segments+phase
        v[a] += radius*cos(t)
        v[b] += radius*sin(t)
        yield tuple(v)


def revolved(p, center, axis, sections, color, *, caps=True, segments=N):
    """Shaded lathed surface; profiles are (axial offset, radius)."""
    rings = []
    for offset,radius in sections:
        c = list(center)
        c[axis] += offset
        rings.append(list(ring(c, radius, axis, segments)))
    for u,v in zip(rings,rings[1:]):
        for j in range(segments):
            k = (j+1)%segments
            verts = [u[j],u[k],v[k],v[j]]
            ax = np.subtract(u[k],u[j])
            dx = np.subtract(v[j],u[j])
            normal = np.cross(ax, dx)
            length = np.linalg.norm(normal)
            lit = max(0, float(normal@LIGHT)/length) if length > 1e-9 else 0
            p.poly(verts,tone(color,.49+.53*lit))
    if caps:
        p.poly(rings[0],tone(color,.53))
        p.poly(rings[-1],tone(color,.84))


def hoop(p, center, radius, axis=2, color=WHITE, width=1):
    pts = list(ring(center,radius,axis))
    p.line([*pts,pts[0]],color,width)


def cell_panel(p, x0, x1, z0, z1, y, *, tilt=0, cols=10, rows=4):
    def pt(x,z,lift=0):
        return (x,y+tilt*(z-z0)+lift,z)
    # Keep the panel frame local to a cell: a single backing quad can occlude
    # half the cells in a depth-sorted painter when the panel is oblique.
    frame=[pt(x0,z0),pt(x1,z0),pt(x1,z1),pt(x0,z1)]
    p.line([*frame,frame[0]],WHITE,2)
    for j in range(cols):
        for k in range(rows):
            x = x0+(x1-x0)*j/cols; xx = (x1-x0)/cols
            z = z0+(z1-z0)*k/rows; zz = (z1-z0)/rows
            tl,tr,br,bl = pt(x+xx*.06,z+zz*.06,.012),pt(x+xx*.94,z+zz*.06,.012),pt(x+xx*.94,z+zz*.94,.012),pt(x+xx*.06,z+zz*.94,.012)
            p.poly([tl,tr,br,bl],tone(BLUE,.75+.13*((j+2*k)%4)),(108,139,176))
            p.line([tl,tr],(103,140,186))


def dish(p, c, radius):
    x,y,z=c
    profiles=[(-.20,.047),(-.17,.40),(-.09,.74),(0,1)]
    rings=[list(ring((x,y,z+radius*offset),radius*r,segments=40)) for offset,r in profiles]
    p.poly(rings[0],(132,154,176))
    for i,(a,b) in enumerate(zip(rings,rings[1:])):
        for j in range(40):
            k=(j+1)%40
            light=.82+.17*cos(j*pi/20-.55+i*.12)
            p.poly([a[j],a[k],b[k],b[j]],tone((220,231,239),light))
    p.line([*rings[2],rings[2][0]],(168,184,198))
    hoop(p,c,radius,color=WHITE,width=2)
    for j in range(3):
        a=(j+.12)*2*pi/3
        q=(x+.87*radius*cos(a),y+.87*radius*sin(a),z)
        p.line([q,(x,y,z+.22*radius)],(113,138,155),2)
    p.dot((x,y,z+.24*radius),.058*radius,GOLD)


def foil_bus(p, center, size):
    p.box(center,size,GOLD)
    x,y,z=center; a,b,c=np.array(size)/2
    for j in range(8):
        u=-a+a/4*j
        p.line([(x+u,y+b+.009,z-c),(x+u+a*.05,y+b+.009,z+c)],tone(GOLD,.71+j%3*.17))
        (d,e)=(b*j/4-b,b*(j+1)/4-b)
        p.line([(x-a,y+d,z+c+.009),(x,y+d+b*.13,z+c+.009),(x+a,y+e-b*.08,z+c+.009)], tone(GOLD,.79+j%3*.16))
    for s in (-1,1):
        p.box((x+s*a*.82,y+.02,z+c+.023),(a*.18,b*1.63,.043),DARK)


def hubble(p):
    # Silver cylinder, open aperture and two rigid solar wings.
    revolved(p,(0,0,0),2,[(-1.72,.48),(-1.62,.65),(-.82,.65),(-.67,.57),(.63,.57),(1.02,.48),(1.53,.48)],SILVER,caps=False)
    p.poly(list(ring((0,0,-1.72),.48)),(112,130,147))
    p.poly(list(ring((0,0,1.39),.477)),(16,26,45))
    revolved(p,(0,0,0),2,[(1.53,.483),(1.56,.505),(1.63,.505),(1.65,.48)],WHITE,caps=False)
    for z,r in [(-1.61,.65),(-1.36,.659),(-.83,.659),(-.66,.577),(.63,.58),(1.03,.492),(1.55,.507),(1.65,.484)]:
        hoop(p,(0,0,z),r,color=(169,196,215),width=2)
    for j in range(17):
        a=j*2*pi/17
        p.line([(.572*cos(a),.572*sin(a),-.64),(.572*cos(a),.572*sin(a),.64)],tone(SILVER,.73+.22*max(0,sin(a))),1)
    # The open door is an angled hinged lid, not an internal second mirror.
    lid=[(-.40+.48*cos(2*pi*j/40),.70+.30*sin(2*pi*j/40),1.59+.40*sin(2*pi*j/40)) for j in range(40)]
    p.poly(lid,(120,149,173),WHITE)
    p.line([(-.30,.38,1.59),(-.45,.50,1.38)],WHITE,3)
    for s in (-1,1):
        p.line([(s*.58,.0,-.26),(s*2.42,.0,-.26)],WHITE,4)
        cell_panel(p,s*.93,s*2.53,-.85,.46,.02,tilt=-.32)
    dish(p,(.67,.46,-.71),.22)
    dish(p,(-.58,-.33,.35),.17)


def webb(p):
    # Five separate kite-like foil layers with raised outer seams.
    for j in range(5):
        r=1-.037*j; y=-.82+j*.084; z=-.17
        frame=[(0,y+.04,z-1.16*r),(-2.35*r,y+.085,z-.46*r),(-1.82*r,y-.07,z+.81*r),
               (0,y-.016,z+1.23*r),(1.82*r,y-.07,z+.81*r),(2.35*r,y+.085,z-.46*r)]
        center=(0,y-.09,z-.10)
        colors=[(155,140,171),(180,170,200),(204,179,201),(168,149,177),(116,113,144),(155,139,173)]
        for k in range(6):
            p.poly([center,frame[k],frame[(k+1)%6]],tone(colors[k],.77+j*.065))
        p.line([*frame,frame[0]],(220,206,225),2)
    foil_bus(p,(0,-1.06,-.23),(.56,.32,.66))
    p.box((0,-.43,-.24),(.58,.48,.28),DARK)
    p.box((0,.47,-.36),(.50,1.20,.26),DARK)
    for q in range(-2,3):
        for r in range(-2,3):
            if not 0<max(abs(q),abs(r),abs(q+r))<=2:
                continue
            x,y=.39*(q+r*.5),.44+r*.338
            z=-.02+.038*(q*q+r*r+q*r)
            polygon=[(x+.215*cos(pi/6+pi*j/3),y+.215*sin(pi/6+pi*j/3),z) for j in range(6)]
            p.poly(polygon,tone((242,181,74),.78+(q+2*r)%6*.041),(117,81,40))
            p.line(polygon[:3],(251,214,139))
    for a in [(-.68,-.19,.05),(.68,-.19,.05),(0,1.17,.15)]:
        p.line([a,(.02,.43,1.47)],(141,154,163),2)
    revolved(p,(.02,.43,1.49),2,[(-.025,.13),(.04,.11)],SILVER,segments=24)


def cassini(p):
    # Pre-separation payload configuration: Huygens on side of orbiter.
    revolved(p,(0,0,-.2),2,[(-1.36,.27),(-1.26,.39),(-.91,.50),(.12,.51),(.64,.48)],(145,116,75))
    for j in range(16):
        a=j*pi/8
        p.line([(.506*cos(a),.506*sin(a),-1.10),(.516*cos(a),.516*sin(a),.37)],tone(GOLD,.47+.4*(j%3)/2),1)
    for z in [-.37,-.10,.25]:
        hoop(p,(0,0,z),.516,color=(213,157,90),width=2)
    dish(p,(0,0,.79),1.02)
    revolved(p,(.66,-.26,-.25),0,[(-.22,.41),(-.09,.48),(.02,.48),(.21,.31),(.27,.20)],GOLD,segments=30)
    hoop(p,(.667,-.26,-.25),.49,axis=0,color=(245,208,149),width=2)
    foil_bus(p,(-.30,.44,-.72),(.41,.26,.36))
    anchor=np.array((-.32,.18,-.52)); end=np.array((-2.45,1.13,-.72))
    boom=[tuple(anchor+(end-anchor)*j/14) for j in range(15)]
    side=[(x,y+.066,z+.056) for x,y,z in boom]
    p.line(boom,(199,206,208),2); p.line(side,(150,164,169))
    for j in range(14):
        p.line([boom[j],side[j],boom[j+1]],(187,200,209))
    p.box(tuple(end),(.13,.12,.15),DARK)
    for j in range(3):
        a=j*2*pi/3+.43
        p.line([(.43*cos(a),.43*sin(a),-.83),(1.66*cos(a),1.66*sin(a),-1.72)],(125,144,157))


def perseverance(p):
    # Six treaded wheels, articulated outline, forward rock-analysis turret, mast.
    p.box((-.18,-.15,0),(2.02,.47,1.17),WHITE)
    p.box((-.17,.09,0),(1.97,.105,1.22),(171,149,119))
    for s in (-1,1):
        for i,x in enumerate((-1.18,-.16,.95)):
            c=(x,-.53,s*.84)
            revolved(p,c,2,[(-.145,.26),(-.12,.31),(.12,.31),(.145,.262)],(86,87,83),segments=32)
            for j in range(24):
                a=j*2*pi/24
                p.line([(x+.315*cos(a),-.53+.315*sin(a),s*.84+v) for v in (-.115,.115)],(135,137,128),2)
            zz=s*1.002
            hoop(p,(x,-.53,zz),.228,color=(151,148,135),width=2)
            p.dot((x,-.53,zz+s*.015),.108,(181,168,149))
            p.box((x,-.50,s*.798),(.20,.17,.24),SILVER)
            hinge=(.36 if i==2 else -.58,-.19,s*.727)
            p.line([(x,-.47,s*.695),hinge,(.28,-.06,s*.61)],(148,161,160),4)
    p.box((.52,.55,.13),(.14,.98,.15),WHITE)
    p.box((.56,1.055,.13),(.48,.27,.31),WHITE)
    for x,r in [(.408,.062),(.567,.071),(.70,.048)]:
        p.dot((x,1.05,.30),r,DARK)
        p.dot((x-.008,1.064,.307),r*.31,(75,115,140))
    p.box((.90,.05,.42),(.22,.19,.34),SILVER)
    arm=[(.70,-.10,.54),(1.24,-.10,.66),(1.64,.19,.83),(1.99,-.11,.94)]
    p.line(arm,(155,166,171),8)
    p.line([(x,y+.02,z+.009) for x,y,z in arm],WHITE,3)
    for x,y,z in arm[1:-1]:
        p.dot((x,y,z+.04),.086,DARK)
        p.dot((x,y,z+.075),.041,WHITE)
    p.box((2.02,-.12,.93),(.24,.24,.28),DARK)
    p.box((2.10,-.12,1.09),(.17,.12,.05),WHITE)
    revolved(p,(-.85,.18,-.08),0,[(-.52,.16),(-.44,.20),(.08,.20)],SILVER)
    for k in range(11):
        a=k*2*pi/11
        p.line([(-1.31,.18+.21*cos(a),-.08+.21*sin(a)),(-.86,.18+.21*cos(a),-.08+.21*sin(a))],(208,216,216),2)
    for x in [-.50,-.13,.17]:
        p.box((x,.15,-.32),(.25,.11,.25),DARK)
    p.box((.16,.18,.28),(.44,.12,.04),GOLD)


def osiris(p):
    # Sampling-era configuration, before the capsule separated at Earth.
    foil_bus(p,(0,0,0),(1.32,.93,1.23))
    p.box((0,.51,0),(1.06,.11,1.00),DARK)
    for s in (-1,1):
        p.line([(s*.66,.11,0),(s*2.17,.13,0)],SILVER,4)
        cell_panel(p,s*.81,s*2.26,-.59,.52,.15,tilt=-.25,cols=9)
    dish(p,(-.31,.52,-.12),.29)
    # Return capsule's shallow conic heat-shield silhouette.
    revolved(p,(.35,.01,.64),2,[(-.045,.29),(.018,.31),(.111,.27),(.19,.15),(.20,.10)],(158,135,100),segments=32)
    hoop(p,(.35,.01,.655),.311,color=(215,180,124),width=2)
    arm=[(-.43,-.43,.38),(-.37,-.88,.59),(.19,-1.16,1.12),(.73,-1.31,1.58)]
    p.line(arm,(137,156,170),6); p.line([(x,y+.018,z+.03) for x,y,z in arm],WHITE,2)
    for x,y,z in [*arm[:3],arm[-1]]:
        p.dot((x,y,z+.045),.066,GOLD)
    revolved(p,arm[-1],1,[(-.084,.22),(-.059,.24),(.043,.24),(.072,.21)],SILVER,segments=32)
    hoop(p,(.73,-1.37,1.58),.242,axis=1,color=WHITE,width=2)
    p.box((-.35,.57,.31),(.24,.16,.28),(135,144,151))


BUILDERS={1:hubble,2:webb,4:cassini,5:perseverance,6:osiris}
CAMERA={
    1: ((-3.4,3.0,6.1),(0,.00,0),36,'space'),
    2: ((2.55,2.1,6.7),(0,-.05,0),37,'space'),
    4: ((4.6,2.5,5.65),(-.26,0,-.23),36,'space'),
    5: ((4.1,2.4,5.8),(.20,-.20,0),38,'mars'),
    6: ((1.35,2.45,7.0),(0,-.56,.23),42,'space'),
}


def gear_stage(n, size, time):
    """Shared camera rig for named asset renders; returns Stage for standard label."""
    eye,target,fov,backdrop=CAMERA[n]
    # Small continuous orbit, stable seed and illumination vector.
    angle=(time-.4)*.40
    x,y,z=eye
    eye=(x*cos(angle)+z*sin(angle),y,z*cos(angle)-x*sin(angle))
    stage=Stage(size,eye=eye,target=target,fov=fov,seed=700+n,backdrop=backdrop,time=time)
    if n==5:
        p=Prop(stage)
        # Colors and coarse terrain only; not a reconstruction of Jezero topography.
        p.poly([(-21,-.87,-19),(-21,-.87,14),(21,-.87,14),(21,-.87,-19)],(120,73,56))
        p.poly([(-1.85,-.864,-1.1),(1.25,-.864,-1.17),(2.25,-.864,.61),(.14,-.864,1.23),(-1.8,-.864,1.02)],(77,47,43))
        for j in range(92):
            x,z=stage.rng.uniform((-6,-7),(6,4))
            if -1.93<x<2.4 and abs(z)<1.35:
                continue
            u=stage.rng.uniform(.028,.13)
            p.poly([(x-u,-.86,z),(x,-.86,z-u*.72),(x+u,-.86,z)],(151+(j%5)*6,96+(j%5)*6,70+(j%5)*4))
    BUILDERS[n](Prop(stage))
    stage.finish()
    return stage
