"""vtc68 – "Nếu bong bóng AI vỡ, vàng có thể là tấm áo giáp đắt giá!" (KỊCH BẢN NHÂN VIÊN – Drive "2612_TRUA_FN_BONG BONG AI VO", giữ nguyên văn, chỉ đổi cách viết số; giọng Vbee Mạnh Dũng) – @financialnews88888, trưa 26/12/2026.
Dùng: python3 vtc68_bong_bong_ai.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc68/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('NẾU BONG BÓNG AI VỠ', 0, y=0.13),
    ph(P + 'g01_bong_bong_ai.jpg', 0, cap='không ai biết chắc', capc='yellow', y=0.31, w=0.6),
    tx('BONG BÓNG AI VỠ?', 0, y=0.5, c='red', size=60),
    tx('VÀNG ĐƯỢC SĂN ĐÓN', T(2, 1), y=0.59, c='yellow', size=46),
    box('TẤM ÁO GIÁP ĐẮT GIÁ?', T(2, 1, 1.5), y=0.68, c='lime', size=46, maxw=0.92),
]))
B.append(dict(**{'from': T(3)}, trans='through', items=[
    chip('KỊCH BẢN CỦA UBS', T(3), y=0.13),
    ph('cp/vtc63/g02_bao_cao.jpg', T(3), cap='một kịch bản dự báo', capc='yellow', y=0.31, w=0.58),
    tx('5.500 USD/OUNCE', T(3, 1), y=0.5, c='lime', size=62),
    tx('CUỐI NĂM 2027', T(3, 1, 3.0), y=0.59, c='yellow', size=44),
    box('VÌ SAO AI SỤP, VÀNG TĂNG?', T(4), y=0.68, c='red', size=40, maxw=0.92),
]))
B.append(dict(**{'from': T(5)}, items=[
    chip('TRIỂN VỌNG 2027', T(5), y=0.13),
    ph(P + 'g03_ba_kich_ban.jpg', T(5), cap='ba ngả đường cho vàng', capc='yellow', y=0.31, w=0.58),
    tx('NGÂN HÀNG UBS', T(6), y=0.5, c='white', size=48),
    box('3 KỊCH BẢN', T(6, 1), y=0.6, c='lime', size=66),
]))
B.append(dict(**{'from': T(7)}, trans='through', items=[
    chip('NẾU AI THÀNH CÔNG', T(7), y=0.13),
    ph('cp/vtc45/g03_viec_lam.jpg', T(7), cap='kinh tế tăng trưởng mạnh', capc='lime', y=0.31, w=0.58),
    tx('VÀNG ~3.800 USD', T(7, 2), y=0.5, c='yellow', size=58),
    tx('KỊCH BẢN CƠ SỞ', T(8), y=0.6, c='white', size=42),
    box('5.000 USD', T(8, 1), y=0.69, c='lime', size=62),
]))
B.append(dict(**{'from': T(9)}, items=[
    chip('NẾU BONG BÓNG AI VỠ', T(9), y=0.13),
    ph(P + 'g04_may_chu_do.jpg', T(9), cap='đầu tư công nghệ suy giảm', capc='red', y=0.31, w=0.58),
    tx('KINH TẾ CHẬM LẠI', T(9, 2), y=0.49, c='red', size=42),
    tx('USD YẾU · LÃI SUẤT THỰC GIẢM', T(9, 3), y=0.57, c='yellow', size=38, maxw=0.92),
    box('VÀNG 5.500 USD', T(9, 4), y=0.67, c='lime', size=60),
]))
B.append(dict(**{'from': T(10)}, trans='through', items=[
    chip('VÌ SAO VÀNG TĂNG?', T(10), y=0.13),
    ph(P + 'g02_ao_giap.jpg', T(10), cap='tài sản bảo vệ danh mục', capc='yellow', y=0.31, w=0.5),
    tx('NIỀM TIN LUNG LAY', T(10), y=0.52, c='red', size=50),
    box('TÌM TÀI SẢN PHÒNG THỦ', T(10, 1), y=0.62, c='lime', size=44, maxw=0.92),
]))
B.append(dict(**{'from': T(11)}, items=[
    chip('KHÔNG AI CŨNG LẠC QUAN', T(11), y=0.13),
    ph('cp/vtc33/g04_giang_co.jpg', T(11), cap='dự báo trái chiều', capc='yellow', y=0.31, w=0.58),
    tx('HERAEUS · NĂM 2027', T(12), y=0.49, c='white', size=44),
    box('3.250 – 5.000 USD', T(12, 0, 3.2), y=0.58, c='yellow', size=54),
    tx('RỦI RO GIẢM SÂU VẪN CÒN', T(13, 1), y=0.67, c='red', size=40, maxw=0.92),
    tx('DỰ BÁO ≠ CAM KẾT GIÁ', T(14), y=0.75, c='yellow', size=40, maxw=0.92),
]))
B.append(dict(**{'from': T(15)}, trans='through', items=[
    chip('THỬ TÍNH 100 TRIỆU', T(15), y=0.13),
    ph('cp/vtc64/g03_vi_tien.jpg', T(15), cap='giá tham chiếu 30/11', capc='yellow', y=0.31, w=0.58),
    tx('MUA Ở 3.625,8 USD', T(15, 0, 3.5), y=0.49, c='white', size=44),
    tx('3.800 → 104,8 TRIỆU', T(16), y=0.57, c='lime', size=44, maxw=0.92),
    tx('5.000 → 137,9 TRIỆU', T(17), y=0.65, c='lime', size=44, maxw=0.92),
    box('5.500 → 151,7 TRIỆU', T(18), y=0.74, c='lime', size=44, maxw=0.92),
]))
B.append(dict(**{'from': T(19)}, items=[
    chip('NẾU VÀNG GIẢM', T(19), y=0.13),
    ph('cp/vtc39/g05_dao_roi.jpg', T(19), cap='cận dưới của Heraeus', capc='red', y=0.31, w=0.58),
    tx('VỀ 3.250 USD', T(19), y=0.5, c='red', size=56),
    box('100 → 89,6 TRIỆU', T(19, 1), y=0.6, c='red', size=52, maxw=0.92),
    tx('CHƯA TÍNH PHÍ, CHÊNH LỆCH', T(20, 1), y=0.69, c='yellow', size=38, maxw=0.92),
]))
B.append(dict(**{'from': T(21)}, trans='through', items=[
    chip('ÁO GIÁP HAY GÁNH NẶNG', T(21), y=0.13),
    ph(P + 'g05_ganh_nang.jpg', T(21), cap='mua quá đắt, dồn quá nhiều', capc='red', y=0.31, w=0.58),
    tx('MUA QUÁ ĐẮT', T(22), y=0.5, c='red', size=50),
    tx('DỒN QUÁ NHIỀU TIỀN', T(22, 1), y=0.58, c='red', size=46),
    box('THÀNH GÁNH NẶNG', T(22, 2), y=0.67, c='red', size=52),
]))
B.append(dict(**{'from': T(23)}, items=[
    chip('CÂU HỎI THẬT', T(23), y=0.13),
    ph('cp/vtc28/g04_dong_ho_cat.jpg', T(23), cap='chờ đợi bao lâu?', capc='yellow', y=0.31, w=0.58),
    tx('NẾU AI KHÔNG SỤP ĐỔ?', T(24), y=0.5, c='yellow', size=46, maxw=0.92),
    box('BẠN ĐỦ KIÊN NHẪN?', T(24, 1), y=0.6, c='lime', size=50),
]))
B.append(dict(**{'from': T(25)}, trans='through', zoom=1.0, items=[
    chip('PHE AI HAY PHE VÀNG?', T(25), y=0.13),
    ph('cp/vtc35/g01_hai_cua.jpg', T(25), capc='yellow', y=0.27, w=0.5),
    tx('PHÒNG THỦ TRƯỚC RỦI RO?', T(25), y=0.45, c='lime', size=40, maxw=0.9),
    tx('HAY CƯỢC AI SỤP ĐỔ?', T(25, 1), y=0.53, c='red', size=40, maxw=0.9),
    tx(DIS, T(26), y=0.66, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
