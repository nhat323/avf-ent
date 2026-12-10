#!/usr/bin/env python3
"""Spec collage: "Từ 2.000 chuyến bay về CON SỐ KHÔNG – bài học TÀI CHÍNH" (10/12/2026).
Kịch bản do W131 viết mới từ ý tưởng nguồn TikTok (không dùng hình/tiếng gốc). Chạy: python3 bb101226_bamboo.py tts.json > ../spec/bb101226.json"""
import json, sys

d = json.load(open(sys.argv[1], encoding='utf-8'))
C = 'cp/bb101226/'
K = 'cp/kt091226/'


def w(text, at, **k):
    return dict(type='words', text=text, at=at, **k)


def cut(src, at, x=.5, y=.5, wd=560, base=C, **k):
    return dict(type='cut', src=base + src + '.png', at=at, x=x, y=y, w=wd, bob=True, **k)


def card(src, at, x=.5, y=.5, wd=860, **k):
    return dict(type='card', src=C + src + '.jpg', at=at, x=x, y=y, w=wd, **k)


def vcard(src, at, **k):
    return dict(type='vcard', src=C + src + '.jpg', at=at, w=k.pop('w', 860), y=k.pop('y', .5), anim='up', **k)


def big(text, at, x=.5, y=.5, size=170, **k):
    return dict(type='big', text=text, at=at, x=x, y=y, size=size, **k)


S = []
S.append(dict(at=0, bg='sat', lat=21.2, lon=105.8, z0=3, z1=6.4, zoom_dur=2.8, outline='vn',
              el=[cut('c01_maybay', 0, y=.3, wd=900, anim='left', dt=1.6),
                  big('CÀNG BAY CÀNG LỖ?', 0, y=.72, size=130)]))
S.append(dict(at=1, bg='grid', el=[                                   big('LỖ > DOANH THU', 1, y=.42, size=130, c='red'),
                                   cut('c03_mui_ten', 1, x=.5, y=.72, wd=380, dt=1.8)]))
S.append(dict(at=2, bg='grid', el=[cut('c04_heo_vo', 2, y=.4, wd=600, base=C),
                                   w('VÍ TIỀN CỦA CHÚNG TA?', 2, size=130, y=.74, hl=['VÍ', 'TIỀN'])]))
S.append(dict(at=3, bg='grid', el=[w('VẤN ĐỀ NẰM Ở ĐÂU?', 3, size=160, hl=['ĐÂU?'])]))
S.append(dict(at=4, bg='grid', el=[big('01', 4, y=.3, size=260),
                                   w('LỖ TỪ HOẠT ĐỘNG CỐT LÕI', 4, size=124, hl=['CỐT', 'LÕI'])]))
S.append(dict(at=5, bg='grid', el=[dict(type='bars', at=5, vals=[11702, 17619], cols=['green', 'red'], y=.78, h=900, bw=280, step=1.6,
                                        labels=['DOANH THU', 'LỖ'], tops=['11.702 TỶ', '17.619 TỶ']),
                                   big('NĂM 2022', 5, y=.12, size=96, c='white')]))
S.append(dict(at=6, bg='grid', el=[big('100 ĐỒNG', 6, y=.36, size=190, c='white'),
                                   big('CHỈ THU 75', 6, y=.56, size=170, dt=1.6)]))
S.append(dict(at=7, bg='grid', el=[big('-25', 7, y=.45, size=300, c='red'),
                                   w('LẤY TỪ ĐÂU RA?', 7, size=120, y=.66)]))
S.append(dict(at=8, bg='black', el=[vcard('p03_chu_quan', 8),
                                    big('BÁN 30K · CHI 40K', 8, y=.88, size=96, dt=2.5)]))
S.append(dict(at=9, bg='grid', el=[cut('c02_cafe', 9, y=.42, wd=480),
                                   w('TRỤ ĐƯỢC BAO LÂU?', 9, size=130, y=.76, hl=['BAO', 'LÂU?'])]))
S.append(dict(at=10, bg='grid', el=[big('02', 10, y=.28, size=260),
                                    w('PHỤ THUỘC HỆ SINH THÁI MẸ', 10, size=118, hl=['HỆ', 'SINH', 'THÁI', 'MẸ'])]))
