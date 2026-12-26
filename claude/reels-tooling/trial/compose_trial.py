#!/usr/bin/env python3
"""Trial Reels (15s, silent, non-seasonal). Same framed layout as the launch Reels v4,
with stationery stickers, bunting and drifting hangul letters instead of Christmas decor.
usage: compose_trial.py REC CARDS DECO OUT.mp4 [--alt] [--check DIR f1,f2,...]"""
import subprocess, sys, os, math, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

REC, CARDS, DECO, OUT = sys.argv[1:5]
ALT = '--alt' in sys.argv
W, H, FPS = 1080, 1920, 30
BG = (220, 230, 248)
CHAR = (84, 84, 84)
PINK, BLUE, PURP, YEL = (222, 181, 194), (158, 188, 236), (207, 205, 229), (242, 200, 121)
CROP_H = 1662
GY, GH = 350, 1030
GW = round(1080 * GH / CROP_H)
GX = (W - GW) // 2
BORDER, R_OUT = 14, 48
CAP_CY = 1505

def deco(name, h):
    im = Image.open(f'{DECO}/{name}.png').convert('RGBA'); im = im.crop(im.getbbox())
    return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)

# ---------- static background ----------
base = Image.new('RGB', (W, H), BG)
d = ImageDraw.Draw(base)
for y in range(0, H, 54):
    for x in range((y // 54) % 2 * 27, W, 54):
        d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(207, 220, 243))
# soft cloud bank at the bottom (under the IG UI)
for (x0, y0, x1, y1, c) in [(-200, 1700, 640, 2200, (250, 252, 255)), (360, 1740, 1300, 2250, (244, 248, 255))]:
    d.ellipse((x0, y0, x1, y1), fill=c)
rgba = base.convert('RGBA')
# bunting across the top, behind the frame
bd = ImageDraw.Draw(rgba)
pts = [(x, 262 + 18 * math.sin(math.pi * x / W)) for x in range(-20, W + 21, 10)]
bd.line(pts, fill=CHAR, width=4)
cols = [PINK, BLUE, YEL, PURP]
for i, x in enumerate(range(10, W, 78)):
    y = 262 + 18 * math.sin(math.pi * x / W)
    tri = [(x - 27, y), (x + 27, y), (x, y + 52)]
    bd.polygon(tri, fill=cols[i % 4], outline=CHAR, width=4)
sign = Image.open(f'{CARDS}/sign.png').convert('RGBA'); sign = sign.resize((round(sign.width * .9), round(sign.height * .9)), Image.LANCZOS)
rgba.alpha_composite(sign, ((W - sign.width) // 2, 136))
for (n, x, y, h) in [('s_cloud', 40, 1700, 120), ('s_cloud', 880, 1740, 100)]:
    rgba.alpha_composite(deco(n, h), (x, y))
base = rgba.convert('RGB')
sh = Image.new('L', (W, H), 0)
ImageDraw.Draw(sh).rounded_rectangle((GX - BORDER + 6, GY - BORDER + 14, GX + GW + BORDER + 6, GY + GH + BORDER + 14), R_OUT, fill=80)
base.paste((160, 175, 205), (0, 0), sh.filter(ImageFilter.GaussianBlur(16)))
ImageDraw.Draw(base).rounded_rectangle((GX - BORDER, GY - BORDER, GX + GW + BORDER, GY + GH + BORDER), R_OUT, fill=CHAR)
MASK = Image.new('L', (GW, GH), 0)
ImageDraw.Draw(MASK).rounded_rectangle((0, 0, GW - 1, GH - 1), R_OUT - BORDER, fill=255)

# ---------- foreground decorations ----------
wp, wb = deco('w_pink', 44), deco('w_blue', 44)
wp = wp.resize((200, 44)); wb = wb.resize((200, 44))
WASHI = [(wp.rotate(36, expand=True, resample=Image.BICUBIC), (GX - 78, GY - 52)),
         (wb.rotate(-36, expand=True, resample=Image.BICUBIC), (GX + GW - 82, GY - 52))]
SWAY = [(deco('s_star', 150), (22, 1150), 0.0), (deco('s_heart', 130), (928, 1170), 1.3),
        (deco('s_note', 120), (40, 560), 0.7), (deco('s_moon', 120), (924, 600), 2.0)]

GJ = ImageFont.truetype(f'{CARDS}/gamja.ttf', 64)
JAMO = 'ㄱㄴㄷㄹㅁㅂㅅㅇㅈㅎㅏㅑㅓㅗㅜㅣ가나한글'
random.seed(11)
LET = []
for _ in range(26):
    ch = random.choice(JAMO); col = random.choice([PINK, BLUE, PURP, YEL])
    sz = random.randint(46, 76); f = ImageFont.truetype(f'{CARDS}/gamja.ttf', sz)
    im = Image.new('RGBA', (sz * 3, sz * 2), (0, 0, 0, 0)); ImageDraw.Draw(im).text((sz // 3, sz // 4), ch, font=f, fill=col + (200,), stroke_width=2, stroke_fill=(255, 255, 255, 200))
    im = im.crop(im.getbbox())
    LET.append(dict(im=im, x=random.choice([random.uniform(10, 170), random.uniform(905, 1060)]), y=random.uniform(0, H),
                    v=random.uniform(30, 60), a=random.uniform(8, 18), ph=random.uniform(0, 6.28), rot=random.uniform(-15, 15)))

def decorate(im, f):
    t = f / FPS
    rg = im.convert('RGBA')
    for L in LET:
        y = (L['y'] - L['v'] * t) % (H + 120) - 60
        x = L['x'] + L['a'] * math.sin(t * 1.1 + L['ph'])
        if y < 330 or y > 1640: continue
        if GX - BORDER - 30 < x < GX + GW + BORDER + 30: continue
        r = L['im'].rotate(L['rot'] + 6 * math.sin(t + L['ph']), expand=True, resample=Image.BICUBIC)
        rg.alpha_composite(r, (int(x) - r.width // 2, int(y) - r.height // 2))
    for w, pos in WASHI: rg.alpha_composite(w, pos)
    for img, (x, y), ph in SWAY:
        a = 4 * math.sin(t * 2 * math.pi / 2.4 + ph)
        r = img.rotate(a, expand=True, resample=Image.BICUBIC)
        rg.alpha_composite(r, (x - (r.width - img.width) // 2, y - (r.height - img.height) // 2))
    return rg

_c = {}
def raw(rec, i):
    k = (rec, i)
    if k not in _c:
        if len(_c) > 30: _c.clear()
        _c[k] = Image.open(f'{REC}/{rec}/f{i:05d}.png').convert('RGB')
    return _c[k]
def game(rec, i, blur=None):
    im = raw(rec, i)
    if blur:
        im = im.copy()
        for b in blur: im.paste(im.crop(b).filter(ImageFilter.GaussianBlur(14)), b)
    return im.crop((0, 0, 1080, CROP_H)).resize((GW, GH), Image.LANCZOS)
OCC = [(872, 864, 1002, 934)]     # 학생 in the job row

JN = [('J1a', 4), ('J1b', 9), ('J2a', 4), ('J2b', 9), ('J3a', 3), ('J3b', 9), ('J4a', 4), ('J4b', 9), ('N1', 28), ('N2', 9)]
JSEQ = [(d, i) for d, n in JN for i in range(n)]          # 88 frames
def c1(k): return game('S1', 6 + k)                          # walk to shelf, sit, letters float
def c2(k): return game('S2', 60 + k)                         # three customers walk in and queue
def c3(k): return game('S3', max(0, k - 6), OCC)             # Q2, tap 예요 (S3 27); Q3 starts at S3 66
def c4(k): return game('S4', 12 + k)                         # BLUE HOUR stage
def c5(k): return game(*JSEQ[k]) if k < len(JSEQ) else game('Z', k - len(JSEQ))
def c6(k): return game('Z', min(11 + k, 92))                 # finished page, hold

SEGS = [('c1', 0, 72, c1), ('c2', 72, 78, c2), ('c3', 150, 72, c3), ('c4', 222, 45, c4), ('c5', 267, 99, c5), ('c6', 366, 84, c6)]
TOTAL = 450
TRANS = {'c4': ('push', 6), 'c5': ('fade', 6)}

def cap(name, k):
    if ALT and name == 'c4': name = 'c4_alt'
    dr = f'{CARDS}/cap_{name}'; p = f'{dr}/f{k:04d}.png'
    if not os.path.exists(p): p = f'{dr}/f{len(os.listdir(dr)) - 1:04d}.png'
    return Image.open(p).convert('RGBA')

def composite(si, k, f):
    name, st, ln, fn = SEGS[si]
    im = base.copy(); im.paste(fn(k), (GX, GY), MASK)
    rg = decorate(im, f)
    c = cap(name, k); rg.alpha_composite(c, (0, CAP_CY - c.height // 2))
    return rg.convert('RGB')

def frame(f):
    for si, (name, st, ln, fn) in enumerate(SEGS):
        if st <= f < st + ln: break
    k = f - st
    cur = composite(si, k, f)
    tr = TRANS.get(name)
    if tr and k < tr[1]:
        prev = composite(si - 1, SEGS[si - 1][2] - 1, f)
        p = (k + 1) / (tr[1] + 1)
        if tr[0] == 'fade': return Image.blend(prev, cur, p)
        dx = int(W * (1 - (1 - p) ** 3)); out = Image.new('RGB', (W, H), BG)
        out.paste(prev, (-dx, 0)); out.paste(cur, (W - dx, 0)); return out
    return cur

if '--check' in sys.argv:
    dd = sys.argv[sys.argv.index('--check') + 1]; fs = [int(x) for x in sys.argv[sys.argv.index('--check') + 2].split(',')]
    os.makedirs(dd, exist_ok=True)
    for f in fs: frame(f).save(f'{dd}/c{f:03d}.png')
    sys.exit(0)

ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                       '-c:v', 'libx264', '-preset', 'slow', '-crf', '17', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
for f in range(TOTAL):
    ff.stdin.write(frame(f).tobytes())
ff.stdin.close(); ff.wait(); print('done', OUT)
