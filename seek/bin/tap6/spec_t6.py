# Tập 6 «Cái bóng cầm đèn». python3 spec_t6.py timeline.json spec.json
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
    g = segs(k)
    if len(g) <= j: return round(SP[k][0] + (SP[k][1] - SP[k][0]) * j / (j + 1), 3)
    return round((g[j - 1]['t1'] + g[j]['t0']) / 2, 3)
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
CAST['bo'] = {'m': 'f', 's': .66, 'hair': 'short', 'hc': '#1b1410', 'acc': ['cap'], 'kc': '#2f6fd6', 'off': .45}
DK = '#15151c'
CAST['bong'] = {'m': 'e', 's': .45, 'head': 1.3, 'hair': 'spiky', 'hc': DK, 'off': .25}
CAST['bongtu'] = {'m': 'i', 's': .6, 'hair': 'gray', 'hc': DK, 'off': .55}
CAST['bongbay'] = {'m': 'k', 's': .65, 'hair': 'spiky', 'hc': DK, 'off': .85}
CAST['bonggiao'] = {'m': 'c', 's': .62, 'hair': 'bun', 'hc': DK, 'off': .15}
CAST['bongong'] = {'m': 'q', 's': .68, 'hair': 'short', 'hc': DK, 'acc': ['mustache'], 'off': .65}
# ===== Tập 6 «Cái bóng cầm đèn» =====
GX, GZ = -1.3, 2.7      # ông trưởng ở chợ
TUX, TUZ = 1.0, 2.0
MOM2 = (-2.2, 5.4)      # mẹ trong chợ
BIN2 = (0.6, 4.2)       # Bin đứng trước ông
BAY1 = (-3.2, 3.8)
WIDE = [[-1.2, 2.0, 11.5], [-1.2, 1.1, 4.0], [-1.2, 1.96, 11.0], [-1.2, 1.1, 4.0], 58]
def crowd(a, ex='normal', look='ong'):
    return {'buy1': {'p': one(a, -3.0, 4.8), 'face': 'cam', 'look': look, 'ex': ex},
            'buy2': {'p': one(a, -0.1, 6.0), 'face': 'cam', 'look': look, 'ex': ex}}
def P(a, xz, **kw):
    d = {'p': one(a, *xz)}; d.update(kw); return d
PH = lambda x, z, y=1.35, d=3.2, ang=-50, h=1.72: cl(x, z, y, d, ang, h)
# 0 Ở thị trấn này, cái bóng của mỗi người làm thay việc...
a, b = B(0), B(1)
shot(a, b, 'pho', [[1.2, 6.8, 9], [5, 1, -8], [2.0, 3.0, 2.6], [4.8, 1.3, -6.5], 50], {
 'man1': {'p': [[a, 4.6, -15], [b, 4.6, -8.6]]},
 'bongbay': {'p': [[a, 5.6, -13.4], [b, 5.6, -7.0]]},
 'r': {'p': one(a, 5.7, -4.4), 'face': 'buy2', 'acts': [[a, b, 'talk']]},
 'buy2': {'p': one(a, 5.0, -2.8), 'face': 'r', 'acts': [[a, mid(0), 'emote-yes'], [mid(0), b, 'shock']]},
 'huong': {'p': [[a, -4.6, 2], [b, -4.6, -2.4]]}}, light='eve',
 sign={'t': 'BÓNG LÀM THAY VIỆC', 'at': round(mid(0) + .3, 2)})
fx(mid(0) + 1.0, 'buy2', 'HẢ?', .8)
# 1 Bóng bà Tư đêm nào cũng ra chợ tưới rau.
a, b = B(1), B(2)
shot(a, b, 'cho', [[0.6, 1.55, 7.6], [0.2, 1.0, 2.5], [0.55, 1.52, 7.0], [0.2, 1.0, 2.5], 58], {
 'bongtu': {'p': [[a, -1.6, 2.4], [b - .3, 0.9, 2.2], [b, 0.9, 2.2]], 'acts': [[b - .4, b, 'point']]}}, light='eve',
 sign={'t': 'BÓNG BÀ TƯ TƯỚI RAU', 'at': round(st(1) + .4, 2), 'c': '#7dff9a'})
# 2 Con vịt lạch bạch theo sau, hứng nước tắm ké.
a, b = B(2), B(3)
shot(a, b, 'cho', [[1.2, 1.5, 6.8], [0.4, .95, 2.6], [1.15, 1.47, 6.3], [0.4, .95, 2.6], 56], {
 'bongtu': {'p': [[a, 0.9, 2.2], [b, 1.6, 2.6]], 'faces': [[a + .2, 'cam']], 'acts': [[a + .3, b, 'wave']]}}, light='eve',
 duck={'p': [[a, -0.6, 3.0], [b, 0.3, 3.2]], 'face': 80, 'bow': round(mid(2) + .3, 2)})
