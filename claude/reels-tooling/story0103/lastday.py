# 1/3 last-day reminder stories (2 pages). Run from the scratchpad root.
exec(open('story/guide.py').read().split('# P1 cover')[0])
from PIL import Image, ImageDraw, ImageFont
import math
def title_emoji(im,t,em,y,px=84):
    d=ImageDraw.Draw(im); f=ImageFont.truetype(MK,px); e=emoji(em,int(px*0.95))
    w=d.textlength(t,font=f); tot=w+16+e.width; x=(W-tot)/2
    d.rounded_rectangle((x-14,y+px*0.52,x+w+14,y+px*1.08),radius=14,fill=LAV); d.text((x,y),t,font=f,fill=CH)
    im.alpha_composite(e,(int(x+w+16),int(y+px*0.05)))
J=Image.open('r525/o/clean.png').convert('RGBA').crop((60,345,1040,1095))
GREEN=(127,163,124); RED=(215,82,95)

# page 1: reminder + countdown sticker space
im=base(31)
title(im,['聖誕暗號'],300,88)
title_emoji(im,'今天最後一天','🎄',430,88)
b=card(im,J,W/2,620,700,-2)
text(im,['今晚 23:59 前','在小舖輸入暗號，看完聖誕音樂會','票根和貼紙就會一直留在你的手帳裡'],b+50,46,72)
im.convert('RGB').save('out/story_0103_1.png')
pv=im.copy(); d=ImageDraw.Draw(pv); d.rounded_rectangle((260,1500,820,1690),30,outline=(230,80,80),width=5); d.text((300,1575),'countdown sticker',fill=(230,80,80))
pv.convert('RGB').resize((540,960)).save('out/story_0103_1_s.png'); print('p1 text bottom',b+50+72*3)

# page 2: how to get the code
def dk(n,h):
    x=Image.open(f'deco/{n}.png').convert('RGBA'); x=x.crop(x.getbbox()); return x.resize((round(x.width*h/x.height),h),Image.LANCZOS)
im=base(32)
title(im,['還沒拿到暗號？'],330,88)
text(im,['直接回覆這則限動','我把暗號私訊給你'],520,54,84)
e=emoji('💌',90); im.alpha_composite(e,((W-e.width)//2,710))
# what you get
box=(110,880,970,1300); d=ImageDraw.Draw(im); d.rounded_rectangle(box,36,fill=(255,255,255),outline=LAV,width=5)
text(im,['可以換到'],910,42,60,BLUED)
items=[dk('xTicket',88),dk('xWashi',40),dk('xTree',105),dk('xSanta',100)]
tw=sum(x.width for x in items)+44*3; x=(W-tw)//2
for it in items:
    im.alpha_composite(it,(x,1060-it.height//2+10)); x+=it.width+44
text(im,['聖誕音樂會門票・聖誕紙膠帶・聖誕便條','聖誕樹和聖誕老人貼紙'],1160,36,54)
text(im,['怎麼兌換，看精選動態「遊戲暗號兌換」'],1350,40,60,BLUED)
pill(im,'兌換和看音樂會，都要在 1/3 23:59 前',1450,40,(250,236,241))
text(im,['在這裡回覆 ↓'],1640,46,60,CH)
im.convert('RGB').save('out/story_0103_2.png')
im.convert('RGB').resize((540,960)).save('out/story_0103_2_s.png')
