"""CPU-only procedural portraits of gas giants and Titan; no observation imagery."""
from math import cos, radians, sin

import numpy as np
from PIL import Image
from engine.canvas import Stage

LABELS = {
    'PL005': 'Minh họa Sao Mộc · Dải mây và Vết Đỏ Lớn',
    'PL006': 'Minh họa Sao Thổ · Vành đai băng, không theo tỷ lệ',
    'PL012': 'Minh họa Titan · Sương cam, không hiện bề mặt',
    'SC024': 'Minh họa Sao Mộc · Không phải ảnh quan sát',
    'SC025': 'Minh họa vành đai · Khe Cassini, không theo tỷ lệ',
}


def _mix(back, rgb, alpha):
    return back * (1 - alpha[..., None]) + np.clip(rgb, 0, 255) * alpha[..., None]


def _clouds(kind, lat, longitude):
    if kind == 'titan':
        # A warm, hazy visible-light disk: no exposed terrain.
        fluct = .45*np.sin(6*lat + .40*np.cos(3*longitude)) + .55
        return np.stack((179+23*fluct, 105+23*fluct, 51+13*fluct), axis=-1)
    if kind == 'jupiter':
        dx, dy = longitude - .20, lat + .30
        spot = np.sqrt((dx/.29)**2 + (dy/.13)**2)
        swirl = np.arctan2(dy/.13, dx/.29)
        pulse = np.exp(-spot**2*.69)
        flow = lat + .020*np.sin(longitude*8-lat*7) + .015*np.cos(longitude*19+lat*36)
        flow += .058*pulse*np.sin(swirl + spot*2.1)
        band = .51+.21*np.sin(24*flow+.20*np.cos(9*longitude))+.14*np.sin(51*flow)+.07*np.cos(89*flow+longitude*5)
        wisps = .026*(np.sin(flow*222+longitude*15)+np.sin(lat*204-longitude*11))
        n = np.clip(band+wisps, 0, 1)
        base = np.stack((125+121*n, 81+144*n, 65+130*n), axis=-1)
        storm =  .55 + .22*np.sin(18*spot-2*swirl) + .13*np.sin(9*spot+swirl)
        warm = np.stack((169+50*storm, 66+50*storm, 45+39*storm), axis=-1)
        return _mix(base, warm, np.clip((1.16-spot)*3.7, 0, .94))
    flow = lat + .007*np.sin(10*longitude-lat*3) + .004*np.cos(19*longitude+lat*12)
    band = .5 + .23*np.sin(23*flow) + .11*np.sin(51*flow+longitude*.4) + .09*np.sin(110*flow)
    return np.stack((184+62*band, 152+62*band, 111+56*band), axis=-1)


def giant_image(key, size, time=0.4):
    kind, mx, my, factor, angle, opening, flatten, seed = {
        'PL005': ('jupiter', .50, .42, .337, -8, .3, .935, 145),
        'SC024': ('jupiter', .47, .45, .458, -14, .3, .935, 146),
        'PL006': ('saturn', .50, .415, .219, -12, .438, .903, 147),
        'SC025': ('saturn', .55, .409, .229, 17, .56, .903, 148),
        'PL012': ('titan', .50, .416, .295, -7, .3, 1., 149),
    }[key]
    w, h = size
    raw = Stage(size, backdrop='space',seed=seed,time=time).image
    pixels = np.asarray(raw).astype(np.float32)
    px, py = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
    xx, yy = (px - w*mx) / (min(w,h)*factor), (py-h*my)/(min(w,h)*factor)
    c, s = cos(radians(angle)), sin(radians(angle))
    x, y = c*xx + s*yy, -s*xx+c*yy
    lat_y = y/flatten
    rho = np.hypot(x, lat_y)
    z = np.sqrt(np.maximum(0,1.-rho**2))
    lat = np.arcsin(np.clip(-lat_y,-1,1))
    longitude = np.arctan2(x,z) + (time-.4)*.12
    # Fixed upper-left light; no diffuse hard edge on the terminator.
    sunlight = -.66*x - .46*lat_y + .593*z
    intensity = .09 + .91*np.power(np.clip(sunlight,0,1),.69)
    planet = _clouds(kind,lat,longitude)*intensity[..., None]
    edge = np.clip((1-rho)*min(w,h)*factor+.5,0,1)
    if kind == 'titan':
        twilight = np.clip((sunlight+.16)*2.4,0,1)
        haze = np.exp(-((rho-1.005)/.021)**2)*(rho>0.935)*(.20+.62*twilight)
        planet = _mix(planet, np.array([253.,157.,72.]), np.clip(haze*.72,0,.8))
        pixels = _mix(pixels, np.array([237.,130.,75.]), np.clip(haze*.77*(rho>=1),0,1))
    pixels = _mix(pixels,planet,edge)
    if kind == 'saturn':
        # Axis-aligned projection of one annulus; the far half is occluded
        # by the globe and the near half may cross in front of it.
        ry = y/opening
        orbit_r = np.hypot(x,ry)
        a = np.arctan2(ry,x)
        octaves = (.085*np.cos(81*orbit_r)+.055*np.sin(217*orbit_r)+.045*np.cos(345*orbit_r))
        material = np.select(
            [(orbit_r>=1.245)&(orbit_r<1.52), (orbit_r>=1.52)&(orbit_r<1.96),
             (orbit_r>=1.96)&(orbit_r<2.035), (orbit_r>=2.035)&(orbit_r<2.3)],
            [.44,.91,.105,.74], default=0.)
        rib = np.clip(material + octaves * (material > .12),0,1)
        # Shadow ray to the same light used by the globe. An anti-aliased
        # silhouette is an artistic approximation, not ephemeris data.
        rz = ry*np.sqrt(1.-opening**2)
        ray_dot = -.66*x - .46*y + .593*rz
        near_globe2 = orbit_r**2 - ray_dot**2
        cast_shadow = np.clip((1.-near_globe2)*9.,0.,1.)*(ray_dot<0.)
        ring_light = np.clip(.82 + .16*np.cos(a + 1.9) -.57*cast_shadow, .10,1.)
        ring_rgb = np.stack((162+74*rib, 151+71*rib, 133+71*rib),axis=-1)*ring_light[...,None]
        visible = np.where(ry>=0.,1.,1.-edge)
        pixels = _mix(pixels,ring_rgb,np.clip(rib*visible,0,1))
    return Image.fromarray(np.clip(pixels,0,255).astype(np.uint8))
