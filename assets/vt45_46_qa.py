"""Educational outer-planet and deep-sea asset plates, procedural CPU only."""
from functools import lru_cache
import math
import numpy as np
from PIL import Image, ImageDraw
from engine.canvas import ICE, GOLD, WHITE, Stage, font
from assets.vt44_45_qa import world, place

TITLES={
 'PL014': ('Sao Diêm Vương', 'Đĩa và băng bề mặt minh họa · Không phải ảnh New Horizons'),
 'SC037': ('Đáy biển thủy nhiệt', 'Bố cục minh họa · Không chỉ một địa điểm đã đo'),
 'FX015': ('Cột chất lưu và hạt khoáng', 'Hạt sáng là quy ước đồ họa · Không mô tả nước sôi'),
 'GEO030': ('Ống khói thủy nhiệt', 'Hình dáng tổng hợp · Mảng màu không xác định loại khoáng'),
 'BIO008': ('Giun ống thủy nhiệt', 'Minh họa hình thái bên ngoài · Không theo tỉ lệ'),
}
CYAN=(116,184,194)
DARK=(12,34,47)

def text(d,p,s,n=23,col=WHITE,b=False):
    d.text(p,s,font=font(n,b),fill=col)

def leader(d,points,pos,s,col=ICE):
    d.line(points,fill=col,width=2)
    x,y=points[0]
    d.ellipse((x-3,y-3,x+3,y+3),fill=col)
    text(d,pos,s,22,col,True)

def light(im):
    x,y=np.meshgrid(np.linspace(0,1,1280),np.linspace(0,1,720))
    field=.56*np.exp(-((x-.31+.18*y)/.49)**2-((y-.58)/.46)**2)
    field+=.16*np.exp(-((x-.64)/.32)**2-((y-.59)/.27)**2)
    im.paste((45,97,111),(0,0,*im.size),Image.fromarray(np.uint8(np.clip(field,0,1)*255)))

def ridge(d, pts, color):
    d.polygon(pts,fill=color)

@lru_cache(maxsize=16)
def chimney(w,h,seed):
    rng=np.random.default_rng(seed)
    y,x=np.ogrid[:h,:w]
    v=y/h
    ctr=w*(.50+.032*np.sin(v*19)+.017*np.cos(v*53))
    width=w*(.21+.30*v**1.7+.024*np.sin(v*22)+.016*np.sin(5+v*77))
    u=(x-ctr)/width
    outer=np.clip((1-np.abs(u))*w*.28,0,1)
    hollow=np.sqrt(np.maximum(0,1-u*u))
    ridges=np.sin(9*u+5*v+1.7*np.sin(12*v))*.13+np.cos(u*28+v*39)*.08
    rock=(.35+.47*hollow-.15*u+ridges+.09*np.sin(v*97+u*14))
    vein=np.exp(-((np.cos(15*u+2*v+np.sin(8*v))-.92)/.10)**2)*.29
    grain=rng.normal(0,.038,(h,w))
    c=np.clip((rock+grain)[...,None]*np.array([121,155,156])+vein[...,None]*np.array([82,52,31]),0,255)
    outer*=np.clip((y+1)/2,0,1)
    tile=Image.fromarray(np.uint8(np.dstack((c,outer*255))))
    d=ImageDraw.Draw(tile)
    d.ellipse((.32*w,0,.70*w,.065*h),fill=(68,103,109),outline=(104,144,150),width=2)
    d.ellipse((.39*w,.012*h,.64*w,.042*h),fill=(12,27,31))
    return tile

