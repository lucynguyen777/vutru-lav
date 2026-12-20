"""CPU-only red dwarfs, gas/dust scenes and a qualitative element-origin graphic."""
import numpy as np
from PIL import Image, ImageDraw
from engine.canvas import Stage, ICE, GOLD, WHITE, font

TITLES={
 'SC060':('Sao lùn đỏ và ngoại hành tinh','Hệ giả định · Khoảng cách và đường đi không theo tỉ lệ'),
 'AST002':('Sao lùn đỏ','Bề mặt được tạo bằng mã · Không phải ảnh quan sát'),
 'SC010':('Bên trong vùng hình thành sao','Đám mây và các sao trẻ là hình minh họa'),
 'AST012':('Tinh vân khí và bụi','Màu được chọn để tách lớp · Không phải ảnh hồng ngoại'),
 'GFX013':('Các nguyên tố đến từ đâu?','Một vài ví dụ · Không phải bảng nguồn gốc đầy đủ'),
}

def txt(d,pos,msg,sz=22,col=WHITE,b=False):
    d.text(pos,msg,font=font(sz,b),fill=col)

def tag(d, pts, pos, msg, col=ICE):
    d.line(pts,fill=col,width=2)
    x,y=pts[0]; d.ellipse((x-3,y-3,x+3,y+3),fill=col)
    txt(d,pos,msg,22,col,True)

def shade(im,m,color):
    im.paste(color,(0,0,*im.size),Image.fromarray(np.uint8(np.clip(m,0,1)*255)))

def dwarf(scene,t):
    im=Stage((1280,720),seed=4708).image
    if scene:
        ImageDraw.Draw(im).arc((226,276,1040,525),180,360,fill=(62,82,111),width=2)
    y,x=np.ogrid[:720,:1280]
    cx,cy,r=(445,389,142) if scene else (631,391,202)
    xx=(x-cx)/r; yy=(y-cy)/r
    dist=np.hypot(xx,yy)
    haze=np.exp(-np.maximum(0,dist-1)*7.4)*np.clip((1.67-dist)/.6,0,1)
    shade(im,haze*.57,(193,76,49))
    z=np.sqrt(np.maximum(0,1-dist**2))
    coarse=.39*np.sin(9*xx+7*yy+2*z)+.20*np.cos(23*xx*yy+16*yy)+.14*np.sin(32*xx-17*yy+3*z)
    fine=np.sin(162*xx+45*yy+1.7*np.cos(80*yy))*np.cos(117*yy+7*coarse)
    fac=.78+coarse*.12+fine*.029+.35*z-.13*xx-.11*yy
    mask=np.clip((1-dist)*r+.5,0,1)
    data=np.uint8(np.clip(np.asarray(im)*(1-mask[...,None])+mask[...,None]*fac[...,None]*np.array([245,130,76]),0,255))
    im=Image.fromarray(data)
    d=ImageDraw.Draw(im)
    if scene:
        d.arc((226,276,1040,525),0,180,fill=(93,115,145),width=2)
        d.ellipse((886,453,956,523),fill=(42,60,82),outline=(122,162,189),width=2)
        d.arc((886,453,956,523),83,273,fill=(232,147,93),width=5)
        tag(d,[(375,329),(236,228),(107,228)],(63,192),'Sao lùn đỏ',GOLD)
        tag(d,[(921,488),(1033,563),(1145,563)],(969,575),'Hành tinh giả định',ICE)
    else:
        tag(d,[(526,346),(318,292),(177,292)],(62,255),'Bề mặt cách điệu',GOLD)
        txt(d,(55,626),'Nhóm sao khối lượng thấp và mát hơn Mặt Trời.',23,ICE)
    return im

