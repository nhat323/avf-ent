# Tập 3 «Một trăm lượt khóc». python3 spec_t3.py timeline.json spec.json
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
# ---------- 0 Ở thị trấn này, mỗi người chỉ được khóc đúng một trăm lần.
a, b = B(0), B(1)
shot(a, b, 'pho', [[1.2, 6.8, 9], [5, 1, -8], [2.0, 3.0, 2.6], [4.8, 1.3, -6.5], 50], {
 'man1': {'p': [[a, 4.6, -15], [b, 4.6, -8.2]]},
 'r': {'p': one(a, 5.7, -5.4), 'face': 'buy2', 'acts': [[a, b, 'talk']]},
 'buy2': {'p': one(a, 5.5, -3.6), 'face': 'r', 'acts': [[a, b, 'emote-yes']]},
 'kid1': {'p': [[a, 4.3, -22], [b, 4.3, -14]]},
 'huong': {'p': [[a, -4.6, 2], [b, -4.6, -2.4]]}},
 sign={'t': '100 LẦN KHÓC', 'at': round(st(0) + 1.3, 2)})
# ---------- 1 Số lượt còn lại hiện mờ trên mu bàn tay.
a, b = B(1), B(2)
shot(a, b, 'pho', cl(4.6, -8.2, 1.35, 3.0), {
 'man1': {'p': one(a, 4.6, -8.2), 'face': 'cam', 'acts': [[a + .2, b, 'holding-right']], 'looks': [[a, 'cam'], [a + .5, [3.6, -7.2]]], 'ex': 'think'},
 'r': {'p': one(a, 6.0, -12.5), 'face': 'man1'}})
fx(st(1) + .9, 'man1', '100')
# ---------- 2 Đứa nào vấp ngã ngoài phố cũng nhăn mặt, mím môi.
a, b = B(2), B(3); k = st(2) + 1.1
shot(a, b, 'pho', [[2.4, 1.45, -4.6], [4.6, .85, -9.5], [2.6, 1.4, -5.4], [4.7, .85, -9.6], 50], {
 'kid1': {'p': [[a, 4.6, -15.5], [k, 4.6, -9.6], [b, 4.6, -9.6]], 'face': 'cam', 'acts': [[k - .05, k + .6, 'shock']], 'exs': [[a, 'smile'], [k + .55, 'angry']]},
 'kid2': {'p': one(a, 5.9, -11.2), 'face': 'kid1', 'look': 'kid1', 'exs': [[a, 'normal'], [k, 'shock'], [k + .7, 'angry']]}})
# ---------- 3 Nhìn cứ như cả đám vừa cắn phải chanh.
a, b = B(3), B(4)
shot(a, b, 'pho', [[2.3, 1.3, -6.1], [5.05, .9, -9.1], [2.55, 1.28, -6.7], [5.05, .9, -9.1], 50], {
 'kid1': {'p': one(a, 4.6, -9.6), 'face': 'cam', 'ex': 'close'},
 'kid2': {'p': one(a, 5.5, -8.6), 'face': 'cam', 'ex': 'angry', 'acts': [[a, b, 'crossarms']]}})
# ---------- 4 Bà Tư bán rau đeo kính bơi mỗi lần thái hành.
a, b = B(4), B(5)
shot(a, b, 'cho', [[1.4, 1.62, 5.2], [0.9, 1.2, 2.0], [1.25, 1.58, 4.5], [0.9, 1.2, 2.0], 52], {
 'tu': {'p': one(a, 1.0, 2.0), 'face': 'cam', 'acts': [[a, b, 'interact-right']], 'ex': 'close'},
 'buy1': {'p': [[a, -3.5, 7], [b, -3.0, 4.4]]}},
 sign={'t': 'THÁI HÀNH: ĐEO KÍNH BƠI', 'at': round(st(4) + .4, 2)})
fx(st(4) + 1.2, 'tu', 'CAY!', .9)
# ---------- 5 Khách hỏi giá, bà ngẩng lên như vừa lặn dưới rổ cải.
a, b = B(5), B(6); m = mid(5)
shot(a, b, 'cho', [[2.0, 1.62, 7.4], [0.3, 1.15, 2.4], [1.9, 1.6, 6.8], [0.3, 1.15, 2.4], 55], {
 'tu': {'p': one(a, 1.0, 2.0), 'face': 'buy1', 'acts': [[a, m, 'interact-right']], 'looks': [[a, None], [m, 'buy1']], 'exs': [[a, 'close'], [m, 'shock'], [m + .9, 'smile']]},
 'buy1': {'p': one(a, -.4, 2.8), 'face': 'tu', 'acts': [[a, m + .2, 'talk']], 'exs': [[m + .3, 'shock'], [m + 1.0, 'laugh']]}})
