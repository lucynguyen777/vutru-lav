"""Educational Ediacaran form models and Devonian fossil comparison; no real specimen likeness."""
from math import cos, sin, pi, sqrt

import numpy as np

from engine.canvas import Stage, Prop, font, tone

LABELS={
    'BIO010':'Dáng phục dựng · Màu, độ dày và dáng khi sống không chắc chắn',
    'BIO011':'Dáng phục dựng · Dáng lá không đồng nghĩa là thực vật',
    'BIO012':'Dáng phục dựng · Không khẳng định có vỏ khoáng hoặc thuộc ngành thân mềm',
    'GEO012':'Hóa thạch minh họa Devon · Không cùng thời với sinh vật Ediacara',
    'SC032':'Tổng hợp đáy biển Ediacara · Không khẳng định các loài cùng địa điểm',
}
AQUA=(102,183,177)
MAUVE=(163,127,153)
SAND=(164,131,106)
PALE=(227,207,169)
ACANTHOSTEGA_DIGITS=8
WATER=(125,199,204)


def group(p,at,scale=1):
    return Prop(p.stage,p.point(at),p.scale*scale)


def bottom(p):
    for xa in np.linspace(-8,7,16):
        for za in np.linspace(-7,3,18):
            k=4*sin(xa*.26+za*.56)
            p.poly([(xa,-.82,za),(xa+1.012,-.82,za),(xa+1.012,-.82,za+.61),(xa,-.82,za+.61)],
                   tone((78,103,102),.85+.015*k))
    rng=np.random.default_rng(2332)
    for j in range(110):
        x,z=rng.uniform((-5.3,-5),(5.4,2.8))
        p.line([(x,-.817,z),(x+rng.uniform(.025,.15),-.816,z+.027)],(101,135,127),1)
    for j in range(7):
        q=-5.5+j*1.47
        p.poly([(q,1.46,-4.85),(q+.18,1.30,-4.85),(q+1.31,-.80,-4.85),(q+1.07,-.80,-4.85)],
               (26,57+j,75+j))
    for j in range(62):
        x,z=rng.uniform((-5.3,-5),(5.4,2.60))
        y=rng.uniform(-.68,1.34)
        p.dot((x,y,z),rng.uniform(.005,.012),(104,159,157))


def low_shape(p, rings, colors):
    for a,b in zip(rings,rings[1:]):
        for j in range(len(a)):
            k=(j+1)%len(a)
            phase=2*pi*j/len(a)
            p.poly([a[j],a[k],b[k],b[j]],tone(colors,.87+.28*sin(phase+.38)+.085*cos(phase*2)))


