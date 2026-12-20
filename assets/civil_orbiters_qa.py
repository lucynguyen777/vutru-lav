"""Five civilian research spacecraft; original procedural geometry, not engineering CAD."""
from math import cos, sin, pi

import numpy as np

from engine.canvas import Stage, Prop, tone
from assets.space_gear_qa import revolved, hoop, dish, foil_bus, cell_panel, WHITE, SILVER, DARK, GOLD, BLUE

LABELS={
    'EQ007':'Minh họa Voyager 1 · Chảo liên lạc, đĩa vàng và cần từ kế',
    'EQ008':'Minh họa New Horizons · Không có cánh pin Mặt Trời',
    'EQ020':'Minh họa MAVEN · Hai tấm pin gập góc và từ kế đầu cánh',
    'EQ021':'Minh họa Kepler · Kính đo độ sáng có tấm chắn nắng',
    'EQ022':'Minh họa TESS · Bốn camera trên cùng cụm quan sát',
}


def truss(p,a,b,color=SILVER):
    a,b=np.asarray(a),np.asarray(b)
    x=np.linspace(a,b,17)
    ridge=x+np.array([0.,.076,.042])
    p.line(x,color,2)
    p.line(ridge,color)
    for j in range(len(x)-1):
        p.line([x[j],ridge[j],x[j+1]],tone(color,.89))
    p.box(tuple(x[-1]),(.14,.16,.14),DARK)


def side_foil(p,pts,z0,z1,color=GOLD):
    p.poly([(x,y,z0) for x,y in pts],tone(color,.80))
    p.poly([(x,y,z1) for x,y in pts],color)
    for j,((x,y),(a,b)) in enumerate(zip(pts,pts[1:]+pts[:1])):
        p.poly([(x,y,z0),(a,b,z0),(a,b,z1),(x,y,z1)],tone(color,.64+.115*(j%4)))
        p.line([(x,y,z0),(a,b,z0)],tone(color,1.14),1)
        p.line([(x,y,z1),(a,b,z1)],tone(color,.88),1)
        for k in range(5):
            i=k/5
            p.line([(x+(a-x)*i,y+(b-y)*i,z0),(x+(a-x)*i,y+(b-y)*i,z1)],
                   tone(color,.77+.094*(k%3)))


def remote_instrument(p,point,axis=2,length=.53):
    # Ribbed power/instrument silhouette only; no details of internal contents.
    revolved(p,point,axis,[(-length*.5,.072),(-length*.38,.105),(length*.39,.105),(length*.5,.065)],
             DARK,segments=19)
    for j in range(9):
        v=list(point); v[axis]+=(j-4)*length*.085
        hoop(p,tuple(v),.121,axis,color=(143,155,159))


def voyager(p):
    # Large dish over a many-sided deck; one long truss and a separate ribbed subsystem.
    points=[(.61*cos(j*pi/5),.61*sin(j*pi/5)) for j in range(10)]
    side_foil(p,points,-.575,.30,(173,139,88))
    revolved(p,(0,.066,-.00),2,[(.24,.39),(.41,.29),(.59,.45)],SILVER,segments=18)
    dish(p,(0,.135,.81),1.021)
    truss(p,(-.41,.11,-.309),(-2.56,1.05,-.38))
    truss(p,(.48,.17,-.479),(1.58,.46,-.653))
    p.box((1.62,.45,-.58),(.31,.21,.31),(142,167,184))
    p.box((1.70,.51,-.42),(.26,.12,.11),DARK)
    p.dot((1.73,.507,-.349),.033,(74,144,183))
    p.line([(.42,-.17,-.54),(1.20,-.63,-.65)],SILVER,3)
    for j in range(3):
        remote_instrument(p,(.73+j*.28,-.62-j*.035,-.61),0,length=.24)
    # Plain disc to identify the Golden Record, without reproducing its artwork.
    p.dot((.58,-.156,-.386),.231,(186,123,47))
    p.dot((.611,-.157,-.374),.177,(235,180,76))
    p.dot((.657,-.155,-.361),.052,(186,127,60))
    for a in (-1,1):
        p.line([(.43*a,-.36,-.55),(.51*a,-.83,-.67),(.28*a,-.79,-.89)],(151,163,171),2)