def mount(im,x,y,w,h,seed):
    ImageDraw.Draw(im).ellipse((x-w*.58,y+h-16,x+w*.58,y+h+6),fill=(23,46,54))
    tile=chimney(w,h,seed)
    im.paste(tile,(x-w//2,y),tile)

def tube(d,x,y,h,lean,shade):
    ts=np.linspace(0,1,26)
    points=[(float(x+lean*t**1.65+3*math.sin(t*math.pi)),float(y-h*t)) for t in ts]
    w=max(5,round(h*.076))
    color=tuple(round(x*shade) for x in (208,206,175))
    d.line(points,fill=(29,49,55),width=w+5)
    d.line(points,fill=color,width=w)
    d.line([(a-w*.20,b) for a,b in points],fill=tuple(round(x*.85) for x in color),width=max(1,w//4))
    px,py=points[-1]
    for i in range(5):
        c=tuple(round(k*min(1.0,shade*(.69+i*.075))) for k in (250,126,104))
        end=(px+(i-2)*w*.36+lean*.08,py-w*(1.34-abs(i-2)*.22))
        d.line([(px,py),end],fill=c,width=max(2,w//5))
        xx,yy=end
        d.ellipse((xx-2.8,yy-2.8,xx+2.8,yy+2.8),fill=c)

def tube_bed(d,x,y,scale,seed):
    rng=np.random.default_rng(seed)
    group=[(rng.uniform(-110,110),rng.uniform(-30,23),rng.uniform(48,130),rng.uniform(-30,35)) for _ in range(20)]
    for dx,dy,h,lead in sorted(group,key=lambda a:a[1]):
        tube(d,x+dx*scale,y+dy*scale,h*scale,lead*scale,.78+.19*(dy+30)/53)

def plume(im,cx,cy,t, strength=1):
    x,y=np.meshgrid(np.arange(1280),np.arange(720))
    dy=np.maximum(0.,cy-y)
    sway=dy*.24+19*np.sin(dy/90+1.1*t)*np.minimum(1,dy/80)
    width=12+dy*.19
    horiz=(x-cx-sway)/width
    cloud=np.exp(-horiz*horiz)*np.exp(-dy/190)*(y<cy)
    cloud*=np.clip((y-148)/35,0,1)
    cloud*=.48+.19*np.sin(x/14+dy/20-t*5)+.14*np.cos(dy/16-x/26+t*3)
    im.paste((87,125,135),(0,0,*im.size),Image.fromarray(np.uint8(np.clip(cloud*255*strength,0,255))))
    d=ImageDraw.Draw(im)
    rng=np.random.default_rng(4615)
    for _ in range(94):
        phase,offset,weight=rng.uniform(0,1),rng.normal(0,.32),rng.uniform(.25,1)
        yy=(phase+t*.37)%1*235
        xx=cx+yy*.24+19*math.sin(yy/90+1.1*t)*min(1,yy/80)+offset*(14+yy*.19)
        opacity=min(1,yy/27,(235-yy)/35,max(0,(cy-yy-148)/35))*weight
        if opacity<.15:
            continue
        r0=.5+1.75*opacity*strength
        c=tuple(round(a+b*opacity) for a,b in ((61,49),(99,52),(109,52)))
        d.ellipse((xx-r0,cy-yy-r0,xx+r0,cy-yy+r0),fill=c)

def seafloor(im,k):
    d=ImageDraw.Draw(im)
    ridge(d,[(0,545),(240,488),(387,501),(526,473),(795,503),(973,467),(1280,515),(1280,720),(0,720)],(26,54,64))
    ridge(d,[(0,612),(151,563),(368,567),(617,538),(828,580),(1015,543),(1280,555),(1280,720),(0,720)],(35,62,67))
    rng=np.random.default_rng(4621)
    for _ in range(300):
        x,y=rng.uniform(-10,1280),rng.uniform(540,725)
        rr=rng.uniform(1,8)*(y-495)/190
        c=tuple(round(v+rng.uniform(0,34)) for v in (39,67,68))
        d.polygon(((x-rr,y),(x-.6*rr,y-rr*.4),(x+.5*rr,y-rr*.6),(x+rr,y+.4*rr)),fill=c)
    return d

def plate(k,t):
    if k=='PL014':
        im=Stage((1280,720),seed=4514).image
        place(im, world(214,True),622,377)
        d=ImageDraw.Draw(im)
        d.text((53,628),'Đồng bằng băng sáng được cách điệu để dễ nhận ra.',font=font(22),fill=ICE)
        return im
    im=Stage((1280,720),seed=463,backdrop='water').image
    light(im)
    d=seafloor(im,k)
    if k=='BIO008':
        mount(im,361,319,150,225,9)
        tube_bed(ImageDraw.Draw(im),613,565,2.35,16)
        d=ImageDraw.Draw(im)
        leader(d,[(677,183),(773,235),(894,235)],(902,215),'Chùm mang đỏ',GOLD)
        leader(d,[(701,461),(815,449),(921,449)],(928,430),'Ống bảo vệ')
    elif k=='GEO030':
        mount(im,694,324,174,250,19)
        mount(im,517,213,298,383,24)
        d=ImageDraw.Draw(im)
        leader(d,[(522,226),(741,199),(886,199)],(903,181),'Miệng thoát')
        leader(d,[(592,458),(794,465),(913,465)],(926,447),'Thân ống khoáng',GOLD)
    elif k=='SC037':
        mount(im,729,333,166,199,17)
        mount(im,486,305,232,295,22)
        plume(im,486,309,t,.86)
        tube_bed(ImageDraw.Draw(im),718,575,1.15,18)
        tube_bed(ImageDraw.Draw(im),301,601,.95,25)
        d=ImageDraw.Draw(im)
        leader(d,[(501,374),(683,253),(899,253)],(906,234),'Ống khói khoáng')
        leader(d,[(748,477),(817,528),(971,528)],(982,510),'Cụm giun ống',GOLD)
    elif k=='FX015':
        mount(im,505,416,253,218,32)
        plume(im,504,424,t,1.08)
        d=ImageDraw.Draw(im)
        leader(d,[(574,302),(775,297),(910,297)],(919,278),'Hạt lơ lửng')
        text(d,(822,417),'Chất lưu nóng hòa trộn',24,WHITE)
        text(d,(822,456),'với nước xung quanh.',24,WHITE)
    return im

def preview(k,size,time=.4):
    if k not in TITLES:
        raise ValueError(k)
    im=plate(k,float(np.clip(time,0,1)))
    d=ImageDraw.Draw(im)
    main,qualifier=TITLES[k]
    text(d,(54,41),main,38,b=True)
    text(d,(55,99),qualifier,21,ICE)
    return im if tuple(size)==im.size else im.resize(size,Image.Resampling.LANCZOS)
