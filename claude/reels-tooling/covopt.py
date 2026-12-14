from PIL import Image, ImageDraw, ImageFont, ImageFilter
import random
W,H=1080,1920
MK='cards/maoken.ttf'
CH=(84,84,84); LAV=(207,205,229); PINK=(222,181,194); BLUE=(120,150,205)
game=Image.open('rec/oF/R1/f00020.png').convert('RGBA').crop((0,140,1080,1560))
def deco(n,h):
    im=Image.open(f'deco/{n}.png').convert('RGBA'); return im.resize((round(im.width*h/im.height),h),Image.LANCZOS)
def title(im,lines,y0,px=82,gap=118):
    d=ImageDraw.Draw(im); f=ImageFont.truetype(MK,px)
    for i,t in enumerate(lines):
        w=d.textlength(t,font=f); x=(W-w)/2; y=y0+i*gap
        d.rounded_rectangle((x-14,y+px*0.52,x+w+14,y+px*1.08),radius=14,fill=LAV)
        d.text((x,y),t,font=f,fill=CH)
def small(im,t,y,px=44,col=BLUE):
    d=ImageDraw.Draw(im); f=ImageFont.truetype(MK,px); w=d.textlength(t,font=f); d.text(((W-w)/2,y),t,font=f,fill=col)
def card(im,y,w=640,rot=-2):
    g=game.resize((w,round(game.height*w/game.width)),Image.LANCZOS)
    B=18; c=Image.new('RGBA',(g.width+2*B,g.height+2*B),(255,255,255,255)); c.paste(g,(B,B))
    m=Image.new('L',c.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,c.width-1,c.height-1),20,fill=255); c.putalpha(m)
    c=c.rotate(rot,expand=True,resample=Image.BICUBIC)
    sh=Image.new('RGBA',c.size,(0,0,0,0)); sh.putalpha(c.getchannel('A').point(lambda a:a*0.18)); sh=sh.filter(ImageFilter.GaussianBlur(14))
    x=(W-c.width)//2; im.alpha_composite(sh,(x+8,y+14)); im.alpha_composite(c,(x,y))
    wa=deco('xWashi',60)
    im.alpha_composite(wa.rotate(30,expand=True,resample=Image.BICUBIC),(x-40,y-30))
    im.alpha_composite(wa.rotate(-30,expand=True,resample=Image.BICUBIC),(x+c.width-wa.width+20,y-30))
    return y+c.height
def snow(im,n,col,seed=1):
    d=ImageDraw.Draw(im); r=random.Random(seed)
    for _ in range(n):
        x=r.randint(0,W); y=r.randint(240,1680); s=r.choice([3,4,5,7])
        d.ellipse((x-s,y-s,x+s,y+s),fill=col)
# option 1: white house style
im=Image.new('RGBA',(W,H),(252,252,254,255)); snow(im,60,(222,230,246))
title(im,['朋友學不起來，','我就開了一間店'],300)
b=card(im,560)
small(im,'免費韓文遊戲・手機直接玩',b+40)
t=deco('xTree',190); im.alpha_composite(t,(70,b-150))
im.convert('RGB').save('out/covopt/opt1.png')
# option 2: light christmas (garlands top/bottom, cream)
im=Image.new('RGBA',(W,H),(251,249,243,255)); snow(im,40,(232,236,246),2)
L=deco('xLights',80)
for x in range(-20,W,L.width-4): im.alpha_composite(L,(x,250)); im.alpha_composite(L.rotate(180),(x,1590))
title(im,['朋友學不起來，','我就開了一間店'],370)
b=card(im,620,w=600)
small(im,'免費韓文遊戲・手機直接玩',b+30,px=42)
im.convert('RGB').save('out/covopt/opt2.png')
