"""Khung chung cho tập theo CHUẨN SẢN XUẤT MỚI (từ 17/12/2026): phân đoạn P -> cú máy -> spec.json + dry.json.
Biển tên nhân vật chỉ hiện ở cú đầu người đó xuất hiện trong phân đoạn (Series Bible mục 2); cú cận mặt (zoom ≥ 1.8) ẩn biển."""
import json, os, re, sys
CAST = {
    'toi': dict(tag='TRÀNG (TÔI)', toc='ngan', mat='lun_phun', da='#b8865a', ao='#5a4a3a', quan='#3a3028'),
    'thi': dict(tag='THỊ', va=1, toc='mai', ao='#7a6a62', dai=True, quan='#3e3a34'),
    'me': dict(tag='BÀ CỤ TỨ', toc='bac', ao='#4a4a52', quan='#3e3a34', dai=True),
    'hx': dict(tag='HÀNG XÓM', toc='khan', ao='#6a5a4a', quan='#cfc4ac'),
    'ban': dict(tag='HÀNG BÁNH ĐÚC', toc='non', mau_toc='#c8a060', ao='#7a5a4a', quan='#3e3a34'),
    'be': dict(tag='BÉ TÍ', toc='tem', ao='#8a7a5a', quan='#5a5448', va=1),
    'bm': dict(tag='MẸ BÉ TÍ', toc='khan', mau_toc='#4a4238', ao='#6a6068', quan='#4a443c', dai=True, va=1),
    'la': dict(tag='NGƯỜI LẠ', toc='khan', mat='ria', ao='#3e2e26', quan='#cfc4ac'),   # 17/12: quản Tuất nhử trước tập 12 – áo nâu sẫm, cầm sổ, chưa lộ tên
    'tu': dict(tag='QUẢN TUẤT', toc='khan', mat='ria', ao='#3e2e26', quan='#cfc4ac'),   # 18/12 (tập 12): chính là 'la', từ đây đã xưng tên
    'ch': dict(tag='CHÁNH HỢI', toc='khan', mau_toc='#141418', mat='rau_den', ao='#24242c', quan='#efe8d8', dai=True, beo=1, nhan=1),
    'gn': dict(tag='GIA NHÂN', toc='khan', mau_toc='#3a3a30', ao='#4a5040', quan='#3a3a34'),
    'hd': dict(tag='HÀNG ĐỖ', toc='khan', mau_toc='#5a3a4a', ao='#7a4a4e', quan='#3e3a34'),
    'kh': dict(tag='KHÁCH CHỢ', toc='non', mau_toc='#c8a060', mat='ria', ao='#4a5e62', quan='#cfc4ac'),
    'ld': dict(tag='ÔNG LÁI ĐÒ', toc='non', mau_toc='#c8a060', mat='rau', ao='#4a5a52', quan='#3e3a34'),
    'gd': dict(tag='ÔNG GIÀ XÓM ĐỒI', toc='khan', mau_toc='#2e3e5e', mat='rau', ao='#3a4a6e', quan='#2e3648'),
    'bd': dict(tag='BÀ XÓM ĐỒI', toc='khan', mau_toc='#5e2e3e', ao='#34466a', quan='#2e3648', dai=True),
    'lu': dict(tag='CẬU TRAI LẠ', toc='ngan', mau_toc='#1c1a18', mat='lun_phun', da='#a87a4e', ao='#8a7a52', quan='#4a443c'),   # 18/12 (tập 13): Lù, chưa xưng tên – gầy, tóc bù, áo cộc
    'xt': dict(tag='NGƯỜI XÓM TRÊN', toc='khan', mau_toc='#3a3a30', mat='ria', ao='#5a6a4a', quan='#cfc4ac'),   # 18/12 (tập 13): dân làng trên
    'ong': dict(tag='ÔNG LÃO', toc='bac', mat='rau', ao='#6a5a42', quan='#cfc4ac'),
}
C = lambda c, x, **k: dict(c=c, x=x, **k)
I = lambda k, x, y=750, s=1.1, **kw: dict(k=k, x=x, y=y, s=s, **kw)
WIDE = [[1.0, 506, 384]]
PUSH = [[1.0, 506, 384], [1.3, 506, 430]]
MED = [[1.3, 506, 430]]
def CU(x, y=430, z=2.2): return [[z, x, y]]            # cận mặt
def PAN(a, b, z=1.35, y=430): return [[z, a, y], [z, b, y]]
OT = lambda c, x=130, **k: dict(c=c, x=x, y=1090, s=2.5, lung=1, tag=False, **k)   # người nghe quay lưng, tiền cảnh (qua vai)
NAMES = ['Tràng', 'bà cụ Tứ', 'Kim Lân', 'Liên Thiên', 'Ất Dậu', 'Thái Bình', 'Thái Nguyên', 'Bắc Giang', 'Tí', 'Chánh Hợi', 'Tuất', 'Lù']


def tts(x):
    for n in sorted(NAMES, key=len, reverse=True):
        x = re.sub(r'(?<!\[\[)(?<![\wÀ-ỹ])' + re.escape(n) + r'(?![\wÀ-ỹ])(?!\]\])', '[[' + n + ']]', x)
    return x


def xuat(P, n, ten, hl, out):
    S = []
    for seg in P:
        seen = set()
        for s in seg:
            s = dict(s); s['type'] = 'vv'; s.pop('kb', None)   # 'kb' chỉ dùng cho doc kịch bản sản xuất
            z = (s.get('cams') or [[1.0]])[0][0]
            cs = []
            for c in s.get('cast', []):
                c = dict(c)
                if 'tag' not in c:
                    if z >= 1.6 or c['c'] in seen: c['tag'] = False
                    else: seen.add(c['c'])
                cs.append(c)
            s['cast'] = cs; s['tts'] = tts(s['say']); S.append(s)
    sp = dict(style='vv', full=True, dao_dien=False, grade='none', format='vertical', title='Vợ nhặt', part=f'(Tập {n})', series='LIÊN THIÊN – XUYÊN KHÔNG', badge=f'TẬP {n}',
              hook_text='Xuyên không thành anh Tràng', end_text='HẾT' if n == 54 else 'CÒN TIẾP', tts=True, speed=0.9, tag=f'lt-xkvn{n}', cast=CAST, shots=S,
              thumb=dict(text=ten, hl=hl, sub='Xuyên không – Vợ nhặt', badge=f'TẬP {n}'))
    json.dump(sp, open(os.path.join(out, 'spec.json'), 'w'), ensure_ascii=False)
    t = json.loads(json.dumps(sp)); t['tts'] = False
    for s in t['shots']:
        q = [x for x in re.split(r'(?<=[.?!…])\s+', s['say']) if x]; d = 0.0; se = []
        for x in q: se.append(round(d, 2)); d += .23 * len(x.split()) + .3
        s['dur'] = d; s['_sent'] = se
    t['durs'] = [s['dur'] for s in t['shots']]
    json.dump(t, open(os.path.join(out, 'dry.json'), 'w'), ensure_ascii=False)
    for i, s in enumerate(S):
        for l in s.get('lines', []): assert len(l['t']) <= 22, l['t']
        if i and s.get('bg') == S[i - 1].get('bg') and s.get('cams') == S[i - 1].get('cams') and not s.get('lines') and [c['c'] for c in s['cast']] == [c['c'] for c in S[i - 1]['cast']]: print('TRÙNG góc/cỡ:', i, s['say'][:40])
    print(len(S), 'cảnh', sum(len(s['say'].split()) for s in S), 'từ', round(sum(t['durs'])), 's')
