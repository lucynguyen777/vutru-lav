"""Five original 16:9 concept plates. Geometry is illustrative, not data."""
import numpy as np
from PIL import Image, ImageDraw
from engine.canvas import font

INFO = {
    "PL039": ("Sao chổi 67P", "Hai thùy, eo hẹp · không phải địa hình Rosetta"),
    "PL040": ("Ngoại hành tinh khí khổng lồ", "Mây phân dải giả định · không đại diện một hành tinh cụ thể"),
    "AST023": ("Hệ sao đôi", "Hai sao quay quanh khối tâm chung · hình chiếu minh họa"),
    "AST024": ("Sao siêu khổng lồ xanh", "Sao nóng, sáng xanh trắng · không mô phỏng trực tiếp Rigel"),
    "AST025": ("Sao Wolf–Rayet", "Gió sao và các lớp khí quanh sao · minh họa, không phải ảnh WR 124"),
}


def comet(u, v, grain):
    ds, depths = [], []
    for i, (cx, cy, rx, ry, rz) in enumerate(
            ((-.156, .024, .222, .215, .177), (.193, -.083, .149, .155, .15),
             (.050, -.019, .163, .100, .105))):
        dx, dy = (u-cx)/rx, (v-cy)/ry
        phi = np.arctan2(dy, dx)
        d = np.hypot(dx,dy) - (1+.034*np.sin(7*phi+i)+.045*np.cos(4*phi+1.7*i))
        ds.append(d*min(rx,ry))
        depths.append(np.where(d<0,rz*np.sqrt(np.clip(1-(1+d)**2,0,1)),0))
    d = np.min(ds, axis=0)
    def smooth_max(a,b,width=.035):
        blend=np.maximum(width-np.abs(a-b),0)/width
        return np.maximum(a,b)+width*.25*blend*blend
    z = np.where(d<0,smooth_max(smooth_max(depths[0],depths[2]),depths[1]),0)
    z += np.where(d<0,.0045*np.sin(u*79+7*grain)*np.cos(v*62+6*grain),0)
    return d,z