def new_horizons(p):
    side_foil(p,[(-1.12,-.36),(-.68,-.56),(.77,-.44),(1.00,-.22),(.26,.70),(.02,.79)],-.527,.217,(205,142,58))
    for y,z in ((.43,.22),(-.30,.22)):
        p.box((-.31,y,z),(.24,.13,.063),(104,110,110))
    revolved(p,(.17,.007,.06),2,[(.19,.32),(.32,.32),(.34,.39)],DARK,segments=23)
    dish(p,(.17,.06,.73),.779)
    p.box((-.50,-.31,.31),(.282,.24,.19),SILVER)
    revolved(p,(-.523,-.30,.235),2,[(.08,.102),(.23,.102),(.255,.081)],DARK,segments=18)
    p.dot((-.523,-.30,.493),.062,(79,121,138))
    p.line([(.71,-.17,-.24),(1.15,-.29,-.25)],SILVER,4)
    remote_instrument(p,(1.55,-.35,-.235),0,length=.91)
    for q in range(6):
        x=-.80+q*.225
        p.line([(x,-.355,.227),(x+.07,-.235,.228)],(228,164,75),2)


def wing_segment(p,side,xa,xb,z0,z1,y,slope):
    def pos(x,z,lift=0):
        return (x*side,y+(x-xa)*slope+lift,z)
    cells=8
    for j in range(cells):
        x=xa+(xb-xa)*j/cells; dx=(xb-xa)/cells
        for k in range(4):
            z=z0+(z1-z0)*k/4; dz=(z1-z0)/4
            p.poly([pos(x+.045*dx,z+.078*dz),pos(x+.959*dx,z+.078*dz),
                    pos(x+.959*dx,z+.92*dz),pos(x+.045*dx,z+.92*dz)],
                   tone(BLUE,.89+.12*((j+k)%3)),(116,150,185))
    border=[pos(xa,z0,.005),pos(xb,z0,.005),pos(xb,z1,.005),pos(xa,z1,.005)]
    p.line([*border,border[0]],SILVER,2)
    return pos(xb,(z0+z1)*.50)


def maven(p):
    foil_bus(p,(0,0,0),(1.06,.70,1.14))
    p.box((0,.36,-.12),(.66,.14,.71),(155,169,175))
    for s in (-1,1):
        p.line([(s*.52,.07,-.05),(s*.86,.15,-.05)],SILVER,4)
        wing_segment(p,s,.72,1.41,-.52,.59,.105,.03)
        x,y,z=wing_segment(p,s,1.445,2.40,-.46,.51,.11,.46)
        p.line([(x,y,z),(x+s*.235,y+.096,z)],WHITE,2)
        p.box((x+s*.234,y+.097,z),(.15,.112,.135),(132,165,162))
        p.dot((x+s*.30,y+.11,z+.052),.025,(232,206,132))
    dish(p,(.16,.151,.792),.438)
    p.line([(-.38,.44,.26),(-.49,.78,.54),(-.49,1.22,.60)],SILVER,3)
    p.box((-.49,1.185,.59),(.24,.15,.19),(93,125,140))
    for x in (-.27,.27):
        p.box((x,-.35,.537),(.19,.16,.15),(129,149,165))