SFX.append({'t': round(mid(2) + .3, 2), 'k': 'quac'}); fx(mid(2) + .5, 'bongtu', 'TẮM KÉ!', .8, '#7fd3ff')
# 3 Bóng anh Bảy thì nằm ì dưới gốc cây suốt đêm.
a, b = B(3), B(4)
shot(a, b, 'pho', [[3.4, 1.3, -1.6], [5.6, .8, -5.2], [3.6, 1.28, -2.1], [5.6, .8, -5.2], 52], {
 'bongbay': {'p': one(a, 5.6, -5.2), 'face': -60, 'acts': [[a - .3, b + .3, 'sit']], 'ex': 'close'}}, light='night')
fx(st(3) + .9, 'bongbay', 'KHÒ... KHÒ...', .8, '#b9dcff')
# 4 Anh kéo cả hai chân mà nó vẫn không chịu dậy.
a, b = B(4), B(5)
shot(a, b, 'pho', [[2.6, 1.6, -1.8], [5.3, .95, -5.6], [2.8, 1.58, -2.3], [5.3, .95, -5.6], 54], {
 'bongbay': {'p': one(a, 5.6, -5.2), 'face': -60, 'acts': [[a - .3, b + .3, 'sit']], 'ex': 'close'},
 'bay': {'p': one(a, 4.8, -6.6), 'face': 'cam', 'look': 'bongbay', 'acts': [[a, mid(4), 'talk'], [mid(4), b, 'hipsangry']], 'exs': [[a, 'angry'], [mid(4), 'sad']]}}, light='night')
fx(mid(4) + .4, 'bay', 'DẬY ĐI!', .9, '#ff6b5b')
# 5 Bóng cô giáo lén chấm cho cả lớp điểm mười.
a, b = B(5), B(6)
shot(a, b, 'phong', [[0.6, 1.5, 4.2], [0.6, 1.0, 0.6], [0.55, 1.47, 3.8], [0.6, 1.0, 0.6], 50], {
 'bonggiao': {'p': one(a, 0.6, 0.6), 'face': 'cam', 'acts': [[a + .2, b, 'point']], 'ex': 'smile'}}, light='room',
 sign={'t': 'ĐIỂM 10 CẢ LỚP', 'at': round(st(5) + .8, 2), 'c': '#ff6b5b'})
# 6 Thằng Phúc nộp giấy trắng cũng được mười.
a, b = B(6), B(7)
shot(a, b, 'pho', cl(4.6, -5.2, 1.0, 2.6, -45, 1.3), {
 'phuc': {'p': one(a, 4.6, -5.2), 'face': 'cam', 'acts': [[a + .2, b, 'laugh']]}},
 sign={'t': 'GIẤY TRẮNG = 10', 'at': round(st(6) + .8, 2), 'c': '#ffd60a'})
# 7 Ông trưởng thị trấn có bộ ria cong như hai dấu hỏi.
a, b = B(7), B(8)
shot(a, b, 'pho', [[2.3, 1.85, -1.2], [4.8, 1.35, -6.5], [2.5, 1.85, -1.8], [4.8, 1.4, -5.6], 50], {
 'ong': {'p': [[a, 4.8, -10], [mid(7, 1) if len(segs(7)) > 1 else a + 1.0, 4.8, -5.8], [b, 4.8, -5.8]], 'faces': [[a + 1.0, 'cam']], 'acts': [[a + 1.1, b, 'crossarms']], 'ex': 'smug'}},
 sign={'t': 'RIA HAI DẤU HỎI', 'at': round(st(7) + 1.0, 2), 'c': '#ffffff'})
# 8 Ông treo giữa chợ tấm biển...
a, b = B(8), B(9)
shot(a, b, 'cho', [[-0.2, 1.7, 8.2], [-1.0, 1.15, 2.7], [-0.25, 1.66, 7.6], [-1.0, 1.15, 2.7], 54], {
 'ong': {'p': one(a, GX, GZ), 'face': 'cam', 'acts': [[a, mid(8), 'talk'], [mid(8), b, 'point']], 'ex': 'smug'},
 'tu': P(a, (TUX + .4, TUZ), face='cam', look='ong', ex='sad')},
 sign={'t': 'BÓNG GÂY CHUYỆN: PHẠT CHỦ', 'at': round(mid(8) + .2, 2), 'c': '#ff6b5b'})
# 9 Ông giữ cây đèn pha to nhất phố.
a, b = B(9), B(10)
shot(a, b, 'cho', cl(GX, GZ, 1.45, 3.0, 15, 1.75), {
 'ong': {'p': one(a, GX, GZ), 'face': 'cam', 'acts': [[a + .2, b, 'wave']], 'ex': 'smug'}},
 sign={'t': 'ĐÈN PHA TO NHẤT PHỐ', 'at': round(st(9) + .6, 2), 'c': '#ffd60a'})
# 10 Ông rọi vào ai là thấy ngay bóng người đó đang muốn gì.
a, b = B(10), B(11)
shot(a, b, 'cho', [[-1.6, 1.7, 9.6], [-1.8, 1.1, 3.6], [-1.65, 1.66, 9.0], [-1.8, 1.1, 3.6], 56], {
 'ong': {'p': one(a, GX, GZ), 'face': 'buy1', 'acts': [[a, b, 'point']], 'ex': 'smug'},
 'buy1': P(a, (-3.0, 4.8), face='cam', look='ong', acts=[[mid(10) if len(segs(10)) > 1 else a + .8, b, 'shock']])})
