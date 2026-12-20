"""Time-dependent procedural effects composited into the 3D stage."""
from math import cos, sin, exp
import numpy as np
from assets.space import rubble
from engine.canvas import GOLD, ICE, MINT, PINK, SLATE, WHITE, TAU, ellipse_path, tone


def effects(p, n):
    rng,t=p.rng,p.time
    if n in (1,2,14,19):
        settings={1:(188,1.4,.48,ICE),2:(145,.55,.25,GOLD),
                  14:(123,1.0,.33,ICE),19:(85,.67,.87,MINT)}
        count,height,speed,color=settings[n]
        for j in range(count):
            x,y,z=rng.uniform([-1.7,-height,-.85],[1.7,height,.85])
            x=(x+1.7+t*speed*(1+j%3))%3.4-1.7
            q=(x,y+.095*sin(t*TAU+j),z+.08*cos(t*TAU+j))
            p.dot(q,rng.uniform(.011,.037),tone(color,rng.uniform(.35,.99)))
            if n==19 and j%4==0:
                p.line([(x-.08,q[1]-.05,q[2]),q],tone(color,.52))
    elif n in (3,12,17):
        for j in range({3:12,12:115,17:42}[n]):
            x,y,z=rng.uniform((-1.65,-1.0,-.7),(1.65,1.0,.7))
            t0=(t+y+1)%1
            if n==3:
                end=(x+1.3*t0-.5,.90-1.63*t0,z)
                p.line([(end[0]-.58,end[1]+.53,z),end],tone(GOLD,.42+.55*t0),2+j%2)
                p.dot(end,.045,WHITE)
            elif n==12:
                end=(x-.2*t0,1.14-2.28*t0,z)
                p.line([(end[0]+.02,end[1]+.13,z),end],tone(ICE,.62),1)
            else:
                a=j*2.39
                end=(1.53*t0*cos(a),-.56+2.80*t0*(1-t0),.98*t0*sin(a))
                if j<14:
                    rubble(p,end,.11+t0*.10,((91,64,55),(184,136,102)),j)
                else:
                    p.dot(end,.031+abs(x)*.015,GOLD)
    elif n in (4,5,6):
        for j in range({4:137,5:116,6:74}[n]):
            a0,r,z=rng.uniform(0,TAU),rng.uniform(.37,1.62),rng.normal(0,.14)
            if n==4:
                a=a0+t*1.2/r
                p.line([(r*cos(a),z,r*sin(a)),((r-.085)*cos(a+.17),z,(r-.085)*sin(a+.17))],
                       tone(GOLD,1.10-.33*r),2)
            elif n==5:
                h=.24+(r+t*.7)%1.6
                sign=1 if j%2 else -1
                p.line([(r*.20*cos(a0),sign*h,r*.20*sin(a0)),
                        ((r+.12)*.25*cos(a0+.24),sign*(h+.15),(r+.12)*.25*sin(a0+.24))],
                       tone(ICE,1.03-.29*h),2)
            else:
                path=[(.62*cos(q)+.21*sin(a0),q*.29-.8,.58*sin(q)+z)
                      for q in np.linspace(a0+t*1.2,a0+t*1.2+.68,16)]
                p.line(path,tone(PINK if j%2 else ICE,.56+.23*sin(a0)),2)
    elif n in (7,8,18):
        if n==7:
            p.sphere((0,0,0),.96,((22,57,99),(73,129,168)),'gas',14)
        for j in range(9 if n!=8 else 21):
            r=.88+j*.040
            if n==7:
                path=[(r*cos(a),r*sin(a),.26) for a in np.linspace(-1.07,2.09,72)]
                p.line(path,tone(ICE,1.01-j*.069),2)
            elif n==8:
                path=[(r*cos(a),.44+.46*sin(2*a+j*.17+t*2)+j*.019,r*sin(a)) for a in np.linspace(0,TAU,91)]
                p.line(path,tone(MINT,.87-j*.023),2)
            else:
                a0=j*TAU/9
                path=[(r*cos(a)+.14*cos(4*a+t),.86*r*sin(a),.05*j)
                      for a in np.linspace(a0,a0+1.08,46)]
                p.line(path,tone(ICE,.93-j*.035),2)
    elif n in (9,10,15):
        if n==10:
            rubble(p,(0,-.61,0),.89,((80,48,44),(159,93,67)),3)
        palettes={9:(ICE,WHITE),10:(GOLD,SLATE),15:(MINT,ICE)}
        for j in range(160):
            span, phase=rng.normal(0,.17),rng.random()
            q=(phase+t*.51)%1
            spread=.07+.52*q
            x=span*(.26+q*3.0)+.19*q
            y=-.44+q*1.90
            z=rng.normal(0,spread*.43)
            color=tone(palettes[n][int(j%3==0)],1-.46*q)
            if n==15 and j%3==0:
                p.sphere((x,y,z),.042+q*.06,((31,69,84),color),'glass',j)
            else:
                p.dot((x,y,z),.017+q*.035,color)
    elif n==11:
        for j in range(122):
            x=rng.normal(0,.71)+.23*t
            z=rng.normal(0,.39)
            y=.18+.22*sin(x*2+z)+rng.normal(0,.16)
            p.dot((x,y,z),rng.uniform(.07,.16),tone(ICE,rng.uniform(.30,.80)))
    elif n==13:
        for j,z in enumerate(np.linspace(-1.15,1.22,31)):
            p.line([(x,-.22+.14*sin(5*x+3*z-2*TAU*t),z) for x in np.linspace(-1.82,1.82,65)],
                   tone(ICE,.43+.017*j),1)
    elif n==16:
        step=.28+.68*t
        for j in range(6):
            a=j*TAU/6
            edge=(step*cos(a),step*sin(a),0)
            p.line([(0,0,0),edge],ICE,3)
            for v in (.41,.70):
                for s in (-1,1):
                    p.line([(edge[0]*v,edge[1]*v,0),
                            (edge[0]*(v+.19)-s*edge[1]*.26,edge[1]*(v+.19)+s*edge[0]*.26,0)],WHITE,2)
    elif n==20:
        for j in range(6):
            gap=.14+.37*t
            y=(j-2.5)*gap
            r=.46+j*.126
            p.poly([(r*cos(a),y,r*sin(a)) for a in np.linspace(0,TAU,64)],tone(ICE,.40+j*.10),WHITE)
    else:
        raise KeyError(n)
