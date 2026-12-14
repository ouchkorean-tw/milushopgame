#!/usr/bin/env python3
"""Synthesize SFX (game sounds re-created from the game's WebAudio params) and lay them on the 23s timeline.
usage: sfx.py OUT.wav"""
import sys, wave
import numpy as np

SR = 48000
DUR = 23.0
FPS = 30
mix = np.zeros(int(SR * (DUR + 1)))
rng = np.random.default_rng(3)

def env_exp(n, peak_t, end_t, peak=1.0):
    t = np.arange(n) / SR
    e = np.where(t < peak_t, 0.0001 * (peak / 0.0001) ** (t / max(peak_t, 1e-4)), peak * (0.0001 / peak) ** ((t - peak_t) / max(end_t - peak_t, 1e-4)))
    e[t > end_t] = 0
    return e

def osc(f, n, kind='sine'):
    t = np.arange(n) / SR
    if kind == 'triangle':
        return 2 / np.pi * np.arcsin(np.sin(2 * np.pi * f * t))
    return np.sin(2 * np.pi * f * t)

def add(sig, at, gain=1.0):
    i = int(at * SR)
    mix[i:i + len(sig)] += sig[:len(mix) - i] * gain

def tone_seq(q, gain=.12):  # game: snd(ok/no/coin/lv/perf) -> sine notes, peak .12 @10ms, decay to .2s
    out = np.zeros(int(SR * 0.8))
    for f, d in q:
        n = int(SR * .22); s = osc(f, n) * env_exp(n, .01, .2, gain)
        i = int(d * SR); out[i:i + n] += s
    return out

def cash():  # game's "cash" bell
    out = np.zeros(int(SR * 0.9))
    for nidx, (d, f) in enumerate([(0, 2093), (.07, 2637), (.15, 3136), (.26, 4186)]):
        for j, m in enumerate([1, 2.76, 5.4]):
            v = (0.1 if nidx == 3 else .07) / (j + 1); L = .5 if nidx == 3 else .18
            n = int(SR * .55); s = osc(f * m, n, 'sine' if j else 'triangle') * env_exp(n, .004, L, v)
            i = int(d * SR); out[i:i + n] += s
    return out

def tap():
    n = int(SR * .05); t = np.arange(n) / SR
    noise = rng.standard_normal(n) * np.exp(-t * 300) * .05
    ping = np.sin(2 * np.pi * 1700 * t) * np.exp(-t * 120) * .07
    return noise + ping

def pop():
    n = int(SR * .12); t = np.arange(n) / SR
    f = 520 + 900 * (t / t[-1]); ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-t * 28) * .10

def thud():
    n = int(SR * .25); t = np.arange(n) / SR
    body = np.sin(2 * np.pi * (140 * np.exp(-t * 6)) * t) * np.exp(-t * 18) * .28
    noise = rng.standard_normal(n) * np.exp(-t * 70) * .06
    return body + noise

def whoosh(L=.32):
    n = int(SR * L); t = np.arange(n) / SR
    w = rng.standard_normal(n)
    # crude band sweep: moving-average lowpass with changing width
    out = np.zeros(n); acc = 0.0; a = 0.0
    for i in range(n):
        k = 0.02 + 0.25 * (i / n)
        acc += k * (w[i] - acc); out[i] = acc
    e = np.sin(np.pi * t / L) ** 2
    return out * e * .22

def sparkle():
    out = np.zeros(int(SR * .6))
    for i, f in enumerate([2349, 2794, 3520, 4186]):
        n = int(SR * .3); t = np.arange(n) / SR
        s = np.sin(2 * np.pi * f * t) * np.exp(-t * 14) * .035
        j = int(i * .06 * SR); out[j:j + n] += s
    return out

OK = [[660, 0], [880, .09]]; COIN = [[988, 0], [1319, .08]]; LV = [[523, 0], [659, .1], [784, .2], [1047, .3]]; PERF = [[784, 0], [988, .08], [1319, .16]]
F = lambda f: f / FPS
EV = [
    (F(126), pop(), 1.0),                 # badge 免費・手機直接玩
    (F(92), tap(), 1.0),                  # tap 開始遊戲
    (F(154), tap(), 1.0),                 # tap 櫃台
    (F(158), whoosh(.4), .6),             # game's white transition
    (F(245), tap(), 1.0),                 # tap 준호
    (F(294), tap(), 1.0),                 # tap 예요
    (F(295), tone_seq(OK), 1.0),          # correct
    (F(301), tone_seq(COIN, .08), 1.0),   # +10 人氣 / 連擊
    (F(341), thud(), 1.0),                # 滿分印章
    (F(341), tone_seq(PERF), 1.0),
    (F(369), tap(), 1.0),                 # tap ＋ on shelf
    (F(393), tap(), 1.0),                 # pick item
    (F(394), pop(), .8),                  # placed on shelf
    (F(426), tap(), 1.0),                 # collect coins
    (F(427), cash(), 1.0),
    (F(453), whoosh(.3), 1.0),            # push into concert
    (F(468), tone_seq(LV, .07), 1.0),     # stage lights
    (F(516), tap(), 1.0),                 # tap ticket stub
    (F(518), pop(), .8),                  # stub on journal
    (F(538), sparkle(), 1.0),             # 🎄
    (F(585), thud(), .9),                 # CTA card stamped
    (F(586), tone_seq(PERF, .1), 1.0),
    (F(597), sparkle(), .8),
]
for at, sig, g in EV:
    add(sig, at, g)
mix = mix[:int(SR * DUR)]
mix = mix / max(1e-6, np.abs(mix).max()) * 0.5      # peak about -6 dBFS, leaves room for IG music
pcm = (mix * 32767).astype(np.int16)
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print('wrote', sys.argv[1], len(pcm) / SR)