fx(st(10) + .8, 'ong', 'RỌI!', 1.0, '#ffd60a')
# 11 Cả phố cứ thấy ông xách đèn là né.
a, b = B(11), B(12)
shot(a, b, 'pho', [[2.4, 1.9, 0.4], [5.0, 1.1, -7.0], [2.6, 1.86, -0.2], [5.0, 1.1, -7.0], 52], {
 'man1': {'p': [[a, 4.6, -4.0], [b, 4.6, -12.0]], 'ex': 'shock'},
 'r': {'p': [[a, 5.8, -5.0], [b, 5.8, -13.0]], 'ex': 'shock'},
 'ong': {'p': [[a, 5.2, 0.0], [b, 5.2, -1.2]], 'ex': 'smug'}})
fx(st(11) + .6, 'man1', 'NÉ!', .9)
# 12 Tôi là Bin, năm nay mười tuổi.
a, b = B(12), B(13)
shot(a, b, 'pho', [[2.6, 1.45, -1.4], [5.0, .9, -6.5], [2.8, 1.4, -2.0], [4.9, .9, -5.6], 50], {
 'bin': {'p': [[a, 4.6, -10], [b - .4, 4.6, -5.2], [b, 4.6, -5.2]], 'faces': [[b - .5, 'cam']], 'acts': [[b - .4, b, 'wave']], 'ex': 'smile'}},
 sign={'t': 'BIN, 10 TUỔI', 'at': round(mid(12) + .2, 2), 'c': '#7fd3ff'})
# 13 Cả phố gọi tôi là Bin Không Bóng.
a, b = B(13), B(14)
shot(a, b, 'pho', [[2.6, 1.45, -1.8], [5.0, .95, -6.2], [2.8, 1.42, -2.3], [5.0, .95, -6.2], 52], {
 'bin': P(a, (4.6, -5.2), face='cam', ex='shy'),
 'kid1': {'p': one(a, 5.9, -7.4), 'face': 'bin', 'acts': [[a + .3, b, 'point']], 'ex': 'laugh'},
 'phuc': {'p': one(a, 4.3, -7.8), 'face': 'bin', 'acts': [[a + .2, b, 'laugh']]}},
 sign={'t': 'BIN KHÔNG BÓNG', 'at': round(st(13) + .6, 2), 'c': '#b9dcff'})
# 14 Bóng tôi mờ tịt, chẳng bao giờ làm gì.
a, b = B(14), B(15)
shot(a, b, 'pho', cl(4.6, -5.2, .98, 2.6, -45, 1.3), {
 'bin': {'p': one(a, 4.6, -5.2), 'face': 'cam', 'look': [4.0, -3.6], 'exs': [[a, 'think'], [mid(14), 'sad']], 'acts': [[mid(14), b, 'emote-no']]}})
fx(st(14) + .7, 'bin', 'MỜ TỊT', .9, '#b9dcff')
# 15 Bố tôi đi biển xa, lâu lắm chưa về.
a, b = B(15), B(16)
shot(a, b, 'phong', [[-1.6, 1.25, 0.2], [-1.6, .9, -2.55], [-1.6, 1.22, -0.1], [-1.6, .9, -2.55], 50], {
 'bin': {'p': one(a, -1.6, -2.55), 'face': 0, 'acts': [[a - .3, b + .3, 'sit']], 'exs': [[a, 'think'], [mid(15), 'sad']]}}, light='room',
 sign={'t': 'BỐ ĐI BIỂN XA', 'at': round(st(15) + .5, 2), 'c': '#7fd3ff'})
# 16 Còn mẹ tôi có một thói quen lạ.
a, b = B(16), B(17)
shot(a, b, 'phong', [[0.5, 1.6, 4.6], [0.6, 1.2, 0.4], [0.48, 1.58, 4.2], [0.6, 1.2, 0.4], 50], {
 'mom': {'p': one(a, 0.6, 0.4), 'face': 'cam', 'look': [3, 2], 'ex': 'think'}}, light='room')
fx(st(16) + .6, 'mom', '?', 1.3)
# 17 Tối nào mẹ cũng để đèn hiên sáng suốt đêm.
a, b = B(17), B(18)
shot(a, b, 'pho', [[2.6, 1.6, -1.2], [5.2, 1.5, -5.4], [2.8, 1.58, -1.7], [5.2, 1.5, -5.4], 52], {
 'mom': {'p': one(a, 5.0, -4.8), 'face': 'cam', 'look': [6.45, -6.0], 'acts': [[a + .4, b, 'point']], 'ex': 'smile'}}, light='night',
 sign={'t': 'ĐÈN HIÊN SÁNG SUỐT ĐÊM', 'at': round(st(17) + .7, 2), 'c': '#ffd60a'})
