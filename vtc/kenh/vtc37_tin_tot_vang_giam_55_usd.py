"""vtc37 – "Tin tốt mà vàng vẫn trượt 55 USD" (tác vụ tự động, khung trưa 16/12/2026, bài 1, kiểu CD nhóm 3) – @financialnews88888.
Số liệu: Twelve Data XAU/USD M30 (3.726 lúc 01:00, 3.671 lúc 09:00, 3.691 nến 11:00 16/12); PPI tháng 11 -0,1%, xăng -15,6%, lõi +0,4% so dự báo 0,2% (CNBC, Quartz);
FedWatch 82% (Reuters qua MarketScreener); lợi suất 10 năm 4,83% (CNBC); SJC 131,5/135,5 (Tiền Phong 9h); VCB bán 26.240.
Dùng: python3 vtc37_tin_tot_vang_giam_55_usd.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc37/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('NGHỊCH LÝ SÁNG NAY', 0, y=0.13),
    ph(P + 'g03_vang_truot.jpg', 0, cap='tin tốt, vàng vẫn trượt', capc='yellow', y=0.31, w=0.58),
    tx('TIN TỐT, SAO VÀNG GIẢM?', 0, y=0.49, c='yellow', size=58, maxw=0.9),
    tx('GIÁ SẢN XUẤT MỸ GIẢM', T(1, 0), y=0.56, c='lime', size=44),
    tx('DẦU THẤP NHẤT 4 THÁNG', T(1, 1), y=0.61, c='lime', size=44),
    tx('-55 USD', T(1, 2, 0.6), y=0.69, c='red', size=130),
]))
B.append(dict(**{'from': T(2)}, trans='through', items=[
    chip('XAU/USD · TWELVE DATA', T(2), y=0.13),
    tx('RẠNG SÁNG', T(2), x=0.27, y=0.22, size=40),
    tx('3.726', T(2, 1, 0.8), x=0.27, y=0.285, c='lime', size=110),
    tx('HƠN 9 GIỜ', T(3), x=0.73, y=0.22, size=40),
    tx('3.671', T(3, 1, 0.6), x=0.73, y=0.285, c='red', size=110),
    tx('LÚC 11 GIỜ', T(4), y=0.4, size=40),
    tx('3.691', T(4, 1, 0.7), y=0.485, c='yellow', size=170),
    tx('USD/ounce', T(4, 1, 1.6), y=0.57, size=40, upper=False),
    box('KẸT GIỮA HAI MỐC', T(4, 1, 2.0), y=0.67, c='yellow', size=44),
]))
B.append(dict(**{'from': T(5)}, items=[
    chip('TRONG NƯỚC · SJC SÁNG NAY', T(5), y=0.13, size=44),
    ph('cp/vtc24/g03_vang_mieng.jpg', T(5), cap='vàng miếng SJC', capc='yellow', y=0.31, w=0.52),
    tx('MUA VÀO', T(5, 1), x=0.27, y=0.47, size=38),
    tx('131,5', T(5, 1, 1.2), x=0.27, y=0.535, c='lime', size=96),
    tx('BÁN RA', T(5, 2), x=0.73, y=0.47, size=38),
    tx('135,5', T(5, 2, 0.5), x=0.73, y=0.535, c='yellow', size=96),
    box('CAO HƠN THẾ GIỚI 18,7 TRIỆU', T(6), y=0.65, c='red', size=40),
    tx('triệu đồng/lượng · quy đổi tỷ giá VCB 26.240', T(6, 0, 1.0), y=0.715, size=32, upper=False),
]))
B.append(dict(**{'from': T(7)}, trans='through', items=[
    chip('THỨ NHẤT · PHẦN NỔI', T(7), y=0.13),
    ph(P + 'g01_tang_bang.jpg', T(7), cap='phần nổi của tảng băng', capc='yellow', y=0.31, w=0.56),
    tx('VÌ SAO KHÔNG TĂNG NỔI?', T(7, 0, 0.5), y=0.49, c='yellow', size=54),
    tx('GIÁ SẢN XUẤT THÁNG 11', T(9), x=0.27, y=0.56, size=34, maxw=0.42),
    tx('-0,1%', T(9, 0, 1.2), x=0.27, y=0.635, c='lime', size=96),
    tx('RIÊNG GIÁ XĂNG', T(9, 1), x=0.73, y=0.56, size=34, maxw=0.42),
    tx('-15,6%', T(9, 1, 1.2), x=0.73, y=0.635, c='lime', size=88),
]))
B.append(dict(**{'from': T(10)}, items=[
    chip('PHẦN CHÌM · GIÁ LÕI', T(10), y=0.13),
    ph(P + 'g02_gia_xang.jpg', T(10), cap='xăng rẻ che mất giá lõi', capc='yellow', y=0.31, w=0.54),
    tx('BỎ THỰC PHẨM VÀ NĂNG LƯỢNG', T(10), y=0.48, size=40, maxw=0.9),
    tx('+0,4%', T(10, 1, 0.6), y=0.575, c='red', size=150),
    box('GẤP ĐÔI DỰ BÁO 0,2%', T(10, 2), y=0.68, c='red', size=42),
    tx('theo CNBC', T(10, 3), y=0.735, size=32, upper=False),
]))
B.append(dict(**{'from': T(11)}, trans='through', items=[
    chip('THỨ HAI · FED', T(11), y=0.13),
    ph('cp/vtc31/g02_ngan_hang.jpg', T(11, 1), cap='chưa có lý do dừng tay', capc='yellow', y=0.32, w=0.54),
    tx('CME FEDWATCH', T(12), y=0.49, size=40),
    tx('82%', T(12, 1, 0.6), y=0.585, c='red', size=170),
    tx('KHẢ NĂNG TĂNG LÃI SUẤT THÁNG 1', T(12, 1, 1.6), y=0.69, size=40, maxw=0.88),
]))
B.append(dict(**{'from': T(13)}, items=[
    chip('THỨ BA · LỢI SUẤT MỸ', T(13), y=0.13),
    ph('cp/vtc35/g03_trai_phieu.jpg', T(13, 1), cap='trái phiếu có trả lãi', capc='yellow', y=0.3, w=0.5),
    tx('KỲ HẠN 10 NĂM', T(13, 1, 0.3), y=0.45, size=38),
    tx('4,83%', T(13, 1, 1.5), y=0.525, c='red', size=130),
    tx('ÔM 100 USD VÀNG MỘT NĂM', T(14, 1), y=0.61, size=40, maxw=0.9),
    tx('BỎ LỠ GẦN 5 USD LÃI', T(14, 2), y=0.66, c='yellow', size=52, maxw=0.9),
    box('ĐÔ LA SÁT ĐỈNH 21 THÁNG', T(15), y=0.735, c='red', size=36),
]))
B.append(dict(**{'from': T(16)}, trans='through', items=[
    chip('BẢN CHẤT THỊ TRƯỜNG', T(16), y=0.13),
    tx('LUÔN CHẠY TRƯỚC TIN TỨC', T(16, 0, 0.6), y=0.21, c='yellow', size=56, maxw=0.9),
    ic('x', T(17), x=0.14, y=0.3, c='red', size=64),
    tx('giá xăng hôm qua', T(17, 0, 0.4), x=0.55, y=0.3, size=50, upper=False, maxw=0.72),
    ic('check', T(17, 1), x=0.14, y=0.37, c='lime', size=64),
    tx('lãi suất ngày mai', T(17, 1, 0.2), x=0.55, y=0.37, c='lime', size=50, upper=False, maxw=0.72),
    tx('20:30 TỐI NAY', T(18), y=0.465, c='yellow', size=84),
    ph(P + 'g04_mua_sam.jpg', T(18, 1), cap='bán lẻ Mỹ tháng 11', capc='lime', y=0.62, w=0.5),
    tx('DỰ BÁO ĐI NGANG', T(18, 2), y=0.755, c='white', size=40),
]))
B.append(dict(**{'from': T(19)}, items=[
    chip('HAI KỊCH BẢN TỐI NAY', T(19), y=0.13),
    ic('up', T(19), y=0.21, c='lime', size=76),
    tx('SỐ LIỆU YẾU + GIỮ 3.671', T(19, 1), y=0.285, c='lime', size=50, maxw=0.9),
    tx('THỬ LẠI 3.726', T(19, 2), y=0.36, c='lime', size=80),
    ic('down', T(20), y=0.48, c='red', size=76),
    tx('SỐ LIỆU MẠNH + MẤT 3.671', T(20, 1), y=0.555, c='red', size=50, maxw=0.9),
    tx('THỬ THÁCH 3.654', T(20, 2), y=0.63, c='red', size=80),
    tx('đáy đầu tuần', T(20, 2, 1.0), y=0.69, size=38, upper=False),
]))
B.append(dict(**{'from': T(21)}, trans='through', items=[
    chip('GÓC NHÌN CÁ NHÂN', T(21), y=0.13),
    ph(P + 'g05_chia_von.jpg', T(21), cap='quản trị vốn trước', capc='lime', y=0.31, w=0.56),
    ic('check', T(22), x=0.14, y=0.49, c='lime', size=56),
    tx('TIỀN NHÀN RỖI, CHIA NHỎ VỐN', T(22), x=0.55, y=0.49, c='lime', size=42, maxw=0.74),
    ic('x', T(22, 2), x=0.14, y=0.56, c='red', size=56),
    tx('KHÔNG VAY, KHÔNG TẤT TAY', T(22, 2), x=0.55, y=0.56, c='red', size=42, maxw=0.74),
    ic('check', T(22, 4), x=0.14, y=0.63, c='lime', size=56),
    tx('LUÔN GIỮ LẠI TIỀN MẶT', T(22, 4), x=0.55, y=0.63, c='lime', size=42, maxw=0.74),
    tx('đừng bán tháo vì một cây nến đỏ', T(23), y=0.705, c='yellow', size=40, upper=False),
]))
B.append(dict(**{'from': T(24)}, zoom=1.0, items=[
    ph('cp/vtc35/g01_hai_cua.jpg', T(24), cap='tối nay cửa nào?', capc='yellow', y=0.27, w=0.54),
    tx('3.726 HAY 3.671?', T(24, 1), y=0.46, c='yellow', size=84, maxw=0.88),
    tx('ĐỂ LẠI BÌNH LUẬN NHÉ', T(25), y=0.56, c='lime', size=50),
    tx(DIS, T(26), y=0.68, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