# ---------- 6 Đám cưới chị Hường và anh Bảy, cả họ ôm nhau khóc.
a, b = B(6), B(7)
shot(a, b, 'pho', [[1.4, 2.6, 2.6], [5.0, 1.1, -4.6], [1.8, 2.2, 1.0], [5.0, 1.1, -4.8], 50], {
 'huong': {'p': one(a, 4.5, -3.6), 'face': 'cam', 'look': 'bay', 'ex': 'cry'},
 'bay': {'p': one(a, 5.5, -3.05), 'face': 'cam', 'look': 'huong', 'ex': 'cry'},
 'man1': {'p': one(a, 4.4, -7.2), 'face': 'cam', 'look': 'r', 'ex': 'cry'},
 'r': {'p': one(a, 5.5, -6.4), 'face': 'cam', 'look': 'man1', 'ex': 'cry'},
 'buy2': {'p': one(a, 5.8, -10.0), 'face': 'cam', 'look': 'kid1', 'ex': 'cry'},
 'kid1': {'p': one(a, 4.8, -10.5), 'face': 'cam', 'look': 'buy2', 'ex': 'cry'}},
 sign={'t': 'ĐÁM CƯỚI', 'at': round(st(6) + .2, 2), 'c': '#ff8fb1'})
# ---------- 7 Họ ôm từng cặp, vì khóc cùng nhau thì mỗi người chỉ mất nửa lượt.
a, b = B(7), B(8)
shot(a, b, 'pho', [[2.4, 1.75, -3.0], [4.95, 1.3, -6.8], [2.7, 1.72, -3.7], [4.95, 1.3, -6.8], 50], {
 'man1': {'p': one(a, 4.4, -7.2), 'face': 'cam', 'look': 'r', 'ex': 'cry'},
 'r': {'p': one(a, 5.5, -6.4), 'face': 'cam', 'look': 'man1', 'ex': 'cry'}},
 sign={'t': 'KHÓC CÙNG = NỬA LƯỢT', 'at': round(mid(7) + .2, 2)})
fx(st(7) + 2.0, 'man1', '-0,5', .85); fx(st(7) + 2.3, 'r', '-0,5', .85)
# ---------- 8 Ai hết lượt thì chẳng rơi nước mắt nữa, chỉ biết cười.
a, b = B(8), B(9)
shot(a, b, 'pho', cl(5.0, -1.0, 1.3, 3.0), {
 'r': {'p': one(a, 5.0, -1.0), 'face': 'cam', 'acts': [[mid(8) - .2, b, 'laugh']], 'exs': [[a, 'smile']]},
 'buy2': {'p': [[a, 5.8, -9], [b, 5.8, -5.6]]}})
fx(st(8) + .9, 'r', '0', 1.1)
# ---------- 9 Nên người già trong thị trấn cười nhiều lắm.
a, b = B(9), B(10)
shot(a, b, 'pho', [[2.0, 1.7, 2.4], [5.2, 1.25, -1.1], [2.3, 1.68, 1.7], [5.2, 1.2, -1.1], 50], {
 'r': {'p': one(a, 4.8, -1.6), 'face': 'cam', 'look': 'tu', 'acts': [[a, b, 'laugh']]},
 'tu': {'p': one(a, 5.6, -0.6), 'face': 'cam', 'look': 'r', 'acts': [[a + .3, b, 'laugh']]}})
# ---------- 10 Ông trưởng thị trấn hay giơ mu bàn tay lên khoe.
a, b = B(10), B(11)
shot(a, b, 'pho', [[2.3, 1.85, -1.2], [4.8, 1.35, -6.5], [2.5, 1.85, -1.8], [4.8, 1.4, -5.6], 50], {
 'ong': {'p': [[a, 4.8, -11], [b - .5, 4.8, -5.6], [b, 4.8, -5.6]], 'face': 'cam', 'acts': [[st(10) + .9, b, 'wave']], 'ex': 'smug'},
 'man1': {'p': one(a, 6.0, -8.6), 'face': 'ong', 'look': 'ong'}})
# ---------- 11 Số một trăm của ông vẫn còn nguyên.
a, b = B(11), B(12)
shot(a, b, 'pho', cl(4.8, -5.6, 1.45, 3.0, -45), {
 'ong': {'p': one(a, 4.8, -5.6), 'face': 'cam', 'acts': [[a, b, 'holding-right']], 'ex': 'smug'}})
fx(st(11) + .3, 'ong', '100', 1.3)
# ---------- 12 Ai còn nhiều lượt nhất thì được đứng gần ông nhất.
a, b = B(12), B(13)
shot(a, b, 'pho', [[1.5, 2.3, 0.4], [5.0, 1.1, -6.8], [1.9, 2.1, -0.8], [5.0, 1.1, -6.6], 50], {
 'ong': {'p': one(a, 4.6, -5.4), 'face': 'cam', 'ex': 'smug', 'acts': [[a, b, 'crossarms']]},
 'man1': {'p': one(a, 5.9, -4.8), 'face': 'cam', 'ex': 'smile', 'acts': [[a, b, 'holding-right']]},
 'buy2': {'p': one(a, 5.7, -7.6), 'face': 'cam', 'ex': 'normal'},
 'kid1': {'p': one(a, 5.0, -10.5), 'face': 'ong', 'ex': 'sad'}})
