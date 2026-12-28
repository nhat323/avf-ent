"""vtc77 – "Kinh tế Mỹ khỏe, sao người giữ vàng lại lo?" (KỊCH BẢN NHÂN VIÊN – Drive "2812_TRUA_FF_KINH TE MY KHOE, SAO NGUOI GIU VANG LAI LO", giữ nguyên văn, chỉ đổi cách viết số + dấu câu; giọng Vbee Mạnh Dũng) – @firefighter88888, trưa 28/12/2026.
Dùng: python3 vtc77_kinh_te_my_khoe.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc77/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('KINH TẾ MỸ KHỎE', 0, y=0.13),
    ph(P + 'g01_tin_vui_buon.jpg', 0, cap='tin vui Mỹ, tin buồn ai?', capc='red', y=0.31, w=0.6),
    tx('TIN VUI CỦA MỸ', 0, y=0.5, c='lime', size=58),
    box('TIN BUỒN NGƯỜI GIỮ VÀNG?', T(0, 1), y=0.6, c='red', size=44, maxw=0.92),
    tx('3 MẮT XÍCH', T(2), y=0.7, c='yellow', size=56),
]))
B.append(dict(**{'from': T(3)}, trans='through', items=[
    chip('MẮT XÍCH 1 · KHỎE', T(3), y=0.13),
    ph(P + 'g02_co_may.jpg', T(3), cap='cỗ máy chạy nhanh', capc='lime', y=0.31, w=0.58),
    tx('GDP MỸ QUÝ 3', T(4), y=0.5, c='white', size=52),
    tx('+4,3%', T(4, 2), y=0.6, c='lime', size=96),
    tx('TỐC ĐỘ QUY NĂM', T(4, 2, 1.8), y=0.7, c='yellow', size=40),
]))
B.append(dict(**{'from': T(7)}, items=[
    chip('MẮT XÍCH 2 · GIÁ NÓNG', T(7), y=0.13),
    ph(P + 'g03_gia_nong.jpg', T(7), cap='lạm phát lõi PCE', capc='red', y=0.31, w=0.58),
    tx('FED = NGÂN HÀNG TRUNG ƯƠNG MỸ', T(8, 2), y=0.5, c='white', size=34, maxw=0.92),
    tx('LẠM PHÁT LÕI PCE', T(9), y=0.59, c='yellow', size=48, maxw=0.92),
    tx('BỎ THỰC PHẨM, NĂNG LƯỢNG', T(9, 2), y=0.68, c='white', size=36, maxw=0.92),
]))
B.append(dict(**{'from': T(10)}, trans='through', items=[
    chip('PCE LÕI THÁNG 11', T(10), y=0.13),
    ph('cp/vtc23/g04_fed.jpg', T(10), cap='Fed theo dõi sát', capc='yellow', y=0.31, w=0.58),
    tx('3,4%', T(10, 1), y=0.52, c='red', size=100),
    tx('CAO NHẤT 3 NĂM', T(10, 2), y=0.62, c='white', size=46),
    box('MỤC TIÊU FED: 2%', T(11), y=0.71, c='lime', size=48, maxw=0.92),
]))
B.append(dict(**{'from': T(12)}, items=[
    chip('MẮT XÍCH 3 · PHANH', T(12), y=0.13),
    ph('cp/vtc73/g02_dap_phanh.jpg', T(12), cap='đạp phanh, không đạp ga', capc='red', y=0.31, w=0.58),
    tx('PHANH = LÃI SUẤT', T(15), y=0.5, c='yellow', size=52),
    tx('NGÀY 9/12', T(16), y=0.59, c='white', size=46),
    box('4,00–4,25%', T(16, 1), y=0.69, c='red', size=60),
]))
B.append(dict(**{'from': T(17)}, trans='through', items=[
    chip('VÀNG KHÔNG TRẢ LÃI', T(17), y=0.13),
    ph('cp/vtc42/g05_can_do.jpg', T(17), cap='vàng vs sổ tiết kiệm', capc='yellow', y=0.31, w=0.58),
    tx('GỬI 100 TRIỆU · 6%/NĂM', T(19), y=0.5, c='white', size=42, maxw=0.92),
    tx('+6 TRIỆU', T(19, 1), y=0.6, c='lime', size=72),
    box('CHI PHÍ CƠ HỘI', T(21), y=0.7, c='yellow', size=52),
]))
B.append(dict(**{'from': T(22)}, items=[
    chip('QUỸ ĐẦU TƯ', T(22), y=0.13),
    ph(P + 'g04_giay_no.jpg', T(22), cap='trái phiếu = giấy vay nợ', capc='yellow', y=0.31, w=0.58),
    tx('TRÁI PHIẾU MỸ LÃI CAO', T(23), y=0.5, c='lime', size=44, maxw=0.92),
    tx('→ RÚT TIỀN KHỎI VÀNG', T(23, 1), y=0.59, c='red', size=44, maxw=0.92),
    tx('CHO CHÍNH PHỦ MỸ VAY', T(24, 1), y=0.68, c='white', size=40, maxw=0.92),
]))
B.append(dict(**{'from': T(25)}, trans='through', items=[
    chip('ĐỒNG ĐÔ ĐƯỢC ĐỠ', T(25), y=0.13),
    ph('cp/vtc39/g02_do_la.jpg', T(25), cap='cần đô để mua trái phiếu', capc='yellow', y=0.31, w=0.58),
    tx('ĐÔ MẠNH LÊN', T(25, 1), y=0.5, c='lime', size=58),
    box('VÀNG ĐẮT HƠN VỚI NGƯỜI DÙNG TIỀN KHÁC', T(25, 2), y=0.62, c='red', size=34, maxw=0.92),
]))
B.append(dict(**{'from': T(26)}, items=[
    chip('KHOAN ĐÃ', T(26), y=0.13),
    ph(P + 'g05_hai_chieu.jpg', T(26), cap='hai chiều', capc='yellow', y=0.31, w=0.58),
    tx('KHỎE ≠ VÀNG CHẮC GIẢM', T(27), y=0.5, c='yellow', size=44, maxw=0.92),
    tx('SỢ TIỀN MẤT GIÁ → VÀNG', T(28), y=0.59, c='lime', size=40, maxw=0.92),
    tx('KINH TẾ YẾU → ĐẢO CHIỀU', T(29), y=0.68, c='red', size=40, maxw=0.92),
]))
B.append(dict(**{'from': T(30)}, trans='through', items=[
    chip('THEO DÕI VÀNG', T(30), y=0.13),
    ph('cp/vtc29/g03_cho_tin.jpg', T(30), cap='không chỉ bảng giá', capc='lime', y=0.31, w=0.58),
    tx('LẠM PHÁT MỸ', T(31), y=0.52, c='yellow', size=58),
    tx('+ QUYẾT ĐỊNH CỦA FED', T(31, 0, 1.3), y=0.62, c='white', size=46, maxw=0.92),
]))
B.append(dict(**{'from': T(32)}, trans='through', zoom=1.0, items=[
    chip('BẠN NGHĨ SAO?', T(32), y=0.13),
    ph('cp/vtc31/g05_hai_nga.jpg', T(32), capc='yellow', y=0.27, w=0.5),
    tx('PHANH TIẾP', T(32, 1), y=0.45, c='red', size=56),
    tx('HAY NHẢ CHÂN?', T(32, 1, 0.9), y=0.53, c='lime', size=52),
    tx(DIS, T(33), y=0.66, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
