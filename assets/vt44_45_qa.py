"""Procedural, explicitly illustrative moon, dwarf planet, and camera checks."""
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageOps
from engine.canvas import ICE, GOLD, WHITE, Stage, font

LABELS={
 'SC026': ('Ganymede · Bề mặt băng có rãnh', 'Địa hình tổng hợp · Không phải bản đồ đã đo'),
 'FX008': ('Cực quang Ganymede', 'Dải sáng và màu minh họa · Không phải ảnh cực tím'),
 'PL013': ('Ganymede', 'Đĩa mô phỏng · Vị trí địa hình chỉ để minh họa'),
 'CAM030': ('Giữ khung khi đổi sang mô hình', 'Kiểm thử camera với hai hình tổng hợp đã đăng ký vị trí'),
 'SC027': ('Sao Diêm Vương · Băng và cao nguyên', 'Bề mặt tổng hợp · Không theo địa hình thật'),
}

def ease(a):
    a=float(np.clip(a,0,1))
    return a*a*(3-2*a)

@lru_cache(maxsize=16)
def world(size, pluto):
    side=2*size+4
    rr=float(size)
    y,x=np.ogrid[:side,:side]
    x=(x-(size+1.5))/rr
    y=(y-(size+1.5))/rr
    rad=x*x+y*y
    z=np.sqrt(np.maximum(0.,1-rad))
    noise=.24*np.sin(17*x+9*y+2*z)+.15*np.cos(21*y-4*z)+.09*np.sin(65*x+21*y+3*z)
    if pluto:
        a=np.hypot((x+.16+.18*y)/.22,(y+.02)/.36)
        b=np.hypot((x-.13+.23*y)/.25,(y+.11)/.26)
        plain=np.clip((1.12-np.minimum(a,b)+noise*.13)*7,0,1)
        terrain=.38*np.sin(8*x+4*y+2*z)+.22*np.cos(13*y-3*x+4*z)+.19*np.sin(28*x*y+8*y)+.09*np.cos(39*x+14*np.sin(y*6))
        surface=np.asarray((138,89,66))+terrain[...,None]*np.array([65,43,35])
        surface=surface*(1-plain[...,None])+plain[...,None]*np.array([207,193,161])
        cellular=(np.abs(np.sin(x*33+y*13))+.65*np.abs(np.sin(y*31-x*4)))*plain*.11
        surface+=cellular[...,None]*np.array([29,29,27])
    else:
        zone=.48+.25*np.sin(x*6+y*7+3*z)+.18*np.cos(8*y-5*x+3*z)
        bright=np.clip((zone-.36)*2.2,0,1)
        groove=np.cos(x*115+y*73+9*np.sin(y*8)+7*noise)
        stripe=(np.maximum(0,np.abs(groove)-.65)*1.25)*bright
        base=87+87*bright+stripe*38+noise*21
        rng=np.random.default_rng(4401)
        for _ in range(44):
            cx,cy=rng.uniform(-1,1,2)
            crater_r=rng.uniform(.016,.075)
            d=np.hypot(x-cx,y-cy)
            base+=17*np.exp(-((d-crater_r)/.007)**2)-15*np.exp(-(d/(crater_r*.63))**2)
        surface=base[...,None]*np.array([1.,.93,.86])
    light=.36+.66*np.maximum(0,(-.47*x-.37*y+.79*z))
    rgb=np.uint8(np.clip(surface*light[...,None],0,255))
    alpha=np.uint8(np.clip((1-np.sqrt(rad))*rr+.45,0,1)*255)
    return Image.fromarray(np.dstack([rgb,alpha]))

def place(im, tile, cx, cy):
    im.paste(tile,(round(cx-tile.width/2),round(cy-tile.height/2)),tile)

def title(d,key):
    main,small=LABELS[key]
    d.text((54,43),main,font=font(37,True),fill=WHITE)
    d.text((55,99),small,font=font(22),fill=ICE)

