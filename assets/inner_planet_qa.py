"""Original CPU terrain/planet artwork, qualitatively informed by NASA Science.

No image, DEM or mapped surface data is sampled. Rotation is illustrative, not
timed to astronomical rates; crater coordinates are synthetic. Earth coastline
outlines are schematic. Jezero does not reproduce a rover photograph or map.
"""
from functools import lru_cache
import math

import numpy as np
from PIL import Image, ImageDraw

from engine.canvas import Stage


SOURCES = {
    'PL001': 'https://science.nasa.gov/mercury/facts/',
    'PL002': 'https://science.nasa.gov/venus/venus-facts/',
    'PL003': 'https://science.nasa.gov/earth/facts/',
    'PL004': 'https://science.nasa.gov/mars/facts/',
    'SC020': 'https://science.nasa.gov/resource/perseverance-view-of-the-delta-in-jezero-crater/',
}
LABELS = {
    'PL001': 'Miệng hố va chạm và dải vật liệu bật ra · Minh họa',
    'PL002': 'Lớp mây che bề mặt · Màu minh họa',
    'PL003': 'Đại dương, lục địa và mây · Đường bờ giản lược',
    'PL004': 'Bụi ôxit sắt và chỏm băng · Minh họa',
    'SC020': 'Trầm tích châu thổ cổ Jezero · Minh họa, không phải bản đồ',
}


@lru_cache(maxsize=5)
def _waves(seed):
    rng = np.random.default_rng(seed)
    dirs = rng.normal(size=(24, 3))
    dirs /= np.linalg.norm(dirs, axis=1, keepdims=True)
    return dirs, rng.uniform(0, math.tau, 24)


def _noise(x, y, z, seed, bands=(3.4, 8.1, 18.6, 47.2, 111.2, 218.1)):
    dirs, phases = _waves(seed)
    value = np.zeros_like(x)
    for i, f in enumerate(bands):
        for j in range(4):
            ix = i*4+j
            a, b, c = dirs[ix] * f
            value += (.5**i)*.29*np.sin(a*x+b*y+c*z+phases[ix])
    return value


def _mix(a, b, amount):
    t = np.asarray(amount)[..., None]
    return np.asarray(a)*(1-t) + np.asarray(b)*t


@lru_cache(maxsize=2)
def _craters(seed, count):
    rng = np.random.default_rng(seed)
    coords = rng.normal(size=(count, 3))
    coords /= np.linalg.norm(coords, axis=1, keepdims=True)
    radii = np.exp(rng.uniform(np.log(.020), np.log(.165), count))
    # Distinct large impact basins, deliberately not geographic coordinates.
    coords[:2] = [(-.37, .34, .864), (.36, -.36, .861)]
    coords /= np.linalg.norm(coords, axis=1, keepdims=True)
    radii[:2] = (.265, .177)
    return coords, radii, rng.uniform(.35, 1., count)


def _impacts(x, y, z, light, seed, count, rays):
    shade = np.zeros_like(x)
    coords, radii, strengths = _craters(seed, count)
    for index, ((a, b, c), r, opacity) in enumerate(zip(coords, radii, strengths)):
        # Skip non-visible basins. Chord distance is continuous at the limb.
        if (c*np.cos(light[0])+a*np.sin(light[0])) < -.22:
            continue
        distance = np.sqrt(np.maximum(2-2*(a*x+b*y+c*z), 0)) / r
        delta = np.arctan2(y-b, x-a)
        age = (.62+.38*np.cos(2*delta+index))
        distance *= 1+.033*np.sin(5*delta+index)+.019*np.sin(8*delta-index)
        rim = np.exp(-((distance-1.00)/.098)**2)*age
        ejecta = np.exp(-((distance-1.14)/.26)**2)
        bowl = np.maximum(1-distance**2, 0.)**1.55
        grad = np.clip((.60*(x-a)-.72*(y-b)) / r, -1, 1)
        shade += opacity*(.17*rim-.16*bowl-.10*grad*rim+.059*ejecta)
        if rays and index in (0, 6, 12, 32, 52, 67):
            angle = np.arctan2(y-b, x-a)
            fingers = (.5+.5*np.cos(angle*12+np.sin(angle*7)))**12
            shade += opacity*.14*fingers*np.exp(-((distance-1.6)/1.10)**2)*(distance>.96)
    return shade


