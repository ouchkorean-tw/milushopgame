# Portaly "免費玩、免費聽" section banner, 2:1 like the 學習本 cards. Run from the scratchpad root.
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1600,800
MK='cards/maoken.ttf'
CH=(84,84,84); BLUE=(157,188,235); CREAM=(252,241,222); FLOOR=(228,199,154); PINK=(218,180,192); LAV=(207,205,229)
im=Image.new('RGBA',(W,H),(0,0,0,0))
card=Image.new('RGBA',(W,H),CREAM+(255,)); d=ImageDraw.Draw(card)
# floor
d.rectangle((0,H-110,W,H),fill=FLOOR); d.line((0,H-110,W,H-110),fill=(205,170,120),width=4)
# awning: alternating blue/white stripes with scalloped bottom
n=16; sw=W/n; top=0; bot=95
for i in range(n):
    c=BLUE if i%2==0 else (255,255,255)
    x0=i*sw; d.rectangle((x0,top,x0+sw,bot),fill=c)
    d.ellipse((x0,bot-sw/2+8,x0+sw,bot+sw/2-8),fill=c)
mask=Image.new('L',(W,H),0); ImageDraw.Draw(mask).rounded_rectangle((0,0,W-1,H-1),48,fill=255)
im.paste(card,(0,0),mask)
d=ImageDraw.Draw(im)
# badge
f=ImageFont.truetype(MK,40); t='打開就能用'; w=d.textlength(t,font=f)
d.rounded_rectangle((90,215,90+w+60,215+70),35,fill=PINK,outline=CH,width=4); d.text((120,226),t,font=f,fill=CH)
# title
f=ImageFont.truetype(MK,118); d.text((86,320),'免費玩、',font=f,fill=CH); d.text((86,460),'免費聽',font=f,fill=CH)
w=d.textlength('免費聽',font=f); 
f2=ImageFont.truetype(MK,42); d.text((92,610),'小遊戲＋每個單元的完整對話影片',font=f2,fill=(110,140,200))
# right: game screen as a phone card
g=Image.open('r520/oR/S2/f00140.png').convert('RGBA').crop((0,615,1080,1615)).resize((430,398),Image.LANCZOS)
B=16; ph=Image.new('RGBA',(g.width+2*B,g.height+2*B),(255,255,255,255)); ph.paste(g,(B,B))
m=Image.new('L',ph.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,ph.width-1,ph.height-1),26,fill=255); ph.putalpha(m)
fr=Image.new('RGBA',(ph.width+10,ph.height+10),(0,0,0,0)); ImageDraw.Draw(fr).rounded_rectangle((0,0,fr.width-1,fr.height-1),30,fill=CH); fr.alpha_composite(ph,(5,5))
fr=fr.rotate(-4,expand=True,resample=Image.BICUBIC)
sh=Image.new('RGBA',fr.size,(0,0,0,0)); sh.putalpha(fr.getchannel('A').point(lambda a:a*0.2)); sh=sh.filter(ImageFilter.GaussianBlur(14))
px,py=1020,175; im.alpha_composite(sh,(px+8,py+14)); im.alpha_composite(fr,(px,py))
# play badge
r=92; cx,cy=1010,560; d=ImageDraw.Draw(im)
d.ellipse((cx-r-6,cy-r-6,cx+r+6,cy+r+6),fill=CH); d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=BLUE)
d.polygon([(cx-30,cy-46),(cx-30,cy+46),(cx+50,cy)],fill=(255,255,255),outline=CH)
# ticket sticker from the game
tk=Image.open('ban/a_out.png').convert('RGBA'); tk=tk.crop(tk.getbbox()); tk=tk.resize((210,round(tk.height*210/tk.width)),Image.LANCZOS).rotate(10,expand=True,resample=Image.BICUBIC)
im.alpha_composite(tk,(1370,120))
im.save('out/portaly_free_banner.png')
pv=Image.new('RGBA',(W+80,H+80),(255,255,255,255)); pv.alpha_composite(im,(40,40)); pv.convert('RGB').resize((840,440)).save('out/portaly_free_banner_s.png')
