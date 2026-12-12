#!/usr/bin/env python3
"""Spec collage: "BONG BÓNG AI: AI ĐANG TRẢ TIỀN?" (12/12/2026, nguồn TikTok – kịch bản W131 viết mới, đã kiểm số liệu).
Mở kiểu B (lưới xanh + bong bóng chứa chip to giữa màn + 65/100). Chạy: python3 ai121226_bong_bong_ai.py tts.json > ../spec/ai121226.json"""
import json, sys

d = json.load(open(sys.argv[1], encoding='utf-8'))
C = 'cp/ai121226/'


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


BLUE, RED, GOLD, GREEN, TEAL = 'blue', 'red', 'gold', 'green', 'teal'
BLUEC, REDC, TEALC = [30, 80, 190], [190, 30, 40], [20, 140, 140]
S = []
# --- MỞ (B): lưới xanh + bong bóng chứa chip
S.append(G(0, [cut('c01_bong_bong', 0, y=.36, wd=780, anim='pop'),
               big('NGHỊCH LÝ AI', 0, y=.72, size=150, dt=0.2)], BLUE))
S.append(G(1, [big('65 / 100', 1, y=.34, size=240), w('ĐÔ LA VỐN MẠO HIỂM Ở MỸ', 1, size=92, y=.52, hl=['MỸ']),
               cut('c02_chip', 1, y=.74, wd=560, dt=2.2)], BLUE))
S.append(G(2, [cut('c10_bong_vo', 2, y=.4, wd=700), w('VẪN LỖ MỖI NĂM', 2, size=140, y=.72, hl=['LỖ'])], RED))
S.append(P(3, 'p09_bong_bong', [w('BONG BÓNG AI CÓ THẬT KHÔNG?', 3, size=120, y=.42, hl=['BONG', 'BÓNG', 'AI'])], BLUEC, .26))
S.append(B(4, [vcard('p10_bieu_do_do', 4, w=820), big('NHIỀU NGƯỜI LO: CÓ', 4, y=.88, size=100, c='red')]))
S.append(G(5, [w('KHÔNG CẦN ĐOÁN MÒ', 5, size=150, strike=['ĐOÁN', 'MÒ'])], BLUE))
S.append(G(6, [cut('c09_kinh_lup', 6, y=.36, wd=640, anim='left'), w('NHÌN VÀO CÁC CON SỐ', 6, size=130, y=.68, hl=['CON', 'SỐ'])], BLUE))
S.append(G(7, [w('VẤN ĐỀ NẰM Ở ĐÂU?', 7, size=160, hl=['ĐÂU?'])], BLUE))
# --- 01 vòng tiền khép kín
S.append(G(8, [big('01', 8, y=.28, size=260), w('DÒNG TIỀN QUAY VÒNG KHÉP KÍN', 8, size=116, hl=['KHÉP', 'KÍN']),
               cut('c03_vong_xu', 8, y=.76, wd=420, dt=1.4)], GOLD))
S.append(B(9, [card('p04_ky_hop_dong', 9, y=.34, rot=-2, anim='up'),
               big('HÀNG CHỤC TỶ ĐÔ', 9, y=.62, size=130, dt=1.6), w('HỢP ĐỒNG THUÊ HẠ TẦNG', 9, size=90, y=.76, dt=2.2)]))
S.append(G(10, [cut('c06_may_chu', 10, x=.26, y=.36, wd=330, anim='left'),
                cut('c02_chip', 10, x=.7, y=.36, wd=480, anim='right', dt=1.6),
                w('RỒI RÓT VỐN NGƯỢC LẠI KHÁCH HÀNG', 10, size=96, y=.72, dt=3.0, hl=['NGƯỢC'])], GOLD))
S.append(B(11, [vcard('p03_quan_cafe', 11, w=820), cut('c04_ly_cafe', 11, x=.8, y=.8, wd=260, dt=2.4)]))
S.append(G(12, [big('DOANH THU ĐẸP', 12, y=.36, size=140, c='green'), cut('c03_vong_xu', 12, y=.56, wd=380, dt=1.0),
                w('TIỀN THẬT CHỈ ĐI VÒNG', 12, size=110, y=.76, dt=1.8, hl=['ĐI', 'VÒNG'])], GOLD))
# --- 02 nợ
S.append(G(13, [big('02', 13, y=.28, size=260), w('NGƯỜI ĐI VAY TRẢ GIÁ CUỐI CÙNG', 13, size=112, hl=['ĐI', 'VAY'])], RED))
S.append(P(14, 'p05_cong_truong', [w('XÂY TRUNG TÂM DỮ LIỆU', 14, size=110, y=.3), big('VAY RẤT NHIỀU', 14, y=.5, size=150, c='red', dt=1.2)], REDC, .22))
S.append(G(15, [dict(type='bars', at=15, vals=[21.4, 46.9], cols=['gray', 'red'], y=.8, h=860, bw=280, step=2.6,
                     labels=['CUỐI 2025', 'QUÝ 3/2026'], tops=['21,4 TỶ USD', '46,9 TỶ USD']),
                big('NỢ CỦA COREWEAVE', 15, y=.12, size=100, c='white')], RED))
