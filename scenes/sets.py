"""Ninety reusable stages with explicit props, environments and framing."""
from dataclasses import dataclass
from math import cos, sin
import numpy as np

from assets.graphics import Board, diagram
from engine.canvas import Prop, Stage, GOLD, ICE, MINT, PINK, SLATE, TAU, WHITE, tone, font


@dataclass(frozen=True)
class Set:
    space: str
    props: tuple
    note: str = ''
    board: tuple = ()


# Syntax: asset ID, x, y, z, scale. Coordinates use normalized stage units.
def set_of(space, placements='', note='', boards=()):
    props=[]
    for token in placements.split(';'):
        if token:
            key,*values=token.strip().split()
            props.append((key,*(float(v) for v in values)))
    return Set(space,tuple(props),note,boards)


SETS=(
    set_of('space','AST007 0 0 0 1.26;FX001 0 0 -1 .92','M87* · Hình tái dựng sơ đồ, nguồn sáng là vật chất ngoài hố đen'),
    set_of('space','AST014 0 -.08 -.6 1.5;AST008 .28 .04 .2 .57','Đĩa và vùng trung tâm · Tỷ lệ phóng đại'),
    set_of('board',boards=(4,)),
    set_of('space','AST009 0 .11 0 1.07;FX001 0 0 -1 .95','Minh họa tiến gần và hợp nhất'),
    set_of('board',boards=(1,)),
    set_of('space','AST015 0 0 0 1.66','Andromeda · Minh họa đĩa, phần phình và các nhánh xoắn'),
    set_of('space','AST014 -1.35 -.08 .04 .84;AST015 1.35 .18 -.52 .89','Một hình học gặp gần giả định'),
    set_of('space','AST016 0 0 0 1.26;AST035 .22 0 -1 .81','Thiên hà và quầng khối lượng giả lập'),
    set_of('space','AST018 -.88 .1 0 .80;AST019 .97 .1 -.66 .74','Bức xạ nền và cấu trúc về sau'),
    set_of('space','AST012 -.35 0 -.35 1.2;AST021 .64 .11 .42 .72'),
    set_of('space','AST001 -1.45 -.05 0 .49;AST004 0 .12 0 .83;AST005 1.43 -.14 0 .58','Các giai đoạn minh họa của một sao kiểu Mặt Trời'),
    set_of('space','AST011 0 0 0 1.26;FX017 .16 -.16 .18 .84'),
    set_of('space','AST006 0 0 0 1.19;FX001 .23 -.1 -1 .52','Chùm bức xạ quét qua các hướng khi sao quay'),
    set_of('space','AST001 -2.17 .03 0 .60;PL001 -1.20 .08 0 .09;PL002 -.98 .11 0 .12;PL003 -.72 .05 0 .14;PL004 -.43 .09 0 .11;PL005 .06 .10 0 .33;PL006 .85 .09 0 .31;PL007 1.55 .10 0 .22;PL008 2.02 .09 0 .21','Khoảng cách và kích thước rút gọn'),
    set_of('space','EQ007 -.74 -.05 .55 .85;FX001 .24 -.1 -.63 1.38'),
    set_of('ice','PL005 1.42 .67 -5 .98;GEO003 -.94 -.77 .80 .55;FX002 0 -.46 -.18 .8','Băng và các rãnh tối trên Europa'),
    set_of('water','GEO004 -.93 .43 .2 .89;GEO030 .82 -.55 .21 .69;FX015 .99 -.38 .26 .65','Đại dương ngầm và đáy biển giả định'),
    set_of('ice','PL011 -.95 .02 .3 .84;FX009 -.69 .46 .52 .59;EQ004 1.17 .16 -.42 .68','Cột phun và tàu Cassini · Tỷ lệ minh họa'),
    set_of('amber','FX011 0 .55 -1 .94;GEO006 .82 -.68 .53 .65;FX012 -.67 .15 .21 .78','Mưa và hồ hydrocarbon'),
    set_of('mars','GEO007 .23 -.67 -.34 .92;EQ005 -.62 -.42 .61 .65','Địa hình Jezero minh họa · Không phải bản đồ'),
    set_of('mars','GEO001 -.44 -.27 .37 .94;FX002 0 -.52 .55 .71'),
    set_of('amber','PL002 -.37 .18 -.35 1.18;FX011 .61 -.16 .61 .81','Sao Kim và lớp mây · Hình minh họa'),
    set_of('space','AST002 -.95 .15 -.56 1.05;PL019 .79 -.06 .43 .54','Bề mặt và khí quyển của hành tinh chỉ là giả định'),
    set_of('space','PL005 -.49 .11 -.18 1.28;PL026 1.19 -.41 .40 .28'),
    set_of('space','PL006 0 .18 -.41 1.08;GEO003 .91 -.36 .77 .23','Vành gồm vô số phần tử băng và đá'),
    set_of('space','PL013 -.62 .06 .39 .99;FX008 -.63 .06 .42 .63;PL005 1.31 .21 -2 .48'),
    set_of('space','PL014 -.67 .08 0 1.12;EQ008 1.21 .14 .52 .56'),
    set_of('land','PL003 -1.28 .71 -2.20 .67;GEO011 .94 -.57 .43 .65;FX011 0 .56 -1 .78','Bối cảnh Trái Đất sơ khai giả định'),
    set_of('water','BIO004 -.59 -.05 .37 .94;BIO007 .91 -.19 -.17 .65;FX014 0 0 -1 1.2'),
    set_of('water','BIO004 .64 .30 -.55 .74;GEO009 -.64 -.56 .41 .73;FX014 .18 -.04 -.18 .8'),
    set_of('ice','GEO003 .71 -.43 .56 .75;FX016 -.64 .08 .26 .63','Bề mặt băng mở rộng · Một kịch bản'),
    set_of('water','BIO010 -.85 -.24 .22 .66;BIO011 .04 -.09 -.25 .74;BIO012 .95 -.37 .34 .62'),
    set_of('water','BIO014 -.65 -.19 .19 .80;BIO015 .96 -.04 -.26 .65;FX013 0 .53 .38 1.1'),
    set_of('water','BIO017 -1.47 -.25 .12 .56;BIO018 -.51 -.24 .22 .56;BIO019 .53 -.18 .18 .53;BIO020 1.56 -.16 .07 .58','Các dạng đại diện · Không phải chuỗi tổ tiên trực tiếp'),
    set_of('land','BIO021 -.82 -.13 .37 .83;BIO054 1.04 -.16 -.35 .71'),
    set_of('land','BIO025 -1.0 .12 -.41 .78;BIO056 .26 -.05 .42 .76;BIO058 1.17 -.02 .10 .73','Nhiều nhánh hominin có thể sống cùng thời'),
    set_of('water','GEO030 -.58 -.38 .33 .93;BIO008 .70 -.36 .58 .90;FX015 -.54 .27 .03 .79'),
    set_of('lab','GEO001 -.78 -.27 .38 .56;GEO017 .24 -.26 .37 .43;GEO032 1.02 -.02 -.27 .51'),
    set_of('lab','GEO014 -.49 -.13 .45 .81;GEO034 1.01 -.40 .38 .58'),
    set_of('lab','GEO015 -.89 -.37 .43 .78;GEO033 1.0 -.22 .06 .69'),
    set_of('lab','GEO012 -.81 -.35 .43 .67;GEO026 .82 -.35 .21 .60;BIO021 .13 .48 -1.13 .56'),
    set_of('lab','EQ010 -.97 -.29 .07 .68;EQ009 1.13 -.03 -.12 .60'),
    set_of('board',boards=(23,)),
    set_of('board',boards=(1,14)),
    set_of('board',boards=(8,10)),
    set_of('board',boards=(6,32)),
    set_of('board',boards=(19,)),
    set_of('board',boards=(15,)),
    set_of('board',boards=(18,20)),
    set_of('board',boards=(33,35)),
    set_of('space','AST023 0 0 0 1.25;FX001 .18 -.06 -.68 .74'),
    set_of('space','AST026 -.30 -.05 .37 1.09;FX006 .65 -.14 -.42 .62'),
    set_of('space','AST031 -.58 -.12 .33 1.12;AST030 1.16 .12 -.77 .55'),
    set_of('space','AST027 0 0 0 1.31;FX004 0 -.02 -.45 .57'),
    set_of('space','AST017 -.22 -.02 .22 1.02;FX018 .13 -.03 .14 .84;AST034 1.40 .58 -1.37 .36'),
    set_of('space','AST032 -.68 -.02 .35 .90;AST033 .97 .12 -.33 .77','Cụm cầu và cụm mở · Minh họa mật độ'),
    set_of('space','AST010 .18 .08 -.26 1.03;FX004 .12 .22 .33 .84'),
    set_of('space','PL015 -1.17 -.23 .56 .35;PL037 -.48 .39 -.35 .45;PL038 .58 -.32 .27 .48;PL039 1.42 .36 -.18 .42'),
    set_of('space','PL008 -.91 .09 0 .66;PL014 .37 -.32 .55 .32;PL024 1.54 .26 -.68 .54;FX001 .17 .05 -.56 1.33','Hành tinh thứ chín chỉ là giả thuyết'),
    set_of('space','AST002 -.94 .18 0 .85;PL023 .90 -.03 .69 .27;FX001 0 0 -1 1.2'),
    set_of('amber','PL026 -1.19 .65 -2.4 .90;FX010 .54 -.56 .37 .89','Io · Cột phun bụi và khí trong môi trường gần chân không'),
    set_of('ice','PL027 -.90 .58 -2.4 .82;GEO007 .34 -.52 .48 1.03'),
    set_of('ice','PL028 -1.06 .57 -2 .76;FX009 .81 -.15 -.09 .66;GEO003 .43 -.65 .76 .54'),
    set_of('ice','PL036 -1.19 .61 -2.37 .69;PL038 .88 -.21 .56 .80;FX017 -.42 -.40 .19 .54'),
    set_of('ice','PL009 -1.16 .63 -2.65 .70;GEO007 .62 -.44 .33 .80;FX002 -.34 -.39 .34 .74'),
    set_of('ice','AST001 1.12 .73 -2.82 .65;PL001 -.72 .28 -.42 .84;GEO007 .56 -.55 .36 .55'),
    set_of('space','PL005 -.83 .16 -1 1.08;FX011 .87 .19 .42 .72','Viền mây và dải khí · Hành tinh khí không có bề mặt rắn minh họa'),
    set_of('space','PL040 -.53 .08 .22 1.08;FX007 .79 .11 -.20 .83'),
    set_of('water','BIO026 -.58 .17 -.08 1.04;BIO027 .83 -.22 .39 .65;FX019 .32 -.04 -.35 .95'),
    set_of('lab','BIO030 -.83 0 .16 .85;BIO032 .73 .02 0 .81;BIO029 .16 -.61 .52 .46'),
    set_of('water','BIO041 -.72 .01 .36 .92;BIO039 .68 -.33 .17 .87;FX014 .18 .18 -.50 1.0'),
    set_of('water','BIO038 -.65 .05 .25 .76;BIO037 .64 -.31 .32 .65;BIO036 .55 .33 -.5 .61'),
    set_of('water','BIO049 -.41 .03 .41 1.01;BIO042 .94 -.41 .59 .63;FX014 0 .15 -.65 1.16'),
    set_of('land','BIO005 -.81 -.26 .56 .89;BIO005 .99 -.15 -.22 1.09;BIO021 -.39 -.25 -.60 .59','Dương xỉ cách điệu và tán thấp'),
    set_of('land','BIO051 -.60 .24 .43 .91;BIO005 1.16 -.23 .25 .89'),
    set_of('mars','GEO008 -.74 -.28 .42 .86;GEO029 .81 -.39 .11 .74;FX017 .03 .42 -.11 .60'),
    set_of('land','BIO050 -.56 -.28 .47 .88;BIO005 .98 -.30 .29 .71'),
    set_of('land','BIO057 -.65 -.18 .31 .78;BIO059 .49 -.04 -.24 .87;BIO005 1.58 -.36 -.32 .53','Sinh cảnh mẫu · Không hàm ý hai loài gặp nhau'),
    set_of('lab','GEO021 -.77 -.34 .48 .59;GEO032 .71 -.07 .17 .71;GEO002 -.14 -.46 .81 .31'),
    set_of('lab','GEO016 -.93 -.40 .50 .49;GEO017 -.17 -.41 .51 .46;GEO018 .83 -.31 .22 .64'),
    set_of('lab','GEO035 -.78 -.28 .48 .73;GEO034 .96 -.34 .18 .64;BIO030 .19 .48 -1.2 .54'),
    set_of('lab','EQ013 -.60 -.24 .40 .71;GEO033 .87 -.34 .39 .64'),
    set_of('lab','EQ014 -.37 -.24 .50 .79;EQ012 .99 .0 -1.27 .58'),
    set_of('board',boards=(27,25)),
    set_of('board',boards=(26,)),
    set_of('board',boards=(9,10)),
    set_of('board',boards=(29,31)),
    set_of('board',boards=(33,20)),
    set_of('land','GEO008 -.76 -.22 .47 .78;GEO018 .79 -.39 .12 .73;GEO026 .0 -.30 -.23 .56'),
    set_of('board',boards=(30,)),
)


