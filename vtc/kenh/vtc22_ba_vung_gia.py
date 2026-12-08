"""vtc22 – "Ba vùng giá vàng cần chú ý tuần FED/CPI" (kịch bản 1 chủ gửi 08/12/2026, nguyên văn) – @financialnews88888.
Giọng: W87 với số đọc thành chữ (docso.doc).
Dùng: python3 vtc22_ba_vung_gia.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
V = 'cp/vtc/'; P = 'cp/vtc22/'
DIS = 'Nội dung chỉ nhằm chia sẻ góc nhìn, không phải khuyến nghị đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('GIAI ĐOẠN NHẠY CẢM', 0, y=0.17),
    ph(P + 'g01_giang_co.jpg', 0, cap='mua và bán giằng co', capc='yellow', y=0.33, w=0.56),
    tx('+3,7%', T(1, 0, 1.0), x=0.28, y=0.52, c='lime', size=100),
    tx('3.823', T(1, 1, 2.6), x=0.72, y=0.52, c='yellow', size=100),
    tx('VỀ 3.780', T(1, 2, 2.6), y=0.62, c='red', size=78),
    chip('ÁP LỰC CHỐT LỜI', T(2, 1), y=0.71),
]))
B.append(dict(**{'from': T(3)}, trans='through', items=[
    tx('2–3 PHIÊN TỚI', T(3, 1), y=0.18, size=78),
    box('BIẾN ĐỘNG MẠNH', T(3, 2), y=0.27, c='red'),
    tx('CHƯA CÓ XU HƯỚNG TĂNG MỚI', T(3, 2, 3.0), y=0.36, c='lime', size=50),
    tx('BA VÙNG GIÁ', T(4), y=0.48, c='yellow', size=104),
]))
B.append(dict(**{'from': T(5)}, items=[
    chip('VÙNG 1 · KHÁNG CỰ GẦN', T(5), y=0.15),
    tx('3.818 – 3.823', T(5, 0, 1.6), y=0.24, c='red', size=96),
    tx('NHIỀU LẦN BỊ BÁN', T(6, 1), y=0.33, size=52),
    box('ĐÓNG CỬA TRÊN · KHUNG H1', T(7), y=0.45, c='lime', size=40),
    ic('up', T(7, 1), x=0.27, y=0.6, c='lime', size=120),
    tx('3.850', T(7, 1, 0.4), x=0.63, y=0.57, c='yellow', size=92),
    tx('3.880', T(7, 2, 0.8), x=0.63, y=0.67, c='yellow', size=92),
]))
B.append(dict(**{'from': T(8)}, trans='through', items=[
    chip('VÙNG 2 · HỖ TRỢ', T(8), y=0.14, c='lime'),
    tx('3.740 – 3.750', T(8, 0, 1.6), y=0.23, c='lime', size=96),
    tx('QUAN SÁT LỰC MUA', T(9), y=0.32, size=52),
    ic('up', T(10, 1), y=0.43, c='lime', size=110, label='nhịp hồi phục', lc='lime', lsize=36),
    chip('NẾU BỊ PHÁ VỠ', T(11), y=0.56),
    tx('ĐÓNG CỬA DƯỚI 3.700', T(11, 1), y=0.64, c='red', size=60),
    box('VỀ 3.600', T(11, 2, 2.0), y=0.73, c='red', size=46),
]))
B.append(dict(**{'from': T(12)}, items=[
    tx('TUẦN NÀY', T(12), y=0.16, size=66),
    ph(P + 'g03_cpi.jpg', T(12, 0, 1.6), cap='FED 9/12 · CPI 10/12', capc='red', y=0.33, w=0.52),
    tx('THÔNG ĐIỆP 2027', T(13, 1), y=0.52, c='yellow', size=80),
    tx('QUAN TRỌNG HƠN LÃI SUẤT', T(13, 1, 2.2), y=0.6, size=46),
]))
B.append(dict(**{'from': T(14)}, trans='through', items=[
    box('FED CỨNG RẮN', T(14), x=0.27, y=0.24, c='red', size=40),
    ic('chart_down', T(14, 2), x=0.27, y=0.38, c='red', size=120, label='vàng bị áp lực', lc='red', lsize=36),
    box('FED MỀM MỎNG', T(15, 1), x=0.73, y=0.24, c='lime', size=40),
    ic('up', T(15, 1, 0.8), x=0.73, y=0.38, c='lime', size=120, label='vàng phục hồi', lc='lime', lsize=36),
]))
B.append(dict(**{'from': T(16)}, items=[
    tx('CHƯA NÊN THIÊN', T(16), y=0.2, size=78),
    tx('MỘT CHIỀU MUA HOẶC BÁN', T(16, 0, 2.0), y=0.28, c='red', size=54),
    ic('scale', T(17), y=0.44, c='yellow', size=180, label='vùng giằng co', lc='yellow'),
    box('CẦN XÁC NHẬN RÕ RÀNG', T(17, 0, 2.2), y=0.62, c='lime'),
]))
B.append(dict(**{'from': T(18)}, trans='through', items=[
    tx('3.823', T(18, 0, 2.0), y=0.2, c='red', size=120),
    tx('PHÍA TRÊN', T(18, 0, 2.4), y=0.28, size=40),
    tx('3.740', T(18, 0, 4.4), y=0.44, c='lime', size=120),
    tx('PHÍA DƯỚI', T(18, 0, 4.8), y=0.52, size=40),
    box('PHÁ VỠ THẬT SẼ CHỈ HƯỚNG', T(19), y=0.65, c='yellow'),
]))
B.append(dict(**{'from': T(20)}, zoom=1.0, items=[
    tx('ĐỪNG CỐ ĐOÁN', T(20), y=0.18, size=90),
    ph(P + 'g04_xac_nhan.jpg', T(20, 0, 1.0), cap='tăng hay giảm?', capc='yellow', y=0.36, w=0.52),
    tx('HÃY ĐỂ GIÁ XÁC NHẬN', T(21), y=0.56, c='lime', size=64),
    tx(DIS, T(21, 0, 1.6), y=0.65, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
