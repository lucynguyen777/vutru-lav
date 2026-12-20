"""Original procedural bird and theropod illustrations, not fossil measurements."""
from math import sin, cos, pi
import numpy as np

from engine.canvas import Stage, Prop, tone, font
from assets.whale_vt19_qa import shade, tube

LABELS={
    'SC075':'Đầm phá Jura minh họa · Không tái hiện một địa điểm hay thời điểm thật',
    'BIO021':'Dáng chân thú có lông kiểu dromaeosaurid · Không đại diện mọi loài',
    'BIO023':'Dáng chim cổ kiểu Confuciusornis · Màu lông và tư thế minh họa',
    'BIO024':'Dáng chim hiện đại tổng quát · Không phải một loài định danh',
    'BIO051':'Phục dựng Archaeopteryx · Màu lông và khả năng bay không suy ra từ hình',
}
# Separate body proportions: X is anterior-to-posterior, Y vertical, Z transverse.
# Stage units only, deliberately not a shared length scale.
PROFILES={
 21:[(-1.71,.84,.065,.094),(-1.53,.87,.102,.126),(-1.38,.92,.165,.148),
     (-1.20,.90,.18,.154),(-1.05,.76,.149,.123),(-.91,.52,.115,.108),
     (-.76,.37,.191,.173),(-.58,.23,.292,.24),(-.23,.10,.345,.279),
     (.13,.115,.37,.288),(.48,.16,.291,.23),(.70,.18,.181,.16),
     (.96,.23,.105,.084),(1.3,.27,.072,.066),(1.67,.32,.038,.038),(2.06,.39,.012,.013)],
 23:[(-1.18,.51,.055,.064),(-1.07,.61,.114,.108),(-.93,.66,.193,.165),
     (-.75,.61,.19,.153),(-.60,.43,.169,.153),(-.45,.21,.26,.219),
     (-.24,.12,.342,.271),(.09,.09,.361,.272),(.40,.09,.282,.216),
     (.66,.09,.143,.139),(.82,.09,.045,.054)],
 24:[(-1.25,.63,.045,.052),(-1.09,.74,.108,.105),(-.91,.75,.191,.163),
     (-.71,.62,.18,.151),(-.59,.42,.187,.15),(-.52,.24,.27,.215),
     (-.23,.12,.36,.29),(.09,.06,.344,.29),(.37,.06,.275,.223),(.66,.09,.142,.132),(.82,.10,.039,.051)],
 51:[(-1.55,.64,.055,.071),(-1.36,.69,.119,.103),(-1.21,.74,.166,.138),
     (-1.03,.70,.139,.134),(-.87,.54,.11,.104),(-.69,.32,.155,.16),
     (-.52,.19,.254,.204),(-.25,.13,.295,.248),(.05,.11,.296,.245),
     (.37,.13,.224,.196),(.60,.17,.12,.107),(.82,.20,.065,.071),
     (1.12,.24,.043,.042),(1.45,.27,.029,.027),(1.72,.29,.012,.013)]
}
PALETTE={21:((141,114,77),(184,149,102),(102,77,60)),
         23:((134,111,89),(182,154,113),(83,73,60)),
         24:((83,112,141),(152,183,201),(67,86,115)),
         51:((168,130,83),(205,170,113),(91,78,64))}
CAMS={21:((.15,1.30,5.40),(.12,.0,0),38),
      23:((-.25,1.53,5.18),(.20,-.03,0),36),
      24:((.05,1.20,4.67),(0,.10,0),34),
      51:((.04,1.56,5.25),(.12,.02,0),39)}


