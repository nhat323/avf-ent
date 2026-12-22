"""vtc55 – "5 thứ cần theo dõi với vàng năm 2027" (KỊCH BẢN NHÂN VIÊN, Drive 2212_TOI_FN, giữ nguyên văn; chủ duyệt sửa câu mở "Ngày cuối cùng của năm 2026 đã đến" → "Năm 2026 sắp khép lại") – @financialnews88888, tối 22/12.
Dùng: python3 vtc55_5_dieu_theo_doi_2027.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc55/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('VÀNG 2027', 0, y=0.13),
    ph(P + 'g01_nga_ba_2027.jpg', 0, cap='rơi tiếp hay bật tăng?', capc='yellow', y=0.31, w=0.6),
    tx('5 THỨ CẦN THEO DÕI', 0.4, y=0.49, c='yellow', size=64, maxw=0.9),
    tx('VỚI VÀNG NĂM 2027', 0.9, y=0.57, c='white', size=56, maxw=0.9),
    tx('-35% TỪ ĐỈNH', T(1), y=0.67, c='red', size=62),
    box('RƠI TIẾP HAY BẬT TĂNG?', T(1, 1), y=0.76, c='yellow', size=44),
]))
B.append(dict(**{'from': T(2)}, items=[
    chip('NGUỒN', T(2), y=0.13),
    tx('HỘI ĐỒNG VÀNG THẾ GIỚI', T(2, 1), y=0.32, size=46, maxw=0.9),
    tx('JPMORGAN', T(2, 2), y=0.4, c='yellow', size=52),
    tx('ING · STATE STREET', T(2, 3), y=0.48, c='yellow', size=52),
    box('5 THỨ BẮT BUỘC THEO DÕI', T(2, 4), y=0.6, c='lime', size=44),
]))
B.append(dict(**{'from': T(3)}, trans='through', items=[
    chip('THỨ NHẤT · LÃI SUẤT FED', T(3), y=0.13),
    ph('cp/vtc23/g04_fed.jpg', T(3), cap='Fed', capc='yellow', y=0.3, w=0.54),
    tx('2 LẦN TĂNG NĂM NAY', T(4), y=0.47, c='red', size=50),
    tx('LO THÊM 2 LẦN ĐẦU 2027', T(4, 1), y=0.54, c='red', size=46, maxw=0.9),
    tx('NGẮN HẠN: ĐÈ GIÁ VÀNG', T(5, 1), y=0.62, size=44, maxw=0.9),
    box('KHÔNG CẦN FED CẮT LÃI', T(6, 1), y=0.71, c='lime', size=42),
    tx('chỉ cần lạm phát hạ, đỉnh lãi suất ở gần', T(7), y=0.79, size=32, upper=False),
]))
B.append(dict(**{'from': T(8)}, items=[
    chip('THỨ HAI · ĐÔ LA, DẦU', T(8), y=0.13),
    ph(P + 'g02_gian_dau.jpg', T(8), cap='giá dầu', capc='red', y=0.3, w=0.54),
    tx('2026: DẦU ↑ LẠM PHÁT ↑ ĐÔ LA ↑', T(9, 1), y=0.47, c='red', size=40, maxw=0.92),
    tx('2027: CĂNG THẲNG HẠ, ĐÔ LA YẾU', T(10, 1), y=0.56, c='lime', size=40, maxw=0.92),
    box('VÀNG CÓ NỀN HỒI PHỤC', T(10, 2), y=0.64, c='lime', size=42),
    tx('DẦU CÒN NÓNG: ÁP LỰC CÒN', T(11, 1), y=0.73, c='red', size=42, maxw=0.9),
]))
B.append(dict(**{'from': T(12)}, trans='through', items=[
    chip('THỨ BA · NHTW', T(12), y=0.13),
    ph(P + 'g03_phao_cuu_sinh.jpg', T(13), cap='chiếc phao cứu sinh', capc='yellow', y=0.3, w=0.56),
    tx('MUA RÒNG', T(14), y=0.48, size=46),
    tx('675 TẤN', T(14, 0, 1.5), y=0.57, c='yellow', size=120),
    tx('9 tháng đầu năm 2026', T(14, 0, 2.5), y=0.65, size=32, upper=False),
]))
B.append(dict(**{'from': T(15)}, items=[
    chip('THỨ TƯ · 3 KỊCH BẢN WGC', T(15), y=0.13),
    ph(P + 'g04_ba_con_duong.jpg', T(15), capc='yellow', y=0.27, w=0.5),
    tx('CƠ SỞ', T(16, 1), x=0.27, y=0.44, size=44),
    tx('ĐI NGANG ±5%', T(16, 1, 1.5), x=0.68, y=0.44, c='yellow', size=46),
    tx('TIÊU CỰC', T(16, 2), x=0.27, y=0.52, size=44),
    tx('-10 ĐẾN -15%', T(16, 2, 1.0), x=0.68, y=0.52, c='red', size=46),
    tx('TÍCH CỰC', T(16, 3), x=0.27, y=0.6, size=44),
    tx('+10 ĐẾN +20%', T(16, 3, 1.0), x=0.68, y=0.6, c='lime', size=46),
]))
B.append(dict(**{'from': T(17)}, trans='through', items=[
    chip('NGÂN HÀNG LỚN', T(17), y=0.13),
    tx('JPMORGAN · ING', T(18), y=0.3, size=50),
    tx('4.500', T(18, 0, 2.5), y=0.4, c='lime', size=130),
    tx('quý 4/2027', T(18, 0, 4.0), y=0.48, size=34, upper=False),
    tx('STATE STREET', T(19), y=0.58, size=50),
    tx('5.000', T(19, 0, 1.5), y=0.68, c='yellow', size=130),
    tx('nếu nới lỏng tiền tệ mạnh', T(19, 0, 2.5), y=0.76, size=32, upper=False),
]))
B.append(dict(**{'from': T(20)}, items=[
    chip('THỨ NĂM · CHÊNH LỆCH', T(20), y=0.13),
    ph('cp/vtc30/g02_quay_vang.jpg', T(20), cap='giá trong nước', capc='red', y=0.3, w=0.54),
    tx('SJC CAO HƠN THẾ GIỚI', T(21), y=0.47, size=46, maxw=0.9),
    tx('~20 TRIỆU', T(21, 1, 1.5), y=0.56, c='red', size=110),
    tx('/ lượng', T(21, 1, 2.5), y=0.63, size=34, upper=False),
    box('CHÊNH THU HẸP = VẪN LỖ', T(22, 2), y=0.72, c='red', size=42),
]))
B.append(dict(**{'from': T(23)}, trans='through', zoom=1.0, items=[
    chip('VẬY NÊN LÀM GÌ?', T(23), y=0.13),
    ph(P + 'g05_tich_luy.jpg', T(24), cap='tích lũy đều đặn', capc='lime', y=0.3, w=0.56),
    tx('KHÔNG DỒN TIỀN BẮT ĐÁY', T(24), y=0.47, c='red', size=48, maxw=0.9),
    tx('CHIA NHỎ VỐN', T(25), y=0.55, c='lime', size=56),
    tx('TÍCH LŨY 6–12 THÁNG', T(25, 0, 2.0), y=0.62, c='lime', size=50),
    box('ĐẦU LẠNH · QUẢN TRỊ RỦI RO', T(26, 1), y=0.71, c='yellow', size=40),
    tx(DIS, T(27), y=0.8, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
