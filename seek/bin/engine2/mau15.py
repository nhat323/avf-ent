# Mẫu 15 giây: dựng lại đoạn mở tập 2 bằng máy v2. python3 mau15.py timeline.json spec.json
import json, sys, math
tl = json.load(open(sys.argv[1]))
CAST = {'man1': {'m': 'b', 'hair': 'spiky', 'hc': '#3a2416'}, 'c': {'m': 'p', 'off': .3, 'hair': 'short', 'acc': ['cap']}, 'f': {'m': 'f', 'off': .7, 'hair': 'bun', 'hc': '#1b1410'}, 'j': {'m': 'j', 'off': 1.1, 'hair': 'short'}, 'm': {'m': 'm', 'off': .2, 'hair': 'curly', 'hc': '#2a1a10'}, 'r': {'m': 'c', 'off': .9, 'hair': 'gray', 'acc': ['glasses']},
        'tu': {'m': 'i', 'hair': 'gray', 'acc': ['non']}, 'buy1': {'m': 'a', 'hair': 'side', 'hc': '#2b1d14'}, 'huong': {'m': 'n', 's': .6, 'hair': 'long', 'hc': '#1e1512'}, 'bay': {'m': 'k', 'hair': 'spiky', 'hc': '#7a3a16'}}
S = []
def shot(t0, t1, st, cam, ch, **kw):
    if len(cam) == 5: kw['fov'] = cam.pop()
    S.append(dict(t0=t0, t1=t1, set=st, cam=cam, ch=ch, **kw))
# 0 phố: toàn cảnh, người qua lại, ông khách hắt hơi
shot(0, 3.2, 'pho', [[1.2, 6.5, 7], [5.2, 1.0, -13], [2.2, 2.6, 0.5], [4.8, 1.3, -11.5]], {
  'man1': {'p': [[0, 4.4, -13.5], [2.3, 4.4, -10.4], [3.3, 4.4, -10.4]], 'face': 'cam', 'acts': [[2.35, 3.3, 'sneeze', 1, 1.1]]},
  'c': {'p': [[0, 5.3, -22], [3.2, 5.3, -18]]},
  'f': {'p': [[0, -4.6, 3], [3.2, -4.6, -1.2]]},
  'j': {'p': [[0, -5.4, -12], [3.2, -5.4, -16.2]]},
  'm': {'p': [[0, 5.8, -16]], 'face': 'r', 'acts': [[0, 3.3, 'talk']]},
  'r': {'p': [[0, 5.8, -14.6]], 'face': 'm', 'acts': [[0, 3.3, 'emote-yes']]}})
# 1 cận ông khách: hắt hơi to dần, hàng xóm quay đầu nhìn
shot(3.2, 5.55, 'pho', [[2.5, 1.85, -6.9], [4.4, 1.3, -10.4], [3.0, 1.75, -7.8], [4.4, 1.3, -10.4]], {
  'man1': {'p': [[3.2, 4.4, -10.4]], 'face': 'cam', 'acts': [[3.25, 4.35, 'sneeze', 1, 1.1], [4.4, 5.6, 'sneeze', 1, 1.15]]},
  'm': {'p': [[3.2, 5.8, -16]], 'face': 'r', 'looks': [[3.2, 'r'], [4.0, 'man1']], 'acts': [[3.2, 4.0, 'talk'], [4.9, 5.6, 'laugh']]},
  'r': {'p': [[3.2, 5.8, -14.6]], 'face': 'm', 'looks': [[3.2, None], [3.9, 'man1']]},
  'c': {'p': [[3.2, 4.2, -19], [5.55, 4.2, -16.4]]}},
  sign={'t': 'NHỚ NHIỀU = HẮT TO', 'at': 3.55})
# 2 chợ: bà Tư vẫy, khách đi ngang hắt hơi rồi rẽ vào sạp
shot(5.55, 9.45, 'cho', [[-0.8, 2.1, 9.8], [-0.8, 1.15, 1.5], [-0.7, 1.8, 8.6], [-0.7, 1.05, 1.8], 55], {
  'tu': {'p': [[5.55, 1.0, 2.0]], 'face': 'cam', 'looks': [[5.55, 'cam'], [7.0, 'buy1']], 'acts': [[5.6, 7.0, 'wave'], [8.3, 9.5, 'talk']]},
  'buy1': {'p': [[5.55, -2.7, -3.5], [7.1, -2.7, 1.4], [8.15, -2.7, 1.4], [9.4, -.4, 2.8]], 'faces': [[7.9, 'tu']], 'acts': [[7.15, 8.2, 'sneeze', 1, 1.05]]},
  'f': {'p': [[5.55, -8, .9]], 'face': 0, 'acts': [[5.55, 9.5, 'talk']], 'look': 'buy1'},
  'j': {'p': [[5.55, 8, .9]], 'face': 0, 'look': 'buy1'},
  'm': {'p': [[5.55, 11, 7.5], [9.45, 5.5, 7.6]]},
  'r': {'p': [[5.55, 12, 6.8], [9.45, 6.6, 6.9]]}})
