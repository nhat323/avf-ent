# Tập 5 «Chấm mực». python3 spec_t5.py timeline.json spec.json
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
# ===== Tập 5 «Chấm mực» – các cảnh =====
GX, GZ = -1.3, 2.7          # ông trưởng đứng cầm sổ phạt cạnh sạp
TUX, TUZ = 1.0, 2.0          # bà Tư
BAY2 = (-0.2, 2.5)           # anh Bảy sau khi cứu sạp
BAY1 = (-3.3, 3.6)           # anh Bảy trong đám đông (trước sự cố)
HUO = (-2.6, 3.6)            # chị Hường (từ câu 26)
MOM2 = (-2.0, 5.6)           # mẹ trong chợ
BIN2 = (0.9, 3.9)            # Bin đứng cạnh anh Bảy
WIDE = [[-1.2, 2.0, 11.5], [-1.2, 1.1, 4.0], [-1.2, 1.96, 11.0], [-1.2, 1.1, 4.0], 58]
def crowd(a, ex='normal', look='ong'):
    return {'buy1': {'p': one(a, -3.0, 4.8), 'face': 'cam', 'look': look, 'ex': ex},
            'buy2': {'p': one(a, -0.1, 6.0), 'face': 'cam', 'look': look, 'ex': ex},
            'kid1': {'p': one(a, -0.4, 7.8), 'face': 'cam', 'look': look, 'ex': ex}}
def P(a, xz, **kw):
    d = {'p': one(a, *xz)}; d.update(kw); return d
# ---------- 0 Ở thị trấn này, ai hứa điều gì, trên mu bàn tay hiện một chấm mực, làm xong lời hứa thì chấm mực mới phai.
a, b = B(0), B(1)
shot(a, b, 'pho', [[1.2, 6.8, 9], [5, 1, -8], [2.0, 3.0, 2.6], [4.8, 1.3, -6.5], 50], {
 'man1': {'p': [[a, 4.6, -15], [b, 4.6, -8.2]]},
 'r': {'p': one(a, 5.7, -5.4), 'face': 'buy2', 'acts': [[a, b, 'talk']]},
 'buy2': {'p': one(a, 5.5, -3.6), 'face': 'r', 'acts': [[a, mid(0, 2), 'emote-yes'], [mid(0, 2), b, 'wave']]},
 'kid1': {'p': [[a, 4.3, -22], [b, 4.3, -14]]},
 'huong': {'p': [[a, -4.6, 2], [b, -4.6, -2.4]]}},
 sign={'t': 'HỨA = HIỆN CHẤM MỰC', 'at': round(mid(0, 2) + .3, 2)})
fx(mid(0, 2) + .8, 'buy2', 'CHẤM!', .8, '#7fd3ff')
# ---------- 1 Người hay hứa suông có bàn tay lấm tấm như bánh rắc mè.
a, b = B(1), B(2)
shot(a, b, 'pho', cl(4.8, -6.2, 1.35, 3.8, -50, 1.75), {
 'man1': {'p': one(a, 4.8, -6.2), 'face': 'cam', 'acts': [[a + .2, b, 'shy']], 'ex': 'shy'}})
fx(st(1) + .9, 'man1', 'LẤM TẤM', .8)
# ---------- 2 Cô giáo chỉ cần nhìn tay là biết đứa nào hứa làm bài mà chưa làm.
a, b = B(2), B(3)
shot(a, b, 'pho', [[2.2, 1.7, -1.4], [5.0, 1.0, -6.4], [2.5, 1.66, -2.2], [5.0, 1.0, -6.4], 52], {
 'giao': {'p': one(a, 5.9, -9.0), 'face': 'cam', 'look': 'kid2', 'acts': [[st(2) + 1.0, b, 'point']], 'ex': 'think'},
 'kid1': {'p': one(a, 4.3, -6.4), 'face': 'cam', 'look': 'giao', 'ex': 'smile'},
 'kid2': {'p': one(a, 5.3, -5.8), 'face': 'cam', 'look': 'giao', 'acts': [[st(2) + 1.3, b, 'shy']]},
 'phuc': {'p': one(a, 4.8, -7.6), 'face': 'cam', 'look': 'giao', 'ex': 'shock'}})
fx(st(2) + 1.5, 'kid2', 'CHƯA LÀM BÀI', .8, '#ff6b5b')
# ---------- 3 Thằng Phúc hứa trả cục tẩy, thế là giấu tay trong túi suốt một tuần.
a, b = B(3), B(4)
shot(a, b, 'pho', cl(4.6, -5.2, 1.0, 2.6, -45, 1.3), {
 'phuc': {'p': one(a, 4.6, -5.2), 'face': 'cam', 'acts': [[mid(3), b, 'crossarms']], 'exs': [[a, 'smile'], [mid(3), 'shy']]}},
 sign={'t': 'NỢ 1 CỤC TẨY', 'at': round(st(3) + .8, 2), 'c': '#7fd3ff'})
