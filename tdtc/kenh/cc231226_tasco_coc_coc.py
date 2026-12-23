#!/usr/bin/env python3
"""Spec collage: "TASCO MUA CỐC CỐC: GẶP KHÁC TRƯỚC KHI MUA XE" (23/12/2026, nguồn TikTok – kịch bản W131 viết mới, đã kiểm số liệu).
Mở kiểu B (lưới xanh dương + ô tô trắng trơn + kính lúp + 30 TRIỆU). Chạy: python3 cc231226_tasco_coc_coc.py tts.json dur.json > ../spec/cc231226.json"""
import json, sys

d = json.load(open(sys.argv[1], encoding='utf-8'))
C = 'cp/cc231226/'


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
GREENC, PURPLEC = [30, 150, 80], [120, 50, 170]
# --- MỞ (B): lưới xanh dương, ô tô trắng + kính lúp, 30 TRIỆU
S.append(G(0, [cut('c01_o_to_trang', 0, y=.46, wd=780, anim='pop'),
               cut('c02_kinh_lup', 0, x=.74, y=.36, wd=330, anim='pop', dt=0.5),
               big('30 TRIỆU', 0, y=.72, size=230, dt=0.3),
               w('NGƯỜI DÙNG CỐC CỐC', 1, size=84, y=.83, dt=-0.2),
               w('BẠN TÌM XE BAO NHIÊU ĐÊM?', 1, size=100, y=.12, dt=1.2, maxw=950, hl=['BAO', 'NHIÊU', 'ĐÊM?'])], BLUE))
S.append(P(2, 'p02_showroom', [w('CHƯA VÀO SHOWROOM', 2, size=110, y=.15, hl=['SHOWROOM']),
                               big('ĐÃ BẮT ĐẦU BÁN?', 2, y=.83, size=130, dt=2.4)], BLUEC, .22))
S.append(G(3, [w('THÁNG 12/2026', 3, size=90, y=.14),
               art(3, 'Công ty con của Tasco hoàn tất mua 100% vốn Cốc Cốc', 'CafeF · 18/12/2026', ['Tasco: bán ô tô, thu phí không dừng VETC'], y=.42, dt=0.4),
               cut('c09_laptop_trong', 3, y=.78, wd=460, dt=2.0)], BLUE))
S.append(G(4, [w('VẤN ĐỀ NẰM Ở ĐÂU?', 4, size=160, hl=['ĐÂU?'])], GOLD))
S.append(G(5, [w('BÁN XE TRÊN TRÌNH DUYỆT?', 5, size=110, y=.3, strike=['BÁN', 'XE']),
               cut('c09_laptop_trong', 5, y=.62, wd=620, anim='pop', dt=0.4)], BLUE))
S.append(G(6, [big('GẶP KHÁCH SỚM', 6, y=.26, size=150), cut('c01_o_to_trang', 6, y=.52, wd=560, dt=0.8),
               w('PHỤC VỤ CẢ SAU KHI XE LĂN BÁNH', 6, size=86, y=.78, dt=2.0, maxw=980, hl=['SAU', 'KHI'])], TEAL))
# --- 01
S.append(G(7, [big('01', 7, y=.28, size=260), w('CHƯA CHỌN XE VẪN LÀ KHÁCH', 7, size=110, y=.56, hl=['VẪN', 'LÀ', 'KHÁCH'])], BLUE))
S.append(P(8, 'p01_tim_xe_ban_dem', [w('GIẢ SỬ: TRA CHI PHÍ BẢO DƯỠNG', 8, size=90, y=.14, maxw=980, hl=['BẢO', 'DƯỠNG'])], BLUEC, .22))
S.append(G(9, [cut('c08_loa_quang_cao', 9, y=.3, wd=520, anim='pop'),
               w('XUẤT HIỆN ĐÚNG LÚC', 9, size=120, y=.6, dt=0.4, hl=['ĐÚNG', 'LÚC']),
               w('VÀO DANH SÁCH MUỐN GHÉ', 9, size=96, y=.75, dt=2.0)], GOLD))
S.append(G(10, [big('~30 TRIỆU', 10, y=.24, size=200),
                art(10, 'Cốc Cốc hiện có khoảng 30 triệu người dùng', 'Theo công bố của Tasco · 12/2026', ['Trình duyệt + công cụ tìm kiếm cho người Việt'], y=.58, dt=0.8)], GREEN))
S.append(G(11, [w('NGƯỜI DÙNG TRÌNH DUYỆT', 11, size=110, y=.32), big('≠', 11, y=.46, size=180, dt=0.8),
                w('NGƯỜI SẮP MUA Ô TÔ', 11, size=110, y=.6, dt=1.6, hl=['MUA', 'Ô', 'TÔ'])], PURPLE))
S.append(G(12, [cut('c02_kinh_lup', 12, y=.3, wd=480, anim='pop'),
                w('CHỈ ĐÁNG TÌM HIỂU THÊM', 12, size=110, y=.58, dt=0.4, hl=['TÌM', 'HIỂU']),
                w('CHƯA PHẢI LÝ DO XUỐNG TIỀN', 12, size=96, y=.73, dt=2.4, hl=['XUỐNG', 'TIỀN'])], TEAL))
# --- 02
S.append(G(13, [big('02', 13, y=.28, size=260), w('BÁN XE CHƯA PHẢI ĐIỂM KẾT THÚC', 13, size=104, y=.56, maxw=980, hl=['KẾT', 'THÚC'])], GOLD))
S.append(G(14, [cut('c05_khien_bao_hiem', 14, x=.25, y=.36, wd=360, anim='pop'),
                cut('c06_co_le', 14, x=.75, y=.36, wd=360, anim='pop', dt=1.2),
                cut('c04_tram_thu_phi_mo_hinh', 14, y=.6, wd=380, anim='pop', dt=2.6),
                w('BẢO HIỂM · BẢO DƯỠNG · PHÍ TRẠM', 14, size=80, y=.82, dt=0.6, maxw=1000)], BLUE))