def feather(p, start, end, width, color, cross=(0,1,0), split=.49):
    """Asymmetric vanes, raised shaft, barbs in local world coordinates."""
    a,b=np.asarray(start),np.asarray(end)
    axis=b-a
    side=np.cross(axis,cross)
    if np.linalg.norm(side)<1e-8:
        side=np.cross(axis,(1,0,0))
    side/=np.linalg.norm(side)
    normal=np.cross(side,axis); normal/=np.linalg.norm(normal)
    mid=a+.55*axis+normal*.023
    shaft=a+.76*axis+normal*.009
    l1=a+.24*axis+side*width*.35
    l2=mid+side*width*(1+split*.25)
    l3=a+.81*axis+side*width*.49
    r1=a+.22*axis-side*width*.29
    r2=mid-side*width*(1-split*.35)
    r3=a+.82*axis-side*width*.36
    for pts,c in (([a,l1,l2,l3,b,shaft,mid],tone(color,1.01)),
                  ([a,mid,shaft,b,r3,r2,r1],tone(color,.73))):
        p.poly(pts,c)
    for i in range(3):
        t=.42+i*.12
        q=a+axis*t+normal*.024
        k=min((1-t)*3.0,t*3.2)*width
        for sign in (-1,1):
            v=q+axis*.10+side*sign*k*.80
            p.line([q,v],tone(color,.93 if sign>0 else .76),1)
    p.line([a,mid,shaft,b],tone(color,1.12),1)


def trunk(p,n):
    body,_,dark=PALETTE[n]
    mesh=[]
    profile=np.asarray(PROFILES[n],dtype=float)
    # Interpolate rings while keeping axial coordinates strictly monotonic.
    for i in range(len(profile)-1):
        prev=profile[max(0,i-1)]
        a,b=profile[i:i+2]
        nxt=profile[min(len(profile)-1,i+2)]
        for t in (0.,.33,.66):
            q=.5*((2*a)+(-prev+b)*t+(2*prev-5*a+4*b-nxt)*t*t+(-prev+3*a-3*b+nxt)*t*t*t)
            q[0]=a[0]+t*(b[0]-a[0])
            q[2:]=np.maximum(.008,q[2:])
            x,y,ry,rz=q
            sag=.02*sin(p.time*4+x*2) if x>.55 else 0
            mesh.append([(x,y+sag+ry*cos(a),rz*sin(a)) for a in np.linspace(0,2*pi,40,endpoint=False)])
    x,y,ry,rz=profile[-1]
    mesh.append([(x,y+ry*cos(a),rz*sin(a)) for a in np.linspace(0,2*pi,40,endpoint=False)])
    shade(p,mesh,body)
    # Exposed small contour plumes on the front surface, using the profile as the anchor.
    for x,y,ry,rz in PROFILES[n][5:10]:
        for j in range(5):
            a=.53+j*.19
            z=rz*sin(a)+.060
            y0=y+ry*cos(a)
            q=(x,y0,z)
            r=(x+.16,y0-.037,z+.019)
            feather(p,q,r,.027,tone(body,.99+.13*sin(j+x*4)**2),cross=(0,0,1))
    x,y,z={21:(-1.37,.971,.15),23:(-.96,.705,.167),24:(-.93,.803,.16),51:(-1.21,.78,.163)}[n]
    p.dot((x,y,z),.058,tone(dark,.43))
    p.dot((x-.012,y+.010,z+.045),.018,(237,211,151))
    p.dot((x-.020,y+.020,z+.055),.006,(251,242,205))
    if n in (21,51):
        tip=(-1.70,.83,.093) if n==21 else (-1.55,.62,.090)
        base=(-1.25,.826,.18) if n==21 else (-1.13,.64,.164)
        p.line([tip,((tip[0]+base[0])*.5,tip[1]-.004,base[2]*.91),base],tone(dark,.38),2)
        # Teeth are schematic marks, not a tooth count reconstruction.
        for i in range(5):
            t=.34+.106*i
            q=tuple(np.asarray(tip)*(1-t)+np.asarray(base)*t)
            p.poly([q,(q[0]+.023,q[1]+.031,q[2]),(q[0]+.044,q[1]+.002,q[2])],(226,217,187))
    else:
        # Distinct toothless conical beak; modern specimen has shorter bill.
        x0=-1.06 if n==23 else -1.08
        y0=.59 if n==23 else .70
        tip=(x0-(.37 if n==23 else .26),y0-.04,0)
        for s in (-1,1):
            a=(x0,y0+.066,.120*s); b=(x0,y0-.054,.115*s)
            p.poly([a,b,tip],tone((158,125,77),.93 if s>0 else .60))
            p.poly([a,tip,(x0,y0+.120,0)],tone((169,141,88),1.02 if s>0 else .78))
            p.line([tip,(x0,y0-.018,.078*s)],(55,50,42),1)