def kepler(p):
    # Long black photometer, gold equipment section and fixed side deck.
    revolved(p,(0,0,0),2,[(-1.16,.42),(-1.02,.54),(-.34,.54),(-.19,.43)],(172,146,100),segments=28)
    revolved(p,(0,0,0),2,[(-.22,.43),(.47,.43),(.83,.44),(1.24,.477)],(78,95,111),caps=False)
    revolved(p,(0,0,0),2,[(.84,.464),(1.19,.50),(1.30,.507),(1.34,.465)],(141,163,174),caps=False)
    # Extra raised baffle sector on the Sun-facing side.
    brow=np.linspace(-.17,2.49,23)
    for a,b in zip(brow,brow[1:]):
        radius=.551
        p.poly([(radius*cos(a),radius*sin(a),1.25),(radius*cos(b),radius*sin(b),1.25),
                (radius*cos(b),radius*sin(b),1.52+.048*sin(b)),(radius*cos(a),radius*sin(a),1.52+.048*sin(a))],
               tone((108,130,142),.78+.28*max(0,sin(a))))
    p.line([(radius*cos(a),radius*sin(a),1.52+.048*sin(a)) for a in brow],(155,179,191),2)
    p.poly([(0+.433*cos(a),.433*sin(a),1.265) for a in np.linspace(0,2*pi,46,endpoint=False)],(17,32,48))
    hoop(p,(0,0,1.34),.467,color=(184,209,223),width=2)
    hoop(p,(0,0,1.292),.443,color=(71,96,118),width=2)
    for a in [-.35,.48,1.22,2.4,3.03]:
        x,y=.435*cos(a),.435*sin(a)
        p.line([(x,y,-.11),(x,y,.84)],(118,153,173),1)
    for j in range(4):
        z=-1.21+j*.52
        cell_panel(p,-1.18,-.64,z,z+.486,.39,tilt=-.09,cols=5,rows=3)
    p.line([(-.99,.37,-1.17),(-.99,.37,.87)],WHITE,2)
    for z in (-.93,.17,.81):
        p.line([(-.38,.17,z),(-.70,.36,z)],SILVER,3)
    p.box((.509,.12,-.74),(.30,.32,.47),SILVER)
    dish(p,(.65,-.44,-.54),.299)
    p.box((-.31,.45,-.31),(.36,.087,.45),(163,174,178))


def tess(p):
    # Four hoods stacked on a common instrument plate, with simple openings.
    foil_bus(p,(0,-.21,-.14),(1.16,.91,1.02))
    p.box((0,.31,.00),(.75,1.47,.81),DARK)
    p.box((0,.31,.418),(.64,1.38,.097),(118,142,149))
    for j in range(4):
        y=-.17+j*.314
        front=.602+.075*abs(j-1.5)
        p.box((0,y,.465),(.45,.297,.214),(52,77,92))
        revolved(p,(0,y,0),2,[(.556,.117),(front,.140),(front+.075,.142),(front+.095,.136)],SILVER,
                 caps=False,segments=26)
        p.poly([(0+.125*cos(a),y+.125*sin(a),front+.061) for a in np.linspace(0,2*pi,32,endpoint=False)],
               (25,42,66))
        hoop(p,(0,y,front+.095),.135,color=WHITE)
        p.dot((-.026,y+.031,front+.069),.062,(47,92,120))
        p.dot((-.035,y+.041,front+.079),.026,(89,145,169))
    for s in (-1,1):
        p.line([(s*.57,-.108,-.054),(s*2.24,-.108,-.054)],SILVER,4)
        cell_panel(p,s*.70,s*1.41,-.495,.54,-.077,tilt=-.30,cols=5)
        cell_panel(p,s*1.454,s*2.25,-.495,.54,-.077,tilt=-.30,cols=6)
    for x in (-.372,.372):
        p.box((x,.09,.502),(.062,1.35,.093),SILVER)


BUILDS={7:voyager,8:new_horizons,20:maven,21:kepler,22:tess}
CAMS={
    7:((3.78,2.08,5.15),(-.27,.15,0),37),
    8:((3.81,2.20,4.93),(.25,-.04,0),33),
    20:((2.09,3.18,5.74),(0,.21,0),37),
    21:((-3.03,2.45,5.75),(-.18,.02,0),35),
    22:((1.43,2.60,5.74),(0,.17,0),37),
}


def orbiters_stage(n,size,time):
    eye,target,fov=CAMS[n]
    angle=(time-.40)*.44
    x,y,z=eye
    eye=(x*cos(angle)+z*sin(angle),y,z*cos(angle)-x*sin(angle))
    stage=Stage(size,eye=eye,target=target,fov=fov,seed=1100+n,backdrop='space',time=time)
    BUILDS[n](Prop(stage))
    stage.finish()
    return stage
