"""Original diagrams for chemistry and common descent.

All plots are explanatory reconstructions rather than observational images.
A consistent logical 1280x720 canvas keeps type and leader lines legible.
"""
from math import cos, sin, atan2
from PIL import Image, ImageDraw
from engine.canvas import Stage, font, WHITE, ICE, GOLD, MINT, PINK

LABELS = {
    'SC087': 'Minh họa phản ứng tổng quát · Oxy không tự chứng minh sự sống',
    'GFX029': 'Một ví dụ hóa tổng hợp trên Trái Đất · Không phải phép đo ngoại hành tinh',
    'SC048': 'Mô hình suy luận · LUCA không đồng nghĩa sinh vật đầu tiên',
    'GFX015': 'Cây hai miền minh họa · Không biểu diễn niên đại hay tất cả nhánh',
}
BG=(12,24,41)
PANEL=(18,36,53)
EDGE=(48,79,103)
MUTED=(160,190,201)
BLUE=(110,175,244)
RUST=(245,148,133)
OXY=(239,143,143)
CARBON=(190,197,201)
HYDRO=(137,201,242)
SULFUR=(240,188,93)

class Plate:
    def __init__(self, seed):
        self.im=Stage((1280,720),seed=seed,backdrop='board').image
        self.d=ImageDraw.Draw(self.im)
    def txt(self,x,y,text,size=24,color=WHITE,bold=False,anchor='la'):
        self.d.text((x,y),text,font=font(size,bold),fill=color,anchor=anchor)
    def card(self,box,color=PANEL,edge=EDGE,r=17):
        self.d.rounded_rectangle(box,radius=r,fill=color,outline=edge,width=2)
    def line(self,points,color=ICE,width=3):
        self.d.line(points,fill=color,width=width,joint='curve')
    def dot(self,x,y,r,color,outline=None):
        self.d.ellipse((x-r,y-r,x+r,y+r),fill=color,outline=outline,width=2)
    def arrow(self,a,b,color=ICE,width=3):
        self.line([a,b],color,width)
        theta=atan2(b[1]-a[1],b[0]-a[0])
        size=12+width
        self.d.polygon([b,(b[0]-size*cos(theta-.48),b[1]-size*sin(theta-.48)),
                          (b[0]-size*cos(theta+.48),b[1]-size*sin(theta+.48))],fill=color)
    def title(self,title,subtitle):
        self.txt(46,31,title,32,bold=True)
        self.txt(47,75,subtitle,21,MUTED)
    def note(self,text,color=MUTED):
        self.txt(640,568,text,20,color,anchor='mm')
    def molecule(self,center,atoms,bonds,scale=1):
        """Simple ball-and-stick symbols; not quantitative molecular geometry."""
        x,y=center
        coords=[(x+dx*scale,y+dy*scale) for dx,dy,_ in atoms]
        for a,b in bonds:
            self.line([coords[a],coords[b]],(134,151,166),max(3,int(8*scale)))
        for (cx,cy),(_,_,(symbol,color)) in zip(coords,atoms):
            r=15*scale
            self.dot(cx+2,cy+3,r,(11,22,35))
            self.dot(cx,cy,r,color,(228,233,230))
            if scale>=.8:self.txt(cx,cy,symbol,max(10,int(16*scale)),BG,True,'mm')
    def resize(self,size):
        return self.im if size==self.im.size else self.im.resize(size,Image.Resampling.LANCZOS)

C=('C',CARBON); O=('O',OXY); H=('H',HYDRO)
CO2=([(-30,0,O),(0,0,C),(30,0,O)],[(0,1),(1,2)])
O2=([(-14,0,O),(14,0,O)],[(0,1)])
CO=([(-14,0,C),(14,0,O)],[(0,1)])
H2O=([(-20,14,H),(0,0,O),(20,14,H)],[(0,1),(1,2)])

