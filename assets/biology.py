"""Comparative morphology and schematic anatomy. All reconstructions are illustrative."""
from math import sin, cos, exp
import numpy as np

from engine.canvas import GOLD, ICE, MINT, PINK, SLATE, WHITE, TAU, ellipse_path, tone

TEAL=((44,86,84),(119,212,180))
AMBER=((116,67,54),(231,163,100))
LILAC=((77,61,119),(191,157,224))
BLUE=((42,87,124),(126,194,221))
BONE=((101,79,65),(223,207,170))


def bead(p, xyz, r, skin, flatten=1, kind='glass'):
    p.sphere(xyz,r,skin,kind,9,flatten,phase=p.time*.48)


def limb(p, points, skin, width=5):
    p.line(points,skin[1],width)
    for q in points[:-1]:
        p.dot(q,width*.013,skin[1])


def cell(p,n):
    skin={1:TEAL,2:TEAL,3:LILAC,4:BLUE,5:TEAL,6:LILAC,7:AMBER,26:BLUE,34:AMBER,35:TEAL}.get(n,TEAL)
    if n==4:
        for j in range(15):
            x=-1.25+j*.18
            bead(p,(x,.26*sin(j*.42),.15*cos(j*.28)),.19,skin)
        return
    if n==5:
        for j in range(5):
            a=j*1.24
            p.line([(0,-.85,0),(.21*cos(a),-.15,.2*sin(a)),(.86*cos(a),.71,.67*sin(a))],MINT,4)
            for k in range(4):
                bead(p,((.46+.13*k)*cos(a),.23+.16*k,(.24+.13*k)*sin(a)),.21,skin,.77)
        return
    if n in (2,3,7,35):
        for j in range(5):
            x=-.68+j*.33
            bead(p,(x,.08*sin(j*.7),0),.42 if n!=3 else .28,skin,.67 if n!=3 else .91)
        for j in range(5 if n==35 else (7 if n==2 else 2)):
            p.line([( .63+.75*t, .21*sin(9*t+j)+.08*j-.16, .20*cos(8*t+j))
                    for t in np.linspace(0,1,44)],skin[1],1 if n==2 else 2)
        if n==7:
            for j in range(8):
                p.dot((-.67+.17*j,.01,.41),.065,GOLD)
        return
    if n==34:
        for j in range(10):
            a=j*.57
            r=.14+.078*j
            bead(p,(r*cos(a),r*sin(a),.05*j),.23,skin,.88)
        return
    bead(p,(0,0,0),.99,skin,.83 if n in (1,6) else .92)
    if n in (6,26):
        bead(p,(.24,.12,.76),.35,LILAC,.88)
        bead(p,(-.36,-.17,.81),.21,AMBER)
    for j in range(24):
        a=j*2.38
        r=(j/25)**.5*.78
        z=.95*(1-r*r)**.5
        p.dot((r*cos(a),.78*r*sin(a),z),.036+(.014 if n==26 else 0),skin[1])
    if n==6:
        for j in range(24):
            a=j*TAU/24
            p.line([(.94*cos(a),.81*sin(a),.15),(1.16*cos(a),.99*sin(a),.13)],skin[1])