# 3 con vịt chạy ra đón khách
shot(9.45, 11.95, 'cho', [[1.2, 1.55, 7.0], [-.4, .95, 2.4], [1.0, 1.45, 6.3], [-.45, .9, 2.4], 58], {
  'tu': {'p': [[9.45, 1.0, 2.0]], 'face': 'buy1', 'look': 'buy1', 'acts': [[10.5, 12, 'laugh']]},
  'buy1': {'p': [[9.45, -.4, 2.8]], 'face': 'tu', 'faces': [[10.0, 'cam']], 'looks': [[9.45, 'tu'], [10.2, [-1.4, 2.15]]], 'acts': [[10.2, 10.9, 'shock'], [11.0, 12, 'emote-yes']]},
  'f': {'p': [[9.45, -8, .9]], 'face': 0}},
  duck={'p': [[9.45, -2.6, .6], [10.6, -1.4, 2.15], [12, -1.4, 2.15]], 'face': 120, 'bow': 10.9})
# 4 chị Hường giận anh Bảy: khoanh tay, quay đi
shot(11.95, 14.35, 'pho', [[1.5, 1.75, 2.6], [4.8, 1.15, -2.8], [2.1, 1.7, 1.4], [4.8, 1.15, -2.8]], {
  'huong': {'p': [[11.95, 5.0, -1.8]], 'face': -39, 'looks': [[11.95, 'bay'], [12.5, None]], 'acts': [[11.95, 12.75, 'emote-no'], [12.75, 14.4, 'crossarms']]},
  'bay': {'p': [[11.95, 4.3, -4.6], [12.9, 4.5, -4.0]], 'face': 'huong', 'acts': [[12.2, 13.2, 'shy'], [13.2, 14.4, 'talk']]}})
# 5 anh Bảy hắt hơi liên tục, cả phố quay ra nhìn
shot(14.35, 17.5, 'pho', [[1.0, 2.4, 3.6], [4.6, 1.2, -3.6], [0.2, 3.3, 6.8], [4.4, 1.3, -5]], {
  'huong': {'p': [[14.35, 5.0, -1.8]], 'face': -39, 'looks': [[14.35, None], [15.7, 'bay'], [16.8, None]], 'acts': [[14.35, 17.5, 'crossarms']]},
  'bay': {'p': [[14.35, 4.5, -4.0]], 'face': 'huong', 'acts': [[14.5, 15.5, 'sneeze', 1, 1.0], [15.6, 16.6, 'sneeze', 1, 1.0], [16.7, 17.6, 'sneeze', 1, 1.0]]},
  'm': {'p': [[14.35, 6.0, -9.5]], 'face': 'r', 'looks': [[14.35, 'r'], [15.1, 'bay']], 'acts': [[16.0, 17.5, 'laugh']]},
  'r': {'p': [[14.35, 4.7, -10.2]], 'face': 'm', 'looks': [[15.3, 'bay']], 'acts': [[16.2, 17.5, 'point']]},
  'c': {'p': [[14.35, 5.6, -17], [15.9, 5.6, -13.2], [17.5, 5.6, -13.2]], 'faces': [[15.9, 'bay']]}})
FX = [{'t': 2.82, 'who': 'man1', 'txt': 'HẮT XÌ!'}, {'t': 3.8, 'who': 'man1', 'txt': 'HẮT XÌ!!', 'big': 1.15}, {'t': 4.97, 'who': 'man1', 'txt': 'HẮT XÌÌ!!!', 'big': 1.35},
      {'t': 7.65, 'who': 'buy1', 'txt': 'HẮT XÌ!', 'big': .9}, {'t': 14.98, 'who': 'bay', 'txt': 'HẮT XÌ!'}, {'t': 16.08, 'who': 'bay', 'txt': 'HẮT XÌ!!', 'big': 1.1}, {'t': 17.18, 'who': 'bay', 'txt': 'XÌ!!!', 'big': 1.25}]
# kiểm tra khoảng cách giữa các nhân vật (tránh dính nhau)
def lin(p, t):
    if t <= p[0][0]: return p[0][1:]
    for a, b in zip(p, p[1:]):
        if t < b[0]: k = (t - a[0]) / (b[0] - a[0]); return [a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k]
    return p[-1][1:]
bad = 0
for i, s in enumerate(S):
    ids = list(s['ch']); t = s['t0']
    while t < s['t1']:
        for x in range(len(ids)):
            for y in range(x + 1, len(ids)):
                a, b = lin(s['ch'][ids[x]]['p'], t), lin(s['ch'][ids[y]]['p'], t)
                if math.dist(a, b) < 1.0: bad += 1; print('GẦN', i, ids[x], ids[y], round(t, 2), round(math.dist(a, b), 2))
        t += .25
spec = {'timeline': tl, 'end': 17.5, 'keyw': 'hắt|hơi', 'cast': CAST, 'shots': S, 'fx': FX}
json.dump(spec, open(sys.argv[2], 'w'), ensure_ascii=False); print('ok', len(S), 'cảnh, gần:', bad)
