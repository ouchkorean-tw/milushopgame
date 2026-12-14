from PIL import Image, ImageDraw, ImageFont
SS=3; S=1080*SS
CH=(52,52,52)
def glyph_shop(d,cx,cy,w):
    h=w*0.86; x0=cx-w/2; y0=cy-h/2
    # sign board
    d.rounded_rectangle((cx-w*0.30,y0,cx+w*0.30,y0+h*0.16),radius=w*0.03,fill=CH)
    # awning
    ay=y0+h*0.22; ah=h*0.2
    d.polygon([(x0+w*0.06,ay),(x0+w*0.94,ay),(x0+w,ay+ah),(x0,ay+ah)],fill=CH)
    n=5; sw=w/n
    for i in range(n): d.pieslice((x0+i*sw,ay+ah-sw*0.5,x0+(i+1)*sw,ay+ah+sw*0.5),0,180,fill=CH)
    # body
    by=ay+ah+sw*0.5+w*0.03
    d.rectangle((x0+w*0.07,by,x0+w*0.93,y0+h),fill=CH)
    W_=(255,255,255)
    d.rounded_rectangle((x0+w*0.17,by+w*0.10,x0+w*0.44,y0+h),radius=w*0.02,fill=BG)   # door
    d.rounded_rectangle((x0+w*0.54,by+w*0.10,x0+w*0.84,by+w*0.33),radius=w*0.02,fill=BG) # window
def make(bg,icon,name):
    global BG; BG=bg
    im=Image.new('RGB',(S,S),(255,255,255)); d=ImageDraw.Draw(im)
    d.ellipse((0,0,S,S),fill=bg)
    r=S*0.41; c=S/2; d.ellipse((c-r,c-r,c+r,c+r),outline=CH,width=4*SS)
    icon(im,d,c)
    sq=im.resize((1080,1080),Image.LANCZOS)
    # circle-masked preview
    m=Image.new('L',(1080,1080),0); ImageDraw.Draw(m).ellipse((0,0,1080,1080),fill=255)
    pv=Image.new('RGBA',(1080,1080),(0,0,0,0)); pv.paste(sq,(0,0),m); pv.save(f'{name}_circle.png')
    # story-size upload: fill story bg with same color, circle area centered
    st=Image.new('RGB',(1080,1920),bg); st.paste(sq,(0,420),m); st.save(f'../out/hl_cover_{name}.png')
make((197,219,240),lambda im,d,c: glyph_shop(d,c,c+6*SS,450*SS),'game')
art=Image.open('../rec/oC/h2.png').convert('RGBA').crop((330,320,770,600))
def code_icon(im,d,c):
    a=art.resize((620*SS,round(art.height*620*SS/art.width)),Image.LANCZOS)
    im.paste(a,(int(c-a.width/2),int(c-a.height/2)),a)
make((255,255,255),code_icon,'code')
