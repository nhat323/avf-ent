"""vtc42 – "156 triệu: người mua vàng lỗ 24,7 triệu, người gửi tiết kiệm lãi 8,1 triệu" (tác vụ tự động, khung trưa 17/12/2026, bài 2, kiểu CD nhóm 4) – @firefighter88888.
Nguồn: SJC 17/12/2025 154,2/156,2 (webgia.com, Người Quan Sát); SJC 17/12/2024 82,6/85,1 (VOV, Nhân Dân); lãi suất 12 tháng Big4 tại quầy 5,2% (17/12/2025, Báo Pháp Luật VN),
5,4% (13/12/2026, Lao Động); SJC 131,5/135,5 (CafeF 17/12/2026); XAU 3.681 Twelve Data, VCB bán 26.270 -> chênh 18,9.
Dùng: python3 vtc42_tiet_kiem_hay_mua_vang.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc42/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('CÙNG 156,2 TRIỆU ĐỒNG', 0, y=0.13),
    ph(P + 'g01_hai_nguoi.jpg', 0, cap='hai người, hai lựa chọn', capc='yellow', y=0.32, w=0.56),
    tx('SAU ĐÚNG MỘT NĂM', 0, y=0.5, size=50, maxw=0.9),
    tx('+8,1 TR', T(1, 1, 0.5), x=0.27, y=0.59, c='lime', size=86, maxw=0.44),
    tx('-24,7 TR', T(1, 2, 0.5), x=0.73, y=0.59, c='red', size=86, maxw=0.44),
    tx('gửi tiết kiệm', T(1, 1, 0.9), x=0.27, y=0.65, size=38, upper=False),
    tx('mua vàng', T(2, 1), x=0.73, y=0.65, size=38, upper=False),
]))
B.append(dict(**{'from': T(3)}, trans='through', items=[
    chip('NGƯỜI THỨ NHẤT · MUA VÀNG', T(3), y=0.13, size=44),
    ph(P + 'g02_ban_lai.jpg', T(3), cap='mua 1 lượng SJC', capc='yellow', y=0.31, w=0.54),
    tx('MUA 17/12/2025', T(4), x=0.27, y=0.485, size=36, maxw=0.44),
    tx('156,2', T(4, 1, 1.2), x=0.27, y=0.55, size=96),
    tx('BÁN SÁNG NAY', T(6), x=0.73, y=0.485, size=36, maxw=0.44),
    tx('131,5', T(6, 1, 0.7), x=0.73, y=0.55, c='yellow', size=96),
    tx('triệu đồng/lượng', T(4, 1, 2.2), y=0.61, size=34, upper=False),
    tx('LỖ 24,7 TRIỆU', T(6, 2), y=0.685, c='red', size=84, maxw=0.9),
]))
B.append(dict(**{'from': T(7)}, items=[
    chip('NGƯỜI THỨ HAI · TIẾT KIỆM', T(7), y=0.13, size=44),
    ph(P + 'g03_gui_tiet_kiem.jpg', T(7), cap='gửi kỳ hạn 12 tháng', capc='lime', y=0.31, w=0.54),
    tx('5,2%/NĂM', T(8, 1, 1.2), y=0.5, c='yellow', size=84),
    tx('tại quầy, 4 ngân hàng quốc doanh lớn (12/2025)', T(8, 1, 1.8), y=0.56, size=34, upper=False, maxw=0.9),
    tx('LÃI 8,1 TRIỆU', T(9, 1), y=0.63, c='lime', size=84, maxw=0.9),
    box('CHÊNH NHAU 32,8 TRIỆU', T(10), y=0.71, c='red', size=44),
]))
B.append(dict(**{'from': T(11)}, trans='through', items=[
    chip('NGHỊCH LÝ · LÙI 2 NĂM', T(11), y=0.13),
    ph(P + 'g04_thoi_gian.jpg', T(11), cap='tiết kiệm luôn thắng? chưa chắc', capc='yellow', y=0.31, w=0.52),
    tx('SJC 17/12/2024', T(13, 2), x=0.27, y=0.485, size=36, maxw=0.44),
    tx('85,1', T(13, 3, 0.6), x=0.27, y=0.55, size=96),
    tx('BÁN SÁNG NAY', T(14, 1), x=0.73, y=0.485, size=36, maxw=0.44),
    tx('131,5', T(14, 1, 0.5), x=0.73, y=0.55, c='yellow', size=96),
    tx('LÃI 46,4 TRIỆU', T(14, 2), y=0.64, c='lime', size=84, maxw=0.9),
    tx('HƠN 54%', T(14, 3, 0.2), y=0.715, c='lime', size=60),
]))
B.append(dict(**{'from': T(15)}, items=[
    chip('CÙNG LÀ VÀNG', T(15), y=0.13),
    ph('cp/vtc40/g01_dinh_nui.jpg', T(15), cap='khác nhau ở thời gian giữ', capc='yellow', y=0.31, w=0.54),
    tx('ĐU ĐỈNH → LỖ', T(15, 1), y=0.52, c='red', size=72, maxw=0.9),
    tx('GIỮ ĐỦ LÂU → LÃI', T(15, 2), y=0.62, c='lime', size=72, maxw=0.9),
]))
B.append(dict(**{'from': T(16)}, trans='through', items=[
    chip('NẾU HÔM NAY MỚI BẮT ĐẦU?', T(16), y=0.13, size=44),
    ph('cp/vtc24/g03_vang_mieng.jpg', T(16), cap='SJC sáng 17/12', capc='yellow', y=0.3, w=0.52),
    tx('BÁN RA', T(17), x=0.27, y=0.465, size=38),
    tx('135,5', T(17, 0, 1.2), x=0.27, y=0.53, c='yellow', size=96),
    tx('MUA VÀO', T(17, 1), x=0.73, y=0.465, size=38),
    tx('131,5', T(17, 1, 0.6), x=0.73, y=0.53, c='lime', size=96),
    box('KHOẢNG MUA – BÁN 4 TRIỆU', T(17, 2), y=0.625, c='yellow', size=40),
    box('CAO HƠN THẾ GIỚI 18,9 TRIỆU', T(17, 3), y=0.705, c='red', size=40),
]))
B.append(dict(**{'from': T(18)}, items=[
    chip('PHÉP TÍNH HÒA NHAU', T(18), y=0.13),
    ph(P + 'g05_can_do.jpg', T(18), cap='vàng và sổ tiết kiệm', capc='yellow', y=0.3, w=0.5),
    tx('LÃI 12 THÁNG TẠI QUẦY', T(18), y=0.46, size=40, maxw=0.9),
    tx('5,4%/NĂM', T(18, 2, 0.3), y=0.525, c='yellow', size=80),
    tx('MỘT NĂM NỮA, SJC MUA VÀO PHẢI LÊN', T(19, 1), y=0.6, size=36, maxw=0.9),
    tx('142,8 TRIỆU', T(19, 2, 1.0), y=0.665, c='lime', size=84, maxw=0.9),
    tx('TỨC LÀ +8,6%', T(19, 3), y=0.73, c='lime', size=48),
]))
B.append(dict(**{'from': T(20)}, trans='through', items=[
    chip('HAI KỊCH BẢN', T(20), y=0.13),
    ic('percent', T(20), y=0.215, c='yellow', size=80),
    tx('FED CÒN TĂNG, ĐÔ LA CÒN MẠNH', T(20, 1), y=0.295, c='yellow', size=44, maxw=0.9),
    tx('TIẾT KIỆM CÓ LỢI THẾ', T(20, 4), y=0.37, c='yellow', size=64, maxw=0.9),
    ic('gold', T(21), y=0.49, c='lime', size=80),
    tx('LÃI SUẤT QUAY ĐẦU GIẢM', T(21, 1), y=0.57, c='lime', size=44, maxw=0.9),
    tx('VÀNG THƯỜNG HƯỞNG LỢI', T(21, 2), y=0.645, c='lime', size=54, maxw=0.9),
]))
B.append(dict(**{'from': T(22)}, items=[
    chip('GÓC NHÌN CÁ NHÂN', T(22), y=0.13),
    ph('cp/vtc37/g05_chia_von.jpg', T(22), cap='không cần bỏ bên nào', capc='yellow', y=0.31, w=0.54),
    ic('shield', T(23), x=0.14, y=0.49, c='yellow', size=56),
    tx('TIỀN SẮP CẦN: ƯU TIÊN AN TOÀN', T(23), x=0.56, y=0.49, c='yellow', size=40, maxw=0.74),
    ic('check', T(24), x=0.14, y=0.56, c='lime', size=56),
    tx('TIỀN NHÀN RỖI: MUA DẦN', T(24), x=0.56, y=0.56, c='lime', size=40, maxw=0.74),
    ic('x', T(25), x=0.14, y=0.63, c='red', size=56),
    tx('KHÔNG VAY, KHÔNG TẤT TAY', T(25), x=0.56, y=0.63, c='red', size=40, maxw=0.74),
    ic('check', T(25, 2), x=0.14, y=0.7, c='lime', size=56),
    tx('GIỮ TIỀN MẶT DỰ PHÒNG', T(25, 2), x=0.56, y=0.7, c='lime', size=40, maxw=0.74),
]))
B.append(dict(**{'from': T(26)}, trans='through', zoom=1.0, items=[
    ph(P + 'g01_hai_nguoi.jpg', T(26), cap='nếu có 135,5 triệu hôm nay', capc='yellow', y=0.27, w=0.54),
    tx('GỬI TIẾT KIỆM', T(26, 1), y=0.45, c='yellow', size=72, maxw=0.9),
    tx('HAY 1 LƯỢNG VÀNG?', T(26, 2), y=0.535, c='lime', size=64, maxw=0.9),
    tx('ĐỂ LẠI BÌNH LUẬN NHÉ', T(27), y=0.615, size=46),
    tx(DIS, T(28), y=0.7, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