# ---------- 4 Ở chợ, ai hẹn mai trả nốt tiền rau, bà Tư liền ngó tay.
a, b = B(4), B(5)
shot(a, b, 'cho', [[0.6, 1.55, 7.6], [0.1, 1.1, 2.5], [0.55, 1.52, 7.0], [0.1, 1.1, 2.5], 58], {
 'tu': {'p': one(a, TUX, TUZ), 'face': 'cam', 'look': 'buy1', 'acts': [[mid(4, 2), b, 'point']], 'exs': [[a, 'smile'], [mid(4, 2), 'smug']]},
 'buy1': {'p': one(a, -0.6, 3.0), 'face': 'cam', 'look': 'tu', 'acts': [[a, mid(4, 2), 'talk'], [mid(4, 2), b, 'shy']]}})
fx(st(4) + 1.2, 'buy1', 'MAI TRẢ NỐT', .8)
# ---------- 5 Con vịt của bà cũng nghển cổ ngó, dù nó chẳng biết đếm.
a, b = B(5), B(6)
shot(a, b, 'cho', [[1.2, 1.5, 6.8], [0.4, .95, 2.6], [1.15, 1.47, 6.3], [0.4, .95, 2.6], 56], {
 'tu': {'p': one(a, TUX, TUZ), 'face': 'cam', 'look': [0, 3.2], 'acts': [[mid(5), b, 'laugh']]}},
 duck={'p': [[a, -0.1, 3.2]], 'face': 20, 'bow': round(st(5) + 1.0, 2)})
SFX.append({'t': round(mid(5) + .3, 2), 'k': 'quac'})
# ---------- 6 Riêng hai bàn tay anh Bảy đen kịt, chấm nọ chen chấm kia.
a, b = B(6), B(7)
shot(a, b, 'pho', cl(5.0, -5.0, 1.35, 3.0, -48, 1.75), {
 'bay': {'p': one(a, 5.0, -5.0), 'face': 'cam', 'acts': [[a + .2, b, 'wave']], 'ex': 'smile'}},
 sign={'t': 'ANH BẢY: ĐEN KỊT', 'at': round(st(6) + .8, 2), 'c': '#ff6b5b'})
# ---------- 7 Cả phố bảo anh hứa cho vui miệng.
a, b = B(7), B(8)
shot(a, b, 'pho', [[2.4, 1.75, -2.6], [5.0, 1.3, -7.0], [2.7, 1.72, -3.2], [5.0, 1.3, -7.0], 52], {
 'man1': {'p': one(a, 4.4, -6.0), 'face': 'cam', 'look': 'bay', 'acts': [[a, b, 'point']], 'ex': 'smug'},
 'r': {'p': one(a, 5.6, -5.6), 'face': 'cam', 'look': 'man1', 'acts': [[a, b, 'talk']]},
 'bay': {'p': one(a, 5.2, -10.0), 'face': 'cam', 'ex': 'sad'}})
# ---------- 8 Ông trưởng thị trấn vuốt ria, khoe đôi tay trắng tinh.
a, b = B(8), B(9)
shot(a, b, 'pho', [[2.3, 1.85, -1.2], [4.8, 1.35, -6.5], [2.5, 1.85, -1.8], [4.8, 1.4, -5.6], 50], {
 'ong': {'p': [[a, 4.8, -10], [mid(8), 4.8, -5.8], [b, 4.8, -5.8]], 'faces': [[mid(8), 'cam']], 'acts': [[mid(8), b, 'wave']], 'ex': 'smug'}},
 sign={'t': 'TAY TRẮNG TINH', 'at': round(mid(8) + .3, 2), 'c': '#ffffff'})
# ---------- 9 Ông bảo ông chẳng hứa với ai bao giờ, nên chẳng nợ ai cái gì.
a, b = B(9), B(10)
shot(a, b, 'pho', cl(4.8, -5.8, 1.5, 3.0, -50, 1.8), {
 'ong': {'p': one(a, 4.8, -5.8), 'face': 'cam', 'acts': [[a, mid(9), 'talk'], [mid(9), b, 'emote-no']], 'ex': 'smug'}})
# ---------- 10 Rồi ông bắt cả phố ra chợ xòe tay cho ông đếm.
a, b = B(10), B(11)
c10 = crowd(a, 'sad')
for k_, d_ in c10.items(): d_['acts'] = [[st(10) + 1.0, b + .3, 'wave']]
c10['ong'] = {'p': one(a, GX, GZ), 'face': 'cam', 'acts': [[a, b, 'point']], 'ex': 'smug'}
c10['bay'] = P(a, BAY1, face='cam', look='ong', ex='sad', acts=[[st(10) + 1.2, b + .3, 'wave']])
c10['tu'] = P(a, (TUX, TUZ), face='cam', look='ong', ex='sad')
shot(a, b, 'cho', WIDE, c10)
fx(st(10) + .6, 'ong', 'XÒE TAY!', .9, '#ff6b5b')
# ---------- 11 Tay nhiều chấm thì nộp phạt.
a, b = B(11), B(12)
shot(a, b, 'cho', cl(GX, GZ, 1.45, 3.0, 15, 1.75), {
 'ong': {'p': one(a, GX, GZ), 'face': 'cam', 'acts': [[a, b, 'point']], 'ex': 'smug'}},
 sign={'t': 'NHIỀU CHẤM = NỘP PHẠT', 'at': round(st(11) + .3, 2), 'c': '#ff6b5b'})
