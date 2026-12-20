"""Deterministic CPU stage with perspective, textured spheres and vector props."""
from functools import lru_cache
from math import cos, pi, sin, tan
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

TAU = 2 * pi
INK = (7, 13, 29)
ICE = (119, 206, 230)
GOLD = (247, 176, 99)
MINT = (120, 224, 182)
PINK = (216, 139, 192)
WHITE = (225, 238, 247)
SLATE = (69, 103, 137)


def unit(vector):
    vector = np.asarray(vector, dtype=float)
    length = np.linalg.norm(vector)
    if length < 1e-6:
        raise ValueError('Degenerate camera vector')
    return vector / length


@lru_cache(maxsize=24)
def font(size, bold=False):
    name = 'DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf'
    candidates = [name, str(Path('/usr/share/fonts/truetype/dejavu') / name)]
    for candidate in candidates:
        try:
            return ImageFont.truetype(candidate, size)
        except OSError:
            continue
    raise RuntimeError('Install DejaVu Sans to render Vietnamese overlays')


def ellipse_path(radius, y=0, ratio=1, count=96, phase=0):
    return [(radius*cos(a+phase), y, radius*ratio*sin(a+phase)) for a in np.linspace(0, TAU, count)]


def tone(color, light):
    return tuple(int(np.clip(c*light, 0, 255)) for c in color)