def molecule(p,n):
    if n in (27,28):
        skin=AMBER if n==27 else TEAL
        for j in range(6):
            bead(p,(-.72+.28*j,.16*sin(j*.75),0),.48,skin,.82)
        for j in range(8):
            x=-.79+j*.22
            path=[(x+.079*cos(a),.31*sin(a),.52) for a in np.linspace(0,TAU,30)]
            p.line(path,skin[1],2 if n==27 else 4)
    elif n==29:
        for j in range(14):
            x=-1.24+j*.19
            for side in (-1,1):
                for offset in (-.03,.03):
                    p.dot((x+offset,side*.37,0),.071,ICE if side>0 else MINT)
                p.line([(x-.032,side*.30,0),(x-.057,side*.04,0)],GOLD)
                p.line([(x+.032,side*.30,0),(x+.081,side*.07,0)],GOLD)
    elif n in (30,31):
        for j in range(30):
            a=j*.38
            y=-1.32+j*.091
            for side,color in ((1,ICE),(-1,PINK)):
                if side<0 and n==31:
                    continue
                u=(side*.42*cos(a),y,side*.42*sin(a))
                p.dot(u,.079,color)
                if j:
                    p.line([(side*.42*cos(a-.38),y-.091,side*.42*sin(a-.38)),u],color,2)
                if side>0:
                    end=(-.42*cos(a),y,-.42*sin(a)) if n==30 else (.16*cos(a),y,.16*sin(a))
                    p.line([u,end],(GOLD,MINT)[j%2],2)
    elif n==32:
        path=[(.97*cos(a)+.26*cos(3*a),.80*sin(2*a),.68*sin(3*a)) for a in np.linspace(0,TAU,135)]
        for j in range(len(path)-1):
            p.line(path[j:j+2],(ICE,MINT,GOLD,PINK)[min(3,j//34)],6)
            if j%7==0:
                p.dot(path[j],.057,WHITE)


def seafloor(p,n):
    if n in (8,44):
        for j in range(9):
            a=j*2.40
            x,z=.33*cos(a)*j/3,.25*sin(a)*j/3
            h=.3+.11*(j%6)
            path=[(x+.17*t*cos(a),-.7+h*t,z+.09*sin(t*2)) for t in np.linspace(0,1,12)]
            limb(p,path,AMBER if n==8 else TEAL,7 if n==8 else 10)
            q=path[-1]
            bead(p,q,.135,((103,47,56),(217,100,105)) if n==8 else TEAL,.70)
            if n==44:
                p.dot((q[0],q[1]+.05,q[2]+.10),.06,SLATE)
    elif n in (9,45):
        count=9 if n==45 else 6
        bead(p,(0,.49,0),.86,LILAC if n==45 else BLUE,.44)
        for j in range(count):
            a=j*TAU/count
            p.line([(.57*cos(a)+.15*sin(t*8+j),.33-t*1.5,.52*sin(a)) for t in np.linspace(0,1,40)],
                   PINK if n==45 else ICE,2)
    elif n in (10,11,12,13):
        if n==11:
            p.line([(0,-1.12,0),(0,1.05,0)],GOLD,4)
            for j in range(13):
                y=-.77+j*.13
                w=.68*sin((j+.6)*np.pi/15)
                for s in (-1,1):
                    p.line([(0,y,.03),(s*w*.65,y+.20,.05),(s*w,y+.34,.07)],PINK,4)
        elif n in (10,12):
            for j in range(16-5*(n==12)):
                y=-.81+j*.11
                w=.74*exp(-1.45*(y+.19*(n==12))**2)
                path=[(.97*w*cos(a),y+.04*sin(a),.16*sin(a)) for a in np.linspace(0,TAU,40)]
                p.line(path,GOLD if n==10 else PINK,3)
            p.line([(0,-.81,.05),(0,.83,.05)],GOLD)
        else:
            for j in range(5):
                a=j*TAU/5
                for i in range(7):
                    r=.13+.10*i
                    bead(p,(r*cos(a),r*sin(a),0),.14,BLUE,.66)
    elif n in (37,38,39):
        for j in range(13 if n==37 else 10):
            x=-1.04+j*.18
            r=.32+.25*sin(np.pi*j/12)
            bead(p,(x,-.02,0),r,AMBER if n==37 else (LILAC if n==38 else BLUE),.49)
            if n==37:
                p.line([(x,.025,-r*.87),(x,.22,0),(x,.025,r*.87)],GOLD,2)
            else:
                for s in (-1,1):
                    p.line([(x,.05,s*.24),(x-.18,-.31,s*.42),(x-.26,-.36,s*.53)],PINK,2)
                    if n==38:
                        p.line([(x,.13,s*.19),(x+.07,.55,s*.29)],ICE,2)
        if n==39:
            for z in (-.25,.25):
                p.line([(1.08,.11,z),(1.42,-.01,z*1.5),(1.58,-.32,z*1.1)],GOLD,5)
                p.dot((1.00,.30,z),.09,WHITE)
    elif n==46:
        for j in range(8):
            a=j*2.4
            x,z=.65*cos(a),.55*sin(a)
            for s in (-1,1):
                path=[(0,-.79,0),(x*.44,-.25,z*.43),(x,.35+.13*j,z),(x+s*.27,.56+.13*j,z+.14)]
                p.line(path,PINK,6)
                bead(p,path[-1],.092,AMBER)
    elif n in (47,48):
        for j in range(36):
            a=j*.22
            r=.10+j*.024
            xyz=(r*cos(a),r*sin(a),.03*sin(a*.5))
            bead(p,xyz,.14+j*.002,AMBER if n==47 else BLUE,.86)
            if n==48 and j>30:
                p.line([xyz,(xyz[0]+.23,xyz[1]-.44,.16+.07*(j-30))],GOLD,2)
    elif n==33:
        for j in range(5):
            x=-.8+j*.33
            bead(p,(x,0,0),.43,TEAL,.87)
            if j<4:
                for s in (-1,1):
                    limb(p,[(x,-.08,s*.27),(x-.06,-.33,s*.45),(x-.18,-.48,s*.48)],TEAL)
        p.dot((.64,.10,.36),.053,SLATE)
    else:
        raise KeyError(n)


def marine_reptile(p):
    for j in range(8):
        bead(p,(-.37+j*.145,.01,0),.49-.026*j,BLUE,.65)
    neck=[(-.31,.16,0),(-.61,.27,0),(-.94,.54,0),(-1.34,.60,0)]
    limb(p,neck,BLUE,9)
    for q in neck:
        bead(p,q,.13,BLUE,.81)
    bead(p,(-1.42,.62,0),.23,BLUE,.59)
    p.dot((-1.49,.66,.21),.044,WHITE)
    for s in (-1,1):
        for x in (-.21,.53):
            p.poly([(x,-.02,s*.24),(x+.31,-.16,s*1.13),(x+.53,-.13,s*.45)],BLUE[1])
    limb(p,[(.69,.06,0),(1.08,.12,0),(1.48,.06,.20)],BLUE,5)


def swimmer(p,n):
    body={14:(.52,.78),15:(.48,.84),17:(.51,.85),18:(.51,.83),19:(.57,1.09),
          20:(.74,1.05),49:(.49,1.05),50:(.46,.92),53:(.49,1.0)}[n]
    radius,length=body
    skin=BLUE if n in (19,20,49,53) else TEAL
    for j in range(10):
        x=(j/9-.48)*1.75*length
        r=radius*(.45+.55*sin(np.pi*j/10))*(1-.22*j/9)
        bead(p,(x,.14*sin(j*.37),0),r,skin,.73)
    head=-.98*length
    bead(p,(head,.04,0),radius*.72,skin,.65)
    p.dot((head-.08,.13,.43*radius+.15),.052,WHITE)
    tail=1.39*length
    if n in (19,20,53):
        p.poly([(tail-.45,.05,0),(tail,.01,-.67),(tail+.16,.07,0),(tail,.01,.67)],skin[1])
    else:
        p.poly([(tail-.44,.06,0),(tail,.59,.02),(tail+.12,.14,.02),(tail,-.38,.02)],skin[1])
    if n==49:
        for j in range(5):
            p.line([(-.55+j*.058,-.06,.36),(-.57+j*.058,-.27,.32)],ICE,2)
    p.poly([(-.29,.40,0),(.07,.84 if n==49 else .57,0),(.43,.34,0)],skin[1])
    for s in (-1,1):
        p.poly([(-.42,-.09,.25*s),(.08,-.36,.94*s),(.35,-.12,.33*s)],skin[1])
        if n in (14,15,17,18,50,53):
            limb(p,[(.44,-.09,s*.22),(.62,-.28,s*.65),(.84,-.31,s*.76)],skin)
    if n==20:
        p.line([(-.85,.14,.49),(.85,.14,.41),(1.40,.10,.08)],BONE[1],2)
        for j in range(7):
            x=-.55+j*.16
            p.line([(x,.13,.48),(x-.04,-.14,.52),(x+.02,-.27,.45)],BONE[1])


def tetrapod(p,n):
    skin=AMBER if n in (17,21,22,52,54) else TEAL
    # Body profile, neck elevation, hind-limb posture and tail differ by taxon.
    length, y, neck, tail, fore, hind = {
        16:(.83,-.32,.32,1.23,.64,.69),17:(.72,.07,.36,.84,.86,.89),
        18:(.91,-.04,.32,1.49,.62,.75),50:(.72,-.10,.26,.99,.55,.58),
        21:(.81,.24,.55,1.55,.42,1.07),22:(1.10,.18,.33,1.19,.84,.93),
        43:(.70,-.38,.20,1.35,.55,.55),46:(.82,-.32,.24,1.58,.59,.57),
        47:(.87,-.19,.25,1.34,.73,.72),48:(.69,-.23,.28,.37,.76,.84),
        49:(.90,.14,.32,1.07,.91,.91),52:(.77,.30,.49,1.55,.44,1.17),
        53:(.9,.19,.27,1.02,.88,.97),54:(1.05,.16,1.19,1.52,.88,.96),
    }.get(n,(.80,-.26,.26,1.03,.65,.69))
    for j in range(7):
        x=(j/6-.5)*length*1.7
        bead(p,(x,y+.06*sin(j),0),.36+.17*sin(j*np.pi/7),skin,.83)
    limb(p,[(length*.40,y,0),(length*.82,y+.06,0),(tail,y+.01,.19),(tail+.35,y-.1,.30)],skin,5)
    limb(p,[(-length*.59,y+.10,0),(-length*.85,y+.55*neck,0),
            (-length-.19,y+neck,0)],skin,7)
    head=(-length-.24,y+neck,0)
    bead(p,head,.36 if n!=54 else .24,skin,.64)
    p.dot((head[0]-.08,head[1]+.09,.22),.047,WHITE)
    for side in (-1,1):
        for x,h in ((-.46*length,fore),(.48*length,hind)):
            a=(x,y-.12,side*.26)
            b=(x+.19,y-h*.48,side*.47)
            c=(x-.08,y-h,side*.52)
            limb(p,[a,b,c,(c[0]-.23,c[1],c[2])],skin,5)
    if n==53:
        bead(p,(-.89,.37,0),.45,AMBER,.94)
        for z in (-.20,0,.20):
            p.line([(-.95,.42,z),(-1.57,.52,z*1.33)],BONE[1],4)
    if n in (21,52):
        for j in range(7):
            x=-.49+j*.19
            p.line([(x,y+.32,0),(x+.12,y+.45+.07*sin(j),.08)],GOLD,2)


def flyer(p,n):
    skin=LILAC if n==55 else (TEAL if n==24 else AMBER)
    bead(p,(0,0,0),.52,skin,.68)
    bead(p,(-.65,.30,.01),.30,skin,.88)
    p.poly([(-.79,.4,-.13),(-1.29,.25,0),(-.79,.19,.13)],GOLD)
    p.dot((-.75,.40,.20),.049,WHITE)
    for sign in (-1,1):
        p.poly([(-.18,.16,.23*sign),(-.02,.30,1.36*sign),
                (.92,.08,.99*sign),(.45,-.11,.26*sign)],skin[1])
        if n!=55:
            for j in range(8):
                x=j*.11
                p.line([(-.12+x,.12,sign*.46),(.12+x,.14,sign*(1.39-j*.078))],tone(skin[1],.61),2)
        else:
            p.line([(-.18,.16,.23*sign),(-.02,.30,1.36*sign),(.92,.08,.99*sign)],BONE[1],2)
    p.poly([(.33,.06,-.22),(.95,.18,-.35),(1.22,.10,.0),(.95,.18,.35),(.33,.06,.22)],skin[1])


def hominin(p,n):
    skin=(BONE,AMBER,TEAL,LILAC,BLUE,AMBER)[0 if n==25 else n-55]
    if n==25:
        p.line([(-1.23,-.94,0),(-.75,-.32,0),(-.30,.26,0),(.22,.74,0)],MINT,4)
        for a,b in [((-.75,-.32,0),(.06,-.55,0)),((-.30,.26,0),(.74,.32,0)),
                    ((-.30,.26,0),(.31,1.05,0)),((-.75,-.32,0),(-.8,.63,0))]:
            p.line([a,b],ICE,3)
            p.dot(b,.095,GOLD)
        return
    height,shoulder,arm,width,slope=[(.90,.35,.76,.27,.15),(1.04,.36,.74,.30,.13),
        (1.22,.43,.68,.31,.07),(1.14,.49,.66,.35,.11),(1.24,.39,.66,.30,.04)][n-56]
    bead(p,(-slope,height-.05,0),width,skin,1.12)
    bead(p,(-slope*.7,height-.19,.16),width*.69,skin,.72)
    for j in range(6):
        bead(p,(0,.47-j*.131,0),shoulder*(.87-.05*j),skin,.72)
    for sign in (-1,1):
        x=sign*shoulder
        end=(x*1.22,.52-arm,.08)
        limb(p,[(x,.53,0),(x*1.34,.15,0),end],skin,7)
        limb(p,[(sign*.19,-.13,0),(x*.65,-.64,.05),(x*.56,-1.16,.09),
                (x*.56,-1.16,.26)],skin,9)


def biology(p,n):
    if n in (1,2,3,4,5,6,7,26,34,35):
        cell(p,n)
    elif 27<=n<=32:
        molecule(p,n)
    elif n in (8,9,10,11,12,13,33) or 36<=n<=43:
        seafloor(p,{36:37,37:38,38:39,39:44,40:45,41:46,42:47,43:48}.get(n,n))
    elif n in (14,15,19,20,44,45):
        swimmer(p,{44:49,45:50}.get(n,n))
    elif n in (23,24,51,55):
        flyer(p,n)
    elif n==25 or n>=56:
        hominin(p,n)
    elif n==49:
        marine_reptile(p)
    else:
        tetrapod(p,n)
