#!/usr/bin/env python3
"""Spec collage: "THUẾ VIỆT–MỸ: VÍ TIỀN BẠN ĐỔI GÌ?" (16/12/2026, nguồn TikTok – kịch bản W131 viết mới, đã kiểm số liệu).
Mở kiểu B (lưới xanh + tàu container + 0%). Chạy: python3 tm161226_thue_viet_my.py tts.json dur.json > ../spec/tm161226.json"""
import json, sys

d = json.load(open(sys.argv[1], encoding='utf-8'))
C = 'cp/tm161226/'


def w(text, at, **k):
    return dict(type='words', text=text, at=at, **k)


def cut(src, at, x=.5, y=.5, wd=560, **k):
    return dict(type='cut', src=C + src + '.png', at=at, x=x, y=y, w=wd, bob=True, **k)


def card(src, at, x=.5, y=.5, wd=860, **k):
    return dict(type='card', src=C + src + '.jpg', at=at, x=x, y=y, w=wd, **k)


def vcard(src, at, **k):
    return dict(type='vcard', src=C + src + '.jpg', at=at, w=k.pop('w', 860), y=k.pop('y', .5), anim='up', **k)


def big(text, at, x=.5, y=.5, size=170, **k):
    return dict(type='big', text=text, at=at, x=x, y=y, size=size, **k)


def art(at, title, source, body, y=.4, **k):
    return dict(type='article', at=at, y=y, w=960, anim='up', title=title, source=source, body=body, **k)


def G(at, el, tint, **k):
    return dict(at=at, bg='grid', tint=tint, el=el, **k)


def B(at, el, **k):
    return dict(at=at, bg='black', el=el, **k)


def P(at, src, el, ov, a=.24, **k):
    return dict(at=at, bg='photo', src=C + src + '.jpg', dim=.2, overlay=ov, overlay_a=a, el=el, **k)


BLUE, RED, GOLD, GREEN, TEAL, PURPLE = 'blue', 'red', 'gold', 'green', 'teal', 'purple'
BLUEC, REDC, TEALC, GOLDC = [30, 80, 190], [190, 30, 40], [20, 140, 140], [200, 150, 20]
S = []
# --- MỞ (B): lưới xanh + tàu container + 0%
S.append(G(0, [big('THUẾ 0%?', 0, y=.17, size=220, dt=-0.55), cut('c01_tau_container', 0, y=.43, wd=800, anim='pop', dt=-0.35),
               w('HÓA ĐƠN ĐI CHỢ CÓ NHẸ ĐI?', 0, size=110, y=.75, dt=1.6, hl=['NHẸ', 'ĐI?'])], BLUE))
S.append(P(1, 'p02_xuong_may', [w('HÀNG VẪN XUẤT ĐỀU', 1, size=110, y=.22, hl=['ĐỀU']),
                                big('TĂNG CA LẠI GIẢM?', 1, y=.8, size=124, dt=2.0)], REDC, .22))
S.append(G(2, [w('AI HƯỞNG LỢI?', 2, size=140, y=.36, dt=1.6, hl=['LỢI?']),
               w('AI GÁNH THÊM CHI PHÍ?', 2, size=120, y=.62, dt=4.2, hl=['GÁNH', 'THÊM']),
               w('HAI CHUYỆN, MỘT CÂU HỎI', 2, size=70, y=.16)], TEAL))
S.append(G(3, [w('VẤN ĐỀ NẰM Ở ĐÂU?', 3, size=160, hl=['ĐÂU?'])], BLUE))
# --- 01 giá trị giữ lại
S.append(G(4, [big('01', 4, y=.28, size=260), w('BÁN NHIỀU ≠ GIỮ LẠI NHIỀU', 4, size=124, hl=['≠', 'GIỮ', 'LẠI'])], GOLD))
S.append(G(5, [cut('c02_tui_xach', 5, y=.38, wd=620, anim='pop'), big('10 ĐÔ LA', 5, y=.74, size=190, dt=2.8),
               w('VÍ DỤ GIẢ ĐỊNH', 5, size=56, y=.86, dt=3.2)], GOLD))
