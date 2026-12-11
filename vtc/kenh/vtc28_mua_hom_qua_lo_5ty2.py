"""vtc28 – "Mua vàng hôm qua, hôm nay lỗ 5,2 triệu" (tác vụ tự động 11/12/2026, bài 2) – @firefighter88888.
Số liệu: SJC 11/12 (131,3/135,3; hôm qua 132,5/136,5), Twelve Data XAU 18:00, tỷ giá VCB 26.300. Dùng: python3 vtc28_mua_hom_qua_lo_5ty2.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc28/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('MUA VÀNG SJC HÔM QUA', 0, y=0.14),
    tx('-5,2 TRIỆU', 0, y=0.23, c='red', size=120),
    ph(P + 'g01_quay_vang.jpg', 0, cap='mỗi lượng, chỉ sau một đêm', capc='red', y=0.43, w=0.56),
]))
B.append(dict(**{'from': T(1)}, trans='through', items=[
    chip('SJC 10/12 → 11/12', T(1), y=0.12),
    tx('HÔM QUA BÁN RA', T(1, 1), x=0.27, y=0.2, size=34),
    tx('136,5', T(1, 1, 0.8), x=0.27, y=0.27, c='yellow', size=96),
    tx('HÔM NAY MUA VÀO', T(2, 1), x=0.73, y=0.2, size=34),
    tx('131,3', T(2, 1, 0.8), x=0.73, y=0.27, c='red', size=96),
    ph(P + 'g02_qua_dem.jpg', T(3), cap='chuyện gì xảy ra sau một đêm?', capc='yellow', y=0.5, w=0.52),
]))
B.append(dict(**{'from': T(4)}, items=[
    chip('THỨ NHẤT · THẾ GIỚI', T(4), y=0.13),
    ph('cp/vtc27/g01_vang_roi.jpg', T(4, 1), cap='sau khi FED tăng lãi suất', capc='red', y=0.31, w=0.54),
    tx('-174 USD/oz', T(5, 1), y=0.5, c='red', size=90),
    tx('từ đỉnh tối qua → đáy trưa nay', T(5, 1, 1.0), y=0.57, size=34, upper=False),
    tx('≈ -5,5 TRIỆU/LƯỢNG', T(5, 2), y=0.66, c='red', size=62),
]))
B.append(dict(**{'from': T(6)}, trans='through', items=[
    chip('THỨ HAI · TRONG NƯỚC', T(6), y=0.13),
    tx('CHỈ -1,2 TRIỆU', T(6, 1), y=0.23, c='yellow', size=86),
    tx('VÀNG MIẾNG SJC', T(7, 1), y=0.35, size=40),
    tx('131,3 – 135,3', T(7, 1, 0.8), y=0.42, c='lime', size=84),
    tx('NHẪN SJC', T(8, 1), y=0.53, size=40),
    tx('131,1 – 135,1', T(8, 1, 0.8), y=0.6, c='lime', size=84),
    tx('triệu đồng/lượng · mua vào – bán ra', T(8, 1, 1.6), y=0.68, size=32, upper=False),
]))
B.append(dict(**{'from': T(9)}, items=[
    chip('THỨ BA · KHOẢNG CÁCH', T(9), y=0.12),
    tx('THẾ GIỚI 3.734 USD/oz', T(10), y=0.21, size=46),
    tx('tỷ giá bán VCB 26.300', T(10, 0, 3.0), y=0.27, size=34, upper=False),
    tx('≈ 118,4', T(10, 1), y=0.37, c='lime', size=100),
    tx('triệu đồng/lượng quy đổi', T(10, 1, 1.0), y=0.44, size=34, upper=False),
    tx('SJC 135,3', T(11), y=0.53, c='yellow', size=76),
    box('ĐẮT HƠN ~16,9 TRIỆU', T(11, 0, 1.5), y=0.63, c='red'),
]))
B.append(dict(**{'from': T(12)}, trans='through', items=[
    chip('PHÉP TÍNH CHO 3 NHÓM', T(12), y=0.13),
    ph(P + 'g03_ba_nhom.jpg', T(12), cap='người mua · người giữ · người chờ', capc='yellow', y=0.31, w=0.54),
    tx('1. NGƯỜI MUA HÔM QUA', T(13), y=0.5, size=46),
    tx('136,5 → 131,3', T(13, 1), y=0.58, c='yellow', size=74),
    tx('-5,2 TRIỆU', T(13, 3), y=0.67, c='red', size=96),
]))
B.append(dict(**{'from': T(14)}, items=[
    chip('2. NGƯỜI ĐANG GIỮ', T(14), y=0.13),
    tx('-1,2 TRIỆU', T(14, 1), y=0.23, c='yellow', size=96),
    tx('chỉ là một nhịp nhỏ', T(14, 1, 1.0), y=0.31, size=36, upper=False),
    ph(P + 'g05_khoang_cach.jpg', T(14, 2), cap='chênh 16,9 triệu có thể co lại', capc='red', y=0.5, w=0.54),
]))
B.append(dict(**{'from': T(15)}, trans='through', items=[
    chip('3. NGƯỜI ĐANG CHỜ', T(15), y=0.13),
    ph(P + 'g04_dong_ho_cat.jpg', T(15), cap='khoảng mua – bán 4 triệu', capc='yellow', y=0.31, w=0.52),
    tx('-4 TRIỆU', T(16, 1), y=0.5, c='red', size=120),
    tx('NGAY KHI MUA XONG', T(16, 1, 1.0), y=0.59, size=46),
]))
B.append(dict(**{'from': T(17)}, items=[
    chip('QUAN ĐIỂM CÁ NHÂN', T(17), y=0.12),
    tx('THẾ GIỚI GIỮ TRÊN 3.748', T(17, 1), y=0.22, c='lime', size=56),
    ic('right', T(17, 2), y=0.3, c='lime', size=80),
    tx('trong nước đi ngang / nhích nhẹ', T(17, 2, 0.4), y=0.37, size=38, upper=False),
    tx('THẾ GIỚI VỀ 3.643', T(18, 1), y=0.48, c='red', size=56),
    ic('down', T(18, 2), y=0.56, c='red', size=80),
    tx('trong nước còn dư địa giảm', T(18, 2, 0.4), y=0.63, size=38, upper=False),
    tx('vì chênh lệch đang rất cao', T(18, 3), y=0.7, c='yellow', size=40, upper=False),
]))
B.append(dict(**{'from': T(19)}, trans='through', items=[
    tx('ĐIỀU TÔI RÚT RA', T(19), y=0.16, c='yellow', size=62),
    ph('cp/vtc24/g05_can_vang.jpg', T(19, 1), cap='vàng vật chất', capc='lime', y=0.35, w=0.54),
    box('GIÁ MUA VÀO QUAN TRỌNG', T(19, 2), y=0.55, c='yellow'),
    tx('không kém xu hướng', T(19, 2, 1.0), y=0.63, size=40, upper=False),
]))
B.append(dict(**{'from': T(20)}, zoom=1.0, items=[
    tx('BẠN THUỘC NHÓM NÀO?', T(20), y=0.18, c='yellow', size=70),
    box('VỪA MUA', T(20, 2), y=0.28, c='red'),
    box('ĐANG GIỮ', T(20, 3), y=0.36, c='yellow'),
    box('ĐANG CHỜ', T(20, 4), y=0.44, c='lime'),
    tx('ĐỂ LẠI BÌNH LUẬN NHÉ', T(21), y=0.53, c='lime', size=46),
    tx('CHÊNH LỆCH QUYẾT ĐỊNH LỜI HAY LỖ', T(22, 2), y=0.62, c='white', size=44),
    tx(DIS, T(22, 2, 1.2), y=0.71, size=32, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