# Hand-drawn landmarks in lon/lat for an explicitly schematic world globe.
_LAND = (
    ((-168,65),(-160,71),(-142,69),(-125,71),(-113,74),(-92,72),(-84,66),
     (-64,64),(-59,53),(-68,49),(-79,45),(-74,39),(-80,29),(-81,24),(-90,30),
     (-98,24),(-89,20),(-85,17),(-76,8),(-81,8),(-89,16),(-98,17),(-108,25),
     (-115,30),(-124,46),(-132,57),(-145,60),(-153,57),(-166,55)),
    ((-82,8),(-78,9),(-73,12),(-62,10),(-51,4),(-35,-7),(-42,-21),(-55,-34),
     (-64,-40),(-68,-54),(-74,-53),(-76,-40),(-72,-24),(-75,-14),(-81,-5)),
    ((-73,77),(-61,83),(-30,82),(-19,76),(-25,67),(-42,59),(-55,64),(-60,73)),
    ((-12,35),(0,37),(11,35),(31,32),(37,24),(50,12),(44,2),(39,-13),(33,-26),
     (24,-35),(15,-31),(11,-18),(13,-7),(1,5),(-10,5),(-17,14),(-15,25)),
    ((-10,36),(0,42),(-5,48),(6,51),(12,55),(5,62),(18,71),(39,69),(55,75),
     (84,74),(115,74),(148,71),(180,68),(174,58),(158,60),(141,51),(137,43),
     (127,41),(122,31),(115,22),(109,17),(101,8),(98,17),(88,22),(80,9),
     (74,12),(69,24),(60,26),(57,16),(49,12),(42,17),(35,29),(30,38),
     (22,39),(20,46),(15,40),(10,44),(4,42)),
    ((-10,50),(-3,50),(1,53),(-5,59),(-9,56)),
    ((-25,64),(-14,64),(-13,67),(-23,67)),
    ((45,-13),(51,-15),(47,-26),(43,-24)),
    ((113,-22),(119,-15),(127,-15),(135,-11),(143,-15),(147,-18),(154,-27),
     (151,-37),(138,-39),(132,-34),(117,-36),(113,-30)),
    ((130,-4),(143,-5),(151,-10),(145,-11),(134,-8),(129,-7)),
    ((167,-44),(174,-40),(177,-36),(178,-41),(171,-46)),
)


@lru_cache(maxsize=1)
def _land_atlas():
    im = Image.new('L', (1441, 721))
    d = ImageDraw.Draw(im)
    for pts in _LAND:
        # Rounded corners preserve the intentionally abstract geography.
        points = np.asarray(pts, dtype=float)
        for _ in range(2):
            after = np.roll(points,-1,axis=0)
            a,b = .80*points+.20*after,.20*points+.80*after
            points = np.stack((a,b),axis=1).reshape(-1,2)
        d.polygon([((lon+180)*4, (90-lat)*4) for lon, lat in points], fill=255)
    return np.asarray(im)