def terrain(stage, style, n):
    p=Prop(stage)
    if style in ('space','board'):
        return
    if style=='lab':
        for x in (-2.6,-1.3,0,1.3,2.6):
            p.box((x,.67,-2.45),(1.21,1.37,.15),tone(SLATE,.61))
            p.box((x,1.31,-2.30),(.93,.065,.21),tone(ICE,.68))
        p.box((0,-.85,.16),(3.88,.50,1.92),tone(SLATE,.78))
        for x in (-1.30,0,1.30):
            p.box((x,-.86,1.15),(1.12,.32,.10),tone(ICE,.41))
        return
    lo,hi={
        'ice':((38,72,104),(105,150,171)), 'water':((20,53,62),(51,104,104)),
        'mars':((98,58,49),(159,103,74)), 'land':((37,67,56),(92,120,78)),
        'amber':((86,61,44),(151,105,61)),
    }[style]
    nx,nz=17,12
    points={}
    for i in range(nx+1):
        for j in range(nz+1):
            x,z=(i-nx/2)*.69,(j-nz*.63)*.72
            h=-.93+.11*sin(x*2+z+n)+.16*cos(z*1.8+x*.7)
            h+=.65*max(0,1-abs(x-2.8)/2)*max(0,1-abs(z+3.1))
            if n in (19,33):
                h-=.18*max(0,1-abs(x-.65)/1.1)
            points[i,j]=(x,h,z)
    for i in range(nx):
        for j in range(nz):
            q=(points[i,j],points[i+1,j],points[i+1,j+1],points[i,j+1])
            mix=.45+.36*sin(i*.33+j*.82+n)
            color=tuple(round(a+(b-a)*mix) for a,b in zip(lo,hi))
            if n in (19,33) and abs(i-nx/2-1.6*sin(j*.35))<1.25:
                color=(90,68,43) if n==19 else (34,110,115)
            p.poly(q,color,tone(color,.90))
    if style=='ice':
        for j in (-2,0,2):
            p.line([(-3,-.72,j),(-1.19,-.73,j+.12),(.34,-.73,j-.14),(2.5,-.76,j+.14)],
                   tone(ICE,.44))
    if style=='land':
        if n==74:
            for k in range(7):
                x=-1.58+k*.52
                z=-1.8+.28*sin(k)
                base=-.89
                for j in range(6):
                    a=j*TAU/6
                    mid=[(x+.56*sin(t*1.7)*cos(a),base+.90*t,z+.51*sin(t*1.7)*sin(a))
                         for t in np.linspace(0,1,20)]
                    p.line(mid,MINT,2)
                    for m in (4,7,10,13,16):
                        q=mid[m]
                        for sign in (-1,1):
                            p.line([q,(q[0]+sign*.15*sin(a),q[1]+.08,q[2]+sign*.16*cos(a))],tone(MINT,.79))
        for j in range(14):
            x=(j-7)*.36
            z=-1.55-.19*(j%3)
            h=.25+.31*(1+sin(j*2.31))
            p.line([(x,-.85,z),(x+h*.25,-.85+h,z)],tone(MINT,.51),2)
            p.line([(x,-.68,z),(x-h*.27,-.63+h*.33,z)],tone(MINT,.43),2)


