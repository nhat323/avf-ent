"""vtc62 – "Trung Quốc mua 63 tấn, Nga bán 19 tấn: ai đang đúng?" (KỊCH BẢN NHÂN VIÊN – Drive "2412_TRUA_FF_TRUNG QUOC NGA AI DANG DUNG", giữ nguyên văn, chỉ đổi cách viết số; giọng Vbee Mạnh Dũng) – @firefighter88888, trưa 24/12/2026.
Dùng: python3 vtc62_trung_quoc_nga.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc62/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('MUA 63 TẤN · BÁN 19 TẤN', 0, y=0.13),
    ph(P + 'g04_ban_co.jpg', 0, cap='hai chiến lược', capc='yellow', y=0.31, w=0.6),
    tx('TRUNG QUỐC +63 TẤN', 0.4, y=0.5, c='lime', size=52),
    tx('NGA −19 TẤN', T(0, 1), y=0.58, c='red', size=54),
    box('AI ĐANG ĐÚNG?', T(1, 1), y=0.68, c='yellow', size=56),
]))
B.append(dict(**{'from': T(2)}, trans='through', items=[
    chip('CUỘC CHƠI LỚN HƠN', T(2), y=0.13),
    ph('cp/vtc31/g02_ngan_hang.jpg', T(2), cap='ngân hàng trung ương', capc='yellow', y=0.3, w=0.56),
    tx('ĐỪNG VỘI KẾT LUẬN', T(2), y=0.48, c='yellow', size=48),
    tx('KHÔNG KHUYÊN MUA HAY BÁN', T(3), y=0.56, size=40, maxw=0.9),
    tx('THEO BẤT KỲ QUỐC GIA NÀO', T(3, 0, 2.0), y=0.63, size=36, maxw=0.9),
]))
B.append(dict(**{'from': T(4)}, items=[
    chip('QUÝ 3/2026 · WGC', T(4), y=0.13),
    ph(P + 'g01_kho_vang_do.jpg', T(4), cap='mua ròng toàn cầu', capc='lime', y=0.3, w=0.58),
    tx('321,2 TẤN', T(4, 3), y=0.48, c='yellow', size=68),
    tx('+42% CÙNG KỲ', T(4, 4), y=0.57, c='lime', size=50),
    tx('CÔNG BỐ TRỰC TIẾP ~120 TẤN', T(5, 1), y=0.65, size=38, maxw=0.9),
    box('CÒN LẠI LÀ ƯỚC TÍNH', T(6), y=0.73, c='red', size=44),
]))
B.append(dict(**{'from': T(7)}, trans='through', items=[
    chip('HAI CHIẾN LƯỢC TRÁI NGƯỢC', T(7), y=0.13),
    ph(P + 'g02_tuyet_ban_vang.jpg', T(7), cap='một bên mua, một bên bán', capc='yellow', y=0.3, w=0.58),
    tx('TRUNG QUỐC ~ +63 TẤN', T(8), y=0.48, c='lime', size=48),
    tx('NGA ~ −18,66 TẤN', T(8, 1), y=0.56, c='red', size=48),
    tx('BA LAN > +40 TẤN', T(9), y=0.64, c='yellow', size=48),
]))
B.append(dict(**{'from': T(10)}, items=[
    chip('THÁNG 10 – THÁNG 11', T(10), y=0.13),
    ph('cp/vtc43/g01_gom_vang.jpg', T(10), cap='vẫn tiếp tục gom', capc='lime', y=0.3, w=0.56),
    tx('NHTW MUA RÒNG 40 TẤN', T(10, 1), y=0.48, c='yellow', size=44, maxw=0.9),
    tx('TRUNG QUỐC +26 TẤN', T(11), y=0.56, c='lime', size=46),
    tx('THÁNG 11: KHOẢNG +20 TẤN', T(12, 1), y=0.64, c='lime', size=46),
    box('THÁNG THỨ 25 LIÊN TIẾP', T(12, 2), y=0.73, c='red', size=44),
]))
B.append(dict(**{'from': T(13)}, trans='through', items=[
    chip('NHƯNG KHOAN!', T(13), y=0.13),
    ph(P + 'g03_hai_lo.jpg', T(13), cap='tỷ trọng vàng', capc='yellow', y=0.3, w=0.58),
    tx('TRUNG QUỐC ~8%', T(14), x=0.3, y=0.48, c='yellow', size=46),
    tx('MỸ ~82%', T(14, 1), x=0.72, y=0.48, c='lime', size=50),
    box('MUA NHIỀU ≠ GIỮ NHIỀU', T(15), y=0.58, c='red', size=46),
]))
B.append(dict(**{'from': T(16)}, items=[
    chip('ĐỌC SỐ LIỆU CHO ĐÚNG', T(16), y=0.13),
    ph('cp/vtc39/g03_lai_suat.jpg', T(16), cap='mỗi nước một nhu cầu', capc='yellow', y=0.3, w=0.56),
    tx('TQ: ĐA DẠNG HÓA DỰ TRỮ', T(16), y=0.47, c='lime', size=42, maxw=0.9),
    tx('NGA: CẦN THANH KHOẢN', T(16, 1), y=0.54, c='red', size=42, maxw=0.9),
    tx('1 QUÝ BÁN ≠ MẤT NIỀM TIN', T(17), y=0.61, c='yellow', size=40, maxw=0.9),
    box('WGC: PHẦN ƯỚC TÍNH CHƯA XÁC NHẬN', T(18, 1), y=0.70, c='red', size=32, maxw=0.9),
]))
B.append(dict(**{'from': T(20)}, items=[
    chip('VỀ VÍ TIỀN CỦA BẠN', T(20), y=0.13),
    ph('cp/vtc58/g01_nam_luong.jpg', T(20), cap='quy đổi ra lượng', capc='yellow', y=0.3, w=0.56),
    tx('PHÉP TÍNH 1', T(21), y=0.47, c='yellow', size=40),
    tx('63 TẤN ≈ 1,68 TRIỆU LƯỢNG', T(21, 1), y=0.55, c='lime', size=44, maxw=0.9),
    tx('QUY MÔ 1 QUÝ CỦA TRUNG QUỐC', T(22), y=0.63, size=34, maxw=0.9),
    box('KHÔNG PHẢI NGƯỜI DÂN MUA', T(22, 1), y=0.71, c='red', size=40, maxw=0.9),
]))
B.append(dict(**{'from': T(23)}, trans='through', items=[
    chip('PHÉP TÍNH 2 · SJC', T(23), y=0.13),
    ph('cp/vtc32/g04_quay_ban.jpg', T(23), cap='mua rồi bán ngay', capc='yellow', y=0.3, w=0.56),
    tx('BÁN 134,5', T(23, 1), x=0.3, y=0.48, c='red', size=54),
    tx('MUA 130,5', T(23, 2), x=0.72, y=0.48, c='lime', size=54),
    tx('CHÊNH 4 TRIỆU ≈ 3%', T(24), y=0.57, c='yellow', size=48),
    box('5 LƯỢNG: −20 TRIỆU', T(25, 1), y=0.67, c='red', size=52),
]))
B.append(dict(**{'from': T(26)}, items=[
    chip('PHÉP TÍNH 3 · 1 TỶ', T(26), y=0.13),
    ph('cp/vtc42/g05_can_do.jpg', T(26), cap='tiết kiệm hay vàng', capc='yellow', y=0.3, w=0.56),
    tx('GỬI 5%/NĂM: +50 TRIỆU', T(27), y=0.48, c='lime', size=44, maxw=0.9),
    tx('MUA VÀNG 134,5/LƯỢNG', T(28), y=0.56, c='yellow', size=44, maxw=0.9),
    box('BÁN NGAY: THIỆT ~30 TRIỆU', T(28, 1), y=0.65, c='red', size=42, maxw=0.9),
]))
B.append(dict(**{'from': T(29)}, trans='through', items=[
    chip('CHƯA KỂ · HÃY TỰ HỎI', T(29), y=0.13),
    ph('cp/vtc37/g03_vang_truot.jpg', T(29), cap='nếu giá giảm', capc='red', y=0.3, w=0.56),
    tx('VÀNG GIẢM 10%', T(29, 1), y=0.47, c='red', size=50),
    box('−13,45 TRIỆU / LƯỢNG', T(29, 2), y=0.55, c='red', size=46),
    tx('GIỮ ĐƯỢC HÀNG CHỤC NĂM?', T(31, 1), y=0.63, c='lime', size=42, maxw=0.9),
    tx('GIẢM 10–20% CÓ ẢNH HƯỞNG?', T(32), y=0.71, c='yellow', size=40, maxw=0.9),
]))
B.append(dict(**{'from': T(33)}, trans='through', zoom=1.0, items=[
    chip('BẠN CHỌN PHE NÀO?', T(33), y=0.13),
    ph(P + 'g05_chon_phe.jpg', T(33), capc='yellow', y=0.27, w=0.5),
    tx('TÍCH LŨY KIỂU TRUNG QUỐC?', T(33, 1), y=0.45, c='lime', size=40, maxw=0.9),
    tx('HAY THANH KHOẢN KIỂU NGA?', T(33, 2), y=0.53, c='red', size=40, maxw=0.9),
    tx(DIS, T(34), y=0.66, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