def _surface(n, x, y, z, yaw, tilt, light):
    lat = np.arcsin(np.clip(y, -1, 1))
    lon = np.arctan2(x, z)
    v = _noise(x, y, z, n)
    fine = _noise(x, y, z, n+21, (18., 44., 110., 257.))
    if n == 1:
        crater = _impacts(x,y,z,(yaw,tilt),141,118,True)
        amount = np.clip(.51+.27*v+.12*fine+crater, 0, 1)
        return _mix((37,33,29),(221,211,195),amount)
    if n == 2:
        # Broad soft swirls in the upper cloud deck, not a view of solid crust.
        flow = 5*lat + 1.8*np.sin(lon*2.0+lat*2) + .62*np.cos(4*lon-3*lat)
        band = .13*np.sin(flow)+.075*np.cos(2.6*flow+v*1.3)
        t = np.clip(.66+band+.13*v+.075*fine, 0, 1)
        return _mix((118,85,62),(255,235,195),t)
    if n == 3:
        # Hide polygon simplification with low-amplitude edge details; do not
        # use this for geography instruction or claim surveyed coastlines.
        latd, lond = np.degrees(lat), np.degrees(lon)
        coast_x = (lond+180+fine*1.6)%360
        coast_y = np.clip(90-latd+fine*1.6,0,180)
        land = _land_atlas()[np.int32(coast_y*4), np.int32(coast_x*4)]/255.
        sea = _mix((8,31,74),(23,110,157),np.clip(.37+v*.19+fine*.03,0,1))
        desert = np.exp(-((latd-23)/13.)**2)*np.clip((lond+32)/31,0,1)*np.clip((104-lond)/54,0,1)
        vegetation = _mix((41,81,56),(122,149,93),np.clip(.52+v*.4+fine*.18,0,1))
        landrgb = _mix(vegetation,(201,163,105),desert*.81)
        surface = _mix(sea,landrgb,land)
        ice = np.clip((abs(latd)-68+v*6)/12,0,1)*.88
        surface = _mix(surface,(201,222,225),ice)
        band = np.sin(13*lat+4*np.sin(2.6*lon)+v*2.2)
        clouds = np.clip((v*.61+fine*.21+band*.17-.04)*2.9,0,.95)
        return _mix(surface,(232,243,244),clouds)
    crater = _impacts(x,y,z,(yaw,tilt),332,57,False)
    dark = np.clip(.5+.6*v+.18*fine+crater*.55,0,1)
    # Rift-shaped dark region is synthetic rather than a Valles Marineris map.
    canyon = np.exp(-((lat+.11+.042*np.sin(17*lon))/.045)**2)*np.exp(-((lon+.22)/.49)**6)
    rock = _mix((83,39,30),(228,144,93),np.clip(dark-.16*canyon,0,1))
    polar = np.clip((lat-1.12+v*.24)/.23,0,1)*.88
    return _mix(rock,(227,230,222),polar)


def _paint(im, cx, cy, radius, n, time, yaw_offset=0.0, tilt_offset=0.0):
    # Each planet has a distinct surface function and rim treatment. The
    # background shown beneath pixels outside the sphere remains untouched.
    initial_yaw = (0., -.12, -.34, -.17)[n-1]
    yaw = initial_yaw+.115*time+yaw_offset
    tilt = (.035, .04, .31, .32)[n-1]+tilt_offset
    pad = (.025, .085, .065, .029)[n-1]
    span = radius*(1+pad*3)
    l, r = max(0, math.floor(cx-span)), min(im.width, math.ceil(cx+span)+1)
    t, b = max(0, math.floor(cy-span)), min(im.height, math.ceil(cy+span)+1)
    if l >= r or t >= b:
        return
    yy, xx = np.mgrid[t:b, l:r].astype(np.float32)
    u, w = (xx-cx)/radius, (cy-yy)/radius
    rr = np.sqrt(u*u+w*w)
    dep = np.sqrt(np.maximum(1-rr*rr,0))
    py = w*np.cos(tilt)+dep*np.sin(tilt)
    q = dep*np.cos(tilt)-w*np.sin(tilt)
    px = u*np.cos(yaw)+q*np.sin(yaw)
    pz = q*np.cos(yaw)-u*np.sin(yaw)
    mu = -.62*u+.43*w+.654*dep
    if n != 1:
        tint = ((0,0,0),(255,180,120),(67,149,234),(209,112,75))[n-1]
        glow = np.exp(-np.maximum(rr-1,0)/max(pad*.44,.015))*np.clip((mu+.12)*.95,.01,1.)*(rr>=1)
        glow *= (.27,.35,.53,.225)[n-1]
        old = np.asarray(im.crop((l,t,r,b)))
        im.paste(Image.fromarray(np.uint8(_mix(old,tint,glow))),(l,t))
    lit = .11+.89*np.maximum(mu,0)**.72
    if n == 2:
        lit = .16+.84*np.maximum(mu,0)**.57
    rgb = _surface(n,px,py,pz,yaw,tilt,mu)*lit[...,None]
    if n != 1:
        limb = np.exp(-np.maximum(1-rr,0)/.029)*np.maximum(mu,0)
        rgb = _mix(rgb,tint,limb*(.08,.28,.46,.16)[n-1])
    alpha = np.clip((1-rr)*radius+.55,0,1)
    im.paste(Image.fromarray(np.uint8(np.clip(rgb,0,255))), (l,t),
             Image.fromarray(np.uint8(alpha*255)))


