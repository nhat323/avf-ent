"""vtc63 – "86% khả năng Fed tăng lãi suất: người ôm vàng thủng ví hay cơ hội?" (KỊCH BẢN NHÂN VIÊN – Drive "2412_TOI_FN_ KHA NANG FED TANG LAI XUAT", giữ nguyên văn, chỉ đổi cách viết số; giọng Vbee Mạnh Dũng) – @financialnews88888, tối 24/12/2026.
Dùng: python3 vtc63_fed_86_phan_tram.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc63/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('FED THÁNG 1/2027', 0, y=0.13),
    ph(P + 'g01_dat_cuoc.jpg', 0, cap='thị trường đặt cược', capc='yellow', y=0.31, w=0.6),
    tx('86%', 0, y=0.5, c='red', size=110),
    tx('KHẢ NĂNG TĂNG LÃI SUẤT', T(1), y=0.59, size=40, maxw=0.9),
    tx('VÀNG TỪ ĐẦU NĂM: −16%', T(2, 1), y=0.67, c='red', size=48, maxw=0.9),
    box('VƠI THÊM BAO NHIÊU?', T(3, 1), y=0.76, c='yellow', size=48),
]))
B.append(dict(**{'from': T(4)}, trans='through', items=[
    chip('BÌNH TĨNH ĐÃ', T(4), y=0.13),
    ph('cp/vtc35/g05_binh_tinh.jpg', T(4), cap='đừng vội bán tháo', capc='yellow', y=0.3, w=0.56),
    tx('KHÔNG KHUYÊN MUA HAY BÁN', T(4, 2), y=0.48, size=40, maxw=0.9),
    tx('83% → 86%', T(5, 1), y=0.57, c='yellow', size=64),
    tx('CẬP NHẬT 24/12', T(5), y=0.65, size=36),
    box('CƯỢC CỦA ĐÁM ĐÔNG ≠ QUYẾT ĐỊNH FED', T(6, 1), y=0.73, c='red', size=32, maxw=0.92),
]))
B.append(dict(**{'from': T(8)}, items=[
    chip('PCE THÁNG 11 · BEA 23/12', T(8), y=0.13),
    ph(P + 'g02_bao_cao.jpg', T(8), cap='báo cáo lạm phát', capc='yellow', y=0.3, w=0.58),
    tx('THEO THÁNG', T(9), y=0.47, c='lime', size=40),
    tx('PCE +0,1%', T(9, 1), x=0.3, y=0.54, c='lime', size=46),
    tx('LÕI +0,2%', T(9, 2), x=0.72, y=0.54, c='lime', size=46),
    tx('THEO NĂM', T(10), y=0.62, c='red', size=40),
    tx('PCE 3,8%', T(10, 2), x=0.3, y=0.69, c='red', size=52),
    tx('LÕI 3,4%', T(10, 3), x=0.72, y=0.69, c='red', size=52),
]))
B.append(dict(**{'from': T(11)}, trans='through', items=[
    chip('VÌ SAO ĐÁM ĐÔNG SỢ?', T(11), y=0.13),
    ph('cp/vtc39/g03_lai_suat.jpg', T(11), cap='van tiền tệ siết chặt', capc='red', y=0.3, w=0.56),
    tx('NGẮN HẠN: HẠ NHIỆT', T(11), y=0.48, c='lime', size=46),
    tx('CẢ NĂM: VẪN QUÁ NÓNG', T(11, 1), y=0.56, c='red', size=46),
    box('FED CÓ THỂ TIẾP TỤC SIẾT', T(12, 1), y=0.66, c='yellow', size=42, maxw=0.9),
]))
B.append(dict(**{'from': T(13)}, items=[
    chip('KHOAN ĐÃ!', T(13), y=0.13),
    ph('cp/vtc62/g04_ban_co.jpg', T(13), cap='bàn cờ đa biến', capc='yellow', y=0.3, w=0.58),
    tx('LÃI SUẤT TĂNG = VÀNG SẬP?', T(14, 1), y=0.48, c='yellow', size=42, maxw=0.9),
    box('KHÔNG HỀ', T(15), y=0.56, c='red', size=56),
    tx('ĐỒNG USD', T(16, 1), x=0.27, y=0.65, c='lime', size=36),
    tx('TRÚ ẨN', T(16, 2), x=0.5, y=0.65, c='lime', size=36),
    tx('NHTW GOM', T(16, 3), x=0.75, y=0.65, c='lime', size=36),
]))
B.append(dict(**{'from': T(17)}, trans='through', items=[
    chip('QUY LUẬT TÀN NHẪN', T(17), y=0.13),
    ph(P + 'g03_chi_phi_co_hoi.jpg', T(17), cap='vàng không đẻ ra lãi', capc='yellow', y=0.3, w=0.58),
    tx('TIỀN GỬI CÓ LÃI', T(17, 2), y=0.48, c='lime', size=46),
    tx('VÀNG: 0 ĐỒNG LÃI', T(17, 3), y=0.56, c='red', size=48),
    box('CHI PHÍ CƠ HỘI', T(17, 4), y=0.66, c='yellow', size=54),
]))
B.append(dict(**{'from': T(18)}, items=[
    chip('TÌNH HUỐNG 1 · 1 LƯỢNG', T(18), y=0.13),
    ph('cp/vtc24/g03_vang_mieng.jpg', T(18), cap='3 phép tính', capc='yellow', y=0.3, w=0.56),
    tx('MUA SJC 134,5 TRIỆU', T(20, 1), y=0.48, c='yellow', size=46),
    tx('TRƯỢT 5%: −6,73 TRIỆU', T(21, 1), y=0.56, c='red', size=46, maxw=0.9),
    tx('TRƯỢT 10%: −13,45 TRIỆU', T(22, 1), y=0.64, c='red', size=46, maxw=0.9),
    box('BAY VÀI THÁNG LƯƠNG', T(22, 2), y=0.73, c='red', size=44),
]))
B.append(dict(**{'from': T(23)}, trans='through', items=[
    chip('TÌNH HUỐNG 2 · 5 LƯỢNG', T(23), y=0.13),
    ph('cp/vtc58/g01_nam_luong.jpg', T(23), cap='tổng vốn 672,5 triệu', capc='yellow', y=0.3, w=0.56),
    tx('VỐN 672,5 TRIỆU', T(23, 2), y=0.48, c='yellow', size=52),
    tx('ĐIỀU CHỈNH 10%', T(23, 3), y=0.57, size=44),
    box('−67,25 TRIỆU', T(23, 3, 2.0), y=0.66, c='red', size=64),
]))
B.append(dict(**{'from': T(24)}, items=[
    chip('TÌNH HUỐNG 3 · 1 TỶ', T(24), y=0.13),
    ph('cp/vtc42/g05_can_do.jpg', T(24), cap='tiết kiệm hay vàng', capc='yellow', y=0.3, w=0.56),
    tx('GỬI 5%/NĂM (MINH HỌA)', T(25), y=0.48, c='lime', size=42, maxw=0.9),
    tx('+50 TRIỆU / 12 THÁNG', T(25, 1), y=0.56, c='lime', size=48, maxw=0.9),
    tx('VÀNG PHẢI BÙ CHÊNH MUA–BÁN', T(27), y=0.64, c='yellow', size=36, maxw=0.9),
    box('VÀ VƯỢT 50 TRIỆU ĐÓ', T(27, 1), y=0.72, c='red', size=46),
]))
B.append(dict(**{'from': T(28)}, trans='through', items=[
    chip('DÂN CHUYÊN NHÌN GÌ?', T(28), y=0.13),
    ph('cp/vtc29/g05_ky_luat.jpg', T(28), cap='kỷ luật', capc='lime', y=0.3, w=0.56),
    tx('LỢI NHUẬN SAU RỦI RO', T(28), y=0.48, c='lime', size=46, maxw=0.9),
    tx('KHÔNG THEO CẢM XÚC', T(28, 1), y=0.56, c='red', size=46),
]))
B.append(dict(**{'from': T(29)}, items=[
    chip('HÃY TỰ HỎI 2 CÂU', T(29), y=0.13),
    ph('cp/vtc32/g05_nguoi_cho.jpg', T(29), cap='trước khi bấm mua bán', capc='yellow', y=0.3, w=0.56),
    tx('1. PHÒNG THỦ DÀI HẠN?', T(29, 3), y=0.48, c='lime', size=42, maxw=0.9),
    tx('HAY LƯỚT SÓNG VÀI TUẦN?', T(29, 4), y=0.55, c='yellow', size=40, maxw=0.9),
    tx('2. FED TĂNG, VÀNG −10%', T(30, 1), y=0.63, c='red', size=42, maxw=0.9),
    box('ĐỦ TIỀN GỒNG HAY CẮT LỖ?', T(31), y=0.72, c='red', size=40, maxw=0.9),
]))
B.append(dict(**{'from': T(32)}, trans='through', zoom=1.0, items=[
    chip('BẠN NGHĨ SAO?', T(32), y=0.13),
    ph(P + 'g04_mua_dong.jpg', T(32), capc='yellow', y=0.27, w=0.5),
    tx('CƠ HỘI GOM GIÁ RẺ?', T(32, 1), y=0.45, c='lime', size=44, maxw=0.9),
    tx('HAY MÙA ĐÔNG DÀI?', T(32, 2), y=0.53, c='red', size=44, maxw=0.9),
    tx(DIS, T(33), y=0.66, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
