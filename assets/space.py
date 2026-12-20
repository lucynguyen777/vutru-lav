"""Procedural planetary surfaces and astronomical structures in stage units."""
from math import cos, sin, sqrt
import numpy as np

from engine.canvas import GOLD, ICE, MINT, PINK, WHITE, TAU, ellipse_path, tone

# Interior and exoplanet interpretations are illustrative; no observation imagery.
PLANETS = (
    ('crater','665857','bcb3a2'), ('cloud','aa6a36','f3d39b'), ('earth','1953aa','43865c','dce9ef'),
    ('rock','742e26','df8957'), ('storm','dac0a0','f0e0bd','c96a4a'), ('gas','977956','ecd398'),
    ('gas','488e97','a9e8df'), ('gas','224ab0','618de2'), ('crater','696b75','cfcbc4'),
    ('europa','8b5748','e4d6bd'), ('ice','92aabd','e3f7fd'), ('cloud','9d5d35','e9aa58'),
    ('ice','534d49','c5ac91'), ('pluto','775248','f2ded0'), ('rubble','40464e','b3aa98'),
    ('rock','5d352f','b8765b'), ('rock','713c2d','e2ba83'), ('rock','7d5146','ba947e'),
    ('rock','48567b','a47765'), ('rock','4a5863','93a89d'), ('rock','595871','b0aeae'),
    ('ice','3d4566','99a3b6'), ('rock','583a49','a87b64'), ('gas','3d4a64','93a8c5'),
    ('rock','4f5740','c5b47d'), ('io','ad5c35','ffe778'), ('crater','493f3d','aa938b'),
    ('ice','8f7f91','dce5d8'), ('crater','635e67','beb6bc'), ('crater','8a8b93','ced2d9'),
    ('ice','7f8c9e','d8e7e9'), ('ice','767780','c7d1cf'), ('crater','666876','cdd2d3'),
    ('rubble','70605a','c7b194'), ('crater','342d3c','c8b8ac'), ('crater','575966','afa89e'),
    ('rubble','645b56','c5b29a'), ('rubble','3e3d45','a09685'), ('comet','453c3a','8e7d72'),
    ('gas','634b88','bd94a9'),
)


def rgb(hexcode):
    return tuple(bytes.fromhex(hexcode))


def rubble(p, center, size, colors, seed, jagged=.16):
    # Share one tapered irregular mesh across rocks but keep a stable shape per ID.
    rng = np.random.default_rng(seed)
    rings = []
    for y, base in [(-.68,.36),(-.42,.87),(0,1),(.42,.83),(.70,.44)]:
        ring = []
        for a in np.linspace(0,TAU,12,endpoint=False):
            r = base*rng.uniform(1-jagged,1+jagged)
            ring.append(np.asarray(center)+size*np.array([r*cos(a),y+rng.uniform(-.09,.09), r*sin(a)]))
        rings.append(ring)
    for lo, hi in zip(rings,rings[1:]):
        for j in range(12):
            k = (j+1)%12
            light = .62+.42*(1+cos(j*TAU/12-.65))/2
            mix = rng.uniform(.12,.74)
            color = tuple(int(a+(b-a)*mix) for a,b in zip(*colors[:2]))
            p.poly([lo[j],lo[k],hi[k],hi[j]],tone(color,light))
    p.poly(rings[-1],tone(colors[1],.75))
    p.poly(rings[0],tone(colors[0],.72))


def planet(p, n):
    kind, *palette = PLANETS[n-1]
    colors = tuple(map(rgb,palette))
    if kind == 'rubble':
        rubble(p,(0,0,0),1.1,colors,n, .35 if n == 34 else .15)
        return
    if kind == 'comet':
        rubble(p,(-.55,-.12,0),.76,colors,n)
        rubble(p,(.44,.17,0),1.00,colors,n+1)
        p.sphere((-.06,0,0),.48,colors,flatten=.68)
        return
    for orbit, orbit_color in {
        6: [(r,tone(GOLD,.56+(i%5)*.07)) for i,r in enumerate(np.linspace(1.29,2.05,36)) if not 1.82<r<1.9],
        7: [(r,tone(ICE,.30)) for r in [1.34,1.39,1.44,1.55]],
        8: [(r,tone(ICE,.26)) for r in [1.42,1.66]],
    }.get(n, []):
        path = ellipse_path(orbit)
        if n == 7:
            path = [(x*.55,x*.83,z) for x,_,z in path]
        p.line(path, orbit_color, 1)
    if n in (16,17,18,19,20,21,22,23):
        kind = ('dry','lava','dry','dry','ice','dry','ice','dry')[n-16]
    if n in (9,27,29,30,31,35,36):
        kind = {9:'mare',27:'crater',29:'polar',30:'herschel',31:'rift',35:'dual',36:'crater'}[n]
    if n == 3:
        for i in range(32):
            a=i*TAU/32
            p.line([(1.035*cos(a),1.035*sin(a),.07),(1.035*cos(a+.14),1.035*sin(a+.14),.07)],tone(ICE,.65),1)
    p.sphere((0,0,0),1.03,colors,kind,n,.94 if n in (5,6,7,8) else 1,phase=p.time*.32)