# ---------- 13 Ông bảo khóc là yếu.
a, b = B(13), B(14)
shot(a, b, 'pho', cl(4.6, -5.4, 1.45, 2.8, -40), {
 'ong': {'p': one(a, 4.6, -5.4), 'face': 'cam', 'acts': [[a, b, 'point']], 'exs': [[a, 'talk'], [st(13) + .5, 'smug']]}})
# ---------- 14 Rồi ông ra lệnh, ai khóc giữa chợ thì nộp một bao gạo.
a, b = B(14), B(15)
shot(a, b, 'cho', [[-2.1, 1.9, 10.4], [-3.2, 1.3, 4.8], [-2.4, 1.8, 9.2], [-3.2, 1.3, 4.8], 52], {
 'ong': {'p': one(a, -3.4, 4.8), 'face': 'cam', 'acts': [[a, mid(14), 'talk'], [mid(14), b, 'point']]},
 'buy1': {'p': one(a, -5.0, 6.6), 'face': 'ong', 'ex': 'shock', 'look': 'ong'},
 'tu': {'p': one(a, 1.0, 2.0), 'face': 'ong', 'ex': 'sad'}},
 sign={'t': 'KHÓC = NỘP 1 BAO GẠO', 'at': round(mid(14) + .3, 2), 'c': '#ff6b5b'})
# ---------- 15 Còn tôi là Bin, tụi nó gọi tôi là Bin Mít Ướt.
a, b = B(15), B(16)
shot(a, b, 'pho', [[2.6, 1.45, -1.4], [5.0, .9, -6.5], [2.8, 1.4, -2.0], [4.9, .9, -5.6], 50], {
 'bin': {'p': [[a, 4.6, -10], [b - .4, 4.6, -5.2], [b, 4.6, -5.2]], 'face': 'cam', 'exs': [[a, 'normal'], [mid(15), 'shy']]},
 'kid1': {'p': one(a, 5.9, -8.0), 'face': 'bin', 'acts': [[mid(15), b, 'point']], 'exs': [[mid(15) + .3, 'laugh']]},
 'phuc': {'p': one(a, 6.0, -6.4), 'face': 'bin', 'acts': [[mid(15) + .2, b, 'laugh']]}},
 sign={'t': 'BIN MÍT ƯỚT', 'at': round(mid(15) + .4, 2), 'c': '#7fd3ff'})
# ---------- 16 Mới mười tuổi, tôi đã khóc chín mươi ba lần.
a, b = B(16), B(17)
shot(a, b, 'pho', cl(4.6, -5.2, .98, 2.6, -45, 1.3), {
 'bin': {'p': one(a, 4.6, -5.2), 'face': 'cam', 'acts': [[mid(16), b, 'shy']], 'ex': 'sad'}})
fx(mid(16) + 1.0, 'bin', '93', 1.2, '#7fd3ff')
# ---------- 17 Tay tôi còn đúng bảy lượt.
a, b = B(17), B(18)
shot(a, b, 'pho', cl(4.6, -5.2, 1.0, 2.4, -25, 1.25), {
 'bin': {'p': one(a, 4.6, -5.2), 'face': 'cam', 'acts': [[a, b, 'holding-right']], 'ex': 'sad', 'looks': [[a, 'cam'], [a + .4, [3.8, -4.4]]]}})
fx(st(17) + .5, 'bin', '7', 1.4)
# ---------- 18 Xem phim buồn tôi khóc, thua bi tôi cũng khóc.
a, b = B(18), B(19); m = mid(18)
shot(a, m, 'phong', [[-0.9, 1.3, 0.9], [-1.6, .8, -2.55], [-1.1, 1.25, 0.3], [-1.6, .8, -2.55], 50], {
 'bin': {'p': one(a, -1.6, -2.55), 'face': 0, 'acts': [[a, m + .3, 'sit']], 'looks': [[a, [4.4, -1.3]]], 'ex': 'cry'}})
shot(m, b, 'pho', [[2.8, 1.4, -2.2], [5.2, .85, -5.5], [3.0, 1.38, -2.8], [5.2, .85, -5.5], 50], {
 'bin': {'p': one(m, 4.6, -5.2), 'face': 'cam', 'ex': 'cry', 'acts': [[m, b, 'shy']]},
 'kid1': {'p': one(m, 5.8, -5.9), 'face': 'bin', 'acts': [[m + .2, b, 'laugh']]}})
# ---------- 19 Tay mẹ tôi thì hiện số không từ lâu.
a, b = B(19), B(20)
shot(a, b, 'phong', [[0.9, 1.65, 4.0], [0.4, 1.3, 0.6], [0.8, 1.62, 3.3], [0.4, 1.3, 0.6], 50], {
 'mom': {'p': one(a, 0.4, 0.6), 'face': 'cam', 'acts': [[a, b, 'holding-right']], 'ex': 'smile'}})
fx(st(19) + .8, 'mom', '0', 1.3)
# ---------- 20 Có hôm mẹ ngồi im trong phòng khách, mắt đỏ hoe.
a, b = B(20), B(21)
shot(a, b, 'phong', [[-0.4, 1.55, 2.6], [-1.6, .95, -2.55], [-0.7, 1.45, 1.4], [-1.6, .95, -2.55], 50], {
 'mom': {'p': one(a, -1.6, -2.55), 'face': 0, 'acts': [[a, b + .3, 'sit']], 'ex': 'sad'}}, light='roomnight')