S.append(G(16, [cut('c06_may_chu', 16, y=.36, wd=360), w('PHỤ THUỘC VÀI KHÁCH HÀNG LỚN', 16, size=106, y=.7, hl=['VÀI'])], RED))
S.append(G(17, [cut('c05_xich_khoa', 17, y=.38, wd=720), w('KHOẢN NỢ RẤT NẶNG', 17, size=130, y=.7, hl=['RẤT', 'NẶNG'])], RED))
# --- 03 lỗ
S.append(G(18, [big('03', 18, y=.28, size=260), w('KHOẢN LỖ LÀ CÂU HỎI LỚN', 18, size=120, hl=['LỖ'])], GOLD))
S.append(G(19, [art(19, 'OpenAI lỗ hoạt động khoảng 10,9 tỷ USD trong quý 3', 'Reuters dẫn WSJ · 11/2026',
                    ['Doanh thu quý 3: khoảng 10 tỷ USD', 'Tăng khoảng 50% so với quý trước'], y=.36),
                big('-10,9 TỶ USD', 19, y=.74, size=150, c='red', dt=2.0)], GOLD))
S.append(G(20, [w('NIỀM TIN', 20, size=150, y=.36), w('≠ LỢI NHUẬN', 20, size=150, y=.54, dt=2.2, hl=['LỢI', 'NHUẬN'])], GOLD))
S.append(G(21, [dict(type='bars', at=21, vals=[1000, 700], cols=['red', 'green'], y=.8, h=860, bw=280, step=2.4,
                     labels=['TIÊU', 'KIẾM'], tops=['1 TRIỆU', '700 NGHÌN']),
                big('MỖI THÁNG · GIẢ ĐỊNH', 21, y=.12, size=90, c='white')], TEAL))
S.append(G(22, [big('-300 NGHÌN', 22, y=.38, size=170, c='red'), cut('c07_vi_rong', 22, y=.62, wd=560, dt=1.0)], TEAL))
S.append(B(23, [vcard('p06_lo_lang', 23, w=820), big('NỢ CỨ LỚN DẦN', 23, y=.88, size=120, c='red', dt=0.8)]))
# --- 04 giá trị thật
S.append(G(24, [big('04', 24, y=.28, size=260), w('AI CÓ GIÁ TRỊ THẬT', 24, size=130, hl=['GIÁ', 'TRỊ', 'THẬT'])], GREEN))
S.append(G(25, [big('NHU CẦU TĂNG', 25, y=.4, size=150, c='green'), w('TÍN HIỆU TÍCH CỰC', 25, size=110, y=.58, dt=1.6)], GREEN))
S.append(B(26, [vcard('p02_van_phong', 26, w=820), big('NHANH HƠN · ĐỔI NHANH HƠN', 26, y=.88, size=84, dt=1.2)]))
S.append(G(27, [cut('c08_heo_dat', 27, y=.36, wd=520), w('KỸ NĂNG + TIẾT KIỆM DỰ PHÒNG', 27, size=104, y=.68, hl=['KỸ', 'NĂNG', 'DỰ', 'PHÒNG'])], TEAL))
S.append(G(28, [w('BÃO HÒA LÚC NÀO?', 28, size=140, y=.38), w('ĐÃ CÓ LÃI CHƯA?', 28, size=140, y=.56, dt=2.4, hl=['LÃI'])], GREEN))
# --- KẾT
S.append(P(29, 'p08_thanh_pho', [w('NHÌN NHẬN THẾ NÀO?', 29, size=140, y=.36, hl=['THẾ', 'NÀO?'])], TEALC, .24))
S.append(G(30, [w('DOANH THU · SỰ PHẤN KHÍCH', 30, size=110, strike=['DOANH', 'THU', 'SỰ', 'PHẤN', 'KHÍCH'])], TEAL))
S.append(G(31, [w('AI TRẢ TIỀN?', 31, size=120, y=.3, hl=['TRẢ']), w('AI ĐANG VAY?', 31, size=120, y=.46, dt=1.2, hl=['VAY']),
                w('LỢI NHUẬN HAY VỐN MỚI?', 31, size=110, y=.62, dt=2.6, hl=['LỢI', 'NHUẬN'])], TEAL))
S.append(B(32, [vcard('p01_trung_tam_du_lieu', 32, w=820), big('CẦN THỜI GIAN KIỂM CHỨNG', 32, y=.88, size=86, dt=1.0)]))
S.append(G(33, [w('ĐỪNG ĐẶT CƯỢC TOÀN BỘ TÀI SẢN', 33, size=112, y=.44, strike=['TOÀN', 'BỘ'])], RED))
S.append(G(34, [cut('c01_bong_bong', 34, y=.38, wd=560), w('ĐỪNG ĐỂ CÂU CHUYỆN QUYẾT ĐỊNH', 34, size=104, y=.7)], TEAL))
S.append(B(35, [vcard('p07_tiet_kiem', 35, w=820), big('DÒNG TIỀN THẬT ĐI TRƯỚC', 35, y=.88, size=92, c='green')]))
S.append(G(36, [w('CHIA SẺ GÓC NHÌN – KHÔNG PHẢI KHUYẾN NGHỊ ĐẦU TƯ', 36, size=76, maxw=900)], 'gray'))

spec = dict(d, scenes=S, music_db=-30, tint=BLUE)
print(json.dumps(spec, ensure_ascii=False))
