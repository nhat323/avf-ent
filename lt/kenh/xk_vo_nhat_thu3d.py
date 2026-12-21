"""LIÊN THIÊN 2.5D – ĐOẠN THỬ ~40 giây cho chủ duyệt (21/12/2026): cảnh Tràng đắp bếp đất (tập 8), nền 3D Blender, chibi 2D giữ nguyên.
python3 xk_vo_nhat_thu3d.py <thu_muc_ra> [landscape] -> spec.json
"""
import json, os, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
LAND = len(sys.argv) > 2 and sys.argv[2] == 'landscape'
CAST = {
    'toi': dict(tag='TRÀNG (TÔI)', toc='ngan', mat='rau', da='#b8865a', ao='#5a4a3a', quan='#3a3028'),
    'thi': dict(tag='THỊ', va=1, toc='mai', ao='#7a6a62', dai=True, quan='#3e3a34'),
    'me': dict(tag='BÀ CỤ TỨ', toc='bac', ao='#4a4a52', quan='#3e3a34', dai=True),
    'hx': dict(tag='HÀNG XÓM', toc='khan', ao='#6a5a4a', quan='#cfc4ac'),
}
C = lambda c, w, **k: dict(c=c, w=w, **k)


def cam(p0, t0, p1=None, t1=None, l0=28, l1=None):
    return dict(p0=p0, t0=t0, p1=p1 or p0, t1=t1 or t0, l0=l0, l1=l1 or l0)


BEP = (2.8, 1.8); BAHON = (1.2, 1.8)
S = [
 dict(say='Sáng ra, mẹ tôi lại ngồi thổi cái bếp ba hòn, khói cay xè cả mắt.', b3=dict(bep='ba_hon', khoi_nhieu=1),
      c3=cam((-2.5, -10.5, 3.6), (1.0, 2.5, 1.2), (-.2, -4.6, 1.9), (1.0, 1.8, .9), 24, 28),
      cast=[C('me', [.55, 1.35], pose='ngoi', expr='sad', act=[[0, 'gat']])]),
 dict(say='Một nồi khoai mà ngốn gần hết bó củi, gió lùa vào là lửa tắt.', b3=dict(bep='ba_hon', khoi_nhieu=1),
      c3=cam((2.6, -3.2, 1.1), (.9, 1.6, .7), (2.2, -2.6, 1.0), (.9, 1.6, .6), 30, 34),
      cast=[C('me', [.55, 1.35], pose='ngoi', expr='scared', act=[[0, 'lac']])]),
 dict(say='Tôi bảo mẹ, để con đắp cho mẹ một cái bếp kín.', b3=dict(bep='ba_hon', khoi_nhieu=1),
      c3=cam((-1.2, -5.0, 1.7), (1.4, 1.5, 1.1), (-.6, -4.4, 1.7), (1.6, 1.5, 1.1), 30),
      cast=[C('me', [.55, 1.35], pose='ngoi', expr='surprised'), C('toi', [-2.6, .4], wto=[-.4, .6], mv=.45, tay='chi', expr='happy')]),
 dict(say='Tôi ra bờ ao đào đất sét, trộn với rơm băm và tro trấu cho khỏi nứt.', b3=dict(bep='ba_hon'),
      c3=cam((1.4, -3.9, 1.9), (2.0, 1.2, .9), (4.4, -3.0, 1.8), (5.9, 1.2, .8), 28),
      cast=[C('toi', [1.6, .6], wto=[5.4, .9], mv=.55, do='thung', expr='normal'), C('thi', [6.4, .5], pose='cui', expr='normal')]),
 dict(say='Thị xắn quần lội xuống, nhào đất cùng tôi.', b3=dict(bep='ba_hon'),
      c3=cam((5.0, -2.4, .7), (6.0, .8, .9), (5.6, -2.0, .8), (6.0, .8, .9), 32, 38),
      cast=[C('toi', [5.4, .9], pose='cui', act=[[0, 'dap']], expr='normal'), C('thi', [6.4, .5], pose='cui', act=[[0, 'dap']], expr='happy')]),
 dict(say='Tôi đắp thân bếp thật dày, chừa một cửa gió nhỏ ở dưới chân.', b3=dict(bep='dap'),
      c3=cam((2.0, -1.6, .45), (3.3, 1.6, .7), (3.2, -1.4, .5), (3.4, 1.6, .7), 28),
      cast=[C('toi', [3.75, 1.3], pose='ngoi', act=[[0, 'dap']], face=-1, expr='normal')]),
 dict(say='Lòng bếp vừa khít đáy nồi, để lửa không lọt ra ngoài.', b3=dict(bep='dap'),
      c3=cam((2.6, -.4, 4.6), (2.8, 1.8, .3), (2.7, .2, 4.0), (2.8, 1.8, .3), 30, 36),
      cast=[C('toi', [4.0, 1.4], pose='ngoi', face=-1, expr='happy', act=[[0, 'gat']])]),
 dict(say='Phơi râm hai ngày, tôi mới dám nhóm thử.', b3=dict(bep='xong'),
      c3=cam((5.6, -5.2, 2.4), (2.6, 1.6, .9), (3.4, -5.8, 2.3), (2.5, 1.6, .9), 26),
      cast=[C('thi', [4.2, .9], face=-1, expr='normal'), C('toi', [1.4, .7], pose='cui', expr='normal')]),
 dict(say='Lửa cháy đều, khói chỉ bốc lên một sợi mỏng.', b3=dict(bep='khoi'),
      c3=cam((2.8, -4.0, 1.4), (2.8, 1.8, 1.0), (2.8, -2.2, 1.2), (2.8, 1.8, 1.1), 30, 34),
      cast=[C('toi', [1.6, 1.0], pose='ngoi', expr='surprised')]),
 dict(say='Mẹ tôi đếm củi, bảo chỉ tốn nửa bó so với hôm trước.', b3=dict(bep='khoi'),
      c3=cam((.4, -4.6, 1.6), (2.4, 1.6, 1.0), (.9, -4.2, 1.6), (2.6, 1.6, 1.0), 30),
      cast=[C('me', [1.6, .8], expr='happy', tay='chi', act=[[0, 'gat']]), C('toi', [3.9, 1.2], face=-1, expr='happy')]),
 dict(say='Bên kia rào, bà hàng xóm đã kiễng chân nhìn sang.', b3=dict(bep='khoi'),
      c3=cam((-5.0, -1.2, 1.5), (-8.2, -4.7, 1.0), (-5.3, -1.6, 1.5), (-8.4, -4.7, 1.0), 32, 38),
      cast=[C('hx', [-8.2, -4.7], expr='surprised', act=[[0, 'nhay']])]),
]
for sh in S:
    sh['bg'] = 'san'; sh['type'] = 'vv'
sp = dict(style='vv', full=True, dao_dien=False, grade='none', format='landscape' if LAND else 'vertical', title='Vợ nhặt', part='(Thử 3D)',
          series='LIÊN THIÊN – XUYÊN KHÔNG', badge='THỬ 3D', hook_text='Xuyên không thành anh Tràng', end_text='CÒN TIẾP', tts=True, speed=0.9,
          tag='lt-thu3d' + ('h' if LAND else 'v'), cast=CAST, shots=S,
          b3d=dict(set='san_tran', bep_xy=list(BEP), lens_mul=1.0 if LAND else 1.25))
os.makedirs(OUT, exist_ok=True)
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w', encoding='utf-8'), ensure_ascii=False)
print(len(S), 'canh', sum(len(s['say'].split()) for s in S), 'tu')
