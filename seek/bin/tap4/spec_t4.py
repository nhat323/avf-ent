# Tập 4 «Tên thật». python3 spec_t4.py timeline.json spec.json
import json, sys, math
tl = json.load(open(sys.argv[1])); TOT = tl['total']
SEG = tl['segs']; SP = {}
for g in SEG: SP.setdefault(g['s'], [g['t0'], g['t1']]); SP[g['s']][1] = g['t1']
NS = max(SP) + 1
def B(k):  # mốc cắt trước câu k
    if k <= 0: return 0
    if k >= NS: return TOT
    return round((SP[k - 1][1] + SP[k][0]) / 2, 3)
def segs(k): return [g for g in SEG if g['s'] == k]
def mid(k, j=1):  # mốc cắt ở khoảng nghỉ phẩy thứ j trong câu k
    g = segs(k); return round((g[j - 1]['t1'] + g[j]['t0']) / 2, 3)
def st(k): return SP[k][0]
CAST = {
 'bin': {'m': 'e', 's': .45, 'head': 1.3, 'hair': 'spiky', 'hc': '#3b2416'},
 'mom': {'m': 'm', 's': .62, 'hair': 'long', 'hc': '#1d1411', 'off': .4},
 'giao': {'m': 'c', 's': .62, 'hair': 'bun', 'hc': '#1b1410', 'acc': ['glasses'], 'off': .35},
 'ong': {'m': 'q', 's': .68, 'hair': 'short', 'hc': '#222', 'acc': ['mustache'], 'off': .8},
 'tu': {'m': 'i', 's': .6, 'hair': 'gray', 'acc': ['non'], 'off': .2},
 'huong': {'m': 'n', 's': .6, 'hair': 'long', 'hc': '#1e1512', 'off': .6},
 'bay': {'m': 'k', 's': .65, 'hair': 'spiky', 'hc': '#7a3a16', 'off': 1.0},
 'phuc': {'m': 'b', 's': .45, 'head': 1.3, 'hair': 'spiky', 'hc': '#2a1a10', 'off': .3},
 'kid1': {'m': 'p', 's': .45, 'head': 1.3, 'hair': 'short', 'off': .7},
 'kid2': {'m': 'j', 's': .45, 'head': 1.3, 'hair': 'curly', 'off': 1.2},
 'buy1': {'m': 'a', 's': .65, 'hair': 'side', 'hc': '#2b1d14', 'off': .5},
 'buy2': {'m': 'm', 's': .65, 'hair': 'curly', 'hc': '#2a1a10', 'off': .9},
 'man1': {'m': 'b', 's': .65, 'hair': 'spiky', 'hc': '#3a2416', 'off': .1},
 'r': {'m': 'c', 's': .65, 'hair': 'gray', 'acc': ['glasses'], 'off': 1.1}}
S = []
def shot(t0, t1, setn, cam, ch, **kw):
    cam = [list(x) if isinstance(x, (list, tuple)) else x for x in cam]
    if len(cam) == 5: kw['fov'] = cam.pop()
    S.append(dict(t0=t0, t1=t1, set=setn, cam=cam, ch=ch, **kw))
def cl(x, z, y=1.3, d=3.2, ang=-50, h=1.7, push=.85, fov=50, dx=0):
    """máy cận nhìn vào điểm (x,y,z) từ hướng ang (độ, 0 = phía +z); đẩy vào dần"""
    a = math.radians(ang); sx, sz = math.sin(a), math.cos(a)
    p0 = [x + sx * d + dx, h, z + sz * d]; p1 = [x + sx * d * push + dx, h - .05, z + sz * d * push]
    return [p0, [x, y, z], p1, [x, y, z], fov]
def one(t, x, z): return [[t, x, z]]
FX = []; SFX = []
def fx(t, who, txt, big=1, c=None):
    d = {'t': round(t, 2), 'who': who, 'txt': txt}
    if big != 1: d['big'] = big
    if c: d['c'] = c
    FX.append(d)
# ===== Tập 4 – các cảnh =====
OX, OZ = 3.4, 5.0          # chỗ ông trưởng ngồi (cạnh thùng gỗ chợ)
TX, TZ = OX - 1.15, OZ + .1  # chỗ bà Tư ngồi cạnh
GX, GZ = -1.3, 2.7         # chỗ ông trưởng đứng đọc sổ cạnh sạp
CROWD = lambda a, ex='normal': {
 'buy1': {'p': one(a, -2.7, 5.0), 'face': 'cam', 'look': 'ong', 'ex': ex},
 'buy2': {'p': one(a, 0.3, 5.4), 'face': 'cam', 'look': 'ong', 'ex': ex},
 'kid1': {'p': one(a, -0.4, 7.8), 'face': 'cam', 'look': 'ong', 'ex': ex}}
def ongsit(a, b, **kw):
    d = {'p': one(a, OX, OZ), 'face': 0, 'acts': [[a - .3, b + .3, 'sit']]}; d.update(kw); return d
def tusit(a, b, **kw):
    d = {'p': one(a, TX, TZ), 'face': 0, 'acts': [[a - .3, b + .3, 'sit']]}; d.update(kw); return d
# ---------- 0 Ở thị trấn này, ai bị gọi đúng tên thật thì phải nghe lời người gọi đúng một lần.
a, b = B(0), B(1)
shot(a, b, 'pho', [[1.2, 6.8, 9], [5, 1, -8], [2.0, 3.0, 2.6], [4.8, 1.3, -6.5], 50], {
 'man1': {'p': [[a, 4.6, -15], [b, 4.6, -8.2]]},
 'r': {'p': one(a, 5.7, -5.4), 'face': 'buy2', 'acts': [[a, b, 'talk']]},
 'buy2': {'p': one(a, 5.5, -3.6), 'face': 'r', 'acts': [[a, b, 'emote-yes']]},
 'kid1': {'p': [[a, 4.3, -22], [b, 4.3, -14]]},
 'huong': {'p': [[a, -4.6, 2], [b, -4.6, -2.4]]}},
 sign={'t': 'GỌI ĐÚNG TÊN = NGHE LỜI', 'at': round(mid(0) + .3, 2)})
