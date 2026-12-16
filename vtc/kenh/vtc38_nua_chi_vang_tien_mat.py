"""vtc38 – "Mua nửa chỉ vàng trả tiền mặt, có thể bị phạt tới 20 triệu" (tác vụ tự động, khung trưa 16/12/2026, bài 2, kiểu CD nhóm 5) – @firefighter88888.
Nguồn: Nghị định 390/2026 (hiệu lực 16/10/2026, ngưỡng 5 triệu đồng/ngày – CafeF, Kenh14, Trung tâm báo chí TP.HCM); NHNN giải đáp cách tính (Tiền Phong);
Nghị định 340/2025 khoản 2 Điều 28 (phạt cá nhân 10–20 triệu); SJC 131,5/135,5, nhẫn SJC bán 135,3 (Tiền Phong 9h 16/12); chênh thế giới 18,7 triệu (Twelve Data 3.691, VCB 26.240).
Dùng: python3 vtc38_nua_chi_vang_tien_mat.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc38/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('LƯU LẠI TRƯỚC KHI MUA VÀNG', 0, y=0.13, size=42),
    ph(P + 'g01_tra_tien_mat.jpg', 0, cap='trả tiền mặt mua vàng', capc='yellow', y=0.32, w=0.58),
    tx('MẤT OAN TỚI', 0, y=0.5, size=50),
    tx('20 TRIỆU', T(0, 1, 0.7), y=0.575, c='red', size=140),
    box('CHỈ VỚI NỬA CHỈ VÀNG', T(1, 1), y=0.69, c='yellow', size=44),
]))
B.append(dict(**{'from': T(2)}, trans='through', items=[
    chip('BẢNG GIÁ SÁNG 16/12', T(2), y=0.13),
    tx('VÀNG MIẾNG SJC', T(2, 0, 0.3), y=0.2, c='yellow', size=46),
    tx('MUA VÀO', T(3), x=0.27, y=0.25, size=34),
    tx('131,5', T(3, 0, 1.0), x=0.27, y=0.31, size=92),
    tx('BÁN RA', T(3, 1), x=0.73, y=0.25, size=34),
    tx('135,5', T(3, 1, 0.5), x=0.73, y=0.31, size=92),
    tx('NHẪN TRƠN SJC BÁN RA 135,3', T(4), y=0.41, c='yellow', size=44, maxw=0.9),
    tx('1 CHỈ', T(4, 1), x=0.27, y=0.49, size=44),
    tx('13,5 TR', T(4, 1, 0.7), x=0.27, y=0.555, c='lime', size=80),
    tx('NỬA CHỈ', T(4, 2), x=0.73, y=0.49, size=44),
    tx('6,8 TR', T(4, 2, 0.6), x=0.73, y=0.555, c='red', size=80),
    tx('triệu đồng · theo giá niêm yết lúc 9 giờ', T(4, 2, 1.2), y=0.65, size=34, upper=False),
]))
B.append(dict(**{'from': T(5)}, items=[
    chip('MỐC CŨ ĐÃ ĐỔI', T(5), y=0.13),
    ph('cp/vtc36/g05_gia_von.jpg', T(5), cap='vẫn nhớ mốc cũ', capc='yellow', y=0.32, w=0.54),
    tx('20 TRIỆU', T(5, 1, 0.9), y=0.53, c='gray', size=120, strike=True, strike_at=T(6)),
    tx('MỐC ĐÓ ĐÃ ĐỔI RỒI', T(6), y=0.64, c='red', size=56),
]))
B.append(dict(**{'from': T(7)}, trans='through', items=[
    chip('NGHỊ ĐỊNH 390/2026', T(7), y=0.13),
    tx('TỪ 16/10/2026', T(7, 1), y=0.21, size=52),
    tx('5 TRIỆU', T(7, 2, 0.7), y=0.305, c='yellow', size=150),
    tx('mua hoặc bán vàng, tính trong ngày', T(7, 2, 1.4), y=0.385, size=40, upper=False, maxw=0.9),
    box('KHÔNG DÙNG TIỀN MẶT', T(7, 3), y=0.46, c='lime', size=44),
    tx('NGHỊ ĐỊNH 340/2025 · PHẠT CÁ NHÂN', T(8), y=0.57, size=38, maxw=0.9),
    tx('10 ĐẾN 20 TRIỆU', T(8, 1), y=0.645, c='red', size=84, maxw=0.92),
]))
B.append(dict(**{'from': T(9)}, items=[
    chip('HAI CHỮ DỄ HIỂU SAI', T(9), y=0.13),
    tx('TRONG NGÀY', T(9, 1), y=0.215, c='yellow', size=96),
    tx('Ngân hàng Nhà nước: tính tổng cả ngày của một khách', T(10), y=0.3, size=38, upper=False, maxw=0.8),
    ph(P + 'g02_hai_nhan.jpg', T(10, 1), cap='chia ra vẫn cộng dồn', capc='yellow', y=0.45, w=0.44),
    tx('SÁNG 3 TR', T(11), x=0.27, y=0.6, size=52),
    tx('CHIỀU 3 TR', T(11, 1), x=0.73, y=0.6, size=52),
    tx('= 6 TRIỆU', T(11, 2), y=0.665, c='red', size=84),
    tx('VẪN VƯỢT NGƯỠNG', T(11, 3), y=0.73, c='red', size=42),
]))
B.append(dict(**{'from': T(12)}, trans='through', items=[
    chip('3 BƯỚC LÀM ĐÚNG', T(12), y=0.13),
    ph(P + 'g03_chuyen_khoan.jpg', T(12), cap='mua vàng cho đúng', capc='lime', y=0.31, w=0.54),
    tx('BƯỚC 1', T(14), y=0.485, c='yellow', size=60),
    tx('CHUYỂN KHOẢN, QUẸT THẺ', T(14, 1), y=0.555, c='lime', size=54, maxw=0.9),
    tx('từ tài khoản của chính mình', T(14, 1, 1.2), y=0.61, size=40, upper=False),
    box('KHÔNG TRẢ TIỀN MẶT', T(15), y=0.7, c='red', size=42),
]))
B.append(dict(**{'from': T(16)}, items=[
    chip('3 BƯỚC LÀM ĐÚNG', T(16), y=0.13),
    ph(P + 'g04_hoa_don.jpg', T(16), cap='giữ đủ chứng từ', capc='lime', y=0.31, w=0.54),
    tx('BƯỚC 2', T(16), y=0.48, c='yellow', size=52),
    tx('HÓA ĐƠN + BIÊN NHẬN', T(16, 1), y=0.54, c='lime', size=54, maxw=0.9),
    tx('BƯỚC 3', T(17), y=0.63, c='yellow', size=52),
    tx('VÀNG MIẾNG: NƠI ĐƯỢC CẤP PHÉP', T(17, 1), y=0.69, c='lime', size=44, maxw=0.92),
]))
B.append(dict(**{'from': T(18)}, trans='through', items=[
    chip('KHÔNG AI PHẠT MÀ VẪN MẤT', T(18), y=0.13, size=42),
    ph('cp/vtc32/g02_bang_gia.jpg', T(18), cap='khoảng chênh mua – bán', capc='yellow', y=0.31, w=0.52),
    tx('MỖI LƯỢNG', T(19), x=0.27, y=0.47, size=38),
    tx('4 TRIỆU', T(19, 0, 1.1), x=0.27, y=0.535, c='red', size=76),
    tx('MỖI CHỈ', T(19, 1), x=0.73, y=0.47, size=38),
    tx('400K', T(19, 1, 0.4), x=0.73, y=0.535, c='red', size=88),
    tx('SJC CAO HƠN THẾ GIỚI', T(20), y=0.62, size=40),
    tx('18,7 TRIỆU', T(20, 0, 1.6), y=0.69, c='yellow', size=92),
]))
B.append(dict(**{'from': T(21)}, items=[
    chip('GIỮ BAO LÂU?', T(21), y=0.13),
    ph('cp/vtc34/g04_mot_chi.jpg', T(21), cap='cân lại trước khi mua', capc='yellow', y=0.31, w=0.54),
    tx('TÍCH SẢN NHIỀU NĂM', T(21), y=0.49, c='lime', size=52),
    tx('có thời gian bù khoảng chênh', T(21, 1), y=0.545, size=40, upper=False),
    tx('GIỮ VÀI TUẦN', T(22), y=0.635, c='red', size=52),
    tx('cái bẫy của lướt sóng', T(22, 1), y=0.69, size=40, upper=False),
]))
B.append(dict(**{'from': T(23)}, trans='through', items=[
    chip('GÓC NHÌN CÁ NHÂN', T(23), y=0.13),
    ph('cp/vtc37/g05_chia_von.jpg', T(23), cap='tích sản tối ưu', capc='lime', y=0.31, w=0.54),
    ic('check', T(23, 1), x=0.14, y=0.49, c='lime', size=56),
    tx('CHIA NHỎ VỐN, MUA DẦN', T(23, 1), x=0.55, y=0.49, c='lime', size=44, maxw=0.74),
    ic('check', T(23, 2), x=0.14, y=0.56, c='lime', size=56),
    tx('TIỀN NHÀN RỖI, KHÔNG VAY', T(23, 2), x=0.55, y=0.56, c='lime', size=44, maxw=0.74),
    ic('check', T(23, 4), x=0.14, y=0.63, c='lime', size=56),
    tx('GIỮ TIỀN DỰ PHÒNG', T(23, 4), x=0.55, y=0.63, c='lime', size=44, maxw=0.74),
    tx('chia nhỏ không phải để né quy định', T(24, 1), y=0.705, c='red', size=40, upper=False),
]))
B.append(dict(**{'from': T(25)}, zoom=1.0, items=[
    ph(P + 'g05_gia_dinh.jpg', T(25), cap='nhắc người thân lớn tuổi', capc='yellow', y=0.28, w=0.56),
    tx('CHUYỂN KHOẢN', T(25, 0, 0.8), y=0.46, c='lime', size=68),
    tx('HAY TIỀN MẶT?', T(25, 1), y=0.53, c='red', size=68),
    tx('ĐỂ LẠI BÌNH LUẬN NHÉ', T(26), y=0.61, c='yellow', size=46),
    tx(DIS, T(27), y=0.7, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
