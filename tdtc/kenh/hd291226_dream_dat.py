#!/usr/bin/env python3
"""hd291226 – "30 năm trước, bố mẹ chúng ta đã có thể giàu hơn rất nhiều nếu không mua chiếc Honda Dream?"
Kịch bản của chủ (29/12/2026), đọc nguyên văn (bỏ dòng tiêu đề). Máy collage: chữ canh theo giọng (align.py),
mỗi hình có nhãn riêng hiện đúng lúc đọc, soát đè bằng overlap.py.
  python3 hd291226_dream_dat.py tts.json [spec_cu_co_wt.json] > tdtc/spec/hd291226.json
"""
import json, math, sys

W, H = 1080, 1920
J = 'cp/hd291226/'
K = 'cp/cu291226/'   # ảnh dùng lại từ bài Cuba


def ll2px(lat, lon, z):
    n = 256 * 2 ** z
    x = (lon + 180) / 360 * n
    s = math.sin(math.radians(lat))
    y = (0.5 - math.log((1 + s) / (1 - s)) / (4 * math.pi)) * n
    return x, y


def wd(t, at, **kw):
    return dict(type='words', text=t, at=at, **kw)


def big(t, at, **kw):
    return dict(type='big', text=t, at=at, **kw)


def lab(t, at, x, y, **kw):
    return dict(type='big', text=t, at=at, x=x, y=y, size=kw.pop('size', 58), c=kw.pop('c', 'white'), shake=False, anim='pop', **kw)


def cut(src, at, **kw):
    base = K if src.startswith('@') else J
    return dict(type='cut', src=base + src.lstrip('@'), at=at, **kw)


def card(src, at, **kw):
    return dict(type='card', src=J + src, at=at, **kw)


def photo(at, src, **kw):
    return dict(at=at, bg='photo', src=J + src, **kw)


def grid(at, tint, el, **kw):
    return dict(at=at, bg='grid', tint=tint, el=el, **kw)