# ---------- 12 Còn anh Bảy, ông dọa đuổi khỏi phố ngay chiều ấy.
a, b = B(12), B(13)
shot(a, b, 'cho', [[-2.0, 1.8, 10.0], [-2.4, 1.1, 3.2], [-2.1, 1.76, 9.3], [-2.4, 1.1, 3.2], 56], {
 'ong': {'p': one(a, GX, GZ), 'face': 'bay', 'acts': [[mid(12), b, 'point']], 'ex': 'angry'},
 'bay': P(a, BAY1, face='cam', look='ong', exs=[[a, 'shock'], [mid(12) + .4, 'sad']])})
fx(mid(12) + .4, 'ong', 'ĐUỔI!', 1.1, '#ff6b5b')
# ---------- 13 Tôi là Bin, cả phố gọi tôi là Bin Chấm Mực.
a, b = B(13), B(14)
shot(a, b, 'pho', [[2.6, 1.45, -1.4], [5.0, .9, -6.5], [2.8, 1.4, -2.0], [4.9, .9, -5.6], 50], {
 'bin': {'p': [[a, 4.6, -10], [b - .4, 4.6, -5.2], [b, 4.6, -5.2]], 'face': 'cam', 'exs': [[a, 'smile'], [mid(13), 'shy']]},
 'kid1': {'p': one(a, 5.9, -8.0), 'face': 'bin', 'acts': [[mid(13), b, 'point']], 'exs': [[mid(13) + .3, 'laugh']]},
 'phuc': {'p': one(a, 6.0, -6.4), 'face': 'bin', 'acts': [[mid(13) + .2, b, 'laugh']]}},
 sign={'t': 'BIN CHẤM MỰC', 'at': round(mid(13) + .4, 2), 'c': '#7fd3ff'})
# ---------- 14 Trên tay tôi có một chấm nhỏ từ hôm bố đi biển.
a, b = B(14), B(15)
shot(a, b, 'pho', cl(4.6, -5.2, .98, 2.6, -45, 1.3), {
 'bin': {'p': one(a, 4.6, -5.2), 'face': 'cam', 'acts': [[a + .3, st(14) + 1.6, 'shy']], 'exs': [[a, 'think'], [st(14) + 1.4, 'sad']]}})
fx(st(14) + .8, 'bin', '1 CHẤM', 1.0, '#7fd3ff')
# ---------- 15 Hôm ấy, tôi hứa tối nào cũng bật đèn cửa cho tới khi bố về.
a, b = B(15), B(16)
shot(a, b, 'phong', [[0.5, 1.35, 3.2], [0.4, 1.0, 0.4], [0.48, 1.32, 2.8], [0.4, 1.0, 0.4], 50], {
 'bin': {'p': one(a, 0.4, 0.4), 'face': 'cam', 'acts': [[mid(15), mid(15) + 1.2, 'emote-yes']], 'ex': 'smile'}}, light='room',
 sign={'t': 'HỨA: BẬT ĐÈN CỬA', 'at': round(mid(15) + .4, 2), 'c': '#ffd60a'})
# ---------- 16 Nhà tôi còn một chuyện lạ.
a, b = B(16), B(17)
shot(a, b, 'phong', [[0.5, 1.3, 3.0], [0.4, 1.0, 0.4], [0.48, 1.28, 2.7], [0.4, 1.0, 0.4], 50], {
 'bin': {'p': one(a, 0.4, 0.4), 'face': 'cam', 'look': [2.0, 2.0], 'ex': 'think'}}, light='room', still=1)
fx(st(16) + .5, 'bin', '?', 1.3)
# ---------- 17 Bóng đèn cửa hễ chập chờn, sáng hôm sau lại sáng ngon lành.
a, b = B(17), B(18)
shot(a, b, 'pho', [[2.6, 1.5, -1.0], [5.2, 1.4, -5.2], [2.8, 1.5, -1.6], [5.2, 1.4, -5.2], 52], {
 'bin': {'p': one(a, 5.0, -4.6), 'face': 'cam', 'look': [6.45, -6.0], 'exs': [[a, 'sad'], [mid(17) + .3, 'shock']], 'acts': [[mid(17) + .3, mid(17) + 1.2, 'shock']]}}, light='eve',
 sign={'t': 'ĐÈN TỰ SÁNG?', 'at': round(mid(17) + .3, 2), 'c': '#ffd60a'})
