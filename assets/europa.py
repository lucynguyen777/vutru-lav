"""Europa illustration assets. Colors and layer thickness are not observed data."""
import numpy as np
from PIL import Image, ImageDraw
from engine.canvas import WHITE, ICE, font, tone

CRACKS=((-.31,.16),(-.09,-.22),(.22,.62),(.43,-.53),(.63,.03))


def paint_ice(image, *, globe=True):
    w,h=image.size
    yy,xx=np.ogrid[:h,:w]
    if globe:
        x=(xx-w*.51)/(h*.30);y=(yy-h*.403)/(h*.30)
        depth=np.sqrt(np.clip(1-x*x-y*y,0,1))
        mask=x*x+y*y<=1
        lit=np.clip(depth*.63-x*.36-y*.28,.12,1)
    else:
        x=(xx-w*.52)/(w*.53);y=(yy-h*.59)/(h*.32)
        mask=yy>(h*.43 + h*.035*np.sin(2.4*x) + h*.01*np.cos(12*x))
        lit=np.clip(.52-.30*y-.15*x,.25,.88)
    noise=.58+.16*np.sin(x*19+np.cos(y*12))+.11*np.cos(x*73+y*31)+.08*np.sin(x*163-y*64)
    color=np.zeros((h,w,3),float)
    color[:]=np.array([59,94,119])
    color+=lit[:,:,None]*np.array([142,136,128])
    color+=noise[:,:,None]*np.array([39,30,16])
    for intercept,slope in CRACKS:
        curve=slope*x+intercept+.10*np.sin(x*3.6+intercept*9)+.012*np.cos(x*23+intercept*8)
        dist=np.abs(y-curve)
        visible=np.clip(1.25-.49*x*x,0,1)
        band=np.exp(-dist*44)*visible*.39+np.exp(-dist*168)*visible*.24
        tint=np.array([140,89,70]) if globe else np.array([139,85,72])
        color=(1-band[:,:,None])*color+band[:,:,None]*tint*lit[:,:,None]
    return Image.fromarray(np.where(mask[:,:,None],np.clip(color,0,255),np.asarray(image)).astype('uint8'))


def layer_diagram(image, *, scene=False):
    w,h=image.size
    draw=ImageDraw.Draw(image)
    lx,rx=w*.074,w*.64
    horizon=h*.21
    if scene:
        return under_ice_scene(image)
    # Use the same wavy boundary for adjacent strata to prevent gaps.
    xs=np.linspace(lx,rx,120)
    q=np.linspace(0,1,len(xs))
    curves=[
        horizon + h*(.011*np.sin(27*q)+.006*np.cos(42*q)),
        h*.36+h*(.017*np.sin(16*q)+.010*np.cos(21*q)),
        h*.56+h*(.013*np.cos(21*q)+.009*np.sin(29*q)),
        np.full_like(xs,h*.695),
    ]
    colors=((160,198,218),(29,106,156),(57,63,98))
    for a,b,fill in zip(curves,curves[1:],colors):
        draw.polygon(list(zip(xs,a))+list(zip(xs[::-1],b[::-1])),fill=fill)
        draw.line(list(zip(xs,a)),fill=(180,214,226),width=max(1,w//450))
    for j in range(5):
        depth=h*(.405+j*.025)
        draw.line([(x,depth+h*.003*np.sin(21*t+j)) for x,t in zip(xs,q)],
                  fill=(45+j*4,121+j*4,168+j*4),width=max(1,w//640))
    for y,label in ((.267,'Vỏ băng'),(.457,'Đại dương giả định'),(.617,'Lớp đá')):
        draw.line((rx+w*.009,h*y,w*.697,h*y),fill=ICE,width=max(1,w//580))
        draw.text((w*.715,h*y),label,font=font(max(9,w//54),True),fill=WHITE,anchor='lm')
    draw.text((w*.074,h*.108),'Mô hình cấu trúc bên trong Europa',font=font(max(10,w//46),True),fill=WHITE)
    draw.text((w*.074,h*.749),'Độ dày các lớp chưa được xác định chính xác',font=font(max(8,w//60)),fill=ICE)
    return image


def under_ice_scene(image):
    w,h=image.size
    d=ImageDraw.Draw(image)
    xx=np.linspace(0,w,180)
    q=xx/w
    ceiling=h*(.285+.038*np.sin(8*q)+.017*np.cos(32*q))
    bed=h*(.64+.042*np.sin(10*q+.4)+.014*np.sin(39*q))
    for i in range(22):
        a,b=i/22,(i+1)/22
        e0=(1-a)*ceiling+a*bed
        e1=(1-b)*ceiling+b*bed
        shade=(int(14-4*a),int(63-35*a),int(99-47*a))
        d.polygon(list(zip(xx,e0))+list(zip(xx[::-1],e1[::-1])),fill=shade)
    top0=np.full_like(xx,h*.147)
    d.polygon(list(zip(xx,top0))+list(zip(xx[::-1],ceiling[::-1])),fill=(153,192,208))
    for i in range(5):
        edge=.15+(i+1)*.13
        ridge=(1-edge)*top0+edge*ceiling
        d.line(list(zip(xx,ridge)),fill=(100+i*7,147+i*7,169+i*6),width=max(1,w//550))
    d.polygon(list(zip(xx,bed))+[(w,h*.78),(0,h*.78)],fill=(54,58,78))
    d.line(list(zip(xx,bed)),fill=(77,89,117),width=max(1,w//400))
    d.text((w*.07,h*.075),'Một lát cắt minh họa bên dưới lớp băng',font=font(max(9,w//49),True),fill=WHITE)
    d.text((w*.69,h*.447),'Nước lỏng giả định',font=font(max(9,w//54),True),fill=(182,226,243),anchor='mm')
    return image


def section_block(p):
    # A teaching block, not a cross-section to scale. Geometry is in stage units.
    xs=np.linspace(-1.73,1.73,25)
    levels=np.stack([.91+.12*np.sin(2.7*xs),.41+.09*np.cos(3.8*xs),
                     -.28+.08*np.sin(3.2*xs),np.full_like(xs,-.83)])
    colors=((143,188,210),(36,108,157),(62,67,96))
    near,far=.55,-.58
    for j,c in enumerate(colors):
        for i in range(len(xs)-1):
            l,r=xs[i:i+2]
            u,v=levels[j,i:i+2]
            a,b=levels[j+1,i:i+2]
            p.poly([(l,a,near),(r,b,near),(r,v,near),(l,u,near)],c)
            if j==0:
                p.poly([(l,u,near),(r,v,near),(r,v,far),(l,u,far)],tone(c,1.14))
        for i in (0,len(xs)-1):
            x=xs[i];lo=levels[j+1,i];hi=levels[j,i]
            p.poly([(x,lo,near),(x,lo,far),(x,hi,far),(x,hi,near)],tone(c,.70))
        p.line([(x,y,near+.009) for x,y in zip(xs,levels[j])],tone(c,1.26),2)
    p.line([(-1.73,-.833,.57),(1.73,-.833,.57)],(125,139,171),2)
