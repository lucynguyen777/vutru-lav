"""Readability prototypes: fixed scientific board, inferred halo and map legend."""
import numpy as np
from PIL import Image, ImageDraw
from engine.canvas import Stage, WHITE, ICE, font
from assets.galaxy_pair import disc

LABELS = {
    'AST035':'Quầng minh họa · Mật độ không phải số đo hoặc ảnh chụp',
    'GFX019':'Màu và ký hiệu minh họa · Không phải bản đồ quan sát',
    'CAM028':'Khung khóa hướng nhìn và tiêu cự · Dành chỗ cho phụ đề',
}


def fixed_board(stage):
    """Keep all marks in the same screen position for deliberate reading time."""
    w,h=stage.image.size
    d=stage.draw
    d.rectangle((0,0,w,h),fill=(10,19,34))
    d.text((.065*w,.073*h),'Từ tái kết hợp đến các ngôi sao',
           font=font(max(9,round(w*.035)),True),fill=WHITE)
    for i,(when,event,sub,color) in enumerate((
        ('~380.000 năm','Ánh sáng tự do',('Vũ trụ trở nên','trong suốt hơn'),(81,182,228)),
        ('Có thể từ ~100 triệu năm','Sao đầu tiên',('Thời điểm cụ thể','còn bất định'),(247,178,103)),
        ('Hàng trăm triệu năm','Thiên hà sớm',('Sao tập hợp thành','các thiên hà đầu'),(196,156,235)),
    )):
        left=(.065+.30*i)*w
        tw=.272*w
        d.rounded_rectangle((left,.202*h,left+tw,.620*h),radius=max(3,w//86),
                            fill=(17,32,53),outline=(58,85,112),width=max(1,w//780))
        d.rectangle((left+.018*w,.24*h,left+.075*w,.253*h),fill=color)
        d.text((left+.018*w,.285*h),when,font=font(max(7,round(.017*w)),True),fill=color)
        d.text((left+.018*w,.362*h),event,font=font(max(9,round(.024*w)),True),fill=WHITE)
        d.multiline_text((left+.018*w,.465*h),'\n'.join(sub),
                         font=font(max(7,round(.019*w))),fill=ICE,spacing=max(2,w//400))
    d.text((.065*w,.683*h),'Thời gian tính từ Big Bang · Các ô không theo tỉ lệ',
           font=font(max(7,round(.018*w))),fill=ICE)
    return stage


def halo_field(x,y, components):
    """Positive scalar illustration in arbitrary units, not a fitted mass model."""
    out=np.zeros(np.broadcast(x,y).shape,dtype=float)
    for xc,yc,rx,ry,a in components:
        out+=a*np.exp(-np.hypot((x-xc)/rx,(y-yc)/ry)**1.37)
    return out


def halo_view(key,size,time=.4):
    w,h=size
    im=Stage(size,seed=653).image
    yy,xx=np.ogrid[:h,:w]
    x,y=xx/w,yy/h
    halos=((.39,.445,.163,.182,.91),) if key=='AST035' else (
        (.255,.433,.104,.162,.81),(.438,.452,.102,.147,.63))
    f=halo_field(x,y,halos)
    fade=np.clip((.795-y)/.084,0,1)*np.clip((y-.04)/.16,0,1)
    light=np.clip(f*fade,0,1)
    arrays=np.array(im,dtype=float)
    arrays+=light[:,:,None]*np.array([77,49,172])
    for iso in (.23,.39,.59):
        arrays+=(fade*np.exp(-((f-iso)/.005)**2))[:,:,None]*np.array([42,30,63])
    im=Image.fromarray(np.clip(arrays,0,255).astype(np.uint8))
    for cx,cy,rx,ry,_ in halos:
        disc(im,(w*cx,h*cy),h*(.205 if key=='AST035' else .141),.47,-.29,barred=True)
    d=ImageDraw.Draw(im)
    d.text((.06*w,.085*h),('Thiên hà và quầng vật chất tối' if key=='AST035' else 'Đọc bản đồ khối lượng minh họa'),
           font=font(max(10,w//28),True),fill=WHITE)
    legend=(('Vệt sáng','Đĩa thiên hà', WHITE),
            ('Vùng tím','Quầng suy ra trong mô hình', (207,165,255)),
            ('Đường viền','Mật độ tương đối bằng nhau', (166,157,223)))
    for i,(first,second,c) in enumerate(legend):
        lx=(.68 if key=='AST035' else .64)*w
        ly=(.28+.133*i)*h
        d.rounded_rectangle((lx-.015*w,ly-.018*h,.962*w,ly+.101*h),
                            radius=max(3,w//125),fill=(14,24,42),outline=(57,76,103))
        d.text((lx,ly),first,font=font(max(8,w//49),True),fill=c)
        d.text((lx,ly+.043*h),second,font=font(max(7,w//63)),fill=ICE)
    return im