def wing(p,n,s):
    body,primary,dark=PALETTE[n]
    # A flexion change is only display animation, no claim of flight mechanics.
    off=.025*sin(p.time*4.7+(s>0)*.35)
    if n==21: # Small-length forelimbs with distinct fingers/claws.
        root=(-.67,.27,.168*s); elbow=(-.47,-.065,.33*s); wrist=(-.25,.03,.5*s)
        tube(p,[root,elbow,wrist],[.10,.052,.041],body)
        for i in range(3):
            q=(wrist[0]-.20-.035*i,wrist[1]-.035-.075*i,wrist[2]+s*.04*i)
            tube(p,[wrist,q,(q[0]-.09,q[1]-.06,q[2])],[.029,.020,.008],tone(dark,1.32),9)
        for i in range(9):
            t=i/8
            q=np.asarray(elbow)*(1-t)+np.asarray(wrist)*t
            feather(p,q,(q[0]+.42+.13*t,q[1]-.42+.12*t,q[2]+s*(.02+.12*t)),.055,tone(primary,.81+.1*sin(i)),cross=(0,0,1))
        return
    root=(-.52,.28,.185*s)
    if n==24: # Folded wing along the flank.
        elbow=(-.28,-.03,.29*s); wrist=(.27,.115,.31*s)
        for i in range(11):
            t=i/10
            a=(-.44+t*.66,.08+t*.15,.28*s)
            b=(.23+t*.75,-.16+t*.29,.24*s)
            feather(p,a,b,.068,tone(primary,.73+.10*sin(i*1.7)),cross=(0,0,1))
        for i in range(8):
            t=i/7
            feather(p,(-.47+t*.56,.25,.29*s),(-.03+t*.56,.025,.32*s),.07,tone(body,.94+.15*sin(i)**2),cross=(0,0,1))
        return
    # Spread forelimbs are anatomically different from the folded modern wing.
    elbow=(-.18,.19+(-.19 if s>0 else .36),.42*s)
    wrist=(-.32,.20+(-.38 if s>0 else .65)+off,.75*s)
    tube(p,[root,elbow,wrist],[.11,.064,.038],body,13)
    for i in range(11):
        t=i/10
        if i<5:
            q=np.asarray(root)*(1-i/5)+np.asarray(elbow)*(i/5)
        else:
            q=np.asarray(elbow)*(1-(i-5)/6)+np.asarray(wrist)*((i-5)/6)
        v=(q[0]+(.54+.39*sin(pi*t)),q[1]+(-.12-.27*t if s>0 else .25+.12*t),q[2]+s*(.12+.23*t))
        feather(p,q,v,.122 if n==51 else .126,tone(primary,.83+.18*sin(i*.9)**2),cross=(0,0,1))
    for i in range(8):
        t=i/7
        q=np.asarray(root)*(1-t)+np.asarray(wrist)*t
        feather(p,q,(q[0]+.31,q[1]+(-.13 if s>0 else .12),q[2]+s*.16),.083,tone(body,1.07+.14*sin(i)**2),cross=(0,0,1))
    # The early birds retain exposed separate hands; especially clear in Archaeopteryx.
    for i in range(3 if n==51 else 2):
        q=(wrist[0]-.10-.028*i,wrist[1]+.017,wrist[2]+s*(.083+.067*i))
        tube(p,[wrist,q,(q[0]-.061,q[1]-.047,q[2]+s*.014)],[.023,.016,.006],tone(dark,1.55),8)


