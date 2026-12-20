"""Procedural M31 illustration, not a telescope image or photometric simulation."""
from math import radians
import numpy as np
from PIL import Image, ImageDraw


def render_andromeda(image, *, scale=1., tilt_deg=77., roll_deg=-16.):
    if not 0 <= tilt_deg < 90 or scale <= 0:
        raise ValueError('Tilt and scale outside illustration range')
    w,h=image.size
    yy,xx=np.ogrid[:h,:w]
    x=(xx-w*.51)/(w*.41*scale)
    y=(yy-h*.399)/(w*.41*scale)
    a=radians(roll_deg)
    u=x*np.cos(a)+y*np.sin(a)
    v=-x*np.sin(a)+y*np.cos(a)
    q=np.cos(radians(tilt_deg))
    r=np.hypot(u,v/max(.05,q))
    phi=np.arctan2(v/max(.05,q),u)
    warp=.009*np.sin(10*u)+.008*np.cos(20*u)
    near=np.exp(-.5*((v-.046*np.sin(u*2)-.033)/(0.018+.012*np.abs(u)))**2)
    inner=np.exp(-.5*((v+warp+.016)/(0.011+.009*np.abs(u)))**2)
    dust=1-.73*near*np.exp(-(u/.80)**4)-.48*inner*np.exp(-(u/.97)**4)
    dust=np.clip(dust,.22,1)
    spiral=.73+.27*np.cos(2*phi-5.7*np.log(r+.29))
    disc=np.exp(-2.45*r)*np.exp(-(r/1.10)**5)*spiral*dust
    haze=np.exp(-3.2*np.hypot(u,v/.41))*.10
    bulb=np.exp(-np.hypot(u,v/.47)*8.6)*(.65+.35*dust)
    irregular=1+.10*np.sin(53*u+19*v)*np.sin(11*u-163*v)+.043*np.sin(313*u+71*v)
    light=(disc*.74+haze)*irregular
    rgb=np.asarray(image,dtype=float).copy()
    rgb+=light[:,:,None]*np.array([121,157,216]) + bulb[:,:,None]*np.array([224,185,130])
    out=Image.fromarray(np.clip(rgb,0,255).astype(np.uint8))
    # Seeded resolved-looking knots inside the disk. Locations are synthetic.
    d=ImageDraw.Draw(out)
    rng=np.random.default_rng(31077)
    for _ in range(round(320*w/1280)):
        uu=rng.uniform(-.94,.94)
        vv=rng.normal(.035,.10)*max(.45,q*3)
        rr=np.hypot(uu,vv/q)
        if rr>.98 or rng.random()>.58:
            continue
        xp=round(w*.51+w*.41*scale*(uu*np.cos(a)-vv*np.sin(a)))
        yp=round(h*.399+w*.41*scale*(uu*np.sin(a)+vv*np.cos(a)))
        if not (0<=xp<w and 0<=yp<int(h*.79)):
            continue
        base=out.getpixel((xp,yp))
        mix=int(rng.integers(15,65))
        d.point((xp,yp),tuple(min(255,b+delta) for b,delta in zip(base,(mix//2,mix,int(mix*1.4)))))
    return out
