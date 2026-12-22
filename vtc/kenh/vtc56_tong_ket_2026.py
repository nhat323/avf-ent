"""vtc56 – "Tổng kết 2026 trong 50 giây: năm đẫm máu nhất của vàng từ 2013" (KỊCH BẢN NHÂN VIÊN, Drive 2212_TOI_FF, giữ nguyên văn; chủ duyệt sửa "cuối tháng Mười Hai" → "giữa tháng Mười Hai" / "Hiện tại") – @firefighter88888, tối 22/12.
Dùng: python3 vtc56_tong_ket_2026.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc56/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('TỔNG KẾT 2026', 0, y=0.13),
    tx('VÀNG 2026', 0.2, y=0.3, c='yellow', size=100),
    tx('TRONG 50 GIÂY', 0.6, y=0.39, c='white', size=64),
    ph(P + 'g01_dinh_thang_mot.jpg', T(1), cap='tháng 1 · đỉnh lịch sử', capc='lime', y=0.55, w=0.56),
    tx('~5.595 ĐÔ', T(1, 1, 2.0), y=0.72, c='lime', size=80),
]))
B.append(dict(**{'from': T(2)}, items=[
    chip('RỒI SÓNG GIÓ ẬP TỚI', T(2), y=0.13),
    ph(P + 'g02_song_du_doi.jpg', T(2), cap='dầu · lạm phát', capc='red', y=0.3, w=0.56),
    tx('FED TĂNG LÃI 2 LẦN', T(3), y=0.47, c='red', size=52, maxw=0.9),
    tx('ĐÔ LA ↑ · LỢI SUẤT ↑', T(4), y=0.55, c='red', size=50),
    box('HÚT CẠN TIỀN KHỎI VÀNG', T(4, 2), y=0.64, c='red', size=42),
]))
B.append(dict(**{'from': T(5)}, trans='through', items=[
    chip('KẾT QUẢ', T(5), y=0.13),
    tx('CUỐI THÁNG 11', T(5), y=0.29, size=44),
    tx('< 3.500', T(5, 1, 1.0), y=0.38, c='red', size=120),
    tx('-35% TỪ ĐỈNH', T(6, 1), y=0.5, c='red', size=70),
    tx('-15% TỪ ĐẦU NĂM', T(6, 1, 2.2), y=0.58, c='red', size=56),
    box('NĂM TỆ NHẤT TỪ 2013', T(7), y=0.68, c='yellow', size=46),
]))
B.append(dict(**{'from': T(8)}, items=[
    chip('HẾT 50 GIÂY', T(8), y=0.13),
    tx('NHƯNG ĐỪNG TẮT VIDEO', T(9), y=0.32, c='yellow', size=56, maxw=0.9),
    tx('SỰ THẬT ĐẰNG SAU CÚ SẬP', T(9, 1), y=0.41, c='white', size=48, maxw=0.9),
    tx('BIẾN ĐỘNG 29%', T(10, 1), y=0.52, c='red', size=70),
    tx('gần kỷ lục 31% năm 2008', T(10, 2), y=0.59, size=34, upper=False),
    box('VÀNG KHÔNG TRẢ LÃI', T(11, 1), y=0.68, c='yellow', size=44),
    tx('quỹ Mỹ bán vàng → trái phiếu, đô la', T(12, 1), y=0.76, size=32, upper=False),
]))
B.append(dict(**{'from': T(13)}, trans='through', items=[
    chip('NGHỊCH LÝ', T(13), y=0.13),
    ph(P + 'g03_hai_luc_do.jpg', T(13, 1), cap='giảm sâu nhưng không sụp', capc='yellow', y=0.31, w=0.56),
    tx('2 LỰC ĐỠ KHỔNG LỒ', T(15), y=0.5, c='lime', size=60),
    tx('đang âm thầm gom hàng', T(15, 0, 1.5), y=0.57, size=34, upper=False),
]))
B.append(dict(**{'from': T(16)}, items=[
    chip('1 · NGÂN HÀNG TRUNG ƯƠNG', T(16), y=0.13),
    ph('cp/vtc43/g01_gom_vang.jpg', T(16), cap='kho vàng', capc='yellow', y=0.29, w=0.54),
    tx('675 TẤN', T(17, 1), y=0.46, c='yellow', size=110),
    tx('9 tháng đầu năm', T(17, 1, 1.5), y=0.535, size=32, upper=False),
    tx('BA LAN · TRUNG QUỐC', T(18), y=0.61, c='white', size=48),
    box('BA LAN: 700 → 800 TẤN', T(19), y=0.7, c='lime', size=44),
]))
B.append(dict(**{'from': T(20)}, trans='through', items=[
    chip('2 · TÂY BÁN – ĐÔNG MUA', T(20), y=0.13),
    ph(P + 'g04_dong_tay.jpg', T(20), cap='phương Tây → phương Đông', capc='lime', y=0.3, w=0.58),
    tx('VÀNG MIẾNG, XU +7%', T(21, 2), y=0.48, c='lime', size=56, maxw=0.9),
    tx('ETF: GẦN 40 TỶ ĐÔ', T(22), y=0.56, c='yellow', size=56, maxw=0.9),
]))
B.append(dict(**{'from': T(23)}, items=[
    chip('CÒN Ở VIỆT NAM?', T(23), y=0.13),
    ph('cp/vtc24/g03_vang_mieng.jpg', T(24), cap='SJC hiện tại', capc='lime', y=0.3, w=0.42),
    tx('BÁN RA', T(24, 1), x=0.27, y=0.46, size=36),
    tx('135,5', T(24, 1, 1.5), x=0.27, y=0.525, c='yellow', size=90),
    tx('MUA VÀO', T(24, 2), x=0.73, y=0.46, size=36),
    tx('131,5', T(24, 2, 0.8), x=0.73, y=0.525, c='lime', size=90),
    tx('ĐẮT HƠN THẾ GIỚI ~20 TRIỆU', T(25), y=0.62, c='red', size=44, maxw=0.9),
    box('RỦI RO KÉP CHO NGƯỜI MUA', T(26, 1), y=0.71, c='red', size=40),
]))
B.append(dict(**{'from': T(27)}, trans='through', zoom=1.0, items=[
    ph(P + 'g05_vet_seo.jpg', T(27), cap='một năm đầy vết sẹo', capc='red', y=0.27, w=0.56),
    tx('2027 NHÌN VÀO ĐÂU', T(28), y=0.46, c='yellow', size=56, maxw=0.9),
    tx('ĐỂ KHÔNG LẶP LẠI SAI LẦM?', T(28, 1), y=0.54, c='white', size=46, maxw=0.9),
    tx(DIS, T(29), y=0.66, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
