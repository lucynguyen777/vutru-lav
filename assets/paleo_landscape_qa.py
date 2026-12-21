"""Original procedural stills. Composite scenes, not site reconstructions."""
from math import sin, cos, pi
import numpy as np
from PIL import Image, ImageDraw
from engine.canvas import font

INFO = {
    71: ("Rạn biển cổ", "Các khối bồi tụ dạng vòm, gợi rạn bọt biển cổ"),
    72: ("Biển Cambri", "Bọ ba thùy trên nền trầm tích và sinh vật tầng nước"),
    73: ("Biển có bò sát cổ", "Bò sát biển cổ với bốn chi dạng chèo, không phải khủng long"),
    74: ("Rừng dương xỉ", "Cảnh đầm lầy có tán dương xỉ và thực vật dạng cây"),
    77: ("Môi trường thú cổ", "Thú có vú cổ minh họa bên bờ nước, không định danh loài"),
}
# Coordinates are art direction in normalized 16:9 composition space.
def _canvas(n, size):
    w, h = size
    x, y = np.meshgrid(np.linspace(0, 1, w), np.linspace(0, 1, h))
    rng = np.random.default_rng(n)
    noise = rng.normal(0, 1.5, (h, w))
    water = n < 74
    colors = {71: (21,75,78), 72: (23,68,86), 73: (21,67,87),
              74: (30,58,46), 77: (45,65,59)}
    l = np.exp(-(((x-.66)*1.4)**2+((y-.18)*1.3)**2)*3)
    if water:
        v = .54 + 1.16*l + .12*sin(n)*y
        for k, a in enumerate((.45,.52,.64,.72,.79)):
            u = x - a - (y-.08)*(.10+.045*k)
            v += .29*np.exp(-(u/(.008+.018*y))**2)*np.exp(-y*2.1)
    else:
        v = .58 + 1.57*l
        v += .30*np.exp(-((x-.65-(y-.24)*.35)/.12)**2)
    v *= 1-.28*((x-.5)**2+(y-.5)**2)
    rgb = np.uint8(np.clip(np.asarray(colors[n])*v[...,None]+noise[...,None],0,255))
    im = Image.fromarray(rgb)
    return im, np.random.default_rng(n+800)

def _ground(poly, rng, start, palette, dense=3):
    for i, color in enumerate(palette):
        front = [(u, start+i*.056 + .018*sin(u*12+i)+.022*sin(u*26-1.45*i))
                 for u in np.linspace(0,1,75)]
        poly(front+[(1,1),(0,1)], color)
    for _ in range(210*dense):
        u,v = rng.uniform([.001,start+.173],[.999,.82])
        s = rng.uniform(.0015,.006)
        c = palette[-1]
        amt = rng.integers(-12,20)
        poly([(u-s,v),(u,v-s*.48),(u+s,v),(u,v+s*.42)],
             tuple(max(0,min(255,int(q+amt))) for q in c))