def stage_for(n, size, time, eye=None, target=(0,0,0), fov=None, up=(0,1,0), near=.08, far=180):
    if n==75:
        from assets.aves_vt36_qa import scene_stage
        return scene_stage(size,time,eye,target,fov,up,near,far)
    if n==33:
        from assets.devonian_vt29_qa import scene_stage
        return scene_stage(size,time,eye,target,fov,up,near,far)
    if n==32:
        from assets.ediacara_vt23_qa import scene_stage
        return scene_stage(size,time,eye,target,fov,up,near,far)
    if n==42:
        from assets.spectra_vt17_qa import room_stage
        return room_stage(size,time,eye,target,fov,up,near,far)
    recipe=SETS[n-1]
    if n==67:
        return Stage(size,eye=eye if eye is not None else (.08,.52,6.25),
                     target=target if eye is not None else (0,.28,-.20),
                     fov=fov or 43,up=up,near=near,far=far,
                     seed=767,backdrop='space',time=time)
    if n==31:
        return Stage(size,eye=eye if eye is not None else (.12,.18,7.35),
                     target=target if eye is not None else (.1,.02,0),
                     fov=fov or 36,up=up,near=near,far=far,
                     seed=731,backdrop='space',time=time)
    if n in (30,38):
        from assets.geology_vt13_qa import geology_scene
        return geology_scene(n,size,time,eye,target,fov,up,near,far)
    if n in (58,79):
        from assets.bennu_qa import bennu_camera
        default_eye,default_target,default_fov,backdrop=bennu_camera(f'SC{n:03}',time)
        return Stage(size,eye=eye if eye is not None else default_eye,
                     target=target if eye is not None else default_target,
                     fov=fov or default_fov,up=up,near=near,far=far,
                     seed=252,backdrop=backdrop,time=time)
    if n==18:
        return Stage(size,eye=eye if eye is not None else (.03,.14,7.05),
                     target=target if eye is not None else (0,.08,0),
                     fov=fov or 40,up=up,near=near,far=far,seed=618,
                     backdrop='space',time=time)
    if n in (22,66):
        eye_value=(.08,.52,6.31) if n==22 else (2.45,2.21,6.31)
        target_value=(0,.30,-.2) if n==22 else (-.29,-.65,-1.48)
        return Stage(size,eye=eye if eye is not None else eye_value,
                     target=target if eye is not None else target_value,
                     fov=fov or (43 if n==22 else 46),up=up,near=near,far=far,
                     seed=700+n,backdrop='space',time=time)
    if n==21 and eye is None:
        eye,target,fov=(2.42,.87,6.21),(-.49,.03,-3.35),44
    if n==20 and eye is None:
        from assets.inner_planet_qa import JEZERO_EYE, JEZERO_TARGET, JEZERO_FOV
        eye,target,fov=JEZERO_EYE,JEZERO_TARGET,JEZERO_FOV
    stage=Stage(size,eye=eye if eye is not None else ((2.8,2.7,7.4) if recipe.space!='space' else (1.1,3.05,7.20)),
                target=target,fov=fov or 40,seed=700+n,backdrop=recipe.space,time=time,up=up,near=near,far=far)
    return stage


