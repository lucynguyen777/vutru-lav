"""Readable, separately reusable scientific diagrams and synthetic data charts."""
from math import cos, exp, sin
import numpy as np
from PIL import Image, ImageDraw

from engine.canvas import GOLD, ICE, MINT, PINK, SLATE, WHITE, TAU, font, tone


class Board:
    def __init__(self, image, bounds=None):
        self.image=image
        self.d=ImageDraw.Draw(image)
        self.x,self.y,self.w,self.h=bounds or (image.width*.09,image.height*.11,image.width*.82,image.height*.63)
        self.textsize=max(7,int(self.w/34))

    def pt(self,x,y):
        return self.x+x*self.w,self.y+y*self.h

    def line(self,values,color=ICE,width=2):
        self.d.line([self.pt(*q) for q in values],fill=color,width=max(1,round(self.w/360*width)),joint='curve')

    def dot(self,x,y,r,c,outline=None):
        a,b=self.pt(x,y)
        r*=self.h
        self.d.ellipse((a-r,b-r,a+r,b+r),fill=c,outline=outline,width=2)

    def text(self,x,y,s,c=WHITE,anchor='mm'):
        self.d.text(self.pt(x,y),s,fill=c,font=font(self.textsize),anchor=anchor)

    def box(self,x,y,dx,dy,fill,outline=None):
        self.d.rectangle((self.pt(x,y),self.pt(x+dx,y+dy)),fill=fill,outline=outline)

    def arrow(self,a,b,color=ICE):
        self.line([a,b],color)
        v=np.array(a)-b
        v=v/max(1e-6,np.linalg.norm(v))
        for sign in (-1,1):
            w=np.array(b)+v*.043+sign*np.array([-v[1],v[0]])*.024
            self.line([b,w],color)

    def axis(self,xlabel,ylabel):
        for j in range(1,6):
            q=j*.13
            self.line([(.10,q),(.94,q)],tone(SLATE,.56),1)
        self.arrow((.10,.82),(.96,.82),WHITE)
        self.arrow((.10,.82),(.10,.02),WHITE)
        self.text(.54,.96,xlabel)
        self.text(.13,.08,ylabel,anchor='lm')

    def curve(self,fn,color=ICE):
        x=np.linspace(0,1,145)
        self.line([(.11+.81*t,.81-.63*np.clip(fn(t),0,1)) for t in x],color)

    def flow(self,labels):
        xs=np.linspace(.10,.90,len(labels))
        for j,(x,tag) in enumerate(zip(xs,labels)):
            if j:
                self.arrow((xs[j-1]+.065,.45),(x-.07,.45))
            self.dot(x,.45,.103, (SLATE, (59,108,107), (120,88,65), (109,77,118))[j%4],ICE)
            self.text(x,.69,tag)


def circle(board,x,y,rx,ry,color):
    board.line([(x+rx*cos(a),y+ry*sin(a)) for a in np.linspace(0,TAU,120)],color)


def chart(b,n):
    if n==9:
        b.axis('Thời gian','Độ sáng tương đối')
        b.curve(lambda x:.76-.47*exp(-((x-.52)/.126)**8),ICE)
        b.text(.54,.64,'Hành tinh che một phần ánh sáng',GOLD)
    elif n==10:
        b.axis('Bước sóng','Ánh sáng truyền qua')
        b.curve(lambda x:.78-sum(a*exp(-((x-c)/w)**2) for a,c,w in
                                 [(.44,.28,.028),(.31,.51,.04),(.56,.76,.031)]),MINT)
        for x in (.337,.52,.72):
            b.line([(x,.37),(x,.50)],GOLD,1)
    elif n==17:
        b.axis('Thời gian','Biến dạng tương đối')
        b.curve(lambda x:.48+.44*exp(-((x-.76)/.25)**2)*sin(14*x+30*x*x+65*x**3),GOLD)
        b.text(.80,.17,'Tín hiệu mẫu',GOLD)
    elif n==18:
        b.axis('Khoảng cách','Vận tốc lùi xa')
        b.curve(lambda x:.02+.85*x,ICE)
        for j,x in enumerate(np.linspace(.16,.85,12)):
            b.dot(.11+.81*x,.81-.63*(.02+.85*x+.045*sin(j*2.2)),.026,GOLD)
    elif n==20:
        b.axis('Giá trị giả lập','Phép đo')
        for j,(q,e) in enumerate([(.53,.118),(.62,.091),(.57,.13)]):
            y=.28+.17*j
            b.line([(q-e,y),(q+e,y)],ICE)
            for x in (q-e,q+e):
                b.line([(x,y-.028),(x,y+.028)],ICE)
            b.dot(q,y,.031,GOLD)
    elif n==33:
        b.axis('Thời gian','Tín hiệu chuẩn hóa')
        b.curve(lambda x:.49+.29*sin(x*11+.2),MINT)
        for j,x in enumerate(np.linspace(.05,.95,16)):
            y=.81-.63*(.49+.29*sin(x*11+.2)+.052*cos(j*2.5))
            b.dot(.11+.81*x,y,.023,GOLD)
        b.text(.66,.14,'Vàng: điểm mẫu   Xanh: mô hình')
    elif n==34:
        b.axis('Giá trị giả lập','Mật độ xác suất')
        for j in range(18):
            x=.12+j*.044
            h=.56*exp(-((x-.51)/.17)**2)
            b.box(x,.81-h,.035,h,tone(ICE,.41 if j<5 or j>13 else .77))
        b.curve(lambda x:.9*exp(-((x-.50)/.215)**2),GOLD)
    else:
        raise KeyError(n)


