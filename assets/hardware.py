"""Spacecraft silhouettes, instrument benches and geological specimens."""
from dataclasses import dataclass
from math import sin, cos
import numpy as np

from assets.space import rubble, rgb
from engine.canvas import GOLD, ICE, MINT, PINK, SLATE, WHITE, TAU, ellipse_path, tone


@dataclass(frozen=True)
class Craft:
    bus: str
    array: str
    payload: str
    color: tuple = WHITE


CRAFT = {
    1: Craft('tube','pair','open',WHITE), 2: Craft('hex','shield','mirror',GOLD),
    3: Craft('box','pairlong','dish',WHITE), 4: Craft('stack','boom','dish',GOLD),
    5: Craft('rover','mast','arm',WHITE), 6: Craft('box','pair','sampler',GOLD),
    7: Craft('stack','boom','dish',WHITE), 8: Craft('wedge','none','dish',GOLD),
    16: Craft('hex','triple','dish',GOLD), 17: Craft('stack','boom','umbrella',WHITE),
    18: Craft('box','pair','dish',GOLD), 19: Craft('rover','mast','drill',GOLD),
    20: Craft('box','gull','dish',GOLD), 21: Craft('tube','fin','open',SLATE),
    22: Craft('box','pair','four',WHITE), 23: Craft('tube','pair','foil',GOLD),
    24: Craft('tube','pair','triple',WHITE), 25: Craft('hex','shield','gaia',WHITE),
}


def tube(p, x, y, z1, z2, r, color, end=None):
    theta=np.linspace(0,TAU,25)
    a=[(x+r*cos(t),y+r*sin(t),z1) for t in theta]
    b=[(x+r*cos(t),y+r*sin(t),z2) for t in theta]
    for j in range(len(a)-1):
        p.poly([a[j],b[j],b[j+1],a[j+1]],tone(color,.70+.32*max(0,sin(theta[j]+.4))))
    p.poly(b,end or tone(color,.65))
    p.line(b,tone(color,1.08),2)


def dish(p, x, y, z, r, color=WHITE):
    for a,b in zip(np.linspace(0,TAU,29),np.linspace(TAU/28,TAU+TAU/28,29)):
        p.poly([(x,y,z-.30*r),(x+r*cos(a),y+r*sin(a),z),(x+r*cos(b),y+r*sin(b),z)],tone(color,.7+.28*cos(a)**2))
    rim=[(x+r*cos(t),y+r*sin(t),z) for t in np.linspace(0,TAU,50)]
    p.line(rim,color,2)
    for j in range(3):
        a=j*TAU/3
        p.line([(x+r*.88*cos(a),y+r*.88*sin(a),z),(x,y,z+.31*r)],SLATE,2)
    p.dot((x,y,z+.31*r),.08*r,GOLD)


def panel(p, start, end, z, span=.58, slant=.0):
    count=7
    for j in range(count):
        a=start+(end-start)*j/count
        b=start+(end-start)*(j+.91)/count
        y=slant*abs(a)
        for cell in (-1,1):
            p.poly([(a,y+.025*cell,z),(b,y+.025*cell,z),(b,y+.24*cell,z-span/2),
                    (a,y+.24*cell,z-span/2)],(36+(j%2)*7,76,131),ICE)


