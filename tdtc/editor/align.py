#!/usr/bin/env python3
"""Căn mốc thời gian TỪNG TỪ của giọng đọc (29/12/2026 – chủ: "phần tiếng với chữ chỉnh cho khớp nhau").

Nhận diện giọng bằng faster-whisper (small, CPU) trên từng cụm giọng W87, rồi gióng lại với chữ thật của kịch bản
(difflib) để mỗi từ trong kịch bản có thời điểm được đọc. Ghi vào spec khoá 'wt':
  wt = [[[từ, giây_tuyệt_đối], ...] cho câu 0, [...] câu 1, ...]
collage.py dùng 'wt' để: chữ trên màn hiện đúng lúc từ đó được đọc; phần tử/cảnh có 'kw' xuất hiện đúng lúc đọc từ khoá.

  pip install faster-whisper
  SPEC_JSON=tdtc/spec/<job>.json python3 tdtc/editor/align.py   → ghi đè spec có thêm 'wt'
"""
import json, os, sys, re, difflib
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import motion2 as m2


def norm(w):
    return re.sub(r'[^\w]', '', w.lower())


def main():
    path = os.environ['SPEC_JSON']
    spec = json.load(open(path, encoding='utf-8'))
    from faster_whisper import WhisperModel
    model = WhisperModel(os.environ.get('WHISPER', 'small'), device='cpu', compute_type='int8')
    sr = 48000
    stext, chunks = m2.sentences(spec)
    lead = float(spec.get('lead', 0.35))
    t = lead
    os.makedirs(m2.WORK, exist_ok=True)
    wt = [[] for _ in stext]
    for i, (si, url, text, pause) in enumerate(chunks):
        import hashlib
        p = os.path.join(m2.WORK, 'al_' + hashlib.md5(str(url).encode()).hexdigest()[:16] + '.mp3')  # theo link, tránh dùng nhầm giọng bài khác
        if not (os.path.exists(p) and os.path.getsize(p) > 200):
            if not m2.fetch(url, p):
                sys.exit(f'khong tai duoc giong {i}')
        a = m2.trim(m2.decode(p, sr), sr)
        d = len(a) / sr
        a16 = a[::3].astype(np.float32)
        true = text.split()
        tn = [norm(x) for x in true]
        best = None
        # 30/12: whisper đôi khi chỉ khớp 1/N từ (beam 1 + initial_prompt) → thử lại kiểu khác, lấy lần khớp nhiều nhất
        for kw in (dict(initial_prompt=text, beam_size=1), dict(beam_size=5), dict(initial_prompt=text, beam_size=5, temperature=0.2)):
            segs, _ = model.transcribe(a16, language='vi', word_timestamps=True, vad_filter=False, **kw)
            rec = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words if w.word.strip()]
            rn = [norm(x[0]) for x in rec]
            tms = [None] * len(true)
            sm = difflib.SequenceMatcher(None, tn, rn, autojunk=False)
            for blk in sm.get_matching_blocks():
                for k in range(blk.size):
                    tms[blk.a + k] = rec[blk.b + k][1]
            n = sum(x is not None for x in tms)
            if best is None or n > best[0]:
                best = (n, tms)
            if n >= 0.6 * len(true):
                break
        times = best[1]
        # nội suy từ chưa khớp theo số ký tự
        known = [(j, x) for j, x in enumerate(times) if x is not None]
        if not known:
            known = [(0, 0.0)]
        cum = np.cumsum([0] + [len(x) + 1 for x in true])
        tot_c = cum[-1] or 1
        anchors = [(-1, 0.0)] + known + [(len(true), d)]
        for j in range(len(true)):
            if times[j] is not None:
                continue
            lo = max((k for k in anchors if k[0] < j), key=lambda k: k[0])
            hi = min((k for k in anchors if k[0] > j), key=lambda k: k[0])
            cl = cum[lo[0]] if lo[0] >= 0 else 0
            ch = cum[hi[0]] if hi[0] < len(true) else tot_c
            f = (cum[j] - cl) / max(1, ch - cl)
            times[j] = lo[1] + (hi[1] - lo[1]) * f
        for w, x in zip(true, times):
            wt[si].append([w, round(t + min(max(0.0, x), d), 3)])
        print(f'cum {i}: khop {len(known)}/{len(true)} tu', flush=True)
        t += d
        t += max(0.12, pause)
    spec['wt'] = wt
    json.dump(spec, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
    print('ok wt', sum(len(x) for x in wt), 'tu')


if __name__ == '__main__':
    main()