# 18 Có lần tôi định tắt, mẹ bảo cứ để đấy.
a, b = B(18), B(19)
shot(a, b, 'phong', [[0.15, 1.45, 5.6], [0.15, 1.0, 0.4], [0.15, 1.43, 5.2], [0.15, 1.0, 0.4], 56], {
 'bin': {'p': one(a, -0.55, 1.0), 'face': 'cam', 'look': 'mom', 'acts': [[a, mid(18), 'point']], 'ex': 'think'},
 'mom': {'p': one(a, 0.85, 0.0), 'face': 'cam', 'look': 'bin', 'acts': [[mid(18), b, 'emote-no']], 'ex': 'smile'}}, light='roomnight')
# 19 Rồi mấy đêm liền, có kẻ lén tháo bóng đèn...
a, b = B(19), B(20)
shot(a, b, 'pho', [[1.2, 5.5, 6], [4.0, 1, -14], [1.6, 3.5, 1.0], [4.0, 1.2, -12], 50], {
 'bong': {'p': [[a, 5.6, -20], [mid(19), 5.6, -22], [b, 4.4, -30]]}}, light='night',
 sign={'t': 'ĐÈN PHỐ BỊ THÁO!', 'at': round(mid(19) + .5, 2), 'c': '#ff6b5b'})
# 20 Cả phố tối om, chị Hường đi chợ còn xỏ nhầm dép.
a, b = B(20), B(21)
shot(a, b, 'pho', [[2.6, 1.6, -1.2], [5.0, 1.2, -5.6], [2.8, 1.58, -1.7], [5.0, 1.2, -5.6], 52], {
 'huong': {'p': [[a, 5.0, -10], [mid(20), 5.0, -5.6], [b, 5.0, -5.6]], 'faces': [[mid(20), 'cam']], 'acts': [[mid(20) + .2, b, 'shock']]}}, light='night')
fx(mid(20) + .5, 'huong', 'NHẦM DÉP!', .9, '#ff8fb1')
# 21 Ông trưởng vuốt ria, bảo chắc chắn là anh Bảy.
a, b = B(21), B(22)
c21 = crowd(a)
c21['ong'] = {'p': one(a, GX, GZ), 'face': 'bay', 'acts': [[a, mid(21), 'crossarms'], [mid(21), b, 'point']], 'ex': 'smug'}
c21['bay'] = P(a, BAY1, face='cam', look='ong', exs=[[mid(21) + .3, 'shock']])
c21['tu'] = P(a, (TUX, TUZ), face='cam', look='ong', ex='sad')
shot(a, b, 'cho', WIDE, c21)
fx(mid(21) + .4, 'ong', 'BẢY!', 1.0, '#ff6b5b')
# 22 Nhưng bóng anh Bảy ngủ dưới gốc cây cả đêm.
a, b = B(22), B(23)
shot(a, b, 'pho', [[3.4, 1.3, -1.6], [5.6, .8, -5.2], [3.6, 1.28, -2.1], [5.6, .8, -5.2], 52], {
 'bongbay': {'p': one(a, 5.6, -5.2), 'face': -60, 'acts': [[a - .3, b + .3, 'sit']], 'ex': 'close'}}, light='night')
fx(st(22) + .9, 'bongbay', 'KHÒ...', .8, '#b9dcff')
# 23 Cả phố làm chứng, vì ai đi qua cũng phải bước vòng.
a, b = B(23), B(24)
shot(a, b, 'pho', [[2.4, 1.9, -0.6], [5.0, .9, -5.6], [2.6, 1.86, -1.0], [5.0, .9, -5.6], 52], {
 'bongbay': {'p': one(a, 5.6, -5.2), 'face': -60, 'acts': [[a - .3, b + .3, 'sit']], 'ex': 'close'},
 'man1': {'p': [[a, 4.6, -9.5], [a + 1.6, 4.4, -6.2], [a + 2.4, 4.3, -4.0], [b, 4.5, -1.6]]},
 'r': {'p': one(a, 6.1, -8.0), 'face': 'cam', 'look': 'bongbay', 'acts': [[a, mid(23), 'emote-yes'], [mid(23), b, 'point']]}}, light='eve',
 sign={'t': 'CẢ PHỐ LÀM CHỨNG', 'at': round(st(23) + .5, 2), 'c': '#7dff9a'})
# 24 Ông quay sang nhà tôi, vì hiên nhà tôi sáng nhất phố.
a, b = B(24), B(25)
c24 = crowd(a, 'shock', 'mom')
c24['ong'] = {'p': one(a, GX, GZ), 'face': 'bay', 'faces': [[a + .6, 'mom']], 'acts': [[a + .8, b, 'point']], 'ex': 'angry'}
c24['mom'] = P(a, MOM2, face='cam', look='ong', exs=[[a + .9, 'shock']])
c24['tu'] = P(a, (TUX, TUZ), face='cam', look='ong', ex='sad')
shot(a, b, 'cho', WIDE, c24)
# 25 Ông đòi phạt mẹ thật nặng ngay sáng hôm sau.
a, b = B(25), B(26)
shot(a, b, 'cho', cl(GX, GZ, 1.45, 3.0, -15, 1.75), {
 'ong': {'p': one(a, GX, GZ), 'face': 'cam', 'look': [MOM2[0], MOM2[1]], 'acts': [[a, b, 'point']], 'ex': 'angry'}},
 sign={'t': 'PHẠT THẬT NẶNG', 'at': round(st(25) + .6, 2), 'c': '#ff6b5b'})
