"""Original CPU illustrations of Devonian animal form; not a reconstruction of locomotion."""
from math import cos, sin, pi
import numpy as np

from engine.canvas import Stage, Prop, font, tone
from assets.whale_vt19_qa import shade,tube,fin_mesh

LABELS={
   'BIO014':'Phục dựng Tiktaalik · Vây có tia, không phải bàn tay có ngón',
   'BIO015':'Dáng cá vây tay minh họa · Không đại diện mọi loài cá vây thùy',
   'BIO016':'Dáng tham chiếu Acanthostega · Tư thế và màu da chỉ minh họa',
   'SC033':'Cảnh ghép Devon · Không khẳng định hai dạng sống cùng lúc, cùng nơi',
}
LIMB_DIGITS=8
FISH=(118,155,170)
TIK=(152,161,111)
ACAN=(170,129,91)
TIK_PROFILE=[
  (-1.93,.04,.055,.176),(-1.755,.082,.094,.277),(-1.51,.100,.135,.347),
  (-1.12,.121,.158,.304),(-.95,.096,.169,.23),(-.70,.062,.235,.238),
  (-.38,.041,.28,.241),(.02,.052,.289,.233),(.39,.071,.255,.196),
  (.78,.089,.204,.149),(1.09,.073,.138,.113),(1.40,.048,.074,.071),
  (1.65,.044,.046,.045),(1.86,.044,.027,.027)]
FISH_PROFILE=[
  (-1.80,.064,.088,.087),(-1.63,.11,.18,.178),(-1.41,.102,.297,.229),
  (-1.13,.087,.397,.276),(-.74,.070,.466,.315),(-.30,.046,.468,.322),
  (.10,.028,.403,.283),(.48,.058,.304,.237),(.80,.075,.211,.180),
  (1.09,.102,.140,.116),(1.37,.113,.088,.067),(1.52,.111,.054,.05)]
ACAN_PROFILE=[
  (-1.67,.10,.065,.132),(-1.47,.11,.133,.231),(-1.25,.134,.172,.266),
  (-1.03,.113,.206,.248),(-.80,.061,.222,.223),(-.45,.013,.28,.245),
  (-.02,.00,.29,.255),(.39,.055,.249,.229),(.72,.098,.196,.165),
  (1.0,.115,.153,.132),(1.26,.102,.100,.086),(1.54,.083,.059,.053),
  (1.76,.087,.034,.025),(1.95,.103,.019,.016)]


def tail_displacement(x,t,amp):
    """Gentle lateral curve for presentation, not fossil gait or hydrodynamics."""
    u=max(0,(x+.03)/2.38)
    return amp*u*u*sin(x*3.11-t*5.75)


def trunk(p, profile, color, bend):
    s=p.time
    rings=[]
    for x,y,r,w in profile:
        z=tail_displacement(x,s,bend)
        rings.append([(x,y+r*cos(a),z+w*sin(a)) for a in np.linspace(0,2*pi,26,endpoint=False)])
    shade(p,rings,color)
    return bend