# ---------- 21 Tôi hỏi, mẹ chẳng khóc, chỉ cười.
a, b = B(21), B(22)
shot(a, b, 'phong', [[-1.2, 1.5, 3.2], [-0.7, .9, -1.5], [-1.1, 1.48, 2.7], [-0.7, .9, -1.5], 50], {
 'mom': {'p': one(a, -1.6, -2.55), 'face': 0, 'acts': [[a, b + .3, 'sit']], 'look': 'bin', 'exs': [[a, 'sad'], [mid(21) + .2, 'smile']]},
 'bin': {'p': [[a, 1.4, -0.2], [a + 1.0, 0.0, -0.6], [b, 0.0, -0.6]], 'faces': [[a + 1.0, 'cam']], 'look': 'mom', 'acts': [[a + 1.2, mid(21), 'talk']], 'exs': [[a, 'think']]}}, light='roomnight')
# ---------- 22 Mẹ bảo mẹ tiêu hết lượt khóc rồi, giờ chỉ còn lượt cười.
a, b = B(22), B(23)
shot(a, b, 'phong', [[-1.3, 1.45, 1.1], [-1.6, 1.05, -2.55], [-1.4, 1.42, 0.6], [-1.6, 1.05, -2.55], 50], {
 'mom': {'p': one(a, -1.6, -2.55), 'face': 0, 'acts': [[a, b + .3, 'sit']], 'look': 'cam', 'exs': [[a, 'talk'], [mid(22), 'smile'], [st(22) + 2.0, 'laugh']]}}, light='roomnight')
# ---------- 23 Trưa đó, con vịt của bà Tư biến mất.
a, b = B(23), B(24)
shot(a, b, 'cho', [[1.6, 1.62, 5.9], [0.9, 1.25, 2.0], [1.45, 1.6, 5.2], [0.9, 1.25, 2.0], 52], {
 'tu': {'p': one(a, 1.0, 2.0), 'face': 'cam', 'acts': [[mid(23), b, 'shock']], 'looks': [[a, [-1, 5]], [mid(23) + .3, [3, 5]], [mid(23) + .9, 'cam']], 'exs': [[a, 'think']]}},
 sign={'t': 'VỊT ĐÂU RỒI?', 'at': round(mid(23) + .2, 2)})
# ---------- 24 Tôi gọi nó sau từng sạp, khản cả giọng.
a, b = B(24), B(25)
shot(a, b, 'cho', [[-1.2, 1.5, 10.2], [-3.8, .9, 5.4], [-1.5, 1.45, 9.4], [-4.0, .9, 5.2], 52], {
 'bin': {'p': [[a, -4.6, 5.0], [b, -3.0, 7.4]], 'acts': [[a + .3, b, 'talk']], 'looks': [[a, [-7, 7]], [mid(24), [-1, 9]]]},
 'buy2': {'p': one(a, -6.2, 2.6), 'face': 'bin', 'look': 'bin'}})
# ---------- 25 Thấy một chiếc lông trắng dưới rổ rau, tôi bật khóc giữa chợ.
a, b = B(25), B(26); m = mid(25)
shot(a, m, 'cho', [[0.6, 1.0, 5.0], [-0.4, .55, 2.4], [0.5, 1.0, 4.6], [-0.4, .55, 2.4], 55], {
 'bin': {'p': one(a, -0.4, 2.8), 'face': 'cam', 'acts': [[a, m + .2, 'pick-up']], 'ex': 'shock'}})
shot(m, b, 'cho', cl(-0.4, 2.8, .98, 2.5, 15, 1.25), {
 'bin': {'p': one(m, -0.4, 2.8), 'face': 'cam', 'ex': 'cry', 'acts': [[m, b, 'shy']]}})
# ---------- 26 Số trên tay tôi tụt xuống còn sáu.
a, b = B(26), B(27)
shot(a, b, 'cho', cl(-0.4, 2.8, 1.0, 2.3, -10, 1.2), {
 'bin': {'p': one(a, -0.4, 2.8), 'face': 'cam', 'ex': 'cry', 'acts': [[a, b, 'holding-right']]}})
fx(st(26) + 1.0, 'bin', 'CÒN 6', 1.1, '#7fd3ff')
# ---------- 27 Ông trưởng gõ lên mặt sạp cho cả chợ quay lại.
a, b = B(27), B(28); g = st(27) + .6
shot(a, b, 'cho', [[-3.6, 1.7, 6.2], [-0.6, 1.1, 2.0], [-3.3, 1.67, 5.8], [-0.6, 1.1, 2.0], 52], {
 'ong': {'p': [[a, -2.6, 5.2], [g - .2, -0.2, 2.4], [b, -0.2, 2.4]], 'faces': [[g - .2, 235]], 'acts': [[g, g + 1.0, 'attack-melee-right']], 'ex': 'angry'},
 'tu': {'p': one(a, 1.0, 2.0), 'face': 'ong', 'exs': [[g + .1, 'shock']], 'look': 'ong'},
 'bin': {'p': one(a, -0.2, 5.4), 'face': 'ong', 'ex': 'cry'},
 'buy1': {'p': one(a, -4.6, 6.2), 'face': 0, 'faces': [[g + .3, 'ong']], 'exs': [[g + .3, 'shock']]},
 'buy2': {'p': one(a, 3.4, 6.4), 'face': 90, 'faces': [[g + .5, 'ong']], 'exs': [[g + .5, 'shock']]}})
