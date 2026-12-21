"""Analytic lighting over synthetic icy terrain; no raster maps or mission data."""
import numpy as np
from PIL import Image, ImageDraw
from engine.canvas import Stage, font


MOONS = {
    'PL029': ('Charon', 'Mũ cực tối và dải hẻm vực', (157, 166, 173), 18),
    'PL030': ('Mimas', 'Bồn va chạm lớn và đỉnh trung tâm', (155, 161, 171), 38),
    'PL031': ('Tethys', 'Hố va chạm rộng và một đới rãnh lớn', (173, 175, 169), 17),
    'PL032': ('Dione', 'Mạng đứt gãy sáng trên băng', (147, 164, 175), 25),
    'PL033': ('Rhea', 'Hai miền mật độ hố khác nhau', (170, 167, 156), 51),
}


def field(key, x, y):
    """Projected synthetic height and color detail, in arbitrary art units."""
    _, _, color, count = MOONS[key]
    rng = np.random.default_rng(int(key[2:]))
    noise = sum(.48**i/(1+f/19)*np.sin(f*(x*.78+y*.46)+p)*np.cos(f*(y*.84-x*.55)+q)
                for i,(f,p,q) in enumerate(zip((7,19,41,93,169),rng.uniform(0,6,5),rng.uniform(0,6,5))))
    h = .013*noise
    albedo = noise[...,None]*np.array([11,9,7])+np.array(color,dtype=float)
    craters = []
    if key == 'PL030':
        craters.append((-.34,.03,.355,1.55))
    elif key == 'PL031':
        craters.append((-.43,-.25,.31,.64))
    for _ in range(count):
        a,b = rng.uniform(-.86,.86,2)
        if a*a+b*b < .84:
            r = rng.uniform(.021,.10)
            if key == 'PL033':
                r *= 1.47 if a<.05 else .61
            if not (key in ('PL030','PL031') and np.hypot(a-craters[0][0],b-craters[0][1])<.37):
                craters.append((a,b,r,rng.uniform(.55,1.16)))
    for a,b,r,d in craters:
        q = np.hypot((x-a)*(1+.29*abs(a)),(y-b)*(1+.33*abs(b)))/r
        rim = np.exp(-((q-1)/.175)**2)
        bowl = np.maximum(0, 1-q*q)**1.3
        h += r*d*(.16*rim-.38*bowl)
        albedo += (rim*9-bowl*12)[...,None]
        if r>.30 and key=='PL030':
            h += .079*np.exp(-(q/.165)**2)
    if key=='PL029':
        cap=.5+.5*np.tanh((-y-.55+.115*np.cos(4*x)+noise*.067)*16)
        albedo+=cap[...,None]*np.array([26,-34,-58])
        d=y-(.16+.15*x+.05*np.sin(12*x)-.02*np.cos(27*x))
        h -= .029*np.exp(-(d/.032)**2)
        albedo += (-20*np.exp(-(d/.05)**2))[...,None]
    elif key=='PL031':
        d=x-(.31+.27*y+.085*np.sin(13*y)+.028*np.cos(24*y))
        h -= .028*np.exp(-(d/.043)**2)
        albedo += (-27*np.exp(-(d/.06)**2))[...,None]
    elif key=='PL032':
        for slope,shift in ((.57,-.19),(.69,-.031),(.46,.045),(-.82,.12)):
            d=y-slope*x-shift-.036*np.cos(16*x+slope)-.019*np.sin(31*x)
            gate=np.exp(-((x-.25)/.60)**4)*(.72+.28*np.cos(8*x+shift*17)**2)
            h -= .016*np.exp(-(d/.018)**2)*gate
            albedo += (22*np.exp(-((d+.016)/.022)**2)*gate)[...,None]
    return h,albedo


def portrait(key, size):
    w,h=size
    scale=min(w,h)*.31
    yy,xx=np.mgrid[:h,:w].astype(np.float64)
    xo, yo = (xx-w*.528)/scale, (yy-h*.397)/scale
    angle={'PL029':-.12,'PL030':.24,'PL031':-.13,'PL032':.19,'PL033':-.08}[key]
    c,s=np.cos(angle),np.sin(angle)
    x,y = c*xo+s*yo,-s*xo+c*yo
    rho = np.hypot(x,y)
    z = np.sqrt(np.maximum(0,1-rho**2))
    height,rgb=field(key,x,y)
    gy,gx=np.gradient(height)
    # Project local height gradients back to camera x/y, soften far-limb relief.
    nx,ny = xo-gx*scale*z*.57,yo-gy*scale*z*.57
    n=np.maximum(1e-8,np.sqrt(nx**2+ny**2+z**2))
    light=np.clip((-.61*nx-.39*ny+.689*z)/n,0,1)
    rgb*= (.105+.895*light**.77)[...,None]
    base=np.array(Stage(size, backdrop='space',seed=int(key[2:])+51).image,dtype=float)
    alpha=np.clip((1-rho)*scale+.5,0,1)[...,None]
    im=Image.fromarray(np.clip(base*(1-alpha)+rgb*alpha,0,255).astype(np.uint8))
    d=ImageDraw.Draw(im)
    name,sub,_,_=MOONS[key]
    d.rectangle((0,round(h*.759),w,h),fill=(10,17,27))
    d.line((w*.046,h*.759,w*.954,h*.759),fill=(115,153,171),width=max(1,w//820))
    d.text((w*.046,h*.794),name,font=font(max(12,w//34),True),fill=(244,246,238))
    d.text((w*.046,h*.874),sub,font=font(max(9,w//60)),fill=(218,229,235))
    d.text((w*.954,h*.968),'MINH HỌA • KHÔNG THEO TỶ LỆ',font=font(max(8,w//81)),
           anchor='rb',fill=(170,195,208))
    return im