def europa_clipper(p):
    # Visual identifiers from JPL: two five-panel arrays, boom and high-gain dish.
    p.box((0,0,.03),(.88,.56,.78),(170,144,92))
    p.box((-.08,.23,-.22),(.54,.20,.35),SLATE)
    dish(p,0,.23,.51,.47,WHITE)
    for side in (-1,1):
        p.line([(side*.43,-.06,-.10),(side*.62,-.06,-.10)],WHITE,2)
        for j in range(5):
            a,b=side*(.63+j*.445),side*(1.03+j*.445)
            p.poly([(a,-.06,-.65),(b,-.06,-.65),(b,-.06,.43),(a,-.06,.43)],
                   (24+4*(j%2),66+5*(j%2),110+4*(j%2)),(99,158,191))
            for k in range(1,4):
                xx=a+(b-a)*k/4
                p.line([(xx,-.054,-.64),(xx,-.054,.42)],(66,117,159),1)
            for z in (-.35,-.07,.21):
                p.line([(a,-.054,z),(b,-.054,z)],(60,105,151),1)
        for x in (.99,1.56,2.12):
            p.line([(side*x,-.06,-.28),(side*x,-.06,-.96)],(190,210,224),1)
    p.line([(0,.04,-.34),(.08,.24,-1.72)],WHITE,2)
    for k in range(3):
        p.dot((.05+.016*k,.14+.043*k,-.87-.36*k),.034,GOLD)


def hardware(p,n):
    if n==3:
        europa_clipper(p)
        return
    if n not in CRAFT:
        instrument(p,n)
        return
    c=CRAFT[n]
    if c.bus=='tube':
        tube(p,0,0,-.97,.72,.45,c.color,(17,33,49))
        for z in (-.68,.30,.71):
            tube(p,0,0,z-.035,z,.47,WHITE)
    elif c.bus=='rover':
        p.box((0,-.08,0),(1.43,.39,1.0),c.color)
        for side in (-1,1):
            for x in (-.65,0,.65):
                tube(p,x,-.39,side*.70-.14,side*.70+.14,.24,(97,105,114),(48,53,64))
                p.line([(x,-.36,side*.59),(0,-.06,side*.51)],SLATE,4)
        p.box((.44,.36,.1),(.13,.76,.13),WHITE)
        p.box((.44,.81,.1),(.44,.21,.19),WHITE)
        p.dot((.50,.83,.23),.08,ICE)
    elif c.bus in ('hex','stack'):
        tube(p,0,0,-.63,.35,.52,c.color)
        tube(p,0,0,-.92,-.46,.29,SLATE)
        p.box((0,.47,-.2),(.44,.26,.57),SLATE)
    else:
        p.box((0,0,.05),(1.06,.63,1.11),c.color)
        p.box((-.16,.41,-.1),(.62,.23,.43),SLATE)
        if c.bus=='wedge':
            p.poly([(-.52,.31,-.5),(.53,.31,-.5),(.36,.52,.4),(-.38,.52,.4)],GOLD)
    if c.array in ('pair','pairlong','gull','fin','triple'):
        ends={'pair':1.62,'pairlong':2.07,'gull':1.88,'fin':1.32,'triple':1.81}
        for s in (-1,1):
            p.line([(s*.4,0,0),(s*ends[c.array],0,0)],WHITE,3)
            panel(p,s*.55,s*ends[c.array],0,slant=.28 if c.array=='gull' else 0)
        if c.array=='triple':
            for j in range(6):
                p.box((0,.08,-.55-.20*j),(.56,.046,.18),(42,78,136))
    elif c.array=='shield':
        for j in range(5):
            y=-.49-j*.045
            w=1.55-j*.035
            p.poly([(-w,y,-.4),(0,y,-1.21),(w,y,-.40),(.78*w,y,1.0),(-.78*w,y,1.0)],tone(WHITE,.86-j*.07))
    elif c.array=='boom':
        for s in (-1,1):
            p.line([(0,0,-.22),(s*1.53,s*.35,-.61)],WHITE,2)
            p.box((s*1.53,s*.35,-.61),(.27,.14,.18),SLATE)
    if c.payload in ('dish','umbrella'):
        dish(p,0,.16,.76,.83 if n in (4,7,8) else .52,c.color)
    elif c.payload=='mirror':
        for q in range(-2,3):
            for r in range(-2,3):
                if not 0<max(abs(q),abs(r),abs(q+r))<=2:
                    continue
                x,y=q*.39+r*.195,r*.336+.34
                p.poly([(x+.217*cos(a),y+.217*sin(a),.58)
                        for a in np.linspace(0,TAU,7)],tone(GOLD,.84+.09*((q+r)%3)),(142,95,53))
        p.line([(-.81,-.29,.57),(0,.34,1.37),(.81,-.29,.57)],SLATE,3)
    elif c.payload in ('four','triple'):
        xy=[(-.22,.22),(.22,.22),(-.22,-.22),(.22,-.22)] if c.payload=='four' else [(-.23,-.1),(.23,-.1),(0,.27)]
        for x,y in xy:
            tube(p,x,y,.55,1.02,.16,WHITE,(9,28,51))
    elif c.payload in ('arm','drill','sampler'):
        path=[(.4,0,.45),(.9,.18,.65),(1.26,-.20,.77),(1.52,-.16,.8)]
        p.line(path,GOLD,5)
        for q in path:
            p.dot(q,.08,WHITE)
        tube(p,1.55,-.16,.68,.90,.16 if c.payload=='sampler' else .066,SLATE)
    elif c.payload=='gaia':
        p.box((0,0,.63),(.62,.46,.26),WHITE)
        p.box((0,0,.79),(.31,.20,.08),(16,35,58))
    elif c.payload=='foil':
        for j in range(4):
            tube(p,0,0,-.38+j*.29,-.29+j*.29,.49,GOLD)


