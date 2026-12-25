"""vtc67 – "Ngân hàng trung ương mua 321 tấn vàng, nhà đầu tư cá nhân lại chùn tay: ai đang đúng?" (KỊCH BẢN NHÂN VIÊN – Drive "2512_TOI_FN_NGAN HANG TRUNG ƯƠNG MUA 321 TAN VANG, NHA DAU TU CA NHAN LAI CHUN BUOC", giữ nguyên văn, chỉ đổi cách viết số; giọng Vbee Mạnh Dũng) – @financialnews88888, tối 25/12/2026.
Dùng: python3 vtc67_nhtw_321_tan.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc67/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('HAI PHE NGƯỢC CHIỀU', 0, y=0.13),
    ph(P + 'g01_hai_phe.jpg', 0, cap='tổ chức gom mạnh', capc='yellow', y=0.31, w=0.6),
    tx('NHTW +321 TẤN', 0, y=0.5, c='lime', size=66),
    tx('CHỈ TRONG 1 QUÝ', T(0, 0, 2.5), y=0.58, c='yellow', size=40),
    box('CÁ NHÂN −19%', T(1, 1), y=0.68, c='red', size=60),
]))
B.append(dict(**{'from': T(2)}, trans='through', items=[
    chip('AI ĐANG ĐÚNG?', T(2), y=0.13),
    ph('cp/vtc33/g04_giang_co.jpg', T(2), cap='hai phe đi ngược nhau', capc='yellow', y=0.31, w=0.58),
    tx('CÁ MẬP TỔ CHỨC', T(2, 2), y=0.5, c='lime', size=50),
    tx('HAY', T(2, 2, 1.0), y=0.57, c='white', size=40),
    tx('NGƯỜI MUA NHỎ LẺ?', T(2, 2, 1.6), y=0.64, c='red', size=50, maxw=0.92),
]))
B.append(dict(**{'from': T(3)}, items=[
    chip('ĐỪNG VỘI CHẠY RA TIỆM', T(3), y=0.13),
    ph('cp/vtc63/g02_bao_cao.jpg', T(3), cap='Gold Demand Trends', capc='yellow', y=0.31, w=0.58),
    tx('BÁO CÁO QUÝ III/2026', T(4), y=0.5, c='yellow', size=46, maxw=0.92),
    tx('HỘI ĐỒNG VÀNG THẾ GIỚI (WGC)', T(4, 1), y=0.58, c='white', size=36, maxw=0.92),
    box('CÔNG BỐ 3/11', T(4, 2), y=0.67, c='lime', size=46),
]))
B.append(dict(**{'from': T(5)}, trans='through', items=[
    chip('NHTW MUA RÒNG', T(5), y=0.13),
    ph('cp/vtc31/g02_ngan_hang.jpg', T(5), cap='dự trữ dài hạn', capc='lime', y=0.31, w=0.58),
    tx('321 TẤN', T(6), y=0.5, c='lime', size=84),
    tx('+42% SO VỚI CÙNG KỲ', T(6, 1), y=0.6, c='yellow', size=42, maxw=0.92),
    box('CAO NHẤT TỪ QUÝ IV/2024', T(6, 1, 3.0), y=0.69, c='lime', size=40, maxw=0.92),
]))
B.append(dict(**{'from': T(7)}, items=[
    chip('QUỸ ETF VÀNG', T(7), y=0.13),
    ph('cp/vtc43/g01_gom_vang.jpg', T(7), cap='quỹ vàng vật chất', capc='lime', y=0.31, w=0.58),
    tx('+211 TẤN', T(7), y=0.5, c='lime', size=72),
    tx('TỔNG NẮM GIỮ KỶ LỤC', T(7, 1), y=0.6, c='yellow', size=40),
    box('4.256 TẤN', T(7, 1, 2.2), y=0.69, c='lime', size=56),
]))
B.append(dict(**{'from': T(8)}, trans='through', items=[
    chip('CHIỀU NGƯỢC LẠI', T(8), y=0.13),
    ph(P + 'g02_tiem_vang_vang.jpg', T(8), cap='tiệm vàng vắng khách', capc='red', y=0.31, w=0.58),
    tx('MIẾNG + TIỀN VÀNG −19%', T(8, 1), y=0.49, c='red', size=44, maxw=0.92),
    tx('CÒN 268 TẤN', T(8, 2), y=0.56, c='red', size=44),
    tx('TRANG SỨC −17%', T(9), y=0.64, c='red', size=44),
    box('313 TẤN · THẤP NHẤT QUÝ III', T(9, 1), y=0.73, c='red', size=38, maxw=0.92),
]))
B.append(dict(**{'from': T(10)}, items=[
    chip('DÒNG TIỀN PHÂN HÓA', T(10), y=0.13),
    ph('cp/vtc58/g04_tu_hoi.jpg', T(10), cap='giá quá cao', capc='yellow', y=0.31, w=0.58),
    tx('NHTW: DỰ TRỮ DÀI HẠN', T(11), y=0.5, c='lime', size=40, maxw=0.92),
    tx('ETF: THEO DÒNG VỐN', T(11, 1), y=0.58, c='yellow', size=40, maxw=0.92),
    tx('NGƯỜI DÂN: CHÙN TAY', T(11, 2), y=0.66, c='red', size=40, maxw=0.92),
]))
B.append(dict(**{'from': T(12)}, trans='through', items=[
    chip('NHỚ MỘT ĐIỀU', T(12), y=0.13),
    ph('cp/vtc33/g01_hai_lan_day.jpg', T(12), cap='lực đỡ, không phải vé', capc='yellow', y=0.31, w=0.58),
    box('321 TẤN = LỰC ĐỠ', T(12, 1), y=0.5, c='lime', size=52),
    tx('KHÔNG BẢO ĐẢM VÀNG TĂNG', T(12, 2), y=0.59, c='red', size=40, maxw=0.92),
    tx('LÃI SUẤT · USD · TÂM LÝ', T(12, 3), y=0.67, c='yellow', size=40, maxw=0.92),
]))
B.append(dict(**{'from': T(13)}, items=[
    chip('QUY ĐỔI · 1', T(13), y=0.13),
    ph('cp/vtc62/g01_kho_vang_do.jpg', T(13), cap='quy đổi trọng lượng', capc='yellow', y=0.31, w=0.58),
    tx('1 TẤN ≈ 26.666,7 LƯỢNG', T(13, 2), y=0.5, c='white', size=40, maxw=0.92),
    tx('321 TẤN ≈', T(13, 3), y=0.58, c='yellow', size=40),
    box('8,56 TRIỆU LƯỢNG', T(13, 3, 1.6), y=0.67, c='lime', size=52),
]))
B.append(dict(**{'from': T(14)}, trans='through', items=[
    chip('QUY ĐỔI · 2', T(14), y=0.13),
    ph('cp/vtc23/g05_kho_vang.jpg', T(14), cap='giá trị minh họa', capc='yellow', y=0.31, w=0.58),
    tx('SJC 135,5 TRIỆU/LƯỢNG', T(14), y=0.5, c='yellow', size=42, maxw=0.92),
    tx('≈ 1,16', T(14, 1, 2.5), y=0.6, c='lime', size=76),
    box('TRIỆU TỶ ĐỒNG', T(14, 1, 3.2), y=0.7, c='lime', size=50),
]))
B.append(dict(**{'from': T(15)}, items=[
    chip('QUY ĐỔI · 3 · VÍ CỦA BẠN', T(15), y=0.13),
    ph('cp/vtc64/g03_vi_tien.jpg', T(15), cap='1 lượng SJC', capc='yellow', y=0.31, w=0.58),
    tx('MUA 135,5 TRIỆU', T(15, 1), y=0.5, c='white', size=46),
    tx('CHÊNH MUA – BÁN 4 TRIỆU', T(15, 2), y=0.58, c='red', size=40, maxw=0.92),
    box('≈ GẦN 3% CHI PHÍ', T(15, 2, 3.0), y=0.67, c='red', size=50),
    tx('NHTW KHÔNG LƯỚT SÓNG', T(16, 1), y=0.76, c='lime', size=38, maxw=0.92),
]))
B.append(dict(**{'from': T(17)}, trans='through', items=[
    chip('TỰ HỎI 2 CÂU', T(17), y=0.13),
    ph(P + 'g04_kien_nhan.jpg', T(17), cap='kiên nhẫn cầm dài hạn?', capc='yellow', y=0.31, w=0.58),
    tx('1. HIỂU VAI TRÒ VÀNG', T(18, 1), y=0.49, c='lime', size=42, maxw=0.92),
    tx('HAY THẤY ÔNG LỚN GOM?', T(18, 2), y=0.56, c='yellow', size=40, maxw=0.92),
    tx('2. GIÁ RUNG LẮC MẠNH', T(19, 1), y=0.64, c='red', size=42, maxw=0.92),
    box('CÓ ĐỦ KIÊN NHẪN?', T(19, 2), y=0.73, c='red', size=46),
]))
B.append(dict(**{'from': T(20)}, trans='through', zoom=1.0, items=[
    chip('BẠN NGHĨ SAO?', T(20), y=0.13),
    ph(P + 'g03_ca_map.jpg', T(20), capc='yellow', y=0.27, w=0.5),
    tx('NHTW GOM HÀNG TRĂM TẤN?', T(20, 2), y=0.45, c='lime', size=40, maxw=0.9),
    tx('HAY CÁ NHÂN THẬN TRỌNG?', T(20, 3), y=0.53, c='red', size=40, maxw=0.9),
    tx(DIS, T(21), y=0.66, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