SFX.append({'t': round(g + .35, 2), 'k': 'tach'})
# ---------- 28 Ông nói to, nhà thằng Bin phải nộp một bao gạo.
a, b = B(28), B(29)
shot(a, b, 'cho', [[-0.45, 1.65, 8.6], [-0.45, 1.1, 2.9], [-0.45, 1.62, 7.9], [-0.45, 1.1, 2.9], 50], {
 'ong': {'p': one(a, -1.25, 2.4), 'face': 'cam', 'look': 'bin', 'acts': [[a, mid(28), 'talk'], [mid(28), b, 'point']], 'ex': 'angry'},
 'bin': {'p': one(a, 0.35, 3.5), 'face': 'cam', 'look': 'ong', 'ex': 'cry', 'acts': [[a, b, 'shy']]}},
 sign={'t': 'PHẠT 1 BAO GẠO', 'at': round(mid(28) + .3, 2), 'c': '#ff6b5b'})
# ---------- 29 Chiều đó, mẹ lặng lẽ mang gạo ra chợ.
a, b = B(29), B(30)
shot(a, b, 'cho', [[0.6, 1.75, 10.6], [-3.2, 1.15, 6.8], [0.4, 1.72, 9.8], [-1.4, 1.15, 4.0], 50], {
 'mom': {'p': [[a, -3.6, 7.6], [b - .2, -1.2, 3.6], [b, -1.2, 3.6]], 'acts': [[a, b, 'holding-both']], 'ex': 'sad'},
 'tu': {'p': one(a, 1.0, 2.0), 'face': 'mom', 'ex': 'sad', 'look': 'mom'}}, light='eve')
# ---------- 30 Tối, tôi quay lại tìm vịt.
a, b = B(30), B(31)
shot(a, b, 'cho', [[-0.6, 1.55, 10.5], [-2.4, .9, 5.0], [-0.8, 1.5, 9.8], [-2.3, .9, 5.6], 50], {
 'bin': {'p': [[a, -3.0, 3.4], [b, -2.2, 6.4]], 'looks': [[a, [-6, 7]], [st(30) + .8, [1, 8]]]}}, light='eve')
# ---------- 31 Sau sạp rau, tôi nghe có ai hít mũi.
a, b = B(31), B(32)
shot(a, b, 'cho', cl(0.6, 6.2, .95, 2.7, 30, 1.3), {
 'bin': {'p': one(a, 0.6, 6.2), 'face': 'cam', 'looks': [[a, None], [mid(31), [2.6, 8.0]]], 'exs': [[mid(31), 'think']]}}, light='eve')
# ---------- 32 Tôi tưởng vịt bị cảm.
a, b = B(32), B(33)
shot(a, b, 'cho', cl(0.6, 6.2, 1.0, 2.4, 10, 1.25), {
 'bin': {'p': one(a, 0.6, 6.2), 'face': 'cam', 'ex': 'smile'}}, light='eve')
# ---------- 33 Hóa ra là ông trưởng.  (ông ngồi cạnh thùng gỗ)
OX, OZ = 3.4, 5.0
a, b = B(33), B(34)
shot(a, b, 'cho', [[OX + .3, 1.3, OZ + 4.0], [OX, .75, OZ], [OX + .2, 1.2, OZ + 2.9], [OX, .75, OZ], 50], {
 'ong': {'p': one(a, OX, OZ), 'face': 0, 'acts': [[a, b + .3, 'sit']], 'ex': 'sad'}}, light='eve')
fx(st(33) + .3, 'ong', 'HỨC...', .8, '#b9dcff')
def ongsit(a, b, **kw):
    d = {'p': one(a, OX, OZ), 'face': 0, 'acts': [[a - .3, b + .3, 'sit']]}; d.update(kw); return d
BX, BZ = OX - 1.15, OZ + .1
def binsit(a, b, **kw):
    d = {'p': one(a, BX, BZ), 'face': 0, 'acts': [[a - .3, b + .3, 'sit']]}; d.update(kw); return d
# ---------- 34 Ông ngồi một mình, mặt nhăn nhó, hai mắt ráo hoảnh.
a, b = B(34), B(35)
shot(a, b, 'cho', [[OX + 0.5, 1.3, OZ + 2.7], [OX, 1.15, OZ], [OX + 0.40, 1.28, OZ + 2.3], [OX, 1.15, OZ], 50], {
 'ong': ongsit(a, b, exs=[[a, 'sad'], [mid(34), 'angry']])}, light='eve')
