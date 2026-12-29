"""vtc81 – "Một ounce không phải một lượng" (KỊCH BẢN NHÂN VIÊN – Drive "2912_TRUA_FF_1 OUNCE KHONG PHAI 1 LUONG", giữ nguyên văn, chỉ đổi cách viết số; giọng Vbee Mạnh Dũng) – @firefighter88888, trưa 29/12/2026.
Dùng: python3 vtc81_ounce_khong_phai_luong.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc81/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('1 OUNCE ≠ 1 LƯỢNG', 0, y=0.13),
    ph(P + 'g01_hai_con_so.jpg', 0, cap='hai con số khác nhau', capc='yellow', y=0.31, w=0.6),
    tx('THẾ GIỚI: 3.600', 0, y=0.5, c='lime', size=56),
    tx('TIỆM: > 100 TRIỆU', T(0, 1), y=0.6, c='yellow', size=56),
    box('DÍNH NHAU KIỂU GÌ?', T(1), y=0.71, c='red', size=50),
]))
B.append(dict(**{'from': T(2)}, trans='through', items=[
    chip('TỰ BẤM MÁY TÍNH', T(2), y=0.13),
    ph(P + 'g02_may_tinh.jpg', T(2), cap='tự quy đổi', capc='lime', y=0.31, w=0.58),
    tx('KHÔNG NÓI TIỆM CHẶT CHÉM', T(2), y=0.5, c='white', size=40, maxw=0.92),
    box('MUA KHỎI MƠ HỒ', T(3, 1), y=0.61, c='lime', size=52),
]))
B.append(dict(**{'from': T(4)}, items=[
    chip('ĐƠN VỊ CÂN', T(4), y=0.13),
    ph(P + 'g03_hai_qua_can.jpg', T(4), cap='ounce troy · lượng', capc='yellow', y=0.3, w=0.56),
    tx('1 OUNCE TROY ≈ 31,1 GRAM', T(4, 2), y=0.48, c='white', size=42, maxw=0.92),
    tx('1 LƯỢNG = 37,5 GRAM', T(5, 1), y=0.57, c='yellow', size=46, maxw=0.92),
    box('1 LƯỢNG ≈ 1,206 OUNCE', T(6, 1), y=0.67, c='lime', size=48, maxw=0.92),
]))
B.append(dict(**{'from': T(7)}, trans='through', items=[
    chip('CÔNG THỨC', T(7), y=0.13),
    ph(P + 'g04_doi_tien.jpg', T(7), cap='tỷ giá đô – tiền Việt', capc='yellow', y=0.3, w=0.56),
    tx('GIÁ 1 OUNCE', T(7, 1), y=0.47, c='white', size=48),
    tx('× 1,206', T(7, 2), y=0.56, c='lime', size=60),
    tx('× TỶ GIÁ', T(7, 3), y=0.65, c='yellow', size=60),
    tx('= GIÁ 1 LƯỢNG', T(7, 4), y=0.74, c='white', size=48),
]))
B.append(dict(**{'from': T(8)}, items=[
    chip('LÀM LUÔN', T(8), y=0.13),
    tx('TỶ GIÁ 26.000', T(9), y=0.26, c='white', size=50),
    tx('3.600 × 1,206 × 26.000', T(10), y=0.36, c='yellow', size=48, maxw=0.92),
    box('≈ 112,8 TRIỆU/LƯỢNG', T(10, 1), y=0.48, c='lime', size=52, maxw=0.92),
    tx('1 CHỈ ≈ 11,3 TRIỆU', T(11), y=0.6, c='white', size=50),
    ph('cp/vtc24/g05_can_vang.jpg', T(11), y=0.76, w=0.42),
]))
B.append(dict(**{'from': T(12)}, trans='through', items=[
    chip('GIẢ SỬ TIỆM BÁN', T(12), y=0.13),
    ph('cp/vtc30/g02_quay_vang.jpg', T(12), cap='quầy vàng miếng', capc='yellow', y=0.31, w=0.58),
    tx('134 TRIỆU', T(12), y=0.5, c='yellow', size=80),
    box('CHÊNH ≈ 21 TRIỆU · GẦN 19%', T(13), y=0.62, c='red', size=42, maxw=0.92),
    tx('GIẬT MÌNH ĐÚNG KHÔNG?', T(14), y=0.72, c='white', size=44),
]))
B.append(dict(**{'from': T(15)}, items=[
    chip('CÔNG BẰNG MÀ NÓI', T(15), y=0.13),
    ph(P + 'g05_cho_vang_ve.jpg', T(15), cap='chi phí đưa vàng về', capc='yellow', y=0.31, w=0.58),
    tx('CHI PHÍ · THUẾ PHÍ · LỜI', T(16), y=0.5, c='white', size=42, maxw=0.92),
    tx('CUNG – CẦU TRONG NƯỚC', T(17), y=0.59, c='yellow', size=44, maxw=0.92),
    box('CHÊNH LÀ CÓ LÝ DO', T(18), y=0.69, c='lime', size=50),
]))
B.append(dict(**{'from': T(19)}, trans='through', items=[
    chip('RỦI RO', T(19), y=0.13),
    ph(P + 'g06_khoang_chenh_co.jpg', T(19), cap='khoản chênh co lại', capc='red', y=0.31, w=0.58),
    tx('THẾ GIỚI ĐỨNG IM', T(20), y=0.5, c='white', size=48),
    tx('CHÊNH CÒN MỘT NỬA', T(20, 1), y=0.59, c='yellow', size=48),
    box('MẤT > 10 TRIỆU/LƯỢNG', T(20, 2), y=0.69, c='red', size=48, maxw=0.92),
    tx('THẾ GIỚI KHÔNG GIẢM VẪN LỖ', T(21), y=0.78, c='white', size=36, maxw=0.92),
]))
B.append(dict(**{'from': T(22)}, trans='through', zoom=1.0, items=[
    chip('TRƯỚC KHI RÚT VÍ', T(22), y=0.13),
    ph('cp/vtc58/g04_tu_hoi.jpg', T(22), capc='yellow', y=0.27, w=0.5),
    tx('THỬ QUY ĐỔI MỘT LẦN', T(22, 1), y=0.45, c='lime', size=44, maxw=0.92),
    tx('CHẤP NHẬN TRẢ CAO HƠN BAO NHIÊU?', T(23), y=0.53, c='white', size=34, maxw=0.92),
    tx('ĐỂ YÊN BAO LÂU?', T(24), y=0.6, c='yellow', size=44),
    tx('VẪN MUA HAY CHỜ HẸP LẠI?', T(25), y=0.67, c='lime', size=40, maxw=0.92),
    tx(DIS, T(25, 1), y=0.76, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
