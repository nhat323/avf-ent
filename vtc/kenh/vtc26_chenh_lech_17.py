"""vtc26 – "Con số 17,4 triệu khi mua vàng" (kịch bản 2 chủ gửi 09/12/2026, nguyên văn) – @firefighter88888.
Giọng: W87 với số đọc thành chữ (docso.doc). Dùng: python3 vtc26_chenh_lech_17.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc26/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('AI MUỐN MUA VÀNG CẦN BIẾT', 0, y=0.15),
    tx('17,4 TRIỆU', 0, y=0.24, c='yellow', size=120),
    ph(P + 'g01_hai_thi_truong.jpg', 0, cap='chênh lệch SJC – thế giới', capc='red', y=0.43, w=0.56),
    tx('ngày 9/12', T(1), y=0.62, size=40, upper=False),
]))
B.append(dict(**{'from': T(2)}, trans='through', items=[
    chip('SÁNG 9/12', T(2), y=0.12),
    tx('SJC MUA VÀO', T(2, 1), x=0.27, y=0.2, size=36),
    tx('132,5', T(2, 1, 1.0), x=0.27, y=0.27, c='lime', size=96),
    tx('SJC BÁN RA', T(2, 1, 3.2), x=0.73, y=0.2, size=36),
    tx('136,5', T(2, 1, 4.2), x=0.73, y=0.27, c='yellow', size=96),
    tx('THẾ GIỚI 3.766 USD/oz', T(3, 1), y=0.39, size=46),
    tx('≈ 119,1', T(3, 2), y=0.47, c='lime', size=96),
    tx('triệu đồng/lượng quy đổi', T(3, 2, 1.0), y=0.54, size=36, upper=False),
    box('TRẢ THÊM ~17,4 TRIỆU', T(4, 1), y=0.65, c='red'),
]))
B.append(dict(**{'from': T(5)}, items=[
    tx('ĐÁNG SUY NGHĨ', T(5), y=0.15, c='yellow', size=74),
    tx('"THẾ GIỚI TĂNG', T(6), y=0.25, size=54),
    tx('TRONG NƯỚC CHẮC TĂNG"', T(6, 0, 1.4), y=0.32, size=54),
    ic('x', T(7), y=0.43, c='red', size=110, label='không đơn giản vậy', lc='red', lsize=36),
    ph(P + 'g02_xep_hang.jpg', T(8), cap='cung · cầu · quản lý · chênh lệch', capc='yellow', y=0.62, w=0.5),
]))
B.append(dict(**{'from': T(9)}, trans='through', items=[
    chip('PHÉP TÍNH GIẢ ĐỊNH', T(9), y=0.12),
    tx('MUA 136,5 TRIỆU', T(10), y=0.21, c='yellow', size=64),
    ic('right', T(11, 1), y=0.31, c='white', size=80, label='thế giới đi ngang', lc='white', lsize=34),
    tx('CHÊNH LỆCH', T(11, 2), y=0.42, size=46),
    tx('17,4', T(11, 2, 2.0), x=0.27, y=0.5, c='red', size=96),
    ic('right', T(11, 2, 3.0), y=0.5, c='white', size=80),
    tx('10', T(11, 2, 3.6), x=0.73, y=0.5, c='lime', size=96),
    tx('-7,4 TRIỆU', T(12, 1), y=0.63, c='red', size=100),
    tx('chỉ vì chênh lệch thu hẹp', T(12, 1, 2.0), y=0.71, size=38, upper=False),
]))
B.append(dict(**{'from': T(13)}, items=[
    tx('NGƯỜI MUA VÀNG VẬT CHẤT', T(13), y=0.16, size=50),
    tx('CẦN THEO DÕI 2 THỨ', T(13, 0, 1.6), y=0.23, c='yellow', size=58),
    ph('cp/vtc24/g05_can_vang.jpg', T(13, 1), cap='giá thế giới + chênh lệch nội địa', capc='lime', y=0.42, w=0.54),
]))
B.append(dict(**{'from': T(14)}, trans='through', items=[
    chip('KHOẢNG MUA – BÁN', T(14), y=0.13),
    ph(P + 'g03_mua_ban.jpg', T(15), cap='132,5 mua vào · 136,5 bán ra', capc='yellow', y=0.3, w=0.52),
    tx('-4 TRIỆU', T(15, 1), y=0.5, c='red', size=110),
    tx('MỖI LƯỢNG NGAY KHI MUA', T(15, 1, 1.6), y=0.58, size=44),
    box('MUA XONG BÁN NGAY = BẤT LỢI', T(16), y=0.68, c='red', size=40),
]))
B.append(dict(**{'from': T(17)}, items=[
    tx('VÀNG CÒN ĐÁNG MUA?', T(17), y=0.16, c='yellow', size=70),
    ph(P + 'g04_tinh_toan.jpg', T(18), cap='phân bổ · bảo toàn dài hạn', capc='lime', y=0.34, w=0.52),
    box('KHÔNG PHẢI GIÁ NÀO CŨNG TỐT', T(19), y=0.53, c='red'),
    tx('chênh lệch cao → bớt kỳ vọng lời ngắn hạn', T(20, 1), y=0.62, size=36, upper=False),
]))
B.append(dict(**{'from': T(21)}, trans='through', zoom=1.0, items=[
    chip('CÓ 136,5 TRIỆU TRONG TAY', T(22), y=0.14),
    box('MUA SJC HÔM NAY', T(22, 1), x=0.5, y=0.24, c='lime'),
    tx('hay', T(22, 2), y=0.31, size=42, upper=False),
    box('CHỜ CHÊNH LỆCH THU HẸP', T(22, 2, 0.6), x=0.5, y=0.38, c='yellow'),
    ph(P + 'g05_phan_van.jpg', T(23), cap='để lại quan điểm của bạn', capc='yellow', y=0.54, w=0.46),
    tx('RỦI RO LỚN NHẤT: MUA QUÁ ĐẮT', T(24, 2), y=0.69, c='red', size=46),
    tx(DIS, T(24, 2, 1.6), y=0.76, size=32, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