# ---------- 1 Bởi vậy, cả phố gọi nhau bằng biệt danh.
a, b = B(1), B(2)
shot(a, b, 'pho', [[2.4, 1.75, -3.0], [4.95, 1.3, -6.8], [2.7, 1.72, -3.7], [4.95, 1.3, -6.8], 50], {
 'man1': {'p': one(a, 4.4, -7.2), 'face': 'cam', 'look': 'r', 'acts': [[a, mid(1) + 1, 'wave']]},
 'r': {'p': one(a, 5.5, -6.4), 'face': 'cam', 'look': 'man1', 'acts': [[mid(1), b, 'talk']]}})
fx(mid(1) + .5, 'man1', 'Ê, BA GẦY!', .8)
# ---------- 2 Thằng Phúc bị gọi là Muỗng vì đi đâu cũng mang muỗng.
a, b = B(2), B(3)
shot(a, b, 'pho', cl(4.6, -5.2, 1.0, 2.6, -45, 1.3), {
 'phuc': {'p': one(a, 4.6, -5.2), 'face': 'cam', 'acts': [[st(2) + .6, b, 'point']], 'ex': 'smug'}},
 sign={'t': 'PHÚC = MUỖNG', 'at': round(st(2) + .8, 2), 'c': '#7fd3ff'})
# ---------- 3 Cô giáo điểm danh bằng số cho chắc ăn.
a, b = B(3), B(4)
shot(a, b, 'pho', [[2.2, 1.7, -1.4], [5.0, 1.0, -6.4], [2.5, 1.66, -2.2], [5.0, 1.0, -6.4], 52], {
 'giao': {'p': one(a, 5.9, -9.0), 'face': 'cam', 'look': 'kid1', 'acts': [[a, b, 'point']], 'ex': 'talk'},
 'kid1': {'p': one(a, 4.3, -6.4), 'face': 'cam', 'look': 'giao'},
 'kid2': {'p': one(a, 5.3, -5.8), 'face': 'cam', 'look': 'giao'},
 'phuc': {'p': one(a, 4.8, -7.6), 'face': 'cam', 'look': 'giao'}})
fx(st(3) + .5, 'kid1', 'SỐ 1', .8); fx(st(3) + .9, 'kid2', 'SỐ 2', .8); fx(st(3) + 1.3, 'phuc', 'SỐ 3', .8)
# ---------- 4 Đám cưới chị Hường và anh Bảy chẳng có lời thề.
a, b = B(4), B(5)
shot(a, b, 'pho', [[1.4, 2.6, 2.6], [5.0, 1.1, -4.6], [1.8, 2.2, 1.0], [5.0, 1.1, -4.8], 50], {
 'huong': {'p': one(a, 4.5, -3.6), 'face': 'cam', 'look': 'bay', 'ex': 'smile'},
 'bay': {'p': one(a, 5.5, -3.05), 'face': 'cam', 'look': 'huong', 'ex': 'smile'},
 'man1': {'p': one(a, 4.4, -7.2), 'face': 'cam', 'acts': [[a, b, 'laugh']]},
 'r': {'p': one(a, 5.6, -6.6), 'face': 'cam', 'ex': 'smile'},
 'kid1': {'p': one(a, 4.8, -10.5), 'face': 'cam', 'acts': [[a, b, 'wave']]}},
 sign={'t': 'ĐÁM CƯỚI', 'at': round(st(4) + .2, 2), 'c': '#ff8fb1'})
# ---------- 5 Hai người chỉ ghé tai nhau thì thầm tên thật.
a, b = B(5), B(6)
shot(a, b, 'pho', [[2.1, 1.75, 0.6], [5.0, 1.3, -3.3], [2.4, 1.72, 0.0], [5.0, 1.3, -3.3], 52], {
 'huong': {'p': one(a, 4.5, -3.6), 'face': 'cam', 'look': 'bay', 'acts': [[a, b, 'shy']]},
 'bay': {'p': one(a, 5.5, -3.05), 'face': 'cam', 'look': 'huong', 'acts': [[a + .4, b, 'shy']]}})
fx(st(5) + .9, 'bay', 'SUỴT...', .8, '#ff8fb1')
# ---------- 6 Vịt của bà Tư bán rau thì tên đúng là Vịt.
a, b = B(6), B(7)
shot(a, b, 'cho', [[1.4, 1.62, 6.0], [0.6, 1.0, 2.6], [1.3, 1.58, 5.3], [0.6, 1.0, 2.6], 54], {
 'tu': {'p': one(a, 1.0, 2.0), 'face': 'cam', 'look': [0, 3.4], 'acts': [[st(6) + 1, b, 'point']], 'ex': 'smile'}},
 duck={'p': [[a, -0.2, 3.4]], 'face': 30},
 sign={'t': 'TÊN NÓ LÀ: VỊT', 'at': round(st(6) + 1.0, 2)})
# ---------- 7 Ai gọi Vịt ơi, nó cũng lạch bạch đi theo.
a, b = B(7), B(8)
shot(a, b, 'cho', [[-1.2, 1.5, 10.2], [-2.8, .8, 5.4], [-1.4, 1.45, 9.6], [-3.0, .8, 5.4], 54], {
 'buy1': {'p': [[a, -2.2, 3.2], [mid(7), -2.2, 3.2], [b, -3.6, 6.6]], 'faces': [[a, 'cam']], 'acts': [[a, mid(7), 'wave']], 'ex': 'laugh'}},
 duck={'p': [[a, -0.6, 2.6], [mid(7), -1.4, 2.8], [b, -2.8, 5.6]]})
# ---------- 8 Có bữa nó theo một bà khách hết ba vòng chợ.
a, b = B(8), B(9)
shot(a, b, 'cho', [[-0.8, 2.6, 11.5], [-0.8, 1.0, 3.0], [-0.8, 2.3, 10.4], [-0.8, 1.0, 3.5], 55], {
 'buy2': {'p': [[a, -5.0, 4.0], [a + 2.2, 1.6, 4.6], [b, 2.8, 7.2]], 'ex': 'think'},
 'tu': {'p': one(a, 1.0, 2.0), 'face': 'buy2', 'acts': [[a + 1, b, 'laugh']]}},
 duck={'p': [[a, -6.2, 4.0], [a + 2.2, 0.4, 4.5], [b, 1.8, 6.8]]})