S.append(P(15, 'p03_tram_thu_phi', [w('THU PHÍ KHÔNG DỪNG 2025', 15, size=96, y=.12, maxw=980),
                                    art(15, 'VETC: doanh thu 666 tỷ đồng, khoảng 4,3 triệu khách hàng', 'Tasco · BCTN 2025', ['666 tỷ ÷ 4,3 triệu khách ≈ 155.000 đ/khách/năm', 'Thị phần thu phí không dừng ~75%'], y=.5, dt=0.6),
                                    big('~155.000 Đ', 15, y=.85, size=150, dt=4.4)], BLUEC, .26))
S.append(G(16, [w('KHÔNG PHẢI PHÍ CỐ ĐỊNH', 16, size=116, y=.36, strike=['PHÍ', 'CỐ', 'ĐỊNH']),
                w('MỖI TÀI XẾ PHẢI TRẢ', 16, size=100, y=.52, dt=1.0)], GOLD))
S.append(G(17, [cut('c01_o_to_trang', 17, y=.3, wd=520, anim='pop'),
                w('BÁN THÊM CHO CHỦ XE', 17, size=120, y=.6, dt=0.6, hl=['CHỦ', 'XE']),
                w('NHIỀU NHU CẦU KHÁC', 17, size=96, y=.74, dt=1.8)], GREEN))
S.append(P(18, 'p05_tu_van_giay_to', [w('GIẢ SỬ: BẢO HIỂM + LỊCH BẢO DƯỠNG', 18, size=84, y=.14, maxw=980, hl=['BẢO', 'HIỂM'])], TEALC, .22))
S.append(G(19, [w('THẤY TIỆN?', 19, size=150, y=.26, hl=['TIỆN?']),
                big('HỎI RÕ TỪNG KHOẢN', 19, y=.46, size=120, dt=1.2),
                w('CÓ QUYỀN CHỌN BÊN KHÁC?', 19, size=100, y=.64, dt=2.4, hl=['BÊN', 'KHÁC?'])], TEAL))
# --- 03
S.append(G(20, [big('03', 20, y=.28, size=260), w('CÓ CHỖ QUẢNG CÁO ≠ CÓ KHÁCH', 20, size=104, y=.56, maxw=980, hl=['CÓ', 'KHÁCH'])], RED))
S.append(P(21, 'p06_dien_thoai_luot', [w('ĐỌC TIN MỘT NƠI', 21, size=116, y=.14),
                                       big('SO GIÁ XE NƠI KHÁC', 21, y=.84, size=116, dt=2.0)], REDC, .22))
S.append(G(22, [cut('c09_laptop_trong', 22, y=.32, wd=560, anim='pop'),
                w('QUYẾT ĐỊNH MUA ĐẾN TỪ NƠI KHÁC', 22, size=96, y=.64, dt=1.0, maxw=980, hl=['NƠI', 'KHÁC'])], RED))
S.append(G(23, [w('PHẢI CÓ LÝ DO Ở LẠI', 23, size=120, y=.24, hl=['Ở', 'LẠI']),
                big('BÁO GIÁ RÕ RÀNG', 23, y=.44, size=120, dt=2.6),
                big('ĐẶT LỊCH THUẬN TIỆN', 23, y=.58, size=110, dt=3.8)], BLUE))
S.append(G(24, [cut('c08_loa_quang_cao', 24, y=.32, wd=480, anim='pop'),
                w('CHỈ THÊM QUẢNG CÁO?', 24, size=120, y=.6, dt=0.4, hl=['QUẢNG', 'CÁO?']),
                w('BẠN VẪN BỎ QUA', 24, size=100, y=.74, dt=1.6, strike=['BỎ', 'QUA'])], GOLD))
# --- KẾT
S.append(P(25, 'p08_cao_toc', [w('GẶP KHÁCH TỪ LÚC TÌM HIỂU', 25, size=100, y=.14, maxw=980, hl=['TÌM', 'HIỂU']),
                               big('GIỮ LIÊN HỆ SAU KHI BÁN', 25, y=.84, size=92, dt=2.6)], BLUEC, .22))
S.append(B(26, [vcard('p07_so_chi_tieu', 26, w=820), big('XE LẤY BAO NHIÊU TỪ VÍ?', 26, y=.89, size=80, dt=2.6)]))
S.append(G(27, [cut('c07_heo_dat', 27, y=.32, wd=520, anim='pop'),
                w('TÍNH TIỀN NUÔI XE', 27, size=130, y=.6, dt=0.2, hl=['NUÔI', 'XE']),
                w('TRƯỚC KHI CHỐT GIÁ', 27, size=100, y=.74, dt=1.0)], TEAL))
S.append(G(28, [w('CHIA SẺ GÓC NHÌN – KHÔNG PHẢI KHUYẾN NGHỊ ĐẦU TƯ', 28, size=76, maxw=900)], 'gray'))
DUR = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else None
for i, sc in enumerate(S):
    m = max([e.get('dt', 0) for e in sc['el']] + [0])
    if DUR and m > DUR[i] * .55:
        for e in sc['el']:
            if e.get('dt', 0) > 0:
                e['dt'] = round(e['dt'] * DUR[i] * .55 / m, 2)

spec = dict(d, scenes=S, music_db=-30, tint=BLUE)
print(json.dumps(spec, ensure_ascii=False))
