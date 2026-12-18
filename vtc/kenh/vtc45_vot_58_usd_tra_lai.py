"""vtc45 – "Nửa đêm vàng vọt 58 đô, sáng nay trả lại gần hết" (tác vụ tự động, khung trưa 18/12/2026, bài 1, kiểu CD nhóm 1) – @financialnews88888.
Số liệu: Twelve Data XAU/USD M30 (đáy 3.662 nến 22:00 17/12 -> đỉnh 3.720 nến 1:30 18/12 -> 3.675 nến 11:00; cùng giờ hôm qua 3.680);
SJC 132/136 +0,5 (Báo Lâm Đồng 10:22), VCB bán 26.290 (VOV 9:26) -> quy đổi 116,5, chênh 19,5; ECB 2,75%, BoE giữ 4%, đơn trợ cấp 181k vs 194k,
lợi suất 10 năm 4,99% (Mitrade); chỉ số USD 106,1 (Thanh Niên); BoJ 1,5% cao nhất 31 năm, FedWatch 84%, mốc 3.720/3.831, 3.610/3.517 (FX Leaders).
Dùng: python3 vtc45_vot_58_usd_tra_lai.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc45/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('TRƯA 18/12 · NÓNG', 0, y=0.13),
    ph(P + 'g01_vot_dem.jpg', 0, cap='chuyện gì đêm qua?', capc='yellow', y=0.31, w=0.6),
    tx('NỬA ĐÊM QUA VÀNG VỌT', T(1, 0), y=0.48, size=50, maxw=0.9),
    tx('+58 ĐÔ', T(1, 0, 1.0), y=0.565, c='lime', size=130),
    tx('SÁNG NAY TRẢ LẠI GẦN HẾT', T(1, 1), y=0.66, c='red', size=50, maxw=0.9),
]))
B.append(dict(**{'from': T(2)}, trans='through', items=[
    chip('XAU/USD · TWELVE DATA', T(2), y=0.13),
    tx('22 GIỜ ĐÊM QUA', T(2, 1), x=0.27, y=0.22, size=36),
    tx('3.662', T(2, 1, 0.8), x=0.27, y=0.29, c='red', size=96),
    tx('1 GIỜ 30 SÁNG', T(2, 2), x=0.73, y=0.22, size=36),
    tx('3.720', T(2, 2, 0.9), x=0.73, y=0.29, c='lime', size=96),
    ic('down', T(3), y=0.38, c='red', size=60),
    tx('11 GIỜ TRƯA NAY', T(3), y=0.45, size=42),
    tx('3.675', T(3, 1, 0.5), y=0.54, c='yellow', size=150),
    box('GẦN NHƯ ĐI NGANG', T(3, 2), y=0.64, c='yellow', size=36),
]))
B.append(dict(**{'from': T(4)}, items=[
    chip('TRONG NƯỚC · SJC', T(4), y=0.13),
    ph('cp/vtc24/g03_vang_mieng.jpg', T(4), cap='sáng nay +500 nghìn', capc='lime', y=0.3, w=0.42),
    tx('MUA VÀO', T(4, 2), x=0.27, y=0.46, size=36),
    tx('132', T(4, 2, 0.6), x=0.27, y=0.525, c='lime', size=100),
    tx('BÁN RA', T(4, 3), x=0.73, y=0.46, size=36),
    tx('136', T(4, 3, 0.5), x=0.73, y=0.525, c='yellow', size=100),
    tx('QUY ĐỔI THẾ GIỚI ~116,5 TRIỆU', T(5), y=0.62, size=40, maxw=0.9),
    box('CHÊNH LỆCH 19,5 TRIỆU', T(5, 1), y=0.69, c='red', size=48),
]))
B.append(dict(**{'from': T(6)}, trans='through', items=[
    chip('VÌ SAO?', T(6), y=0.13),
    ph('cp/vtc31/g05_hai_nga.jpg', T(6), cap='lên nhanh, xuống nhanh', capc='yellow', y=0.33, w=0.58),
    ic('up', T(6), x=0.2, y=0.53, c='lime', size=70),
    tx('LÊN NHANH', T(6), x=0.58, y=0.53, c='lime', size=70),
    ic('down', T(6, 1), x=0.2, y=0.62, c='red', size=70),
    tx('XUỐNG NHANH', T(6, 1), x=0.58, y=0.62, c='red', size=70),
]))
B.append(dict(**{'from': T(7)}, items=[
    chip('THỨ NHẤT · ĐÊM QUA', T(7), y=0.13),
    ph(P + 'g02_do_la_ha.jpg', T(7), cap='đồng USD hạ nhiệt', capc='yellow', y=0.3, w=0.56),
    tx('CHÂU ÂU NÂNG', T(7, 1), x=0.27, y=0.46, size=38),
    tx('2,75%', T(7, 1, 1.6), x=0.27, y=0.525, c='red', size=88),
    tx('ANH GIỮ NGUYÊN', T(7, 2), x=0.73, y=0.46, size=38),
    tx('4%', T(7, 2, 1.2), x=0.73, y=0.525, c='yellow', size=88),
    tx('CHỈ SỐ USD LÙI VỀ 106,1', T(8), y=0.62, size=44, maxw=0.9),
    box('VÀNG LẬP TỨC BẬT LÊN', T(8, 1), y=0.69, c='lime', size=44),
]))
B.append(dict(**{'from': T(9)}, trans='through', items=[
    chip('THỨ HAI · VIỆC LÀM MỸ', T(9), y=0.13),
    ph(P + 'g03_viec_lam.jpg', T(9), cap='lao động Mỹ còn khỏe', capc='lime', y=0.3, w=0.56),
    tx('ĐƠN XIN TRỢ CẤP THẤT NGHIỆP', T(9, 1), y=0.46, size=38, maxw=0.9),
    tx('181 NGHÌN', T(9, 1, 1.2), y=0.525, c='lime', size=84),
    tx('DỰ BÁO 194 NGHÌN', T(9, 2), y=0.585, size=38),
    tx('LỢI SUẤT MỸ 10 NĂM', T(10, 1), y=0.645, size=38),
    tx('4,99%', T(10, 2, 0.6), y=0.71, c='red', size=92),
    tx('theo Mitrade', T(10, 2, 1.0), y=0.765, size=30, upper=False),
]))
B.append(dict(**{'from': T(11)}, items=[
    chip('THỨ BA · NHẬT BẢN', T(11), y=0.13),
    ph(P + 'g04_tokyo.jpg', T(11), cap='Nhật Bản nâng lãi', capc='yellow', y=0.3, w=0.56),
    tx('1,5%', T(11, 1, 2.0), y=0.47, c='red', size=110),
    tx('CAO NHẤT 31 NĂM', T(11, 2), y=0.545, c='yellow', size=52),
    tx('ĐÃ ĐƯỢC TÍNH TRƯỚC', T(12, 1), y=0.61, size=42),
    tx('FEDWATCH: 84% FED NÂNG TIẾP', T(13), y=0.68, c='red', size=44, maxw=0.9),
    tx('tháng 1/2027 · CME FedWatch', T(13, 0, 2.0), y=0.735, size=30, upper=False),
]))
B.append(dict(**{'from': T(14)}, trans='through', items=[
    chip('NHỊP RŨ HÀNG', T(14), y=0.13),
    ph(P + 'g05_ru_hang.jpg', T(14), cap='kéo lên rồi đạp xuống', capc='red', y=0.31, w=0.58),
    tx('USD YẾU: VÀNG LÊN VÀI GIỜ', T(14, 1), y=0.49, c='lime', size=44, maxw=0.9),
    tx('LÃI SUẤT MỸ: VẪN ĐÈ', T(14, 2), y=0.555, c='red', size=48, maxw=0.9),
    ic('up', T(15, 1), x=0.3, y=0.64, c='lime', size=64),
    tx('KÉO LÊN', T(15, 1), x=0.3, y=0.71, c='lime', size=40),
    ic('down', T(15, 2), x=0.7, y=0.64, c='red', size=64),
    tx('ĐẠP XUỐNG', T(15, 2), x=0.7, y=0.71, c='red', size=40),
]))
B.append(dict(**{'from': T(16)}, items=[
    chip('HAI KỊCH BẢN', T(16), y=0.13),
    ic('up', T(17), y=0.21, c='lime', size=76),
    tx('ĐÓNG CỬA TRÊN 3.720', T(17, 1), y=0.29, c='lime', size=52, maxw=0.9),
    tx('→ VÙNG 3.831', T(17, 2, 1.0), y=0.36, c='lime', size=72, maxw=0.9),
    ic('down', T(18), y=0.47, c='red', size=76),
    tx('THỦNG 3.662 RỒI 3.610', T(18, 1), y=0.55, c='red', size=52, maxw=0.9),
    tx('→ VỀ 3.517', T(18, 2, 0.8), y=0.62, c='red', size=72, maxw=0.9),
    tx('mốc theo FX Leaders', T(17, 2, 2.0), y=0.69, size=30, upper=False),
]))
B.append(dict(**{'from': T(19)}, trans='through', items=[
    chip('CẦN CANH', T(19), y=0.13),
    ph('cp/vtc31/g03_tuan_tin.jpg', T(19), cap='lịch tin Mỹ', capc='yellow', y=0.32, w=0.56),
    tx('TỐI NAY', T(19), y=0.5, c='yellow', size=48),
    tx('NIỀM TIN NGƯỜI TIÊU DÙNG MỸ', T(19, 0, 0.8), y=0.56, size=40, maxw=0.9),
    tx('THỨ BA TUẦN SAU', T(19, 1), y=0.64, c='yellow', size=48),
    tx('LẠM PHÁT PCE + GDP MỸ', T(19, 1, 1.0), y=0.7, size=42, maxw=0.9),
]))
B.append(dict(**{'from': T(20)}, items=[
    chip('GÓC NHÌN CÁ NHÂN', T(20), y=0.13),
    ph('cp/vtc35/g05_binh_tinh.jpg', T(20), cap='bình tĩnh trước nến đêm', capc='yellow', y=0.3, w=0.54),
    ic('x', T(20, 1), x=0.14, y=0.47, c='red', size=56),
    tx('ĐỪNG ĐUỔI NẾN NỬA ĐÊM', T(20, 1), x=0.55, y=0.47, c='red', size=42, maxw=0.74),
    ic('check', T(21), x=0.14, y=0.535, c='lime', size=56),
    tx('CHIA NHỎ VỐN', T(21), x=0.55, y=0.535, c='lime', size=42, maxw=0.74),
    ic('check', T(21, 1), x=0.14, y=0.6, c='lime', size=56),
    tx('CHỈ TIỀN NHÀN RỖI', T(21, 1), x=0.55, y=0.6, c='lime', size=42, maxw=0.74),
    ic('check', T(21, 2), x=0.14, y=0.665, c='lime', size=56),
    tx('KHÔNG VAY, KHÔNG TẤT TAY', T(21, 2), x=0.55, y=0.665, c='lime', size=42, maxw=0.74),
    ic('check', T(22, 1), x=0.14, y=0.73, c='lime', size=56),
    tx('LUÔN GIỮ TIỀN MẶT', T(22, 1), x=0.55, y=0.73, c='lime', size=42, maxw=0.74),
]))
B.append(dict(**{'from': T(23)}, trans='through', zoom=1.0, items=[
    ph(P + 'g01_vot_dem.jpg', T(23), cap='anh chị em chọn gì?', capc='yellow', y=0.27, w=0.56),
    tx('ĐỨNG NGOÀI QUAN SÁT', T(23, 1), y=0.45, c='yellow', size=60, maxw=0.9),
    tx('HAY GOM DẦN TỪNG PHẦN?', T(23, 2), y=0.53, c='lime', size=54, maxw=0.9),
    tx('ĐỂ LẠI BÌNH LUẬN NHÉ', T(23, 2, 1.4), y=0.61, size=46),
    tx(DIS, T(23, 2, 1.8), y=0.7, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