fx(st(8) + 1.3, 'buy2', 'VÒNG 3', .8)
# ---------- 9 Ông trưởng thị trấn giữ cuốn sổ khai sinh của cả phố.
a, b = B(9), B(10)
shot(a, b, 'pho', [[2.3, 1.85, -1.2], [4.8, 1.35, -6.5], [2.5, 1.85, -1.8], [4.8, 1.4, -5.6], 50], {
 'ong': {'p': [[a, 4.8, -11], [b - .5, 4.8, -5.6], [b, 4.8, -5.6]], 'face': 'cam', 'ex': 'smug'},
 'man1': {'p': one(a, 6.0, -8.6), 'face': 'ong', 'look': 'ong', 'ex': 'sad'}},
 sign={'t': 'SỔ KHAI SINH', 'at': round(st(9) + 1.0, 2), 'c': '#ff6b5b'})
# ---------- 10 Sáng nào ông cũng mở sổ ngay cạnh sạp bà Tư.
a, b = B(10), B(11)
shot(a, b, 'cho', [[-0.3, 1.7, 8.2], [-0.2, 1.2, 2.4], [-0.3, 1.66, 7.4], [-0.2, 1.2, 2.4], 52], {
 'ong': {'p': [[a, -2.8, 4.4], [a + 1.0, GX, GZ], [b, GX, GZ]], 'faces': [[a + 1.0, 'cam']], 'acts': [[a + 1.2, b, 'crossarms']], 'ex': 'smug'},
 'tu': {'p': one(a, 1.0, 2.0), 'face': 'cam', 'look': 'ong', 'ex': 'sad'}})
# ---------- 11 Ông gọi tên người này, bắt khiêng đá về nhà ông.
a, b = B(11), B(12)
shot(a, b, 'cho', [[-2.0, 1.8, 11.0], [-2.85, 1.1, 3.5], [-2.1, 1.76, 10.3], [-2.85, 1.1, 3.6], 58], {
 'ong': {'p': one(a, GX, GZ), 'face': 'bay', 'acts': [[a, mid(11), 'talk'], [mid(11), b, 'point']], 'ex': 'smug'},
 'bay': {'p': [[a, -4.4, 4.4], [mid(11) + .3, -4.4, 4.4], [b, -4.4, 7.6]], 'faces': [[a, 'ong']], 'exs': [[a + .5, 'shock'], [mid(11), 'sad']]}})
fx(st(11) + .5, 'bay', 'BẢY!', .8, '#ff6b5b')
# ---------- 12 Ông gọi tên người kia, bắt nộp rau không lấy tiền.
a, b = B(12), B(13)
shot(a, b, 'cho', [[-0.2, 1.75, 10.6], [-0.5, 1.1, 3.6], [-0.25, 1.72, 9.9], [-0.5, 1.1, 3.6], 56], {
 'ong': {'p': one(a, GX, GZ), 'face': 'buy2', 'acts': [[a, mid(12), 'talk'], [mid(12), b, 'point']], 'ex': 'smug'},
 'buy2': {'p': one(a, 0.4, 4.6), 'face': 'cam', 'look': 'ong', 'acts': [[mid(12), b, 'shy']], 'ex': 'sad'}})
fx(st(12) + .5, 'buy2', 'NỘP RAU', .8, '#ff6b5b')
# ---------- 13 Hễ nghe ông hắng giọng, ai cũng sợ tên mình bật ra.
a, b = B(13), B(14)
c13 = CROWD(a)
for k_, d_ in c13.items(): d_['exs'] = [[mid(13) - .3, 'shock']]; d_['acts'] = [[mid(13) - .4, mid(13) + .5, 'shock']]
c13['ong'] = {'p': one(a, GX, GZ), 'face': 'cam', 'acts': [[a + .2, a + 1.2, 'emote-yes']], 'ex': 'smug'}
shot(a, b, 'cho', [[-1.2, 2.0, 11.5], [-1.2, 1.1, 4.0], [-1.2, 1.95, 10.8], [-1.2, 1.1, 4.0], 58], c13)
fx(st(13) + .3, 'ong', 'E HÈM!', .9)
# ---------- 14 Còn tôi là Bin, cả phố gọi tôi là Bin Hai Tên.
a, b = B(14), B(15)
shot(a, b, 'pho', [[2.6, 1.45, -1.4], [5.0, .9, -6.5], [2.8, 1.4, -2.0], [4.9, .9, -5.6], 50], {
 'bin': {'p': [[a, 4.6, -10], [b - .4, 4.6, -5.2], [b, 4.6, -5.2]], 'face': 'cam', 'exs': [[a, 'smile'], [mid(14), 'shy']]},
 'kid1': {'p': one(a, 5.9, -8.0), 'face': 'bin', 'acts': [[mid(14), b, 'point']], 'exs': [[mid(14) + .3, 'laugh']]},
 'phuc': {'p': one(a, 6.0, -6.4), 'face': 'bin', 'acts': [[mid(14) + .2, b, 'laugh']]}},
 sign={'t': 'BIN HAI TÊN', 'at': round(mid(14) + .4, 2), 'c': '#7fd3ff'})
# ---------- 15 Trong sổ, tôi tên Bình.
a, b = B(15), B(16)
shot(a, b, 'pho', cl(4.6, -5.2, .98, 2.6, -45, 1.3), {
 'bin': {'p': one(a, 4.6, -5.2), 'face': 'cam', 'acts': [[mid(15), b, 'point']], 'ex': 'normal'}})
fx(mid(15) + .4, 'bin', 'BÌNH', 1.2, '#7fd3ff')
# ---------- 16 Ngoài phố, mẹ chẳng gọi tôi, chỉ vẫy tay.
a, b = B(16), B(17)
shot(a, b, 'pho', [[3.0, 1.55, -1.0], [5.0, 1.1, -7.0], [3.2, 1.52, -1.6], [5.0, 1.1, -6.4], 50], {
 'mom': {'p': one(a, 5.4, -9.2), 'face': 'cam', 'acts': [[mid(16, 2) - .2, b, 'wave']], 'ex': 'smile'},
 'bin': {'p': [[a, 4.4, -4.2], [mid(16, 2), 4.4, -4.2], [b, 4.5, -6.6]], 'faces': [[a, 'cam']], 'look': 'mom', 'ex': 'smile'}})