# ---------- 35 Ông bảo hồi nhỏ, cứ thấy ông mếu là cả lớp gọi ông mít ướt.
a, b = B(35), B(36)
shot(a, b, 'cho', [[OX - 1.1, 1.45, OZ + 5.0], [OX - 1.1, .85, OZ + .3], [OX - 1.1, 1.42, OZ + 4.5], [OX - 1.1, .85, OZ + .3], 60], {
 'ong': ongsit(a, b, look=[OX - 1.2, OZ + 2.5], exs=[[a, 'talk'], [mid(35) + .8, 'sad']]),
 'bin': {'p': one(a, BX - 1.0, BZ + .6), 'face': 'ong', 'ex': 'sad'}}, light='eve')
# ---------- 36 Thế là ông thề không bao giờ khóc.
a, b = B(36), B(37)
shot(a, b, 'cho', [[OX + 0.5, 1.3, OZ + 2.7], [OX, 1.15, OZ], [OX + 0.40, 1.28, OZ + 2.3], [OX, 1.15, OZ], 50], {
 'ong': ongsit(a, b, ex='angry')}, light='eve')
# ---------- 37 Tối nay ông nhớ mẹ mình.
a, b = B(37), B(38)
shot(a, b, 'cho', [[OX - .3, 1.2, OZ + 2.9], [OX, 1.15, OZ], [OX - .25, 1.18, OZ + 2.5], [OX, 1.15, OZ], 50], {
 'ong': ongsit(a, b, look=[OX + .8, OZ + 3], ex='sad')}, light='eve')
# ---------- 38 Mẹ ông mất đã lâu rồi.
a, b = B(38), B(39)
shot(a, b, 'cho', [[0.8, 2.4, 12.0], [OX - .9, .8, OZ], [1.0, 2.0, 10.4], [OX - .9, .8, OZ], 50], {
 'ong': ongsit(a, b, ex='sad'),
 'bin': {'p': one(a, BX - 1.0, BZ + .6), 'face': 'ong', 'ex': 'sad'}}, light='eve', still=1)
# ---------- 39 Ông muốn khóc mà chẳng biết làm sao.
a, b = B(39), B(40)
shot(a, b, 'cho', [[OX + 0.5, 1.3, OZ + 2.7], [OX, 1.15, OZ], [OX + 0.40, 1.28, OZ + 2.3], [OX, 1.15, OZ], 50], {
 'ong': ongsit(a, b, exs=[[a, 'angry'], [st(39) + .8, 'sad']])}, light='eve')
# ---------- 40 Tôi ngồi xuống cạnh ông.
a, b = B(40), B(41); sd = st(40) + .5
shot(a, b, 'cho', [[OX - 1.0, 1.4, OZ + 4.6], [OX - 1.0, .85, OZ], [OX - 1.0, 1.36, OZ + 4.1], [OX - 1.0, .85, OZ], 60], {
 'ong': ongsit(a, b, look=[OX - 1.0, OZ + 2.5], ex='sad'),
 'bin': {'p': [[a, BX - 1.0, BZ + .6], [sd, BX, BZ], [b, BX, BZ]], 'faces': [[sd - .1, 0]], 'acts': [[sd, b + .3, 'sit']], 'ex': 'sad'}}, light='eve')
# ---------- 41 Tôi bảo, nếu ông chưa biết bắt đầu, cháu khóc trước cũng được.
a, b = B(41), B(42)
shot(a, b, 'cho', [[BX + .3, 1.2, BZ + 3.5], [BX + .55, .95, BZ], [BX + .3, 1.18, BZ + 3.1], [BX + .55, .95, BZ], 50], {
 'bin': binsit(a, b, look=[BX + 1.0, BZ + 2.5], exs=[[a, 'talk'], [mid(41, 2), 'sad']]),
 'ong': ongsit(a, b, look=[OX - 1.0, OZ + 2.5], ex='sad')}, light='eve')
# ---------- 42 Ông kể mẹ ông hay để dành cho ông miếng cơm cháy.
a, b = B(42), B(43)
shot(a, b, 'cho', [[OX + 0.5, 1.3, OZ + 2.7], [OX, 1.15, OZ], [OX + 0.40, 1.28, OZ + 2.3], [OX, 1.15, OZ], 50], {
 'ong': ongsit(a, b, look=[OX + .8, OZ + 4], exs=[[a, 'talk'], [st(42) + 1.2, 'smile']]),
 'bin': binsit(a, b, look=[BX + 1.0, BZ + 2.5], ex='sad')}, light='eve')
# ---------- 43 Đến chữ cháy, giọng ông vỡ ra.
a, b = B(43), B(44)
shot(a, b, 'cho', [[OX + 0.5, 1.3, OZ + 2.7], [OX, 1.15, OZ], [OX + 0.40, 1.28, OZ + 2.3], [OX, 1.15, OZ], 50], {
 'ong': ongsit(a, b, exs=[[a, 'talk'], [mid(43), 'cry']])}, light='eve')
# ---------- 44 Lần đầu tiên, nước mắt lăn xuống má ông.
a, b = B(44), B(45)
shot(a, b, 'cho', [[OX + 0.5, 1.3, OZ + 2.7], [OX, 1.15, OZ], [OX + 0.40, 1.28, OZ + 2.3], [OX, 1.15, OZ], 50], {
 'ong': ongsit(a, b, ex='cry')}, light='eve')