def tail(p,n):
    body,primary,dark=PALETTE[n]
    if n in (21,51):
        for i in range(13):
            t=i/12
            x=.65+t*(1.16 if n==21 else 1.03)
            y=.17+.10*t
            for s in (-1,1):
                feather(p,(x,y,s*.039),(x+.22+.035*sin(t*pi),y+.009,s*(.12+.18*sin(pi*t))),.07,
                        tone(primary,.84+.16*sin(i*.8)**2),cross=(0,0,1))
        if n==21:
            # Long balancing tail continues beyond the display vanes.
            feather(p,(1.7,.30,.0),(2.26,.39,0),.07,dark)
    else:
        for i in range(9):
            t=(i-4)/4
            feather(p,(.58,.12,t*.05),(1.15,.07,t*(.29 if n==24 else .20)),.072,
                    tone(primary,.78+.18*(1-abs(t))))
        if n==23:
            # Two long ribbon-like feathers known in some specimens.
            # Do not imply that every Confuciusornis individual had these.
            for s in (-1,1):
                a=(.78,.10,s*.056); b=(1.99,-.07,s*.13)
                feather(p,a,b,.046,tone(dark,1.28))


def legs(p,n):
    body,_,dark=PALETTE[n]
    for s in (-1,1):
        if n==21:
            q=(.13,.12,s*.205); knee=(-.18,-.29,s*.24); ankle=(.14,-.73,s*.26); foot=(-.02,-.93,s*.27)
        else:
            q=(.03,.12,s*.19); knee=(-.21,-.26,s*.21); ankle=(.025,-.53,s*.245); foot=(-.01,-.68,s*.25)
        # Thick feathered proximal limb; narrow shank and scaly toe tips.
        tube(p,[q,knee,ankle,foot],[.125 if n==21 else .092,.084,.034,.026],body,14)
        for j in range(3):
            toe=(foot[0]-.17-.042*(1-abs(j-1)),foot[1]-.012,foot[2]+.073*(j-1))
            claw=(toe[0]-.068,toe[1]+(.036 if n==21 and j==1 else -.027),toe[2])
            tube(p,[foot,toe,claw],[.028,.020,.006],tone((168,133,87),.81),9)
        if n!=21:
            # Hallux is a rearward toe in this schematic posture.
            toe=(foot[0]+.13,foot[1]-.035,foot[2]+s*.018)
            tube(p,[foot,toe,(toe[0]+.04,toe[1]-.02,toe[2])],[.021,.016,.006],tone(dark,1.12),9)


def bird(p,n):
    tail(p,n)
    trunk(p,n)
    legs(p,n)
    wing(p,n,-1)
    wing(p,n,1)


BUILDS={n:(lambda p,n=n:bird(p,n)) for n in PROFILES}


def pedestal(stage,n):
    p=Prop(stage)
    floor=-.99 if n==21 else -.755
    # Oblong low platform and contact shadows keep the specimen from floating.
    for z in np.arange(-8.0,3.81,.30):
        for x in np.arange(-8.0,7.8,.28):
            c=tone((73,91,104),.69+.20*np.exp(-(x*x+z*z)/11)+.025*sin(x*2+z*3))
            p.poly([(x,floor-.038,z),(x+.28,floor-.038,z),(x+.28,floor-.038,z+.30),(x,floor-.038,z+.30)],c)
    for i in range(9):
        a=.97-i*.086
        pts=[(.04+a*.7*cos(t),floor-.035+.0007*i,.16+a*.32*sin(t)) for t in np.linspace(0,2*pi,40)]
        p.poly(pts,tone((61,75,87),.64-i*.022))
    stage.finish()


