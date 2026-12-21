"""Original educational stills. No ray tracing, ephemerides or observed values."""
import numpy as np
from PIL import Image, ImageDraw
from engine.canvas import font

LABELS = {
    'AST027': ('Hệ hai sao lùn trắng', 'Cặp sao đặc quay gần nhau · đường đứt là quỹ đạo minh họa'),
    'AST029': ('Hố đen khối lượng trung gian', 'Vùng sáng biểu diễn khí nóng · không suy khối lượng từ kích thước ảnh'),
    'AST030': ('Quasar', 'Nhân thiên hà cực sáng do khí bồi tụ · hướng nhìn và màu là minh họa'),
    'AST031': ('Nhân thiên hà hoạt động', 'Mặt cắt nghiêng: đĩa sáng, vành bụi và hai vùng thoát bức xạ'),
    'AST032': ('Cụm sao cầu', 'Mật độ sao tăng rõ về tâm · không phải bản đồ một cụm thật'),
}


def noise(rng, sz):
    out=np.zeros(sz[::-1])
    for n,a in ((7,.40),(17,.29),(37,.17),(83,.095),(181,.05)):
        p=Image.fromarray(rng.integers(0,256,(n,round(n*sz[0]/sz[1])),dtype=np.uint8))
        out+=a*(np.array(p.resize(sz,Image.Resampling.BICUBIC))/255.-.5)
    return out


def rotate(x,y,t):
    return x*np.cos(t)+y*np.sin(t), -x*np.sin(t)+y*np.cos(t)