fx(mid(44) + .6, 'ong', '99,5', 1.0, '#b9dcff')
# ---------- 45 Tôi cũng khóc theo, vì con vịt, vì bao gạo, vì mẹ.
a, b = B(45), B(46)
shot(a, b, 'cho', [[BX - .2, 1.05, BZ + 2.4], [BX, .85, BZ], [BX - .15, 1.03, BZ + 2.0], [BX, .85, BZ], 50], {
 'bin': binsit(a, b, ex='cry'),
 'ong': ongsit(a, b, ex='cry')}, light='eve')
# ---------- 46 Hai ông cháu ngồi sát nhau, khóc một lúc.
a, b = B(46), B(47)
shot(a, b, 'cho', [[OX - .6, 1.6, OZ + 5.4], [OX - .6, .75, OZ], [OX - .6, 1.3, OZ + 3.6], [OX - .6, .75, OZ], 50], {
 'bin': binsit(a, b, ex='cry', look=[BX + 1.0, BZ + 2.5]),
 'ong': ongsit(a, b, ex='cry')}, light='eve')
# ---------- 47 Số trên tay mỗi người chỉ bớt đi nửa lượt.
a, b = B(47), B(48)
shot(a, b, 'cho', [[OX - .6, 1.3, OZ + 3.4], [OX - .6, .75, OZ], [OX - .6, 1.25, OZ + 3.0], [OX - .6, .75, OZ], 50], {
 'bin': binsit(a, b, ex='cry'),
 'ong': ongsit(a, b, ex='cry')}, light='eve')
fx(st(47) + .9, 'ong', '-0,5', .8, '#b9dcff'); fx(st(47) + 1.2, 'bin', '-0,5', .8, '#b9dcff')
# ---------- 48 Sáng hôm sau, ông đứng giữa chợ, tuyên bố bỏ lệnh phạt.
a, b = B(48), B(49)
shot(a, b, 'cho', [[-0.8, 2.1, 11.0], [-0.8, 1.15, 3.0], [-0.8, 1.9, 9.6], [-0.8, 1.2, 3.4], 55], {
 'ong': {'p': one(a, -0.8, 4.2), 'face': 'cam', 'acts': [[a, mid(48, 2), 'wave'], [mid(48, 2), b, 'talk']], 'ex': 'smile'},
 'tu': {'p': one(a, 1.0, 2.0), 'face': 'ong', 'look': 'ong'},
 'buy1': {'p': one(a, -3.0, 6.0), 'face': 'ong', 'exs': [[mid(48, 2) + .5, 'smile']]},
 'buy2': {'p': one(a, 1.6, 6.2), 'face': 'ong', 'exs': [[mid(48, 2) + .5, 'smile']]},
 'man1': {'p': one(a, -2.4, 2.6), 'face': 'ong'},
 'bin': {'p': one(a, 0.4, 6.6), 'face': 'ong', 'exs': [[mid(48, 2) + .4, 'shock']]}},
 sign={'t': 'BỎ LỆNH PHẠT', 'at': round(mid(48, 2) + .3, 2), 'c': '#7dff9a'})
# ---------- 49 Ông trả bao gạo cho mẹ tôi, còn đỡ mẹ nhấc lên.
a, b = B(49), B(50)
shot(a, b, 'cho', [[-0.95, 1.7, 8.8], [-0.95, 1.2, 4.45], [-0.95, 1.66, 8.0], [-0.95, 1.2, 4.45], 50], {
 'ong': {'p': one(a, -0.3, 4.2), 'face': 'cam', 'look': 'mom', 'acts': [[a, b, 'holding-both']], 'ex': 'smile'},
 'mom': {'p': one(a, -1.6, 4.7), 'face': 'cam', 'look': 'ong', 'acts': [[mid(49), b, 'holding-both']], 'exs': [[a, 'shock'], [mid(49), 'smile']]}})
# ---------- 50 Bà Tư nhìn mẹ, rồi kể tôi nghe chuyện ngày trước.
a, b = B(50), B(51)
shot(a, b, 'cho', [[1.2, 1.55, 7.0], [0.3, 1.0, 2.4], [1.0, 1.5, 6.4], [0.3, 1.0, 2.4], 58], {
 'tu': {'p': one(a, 1.0, 2.0), 'face': 'bin', 'looks': [[a, 'mom'], [mid(50), 'bin']], 'acts': [[mid(50), b, 'talk']], 'ex': 'smile'},
 'bin': {'p': one(a, -0.4, 2.9), 'face': 'cam', 'look': 'tu', 'ex': 'think'},
 'mom': {'p': one(a, -2.2, 4.0), 'face': 'tu', 'ex': 'shy'}})
