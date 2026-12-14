from PIL import Image, ImageDraw, ImageFont, ImageFilter
import random
SS=2; W,H=1080*SS,1920*SS
MK='cards/maoken.ttf'; EMO='cards/emoji.ttf'
CH=(84,84,84); LAV=(207,205,229); PINK=(222,181,194); PINKD=(206,150,170); BLUE=(158,188,236); BLUED=(120,150,205)
im=Image.new('RGBA',(W,H),(252,252,254,255)); d=ImageDraw.Draw(im)
r=random.Random(7)
for _ in range(90):
    x=r.randint(0,W); y=r.randint(0,H); s=r.choice([3,4,5,7,9])*SS
    d.ellipse((x-s,y-s,x+s,y+s),fill=(222,230,246))
def emoji(ch,px):
    f=ImageFont.truetype(EMO,109); t=Image.new('RGBA',(160,160),(0,0,0,0))
    ImageDraw.Draw(t).text((10,10),ch,font=f,embedded_color=True); t=t.crop(t.getbbox())
    return t.resize((px,round(t.height*px/t.width)),Image.LANCZOS)
def title(lines,y0,px,gap):
    f=ImageFont.truetype(MK,px*SS)
    for i,(t,em) in enumerate(lines):
        w=d.textlength(t,font=f); ew=(px*SS*1.05 if em else 0); tw=w+ew; x=(W-tw)/2; y=y0*SS+i*gap*SS
        d.rounded_rectangle((x-14*SS,y+px*SS*0.52,x+tw+14*SS,y+px*SS*1.08),radius=14*SS,fill=LAV)
        d.text((x,y),t,font=f,fill=CH)
        if em: e=emoji(em,int(px*SS*0.95)); im.alpha_composite(e,(int(x+w+px*SS*0.08),int(y+px*SS*0.12)))
def center(t,y,px,col):
    f=ImageFont.truetype(MK,px*SS); w=d.textlength(t,font=f); d.text(((W-w)/2,y*SS),t,font=f,fill=col)
title([('明晚 8 點，',None),('我要送你一份聖誕禮物','🎁')],290,74,112)
center('跟韓文有關・免費・手機打開就能收',535,42,BLUED)
# blurred shop peek card
g=Image.open('rec/oF/R1/f00020.png').convert('RGBA').crop((0,120,1080,1560))
cw=520*SS; g=g.resize((cw,round(g.height*cw/g.width)),Image.LANCZOS).filter(ImageFilter.GaussianBlur(9*SS))
B=16*SS; c=Image.new('RGBA',(g.width+2*B,g.height+2*B),(255,255,255,255)); c.paste(g,(B,B))
m=Image.new('L',c.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,c.width-1,c.height-1),18*SS,fill=255); c.putalpha(m)
c=c.rotate(6,expand=True,resample=Image.BICUBIC)
sh=Image.new('RGBA',c.size,(0,0,0,0)); sh.putalpha(c.getchannel('A').point(lambda a:a*0.16)); sh=sh.filter(ImageFilter.GaussianBlur(14*SS))
cx=W//2+60*SS-c.width//2; cy=600*SS
im.alpha_composite(sh,(cx+8*SS,cy+14*SS)); im.alpha_composite(c,(cx,cy))
# gift box in front (lower-left)
d=ImageDraw.Draw(im)
bx,by,bw,bh=230*SS,950*SS,430*SS,290*SS
lid=34*SS
shl=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(shl).rounded_rectangle((bx+6*SS,by+14*SS,bx+bw+10*SS,by+bh+18*SS),20*SS,fill=(0,0,0,40)); im.alpha_composite(shl.filter(ImageFilter.GaussianBlur(10*SS))); d=ImageDraw.Draw(im)
d.rounded_rectangle((bx,by,bx+bw,by+bh),20*SS,fill=BLUE,outline=CH,width=5*SS)
d.rounded_rectangle((bx-22*SS,by-lid,bx+bw+22*SS,by+lid),16*SS,fill=(176,201,240),outline=CH,width=5*SS)
rw=56*SS; rx=bx+bw//2-rw//2
d.rectangle((rx,by-lid+3*SS,rx+rw,by+bh-3*SS),fill=PINK)
d.line((rx,by-lid+3*SS,rx,by+bh-3*SS),fill=CH,width=4*SS); d.line((rx+rw,by-lid+3*SS,rx+rw,by+bh-3*SS),fill=CH,width=4*SS)
# bow
kx,ky=bx+bw//2,by-lid
for sgn in (-1,1):
    lp=Image.new('RGBA',(260*SS,170*SS),(0,0,0,0)); ld=ImageDraw.Draw(lp)
    ld.ellipse((10*SS,10*SS,250*SS,160*SS),fill=PINK,outline=CH,width=5*SS)
    ld.ellipse((70*SS,55*SS,170*SS,115*SS),fill=PINKD)
    lp=lp.resize((200*SS,130*SS),Image.LANCZOS).rotate(sgn*-22,expand=True,resample=Image.BICUBIC)
    if sgn<0: lp=lp.transpose(Image.FLIP_LEFT_RIGHT)
    px_=kx-lp.width+30*SS if sgn<0 else kx-30*SS
    im.alpha_composite(lp,(px_,ky-lp.height+40*SS))
d=ImageDraw.Draw(im)
d.ellipse((kx-38*SS,ky-48*SS,kx+38*SS,ky+22*SS),fill=PINK,outline=CH,width=5*SS)
# hang tag on string
tx,ty=bx+bw-25*SS,by+70*SS
d.line((rx+rw,by+10*SS,tx+20*SS,ty+20*SS),fill=CH,width=4*SS)
tag=Image.new('RGBA',(360*SS,110*SS),(0,0,0,0)); td=ImageDraw.Draw(tag)
td.polygon([(0,55*SS),(40*SS,0),(354*SS,0),(354*SS,104*SS),(40*SS,104*SS)],fill=(255,255,255))
td.line([(0,55*SS),(40*SS,0),(354*SS,0),(354*SS,104*SS),(40*SS,104*SS),(0,55*SS)],fill=CH,width=5*SS)
td.ellipse((22*SS,45*SS,42*SS,65*SS),outline=CH,width=4*SS)
f=ImageFont.truetype(MK,38*SS); td.text((58*SS,30*SS),'12/23 20:00 拆',font=f,fill=CH)
tag=tag.rotate(-8,expand=True,resample=Image.BICUBIC); im.alpha_composite(tag,(tx,ty))
# small tree
t=Image.open('deco/xTree.png').convert('RGBA'); t=t.resize((round(t.width*190*SS/t.height),190*SS),Image.LANCZOS); im.alpha_composite(t,(60*SS,1090*SS))
d=ImageDraw.Draw(im)
center('按「提醒我」，拆禮物時通知你',1625,40,CH)
out=im.resize((1080,1920),Image.LANCZOS).convert('RGB'); out.save('out/story_1222_teaser.png')
# preview with sticker placeholder
pv=out.copy(); pd=ImageDraw.Draw(pv); pd.rounded_rectangle((200,1400,880,1590),30,outline=(230,80,80),width=4); pd.text((400,1490),'countdown sticker here',fill=(230,80,80))
pv.resize((540,960)).save('out/story_preview.png')