def draw_set(stage,n):
    if n==75:
        from assets.aves_vt36_qa import populate
        return populate(stage)
    if n in (36,78):
        from PIL import ImageDraw
        from assets.hominin_vt39_qa import render_hominin
        stage.image=render_hominin(f'SC{n:03}',(stage.w,stage.h),stage.time)
        stage.draw=ImageDraw.Draw(stage.image)
        return stage
    if n==33:
        from assets.devonian_vt29_qa import populate as populate_devonian
        return populate_devonian(stage)
    if n==32:
        from assets.ediacara_vt23_qa import populate as populate_ediacara
        return populate_ediacara(stage)
    if n==34:
        from assets.whale_vt19_qa import evolution_scene
        return evolution_scene(stage)
    if n in (42,45):
        from PIL import ImageDraw
        from assets.spectra_vt17_qa import control_room, spectra_image
        if n==42:
            return control_room(stage)
        stage.image=spectra_image('SC045',(stage.w,stage.h))
        stage.draw=ImageDraw.Draw(stage.image)
        return stage
    from engine.studio import draw_asset, component_id
    recipe=SETS[n-1]
    if n in (67,83):
        from assets.astronomy_vt34_35_qa import draw_jovian_clouds, analysis_room
        return (draw_jovian_clouds if n==67 else analysis_room)(stage)
    if n==31:
        from assets.snowball_vt26_qa import snowball_scene
        return snowball_scene(stage)
    if n==86:
        from assets.transit_vt25_qa import compare_stage
        return compare_stage(stage)
    if n in (22,66,84):
        from assets.venus_mercury_qa import venus_cloud_limb, mercury_crater_stage, temperature_board
        return {22:venus_cloud_limb,66:mercury_crater_stage,84:temperature_board}[n](stage)
    if n in (30,38):
        from assets.geology_vt13_qa import populate_scene as populate_geology_scene
        return populate_geology_scene(stage,n)
    if n in (58,79):
        from assets.bennu_qa import populate_bennu
        return populate_bennu(f'SC{n:03}',stage)
    if n==18:
        from assets.enceladus_qa import populate_scene
        return populate_scene(stage)
    if n==21:
        from assets.mars_vt08_qa import draw_mars_stage
        return draw_mars_stage(stage)
    if n==20:
        from assets.inner_planet_qa import draw_jezero
        draw_jezero(stage)
    else:
        terrain(stage,recipe.space,n)
    if n in (61,62,63,64,65):
        stage.draw.text((stage.w*.24,stage.h*.11),'Góc nhìn quỹ đạo',fill=ICE,font=font(max(8,stage.w//49)))
    for key,x,y,z,scale in recipe.props:
        if n==20:
            if key=='GEO007':
                continue
            from assets.inner_planet_qa import jezero_rover_y, jezero_contact_shadow
            jezero_contact_shadow(stage,x,z,scale)
            y=jezero_rover_y(x,z,scale)
        if n==7:
            t=stage.time*stage.time*(3-2*stage.time)
            x*=1.38-.60*t
            z+=.27*t if x<0 else -.27*t
        prefix,j=component_id(key)
        draw_asset(Prop(stage,(x,y,z),scale),prefix,j)
    stage.finish()
    if recipe.board:
        if len(recipe.board)==2:
            for i,j in enumerate(recipe.board):
                left=stage.w*(.055+i*.465)
                board=Board(stage.image,(left,stage.h*.17,stage.w*.405,stage.h*.55))
                diagram(board,j)
            stage.draw.line((stage.w*.5,stage.h*.13,stage.w*.5,stage.h*.76),fill=SLATE)
        else:
            diagram(Board(stage.image),recipe.board[0])
    if recipe.note:
        size=max(8,min(15,stage.w//41))
        while stage.draw.textlength(recipe.note,font=font(size))>stage.w*.9 and size>7:
            size-=1
        stage.draw.text((stage.w*.5,stage.h*.776),recipe.note,font=font(size),fill=WHITE,anchor='mm')
    return stage