# ---------- 17 Về nhà, mẹ gọi tôi bằng tên bố đặt trước chuyến đi biển.
a, b = B(17), B(18)
shot(a, b, 'phong', [[0.0, 1.55, 4.6], [0.0, 1.05, 0.0], [0.0, 1.52, 4.0], [0.0, 1.05, 0.0], 52], {
 'mom': {'p': one(a, -0.7, -0.3), 'face': 'cam', 'look': 'bin', 'acts': [[mid(17), b, 'talk']], 'ex': 'smile'},
 'bin': {'p': [[a, 2.4, 0.8], [mid(17), 0.6, 0.4], [b, 0.6, 0.4]], 'faces': [[mid(17), 'cam']], 'look': 'mom', 'exs': [[mid(17) + .5, 'laugh']]}})
# ---------- 18 Tên ấy tôi không kể đâu.
a, b = B(18), B(19)
shot(a, b, 'phong', [[0.75, 1.3, 2.9], [0.6, 1.0, 0.4], [0.72, 1.28, 2.6], [0.6, 1.0, 0.4], 50], {
 'bin': {'p': one(a, 0.6, 0.4), 'face': 'cam', 'acts': [[a + .2, b, 'emote-no']], 'ex': 'smug'}})
fx(st(18) + .5, 'bin', 'BÍ MẬT', 1.0, '#7fd3ff')
# ---------- 19 Một sáng, ông trưởng nhìn thẳng vào tôi rồi gọi Bình.
a, b = B(19), B(20)
shot(a, b, 'cho', [[-0.5, 1.75, 9.4], [-0.5, 1.15, 3.4], [-0.5, 1.72, 8.6], [-0.5, 1.15, 3.4], 52], {
 'ong': {'p': one(a, GX, GZ), 'face': 'cam', 'look': 'bin', 'acts': [[mid(19) + .6, b, 'point']], 'exs': [[a, 'smug'], [mid(19) + .6, 'talk']]},
 'bin': {'p': [[a, 1.6, 6.4], [mid(19), 0.3, 4.4], [b, 0.3, 4.4]], 'faces': [[mid(19), 'cam']], 'look': 'ong', 'exs': [[mid(19) + .8, 'shock']]},
 'tu': {'p': one(a, 1.0, 2.0), 'face': 'cam', 'look': 'ong'}})
fx(mid(19) + 1.0, 'ong', 'BÌNH!', 1.1, '#ff6b5b')
# ---------- 20 Ông bảo tôi bê hết rau bà Tư về nhà ông.
a, b = B(20), B(21)
shot(a, b, 'cho', cl(GX, GZ, 1.45, 3.0, 15, 1.75), {
 'ong': {'p': one(a, GX, GZ), 'face': 'cam', 'look': [0.3, 4.4], 'acts': [[a, b, 'talk']], 'ex': 'smug'}},
 sign={'t': 'BÊ HẾT RAU VỀ NHÀ ÔNG', 'at': round(st(20) + .5, 2), 'c': '#ff6b5b'})
# ---------- 21 Tôi run tới mức tưởng hai đầu gối đang cãi nhau.
a, b = B(21), B(22)
shot(a, b, 'cho', cl(0.3, 4.4, .98, 2.5, 20, 1.25), {
 'bin': {'p': one(a, 0.3, 4.4), 'face': 'cam', 'acts': [[a, b, 'shy']], 'ex': 'shock'}})
fx(st(21) + .8, 'bin', 'RUN...', .9, '#b9dcff')
# ---------- 22 Vậy mà hai bàn chân tôi chẳng nhúc nhích.
a, b = B(22), B(23)
shot(a, b, 'cho', cl(0.3, 4.4, .9, 2.8, -10, 1.15), {
 'bin': {'p': one(a, 0.3, 4.4), 'face': 'cam', 'exs': [[a, 'shock'], [st(22) + 1.0, 'think']]}}, still=1)
fx(st(22) + 1.1, 'bin', '?', 1.3)
# ---------- 23 Ông gọi Bình lần nữa, to đến nỗi Vịt ngẩng đầu.
a, b = B(23), B(24)
shot(a, b, 'cho', [[-0.4, 1.7, 8.2], [-0.3, 1.1, 2.5], [-0.4, 1.66, 7.6], [-0.3, 1.1, 2.5], 56], {
 'ong': {'p': one(a, GX, GZ), 'face': 'cam', 'acts': [[a, mid(23), 'point'], [mid(23), b, 'hipsangry']], 'ex': 'angry'},
 'tu': {'p': one(a, 1.0, 2.0), 'face': 'cam', 'look': 'ong', 'exs': [[mid(23), 'shock']]}},
 duck={'p': [[a, 0.5, 2.9]], 'face': 300, 'bow': round(mid(23) + .2, 2)})
fx(st(23) + .4, 'ong', 'BÌNH!!', 1.3, '#ff6b5b'); SFX.append({'t': round(mid(23) + .3, 2), 'k': 'quac'})
# ---------- 24 Chân tôi vẫn đứng yên, còn cả chợ im phăng phắc.
a, b = B(24), B(25)
c24 = CROWD(a, 'shock'); c24['ong'] = {'p': one(a, GX, GZ), 'face': 'bin', 'ex': 'shock'}
c24['bin'] = {'p': one(a, 0.3, 4.4), 'face': 'cam', 'ex': 'think'}; c24['buy2']['p'] = one(a, 1.6, 6.0); c24['tu'] = {'p': one(a, 1.0, 2.0), 'face': 'bin', 'ex': 'shock'}
shot(a, b, 'cho', [[-1.0, 2.0, 11.5], [-1.0, 1.1, 4.0], [-1.0, 1.97, 11.1], [-1.0, 1.1, 4.0], 58], c24, still=1)
# ---------- 25 Mẹ vẫy tôi về, rồi kéo tôi ngồi xuống ghế phòng khách.
a, b = B(25), B(26); m = mid(25)
shot(a, m, 'cho', [[-2.6, 1.6, 10.6], [-3.6, 1.15, 6.4], [-2.7, 1.58, 10.0], [-3.6, 1.15, 6.4], 52], {
 'mom': {'p': one(a, -4.0, 6.6), 'face': 'cam', 'acts': [[a, m + .2, 'wave']], 'ex': 'smile'},
 'bin': {'p': [[a, -1.4, 4.6], [m, -3.0, 6.0]], 'ex': 'normal'}})
