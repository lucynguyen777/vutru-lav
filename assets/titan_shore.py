"""A synthetic Titan shoreline and methane rain effect (colors are illustrative)."""
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw
from engine.canvas import WHITE, ICE, font

LABELS={
    'SC019':'Bờ hồ giả lập · Không phải ảnh Cassini hoặc Huygens',
    'FX012':'Mưa methane minh họa · Không mô phỏng giọt đo thực',
}

def _coast(x):
    return .73+.033*np.cos(x*7.3)+.021*np.sin(x*18.1)+.005*np.sin(37*x+.7)-.19*np.exp(-((x-.074)/.16)**2)

def _surface(size, cloud):
    w,h=size
    y,x=np.ogrid[0:1:h*1j,0:1:w*1j]
    v=np.broadcast_to(y,(h,w))
    haze=np.exp(-((v-.42)/.28)**2)
    bank=.47+.032*np.sin(15*x)+.012*np.sin(50*x)+.006*np.sin(105*x)
    hill=(v>bank)&(v<.56)
    land=v>_coast(x)
    stripe=(.55+.45*np.sin(117*y+4*np.sin(23*x)))
    water=(v>.54)&~land&~hill
    r=np.stack((76+85*haze,51+47*haze,49+12*haze),axis=-1)
    cloud_density=np.zeros((h,w))
    for cx,cy,rx,ry in ((.12,.23,.24,.04),(.39,.235,.22,.030),(.64,.26,.23,.036),(.83,.28,.27,.043),(.45,.134,.30,.021)):
        cl=np.exp(-((x-cx)/rx)**4-((y-cy)/ry)**2)
        cloud_density=np.maximum(cloud_density,cl)
    r-=cloud_density[:,:,None]*np.array([39,36,26])*(1 if cloud else .59)
    r[hill]=(101,65,53)
    brown=np.clip(8*np.sin(29*x+65*y)+5*np.sin(113*x+33*y)*np.cos(103*y-31*x)+3*np.cos(188*x+238*y),-17,21)
    r[land]=np.array([79,56,55])+brown[land,None]*np.array([1.2,1,.8])
    sheen=11*np.exp(-((x-.53)/.28)**2)+9*stripe*np.cos(18*x+y*20)
    r[water]=np.array([67,52,55])+np.broadcast_to(sheen,(h,w))[water,None]*np.array([1.9,1.1,.76])
    rim=abs(v-_coast(x))<.00275
    r[rim]=(179,125,89)
    return Image.fromarray(np.clip(r,0,255).astype(np.uint8))

@lru_cache(maxsize=1)
def _drops():
    rng=np.random.default_rng(12019)
    return rng.random((240,4))

def rain(image,time):
    w,h=image.size
    d=ImageDraw.Draw(image)
    for i,(xi,yi,speed,depth) in enumerate(_drops()):
        x=(xi + time*(.083+.03*speed))%1.
        y=(yi+time*(.45+.43*speed))%1.
        y=.24+.51*y
        rr=(.005+depth*.015)*h
        if y<_coast(x)-.013 and .09<x<.94:
            shade=tuple(round(base+depth*gain) for base,gain in ((115,81),(92,44),(84,33)))
            d.line((x*w,y*h,x*w+.24*rr,y*h+rr),fill=shade,width=max(1,round(w*.0017*depth)))
        if i%17==0 and .32<x<.89 and .93<((yi+time*.83)%1):
            sy=.58+speed*.093
            sw=(1+depth*5)*w/1280
            d.ellipse((x*w-sw,sy*h-sw*.3,x*w+sw,sy*h+sw*.3),outline=(172,112,89))
    return image

def titan_view(key,size,time=.4):
    im=_surface(size,key=='FX012')
    w,h=size
    if key=='FX012':
        rain(im,time)
    draw=ImageDraw.Draw(im)
    title='Mưa methane trên Titan' if key=='FX012' else 'Bờ hồ hydrocarbon trên Titan'
    draw.text((w*.058,h*.071),title,fill=WHITE,font=font(max(10,w//31),True))
    if key=='SC019':
        path=[(w*.68,h*.59),(w*.76,h*.46),(w*.87,h*.46)]
        draw.line(path,fill=ICE,width=max(1,w//720))
        draw.text((w*.69,h*.402),'Mặt hồ minh họa',fill=WHITE,font=font(max(9,w//52)))
    return im