def note(d,pts,xy,txt,col=ICE):
    d.line(pts,fill=col,width=2)
    d.ellipse((pts[0][0]-3,pts[0][1]-3,pts[0][0]+3,pts[0][1]+3),fill=col)
    d.text(xy,txt,font=font(23,True),fill=col)

def aurora(im,cx,cy,r,t):
    w,h=im.size
    overlay=np.asarray(im,dtype=float).copy()
    y,x=np.ogrid[:h,:w]
    v=(x-cx)/r
    fade=np.clip((.93-np.abs(v))*2,0,.9)
    for i in range(4):
        ridge=cy-r*(.73+.055*i-.42*v*v)+r*.028*np.sin(7*v+1.2*i+t*1.5)
        texture=.54+.2*np.sin(v*32+2*i+t)+.19*np.sin(v*61-i)
        density=fade*np.exp(-((y-ridge)/(3.7+i*1.1))**2)*texture
        overlay+=density[...,None]*np.array([73+i*11,84-i*8,148])
    return Image.fromarray(np.uint8(np.clip(overlay,0,255)))

def cam_base(t):
    im=Stage((1280,720),seed=451).image
    tile=world(184,True)
    x,y=602,375
    first=ImageOps.grayscale(tile).convert('RGBA')
    first.putalpha(tile.getchannel('A'))
    blend=ease((t-.22)/.55)
    place(im,Image.blend(first,tile,blend),x,y)
    d=ImageDraw.Draw(im)
    d.rounded_rectangle((335,158,868,598),radius=16,outline=(71,104,142),width=2)
    for vx,vy in ((355,180),(848,180),(355,575),(848,575)):
        d.line((vx-9,vy,vx+9,vy),fill=ICE,width=2)
        d.line((vx,vy-9,vx,vy+9),fill=ICE,width=2)
    title(d,'CAM030')
    d.text((923,247),'Cùng tâm',font=font(27,True),fill=WHITE)
    d.text((923,292),'Cùng cỡ đĩa',font=font(25),fill=ICE)
    d.text((923,337),'Không phóng máy',font=font(23),fill=ICE)
    d.rounded_rectangle((923,401,1181,411),5,fill=(39,60,81))
    if blend>.002:
        d.rounded_rectangle((923,401,923+258*blend,411),5,fill=GOLD)
    d.text((368,622),'Mẫu đầu và mẫu đích đều là CGI, không dùng ảnh quan sát.',font=font(20),fill=ICE)
    return im

def outer_image(key,size,time=.4):
    t=float(np.clip(time,0,1))
    if key=='CAM030':
        im=cam_base(t)
    elif key in LABELS:
        im=Stage((1280,720),seed=4408).image
        r=194 if key in ('SC026','SC027','FX008') else 220
        cx,cy=(526,396) if key!='PL013' else (647,374)
        place(im,world(r,key=='SC027'),cx,cy)
        if key=='FX008':
            im=aurora(im,cx,cy,r,t)
        d=ImageDraw.Draw(im)
        title(d,key)
        if key=='SC026':
            note(d,[(598,327),(721,248),(854,248)],(865,230),'Dải sáng và rãnh')
            note(d,[(553,464),(752,511),(865,511)],(875,493),'Vùng tối có hố',GOLD)
        elif key=='FX008':
            note(d,[(567,255),(724,234),(850,234)],(862,216),'Dải gần cực')
            d.text((792,432),'Ganymede có từ trường riêng.',font=font(22),fill=WHITE)
            d.text((792,470),'Màu tím là quy ước đồ họa.',font=font(20),fill=ICE)
        elif key=='SC027':
            note(d,[(487,400),(746,277),(860,277)],(873,259),'Đồng bằng sáng',ICE)
            d.text((815,441),'Băng nitơ ở đồng bằng;',font=font(21),fill=WHITE)
            d.text((815,477),'núi có thể gồm băng nước.',font=font(21),fill=WHITE)
        else:
            d.text((53,627),'Miền tối nhiều hố đối lập với miền sáng có rãnh.',font=font(22),fill=ICE)
    else:
        raise ValueError(key)
    return im if tuple(size)==im.size else im.resize(size,Image.Resampling.LANCZOS)
