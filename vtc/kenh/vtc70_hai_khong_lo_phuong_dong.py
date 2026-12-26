"""vtc70 – "Hai gã khổng lồ phương Đông đang nắm giữ sức mạnh của thị trường vàng?" (KỊCH BẢN NHÂN VIÊN – Drive "2612_TOI_FN_ HAI GA KHONG LO PHUONG DONG NAM GIU SUC MANH TT VANG", giữ nguyên văn, chỉ đổi cách viết số; giọng Vbee Mạnh Dũng) – @financialnews88888, tối 26/12/2026.
Dùng: python3 vtc70_hai_khong_lo_phuong_dong.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc70/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('2 GÃ KHỔNG LỒ VÀNG', 0, y=0.13),
    ph(P + 'g01_hai_khong_lo.jpg', 0, cap='ai đang ôm vàng nhiều nhất?', capc='yellow', y=0.31, w=0.6),
    tx('CHỈ CẦN HẮT HƠI', T(0, 0, 0.8), y=0.5, c='yellow', size=54),
    box('VÀNG THẾ GIỚI CHAO ĐẢO', T(0, 1), y=0.6, c='red', size=46, maxw=0.92),
]))
B.append(dict(**{'from': T(1)}, trans='through', items=[
    chip('KHÔNG PHẢI PHỐ WALL', T(1), y=0.13),
    ph('cp/vtc29/g02_chau_a.jpg', T(1), cap='hai thế lực phương Đông', capc='yellow', y=0.31, w=0.58),
    tx('TRUNG QUỐC', T(2, 1), y=0.49, c='red', size=60),
    tx('ẤN ĐỘ', T(2, 1, 0.8), y=0.57, c='yellow', size=60),
    tx('KHAI THÁC + TIÊU THỤ', T(3), y=0.65, c='lime', size=40, maxw=0.92),
    tx('TÍCH TRỮ LÂU ĐỜI', T(4), y=0.72, c='lime', size=40, maxw=0.92),
]))
B.append(dict(**{'from': T(5)}, items=[
    chip('HAI CÁNH TAY KHỔNG LỒ', T(5), y=0.13),
    ph('cp/vtc33/g04_giang_co.jpg', T(5), cap='cùng kéo giá vàng', capc='lime', y=0.31, w=0.58),
    tx('KÉO GIÁ VÀNG TOÀN CẦU', T(5, 0, 1.5), y=0.5, c='lime', size=44, maxw=0.92),
    tx('KHÔNG CHỈ BIẾT MUA', T(6), y=0.59, c='white', size=44, maxw=0.92),
    box('CÒN CÓ LỰC CẢN', T(7), y=0.68, c='red', size=48, maxw=0.92),
]))
B.append(dict(**{'from': T(8)}, trans='through', items=[
    chip('TRUNG QUỐC 2025', T(8), y=0.13),
    ph(P + 'g02_trung_quoc_mua_vang.jpg', T(8), cap='tiêu thụ vàng hàng đầu', capc='yellow', y=0.31, w=0.58),
    tx('~950 TẤN', T(9, 1), y=0.5, c='lime', size=88),
    tx('TRANG SỨC → VÀNG MIẾNG', T(10, 1), y=0.61, c='yellow', size=42, maxw=0.92),
    box('VÀNG ĐỂ ĐẦU TƯ', T(10, 1, 2.5), y=0.7, c='lime', size=46, maxw=0.92),
]))
B.append(dict(**{'from': T(11)}, items=[
    chip('KHAI THÁC SỐ 1 TG', T(11), y=0.13),
    ph(P + 'g04_mo_vang.jpg', T(11), cap='mỏ vàng lớn nhất thế giới', capc='lime', y=0.31, w=0.58),
    box('KHAI THÁC LỚN NHẤT TG', T(11, 1), y=0.5, c='lime', size=44, maxw=0.92),
    tx('NHƯNG GẶP LỰC CẢN', T(12, 1), y=0.6, c='red', size=44, maxw=0.92),
    tx('GIÁ CAO → MUA DÈ DẶT', T(13), y=0.68, c='yellow', size=40, maxw=0.92),
    tx('THUẾ VAT ĐIỀU CHỈNH', T(13, 1), y=0.75, c='yellow', size=40, maxw=0.92),
]))
B.append(dict(**{'from': T(14)}, trans='through', items=[
    chip('ẤN ĐỘ 2025', T(14), y=0.13),
    ph(P + 'g03_an_do_cuoi.jpg', T(14), cap='vàng gắn với văn hóa', capc='yellow', y=0.31, w=0.58),
    tx('~711 TẤN', T(15, 1), y=0.5, c='lime', size=88),
    tx('KHÔNG CHỈ LÀ ĐẦU TƯ', T(16, 1), y=0.61, c='white', size=42, maxw=0.92),
    box('VĂN HÓA · CƯỚI HỎI · LỄ', T(16, 2), y=0.7, c='yellow', size=42, maxw=0.92),
]))
B.append(dict(**{'from': T(17)}, items=[
    chip('SỨC ÉP GIÁ CẢ', T(17), y=0.13),
    ph(P + 'g05_thue_nhap_khau.jpg', T(17), cap='vàng nhập khẩu đắt hơn', capc='red', y=0.31, w=0.58),
    tx('THUẾ NHẬP KHẨU VÀNG', T(18), y=0.5, c='white', size=44, maxw=0.92),
    box('6% → 15%', T(18, 0, 2.5), y=0.6, c='red', size=72),
    tx('THÁNG 5/2026', T(18, 0, 4.5), y=0.7, c='yellow', size=44),
]))
B.append(dict(**{'from': T(19)}, trans='through', items=[
    chip('QUY ĐỔI RA LƯỢNG', T(19), y=0.13),
    ph('cp/vtc23/g05_kho_vang.jpg', T(19), cap='dễ hình dung hơn', capc='yellow', y=0.31, w=0.58),
    tx('TQ: 25,3 TRIỆU LƯỢNG/NĂM', T(19, 1), y=0.5, c='lime', size=40, maxw=0.92),
    box('≈ 69.400 LƯỢNG/NGÀY', T(19, 2), y=0.6, c='yellow', size=46, maxw=0.92),
    tx('ẤN ĐỘ: ~19 TRIỆU LƯỢNG/NĂM', T(20), y=0.7, c='lime', size=40, maxw=0.92),
]))
B.append(dict(**{'from': T(21)}, items=[
    chip('CÁN CÂN CUNG CẦU', T(21), y=0.13),
    ph('cp/vtc24/g05_can_vang.jpg', T(21), cap='sức mua thay đổi', capc='yellow', y=0.31, w=0.58),
    tx('SỨC MUA ĐỔI', T(21, 0, 1.5), y=0.5, c='yellow', size=52),
    box('CÁN CÂN TOÀN CẦU LỆCH', T(21, 1), y=0.6, c='red', size=44, maxw=0.92),
]))
B.append(dict(**{'from': T(22)}, trans='through', items=[
    chip('CUỘC KÉO CO', T(22), y=0.13),
    ph('cp/vtc35/g04_dong_tien.jpg', T(22), cap='nhiều lực cùng lúc', capc='yellow', y=0.31, w=0.58),
    tx('KHÔNG CHỈ MỸ HAY NHTW', T(22, 1), y=0.5, c='white', size=42, maxw=0.92),
    tx('ĐẦU TƯ · TRANG SỨC', T(23, 1), y=0.58, c='yellow', size=42, maxw=0.92),
    tx('THUẾ · DÒNG TIỀN', T(23, 2), y=0.66, c='yellow', size=42, maxw=0.92),
    box('NHÌN CẢ SỢI DÂY?', T(24, 1), y=0.75, c='lime', size=46, maxw=0.92),
]))
B.append(dict(**{'from': T(25)}, trans='through', zoom=1.0, items=[
    chip('BẠN NGHĨ SAO?', T(25), y=0.13),
    ph('cp/vtc35/g01_hai_cua.jpg', T(25), capc='yellow', y=0.27, w=0.5),
    tx('CHÂU Á NÂNG ĐỠ VÀNG?', T(25, 1), y=0.45, c='lime', size=40, maxw=0.9),
    tx('HAY USD & MỸ QUYẾT ĐỊNH?', T(25, 2), y=0.53, c='red', size=40, maxw=0.9),
    tx(DIS, T(25, 2, 1.5), y=0.66, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