def radio_array_platform(p):
    # Three illustrative elements, not the geographical EHT station layout.
    p.box((0,-1.025,-.1),(4.0,.16,2.9),(23,38,58))
    for x,z in [(-1.55,1.18),(1.55,1.18),(-1.55,-1.36),(1.55,-1.36)]:
        p.box((x,-.87,z),(.22,.19,.22),SLATE)
        p.dot((x,-.752,z),.047,GOLD)
    for x,y,z,r in ((0,.24,.18,.97),(-1.32,-.06,-.68,.48),(1.32,-.06,-.68,.48)):
        p.box((x,-.87,z-.27),(.6*r,.19,1.08*r),SLATE)
        for side in (-1,1):
            p.line([(x+side*.33*r,-.83,z-.20),(x+side*.22*r,y-.19*r,z-.47*r)],
                   (83,111,140),4)
        tube(p,x,y-.13*r,z-.72*r,z-.42*r,.25*r,(145,168,184))
        dish(p,x,y,z,r,(197,221,235))
        p.dot((x,y,z+.35*r),.07*r,GOLD)
    for x in (-1.52,1.52):
        p.line([(x,-.94,-1.45),(x,-.94,1.33)],(77,113,153),1)


def instrument(p,n):
    if n==9:
        radio_array_platform(p)
    elif n==12:
        p.box((0,-.61,-.27),(.75,.88,.54),SLATE)
        dish(p,0,.22,.13,1.05)
    elif n==10:
        p.box((0,-.61,0),(2.17,.66,1.45),SLATE)
        p.sphere((0,.01,0),.95,((72,88,109),(192,217,224)),'rock',10,flatten=.65)
        p.box((0,.40,.66),(.34,.65,.25),(19,37,54))
        tube(p,0,.35,.39,.95,.17,WHITE,(25,54,73))
    elif n==11:
        p.box((-.55,-.34,-.52),(.48,.39,.48),SLATE)
        p.box((.58,-.34,-.52),(2.32,.21,.15),WHITE)
        p.box((-.55,-.34,.47),(.15,.21,2.21),WHITE)
        p.line([(-.55,-.21,1.56),(-.55,-.21,-.52),(1.72,-.21,-.52)],GOLD,3)
    elif n==15:
        tube(p,0,0,-.53,.18,.67,SLATE)
        p.sphere((0,0,.17),.66,((127,64,34),(233,156,82)),'rock',15,flatten=.79)
        p.line(ellipse_path(.62,-.49),GOLD,2)
    else:
        p.box((0,-.40,0),(2.41,.28,1.40),SLATE)
        p.box((-1,-.02,0),(.36,.51,.48),WHITE)
        p.box((.94,-.03,0),(.62,.50,.60),WHITE)
        if n==13:
            p.poly([(-.24,-.18,.25),(.28,-.18,.25),(0,.48,.25)],ICE)
            for j,color in enumerate([PINK,GOLD,MINT,ICE]):
                p.line([(0,.06,0),(.92,.19-j*.13,.18)],color,2)
        else:
            starpos=(-.4,.19,.05)
            p.dot(starpos,.29,GOLD)
            p.dot((-.2+p.time*.34,.21,.35),.084,SLATE)
            p.line([(-.15,.19,.05),(.65,.19,.05)],ICE)


