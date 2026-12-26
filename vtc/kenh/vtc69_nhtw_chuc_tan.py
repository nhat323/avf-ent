"""vtc69 – "Người dân mua vàng từng chỉ, ngân hàng trung ương mua hàng chục tấn!" (KỊCH BẢN NHÂN VIÊN – Drive "2612_TRUA_FF_ NGUOI MUA TUNG CHI, NHTU MUA CHUC TAN", giữ nguyên văn, chỉ đổi cách viết số; giọng Vbee Mạnh Dũng) – @firefighter88888, trưa 26/12/2026.
Dùng: python3 vtc69_nhtw_chuc_tan.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc69/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('TỪNG CHỈ VS HÀNG TẤN', 0, y=0.13),
    ph(P + 'g01_tung_chi.jpg', 0, cap='người mua nhỏ lẻ', capc='yellow', y=0.31, w=0.6),
    tx('BẠN: TỪNG CHỈ', 0, y=0.5, c='yellow', size=54),
    tx('TỪNG LƯỢNG', T(0, 1), y=0.58, c='yellow', size=46),
    box('HỌ: HÀNG TRĂM TẤN', T(1), y=0.68, c='lime', size=50, maxw=0.92),
]))
B.append(dict(**{'from': T(2)}, trans='through', items=[
    chip('9 THÁNG MUA RÒNG', T(2), y=0.13),
    ph(P + 'g02_xe_nang_vang.jpg', T(2), cap='gom vàng quy mô lớn', capc='lime', y=0.31, w=0.58),
    tx('675 TẤN', T(2, 1), y=0.5, c='lime', size=88),
    box('≈ 66.000 LƯỢNG/NGÀY', T(3), y=0.62, c='yellow', size=46, maxw=0.92),
]))
B.append(dict(**{'from': T(4)}, items=[
    chip('HỌ LÀ AI?', T(4), y=0.13),
    ph('cp/vtc31/g02_ngan_hang.jpg', T(4), cap='dự trữ quốc gia', capc='yellow', y=0.31, w=0.58),
    box('NGÂN HÀNG TRUNG ƯƠNG', T(5), y=0.5, c='lime', size=46, maxw=0.92),
    tx('KHÔNG PHẢI TIN ĐỒN', T(6), y=0.6, c='white', size=42),
    tx('SỐ LIỆU HỘI ĐỒNG VÀNG TG', T(7), y=0.68, c='yellow', size=38, maxw=0.92),
]))
B.append(dict(**{'from': T(8)}, trans='through', items=[
    chip('BÁO CÁO QUÝ III/2026', T(8), y=0.13),
    ph('cp/vtc63/g02_bao_cao.jpg', T(8), cap='NHTW và tổ chức chính thức', capc='yellow', y=0.31, w=0.58),
    tx('675 TẤN / 9 THÁNG', T(8, 1), y=0.5, c='lime', size=54, maxw=0.92),
    box('+6% SO VỚI CÙNG KỲ', T(8, 2), y=0.6, c='lime', size=46, maxw=0.92),
]))
B.append(dict(**{'from': T(9)}, items=[
    chip('HÀN QUỐC QUAY LẠI', T(9), y=0.13),
    ph(P + 'g03_seoul_tuyet.jpg', T(9), cap='Ngân hàng Trung ương Hàn Quốc', capc='yellow', y=0.31, w=0.58),
    tx('NGÀY 14/12', T(9), y=0.5, c='yellow', size=46),
    tx('MUA 350 KG VÀNG', T(9, 1), y=0.58, c='lime', size=52),
    box('LẦN ĐẦU SAU 13 NĂM', T(9, 2), y=0.68, c='lime', size=46, maxw=0.92),
]))
B.append(dict(**{'from': T(10)}, trans='through', items=[
    chip('VÌ SAO HỌ MUA?', T(10), y=0.13),
    ph('cp/vtc62/g01_kho_vang_do.jpg', T(10), cap='quản lý dự trữ', capc='yellow', y=0.31, w=0.58),
    tx('ĐA DẠNG HÓA DỰ TRỮ', T(11), y=0.5, c='lime', size=44, maxw=0.92),
    tx('BỚT PHỤ THUỘC 1 ĐỒNG TIỀN', T(11, 1), y=0.58, c='yellow', size=38, maxw=0.92),
    tx('PHÒNG RỦI RO ĐỊA CHÍNH TRỊ', T(11, 1, 2.8), y=0.66, c='yellow', size=38, maxw=0.92),
]))
B.append(dict(**{'from': T(12)}, items=[
    chip('NHƯNG KHOAN!', T(12), y=0.13),
    ph('cp/vtc39/g05_dao_roi.jpg', T(12), cap='không chắc chắn tăng', capc='red', y=0.31, w=0.58),
    tx('NHTW MUA ≠ CHẮC TĂNG', T(13), y=0.5, c='red', size=46, maxw=0.92),
    tx('NĂM 2026', T(14), y=0.59, c='white', size=44),
    box('−35% SO VỚI ĐỈNH THÁNG 1', T(14, 2), y=0.68, c='red', size=42, maxw=0.92),
]))
B.append(dict(**{'from': T(15)}, trans='through', items=[
    chip('GIÁ VÀNG CÒN PHỤ THUỘC', T(15), y=0.13),
    ph('cp/vtc33/g04_giang_co.jpg', T(15), cap='nhiều lực kéo cùng lúc', capc='yellow', y=0.31, w=0.58),
    tx('ĐỒNG USD', T(15, 1), y=0.5, c='yellow', size=50),
    tx('LÃI SUẤT', T(15, 2), y=0.58, c='yellow', size=50),
    box('DÒNG TIỀN · TÂM LÝ', T(15, 3), y=0.67, c='lime', size=46, maxw=0.92),
]))
B.append(dict(**{'from': T(16)}, items=[
    chip('PHÉP TÍNH CỦA WGC', T(16), y=0.13),
    ph('cp/vtc43/g01_gom_vang.jpg', T(16), cap='mô hình ước tính', capc='yellow', y=0.31, w=0.58),
    tx('NHTW MUA THÊM 50 TẤN', T(17, 1), y=0.49, c='white', size=44, maxw=0.92),
    box('GIÁ ĐƯỢC ĐỠ ~3%', T(17, 3), y=0.58, c='lime', size=52),
    tx('100 TRIỆU → ~3 TRIỆU', T(18, 1), y=0.67, c='lime', size=44, maxw=0.92),
    tx('KHÔNG PHẢI LỜI HỨA LỢI NHUẬN', T(19, 1), y=0.75, c='red', size=36, maxw=0.92),
]))
B.append(dict(**{'from': T(20)}, trans='through', items=[
    chip('NHTW NGHĨ DÀI HẠN', T(20), y=0.13),
    ph('cp/vtc67/g04_kien_nhan.jpg', T(20), cap='chờ được nhiều năm', capc='lime', y=0.31, w=0.58),
    box('QUẢN LÝ DỰ TRỮ QUỐC GIA', T(21), y=0.5, c='lime', size=42, maxw=0.92),
    tx('TRONG DÀI HẠN', T(21, 0, 2.6), y=0.6, c='yellow', size=46),
]))
B.append(dict(**{'from': T(22)}, items=[
    chip('CÒN BẠN THÌ SAO?', T(22), y=0.13),
    ph(P + 'g04_muc_tieu.jpg', T(22), cap='mua vàng để làm gì?', capc='yellow', y=0.31, w=0.58),
    tx('GIỮ TÀI SẢN? TÍCH LŨY?', T(23), y=0.5, c='lime', size=42, maxw=0.92),
    tx('HAY LƯỚT VÀI THÁNG?', T(23, 1), y=0.58, c='yellow', size=42, maxw=0.92),
    box('CHỊU NỔI 1 NĂM GIẢM?', T(24, 1), y=0.68, c='red', size=46, maxw=0.92),
]))
B.append(dict(**{'from': T(25)}, trans='through', items=[
    chip('ĐỪNG CHỈ NHÌN CÁ MẬP', T(25), y=0.13),
    ph('cp/vtc67/g03_ca_map.jpg', T(25), cap='hiểu vì sao họ mua', capc='yellow', y=0.31, w=0.58),
    tx('HIỂU VÌ SAO HỌ MUA', T(26), y=0.5, c='yellow', size=46, maxw=0.92),
    box('RÕ MỤC TIÊU CỦA MÌNH', T(26, 0, 2.2), y=0.6, c='lime', size=46, maxw=0.92),
]))
B.append(dict(**{'from': T(27)}, trans='through', zoom=1.0, items=[
    chip('BẠN THUỘC PHE NÀO?', T(27), y=0.13),
    ph('cp/vtc62/g05_chon_phe.jpg', T(27), capc='yellow', y=0.27, w=0.5),
    tx('THEO DÒNG TIỀN LỚN?', T(27), y=0.45, c='lime', size=40, maxw=0.9),
    tx('HAY ĐỨNG NGOÀI QUAN SÁT?', T(27, 1), y=0.53, c='red', size=40, maxw=0.9),
    tx(DIS, T(27, 1, 1.5), y=0.66, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