def render_plate(key, sz):
    if key not in LABELS:
        raise KeyError(key)
    w,h=sz; rng=np.random.default_rng(7761+int(key[-3:]))
    x,y=np.meshgrid((np.arange(w)+.5-w/2)/h,(np.arange(h)+.5-h/2)/h)
    u,v=x-.035,y+.118
    f=noise(rng,sz)
    out=np.zeros((h,w,3))+[6,10,19]
    def add(m,c):
        out[:]+=m[...,None]*np.array(c)
    def over(m,c):
        out[:]=out*(1-m[...,None])+m[...,None]*np.array(c)
    def lantern(xc,yc,r,c):
        xx,yy=u-xc,v-yc
        z=np.hypot(xx,yy)/r
        add(.24*np.exp(-z*.86)+.44*np.exp(-z*z*1.7),c)
        core=np.sqrt(np.clip(1-z*z,0,1))
        over(np.clip(.5+(1-z)*r*h,0,1),np.array(c)*(.67+.30*core+.12*f)[...,None])
    add(np.exp(-3.2*(x+.29+.61*y)**2-5.5*(y+.13)**2)*(.21+f)**2,[58,76,115])
    for _ in range(160):
        xx,yy=rng.integers(8,w-8),rng.integers(8,round(h*.78))
        out[yy,xx]+=rng.uniform(12,95)*np.array([.81,.91,1.])
    if key=='AST027':
        u=u+.20
        a,b=rotate(u,v,-.27); b=b/.66
        rr=np.hypot(a,b);theta=np.arctan2(b,a)
        for r in (.155,.226):
            dash=np.clip(.47+np.cos(31*theta),0,1)
            add(np.exp(-((rr-r)/.002)**2)*dash,[58,133,169])
        for r,phi,unit,c in ((.155,3.58,.073,[164,215,252]),(.226,3.58+np.pi,.057,[244,233,203])):
            qx,qy=rotate(r*np.cos(phi),.66*r*np.sin(phi),.27)
            lantern(qx,qy,unit,c)
        add(((np.abs(u)<.002)&(np.abs(v)<.013))*.6,[161,206,226])
        add(((np.abs(v)<.002)&(np.abs(u)<.013))*.6,[161,206,226])
    elif key=='AST029':
        a,b=rotate(u,v,-.15)
        rr=np.hypot(a,b/.39)
        theta=np.arctan2(b/.39,a)
        dust=np.clip(.52+1.8*f+.11*np.sin(151*rr+4*theta+26*f),0,1)
        ring=np.exp(-((rr-.225)/.13)**2)*np.clip((rr-.12)*26,0,1)
        add(ring*dust*(.74+.23*np.cos(theta+.8)),[220,115,52])
        add(np.exp(-((rr-.154)/.019)**2)*(.46+.28*np.cos(theta+1.2)),[245,169,90])
        add(np.exp(-((np.hypot(a,b+.092)-.123)/.017)**2)*np.clip((-b+.028)*12,0,1)*.65,[207,113,59])
        core=np.hypot(a,b+.043)
        over(np.clip(.5+(.092-core)*h,0,1),[3,6,12])
        front=np.exp(-((rr-.158)/.023)**2)*np.clip((b+.030)/.052,0,1)*(.66+.24*np.cos(theta))
        add(front,[251,157,74])
    elif key=='AST030':
        a,b=rotate(u,v,-.48)
        d=np.hypot(a,b/.69)
        arms=np.clip(.72+.28*np.cos(3*np.arctan2(b/.69,a)-28*d+14*f),0,1)
        add(np.exp(-d*8)*(1+f*2)*arms,[66,100,147])
        add(np.exp(-((d-.15)/.061)**2)*(.24+f)*(1+.37*np.sin(6*np.arctan2(b,a))),[91,111,138])
        add(np.exp(-np.abs(a)/(.009+.127*np.abs(b)))*np.exp(-4.8*np.abs(b))*(.6+f)*.8,[89,141,231])
        add(np.exp(-np.hypot(a,b)/.057)*.5,[107,146,239])
        add(np.exp(-((a/.026)**2+(b/.023)**2)),[204,228,255])
    elif key=='AST031':
        a,b=rotate(u,v,-.13); rr=np.hypot(a,b/.24)
        q=np.abs(b); theta=np.arctan2(b,a)
        mouth=.034+.54*q
        cone=np.exp(-((np.abs(a)-mouth)/(.018+.06*q))**2)*np.clip(q*17,0,1)*np.exp(-6*q)*np.clip((.352-q)/.11,0,1)
        add(cone*(1+2*f),[56,138,189])
        add(np.exp(-((rr-.26)/.122)**2)*(.42+2*f+.16*np.cos(17*theta+22*f)),[192,103,58])
        add(np.exp(-((rr-.142)/.044)**2)*(.78+.16*np.cos(theta)),[251,170,83])
        add(np.exp(-(a*a*1400+b*b*3600)),[245,218,169])
        dark=np.clip(np.exp(-((rr-.23)/.111)**2)*np.clip((b+.004)/.060,0,1)*(.83+.85*f),0,.92)
        over(dark,[23,17,17])
        add(np.exp(-((rr-.335)/.038)**2)*np.clip((b+.006)/.073,0,1)*(.31+f),[173,76,44])
    else:
        a,b=rotate(u,v,-.34)
        r=np.hypot(a,b)
        add((1+(r/.105)**2)**-1.65,[33,43,67])
        k=0
        while k<1480:
            cx,cy=rng.normal(0,.140,2)
            if np.hypot(cx,cy)>.385 or abs(cy)>.334:
                continue
            k+=1
            rad=rng.uniform(.0012,.0034)
            if k%90==0:
                rad*=1.85
            ii=int(w*.5+(cx+.035)*h); jj=int(h*.5+(cy-.118)*h)
            s=max(2,int(rad*h*4))
            ys=slice(max(0,jj-s),min(h,jj+s+1)); xs=slice(max(0,ii-s),min(w,ii+s+1))
            zz=np.hypot(u[ys,xs]-cx,v[ys,xs]-cy)/rad
            c=np.array([226,181,126] if k%7==0 else [155,188,234] if k%5==0 else [228,229,221])
            out[ys,xs]+=(.77*np.exp(-zz*zz)+.21*np.exp(-zz*1.87))[...,None]*c*rng.uniform(.13,.95)
    im=Image.fromarray(np.asarray(np.clip(out,0,255),dtype=np.uint8))
    d=ImageDraw.Draw(im)
    if key=='AST027':
        xb,yb,ww,hh=round(.596*w),round(.235*h),round(.315*w),round(.34*h)
        d.rounded_rectangle((xb,yb,xb+ww,yb+hh),radius=max(4,h//62),
                            outline=(61,103,131),fill=(11,21,36),width=max(1,h//450))
        d.text((xb+ww*.083,yb+hh*.17),'NẾU NHÌN GẦN CẠNH',fill=(188,218,234),
               font=font(max(8,h//44)),anchor='lm')
        d.line((xb+ww*.09,yb+hh*.31,xb+ww*.09,yb+hh*.75,xb+ww*.92,yb+hh*.75),
               fill=(82,116,142),width=max(1,h//600))
        t=np.linspace(0,1,250)
        signal=.36+.31*np.exp(-((t-.26)/.044)**2)+.15*np.exp(-((t-.72)/.053)**2)
        line=list(zip(xb+ww*(.10+.79*t),yb+hh*signal))
        d.line(line,fill=(134,213,248),width=max(1,h//360))
        d.text((xb+ww*.083,yb+hh*.88),'Độ sáng giảm lúc che nhau · sơ đồ',fill=(158,184,210),
               font=font(max(7,h//52)),anchor='lm')
    bar=int(h*.80)
    d.rectangle((0,bar,w,h),fill=(10,17,27))
    d.line((int(w*.044),bar+1,int(w*.955),bar+1),fill=(68,107,140),width=max(1,h//430))
    title,sub=LABELS[key]
    d.text((int(w*.049),int(h*.850)),title,fill=(228,239,250),font=font(max(10,h//25)),anchor='lm')
    d.text((int(w*.050),int(h*.921)),sub,fill=(164,191,215),font=font(max(8,h//40)),anchor='lm')
    d.text((int(w*.951),int(h*.850)),key,fill=(133,185,217),font=font(max(9,h//37)),anchor='rm')
    return im