# ---------- 18 Hàng rào gãy hôm trước, hôm sau đã tự lành.
a, b = B(18), B(19)
shot(a, b, 'pho', [[3.2, 1.35, -1.6], [5.6, 1.0, -5.0], [3.4, 1.33, -2.1], [5.6, 1.0, -5.0], 52], {
 'bin': {'p': one(a, 5.5, -4.6), 'face': 'cam', 'look': [7.0, -5.0], 'acts': [[mid(18), b, 'point']], 'exs': [[a, 'think'], [mid(18), 'shock']]}},
 sign={'t': 'RÀO TỰ LÀNH?', 'at': round(mid(18) + .3, 2), 'c': '#7dff9a'})
# ---------- 19 Tôi từng thức rình cả đêm, rồi ngủ gục trên ghế phòng khách.
a, b = B(19), B(20)
shot(a, b, 'phong', [[-1.6, 1.25, 0.2], [-1.6, .9, -2.55], [-1.6, 1.22, -0.1], [-1.6, .9, -2.55], 50], {
 'bin': {'p': one(a, -1.6, -2.55), 'face': 0, 'acts': [[a - .3, b + .3, 'sit']], 'exs': [[a, 'think'], [mid(19) + .3, 'close']]}}, light='roomnight')
fx(mid(19) + 1.0, 'bin', 'KHÒ... KHÒ...', .8, '#b9dcff')
# ---------- 20 Buổi chợ hôm đó, ông trưởng mở sổ phạt, gọi anh Bảy lên trước.
a, b = B(20), B(21)
c20 = crowd(a)
c20['ong'] = {'p': [[a, -2.6, 0.9], [mid(20), GX, GZ], [b, GX, GZ]], 'faces': [[mid(20), 'bay']], 'acts': [[mid(20, 2), b, 'point']], 'ex': 'smug'}
c20['bay'] = P(a, BAY1, face='cam', look='ong', exs=[[mid(20, 2) + .3, 'shock']])
c20['tu'] = P(a, (TUX, TUZ), face='cam', look='ong', ex='sad')
shot(a, b, 'cho', WIDE, c20)
fx(mid(20, 2) + .4, 'ong', 'BẢY!', 1.0, '#ff6b5b')
# ---------- 21 Đúng lúc ấy, gió quật nghiêng cả mái bạt sạp rau.
a, b = B(21), B(22)
c21 = crowd(a)
del c21['kid1']
for k_, d_ in c21.items(): d_['acts'] = [[mid(21), mid(21) + 1.0, 'shock']]; d_['look'] = [0.0, 1.0]
c21['ong'] = {'p': one(a, GX, GZ), 'face': 'cam', 'look': [0, 1], 'acts': [[mid(21), mid(21) + 1.0, 'shock']]}
c21['bay'] = P(a, BAY1, face='cam', look=[0, 1], ex='shock')
c21['tu'] = P(a, (TUX, TUZ), face='cam', look=[0, 1], acts=[[mid(21), b, 'shock']])
shot(a, b, 'cho', [[-0.8, 2.2, 9.6], [-0.4, 1.4, 1.5], [-0.8, 2.1, 9.0], [-0.4, 1.4, 1.5], 56], c21)
fx(mid(21) + .3, 'tu', 'VÙ VÙ!', 1.0, '#b9dcff'); SFX.append({'t': round(mid(21) + .2, 2), 'k': 'rip'})
# ---------- 22 Con vịt chui tọt xuống gầm, mắc chân vào sợi dây buộc sạp.
a, b = B(22), B(23)
shot(a, b, 'cho', [[0.9, 1.35, 6.0], [0.2, .7, 1.8], [0.85, 1.3, 5.5], [0.2, .7, 1.8], 54], {
 'tu': {'p': one(a, TUX, TUZ), 'face': 'cam', 'look': [0, 1.6], 'ex': 'shock'}},
 duck={'p': [[a, 0.4, 3.2], [mid(22), 0.0, 1.7], [b, 0.0, 1.7]], 'bow': round(mid(22) + .5, 2)})
SFX.append({'t': round(mid(22) + .4, 2), 'k': 'quac'}); fx(mid(22) + .6, 'tu', 'VỊT ƠI!', .9, '#ff6b5b')
# ---------- 23 Anh Bảy lao tới, vai đỡ mái bạt, tay gỡ dây, ôm vịt ra.
a, b = B(23), B(24)
shot(a, b, 'cho', [[-0.2, 1.6, 8.0], [-0.6, 1.0, 2.6], [-0.2, 1.56, 7.3], [-0.5, 1.0, 2.6], 56], {
 'bay': {'p': [[a, -3.3, 3.8], [mid(23), BAY2[0], BAY2[1] + .2], [b, BAY2[0], BAY2[1]]], 'faces': [[mid(23), 'cam']], 'acts': [[mid(23), mid(23, 3), 'pick-up'], [mid(23, 3), b, 'emote-yes']], 'exs': [[a, 'shock'], [mid(23, 3), 'smile']]},
 'tu': {'p': one(a, TUX, TUZ), 'face': 'cam', 'look': 'bay', 'ex': 'shock'}},
 duck={'p': [[a, 0.0, 1.7], [mid(23, 3), 0.0, 1.7], [b, 0.35, 2.9]]})
