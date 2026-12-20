"""Illustrative, stylized planetary limb; no observations or calibrated colors."""
import math
import numpy as np
from PIL import Image, ImageDraw
from engine.canvas import Stage, WHITE, ICE, font

LABELS={'FX007':'Viền tán xạ giả lập · Màu và độ dày được phóng đại'}
def text(d,w,xy,s,fill=WHITE,sz=42,bold=False,anchor=None):
    d.text(xy,s,fill=fill,font=font(max(8,w//sz),bold),anchor=anchor)

def arrow(d, a, b, color, width=3, head=12):
    d.line((a,b),fill=color,width=width)
    x,y=b; t=math.atan2(b[1]-a[1],b[0]-a[0])
    d.polygon([(x,y),(x-head*math.cos(t-.45),y-head*math.sin(t-.45)),
               (x-head*math.cos(t+.45),y-head*math.sin(t+.45))],fill=color)

def limb(stage,cx,cy,r,time):
    """Projected sphere with smooth angular phase and synthetic surface texture."""
    w,h=stage.w,stage.h
    y,x=np.ogrid[:h,:w]
    u,v=(x-cx)/r,(y-cy)/r
    q=np.sqrt(u*u+v*v); z=np.sqrt(np.maximum(1-q*q,0))
    day=np.clip(-.78*u-.25*v+.55*z,0,1)
    halo=np.exp(-np.maximum(q-1,0)*r/9.)*(q>=1)*np.maximum(.085,day)
    wide=np.exp(-np.maximum(q-1,0)*r/34.)*(q>=1)*np.maximum(.035,day)
    old=np.array(stage.image,dtype=float)
    old+=halo[...,None]*np.array((74,163,225))+wide[...,None]*np.array((23,43,71))
    lon=np.arctan2(u,z)+.34
    n=.50+.17*np.sin(8*lon+2*np.cos(9*v))+.12*np.cos(17*v-6*lon)+.07*np.sin(32*lon+14*v)
    crater=np.sqrt((u+.31)**2+(v+.18)**2)
    n+=.17*np.exp(-((crater-.11)/.025)**2)-.16*np.exp(-(crater/.084)**2)
    albedo=np.clip(n,0,1)[...,None]
    surface=(np.array((96,46,37))*(1-albedo)+np.array((234,153,94))*albedo)*(.13+.87*day[...,None])
    blend=np.clip((1-q)*r,0,1)[...,None]
    old=old*(1-blend)+surface*blend
    stage.image.paste(Image.fromarray(np.uint8(np.clip(old,0,255))))
    stage.draw=ImageDraw.Draw(stage.image)

def scattering(size,time):
    q=Stage(size,seed=387,backdrop='space',time=time); w,h=size
    limb(q,w*.45,h*.395,h*.328,time)
    d=q.draw
    arrow(d,(w*.055,h*.19),(w*.275,h*.27),(249,205,136),max(2,w//425),w//84)
    text(d,w,(w*.055,h*.095),'Ánh sáng tới',WHITE,44,True)
    d.line([(w*.43,h*.058),(w*.735,h*.105),(w*.94,h*.105)],fill=ICE,width=max(1,w//640))
    text(d,w,(w*.74,h*.13),'Viền tán xạ',ICE,44,True)
    d.line([(w*.607,h*.546),(w*.735,h*.66),(w*.93,h*.66)],fill=(126,145,180),width=max(1,w//640))
    text(d,w,(w*.74,h*.69),'Mặt đêm',WHITE,44,True)
    return q
