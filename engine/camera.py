"""Thirty camera presets with reusable normalized trajectories and CPU composites."""
from dataclasses import dataclass
from math import cos, sin

from PIL import Image, ImageDraw, ImageFilter, ImageOps

from engine.canvas import ICE, WHITE, TAU, Stage, Prop, font, ellipse_path, tone


@dataclass(frozen=True)
class Pose:
    eye: tuple
    target: tuple=(0,0,0)
    fov: float=39
    up: tuple=(0,1,0)
    near: float=.09
    far: float=180


DURATION = (6,6,7,7,7,8,8,8,8,10,10,10,8,9,9,10,10,12,7,8,6,6,6,8,8,8,8,6,8,8)


def easing(t):
    t=max(0,min(1,t))
    return t*t*(3-2*t)


def moving_subject(t):
    a=-.55+1.53*t
    return 1.18*sin(a), .24+.29*sin(a*1.8), .62*cos(a)


def cassini_flyby(u):
    """Illustrative track in scene units; not a reconstruction of mission telemetry."""
    return 1.09+.94*u, -.30+.62*u, .76-.90*u


from assets.camera_lab_qa import PRESETS as LAB_PRESETS, pose_parameters, build_stage


def pose(n, time):
    if n in LAB_PRESETS:
        return Pose(*pose_parameters(n, easing(time)))
    if n==5:
        from assets.microbes_vt13_33 import micro_pose
        return Pose(*micro_pose(time),near=.04)
    if n==15:
        from assets.merger_vt27_qa import merger_flyby_pose
        return Pose(*merger_flyby_pose(time))
    if n==12:
        from assets.neutron_vt24_qa import polar_pose
        return Pose(*polar_pose(time))
    if n==16:
        from assets.stellar_hole_qa import fly_pose
        eye,target,fov,near,far=fly_pose(time)
        return Pose(eye,target,fov,near=near,far=far)
    if n==20:
        from assets.geology_vt13_qa import strata_pose
        eye,target,fov=strata_pose(time)
        return Pose(eye,target,fov)
    if n==23:
        from assets.titan_atmosphere_qa import camera_values
        eye,target,fov=camera_values(time)
        return Pose(eye,target,fov)
    if n==4:
        from assets.bennu_qa import macro_pose
        eye,target,fov=macro_pose(time)
        return Pose(eye,target,fov)
    if n==18:
        from assets.mars_vt08_qa import ascent_pose_parameters
        eye,target,fov,up=ascent_pose_parameters(time)
        return Pose(eye,target,fov,up)
    if n==14:
        from assets.sgr_a import point_at
        t=.16+.68*min(1.,max(0.,time))
        x,_,z=point_at(t)
        return Pose((.36+.30*x,4.9,4.85+.24*z),(.10+.64*x,.0,.42*z),39)
    u=easing(time)
    a=-.62+1.24*u
    mx,my,mz=moving_subject(u)
    cx,cy,cz=cassini_flyby(u)
    poses={
        5:Pose((-.71,.17+.17*u,2.02),(-.79,-.26,.77),19,near=.045),
        6:Pose((.45,1.48,9.2-3.25*u),(.45,.40,0),38),
        7:Pose((.18,1.16,4.06+4.58*u),(.08,.13,0),39),
        8:Pose((-1.63+1.95*u,2.78,6.37),(-1.08+1.95*u,-.28,0),40),
        10:Pose((6.3*sin(a*.73),1.58+.33*u,6.3*cos(a*.73)),(0,.02,0),38),
        11:Pose((6.3*sin(a),2.65+1.30*sin(a),6.3*cos(a)),(0,.31,0),39),
        13:Pose((cx+1.05-.40*u,cy+.72,cz+5.28),(cx-.52,cy+.16,cz-.35),38),
        17:Pose((1.30-1.14*u,2.0-1.63*u,8.40-5.50*u),(0,-.13,0),39),
        19:Pose((2.05-3.85*u,1.56,7.15),(.0,.08,.0),37),
        21:Pose((0,7.65-.55*u,0),(0,0,0),45,up=(0,0,-1)),
        24:Pose((.95,1.06,5.37),(-.11,-.06,0),37),
        25:Pose((-2.72,3.70,6.21),(-.88+1.70*u,-.12,-.73),44),
        26:Pose((-2.7,1.62,6.40),(-.54,-.29+.78*u,0),42),
        27:Pose((mx-1.68,my+.76,mz+4.48),(mx,my,mz),37),
        28:Pose((0,0,6),(0,0,0),39),
        29:Pose((2.99,2.69,6.59),(0,0,0),45),
        30:Pose((1.36,2.82,6.95),(0,0,0),40),
    }
    return poses[n]


