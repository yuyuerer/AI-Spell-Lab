from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
from functools import lru_cache
W,H=1440,2560
P=Path(__file__).resolve().parents[1]/'lessons/2026/Vol.001_UI-UX/assets'
P.mkdir(parents=True,exist_ok=True)
BG='#F7F5EE'; INK='#182C35'; TEAL='#006D6A'; ORANGE='#B94A2D'; MUTED='#45616A'; LINE='#C3D1CB'; WHITE='#FFFFFF'; PALE='#E3F1EC'; GRAY='#DFE6E3'; RED='#B94A2D'; BLUE='#264D73'
F='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'; B='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
@lru_cache(None)
def font(s,b=False): return ImageFont.truetype(B if b else F,s,index=2)
def txt(d,x,y,t,s=42,c=INK,b=False):
    f=font(s,b); d.text((x,y),t,font=f,fill=c,anchor='lt')
    assert x+d.textlength(t,font=f)<=W-25,(t,x,d.textlength(t,font=f))
def lines(d,t,maxw,s,b=False):
    f=font(s,b); rows=[]; row=''
    for ch in t:
        if ch=='\n': rows.append(row); row=''; continue
        if row and d.textlength(row+ch,font=f)>maxw: rows.append(row); row=ch
        else: row+=ch
    if row: rows.append(row)
    return rows
def wrap(d,x,y,t,maxw,s=42,c=INK,b=False,maxlines=2):
    ll=lines(d,t,maxw,s,b); assert len(ll)<=maxlines,(t,ll)
    for j,l in enumerate(ll):txt(d,x,y+j*(s+17),l,s,c,b)
    return y+len(ll)*(s+17)
def rect(d,b,fill,outline=None,width=2,r=0):
    if r: d.rounded_rectangle(b,r,fill=fill,outline=outline,width=width)
    else:d.rectangle(b,fill=fill,outline=outline,width=width)
def hline(d,x,y,w,c=LINE,wd=3): d.line((x,y,x+w,y),fill=c,width=wd)
def header(kind,page,sub):
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
    rect(d,(72,75,169,90),TEAL);txt(d,194,58,'AI SPELL LAB  /  VOL.001',38,TEAL,True)
    txt(d,72,132,kind,86,INK,True)
    txt(d,74,249,sub,44,MUTED)
    hline(d,72,330,1296,INK,4)
    hline(d,72,2444,1296,INK,3); txt(d,72,2470,'UI/UX 与视觉设计',35,INK,True);txt(d,1020,2470,page,35,TEAL,True)
    return im,d
items=[
('Visual Hierarchy','视觉层级','用大小、位置与对比建立阅读优先级。','AI：主指标 32px，次级信息降权。'),
('Negative Space','负空间 / 留白','留白帮相关信息分组，也让内容呼吸。','AI：组内 8px，组间 24px。'),
('Modular Grid','模块化网格','以重复行列和间隔组织、对齐模块。','AI：12 列网格；结果区跨 8 列。'),
('Contrast','对比','利用亮度、尺寸等差异区分信息。','AI：普通正文对比度至少 4.5:1。'),
('Minimalism','极简设计','删除非必要内容，保留任务必需信息。','AI：移除重复标题，保留单位与状态。'),
('Flat Design','扁平化设计','简化材质与立体装饰，突出清晰形状。','AI：纯色表面，保留可点击线索。'),
('Gradient','渐变','控制方向与颜色停靠点，形成连续过渡。','AI：仅标题区使用浅青白渐变。'),
('Responsive Design','响应式设计','根据视口重排内容，而非整体缩小。','AI：桌面双栏，窄屏单栏。'),
('Progressive Disclosure','渐进式披露','默认显示核心任务，按需展开高级项。','AI：高级设置可折叠，错误始终可见。'),
('Design Tokens','设计令牌','将设计决策命名并复用，便于主题维护。','AI：组件统一引用语义颜色和间距。')
]
for pg in range(2):
    im,d=header('知识海报',f'0{pg+1} / 02','基础原则与风格' if pg==0 else '视觉技法、交互与工程化')
    for j,(en,zh,definition,action) in enumerate(items[pg*5:pg*5+5]):
        y=380+j*401
        rect(d,(72,y,176,y+98),TEAL,r=16);txt(d,91,y+14,f'{pg*5+j+1:02}',53,WHITE,True)
        txt(d,206,y-2,zh,56,INK,True);txt(d,207,y+77,en,37,TEAL,True)
        wrap(d,206,y+150,definition,1135,47,maxlines=2)
        rect(d,(206,y+238,1368,y+333),PALE,r=14)
        txt(d,233,y+257,action,40,TEAL,True)
        if j<4:hline(d,206,y+369,1162,LINE,3)
    im.save(P/('poster.png' if pg==0 else 'poster-02.png'),optimize=True)