GEO_PALETTE = [
    ('573a3c','c58360'),('3a3940','82786d'),('6a9abb','d6f4ff'),('30607b','cdeef4'),
    ('546f8a','e0f7fc'),('755037','c09b67'),('6f4e43','c18d6c'),('523c40','b08067'),
    ('4a593c','a6b681'),('624a4c','e3b57d'),('4f4b4a','bcaa96'),('57473b','dfcba3'),
    ('6a5141','dbc2a0'),('4d5971','d5e4ef'),('3f637b','d8ebef'),('343541','727282'),
    ('716566','caa396'),('424958','8d94a1'),('846547','dfb489'),('8b8479','d5cabc'),
    ('3c3839','898482'),('4c583a','b6cb5c'),('8d6c30','ebc45b'),('343945','777f91'),
    ('5f4046','bb7f79'),('645747','bba790'),('544a46','c7b4a1'),('534039','9f7b66'),
    ('6e4f4d','b78668'),('443b3d','9c7b63'),('64616d','afaeba'),('455569','c5d0da'),
    ('455e71','c7dbe1'),('4d788c','c5f4e5'),('497486','d9eef8'),
]


def layer(p,y,size,color,wave=.02):
    x,z=size
    path=[(a,y+wave*sin(a*7),z) for a in np.linspace(-x,x,24)]
    p.poly([(-x,y-.13,z),*path,(x,y-.13,z)],tone(color,.81))
    p.poly([*path,(x,y,-z),(-x,y,-z)],color)
    p.poly([(x,y-.13,z),(x,y,z),(x,y,-z),(x,y-.13,-z)],tone(color,.66))


