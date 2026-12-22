"""vtc53 – "Cùng một ngày, mua rồi bán lại ngay, mỗi loại vàng mất khác nhau" (KỊCH BẢN NHÂN VIÊN – Drive "2212_TRUA_FN_CHENH LECH MUA BAN", giữ nguyên văn, chỉ đổi cách viết số) – @financialnews88888, trưa 22/12/2026.
Dùng: python3 vtc53_chenh_lech_mua_ban.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc53/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('ĐỌC BẢNG GIÁ VÀNG', 0, y=0.13),
    ph('cp/vtc32/g02_bang_gia.jpg', 0, cap='bảng giá ở tiệm', capc='yellow', y=0.31, w=0.6),
    tx('MUA VÀO', T(0, 0, 1.6), x=0.3, y=0.5, c='lime', size=60),
    tx('BÁN RA', T(0, 0, 2.2), x=0.7, y=0.5, c='red', size=60),
    tx('NHÌN VÀO ĐÂU?', T(0, 0, 3.0), y=0.58, c='yellow', size=56),
    box('ĐỌC TRONG 1 PHÚT', T(1), y=0.67, c='lime', size=46),
    tx('số liệu sáng 21/12', T(1, 0, 2.8), y=0.75, size=34, upper=False),
]))
B.append(dict(**{'from': T(2)}, trans='through', items=[
    chip('HAI CỘT', T(2), y=0.13),
    ph('cp/vtc34/g02_ban_lai.jpg', T(2), cap='qua quầy vàng', capc='yellow', y=0.3, w=0.56),
    tx('BÁN RA', T(2, 1), x=0.28, y=0.48, c='red', size=54),
    tx('bạn trả khi mua', T(2, 1, 1.2), x=0.28, y=0.54, size=32, upper=False),
    tx('MUA VÀO', T(2, 2), x=0.72, y=0.48, c='lime', size=54),
    tx('tiệm trả khi bạn bán', T(2, 2, 1.2), x=0.72, y=0.54, size=32, upper=False),
    tx('LUÔN LỆCH NHAU', T(3), y=0.63, c='yellow', size=52),
    box('KHOẢN BẠN "ĐÓNG" NGAY', T(3, 1), y=0.72, c='red', size=44),
]))
B.append(dict(**{'from': T(4)}, items=[
    chip('NHƯ MUA ĐIỆN THOẠI', T(4), y=0.13),
    ph(P + 'g01_dien_thoai.jpg', T(4), cap='vừa ra khỏi cửa hàng', capc='yellow', y=0.31, w=0.6),
    tx('BÁN LẠI NGAY', T(4, 0, 2.0), y=0.5, c='yellow', size=60),
    box('ĐÃ MẤT MỘT KHOẢN', T(4, 1), y=0.6, c='red', size=48),
]))
B.append(dict(**{'from': T(5)}, trans='through', items=[
    chip('CẨN THẬN ĐƠN VỊ', T(5), y=0.13),
    tx('SJC', T(6), x=0.25, y=0.28, c='yellow', size=60),
    tx('ĐỒNG / LƯỢNG', T(6), x=0.66, y=0.28, size=42),
    tx('PNJ', T(6, 1), x=0.25, y=0.36, c='yellow', size=60),
    tx('NGHÌN ĐỒNG / CHỈ', T(6, 1), x=0.66, y=0.36, size=42),
    tx('13.550', T(6, 2, 0.6), y=0.48, c='yellow', size=120),
    tx('= 13,55 TRIỆU / CHỈ', T(6, 2, 2.0), y=0.58, size=50),
    tx('= 135,5 TRIỆU / LƯỢNG', T(6, 3), y=0.66, c='lime', size=50),
    box('1 LƯỢNG = 10 CHỈ', T(7), y=0.76, c='yellow', size=48),
]))
B.append(dict(**{'from': T(8)}, items=[
    chip('VÀNG MIẾNG SJC', T(8), y=0.13),
    ph('cp/vtc24/g03_vang_mieng.jpg', T(8), cap='sáng 21/12', capc='yellow', y=0.3, w=0.5),
    tx('BÁN RA', T(8, 1), x=0.3, y=0.48, size=46),
    tx('135,5 TR', T(8, 1, 0.5), x=0.7, y=0.48, c='red', size=60),
    tx('MUA VÀO', T(8, 1, 2.4), x=0.3, y=0.56, size=46),
    tx('131,5 TR', T(8, 1, 2.9), x=0.7, y=0.56, c='lime', size=60),
    box('CHÊNH 4 TRIỆU ≈ 3%', T(9), y=0.67, c='red', size=48),
]))
B.append(dict(**{'from': T(10)}, trans='through', items=[
    chip('NHẪN TRƠN PNJ', T(10), y=0.13),
    ph('cp/vtc30/g05_nhan_vang.jpg', T(10), cap='nhẫn trơn', capc='yellow', y=0.3, w=0.5),
    tx('BÁN RA', T(10, 1), x=0.3, y=0.48, size=46),
    tx('132 TR', T(10, 1, 0.5), x=0.7, y=0.48, c='red', size=60),
    tx('MUA VÀO', T(10, 1, 1.9), x=0.3, y=0.56, size=46),
    tx('127,5 TR', T(10, 1, 2.4), x=0.7, y=0.56, c='lime', size=60),
    box('CHÊNH 4,5 TRIỆU ≈ 3,4%', T(11), y=0.67, c='red', size=46),
]))
B.append(dict(**{'from': T(12)}, items=[
    chip('CHI TIẾT THÚ VỊ', T(12), y=0.13),
    ph('cp/vtc48/g01_mieng_va_nhan.jpg', T(12), cap='miếng và nhẫn', capc='yellow', y=0.28, w=0.5),
    tx('LÚC MUA: NHẪN RẺ HƠN ~3,5 TR', T(13), y=0.45, c='lime', size=40, maxw=0.9),
    tx('LÚC BÁN LẠI', T(14), y=0.52, c='yellow', size=50),
    tx('SJC NHẬN 131,5 TR', T(14, 1), y=0.59, size=46),
    tx('NHẪN NHẬN 127,5 TR', T(14, 2), y=0.65, c='red', size=46),
    box('THẤP HƠN 4 TRIỆU', T(14, 3), y=0.73, c='red', size=46),
    tx('nhìn tổng khoản mất cả đi lẫn về', T(16), y=0.81, size=32, upper=False),
]))
B.append(dict(**{'from': T(17)}, trans='through', items=[
    chip('NỮ TRANG', T(17), y=0.13),
    ph('cp/vtc50/g02_bong_tai_day_chuyen.jpg', T(17), cap='khoản mất còn lớn hơn', capc='red', y=0.28, w=0.52),
    tx('SJC 99%', T(18), x=0.27, y=0.46, size=44),
    tx('CHÊNH 7 TR · ~5%', T(19), x=0.69, y=0.46, c='yellow', size=42),
    tx('bán 133,465 · mua 126,465', T(18, 1, 0.5), x=0.5, y=0.515, size=30, upper=False),
    tx('NỮ TRANG 75%', T(20), x=0.27, y=0.58, size=40),
    tx('CHÊNH 9,8 TR · ~10%', T(21), x=0.69, y=0.58, c='red', size=42),
    tx('bán 101,26 · mua 91,46', T(20, 1, 0.5), x=0.5, y=0.635, size=30, upper=False),
    tx('PNJ 916 (22K)', T(22), x=0.27, y=0.7, size=40),
    tx('CHÊNH ~6,2 TR', T(22, 2), x=0.69, y=0.7, c='yellow', size=42),
]))
B.append(dict(**{'from': T(23)}, items=[
    chip('VÌ SAO MẤT NHIỀU?', T(23), y=0.13),
    ph(P + 'g02_tho_kim_hoan.jpg', T(23), cap='tiền công chế tác', capc='yellow', y=0.3, w=0.56),
    tx('HÀM LƯỢNG THẤP HƠN', T(23, 0, 0.8), y=0.48, size=48),
    tx('+ TIỀN CÔNG CHẾ TÁC', T(23, 0, 2.6), y=0.55, c='yellow', size=48),
    box('BÁN LẠI KHÓ THU VỀ', T(23, 2), y=0.64, c='red', size=46),
    tx('hỏi tiệm cho rõ trước khi mua', T(24), y=0.73, size=34, upper=False),
]))
B.append(dict(**{'from': T(25)}, trans='through', items=[
    chip('MUA ĐỂ LÀM GÌ?', T(25), y=0.13),
    ph(P + 'g03_qua_tang.jpg', T(25), cap='để đeo, để làm quà', capc='lime', y=0.3, w=0.56),
    tx('ĐEO / LÀM QUÀ', T(27), y=0.48, c='lime', size=54),
    tx('trả thêm cho phần đẹp', T(27, 2), y=0.54, size=34, upper=False),
    tx('GIỮ LÂU DÀI', T(28), y=0.62, c='yellow', size=54),
    box('SO KỸ CHÊNH MUA – BÁN', T(28, 1), y=0.71, c='red', size=40),
]))
B.append(dict(**{'from': T(29)}, trans='through', zoom=1.0, items=[
    chip('HỎI TIỆM 3 CÂU', T(29), y=0.13),
    tx('1', T(30), x=0.13, y=0.3, c='yellow', size=90),
    tx('HÀM LƯỢNG BAO NHIÊU?', T(30), x=0.57, y=0.3, size=40, maxw=0.76),
    tx('2', T(31), x=0.13, y=0.43, c='yellow', size=90),
    tx('CHỈ HAY LƯỢNG?', T(31), x=0.57, y=0.43, size=40, maxw=0.76),
    tx('3', T(32), x=0.13, y=0.56, c='yellow', size=90),
    tx('CHÊNH MUA – BÁN BAO NHIÊU %?', T(32), x=0.57, y=0.56, size=38, maxw=0.76),
    tx(DIS, T(33), y=0.7, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
