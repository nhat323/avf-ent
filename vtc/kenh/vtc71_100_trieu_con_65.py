"""vtc71 – "100 triệu mua vàng ở đỉnh, có thể chỉ còn 65 triệu!" (KỊCH BẢN NHÂN VIÊN – Drive "2612_TOI_FF_ 100TR MUA VANG O DINH, CO THE CHI CON 65TR", giữ nguyên văn, chỉ đổi cách viết số; giọng Vbee Mạnh Dũng) – @firefighter88888, tối 26/12/2026.
Dùng: python3 vtc71_100_trieu_con_65.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc71/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('MUA VÀNG Ở ĐỈNH', 0, y=0.13),
    ph(P + 'g01_tien_teo.jpg', 0, cap='tiền teo dần', capc='red', y=0.31, w=0.6),
    tx('100 TRIỆU', 0, y=0.5, c='yellow', size=78),
    box('CHỈ CÒN 65 TRIỆU', T(0, 1), y=0.61, c='red', size=52, maxw=0.92),
]))
B.append(dict(**{'from': T(1)}, trans='through', items=[
    chip('MẤT 35 TRIỆU', T(1), y=0.13),
    ph('cp/vtc27/g01_vang_roi.jpg', T(1), cap='đáng sợ hơn là hòa vốn', capc='red', y=0.31, w=0.58),
    tx('−35 TRIỆU', T(1), y=0.5, c='red', size=80),
    box('CẦN TĂNG ~54% MỚI HÒA', T(1, 1, 1.5), y=0.61, c='yellow', size=44, maxw=0.92),
    tx('HẦM TRÚ ẨN AN TOÀN?', T(2), y=0.71, c='white', size=44, maxw=0.92),
]))
B.append(dict(**{'from': T(3)}, items=[
    chip('CHỈ NHÌN CON SỐ', T(3), y=0.13),
    ph('cp/vtc63/g02_bao_cao.jpg', T(3), cap='số liệu thực tế', capc='yellow', y=0.31, w=0.58),
    tx('KHÔNG KHUYÊN MUA', T(3), y=0.5, c='white', size=46),
    tx('KHÔNG KHUYÊN BÁN', T(3, 1), y=0.58, c='white', size=46),
    box('VÀNG NĂM 2026', T(4, 1), y=0.68, c='lime', size=52),
]))
B.append(dict(**{'from': T(5)}, trans='through', items=[
    chip('ĐỈNH → ĐÁY 2026', T(5), y=0.13),
    ph('cp/vtc40/g01_dinh_nui.jpg', T(5), cap='từ đỉnh tháng 1', capc='yellow', y=0.31, w=0.58),
    tx('CUỐI T1: > 5.500 USD', T(5, 1), y=0.5, c='lime', size=46, maxw=0.92),
    tx('CUỐI T11: < 3.500 USD', T(6, 1), y=0.59, c='red', size=46, maxw=0.92),
    box('−35% TỪ ĐỈNH (WGC)', T(7, 1), y=0.69, c='red', size=46, maxw=0.92),
]))
B.append(dict(**{'from': T(8)}, items=[
    chip('VÌ SAO GIẢM?', T(8), y=0.13),
    ph('cp/vtc39/g03_lai_suat.jpg', T(8), cap='nhiều lực cùng ép', capc='red', y=0.31, w=0.58),
    tx('USD MẠNH LÊN', T(9), y=0.5, c='yellow', size=46),
    tx('LỢI SUẤT MỸ TĂNG', T(9, 1), y=0.58, c='yellow', size=46),
    tx('FED THẮT CHẶT', T(9, 2), y=0.66, c='yellow', size=46),
    box('TÂM LÝ ĐỔI CHIỀU', T(9, 2, 3.0), y=0.75, c='red', size=44, maxw=0.92),
]))
B.append(dict(**{'from': T(10)}, trans='through', items=[
    chip('CHI TIẾT ĐÁNG CHÚ Ý', T(10), y=0.13),
    ph('cp/vtc42/g04_thoi_gian.jpg', T(10), cap='nhìn mốc nào?', capc='yellow', y=0.31, w=0.58),
    tx('TỪ ĐẦU 2026: −16%', T(11, 1), y=0.5, c='red', size=50, maxw=0.92),
    box('SO CUỐI 2024: +40%', T(12, 1), y=0.61, c='lime', size=50, maxw=0.92),
]))
B.append(dict(**{'from': T(13)}, items=[
    chip('ĐAU NHƯNG CHƯA HẾT VAI', T(13), y=0.13),
    ph(P + 'g02_ham_tru_an.jpg', T(13), cap='hầm trú ẩn có vết nứt', capc='yellow', y=0.31, w=0.58),
    tx('MUA ĐỈNH: LỖ NẶNG', T(13, 1), y=0.5, c='red', size=48, maxw=0.92),
    box('VÀNG VẪN CÓ VAI TRÒ', T(13, 2), y=0.61, c='lime', size=46, maxw=0.92),
]))
B.append(dict(**{'from': T(14)}, trans='through', items=[
    chip('PHÉP TÍNH ĐƠN GIẢN', T(14), y=0.13),
    ph(P + 'g03_phep_tinh.jpg', T(14), cap='giảm 35% ≠ tăng 35%', capc='yellow', y=0.31, w=0.58),
    tx('100 TRIỆU −35%', T(15), y=0.49, c='yellow', size=54),
    box('= 65 TRIỆU', T(16), y=0.58, c='red', size=58),
    tx('VỀ 100: CẦN +54%', T(17, 1), y=0.67, c='lime', size=50, maxw=0.92),
    tx('CHỨ KHÔNG PHẢI 35%', T(17, 2), y=0.75, c='white', size=40, maxw=0.92),
]))
B.append(dict(**{'from': T(18)}, items=[
    chip('SỐ TIỀN BỎ VÀO', T(18), y=0.13),
    ph('cp/vtc37/g05_chia_von.jpg', T(18), cap='bỏ bao nhiêu?', capc='yellow', y=0.31, w=0.58),
    tx('BỎ 30 TRIỆU', T(18), y=0.5, c='yellow', size=54),
    box('GIẢM 10,5 TRIỆU', T(18, 1), y=0.6, c='red', size=50, maxw=0.92),
    tx('BỎ BAO NHIÊU QUAN TRỌNG', T(19), y=0.7, c='lime', size=38, maxw=0.92),
    tx('NHƯ MUA Ở GIÁ NÀO', T(19, 0, 2.2), y=0.77, c='lime', size=38, maxw=0.92),
]))
B.append(dict(**{'from': T(20)}, trans='through', items=[
    chip('BÀI HỌC', T(20), y=0.13),
    ph(P + 'g04_fomo.jpg', T(20), cap='sợ bỏ lỡ', capc='red', y=0.31, w=0.58),
    tx('KHÔNG PHẢI LÚC NÀO CŨNG TĂNG', T(21), y=0.5, c='white', size=38, maxw=0.92),
    tx('HẦM TRÚ ẨN ≠ KHÔNG LỖ', T(22), y=0.59, c='red', size=44, maxw=0.92),
    box('ĐỪNG MUA VÌ SỢ LỠ', T(23, 1), y=0.69, c='yellow', size=46, maxw=0.92),
]))
B.append(dict(**{'from': T(24)}, trans='through', zoom=1.0, items=[
    chip('BẠN CHỌN GÌ?', T(24), y=0.13),
    ph('cp/vtc35/g01_hai_cua.jpg', T(24), capc='yellow', y=0.27, w=0.5),
    tx('GIỮ VÀNG DÀI HẠN?', T(24, 1), y=0.45, c='lime', size=42, maxw=0.9),
    tx('HAY CẮT LỖ KHI ĐẢO CHIỀU?', T(24, 1, 2.0), y=0.53, c='red', size=40, maxw=0.9),
    tx(DIS, T(25), y=0.66, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