# ---------- 24 Bà Tư ôm con vịt, rồi chỉ một chấm trên tay anh.
a, b = B(24), B(25)
shot(a, b, 'cho', [[0.6, 1.6, 7.0], [0.4, 1.1, 2.3], [0.55, 1.57, 6.4], [0.4, 1.1, 2.3], 54], {
 'bay': P(a, BAY2, face='cam', look='tu', ex='shy'),
 'tu': {'p': one(a, TUX, TUZ), 'face': 'cam', 'look': 'bay', 'acts': [[a, mid(24), 'pick-up'], [mid(24), b, 'point']], 'exs': [[a, 'sad'], [mid(24), 'smile']]}},
 duck={'p': [[a, 0.6, 2.9]], 'face': 0})
fx(mid(24) + .4, 'tu', 'CHẤM NÀY...', .8, '#7fd3ff')
# ---------- 25 Bà bảo đó là lời anh hứa trông sạp mỗi mùa gió.
a, b = B(25), B(26)
shot(a, b, 'cho', cl(TUX, TUZ, 1.35, 3.0, 10, 1.7), {
 'tu': {'p': one(a, TUX, TUZ), 'face': 'cam', 'look': [BAY2[0], BAY2[1]], 'acts': [[a, b, 'talk']], 'ex': 'smile'}},
 sign={'t': 'HỨA TRÔNG SẠP', 'at': round(st(25) + .6, 2), 'c': '#7dff9a'})
# ---------- 26 Chị Hường chỉ một chấm khác, là lời anh hứa chằng mái nhà cho chị.
a, b = B(26), B(27)
shot(a, b, 'cho', [[-1.6, 1.65, 8.0], [-1.4, 1.1, 3.0], [-1.6, 1.62, 7.4], [-1.4, 1.1, 3.0], 56], {
 'huong': {'p': [[a, -3.6, 5.2], [a + 1.2, HUO[0], HUO[1]], [b, HUO[0], HUO[1]]], 'faces': [[a + 1.2, 'cam']], 'look': 'bay', 'acts': [[a + 1.3, mid(26), 'point'], [mid(26), b, 'talk']], 'ex': 'smile'},
 'bay': P(a, BAY2, face='cam', look='huong', ex='shy')},
 sign={'t': 'HỨA CHẰNG MÁI NHÀ', 'at': round(mid(26) + .3, 2), 'c': '#ff8fb1'})
# ---------- 27 Rồi mẹ tôi chỉ chấm sát ngón út.
a, b = B(27), B(28)
shot(a, b, 'cho', [[-1.0, 1.6, 9.4], [-1.4, 1.1, 4.2], [-1.0, 1.57, 8.8], [-1.4, 1.1, 4.2], 54], {
 'mom': {'p': [[a, -3.2, 7.6], [a + 1.0, MOM2[0], MOM2[1]], [b, MOM2[0], MOM2[1]]], 'faces': [[a + 1.0, 'cam']], 'look': 'bay', 'acts': [[a + 1.1, b, 'point']], 'ex': 'sad'},
 'bay': P(a, BAY2, face='cam', look='mom', ex='shock')})
# ---------- 28 Mẹ bảo chấm ấy hiện lên đúng hôm bố đi biển.
a, b = B(28), B(29)
shot(a, b, 'cho', cl(MOM2[0], MOM2[1], 1.35, 3.0, 10, 1.7), {
 'mom': {'p': one(a, *MOM2), 'face': 'cam', 'look': [BAY2[0], BAY2[1]], 'acts': [[a, b, 'talk']], 'exs': [[a, 'sad'], [st(28) + 1.2, 'smile']]}})
fx(st(28) + 1.0, 'mom', 'HÔM BỐ ĐI BIỂN', .8, '#7fd3ff')
# ---------- 29 Anh Bảy gãi đầu, bảo anh hứa với bố tôi trông hai mẹ con.
a, b = B(29), B(30)
shot(a, b, 'cho', cl(BAY2[0], BAY2[1], 1.4, 3.0, -8, 1.72), {
 'bay': {'p': one(a, *BAY2), 'face': 'cam', 'acts': [[a, mid(29), 'shy'], [mid(29), b, 'talk']], 'exs': [[a, 'shy'], [mid(29), 'smile']]}},
 sign={'t': 'HỨA VỚI BỐ BIN', 'at': round(mid(29) + .4, 2), 'c': '#ffd60a'})