S = []
# 0–2: mở
S.append(photo(0, 'p01_pho_1996.jpg', punch=True, dim=0.25, overlay='gold', overlay_a=0.22, tint='gold', el=[
    wd('QUAY NGƯỢC THỜI GIAN', 0, y=0.3, size=104, c='white', dt=-0.3),
    big('1996', None, dt=0.2, y=0.45, size=300, c='yellow'),
]))
S.append(grid(1, 'gold', [
    cut('c03_xap_tien_cu.png', 1, y=0.34, w=640, bob=True),
    big('50 TRIỆU ĐỒNG', 1, kw='50', y=0.62, size=170, c='lime', count=True, count_dur=0.8),
]))
S.append(grid(2, 'gold', [
    wd('TRƯỚC MẶT BẠN', 2, y=0.36, size=110, c='white'),
    big('HAI LỰA CHỌN', 2, kw='hai', y=0.5, size=180, c='yellow'),
]))
S.append(photo(3, 'p02_dat_ven_duong.jpg', dim=0.3, el=[
    wd('MẢNH ĐẤT RỘNG MẶT ĐƯỜNG', 3, y=0.3, size=116, box=['MẶT', 'ĐƯỜNG']),
    wd('KHU VỰC CÒN KHÁ VẮNG VẺ', 3, y=0.44, size=96, c='white'),
]))
S.append(grid(4, 'red', [
    cut('c01_xe_dream.png', 4, kw='Honda', y=0.32, w=760, anim='left'),
    big('HONDA DREAM THÁI', 4, kw='Honda', y=0.535, size=110, c='white', shake=False),
    big('≈ 30 TRIỆU', 4, kw='30', y=0.655, size=150, c='lime', count=True),
    wd('BIỂU TƯỢNG GIÀU CÓ VÀ ĐẲNG CẤP', 4, y=0.8, size=92, box=['GIÀU', 'CÓ']),
]))
S.append(grid(5, 'gold', [
    cut('c02_manh_dat.png', 5, x=0.27, y=0.4, w=400),
    lab('MẢNH ĐẤT', 5, 0.27, 0.53, c='yellow'),
    cut('c01_xe_dream.png', 5, x=0.73, y=0.4, w=420),
    lab('HONDA DREAM', 5, 0.73, 0.53, c='yellow'),
    big('BẠN SẼ CHỌN GÌ?', 5, y=0.72, size=150, c='white'),
], tr='cut'))
# 6–8: biết trước
S.append(grid(6, 'purple', [
    cut('c06_qua_cau_pha_le.png', 6, y=0.32, w=520, bob=True),
    wd('NẾU ĐƯỢC BIẾT TRƯỚC', 6, y=0.6, size=120),
    wd('AI CŨNG CHỌN MUA ĐẤT', 6, kw='chọn mua', y=0.74, size=112, box=['MUA', 'ĐẤT']),
]))
S.append(dict(at=7, bg='sat', lat=10.7295, lon=106.7190, z0=11.0, z1=14.6, zoom_dur=2.6, overlay='gold', overlay_a=0.15, el=[
    wd('ĐÚNG VỊ TRÍ', 7, y=0.14, size=110, c='white'),
    lab('SAU 30 NĂM ĐÔ THỊ HÓA', 7, 0.5, 0.24, kw='đô thị', size=76, c='yellow'),
    big('HÀNG CHỤC', 7, kw='hàng chục', y=0.7, size=130, c='white'),
    big('HÀNG TRĂM LẦN', 7, kw='hàng trăm', y=0.85, size=130, c='lime'),
]))
S.append(grid(8, 'blue', [
    wd('CHÚNG TA QUYẾT ĐỊNH BẰNG', 8, y=0.27, size=96, c='white'),
    big('KIẾN THỨC 2026', 8, kw='kiến thức', y=0.47, size=130, c='lime'),
]))
S.append(photo(8, 'p09_bo_me_xua.jpg', kw='bố mẹ', dim=0.35, tr='slide', el=[
    wd('BỐ MẸ QUYẾT ĐỊNH BẰNG', 8, y=0.27, size=96, c='white'),
    big('HIỂU BIẾT 1996', 8, kw='biết', y=0.47, size=130, c='yellow'),
]))
# 9–11
S.append(grid(9, 'gold', [wd('VÀ ĐÂY MỚI LÀ ĐIỀU THÚ VỊ', 9, size=150, hl=['THÚ', 'VỊ'])], tr='cut'))
S.append(photo(10, 'p04_gia_dinh_xe_may.jpg', dim=0.3, el=[
    wd('BỎ HÀNG CHỤC TRIỆU', 10, y=0.25, size=110, c='white'),
    wd('ĐỂ MUA MỘT CHIẾC DREAM', 10, y=0.43, size=110, box=['DREAM']),
]))
S.append(grid(10, 'gold', [
    wd('CON CÁI NGÀY NAY ƯỚC', 10, y=0.24, size=100, c='white'),
    cut('c02_manh_dat.png', 10, kw='mua đất', y=0.48, w=520),
    big('GIÁ NHƯ MUA ĐẤT', 10, kw='giá như', y=0.72, size=140, c='yellow'),
], kw='con cái', tr='slide'))
S.append(grid(11, 'purple', [
    cut('c08_kinh_lup.png', 11, y=0.32, w=480, bob=True),
    wd('VÌ SAO NGƯỜI XƯA KHÔNG THẤY CƠ HỘI?', 11, y=0.66, size=120, box=['CƠ', 'HỘI?']),
]))
# 12–17: Việt Nam 1995–1996
S.append(photo(12, 'p01_pho_1996.jpg', dim=0.35, overlay='gold', overlay_a=0.15, el=[
    wd('QUAY TRỞ LẠI VIỆT NAM', 12, y=0.3, size=110, c='white'),
    big('1995–1996', 12, kw='1995', y=0.44, size=170, c='yellow'),
]))
S.append(photo(13, 'p06_nha_may_90.jpg', dim=0.35, el=[
    wd('KINH TẾ PHÁT TRIỂN RẤT NHANH', 13, y=0.3, size=112, c='white'),
    wd('SAU ĐỔI MỚI', 13, kw='Đổi Mới', y=0.44, size=140, box=['ĐỔI', 'MỚI']),
]))
S.append(grid(14, 'green', [
    big('TĂNG TRƯỞNG GDP', 14, y=0.12, size=110, c='white', shake=False),
    wd('THEO NGÂN HÀNG THẾ GIỚI', 14, y=0.2, size=70, c='gray'),
    dict(type='bars', at=14, kw='9', vals=[9.5, 9.3], cols=['green', 'lime'], y=0.8, h=900, bw=300, step=1.6,
         labels=['NĂM 1995', 'NĂM 1996'], tops=['9,5%', '9,3%']),
]))
S.append(grid(15, 'green', [
    cut('@c09_qua_dia_cau.png', 15, kw='đầu tư', x=0.27, y=0.3, w=340),
    lab('ĐẦU TƯ NƯỚC NGOÀI', 15, 0.27, 0.43, kw='đầu tư', size=54, maxw=440),
    cut('@c16_nha_may.png', 15, kw='sản xuất', x=0.73, y=0.3, w=340),
    lab('SẢN XUẤT CÔNG NGHIỆP', 15, 0.73, 0.43, kw='sản xuất', size=54, maxw=440),
    cut('@c05_tau_container.png', 15, kw='thương mại', x=0.5, y=0.62, w=520),
    lab('THƯƠNG MẠI', 15, 0.5, 0.71, kw='thương mại', size=60),
    wd('ĐỀU ĐANG MỞ RỘNG', 15, kw='mở rộng', y=0.84, size=104, box=['MỞ', 'RỘNG']),
]))
S.append(photo(16, 'p05_cho_90.jpg', dim=0.35, el=[
    wd('NHƯNG ĐỪNG NGHĨ', 16, y=0.3, size=110, c='white'),
    wd('ĐÃ SUNG TÚC NHƯ NGÀY NAY', 16, kw='sung túc', y=0.44, size=110, strike=['SUNG', 'TÚC']),
]))
S.append(grid(17, 'red', [
    cut('@c19_bieu_do_giam.png', 17, y=0.24, w=360),
    wd('THU NHẬP CÒN RẤT THẤP', 17, kw='thu nhập', y=0.44, size=104, c='red'),
    wd('HẠ TẦNG CÒN HẠN CHẾ', 17, kw='cơ sở', y=0.57, size=104, c='white'),
    wd('KINH TẾ ĐANG CHUYỂN ĐỔI', 17, kw='phần lớn', y=0.7, size=104, c='yellow'),
]))
# 18–20: 50 triệu
S.append(grid(18, 'gold', [
    big('50 TRIỆU', 18, kw='50', y=0.36, size=220, c='lime', count=True),
    wd('KHÔNG PHẢI KHOẢN TIỀN NHỎ', 18, y=0.58, size=110, box=['KHÔNG', 'NHỎ']),
]))
S.append(grid(19, 'gold', [
    cut('c03_xap_tien_cu.png', 19, y=0.34, w=600),
    wd('SỐ VỐN RẤT LỚN VỚI NHIỀU GIA ĐÌNH', 19, y=0.66, size=110, box=['RẤT', 'LỚN']),
]))
S.append(grid(20, 'teal', [
    cut('c16_heo_dat.png', 20, x=0.3, y=0.38, w=400),
    cut('@c29_dong_ho_cat.png', 20, kw='nhiều năm', x=0.72, y=0.36, w=260),
    wd('TÍCH LŨY NHIỀU NĂM MỚI CÓ', 20, y=0.68, size=120, box=['NHIỀU', 'NĂM']),
]))
# 21–28: chiếc Dream
S.append(photo(21, 'p09_bo_me_xua.jpg', dim=0.35, el=[
    wd('CHIẾC DREAM KHÔNG CHỈ LÀ', 21, y=0.28, size=104, c='white'),
    wd('PHƯƠNG TIỆN ĐI LẠI', 21, kw='phương tiện', y=0.4, size=130, box=['PHƯƠNG', 'TIỆN']),
]))
S.append(grid(22, 'red', [
    lab('KHOẢNG 1994–1995', 22, 0.5, 0.14, kw='1994', size=80, c='white'),
    cut('c01_xe_dream.png', 22, y=0.36, w=760),
    big('30–35 TRIỆU', 22, kw='30', y=0.6, size=180, c='lime', count=True),
    wd('MỘT CHIẾC DREAM THÁI', 22, y=0.79, size=96, c='white'),
]))
S.append(grid(23, 'gold', [
    cut('@c07_thoi_vang.png', 23, kw='vàng', y=0.36, w=560, bob=True),
    wd('TƯƠNG ĐƯƠNG NHIỀU CÂY VÀNG', 23, y=0.66, size=120, box=['CÂY', 'VÀNG']),
]))
S.append(grid(24, 'purple', [
    cut('c01_xe_dream.png', 24, y=0.46, w=520),
    lab('ĐI LẠI THUẬN TIỆN', 24, 0.27, 0.22, kw='đi lại', size=54, maxw=440),
    lab('VỊ THẾ KINH TẾ', 24, 0.73, 0.22, kw='vị thế', size=54, maxw=440, c='yellow'),
    lab('SỰ THÀNH ĐẠT', 24, 0.27, 0.66, kw='thành đạt', size=54, maxw=440, c='yellow'),
    lab('KHẢ NĂNG TÀI CHÍNH', 24, 0.73, 0.66, kw='khả năng', size=54, maxw=440),
]))
S.append(photo(25, 'p09_bo_me_xua.jpg', punch=True, dim=0.35, el=[
    wd('ĐẶT MÌNH VÀO VỊ TRÍ', 25, y=0.27, size=110, c='white'),
    big('NGƯỜI BỐ NĂM 1996', 25, kw='người bố', y=0.47, size=130, c='yellow'),
]))
S.append(grid(26, 'teal', [
    cut('c01_xe_dream.png', 26, y=0.44, w=460),
    lab('ĐI LÀM', 26, 0.27, 0.22, kw='đi làm', size=64, c='yellow'),
    lab('CHỞ VỢ CON', 26, 0.73, 0.22, kw='chở', size=64, c='yellow'),
    lab('KINH DOANH', 26, 0.27, 0.64, kw='kinh doanh', size=64, c='yellow'),
    lab('BUÔN BÁN', 26, 0.73, 0.64, kw='buôn bán', size=64, c='yellow'),
]))
S.append(grid(27, 'blue', [
    cut('c01_xe_dream.png', 27, x=0.27, y=0.36, w=420),
    lab('THẤY NGAY', 27, 0.27, 0.49, kw='ngay', size=64, c='lime'),
    cut('c02_manh_dat.png', 27, kw='mảnh đất', x=0.73, y=0.36, w=380),
    lab('CHỜ 10–20 NĂM', 27, 0.73, 0.49, kw='chờ', size=60, c='yellow'),
    cut('@c29_dong_ho_cat.png', 27, kw='chờ', x=0.73, y=0.66, w=200),
]))
S.append(grid(28, 'blue', [
    cut('@c26_can_dia.png', 28, y=0.36, w=600),
    lab('DÙNG NGAY', 28, 0.25, 0.56, kw='sử dụng', size=64, c='lime'),
    lab('ĐÁNH ĐỔI THỜI GIAN', 28, 0.73, 0.56, kw='đánh đổi', size=56, maxw=460, c='yellow'),
    wd('VÀ SỰ KHÔNG CHẮC CHẮN', 28, kw='không chắc', y=0.78, size=104, box=['KHÔNG', 'CHẮC', 'CHẮN']),
]))
# 29–36: thiên kiến người thắng
S.append(grid(29, 'red', [wd('MUA DREAM CÓ THỰC SỰ SAI LẦM?', 29, size=150, hl=['SAI', 'LẦM?'])], tr='cut'))
S.append(grid(30, 'green', [big('KHÔNG HẲN.', 30, size=230, c='lime')], tr='cut'))
S.append(grid(31, 'gold', [
    cut('c10_cup.png', 31, kw='thành công', y=0.34, w=440, bob=True),
    wd('CHỈ NHÌN THẤY NGƯỜI MUA ĐẤT THÀNH CÔNG', 31, y=0.66, size=110, box=['THÀNH', 'CÔNG']),
]))
S.append(photo(31, 'p08_dat_bo_hoang.jpg', kw='quên mất', dim=0.35, tr='slide', el=[
    wd('MÀ QUÊN MẤT', 31, y=0.18, size=110, c='white'),
    wd('MUA NHẦM VỊ TRÍ', 31, kw='nhầm', y=0.36, size=110, c='red'),
    wd('VƯỚNG PHÁP LÝ', 31, kw='pháp lý', y=0.5, size=110, c='red'),
    wd('GIỮ HÀNG CHỤC NĂM KHÔNG LÊN', 31, kw='giữ đất', y=0.64, size=100, c='red'),
]))
S.append(grid(32, 'purple', [
    cut('c05_guong_chieu_hau.png', 32, y=0.32, w=520),
    wd('NHÌN NGƯỜI CHIẾN THẮNG SAU 30 NĂM', 32, y=0.62, size=110, box=['CHIẾN', 'THẮNG']),
    wd('TƯỞNG CƠ HỘI DỄ NHẬN RA', 32, kw='dễ', y=0.8, size=90, c='gray'),
]))
S.append(grid(33, 'purple', [
    cut('c06_qua_cau_pha_le.png', 33, y=0.19, w=290),
    wd('KHÔNG AI BIẾT CHẮC', 33, y=0.42, size=110, c='white'),
    wd('TRUNG TÂM KINH TẾ Ở ĐÂU?', 33, kw='trung tâm', y=0.54, size=96, c='yellow'),
    wd('TUYẾN ĐƯỜNG NÀO SẼ XÂY?', 33, kw='tuyến đường', y=0.66, size=96, c='yellow'),
    wd('VÙNG ĐẤT NÀO BỊ BỎ QUÊN?', 33, kw='bỏ quên', y=0.78, size=96, c='yellow'),
]))
S.append(grid(34, 'blue', [
    dict(type='article', at=34, y=0.3, w=960, title='Luật Đất đai 1993: mở rộng quyền chuyển nhượng, thừa kế, cho thuê, thế chấp quyền sử dụng đất',
         source='Luật Đất đai năm 1993', body=[]),
    cut('c04_so_do.png', 34, kw='thế chấp', y=0.66, w=360),
]))
S.append(grid(35, 'blue', [
    wd('THỊ TRƯỜNG ĐẤT ĐANG HÌNH THÀNH', 35, y=0.4, size=112, c='white'),
    wd('QUY ĐỊNH CÒN THAY ĐỔI', 35, kw='quy định', y=0.56, size=120, box=['THAY', 'ĐỔI']),
]))
S.append(grid(36, 'blue', [
    cut('c04_so_do.png', 36, y=0.32, w=440, bob=True),
    wd('ĐẤT PHÁP LÝ RÕ RÀNG KHÔNG DỄ TÌM', 36, y=0.64, size=116, box=['PHÁP', 'LÝ']),
]))
# 37–43: giả định ai cũng biết
S.append(grid(37, 'red', [big('MỘT GIẢ ĐỊNH KHÁC', 37, size=160, c='lime')], tr='cut'))
S.append(grid(38, 'red', [
    cut('c06_qua_cau_pha_le.png', 38, y=0.3, w=440),
    wd('GIẢ SỬ AI CŨNG BIẾT', 38, y=0.56, size=120, c='white'),
    wd('ĐẤT SẼ TĂNG GIÁ MẠNH', 38, kw='tăng giá', y=0.7, size=112, box=['TĂNG', 'GIÁ']),
]))
S.append(grid(39, 'red', [
    cut('c03_xap_tien_cu.png', 39, kw='có tiền', x=0.24, y=0.2, w=300),
    lab('CÓ TIỀN: MUA NGAY', 39, 0.66, 0.2, kw='có tiền', size=58, maxw=560),
    cut('c11_hop_dong_vay.png', 39, kw='vay', x=0.24, y=0.44, w=280),
    lab('CHƯA CÓ: VAY NGÂN HÀNG', 39, 0.66, 0.44, kw='vay', size=58, maxw=560, c='yellow'),
    cut('c15_cua_hang.png', 39, kw='bán cửa hàng', x=0.24, y=0.68, w=300),
    lab('BÁN CỬA HÀNG MUA ĐẤT', 39, 0.66, 0.68, kw='bán cửa hàng', size=58, maxw=560, c='red'),
]))
S.append(grid(40, 'red', [wd('ĐIỀU GÌ SẼ XẢY RA?', 40, size=170, hl=['XẢY', 'RA?'])], tr='cut'))
S.append(grid(41, 'red', [
    cut('c18_dam_dong.png', 41, kw='hàng triệu', y=0.3, w=640),
    cut('@c10_mui_ten_tang.png', 41, kw='tăng', x=0.8, y=0.18, w=240),
    wd('GIÁ ĐẤT TĂNG NGAY', 41, y=0.58, size=140, box=['TĂNG', 'NGAY']),
    wd('ĐẤT CÓ GIỚI HẠN', 41, kw='giới hạn', y=0.74, size=96, c='gray'),
]))
S.append(grid(42, 'red', [wd('NGƯỜI ĐẾN SAU TRẢ GIÁ CAO HƠN', 42, size=140, hl=['CAO', 'HƠN'], sync=False)]))
S.append(grid(43, 'red', [
    cut('@c27_o_khoa.png', 43, y=0.32, w=420),
    wd('KHÔNG CÓ VỐN CÀNG KHÓ CÓ ĐẤT', 43, y=0.64, size=120, box=['KHÓ']),
]))
# 44–49: dòng tiền & nghịch lý
S.append(grid(44, 'teal', [
    wd('VẤN ĐỀ LỚN HƠN', 44, y=0.35, size=120, c='white'),
    big('DÒNG TIỀN', 44, kw='dòng tiền', y=0.53, size=170, c='lime'),
], tr='cut'))
S.append(grid(45, 'teal', [
    wd('THAY VÌ DÙNG VỐN ĐỂ', 45, y=0.1, size=86, c='white'),
    cut('@c16_nha_may.png', 45, kw='nhà máy', x=0.27, y=0.26, w=320),
    lab('MỞ NHÀ MÁY', 45, 0.27, 0.37, kw='nhà máy', size=56),
    cut('@c22_banh_rang.png', 45, kw='máy móc', x=0.73, y=0.26, w=300),
    lab('MÁY MÓC', 45, 0.73, 0.37, kw='máy móc', size=56),
    cut('@c21_chip.png', 45, kw='công nghệ', x=0.27, y=0.54, w=300),
    lab('CÔNG NGHỆ', 45, 0.27, 0.65, kw='công nghệ', size=56),
    cut('c15_cua_hang.png', 45, kw='kinh doanh', x=0.73, y=0.54, w=300),
    lab('KINH DOANH', 45, 0.73, 0.65, kw='kinh doanh', size=56),
]))
S.append(grid(45, 'red', [
    cut('c18_dam_dong.png', 45, y=0.32, w=600),
    wd('DỒN VÀO MUA ĐI BÁN LẠI ĐẤT', 45, y=0.62, size=124, box=['MUA', 'ĐI', 'BÁN', 'LẠI']),
], kw='dồn vào', tr='slide'))
S.append(photo(46, 'p06_nha_may_90.jpg', dim=0.4, el=[
    wd('QUỐC GIA MUỐN GIÀU CẦN', 46, y=0.16, size=100, c='white'),
    wd('NHIỀU HÀNG HÓA HƠN', 46, kw='hàng hóa', y=0.32, size=104, c='yellow'),
    wd('NHIỀU DỊCH VỤ HƠN', 46, kw='dịch vụ', y=0.44, size=104, c='yellow'),
    wd('NĂNG SUẤT CAO HƠN', 46, kw='năng suất', y=0.56, size=104, c='yellow'),
    wd('THU NHẬP CAO HƠN', 46, kw='thu nhập', y=0.68, size=104, c='yellow'),
]))
S.append(grid(47, 'gold', [
    cut('c02_manh_dat.png', 47, x=0.27, y=0.32, w=400),
    lab('GIÁ TĂNG HÀNG TRĂM LẦN', 47, 0.27, 0.46, kw='hàng trăm', size=52, maxw=440, c='lime'),
    cut('@c16_nha_may.png', 47, kw='bản thân', x=0.73, y=0.32, w=360),
    lab('SẢN LƯỢNG KHÔNG TĂNG THEO', 47, 0.73, 0.46, kw='không tự', size=52, maxw=440, c='red'),
]))
S.append(grid(48, 'red', [big('NGHỊCH LÝ', 48, size=240, c='red')], tr='cut'))
S.append(grid(49, 'purple', [
    cut('c07_nha_pho.png', 49, y=0.28, w=250),
    wd('NHIỀU NGƯỜI GIÀU NHỜ BẤT ĐỘNG SẢN', 49, y=0.66, size=112, box=['BẤT', 'ĐỘNG', 'SẢN']),
]))
S.append(grid(49, 'purple', [
    wd('NHƯNG CẢ NỀN KINH TẾ', 49, y=0.4, size=120, c='white'),
    wd('CHƯA CHẮC GIÀU LÊN TƯƠNG ỨNG', 49, kw='toàn bộ', y=0.56, size=112, strike=['GIÀU']),
], kw='không đồng nghĩa', tr='slide'))
# 50–54: câu hỏi đúng
S.append(grid(50, 'blue', [
    wd('CÂU HỎI ĐÁNG NGHĨ NHẤT', 50, y=0.3, size=110, c='yellow'),
    wd('KHÔNG PHẢI VÌ SAO BỐ MẸ KHÔNG MUA ĐẤT', 50, kw='không phải', y=0.5, size=104, strike=['MUA', 'ĐẤT']),
]))
S.append(grid(51, 'blue', [
    cut('c05_guong_chieu_hau.png', 51, y=0.3, w=460),
    wd('MÀ LÀ VÌ SAO TA PHÁN XÉT QUÁ KHỨ', 51, y=0.58, size=110, c='white'),
    wd('BẰNG KẾT QUẢ 30 NĂM SAU', 51, kw='kết quả', y=0.74, size=110, box=['30', 'NĂM', 'SAU']),
]))
S.append(photo(52, 'p04_gia_dinh_xe_may.jpg', dim=0.3, el=[
    wd('HỌ CẦN NÓ ĐỂ THAY ĐỔI CUỘC SỐNG', 52, y=0.3, size=110, box=['THAY', 'ĐỔI']),
    wd('NGAY LÚC ĐÓ', 52, kw='ngay', y=0.46, size=120, c='yellow'),
]))
S.append(photo(53, 'p09_bo_me_xua.jpg', dim=0.4, el=[
    wd('NHỜ CHIẾC XE ẤY', 53, y=0.2, size=104, c='white'),
    wd('CÔNG VIỆC THUẬN TIỆN HƠN', 53, kw='thuận tiện', y=0.34, size=100, c='lime'),
    wd('KIẾM NHIỀU TIỀN HƠN', 53, kw='kiếm', y=0.48, size=100, c='lime'),
    wd('NUÔI CON TỐT HƠN', 53, kw='nuôi', y=0.62, size=100, c='lime'),
]))
S.append(photo(54, 'p03_do_thi_nay.jpg', dim=0.35, el=[
    wd('MẢNH ĐẤT NGÀY XƯA', 54, y=0.2, size=104, c='white'),
    big('HÀNG TỶ ĐỒNG HÔM NAY', 54, kw='hàng tỷ', y=0.34, size=120, c='yellow'),
    wd('CŨNG KHÔNG CHẮC THÀNH CÔNG NẾU KHÔNG BIẾT TRƯỚC', 54, kw='cũng không', y=0.54, size=96, box=['KHÔNG', 'CHẮC']),
]))
# 55–60: hiện tại
S.append(grid(55, 'green', [big('QUAY LẠI HIỆN TẠI', 55, size=170, c='lime')], tr='cut'))
S.append(grid(56, 'green', [
    cut('c03_xap_tien_cu.png', 56, y=0.32, w=560),
    big('50 TRIỆU HÔM NAY', 56, kw='50', y=0.6, size=150, c='lime', count=True),
    wd('BẠN SẼ DÙNG THẾ NÀO?', 56, kw='sử dụng', y=0.76, size=110, c='white'),
]))
S.append(grid(57, 'green', [
    cut('@c07_thoi_vang.png', 57, kw='vàng', x=0.27, y=0.16, w=240),
    lab('MUA VÀNG', 57, 0.27, 0.25, kw='vàng', size=54, c='yellow'),
    cut('c16_heo_dat.png', 57, kw='tiết kiệm', x=0.73, y=0.16, w=230),
    lab('GỬI TIẾT KIỆM', 57, 0.73, 0.25, kw='tiết kiệm', size=54, c='yellow'),
    cut('c17_bieu_do_tang.png', 57, kw='chứng khoán', x=0.27, y=0.41, w=230),
    lab('CHỨNG KHOÁN', 57, 0.27, 0.5, kw='chứng khoán', size=54, c='yellow'),
    cut('c13_chong_sach.png', 57, kw='kỹ năng', x=0.73, y=0.41, w=230),
    lab('HỌC KỸ NĂNG', 57, 0.73, 0.5, kw='kỹ năng', size=54, c='yellow'),
    cut('c12_bong_den.png', 57, kw='khởi nghiệp', x=0.27, y=0.66, w=200),
    lab('KHỞI NGHIỆP', 57, 0.27, 0.8, kw='khởi nghiệp', size=54, c='yellow'),
    cut('c14_cay_tien.png', 57, kw='tích lũy', x=0.73, y=0.66, w=230),
    lab('TÍCH LŨY', 57, 0.73, 0.8, kw='tích lũy', size=54, c='yellow'),
]))
S.append(photo(58, 'p11_cha_con_hoang_hon.jpg', dim=0.3, el=[
    big('30 NĂM NỮA', 58, kw='30', y=0.3, size=170, c='yellow'),
    wd('CON CHÁU CŨNG SẼ HỎI', 58, kw='con cháu', y=0.46, size=116, c='white'),
]))
S.append(grid(59, 'gold', [wd('SAO NGÀY ẤY BỐ MẸ KHÔNG NHẬN RA SỚM HƠN?', 59, size=140, hl=['SỚM', 'HƠN?'])], tr='cut'))
S.append(photo(60, 'p10_gia_dinh_nay.jpg', dim=0.4, el=[
    wd('TÀI SẢN TA BỎ QUA HÔM NAY', 60, y=0.28, size=112, c='white'),
    wd('THẾ HỆ SAU KHAO KHÁT SỞ HỮU', 60, kw='thế hệ', y=0.44, size=112, box=['KHAO', 'KHÁT']),
    wd('CHIA SẺ GÓC NHÌN – KHÔNG PHẢI KHUYẾN NGHỊ ĐẦU TƯ', 60, y=0.82, size=52, c='gray', sync=False, dt=3.0),
]))

if __name__ == '__main__':
    tts = json.load(open(sys.argv[1], encoding='utf-8'))
    spec = {k: tts[k] for k in ('texts', 'sents', 'voice_urls', 'pauses')}
    spec.update(scenes=S, tint='gold', music_db=-33,
                thumb=dict(lines=[dict(t='NĂM 1996: 50 TRIỆU', c='white', size=110),
                                  dict(t='MUA ĐẤT HAY HONDA DREAM?', c='lime', size=110),
                                  dict(t='BẠN CHỌN GÌ?', c='yellow', size=130)],
                           img=J + 'p09_bo_me_xua.jpg', chip='Tư Duy Tài Chính'))
    if len(sys.argv) > 2:
        old = json.load(open(sys.argv[2], encoding='utf-8'))
        if old.get('wt'):
            spec['wt'] = old['wt']
    print(json.dumps(spec, ensure_ascii=False))