def camera_stage(n,time,size,view=None):
    from assets.biology import biology
    from assets.hardware import hardware, sample
    from assets.space import planet, rubble
    from scenes.sets import terrain, draw_set, stage_for

    if n==5:
        from assets.microbes_vt13_33 import micro_camera
        return micro_camera(size,time,view)
    if n==14 and view is None:
        from assets.sgr_a import populate_orbit
        t=.16+.68*time
        q=pose(n,time)
        s=Stage(size,eye=q.eye,target=q.target,fov=q.fov,near=q.near,
                seed=914,backdrop='space',time=time)
        return populate_orbit(s,t)
    if n==23:
        from assets.titan_atmosphere_qa import horizon_stage
        return horizon_stage(size,time,view)
    q=view or pose(n,time)
    if n in LAB_PRESETS:
        return build_stage(n,size,max(0.,min(1.,time)),q)
    if n==25:
        from assets.observatory_vt27_30 import ligo_stage
        return ligo_stage(size,time,q)
    if n==26:
        from assets.exhibit_vt16_22 import gallery
        return gallery(size,time,q)
    if n==18:
        from assets.mars_vt08_qa import ascent_stage
        return ascent_stage(size,time,view)
    if n==20:
        from assets.geology_vt13_qa import camera_stage as geology_camera_stage
        return geology_camera_stage(size,time,q)
    if n in (29,30):
        scene={29:25,30:27}[n]
        return draw_set(stage_for(scene,size,time,q.eye,q.target,q.fov,q.up,q.near,q.far),scene)
    if n==4:
        from assets.bennu_qa import samples
        s=Stage(size,eye=q.eye,target=q.target,fov=q.fov,up=q.up,near=q.near,far=q.far,
                seed=252,backdrop='lab',time=time)
        samples(Prop(s))
        s.finish()
        return s
    style='board' if n==28 else ('ice' if n in (16,22,23) else 'space')
    s=Stage(size,eye=q.eye,target=q.target,fov=q.fov,up=q.up,near=q.near,far=q.far,
            seed=900+n,backdrop=style,time=time)
    if n==21:
        from assets.trappist_qa import orbit_stage
        return orbit_stage(s,paper=True)
    if n==7:
        from assets.maps_scales_vt31 import retreat_stage
        return retreat_stage(s)
    if n==8:
        from assets.whale_vt19_qa import fossil_tray
        tray=Stage(size,eye=q.eye,target=q.target,fov=q.fov,up=q.up,near=q.near,far=q.far,
                   seed=2219,backdrop='lab',time=time)
        fossil_tray(Prop(tray))
        tray.finish()
        return tray
    if n==17:
        from assets.stellar_views import solar_approach
        return solar_approach(s)
    if n==13:
        from assets.enceladus_qa import draw_enceladus
        from assets.space_gear_qa import BUILDERS
        draw_enceladus(Prop(s,(-1.35,.53,-.71),.97))
        BUILDERS[4](Prop(s,cassini_flyby(easing(time)),.78))
        s.finish()
        return s
    if n==11 and view is None:
        from assets.galaxy_pair import orbit_image
        return orbit_image(s)
    if n==28:
        from assets.reference_views import fixed_board
        return fixed_board(s)
    if n==19:
        from assets.europa import section_block
        section_block(Prop(s))
        s.finish()
        w,h=size
        s.draw.text((w*.08,h*.10),'Băng · Nước giả định · Đá',font=font(max(11,w//43),True),fill=WHITE)
        s.draw.text((w*.08,h*.166),'Mặt cắt minh họa, không theo tỉ lệ',font=font(max(8,w//58)),fill=ICE)
        return s
    if n==6:
        # World-axis translation and fixed focal length: foreground overtakes the distant subject.
        for x,y,z,r,colors in [
            (-1.03,.12,2.10,.39,((48,83,118),(135,174,199))),
            (1.72,-.33,.60,.22,((68,86,99),(169,193,207))),
            (.46,.41,-4.7,.57,((107,71,44),(249,200,122))),
        ]:
            s.sphere((x,y,z),r,colors,'rock',921)
        s.line([(-1.44,-.38,2.10),(-.38,-.38,2.10),(.20,-.38,-4.7)],(64,111,149),2)
        s.line([(1.90,-.38,2.10),(1.70,-.38,-.8),(.72,-.38,-4.7)],(64,111,149),2)
    elif n==10:
        hardware(Prop(s),9)
    elif n==5:
        biology(Prop(s,(-.70,-.22,.46),.68),30)
        sample(Prop(s,(.93,-.35,-.32),.61),34)
    elif n in (2,27):
        a=easing(time)
        center=moving_subject(a)
        hardware(Prop(s,center,.61),3 if n!=27 else 7)
        planet(Prop(s,(-.90,-.21,-1.35),.78),6)
    elif n==16:
        for j in range(6):
            z=3.01-j*1.20
            for x in (-1.42,1.38):
                rubble(Prop(s),(x,-.36,z),.52,((76,87,107),(145,166,182)),4+j)
        planet(Prop(s,(.02,.38,-2.8),.77),9)
    else:
        if n in (22,23):
            terrain(s,style,n)
        planet(Prop(s,(-.67,-.08,.63),.62),10)
        hardware(Prop(s,(.82,.05,-.25),.66),3)
        if n in (3,15,21,22,23,25):
            for j in range(5):
                p=Prop(s,((j-2)*.64,-.51,-.91+.18*cos(j*2)),.17+.065*(j%3))
                planet(p,15 if j%2 else 27)
    s.finish()
    if n==24:
        blurred=s.image.filter(ImageFilter.GaussianBlur(size[0]*.008))
        mask=Image.new('L',size)
        x=size[0]*(.40+.17*easing(time))
        r=size[0]*.16
        ImageDraw.Draw(mask).ellipse((x-r,size[1]*.38-r,x+r,size[1]*.38+r),fill=255)
        s.image=Image.composite(s.image,blurred,mask.filter(ImageFilter.GaussianBlur(r*.28)))
        s.draw=ImageDraw.Draw(s.image)
    return s


def camera_image(n,time,size):
    if n==15:
        from assets.merger_vt27_qa import merger_image
        return merger_image("CAM015",size,time)
    if n==12:
        from assets.neutron_vt24_qa import neutron_image
        return neutron_image("CAM012",size,time)
    if n==16:
        from assets.stellar_hole_qa import stellar_hole_image
        return stellar_hole_image('CAM016',size,time)
    if n==29:
        a=camera_stage(n,time,size).image
        b=camera_stage(n,time,size,Pose((.0,5.3,6.4),fov=43)).image
        w,h=size
        out=Image.new('RGB',size)
        for i,(im,tag) in enumerate(((a,'Góc xiên'),(b,'Góc trên'))):
            tile=im.crop((w//4,0,3*w//4,h))
            out.paste(tile,(i*w//2,0))
            ImageDraw.Draw(out).text((i*w//2+12,12),tag,font=font(max(9,w//43)),fill=WHITE)
        ImageDraw.Draw(out).line((w//2,0,w//2,h),fill=ICE,width=2)
        return out
    im=camera_stage(n,time,size).image
    if n==30:
        sample=ImageOps.colorize(ImageOps.grayscale(im.filter(ImageFilter.GaussianBlur(size[0]*.011))),
                                 (9,19,36),(207,224,238))
        return Image.blend(sample,im,easing(time))
    return im
