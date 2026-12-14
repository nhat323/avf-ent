"""vtc30 – "Thế giới rơi, SJC đứng yên: chênh lệch lên 18,9 triệu" (tác vụ tự động, khung trưa 14/12/2026, bài 2) – @firefighter88888.
Số liệu: SJC 9:20 14/12 132/136 (VietnamPlus), nhẫn SJC 131,8/135,8, nhẫn PNJ 129/134 (CafeF), Twelve Data XAU 11:00, VCB bán 26.240. Dùng: python3 vtc30_the_gioi_roi_sjc_dung_yen.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc30/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('THẾ GIỚI RƠI · SJC ĐỨNG YÊN', 0, y=0.13),
    tx('-49 USD', 0, y=0.22, c='red', size=110),
    ph(P + 'g01_dung_yen.jpg', 0, cap='vàng miếng SJC vẫn đứng yên', capc='yellow', y=0.41, w=0.56),
    tx('136 TRIỆU', T(0, 1), y=0.6, c='yellow', size=100),
    tx('chính sự đứng yên mới đáng để ý', T(1), y=0.68, size=36, upper=False),
]))
B.append(dict(**{'from': T(2)}, trans='through', items=[
    chip('SJC · 9:20 SÁNG 14/12', T(2), y=0.13),
    tx('MUA VÀO', T(2, 1), x=0.27, y=0.22, size=34),
    tx('132', T(2, 1, 0.6), x=0.27, y=0.29, c='lime', size=110),
    tx('BÁN RA', T(2, 2), x=0.73, y=0.22, size=34),
    tx('136', T(2, 2, 0.6), x=0.73, y=0.29, c='yellow', size=110),
    tx('không đổi so với phiên trước', T(2, 3), y=0.37, size=36, upper=False),
    ph(P + 'g05_nhan_vang.jpg', T(3), cap='nhẫn SJC 131,8 / 135,8', capc='yellow', y=0.56, w=0.52),
]))
B.append(dict(**{'from': T(4)}, items=[
    chip('THẾ GIỚI · TWELVE DATA 11:00', T(4), y=0.13),
    tx('3.702', T(4, 1), y=0.23, c='yellow', size=130),
    tx('USD/ounce', T(4, 1, 1.0), y=0.31, size=36, upper=False),
    tx('× tỷ giá bán VCB 26.240', T(5), y=0.39, size=40, upper=False),
    tx('≈ 117,1 TRIỆU', T(5, 1), y=0.48, c='lime', size=96),
    tx('mỗi lượng · quy đổi', T(5, 1, 0.8), y=0.55, size=34, upper=False),
    box('VÌ SAO TRONG NƯỚC KHÔNG NHÚC NHÍCH?', T(6), y=0.65, c='yellow', size=36),
]))
B.append(dict(**{'from': T(7)}, trans='through', items=[
    chip('THỨ NHẤT · ĐỘ TRỄ', T(7), y=0.13),
    ph('cp/vtc28/g04_dong_ho_cat.jpg', T(7, 1), cap='giá trong nước đi chậm hơn', capc='yellow', y=0.33, w=0.54),
    box('BẢNG GIÁ KHÔNG ĐỔI THEO TỪNG NHỊP', T(8), y=0.54, c='yellow', size=36),
    tx('của phiên châu Á', T(8, 0, 1.2), y=0.61, size=36, upper=False),
]))
B.append(dict(**{'from': T(9)}, items=[
    chip('THỨ HAI · CHÊNH LỆCH', T(9), y=0.13),
    ph(P + 'g03_khoang_cach.jpg', T(9, 1), cap='SJC bán ra – thế giới quy đổi', capc='red', y=0.31, w=0.54),
    tx('18,9 TRIỆU', T(10, 1), y=0.5, c='red', size=110),
    tx('TỐI 11/12: 16,9', T(11, 1), y=0.59, c='white', size=56),
    tx('+2 TRIỆU', T(12, 1), y=0.67, c='red', size=80),
    tx('chỉ sau một cuối tuần', T(12, 1, 0.8), y=0.73, size=34, upper=False),
]))
B.append(dict(**{'from': T(13)}, trans='through', items=[
    chip('THỨ BA · KHOẢNG MUA–BÁN', T(13), y=0.13),
    ph(P + 'g02_quay_vang.jpg', T(13, 1), cap='mua vào và bán ra cách nhau', capc='yellow', y=0.31, w=0.52),
    tx('SJC MIẾNG', T(14), x=0.27, y=0.49, size=34),
    tx('4 TRIỆU', T(14, 0, 0.8), x=0.27, y=0.56, c='yellow', size=76),
    tx('NHẪN PNJ', T(15), x=0.73, y=0.49, size=34),
    tx('5 TRIỆU', T(15, 2), x=0.73, y=0.56, c='red', size=76),
    tx('129 / 134 · CafeF', T(15, 1), x=0.73, y=0.62, size=30, upper=False),
]))
B.append(dict(**{'from': T(16)}, items=[
    chip('BÀI TOÁN 3 NHÓM NGƯỜI', T(16), y=0.13),
    ph(P + 'g04_ba_nguoi.jpg', T(16), cap='nhóm 1 · người mua hôm nay', capc='yellow', y=0.31, w=0.56),
    tx('MUA 136 → BÁN 132', T(17, 1), y=0.5, c='white', size=60),
    tx('-4 TRIỆU', T(17, 2), y=0.59, c='red', size=110),
    tx('trước khi giá kịp đi đâu', T(17, 2, 1.0), y=0.67, size=36, upper=False),
]))
B.append(dict(**{'from': T(18)}, trans='through', items=[
    chip('NHÓM 2 · NGƯỜI ĐANG GIỮ', T(18), y=0.13),
    tx('132 TRIỆU', T(18, 1), y=0.23, c='lime', size=96),
    tx('giá mua vào chưa đổi · sáng nay chưa mất gì', T(18, 1, 0.8), y=0.3, size=32, upper=False, maxw=0.8),
    ph('cp/vtc24/g05_can_vang.jpg', T(19), cap='nếu chênh lệch co lại', capc='red', y=0.47, w=0.52),
    box('GIÁ TRONG NƯỚC CÓ THỂ GIẢM', T(19, 1), y=0.66, c='red', size=38),
    tx('ngay cả khi thế giới đứng yên', T(19, 1, 1.0), y=0.73, size=34, upper=False),
]))
B.append(dict(**{'from': T(20)}, items=[
    chip('NHÓM 3 · NGƯỜI CHỜ MUA', T(20), y=0.13),
    tx('-27 USD', T(20, 1), y=0.24, c='red', size=110),
    tx('thế giới so với cuối tuần', T(20, 1, 0.8), y=0.32, size=34, upper=False),
    tx('≈ -0,9 TRIỆU', T(20, 2), y=0.42, c='red', size=86),
    tx('mỗi lượng', T(20, 2, 0.8), y=0.49, size=34, upper=False),
    ph('cp/vtc24/g03_vang_mieng.jpg', T(20, 3), cap='SJC chưa rẻ hơn đồng nào', capc='yellow', y=0.64, w=0.46),
]))
B.append(dict(**{'from': T(21)}, trans='through', items=[
    chip('QUAN ĐIỂM CÁ NHÂN', T(21), y=0.13),
    ic('up', T(21, 1), y=0.22, c='red', size=80),
    tx('XAU DƯỚI 3.702 + SJC GIỮ 136', T(21, 1, 0.6), y=0.3, c='red', size=50, maxw=0.85),
    tx('chênh lệch còn nới rộng', T(21, 2), y=0.36, size=36, upper=False),
    tx('rủi ro dồn về người mua sau', T(21, 3), y=0.42, c='yellow', size=36, upper=False),
    ic('down', T(22, 1), y=0.52, c='lime', size=80),
    tx('SJC GIẢM THEO THẾ GIỚI', T(22, 1, 0.5), y=0.6, c='lime', size=54),
    tx('khoảng chênh co lại · giá phản ánh đúng', T(22, 2), y=0.66, size=34, upper=False, maxw=0.85),
]))
B.append(dict(**{'from': T(23)}, items=[
    chip('CẦN CANH TRONG NGÀY', T(23), y=0.13),
    tx('BẢNG GIÁ SJC', T(23), y=0.24, c='yellow', size=76),
    tx('đầu giờ chiều có đổi không?', T(23, 0, 1.2), y=0.31, size=38, upper=False),
    tx('CHÊNH > 19 TRIỆU?', T(23, 1), y=0.43, c='red', size=80),
    box('THEO DÕI CẢ HAI CON SỐ', T(23, 1, 1.0), y=0.55, c='yellow', size=36),
]))
B.append(dict(**{'from': T(24)}, zoom=1.0, items=[
    ph(P + 'g01_dung_yen.jpg', T(24), cap='giá bạn trả gồm cả khoảng chênh', capc='yellow', y=0.26, w=0.54),
    tx('THẾ GIỚI HAY BẢNG GIÁ TRONG NƯỚC?', T(24, 1), y=0.45, c='yellow', size=48, maxw=0.85),
    tx('ĐỂ LẠI Ý KIẾN BÊN DƯỚI', T(25), y=0.54, c='lime', size=46),
    tx('GIÁ CỦA KHOẢNG CHÊNH', T(26, 2), y=0.62, c='white', size=56),
    tx(DIS, T(26, 2, 1.2), y=0.71, size=32, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
