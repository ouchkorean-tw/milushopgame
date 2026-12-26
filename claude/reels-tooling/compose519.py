#!/usr/bin/env python3
"""v4: 23s cut, bigger framed game, Christmas decorations + falling snow, animated captions.
usage: compose3.py REC CARDS DECO OUT.mp4 [--check DIR f1,f2,...]"""
import subprocess, sys, os, math, random
from PIL import Image, ImageDraw, ImageFilter

REC, CARDS, DECO, OUT = sys.argv[1:5]
W, H, FPS = 1080, 1920, 30
BG = (220, 230, 248)
CHAR = (84, 84, 84)
CROP_H = 1662
GY, GH = 350, 1030
GW = round(1080 * GH / CROP_H)
GX = (W - GW) // 2
BORDER, R_OUT = 14, 48
CAP_CY, CAP7_CY = 1505, 1060

def deco(name, h):
    im = Image.open(f'{DECO}/{name}.png').convert('RGBA')
    return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)

# ---------- static background layer ----------
base = Image.new('RGB', (W, H), BG)
d = ImageDraw.Draw(base)
# soft polka dots
for y in range(0, H, 54):
    for x in range((y // 54) % 2 * 27, W, 54):
        d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(207, 220, 243))
# snowy ground at the bottom (IG UI covers it; keeps it from looking empty)
d.ellipse((-200, 1690, 700, 2200), fill=(250, 252, 255)); d.ellipse((380, 1720, 1300, 2250), fill=(244, 248, 255))
rgba = base.convert('RGBA')
# garland across the top, behind the frame
lights = deco('xLights', 70)
for x in range(-20, W, lights.width - 4):
    rgba.alpha_composite(lights, (x, 250))
# sign
sign = Image.open(f'{CARDS}/sign.png').convert('RGBA'); sign = sign.resize((round(sign.width * .9), round(sign.height * .9)), Image.LANCZOS)
rgba.alpha_composite(sign, ((W - sign.width) // 2, 136))
# small trees on the snow
for (x, y, h) in [(40, 1640, 190), (230, 1720, 130), (820, 1700, 150), (930, 1620, 200)]:
    t = deco('xTree', h); rgba.alpha_composite(t, (x, y))
base = rgba.convert('RGB')
# frame + shadow
sh = Image.new('L', (W, H), 0)
ImageDraw.Draw(sh).rounded_rectangle((GX - BORDER + 6, GY - BORDER + 14, GX + GW + BORDER + 6, GY + GH + BORDER + 14), R_OUT, fill=80)
base.paste((160, 175, 205), (0, 0), sh.filter(ImageFilter.GaussianBlur(16)))
ImageDraw.Draw(base).rounded_rectangle((GX - BORDER, GY - BORDER, GX + GW + BORDER, GY + GH + BORDER), R_OUT, fill=CHAR)
MASK = Image.new('L', (GW, GH), 0)
ImageDraw.Draw(MASK).rounded_rectangle((0, 0, GW - 1, GH - 1), R_OUT - BORDER, fill=255)

# foreground decorations (drawn over frame edge, gently swaying)
washi = deco('xWashi', 46)
WASHI = [(washi.rotate(38, expand=True, resample=Image.BICUBIC), (GX - 70, GY - 46)),
         (washi.rotate(-38, expand=True, resample=Image.BICUBIC), (GX + GW - 60, GY - 46))]
TREE = deco('xTree', 200); SANTA = deco('xSanta', 150)
SWAY = [(TREE, (8, 1140), 0.0), (SANTA, (918, 1160), 1.3)]

random.seed(7)
FLAKES = [dict(x=random.uniform(0, W), y=random.uniform(-H, H), r=random.uniform(4, 10), v=random.uniform(40, 95),
               a=random.uniform(10, 26), ph=random.uniform(0, 6.28)) for _ in range(70)]
flake_cache = {}
def flake(r):
    r = int(round(r))
    if r not in flake_cache:
        s = r * 4 + 6; im = Image.new('RGBA', (s, s), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
        c = s // 2; dd.ellipse((c - r - 1, c - r - 1, c + r + 1, c + r + 1), fill=(170, 195, 235, 150)); dd.ellipse((c - r, c - r, c + r, c + r), fill=(255, 255, 255, 235))
        flake_cache[r] = im
    return flake_cache[r]

def decorate(im, f):
    t = f / FPS
    rg = im.convert('RGBA')
    for fl in FLAKES:
        y = (fl['y'] + fl['v'] * t) % (H + 40) - 20
        x = fl['x'] + fl['a'] * math.sin(t * 1.3 + fl['ph'])
        # keep snow off the game screen and caption box
        if GX - BORDER < x < GX + GW + BORDER and GY - BORDER < y < GY + GH + BORDER: continue
        if 140 < x < 940 and 1250 < y < 1500: continue
        fi = flake(fl['r']); rg.alpha_composite(fi, (int(x) - fi.width // 2, int(y) - fi.height // 2))
    for w, pos in WASHI: rg.alpha_composite(w, pos)
    for img, (x, y), ph in SWAY:
        a = 3.5 * math.sin(t * 2 * math.pi / 2.4 + ph)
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
OCC = [(880, 866, 1002, 946)]

def s1(k): return game('R1', 20 + k)
def s2(k):
    if k < 18:
        if k < 12: return game('R1', 108 + k)
        im = raw('R1', 119).copy().convert('RGBA'); t = (k - 12 + 1) / 13
        sc = .8 + .2 * min(1, t / .3) if t < .3 else 1 + .15 * (t - .3) / .7
        a = 1 if t < .3 else max(0, 1 - (t - .3) / .7)
        r = 66 * sc; ov = Image.new('RGBA', im.size, (0, 0, 0, 0)); dd = ImageDraw.Draw(ov)
        dd.ellipse((540 - r, 1593 - r, 540 + r, 1593 + r), fill=(150, 190, 235, int(115 * a)), outline=(120, 170, 225, int(190 * a)), width=6)
        im.alpha_composite(ov); return im.convert('RGB').crop((0, 0, 1080, CROP_H)).resize((GW, GH), Image.LANCZOS)
    j = k - 18                      # 72 frames: hold hub, tap counter at R2 27, end on the white transition (R2 44)
    return game('R2', max(0, j - 28))
def s3(k): return game('R2', 76 + k)            # walk-in, ends on tapping 준호 (R2 150)
def s4(k):
    if k < 30: return game('R2', 151 + k)        # 준호 starts talking
    k -= 30
    A0, AL, B0, X = 21, 57, 150, 6
    if k < AL - X: return game('R3a', A0 + k, OCC)
    jb = k - (AL - X); b = game('R3b', min(B0 + jb, 205))
    if k < AL: return Image.blend(game('R3a', A0 + k, OCC), b, (jb + 1) / (X + 1))
    return b
def s5(k): return game('R6', 8 + k) if k < 50 else game('R7', min(5 + k - 50, 68))
def s6a(k): return game('R4a', 16 + min(k, 61))
def s6b(k): return game('R4b', 9 + min(k, 74))
def s7(k): return game('R5', 83 + min(k, 87))

SEGS = [('s1', 0, 81, s1), ('s2', 81, 90, s2), ('s3', 171, 75, s3), ('s4', 246, 120, s4),
        ('s5', 366, 90, s5), ('s6a', 456, 54, s6a), ('s6b', 510, 66, s6b), ('s7', 576, 114, s7)]
TOTAL = 690
TRANS = {'s6a': ('push', 6), 's6b': ('fade', 8), 's7': ('fade', 8)}

def cap(name, k):
    dr = f'{CARDS}/cap_{name}'; p = f'{dr}/f{k:04d}.png'
    if not os.path.exists(p): p = f'{dr}/f{len(os.listdir(dr)) - 1:04d}.png'
    return Image.open(p).convert('RGBA')

def composite(si, k, f):
    name, st, ln, fn = SEGS[si]
    im = base.copy(); im.paste(fn(k), (GX, GY), MASK)
    rg = decorate(im, f)
    cy = CAP_CY
    if name == 's7':
        rg = Image.blend(rg.convert('RGB'), Image.new('RGB', (W, H), CHAR), 0.4).convert('RGBA'); cy = CAP7_CY
    c = cap(name, k); rg.alpha_composite(c, (0, cy - c.height // 2))
    return rg.convert('RGB')

def frame(f):
    for si, (name, st, ln, fn) in enumerate(SEGS):
        if st <= f < st + ln: break
    k = f - st
    cur = composite(si, k, f)
    tr = TRANS.get(name)
    if tr and k < tr[1]:
        prev = composite(si - 1, SEGS[si - 1][2] + k, f)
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
    if f % 90 == 0: print('frame', f, flush=True)
ff.stdin.close(); ff.wait(); print('done', OUT)