def eye_and_mouth(p,kind):
    axes={
      'tik':(( -1.52,.202,.298),[(-1.918,.007,.146),(-1.69,-.017,.280),(-1.46,-.016,.316),(-1.16,-.010,.281)]),
      'fish':((-1.553,.189,.189),[(-1.795,.042,.097),(-1.64,-.015,.187),(-1.49,-.049,.224)]),
      'acan':((-1.291,.233,.226),[(-1.659,.058,.128),(-1.487,.022,.239),(-1.20,.016,.256)]),
    }
    q,line=axes[kind]
    x,y,z=q
    p.dot(q,.055 if kind=='fish' else .039,(54,61,39))
    p.dot((x-.009,y+.008,z+.045),.019 if kind=='fish' else .014,(222,210,149))
    p.line(line,(47,58,47),max(1,p.stage.w//670))
    if kind=='fish':
        p.line([(-1.17,.350,.24),(-1.030,.18,.273),(-1.013,-.091,.249),(-1.126,-.183,.217)],(85,108,120),2)


def ganoid_marks(p, profile, color):
    for j in range(20):
        x=-.93+j*.109
        center=float(np.interp(x,[v[0] for v in profile],[v[1] for v in profile]))
        width=float(np.interp(x,[v[0] for v in profile],[v[3] for v in profile]))
        vertical=float(np.interp(x,[v[0] for v in profile],[v[2] for v in profile]))
        for row,angle in enumerate((.55,.77,1.03,1.29,1.53,1.72,1.92)):
            z=tail_displacement(x,p.time,.16)+width*sin(angle)
            yy=center+vertical*cos(angle)
            x0=x+.035*(row%2)
            p.line([(x0-.03,yy-.031,z+.015),(x0,yy,z+.012),(x0+.040,yy-.026,z+.012)],tone(color,.93),1)


def lobe_fin(p,x,z,side,color,large=True):
    z0=side*z
    d=1 if large else .71
    roll=.027*sin(p.time*5.5+(0 if side>0 else pi)+x*2)
    a=(x,-.051,z0); b=(x+.15*d,-.17+roll,side*(z+.153*d)); c=(x+.38*d,-.221+roll,side*(z+.38*d))
    tube(p,[a,b,c],[.106*d,.083*d,.036*d],color,12)
    edge=[(x+.19*d,-.155+roll,side*(z+.21*d)),(x+.66*d,-.205+roll,side*(z+.28*d)),
          (x+.83*d,-.277+roll,side*(z+.45*d)),(x+.58*d,-.301+roll,side*(z+.56*d)),
          (x+.27*d,-.255+roll,side*(z+.48*d))]
    fin_mesh(p,edge,c,color)
    for i in range(7):
        t=i/6
        dest=(x+(.30+.50*t)*d,-.251-.048*sin(pi*t)+roll,side*(z+(.46+.095*sin(pi*t))*d))
        p.line([c,dest],tone(color,1.24),1)


def taper_fin(p,base,upper,trail,col):
    a=(base[0],base[1],base[2]); b=(upper[0],upper[1],upper[2]); c=(trail[0],trail[1],trail[2])
    mid=tuple(np.asarray(a)*.31+np.asarray(b)*.34+np.asarray(c)*.35+(0,0,.018))
    fin_mesh(p,[a,b,c],mid,col)
    for k in range(6):
        u=k/6
        dest=tuple(np.asarray(b)*(1-u)+np.asarray(c)*u)
        p.line([a,dest],tone(col,1.14))


def tiktaalik(p):
    bend=.16
    trunk(p,TIK_PROFILE,TIK,bend)
    for s in (-1,1):
        for x,r,big in ((-.74,.231,True),(.55,.165,False)):
            lobe_fin(p,x,r,s,TIK,big)
    for x,y,dx,dy in ((.46,.262,.56,.185),(.84,.184,.47,.16)):
        taper_fin(p,(x,y,tail_displacement(x,p.time,bend)),(x+dx*.46,y+dy,.018),(x+dx,y-.019,0),TIK)
    z=tail_displacement(1.86,p.time,bend)
    taper_fin(p,(1.42,.051,z*.64),(1.96,.281,z),(2.10,.069,z),TIK)
    taper_fin(p,(1.42,.045,z*.64),(2.05,-.184,z),(2.10,.069,z),TIK)
    ganoid_marks(p,TIK_PROFILE,TIK)
    eye_and_mouth(p,'tik')


def lobe_fish(p):
    bend=.23
    trunk(p,FISH_PROFILE,FISH,bend)
    for s in (-1,1):
        lobe_fin(p,-.75,.29,s,FISH,True)
        lobe_fin(p,.29,.21,s,FISH,False)
    taper_fin(p,(-.64,.489,0),(-.28,.923,.015),(.23,.370,.018),FISH)
    taper_fin(p,(.19,.382,0),(.61,.569,.013),(.94,.234,.029),FISH)
    taper_fin(p,(.69,-.16,.042),(.94,-.37,.052),(1.17,.009,.072),FISH)
    # Three distal lobes identify the coelacanth-like exemplar; not typical for all Sarcopterygii.
    z=tail_displacement(1.64,p.time,bend)
    edge=[(1.31,.123,z*.71),(1.96,.64,z),(2.09,.528,z+.017),(1.94,.233,z),
          (2.31,.112,z+.033),(1.97,.008,z),(2.10,-.28,z),(1.99,-.38,z),(1.31,.063,z*.71)]
    fin_mesh(p,edge,(1.71,.112,z+.038),FISH)
    for j,dest in enumerate(edge[1:-1]):
        p.line([(1.34,.096,z*.75),dest],tone(FISH,1.19),1)
    for i in range(35):
        x=-.96+i*.06
        a=(i%7)*.199+.74
        width=max(.03,.318-.150*(x+.40)**2)
        p.dot((x,.056+.344*cos(a),width*sin(a)+.015),.014,(168,175,173))
    eye_and_mouth(p,'fish')


def digits(p,end,side,xspread,color):
    x,y,z=end
    start=[]
    ends=[]
    for j in range(LIMB_DIGITS):
        f=j/float(LIMB_DIGITS-1)
        a=(x+(.095*f-.087)*xspread,y, z+side*.056*f)
        b=(x+(-.22+.39*f)*xspread,y-.022+.026*cos(f*pi),z+side*(.215-.123*abs(f-.33)))
        mid=tuple(np.asarray(a)*.45+np.asarray(b)*.55+(0,.026,0))
        tube(p,[a,mid,b],[.025,.015,.009],color,8)
        start.append(a); ends.append(b)
    p.poly([*start,*ends[::-1]],tone(color,.77),tone(color,.65))


def early_tetrapod(p):
    bend=.27
    trunk(p,ACAN_PROFILE,ACAN,bend)
    for side in (-1,1):
        for i,(x,depth) in enumerate(((-.78,.219),(.55,.209))):
            phase=p.time*4.90+pi*(i+(1 if side>0 else 0))
            f=.045*sin(phase)
            a=(x,-.054,side*depth)
            b=(x+.09+f,-.233,side*(depth+.165))
            end=(x+.060+f,-.283+.025*cos(phase),side*(depth+.303))
            tube(p,[a,b,end],[.113,.083,.062],ACAN,12)
            digits(p,end,side,1 if i==0 else 1.12,ACAN)
    z=tail_displacement(1.65,p.time,bend)
    # Continuous tail fin, tapering around the axial end rather than two separate lobes.
    tail_edge=[(.64,.235,.034),(.98,.326,z*.28),(1.41,.417,z*.55),
               (1.79,.278,z*.85),(2.075,.136,z),(1.85,-.099,z*.88),
               (1.58,-.163,z*.68),(1.23,-.112,z*.35),(.75,-.070,.043)]
    fin_mesh(p,tail_edge,(1.42,.098,z*.69),tone(ACAN,.95))
    for j,point in enumerate(tail_edge[1:-1]):
        q=(.91+.074*j,.095,z*.49)
        p.line([q,point],tone(ACAN,1.10),1)
    eye_and_mouth(p,'acan')


BUILDS={14:tiktaalik,15:lobe_fish,16:early_tetrapod}
CAMS={
  14:((-.31,2.11,5.90),(0,-.09,.03),37,'water'),
  15:((.39,1.31,6.04),(0,.13,.01),36,'water'),
  16:((.53,2.88,5.64),(0,-.03,.05),38,'water'),
}


def bed(p,large=False):
    for xa in np.linspace(-9,8,18):
        for za in np.linspace(-6.94,2.73,15):
            c=tone((100,113,91),.90+.05*sin(.83*xa)+.034*sin(.75*za))
            p.poly([(xa,-.767,za),(xa+1.012,-.767,za),
                    (xa+1.012,-.767,za+.707),(xa,-.767,za+.707)],c)
    rng=np.random.default_rng(291)
    for j in range(105 if large else 50):
        x,z=rng.uniform((-5.3,-4.55),(5.3,2.54))
        l=rng.uniform(.015,.10)
        if j%4==0:
            p.poly([(x-l,-.763,z),(x+.030,-.742,z+l*.43),(x+l,-.763,z),(x+.03,-.759,z-l*.55)],(147,149,114))
        else:
            p.line([(x,-.761,z),(x+l,-.761,z+.012)],(151,158,118),1)
    for j in range(3):
        z=-7.6+.75*j
        ridge=[(x,-.74+.44*sin(j*.78+x*.71)+.11*sin(x*2.7),z) for x in np.linspace(-13,13,61)]
        p.poly([(-13,-1.59,z),*ridge,(13,-1.66,z)],tone((91,106,92),.69+.12*j))
    for j in range(12):
        x=-4.4+j*.82
        p.poly([(x,1.39,-5.22),(x+.153,1.39,-5.22),(x+.72,-.72,-5.22),(x+.58,-.72,-5.22)],
               (27,59+j,74+j))


def single_plate(n,size,time):
    eye,target,fov,bg=CAMS[n]
    stage=Stage(size,eye=eye,target=target,fov=fov,seed=2910+n,backdrop=bg,time=time)
    p=Prop(stage)
    bed(p); stage.finish()
    BUILDS[n](p); stage.finish()
    if n==16 and stage.w>=640:
        stage.draw.text((stage.w*.05,stage.h*.085),'Acanthostega: hóa thạch chi trước có 8 ngón',
                        font=font(max(11,stage.w//55),True),fill=(191,221,210))
    return stage


def dune_plant(p, at, size):
    # Geometric marginal debris/axes only, not a claim of a modern grass bed.
    x,y,z=at
    for j in range(6):
        h=size*(.41+.085*(j%4))
        a=.45*sin(j*1.24)
        c=(x+.27*a,y+h*.58,z+.12*sin(j))
        q=(x+h*a,y+h,z+.24*sin(j))
        p.line([(x,y,z),c,q],tone((130,157,104),.72+.16*sin(j)),2)
        for k in (.34,.67):
            u=tuple(np.asarray(c)*(1-k)+np.asarray(q)*k)
            p.line([u,(u[0]+.12*sin(j),u[1]+.12*h,u[2]+.05*cos(j))],(126,156,110),1)


def scene_stage(size,time,eye=None,target=(0,0,0),fov=None,up=(0,1,0),near=.08,far=180):
    default=(1.18+.58*(time-.4),2.35,6.94)
    return Stage(size,eye=default if eye is None else eye,target=(0,-.32,-.65) if eye is None else target,
                 fov=fov or 41,up=up,near=near,far=far,seed=2933,backdrop='water',time=time)


def populate(stage):
    p=Prop(stage)
    bed(p,True)
    for i in range(14):
        x=-4.50+i*.63
        z=-2.2-.61*cos(i*1.82)
        dune_plant(p,(x,-.73,z),.51+.31*sin(i*1.18)**2)
    stage.finish()
    tiktaalik(Prop(stage,(-.88,-.285,.47),.73))
    early_tetrapod(Prop(stage,(1.30,-.04,-1.31),.65))
    stage.finish()
    if stage.w>=650:
        for a,text,dx,dy in (((-1.38,-.13,.58),'Tiktaalik',-.088,-.094),((1.51,.09,-1.32),'Acanthostega',.106,-.105)):
            u,v,_=stage.project(a)
            corner=(u+dx*stage.w,v+dy*stage.h)
            stage.draw.line((u,v,*corner),fill=(161,215,203),width=1)
            stage.draw.text(corner,text,font=font(max(12,stage.w//59),True),
                            fill=(187,227,219),anchor='mm')
    return stage