# 26 Đêm ấy, tôi giả vờ ngủ trên ghế phòng khách.
a, b = B(26), B(27)
shot(a, b, 'phong', [[-1.6, 1.25, 0.2], [-1.6, .9, -2.55], [-1.6, 1.22, -0.1], [-1.6, .9, -2.55], 50], {
 'bin': {'p': one(a, -1.6, -2.55), 'face': 0, 'acts': [[a - .3, b + .3, 'sit']], 'exs': [[a, 'close'], [mid(26) + .8, 'think']]}}, light='roomnight')
fx(mid(26) + .5, 'bin', 'GIẢ VỜ NGỦ', .8, '#b9dcff')
# 27 Qua cửa sổ, tôi thấy một cái bóng ôm bóng đèn về.
a, b = B(27), B(28)
shot(a, b, 'pho', [[2.2, 1.5, -1.0], [5.0, 1.0, -8.0], [2.4, 1.48, -1.5], [5.0, 1.0, -7.0], 52], {
 'bong': {'p': [[a, 5.0, -16], [b, 5.0, -8.0]]}}, light='night',
 sign={'t': 'MỘT CÁI BÓNG...', 'at': round(mid(27) + .3, 2), 'c': '#b9dcff'})
# 28 Nó treo bóng đèn lên hiên, rồi lại chạy đi.
a, b = B(28), B(29); m = mid(28)
shot(a, b, 'pho', [[2.6, 1.4, -1.6], [5.3, 1.0, -5.4], [2.8, 1.38, -2.1], [5.3, 1.0, -5.4], 52], {
 'bong': {'p': [[a, 5.3, -5.4], [m + .2, 5.3, -5.4], [b, 5.3, -12.0]], 'face': 90, 'acts': [[a, m, 'point']]}}, light='night')
fx(a + .6, 'bong', 'TÁCH!', .8, '#ffd60a'); SFX.append({'t': round(a + .6, 2), 'k': 'tach'})
# 29 Cứ thế, nó mang từng bóng về, treo quanh hiên nhà tôi.
a, b = B(29), B(30)
shot(a, b, 'pho', [[1.6, 2.6, 1.0], [5.0, 1.0, -7.0], [1.9, 2.5, 0.4], [5.0, 1.0, -7.0], 52], {
 'bong': {'p': [[a, 5.0, -14], [a + 1.4, 5.0, -6.0], [a + 1.8, 5.0, -6.0], [b, 5.0, -13.0]]}}, light='night',
 sign={'t': 'TỪNG BÓNG ĐÈN MỘT', 'at': round(mid(29, 2) + .2, 2), 'c': '#ffd60a'})
# 30 Lúc nó kiễng chân, tôi nhận ra mái tóc dựng đứng của mình.
a, b = B(30), B(31)
shot(a, b, 'pho', cl(5.0, -5.4, 1.05, 2.6, -45, 1.3), {
 'bong': {'p': one(a, 5.0, -5.4), 'face': 'cam', 'acts': [[a, mid(30), 'point']], 'exs': [[mid(30), 'shock']]}}, light='night')
fx(mid(30) + .4, 'bong', 'TÓC DỰNG ĐỨNG!', .8, '#ffd60a')
# 31 Tôi chỉ muốn nhà mình sáng nhất.
a, b = B(31), B(32)
shot(a, b, 'phong', [[-1.6, 1.25, 0.2], [-1.6, .9, -2.55], [-1.6, 1.22, -0.1], [-1.6, .9, -2.55], 50], {
 'bin': {'p': one(a, -1.6, -2.55), 'face': 0, 'acts': [[a - .3, b + .3, 'sit']], 'exs': [[a, 'shock'], [a + .7, 'sad']]}}, light='roomnight')
# 32 Để bố ngoài biển nhìn thấy đường về.
a, b = B(32), B(33)
shot(a, b, 'phong', [[-1.6, 1.2, 0.0], [-1.6, .95, -2.55], [-1.6, 1.18, -0.3], [-1.6, .95, -2.55], 48], {
 'bin': {'p': one(a, -1.6, -2.55), 'face': 0, 'acts': [[a - .3, b + .3, 'sit']], 'look': [1.6, -4], 'ex': 'sad'}}, light='roomnight',
 sign={'t': 'ĐỂ BỐ THẤY ĐƯỜNG VỀ', 'at': round(st(32) + .4, 2), 'c': '#ffd60a'})
# 33 Người làm cả phố tối om, hóa ra là tôi.
a, b = B(33), B(34)
shot(a, b, 'phong', [[-1.6, 1.18, -0.2], [-1.6, 1.0, -2.55], [-1.6, 1.16, -0.5], [-1.6, 1.0, -2.55], 46], {
 'bin': {'p': one(a, -1.6, -2.55), 'face': 0, 'acts': [[a - .3, b + .3, 'sit']], 'exs': [[a, 'shock'], [mid(33), 'cry']]}}, light='roomnight', still=1)