# ---------- 30 Hóa ra người thay bóng đèn, người sửa hàng rào, là anh.
a, b = B(30), B(31)
m30 = mid(30)
shot(a, m30, 'pho', [[2.8, 1.5, -1.2], [5.6, 1.3, -5.0], [3.0, 1.48, -1.7], [5.6, 1.3, -5.0], 52], {
 'bay': {'p': one(a, 5.9, -5.6), 'face': 'cam', 'look': [6.45, -6.0], 'acts': [[a + .2, m30 + .3, 'point']], 'ex': 'smile'}}, light='eve')
shot(m30, b, 'pho', [[3.2, 1.4, -1.4], [5.6, 1.0, -4.8], [3.4, 1.38, -1.9], [5.6, 1.0, -4.8], 52], {
 'bay': {'p': one(m30, 6.0, -4.9), 'face': 'cam', 'look': [7.0, -5.0], 'acts': [[m30, b, 'pick-up']], 'ex': 'smile'}}, light='eve',
 sign={'t': 'LÀ ANH BẢY!', 'at': round(mid(30, 2) + .3, 2), 'c': '#ffd60a'})
# ---------- 31 Những lời hứa trông nom thì chẳng bao giờ xong, nên mực chẳng phai.
a, b = B(31), B(32)
shot(a, b, 'cho', cl(BAY2[0], BAY2[1], 1.4, 3.2, 12, 1.72), {
 'bay': {'p': one(a, *BAY2), 'face': 'cam', 'acts': [[mid(31), b, 'wave']], 'ex': 'smile'}})
fx(mid(31) + .4, 'bay', 'CHẲNG PHAI', .9, '#7fd3ff')
# ---------- 32 Ông trưởng vẫn cầm bút, định ghi tên anh vào sổ phạt.
a, b = B(32), B(33)
shot(a, b, 'cho', cl(GX, GZ, 1.45, 3.0, -15, 1.75), {
 'ong': {'p': one(a, GX, GZ), 'face': 'cam', 'look': [BAY2[0], BAY2[1]], 'acts': [[a, mid(32), 'crossarms'], [mid(32), b, 'point']], 'ex': 'smug'}})
fx(mid(32) + .4, 'ong', 'GHI TÊN!', .9, '#ff6b5b')
# ---------- 33 Tôi bước lên, đặt tay mình cạnh tay anh Bảy.
a, b = B(33), B(34)
shot(a, b, 'cho', [[0.2, 1.5, 8.0], [-0.1, 1.0, 3.1], [0.2, 1.47, 7.3], [-0.1, 1.0, 3.1], 54], {
 'bin': {'p': [[a, 1.6, 5.8], [mid(33), BIN2[0], BIN2[1]], [b, BIN2[0], BIN2[1]]], 'faces': [[mid(33), 'cam']], 'look': 'bay', 'acts': [[mid(33) + .2, b, 'wave']], 'ex': 'smile'},
 'bay': P(a, BAY2, face='cam', look='bin', exs=[[a, 'sad'], [mid(33) + .4, 'smile']], acts=[[mid(33) + .4, b, 'wave']])})
# ---------- 34 Tôi hỏi ông dám hứa bỏ phạt không, nếu tôi chứng minh được chấm mực chẳng phải thất hứa.
a, b = B(34), B(35)
shot(a, b, 'cho', cl(BIN2[0], BIN2[1], 1.0, 2.6, 20, 1.25), {
 'bin': {'p': one(a, *BIN2), 'face': 'cam', 'look': [GX, GZ], 'acts': [[a, mid(34), 'point'], [mid(34), b, 'hipsangry']], 'ex': 'angry'}})
fx(st(34) + .8, 'bin', 'ÔNG DÁM HỨA?', .9, '#7fd3ff')
# ---------- 35 Ông cười khẩy, gật đầu hứa luôn.
a, b = B(35), B(36)
shot(a, b, 'cho', cl(GX, GZ, 1.45, 3.0, 15, 1.75), {
 'ong': {'p': one(a, GX, GZ), 'face': 'cam', 'look': [BIN2[0], BIN2[1]], 'acts': [[a, mid(35), 'laugh'], [mid(35), b, 'emote-yes']], 'ex': 'smug'}})
fx(mid(35) + .3, 'ong', 'HỨA!', 1.0, '#ff6b5b')
# ---------- 36 Một chấm mực hiện ra trên bàn tay trắng tinh của ông.
a, b = B(36), B(37)
shot(a, b, 'cho', cl(GX, GZ, 1.5, 2.6, 0, 1.75), {
 'ong': {'p': one(a, GX, GZ), 'face': 'cam', 'acts': [[st(36) + .8, st(36) + 1.9, 'shock']], 'exs': [[a, 'smug'], [st(36) + .8, 'shock']]}})