def oxygen_reactions():
    p=Plate(28087)
    p.title('Hai con đường có thể tạo O₂','Cùng sản phẩm oxy, nhưng cơ chế tạo thành khác nhau')
    for x,col,tag,desc in ((47,MINT,'SINH HỌC','Quang hợp giải phóng oxy'),(657,GOLD,'PHI SINH HỌC','Quang phân CO₂ dưới tia cực tím')):
        p.card((x,115,x+576,535))
        p.line([(x+18,117),(x+558,117)],col,4)
        p.txt(x+24,135,tag,18,col,True)
        p.txt(x+24,166,desc,26,bold=True)
    # Photosynthesis: leaf icon (illustrates process, not cellular anatomy)
    for mx,formula,model in ((159,'CO₂',CO2),(316,'H₂O',H2O)):
        p.molecule((mx,248),*model,1.1);p.txt(mx,285,formula,22,anchor='mm')
    p.txt(237,251,'+',24,MUTED,True,'mm')
    p.arrow((366,250),(444,250),MINT,5)
    p.molecule((525,248),*O2,1.1);p.txt(525,285,'O₂ + hữu cơ',20,anchor='mm')
    for x in (127,163,199):
        p.arrow((x-15,318),(x,344),GOLD,3)
    p.d.ellipse((128,354,238,414),fill=(43,111,94),outline=MINT,width=3)
    p.line([(147,405),(219,365)],MINT,3)
    p.txt(269,359,'Ánh sáng + sắc tố',22,MINT,True)
    p.txt(269,393,'Tạo chất hữu cơ',22)
    p.txt(335,467,'6CO₂ + 6H₂O → C₆H₁₂O₆ + 6O₂',25,MINT,True,'mm')
    p.txt(335,505,'Phương trình tổng quát',18,MUTED,anchor='mm')
    p.molecule((765,248),*CO2,1.1);p.txt(765,285,'2CO₂',22,anchor='mm')
    p.arrow((830,248),(925,248),GOLD,5)
    p.txt(877,218,'UV',22,GOLD,True,'mm')
    p.molecule((1025,248),*CO,1.1);p.txt(1025,285,'2CO',22,anchor='mm')
    p.txt(1092,249,'+',24,MUTED,True,'mm')
    p.molecule((1164,248),*O2,1.1);p.txt(1164,285,'O₂',22,anchor='mm')
    p.card((681,329,1209,418),(38,42,48),(102,88,62),12)
    p.txt(703,347,'Dấu hiệu cần kiểm thêm:',21,GOLD,True)
    p.txt(703,380,'CO, CO₂ và môi trường bức xạ sao',23)
    p.txt(945,467,'2CO₂ → 2CO + O₂',25,GOLD,True,'mm')
    p.txt(945,505,'Gộp các bước, không mô tả tốc độ',18,MUTED,anchor='mm')
    p.note('O₂ chỉ là một dấu hiệu tiềm năng; cần đánh giá nguồn gốc trong bối cảnh.',WHITE)
    return p

def chemosynthesis():
    p=Plate(28029)
    p.title('Hóa tổng hợp: từ năng lượng hóa học đến chất hữu cơ','Ví dụ vi sinh vật oxy hóa sulfide ở môi trường thủy nhiệt trên Trái Đất')
    p.card((46,118,626,532));p.card((654,118,1234,532))
    p.line([(65,120),(607,120)],GOLD,4); p.line([(672,120),(1215,120)],MINT,4)
    p.txt(70,145,'1  ·  Thu năng lượng',27,GOLD,True)
    p.txt(70,185,'Oxy hóa H₂S trong môi trường có O₂',21,MUTED)
    p.molecule((197,270),[(-22,15,H),(0,0,('S',SULFUR)),(22,15,H)],[(0,1),(1,2)],1.55)
    p.txt(197,335,'H₂S',25,anchor='mm')
    p.txt(280,272,'+',30,anchor='mm')
    p.molecule((361,270),*O2,1.55);p.txt(361,335,'2O₂',25,anchor='mm')
    p.arrow((421,271),(509,271),GOLD,5)
    p.dot(553,271,26,GOLD);p.txt(553,272,'E',25,BG,True,'mm')
    p.card((68,360,604,441),(28,46,58),(97,110,97),12)
    p.txt(336,393,'H₂S + 2O₂ → SO₄²⁻ + 2H⁺',25,WHITE,True,'mm')
    p.txt(336,421,'Giải phóng năng lượng hóa học',20,GOLD,anchor='mm')
    p.txt(336,482,'Không cần ánh sáng làm nguồn năng lượng',20,MUTED,anchor='mm')
    p.txt(678,145,'2  ·  Cố định carbon',27,MINT,True)
    p.txt(678,185,'Tế bào dùng năng lượng để tổng hợp chất hữu cơ',20,MUTED)
    # Procedural cell symbol with membrane and carbon stream.
    p.d.ellipse((818,235,1080,383),fill=(29,71,77),outline=MINT,width=4)
    p.d.ellipse((832,246,1066,371),outline=(77,141,131),width=2)
    p.molecule((720,271),*CO2,.92)
    p.txt(720,319,'CO₂',20,anchor='mm')
    p.arrow((767,270),(816,270),ICE,5)
    p.dot(901,264,19,GOLD); p.txt(901,264,'E',18,BG,True,'mm')
    p.arrow((924,267),(960,307),GOLD,3)
    for dx,dy in ((0,0),(16,18),(39,18),(55,0),(39,-18),(16,-18)):
        p.dot(971+dx,325+dy,9,MINT)
    p.arrow((1080,307),(1147,307),MINT,5)
    p.txt(1157,267,'Chất',21,MINT,True,'mm')
    p.txt(1157,291,'hữu cơ',21,MINT,True,'mm')
    p.txt(949,409,'Mạch phản ứng trong tế bào',22,MINT,True,'mm')
    p.txt(949,481,'Carbon từ CO₂  →  carbon hữu cơ',25,WHITE,True,'mm')
    p.note('Hai bước liên hệ qua năng lượng; không phải mọi vi sinh vật dùng cùng con đường.',WHITE)
    return p