fx(mid(33) + .3, 'bin', 'LÀ TÔI...', 1.0, '#ff6b5b')
# 34 Sáng hôm sau ở chợ, tôi đứng trước mặt ông trưởng.
a, b = B(34), B(35)
c34 = crowd(a, 'normal', 'bin')
c34['ong'] = P(a, (GX, GZ), face='cam', look='bin', ex='smug')
c34['mom'] = P(a, MOM2, face='cam', look='bin', ex='sad')
c34['bin'] = {'p': [[a, 1.8, 7.4], [mid(34), BIN2[0], BIN2[1]], [b, BIN2[0], BIN2[1]]], 'faces': [[mid(34), 'ong']]}
shot(a, b, 'cho', WIDE, c34)
# 35 Tôi nhận mình đã lấy đèn, không phải mẹ.
a, b = B(35), B(36)
shot(a, b, 'cho', cl(BIN2[0], BIN2[1], 1.0, 2.6, 20, 1.25), {
 'bin': {'p': one(a, *BIN2), 'face': 'cam', 'look': [GX, GZ], 'acts': [[a, b, 'talk']], 'ex': 'sad'}},
 sign={'t': 'CHÁU LẤY ĐÈN', 'at': round(st(35) + .5, 2), 'c': '#7fd3ff'})
# 36 Ông trưởng rọi đèn pha thẳng vào tôi cho cả chợ xem.
a, b = B(36), B(37)
shot(a, b, 'cho', cl(GX, GZ, 1.45, 3.0, 15, 1.75), {
 'ong': {'p': one(a, GX, GZ), 'face': 'cam', 'look': [BIN2[0], BIN2[1]], 'acts': [[a + .2, b, 'point']], 'ex': 'angry'}})
fx(st(36) + .9, 'ong', 'RỌI!', 1.1, '#ffd60a')
# 37 Đèn càng sáng, bóng tôi càng rõ.
a, b = B(37), B(38); BG = (2.0, 4.0)
shot(a, b, 'cho', [[1.3, 1.5, 10.2], [1.3, 1.0, 4.1], [1.3, 1.47, 9.6], [1.3, 1.0, 4.1], 54], {
 'bin': P(a, BIN2, face='cam', look='bong', ex='shock'),
 'bong': {'p': [[a, 2.6, 3.4], [mid(37), BG[0], BG[1]], [b, BG[0], BG[1]]], 'faces': [[mid(37), 'cam']], 'ex': 'normal'}})
fx(mid(37) + .3, 'bong', 'RÕ DẦN...', .8, '#b9dcff')
# 38 Ai cũng thấy nó nhón chân, nhìn về phía biển.
a, b = B(38), B(39)
shot(a, b, 'cho', cl(BG[0], BG[1], 1.0, 2.7, -20, 1.25), {
 'bong': {'p': one(a, *BG), 'face': 'cam', 'look': [4.0, 1.0], 'acts': [[mid(38), b, 'point']], 'ex': 'sad'}},
 sign={'t': 'NHÌN VỀ PHÍA BIỂN', 'at': round(mid(38) + .2, 2), 'c': '#7fd3ff'})
# 39 Cả chợ im phăng phắc.
a, b = B(39), B(40)
c39 = crowd(a, 'sad', 'bong')
c39['ong'] = P(a, (GX, GZ), face='cam', look='bong', ex='shock')
c39['mom'] = P(a, MOM2, face='cam', look='bin', ex='cry')
c39['tu'] = P(a, (TUX, TUZ), face='cam', look='bong', ex='sad')
c39['bin'] = P(a, BIN2, face='cam', ex='sad')
c39['bong'] = P(a, BG, face='cam', ex='sad')
shot(a, b, 'cho', WIDE, c39, still=1)
# 40 Rồi bóng bà Tư xách đèn nhà mình, đi về phía nhà tôi.
a, b = B(40), B(41)
shot(a, b, 'cho', [[0.6, 1.6, 8.4], [-0.6, 1.0, 3.0], [0.55, 1.57, 7.8], [-0.6, 1.0, 3.0], 56], {
 'tu': P(a, (TUX, TUZ), face='cam', look='bongtu', ex='shock'),
 'bongtu': {'p': [[a, -0.2, 1.6], [mid(40), -1.0, 3.2], [b, -3.0, 5.6]], 'ex': 'smile'}})
fx(mid(40) + .3, 'bongtu', 'ĐÈN NHÀ BÀ', .8, '#ffd60a')
# 41 Bóng cô giáo cũng cầm đèn đi theo.
a, b = B(41), B(42)
shot(a, b, 'cho', [[-1.8, 1.6, 9.2], [-2.6, 1.0, 4.0], [-1.85, 1.57, 8.6], [-2.6, 1.0, 4.0], 56], {
 'giao': P(a, (-0.9, 3.6), face='cam', look='bonggiao', ex='smile'),
 'bonggiao': {'p': [[a, -1.8, 1.0], [b, -3.6, 5.8]], 'ex': 'smile'}})
