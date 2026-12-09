#!/usr/bin/env python3
"""Spec collage: "Kinh tế tăng trưởng mạnh, tại sao nhiều người vẫn cảm thấy mình ngày càng nghèo?" (09/12/2026).
Lời đọc nguyên văn của chủ (tts.json do W87 sinh). Chạy: python3 kt091226_ngheo.py tts.json > spec/kt091226.json"""
import json, sys

d = json.load(open(sys.argv[1], encoding='utf-8'))
C = 'cp/kt091226/'


def w(text, at, **k):
    return dict(type='words', text=text, at=at, **k)


def cut(src, at, x=.5, y=.5, wd=560, **k):
    return dict(type='cut', src=C + src + '.png', at=at, x=x, y=y, w=wd, bob=True, **k)


def card(src, at, x=.5, y=.5, wd=760, **k):
    return dict(type='card', src=C + src + '.jpg', at=at, x=x, y=y, w=wd, **k)


def big(text, at, x=.5, y=.5, size=170, **k):
    return dict(type='big', text=text, at=at, x=x, y=y, size=size, **k)


S = []
# 0 – mở: vệ tinh lao xuống Việt Nam
S.append(dict(at=0, bg='sat', lat=16.2, lon=106.3, z0=3, z1=5.6, zoom_dur=2.6, outline='vn',
              el=[big('GDP TĂNG', 0, y=.2, size=150, dt=1.2),
                  big('XUẤT KHẨU TĂNG', 0, y=.29, size=110, c='white', dt=2.4, anim='up')]))
S.append(dict(at='Bạn có bao giờ', dt=4.2, bg='grid',
              el=[cut('c02_tau', 0, y=.36, wd=900, anim='left', dt=4.2),
                  cut('c03_nha_may', 0, y=.62, wd=760, anim='right', dt=5.2)]))
S.append(dict(at=1, bg='grid', el=[w('NHƯNG CUỘC SỐNG KHÔNG DỄ DÀNG HƠN?', 1, size=130, hl=['KHÔNG'])]))
S.append(dict(at=2, bg='black', el=[dict(type='vcard', src=C + 'p05_dem_tien.jpg', at=2, w=860, y=.5, anim='up')]))
S.append(dict(at=2, dt=3.0, bg='grid', el=[cut('c06_vi', 2, y=.45, wd=800, dt=3.0),
                                           big('TIẾT KIỆM = ?', 2, y=.72, size=140, dt=3.4)]))
S.append(dict(at=3, bg='grid', el=[cut('c05_nha', 3, x=.27, y=.33, wd=330),
                                   cut('c04_gio_hang', 3, x=.72, y=.35, wd=430, dt=0.9),
                                   cut('c08_cap', 3, x=.28, y=.67, wd=340, dt=1.8),
                                   cut('c09_xe_may', 3, x=.72, y=.68, wd=440, dt=2.7)]))
S.append(dict(at=4, bg='grid', el=[w('VẤN ĐỀ NẰM Ở ĐÂU?', 4, size=160, hl=['ĐÂU?'])]))
# Thứ nhất
S.append(dict(at=5, bg='grid', el=[big('01', 5, y=.3, size=260),
                                   w('GDP TĂNG ≠ THU NHẬP MỌI NGƯỜI TĂNG', 5, size=112, strike=['TĂNG'] and [])]))
S.append(dict(at=6, bg='grid', el=[cut('c01_tien', 6, y=.38, wd=760),
                                   w('TỔNG GIÁ TRỊ HÀNG HÓA & DỊCH VỤ', 6, size=96, maxw=940, y=.7)]))
S.append(dict(at=7, bg='grid', el=[w('CON SỐ TỔNG THỂ KHÔNG CHIA ĐỀU', 7, size=130, hl=['KHÔNG'])]))
S.append(dict(at=8, bg='black', el=[card('p02_nha_may', 8, y=.3, wd=860, rot=-2, anim='up'),
                                    card('p01_cang', 8, y=.66, wd=860, rot=2, dt=3.0, anim='up')]))
