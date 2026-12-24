"""vtc61 – "Vía Thần Tài năm ngoái 185 triệu, giờ còn 134,5 triệu: bài học là gì?" (KỊCH BẢN NHÂN VIÊN – Drive "2412_TRUA_FN_VIA THAN TAI NAM NGOAI 185TR, NAM NAY CON 132,5TR: BAI HOC LA GI", giữ nguyên văn, chỉ đổi cách viết số; giọng Vbee Mạnh Dũng) – @financialnews88888, trưa 24/12/2026.
Dùng: python3 vtc61_via_than_tai_185.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc61/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('VÍA THẦN TÀI 185 → 134,5', 0, y=0.13),
    ph(P + 'g01_via_than_tai.jpg', 0, cap='xếp hàng ngày vía', capc='yellow', y=0.31, w=0.6),
    tx('185 TRIỆU', T(0, 1), y=0.5, c='red', size=64),
    tx('CÒN 134,5 TRIỆU', T(1, 1), y=0.58, c='lime', size=54),
    box('MẤT BAO NHIÊU?', T(2, 1), y=0.68, c='red', size=56),
    tx('LỊCH SỬ CÓ LẶP LẠI?', T(3), y=0.77, c='yellow', size=42),
]))
B.append(dict(**{'from': T(4)}, trans='through', items=[
    chip('NGÀY 26/2/2026', T(4), y=0.13),
    ph('cp/vtc32/g02_bang_gia.jpg', T(4), cap='đúng ngày vía Thần Tài', capc='yellow', y=0.3, w=0.58),
    tx('MUA 182', T(4, 3), x=0.3, y=0.48, c='lime', size=56),
    tx('BÁN 185', T(4, 3, 2.4), x=0.72, y=0.48, c='red', size=56),
    tx('THẾ GIỚI +50 USD', T(5, 1), y=0.57, c='yellow', size=46),
    tx('5.192,9 USD/OUNCE', T(5, 2), y=0.64, size=44),
    box('VẪN KHÔNG CHẮC CÓ LÃI', T(6, 1), y=0.73, c='red', size=42),
]))
B.append(dict(**{'from': T(7)}, items=[
    chip('NGÀY 23/12/2026', T(7), y=0.13),
    ph(P + 'g02_dinh_roi.jpg', T(7), cap='từ đỉnh rơi xuống', capc='red', y=0.3, w=0.58),
    tx('MUA 130,5', T(7, 1), x=0.3, y=0.48, c='lime', size=54),
    tx('BÁN 134,5', T(7, 1, 3.0), x=0.72, y=0.48, c='red', size=54),
    tx('CHÊNH LỆCH: 3 TRIỆU', T(8, 1), y=0.57, c='yellow', size=46),
    box('→ NAY 4 TRIỆU', T(9, 1), y=0.66, c='red', size=52),
]))
B.append(dict(**{'from': T(10)}, trans='through', items=[
    chip('CÁI BẪY THỨ HAI', T(10), y=0.13),
    ph('cp/vtc27/g04_bay.jpg', T(10), cap='chi phí giao dịch', capc='yellow', y=0.3, w=0.56),
    tx('BIẾN ĐỘNG GIÁ', T(10), y=0.48, c='yellow', size=48),
    tx('+ CHI PHÍ LỚN HƠN', T(10, 1), y=0.56, c='red', size=48),
    box('MỖI LOẠI VÀNG MỘT GIÁ', T(10, 3), y=0.66, c='lime', size=44),
]))
B.append(dict(**{'from': T(11)}, items=[
    chip('CÙNG THỜI ĐIỂM', T(11), y=0.13),
    ph(P + 'g03_ba_loai_vang.jpg', T(11), cap='giá bán ra', capc='yellow', y=0.3, w=0.58),
    tx('MIẾNG SJC  134,5', T(11, 1), y=0.47, c='red', size=48),
    tx('NHẪN DOJI  ~133,8', T(11, 2), y=0.54, c='yellow', size=48),
    tx('NHẪN PNJ  ~129', T(11, 3), y=0.61, c='lime', size=48),
    box('LỆCH 5,5 TRIỆU', T(11, 4), y=0.71, c='red', size=54),
]))
B.append(dict(**{'from': T(12)}, trans='through', items=[
    chip('HỎI ĐÚNG CÂU', T(12), y=0.13),
    ph('cp/vtc34/g03_hai_tiem.jpg', T(12), cap='mua ở đâu, bán ở đâu', capc='yellow', y=0.3, w=0.56),
    tx('ĐỪNG CHỈ HỎI TĂNG HAY GIẢM', T(12, 1), y=0.48, c='red', size=38, maxw=0.9),
    tx('LOẠI VÀNG NÀO?', T(13), y=0.56, c='yellow', size=46),
    tx('THƯƠNG HIỆU NÀO?', T(13, 1), y=0.63, c='yellow', size=46),
    box('BÁN LẠI Ở ĐÂU?', T(13, 1, 1.6), y=0.72, c='lime', size=50),
]))
B.append(dict(**{'from': T(14)}, items=[
    chip('PHÉP TÍNH 1', T(14), y=0.13),
    ph('cp/vtc40/g01_dinh_nui.jpg', T(15), cap='mua đúng ngày vía', capc='yellow', y=0.3, w=0.56),
    tx('MUA 185', T(15, 1), x=0.3, y=0.48, c='red', size=56),
    tx('BÁN 130,5', T(16), x=0.72, y=0.48, c='lime', size=56),
    box('CHÊNH 54,5 TRIỆU', T(17), y=0.58, c='red', size=56),
    tx('VÍ DỤ MUA ĐÚNG GIÁ BÁN RA HÔM ĐÓ', T(18), y=0.68, size=32, maxw=0.9),
    tx('KHÔNG ĐẠI DIỆN CHO TẤT CẢ', T(18, 1), y=0.74, c='yellow', size=32, maxw=0.9),
]))
B.append(dict(**{'from': T(19)}, trans='through', items=[
    chip('PHÉP TÍNH 2', T(19), y=0.13),
    ph('cp/vtc32/g04_quay_ban.jpg', T(19), cap='mua rồi bán ngay', capc='yellow', y=0.3, w=0.56),
    tx('MUA 134,5', T(19, 2), x=0.3, y=0.48, c='red', size=54),
    tx('BÁN 130,5', T(19, 2, 3.2), x=0.72, y=0.48, c='lime', size=54),
    box('MẤT 4 TRIỆU', T(19, 3), y=0.58, c='red', size=58),
    tx('NĂM NGOÁI CHỈ 3 TRIỆU', T(20, 1), y=0.67, c='yellow', size=42),
]))
B.append(dict(**{'from': T(21)}, items=[
    chip('PHÉP TÍNH 3 · 5 LƯỢNG', T(21), y=0.13),
    ph('cp/vtc58/g01_nam_luong.jpg', T(21), cap='5 lượng vàng', capc='yellow', y=0.3, w=0.58),
    tx('SJC 134,5', T(21, 2), x=0.3, y=0.48, c='red', size=52),
    tx('PNJ 129', T(21, 2, 3.0), x=0.72, y=0.48, c='lime', size=52),
    box('CHÊNH 27,5 TRIỆU', T(21, 2, 5.5), y=0.58, c='red', size=56),
    tx('SẢN PHẨM KHÁC NHAU, KHÔNG TƯƠNG ĐƯƠNG', T(22, 1), y=0.68, size=30, maxw=0.9),
]))
B.append(dict(**{'from': T(23)}, trans='through', items=[
    chip('VÍA THẦN TÀI 2027', T(23), y=0.13),
    ph(P + 'g04_lich_tet.jpg', T(23), cap='thứ Hai, ngày 15/2', capc='lime', y=0.3, w=0.58),
    tx('THỜI ĐIỂM + GIÁ MUA', T(23, 1), y=0.48, c='yellow', size=44),
    tx('+ GIÁ BÁN + LOẠI VÀNG', T(23, 2), y=0.55, c='yellow', size=44),
    box('THỨ HAI · 15/2/2027', T(23, 3), y=0.65, c='lime', size=48),
]))
B.append(dict(**{'from': T(24)}, items=[
    chip('TRƯỚC KHI MUA', T(24), y=0.13),
    ph('cp/vtc42/g04_thoi_gian.jpg', T(24), cap='tiền chưa cần dùng?', capc='yellow', y=0.3, w=0.56),
    tx('GIÁ GIẢM 20–30 TRIỆU', T(24, 1), y=0.48, c='red', size=48),
    tx('BẠN CÓ BÌNH TĨNH?', T(24, 2), y=0.56, c='yellow', size=48),
    box('TIỀN NHÀN RỖI DÀI HẠN?', T(25), y=0.66, c='lime', size=44),
]))
B.append(dict(**{'from': T(26)}, trans='through', zoom=1.0, items=[
    chip('THEO BẠN?', T(26), y=0.13),
    ph(P + 'g05_dam_dong.jpg', T(26), capc='yellow', y=0.27, w=0.5),
    tx('TÍCH LŨY TÀI SẢN?', T(26, 1), y=0.45, c='lime', size=48),
    tx('HAY TRẢ TIỀN CHO ĐÁM ĐÔNG?', T(26, 2), y=0.53, c='red', size=40, maxw=0.9),
    tx(DIS, T(26, 2, 3.0), y=0.66, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
