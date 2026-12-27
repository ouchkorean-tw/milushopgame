# Trial Reels cover: same white feed style as the launch cover, non-seasonal counter shot
src=open('covfinal.py').read().split('# option 1')[0].replace("rec/oF/R1/f00020.png","r520/oR/S2/f00140.png").replace(".crop((0,0,1080,1680))",".crop((90,615,990,1655))").replace("deco/{n}.png","deco2/{n}.png").replace("deco('xWashi',60)","deco('w_pink',50)")
exec(src)
from PIL import Image
def deco2(n,h):
    im=Image.open(f'deco2/{n}.png').convert('RGBA'); im=im.crop(im.getbbox()); return im.resize((round(im.width*h/im.height),h),Image.LANCZOS)
im=Image.new('RGBA',(W,H),(252,252,254,255)); snow(im,60,(222,230,246))
title(im,['學完 40 音，','然後呢？'],300)
b=card(im,560,w=680)
small(im,'免費韓文遊戲・手機直接玩',b+40)
im.alpha_composite(deco2('s_star',150),(50,b-140)); im.alpha_composite(deco2('s_note',120),(905,600))
im.convert('RGB').save('out/trial/試用Reels封面.png')
g=im.convert('RGB'); S2=Image.new('RGB',(1080*2+40,1920),'white'); S2.paste(g,(0,0)); S2.paste(g.crop((0,240,1080,1680)),(1120,240))
d=ImageDraw.Draw(S2); d.rectangle((0,240,1079,1680),outline=(230,60,60),width=5); S2.resize((1100,960)).save('out/trial/cover_check.png')
