from PIL import Image, ImageDraw, ImageFont, ImageFilter
import random
W,H=1080,1920
MK='cards/maoken.ttf'; EMO='cards/emoji.ttf'
CH=(84,84,84); LAV=(207,205,229); PINK=(222,181,194); RING=(226,120,150); BLUED=(110,140,200)
O='rec/oC/'
def base(seed):
    im=Image.new('RGBA',(W,H),(252,252,254,255)); d=ImageDraw.Draw(im); r=random.Random(seed)
    for _ in range(70):
        x=r.randint(0,W); y=r.randint(0,H); s=r.choice([3,4,5,7])
        d.ellipse((x-s,y-s,x+s,y+s),fill=(222,230,246))
    return im
def emoji(ch,px):
    f=ImageFont.truetype(EMO,109); t=Image.new('RGBA',(160,160),(0,0,0,0))
    ImageDraw.Draw(t).text((10,10),ch,font=f,embedded_color=True); t=t.crop(t.getbbox())
    return t.resize((px,round(t.height*px/t.width)),Image.LANCZOS)
def title(im,lines,y0,px=76,gap=112):
    d=ImageDraw.Draw(im); f=ImageFont.truetype(MK,px)
    for i,t in enumerate(lines):
        w=d.textlength(t,font=f); x=(W-w)/2; y=y0+i*gap
        d.rounded_rectangle((x-14,y+px*0.52,x+w+14,y+px*1.08),radius=14,fill=LAV); d.text((x,y),t,font=f,fill=CH)
def text(im,lines,y0,px=44,gap=66,col=CH,align='c',x0=None):
    d=ImageDraw.Draw(im); f=ImageFont.truetype(MK,px)
    for i,t in enumerate(lines):
        w=d.textlength(t,font=f); x=(W-w)/2 if align=='c' else x0
        d.text((x,y0+i*gap),t,font=f,fill=col)
def shot(name,box,circles=()):
    g=Image.open(O+name+'.png').convert('RGBA'); d=ImageDraw.Draw(g)
    for (cx,cy,rx,ry) in circles:
        for k in range(3): d.ellipse((cx-rx-k*2,cy-ry-k*2,cx+rx+k*2,cy+ry+k*2),outline=RING,width=6)
    return g.crop(box)
def card(im,g,cx,y,w,rot=0):
    g=g.resize((w,round(g.height*w/g.width)),Image.LANCZOS)
    B=14; c=Image.new('RGBA',(g.width+2*B,g.height+2*B),(255,255,255,255)); c.paste(g,(B,B))
    m=Image.new('L',c.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,c.width-1,c.height-1),18,fill=255); c.putalpha(m)
    if rot: c=c.rotate(rot,expand=True,resample=Image.BICUBIC)
    sh=Image.new('RGBA',c.size,(0,0,0,0)); sh.putalpha(c.getchannel('A').point(lambda a:a*0.16)); sh=sh.filter(ImageFilter.GaussianBlur(12))
    x=int(cx-c.width/2); im.alpha_composite(sh,(x+6,y+12)); im.alpha_composite(c,(x,y)); return y+c.height
def arrow(im,x0,y0,x1,y1):
    d=ImageDraw.Draw(im); d.line((x0,y0,x1,y1),fill=CH,width=8)
    import math; a=math.atan2(y1-y0,x1-x0)
    for s in (0.5,-0.5): d.line((x1,y1,x1-38*math.cos(a+s),y1-38*math.sin(a+s)),fill=CH,width=8)
def pill(im,t,y,px=40,fill=(255,255,255),col=CH):
    d=ImageDraw.Draw(im); f=ImageFont.truetype(MK,px); w=d.textlength(t,font=f); x=(W-w)/2
    d.rounded_rectangle((x-36,y-18,x+w+36,y+px+22),radius=40,fill=fill,outline=CH,width=4); d.text((x,y),t,font=f,fill=col)

# P1 cover
im=base(1)
title(im,['聖誕暗號','怎麼拿？怎麼換？'],380,84,124)
q=Image.open(O+'h2.png').convert('RGBA').crop((300,300,780,620))
card(im,q,W/2,690,460,-3)
text(im,['① 拿暗號','② 換暗號','③ 領聖誕禮物'],1110,54,96,CH,'l',330)
pill(im,'兌換期間：12/23 – 1/3',1450,42,(250,236,241))
text(im,['點一下，一步一步教你 →'],1580,40,60,BLUED)
im.convert('RGB').save('out/hl_code_1.png')

# P2 get code
im=base(2)
title(im,['① 拿暗號'],330,84)
text(im,['私訊 @ouchkorean「聖誕禮物」','或到聖誕 Reels 留言「聖誕禮物」','我會把暗號私訊給你'],500,46,76)
text(im,['小提醒：在遊戲裡直接輸入「聖誕禮物」','會跳出這個畫面，暗號要看私訊喔'],800,38,58,BLUED)
g=shot('h3',(90,600,990,1560),[(546,1134,470,80)])
card(im,g,W/2,960,640,0)
im.convert('RGB').save('out/hl_code_2.png')

# P3 redeem
im=base(3)
title(im,['② 換暗號'],330,84)
text(im,['店舖左邊點「暗號」','輸入私訊收到的暗號，按「兌換」'],490,46,74)
g1=shot('h1',(40,260,1040,1700),[(219,735,95,95)])
g2=shot('h2',(90,300,990,1420),[(546,948,450,80),(546,1122,450,80)])
b1=card(im,g1,290,720,470,-2)
b2=card(im,g2,800,800,430,2)
arrow(im,540,1080,600,1080)
d=ImageDraw.Draw(im); f=ImageFont.truetype(MK,42)
for t,cx,y in (('① 點「暗號」',290,b1+36),('② 輸入 → 兌換',800,b1+36)):
    d.text((cx-d.textlength(t,font=f)/2,y),t,font=f,fill=CH)
im.convert('RGB').save('out/hl_code_3.png')

# P4 rewards
im=base(4)
title(im,['③ 領聖誕禮物'],330,84)
g=shot('h4',(90,240,1260,1500),[])
g=Image.open(O+'h4.png').convert('RGBA').crop((90,280,990,1440))
b=card(im,g,300,500,430,-2)
g5=shot('h5',(90,1380,990,1680),[])
text(im,['聖誕音樂會門票 1 張','聖誕便條樣式','聖誕紙膠帶','聖誕老人、聖誕樹貼紙'],560,40,64,CH,'l',560)
text(im,['到「出門玩」看','特別場聖誕音樂會','帶回票根和照片'],880,38,58,BLUED,'l',560)
g5=Image.open(O+'h5.png').convert('RGBA').crop((120,1416,960,1620)); b5=card(im,g5,W/2,b+40,640,0); by=b5+50
text(im,['票根和貼紙可以貼進遊戲裡的手帳','也可以存到手機留念 📱'],by,44,70)
pill(im,'暗號兌換到 1/3 為止',by+200,42,(250,236,241))
im.convert('RGB').save('out/hl_code_4.png')
S=Image.new('RGB',(4*360,640))
for i in range(4): S.paste(Image.open(f'out/hl_code_{i+1}.png').resize((360,640)),(360*i,0))
S.save('out/hl_code_sheet.png')