def galaxy(p, center=(0,0,0), scale=1, arms=2, count=620, angle=0, color=ICE, tilt=.27, bulge=.2):
    rng = p.rng
    center = np.asarray(center)
    for i in range(count):
        r = scale*1.9*sqrt(rng.random())
        theta = i%arms*TAU/arms + r/scale*2.0 + angle + rng.normal(0,.17+.07*r)
        x,z = r*cos(theta),r*sin(theta)
        pos = center+(x,z*tilt+rng.normal(0,.095)*scale,z*cos(tilt))
        p.dot(pos,scale*rng.uniform(.008,.034),tone(GOLD if r<.45*scale else color,rng.uniform(.43,1.15)))
    p.sphere(center,scale*bulge,((178,104,66),(255,226,168)),'star',12,flatten=.83)


def cloud(p, center=(0,0,0), size=1, color=ICE, count=220, shell=False, spread=(1, .57, .53)):
    for i in range(count):
        q = p.rng.normal(size=3)
        if shell:
            q /= np.linalg.norm(q)
            q *= p.rng.uniform(.77,1.15)
        elif np.linalg.norm(q)>2.8:
            continue
        xyz = np.asarray(center)+size*q*np.asarray(spread)
        p.dot(xyz,size*p.rng.uniform(.012,.055),tone(color,p.rng.uniform(.32,.99)))


def disk(p, center=(0,0,0), scale=1, jet=False, asymmetric=True):
    center = np.asarray(center)
    for ring in range(21):
        r = .56+ring*.039
        for a in np.linspace(0,TAU,100,endpoint=False):
            warm = (.7+.3*cos(a-.71) if asymmetric else .9)*(1.1-ring*.028)
            pos=center+scale*np.array([r*cos(a), .03*sin(5*a+ring), r*sin(a)])
            p.dot(pos,scale*(.016+ring*.0005),tone((255,178,78),warm))
    for band in range(4):
        path = []
        for a in np.linspace(0,TAU,105):
            r = .66+band*.046
            path.append(center+scale*np.array([r*cos(a),r*.72*sin(a),r*.37*sin(a)]))
        p.line(path,tone(GOLD,1.24-band*.19),2 if band<2 else 1)
    p.sphere(center,.44*scale,((4,7,15),(7,10,19)),'glass',7)
    if jet:
        for sign in (-1,1):
            for i in range(100):
                h=p.rng.uniform(.25,1.9)
                x,z=p.rng.normal(0,.11+.08*h,size=2)
                p.dot(center+scale*np.array([x+.11*h,sign*h,z]),.018*scale,tone(ICE,1.05-.34*h))


def star(p, center, radius, color, seed=1):
    for i in range(14):
        a=i*TAU/14
        angles=np.linspace(a,a+.3,15)
        p.line([(center[0]+radius*(1+.08*sin(j*TAU/14))*cos(b),
                 center[1]+radius*(1+.08*sin(j*TAU/14))*sin(b),center[2]) for j,b in enumerate(angles)],
               tone(color,.7))
    p.sphere(center,radius,(tone(color,.55),color,WHITE),'star',seed,phase=p.time*.4)


