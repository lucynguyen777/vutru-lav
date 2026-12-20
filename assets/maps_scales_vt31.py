"""Source-grounded comparison charts and schematic maps, not observational imagery."""
from math import cos,sin,pi,tau
import numpy as np
from PIL import Image, ImageDraw
from engine.canvas import Stage, Prop, ICE, WHITE, font
from assets.galaxy_pair import disc
from assets.stellar_views import star
from assets.inner_planet_qa import draw_planet

LABELS={
    'SC047':'Bản đồ sơ đồ · Vị trí và khoảng cách đều biểu thị gần đúng',
    'GFX021':'Ba đơn vị độ dài · Sơ đồ không vẽ cùng tỉ lệ',
    'GFX022':'Đường kính xích đạo dùng cùng thang · Không phải ảnh hành tinh',
    'GFX026':'Hai con đường định tính · Không suy ra tốc độ mất của một hành tinh',
    'CAM007':'Dolly lùi, tiêu cự cố định · Thiên thể không theo tỉ lệ thực',
}
DIAMETERS=(4879,12104,12756,6792,142984,120536,51118,49528)
NAMES_VI=('Sao Thủy','Sao Kim','Trái Đất','Sao Hỏa','Sao Mộc','Sao Thổ','Thiên Vương','Hải Vương')
COLORS=((154,140,132),(229,189,108),(94,183,224),(204,122,77),
        (239,180,128),(211,174,125),(121,207,212),(112,149,238))

def write(im,x,y,words,fs=.021,*,bold=True,color=WHITE,anchor='la'):
    ImageDraw.Draw(im).text((x*im.width,y*im.height),words,fill=color,
                            font=font(max(8,round(fs*im.width)),bold),anchor=anchor)