def nebula(close,t):
    im=Stage((1280,720),seed=4801 if close else 4804).image
    yy,xx=np.ogrid[:720,:1280]
    x=xx/1280;y=yy/720
    distortion=.13*np.sin(12*x+7*y)+.058*np.cos(31*x-20*y)+.028*np.sin(89*x+67*y)
    core=np.exp(-((y-.45+.21*x+distortion)/.24)**2)
    soft=core*(.38+.23*np.sin(15*x+9*y)+.15*np.cos(30*x-41*y))
    shade(im,soft*.85,(139,108,175))
    hot=core*np.exp(-((x-.56+distortion*.32)/.33)**2)*(.5+.25*np.cos(y*19+18*x+distortion*3))
    shade(im,hot*.61,(198,114,89))
    throat=.48-.11*np.sin(8*x)-.12*np.cos(4*x)
    fog=np.exp(-((y-throat+.30*distortion)/(.056 if close else .13))**2)*(y>.23)
    shade(im,fog*(.84 if close else .56),(26,36,58))
    back=np.exp(-((y-throat+.30*distortion+.075)/.025)**2)*np.clip((x-.12)*2,0,.7)
    shade(im,back*(.46 if close else .29),(244,167,120))
    d=ImageDraw.Draw(im)
    rng=np.random.default_rng(4610 if close else 4650)
    for _ in range(130):
        px,py=rng.uniform([36,151],[1244,673])
        lum=rng.uniform(.28,.81)
        d.point((px,py),fill=(round(lum*208),round(lum*224),round(lum*249)))
    if close:
        for sx,sy in ((552,288),(693,266),(760,303)):
            for scale in (1,.53):
                rr=10*scale
                c=(206,144,112) if scale==1 else (247,218,169)
                d.line((sx-rr,sy,sx+rr,sy),fill=c,width=1)
                d.line((sx,sy-rr,sx,sy+rr),fill=c,width=1)
            d.ellipse((sx-2,sy-2,sx+2,sy+2),fill=(252,233,208))
        tag(d,[(760,303),(827,231),(921,231)],(929,209),'Sao trẻ minh họa',GOLD)
        tag(d,[(470,416),(642,536),(820,536)],(827,515),'Dải bụi tối',ICE)
    else:
        txt(d,(55,618),'Vùng mờ là khí và bụi; nét sáng chỉ tương phản giả lập.',22,ICE)
    return im

def origins():
    im=Stage((1280,720),seed=4901).image
    d=ImageDraw.Draw(im)
    cols=[
      ('Vũ trụ sơ khai',ICE,('H','He'),('Chủ yếu hiđrô và heli.','Có lượng nhỏ liti.')),
      ('Trong các sao',GOLD,('C','O'),('Phản ứng trong sao tạo','nhiều nguyên tố, ví dụ C, O.')),
      ('Sự kiện dữ dội',(234,165,198),('Au',),('Sáp nhập sao neutron là','một nguồn của vàng.')),
    ]
    for i,(head,color,symbols,subs) in enumerate(cols):
        x=54+i*403
        d.rounded_rectangle((x,174,x+366,555),radius=19,fill=(24,39,63),outline=(83,108,140),width=2)
        d.rectangle((x+25,212,x+81,218),fill=color)
        txt(d,(x+25,247),head,28,color,True)
        for j,s in enumerate(symbols):
            xj=x+25+j*105
            d.rounded_rectangle((xj,333,xj+86,407),radius=11,fill=(15,27,49),outline=color,width=2)
            d.text((xj+43,370),s,font=font(31,True),fill=color,anchor='mm')
        for j,s in enumerate(subs):
            txt(d,(x+25,449+j*36),s,20)
    txt(d,(56,610),'Một nguyên tố có thể có nhiều nguồn; các ô không biểu thị tỉ lệ đóng góp.',22,ICE)
    return im

def preview(k,size,time=.4):
    if k in ('SC060','AST002'):
        im=dwarf(k=='SC060',time)
    elif k in ('SC010','AST012'):
        im=nebula(k=='SC010',time)
    elif k=='GFX013':
        im=origins()
    else:
        raise ValueError(k)
    main,sub=TITLES[k]
    d=ImageDraw.Draw(im)
    txt(d,(54,41),main,38,WHITE,True); txt(d,(55,99),sub,21,ICE)
    return im if tuple(size)==im.size else im.resize(size,Image.Resampling.LANCZOS)