S.append(dict(at=11, bg='black', el=[card('p09_resort', 11, y=.3, rot=-2, anim='up'),
                                     card('p01_san_bay', 11, y=.66, rot=2, dt=2.2, anim='up')]))
S.append(dict(at=12, bg='grid', el=[cut('c08_domino', 12, y=.42, wd=900),
                                    w('VỐN & THANH KHOẢN BỊ ẢNH HƯỞNG', 12, size=104, y=.72)]))
S.append(dict(at=13, bg='grid', el=[dict(type='article', at=13, y=.4, w=960, anim='up',
                                         title='Bamboo Airways cuối năm 2022',
                                         source='Số liệu tài chính đã công bố · 2022',
                                         body=['Nợ phải trả: 18.844 tỷ đồng', 'Tổng tài sản: khoảng 18.008 tỷ đồng']),
                                    big('VỐN CHỦ: -836 TỶ', 13, y=.76, size=130, c='red', dt=3.4)]))
S.append(dict(at=14, bg='grid', el=[cut('c07_xich', 14, y=.4, wd=900),
                                    w('MỘT NGUỒN THU NHẬP DUY NHẤT', 14, size=118, y=.7, hl=['DUY', 'NHẤT'])]))
S.append(dict(at=15, bg='grid', el=[big('03', 15, y=.28, size=260),
                                    w('MỞ RỘNG NHANH KHÔNG BỀN VỮNG', 15, size=118, hl=['KHÔNG', 'BỀN', 'VỮNG'])]))
S.append(dict(at=16, bg='black', el=[vcard('p06_hanh_khach', 16),
                                     big('~2.000 CHUYẾN · 7,09 TRIỆU KHÁCH', 16, y=.9, size=62, dt=2.0)]))
S.append(dict(at=17, bg='grid', el=[dict(type='bars', at=17, vals=[6.96, 5.25], cols=['red', 'green'], y=.78, h=850, bw=280, step=1.4,
                                         labels=['CHI PHÍ', 'DOANH THU'], tops=['6,96 XU', '5,25 XU']),
                                    big('MỖI GHẾ / 1 KM', 17, y=.12, size=96, c='white')]))
S.append(dict(at=18, bg='grid', el=[cut('c05_oto', 18, x=.5, y=.34, wd=800, anim='right'),
                                    cut('c06_xang', 18, x=.3, y=.64, wd=320, dt=2.4),
                                    cut('c10_hoa_don', 18, x=.72, y=.66, wd=420, base=K, dt=3.6)]))
S.append(dict(at=19, bg='black', el=[vcard('p04_tai_xe', 19, w=820),
                                     big('CÀNG CHẠY CÀNG LỖ', 19, y=.88, size=104, c='red')]))
S.append(dict(at=20, bg='sat', lat=10.82, lon=106.66, z0=7, z1=13, zoom_dur=2.6,
              el=[w('NHÌN NHẬN THẾ NÀO?', 20, size=150, hl=['THẾ', 'NÀO?'])]))
S.append(dict(at=21, bg='photo', src=C + 'p07_cat_canh.jpg', dim=.15,
              el=[w('KHÔNG PHẢI BAY NHANH NHẤT', 21, size=110, y=.3, strike=['NHANH']),
                  w('MÀ BAY ĐƯỢC LÂU NHẤT', 21, size=120, y=.48, hl=['LÂU', 'NHẤT'], dt=2.2)]))
S.append(dict(at=22, bg='grid', el=[big('DÒNG TIỀN DƯƠNG', 22, y=.38, size=120, c='green'),
                                    w('TRƯỚC KHI MỞ RỘNG', 22, size=120, y=.56, dt=1.5)]))
S.append(dict(at=23, bg='black', el=[vcard('p10_tiet_kiem', 23, w=820),
                                     big('ĐỪNG ĐỂ THAM VỌNG VƯỢT KHẢ NĂNG', 23, y=.9, size=58, dt=0.5)]))
S.append(dict(at=24, bg='grid', el=[w('CHIA SẺ GÓC NHÌN – KHÔNG PHẢI KHUYẾN NGHỊ ĐẦU TƯ', 24, size=76, maxw=900)]))

spec = dict(d, scenes=S, music_db=-30)
print(json.dumps(spec, ensure_ascii=False))