def portrait(n,size,time):
    eye,target,fov=CAMS[n]
    stage=Stage(size,eye=eye,target=target,fov=fov,seed=3610+n,backdrop='lab',time=time)
    pedestal(stage,n)
    bird(Prop(stage),n)
    stage.finish()
    if n==23 and stage.w>=640:
        stage.draw.text((stage.w*.055,stage.h*.045),'Một số mẫu có đôi lông đuôi dài',
                        font=font(max(10,stage.w//60),True),fill=(193,213,219))
    elif n==51 and stage.w>=640:
        stage.draw.text((stage.w*.055,stage.h*.075),'Đuôi xương dài · tay có vuốt · răng',
                        font=font(max(10,stage.w//60),True),fill=(193,213,219))
    return stage


def scene_stage(size,time,eye=None,target=(0,0,0),fov=None,up=(0,1,0),near=.08,far=180):
    return Stage(size,eye=(.03+.42*(time-.4),1.67,7.4) if eye is None else eye,
                 target=(0,.19,-.95) if eye is None else target,fov=fov or 42,
                 up=up,near=near,far=far,seed=3675,backdrop='land',time=time)


def fern(p,at,k,seed):
    x,y,z=at
    for j in range(8):
        a=j*2*pi/8+seed*.7
        v=np.array((cos(a),0,sin(a)))
        q=np.array((x,y,z))
        mid=[q+v*k*sin(t*1.31)+np.array((0,k*(.92*t-.28*t*t),0)) for t in np.linspace(0,1,19)]
        p.line(mid,(80,112,74),2)
        cross=np.array((-sin(a),0,cos(a)))
        for i in range(3,17,2):
            r=mid[i]; s=mid[i+2]-r
            wid=k*.12*sin(i*pi/19)
            for sign in (-1,1):
                end=r+cross*wid*sign+s*.75+np.array((0,.028*k,0))
                p.poly([r,end,mid[i+2]],tone((78,125,88),.75+.17*sin(i+j)**2))


def conifer(p, x,z,h,seed):
    y=-.72
    tube(p,[(x,y,z),(x+.03*h,y+h,z)],[h*.036,h*.012],(81,74,57),9)
    for j in range(5):
        u=.32+j*.14
        Y=y+h*u
        R=h*(.23-.032*j)
        for t in np.linspace(0,2*pi,8,endpoint=False):
            r=(x+R*cos(t),Y-.14*h,z+R*sin(t))
            m=(x+.55*R*cos(t+.35),Y+.11*h,z+.5*R*sin(t+.35))
            p.poly([(x,Y+h*.16,z),r,m],tone((61,97,74),.56+.35*sin(t+seed)**2))
            p.line([(x,Y,z),r],(63,88,63),1)


def populate(stage):
    p=Prop(stage)
    # Background silhouettes and the lagoon are distinct depth layers.
    for j in range(3):
        z=-16+2.9*j
        ridge=[(x,.04+j*.12+.36*sin(x*.55+j)+.13*sin(x*1.7-j),z) for x in np.linspace(-30,30,87)]
        p.poly([(-30,-1.2,z),*ridge,(30,-1.2,z)],tone((57,92,94),.62+j*.19))
    for z in np.linspace(-10.4,3.5,42):
        for x in np.linspace(-12,12,49):
            # Gentle curved bank separates a pale carbonate shore from blue lagoon.
            shore=-1.05+1.15*sin(x*.5)
            island=any(((x-cx)/3.2)**2+((z+6.8)/1.35)**2<1 for cx in (-6.5,0,6.5))
            if z<shore and not island:
                col=tone((65,133,139),.81+.07*sin(x*2.5+z*1.4))
            else:
                col=tone((153,130,93),.77+.21*sin(.55*x+z*.73)**2)
            p.poly([(x,-.78,z),(x+.505,-.78,z),(x+.505,-.78,z+.35),(x,-.78,z+.35)],col)
    for i in range(40):
        x=-8+i*.42
        z=-2.3-(i%5)*.64
        p.line([(x,-.775,z),(x+.22+.13*sin(i),-.775,z)],(120,165,159),1)
    # Distant islands rise above the lagoon behind the bank.
    for i in range(3):
        x=-6.5+6.5*i; z=-6.8
        ridge=[(x+3.2*cos(t),-.77,z+1.3*sin(t)) for t in np.linspace(0,2*pi,41)]
        p.poly(ridge,(102,117,86))
    for i in range(10):
        x=-7.6+1.7*i; z=-6.8+.31*sin(i)
        conifer(p,x,z,2.2+.46*sin(i*1.9),i)
    for j in range(10):
        x=(-5.0+j*.52) if j<5 else (2.7+(j-5)*.64)
        fern(p,(x,-.77,1.29+.50*sin(j*2)),.92+.36*sin(j)**2,j)
    stage.finish()
    # A low exposed limb is a compositional prop, not a life-history claim.
    branch=[(-1.8,-.65,.1),(-.50,-.64,.13),(.90,-.64,.14),(2.09,-.69,.17)]
    tube(p,branch,[.15,.11,.085,.025],(102,83,54),20)
    bird(Prop(stage,(.05,.085,.13),.99),51)
    stage.finish()
    return stage
