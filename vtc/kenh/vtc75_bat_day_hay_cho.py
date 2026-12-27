"""vtc75 – "Vàng giảm sâu, bắt đáy hay chờ?" (KỊCH BẢN NHÂN VIÊN – Drive "2712_TOI_FF_ VANG GIAM SAU, BAT DAY HAY CHO", giữ nguyên văn, chỉ đổi cách viết số + bỏ chữ "được" gõ lặp; giọng Vbee Mạnh Dũng) – @firefighter88888, tối 27/12/2026.
Dùng: python3 vtc75_bat_day_hay_cho.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc75/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('BẮT ĐÁY HAY CHỜ?', 0, y=0.13),
    ph('cp/vtc71/g04_fomo.jpg', 0, cap='mua gần 1 năm trước', capc='red', y=0.31, w=0.6),
    tx('10 LƯỢNG', 0, y=0.5, c='yellow', size=80),
    box('LỖ HƠN 250 TRIỆU', T(0, 1), y=0.61, c='red', size=52, maxw=0.92),
    tx('MÓN HỜI HAY NGƯỜI LỖ TIẾP?', T(1), y=0.71, c='white', size=40, maxw=0.92),
]))
B.append(dict(**{'from': T(2)}, trans='through', items=[
    chip('BẮT ĐÁY LÀ GÌ?', T(2), y=0.13),
    ph(P + 'g01_bat_day.jpg', T(2), cap='mua ở giá thấp nhất?', capc='yellow', y=0.31, w=0.58),
    tx('3.636 USD/OUNCE', T(3), y=0.5, c='yellow', size=54, maxw=0.92),
    tx('3 TUẦN GIẢM LIÊN TIẾP', T(3, 1), y=0.59, c='red', size=44, maxw=0.92),
    box('"RẺ RỒI"?', T(4, 1), y=0.69, c='lime', size=54),
]))
B.append(dict(**{'from': T(5)}, items=[
    chip('ĐÁY NHÌN SAU MỚI RÕ', T(5), y=0.13),
    ph('cp/vtc64/g01_bon_bac.jpg', T(5), cap='rẻ hôm nay, rẻ hơn mai?', capc='red', y=0.31, w=0.58),
    tx('RẺ HƠN HÔM QUA', T(5), y=0.5, c='white', size=46),
    tx('≠ RẺ HƠN NGÀY MAI', T(5, 0, 1.3), y=0.59, c='red', size=46, maxw=0.92),
]))
B.append(dict(**{'from': T(7)}, trans='through', items=[
    chip('DỰ BÁO ING', T(7), y=0.13),
    ph('cp/vtc31/g02_ngan_hang.jpg', T(7), cap='chỉ là dự báo', capc='yellow', y=0.31, w=0.58),
    tx('4.500 USD · QUÝ 4/2027', T(7), y=0.5, c='yellow', size=44, maxw=0.92),
    tx('+~24%', T(7, 1), y=0.59, c='lime', size=60),
    box('DỰ BÁO ≠ LỜI HỨA', T(8), y=0.69, c='red', size=48, maxw=0.92),
]))
B.append(dict(**{'from': T(9)}, items=[
    chip('3 PHÉP THỬ', T(9), y=0.13),
    ph('cp/vtc32/g01_hoa_von.jpg', T(9), cap='1 · chi phí vào cửa', capc='lime', y=0.31, w=0.58),
    tx('SJC MUA 135,5 TRIỆU', T(12), y=0.5, c='yellow', size=46, maxw=0.92),
    tx('BÁN LẠI 131,5', T(12, 1), y=0.59, c='red', size=46),
    box('+~3% MỚI HÒA VỐN', T(13), y=0.69, c='lime', size=48, maxw=0.92),
]))
B.append(dict(**{'from': T(14)}, trans='through', items=[
    chip('2 · KHOẢNG CÁCH', T(14), y=0.13),
    ph('cp/vtc30/g03_khoang_cach.jpg', T(14), cap='trong nước vs thế giới', capc='yellow', y=0.31, w=0.58),
    box('CAO HƠN ~21 TRIỆU/LƯỢNG', T(15), y=0.5, c='red', size=40, maxw=0.92),
    tx('KHOẢNG NÀY THU HẸP', T(16), y=0.6, c='white', size=44, maxw=0.92),
    tx('→ GIÁ TRONG NƯỚC CÓ THỂ GIẢM', T(16, 1), y=0.69, c='yellow', size=36, maxw=0.92),
]))
B.append(dict(**{'from': T(17)}, items=[
    chip('3 · SỨC CHỊU ĐỰNG', T(17), y=0.13),
    ph(P + 'g02_mat_ngu.jpg', T(17), cap='có ngủ được không?', capc='red', y=0.31, w=0.58),
    tx('100 → 90 TRIỆU', T(18), y=0.5, c='red', size=56),
    tx('90 → 100', T(19), y=0.6, c='white', size=50),
    box('CẦN TĂNG HƠN 11%', T(19, 1), y=0.7, c='lime', size=48, maxw=0.92),
]))
B.append(dict(**{'from': T(20)}, trans='through', items=[
    chip('CHIA NHIỀU LẦN MUA', T(20), y=0.13),
    ph(P + 'g03_ba_dot.jpg', T(20), cap='ví dụ 30 triệu', capc='yellow', y=0.31, w=0.58),
    tx('3 ĐỢT × 10 TRIỆU', T(21), y=0.5, c='yellow', size=50, maxw=0.92),
    tx('KHÔNG DỒN VÀO 1 MỨC GIÁ', T(22, 1), y=0.6, c='white', size=40, maxw=0.92),
    box('VẪN CÓ THỂ LỖ', T(23), y=0.7, c='red', size=50),
]))
B.append(dict(**{'from': T(24)}, items=[
    chip('TRẢ LỜI 3 CÂU', T(24), y=0.13),
    ph(P + 'g04_truoc_tiem_vang.jpg', T(24), cap='trước khi ra tiệm', capc='lime', y=0.31, w=0.58),
    tx('1 · BAO GIỜ CẦN TIỀN?', T(24, 2), y=0.5, c='white', size=42, maxw=0.92),
    tx('2 · LỖ BAO NHIÊU THÌ CHỊU?', T(24, 3), y=0.59, c='yellow', size=40, maxw=0.92),
    tx('3 · KẾ HOẠCH HAY SỢ LỠ?', T(24, 4), y=0.68, c='white', size=40, maxw=0.92),
]))
B.append(dict(**{'from': T(25)}, trans='through', zoom=1.0, items=[
    chip('BẠN CHỌN GÌ?', T(25), y=0.13),
    ph('cp/vtc35/g01_hai_cua.jpg', T(25), capc='yellow', y=0.27, w=0.5),
    tx('BẮT ĐÁY', T(25), y=0.45, c='lime', size=56),
    tx('HAY CHỜ?', T(25, 0, 0.8), y=0.53, c='yellow', size=52),
    tx(DIS, T(26), y=0.66, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