def astro(p, n):
    c=(0,0,0)
    singles = {1:(1.05,(255,175,58)),2:(.82,(242,116,81)),3:(1.22,(134,190,255)),
               4:(1.36,(244,115,74)),5:(.67,(195,225,251)),22:(.76,(173,108,83)),
               24:(1.46,(119,173,255)),25:(.87,(158,207,255))}
    if n in singles:
        r,color = singles[n]
        if n in (4,25):
            cloud(p,c,1.1,color,165,shell=True,spread=(1.5,1.5,.7))
        star(p,c,r,color,n)
    elif n in (6,26):
        star(p,c,.42,ICE,n)
        for j in range(9):
            a = j*TAU/9 + p.time*.5
            p.line([(1.30*sin(u)**2*cos(a), 1.32*cos(u), 1.30*sin(u)**2*sin(a))
                    for u in np.linspace(0,np.pi,70)], tone(PINK if n==26 else ICE,.63),1)
        if n==6:
            for s in [-1,1]:
                p.line([(0,0,0),(s*.72,s*1.72,s*.61)],WHITE,4)
    elif n in (7,8,10,28,29,30,31):
        if n==31:
            galaxy(p,scale=.94,count=400,tilt=.55)
        disk(p,scale={7:1.15,8:.95,10:1.05,28:.72,29:.94,30:1.08,31:.55}[n],jet=n in (7,10,30,31),
             asymmetric=n!=8)
        if n==28:
            star(p,(-1.35,.42,.1),.42,ICE,21)
    elif n==9:
        if p.time<.69:
            sep=1.15-.86*p.time/.69
            disk(p,(-sep,.05,.1),.66)
            disk(p,(sep,-.05,-.1),.55)
        else:
            disk(p,scale=.76+.20*(p.time-.69)/.31)
        for r in (1.60,1.85,2.1):
            p.line(ellipse_path(r+.34*p.time),tone(PINK,.46),1)
    elif n in (11,12,21):
        for j in range(4):
            a=j*TAU/4
            cloud(p,(.55*cos(a),.4*sin(a),.28*sin(a)),.78,[ICE,GOLD,PINK,MINT][j],124,shell=n==11)
        if n==21:
            star(p,c,.48,GOLD,21)
            for r in (.77,1.04,1.20):
                p.line(ellipse_path(r),tone(GOLD,.62),2)
    elif n in (13,32,33):
        cloud(p,c,.8,WHITE,{13:260,32:460,33:105}[n],spread=(.8,.77,.62 if n==32 else .96))
        if n==33:
            for q in ((-.95,-.42,.3),(.6,.75,-.1),(.72,-.35,.4)):
                p.dot(q,.068,ICE)
    elif n in (14,15,34):
        galaxy(p,arms=4 if n==14 else 2,count=430 if n==34 else 1150,tilt=.57 if n==15 else .64,
               bulge=.27 if n==15 else .14,color=PINK if n==34 else ICE)
        if n==14:
            p.line([(-.42,0,0),(.42,0,0)],GOLD,5)
    elif n==16:
        for j in range(9):
            a=j*2.4
            galaxy(p,(1.52*cos(a),1.13*sin(a),p.rng.uniform(-.8,.8)),.24+p.rng.random()*.12,count=66,angle=a)
    elif n==17:
        star(p,c,.34,WHITE,17)
        for j in range(4):
            a=j*TAU/4
            p.line([(1.17*cos(t),1.17*sin(t),.18) for t in np.linspace(a,a+1.28,40)],ICE,4)
        p.dot((1.49,1.05,-.5),.11,PINK)
    elif n==18:
        p.sphere(c,1.38,((56,65,143),(189,111,101),(248,215,117)),'cmb',31,flatten=.55)
    elif n==19:
        nodes=p.rng.uniform((-1.9,-1.05,-1),(1.9,1.05,1),size=(18,3))
        for a in nodes:
            for b in sorted(nodes,key=lambda b:np.linalg.norm(a-b))[1:4]:
                p.line([a,b],tone(PINK,.52))
            cloud(p,a,.19,ICE,15)
    elif n==20:
        rubble(p,(-.70,.25,0),.39,((76,69,65),(153,142,127)),18)
        for i in range(120):
            q=p.rng.random()
            p.dot((-.70+q*2.25,.25-q*.49+p.rng.normal(0,.13)*q,p.rng.normal(0,.22)*q),.028,tone(ICE,1-.64*q))
    elif n in (23,27):
        for r,color,phase in ((.88,GOLD,0),(1.20,ICE,np.pi)):
            a=p.time*TAU+phase
            star(p,(r*cos(a),0,r*sin(a)),.47 if n==23 and phase==0 else .32,color if n==23 else WHITE,n)
            p.line(ellipse_path(r),tone(color,.47),1)
    elif n==35:
        galaxy(p,count=400)
        for r in (1.12,1.43,1.75,2.05):
            p.line([(r*cos(a),.71*r*sin(a),.28*sin(a)) for a in np.linspace(0,TAU,100)],tone(PINK,.45),1)
    else:
        raise KeyError(n)
