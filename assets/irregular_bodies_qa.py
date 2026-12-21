"""Static, procedural portraits. Shapes and relief are explanatory, not data."""
import numpy as np
from PIL import Image, ImageDraw
from engine.canvas import Stage, font

BODIES = {
    'PL034': ('Hyperion', 'Vệ tinh bất quy tắc, các hố sâu tạo dáng xốp', (166,139,116), 34),
    'PL035': ('Iapetus', 'Hai vùng sáng tối và gờ gần xích đạo', (172,160,138), 35),
    'PL036': ('Ceres', 'Các vùng sáng minh họa trong hố Occator', (126,127,120), 36),
    'PL037': ('Vesta', 'Chậu va chạm lớn ở nam và các rãnh bề mặt', (137,138,145), 37),
    'PL038': ('Ryugu', 'Dáng con quay, gờ xích đạo và đá tảng', (124,116,113), 38),
}


def field(key, x, y, rho):
    name, subtitle, color, seed = BODIES[key]
    rng = np.random.default_rng(seed)
    palette = np.asarray(color, dtype=float)
    grain = sum(np.sin(f*(x*np.cos(angle)+y*np.sin(angle))+phase)
                for f,angle,phase in zip((9,13,18,27,31,44,57), rng.uniform(0,6.28,7), rng.uniform(0,6.28,7)))/7
    height = grain * .003
    shade = 1 + .095*grain
    if key in ('PL034','PL036','PL037'):
        craters = [(rng.uniform(-.77,.77),rng.uniform(-.73,.73),rng.uniform(.05,.17))
                    for _ in range(25 if key=='PL034' else 13)]
        if key == 'PL036': craters.append((-.23,.08,.2))
        if key == 'PL037': craters.append((-.15,.47,.43))
        for cx,cy,r in craters:
            dist=np.hypot((x-cx)/1.1,y-cy)/r
            bowl=np.exp(-dist**4*1.65)
            rim=np.exp(-((dist-1.0)/.16)**2)
            height += (rim*.018-bowl*(.062 if key=='PL034' else .03))
            shade += rim*.22-bowl*(.47 if key=='PL034' else .21)
    if key == 'PL035':
        boundary=.05+.075*np.sin(10*y)+.03*np.cos(36*y)
        shade *= .33+.75/(1+np.exp(np.clip(-22*(x-boundary),-45,45)))
        ridge=np.exp(-((y-.19*x+.075)/.022)**2)*np.clip(1.2-rho,0,1)
        height += ridge*.045
        shade += ridge*.27
    elif key == 'PL036':
        for cx,cy,r,peak in [(-.22,.07,.043,155),(-.16,.12,.018,110),(-.28,.06,.021,82)]:
            dot=np.exp(-(((x-cx)/r)**2+((y-cy)/(.65*r))**2))
            shade += dot*peak/126
    elif key=='PL037':
        curve=y-.09*np.cos(3*x)+.14*x
        trough=sum(np.exp(-((curve-yy)/.014)**2) for yy in (.06,.13,.21))
        trough *= np.exp(-(x/.7)**6)
        height -= trough*.017
        shade -= trough*.11
        basin=np.hypot((x+.15)/.49,(y-.47)/.32)
        shade += np.exp(-((basin-1)/.17)**2)*.16 - np.exp(-basin**4)*.15
    elif key=='PL038':
        for _ in range(58):
            cx,cy=rng.uniform(-.81,.81,2); r=rng.uniform(.018,.057)
            dist=np.hypot((x-cx)/1.32,y-cy)/r
            rock=np.exp(-dist**4*1.9)
            height += rock*.025
            shade += rock*.27
        shoulder=np.exp(-((y-.13*x)/.055)**2)
        height += shoulder*.026
        shade += shoulder*.15
    return height, shade[...,None]*palette


def portrait(key, size):
    w,h=size
    scale=min(h,w)*.312
    yy,xx=np.ogrid[:h,:w]
    u,v=(xx-.54*w)/scale,(yy-.388*h)/scale
    uu=np.broadcast_to(u,(h,w)); vv=np.broadcast_to(v,(h,w))
    a=np.arctan2(vv,uu)
    if key=='PL034':
        r=np.hypot(uu/1.07,vv/.83)/(1+.088*np.cos(3*a+.13)+.042*np.cos(5*a))
    elif key=='PL038':
        # Slightly round the diamond outline of a side view; no measured mesh.
        p=1.36
        r=(np.abs(uu/1.10)**p+np.abs(vv/.88)**p)**(1/p)
    elif key=='PL037':
        r=np.hypot(uu/1.05,vv/.91)/(1+.026*np.cos(3*a))
    else:
        r=np.hypot(uu,vv/.96)
    z=np.sqrt(np.maximum(0,1-r*r))
    height,base=field(key,uu,vv,r)
    gy,gx=np.gradient(height)
    nx=uu-gx*scale*z*.46; ny=vv-gy*scale*z*.46
    normal=np.maximum(1e-8,np.sqrt(nx*nx+ny*ny+z*z))
    light=np.clip((-.55*nx-.44*ny+.71*z)/normal,0,1)
    lit=base*(.16+.94*light**.76)[...,None]
    bg=np.asarray(Stage(size,backdrop='space',seed=42+int(key[2:])).image,dtype=float)
    mask=np.clip((1-r)*scale+.5,0,1)[...,None]
    im=Image.fromarray(np.clip(bg*(1-mask)+lit*mask,0,255).astype('uint8'))
    draw=ImageDraw.Draw(im)
    draw.rectangle((0,round(.762*h),w,h),fill=(10,17,27))
    draw.line((.046*w,.762*h,.954*w,.762*h),fill=(111,151,168),width=max(1,w//820))
    name,subtitle,_,_=BODIES[key]
    draw.text((.046*w,.790*h),name,font=font(max(12,w//34),True),fill=(241,245,241))
    draw.text((.046*w,.873*h),subtitle,font=font(max(9,w//63)),fill=(212,226,231))
    draw.text((.954*w,.968*h),'MINH HỌA • KHÔNG THEO TỶ LỆ',font=font(max(8,w//83)),anchor='rb',fill=(163,187,201))
    return im