shot(m, b, 'phong', [[-1.6, 1.4, 1.9], [-1.6, .9, -2.55], [-1.6, 1.38, 1.5], [-1.6, .9, -2.55], 52], {
 'mom': {'p': one(m, -2.2, -2.55), 'face': 0, 'acts': [[m - .3, b + .3, 'sit']], 'look': 'bin', 'ex': 'smile'},
 'bin': {'p': one(m, -1.0, -2.55), 'face': 0, 'acts': [[m - .3, b + .3, 'sit']], 'look': 'mom', 'ex': 'think'}})
def sofa(a, b, mk={}, bk={}):
    mo = {'p': one(a, -2.2, -2.55), 'face': 0, 'acts': [[a - .3, b + .3, 'sit']]}; mo.update(mk)
    bi = {'p': one(a, -1.0, -2.55), 'face': 0, 'acts': [[a - .3, b + .3, 'sit']]}; bi.update(bk)
    return {'mom': mo, 'bin': bi}
# ---------- 26 Mẹ bảo cuốn sổ chỉ ghi cái tên lúc tôi chào đời.
a, b = B(26), B(27)
shot(a, b, 'phong', [[-2.0, 1.3, 0.3], [-2.1, 1.0, -2.55], [-2.0, 1.28, 0.0], [-2.1, 1.0, -2.55], 50],
 sofa(a, b, {'look': 'bin', 'exs': [[a, 'talk'], [st(26) + 1.6, 'smile']]}, {'look': 'mom', 'ex': 'think'}))
# ---------- 27 Tên thật là tên người thương tôi nhất vẫn gọi.
a, b = B(27), B(28)
shot(a, b, 'phong', [[-2.2, 1.25, 0.1], [-2.2, 1.05, -2.55], [-2.2, 1.24, -0.2], [-2.2, 1.05, -2.55], 48],
 sofa(a, b, {'look': 'cam', 'ex': 'smile'}, {'look': 'mom', 'ex': 'shock'}),
 sign={'t': 'TÊN THẬT = TÊN THƯƠNG', 'at': round(st(27) + .4, 2), 'c': '#ffd60a'})
# ---------- 28 Rồi mẹ gọi khẽ cái tên bố đặt, ôm tôi vào lòng.
a, b = B(28), B(29)
shot(a, b, 'phong', [[-1.6, 1.3, 0.9], [-1.6, .95, -2.55], [-1.6, 1.25, 0.3], [-1.6, .95, -2.55], 52],
 sofa(a, b, {'look': 'bin', 'acts': [[a - .3, b + .3, 'sit']], 'ex': 'smile'}, {'look': 'mom', 'exs': [[a, 'shy'], [mid(28), 'laugh']]}), light='roomnight')

# ---------- 29 Tối đó, tôi chạy dọc phố mách từng nhà.
a, b = B(29), B(30)
shot(a, b, 'pho', [[3.0, 1.4, 0.5], [4.6, .9, -6.0], [3.2, 1.38, -0.4], [4.6, .9, -4.0], 52], {
 'bin': {'p': [[a, 4.6, -14.0], [b, 4.6, -2.4]], 'ex': 'laugh'},
 'man1': {'p': one(a, 6.0, -9.0), 'face': 'cam', 'look': 'bin', 'ex': 'shock'}}, light='eve')
# ---------- 30 Ai cũng ghé tai người thân, thì thầm một cái tên mới.
a, b = B(30), B(31)
shot(a, b, 'pho', [[1.6, 1.9, 0.6], [5.0, 1.1, -7.0], [1.9, 1.85, -0.2], [5.0, 1.1, -7.0], 55], {
 'man1': {'p': one(a, 4.4, -5.0), 'face': 'cam', 'look': 'r', 'acts': [[mid(30), b, 'shy']]},
 'r': {'p': one(a, 5.5, -4.4), 'face': 'cam', 'look': 'man1', 'acts': [[a, mid(30) + .5, 'talk']], 'ex': 'smile'},
 'buy2': {'p': one(a, 4.6, -9.0), 'face': 'cam', 'look': 'kid1', 'acts': [[a + .4, b, 'talk']]},
 'kid1': {'p': one(a, 5.7, -9.6), 'face': 'cam', 'look': 'buy2', 'acts': [[mid(30), b, 'laugh']]}}, light='eve')
# ---------- 31 Chị Hường và anh Bảy lại ghé tai nhau như hôm cưới.
a, b = B(31), B(32)
shot(a, b, 'pho', [[2.1, 1.75, 0.6], [5.0, 1.3, -3.3], [2.4, 1.72, 0.0], [5.0, 1.3, -3.3], 52], {
 'huong': {'p': one(a, 4.5, -3.6), 'face': 'cam', 'look': 'bay', 'acts': [[a + .4, b, 'shy']]},
 'bay': {'p': one(a, 5.5, -3.05), 'face': 'cam', 'look': 'huong', 'ex': 'smile', 'acts': [[st(31) + 1.4, b, 'laugh']]}}, light='eve')
fx(st(31) + .8, 'bay', 'SUỴT...', .8, '#ff8fb1')
# ---------- 32 Muỗng nghe bà gọi tên mới, cười rớt cả muỗng.
a, b = B(32), B(33)
shot(a, b, 'pho', [[2.8, 1.5, -1.5], [5.0, 1.0, -5.6], [3.0, 1.46, -2.1], [5.0, 1.0, -5.6], 52], {
 'r': {'p': one(a, 5.6, -6.2), 'face': 'cam', 'look': 'phuc', 'acts': [[a, mid(32), 'talk']], 'ex': 'smile'},
 'phuc': {'p': one(a, 4.5, -5.2), 'face': 'cam', 'look': 'r', 'acts': [[mid(32) - .2, b, 'laugh']]}}, light='eve')
