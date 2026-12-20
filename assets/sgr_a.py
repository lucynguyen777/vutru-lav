"""Sagittarius A* and S2 teaching geometry. Not an astrometric fit."""
from math import cos, sin, pi, sqrt
import numpy as np
from PIL import ImageDraw
from engine.canvas import ICE, GOLD, WHITE, font
from assets.m87 import overlay_ring
from assets.andromeda import render_andromeda

E=.76
A=1.40


def anomaly(t,e=E):
    m=(t % 1.)*2*pi
    x=m
    for _ in range(22):
        step=(x-e*sin(x)-m)/(1-e*cos(x))
        x-=step
        if abs(step)<1e-13:
            break
    return x


def point_e(q,e=E):
    minor = A*sqrt(1-e*e)*sin(q)
    return (A*cos(q), minor*sin(.19), minor*cos(.19))


def point_at(t):
    return point_e(anomaly(t))


def focus():
    return (A*E,0.,0.)


def populate_orbit(stage,t):
    trail=[point_e(q) for q in np.linspace(0,2*pi,161)]
    stage.line(trail,(85,197,221),width=2)
    for dt in (0,.125,.25,.375,.5,.625,.75,.875):
        stage.dot(point_at(dt),.031,(99,133,175))
    stage.dot(focus(),.071,GOLD)
    stage.dot(point_at(t),.061,WHITE)
    stage.finish()
    w,h=stage.w,stage.h
    if w>=320:
        for coord,label,col in ((focus(),'Sgr A*',GOLD),(point_at(t),'S2',WHITE)):
            x,y,_=stage.project(coord)
            off=-h*.095 if label=='S2' else h*.028
            stage.draw.text((min(w*.91,max(w*.09,x)),min(h*.72,max(h*.15,y+off))),label,
                            font=font(max(8,w//49),True),fill=col,anchor='mm')
        stage.draw.text((w*.06,h*.093),'Quỹ đạo S2 · Minh họa, không phải dữ liệu đo',
                        font=font(max(8,w//48),True),fill=WHITE)
    return stage


def draw_context(image):
    w,h=image.size
    bg=render_andromeda(image,scale=.81,tilt_deg=55.,roll_deg=-14.)
    d=ImageDraw.Draw(bg)
    cx,cy=w*.51,h*.399; r=h*.059
    d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=GOLD,width=max(2,w//420))
    d.line([(cx+r*.7,cy+r*.7),(w*.69,h*.56),(w*.82,h*.56)],fill=GOLD,width=max(1,w//640))
    d.text((w*.82,h*.617),'Vùng trung tâm',font=font(max(11,w//47),True),fill=WHITE,anchor='mm')
    d.text((w*.082,h*.125),'Dải Ngân Hà · Sơ đồ vị trí',font=font(max(11,w//41),True),fill=WHITE)
    return bg


def draw_sgra(image):
    w,h=image.size
    out=overlay_ring(image,w*.51,h*.405,h*.205,dim=.68,phase=1.8)
    p=ImageDraw.Draw(out)
    p.text((w*.074,h*.100),'Sagittarius A*',font=font(max(12,w//34),True),fill=WHITE)
    p.text((w*.074,h*.174),'Hố đen tại trung tâm Dải Ngân Hà',font=font(max(9,w//54)),fill=ICE)
    return out
