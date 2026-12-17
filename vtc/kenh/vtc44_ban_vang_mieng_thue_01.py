"""vtc44 – "Bán vàng miếng lúc này có bị trừ thuế 0,1% không?" (tác vụ tự động, khung tối 17/12/2026, bài 2, kiểu CD nhóm 5) – @firefighter88888.
Nguồn: Luật Thuế TNCN 109/2025/QH15 (hiệu lực 1/7/2026), thông cáo Bộ Tài chính 30/6/2026 (Bnews, VOV, Znews); Báo Lâm Đồng 17/12/2026 ghi vẫn chưa áp dụng;
NHNN đề xuất loại trừ người mua để tiết kiệm, cất trữ (Dân trí 2/6/2026); Nghị định 390/2026 (từ 5 triệu đồng/ngày không dùng tiền mặt);
SJC 131,5/135,5 (bảng 17:30), XAU 3.674 Twelve Data, VCB bán 26.290 -> chênh 19,0.
Dùng: python3 vtc44_ban_vang_mieng_thue_01.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc44/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('AI ĐANG GIỮ VÀNG MIẾNG?', 0, y=0.13),
    ph(P + 'g01_ban_vang_mieng.jpg', 0, cap='bán lúc này có mất thuế?', capc='yellow', y=0.32, w=0.56),
    tx('BÁN VÀNG MIẾNG', 0, y=0.505, size=62, maxw=0.9),
    tx('THUẾ 0,1%?', T(0, 2, 0.6), y=0.595, c='red', size=128, maxw=0.92),
    tx('CÓ BỊ TRỪ HAY KHÔNG?', T(0, 2, 1.4), y=0.69, c='yellow', size=52, maxw=0.9),
]))
B.append(dict(**{'from': T(1)}, trans='through', items=[
    chip('TIN CHẠY KHẮP MẠNG', T(1), y=0.13),
    ph(P + 'g03_tin_don.jpg', T(1), cap='nhiều người đang lo', capc='yellow', y=0.31, w=0.52),
    tx('SJC MUA VÀO', T(2, 1), x=0.27, y=0.485, size=36, maxw=0.44),
    tx('131,5', T(2, 1, 1.0), x=0.27, y=0.545, c='lime', size=88),
    tx('BÁN RA', T(2, 2), x=0.73, y=0.485, size=36),
    tx('135,5', T(2, 2, 0.5), x=0.73, y=0.545, c='yellow', size=88),
    tx('THUẾ 0,1% KHI BÁN MỘT LƯỢNG', T(3), y=0.625, size=40, maxw=0.9),
    tx('131.500 ĐỒNG', T(3, 1, 1.0), y=0.695, c='red', size=86, maxw=0.9),
]))
B.append(dict(**{'from': T(4)}, items=[
    chip('VẬY CÓ PHẢI NỘP KHÔNG?', T(4), y=0.13, size=46),
    ic('question', T(4), y=0.3, c='yellow', size=200),
    tx('TÍNH ĐẾN HÔM NAY', T(5), y=0.46, size=50, maxw=0.9),
    tx('CHƯA THU', T(5, 1), y=0.565, c='lime', size=150, maxw=0.92),
]))
B.append(dict(**{'from': T(6)}, trans='through', items=[
    chip('LUẬT SỐ 109/2025', T(6), y=0.13),
    ph(P + 'g02_bua_luat.jpg', T(6), cap='Luật Thuế TNCN', capc='yellow', y=0.31, w=0.52),
    tx('HIỆU LỰC 1/7/2026', T(6, 1), y=0.475, c='yellow', size=56, maxw=0.9),
    tx('VÀNG MIẾNG THUỘC DIỆN CHỊU THUẾ', T(6, 2), y=0.53, size=40, maxw=0.9),
    tx('NHƯNG CHÍNH PHỦ QUY ĐỊNH', T(7), y=0.595, c='yellow', size=40, maxw=0.9),
    tx('1 · NGƯỠNG CHỊU THUẾ', T(7, 0, 1.2), y=0.645, size=42, maxw=0.9),
    tx('2 · THỜI ĐIỂM THU', T(7, 1), y=0.695, size=42, maxw=0.9),
    tx('3 · ĐIỀU CHỈNH MỨC THUẾ', T(7, 2), y=0.745, size=42, maxw=0.9),
]))
B.append(dict(**{'from': T(8)}, items=[
    chip('BỘ TÀI CHÍNH · 30/6/2026', T(8), y=0.13, size=44),
    ph('cp/vtc38/g05_gia_dinh.jpg', T(8), cap='đọc kỹ trước khi lo', capc='lime', y=0.31, w=0.54),
    tx('"THU 0,1% MỌI LẦN BÁN"', T(8, 2), y=0.5, size=50, maxw=0.9),
    tx('CHƯA CHÍNH XÁC', T(8, 2, 2.3), y=0.58, c='red', size=84, maxw=0.9),
    tx('NGHỊ ĐỊNH RIÊNG VỀ THUẾ VÀNG', T(9), y=0.665, size=42, maxw=0.9),
    tx('LÚC ĐÓ ĐANG XÂY DỰNG', T(9, 1), y=0.72, c='yellow', size=46, maxw=0.9),
]))
B.append(dict(**{'from': T(10)}, trans='through', items=[
    chip('NGHỊCH LÝ', T(10), y=0.13),
    ph(P + 'g04_dong_xu_nho.jpg', T(10), cap='sợ nhỏ, quên lớn', capc='yellow', y=0.3, w=0.56),
    tx('TIỀN THUẾ', T(10, 1), x=0.27, y=0.465, size=38),
    tx('131.500', T(10, 1, 0.9), x=0.27, y=0.525, size=72, maxw=0.44),
    tx('KHOẢNG MUA BÁN', T(11), x=0.73, y=0.465, size=38, maxw=0.44),
    tx('4 TRIỆU', T(11, 0, 1.0), x=0.73, y=0.525, c='red', size=84, maxw=0.44),
    tx('GẤP HƠN 30 LẦN', T(11, 1), y=0.61, c='red', size=74, maxw=0.9),
    box('CAO HƠN THẾ GIỚI 19 TRIỆU', T(12), y=0.7, c='red', size=40),
]))
B.append(dict(**{'from': T(14)}, items=[
    chip('HAI KỊCH BẢN', T(14), y=0.13),
    ic('bank', T(15), y=0.215, c='yellow', size=80),
    tx('NẾU CÓ NGHỊ ĐỊNH', T(15, 1), y=0.295, c='yellow', size=50, maxw=0.9),
    tx('BÁN VƯỢT NGƯỠNG PHẢI NỘP', T(15, 2), y=0.36, c='yellow', size=54, maxw=0.9),
    tx('NHNN từng đề xuất loại trừ người tích trữ', T(16), y=0.425, size=36, upper=False, maxw=0.82),
    ic('check', T(17), y=0.53, c='lime', size=80),
    tx('NẾU CHƯA CÓ NGHỊ ĐỊNH', T(17, 1), y=0.61, c='lime', size=50, maxw=0.9),
    tx('BÁN VÀNG NHƯ HIỆN NAY', T(17, 2), y=0.675, c='lime', size=54, maxw=0.9),
]))
B.append(dict(**{'from': T(18)}, trans='through', items=[
    chip('GÓC NHÌN CÁ NHÂN · 3 VIỆC', T(18), y=0.13, size=44),
    ph(P + 'g05_cat_giay_to.jpg', T(18), cap='giấy tờ giữ cho kỹ', capc='lime', y=0.31, w=0.54),
    ic('check', T(19), x=0.14, y=0.5, c='lime', size=56),
    tx('GIỮ KỸ HÓA ĐƠN MUA', T(19, 1), x=0.55, y=0.5, c='lime', size=42, maxw=0.74),
    ic('check', T(20), x=0.14, y=0.575, c='lime', size=56),
    tx('TỪ 5 TRIỆU/NGÀY: CHUYỂN KHOẢN', T(20, 1), x=0.56, y=0.575, c='yellow', size=38, maxw=0.76),
    ic('x', T(21), x=0.14, y=0.65, c='red', size=56),
    tx('KHÔNG BÁN THÁO VÌ TIN ĐỒN', T(21, 1), x=0.56, y=0.65, c='red', size=40, maxw=0.76),
]))
B.append(dict(**{'from': T(22)}, items=[
    chip('TÍCH SẢN TỐI ƯU', T(22), y=0.13),
    ph('cp/vtc37/g05_chia_von.jpg', T(22), cap='chia nhỏ vốn', capc='yellow', y=0.31, w=0.54),
    tx('TIỀN NHÀN RỖI', T(22, 0, 0.9), y=0.5, c='lime', size=60, maxw=0.9),
    tx('CHIA NHỎ VỐN', T(22, 1), y=0.57, c='lime', size=60, maxw=0.9),
    tx('KHÔNG VAY', T(22, 2), y=0.64, c='red', size=60, maxw=0.9),
    tx('GIỮ LẠI TIỀN MẶT', T(22, 3), y=0.71, c='yellow', size=60, maxw=0.9),
]))
B.append(dict(**{'from': T(23)}, trans='through', zoom=1.0, items=[
    ph(P + 'g01_ban_vang_mieng.jpg', T(23), cap='nếu sau này thu thuế 0,1%', capc='yellow', y=0.27, w=0.54),
    tx('VẪN MUA NHƯ CŨ', T(23, 1), y=0.45, c='lime', size=68, maxw=0.9),
    tx('HAY MUA ÍT LẠI?', T(23, 2), y=0.535, c='yellow', size=68, maxw=0.9),
    tx('ĐỂ LẠI BÌNH LUẬN NHÉ', T(24), y=0.615, size=46),
    tx(DIS, T(25), y=0.7, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
