"""Original teaching graphics of hominin diversity; schematic anatomy, not fossil scans."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from engine.canvas import font

LABELS={
 'BIO025':'Nhánh họ hàng minh họa · Không khẳng định chuỗi tổ tiên trực tiếp',
 'BIO056':'Ví dụ A. afarensis · Sọ minh họa, không đại diện mọi loài Australopithecus',
 'BIO057':'H. habilis · Sọ minh họa, không phải mẫu hóa thạch hoặc phục dựng mô mềm',
 'BIO058':'H. erectus · Sọ minh họa, có biến thiên giữa quần thể',
 'BIO059':'H. neanderthalensis · Sọ minh họa, không đại diện mọi cá thể',
 'BIO060':'H. sapiens · Sọ người hiện đại minh họa, không đại diện mọi biến thể',
 'SC036':'Hồ sơ hóa thạch theo thời gian · Không phải thang tiến bộ hay chuỗi tổ tiên',
 'SC078':'Hai sinh cảnh cách điệu · Không tái dựng một địa điểm hoặc niên đại cụ thể',
}
NAMES={56:'A. afarensis',57:'H. habilis',58:'H. erectus',59:'H. neanderthalensis',60:'H. sapiens'}
AGES={56:(3.85,2.95),57:(2.4,1.4),58:(1.89,.11),59:(.4,.04),60:(.3,0)}
# Each profile comprises independently authored points in local display
# coordinates. These are not dimensions/measurements, and the panels
# deliberately use equal display size rather than comparative skull size.
# cranium travels clockwise from posteroinferior vault to the glabella,
# maxilla and zygomatic arch. The separate mandible includes ascending ramus.
PROFILES={
56:((.16,.43),(.15,.30),(.21,.19),(.33,.14),(.46,.16),(.55,.23),(.62,.33),(.71,.39),(.72,.44),(.69,.48),(.74,.54),(.77,.61),(.86,.65),(.86,.73),(.77,.76),(.65,.72),(.55,.64),(.43,.62),(.32,.63),(.23,.55)),
57:((.12,.43),(.11,.29),(.20,.16),(.33,.11),(.47,.12),(.57,.20),(.65,.31),(.72,.38),(.72,.44),(.69,.49),(.75,.56),(.77,.62),(.82,.67),(.81,.74),(.72,.76),(.60,.72),(.53,.64),(.41,.62),(.29,.62),(.19,.55)),
58:((.09,.44),(.08,.30),(.17,.19),(.32,.13),(.47,.13),(.59,.18),(.65,.25),(.74,.34),(.78,.38),(.76,.43),(.72,.47),(.76,.52),(.78,.63),(.79,.69),(.78,.73),(.67,.75),(.58,.71),(.51,.62),(.39,.60),(.25,.60),(.16,.55)),
59:((.06,.44),(.04,.34),(.11,.22),(.25,.13),(.41,.10),(.56,.14),(.65,.23),(.73,.34),(.79,.38),(.79,.42),(.76,.47),(.82,.53),(.84,.62),(.84,.70),(.82,.74),(.71,.76),(.60,.72),(.53,.64),(.42,.62),(.26,.63),(.13,.57)),
60:((.12,.43),(.10,.28),(.16,.14),(.29,.073),(.45,.072),(.57,.12),(.65,.21),(.69,.32),(.70,.39),(.73,.43),(.70,.48),(.74,.56),(.75,.64),(.75,.70),(.72,.73),(.63,.74),(.57,.69),(.51,.63),(.39,.61),(.25,.60),(.17,.53)),
}
# face dimensions: x-orbit, y-orbit, orbit width, brow extent, nose aperture,
# anterior mandible tip, lower-jaw angle.
FEATURES={
56:(.638,.452,.078,.074,.046,.865,.59),
57:(.654,.452,.076,.071,.045,.825,.56),
58:(.681,.438,.084,.093,.047,.79,.55),
59:(.709,.443,.091,.091,.066,.84,.57),
60:(.645,.455,.073,.030,.042,.77,.56),
}
CALLOUTS={
56:('Vòm sọ nhỏ so với Homo','Mặt và hàm dưới nhô','Ví dụ: một loài của chi này'),
57:('Vòm sọ nở hơn A. afarensis','Mặt vẫn nhô về phía trước','Mặt và răng nhìn chung nhỏ hơn'),
58:('Vòm sọ dài, tương đối thấp','Gờ trên ổ mắt rõ','Dáng sọ thay đổi giữa quần thể'),
59:('Vòm sọ dài, thấp ở trán','Vùng giữa mặt lớn','Lỗ mũi xương lớn'),
60:('Vòm sọ cao và tròn','Trán gần thẳng đứng','Hàm và gờ mày nhẹ hơn'),
}
BONE=(231,200,151)
MUTED=(152,174,187)
ICE=(128,205,222)
WHITE=(235,243,245)
DARK=(12,26,40)
GOLD=(240,191,114)


def txt(d,w,h,xy,s,k=38,fill=WHITE,b=False,anchor=None):
    f=font(max(7,int(w/k)),b)
    d.text((xy[0]*w,xy[1]*h),s,font=f,fill=fill,anchor=anchor)


def closed(points):
    """Closed Catmull-Rom spline from original profile control points."""
    p=np.asarray(points)
    out=[]
    n=len(p)
    for i in range(n):
        a,b,c,d=p[(i-1)%n],p[i],p[(i+1)%n],p[(i+2)%n]
        for t in np.linspace(0,1,7,endpoint=False):
            out.append(tuple(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t*t*t)))
    return out


def skull(n,size):
    """Opaque shaded cross-profile, separate jaw, orbit, nasal recess, teeth.
    No real fossil image or species facial reconstruction is used."""
    w,h=size
    shape=PROFILES[n]
    ox,oy,orb,brow,nose,jaw,angle=FEATURES[n]
    def xy(seq):return [(x*w,y*h) for x,y in seq]
    mask=Image.new('L',size)
    ImageDraw.Draw(mask).polygon(xy(closed(shape)),fill=255)
    mand=( (.43,.57),(.48,.61),(.51,.735),(.61,.79),(.70,.80),(jaw-.03,.77),(jaw,.80),
           (jaw-.01,.85),(jaw-.07,.90),(angle,.91),(.48,.86),(.43,.78),(.41,.65) )
    ImageDraw.Draw(mask).polygon(xy(closed(mand)),fill=255)
    Y,X=np.ogrid[:h,:w]
    u=X/w;v=Y/h
    rng=np.random.default_rng(1400+n)
    light=np.exp(-((u-.36)/.47)**2-((v-.28)/.58)**2)
    grain=(np.sin(u*93+v*23)*np.sin(v*137-u*38))*.9+rng.normal(0,1.15,(h,w))
    rim=np.array(mask.filter(ImageFilter.GaussianBlur(max(1,w//68))))/255
    coef=.45+.48*light+.15*rim
    # subtle hollowing and smooth ambient shading, not a mapped fossil CT.
    coef-=.12*np.exp(-((u-.45)/.15)**2-((v-.49)/.11)**2)
    coef-=.08*np.exp(-((u-.70)/.16)**2-((v-.69)/.10)**2)
    rgb=np.clip(np.array(BONE)*coef[...,None]+grain[...,None],0,255).astype('uint8')
    im=Image.fromarray(rgb).convert('RGBA'); im.putalpha(mask)
    d=ImageDraw.Draw(im)
    def path(points,fill,width=1): d.line(xy(points),fill=fill,width=max(1,w//width) if width>1 else width,joint='curve')
    def recess(points):
        d.polygon(xy(closed(points)),fill=(51,41,34,255))
        d.line(xy(closed(points)+[closed(points)[0]]),fill=(126,99,73,255),width=max(1,w//170))
    # lateral temporal depression and zygomatic arch
    t=[(.31,.43),(.36,.38),(.47,.40),(.53,.46),(.55,.55),(.48,.60),(.38,.56)]
    depression=Image.new('L',size); ImageDraw.Draw(depression).polygon(xy(closed(t)),fill=190)
    depression=depression.filter(ImageFilter.GaussianBlur(max(1,w//65)))
    # Keep the shadow within the bone silhouette.
    dm=np.minimum(np.array(depression),np.array(mask)); im.paste((131,106,80,255),(0,0,w,h),Image.fromarray(dm));d=ImageDraw.Draw(im)
    path([(.30,.54),(.40,.59),(.49,.60),(.58,.59),(ox+.02,.54)],(214,179,132,255),85)
    path([(.31,.55),(.43,.61),(.52,.62),(.60,.60)],(90,72,57,255),135)
    # lateral orbital cavity (not frontal duplicated eye)
    recess([(ox-orb*.8,oy-.035),(ox-.022,oy-.074),(ox+orb*.55,oy-.06),
            (ox+orb*.72,oy-.005),(ox+orb*.40,oy+.059),(ox-.045,oy+.051)])
    # bone above the cavity: substantial supraorbital torus in erectus/Neanderthals
    path([(ox-brow,oy-.081),(ox-.02,oy-.105),(ox+brow*.65,oy-.079)],
          (236,207,163,255),max(22,int(160-brow*1000)))
    # Profile nasal aperture (width is explanatory, never a race or face claim)
    nx=ox+.077
    recess([(nx-.018,.52),(nx+nose*.43,.55),(nx+nose*.63,.606),
            (nx+.020,.64),(nx-.02,.62),(nx-.028,.57)])
    # mouth seam: teach how teeth and jaw are separated
    path([(.56,.755),(.65,.782),(jaw-.015,.762)],(61,48,37,255),65)
    start=.585; end=jaw-.020
    for i in range(6):
        x=start+(end-start)*i/6; x1=start+(end-start)*(i+.82)/6
        y=.734+.019*(i/6)
        ht=.037-.005*(i/6)
        d.rounded_rectangle((x*w,y*h,x1*w,(y+ht)*h),radius=max(1,w//140),fill=(221,197,157,255),outline=(111,91,69,255),width=max(1,w//220))
        d.rounded_rectangle((x*w,(y+.048)*h,x1*w,(y+.071)*h),radius=max(1,w//190),fill=(194,163,119,255))
    # A few non-diagnostic sutural marks. These are not mapped cracks.
    path([(.41,.15),(.405,.183),(.413,.198),(.398,.225),(.417,.237),(.43,.24),(.412,.261),(.424,.278),(.41,.30),(.43,.32),(.42,.38)],(163,135,100,255),270)
    path([(.17,.27),(.19,.285),(.185,.298),(.208,.30),(.195,.327),(.198,.35),(.218,.367),(.209,.386),(.23,.40),(.218,.44)],(165,135,99,255),270)
    path([(.47,.79),(.55,.84),(.67,.86),(jaw-.04,.84)],(186,151,108,255),140)
    return im


def bg(size):
    w,h=size; Y,X=np.ogrid[:h,:w]
    v=np.exp(-((X/w-.39)/.56)**2-((Y/h-.38)/.67)**2)
    rgb=np.array((9,20,33))+v[...,None]*np.array((18,27,27))
    return Image.fromarray(np.uint8(rgb))


def skull_plate(n,size,time):
    im=bg(size);w,h=size;d=ImageDraw.Draw(im)
    # Museum panel, orient side profile consistently and avoid judging ancestry
    # by relative size. Explicit label remains in lower label band.
    d.rounded_rectangle((.04*w,.075*h,.57*w,.772*h),radius=max(4,w//66),fill=(17,34,45),outline=(60,90,105),width=max(1,w//640))
    txt(d,w,h,(.065,.109),'SỌ NHÌN NGANG',49,ICE,True)
    sw,sh=int(w*.49),int(h*.64); s=skull(n,(sw,sh))
    im.paste(s,(int(w*.061),int(h*.136)),s);d=ImageDraw.Draw(im)
    txt(d,w,h,(.615,.105),NAMES[n],38 if n==59 else 29,GOLD,True)
    for i,s in enumerate(CALLOUTS[n]):
        y=.26+i*.132
        d.ellipse((.617*w,(y+.011)*h,.632*w,(y+.037)*h),fill=ICE)
        txt(d,w,h,(.650,y),s,50)
    txt(d,w,h,(.615,.66),'Không theo tỷ lệ, không mô mềm',56,MUTED)
    return im


def branch_plate(size,time):
    im=bg(size);w,h=size;d=ImageDraw.Draw(im)
    txt(d,w,h,(.055,.065),'Họ hàng hominin đa dạng',30,WHITE,True)
    txt(d,w,h,(.055,.145),'Sơ đồ khái niệm · Không thể suy tuổi hay tổ tiên trực tiếp từ vị trí nhánh',50,MUTED)
    # This is a conceptual diversity map, not a phylogenetic topology. Only
    # group membership is encoded, not the branch age or lineage placement.
    c=(.21,.45); left=.37; right=.73
    def node(x,y,s,wide=.27):
        d.rounded_rectangle(((x-wide/2)*w,(y-.05)*h,(x+wide/2)*w,(y+.05)*h),
                            radius=max(3,w//110),fill=(26,47,59),outline=(89,135,150),width=max(1,w//640))
        txt(d,w,h,(x,y),s,56 if len(s)>19 else 49,WHITE,True,'mm')
    node(*c,'Họ hàng hominin',.25)
    for y in (.29,.60):
        d.line((.336*w,.45*h,left*w,.45*h,left*w,y*h,.47*w,y*h),fill=ICE,width=max(2,w//400))
    node(.57,.29,'Chi Australopithecus',.25); node(.57,.60,'Chi Homo',.25)
    d.line((.695*w,.29*h,.73*w,.29*h),fill=ICE,width=max(2,w//400))
    node(.845,.29,'A. afarensis',.21)
    d.line((.695*w,.60*h,.73*w,.60*h),fill=ICE,width=max(2,w//400))
    d.line((.73*w,.40*h,.73*w,.745*h),fill=ICE,width=max(2,w//400))
    for y,n in zip((.41,.52,.63,.74),(57,58,59,60)):
        d.line((.73*w,y*h,.755*w,y*h),fill=ICE,width=max(2,w//400))
        node(.85,y,'Neanderthal' if n==59 else NAMES[n],.19)
    txt(d,w,h,(.055,.74),'Chỉ chọn 5 ví dụ; còn nhiều nhánh khác.',48,GOLD)
    return im


def chronology(size,time):
    im=bg(size);w,h=size;d=ImageDraw.Draw(im)
    txt(d,w,h,(.045,.045),'Những dạng người từng tồn tại',30,WHITE,True)
    txt(d,w,h,(.045,.12),'Khoảng niên đại ước tính từ hồ sơ đã biết · triệu năm trước',48,MUTED)
    xx=lambda a:(.965-a*.117)*w
    # shared time axis; recent short intervals remain short, plus numeric labels.
    for a in (4,3,2,1,0):
        x=xx(a);d.line((x,.205*h,x,.73*h),fill=(47,73,88),width=max(1,w//720))
        txt(d,w,h,(x/w,.18),str(a),51,ICE,False,'mm')
    palette=[(181,158,113),(119,189,191),(132,180,151),(192,161,213),(230,189,112)]
    for i,n in enumerate(range(56,61)):
        y=.265+i*.105
        s=skull(n,(int(w*.082),int(h*.101)));im.paste(s,(int(.045*w),int((y-.04)*h)),s)
        txt(d,w,h,(.14,y-.022),'Neanderthal' if n==59 else NAMES[n],47,WHITE,True)
        first,last=AGES[n]; fmt=lambda a: f'{a:g}'.replace('.',',')
        txt(d,w,h,(.35,y-.017),fmt(first)+' – '+fmt(last),49,MUTED)
        x1,x2=xx(first),xx(last)
        d.rounded_rectangle((x1,(y-.018)*h,x2,(y+.035)*h),radius=max(1,min(w//140,int((x2-x1)/3))),fill=palette[i])
    txt(d,w,h,(.045,.765),'Các khoảng chồng lên nhau, không phải thứ tự tiến bộ.',49,GOLD)
    return im


def landscape(w,h,forest,seed):
    """Original, non-specific layered scenery. No fossil-locality claims."""
    rng=np.random.default_rng(seed)
    Y,X=np.ogrid[:h,:w]
    haze=np.clip(Y/h*1.4,0,1)
    top=np.array((32,63,82));low=np.array((230,171,112) if not forest else (167,198,179))
    rgb=top*(1-haze[...,None])+low*haze[...,None];rgb=np.broadcast_to(rgb,(h,w,3)).copy()
    light=np.exp(-(((X/w-.28)/.27)**2+((Y/h-.40)/.32)**2))
    rgb+=light[...,None]*np.array((38,25,9))
    im=Image.fromarray(np.uint8(np.clip(rgb,0,255))); d=ImageDraw.Draw(im)
    for i,(base,c) in enumerate(((.43,(93,121,125)),(.50,(85,111,104)),(.56,(75,103,82)),(.66,(75,104,67)))):
        if not forest:c=[(126,134,126),(137,130,107),(135,119,77),(127,103,64)][i]
        xs=np.linspace(0,w,80);ph=rng.uniform(0,7)
        ys=h*(base+.045*np.sin(xs/w*7+ph)+.024*np.cos(xs/w*15+ph))
        d.polygon([(0,h),*zip(xs,ys),(w,h)],fill=c)
    # Water is painted into valley floor before foliage occludes it.
    if forest:
        ys=np.linspace(.63,1.,75); xs=.44+.19*np.sin((ys-.63)*12)-.15*(ys-.63)
        half=.007+.065*((ys-.63)/.37)**1.8
        pts=list(zip((xs-half)*w,ys*h))+list(zip((xs+half)[::-1]*w,ys[::-1]*h))
        d.polygon(pts,fill=(99,145,143))
        d.line(list(zip(xs*w,ys*h)),fill=(148,188,174),width=max(1,w//160))
    # canopies and branches with aerial-perspective fall-off
    for depth,cnt in ((.24,21 if forest else 8),(.51,13 if forest else 5),(.88,6 if forest else 2)):
        for k in range(cnt):
            x=rng.uniform(-.02,1.02)*w; base=(.60+.37*depth+rng.uniform(-.035,.035))*h
            ht=(.12+.32*depth)*h*rng.uniform(.55,1.2)
            trunk=(62,59,46) if forest else (91,66,41)
            width=max(1,int(w*.008*depth)); y=base-ht
            d.line((x,base,x+.02*w*depth,y+.14*ht),fill=trunk,width=width)
            for branch in (-1,1):
                d.line((x+.009*w*depth,base-.48*ht,x+branch*.066*w*depth,y+.15*ht),fill=trunk,width=max(1,width//2))
            radius=(.12 if forest else .095)*w*depth; rr=radius*(.69 if forest else .32)
            for j in range(21):
                cx=x+rng.normal(0,radius*.51);cy=y+rng.normal(0,rr*.45)
                r=radius*rng.uniform(.22,.43);r1=rr*rng.uniform(.6,.9)
                col=(int(45+rng.uniform(0,28)+23*(1-depth)),int(80+rng.uniform(0,35)+26*(1-depth)),int(49+rng.uniform(0,19)+21*(1-depth))) if forest else (int(93+rng.uniform(0,24)),int(112+rng.uniform(0,24)),int(62+rng.uniform(0,19)))
                d.ellipse((cx-r,cy-r1,cx+r,cy+r1),fill=col)
    # Foreground grass clusters
    for i in range(490):
        x=rng.uniform(0,w);y=rng.uniform(.77*h,h)
        L=(.02+.04*(y/h-.7))*h*rng.uniform(.3,1.7)
        c=(82,118,67) if forest else (171,139,73)
        d.line((x,y,x+rng.uniform(-3,3)*w/600,y-L),fill=c,width=max(1,w//500))
    return im


def habitat_plate(size,time):
    im=bg(size);w,h=size;d=ImageDraw.Draw(im)
    txt(d,w,h,(.045,.053),'Sinh cảnh biến đổi qua thời gian',30,WHITE,True)
    txt(d,w,h,(.045,.135),'Hai ví dụ độc lập; không gắn một loài người cổ với một môi trường duy nhất.',47,MUTED)
    for i,forest in enumerate((True,False)):
        x=int((.045+i*.462)*w); y=int(.215*h); ww=int(.445*w);hh=int(.456*h)
        p=landscape(ww,hh,forest,3800+i);im.paste(p,(x,y));d=ImageDraw.Draw(im)
        d.rectangle((x,y,x+ww,y+hh),outline=(97,124,133),width=max(1,w//640))
        txt(d,w,h,((x+ww*.5)/w,.724),'Rừng thưa bên nước' if forest else 'Cây bụi và đồng cỏ',38,GOLD,True,'mm')
    return im


def render_hominin(key,size,time=.4):
    if key=='BIO025': return branch_plate(size,time)
    if key=='SC036': return chronology(size,time)
    if key=='SC078': return habitat_plate(size,time)
    return skull_plate(int(key[-3:]),size,time)