# 42 Lần đầu tiên, bóng anh Bảy chịu dậy, tay xách đèn nhà anh.
a, b = B(42), B(43); m1 = mid(42)
shot(a, b, 'pho', [[3.0, 1.5, -1.4], [5.4, .95, -5.4], [3.2, 1.48, -1.9], [5.4, .95, -5.4], 54], {
 'bongbay': {'p': [[a, 5.6, -5.2], [m1 + .5, 5.6, -5.2], [b, 5.2, -1.0]], 'face': -60, 'faces': [[m1 + .4, 180]], 'acts': [[a - .3, m1 + .3, 'sit']], 'exs': [[a, 'close'], [m1, 'smile']]}}, light='eve')
fx(m1 + .3, 'bongbay', 'DẬY RỒI!', 1.0, '#7dff9a')
# 43 Cuối cùng, bóng của chính ông trưởng cũng ôm một bóng đèn chạy theo.
a, b = B(43), B(44); m1 = mid(43)
shot(a, b, 'cho', [[-0.6, 1.7, 8.6], [-1.4, 1.1, 3.0], [-0.65, 1.66, 8.0], [-1.4, 1.1, 3.0], 56], {
 'ong': P(a, (GX, GZ), face='cam', look='bongong', acts=[[m1 + .2, m1 + 1.4, 'shock']], ex='shock'),
 'bongong': {'p': [[a, 0.0, 1.4], [m1, 0.0, 1.4], [m1 + 1.0, -1.0, 0.9], [b, -3.4, 1.6]], 'face': 'cam', 'ex': 'smile'}})
fx(m1 + .5, 'ong', 'HẢ?!', 1.0, '#ff6b5b')
# 44 Tôi chỉ lên tấm biển, còn ông thì sờ bộ ria.
a, b = B(44), B(45)
shot(a, b, 'cho', [[0.0, 1.55, 8.2], [-0.4, 1.0, 3.4], [0.0, 1.52, 7.6], [-0.4, 1.0, 3.4], 56], {
 'bin': P(a, BIN2, face='cam', look='ong', acts=[[a, mid(44), 'point']], ex='smile'),
 'ong': P(a, (GX, GZ), face='cam', look='bin', acts=[[mid(44), b, 'shy']], ex='shy')},
 sign={'t': 'BÓNG GÂY CHUYỆN: PHẠT CHỦ', 'at': round(st(44) + .3, 2), 'c': '#ff6b5b'})
# 45 Theo biển, ông phải tự phạt mình.
a, b = B(45), B(46)
shot(a, b, 'cho', cl(GX, GZ, 1.45, 3.0, 0, 1.75), {
 'ong': {'p': one(a, GX, GZ), 'face': 'cam', 'acts': [[mid(45), b, 'emote-yes']], 'exs': [[a, 'shock'], [mid(45), 'sad']]}},
 sign={'t': 'TỰ PHẠT MÌNH', 'at': round(mid(45) + .2, 2), 'c': '#ffd60a'})
# 46 Ông bỏ tiền vào hộp phạt, rồi lặng lẽ gỡ biển xuống.
a, b = B(46), B(47)
shot(a, b, 'cho', [[-0.4, 1.8, 8.4], [-1.2, 1.0, 2.6], [-0.45, 1.76, 7.8], [-1.2, 1.0, 2.6], 54], {
 'ong': {'p': one(a, GX, GZ), 'face': 'cam', 'acts': [[a + .2, mid(46), 'emote-yes'], [mid(46) + .3, b, 'wave']], 'ex': 'sad'},
 'tu': P(a, (TUX + .3, TUZ), face='cam', look='ong', ex='smile')})
fx(mid(46) + .5, 'ong', 'GỠ BIỂN', .9, '#7dff9a')
# 47 Chiều ấy, bóng đèn phố được trả lại đủ các cột.
a, b = B(47), B(48)
shot(a, b, 'pho', [[1.2, 6.0, 6], [4.5, 1, -12], [1.8, 3.2, 0.8], [4.6, 1.5, -9]], {
 'bong': {'p': [[a, 5.6, -14], [b, 5.6, -8.0]]},
 'bongbay': {'p': [[a, 4.4, -18], [b, 4.4, -12.0]]},
 'bongtu': {'p': [[a, -5.0, -9], [b, -5.0, -14.0]]},
 'man1': P(a, (5.3, -3.6), face='cam', acts=[[a, b, 'wave']])}, light='eve',
 sign={'t': 'TRẢ ĐÈN PHỐ', 'at': round(st(47) + .8, 2), 'c': '#ffd60a'})