SFX.append({'t': round(mid(32) + .9, 2), 'k': 'tach'})
# ---------- 33 Sáng hôm sau, ông trưởng lại mở sổ bên sạp rau.
a, b = B(33), B(34)
shot(a, b, 'cho', [[-0.3, 1.7, 8.2], [-0.2, 1.2, 2.4], [-0.3, 1.66, 7.4], [-0.2, 1.2, 2.4], 52], {
 'ong': {'p': [[a, -2.8, 4.4], [a + 1.0, GX, GZ], [b, GX, GZ]], 'faces': [[a + 1.0, 'cam']], 'acts': [[a + 1.2, b, 'crossarms']], 'ex': 'smug'},
 'tu': {'p': one(a, 1.0, 2.0), 'face': 'cam', 'look': 'ong', 'ex': 'smile'}})
# ---------- 34 Ông đọc liền mấy tên, rồi chỉ vào đống đá.
a, b = B(34), B(35)
shot(a, b, 'cho', cl(GX, GZ, 1.45, 3.2, -15, 1.75), {
 'ong': {'p': one(a, GX, GZ), 'face': 'cam', 'acts': [[a, mid(34), 'talk'], [mid(34), b, 'point']], 'ex': 'smug'}})
fx(st(34) + .4, 'ong', 'BẢY! HƯỜNG!', .8, '#ff6b5b')
# ---------- 35 Chẳng ai bước ra.
a, b = B(35), B(36)
c35 = CROWD(a)
for k_, d_ in c35.items(): d_['acts'] = [[a, b + .3, 'crossarms']]; d_['ex'] = 'smug'
c35['ong'] = {'p': one(a, GX, GZ), 'face': 'cam', 'ex': 'shock'}
shot(a, b, 'cho', [[-1.2, 2.0, 11.5], [-1.2, 1.1, 4.0], [-1.2, 1.97, 11.1], [-1.2, 1.1, 4.0], 58], c35, still=1)
# ---------- 36 Ông lật đến tên bà Tư, rồi chìa tay đòi rau.
a, b = B(36), B(37)
shot(a, b, 'cho', [[-0.15, 1.72, 8.4], [-0.15, 1.15, 2.3], [-0.15, 1.68, 7.8], [-0.15, 1.15, 2.3], 58], {
 'ong': {'p': one(a, GX, GZ), 'face': 'tu', 'acts': [[a, mid(36), 'talk'], [mid(36), b, 'point']], 'ex': 'angry'},
 'tu': {'p': one(a, 1.0, 2.0), 'face': 'cam', 'ex': 'smile'}})
fx(st(36) + .4, 'tu', 'TƯ!', .9, '#ff6b5b')
# ---------- 37 Bà vẫn thong thả bó mớ hành cho khách.
a, b = B(37), B(38)
shot(a, b, 'cho', [[1.6, 1.55, 6.2], [0.4, 1.05, 2.4], [1.5, 1.52, 5.6], [0.4, 1.05, 2.4], 55], {
 'tu': {'p': one(a, 1.0, 2.0), 'face': 'buy1', 'acts': [[a + .2, b, 'pick-up']], 'ex': 'smile'},
 'buy1': {'p': one(a, -0.4, 3.2), 'face': 'tu', 'ex': 'laugh'},
 'ong': {'p': one(a, GX - .4, GZ - .3), 'face': 'tu', 'acts': [[a, b, 'hipsangry']]}})
# ---------- 38 Đúng lúc ấy, Vịt thò mỏ vào cuốn sổ.
a, b = B(38), B(39)
shot(a, b, 'cho', [[-0.6, 1.35, 7.0], [-0.9, .95, 3.0], [-0.6, 1.32, 6.5], [-0.9, .95, 3.0], 55], {
 'ong': {'p': one(a, GX, GZ), 'face': 'cam', 'look': [-0.6, 3.6], 'acts': [[mid(38) + .5, mid(38) + 1.4, 'shock']], 'exs': [[a, 'angry']]}},
 duck={'p': [[a, 1.2, 3.8], [mid(38) + .4, -0.6, 3.5], [b, -0.6, 3.5]], 'bow': round(mid(38) + .6, 2)})
SFX.append({'t': round(mid(38) + .7, 2), 'k': 'quac'})
# ---------- 39 Ông bực mình kêu, Vịt ơi, đi ra kia.
a, b = B(39), B(40)
shot(a, b, 'cho', cl(GX, GZ, 1.4, 3.0, 20, 1.7), {
 'ong': {'p': one(a, GX, GZ), 'face': 'cam', 'look': [-0.6, 3.5], 'acts': [[a, mid(39, 2), 'hipsangry'], [mid(39, 2), b, 'point']], 'ex': 'angry'}},
 duck={'p': [[a, -0.6, 3.5]], 'face': 200})
# ---------- 40 Nó lạch bạch theo ông thật.
a, b = B(40), B(41)
shot(a, b, 'cho', [[-3.2, 1.6, 10.8], [-3.6, 1.0, 5.2], [-3.2, 1.55, 10.4], [-3.6, 1.0, 6.4], 52], {
 'ong': {'p': [[a, -3.4, 4.6], [b, -3.4, 7.4]], 'ex': 'shock'}},
 duck={'p': [[a, -3.0, 3.2], [b, -3.0, 6.0]]})
SFX.append({'t': round(st(40) + .4, 2), 'k': 'quac'})
# ---------- 41 Muỗng phải úp cái muỗng lên miệng để khỏi cười.
a, b = B(41), B(42)
shot(a, b, 'cho', cl(2.4, 6.2, .98, 2.6, 15, 1.25), {
 'phuc': {'p': one(a, 2.4, 6.2), 'face': 'cam', 'acts': [[a, st(41) + 1.6, 'shy'], [st(41) + 1.6, b, 'laugh']], 'ex': 'shy'}})
