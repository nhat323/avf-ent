"""Nhac nen LICH SU kieu nhac cu dan toc (29/11/2026): tu soan bang numpy, KHONG ban quyen, khong tai tu dau.
Nhac cu mo phong: dan tranh (gay, tat dan), sao truc (rung hoi), dan bau (luot cao do), trong tran (trong cai + trong con), mo go.
Thang ngu cung Re (D F G A C). mood theo canh: mo, lang, cang, tran, buon, thieng, ket. Doi mood thi cross-fade 1,5 s.
Dung: python3 nhac_ls.py out.wav "0:mo,10:lang,30:tran" 120
"""
import math
import sys
import wave

import numpy as np

SR = 44100
D3 = 146.83
PENTA = [0, 3, 5, 7, 10]          # Re - Fa - Sol - La - Do


def note(deg, octv=0):
    o, d = divmod(deg, 5)
    return D3 * 2 ** (octv + o + PENTA[d] / 12)


def _t(n): return np.arange(n) / SR


def tranh(f, dur, vol=1.0, bend=0.0):
    """gay dan tranh: hoa am giam nhanh + luot nhan nhe cuoi not (bend ban cung)."""
    n = int(dur * SR); t = _t(n)
    fq = f * (1 + bend * np.clip((t - .25) / .3, 0, 1))
    ph = 2 * np.pi * np.cumsum(fq) / SR
    y = (np.sin(ph) + .5 * np.sin(2 * ph) * np.exp(-t * 4) + .25 * np.sin(3 * ph) * np.exp(-t * 7)) * np.exp(-t * 2.2)
    y *= np.minimum(1, t / .004)
    return vol * y


def sao(f, dur, vol=1.0):
    """sao truc: hoi tho, rung (vibrato) tang dan, co tieng gio."""
    n = int(dur * SR); t = _t(n)
    vib = 1 + .008 * np.sin(2 * np.pi * 5.2 * t) * np.clip(t / .5, 0, 1)
    ph = 2 * np.pi * np.cumsum(f * vib) / SR
    env = np.minimum(1, t / .08) * np.minimum(1, (dur - t) / .15).clip(0, 1)
    rng = np.random.default_rng(int(f))
    br = np.convolve(rng.standard_normal(n), np.ones(30) / 30, 'same') * .08
    return vol * env * (np.sin(ph) + .18 * np.sin(2 * ph) + br)


def bau(f, dur, vol=1.0):
    """dan bau: 1 day, luot cao do len roi xuong (cung dan), am tron."""
    n = int(dur * SR); t = _t(n)
    bend = 1 + .06 * np.sin(np.pi * np.clip(t / dur, 0, 1)) + .004 * np.sin(2 * np.pi * 4.5 * t)
    ph = 2 * np.pi * np.cumsum(2 * f * bend) / SR   # dan bau choi boi am (harmonic) -> cao 1 quang 8
    env = np.minimum(1, t / .03) * np.exp(-t * .9)
    return vol * env * (np.sin(ph) + .1 * np.sin(2 * ph))


def trong(dur=.6, vol=1.0, f0=110, f1=48):
    """trong cai: cao do tut nhanh + tieng go mat da."""
    n = int(dur * SR); t = _t(n)
    f = f1 + (f0 - f1) * np.exp(-t * 18)
    ph = 2 * np.pi * np.cumsum(f) / SR
    rng = np.random.default_rng(3)
    y = np.sin(ph) * np.exp(-t * 6) + .35 * rng.standard_normal(n) * np.exp(-t * 60)
    return vol * y


def mo_go(vol=1.0):
    n = int(.12 * SR); t = _t(n)
    return vol * (np.sin(2 * np.pi * 820 * t) + .5 * np.sin(2 * np.pi * 1350 * t)) * np.exp(-t * 55)


def drone(dur, f, vol=1.0):
    n = int(dur * SR); t = _t(n)
    return vol * (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 1.5 * t) + .3 * np.sin(2 * np.pi * f * 2 * t)) * (.8 + .2 * np.sin(2 * np.pi * .1 * t))


def add(buf, y, at):
    i = int(at * SR)
    if i >= len(buf): return
    j = min(len(buf), i + len(y)); buf[i:j] += y[:j - i]