S.append(G(6, [cut('c03_vai_khoa_keo', 6, y=.28, wd=640), w('VẢI, KHÓA KÉO: NHẬP NGOÀI', 6, size=84, y=.5, dt=0.5),
               w('MẪU MÃ: BÊN ĐẶT HÀNG', 6, size=84, y=.61, dt=2.8),
               big('VIỆT NAM CHỈ GIỮ MỘT PHẦN', 6, y=.8, size=78, dt=5.0)], GOLD))
S.append(G(7, [cut('c04_ho_so', 7, y=.36, wd=700, anim='pop'), w('CẦN HỒ SƠ CHỨNG MINH XUẤT XỨ', 7, size=110, y=.72, dt=2.6, hl=['XUẤT', 'XỨ'])], BLUE))
S.append(P(8, 'p04_thiet_ke', [w('LÀM CHỦ THIẾT KẾ, VẬT TƯ', 8, size=108, y=.2, hl=['THIẾT', 'KẾ,', 'VẬT', 'TƯ']),
                               big('CÓ THÊM THẾ MẶC CẢ', 8, y=.82, size=106, dt=3.6)], GOLDC, .18))
# --- 02 giá ở quầy
S.append(G(9, [big('02', 9, y=.28, size=260), w('THUẾ GIẢM ≠ GIÁ GIẢM NGAY', 9, size=124, hl=['≠', 'NGAY'])], TEAL))
S.append(P(10, 'p03_cang', [art(10, 'Việt Nam gỡ thuế cho phần lớn hàng Mỹ', 'Đại diện Thương mại Mỹ · Reuters · 12/2026',
                                ['Hàng công nghiệp Mỹ về 0%, xóa thuế gần như toàn bộ nông sản Mỹ'], y=.32),
                            w('MỨC MỸ ÁP VỚI HÀNG VIỆT', 10, size=90, y=.62, dt=3.6),
                            big('CHƯA CÔNG BỐ', 10, y=.78, size=150, dt=5.0)], BLUEC, .26))
S.append(G(11, [cut('c05_thung_thuc_pham', 11, y=.38, wd=740, anim='pop'), big('100 ĐÔ LA', 11, y=.74, size=180, dt=2.4),
                w('VÍ DỤ GIẢ ĐỊNH', 11, size=56, y=.86, dt=2.8)], TEAL))
S.append(G(12, [w('THUẾ BỚT ĐI', 12, size=120, y=.2, hl=['BỚT', 'ĐI']), big('CƯỚC VẬN CHUYỂN TĂNG', 12, y=.44, size=96, c='red', dt=2.0),
                big('TỶ GIÁ BẤT LỢI', 12, y=.58, size=120, c='red', dt=3.8), w('BÙ TRỪ LẪN NHAU', 12, size=96, y=.76, dt=4.4)], RED))
S.append(P(13, 'p07_quay_hang', [w('SO GIÁ TRÊN CÙNG KHỐI LƯỢNG', 13, size=104, y=.18, dt=1.6, hl=['CÙNG', 'KHỐI', 'LƯỢNG']),
                                 cut('c06_can', 13, y=.52, wd=560, anim='pop', dt=2.6),
                                 w('HÀNG NHẬP = RẺ', 13, size=120, y=.83, dt=6.0, strike=['=', 'RẺ'])], TEALC, .22))
# --- 03 bảng lương
S.append(G(14, [big('03', 14, y=.28, size=260), w('ĐƠN HÀNG ÉP VÀO BẢNG LƯƠNG', 14, size=120, hl=['BẢNG', 'LƯƠNG'])], RED))
S.append(G(15, [big('46%', 15, y=.26, size=330, c='red', dt=0.2),
                art(15, 'Mỹ công bố thuế đối ứng 46% với hàng Việt Nam', 'TTXVN · VietnamPlus · 04/2025', ['Công bố ngày 2/4/2025 theo giờ Mỹ'], y=.62, dt=1.2)], RED))