def dickinsonia(p):
    # Fine, gently curved units meeting at a longitudinal midline.
    def shell_height(x,z):
        return .016+.132*max(0,1-(x/1.30)**2-(z/.81)**2)
    n=56
    radii=np.linspace(.04,1,13)
    outline=[]
    for r in radii:
        wave=[]
        for j in range(n):
            a=2*pi*j/n
            xx=1.30*r*cos(a)
            zz=r*.81*sin(a)*(.84-.21*cos(a))
            wave.append((xx,shell_height(xx,zz),zz))
        outline.append(wave)
    low_shape(p,outline,MAUVE)
    p.poly(outline[0],MAUVE)
    p.line([*outline[-1],outline[-1][0]],tone(MAUVE,.70),2)
    for ind,x in enumerate(np.linspace(-1.22,1.16,33)):
        for side in (-1,1):
            zlim=.81*sqrt(max(0,1-(x/1.30)**2))*(.84-.21*x/1.30)
            shift=(.008 if side==1 else -.008)
            branch=[]
            for q in np.linspace(.012,.970,18):
                z=side*zlim*q
                # Ribs arc gently outward; not a count for a particular specimen.
                xx=x+.135*q*q*(1-abs(x)/1.30)+shift
                branch.append((xx,shell_height(xx,z)+.0095,z))
            c=tone((216,168,189),.89+(.12 if ind%3!=1 else .0))
            p.line(branch,c,max(1,p.stage.w//620))
    p.line([(x,shell_height(x,0)+.015,0) for x in np.linspace(-1.25,1.23,55)],
           tone((221,179,195),.83),max(1,p.stage.w//740))


def charnia(p):
    # A basal stem attaches a holdfast. The frond itself has overlapping nested branches,
    # not a central stalk running all the way to the tip.
    root=-.74
    radii=[.05,.10,.19,.245]
    r0=[[(r*cos(a),root+.053*(1-r/.26),.79*r*sin(a)) for a in np.linspace(0,2*pi,42,endpoint=False)] for r in radii]
    low_shape(p,r0,AQUA)
    p.line([(0,root+.028,0),(.035,-.56,0),(.042,-.469,.019)],(141,194,172),max(2,p.stage.w//300))
    for idx in range(19):
        u=idx/19
        yy=-.48+u*1.86
        bend=.035+.25*u*u
        spread=(.145+.55*sin(pi*(u*.84+.11)))*(1-.67*u)
        for side in (-1,1):
            dy=.057 if side<0 else 0
            a=np.array((bend,yy+dy,0.02*side))
            b=np.array((bend+side*spread*.98,yy+.19+.035*sin(4*u)+dy,.06*side))
            mid=(a+b)/2
            widths=.082*(1-.59*u)
            # Repeated smaller branches interlock into the network of each major branch.
            for j in range(9):
                q=.075+.099*j
                base=a+(b-a)*q
                tip=base+(b-a)*.178+np.array((-side*.026,widths*(1-.49*q),.022))
                low=base+np.array((side*.03,-widths*.50,0))
                color=tone(AQUA,.78+.29*q+.12*sin(idx*.44+j*.88))
                p.poly([a+(b-a)*(q-.06),base,tip,low],color,tone(AQUA,.73))
                for k in range(3):
                    v=.19+k*.21
                    q0=base+(tip-base)*v; q1=q0+np.array((side*.043*(1-.29*v),-.008,.002))
                    p.line([q0,q1],tone((150,208,187),.78+.09*(k%2)),1)
            p.line([a+(b-a)*.065,mid,b],tone((139,187,167),1.09),1)
    p.poly([(.235,1.161,.01),(.318,1.46,.03),(.365,1.273,.04)],tone(AQUA,.88))


def kimberella(p):
    # A low oval/kite-shaped outline with a pronounced, imprecise margin.
    # Do not interpret it as a fossilized hard shell or add modern snail anatomy.
    def point(f,a):
        x=f*1.28*cos(a)
        z=f*.62*sin(a)*(.87-.21*cos(a))*(1+.024*sin(15*a))
        y=.017+.295*(max(0,1-f**2))**1.17*(1-.17*cos(a))
        return (x,y,z)
    nn=64
    rings=[[point(f,a) for a in np.linspace(0,2*pi,nn,endpoint=False)] for f in np.linspace(.048,1,16)]
    low_shape(p,rings,SAND)
    p.poly(rings[0],SAND)
    for f,c,lw in ((1,(139,106,88),2),(.92,(197,164,130),2),(.73,(182,147,113),1)):
        outer=[point(f,a) for a in np.linspace(0,2*pi,61)]
        p.line([(x,y+.0028,z) for x,y,z in outer],c,lw)
    for j in range(36):
        a=2*pi*j/36
        u,v=point(.94,a),point(.83,a+.017)
        p.line([tuple(np.add(u,(0,.010,0))),tuple(np.add(v,(0,.010,0)))],(146,111,88))
    center=[point(f,pi) for f in np.linspace(.06,.75,38)]
    p.line([(x,y+.012,z) for x,y,z in center],(175,141,110))


def bone(p,a,b,thick=6):
    p.line([a,b],(179,153,111),thick)
    p.line([(x,y+.016,z) for x,y,z in (a,b)],PALE,max(1,thick//3))
    for x,y,z in (a,b):
        p.dot((x,y+.008,z),.0078*thick,PALE)


def slab(p,x):
    p.box((x,-.33,-.12),(2.29,.21,1.64),(92,81,71))
    for aa in np.linspace(-1.135,.97,14):
        for z in np.linspace(-.921,.620,12):
            p.poly([(x+aa,-.201,z),(x+aa+.166,-.201,z),
                    (x+aa+.166,-.201,z+.145),(x+aa,-.201,z+.145)],(112,98,83))
    for s in (-1,1):
        p.line([(x-1.13,-.177,s*.73-.12),(x+1.13,-.177,s*.73-.12)],(183,158,136),2)
    rng=np.random.default_rng(int(x*150+422))
    for j in range(107):
        a,b=rng.uniform((-1.079,-.782),(1.08,.55))
        p.line([(x+a,-.181,b),(x+a+.037,-.181,b+.021)],tone((151,133,110),.76+.45*rng.random()))


def fossil_comparison(p):
    # Same GEO code retains its fish/limb remit; explicitly Devonian.
    for x in (-1.31,1.31):
        slab(p,x)
    def to_tile(cx,point):
        x,z=point
        return (cx+x,-.153,z)
    def chain(cx,points,w=6):
        a=[to_tile(cx,pt) for pt in points]
        for u,v in zip(a,a[1:]):
            bone(p,u,v,w)
    # Finned form: flattened skull edge plus proximal robust elements and distal fin rays.
    x=-1.31
    skull=[(-.92,-.23),(-.73,-.42),(-.46,-.38),(-.32,-.18),(-.40,.082),(-.68,.124),(-.89,.035)]
    for j,a in enumerate(skull):
        b=skull[(j+1)%len(skull)]
        p.poly([to_tile(x,a),to_tile(x,b),to_tile(x,(-.62,-.14))],tone((176,153,116),.89+.08*cos(j)))
    p.line([to_tile(x,a) for a in [*skull,skull[0]]],(197,171,132),1)
    p.dot(to_tile(x,(-.55,-.25)),.048,(81,70,61))
    chain(x,[(-.49,.06),(-.25,.195),(.02,.18),(.30,.113)],9)
    chain(x,[(-.08,.181),(.13,.35),(.38,.29)],6)
    for j in range(10):
        z=-.14+j*.061
        chain(x,[(.29,.11+.016*j),(.55,z+.026),(.84,z)],2)
    # Acanthostega early limb: eight visible digits counted in the educational display.
    x=1.31
    chain(x,[(-.86,-.43),(-.50,-.16),(-.16,.11)],10)
    chain(x,[(-.48,-.16),(-.18,-.07),(.06,.115)],8)
    for j in range(ACANTHOSTEGA_DIGITS):
        s=(j-3.5)/3.5
        root=(.07+.033*j,.109+.04*s)
        bend=(.48-.10*s*s,.095+.24*s)
        end=(.88-.14*s*s,.093+.43*s)
        chain(x,[root,bend,end],4)


BUILDS={10:dickinsonia,11:charnia,12:kimberella}
CAMS={
    10:((.73,3.56,3.39),(0,.01,0),34,'water'),
    11:((.95,1.19,5.08),(.14,.28,0),40,'water'),
    12:((.98,2.33,3.74),(0,.03,0),34,'water'),
    112:((1.22,3.80,5.14),(0,-.24,-.06),38,'lab'),
}


def plate(key,size,time):
    n=112 if key=='GEO012' else int(key[3:])
    eye,target,fov,bg=CAMS[n]
    x,y,z=eye
    a=(time-.40)*.42
    eye=(x*cos(a)+z*sin(a),y,z*cos(a)-x*sin(a))
    stage=Stage(size,eye=eye,target=target,fov=fov,seed=2330+n,backdrop=bg,time=time)
    p=Prop(stage)
    if n==112:
        fossil_comparison(p)
        stage.finish()
        if stage.w>=550:
            for x,s in ((.27,'Tiktaalik · vây thùy'),(.73,'Acanthostega · chi 8 ngón')):
                stage.draw.text((stage.w*x,stage.h*.685),s,font=font(max(11,stage.w//57),True),fill=PALE,anchor='mm')
    elif n==11:
        bottom(p); stage.finish(); charnia(p); stage.finish()
    else:
        bottom(Prop(stage,(0,.745,0),.99)); stage.finish(); BUILDS[n](p); stage.finish()
    return stage


def scene_stage(size,time,eye=None,target=(0,0,0),fov=None,up=(0,1,0),near=.08,far=180):
    default=(2.1+.86*(time-.4),2.89,6.3)
    return Stage(size,eye=default if eye is None else eye,target=(0,-.30,-.47) if eye is None else target,
                 fov=fov or 41,up=up,near=near,far=far,seed=2332,backdrop='water',time=time)


def populate(stage):
    p=Prop(stage)
    bottom(p)
    stage.finish()
    for x,z,scale in ((-.93,-1.56,.76),(-2.00,-2.01,.49),(1.52,-1.90,.60),(.46,-2.6,.42)):
        charnia(group(p,(x,-.821+.74*scale,z),scale))
    for x,z,scale in ((-.96,.34,.81),(1.57,-1.64,.35),(.60,-1.23,.43)):
        dickinsonia(group(p,(x,-.803,z),scale))
    for x,z,scale in ((1.09,.40,.66),(-1.95,-.86,.36)):
        kimberella(group(p,(x,-.795,z),scale))
    stage.finish()
    if stage.w>=640:
        labeler=stage.draw
        for x,y,z,s,dx,dy in [(-1.0,-.61,.33,'Dickinsonia',-.10,.04),(1.10,-.56,.39,'Kimberella',.068,.018),
                               (-.93,.69,-1.56,'Charnia',-.086,-.075)]:
            u,v,_=stage.project((x,y,z))
            end=(u+dx*stage.w,v+dy*stage.h)
            labeler.line((u,v,*end),fill=(163,209,199),width=1)
            labeler.text(end,s,font=font(max(11,stage.w//61),True),fill=(184,222,218),
                         anchor=('rm' if dx<0 else 'lm'))
    return stage
