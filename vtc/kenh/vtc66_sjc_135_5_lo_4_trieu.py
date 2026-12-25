"""vtc66 – "SJC neo mốc 135,5 triệu: người mua đang lời hay vừa rút ví đã lỗ 4 triệu?" (KỊCH BẢN NHÂN VIÊN – Drive "2512_TRUA_FF_ SJC NEO MOC 135,5", giữ nguyên văn, chỉ đổi cách viết số; giọng Vbee Mạnh Dũng) – @firefighter88888, trưa 25/12/2026.
Dùng: python3 vtc66_sjc_135_5_lo_4_trieu.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('SJC NEO MỐC 135,5', 0, y=0.13),
    ph('cp/vtc60/g01_mat_ngay.jpg', 0, cap='vừa rút ví đã lỗ?', capc='red', y=0.31, w=0.6),
    tx('+1 TRIỆU/LƯỢNG', 0, y=0.5, c='lime', size=52),
    tx('135,5 TRIỆU', T(0, 0, 3.5), y=0.59, c='yellow', size=62),
    box('MUA RỒI BÁN: −4 TRIỆU', T(2, 1), y=0.69, c='red', size=46, maxw=0.92),
]))
B.append(dict(**{'from': T(3)}, trans='through', items=[
    chip('TIỀN LỜI HAY ẢO GIÁC?', T(3), y=0.13),
    ph('cp/vtc32/g02_bang_gia.jpg', T(3), cap='bảng điện tử', capc='yellow', y=0.31, w=0.58),
    tx('TIỀN LỜI THẬT?', T(3), y=0.5, c='lime', size=52),
    tx('HAY CHI PHÍ NGẦM?', T(3, 1), y=0.59, c='red', size=52),
]))
B.append(dict(**{'from': T(4)}, items=[
    chip('BẢNG GIÁ SÁNG 25/12', T(4), y=0.13),
    ph('cp/vtc34/g03_hai_tiem.jpg', T(4), cap='vàng miếng SJC', capc='yellow', y=0.31, w=0.58),
    tx('MUA VÀO 131,5', T(5, 1, 1.5), y=0.5, c='lime', size=56),
    tx('BÁN RA 135,5', T(5, 1, 6.0), y=0.59, c='red', size=56),
    tx('+1 TRIỆU CẢ 2 CHIỀU', T(6), y=0.68, c='yellow', size=40, maxw=0.92),
]))
B.append(dict(**{'from': T(7)}, trans='through', items=[
    chip('CÁI BẪY DỄ BỎ QUA', T(7), y=0.13),
    ph('cp/vtc59/g03_bay_vi_tien.jpg', T(7), cap='chênh lệch mua – bán', capc='red', y=0.31, w=0.58),
    box('CHÊNH LỆCH MUA – BÁN', T(7, 1), y=0.5, c='red', size=48, maxw=0.92),
    tx('TĂNG GIÁ BÁN ≠ MUA LẠI GIÁ ĐÓ', T(8), y=0.6, c='yellow', size=36, maxw=0.92),
]))
B.append(dict(**{'from': T(9)}, items=[
    chip('THẾ GIỚI 24/12', T(9), y=0.13),
    ph('cp/vtc31/g04_phien_my.jpg', T(9), cap='cuối phiên 24/12', capc='yellow', y=0.31, w=0.58),
    tx('~3.637 USD/OZ', T(9, 2, 2.5), y=0.5, c='yellow', size=56),
    tx('+0,4%', T(9, 3), y=0.59, c='lime', size=54),
]))
B.append(dict(**{'from': T(10)}, trans='through', items=[
    chip('KHÔNG CÙNG MỘT NHỊP', T(10), y=0.13),
    ph('cp/vtc59/g01_bang_ty_gia.jpg', T(10), cap='SJC theo nhịp riêng', capc='yellow', y=0.31, w=0.58),
    tx('TỶ GIÁ', T(10, 1, 1.6), y=0.5, c='yellow', size=48),
    tx('NGUỒN CUNG', T(10, 2), y=0.58, c='yellow', size=48),
    tx('TÂM LÝ NỘI ĐỊA', T(10, 2, 0.9), y=0.66, c='yellow', size=48),
]))
B.append(dict(**{'from': T(11)}, items=[
    chip('PHÉP TÍNH 1 · 1 LƯỢNG', T(11), y=0.13),
    ph('cp/vtc60/g04_ban_lai.jpg', T(11), cap='mua rồi bán lại ngay', capc='yellow', y=0.31, w=0.58),
    tx('MUA 135,5', T(12, 1), x=0.3, y=0.5, c='yellow', size=48),
    tx('BÁN 131,5', T(12, 2), x=0.72, y=0.5, c='lime', size=48),
    box('LỖ NGAY 4 TRIỆU', T(12, 3), y=0.61, c='red', size=56),
]))
B.append(dict(**{'from': T(13)}, trans='through', items=[
    chip('PHÉP TÍNH 2 · HÒA VỐN', T(13), y=0.13),
    ph('cp/vtc29/g04_ba_moc.jpg', T(13), cap='mốc phải leo qua', capc='yellow', y=0.31, w=0.58),
    tx('4 / 135,5 ≈ 2,95%', T(13, 2), y=0.49, c='yellow', size=48),
    tx('PHẢI TĂNG HƠN 3,04%', T(13, 4), y=0.58, c='red', size=48, maxw=0.92),
    box('VƯỢT 139,5 TRIỆU', T(13, 5), y=0.68, c='lime', size=54),
    tx('nếu biên độ 4 triệu giữ nguyên', T(13, 7), y=0.76, size=30, upper=False, w='Medium'),
]))
B.append(dict(**{'from': T(14)}, items=[
    chip('PHÉP TÍNH 3 · 5 LƯỢNG', T(14), y=0.13),
    ph('cp/vtc60/g03_mot_ty.jpg', T(14), cap='gom 5 lượng', capc='yellow', y=0.31, w=0.58),
    tx('CHI 677,5 TRIỆU', T(14, 2), y=0.49, c='yellow', size=50),
    tx('THU VỀ 657,5 TRIỆU', T(15), y=0.58, c='lime', size=50),
    box('CHÊNH 20 TRIỆU', T(16), y=0.68, c='red', size=60),
]))
B.append(dict(**{'from': T(17)}, trans='through', items=[
    chip('NGƯỜI MUA THÔNG MINH', T(17), y=0.13),
    ph('cp/vtc60/g02_hai_muc_gia.jpg', T(17), cap='đừng chỉ nhìn giá bán ra', capc='yellow', y=0.31, w=0.58),
    box('NHÌN CẢ GIÁ MUA VÀO', T(17), y=0.52, c='yellow', size=48, maxw=0.92),
]))
B.append(dict(**{'from': T(18)}, items=[
    chip('DỪNG LẠI 30 GIÂY', T(18), y=0.13),
    ph('cp/vtc28/g04_dong_ho_cat.jpg', T(18), cap='tự kiểm tra 2 câu', capc='yellow', y=0.31, w=0.58),
    tx('1. GIỮ DÀI HẠN?', T(19, 1), y=0.49, c='lime', size=46),
    tx('HAY PHẢI BÁN GẤP?', T(19, 2), y=0.57, c='red', size=44),
    tx('2. TIN VƯỢT 139,5 TRIỆU?', T(20, 1), y=0.66, c='yellow', size=42, maxw=0.92),
]))
B.append(dict(**{'from': T(21)}, trans='through', zoom=1.0, items=[
    chip('BẠN NGHĨ SAO?', T(21), y=0.13),
    ph('cp/vtc35/g05_binh_tinh.jpg', T(21), capc='yellow', y=0.27, w=0.5),
    tx('CƠ HỘI TÍCH LŨY?', T(21, 1), y=0.45, c='lime', size=44, maxw=0.9),
    tx('HAY GIÁ QUÁ ĐẮT?', T(21, 2), y=0.53, c='red', size=44, maxw=0.9),
    tx(DIS, T(22), y=0.66, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