def milky_map(size,time):
    stage=Stage(size,seed=3147,backdrop='space',time=time)
    im=stage.image;w,h=size
    cx,cy=.36*w,.444*h
    # Face-on artwork only. The overlaid radial ruler is linear in illustrated distance.
    disc(im,(cx,cy),h*.32,.84,-.29,True)
    d=ImageDraw.Draw(im)
    scale=.235*h/30.
    for k in (10,20,30):
        r=scale*k
        d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=(101,146,174),width=max(1,w//940))
    ex=cx+26*scale*.82; ey=cy-26*scale*np.sqrt(1-.82**2)
    d.line((cx,cy,ex,ey),fill=(237,169,104),width=max(2,w//500))
    for x,y,col in ((cx,cy,(181,231,231)),(ex,ey,(255,190,112))):
        r=max(3,w//230)
        d.ellipse((x-r,y-r,x+r,y+r),fill=col)
    write(im,.063,.077,'Mặt Trời nằm ở đâu trong Ngân Hà?',.030)
    write(im,.650,.261,'Tâm Ngân Hà',.023,color=(181,231,231))
    write(im,.650,.362,'Vùng Mặt Trời',.023,color=(255,190,112))
    write(im,.650,.448,'Cách tâm khoảng 26.000',.019,bold=False)
    write(im,.650,.504,'năm ánh sáng',.019,bold=False)
    write(im,.65,.633,'Vòng: 10.000 · 20.000 · 30.000',.016,bold=False,color=ICE)
    write(im,.65,.680,'năm ánh sáng tính từ tâm',.016,bold=False,color=ICE)
    return stage


def units(size,time):
    s=Stage(size,seed=2121,backdrop='board',time=time)
    im=s.image; d=s.draw;w,h=size
    write(im,.065,.088,'Đọc đơn vị khoảng cách trong thiên văn',.030)
    cards=(('AU','Đơn vị thiên văn','~150 triệu km','Gần khoảng cách Trái Đất–Mặt Trời'),
           ('ly','Năm ánh sáng','~9,46 nghìn tỷ km','Ánh sáng đi được trong một năm'),
           ('pc','Parsec','~3,26 năm ánh sáng','Suy từ hình học thị sai'))
    for i,(unit,title,num,note) in enumerate(cards):
        x=.065+.302*i
        d.rounded_rectangle((x*w,.232*h,(x+.269)*w,.680*h),radius=max(4,w//95),
                            fill=(18,40,62),outline=(72,119,158),width=max(1,w//720))
        write(im,x+.018,.269,unit,.034,color=COLORS[i+2])
        write(im,x+.018,.371,title,.019)
        write(im,x+.018,.458,num,.018,color=ICE)
        write(im,x+.018,.571,note,.013,bold=False)
    write(im,.066,.751,'Năm ánh sáng là đơn vị khoảng cách, không phải thời gian.',.017,color=ICE,bold=False)
    return s


def diameters(size,time):
    s=Stage(size,seed=2222,backdrop='board',time=time)
    im=s.image;d=s.draw; w,h=size
    write(im,.065,.089,'Tám hành tinh cùng một thang đường kính',.030)
    for i,(name,di,color) in enumerate(zip(NAMES_VI,DIAMETERS,COLORS)):
        y=(.198+.064*i)*h
        end=.244+.48*di/max(DIAMETERS)
        x0=.244*w;x1=end*w
        if x1-x0<1: raise ValueError('compare diagram too small')
        d.rounded_rectangle((x0,y-.010*h,x1,y+.010*h),radius=max(1,w//370),fill=color)
        write(im,.067,y/h,name,.017,color=ICE,anchor='lm')
        write(im,end+.016,y/h,format(di,',').replace(',',' ')+' km',.015,anchor='lm',bold=False)
    write(im,.065,.752,'Dùng đường kính xích đạo; không so khoảng cách quỹ đạo.',.017,color=ICE,bold=False)
    return s


def escape_board(size,time):
    s=Stage(size,seed=3826,backdrop='space',time=time)
    im=s.image; d=s.draw;w,h=size
    write(im,.061,.084,'Hai cách hạt trong khí quyển có thể thoát',.029)
    d.line((w*.50,h*.211,w*.50,h*.701),fill=(53,83,107),width=max(1,w//800))
    cols=((.26,'Thoát do nhiệt','Một phần hạt đủ nhanh','để không quay lại.'),
          (.746,'Tác động gió Mặt Trời','Plasma có thể trao năng lượng','và góp phần làm hạt thoát.'))
    for cx,title,line1,line2 in cols:
        write(im,cx,.229,title,.021,anchor='mm')
        x=cx*w; y=.545*h; r=.114*h
        d.arc((x-r*1.22,y-r*1.22,x+r*1.22,y+r*1.22),190,350,fill=(125,187,215),width=max(2,w//440))
        d.ellipse((x-r,y-r,x+r,y+r),fill=(100,81,96),outline=(174,139,136),width=1)
        write(im,cx,.682,line1,.016,color=ICE,anchor='mm',bold=False)
        write(im,cx,.727,line2,.016,color=ICE,anchor='mm',bold=False)
    def arrow(points,c):
        p=[np.array((w*x,h*y)) for x,y in points];last,prev=p[-1],p[-2]
        u=(last-prev)/np.linalg.norm(last-prev);v=np.array([-u[1],u[0]])
        d.line([tuple(z) for z in p],fill=c,width=max(2,w//480))
        d.polygon([tuple(last),tuple(last-u*w*.010+v*w*.005),tuple(last-u*w*.010-v*w*.005)],fill=c)
    arrow(((.235,.471),(.217,.419),(.190,.343)),(245,171,112))
    arrow(((.288,.453),(.326,.400),(.359,.332)),(245,171,112))
    arrow(((.590,.330),(.650,.379),(.718,.431)),(138,222,225))
    arrow(((.764,.446),(.801,.395),(.853,.342)),(245,171,112))
    write(im,.592,.292,'Gió Mặt Trời',.013,color=(138,222,225),bold=False)
    return s


def retreat_stage(stage):
    p=Prop(stage)
    # Stable world-space constellation; no animated resizing of the objects themselves.
    p.line([(-2.52,-.35,-.19),(-.1,-.35,-.19),(2.25,-.35,-.19)],(54,96,126))
    draw_planet(Prop(stage,(-.76,-.02,.28),.74),3)
    draw_planet(Prop(stage,(1.65,-.09,-.30),.53),4)
    stage.finish()
    x,y,z=stage.project((.36,.64,-2.76))
    star(stage.image,x/stage.w,y/stage.h,stage.scale*.39/z/stage.h,'sun')
    return stage


def scale_stage(key,size,time):
    return {'SC047':milky_map,'GFX021':units,'GFX022':diameters,'GFX026':escape_board}[key](size,time)