S.append(G(16, [w('KHÔNG PHẢI MỨC CHỐT', 16, size=140, hl=['KHÔNG', 'PHẢI'])], RED))
S.append(P(17, 'p03_cang', [w('KHÁCH ÉP GIÁ', 17, size=130, y=.3, dt=1.4, hl=['ÉP', 'GIÁ']), w('ĐẶT ÍT ĐI', 17, size=130, y=.68, dt=2.8, hl=['ÍT', 'ĐI']),
                            w('CHI PHÍ NHẬP HÀNG TĂNG', 17, size=76, y=.14)], REDC, .26))
S.append(B(18, [vcard('p05_xuong_vang', 18, w=820), big('GIẢM CA LÀM THÊM TRƯỚC', 18, y=.89, size=88, dt=1.6)]))
S.append(G(19, [cut('c09_dong_ho', 19, y=.3, wd=520, anim='pop'), big('20%', 19, y=.64, size=260, dt=1.0),
                w('THU NHẬP LÀ TIỀN TĂNG CA (GIẢ ĐỊNH)', 19, size=70, y=.82, dt=1.4)], PURPLE))
S.append(P(20, 'p06_tinh_tien', [w('TIỀN NHÀ + TRẢ GÓP', 20, size=108, y=.17, hl=['TRẢ', 'GÓP']),
                                 big('TĂNG CA THƯA, NGÂN SÁCH HỤT', 20, y=.84, size=76, dt=4.4)], REDC, .18))
S.append(G(21, [cut('c08_heo_dat', 21, y=.33, wd=620, anim='pop', dt=0.2), w('TÍNH THEO LƯƠNG CƠ BẢN', 21, size=100, y=.6, dt=0.8, hl=['LƯƠNG', 'CƠ', 'BẢN']),
                w('TĂNG CA: ĐỂ QUỸ DỰ PHÒNG', 21, size=94, y=.79, dt=3.2, hl=['QUỸ', 'DỰ', 'PHÒNG'])], TEAL))
# --- KẾT
S.append(dict(at=22, bg='sat', lat=10.5400, lon=107.0330, z0=10, z1=15, zoom_dur=2.4, overlay=BLUEC, overlay_a=.2,
              el=[w('CẢNG CÁI MÉP · TP.HCM', 22, size=70, y=.14), w('NHÌN THỎA THUẬN THẾ NÀO?', 22, size=120, y=.46, dt=1.0, hl=['THẾ', 'NÀO?'])]))
S.append(G(23, [cut('c01_tau_container', 23, y=.26, wd=720), w('GIỮ ĐƯỜNG BÁN HÀNG SANG MỸ', 23, size=92, y=.52, dt=0.4),
                w('LÀM PHẦN VIỆC GIÁ TRỊ CAO HƠN', 23, size=110, y=.76, dt=4.0, hl=['GIÁ', 'TRỊ', 'CAO', 'HƠN'])], GREEN))
S.append(P(24, 'p01_nguoi_mua', [w('GIÁ THỰC TRẢ', 24, size=130, y=.22, dt=1.2, hl=['THỰC', 'TRẢ']),
                                 w('THU NHẬP THỰC NHẬN', 24, size=110, y=.82, dt=2.4, hl=['THỰC', 'NHẬN'])], TEALC, .2))
S.append(B(25, [vcard('p08_gia_dinh', 25, w=820), big('TIỀN CHẮC CÓ, TRẢ KHOẢN CHẮC CHI', 25, y=.89, size=62, dt=0.4)]))
S.append(G(26, [w('CHIA SẺ GÓC NHÌN – KHÔNG PHẢI KHUYẾN NGHỊ ĐẦU TƯ', 26, size=76, maxw=900)], 'gray'))

# giây của từng cảnh theo giọng thật: co các dt để phần tử cuối hiện trước 55% cảnh
DUR = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else None
for i, sc in enumerate(S):
    m = max([e.get('dt', 0) for e in sc['el']] + [0])
    if DUR and m > DUR[i] * .55:
        for e in sc['el']:
            if e.get('dt'):
                e['dt'] = round(e['dt'] * DUR[i] * .55 / m, 2)

spec = dict(d, scenes=S, music_db=-30, tint=BLUE)
print(json.dumps(spec, ensure_ascii=False))
