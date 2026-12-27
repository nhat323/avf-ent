"""vtc73 – "Cả thế giới siết tiền, vàng đi đâu?" (KỊCH BẢN NHÂN VIÊN – Drive "2712_TRUA_FF_ CA THE GIOI SIET TIEN, VANG DI DAU", giữ nguyên văn, chỉ đổi cách viết số; giọng Vbee Mạnh Dũng) – @firefighter88888, trưa 27/12/2026.
Dùng: python3 vtc73_the_gioi_siet_tien.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc73/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('THẾ GIỚI SIẾT TIỀN', 0, y=0.13),
    ph(P + 'g01_ba_ong_lon.jpg', 0, cap='3 ông lớn', capc='red', y=0.31, w=0.6),
    tx('10 NGÀY', 0, y=0.5, c='yellow', size=84),
    box('3 ÔNG LỚN RA TAY', T(0, 1), y=0.61, c='red', size=50, maxw=0.92),
    tx('ĐANG GIỮ VÀNG?', T(1), y=0.71, c='white', size=46),
]))
B.append(dict(**{'from': T(2)}, trans='through', items=[
    chip('LỊCH TĂNG LÃI', T(2), y=0.13),
    ph('cp/vtc41/g04_chau_au.jpg', T(2), cap='lần lượt ra tay', capc='yellow', y=0.31, w=0.58),
    tx('9/12: MỸ', T(2), y=0.5, c='yellow', size=48),
    tx('17/12: CHÂU ÂU', T(3), y=0.58, c='yellow', size=48),
    tx('18/12: NHẬT BẢN', T(4), y=0.66, c='yellow', size=48),
    box('CÙNG +0,25 ĐIỂM %', T(5), y=0.76, c='red', size=46, maxw=0.92),
]))
B.append(dict(**{'from': T(6)}, items=[
    chip('RIÊNG NHẬT BẢN', T(6), y=0.13),
    ph(P + 'g03_tokyo_tien_re.jpg', T(6), cap='hết thời tiền rẻ', capc='yellow', y=0.31, w=0.58),
    tx('TỪNG CÓ TIỀN SIÊU RẺ', T(6, 1), y=0.5, c='white', size=44, maxw=0.92),
    box('LÃI CAO NHẤT 31 NĂM', T(6, 2), y=0.61, c='red', size=48, maxw=0.92),
]))
B.append(dict(**{'from': T(7)}, trans='through', items=[
    chip('VÌ SAO TĂNG LÃI?', T(7), y=0.13),
    ph(P + 'g02_dap_phanh.jpg', T(7), cap='đạp phanh', capc='red', y=0.31, w=0.58),
    tx('LẠM PHÁT', T(7), y=0.5, c='red', size=60),
    tx('VAY ĐẮT → CHI CHẬM', T(8), y=0.6, c='yellow', size=46, maxw=0.92),
    box('NHƯ ĐẠP PHANH XE', T(9), y=0.7, c='lime', size=48, maxw=0.92),
]))
B.append(dict(**{'from': T(10)}, items=[
    chip('VÍ DỤ GỬI TIỀN', T(10), y=0.13),
    ph('cp/vtc42/g03_gui_tiet_kiem.jpg', T(10), cap='giả sử lãi 6%', capc='yellow', y=0.31, w=0.58),
    tx('100 TRIỆU × 6%/NĂM', T(10), y=0.5, c='white', size=48, maxw=0.92),
    box('+6 TRIỆU', T(11, 1), y=0.61, c='lime', size=62),
]))
B.append(dict(**{'from': T(12)}, trans='through', items=[
    chip('CHI PHÍ CƠ HỘI', T(12), y=0.13),
    ph('cp/vtc63/g03_chi_phi_co_hoi.jpg', T(12), cap='phần bỏ lỡ', capc='red', y=0.31, w=0.58),
    tx('VÀNG: 0 ĐỒNG LÃI', T(12), y=0.5, c='yellow', size=50, maxw=0.92),
    box('BỎ LỠ 6 TRIỆU', T(13), y=0.61, c='red', size=52),
    tx('LÃI CÀNG CAO, GIÁ CÀNG LỚN', T(14), y=0.71, c='white', size=38, maxw=0.92),
]))
B.append(dict(**{'from': T(15)}, items=[
    chip('VÀNG MIẾNG SJC', T(15), y=0.13),
    ph('cp/vtc30/g02_quay_vang.jpg', T(15), cap='mua rồi bán lại ngay', capc='yellow', y=0.31, w=0.58),
    tx('MUA 135,5 TRIỆU', T(15, 1), y=0.5, c='yellow', size=50, maxw=0.92),
    tx('BÁN LẠI 131,5', T(15, 2), y=0.59, c='red', size=50),
    box('100 TRIỆU: HỤT GẦN 3 TRIỆU', T(16, 1), y=0.69, c='red', size=40, maxw=0.92),
]))
B.append(dict(**{'from': T(17)}, trans='through', items=[
    chip('KHÔNG MỘT CHIỀU', T(17), y=0.13),
    ph('cp/vtc39/g02_do_la.jpg', T(17), cap='đô la và vàng', capc='lime', y=0.31, w=0.58),
    tx('EURO, YÊN MẠNH LÊN', T(18), y=0.5, c='white', size=46, maxw=0.92),
    box('ĐÔ YẾU → ĐỠ GIÁ VÀNG', T(19), y=0.61, c='lime', size=44, maxw=0.92),
]))
B.append(dict(**{'from': T(20)}, items=[
    chip('TIỀN GỬI CŨNG MẤT', T(20), y=0.13),
    ph('cp/vtc54/g03_tien_tan.jpg', T(20), cap='sức mua hao dần', capc='red', y=0.31, w=0.58),
    tx('LẠM PHÁT > LÃI GỬI', T(20, 1), y=0.5, c='red', size=48, maxw=0.92),
    tx('MẤT DẦN SỨC MUA', T(20, 2), y=0.59, c='yellow', size=46, maxw=0.92),
    box('LÃI TĂNG ≠ VÀNG CHẮC RƠI', T(21), y=0.69, c='lime', size=40, maxw=0.92),
]))
B.append(dict(**{'from': T(22)}, trans='through', items=[
    chip('HỎI MÌNH 2 CÂU', T(22), y=0.13),
    ph(P + 'g04_hai_cau_hoi.jpg', T(22), cap='tự trả lời trước', capc='yellow', y=0.31, w=0.58),
    tx('1 · CẦN DÙNG TRONG 1 NĂM?', T(23), y=0.5, c='white', size=40, maxw=0.92),
    tx('2 · LỜI NHANH HAY PHÒNG THÂN?', T(24), y=0.59, c='yellow', size=38, maxw=0.92),
]))
B.append(dict(**{'from': T(25)}, trans='through', zoom=1.0, items=[
    chip('BẠN CHỌN GÌ?', T(25), y=0.13),
    ph('cp/vtc42/g05_can_do.jpg', T(25), capc='yellow', y=0.27, w=0.5),
    tx('GỬI', T(25), y=0.45, c='lime', size=56),
    tx('HAY VÀNG?', T(25, 0, 0.8), y=0.53, c='yellow', size=52),
    tx(DIS, T(26), y=0.66, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
