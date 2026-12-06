"""Thư viện dựng spec motion2 cho kênh TikTok vàng (vtc). Dùng thời điểm tuyệt đối theo từng cụm giọng.
T(s, k=0, d=0.0) = giây bắt đầu cụm k của câu s (+d), tính như motion2.timeline (lead 0.35, cắt lặng, pause ≥ 0.12).
Cần tts.json (kết quả W87) và thư mục mp3 cụm đã tải (a/v000.mp3 …) để đo độ dài thật."""
import json, os, subprocess
import numpy as np


def _dur(p, sr=48000):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'f32le', '-ac', '1', '-ar', str(sr), '-'], capture_output=True).stdout
    a = np.frombuffer(raw, np.float32)
    idx = np.where(np.abs(a) > 0.008)[0]
    if len(idx) == 0:
        return len(a) / sr
    s = max(0, idx[0] - int(0.02 * sr)); e = min(len(a), idx[-1] + int(0.06 * sr))
    return (e - s) / sr


class Tl:
    def __init__(self, tts_path, adir):
        self.tts = json.load(open(tts_path, encoding='utf-8'))
        t = 0.35
        self.cs = {}  # (s, k) -> start
        kk = {}
        for i, (s, p) in enumerate(zip(self.tts['sents'], self.tts['pauses'])):
            k = kk.get(s, 0); kk[s] = k + 1
            self.cs[(s, k)] = t
            t += _dur(os.path.join(adir, f'v{i:03d}.mp3'))
            self.end = t
            t += max(0.12, float(p))
        self.total = t + 1.6

    def T(self, s, k=0, d=0.0):
        v = self.cs[(s, k)] + d
        return round(v, 2) + (0.003 if abs(v - round(v)) < 0.01 else 0)  # luôn là số lẻ -> motion2 hiểu là giây tuyệt đối


def tx(t, at, x=0.5, y=0.5, c='white', size=None, **k):
    d = dict(type='text', t=t, at=at, x=x, y=y, c=c); d.update({'size': size} if size else {}); d.update(k); return d


def chip(t, at, x=0.5, y=0.5, c='red', **k):
    d = dict(type='chip', t=t, at=at, x=x, y=y, c=c); d.update(k); return d


def box(t, at, x=0.5, y=0.5, c='lime', **k):
    d = dict(type='box', t=t, at=at, x=x, y=y, c=c); d.update(k); return d


def ic(name, at, x=0.5, y=0.5, c='white', label=None, size=None, **k):
    d = dict(type='icon', name=name, at=at, x=x, y=y, c=c)
    if label: d['label'] = label
    if size: d['size'] = size
    d.update(k); return d


def ph(src, at, cap=None, x=0.5, y=0.35, capc='lime', w=0.55, **k):
    d = dict(type='photo', src=src, at=at, x=x, y=y, w=w, capc=capc)
    if cap: d['cap'] = cap
    d.update(k); return d


def cut(src, at, x=0.5, y=0.5, w=0.4, **k):
    d = dict(type='cut', src=src, at=at, x=x, y=y, w=w); d.update(k); return d


def spec(tl, boards, **extra):
    t = tl.tts
    s = dict(texts=t['texts'], sents=t['sents'], voice_urls=t['voice_urls'], pauses=t['pauses'], music_db=-34, boards=boards)
    s.update(extra)
    return s