fx(st(36) + .9, 'ong', 'CHẤM ĐẦU TIÊN', 1.0, '#7fd3ff'); SFX.append({'t': round(st(36) + .8, 2), 'k': 'tach'})
# ---------- 37 Cả chợ ồ lên.
a, b = B(37), B(38)
c37 = crowd(a, 'shock')
for k_, d_ in c37.items(): d_['acts'] = [[a + .1, b, 'shock']]
c37['ong'] = P(a, (GX, GZ), face='cam', ex='shock')
c37['bay'] = P(a, BAY2, face='cam', look='ong', ex='shock')
c37['bin'] = P(a, BIN2, face='cam', look='ong', ex='smile')
c37['tu'] = P(a, (TUX, TUZ), face='cam', look='ong', acts=[[a + .1, b, 'laugh']])
c37['huong'] = P(a, HUO, face='cam', look='ong', acts=[[a + .1, b, 'shock']])
c37['mom'] = P(a, MOM2, face='cam', look='ong', ex='shock')
shot(a, b, 'cho', WIDE, c37, still=1)
fx(st(37) + .2, 'buy2', 'Ồ!', 1.0)
# ---------- 38 Tôi hỏi mẹ, tối qua đèn cửa nhà mình có sáng không.
a, b = B(38), B(39)
shot(a, b, 'cho', cl(BIN2[0], BIN2[1], 1.0, 2.8, -25, 1.25), {
 'bin': {'p': one(a, *BIN2), 'face': 'cam', 'look': [MOM2[0], MOM2[1]], 'acts': [[mid(38), b, 'talk']], 'ex': 'smile'}})
# ---------- 39 Mẹ gật đầu.
a, b = B(39), B(40)
shot(a, b, 'cho', cl(MOM2[0], MOM2[1], 1.35, 2.8, 10, 1.7), {
 'mom': {'p': one(a, *MOM2), 'face': 'cam', 'look': [BIN2[0], BIN2[1]], 'acts': [[a, b, 'emote-yes']], 'ex': 'smile'}})
# ---------- 40 Bố chưa về, nhưng tôi chưa bỏ tối nào.
a, b = B(40), B(41)
shot(a, b, 'cho', cl(BIN2[0], BIN2[1], 1.0, 2.6, 15, 1.25), {
 'bin': {'p': one(a, *BIN2), 'face': 'cam', 'acts': [[mid(40), b, 'wave']], 'exs': [[a, 'sad'], [mid(40), 'smile']]}},
 sign={'t': 'CHƯA BỎ TỐI NÀO', 'at': round(mid(40) + .3, 2), 'c': '#ffd60a'})
# ---------- 41 Bà Tư giơ tay, chị Hường giơ tay, rồi cả chợ cùng giơ tay.
a, b = B(41), B(42); m1, m2 = mid(41), mid(41, 2)
c41 = crowd(a, 'smile'); del c41['kid1']
for k_, d_ in c41.items(): d_['acts'] = [[m2 + .1, b + .3, 'wave']]
c41['tu'] = P(a, (TUX, TUZ), face='cam', ex='smile', acts=[[a + .2, b + .3, 'wave']])
c41['huong'] = P(a, HUO, face='cam', ex='smile', acts=[[m1 + .1, b + .3, 'wave']])
c41['mom'] = P(a, MOM2, face='cam', ex='smile', acts=[[m2, b + .3, 'wave']])
c41['bay'] = P(a, BAY2, face='cam', look='bin', ex='shy')
c41['bin'] = P(a, BIN2, face='cam', ex='laugh', acts=[[a, b + .3, 'wave']])
c41['ong'] = P(a, (GX, GZ), face='cam', ex='shock')
shot(a, b, 'cho', WIDE, c41)
# ---------- 42 Chấm nào cũng là một lời hứa người ta vẫn đang giữ.
a, b = B(42), B(43)
c42 = crowd(a, 'smile', 'cam'); del c42['kid1']
for k_, d_ in c42.items(): d_['acts'] = [[a - .3, b, 'wave']]
c42['tu'] = P(a, (TUX, TUZ), face='cam', ex='laugh', acts=[[a - .3, b, 'wave']])
c42['huong'] = P(a, HUO, face='cam', ex='smile', acts=[[a - .3, b, 'wave']])
c42['mom'] = P(a, MOM2, face='cam', ex='smile', acts=[[a - .3, b, 'wave']])
c42['bay'] = P(a, BAY2, face='cam', ex='smile')
c42['bin'] = P(a, BIN2, face='cam', ex='laugh', acts=[[a - .3, b, 'wave']])
c42['ong'] = P(a, (GX, GZ), face='cam', ex='sad')
shot(a, b, 'cho', [[-0.8, 2.1, 11.8], [-0.8, 1.15, 4.0], [-0.8, 2.05, 11.2], [-0.8, 1.15, 4.0], 58], c42,
 sign={'t': 'LỜI HỨA ĐANG GIỮ', 'at': round(st(42) + .5, 2), 'c': '#ffd60a'})
