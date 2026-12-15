from PIL import Image, ImageDraw, ImageFont, ImageFilter
import random
W,H=1080,1920
MK='cards/maoken.ttf'; KR='cards/gamja.ttf'
CH=(84,84,84); LAV=(207,205,229); BLUED=(110,140,200)
im=Image.new('RGBA',(W,H),(252,252,254,255)); d=ImageDraw.Draw(im); r=random.Random(11)
for _ in range(70):
    x=r.randint(0,W); y=r.randint(0,H); s=r.choice([3,4,5,7]); d.ellipse((x-s,y-s,x+s,y+s),fill=(222,230,246))
def runs(t):
    out=[];cur='';kr=None
    for ch in t:
        k='가'<=ch<='힯'
        if kr is None or k==kr: cur+=ch
        else: out.append((cur,kr)); cur=ch
        kr=k
    out.append((cur,kr)); return out
def mline(t,y,px,bar=True,col=CH):
    fm=ImageFont.truetype(MK,px); fk=ImageFont.truetype(KR,int(px*1.25))
    rs=runs(t); ws=[d.textlength(s,font=fk if k else fm) for s,k in rs]; tw=sum(ws); x=(W-tw)/2
    if bar: d.rounded_rectangle((x-14,y+px*0.52,x+tw+14,y+px*1.08),radius=14,fill=LAV)
    for (s,k),w in zip(rs,ws):
        d.text((x,y-(px*0.12 if k else 0)),s,font=fk if k else fm,fill=col,stroke_width=(max(1,px//30) if k else 0),stroke_fill=col); x+=w
mline('只有滿分接待過 준호',250,78)
mline('的人才知道',365,78)
mline('解開小檔案的人，你覺得他為什麼這樣問？',515,40,False,BLUED)
g=Image.open('rec/oT/d3.png').convert('RGBA')
# blur the job label and the unlocked fact
for box in [(300,1060,460,1130),(150,1380,1000,1545)]:
    reg=g.crop(box).filter(ImageFilter.GaussianBlur(14)); g.paste(reg,box[:2])
g=g.crop((50,250,1030,1662))
cw=580; g=g.resize((cw,round(g.height*cw/g.width)),Image.LANCZOS)
B=14; c=Image.new('RGBA',(g.width+2*B,g.height+2*B),(255,255,255,255)); c.paste(g,(B,B))
m=Image.new('L',c.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,c.width-1,c.height-1),18,fill=255); c.putalpha(m)
c=c.rotate(-2,expand=True,resample=Image.BICUBIC)
sh=Image.new('RGBA',c.size,(0,0,0,0)); sh.putalpha(c.getchannel('A').point(lambda a:a*0.16)); sh=sh.filter(ImageFilter.GaussianBlur(12))
x=(W-c.width)//2; y=610; im.alpha_composite(sh,(x+6,y+12)); im.alpha_composite(c,(x,y))
wa=Image.open('deco/xWashi.png').convert('RGBA'); wa=wa.resize((round(wa.width*60/wa.height),60),Image.LANCZOS)
im.alpha_composite(wa.rotate(30,expand=True,resample=Image.BICUBIC),(x-40,y-30))
im.alpha_composite(wa.rotate(-30,expand=True,resample=Image.BICUBIC),(x+c.width-wa.width+20,y-30))
print('card bottom',y+c.height)
im.convert('RGB').save('out/story_junho.png')
pv=im.convert('RGB').copy(); pd=ImageDraw.Draw(pv); pd.rounded_rectangle((240,1580,840,1760),30,outline=(230,80,80),width=4); pd.text((420,1660),'question sticker',fill=(230,80,80))
pv.resize((540,960)).save('out/story_junho_s.png')