def light_travel_board(b):
    # Categorical cards: equal widths intentionally do not encode distances.
    for i,(title,value,color) in enumerate((
            ('Mặt Trăng','~1,3 giây',ICE),
            ('Mặt Trời','~8 phút',GOLD),
            ('Andromeda','~2,5 triệu năm',MINT))):
        left=.027+i*.323
        b.box(left,.23,.30,.50,(19,40,61),(53,85,115))
        b.line([(left+.012,.24),(left+.286,.24)],color,3)
        cx=left+.15
        b.text(cx,.37,title,WHITE)
        b.text(cx,.585,value,color)
    b.text(.5,.07,'Ánh sáng đi đến Trái Đất mất bao lâu?',WHITE)
    b.text(.5,.93,'Ba mốc rời nhau, các ô không vẽ theo tỉ lệ',ICE)


def diagram(b,n):
    if n==27:
        from assets.snowball_vt26_qa import embed_heat
        embed_heat(b)
        return
    if n==9:
        from assets.transit_vt25_qa import embed_curve
        embed_curve(b)
    elif n in (10,17,18,20,33,34):
        chart(b,n)
    elif n==1:
        light_travel_board(b)
    elif n in (2,14,21):
        labels={
            2: [('1/1','Vũ trụ sơ khai'),('Đầu 9','Hệ Mặt Trời'),('31/12','Con người')],
            14:[('~4,54 tỉ năm','Trái Đất'),('~541 triệu năm','Đầu Cambri'),('66 triệu năm','Ranh giới K–Pg')],
            21:[('km','Khoảng cách'),('s','Thời gian'),('K','Nhiệt độ'),('nm','Bước sóng')],
        }[n]
        b.arrow((.07,.45),(.94,.45),ICE)
        for x,(a,c) in zip(np.linspace(.14,.84,len(labels)),labels):
            b.dot(x,.45,.041,GOLD)
            b.text(x,.29,a)
            b.text(x,.65,c,ICE)
        b.text(.50,.88,'Các mốc cách đều để dễ đọc' if n!=21 else 'Ví dụ đơn vị đo')
    elif n==7:
        b.text(.50,.07,'Điều kiện có thể hỗ trợ sự sống',WHITE)
        for i,(title,detail,col) in enumerate((('Nước lỏng','Dung môi',ICE),('Năng lượng','Duy trì phản ứng',GOLD),('Hóa học','Chất tham gia',MINT))):
            x=.02+i*.335
            b.box(x,.28,.29,.39,(19,39,60),col)
            b.text(x+.145,.39,title,col)
            b.text(x+.145,.55,detail,WHITE)
        b.text(.50,.88,'Điều kiện phù hợp không phải bằng chứng có sinh vật',ICE)
    elif n==3:
        # Qualitative brightness profile: not an angular diameter measurement.
        cx, cy = .34, .47
        for j in range(8):
            b.dot(cx,cy,.38-j*.014,tone(GOLD,.31+j*.08))
        b.dot(cx,cy,.26,(10,16,29))
        b.line([(.345,.46),(.475,.28),(.59,.28)],ICE,width=2)
        b.text(.615,.28,'Bóng hố đen',ICE,anchor='lm')
        b.line([(.43,.655),(.51,.75),(.59,.75)],GOLD,width=2)
        b.text(.615,.75,'Vùng phát xạ sáng',GOLD,anchor='lm')
        b.text(.50,.99,'Sơ đồ minh họa; không biểu diễn rìa chân trời sự kiện',WHITE)
    elif n==4:
        e=.76
        rx=.25
        ry=rx*(b.w/b.h)*(1-e*e)**.5
        circle(b,.415,.48,rx,ry,GOLD)
        for j in range(8):
            m=j/8*TAU
            q=m
            for _ in range(22):
                q-=(q-e*sin(q)-m)/(1-e*cos(q))
            b.dot(.415+rx*cos(q),.48+ry*sin(q),.025,ICE)
        foc=.415+rx*e
        b.dot(foc,.48,.031,WHITE)
        b.line([(foc,.48),(.81,.33),(.9,.33)],WHITE)
        b.text(.84,.26,'Sgr A*')
        b.text(.45,.96,'Các chấm cách nhau cùng khoảng thời gian',ICE)
        b.text(.45,.055,'S2 nhanh hơn khi qua gần tiêu điểm',WHITE)
    elif n==5:
        for x,c,a in [(.30,ICE,0),(.72,GOLD,1.4)]:
            for arm in (0,TAU/2):
                b.line([(x+.14*t*cos(7*t+a+arm),.41+.35*t*sin(7*t+a+arm))
                        for t in np.linspace(0,1,80)],c)
        b.arrow((.42,.80),(.62,.80))
        b.text(.52,.93,'Một kịch bản tương tác')
    elif n==6:
        for r,c in [(.43,TEAL_COLOR),(.37,SLATE),(.25,GOLD),(.13,PINK)]:
            b.dot(.41,.47,r,c)
        for i,(y,tag,color) in enumerate([(.20,'Vỏ',ICE),(.42,'Manti',WHITE),(.64,'Lõi ngoài',GOLD),(.80,'Lõi trong',PINK)]):
            b.line([(.47-i*.026,.24+i*.088),(.65,y),(.73,y)],color)
            b.text(.75,y,tag,color,'lm')
    elif n in (12,13,29,31):
        b.flow({
            12: ('Đám mây','Tiền sao','Dãy chính','Nhánh cuối'),
            13: ('H, He sơ khai','Tổng hợp trong sao','Phát tán vật chất'),
            29: ('Chất vô cơ','Oxy hóa','Năng lượng','Cố định carbon'),
            31: ('Nguồn năng lượng','Sinh vật sản xuất','Sinh vật tiêu thụ'),
        }[n])
        if n==12:
            b.text(.72,.91,'Nhánh cuối phụ thuộc khối lượng sao',ICE)
        elif n==31:
            b.text(.60,.91,'Nhiệt thoát ra ở các bậc',GOLD)
    elif n==8:
        for j,(tag,c) in enumerate(zip(('Vô tuyến','Vi ba','Hồng ngoại','Nhìn thấy','Tử ngoại','Tia X','Gamma'),
                                      (SLATE,ICE,PINK,MINT,GOLD,(152,142,216),WHITE))):
            x=.015+j*.14
            b.box(x,.28,.131,.32,tone(c,.71))
            b.text(x+.065,.68,tag)
        b.arrow((.92,.85),(.08,.85))
        b.text(.50,.96,'Bước sóng tăng về bên trái')
    elif n==11:
        b.dot(.48,.48,.43,(41,105,93))
        b.dot(.48,.48,.29,(27,47,70))
        b.dot(.48,.48,.13,GOLD)
        b.dot(.61,.38,.047,WHITE)
        b.text(.77,.69,'Vùng xét nước lỏng',MINT)
        b.text(.50,.96,'Còn phụ thuộc khí quyển và áp suất')
    elif n==15:
        for a,elbow,c,tag in [
            ((.18,.51),(.37,.31),(.58,.31),'Nhánh A'),((.37,.31),(.47,.17),(.73,.17),'Nhánh B'),
            ((.18,.51),(.32,.70),(.69,.70),'Nhánh C'),((.32,.70),(.46,.86),(.72,.86),'Nhánh D'),
        ]:
            b.line([a,elbow,c],ICE,3)
            b.dot(*elbow,.033,GOLD)
            b.text(c[0]+.03,c[1],tag,anchor='lm')
        b.text(.18,.41,'Tổ tiên chung')
    elif n==16:
        for i in range(2):
            x=.25+i*.5
            b.line([(x-.11,.33),(x-.02,.47),(x+.06,.62)],GOLD,5)
            b.line([(x-.02,.46),(x+.07,.56),(x+.09,.65)],ICE,4)
            for j in range(4+i):
                b.line([(x+.07,.63),(x+.02+.04*j,.78+.033*(j%2))],MINT,2)
            b.text(x,.94,('Vây thùy','Chi trước')[i])
        b.text(.50,.12,'Màu giống nhau biểu thị xương tương ứng')
    elif n in (19,27,32):
        if n==32:
            tags=['Trẻ hơn','~66 triệu năm','Cổ hơn']
            for j,c in enumerate([(148,111,83),GOLD,(100,75,83)]):
                b.box(.10,.16+j*.22,.59,.18,c)
                b.text(.73,.25+j*.22,tags[j],anchor='lm')
        else:
            for j in range(6):
                rx=.29-j*.037
                b.line([(.38+rx*cos(a),.50+(rx*1.28)*sin(a)+.041*sin(4*a+j)) for a in np.linspace(0,TAU,100)],
                       (SLATE,ICE,MINT,GOLD,PINK,WHITE)[j])
            b.dot(.37,.46,.056,GOLD)
            for j,tag in enumerate(('Cao','Trung bình','Thấp') if n==19 else ('Ấm','Trung bình','Lạnh')):
                b.box(.78,.26+j*.20,.048,.09,(GOLD,MINT,ICE)[j])
                b.text(.86,.30+j*.20,tag,anchor='lm')
            b.text(.40,.94,'Trường minh họa, không phải bản đồ đo')
    elif n==22:
        for x,r,c,tag in [(.19,.21,ICE,'Trái Đất'),(.43,.112,GOLD,'Sao Hỏa'),(.75,.38,MINT,'Hành tinh mẫu')]:
            b.dot(x,.48,r,c)
            b.text(x,.94,tag)
    elif n==23:
        for r in (.12,.21,.32,.44):
            circle(b,.51,.49,r,r*.78,ICE)
            b.dot(.51+r,.49,.039,PINK)
        b.dot(.51,.49,.095,GOLD)
        b.text(.50,.92,'Minh họa khoảng cách quỹ đạo')
    elif n==24:
        b.dot(.14,.47,.22,GOLD)
        b.dot(.50,.47,.085,WHITE)
        b.dot(.82,.47,.16,ICE)
        b.line([(.20,.28),(.52,.415),(.80,.47)],GOLD)
        b.line([(.20,.66),(.52,.525),(.80,.47)],GOLD)
        for x,s in [(.14,'Mặt Trời'),(.50,'Mặt Trăng'),(.82,'Trái Đất')]:
            b.text(x,.82,s)
        b.text(.50,.08,'Hình học nhật thực: bóng hướng ra xa Mặt Trời')
    elif n==25:
        from assets.venus_mercury_qa import embed_greenhouse
        embed_greenhouse(b)
    elif n in (26,28):
        b.line([(.10,.73),(.90,.73)],ICE,4)
        if n==26:
            for j in range(5):
                x=.26+j*.09
                b.arrow((x,.68),(x+.13,.17+.033*j),ICE)
            b.text(.72,.30,'Một phần hạt thoát')
        else:
            b.arrow((.19,.69),(.32,.22),GOLD)
            b.arrow((.34,.22),(.69,.22))
            b.arrow((.69,.23),(.73,.70))
            b.arrow((.67,.78),(.24,.78))
            b.text(.24,.14,'Bốc hơi')
            b.text(.75,.14,'Mưa')
    elif n==30:
        b.line([(.28,.67),(.50,.34),(.72,.67)],WHITE,5)
        for x,y,tag,c,r in [(.28,.67,'H',ICE,.115),(.50,.34,'O',PINK,.20),(.72,.67,'H',ICE,.115)]:
            b.dot(x,y,r,c)
            b.text(x,y,tag,(12,29,45))
        b.text(.50,.90,'Nước · H₂O')
    elif n==35:
        for j,(a,c) in enumerate([('Dự báo','Mỗi mô hình dự đoán gì?'),('Bằng chứng','Phép đo phân biệt được gì?'),
                                  ('Giới hạn','Còn điều gì chưa biết?')]):
            y=.11+j*.268
            b.box(.07,y,.88,.21,(25+j*5,48+j*5,67+j*4),SLATE)
            b.text(.14,y+.11,a,GOLD,'lm')
            b.text(.39,y+.11,c,WHITE,'lm')
    else:
        raise KeyError(n)


TEAL_COLOR = (98,164,172)
