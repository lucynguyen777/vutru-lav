"""Five CPU illustrations for ice, visible-light spectroscopy and sky phenomena."""
import colorsys
import math

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter
from engine.canvas import ICE, WHITE, GOLD, Stage, font

NOTES = {
    'GEO003': ('Lõi băng phân lớp', 'Mặt cắt minh họa · Không gán niên đại cho các lớp'),
    'SC082': ('Bàn quang phổ', 'Đường sáng minh họa · Không phải phép đo'),
    'EQ013': ('Máy quang phổ ánh sáng', 'Sơ đồ thiết bị · Không phải bản vẽ chế tạo'),
    'FX003': ('Vệt sao băng', 'Mô phỏng nét sáng trong khí quyển · Không theo tỉ lệ'),
    'AST020': ('Sao chổi và bụi', 'Mô hình minh họa · Không thể hiện quỹ đạo đã đo'),
}

def line_text(d, xy, message, sz=22, color=WHITE, bold=False):
    d.text(xy, message, font=font(sz,bold), fill=color)

def haze(image, density, color):
    image.paste(color,(0,0,*image.size),Image.fromarray(np.uint8(255*np.clip(density,0,1))))

def ice():
    im=Stage((1280,720),backdrop='lab').image
    d=ImageDraw.Draw(im)
    d.ellipse((280,515,1035,605),fill=(14,24,36))
    d.rounded_rectangle((225,489,1070,559),radius=28,fill=(45,69,91),outline=ICE,width=2)
    x0,y0,w,h=282,266,674,214
    y,x=np.ogrid[:h,:w]
    depth=np.sqrt(np.clip(1-((y-h/2)/(h/2))**2,0,1))
    ripple=np.cos(x*math.pi/33+0.65*np.sin(y/23)+0.44*np.sin(y/7))
    bands=.65+.25*(ripple**6)+.09*np.sin(x/4+y/18)
    glow=.57+.5*np.exp(-((y-57)/79)**2)+.08*np.sin(x/36+y/35)
    noise=np.random.default_rng(411).normal(0,2.3,(h,w))
    rgb=(bands*glow*(.61+.39*depth))[...,None]*np.array([137,205,229])+noise[...,None]
    tile=Image.fromarray(np.asarray(np.clip(rgb,0,255),np.uint8))
    im.paste(tile,(x0,y0))
    d.ellipse((x0-72,y0,x0+72,y0+h-1),fill=(99,157,180),outline=(177,231,244),width=2)
    d.ellipse((x0-61,y0+13,x0+60,y0+h-14),outline=(129,201,224),width=2)
    d.arc((x0-71,y0,x0+71,y0+h-1),168,296,fill=(187,225,241),width=3)
    rng=np.random.default_rng(4103)
    for _ in range(85):
        px,py=rng.integers([375,290],[938,462]); rr=int(rng.integers(1,5))
        d.ellipse((px-rr,py-rr,px+rr,py+rr),outline=(172,216,225),width=1)
    d.line((554,239,554,215,488,215),fill=ICE,width=2)
    d.line((833,441,905,486,905,583),fill=ICE,width=2)
    line_text(d,(399,176),'Các dải băng',25,ICE,True)
    line_text(d,(798,593),'Bọt khí minh họa',22,ICE,True)
    return im

