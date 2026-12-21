"""vtc51 – "Vàng 2026: một năm bập bênh cùng đồng đô la" (KỊCH BẢN NHÂN VIÊN – file "Financial_News" bài 1, chủ gửi 21/12/2026 17:12, giữ nguyên văn) – @financialnews88888, tối 21/12.
Số liệu theo kịch bản nhân viên (WGC, LBMA, SJC sáng 21/12).
Dùng: python3 vtc51_bap_benh_vang_do_la.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc51/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('VÀNG 2026', 0, y=0.13),
    ph(P + 'g01_bap_benh.jpg', 0, cap='trò bập bênh', capc='yellow', y=0.31, w=0.6),
    tx('MỘT NĂM BẬP BÊNH', 0.4, y=0.49, c='yellow', size=66, maxw=0.9),
    tx('CÙNG ĐỒNG ĐÔ LA', 0.9, y=0.57, c='lime', size=62, maxw=0.9),
    ic('up', T(1), x=0.3, y=0.67, c='lime', size=70),
    ic('down', T(1), x=0.7, y=0.67, c='red', size=70),
    box('VÀNG XUỐNG · ĐÔ LA LÊN', T(2, 1), y=0.76, c='yellow', size=44),
]))
B.append(dict(**{'from': T(3)}, trans='through', items=[
    chip('NGÀY 29/1', T(3), y=0.13),
    ph('cp/vtc40/g01_dinh_nui.jpg', T(3), cap='đỉnh của năm', capc='lime', y=0.3, w=0.56),
    tx('VÀNG VƯỢT', T(3, 2), y=0.47, size=46),
    tx('5.500 ĐÔ', T(3, 2, 0.6), y=0.55, c='lime', size=110),
    box('ĐÔ LA CHẠM ĐÁY CẢ NĂM', T(4, 1), y=0.65, c='red', size=42),
]))
B.append(dict(**{'from': T(5)}, items=[
    chip('TỪ ĐÓ', T(5), y=0.13),
    ph('cp/vtc25/g02_usd.jpg', T(5, 1), cap='đô la đi lên', capc='lime', y=0.3, w=0.56),
    ic('up', T(5, 3), x=0.2, y=0.48, c='lime', size=64),
    tx('ĐÔ LA +6% TỪ ĐÁY', T(5, 3), x=0.58, y=0.48, c='lime', size=50, maxw=0.74),
    ic('down', T(5, 4), x=0.2, y=0.56, c='red', size=64),
    tx('VÀNG TỤT DỐC', T(5, 4), x=0.58, y=0.56, c='red', size=50, maxw=0.74),
    tx('CUỐI THÁNG 11: DƯỚI 3.500', T(6, 1), y=0.65, c='yellow', size=44, maxw=0.9),
    box('-16% · NĂM TỆ NHẤT HƠN 10 NĂM', T(7, 1), y=0.73, c='red', size=38),
]))
B.append(dict(**{'from': T(8)}, trans='through', items=[
    chip('HÔM NAY 21/12', T(8), y=0.13),
    tx('~3.660', T(8, 2, 0.3), y=0.29, c='yellow', size=150),
    tx('THẤP HƠN ĐỈNH ~1/3', T(8, 3), y=0.39, c='red', size=50),
    tx('1 THÁNG QUA (LBMA)', T(9), y=0.49, size=40),
    tx('3.500 – 3.770', T(9, 1, 1.5), y=0.565, c='lime', size=86),
    tx('TUẦN QUA: VÀNG -2%', T(10), y=0.65, c='red', size=44),
    box('ĐÔ LA TĂNG 8 TUẦN LIỀN', T(10, 2), y=0.73, c='lime', size=42),
]))
B.append(dict(**{'from': T(11)}, items=[
    chip('TRONG NƯỚC · SJC', T(11), y=0.13),
    ph('cp/vtc24/g03_vang_mieng.jpg', T(11), cap='sáng nay', capc='lime', y=0.3, w=0.42),
    tx('BÁN RA', T(11, 1), x=0.27, y=0.46, size=36),
    tx('135,5', T(11, 1, 1.2), x=0.27, y=0.525, c='yellow', size=90),
    tx('MUA VÀO', T(11, 2), x=0.73, y=0.46, size=36),
    tx('131,5', T(11, 2, 0.6), x=0.73, y=0.525, c='lime', size=90),
    tx('triệu đồng một lượng', T(11, 2, 1.2), y=0.6, size=34, upper=False),
    box('KHÔNG GIẢM Y HỆT THẾ GIỚI', T(12, 1), y=0.68, c='red', size=40),
]))
B.append(dict(**{'from': T(13)}, trans='through', items=[
    chip('AI ĐỠ GIÁ VÀNG?', T(13), y=0.13),
    ph(P + 'g02_cho_gom_hang.jpg', T(14), cap='người lặng lẽ gom', capc='yellow', y=0.3, w=0.58),
    tx('3 NHÓM GOM HÀNG', T(15), y=0.5, c='yellow', size=60),
]))
B.append(dict(**{'from': T(16)}, items=[
    chip('3 NHÓM GOM HÀNG', T(16), y=0.13),
    ph(P + 'g05_quy_etf.jpg', T(16), cap='quỹ ETF', capc='lime', y=0.29, w=0.54),
    tx('ETF: ~40 TỶ ĐÔ', T(16), y=0.46, c='lime', size=60),
    tx('VÀNG THỎI, XU +7%', T(17, 1), y=0.54, c='lime', size=52, maxw=0.9),
    tx('9 tháng đầu năm', T(17, 1, 1.2), y=0.6, size=32, upper=False),
    tx('NGÂN HÀNG TRUNG ƯƠNG', T(17, 2), y=0.67, size=40, maxw=0.9),
    tx('675 TẤN', T(17, 2, 2.0), y=0.74, c='yellow', size=86),
    box('TUẦN NÀY: CHÂU Á TRẦM LẮNG', T(18, 1), y=0.83, c='red', size=36),
]))
B.append(dict(**{'from': T(19)}, trans='through', items=[
    chip('CHI TIẾT THÚ VỊ', T(19), y=0.13),
    ph(P + 'g03_hai_thuoc_do.jpg', T(20), cap='km hay dặm?', capc='yellow', y=0.31, w=0.6),
    tx('CÙNG QUÃNG ĐƯỜNG', T(20, 1), y=0.5, size=50),
    tx('HAI CON SỐ KHÁC NHAU', T(20, 1, 1.4), y=0.58, c='yellow', size=52, maxw=0.9),
    box('TÍNH BẰNG TIỀN NÀO?', T(21, 1), y=0.68, c='lime', size=44),
]))
B.append(dict(**{'from': T(22)}, items=[
    chip('VÀNG GIẢM BAO NHIÊU?', T(22), y=0.13),
    ph(P + 'g04_nhieu_dong_tien.jpg', T(22), capc='yellow', y=0.27, w=0.5),
    tx('ĐÔ LA', T(22), x=0.3, y=0.43, size=46),
    tx('-16,4%', T(22, 1, 0.8), x=0.72, y=0.43, c='red', size=64),
    tx('EURO', T(23), x=0.3, y=0.51, size=46),
    tx('-9,6%', T(23, 1, 0.6), x=0.72, y=0.51, c='yellow', size=64),
    tx('RUPEE', T(24), x=0.3, y=0.59, size=46),
    tx('-6%', T(24, 1, 0.6), x=0.72, y=0.59, c='lime', size=64),
    tx('NHÂN DÂN TỆ', T(25), x=0.3, y=0.67, size=42),
    tx('-19,5%', T(25, 1, 0.6), x=0.72, y=0.67, c='red', size=64),
    box('ĐÔ LA MẠNH LÀM ĐỔI CON SỐ', T(25, 2), y=0.77, c='lime', size=36),
]))
B.append(dict(**{'from': T(26)}, trans='through', items=[
    chip('NHÌN XA HƠN', T(26), y=0.13),
    ph('cp/vtc42/g04_thoi_gian.jpg', T(26), cap='so với cuối 2024', capc='lime', y=0.3, w=0.56),
    tx('VẪN CAO HƠN', T(27, 1), y=0.47, size=48),
    tx('~40%', T(27, 1, 1.4), y=0.56, c='lime', size=130),
    tx('KHÔNG PHẢI KẾT THÚC', T(28), y=0.66, c='red', size=44),
    tx('CŨNG KHÔNG CHẮC HỒI PHỤC', T(28, 1), y=0.73, c='yellow', size=40, maxw=0.9),
]))
B.append(dict(**{'from': T(29)}, trans='through', zoom=1.0, items=[
    ph(P + 'g06_nam_moi.jpg', T(29), cap='mang sang năm mới', capc='yellow', y=0.27, w=0.56),
    tx('HÃY HỎI', T(29, 1), y=0.45, c='yellow', size=60),
    ic('check', T(29, 2), x=0.18, y=0.53, c='lime', size=52),
    tx('TÍNH BẰNG TIỀN NÀO?', T(29, 2), x=0.57, y=0.53, c='lime', size=40, maxw=0.74),
    ic('check', T(29, 3), x=0.18, y=0.6, c='lime', size=52),
    tx('TRONG BAO LÂU?', T(29, 3), x=0.57, y=0.6, c='lime', size=40, maxw=0.74),
    ic('check', T(29, 4), x=0.18, y=0.67, c='lime', size=52),
    tx('VÌ SAO?', T(29, 4), x=0.57, y=0.67, c='lime', size=40, maxw=0.74),
    tx(DIS, T(30), y=0.77, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
