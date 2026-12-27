"""vtc72 – "Ai đang âm thầm gom vàng?" (KỊCH BẢN NHÂN VIÊN – Drive "2712_TRUA_FN_AI DANG AM THAM GOM VANG", giữ nguyên văn, chỉ đổi cách viết số; giọng Vbee Mạnh Dũng) – @financialnews88888, trưa 27/12/2026.
Dùng: python3 vtc72_ai_am_tham_gom_vang.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc72/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('AI ĐANG GOM VÀNG?', 0, y=0.13),
    ph(P + 'g01_lang_le_gom.jpg', 0, cap='lặng lẽ gom', capc='yellow', y=0.31, w=0.6),
    tx('BẠN SỢ VÀNG GIẢM', 0, y=0.5, c='white', size=50),
    tx('CÓ NGƯỜI LẶNG LẼ GOM', T(1), y=0.59, c='yellow', size=46, maxw=0.92),
    box('MỖI LẦN: HÀNG TẤN', T(2, 1), y=0.69, c='lime', size=50, maxw=0.92),
]))
B.append(dict(**{'from': T(3)}, trans='through', items=[
    chip('LÀ AI?', T(3), y=0.13),
    ph('cp/vtc31/g02_ngan_hang.jpg', T(3), cap='người gom thật sự', capc='yellow', y=0.31, w=0.58),
    tx('NGÂN HÀNG TRUNG ƯƠNG', T(3), y=0.5, c='yellow', size=46, maxw=0.92),
    box('KÉT SẮT CẢ QUỐC GIA', T(3, 1), y=0.61, c='lime', size=46, maxw=0.92),
]))
B.append(dict(**{'from': T(4)}, items=[
    chip('QUÝ 3 · WGC', T(4), y=0.13),
    ph('cp/vtc43/g01_gom_vang.jpg', T(4), cap='mua ròng ước tính', capc='yellow', y=0.31, w=0.58),
    tx('321 TẤN', T(4, 2), y=0.5, c='yellow', size=84),
    box('+42% CÙNG KỲ', T(4, 3), y=0.61, c='lime', size=52),
    tx('MUA RÒNG = MUA − BÁN', T(5), y=0.71, c='white', size=42, maxw=0.92),
]))
B.append(dict(**{'from': T(6)}, trans='through', items=[
    chip('PHẦN ĐƯỢC CÔNG BỐ', T(6), y=0.13),
    ph(P + 'g02_tang_bang_vang.jpg', T(6), cap='phần chìm lớn hơn', capc='yellow', y=0.31, w=0.58),
    tx('CÔNG BỐ: ~120 TẤN', T(6, 1), y=0.5, c='lime', size=50, maxw=0.92),
    box('HƠN 6/10 LÀ ƯỚC TÍNH', T(7), y=0.61, c='red', size=46, maxw=0.92),
    tx('PHẦN NỔI CỦA TẢNG BĂNG', T(8), y=0.71, c='white', size=40, maxw=0.92),
]))
B.append(dict(**{'from': T(9)}, items=[
    chip('AI MUA NHIỀU?', T(9), y=0.13),
    ph('cp/vtc70/g02_trung_quoc_mua_vang.jpg', T(9), cap='phần công khai', capc='yellow', y=0.31, w=0.58),
    tx('TRUNG QUỐC ~63 TẤN', T(9, 1), y=0.5, c='yellow', size=46, maxw=0.92),
    tx('BA LAN ~40 TẤN', T(9, 2), y=0.58, c='yellow', size=46, maxw=0.92),
    box('T11: +20 TẤN', T(10, 1), y=0.68, c='lime', size=50),
    tx('THÁNG THỨ 25 LIÊN TIẾP', T(10, 2), y=0.77, c='white', size=40, maxw=0.92),
]))
B.append(dict(**{'from': T(11)}, trans='through', items=[
    chip('VÌ SAO GOM?', T(11), y=0.13),
    ph(P + 'g03_gio_trung.jpg', T(11), cap='không dồn một giỏ', capc='yellow', y=0.31, w=0.58),
    tx('ĐA DẠNG HÓA DỰ TRỮ', T(11, 0, 1.2), y=0.5, c='yellow', size=46, maxw=0.92),
    box('KHÔNG DỒN HẾT VÀO ĐÔ LA', T(12), y=0.61, c='lime', size=42, maxw=0.92),
]))
B.append(dict(**{'from': T(13)}, items=[
    chip('VÌ SAO ĐÁNG GIỮ?', T(13), y=0.13),
    ph('cp/vtc23/g05_kho_vang.jpg', T(13), cap='không phải giấy nợ', capc='yellow', y=0.31, w=0.58),
    tx('KHÔNG LÀ LỜI HỨA TRẢ NỢ', T(13), y=0.5, c='white', size=40, maxw=0.92),
    box('THẾ GIỚI BẤT ỔN', T(14), y=0.6, c='red', size=48, maxw=0.92),
    tx('→ VÀNG ĐÁNG GIỮ', T(14, 1), y=0.7, c='lime', size=48, maxw=0.92),
]))
B.append(dict(**{'from': T(15)}, trans='through', items=[
    chip('HỌ MUA, MÌNH MUA?', T(15), y=0.13),
    ph('cp/vtc39/g05_dao_roi.jpg', T(15), cap='khoan đã', capc='red', y=0.31, w=0.58),
    tx('NGHE HỢP LÝ...', T(15), y=0.5, c='white', size=48),
    box('NHƯNG KHOAN', T(15, 1), y=0.6, c='red', size=56),
    tx('HỌ GIỮ CẢ CHỤC NĂM', T(16), y=0.7, c='yellow', size=46, maxw=0.92),
]))
B.append(dict(**{'from': T(17)}, items=[
    chip('BẠN THÌ SAO?', T(17), y=0.13),
    ph('cp/vtc32/g04_quay_ban.jpg', T(17), cap='mua rồi bán lại ngay', capc='yellow', y=0.31, w=0.58),
    tx('VÀNG MIẾNG SJC', T(17), y=0.5, c='yellow', size=48),
    box('−4 TRIỆU/LƯỢNG', T(17, 1), y=0.6, c='red', size=54, maxw=0.92),
    tx('SANG NĂM CẦN TIỀN?', T(18), y=0.7, c='white', size=44, maxw=0.92),
    tx('CHỜ ĐƯỢC KHÔNG?', T(18, 1), y=0.78, c='lime', size=44, maxw=0.92),
]))
B.append(dict(**{'from': T(19)}, trans='through', items=[
    chip('HỌC Ở HỌ', T(19), y=0.13),
    ph(P + 'g04_ke_hoach.jpg', T(19), cap='có kế hoạch', capc='lime', y=0.31, w=0.58),
    tx('KHÔNG PHẢI MUA THEO', T(19), y=0.49, c='red', size=44, maxw=0.92),
    box('CÓ KẾ HOẠCH', T(19, 1), y=0.58, c='lime', size=52),
    tx('MUA ĐỂ LÀM GÌ', T(19, 2), y=0.67, c='white', size=40),
    tx('GIỮ BAO LÂU', T(19, 3), y=0.74, c='white', size=40),
    tx('BAO NHIÊU % TIẾT KIỆM', T(19, 4), y=0.81, c='white', size=40, maxw=0.92),
]))
B.append(dict(**{'from': T(20)}, trans='through', zoom=1.0, items=[
    chip('BẠN Ở PHE NÀO?', T(20), y=0.13),
    ph('cp/vtc35/g01_hai_cua.jpg', T(20), capc='yellow', y=0.27, w=0.5),
    tx('PHE TÍCH', T(20), y=0.45, c='lime', size=52),
    tx('HAY PHE LƯỚT?', T(20, 0, 1.0), y=0.53, c='red', size=48),
    tx(DIS, T(21), y=0.66, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