S.append(dict(at=9, bg='grid', el=[dict(type='bars', at=9, vals=[3, 5, 8, 12], cols=['yellow'], y=.7, h=700, bw=150),
                                   big('GDP', 9, y=.2, size=170)]))
S.append(dict(at=10, bg='photo', src=C + 'p04_tieu_thuong.jpg', dim=.15, el=[]))
S.append(dict(at=11, bg='grid', el=[w('LỢI ÍCH KHÔNG PHÂN BỔ ĐỒNG ĐỀU', 11, size=130, hl=['ĐỒNG', 'ĐỀU'])]))
# Thứ hai
S.append(dict(at=12, bg='grid', el=[big('02', 12, y=.3, size=260),
                                    w('THU NHẬP TĂNG CHI PHÍ CŨNG TĂNG', 12, size=120, hl=['CHI', 'PHÍ'])]))
S.append(dict(at=13, bg='photo', src=C + 'p06_cho.jpg', dim=.1, el=[]))
S.append(dict(at=14, bg='grid', el=[big('15 TRIỆU', 14, y=.4, size=200, c='white'),
                                    big('17 TRIỆU', 15, y=.6, size=200)]))
S.append(dict(at=16, bg='grid', el=[cut('c05_nha', 16, x=.25, y=.3, wd=300),
                                    cut('c04_gio_hang', 16, x=.72, y=.3, wd=420, dt=1.0),
                                    cut('c08_cap', 16, x=.25, y=.62, wd=320, dt=2.0),
                                    cut('c09_xe_may', 16, x=.72, y=.62, wd=420, dt=3.0),
                                    big('CÒN LẠI: GẦN NHƯ KHÔNG ĐỔI', 16, y=.86, size=84, dt=5.5)]))
S.append(dict(at=17, bg='grid', el=[dict(type='article', at=17, y=.45, w=940, anim='up',
                                         title='CPI bình quân 11 tháng năm 2026 tăng 4,44%',
                                         source='Cục Thống kê – Bộ Tài chính · 12/2026',
                                         body=['So với cùng kỳ năm trước.']),
                                    big('+4,44%', 17, y=.75, size=190, dt=2.0)]))
S.append(dict(at=18, bg='grid', el=[cut('c04_gio_hang', 18, y=.4, wd=700),
                                    w('MỘT RỔ HÀNG HÓA ĐẠI DIỆN', 18, size=110, y=.72)]))
S.append(dict(at=19, bg='black', el=[dict(type='vcard', src=C + 'p10_gia_dinh.jpg', at=19, w=860, y=.5, anim='up')]))
S.append(dict(at=20, bg='grid', el=[w('KIẾM NHIỀU HƠN NHƯNG KHÔNG TÍCH LŨY ĐƯỢC', 20, size=118, hl=['KHÔNG'])]))
# Thứ ba
S.append(dict(at=21, bg='grid', el=[big('03', 21, y=.28, size=260),
                                    w('TĂNG TRƯỞNG ≠ AI CŨNG SỐNG TỐT HƠN', 21, size=118)]))
S.append(dict(at=22, bg='photo', src=C + 'p07_dong_cua.jpg', dim=.1,
              el=[big('THU HẸP · RỜI THỊ TRƯỜNG', 22, y=.82, size=86, dt=3.5)]))
S.append(dict(at=23, bg='grid', el=[w('GIẢM THƯỞNG GIẢM GIỜ LÀM MẤT VIỆC', 23, size=130,
                                      strike=['THƯỞNG', 'LÀM'], hl=['MẤT', 'VIỆC'])]))
S.append(dict(at=24, bg='grid', el=[w('BỨC TRANH CHUNG ≠ TỪNG GIA ĐÌNH', 24, size=126, hl=['TỪNG', 'GIA', 'ĐÌNH'])]))
S.append(dict(at=25, bg='black', el=[card('p02_nha_may', 25, y=.5, wd=880, rot=-1.5, anim='left')]))
S.append(dict(at=26, bg='black', el=[card('p04_tieu_thuong', 26, y=.5, wd=880, rot=1.5, anim='right')]))
# Thứ tư
S.append(dict(at=27, bg='grid', el=[big('04', 27, y=.28, size=260),
                                    w('KHÔNG TÍCH LŨY ĐƯỢC TÀI SẢN', 27, size=128, hl=['TÀI', 'SẢN'])]))