# A cladogram with eukaryotes arising from within an archaeal lineage.
# Coordinates represent only topology, not rates, duration, or support.
TREE_ROOT=(180,347)
TREE_EDGES=(
    (MINT,((180,347),(270,347),(270,240),(428,240),(428,211),(839,211))),
    (MINT,((428,240),(428,269),(839,269))),
    (BLUE,((270,347),(270,414),(426,414),(426,340),(839,340))),
    (BLUE,((426,414),(426,469),(510,469),(510,411),(839,411))),
    (BLUE,((510,469),(510,511),(673,511))),
    (PINK,((673,511),(839,511))),
)
def lu_tree():
    p=Plate(33015)
    p.title('Cây họ hàng của sinh vật hiện nay','Mô hình hai miền; nhánh sinh vật nhân thực xuất phát trong dòng cổ khuẩn')
    p.card((47,116,1233,548))
    p.txt(74,144,'Tổ tiên sâu',22,MUTED)
    p.txt(839,144,'Hiện nay',22,MUTED,anchor='ma')
    p.arrow((100,178),(839,178),EDGE,2)
    p.txt(82,323,'LUCA',25,GOLD,True,'lm')
    for color,edge in TREE_EDGES:
        p.line(edge,color,4)
    p.dot(*TREE_ROOT,10,GOLD,WHITE)
    p.txt(860,240,'VI KHUẨN',24,MINT,True,'lm')
    p.txt(860,340,'CỔ KHUẨN',24,BLUE,True,'lm')
    p.txt(860,407,'Cổ khuẩn gần dòng',20,BLUE,anchor='lm')
    p.txt(860,433,'nhân thực',20,BLUE,anchor='lm')
    p.txt(860,511,'NHÂN THỰC',24,PINK,True,'lm')
    for y,col in ((211,MINT),(269,MINT),(340,BLUE),(411,BLUE),(511,PINK)):
        p.dot(839,y,7,col)
    p.txt(572,438,'Nguồn gốc nhân thực',17,MUTED)
    p.txt(572,461,'còn phức tạp',17,MUTED)
    p.note('Chiều dài nhánh không là thời gian; không hàm ý vi khuẩn hiện đại là tổ tiên trực tiếp.')
    return p

def luca_scene():
    p=Plate(33048)
    p.title('Lần ngược cây họ hàng về LUCA','Những điểm chung ở tế bào hiện nay hỗ trợ suy luận về tổ tiên chung')
    p.card((46,118,1234,548))
    # visual stage: present day sample groups, merged toward one root
    names=(('Vi khuẩn',MINT),('Cổ khuẩn',BLUE),('Nhân thực',PINK))
    for j,(name,col) in enumerate(names):
        x=280+j*360
        p.card((x-126,153,x+126,278),(22,41,57),EDGE,14)
        p.txt(x,175,name,24,col,True,'mm')
        if j==0:
            p.d.rounded_rectangle((x-48,207,x+48,245),radius=19,fill=(41,88,82),outline=col,width=3)
            for k in range(8):p.dot(x-33+k*9,224+5*sin(k*1.6),3,col)
        elif j==1:
            p.d.ellipse((x-28,199,x+28,254),fill=(37,67,102),outline=col,width=3)
            p.line([(x+25,224),(x+45,231),(x+59,216)],col,3)
            p.line([(x-19,212),(x+14,239)],col,2)
        else:
            p.d.ellipse((x-44,194,x+44,259),fill=(62,46,76),outline=col,width=3)
            p.dot(x-6,226,16,(107,76,121),col);p.dot(x+24,235,8,col)
        p.arrow((x,278),(x,308),col,3)
    p.card((144,311,1137,387),(26,45,61),EDGE,13)
    p.txt(640,331,'Các điểm chung: DNA · ATP · bộ máy dịch mã (ribosome)',27,WHITE,True,'mm')
    p.txt(640,365,'Dữ liệu so sánh các tế bào đang tồn tại',20,MUTED,anchor='mm')
    p.arrow((640,387),(640,426),GOLD,5)
    p.card((426,429,854,516),(46,48,45),GOLD,18)
    p.txt(640,457,'LUCA',31,GOLD,True,'mm')
    p.txt(640,485,'Tổ tiên chung gần nhất',20,WHITE,anchor='mm')
    p.txt(640,505,'của sự sống tế bào hiện nay',18,WHITE,anchor='mm')
    p.txt(164,473,'Không phải',22,MUTED,True)
    p.txt(164,502,'ảnh sinh vật thật',21,MUTED)
    p.txt(896,462,'Có thể có sự sống',20,MUTED)
    p.txt(896,491,'trước LUCA',22,GOLD,True)
    p.note('Ba nhóm ở trên là nhóm đang sống, không phải ba nhánh tách trực tiếp đồng thời từ LUCA.')
    return p

BUILDERS={'SC087':oxygen_reactions,'GFX029':chemosynthesis,'SC048':luca_scene,'GFX015':lu_tree}

def image(key,size,time=.4):
    """A full-screen evidence board; the camera stays orthogonal for legibility."""
    return BUILDERS[key]().resize(size)