# 48 Trong phòng khách, mẹ bảo mẹ để đèn hiên cũng để bố thấy đường về.
a, b = B(48), B(49)
shot(a, b, 'phong', [[0.15, 1.5, 5.7], [0.15, 1.05, 0.4], [0.15, 1.48, 5.3], [0.15, 1.05, 0.4], 56], {
 'bin': {'p': one(a, -0.55, 1.0), 'face': 'cam', 'look': 'mom', 'exs': [[a, 'think'], [mid(48, 2) if len(segs(48)) > 2 else mid(48), 'smile']]},
 'mom': {'p': one(a, 0.85, 0.0), 'face': 'cam', 'look': 'bin', 'acts': [[mid(48), b, 'talk']], 'ex': 'smile'}}, light='room',
 sign={'t': 'MẸ CŨNG CHỜ BỐ', 'at': round(mid(48) + .6, 2), 'c': '#ffd60a'})
# 49 Ít hôm sau, bố về thật.
a, b = B(49), B(50)
shot(a, b, 'pho', [[2.4, 1.6, 1.2], [4.8, 1.1, -5.0], [2.6, 1.58, 0.6], [4.8, 1.1, -4.6], 52], {
 'bo': {'p': [[a, 4.8, -12], [b, 4.8, -6.4]], 'faces': [[b - .4, 'cam']], 'acts': [[b - .5, b + .3, 'wave']], 'ex': 'smile'},
 'bin': {'p': [[a, 4.4, -1.0], [b, 4.4, -4.2]], 'ex': 'laugh'}}, light='day')
fx(mid(49) + .5, 'bo', 'BỐ VỀ!', 1.0, '#7dff9a')
# 50 Bố bảo từ ngoài khơi, bố đã thấy nhà mình sáng nhất.
a, b = B(50), B(51)
shot(a, b, 'phong', [[0.2, 1.6, 5.6], [0.2, 1.1, 0.2], [0.2, 1.57, 5.1], [0.2, 1.1, 0.2], 56], {
 'bo': {'p': one(a, 1.3, -0.2), 'face': 'cam', 'look': 'bin', 'acts': [[a, b, 'talk']], 'ex': 'smile'},
 'bin': P(a, (0.0, 0.9), face='cam', look='bo', ex='laugh'),
 'mom': P(a, (-1.3, -0.4), face='cam', look='bo', ex='smile')}, light='room',
 sign={'t': 'THẤY NHÀ MÌNH SÁNG NHẤT', 'at': round(mid(50) + .3, 2), 'c': '#ffd60a'})
# 51 Từ đó, chẳng ai gọi tôi là Bin Không Bóng nữa.
a, b = B(51), B(52)
shot(a, b, 'pho', [[2.6, 1.45, -1.8], [5.0, .95, -6.2], [2.8, 1.42, -2.3], [5.0, .95, -6.2], 52], {
 'bin': P(a, (4.6, -5.2), face='cam', ex='laugh', acts=[[mid(51), b, 'wave']]),
 'kid1': {'p': one(a, 5.9, -7.4), 'face': 'cam', 'look': 'bin', 'acts': [[mid(51), b, 'wave']], 'ex': 'smile'},
 'phuc': {'p': one(a, 4.3, -7.8), 'face': 'cam', 'look': 'bin', 'acts': [[mid(51), b, 'laugh']]}}, light='eve')
# 52 Ban ngày bóng tôi vẫn mờ tịt, nhưng ban đêm, nó ngồi dưới đèn hiên, cùng mẹ chờ bố.
a, b = B(52), TOT; m2 = mid(52, 2)
shot(a, m2, 'pho', cl(4.6, -5.2, .98, 2.6, -45, 1.3), {
 'bin': {'p': one(a, 4.6, -5.2), 'face': 'cam', 'exs': [[a, 'smile'], [mid(52), 'shy']]}}, light='day')
shot(m2, b, 'pho', [[3.0, 1.3, -1.6], [5.4, 1.0, -5.6], [2.7, 1.6, -0.4], [5.4, 1.1, -5.6], 50], {
 'mom': P(m2, (5.9, -6.4), face='cam', look=[0, -30], ex='smile'),
 'bong': {'p': one(m2, 4.9, -5.2), 'face': 'cam', 'acts': [[m2 - .3, b + .3, 'sit']], 'look': [0, -30], 'ex': 'smile'}}, light='night',
 sign={'t': 'CÙNG MẸ CHỜ BỐ', 'at': round(mid(52, 3) + .2, 2), 'c': '#ffd60a'})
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
music = {'soft': [[B(12), B(19)], [B(47), TOT]], 'sad': [[B(31), B(34)], [B(37), B(40)]], 'mute': [[B(39) - .2, B(40)]]}
spec = {'timeline': tl, 'end': TOT, 'keyw': 'bóng đèn|bóng|đèn hiên|đèn pha|đèn|bin|bảy|mẹ|bố|biển|phạt|vịt|bà tư', 'cast': cast, 'shots': S, 'fx': FX, 'sfx': SFX, 'music': music,
        'title': 'BIN ĐẾN RỒI', 'banner': 'CÁI BÓNG CẦM ĐÈN'}
json.dump(spec, open(sys.argv[2], 'w'), ensure_ascii=False); print('ok', len(S), 'cảnh, gần:', bad, 'cast', sorted(cast))