# ---------- 42 Lát sau, ông trưởng ngồi ôm sổ một mình.
a, b = B(42), B(43)
shot(a, b, 'cho', [[OX + .3, 1.3, OZ + 4.0], [OX, .75, OZ], [OX + .2, 1.2, OZ + 2.9], [OX, .75, OZ], 50], {
 'ong': ongsit(a, b, ex='sad')}, light='eve')
# ---------- 43 Vịt rúc dưới ghế, còn ông chẳng buồn gọi ai nữa.
a, b = B(43), B(44)
shot(a, b, 'cho', [[OX + 0.5, 1.3, OZ + 2.7], [OX, 1.0, OZ], [OX + 0.40, 1.28, OZ + 2.3], [OX, 1.0, OZ], 52], {
 'ong': ongsit(a, b, look=[OX + .8, OZ + 1.6], ex='sad')}, light='eve',
 duck={'p': [[a, OX + .75, OZ + .9]], 'face': 330})
# ---------- 44 Bà Tư bảo hồi bé ông hay ngủ gật bên sạp của bà.
a, b = B(44), B(45)
shot(a, b, 'cho', [[OX - 1.1, 1.5, OZ + 5.2], [OX - 1.1, .95, OZ + .3], [OX - 1.1, 1.46, OZ + 4.6], [OX - 1.1, .95, OZ + .3], 58], {
 'ong': ongsit(a, b, ex='sad'),
 'tu': {'p': [[a, OX - 3.4, OZ + .6], [a + 1.4, TX - .3, TZ + .8], [b, TX - .3, TZ + .8]], 'faces': [[a + 1.4, 'cam']], 'look': 'ong', 'acts': [[a + 1.6, b, 'talk']], 'ex': 'smile'}},
 light='eve', duck={'p': [[a, OX + .75, OZ + .9]], 'face': 330})
# ---------- 45 Bà đặt Vịt vào lòng ông, bảo bà cho ông nuôi.
a, b = B(45), B(46)
shot(a, b, 'cho', [[OX - .8, 1.45, OZ + 4.6], [OX - .8, .9, OZ], [OX - .8, 1.42, OZ + 4.2], [OX - .8, .9, OZ], 60], {
 'ong': ongsit(a, b, look='tu', exs=[[a, 'sad'], [mid(45), 'shock']]),
 'tu': {'p': one(a, TX - .3, TZ + .8), 'face': 'cam', 'look': 'ong', 'acts': [[a, a + 1.2, 'pick-up'], [mid(45), b, 'talk']], 'ex': 'smile'}},
 light='eve', duck={'p': [[a, OX + .75, OZ + .9], [a + 1.0, OX, OZ + .55], [b, OX, OZ + .55]], 'face': 0})
# ---------- 46 Rồi bà gọi ông là Mầm, cái tên bà vẫn gọi hồi ấy.
a, b = B(46), B(47)
shot(a, b, 'cho', [[TX - .1, 1.6, TZ + 3.6], [TX - .3, 1.25, TZ + .8], [TX - .1, 1.58, TZ + 3.2], [TX - .3, 1.25, TZ + .8], 52], {
 'tu': {'p': one(a, TX - .3, TZ + .8), 'face': 'cam', 'look': 'ong', 'acts': [[a, mid(46), 'talk']], 'ex': 'smile'},
 'ong': ongsit(a, b, look='tu', ex='shock')}, light='eve',
 sign={'t': 'MẦM', 'at': round(st(46) + 1.0, 2), 'c': '#7dff9a'})
# ---------- 47 Ông ngẩng lên, mắt đỏ hoe.
a, b = B(47), B(48)
shot(a, b, 'cho', [[OX + 0.4, 1.3, OZ + 2.7], [OX, 1.15, OZ], [OX + 0.32, 1.28, OZ + 2.3], [OX, 1.15, OZ], 50], {
 'ong': ongsit(a, b, look='cam', exs=[[a, 'sad'], [mid(47), 'cry']])}, light='eve',
 duck={'p': [[a, OX, OZ + .55]], 'face': 0})
# ---------- 48 Bà chẳng bảo ông làm gì, chỉ ngồi xuống cạnh ông.
a, b = B(48), B(49); sd = mid(48) + .4
shot(a, b, 'cho', [[OX - .6, 1.4, OZ + 4.4], [OX - .6, .85, OZ], [OX - .6, 1.36, OZ + 3.9], [OX - .6, .85, OZ], 58], {
 'ong': ongsit(a, b, look=[OX - 1.0, OZ + 2.5], ex='cry'),
 'tu': {'p': [[a, TX - .3, TZ + .8], [sd, TX, TZ], [b, TX, TZ]], 'faces': [[sd - .1, 0]], 'acts': [[sd, b + .3, 'sit']], 'ex': 'smile', 'look': 'ong'}},
 light='eve', duck={'p': [[a, OX, OZ + .55]], 'face': 0})
# ---------- 49 Một lúc sau, ông mua một bó rau và trả đủ tiền.
a, b = B(49), B(50)
shot(a, b, 'cho', [[0.2, 1.65, 7.4], [-0.1, 1.15, 2.5], [0.2, 1.62, 6.8], [-0.1, 1.15, 2.5], 52], {
 'ong': {'p': one(a, -0.6, 3.0), 'face': 'cam', 'look': 'tu', 'acts': [[mid(49) + .4, b, 'emote-yes']], 'ex': 'smile'},
 'tu': {'p': one(a, 1.0, 2.0), 'face': 'cam', 'look': 'ong', 'acts': [[mid(49) + .6, b, 'laugh']]}},
 light='eve', duck={'p': [[a, 1.7, 3.3]], 'face': 200})
fx(mid(49) + 1.0, 'ong', 'ĐỦ TIỀN', .9, '#7dff9a')
# ---------- 50 Rồi ông tự khiêng từng hòn đá về trả từng nhà.
a, b = B(50), B(51)
shot(a, b, 'pho', [[2.8, 1.6, -0.6], [4.8, 1.1, -7.0], [3.0, 1.56, -1.4], [4.8, 1.1, -5.4], 50], {
 'ong': {'p': [[a, 4.6, -11], [b, 4.6, -5.0]], 'ex': 'smile'},
 'bay': {'p': one(a, 6.0, -4.2), 'face': 'ong', 'look': 'ong', 'acts': [[a + 1, b, 'wave']]}},
 light='eve', duck={'p': [[a, 5.3, -12.2], [b, 5.3, -6.2]]})