# ---------- 51 Hễ có ai trong thị trấn buồn, mẹ lại ngồi khóc cùng người đó.
a, b = B(51), B(52)
shot(a, b, 'phong', [[0.2, 1.5, 2.6], [-0.8, .9, -2.0], [0.0, 1.45, 1.9], [-0.8, .9, -2.0], 50], {
 'mom': {'p': one(a, -1.6, -2.55), 'face': 0, 'acts': [[a, b + .3, 'sit']], 'look': 'huong', 'ex': 'cry'},
 'huong': {'p': one(a, 0.2, -1.6), 'face': [-0.6, 0.6], 'look': 'mom', 'ex': 'cry'}}, light='roomnight')
# ---------- 52 Cứ từng nửa lượt một, tay mẹ về số không.
a, b = B(52), B(53)
shot(a, b, 'cho', cl(-2.2, 4.0, 1.3, 2.8, 20, 1.65), {
 'mom': {'p': one(a, -2.2, 4.0), 'face': 'cam', 'acts': [[a, b, 'holding-right']], 'ex': 'smile'}})
fx(st(52) + .4, 'mom', '-0,5', .8); fx(mid(52) + .6, 'mom', '0', 1.3)
# ---------- 53 Đúng lúc ấy, con vịt tự về, lạch bạch qua chân ông trưởng.
a, b = B(53), B(54)
shot(a, b, 'cho', [[0.6, 1.2, 8.2], [-0.4, .75, 4.4], [0.5, 1.15, 7.4], [-0.3, .75, 4.4], 55], {
 'ong': {'p': one(a, -0.3, 4.2), 'face': 'cam', 'looks': [[a, None], [mid(53, 1), [-2, 4.8]], [mid(53, 2), [0.8, 5]]], 'acts': [[mid(53, 1) + .2, mid(53, 1) + 1.0, 'shock']], 'exs': [[mid(53, 2), 'laugh']]},
 'mom': {'p': one(a, -1.7, 4.0), 'face': 'cam', 'look': [-0.5, 5], 'exs': [[mid(53, 1) + .3, 'shock'], [mid(53, 2), 'smile']]}},
 duck={'p': [[a, -4.0, 5.0], [b, 1.6, 4.9]], 'face': 90})
# ---------- 54 Nó kêu quạc một tiếng, như chưa có gì xảy ra.
a, b = B(54), B(55); q = st(54) + .5
shot(a, b, 'cho', [[1.0, 1.55, 8.0], [0.0, .9, 4.4], [0.9, 1.5, 7.4], [0.0, .9, 4.4], 55], {
 'ong': {'p': one(a, -0.3, 4.2), 'face': 'cam', 'look': [1.4, 4.9], 'acts': [[q + .3, b, 'laugh']]},
 'mom': {'p': one(a, -1.7, 4.0), 'face': 'cam', 'look': [1.4, 4.9], 'acts': [[q + .5, b, 'laugh']]},
 'bin': {'p': one(a, 0.6, 3.0), 'face': 'cam', 'look': [1.4, 4.9], 'acts': [[q + .4, b, 'laugh']]}},
 duck={'p': [[a, 1.6, 4.9]], 'face': 200, 'bow': q})
SFX.append({'t': round(q, 2), 'k': 'quac'})
# ---------- 55 Tay tôi giờ còn năm lượt rưỡi.
a, b = B(55), B(56)
shot(a, b, 'pho', [[3.4, 1.4, -3.6], [5.2, 1.0, -9.0], [3.5, 1.4, -3.3], [5.2, 1.0, -6.6], 52], {
 'bin': {'p': [[a, 4.4, -9.4], [b, 4.4, -6.0]], 'faces': [[a, 'cam']], 'look': 'mom', 'ex': 'smile'},
 'mom': {'p': [[a, 5.6, -9.9], [b, 5.6, -6.5]], 'look': 'bin', 'ex': 'smile'}}, light='eve')
fx(st(55) + .6, 'bin', '5,5', 1.3)
# ---------- 56 Nửa lượt kia, tôi để dành khóc cùng ai cần.
a, b = B(56), TOT
shot(a, b, 'pho', [[3.0, 1.45, -3.6], [5.0, 1.0, -6.3], [3.3, 1.42, -4.3], [5.0, 1.0, -6.3], 50], {
 'bin': {'p': one(a, 4.4, -6.0), 'face': 'cam', 'looks': [[a, 'mom'], [st(56) + 1.3, 'cam']], 'exs': [[a, 'smile'], [st(56) + 1.3, 'laugh']]},
 'mom': {'p': one(a, 5.6, -6.6), 'face': 'bin', 'look': 'bin', 'ex': 'smile'}}, light='eve')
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
music = {'soft': [[B(19), B(23)], [B(48), TOT]], 'sad': [[B(25), B(30)], [B(30), B(48)]], 'mute': [[B(38) - .2, B(39) + .3]]}
spec = {'timeline': tl, 'end': TOT, 'keyw': 'khóc|lượt|bin|gạo|vịt|mẹ|trăm|nửa|cười', 'cast': cast, 'shots': S, 'fx': FX, 'sfx': SFX, 'music': music,
        'title': 'BIN ĐẾN RỒI', 'banner': 'MỘT TRĂM LƯỢT KHÓC'}
json.dump(spec, open(sys.argv[2], 'w'), ensure_ascii=False); print('ok', len(S), 'cảnh, gần:', bad, 'cast', sorted(cast))