# Atlas thumbnails: controlled original diagram, fixed content per comparison.
def panel(d,x,y,w,h):rect(d,(x,y,x+w,y+h),WHITE,LINE,3,18)
def mini_button(d,x,y,w,h,label,fill=TEAL,color=WHITE,outline=None):
    rect(d,(x,y,x+w,y+h),fill,outline,3,12);txt(d,x+16,y+11,label,30,color,True)
def bars(d,x,y,widths,col=MUTED,dy=24):
    for i,a in enumerate(widths):rect(d,(x,y+dy*i,x+a,y+dy*i+10),col,r=4)
def mini(d,x,y,i,side):
    w,h=628,225; panel(d,x,y,w,h)
    X=x+24;Y=y+20
    if i==0: # hierarchy
        if side==0:
            for n,t in enumerate(('Cd  0.31','速度 30 m/s','运行完成')):
                txt(d,X,Y+n*58,t,39,TEAL,True)
        else:
            txt(d,X,Y,'Cd  0.31',76,INK,True);txt(d,X,Y+105,'速度 30 m/s',34,MUTED);txt(d,X+302,Y+109,'运行完成',30,TEAL,True)
    elif i==1: # space
        if side==0:
            for n,t in enumerate(('速度 30 m/s','密度 1.2 kg/m³','计算结果','Cd 0.31')):
                txt(d,X,Y+n*43,t,35,INK,n==2)
        else:
            txt(d,X,Y,'速度 30 m/s',34,INK);txt(d,X+273,Y,'密度 1.2 kg/m³',34,INK)
            hline(d,X,Y+73,560,LINE,3)
            txt(d,X,Y+102,'计算结果',32,MUTED);txt(d,X+225,Y+100,'Cd 0.31',47,INK,True)
    elif i==2:
        if side==0:
            for a,b,c,e in [(0,5,250,85),(266,22,565,111),(25,108,293,180),(310,146,535,185)]:rect(d,(X+a,Y+b,X+c,Y+e),GRAY,r=7)
        else:
            for a in [0,192,384]:
                rect(d,(X+a,Y,X+a+174,Y+84),PALE,r=8)
                rect(d,(X+a,Y+100,X+a+174,Y+184),GRAY,r=8)
    elif i==3:
        txt(d,X,Y+16,'运行完成',57,'#B9C7C4' if side==0 else INK,True)
        txt(d,X,Y+109,'结果已保存',39,'#C4CBCB' if side==0 else MUTED)
    elif i==4: # minimalism
        txt(d,X,Y,'结果',35,INK,True)
        if side==0:
            mini_button(d,X+272,Y-3,296,54,'仿真结果',GRAY,INK)
            txt(d,X,Y+61,'核心指标  Cd  0.31',36,INK)
            for k,t in enumerate(('重要','核心','结果')):
                mini_button(d,X+180*k,Y+129,164,53,t,GRAY,MUTED)
        else:
            txt(d,X,Y+64,'Cd  0.31',67,INK,True)
            mini_button(d,X+361,Y+124,208,54,'查看图例')
    elif i==5: # flat style versus simulated skeuo
        if side==0:
            for n in range(72):
                v=int(208-1.00*n);col=(v,v,v);d.line((X+95,Y+55+n,X+455,Y+55+n),fill=col,width=1)
            rect(d,(X+95,Y+55,X+455,Y+126),None,'#757575',4,14)
            txt(d,X+180,Y+65,'开始计算',40,INK,True)
        else:
            mini_button(d,X+95,Y+55,360,72,'开始计算')
            d.rounded_rectangle((X+86,Y+46,X+464,Y+136),16,outline=BLUE,width=3)
    elif i==6: # gradient vs solid
        a=(216,243,240);b=(255,255,255)
        if side==0:rect(d,(X,Y+2,X+576,Y+183),PALE,r=4)
        else:
            for n in range(576):
                frac=n/575; rgb=tuple(round(a[k]*(1-frac)+b[k]*frac) for k in range(3));d.line((X+n,Y+2,X+n,Y+183),fill=rgb)
        txt(d,X+35,Y+44,'分析工作台',50,INK,True);txt(d,X+36,Y+113,'结果与参数',34,TEAL)
    elif i==7: # responsive
        # same content in phone. Show tiny shrunken interface vs stacked
        fx=X+170;fy=Y-5;rect(d,(fx,fy,fx+235,fy+196),WHITE,INK,4,13)
        if side==0:
            rect(d,(fx+12,fy+20,fx+145,fy+100),GRAY,r=5);rect(d,(fx+153,fy+20,fx+221,fy+100),PALE,r=5)
            txt(d,fx+17,fy+113,'Cd 0.31',20,MUTED);bars(d,fx+16,fy+147,[190,100],MUTED,17)
        else:
            rect(d,(fx+15,fy+18,fx+220,fy+105),GRAY,r=6);txt(d,fx+20,fy+119,'Cd 0.31',35,INK,True);hline(d,fx+20,fy+178,185,TEAL,6)
    elif i==8:
        if side==0:
            txt(d,X,Y,'计算参数',38,INK,True); txt(d,X,Y+54,'速度 30  核数 4',34,INK);txt(d,X,Y+103,'步数 2000  松弛 0.3',34,INK);mini_button(d,X,Y+147,210,52,'开始')
        else:
            txt(d,X,Y,'速度 30 m/s',39,INK,True);mini_button(d,X,Y+62,210,54,'开始')
            rect(d,(X,Y+132,X+572,Y+188),PALE,r=9);txt(d,X+13,Y+142,'高级设置（已修改 1 项）',32,TEAL,True)
    elif i==9:
        if side==0:
            for n,col in enumerate(['#277689','#397B98','#246E86']):
                mini_button(d,X+194*n,Y+49,175,62,'主操作',col)
                txt(d,X+194*n,Y+135,col,27,MUTED)
        else:
            txt(d,X,Y,'color.action.primary',32,TEAL,True)
            for n in range(3):mini_button(d,X+194*n,Y+63,175,62,'主操作')
            txt(d,X,Y+148,'统一引用  →  一处调整',32,INK)
