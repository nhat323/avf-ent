"""vtc78 – "Fed đổi người cầm phiếu, vàng có đổi vận?" (KỊCH BẢN NHÂN VIÊN – Drive "2812_TOI_FN_FED DOI NGUOI CAM PHIEU, VANG CO DOI VAN", giữ nguyên văn, chỉ đổi cách viết số + dấu câu; giọng Vbee Mạnh Dũng) – @financialnews88888, tối 28/12/2026.
Dùng: python3 vtc78_fed_doi_nguoi_cam_phieu.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc78/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('FED ĐỔI NGƯỜI CẦM PHIẾU', 0, y=0.13),
    ph(P + 'g01_la_phieu.jpg', 0, cap='lá phiếu lãi suất', capc='yellow', y=0.31, w=0.6),
    tx('2027', 0, y=0.5, c='lime', size=96),
    box('DIỀU HÂU MẤT LÁ PHIẾU', T(0, 1), y=0.6, c='red', size=44, maxw=0.92),
    tx('NÊN MỪNG?', T(1), y=0.69, c='white', size=52),
    tx('ĐỪNG VỘI', T(2), y=0.77, c='yellow', size=56),
]))
B.append(dict(**{'from': T(3)}, trans='through', items=[
    chip('AI QUYẾT LÃI SUẤT?', T(3), y=0.13),
    ph('cp/vtc23/g04_fed.jpg', T(3), cap='Fed', capc='yellow', y=0.31, w=0.58),
    tx('FED = NGÂN HÀNG TRUNG ƯƠNG MỸ', T(4), y=0.5, c='white', size=34, maxw=0.92),
    tx('FOMC', T(5), y=0.59, c='yellow', size=90),
    tx('ỦY BAN THỊ TRƯỜNG MỞ LIÊN BANG', T(5, 1), y=0.68, c='white', size=32, maxw=0.92),
    box('BỎ PHIẾU LÃI SUẤT', T(5, 2), y=0.77, c='lime', size=46),
]))
B.append(dict(**{'from': T(6)}, items=[
    chip('NGÂN HÀNG KHU VỰC', T(6), y=0.13),
    ph(P + 'g02_ban_hop.jpg', T(6), cap='12 chủ tịch khu vực', capc='lime', y=0.31, w=0.58),
    tx('12', T(6), y=0.52, c='lime', size=110),
    tx('MỖI NƠI 1 CHỦ TỊCH', T(6, 1), y=0.63, c='white', size=44, maxw=0.92),
    box('GHẾ PHIẾU LUÂN PHIÊN HẰNG NĂM', T(7), y=0.73, c='yellow', size=36, maxw=0.92),
]))
B.append(dict(**{'from': T(8)}, trans='through', items=[
    chip('HAI XU HƯỚNG', T(8), y=0.13),
    ph(P + 'g03_dieu_hau_bo_cau.jpg', T(8), cap='diều hâu vs bồ câu', capc='yellow', y=0.31, w=0.58),
    tx('DIỀU HÂU', T(9), y=0.5, c='red', size=64),
    tx('GHÌM LẠM PHÁT · SẴN SÀNG TĂNG LÃI', T(9, 1), y=0.58, c='white', size=32, maxw=0.92),
    tx('BỒ CÂU', T(10), y=0.68, c='lime', size=64),
    tx('TĂNG TRƯỞNG · VIỆC LÀM', T(10, 1), y=0.76, c='white', size=34, maxw=0.92),
]))
B.append(dict(**{'from': T(11)}, items=[
    chip('2027 ĐỔI GÌ?', T(11), y=0.13),
    ph(P + 'g04_doi_ghe.jpg', T(11), cap='3 ghế cứng rắn rời đi', capc='red', y=0.31, w=0.58),
    tx('CLEVELAND · DALLAS · MINNEAPOLIS', T(12), y=0.5, c='white', size=32, maxw=0.92),
    box('RỜI GHẾ BỎ PHIẾU 2027', T(12, 3), y=0.59, c='red', size=44, maxw=0.92),
    tx('ỦY BAN MỀM HƠN?', T(13), y=0.68, c='lime', size=50),
    tx('ÁP LỰC LÊN VÀNG GIẢM', T(14, 1), y=0.76, c='yellow', size=42, maxw=0.92),
]))
B.append(dict(**{'from': T(15)}, trans='through', items=[
    chip('CÚ LẬT', T(15), y=0.13),
    ph('cp/vtc31/g02_ngan_hang.jpg', T(15), cap='dự báo trung vị của Fed', capc='yellow', y=0.31, w=0.58),
    tx('DỰ BÁO THÁNG 12', T(15, 1), y=0.5, c='white', size=44),
    tx('LÃI SUẤT CUỐI 2027', T(15, 3), y=0.58, c='white', size=44, maxw=0.92),
    tx('~4,6%', T(15, 3, 1.2), y=0.67, c='red', size=96),
    box('THÊM ~2 LẦN TĂNG', T(16), y=0.77, c='yellow', size=48),
]))
B.append(dict(**{'from': T(17)}, items=[
    chip('THÁNG 1/2027', T(17), y=0.13),
    ph('cp/vtc63/g01_dat_cuoc.jpg', T(17), cap='thị trường đặt cược', capc='red', y=0.31, w=0.58),
    tx('85%', T(17, 1), y=0.53, c='red', size=120),
    tx('KHẢ NĂNG FED TĂNG LÃI', T(17, 1, 1.0), y=0.65, c='white', size=44, maxw=0.92),
]))
B.append(dict(**{'from': T(18)}, trans='through', items=[
    chip('PHANH NHẸ HƠN', T(18), y=0.13),
    ph('cp/vtc73/g02_dap_phanh.jpg', T(18), cap='không phải nhả phanh', capc='yellow', y=0.31, w=0.58),
    tx('BỒ CÂU HƠN', T(18), y=0.5, c='lime', size=56),
    box('≠ SẮP HẠ LÃI', T(18, 0, 1.0), y=0.6, c='red', size=56),
    tx('CÓ THỂ CHỈ LÀ PHANH NHẸ HƠN', T(19), y=0.7, c='yellow', size=38, maxw=0.92),
]))
B.append(dict(**{'from': T(20)}, items=[
    chip('3 KỊCH BẢN', T(20), y=0.13),
    ph('cp/vtc68/g03_ba_kich_ban.jpg', T(20), cap='dữ liệu lạm phát quyết định', capc='yellow', y=0.31, w=0.58),
    tx('1 · HẠ NHANH → VÀNG DỄ THỞ', T(21), y=0.5, c='lime', size=36, maxw=0.92),
    tx('2 · CÒN DAI → VÀNG BỊ ÉP', T(22), y=0.58, c='red', size=36, maxw=0.92),
    tx('3 · KINH TẾ YẾU → VÀNG BẬT', T(23), y=0.66, c='yellow', size=36, maxw=0.92),
    box('KHÔNG PHẢI LỜI TIÊN ĐOÁN', T(24, 1), y=0.76, c='white', size=36, maxw=0.92),
]))
B.append(dict(**{'from': T(25)}, trans='through', items=[
    chip('ĐỔI NGƯỜI CẦM LÁI', T(25), y=0.13),
    ph(P + 'g05_lai_xe.jpg', T(25), cap='con đường mới quyết định', capc='lime', y=0.31, w=0.58),
    tx('CHƯA CHẮC ĐỔI HƯỚNG XE', T(25), y=0.5, c='white', size=42, maxw=0.92),
    tx('PHANH HAY KHÔNG?', T(25, 1), y=0.59, c='red', size=50),
    box('DỮ LIỆU LẠM PHÁT', T(26), y=0.69, c='yellow', size=54),
]))
B.append(dict(**{'from': T(27)}, trans='through', zoom=1.0, items=[
    chip('BẠN NGHĨ SAO?', T(27), y=0.13),
    ph('cp/vtc31/g05_hai_nga.jpg', T(27), capc='yellow', y=0.27, w=0.5),
    tx('BẠN NGHIÊNG VỀ', T(27), y=0.45, c='white', size=50),
    tx('KỊCH BẢN NÀO?', T(27, 0, 0.9), y=0.53, c='lime', size=56),
    tx(DIS, T(27, 0, 1.6), y=0.66, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