def draw_planet(prop, n):
    """Place the model in a reusable scene using the existing Stage z-queue."""
    stage = prop.stage
    x, y, z = stage.project(prop.point((0,0,0)))
    radius = 1.03*prop.scale
    if max(stage.near,radius) < z < stage.far:
        # Rotation in previews and a gentle orientation response to camera motion.
        view = np.asarray(stage.eye)-prop.center
        off = .16*(math.atan2(view[0],view[2])-.42)
        stage.queue.append((z, _paint,(stage.image,x,y,radius*stage.scale/z,n,stage.time,off)))


def render_planet(n, size, time):
    stage = Stage(size,seed=340+n,backdrop='space',time=time)
    _paint(stage.image, size[0]*.50, size[1]*.397, size[1]*.357,n,time)
    return stage


JEZERO_EYE = (2.56,1.0,7.02)
JEZERO_TARGET = (-.38,.05,-2.15)
JEZERO_FOV = 43


def _fan(x, z):
    """Asymmetric fan with stepped lithologic ledges, not a height survey."""
    center = -.92+.24*np.sin(z*.65)
    width = 3.35+.38*np.cos(z*.85)
    side = (x-center)/width
    irregular = .064*np.sin(3.0*x-1.52*z)+.055*np.cos(4.6*x+1.37*z)
    footprint = np.sqrt(abs(side)**3.5 + abs((z+2.55)/2.45)**3.2) + irregular
    # Layer intersections exposed on the broad eroded front of the delta.
    body = np.clip(.99-footprint,0,.74)
    terraced = body*.62 + .64*(np.floor(12*body)/12)
    mesa = 2.48*terraced + .08*np.sin(2.5*x+z*1.33)*np.clip(body*6,0,1)
    base = .04*np.sin(x*2.1+z*1.83)+.031*np.cos(5.62*z+x*1.8)
    return -.93 + mesa + base


def _relief(x, z):
    rim = np.exp(-((z+8.6-.50*np.sin(x*.77))/1.53)**2)
    wall = rim*(1.26+.46*np.sin(.44*x+1.8)+.11*np.cos(1.88*x)+.14*np.sin(x*2.1))
    minor = .012*np.sin(10.8*x-4.7*z)+.019*np.cos(13.0*z+3.8*x)
    return _fan(x,z)+wall+minor


def jezero_rover_y(x, z, scale):
    # Upgraded wheel axis -.53 and tread radius .315; median contact plane
    # approximates the six wheel contacts, not a suspension simulation.
    heights=[float(_relief(x+dx*scale,z+dz*scale))
             for dx in (-1.18,-.16,.95) for dz in (-.84,.84)]
    return float(np.median(heights))+.845*scale+.012


def jezero_contact_shadow(stage,x,z,scale):
    center=(x+.15*scale,z-.06*scale)
    for factor,col in ((1.,(100,67,53)),(.75,(91,61,50))):
        pts=[]
        for a in np.linspace(0,2*np.pi,43,endpoint=False):
            u=center[0]+1.8*scale*factor*np.cos(a)
            v=center[1]+1.02*scale*factor*np.sin(a)
            pts.append((u,float(_relief(u,v))+.036,v))
        stage.poly(pts,col)