# ---------- 51 Tôi về khoe mẹ, mẹ bảo để dành kể cho bố nghe.
a, b = B(51), B(52)
shot(a, b, 'phong', [[0.0, 1.55, 4.6], [0.0, 1.05, 0.0], [0.0, 1.52, 4.0], [0.0, 1.05, 0.0], 52], {
 'mom': {'p': one(a, -0.7, -0.3), 'face': 'cam', 'look': 'bin', 'acts': [[mid(51), b, 'talk']], 'exs': [[a, 'laugh'], [mid(51), 'smile']]},
 'bin': {'p': one(a, 0.6, 0.4), 'face': 'cam', 'acts': [[a, mid(51), 'talk']], 'ex': 'laugh'}})
# ---------- 52 Ngoài phố, mẹ vẫn chỉ vẫy tay, còn tên bố đặt, mẹ để dành cho lúc chỉ có hai mẹ con.
a, b = B(52), TOT; m2 = mid(52, 2)
shot(a, m2, 'pho', [[3.0, 1.55, -1.0], [5.0, 1.1, -7.0], [3.2, 1.52, -1.6], [5.0, 1.1, -6.4], 50], {
 'mom': {'p': one(a, 5.0, -9.6), 'face': 'cam', 'acts': [[a + .2, m2 + .3, 'wave']], 'ex': 'smile'},
 'bin': {'p': one(a, 4.65, -4.2), 'face': 'cam', 'look': 'mom', 'ex': 'smile'}}, light='eve')
shot(m2, b, 'pho', [[3.0, 1.45, -3.6], [5.0, 1.0, -8.6], [3.3, 1.42, -4.4], [5.0, 1.0, -8.6], 50], {
 'bin': {'p': one(m2, 4.5, -8.0), 'face': 'cam', 'looks': [[m2, 'mom'], [st(52) + 5.0, 'cam']], 'exs': [[m2, 'smile'], [st(52) + 5.0, 'laugh']]},
 'mom': {'p': one(m2, 5.6, -8.9), 'face': 'bin', 'look': 'bin', 'ex': 'smile'}}, light='eve')
# kiểm tra khoảng cách
def lin(p, t):
    if t <= p[0][0]: return p[0][1:]
    for a_, b_ in zip(p, p[1:]):
        if t < b_[0]: k = (t - a_[0]) / (b_[0] - a_[0]); return [a_[1] + (b_[1] - a_[1]) * k, a_[2] + (b_[2] - a_[2]) * k]
    return p[-1][1:]
bad = 0
for i, s in enumerate(S):
    ids = list(s['ch']); t = s['t0']
    while t < s['t1']:
        for x in range(len(ids)):
            for y in range(x + 1, len(ids)):
                p1, p2 = lin(s['ch'][ids[x]]['p'], t), lin(s['ch'][ids[y]]['p'], t)
                if math.dist(p1, p2) < 1.0: bad += 1; print('GẦN', i, ids[x], ids[y], round(t, 2), round(math.dist(p1, p2), 2))
        t += .25

# ---- hậu kỳ: tránh quay đầu quá 35° (đầu nghiêng 66° nhìn như quay lưng)
def camxz(sh, t):
    c = sh['cam']; k = (t - sh['t0']) / max(1e-6, sh['t1'] - sh['t0'])
    return [c[0][0] + (c[2][0] - c[0][0]) * k, c[0][2] + (c[2][2] - c[0][2]) * k]
def ang(v): return math.atan2(v[0], v[1])
def wrap(a): return math.atan2(math.sin(a), math.cos(a))
for sh in S:
    tm = (sh['t0'] + sh['t1']) / 2
    for cid, d in sh['ch'].items():
        me = lin(d['p'], tm)
        f = d.get('face')
        if 'faces' in d:
            for ft, fv in d['faces']:
                if tm >= ft: f = fv
        def tgt(v):
            if v == 'cam': return camxz(sh, tm)
            if isinstance(v, str): return lin(sh['ch'][v]['p'], tm) if v in sh['ch'] else None
            if isinstance(v, (int, float)): return None
            return v
        if f is None: continue
        if isinstance(f, (int, float)): fa = math.radians(f)
        else:
            q = tgt(f)
            if q is None: continue
            fa = ang([q[0] - me[0], q[1] - me[1]])
        def fix(v):
            q = tgt(v)
            if q is None: return v
            rel = wrap(ang([q[0] - me[0], q[1] - me[1]]) - fa)
            if abs(rel) <= math.radians(35): return v
            a2 = fa + math.copysign(math.radians(30), rel)
            return [round(me[0] + math.sin(a2) * 3, 2), round(me[1] + math.cos(a2) * 3, 2)]
        if d.get('look') is not None: d['look'] = fix(d['look'])
        if 'looks' in d: d['looks'] = [[lt, (fix(lv) if lv is not None else None)] for lt, lv in d['looks']]
for i in range(1, len(S)): assert abs(S[i]['t0'] - S[i - 1]['t1']) < 1e-6, i
used = {i for s in S for i in s['ch']}; cast = {k: v for k, v in CAST.items() if k in used}
music = {'soft': [[B(16), B(19)], [B(25), B(29)], [B(49), TOT]], 'sad': [[B(42), B(49)]], 'mute': [[B(24) - .2, B(25)]]}
spec = {'timeline': tl, 'end': TOT, 'keyw': 'tên|vịt|bin|bình|mẹ|sổ|muỗng|mầm|nghe lời', 'cast': cast, 'shots': S, 'fx': FX, 'sfx': SFX, 'music': music,
        'title': 'BIN ĐẾN RỒI', 'banner': 'TÊN THẬT'}
json.dump(spec, open(sys.argv[2], 'w'), ensure_ascii=False); print('ok', len(S), 'cảnh, gần:', bad, 'cast', sorted(cast))