S.append(dict(at=28, bg='black', el=[dict(type='vcard', src=C + 'p03_tra_tien.jpg', at=28, w=860, y=.5, anim='up')]))
S.append(dict(at=29, bg='grid', el=[cut('c01_tien', 29, x=.27, y=.45, wd=440, anim='left'), cut('c01_tien', 29, x=.73, y=.45, wd=440, anim='right', dt=0.3),
                                    big('20 TRIỆU', 29, x=.27, y=.66, size=110, dt=0.6), big('20 TRIỆU', 29, x=.73, y=.66, size=110, dt=0.8)]))
S.append(dict(at=30, bg='grid', el=[cut('c06_vi', 30, x=.5, y=.42, wd=700),
                                    w('TIÊU GẦN HẾT', 30, size=140, y=.75, hl=['HẾT'])]))
S.append(dict(at=31, bg='grid', el=[cut('c07_heo', 31, y=.42, wd=600),
                                    w('QUỸ DỰ PHÒNG TÍCH LŨY', 31, size=130, y=.76)]))
S.append(dict(at=32, bg='grid', el=[dict(type='bars', at=32, vals=[2, 9], cols=['red', 'green'], y=.74, h=900, bw=260, step=0.8,
                                         labels=['NGƯỜI 1', 'NGƯỜI 2'])]))
S.append(dict(at=33, bg='black', el=[dict(type='vcard', src=C + 'p08_tiet_kiem.jpg', at=33, w=860, y=.5, anim='up')]))
S.append(dict(at=34, bg='grid', el=[cut('c10_hoa_don', 34, y=.42, wd=760),
                                    w('PHẢI VAY MƯỢN', 34, size=150, y=.75, hl=['VAY'])]))
S.append(dict(at=35, bg='grid', el=[w('CHỈ NHÌN MỨC LƯƠNG LÀ CHƯA ĐỦ', 35, size=134, hl=['CHƯA', 'ĐỦ'])]))
S.append(dict(at=36, bg='grid', el=[big('TIẾT KIỆM', 36, y=.33, size=140, c='white', dt=0.3),
                                    big('TÀI SẢN RÒNG', 36, y=.5, size=140, dt=2.4),
                                    big('AN TOÀN TÀI CHÍNH', 36, y=.67, size=120, c='white', dt=4.2)]))
# Kết
S.append(dict(at=37, bg='sat', lat=10.78, lon=106.70, z0=6, z1=12, zoom_dur=3.0,
              el=[w('NHÌN NHẬN THẾ NÀO?', 37, size=150, hl=['THẾ', 'NÀO?'])]))
S.append(dict(at=38, bg='photo', src=C + 'p09_pho.jpg', dim=.2,
              el=[big('GDP ≠ CHẤT LƯỢNG SỐNG', 38, y=.8, size=96, dt=2.5)]))
S.append(dict(at=39, bg='grid', el=[w('VIỆC LÀM THU NHẬP THỰC TIẾT KIỆM TÀI SẢN THIẾT YẾU', 39, size=118,
                                      hl=['THU', 'NHẬP', 'THỰC'])]))
S.append(dict(at=40, bg='black', el=[dict(type='vcard', src=C + 'p10_gia_dinh.jpg', at=40, w=860, y=.5, anim='up')]))
S.append(dict(at=41, bg='grid', el=[w('ĐỪNG CHỈ KIẾM NHIỀU HƠN', 41, size=130, y=.32),
                                    w('HÃY GIỮ LẠI NHIỀU HƠN', 41, size=130, y=.52, hl=['GIỮ', 'LẠI'], dt=3.0),
                                    big('BIẾN THU NHẬP THÀNH TÀI SẢN', 41, y=.74, size=96, dt=4.2)]))

spec = dict(d, scenes=S, music_db=-30, end_note='Nội dung chỉ nhằm chia sẻ góc nhìn, không phải khuyến nghị đầu tư.')
print(json.dumps(spec, ensure_ascii=False))
