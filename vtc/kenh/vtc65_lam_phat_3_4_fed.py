"""vtc65 – "Lạm phát Mỹ neo ở 3,4%: Fed có thể tăng lãi suất, vàng sẽ ra sao?" (KỊCH BẢN NHÂN VIÊN – Drive "2512_TRUA_FN_ FED DE XUAT TANG LAI SUAT, VANG SE RA SAO?", giữ nguyên văn, chỉ đổi cách viết số; giọng Vbee Mạnh Dũng) – @financialnews88888, trưa 25/12/2026.
Dùng: python3 vtc65_lam_phat_3_4_fed.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc65/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('LẠM PHÁT MỸ NEO CAO', 0, y=0.13),
    ph('cp/vtc39/g03_lai_suat.jpg', 0, cap='lạm phát lõi Mỹ', capc='red', y=0.31, w=0.6),
    tx('3,4%', 0, x=0.3, y=0.5, c='red', size=80),
    tx('MỤC TIÊU 2%', T(0, 1), x=0.72, y=0.5, c='lime', size=44),
    box('85% CƯỢC FED TĂNG LÃI', T(1), y=0.61, c='red', size=46, maxw=0.92),
    tx('THÁNG 1/2027', T(1, 0, 3.0), y=0.69, c='yellow', size=44),
]))
B.append(dict(**{'from': T(2)}, trans='through', items=[
    chip('NGƯỜI CẦM VÀNG?', T(2), y=0.13),
    ph('cp/vtc63/g01_dat_cuoc.jpg', T(2), cap='bài toán nào?', capc='yellow', y=0.31, w=0.58),
    tx('NẾU THÀNH SỰ THẬT...', T(2), y=0.5, c='yellow', size=46, maxw=0.9),
    tx('BÀI TOÁN NÀO?', T(2, 1), y=0.59, c='red', size=60),
]))
B.append(dict(**{'from': T(3)}, items=[
    chip('DỮ LIỆU 23/12', T(3), y=0.13),
    ph('cp/vtc63/g02_bao_cao.jpg', T(3), cap='Cục Phân tích Kinh tế Mỹ', capc='yellow', y=0.31, w=0.58),
    tx('PCE THÁNG 11', T(4, 1), y=0.5, size=48),
    tx('+3,8%', T(4, 1, 3.5), y=0.59, c='red', size=76),
    tx('SO VỚI CÙNG KỲ', T(4, 1, 4.5), y=0.67, c='yellow', size=36),
]))
B.append(dict(**{'from': T(5)}, trans='through', items=[
    chip('ĐÁNG CHÚ Ý', T(5), y=0.13),
    ph('cp/vtc37/g04_mua_sam.jpg', T(5), cap='giá cả vẫn nóng', capc='red', y=0.31, w=0.58),
    tx('PCE LÕI 3,4%', T(5, 1), y=0.5, c='red', size=66),
    box('CAO NHẤT TỪ 11/2023', T(5, 2), y=0.6, c='yellow', size=46),
]))
B.append(dict(**{'from': T(6)}, items=[
    chip('VÌ SAO CĂNG THẲNG?', T(6), y=0.13),
    ph('cp/vtc23/g04_fed.jpg', T(6), cap='thước đo Fed bám sát', capc='yellow', y=0.31, w=0.58),
    tx('THEO THÁNG ĐÃ DỊU', T(8, 1), y=0.49, c='lime', size=42, maxw=0.9),
    tx('TOÀN PHẦN +0,1%', T(8, 2), x=0.5, y=0.56, c='lime', size=40),
    tx('LÕI +0,2%', T(8, 3), x=0.5, y=0.63, c='lime', size=40),
    box('THEO NĂM VẪN RẤT NÓNG', T(8, 4), y=0.72, c='red', size=42, maxw=0.92),
]))
B.append(dict(**{'from': T(9)}, trans='through', items=[
    chip('THỊ TRƯỜNG ĐỊNH GIÁ', T(9), y=0.13),
    ph('cp/vtc31/g02_ngan_hang.jpg', T(9), cap='kỳ họp tháng 1/2027', capc='yellow', y=0.31, w=0.58),
    tx('85%', T(9, 0, 2.5), x=0.3, y=0.5, c='red', size=80),
    tx('+0,25 ĐIỂM %', T(9, 0, 5.5), x=0.7, y=0.5, c='yellow', size=46),
    tx('TIỀN GỬI, TRÁI PHIẾU HẤP DẪN HƠN', T(10, 1), y=0.6, c='lime', size=34, maxw=0.92),
    box('VÀNG KHÔNG TRẢ LÃI', T(10, 3), y=0.69, c='red', size=48),
]))
B.append(dict(**{'from': T(11)}, items=[
    chip('NHƯNG HÃY TỈNH TÁO', T(11), y=0.13),
    ph('cp/vtc31/g05_hai_nga.jpg', T(11), cap='có thể đảo chiều', capc='yellow', y=0.31, w=0.58),
    tx('85% = KỲ VỌNG', T(11, 1), y=0.5, c='yellow', size=54),
    box('KHÔNG PHẢI QUYẾT ĐỊNH', T(11, 2), y=0.6, c='red', size=44, maxw=0.92),
]))
B.append(dict(**{'from': T(12)}, trans='through', items=[
    chip('3 PHÉP TÍNH · 1 LƯỢNG', T(12), y=0.13),
    ph('cp/vtc64/g03_vi_tien.jpg', T(12), cap='SJC 135,5 triệu', capc='yellow', y=0.31, w=0.58),
    tx('1. GIẢM 5%: −6,78 TRIỆU', T(13, 2), y=0.5, c='red', size=44, maxw=0.92),
    tx('2. GIẢM 10%: −13,55 TRIỆU', T(14, 1), y=0.59, c='red', size=44, maxw=0.92),
]))
B.append(dict(**{'from': T(15)}, items=[
    chip('CẦM 5 LƯỢNG', T(15), y=0.13),
    ph('cp/vtc58/g01_nam_luong.jpg', T(15), cap='5 lượng SJC', capc='yellow', y=0.31, w=0.58),
    box('−67,75 TRIỆU', T(15, 1), y=0.5, c='red', size=70),
    tx('+ CHÊNH LỆCH MUA – BÁN', T(15, 2), y=0.61, c='yellow', size=40, maxw=0.92),
]))
B.append(dict(**{'from': T(16)}, trans='through', items=[
    chip('3. CHI PHÍ CƠ HỘI', T(16), y=0.13),
    ph('cp/vtc42/g03_gui_tiet_kiem.jpg', T(16), cap='gửi tiết kiệm 1 tỷ', capc='lime', y=0.31, w=0.58),
    tx('LÃI MINH HỌA 5%/NĂM', T(17), y=0.5, c='yellow', size=44, maxw=0.92),
    tx('≈ +50 TRIỆU / NĂM', T(17, 1), y=0.59, c='lime', size=54),
    tx('VÀNG PHẢI TĂNG BÙ CẢ 2 KHOẢN', T(18, 1), y=0.68, c='red', size=36, maxw=0.92),
]))
B.append(dict(**{'from': T(19)}, items=[
    chip('ĐỪNG CHỈ NHÌN BẢNG GIÁ', T(19), y=0.13),
    ph('cp/vtc63/g03_chi_phi_co_hoi.jpg', T(19), cap='sức mạnh của lãi suất', capc='yellow', y=0.31, w=0.58),
    box('NHỚ SỨC MẠNH LÃI SUẤT', T(19, 1), y=0.52, c='yellow', size=46, maxw=0.92),
]))
B.append(dict(**{'from': T(20)}, trans='through', items=[
    chip('TỰ HỎI 2 CÂU', T(20), y=0.13),
    ph('cp/vtc58/g04_tu_hoi.jpg', T(20), cap='trước khi mua thêm', capc='yellow', y=0.31, w=0.58),
    tx('1. GIỮ DÀI HẠN', T(21, 1), y=0.49, c='lime', size=44),
    tx('HAY LƯỚT THEO FED?', T(21, 2), y=0.56, c='yellow', size=42),
    tx('2. VÀNG CHỈNH 10%', T(22, 1), y=0.64, c='red', size=44),
    box('CÓ PHẢI BÁN THÁO?', T(22, 2), y=0.73, c='red', size=46),
]))
B.append(dict(**{'from': T(23)}, trans='through', zoom=1.0, items=[
    chip('BẠN NGHĨ SAO?', T(23), y=0.13),
    ph('cp/vtc29/g03_cho_tin.jpg', T(23), capc='yellow', y=0.27, w=0.5),
    tx('FED ĐÈ VÀNG 2027?', T(23, 1), y=0.45, c='red', size=44, maxw=0.9),
    tx('HAY ĐÃ PHẢN ÁNH SẴN?', T(23, 2), y=0.53, c='lime', size=42, maxw=0.9),
    tx(DIS, T(24), y=0.66, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
