"""Synthetic galaxy views and uncalibrated encounter scenarios, never observational data."""
from functools import lru_cache
from math import cos, sin, pi
import numpy as np
from PIL import Image, ImageDraw
from engine.canvas import ICE, WHITE, Stage, font

LABELS = {
    'AST014':'Minh họa cấu trúc · Không phải ảnh nhìn từ ngoài Ngân Hà',
    'SC007':'Minh họa hai thiên hà tiến gần · Không theo tỉ lệ',
    'SC050':'Hai kịch bản minh họa · Không biểu thị xác suất',
    'GFX005':'Minh họa tương tác hấp dẫn · Không phải lời tiên đoán',
    'CAM011':'Máy quay đổi góc quanh đĩa sao · Tiêu cự cố định',
}


def disc(image, center, radius, flatten, angle, barred=False, strain=0, remnant=False):
    """Layer a barred or non-barred disc, with dust lanes and a warm central bulge."""
    x0,y0=center
    w,h=image.size
    pad=radius*1.45
    l,r=max(0,int(x0-pad)),min(w,int(x0+pad+1))
    t,b=max(0,int(y0-pad)),min(h,int(y0+pad+1))
    if l>=r or t>=b:
        return
    yy,xx=np.ogrid[t:b,l:r]
    x,y=(xx-x0)/radius,(yy-y0)/radius
    u=x*cos(angle)+y*sin(angle)
    v=(-x*sin(angle)+y*cos(angle))/flatten
    v-=strain*np.sign(u)*np.abs(u)**1.6
    rr=np.hypot(u,v)
    phase=2*(np.arctan2(v,u)-3.2*np.log(rr+.29))
    spiral=(.5+.5*np.cos(phase))**4
    dust=(.5+.5*np.cos(phase+.80))**13
    grain=(np.sin(31*u+47*v)+.55*np.cos(69*u-26*v)+.30*np.sin(92*u+53*v))*np.sin(43*v-27*u)
    structure=(.35+.68*spiral)*(1-.50*dust)*(1+.09*grain)
    if remnant:
        structure=(.82+.11*grain)*(1-.12*dust)
    light=1.40*np.exp(-rr*2.03-(rr/.98)**6)*structure
    bulge=np.exp(-np.hypot(u/.26,v/.19)*2.8)
    if barred:
        bulge+=.49*np.exp(-(u/.33)**4-(v/.075)**2)
    knots=np.maximum(0,np.sin(127*u+93*v)*np.cos(77*v-18*u)+.23*np.sin(71*v+34*u))**12 * spiral * .31
    if remnant:
        knots*=.15
    rgb=np.array(image.crop((l,t,r,b)),dtype=float)
    tint=np.array([125,165,230] if barred else [154,163,212])
    rgb+=light[:,:,None]*tint+bulge[:,:,None]*np.array([247,195,129])
    rgb+=(knots*np.exp(-rr**4))[:,:,None]*np.array([68,37,49])
    image.paste(Image.fromarray(np.clip(rgb,0,255).astype('uint8')),(l,t))


def pen(image, point, word, *, small=False, color=WHITE):
    return ImageDraw.Draw(image).text(point,word,fill=color,
        font=font(max(9,image.width//(54 if small else 40)),not small),anchor='mm')


def disc_stage(key,size,time):
    w,h=size
    im=Stage(size,seed=505 if key=='SC007' else 514).image
    if key=='AST014':
        disc(im,(w*.50,h*.408),h*.362,.72,-.23,True)
        pen(im,(w*.50,h*.11),'Ngân Hà nhìn từ trên đĩa')
        pen(im,(w*.50,h*.748),'Thanh sao trung tâm và các nhánh xoắn',small=True,color=ICE)
        return im
    if key=='SC007':
        u=max(0,min(1,time))
        dx=.238-.055*u
        disc(im,(w*(.5-dx),h*.407),h*.333,.57,-.30,True)
        disc(im,(w*(.5+dx),h*.358),h*.355,.34,.47)
        pen(im,(w*(.5-dx),h*.741),'Ngân Hà',small=True)
        pen(im,(w*(.5+dx),h*.741),'Andromeda · M31',small=True)
        return im
    if key=='SC050':
        d=ImageDraw.Draw(im)
        d.line((w*.5,h*.122,w*.5,h*.738),fill=(69,103,129),width=max(1,w//640))
        pen(im,(w*.25,h*.12),'Đi sượt qua')
        pen(im,(w*.75,h*.12),'Tiến sát hơn')
        for a,b in ((.25,.17),(.75,.094)):
            disc(im,(w*(a-b/2),h*.36),h*.143,.65,-.24,True)
            disc(im,(w*(a+b/2),h*.49),h*.158,.48,.32,strain=.35 if a>.5 else 0)
        pen(im,(w*.25,h*.711),'Hai đĩa vẫn tách biệt',small=True,color=ICE)
        pen(im,(w*.75,h*.711),'Tương tác có thể làm biến dạng đĩa',small=True,color=ICE)
        return im
    pen(im,(w*.50,h*.12),'Thiên hà có thể tương tác thế nào?')
    for i,(caption,sep,strain) in enumerate((('Tiến gần',.106,0),('Biến dạng',.066,.70),('Có thể hợp nhất',0,0))):
        x=(i+.5)*w/3
        if i<2:
            disc(im,(x-w*sep*.50,h*.40),h*.150,.61,-.30,True,strain)
            disc(im,(x+w*sep*.50,h*.44),h*.166,.45,.38,False,-strain)
        else:
            disc(im,(x,h*.42),h*.225,.76,.16,False,.24,remnant=True)
        pen(im,(x,h*.691),caption,small=True,color=ICE)
        if i<2:
            pen(im,((i+1)*w/3,h*.44),'→',color=ICE)
    return im


@lru_cache(maxsize=1)
def orbit_cloud():
    rng=np.random.default_rng(510)
    r=rng.uniform(.40,2.06,2300)
    theta=3.2*np.log(r/2.2+.29)+pi*rng.integers(0,2,len(r))+rng.normal(0,.15,len(r))
    arms=np.column_stack((r*np.cos(theta),rng.normal(0,.055,len(r)),r*np.sin(theta)))
    bar=rng.normal(0,[.36,.10,.115],(620,3))
    return np.concatenate((arms,bar))


def orbit_image(stage):
    p=orbit_cloud()-stage.eye
    depth=p@stage.forward
    assert min(depth)>stage.near and max(depth)<stage.far
    x=stage.w*.5+stage.scale*(p@stage.right)/depth
    y=stage.h*.46-stage.scale*(p@stage.up)/depth
    d=ImageDraw.Draw(stage.image)
    for i in np.argsort(-depth):
        if i>=2300:
            palette=((123,74,38),(225,171,103),(255,210,143),(241,181,114))
        else:
            palette=((61,79,123),(87,126,170),(172,209,247),(111,156,194))
        rr=max(.50,stage.w/(980 if i%13==0 else 1550))
        d.ellipse((x[i]-rr,y[i]-rr,x[i]+rr,y[i]+rr),fill=palette[(i//3)%4])
    return stage
