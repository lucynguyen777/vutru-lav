"""Procedural portraits, not photometry, maps, or measured relief."""
import numpy as np
from PIL import Image, ImageDraw

from engine.canvas import Stage, font

CAPTIONS = {
    'PL007': ('Sao Thiên Vương', 'Vành mảnh, trục quay nghiêng'),
    'PL008': ('Sao Hải Vương', 'Dải mây sáng trong khí quyển'),
    'PL026': ('Io', 'Đồng bằng sáng và miệng núi lửa tối'),
    'PL027': ('Callisto', 'Bề mặt tối với nhiều hố va chạm sáng'),
    'PL028': ('Triton', 'Đồng bằng băng và các vệt tối'),
}


def portrait(key, size):
    w, h = size
    seed = int(key[2:])
    rgb = np.array(Stage(size, backdrop='space', seed=seed).image, dtype=np.float32)
    rad = min(w, h)*(.216 if key == 'PL007' else .306)
    yy, xx = np.ogrid[:h,:w]
    x, y = (xx-w*.54)/rad, (yy-h*.398)/rad
    rho = np.hypot(x, y)
    root = np.sqrt(np.maximum(0, 1-rho**2))
    lat = np.arcsin(np.clip(-y,-1,1))
    lon = np.arctan2(x, root)
    sunset = np.clip(-.51*x-.42*y+.75*root, 0, 1)
    mask = np.clip((1-rho)*rad+.5,0,1)
    rng = np.random.default_rng(seed)
    noise = sum(np.sin((f*(.78*lon+.63*lat)+p))*np.cos(f*(.52*lon-.83*lat)+q)/2**i
                for i,(f,p,q) in enumerate(zip((6,13,26,53,108),rng.uniform(0,6,5),rng.uniform(0,6,5))))
    add = lambda ar, scale: ar[..., None]*np.asarray(scale)
    def put(layer, alpha):
        return rgb*(1-alpha[..., None])+layer*alpha[..., None]

    if key == 'PL007':
        # Nearly vertical on screen: the illustrative view is not an ephemeris.
        tilt = np.deg2rad(74)
        along = x*np.cos(tilt)+y*np.sin(tilt)
        across = -x*np.sin(tilt)+y*np.cos(tilt)
        bands = .6*np.cos(12*along)+.22*np.cos(33*along+.25*noise)
        surface = np.array([123,192,190])+add(bands,(12,15,15))
        distance = np.hypot(along, across/.46)
        ring = sum(strength*np.exp(-((distance-r)/thickness)**2)
                   for r,thickness,strength in [(1.22,.010,.33),(1.32,.011,.28),(1.43,.014,.53),(1.59,.011,.24)])
        halo = np.exp(-((rho-1.006)/.019)**2)*(rho>1)*sunset*.34
        rgb = put(np.array([119,191,202]),halo)
    elif key == 'PL008':
        flow = lat+.035*np.sin(7*lon+4*lat)+.014*np.cos(15*lon+16*lat)
        bands = np.cos(25*flow)+.26*np.cos(62*flow)
        wisps = sum(np.exp(-((flow-b+.02*np.cos(12*lon))/t)**2)
                    *np.exp(-((lon-c)/s)**2)
                    for b,c,t,s in [(.36,-.27,.020,.55),(-.16,.22,.021,.43),(.18,.36,.012,.33)])
        surface = np.array([84,135,179])+add(bands,(8,12,11))+add(wisps,(118,104,68))
    elif key == 'PL026':
        surface = np.array([200,170,99])+add(noise,(19,23,22))
        for cx,cy,scale in [(-.31,.20,.19),(.25,-.27,.21),(.36,.26,.10),(-.63,-.39,.12),(-.10,-.50,.10)]:
            distance = np.hypot((lon-cx)/1.3,lat-cy)/scale
            stain = np.exp(-((distance-1.1)/.42)**2)*(.55+.16*noise)
            caldera = np.exp(-distance**4*2.8)
            surface += add(stain, (30,-62,-62))-add(caldera,(132,110,68))
    elif key == 'PL027':
        surface = np.array([100,89,80])+add(noise,(14,15,14))
        for cx,cy,r in zip(rng.uniform(-1.1,1.1,44),rng.uniform(-1,1,44),rng.uniform(.018,.111,44)):
            dist = np.hypot(lon-cx,lat-cy)/r
            surface += add(np.exp(-((dist-1)/.27)**2)*49 - np.exp(-dist**4)*20,(1,1,1))
        dist = np.hypot(lon+.33,lat-.16)
        surface += add(sum(np.exp(-((dist-r)/.019)**2) for r in (.14,.23,.33)),(32,30,25))
    else:
        reg = .5+.5*np.tanh((lat+.1+.17*noise)*2.3)
        surface = np.array([162,167,159])+add(reg,(35,37,31))+add(noise,(8,7,7))
        for a,b in [(-.54,-.35),(-.18,-.49),(.15,-.24),(.38,-.42)]:
            dx = lon-a
            trail = np.exp(-((lat-b+.22*dx)/(.025+.07*np.maximum(dx,0)))**2)
            trail *= np.exp(-np.maximum(dx,0)*4.3)*np.clip(dx*48,0,1)
            surface -= add(trail,(83,83,67))
    light = .14+.86*sunset**.76
    rgb = put(surface*light[..., None], mask)
    if key == 'PL007':
        ring *= np.where(across>=0,1,1-mask)
        rgb = put(np.array([169,183,192]),np.clip(ring,0,1))
    im = Image.fromarray(np.clip(rgb,0,255).astype(np.uint8))
    draw = ImageDraw.Draw(im)
    draw.rectangle((0,round(h*.759),w,h),fill=(10,17,27))
    draw.line((w*.046,h*.759,w*.954,h*.759),fill=(115,153,171),width=max(1,w//820))
    draw.text((w*.046,h*.794),CAPTIONS[key][0],font=font(max(12,w//34),True),fill=(244,246,238))
    draw.text((w*.046,h*.874),CAPTIONS[key][1],font=font(max(9,w//60)),fill=(218,229,235))
    draw.text((w*.954,h*.968),'MINH HỌA • KHÔNG THEO TỶ LỆ',font=font(max(8,w//81)),
              anchor='rb',fill=(170,195,208))
    return im
