"""vtc80 – "18K có bao nhiêu vàng?" (KỊCH BẢN NHÂN VIÊN – Drive "2912_TRUA_FN_18K CO BAO NHIEU VANG", giữ nguyên văn, chỉ đổi cách viết số; giọng Vbee Mạnh Dũng) – @financialnews88888, trưa 29/12/2026.
Dùng: python3 vtc80_18k_co_bao_nhieu_vang.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc80/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('18K CÓ BAO NHIÊU VÀNG?', 0, y=0.13),
    ph(P + 'g01_deo_nhan.jpg', 0, cap='nhẫn vàng 18K', capc='yellow', y=0.31, w=0.6),
    tx('NHẪN 18K', 0, y=0.5, c='yellow', size=80),
    box('1/4 KHÔNG PHẢI VÀNG', T(2), y=0.64, c='red', size=52, maxw=0.92),
]))
B.append(dict(**{'from': T(3)}, trans='through', items=[
    chip('KHÔNG AI LỪA BẠN', T(3), y=0.13),
    ph('cp/vtc30/g05_nhan_vang.jpg', T(3), cap='con số ghi trên nhẫn', capc='lime', y=0.31, w=0.58),
    tx('ĐỪNG GIẬN TIỆM VỘI', T(3), y=0.5, c='white', size=46, maxw=0.92),
    box('CON SỐ GHI RÀNH RÀNH', T(4), y=0.61, c='lime', size=46, maxw=0.92),
]))
B.append(dict(**{'from': T(5)}, items=[
    chip('K = KARAT', T(5), y=0.13),
    ph(P + 'g02_ba_mau_vang.jpg', T(5), cap='độ tinh khiết', capc='yellow', y=0.3, w=0.56),
    tx('TÍNH TRÊN 24 PHẦN', T(5, 2), y=0.47, c='white', size=44),
    tx('24K ≈ NGUYÊN CHẤT', T(6), y=0.55, c='yellow', size=48),
    tx('18K = 75% VÀNG', T(7), y=0.63, c='lime', size=54),
    tx('14K ≈ 58%', T(8), y=0.71, c='red', size=54),
]))
B.append(dict(**{'from': T(9)}, trans='through', items=[
    chip('CỨ MUA 24K?', T(9), y=0.13),
    ph(P + 'g03_nhan_mop.jpg', T(9), cap='va quẹt là móp', capc='red', y=0.31, w=0.58),
    tx('CHƯA CHẮC ĐÂU', T(10), y=0.5, c='yellow', size=56),
    box('VÀNG NGUYÊN CHẤT MỀM', T(11), y=0.61, c='red', size=46, maxw=0.92),
]))
B.append(dict(**{'from': T(12)}, items=[
    chip('VÀNG CỨNG HƠN', T(12), y=0.13),
    ph(P + 'g04_gan_da.jpg', T(12), cap='gắn đá · chạm hoa văn', capc='yellow', y=0.31, w=0.58),
    tx('GẮN ĐÁ · CHẠM HOA VĂN', T(12), y=0.5, c='white', size=42, maxw=0.92),
    box('18K SINH RA ĐỂ ĐEO', T(13), y=0.61, c='lime', size=50, maxw=0.92),
]))
B.append(dict(**{'from': T(14)}, trans='through', items=[
    chip('ĐỂ Ý TIỀN CÔNG', T(14), y=0.13),
    ph('cp/vtc53/g02_tho_kim_hoan.jpg', T(14), cap='trả cho người thợ', capc='yellow', y=0.31, w=0.58),
    tx('TIỀN CÔNG', T(14), y=0.5, c='yellow', size=80),
    tx('MUA: CỘNG VÀO', T(15), y=0.61, c='white', size=46),
    box('BÁN: KHÓ LẤY LẠI', T(15, 1), y=0.71, c='red', size=50),
]))
B.append(dict(**{'from': T(16)}, items=[
    chip('TÍNH THỬ · 1 CHỈ', T(16), y=0.13),
    tx('GIẢ SỬ 1 CHỈ NGUYÊN CHẤT', T(17), y=0.26, c='white', size=40, maxw=0.92),
    tx('13 TRIỆU', T(17), y=0.34, c='yellow', size=80),
    tx('1 CHỈ 18K ≈ 2,81 GRAM VÀNG', T(18), y=0.47, c='white', size=38, maxw=0.92),
    box('≈ 9,75 TRIỆU', T(18, 1), y=0.56, c='lime', size=64),
    tx('1 CHỈ 14K', T(19), y=0.68, c='white', size=44),
    box('≈ 7,6 TRIỆU', T(19), y=0.77, c='yellow', size=64),
]))
B.append(dict(**{'from': T(20)}, trans='through', items=[
    chip('MUA RỒI BÁN', T(20), y=0.13),
    ph(P + 'g05_tien_cong.jpg', T(20), cap='nhẫn 18K + tiền công', capc='yellow', y=0.29, w=0.54),
    tx('MUA: 9,75 + 1 = 10,75 TRIỆU', T(20, 1), y=0.46, c='white', size=40, maxw=0.92),
    tx('BÁN: 9,5 TRIỆU', T(21, 1), y=0.55, c='yellow', size=52),
    box('HỤT 1,25 TRIỆU ≈ 12%', T(22), y=0.66, c='red', size=50, maxw=0.92),
    tx('GIÁ VÀNG KHÔNG ĐỔI', T(22, 2), y=0.76, c='lime', size=44),
]))
B.append(dict(**{'from': T(23)}, items=[
    chip('ĐEO CŨNG ĐÁNG', T(23), y=0.13),
    ph('cp/vtc50/g02_bong_tai_day_chuyen.jpg', T(23), cap='món đồ mình thích', capc='lime', y=0.31, w=0.58),
    tx('ĐEO LÊN THẤY VUI', T(24, 1), y=0.5, c='lime', size=50),
    box('ĐỪNG TƯỞNG LÀ ĐỂ DÀNH', T(25), y=0.61, c='red', size=46, maxw=0.92),
]))
B.append(dict(**{'from': T(26)}, trans='through', zoom=1.0, items=[
    chip('BẠN THUỘC PHE NÀO?', T(26), y=0.13),
    ph(P + 'g06_hai_phe.jpg', T(26), capc='yellow', y=0.27, w=0.5),
    tx('MUA VÌ VÀNG HAY VÌ KIỂU?', T(26), y=0.45, c='white', size=40, maxw=0.92),
    tx('CẦN TIỀN GẤP, BÁN MÓN NÀO?', T(27), y=0.53, c='yellow', size=38, maxw=0.92),
    tx('ĐEO CHO ĐẸP · NHẪN TRƠN CẤT TỦ', T(28), y=0.61, c='lime', size=34, maxw=0.92),
    tx(DIS, T(29), y=0.71, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