def draw_jezero(stage):
    # Distant crater wall plus faceted, layered dry outcrops and close regolith.
    # This runs in world's stage units, allowing perspective and parallax.
    rng = np.random.default_rng(423)
    stage.draw.rectangle((0,0,stage.w,stage.h),fill=(119,91,82))
    for sy in range(stage.h):
        frac = min(1.,sy/(stage.h*.69))
        rgb = tuple(int(a+(b-a)*frac) for a,b in zip((50,51,66),(200,129,85)))
        stage.draw.line((0,sy,stage.w,sy),fill=rgb)
    x, z = np.linspace(-14,14,185), np.linspace(-16,7.7,166)
    xx,zz=np.meshgrid(x,z)
    yy=_relief(xx,zz)
    points=np.stack((xx,yy,zz),axis=-1)
    flat=points.reshape(-1,3)-stage.eye
    depths=flat@stage.forward
    screen=np.stack((stage.w*.5+stage.scale*(flat@stage.right)/np.maximum(stage.near,depths),
        stage.h*.46-stage.scale*(flat@stage.up)/np.maximum(stage.near,depths)),axis=1)
    screen=screen.reshape(*xx.shape,2)
    zzdep=depths.reshape(xx.shape)
    elevation = yy+.032*xx
    normal_x = (yy[:-1,1:]-yy[:-1,:-1])/(x[1]-x[0])
    normal_z = (yy[1:,:-1]-yy[:-1,:-1])/(z[1]-z[0])
    sunlight = np.maximum(.28,(.51*normal_x + .66 - .55*normal_z) / np.sqrt(1+normal_x**2+normal_z**2))
    level = np.clip((yy[:-1,:-1]+.94)*.59,0,1)
    rough = .035*np.sin(11.3*xx[:-1,:-1]+8.4*zz[:-1,:-1])+rng.normal(0,.051,level.shape)
    stripe = .17*np.sin(31.5*(yy[:-1,:-1]+xx[:-1,:-1]*.016))*(.34+.65*level)
    color = _mix((126,78,58),(222,151,104),np.clip(.30+.33*level+rough+stripe,0,1))
    d = zzdep[:-1,:-1]
    color = color*np.clip(.58+.51*sunlight,0,1.12)[...,None]
    haze = np.clip((d-8.2)/27,0,.46)
    color = np.uint8(np.clip(_mix(color,(183,120,91),haze),0,255))
    inside=(d > stage.near) & (zzdep[:-1,1:]>stage.near) & (zzdep[1:,1:]>stage.near) & (zzdep[1:,:-1]>stage.near)
    edge = (d+zzdep[:-1,1:]+zzdep[1:,1:]+zzdep[1:,:-1])*.25
    for j,i in zip(*np.nonzero(inside)):
        pts=screen[[j,j,j+1,j+1],[i,i+1,i+1,i]]
        lo=np.minimum.reduce(pts,axis=0)
        hi=np.maximum.reduce(pts,axis=0)
        if hi[0] < 0 or lo[0] >= stage.w or hi[1] < 0 or lo[1] >= stage.h:
            continue
        depth = edge[j,i]
        tint = color[j,i]
        stage.queue.append((depth,stage.draw.polygon,
            ([(float(a),float(b)) for a,b in pts],tuple(tint))))
        if level[j,i] < .055 or abs(normal_z[j,i])+abs(normal_x[j,i]) < .32:
            continue
        # Trace strata across cell boundaries (rather than colouring individual
        # blocks by height alone). Fine dark seam beneath a brighter layer lip.
        h = elevation[[j,j,j+1,j+1],[i,i+1,i+1,i]]
        strata_lo = max(0,math.ceil((float(min(h))+.88)*10))
        strata_hi = math.floor((float(max(h))+.88)*10)
        for band_idx in range(strata_lo,strata_hi+1):
            cutoff = band_idx*.1-.88
            section = []
            for k in range(4):
                q=(k+1)%4
                if not min(h[k],h[q]) <= cutoff < max(h[k],h[q]):
                    continue
                f=(cutoff-h[k])/(h[q]-h[k])
                section.append(tuple(pts[k]+f*(pts[q]-pts[k])))
            for q in range(0,len(section)-1,2):
                stratum = tuple(np.uint8(np.clip(tint*(.80 if band_idx%4 else .69),0,255)))
                stage.queue.append((depth-.0002,stage.draw.line,
                    (section[q]+section[q+1],stratum,max(1,stage.w//940))))
    # Foreground scale cues; every stone anchored to the same height field.
    for x0,z0,r in zip(rng.uniform(-8,8,360),rng.uniform(-8,6,360),
                       np.exp(rng.uniform(np.log(.013),np.log(.155),360))):
        elev = float(_relief(x0,z0))
        grey = (95,66,60) if rng.random() < .28 else (157,103,77)
        ring = []
        for a in np.linspace(0, math.tau, 7, endpoint=False):
            m = r*rng.uniform(.78,1.31)
            gx,gz = x0+m*np.cos(a),z0+m*np.sin(a)
            ring.append((gx,elev+.015,gz))
        top = (x0-r*.19, elev+r*rng.uniform(.46,.80),z0-r*.13)
        for k in range(len(ring)):
            lit = .76+.19*np.cos(k*.90-1.00)
            stage.poly((ring[k],ring[(k+1)%len(ring)],top),
                       tuple(np.uint8(np.array(grey)*lit)))
    return stage