MOOD = {   # bpm, drone, kieu
    'mo': 76, 'lang': 84, 'cang': 96, 'tran': 120, 'buon': 66, 'thieng': 60, 'ket': 80,
}


def seg(mood, dur, seed=1):
    bpm = MOOD.get(mood, 80); b = 60 / bpm; n = int(dur * SR); y = np.zeros(n)
    r = np.random.default_rng(seed)
    add(y, drone(dur, D3 / 2, .18 if mood in ('mo', 'cang', 'tran', 'thieng') else .1), 0)
    beats = int(dur / b) + 1
    # giai dieu ngu cung: di bac lien ke, thinh thoang nhay
    deg = 5
    for i in range(beats):
        at = i * b
        if mood == 'tran':
            add(y, trong(.5, .9), at)
            if i % 2: add(y, trong(.3, .5, 180, 90), at + b / 2)
            if i % 4 == 3: add(y, trong(.3, .5, 180, 90), at + b * .75)
            if i % 2 == 0:
                deg = int(np.clip(deg + r.choice([-2, -1, 1, 2]), 2, 12)); add(y, tranh(note(deg), b * 1.6, .5), at)
        elif mood == 'cang':
            if i % 2 == 0: add(y, trong(.6, .75), at)
            if i % 4 == 3: add(y, trong(.4, .45), at + b / 2)
            add(y, mo_go(.25), at + b / 2)
            if i % 4 == 0:   # tremolo dan tranh
                deg = int(np.clip(deg + r.choice([-1, 1]), 3, 9))
                for m in range(6): add(y, tranh(note(deg), .3, .22), at + m * b / 6)
        elif mood == 'lang':
            if i % 2 == 0:
                deg = int(np.clip(deg + r.choice([-2, -1, 1, 2]), 5, 13)); add(y, sao(note(deg), b * 1.9, .35), at)
            add(y, tranh(note(int(np.clip(deg - 5, 0, 9))), b * 1.5, .3), at + b / 2)
            if i % 4 == 0: add(y, mo_go(.18), at)
        elif mood in ('buon', 'thieng'):
            if i % 4 == 0:
                deg = int(np.clip(deg + r.choice([-2, -1, 1]), 3, 10)); add(y, bau(note(deg, -1), b * 3.8, .4), at)
            if i % 2 == 1: add(y, tranh(note(deg + 5), b * 2, .15, bend=.03), at)
            if mood == 'thieng' and i % 8 == 0: add(y, trong(1.2, .4, 70, 40), at)
        else:   # mo, ket
            deg = int(np.clip(deg + r.choice([-2, -1, 1, 2]), 3, 11))
            add(y, tranh(note(deg), b * 1.8, .4, bend=.03 if i % 4 == 3 else 0), at)
            if i % 4 == 0: add(y, trong(.8, .35, 90, 45), at)
            if mood == 'ket' and i % 2 == 0: add(y, sao(note(deg + 5), b * 1.8, .22), at + b / 2)
    return y[:n]


def build(path, marks, D):
    n = int(D * SR); out = np.zeros(n); XF = 1.5
    marks = sorted(marks) or [(0.0, 'mo')]
    for i, (a, m) in enumerate(marks):
        b = marks[i + 1][0] if i + 1 < len(marks) else D
        s0 = max(0.0, a - XF / 2); s1 = min(D, b + XF / 2)
        y = seg(m, s1 - s0, seed=i + 1)
        t = _t(len(y)); env = np.minimum(1, t / XF) * np.minimum(1, (len(y) / SR - t) / XF).clip(0, 1)
        if i == 0: env = np.minimum(1, (len(y) / SR - t) / XF).clip(0, 1)
        add(out, y * env, s0)
    out = np.tanh(out * .9)
    out /= max(1e-6, np.abs(out).max()) / .8
    st = np.stack([out, out], 1)
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype('<i2').tobytes())
    return path


if __name__ == '__main__':
    mk = [(float(a), b) for a, b in (x.split(':') for x in sys.argv[2].split(','))]
    build(sys.argv[1], mk, float(sys.argv[3]))