def spectrometer(lab):
    im=Stage((1280,720),backdrop='lab').image
    d=ImageDraw.Draw(im)
    if lab:
        d.polygon([(26,430),(1097,430),(1242,563),(28,563)],fill=(47,69,90))
        d.polygon([(28,563),(1242,563),(1242,590),(28,590)],fill=(27,40,56))
        for x in range(90,1120,95):
            d.line((x,437,x+90,548),fill=(64,83,101),width=2)
        d.rounded_rectangle((108,184,350,335),16,fill=(22,33,49),outline=(63,99,127),width=3)
        for x in range(126,334,32):
            d.line((x,314,x,205),fill=(45,68,88))
        for y in range(213,316,22):
            d.line((122,y,334,y),fill=(45,68,88))
        d.line([(123+i*2,295-11*math.sin(i/9)-18*math.cos(i/17)) for i in range(103)],fill=ICE,width=3)
    else:
        d.ellipse((133,490,1138,571),fill=(13,23,35))
    d.polygon([(182,332),(984,332),(1111,417),(286,417)],fill=(58,83,109))
    d.polygon([(286,417),(1111,417),(1111,512),(286,512)],fill=(33,59,81))
    d.polygon([(182,332),(286,417),(286,512),(182,421)],fill=(23,41,60))
    d.rounded_rectangle((306,433,1048,493),10,fill=(17,28,47),outline=(112,154,182),width=2)
    d.rounded_rectangle((209,337,386,385),9,fill=(18,31,47),outline=ICE,width=2)
    d.ellipse((351,345,376,375),fill=(250,240,208))
    d.line((373,359,591,359),fill=(245,237,219),width=5)
    for y in range(318,401,10):
        d.line((591,y,647,y+17),fill=(145,193,217),width=3)
    for i in range(11):
        rgb=tuple(int(245*v) for v in colorsys.hsv_to_rgb(.73-i*.073,.76,1))
        yy=302+12*i
        d.line((646,368,902,yy),fill=rgb,width=3)
        d.rectangle((904,yy-3,918,yy+3),fill=rgb)
    d.line((923,294,923,430),fill=WHITE,width=3)
    line_text(d,(247,390),'Ánh sáng vào',20)
    line_text(d,(543,447),'Cách tử',23,ICE,True)
    line_text(d,(865,447),'Cảm biến',23,ICE,True)
    line_text(d,(391,548 if not lab else 610),'Mỗi bước sóng lệch theo góc khác nhau',22,ICE)
    return im

def sky(meteor, t):
    im=Stage((1280,720),seed=431).image
    d=ImageDraw.Draw(im)
    yy,xx=np.ogrid[:720,:1280]
    if meteor:
        haze(im,.40*np.exp(-((yy-470+.09*xx)/90)**2),(70,111,141))
        d.polygon([(0,589),(151,541),(254,565),(364,503),(470,551),(651,522),(797,572),(927,528),(1092,574),(1279,544),(1279,720),(0,720)],fill=(15,25,39))
        p=(round(565+350*t),round(255+132*t))
        layer=Image.new('RGB',im.size); ld=ImageDraw.Draw(layer)
        for i in range(57,0,-1):
            x=p[0]-6*i; y=p[1]-2.26*i
            strength=((57-i)/57)**1.7
            col=tuple(round(v*strength) for v in (243,170,80))
            rr=1+i*.085
            ld.line((x,y,x+6,y+2.26),fill=col,width=max(2,round(rr)))
        im=ImageChops.add(im,layer.filter(ImageFilter.GaussianBlur(7)))
        im=ImageChops.add(im,layer)
        d=ImageDraw.Draw(im)
        d.line((p[0]-58,p[1]-22,*p),fill=(255,226,173),width=3)
        d.ellipse((p[0]-3,p[1]-3,p[0]+3,p[1]+3),fill=(255,245,220))
    else:
        cx,cy=431+round(38*t),357-round(15*t)
        dist=np.hypot((xx-cx)/75,(yy-cy)/53)
        haze(im,.69*np.exp(-dist**1.35),(169,203,209))
        u=np.maximum(xx-cx,0)
        dust=.58*np.exp(-((yy-cy-.18*u-.00028*u*u)/(28+u*.095))**2)*np.exp(-u/390)*(xx>=cx)
        ion=.55*np.exp(-((yy-cy+.1*u)/(7+u*.028))**2)*np.exp(-u/510)*(xx>=cx)
        haze(im,dust,(225,179,110)); haze(im,ion,(111,169,248))
        d=ImageDraw.Draw(im)
        d.polygon([(cx-14,cy+6),(cx-8,cy-8),(cx+5,cy-12),(cx+18,cy+1),(cx+7,cy+14)],fill=(172,193,192),outline=(209,224,222))
        d.line((692,322,752,282,849,282),fill=ICE,width=2)
        d.line((712,440,783,528,895,528),fill=GOLD,width=2)
        line_text(d,(856,263),'Đuôi ion',24,ICE,True)
        line_text(d,(902,511),'Đuôi bụi',24,GOLD,True)
    return im

def asset_image(key, size, time=.4):
    t=float(np.clip(time,0,1))
    if key=='GEO003':
        im=ice()
    elif key in ('SC082','EQ013'):
        im=spectrometer(key=='SC082')
    elif key in ('FX003','AST020'):
        im=sky(key=='FX003',t)
    else:
        raise ValueError(key)
    d=ImageDraw.Draw(im)
    line_text(d,(56,42),NOTES[key][0],38,WHITE,True)
    line_text(d,(57,101),NOTES[key][1],21,ICE)
    if im.size!=tuple(size):
        im=im.resize(size,Image.Resampling.LANCZOS)
    return im