# ---------- 43 Ông trưởng nhìn tay mình, rồi lặng lẽ gấp sổ phạt lại.
a, b = B(43), B(44)
shot(a, b, 'cho', cl(GX, GZ, 1.45, 2.8, 10, 1.72), {
 'ong': {'p': one(a, GX, GZ), 'face': 'cam', 'exs': [[a, 'think'], [mid(43), 'sad']]}})
# ---------- 44 Chấm mực của ông nhạt dần trước mắt cả chợ.
a, b = B(44), B(45)
shot(a, b, 'cho', cl(GX, GZ, 1.5, 2.6, -10, 1.72), {
 'ong': {'p': one(a, GX, GZ), 'face': 'cam', 'exs': [[a, 'shock'], [st(44) + 1.2, 'normal']]}}, still=1,
 sign={'t': 'PHAI DẦN...', 'at': round(st(44) + .6, 2), 'c': '#b9dcff'})
# ---------- 45 Lần đầu tiên, ông trông như tiếc một chấm mực.
a, b = B(45), B(46)
shot(a, b, 'cho', cl(GX, GZ, 1.45, 3.1, 0, 1.72), {
 'ong': {'p': one(a, GX, GZ), 'face': 'cam', 'acts': [[mid(45), b, 'emote-no']], 'exs': [[a, 'sad'], [mid(45) + .6, 'smile']]}})
# ---------- 46 Thằng Phúc rút tay khỏi túi, dúi cục tẩy cho tôi.
a, b = B(46), B(47)
shot(a, b, 'cho', [[1.9, 1.3, 8.0], [1.6, .9, 4.2], [1.85, 1.28, 7.5], [1.6, .9, 4.2], 56], {
 'bin': P(a, BIN2, face='cam', look='phuc', exs=[[a, 'smile'], [mid(46) + .5, 'laugh']]),
 'phuc': {'p': [[a, 3.0, 6.0], [mid(46), 2.2, 4.6], [b, 2.2, 4.6]], 'faces': [[mid(46), 'cam']], 'look': 'bin', 'acts': [[mid(46), b, 'wave']], 'ex': 'shy'}})
fx(mid(46) + .5, 'phuc', 'TRẢ TẨY', .8, '#7dff9a')
# ---------- 47 Tối đó, mẹ kéo ghế cho anh Bảy ngồi trong phòng khách.
a, b = B(47), B(48); sd = mid(47) + 1.0
shot(a, b, 'phong', [[-0.5, 1.5, 5.0], [1.8, .95, 0.6], [-0.3, 1.47, 4.5], [1.8, .95, 0.6], 56], {
 'mom': {'p': one(a, 1.0, 0.0), 'face': 'cam', 'look': 'bay', 'acts': [[a, sd, 'wave']], 'ex': 'smile'},
 'bay': {'p': one(a, 2.6, 1.0), 'face': -65, 'acts': [[a - .3, b + .3, 'sit']], 'look': 'mom', 'exs': [[a, 'shy'], [sd, 'smile']]}}, light='room')
# ---------- 48 Tôi vẫn bật đèn cửa như mọi tối.
a, b = B(48), B(49)
shot(a, b, 'pho', cl(5.4, -5.0, 1.0, 2.7, -55, 1.25), {
 'bin': {'p': one(a, 5.4, -5.0), 'face': 'cam', 'acts': [[a + .3, b, 'point']], 'ex': 'smile'}}, light='eve')
# ---------- 49 Còn chấm mực trên tay tôi thì cứ ở đó, đợi bố về cùng tôi.
a, b = B(49), TOT
shot(a, b, 'pho', [[3.4, 1.3, -2.8], [4.6, 1.0, -5.2], [3.0, 1.55, -1.2], [4.6, 1.05, -5.2], 50], {
 'bin': {'p': one(a, 4.6, -5.2), 'face': 'cam', 'acts': [[a, mid(49), 'shy']], 'exs': [[a, 'shy'], [mid(49) + .4, 'smile']]}}, light='eve',
 sign={'t': 'ĐỢI BỐ VỀ', 'at': round(mid(49) + .4, 2), 'c': '#ffd60a'})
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
music = {'soft': [[B(14), B(20)], [B(27), B(32)], [B(46), TOT]], 'sad': [[B(43), B(46)]], 'mute': [[B(37) - .2, B(38)]]}
spec = {'timeline': tl, 'end': TOT, 'keyw': 'hứa|chấm mực|chấm|bin|bảy|mẹ|bố|đèn|vịt|sổ phạt|tẩy', 'cast': cast, 'shots': S, 'fx': FX, 'sfx': SFX, 'music': music,
        'title': 'BIN ĐẾN RỒI', 'banner': 'CHẤM MỰC'}
json.dump(spec, open(sys.argv[2], 'w'), ensure_ascii=False); print('ok', len(S), 'cảnh, gần:', bad, 'cast', sorted(cast))
