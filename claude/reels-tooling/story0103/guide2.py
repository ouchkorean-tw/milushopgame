# Generic (non-seasonal) code guide for the 遊戲暗號兌換 highlight, from 1/4. Run from the scratchpad root.
exec(open('story/guide.py').read().split('# P1 cover')[0])
O='r525/o/'
def line_emoji(im,t,em,y,px=44,col=CH):
    d=ImageDraw.Draw(im); f=ImageFont.truetype(MK,px); e=emoji(em,int(px*1.05)); w=d.textlength(t,font=f)
    x=(W-w-12-e.width)/2; d.text((x,y),t,font=f,fill=col); im.alpha_composite(e,(int(x+w+12),int(y+2)))
def chip(im,head,body,y,fill):
    d=ImageDraw.Draw(im); fh=ImageFont.truetype(MK,50); fb=ImageFont.truetype(MK,40)
    d.rounded_rectangle((130,y,950,y+170),30,fill=fill,outline=CH,width=4)
    d.text((175,y+26),head,font=fh,fill=CH); d.text((175,y+98),body,font=fb,fill=CH)

# P1 cover
im=base(51)
title(im,['遊戲暗號','怎麼拿？怎麼換？'],380,84,124)
q=Image.open(O+'g2.png').convert('RGBA').crop((320,250,800,560))
card(im,q,W/2,690,440,-3)
text(im,['① 拿暗號','② 換暗號','③ 換到的東西去哪找'],1080,54,96,CH,'l',300)
pill(im,'新單元的暗號不會過期',1430,42,(250,236,241))
text(im,['點一下，一步一步教你 →'],1580,40,60,BLUED)
im.convert('RGB').save('out/hl_code2_1.png')

# P2 get code
im=base(52)
title(im,['① 拿暗號'],330,84)
text(im,['每次新單元上架','到那支 Reels 留言關鍵字'],500,50,80)
line_emoji(im,'我會把暗號私訊給你','💌',660,50)
text(im,['關鍵字寫在那支 Reels 的說明欄'],770,40,60,BLUED)
chip(im,'單元暗號','不會過期，什麼時候換都可以',930,(255,255,255))
chip(im,'節慶暗號','有兌換期限，期限會寫在限動和貼文',1140,(250,236,241))
im.convert('RGB').save('out/hl_code2_2.png')

# P3 redeem
im=base(53)
title(im,['② 換暗號'],330,84)
text(im,['店舖左邊點「暗號」','輸入私訊收到的暗號，按「兌換」'],490,46,74)
g1=shot('g1',(0,150,1080,1500),[(81,740,92,92)])
g2=shot('g2',(40,760,1040,1150),[(546,893,470,80),(546,1070,470,78)])
b1=card(im,g1,300,720,470,-2)
b2=card(im,g2,790,880,430,2)
arrow(im,550,1080,610,1080)
d=ImageDraw.Draw(im); f=ImageFont.truetype(MK,42)
for t,cx in (('① 點「暗號」',300),('② 輸入 → 兌換',790)):
    d.text((cx-d.textlength(t,font=f)/2,b1+36),t,font=f,fill=CH)
im.convert('RGB').save('out/hl_code2_3.png')

# P4 where things go
im=base(54)
title(im,['③ 換到的東西去哪找'],330,84)
text(im,['都在「書房」'],490,48,70)
g3=shot('g3',(0,150,1080,1250),[(345,568,125,52),(473,1150,175,72)])
b=card(im,g3,W/2,600,640,0)
d=ImageDraw.Draw(im); f=ImageFont.truetype(MK,44)
text(im,['門票 → 點窗邊的「出門玩」去看','票根、照片、貼紙 → 點書桌打開手帳'],b+50,44,72)
line_emoji(im,'貼好的手帳頁可以存到手機','📱',b+220,40,BLUED)
im.convert('RGB').save('out/hl_code2_4.png')

S=Image.new('RGB',(4*360,640))
for i in range(4): S.paste(Image.open(f'out/hl_code2_{i+1}.png').resize((360,640)),(360*i,0))
S.save('out/hl_code2_sheet.png')