def scene(n,size):
    im, rng = _canvas(n,size); w,h=size; d=ImageDraw.Draw(im)
    def pts(p): return [(round(x*w),round(y*h)) for x,y in p]
    def poly(p,c): d.polygon(pts(p), fill=c)
    def line(p,c,ww=1): d.line(pts(p),fill=c,width=max(1,round(ww*w/1280)),joint='curve')
    def oval(x,y,rx,ry,c,outline=None):
        d.ellipse(pts([(x-rx,y-ry),(x+rx,y+ry)]),fill=c,outline=outline)
    if n < 74:
        _ground(poly,rng,.445 if n!=73 else .51,[
            (34,73,78),(36,69,71),(44,68,64),(55,72,65)])
        for _ in range(205):
            x,y=rng.uniform((.002,.035),(.997,.76))
            r=rng.uniform(.0006,.0017)
            oval(x,y,r,r*1.35,(95,133,131) if y<.56 else (101,119,100))
    if n==71:
        # Accreted domes and layers, not a modern branching coral garden.
        for x,y,r in [(.12,.62,.066),(.83,.62,.093),(.70,.71,.12),
                      (.27,.733,.17),(.50,.74,.13),(.96,.80,.10)]:
            oval(x+.027,y+.035,r*.96,r*.19,(36,52,53))
            for k in range(10):
                a=r*(1-k*.065); z=y-k*r*.063
                vivid=(83+k*4,87+k*3,68+k*3)
                ring = []
                for t in np.linspace(0,2*pi,86):
                    e = 1+.091*cos(3*t+11*x)+.036*sin(10*t+6*y)
                    ring.append((x-k*r*.012+a*e*cos(t),z+a*.48*e*sin(t)))
                poly(ring,vivid)
                line(ring+(ring[:1]),(48+k*5,64+k*3,55+k*2))
                for _ in range(18):
                    u,v=rng.uniform(-1,1,2)
                    if u*u+v*v<.8:
                        oval(x+u*a-k*r*.012,z+v*a*.43,.0014,.0019,
                             (108+k*4,112+k*3,84+k*2))
    elif n==72:
        for x,y,k in [(.69,.61,.066),(.31,.71,.121),(.53,.739,.082)]:
            oval(x+.015,y+.019,k*1.03,k*.48,(31,52,56))
            for j in range(10):
                a=j/9; r=k*(.51+.33*sin(pi*a))
                z=y+k*(a-.5)*1.17
                oval(x+(a-.5)*k*.41,z,r,k*.16,(103+round(35*a),117+round(29*a),92),
                     (54,77,71))
                oval(x+(a-.5)*k*.41,z,r*.31,k*.115,(144,149,107))
            oval(x+k*.20,y+k*.53,k*.54,k*.29,(150,155,116),(69,86,70))
            for sign in (-1,1):
                oval(x+k*(.20+sign*.275),y+k*.57,k*.075,k*.062,(37,53,47))
        for i in range(6):
            x=.43+i*.032; y=.276+.027*sin(i*.5)
            oval(x,y,.030-i*.0015,.021,(55+i*3,111+i*3,122))
            line([(x-.009,y+.017),(x-.035,y+.032)],(85,142,147),2)
        line([(.42,.285),(.386,.309),(.372,.340)],(85,142,147),3)
        line([(.416,.280),(.38,.28),(.355,.302)],(85,142,147),3)
    elif n==73:
        # Four broad swimming limbs and an elongated neck; no attack pose.
        poly([(.41,.405),(.365,.448),(.286,.482),(.31,.437),(.373,.383)],(59,100,105))
        poly([(.53,.427),(.50,.489),(.39,.589),(.421,.507),(.48,.425)],(61,99,106))
        oval(.48,.404,.151,.079,(61,110,113),(113,160,152))
        poly([(.365,.402),(.278,.383),(.197,.337),(.225,.382),(.333,.441)],(61,110,113))
        poly([(.56,.363),(.615,.354),(.662,.310),(.724,.241),(.782,.236),
              (.807,.254),(.765,.273),(.722,.268),(.675,.352),(.615,.418),(.556,.443)],
             (66,114,115))
        line([(.337,.398),(.399,.343),(.485,.332),(.556,.352),(.626,.345),(.700,.269),(.74,.245)],
             (125,169,155),4)
        poly([(.472,.43),(.422,.49),(.277,.53),(.33,.495),(.409,.427)],(72,117,118))
        poly([(.557,.418),(.612,.476),(.649,.539),(.584,.511),(.514,.453)],(78,123,120))
        oval(.775,.247,.005,.008,(32,57,57))
        for x,y,s in [(.19,.64,.031),(.82,.67,.036),(.87,.73,.026)]:
            oval(x,y,s,s*1.18,(135,139,110),(57,87,87))
            p=[(x+s*.92*(1-t/(5*pi))*cos(t),y+s*(1-t/(5*pi))*sin(t)) for t in np.linspace(0,4.8*pi,140)]
            line(p,(75,100,92),2)
    else:
        # Layered stands with atmospheric perspective and a deliberately open center.
        for layer,c in enumerate(((60,90,68),(47,76,56),(37,62,47))):
            for j in range(18):
                x=(j+.35*rng.random())/17
                y=.52+layer*.048+.012*rng.normal()
                ht=.26+layer*.065+rng.random()*.15
                if .41<x<.74 and layer==2: continue
                line([(x-.013,y),(x,y-.5*ht),(x+.021,y-ht)],c,4+3*layer)
                for a in (.76,.89,1):
                    oval(x+.011,y-ht*a,.043+layer*.012,.040+layer*.012,c)
        _ground(poly,rng,.51,[(57,78,55),(62,80,51),(71,82,52),(58,75,48)])
        def waterline(y):
            t = (y-.539)/.287
            xx = .621+.041*sin(t*7.2)-.21*t**3
            breadth = .011+.151*t*t
            return xx-breadth,xx+breadth
        ys = np.linspace(.539,.825,81)
        left = [(waterline(v)[0],v) for v in ys]
        right = [(waterline(v)[1],v) for v in ys]
        poly(left+right[::-1],(68,103,96))
        line([(x-.005*(y-.52),y) for x,y in left],(91,111,81),4)
        line(right,(79,110,102),3)
        for ym in np.linspace(.56,.814,14):
            x0,x1=waterline(ym)
            xc=(x0+x1)*.5+rng.uniform(-.14,.14)*(x1-x0)
            k=(x1-x0)*rng.uniform(.08,.27)
            line([(xc-k,ym),(xc+k,ym)],(108,136,119),1.7)
        def fern(x,y,k):
            for a in (-1.06,-.65,-.30,.15,.51,1.0):
                p=[(x+k*(a*(t**.8)),y-k*(t*(1.18-.42*t))*1.5)
                   for t in np.linspace(0,1,22)]
                line(p,(145,151,87),3)
                for i in range(3,21,2):
                    u,v=p[i];z=k*.27*(1-i/24)
                    for s in (-1,1):
                        poly([(u,v),(u+s*z*.65,v-z*.12),(u+s*z,v-z*.68),
                              (u+s*z*.33,v-z*.55)],(111+2*i,129+2*i,70))
        if n==74:
            for x,y,k in [(.13,.78,.139),(.34,.694,.078),(.86,.81,.15),(.976,.74,.104),(.53,.615,.057)]:
                fern(x,y,k)
        else:
            for x,y,k in [(.12,.78,.09),(.95,.81,.13),(.82,.72,.061)]:
                fern(x,y,k)
            for x,y,k in [(.355,.690,.14),(.813,.570,.069)]:
                oval(x,y+.04*k,k*.91,k*.095,(51,66,49))
                shade=(118,97,76); lit=(169,139,102)
                for u,v in [(-.56,0),(-.37,-.02),(.34,-.01),(.56,0)]:
                    poly([(x+k*u,y-.40*k),(x+k*(u+.14),y-.42*k),
                          (x+k*(u+.11),y+k*v),(x+k*(u-.035),y+k*v)],shade)
                poly([(x-.62*k,y-.67*k),(x-.24*k,y-.87*k),(x+.36*k,y-.86*k),
                      (x+.63*k,y-.73*k),(x+.55*k,y-.40*k),(x+.24*k,y-.31*k),
                      (x-.32*k,y-.33*k),(x-.63*k,y-.47*k)],lit)
                line([(x-.53*k,y-.64*k),(x-.24*k,y-.82*k),(x+.31*k,y-.82*k)],
                     (189,154,110),2.1)
                poly([(x+.45*k,y-.78*k),(x+.72*k,y-.78*k),(x+.91*k,y-.62*k),
                      (x+.74*k,y-.47*k),(x+.51*k,y-.48*k)],lit)
                oval(x+.59*k,y-.82*k,k*.078,k*.13,shade)
                oval(x+.742*k,y-.70*k,k*.031,k*.036,(48,42,34))
                line([(x-.61*k,y-.63*k),(x-.83*k,y-.56*k),(x-.96*k,y-.69*k)],shade,3)
    # Dedicated quiet caption band.
    d.rectangle((0,round(.825*h),w,h),fill=(10,19,25))
    line([(.045,.825),(.955,.825)], (130,158,159))
    title, note=INFO[n]
    d.text((.045*w,.85*h),title,font=font(max(12,w//34),True),fill=(245,244,236))
    d.text((.045*w,.916*h),note,font=font(max(8,w//59)),fill=(213,227,227))
    d.text((.955*w,.977*h),'Minh họa, không theo tỷ lệ',font=font(max(7,w//79)),
           fill=(170,197,198),anchor='rb')
    return im