class Stage:
    def __init__(self, size, eye=(3.4, 2.2, 6.6), target=(0, 0, 0), fov=36, seed=0,
                 backdrop='space', time=0, near=.08, far=180, up=(0, 1, 0)):
        self.w, self.h = size
        self.eye = np.array(eye, dtype=float)
        self.forward = unit(np.asarray(target)-self.eye)
        self.right = unit(np.cross(self.forward, up))
        self.up = np.cross(self.right, self.forward)
        self.scale = self.h / (2*tan(fov*pi/360))
        self.near, self.far = near, far
        self.rng = np.random.default_rng(seed)
        self.time = time
        self.queue = []
        self.backdrop = backdrop
        self.image = self.background(backdrop)
        self.draw = ImageDraw.Draw(self.image)

    def background(self, style):
        w, h = self.w, self.h
        top, bottom = {
            'space': ((9, 13, 33), (11, 25, 46)), 'water': ((12, 51, 65), (5, 17, 30)),
            'mars': ((38, 29, 43), (122, 64, 46)), 'ice': ((13, 28, 55), (32, 68, 89)),
            'lab': ((22, 42, 59), (10, 22, 39)), 'board': ((17, 34, 52), (8, 17, 34)),
            'land': ((31, 53, 65), (56, 75, 65)), 'amber': ((69, 43, 36), (111, 81, 45)),
        }[style]
        yy, xx = np.ogrid[:h, :w]
        blend = yy[..., None]/h
        shade = 1.14 - .36*((xx-w*.52)/w)**2 - .28*((yy-h*.40)/h)**2
        colors = np.asarray(top)*(1-blend) + np.asarray(bottom)*blend
        im = Image.fromarray(np.uint8(np.clip(colors*shade[..., None], 0, 255)))
        draw = ImageDraw.Draw(im)
        if style == 'space':
            # Sky positions are stable in world space while the camera moves.
            for p, intensity in zip(self.rng.normal(size=(460, 3)), self.rng.uniform(.3, .85, 460)):
                x, y, depth = self.project(unit(p)*85)
                if self.near < depth < self.far:
                    draw.point((x, y), fill=tone(ICE, intensity))
        return im

    def project(self, p):
        v = np.asarray(p) - self.eye
        depth = float(v @ self.forward)
        div = max(depth, self.near)
        return (self.w*.5 + self.scale*(v @ self.right)/div,
                self.h*.46 - self.scale*(v @ self.up)/div, depth)

    def line(self, points, color=ICE, width=2):
        points = [self.project(p) for p in points]
        for a, b in zip(points, points[1:]):
            if self.near <= min(a[2], b[2]) and max(a[2], b[2]) <= self.far:
                self.queue.append(((a[2]+b[2])/2, self.draw.line, (a[:2]+b[:2], color, width)))

    def poly(self, points, color, outline=None):
        points = [self.project(p) for p in points]
        depths = [p[2] for p in points]
        if min(depths) >= self.near and max(depths) <= self.far:
            self.queue.append((np.mean(depths), self.draw.polygon, ([p[:2] for p in points], color, outline)))

    def box(self, p, size, color=SLATE):
        x, y, z = p
        a, b, c = np.asarray(size)/2
        corners = [(x+dx*a,y+dy*b,z+dz*c) for dx,dy,dz in [
            (-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)]]
        for face, coef in zip([(0,1,2,3),(4,5,6,7),(0,4,7,3),(1,5,6,2),(3,2,6,7),(0,1,5,4)],
                              [.66,.92,.7,.85,1.16,.52]):
            self.poly([corners[i] for i in face], tone(color, coef), tone(color, .55))

    def dot(self, p, radius, color=WHITE):
        x,y,z = self.project(p)
        if self.near < z < self.far:
            r = max(.35, radius*self.scale/z)
            self.queue.append((z, self.draw.ellipse, ((x-r,y-r,x+r,y+r), color)))

    def sphere(self, p, radius, colors, kind='rock', seed=1, flatten=1, phase=0):
        x,y,z = self.project(p)
        if z <= max(self.near, radius) or z > self.far:
            return
        r = radius*self.scale/z
        if x+r < 0 or x-r >= self.w or y+r < 0 or y-r >= self.h:
            return
        args = (x, y, r, colors, kind, seed, flatten, phase)
        self.queue.append((z, self._sphere, args))

    def _sphere(self, x, y, r, colors, kind, seed, flatten, phase):
        x0, x1 = max(0,int(x-r)), min(self.w,int(x+r)+1)
        y0, y1 = max(0,int(y-r*flatten)), min(self.h,int(y+r*flatten)+1)
        if x0 >= x1 or y0 >= y1:
            return
        yy, xx = np.ogrid[y0:y1,x0:x1]
        u, v = (xx-x)/max(r,.5), (yy-y)/max(r*flatten,.5)
        d2 = u*u+v*v
        depth = np.sqrt(np.clip(1-d2,0,1))
        lat = np.arcsin(np.clip(-v,-1,1))
        lon = np.arctan2(u, depth)+phase
        n = np.sin(3*lon+seed*.71)*np.cos(4*lat)+.42*np.cos(11*lon-7*lat+seed)+.19*np.sin(30*lon+17*lat)
        blend = np.clip(.5+n*.36,0,1)
        light = np.clip(-.48*u-.35*v+.8*depth,.12,1)
        if kind in ('gas','storm','cloud'):
            blend = .53+.34*np.sin(22*lat+1.1*n)+.11*np.sin(51*lat+n)
            if kind == 'storm':
                storm = ((u-.35)/.22)**2 + ((v-.30)/.10)**2
                blend = np.where(storm < 1, .85+.12*np.sin(14*storm), blend)
            if kind == 'cloud':
                blend = .62+.24*np.sin(10*lat+2*n)
        elif kind == 'earth':
            blend = np.where(n>.28, .83, .12)
            blend = np.where(abs(v)>.86, 1, blend)
        elif kind in ('crater','ice','pluto','io','europa','mare','polar','herschel','rift','dual'):
            rng = np.random.default_rng(seed)
            for a,b,k in rng.uniform((-1,-1,.035),(1,1,.23),size=(27,3)):
                f = np.sqrt((u-a)**2+(v-b)**2)/k
                blend = np.clip(blend + .19*np.exp(-((f-1)*7)**2) - .24*(f<.81),0,1)
            if kind == 'ice':
                blend *= .62+.38*(abs(np.sin(19*lon+14*lat+n*2))>.15)
            if kind == 'europa':
                fissure = abs(np.sin(18*lon+13*lat+2*np.sin(4*lat)))
                blend = np.where(fissure<.16, .10, .68+.26*blend)
            if kind == 'mare':
                blend *= np.where((u+.30)**2+3*(v+.18)**2<.24,.46,1)
            if kind == 'polar':
                blend *= np.where(v<-.53,.48,1)
            if kind == 'herschel':
                crater = ((u-.22)**2+(v+.01)**2)/.11
                blend = np.where(crater<.80,.19+.46*np.exp(-crater*12),blend+.18*np.exp(-((crater-1)*7)**2))
            if kind == 'rift':
                blend *= np.where(abs(v+.22*np.sin(lon*1.2))<.045,.33,1)
            if kind == 'dual':
                blend *= np.where(u+.28*v<-.17,.36,1.26)
            if kind == 'pluto':
                hx, hy = (u-.28)*3.5, -(v-.14)*3.7
                heart = (hx*hx+hy*hy-1)**3-hx*hx*hy**3
                blend = np.where(heart<0, .98, blend*.75)
        elif kind in ('dry','lava','cmb'):
            wave = np.cos((2+seed%7)*lon-5*lat)*np.sin(8*lat+seed)+.35*np.sin(14*lon+23*lat)
            blend = np.clip(.5+wave*.42,0,1)
            if kind == 'lava':
                blend = np.where(abs(np.sin(lon*19+lat*11+n))<.16,1,blend*.43)
            if kind == 'cmb':
                blend = np.clip(.5+wave*.33+.15*np.sin(37*lon)*np.cos(51*lat),0,1)
                light = np.ones_like(depth)
        elif kind == 'star':
            light = .64 + .36*depth
            blend = .57+.25*np.sin(24*lat+n*8)+.12*np.cos(31*lon+50*lat)
        elif kind == 'slice':
            blend = np.clip(d2*1.12,0,1)
            blend = np.floor(blend*4)/4
            light = .85+.15*depth
        elif kind == 'glass':
            blend = np.clip(.35+.58*d2+.1*n,0,1)
            light = .56+.36*np.maximum(light, .25)
        blend = np.clip(blend,0,1)
        if len(colors) == 3:
            i = np.minimum(blend*2,1)[...,None]
            j = np.maximum(blend*2-1,0)[...,None]
            rgb = np.asarray(colors[0])*(1-i)+np.asarray(colors[1])*(i-j)+np.asarray(colors[2])*j
        else:
            rgb = np.asarray(colors[0])*(1-blend[...,None])+np.asarray(colors[1])*blend[...,None]
        rgb = np.uint8(np.clip(rgb*light[...,None],0,255))
        alpha = np.uint8(np.clip((1-np.sqrt(d2))*max(r,.5),0,1)*255)
        self.image.paste(Image.fromarray(rgb), (x0,y0), Image.fromarray(alpha))

    def finish(self):
        for _, draw, args in sorted(self.queue, key=lambda it: -it[0]):
            draw(*args)
        self.queue.clear()
        return self.image


class Prop:
    """Place reusable stage geometry in world units."""
    def __init__(self, stage, center=(0,0,0), scale=1):
        self.stage, self.center, self.scale = stage, np.asarray(center), scale
        self.rng, self.time = stage.rng, stage.time

    def point(self, p):
        return self.center + self.scale*np.asarray(p)

    def line(self, points, color=ICE, width=2):
        self.stage.line([self.point(p) for p in points], color, width)

    def poly(self, points, color, outline=None):
        self.stage.poly([self.point(p) for p in points], color, outline)

    def dot(self, p, radius, color=WHITE):
        self.stage.dot(self.point(p), radius*self.scale, color)

    def sphere(self, p, radius, colors, kind='rock', seed=1, flatten=1, phase=0):
        self.stage.sphere(self.point(p), radius*self.scale, colors, kind, seed, flatten, phase)

    def box(self, p, size, color=SLATE):
        self.stage.box(self.point(p), np.asarray(size)*self.scale, color)
