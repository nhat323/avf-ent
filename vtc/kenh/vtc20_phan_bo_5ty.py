"""vtc20 – "5 tỷ: dồn một chỗ hay phân bổ" (kịch bản chủ gửi 06/12/2026, giữ nguyên văn) – kênh @firefighter88888.
Dùng: python3 vtc20_phan_bo_5ty.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2])
T = tl.T
V = 'cp/vtc/'
P = 'cp/vtc20/'
B = []
# 0-2 hook: tin gì dồn hết vào đó
B.append(dict(trans='cut', items=[
    chip('SUY NGHĨ RẤT PHỔ BIẾN', 0, y=0.17),
    ph(P + 'g01_luong_lu.jpg', 0, cap='tin gì dồn hết vào đó', capc='red', y=0.33, w=0.56),
    cut(V + 'c_vang.jpg', T(0, 1), x=0.18, y=0.57, w=0.24, label='vàng', lc='yellow', lsize=38),
    ic('house', T(1), x=0.5, y=0.57, c='white', size=140, label='nhà đất', lsize=38),
    ic('chart', T(2), x=0.82, y=0.57, c='lime', size=140, label='chứng khoán', lsize=38),
    chip('CHUYỂN TOÀN BỘ TIỀN', T(2, 0, 2.2), y=0.72),
]))
# 3-5 người quản lý tài sản lớn: kiếm bao nhiêu vs mất bao nhiêu
B.append(dict(**{'from': T(3)}, trans='through', items=[
    ph(P + 'g02_quan_ly_tai_san.jpg', T(3), cap='người quản lý tài sản lớn', capc='lime', y=0.3, w=0.56),
    tx('KIẾM ĐƯỢC BAO NHIÊU?', T(3, 2), y=0.49, c='lime', size=66),
    chip('KỊCH BẢN XẤU', T(4, 0, 1.6), y=0.57),
    tx('MẤT BAO NHIÊU?', T(4, 1), y=0.65, c='red', size=86),
    box('HAI TƯ DUY KHÁC NHAU', T(5), y=0.75, c='yellow'),
]))
# 6-9 ví dụ 5 tỷ dồn hết vào vàng
B.append(dict(**{'from': T(6)}, items=[
    chip('VÍ DỤ', T(6), y=0.16),
    dict(type='num', at=T(6, 0, 1.8), v=5, suf=' TỶ', y=0.25, c='lime', size=150, count=0.7),
    cut(V + 'c_vang.jpg', T(7), y=0.37, w=0.26),
    tx('TOÀN BỘ VÀO VÀNG', T(7, 0, 0.4), y=0.46, c='yellow', size=46),
    ic('up', T(7, 1), x=0.84, y=0.35, c='lime', size=110, label='tăng', lsize=36, lc='lime'),
    ic('chart_down', T(8), x=0.16, y=0.35, c='red', size=110, label='điều chỉnh', lsize=36, lc='red'),
    ph(P + 'g03_ban_vang_lo.jpg', T(9), cap='cần tiền gấp: bán đúng lúc xấu', capc='red', y=0.65, w=0.52),
]))
# 10-11 ngược lại: giữ toàn bộ tiền mặt
B.append(dict(**{'from': T(10)}, trans='through', items=[
    tx('NGƯỢC LẠI', T(10), y=0.18, size=72),
    cut(V + 'c_tien.jpg', T(10, 1), y=0.32, w=0.38, label='toàn bộ tiền mặt', lc='white'),
    dict(type='list', at=T(10, 2), y=0.55, rows=[['check', 'tránh biến động giá vàng', T(10, 2)], ['x', 'lạm phát, mất sức mua', T(10, 3)]]),
    chip('PHƯƠNG ÁN NÀO TỐT HƠN?', T(11), y=0.71),
]))
# 12-13 phân bổ tài sản
B.append(dict(**{'from': T(12)}, zoom=1.0, items=[
    tx('PHÂN BỔ TÀI SẢN', T(12, 1), y=0.22, c='lime', size=86),
    tx('KHÔNG CHỌN MỘT LOẠI DUY NHẤT', T(12, 1, 2.2), y=0.3, size=46),
    ph(P + 'g08_lap_ke_hoach.jpg', T(13), cap='danh mục nhiều thành phần', capc='yellow', y=0.5, w=0.56),
]))
# 14-17 từng thành phần (kiểu hàng icon như tc17)
rows = []
for k, (y, obj, title, tc, sub, sc, ts, tsub) in enumerate([
        (0.2, cut(V + 'c_tien.jpg', T(14), x=0.21, y=0.2, w=0.22), 'TIỀN MẶT', 'white', 'thanh khoản · tình huống bất ngờ', 'lime', T(14), T(14, 0, 1.6)),
        (0.37, cut(V + 'c_vang.jpg', T(15), x=0.21, y=0.37, w=0.2), 'VÀNG', 'yellow', 'đa dạng hoá · phòng vệ dài hạn', 'lime', T(15), T(15, 0, 1.6)),
        (0.54, ic('house', T(16), x=0.21, y=0.54, size=120), 'BẤT ĐỘNG SẢN', 'white', 'dòng tiền · khó thanh khoản', 'red', T(16), T(16, 2)),
        (0.71, ic('chart', T(17), x=0.21, y=0.71, c='lime', size=120), 'KINH DOANH · CỔ PHIẾU', 'white', 'cơ hội tăng trưởng', 'lime', T(17, 1), T(17, 1, 2.0))]):
    rows += [obj, tx(title, ts, x=0.62, y=y - 0.02, c=tc, size=54, maxw=0.55), tx(sub, tsub, x=0.62, y=y + 0.03, c=sc, size=32, maxw=0.56, focus=False)]
B.append(dict(**{'from': T(14)}, trans='through', zoom=1.0, items=rows))
# 18-21 tỷ trọng không có công thức chung
B.append(dict(**{'from': T(18)}, zoom=1.02, items=[
    tx('TỶ TRỌNG?', T(18), y=0.18, size=90),
    chip('KHÔNG CÓ CÔNG THỨC CHUNG', T(18, 1), y=0.26),
    box('LƯƠNG ỔN ĐỊNH', T(19), x=0.26, y=0.39, c='lime', size=40),
    box('LÀM KINH DOANH', T(19, 0, 1.4), x=0.74, y=0.39, c='yellow', size=40),
    box('NỢ LỚN', T(20), x=0.26, y=0.51, c='red', size=40),
    box('ĐÃ TÍCH LUỸ ĐỦ', T(20, 0, 1.6), x=0.74, y=0.51, c='lime', size=40),
    box('CẦN TIỀN 1 NĂM', T(21), x=0.26, y=0.63, c='red', size=40),
    box('GIỮ 15 NĂM', T(21, 0, 2.6), x=0.74, y=0.63, c='cyan', size=40),
]))
# 22-25 sai lầm: chạy theo đám đông
B.append(dict(**{'from': T(22)}, trans='through', items=[
    chip('SAI LẦM THƯỜNG GẶP', T(22), y=0.16),
    tx('CHỈ LO KHI ĐÃ BIẾN ĐỘNG', T(22, 1), y=0.24, size=56),
    ph(P + 'g07_dam_dong.jpg', T(23), cap='vội vàng theo đám đông', capc='red', y=0.38, w=0.5),
    dict(type='list', at=T(23, 1), y=0.67, mc='red', rows=[['up', 'vàng tăng mới vội mua', T(23, 1)], ['up', 'nhà sốt mới xuống tiền', T(24, 1)],
                                                           ['up', 'chứng khoán nóng mới mở tài khoản', T(25, 1)]]),
]))
# 26-29 không phải quản lý tài sản -> chuẩn bị trước
B.append(dict(**{'from': T(26)}, items=[
    tx('QUẢN LÝ TÀI SẢN', T(26), y=0.2, size=80, strike_at=T(26, 0, 1.2)),
    tx('PHẢN ỨNG THEO ĐÁM ĐÔNG', T(27), y=0.29, c='red', size=62),
    ic('shield', T(28), y=0.46, c='lime', size=210, label='chuẩn bị từ trước'),
    tx('KHÔNG CẦN ĐOÁN NGÀY MAI', T(29), y=0.63, size=52),
    box('KHÔNG PHỤ THUỘC MỘT KỊCH BẢN', T(29, 1), y=0.72, c='lime'),
]))
# 30 kiếm 5 tỷ vs giữ giá trị 10 năm
B.append(dict(**{'from': T(30)}, trans='through', items=[
    tx('KIẾM ĐƯỢC 5 TỶ', T(30, 1), y=0.22, size=90),
    cut(V + 'c_tien.jpg', T(30, 1, 1.0), y=0.36, w=0.36),
    tx('GIỮ GIÁ TRỊ SAU 10 NĂM', T(30, 2), y=0.51, c='lime', size=68),
    chip('CÂU CHUYỆN KHÁC HẲN', T(30, 2, 3.0), y=0.6),
]))
# 31 câu hỏi
B.append(dict(**{'from': T(31)}, zoom=1.0, items=[
    chip('BẠN CHỌN GÌ?', T(31), y=0.16),
    tx('5 TỶ NHÀN RỖI', T(31, 1), y=0.25, c='yellow', size=84),
    cut(V + 'c_vang.jpg', T(31, 2), x=0.26, y=0.44, w=0.3, label='tập trung 1 tài sản', lc='yellow'),
    ic('scale', T(31, 3), x=0.72, y=0.44, c='lime', size=160, label='phân bổ giảm rủi ro', lc='lime', lsize=38, lmaxw=0.36),
    ic('question', T(31, 3, 1.4), y=0.64, c='red', size=130, focus=False),
]))
# 32-34 cộng đồng + kết
B.append(dict(**{'from': T(32)}, trans='through', zoom=1.0, items=[
    tx('VÀNG · KINH TẾ · TƯ DUY TÀI SẢN', T(32), y=0.2, c='yellow', size=44, maxw=0.8),
    ic('people', T(32, 2), y=0.33, c='lime', size=200, label='cộng đồng'),
    box('KIẾN THỨC', T(33, 1), x=0.3, y=0.5, c='lime'),
    box('GÓC NHÌN', T(33, 2), x=0.7, y=0.5, c='cyan'),
    box('KINH NGHIỆM TÍCH SẢN', T(33, 2, 1.4), y=0.59, c='yellow'),
    tx('PHÂN BỔ ĐỂ GIỮ GIÁ TRỊ', T(34), y=0.7, size=72),
    tx('Nội dung chỉ nhằm chia sẻ góc nhìn, không phải khuyến nghị đầu tư.', T(34, 0, 0.6), y=0.78, size=34, upper=False, w='Medium',
       glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