labels=[
('视觉层级','同等权重','重点突出'),
('负空间 / 留白','元素挤在一起','间距区分组别'),
('模块化网格','边缘错位','共享行列边线'),
('对比','浅灰小字难辨','深字浅底清晰'),
('极简设计','重复装饰干扰','仅留必要信息'),
('扁平化设计','立体拟物按钮','纯色与清楚焦点'),
('渐变','纯色表面','浅青到白过渡'),
('响应式设计','桌面内容整体缩小','重新排列适应窄屏'),
('渐进式披露','参数全部展开','默认核心 / 高级可展开'),
('设计令牌','组件分别硬编码','语义令牌统一映射')
]
for pg in range(2):
    im,d=header('视觉对比图鉴',f'0{pg+1} / 02','同一任务，比较布局与信息结构' if pg==0 else '对照样式与实现选择')
    for j,(zh,left,right) in enumerate(labels[pg*5:pg*5+5]):
        i=pg*5+j;y=369+j*408
        txt(d,72,y,zh,48,INK,True)
        # gradient and flat are comparisons, not universally right/wrong
        txt(d,72,y+70,left,38,MUTED,True);txt(d,740,y+70,right,38,TEAL,True)
        mini(d,72,y+129,i,0);mini(d,740,y+129,i,1)
        if j<4:hline(d,72,y+379,1296,LINE,3)
    im.save(P/('comparison.png' if pg==0 else 'comparison-02.png'),optimize=True)
for p in P.glob('*.png'):
    im=Image.open(p);im.load();assert im.size==(1440,2560) and im.format=='PNG'
    print(p.name,im.size,p.stat().st_size)


# Worked example for the second edition
im,d=header('同一个数，能用吗？','CASE  /  01','任务 A17   /   结果页改版练习   /   虚构数据')
for k,y in enumerate([400,1250]):
    txt(d,72,y,['A    只看到了数值','B    数值与可信度一起读'][k],54,INK,True)
    panel(d,72,y+105,1296,580)
    txt(d,130,y+166,'A17     /     阻力系数 Cd',45,MUTED,True)
    txt(d,130,y+265,'0.310',126,INK,True)
    if k:
        rect(d,(680,y+275,1280,y+415),'#FDE8DB',r=18)
        txt(d,722,y+312,'未收敛 · 暂定值',61,RED,True)
    else:
        txt(d,710,y+310,'计算已结束',56,TEAL,True)
    hline(d,130,y+465,1160)
    txt(d,130,y+520,'来流速度   30 m/s',46,INK)
    if k:
        rect(d,(780,y+505,1280,y+618),TEAL,r=14)
        txt(d,875,y+535,'查看残差记录',50,WHITE,True)
    else:
        txt(d,780,y+520,'更多信息',46,MUTED)
    txt(d,75,y+732,['风险    进程结束容易被误读为结果可用。','改法    先说明状态，再给出核查入口。'][k],45,TEAL,True)
rect(d,(72,2110,1368,2370),INK,r=20)
txt(d,125,2160,'换成模型评测页，应该把什么放在分数旁？',48,WHITE,True)
txt(d,125,2260,'想想测试集、样本数和评测是否完整。',43,PALE)
im.save(P/'case.png',optimize=True)