def sample(p,n):
    colors=tuple(map(rgb,GEO_PALETTE[n-1]))
    lo,hi=colors
    if n in (3,4,5):
        if n==3:
            tube(p,0,0,-1.07,.91,.35,hi)
            for j in range(7):
                tube(p,0,0,-.86+j*.23,-.82+j*.23,.36,lo)
        else:
            for j,(radius,color) in enumerate(zip((1.29,1.15,.94,.64),(hi,ICE,lo,GOLD))):
                path=[(radius*cos(a),radius*sin(a),.13+j*.019) for a in np.linspace(0,np.pi,56)]
                p.poly([(-radius,0,.13+j*.19),*[(x,y,.13+j*.19) for x,y,_ in path],
                        (radius,0,.13+j*.19)],color)
            p.sphere((0,-.56,-.12),.96,colors,'ice',n,flatten=.56)
    elif n in (1,6,8,9,18,19,29):
        for j in range(8):
            color=tone(hi if j%3 else lo,.72+.12*(j%4))
            if n==8 and j==4:
                color=GOLD
            layer(p,-.66+j*.151,(1.38,.66),color,.035 if n!=9 else .11)
        if n==29:
            for a in np.linspace(-1.42,1.42,36):
                p.dot((a,.34-.52*np.exp(-4*a*a),.67),.052,lo)
    elif n==7:
        for j,r in enumerate(np.linspace(.26,1.46,14)):
            p.line(ellipse_path(r,y= -.45+.58*np.exp(-((r-1.0)*3.4)**2)),tone(hi,.52+.035*j),3)
    elif n in (12,13,26,27,28):
        p.box((0,-.25,0),(2.46,.31,1.58),lo)
        if n==26:
            p.line([(r*cos(a),-.06,r*sin(a)) for a,r in zip(np.linspace(0,TAU*2.45,157),np.linspace(.04,.73,157))],hi,5)
            for a in np.linspace(0,TAU,18):
                p.line([(.56*cos(a),-.05,.56*sin(a)),(.73*cos(a),-.05,.73*sin(a))],GOLD)
        elif n==27:
            for j in range(10):
                z=-.55+j*.11
                p.sphere((0,-.02,z),.44*(1-.064*j),(lo,hi),'glass',j,flatten=.3)
        elif n==28:
            for j in range(8):
                p.dot((-.65+.18*j,.01,.26*sin(j*.94)),.15,hi)
        else:
            p.line([(-1,-.03,0),(.96,-.03,0)],hi,5)
            if n==13:
                for x,z in [(.66,.45),(.66,-.45),(-.31,.48),(-.31,-.48)]:
                    p.line([(x-.32,.00,z),(x+.13,.00,z)],WHITE,5)
            for j in range(8):
                x=-.8+j*.21
                for sign in (-1,1):
                    p.line([(x,-.02,0),(x+.25,-.02,sign*(.22+.11*sin(j*.5)))],hi,3)
            p.dot((-.93,-.02,0),.22,hi)
    elif n in (14,15,32,33,34,35):
        p.box((0,-.65,0),(2.40,.21,1.18),lo)
        if n==14:
            p.box((.51,-.10,-.11),(.25,.98,.32),hi)
            tube(p,.19,.46,-.23,.61,.21,lo,ICE)
            p.box((-.1,-.27,.13),(.82,.11,.68),SLATE)
            p.dot((-.1,-.20,.13),.125,ICE)
        elif n in (15,35):
            for j in range(7):
                x=-.86+j*.28
                p.box((x,-.29,0),(.15,.48,.18),tone(hi,.59+.05*j))
                p.box((x,-.01,0),(.19,.10,.22),[ICE,GOLD,MINT,PINK][j%4])
            if n==35:
                p.line([(-1.04,.69,0),(-.46,.32,0)],hi,5)
        elif n==32:
            p.box((0,-.03,0),(.47,1.1,.48),hi)
            p.line([(0,.53,0),(0,1,0)],ICE,6)
            for j in range(14):
                a=j*.93
                p.line([(.12*cos(a),-.7+j*.078,.12*sin(a)),
                        (.12*cos(a+.9),-.66+j*.078,.12*sin(a+.9))],GOLD,3)
        elif n==33:
            p.box((0,-.12,0),(1.30,.42,.64),hi)
            p.box((0,.15,.07),(.63,.03,.37),ICE)
            p.line([(.65,-.04,.1),(1.23,.15,.1)],PINK,3)
        else:
            p.box((0,-.39,0),(1.71,.07,.73),ICE)
            for j in range(18):
                p.dot((p.rng.uniform(-.62,.62),-.33,p.rng.uniform(-.30,.30)),.045,MINT)
    elif n==23:
        for j in range(13):
            q=p.rng.normal(0,.40,3)
            p.box(q,(.39,.40,.33),tone(hi,p.rng.uniform(.63,1.13)))
    elif n==30:
        for x,h in ((-.61,.74),(0,1.34),(.64,.56)):
            for j in range(4):
                rubble(p,(x,-.61+j*h/4,0),.27+.05*(3-j),colors,n+j,.21)
    else:
        rubble(p,(0,0,0),1.03,colors,n,.39 if n in (2,21,31) else .20)
        if n in (10,31):
            for i in range(4):
                p.line([(-.49+.20*i,-.31,.76),(-.21+.20*i,.09,.93),(-.34+.20*i,.49,.65)],
                       GOLD if n==10 else WHITE,2)
        for j in range(15 if n==17 else 6):
            a=j*TAU/15
            p.dot((.87*cos(a),.2+.37*cos(j*2),.86*sin(a)),.046 if n==17 else .028,hi)