def plate(key, size):
    w,h=size
    seed=int(key[-3:])+sum(map(ord,key[:2]))*719
    rng=np.random.default_rng(seed)
    x,y=np.meshgrid((np.arange(w)+.5-w/2)/h,(np.arange(h)+.5-h/2)/h)
    grain=np.zeros((h,w))
    for span,amp in ((8,.39),(19,.27),(46,.20),(108,.10),(193,.055)):
        field=Image.fromarray(rng.integers(0,256,(span,round(span*w/h)),dtype=np.uint8))
        grain += amp*(np.asarray(field.resize((w,h),Image.Resampling.BICUBIC))/255-.5)
    a=np.zeros((h,w,3))+[5,10,21]
    def light(mask,rgb):
        a[:] += mask[...,None]*np.asarray(rgb)
    def layer(mask,rgb):
        a[:] = a*(1-mask[...,None])+np.asarray(rgb)*mask[...,None]
    f=np.exp(-2.8*(x+.21+.5*y)**2-7*(y+.18)**2)
    light(f*(.27+grain),[29,45,69])
    for _ in range(126):
        xx,yy=rng.integers(4,w-4),rng.integers(4,max(5,int(h*.78)))
        a[yy,xx] += rng.uniform(10,85)*np.array([.72,.87,1.])
    u=x-.05
    v=y+.105
    if key=="PL039":
        ang=-.25
        uu=np.cos(ang)*u+np.sin(ang)*v
        vv=-np.sin(ang)*u+np.cos(ang)*v
        d,z=comet(uu,vv,grain)
        gy,gx=np.gradient(z,1/h,1/h)
        facing=np.clip((.50*gx+.39*gy+.70)/np.sqrt(1+gx*gx+gy*gy),0,1)
        coarse=1+1.1*grain+.046*np.sin(230*uu+36*grain)*np.cos(175*vv+32*grain)
        illum=.12+.88*facing
        rgb=np.array([158,143,130])*(illum*coarse)[...,None]+[9,10,12]
        layer(np.clip(.5-d*h,0,1),rgb)
    elif key=="PL040":
        u,v=u+.015,v+.008
        t=.21
        xx=(u*np.cos(t)+v*np.sin(t))/.306
        yy=(-u*np.sin(t)+v*np.cos(t))/.281
        r=np.hypot(xx,yy)
        z=np.sqrt(np.clip(1-r*r,0,1))
        bands=np.sin(28*(yy+.19*(1-z))+3*grain+.85*np.sin(3.6*xx))+ .41*np.sin(64*yy+13*grain)
        jet=np.exp(-((xx+.24)/.30)**2-((yy-.22)/.095)**2)
        haze=np.exp(-np.abs(r-1.018)*46)*np.clip(-xx*.52-yy*.28+.46,0,1)
        light(haze,[42,119,172])
        lit=.12+.87*np.clip(-.58*xx-.43*yy+.65*z,0,1)
        color=np.zeros(a.shape)+[157.,144.,142.]
        color+=(bands*.35+grain)[...,None]*[100,22,-75]
        color+=jet[...,None]*[41,27,9]
        color*=(lit+.09*z)[...,None]
        layer(np.clip((1-r)*h*.28+.5,0,1),color)
    elif key=="AST023":
        # Circular barycentric orbits seen in projection. Orbital radii stand
        # in a 2:1 ratio for a schematic inverse mass ratio, not a real system.
        t=.29
        xx=np.cos(t)*u+np.sin(t)*v
        yy=(-np.sin(t)*u+np.cos(t)*v)/.49
        rr=np.hypot(xx,yy)
        phi=np.arctan2(yy,xx)
        for n in (.19,.38):
            dotted=np.clip(.9+np.cos(34*phi),0,1)
            light(np.exp(-((rr-n)/.0022)**2)*dotted,[62,96,124])
        for rad,phase,sz,col in ((.19,2.51,.077,[165,216,255]),(.38,2.51+np.pi,.050,[255,176,101])):
            xi,yi=rad*np.cos(phase),rad*.49*np.sin(phase)
            cx,cy=np.cos(t)*xi-np.sin(t)*yi,np.sin(t)*xi+np.cos(t)*yi
            k=np.hypot(u-cx,v-cy)/sz
            light(.37*np.exp(-k*1.2)+.58*np.exp(-k*k*.75),col)
            z=np.sqrt(np.clip(1-k*k,0,1))
            layer(np.clip((1-k)*h*sz+.5,0,1),np.array(col)*(.71+.27*z+.055*grain)[...,None])
        light((np.exp(-(u/.0015)**2)*(abs(v)<.011)+np.exp(-(v/.0015)**2)*(abs(u)<.011))*.7,[153,197,209])
    elif key=="AST024":
        u=u-.085
        rr=np.hypot(u+.024*v,v)/.279
        mu=np.sqrt(np.clip(1-rr*rr,0,1))
        phi=np.arctan2(v,u)
        licht=.64+.285*mu
        low=.13*np.exp(-((u+.12)**2+(v-.02)**2)*40)
        gran=.17*grain+.023*np.sin(u*155+12*grain)*np.cos(v*145+18*grain)
        light(.31*np.exp(-np.abs(rr-1)*4.8)*(1+.16*np.cos(phi+.45)),[63,151,255])
        cool=(licht+low+gran)[...,None]*[159,213,254]
        layer(np.clip((1-rr)*h*.279+.5,0,1),cool)
        light(np.exp(-((x+.50)**2+(y+.14)**2)*27)*(.09+grain)**2,[33,37,57])
    elif key=="AST025":
        u,v=(u+.02)*1.13,(v+.013)*1.13
        rr=np.hypot(u,v)
        phi=np.arctan2(v,u)
        ridge=.28+.050*np.sin(3*phi+.70)+.026*np.cos(7*phi)
        clumps=np.clip(.44+2.6*grain+.24*np.sin(22*phi+rr*47),0,1)
        void=np.exp(-((rr-ridge)/.034)**2)*(np.clip(.56+.48*np.cos(phi-.9),0,1))
        light(void*clumps,[206,98,52])
        light(.70*np.exp(-((rr-ridge+.066)/.083)**2)*clumps,[68,126,175])
        for _ in range(115):
            ang=rng.uniform(-np.pi,np.pi)
            rad=rng.uniform(.18,.38)
            cx,cy=np.cos(ang)*rad,np.sin(ang)*rad*.75
            sx,sy=rng.uniform(.004,.016,2)
            flare=np.exp(-((u-cx)/sx)**2-((v-cy)/sy)**2)
            light(flare*rng.uniform(.04,.32),[232,120,93])
        light(np.exp(-(rr/.022)**2),[200,224,253])
        light(np.exp(-rr/.047)*.40,[92,149,225])
    else:
        raise KeyError(key)
    im=Image.fromarray(np.uint8(np.clip(a,0,255)))
    d=ImageDraw.Draw(im)
    if key=="AST023":
        d.text((w*.528,h*.427),"KHỐI TÂM",fill=(160,204,224),
               font=font(max(8,h//47)),anchor="ma")
    if key=="AST024":
        # Add a schematic 35:1 radius cue instead of implying a known Rigel scale.
        cx,cy=w*.24,h*.48
        d.ellipse((cx-h*.008,cy-h*.008,cx+h*.008,cy+h*.008),fill=(252,218,161))
        d.text((cx,cy+h*.043),"MẶT TRỜI",fill=(188,206,220),
               font=font(max(8,h//39)),anchor="ma")
        d.text((cx,cy+h*.082),"Tỷ lệ minh họa",fill=(156,185,208),
               font=font(max(8,h//47)),anchor="ma")
    bar=int(h*.80)
    d.rectangle((0,bar,w,h),fill=(10,17,27))
    d.line((int(w*.044),bar+1,int(w*.955),bar+1),fill=(65,103,135),width=max(1,h//430))
    title,sub=INFO[key]
    d.text((int(w*.049),int(h*.850)),title,fill=(228,239,250),font=font(max(10,h//25)),anchor="lm")
    d.text((int(w*.050),int(h*.921)),sub,fill=(164,191,215),font=font(max(8,h//40)),anchor="lm")
    d.text((int(w*.951),int(h*.850)),key,fill=(133,185,217),font=font(max(9,h//37)),anchor="rm")
    return im
