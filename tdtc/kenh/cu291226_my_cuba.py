#!/usr/bin/env python3
"""cu291226 – "Mỹ tấn công Cuba ở nửa kia bán cầu: tại sao người dân Việt Nam vẫn có thể phải chịu ảnh hưởng?"
Kịch bản của chủ, đọc nguyên văn (bỏ dòng tiêu đề). Máy collage mới (29/12/2026).
Bản 2 (chủ 29/12 13:35: "tiếng với chữ khớp nhau thêm; hình hoạ kèm lời nói nhiều hơn, chi tiết hơn"):
  - chữ trên màn hiện đúng lúc từ được đọc (spec 'wt' từ tdtc/editor/align.py)
  - mỗi câu dài chia 2–4 nhịp hình theo từ khoá 'kw' (cảnh con / vật bay vào đúng lúc đọc tới).
  python3 cu291226_my_cuba.py tts.json > tdtc/spec/cu291226.json ; SPEC_JSON=… python3 tdtc/editor/align.py
"""
import json, math, sys

W, H = 1080, 1920
J = 'cp/cu291226/'


def ll2px(lat, lon, z):
    n = 256 * 2 ** z
    x = (lon + 180) / 360 * n
    s = math.sin(math.radians(lat))
    y = (0.5 - math.log((1 + s) / (1 - s)) / (4 * math.pi)) * n
    return x, y


def scr(lat, lon, clat, clon, z):
    cx, cy = ll2px(clat, clon, z)
    x, y = ll2px(lat, lon, z)
    n = 256 * 2 ** z
    dx = x - cx
    if dx > n / 2:
        dx -= n
    if dx < -n / 2:
        dx += n
    return round((W / 2 + dx) / W, 3), round((H / 2 + y - cy) / H, 3)


CUBA = (21.6, -79.4)
HAVANA = (23.1, -82.4)
HANOI = (21.0, 105.8)
MOSCOW = (55.75, 37.6)
BEIJING = (39.9, 116.4)
WASH = (38.9, -77.0)
HORMUZ = (26.6, 56.4)
DARK = [4, 10, 28]


def arc(a, b, c, view, **kw):
    x1, y1 = scr(*a, *view)
    x2, y2 = scr(*b, *view)
    return dict(type='arc', x1=x1, y1=y1, x2=x2, y2=y2, c=c, **kw)


def wd(t, at, **kw):
    return dict(type='words', text=t, at=at, **kw)


def big(t, at, **kw):
    return dict(type='big', text=t, at=at, **kw)


def lab(t, at, x, y, **kw):  # nhãn nhỏ trên bản đồ
    return dict(type='big', text=t, at=at, x=x, y=y, size=kw.pop('size', 60), c=kw.pop('c', 'white'), shake=False, anim='pop', **kw)


def cut(src, at, **kw):
    return dict(type='cut', src=J + src, at=at, **kw)


def card(src, at, **kw):
    return dict(type='card', src=J + src, at=at, **kw)


def vcard(src, at, **kw):
    return dict(type='vcard', src=J + src, at=at, w=kw.pop('w', 860), **kw)


def photo(at, src, **kw):
    return dict(at=at, bg='photo', src=J + src, **kw)


S = []
# ---------- 0: mở – bản đồ thế giới tối, Cuba ↔ Việt Nam nửa vòng Trái Đất
V0 = (18, -168, 3.0)
S.append(dict(at=0, bg='sat', lat=V0[0], lon=V0[1], z0=3.12, z1=V0[2], zoom_dur=2.2, overlay=DARK, overlay_a=0.42, tint='blue', el=[
    big('NẾU MỸ TẤN CÔNG CUBA', None, dt=-0.3, y=0.13, size=120, c='white'),
    big('VIỆT NAM CÓ BỊ ẢNH HƯỞNG?', None, dt=0.6, y=0.255, size=96, c='lime', shake=False),
    lab('CUBA', 0, 0.86, 0.53, kw='Cuba'),
    lab('VIỆT NAM', 0, 0.17, 0.54, kw='Việt Nam', c='yellow'),
    arc(HAVANA, HANOI, 'red', V0, bend=0.3, at=0, kw='quốc đảo', dur=1.4, lw=9),
    lab('NỬA VÒNG TRÁI ĐẤT', 0, 0.5, 0.36, kw='nửa vòng', size=64, c='yellow'),
]))
# ---------- 1: không tiếng bom
S.append(photo(1, 'p02_bua_com.jpg', dim=0.35, el=[
    wd('KHÔNG NGHE TIẾNG BOM', 1, y=0.36, size=120, box=['BOM']),
    wd('KHÔNG SƠ TÁN', 1, y=0.5, size=120, box=['SƠ', 'TÁN']),
    wd('CHẲNG LIÊN QUAN TRỰC TIẾP', 1, y=0.64, size=96, c='gray'),
]))
# ---------- 2: thế nhưng – xăng, vận chuyển, thực phẩm (3 nhịp)
S.append(dict(at=2, bg='grid', tint='red', el=[
    wd('THẾ NHƯNG…', 2, y=0.16, size=110, c='yellow'),
    cut('c10_mui_ten_tang.png', 2, kw='leo thang', x=0.5, y=0.33, w=300),
    wd('CĂNG THẲNG LEO THANG', 2, y=0.46, size=100, hl=['LEO', 'THANG']),
]))
S.append(dict(at=2, kw='giá xăng', bg='grid', tint='red', tr='cut', el=[
    cut('c03_voi_xang.png', 2, kw='giá xăng', x=0.26, y=0.28, w=380),
    lab('GIÁ XĂNG', 2, 0.26, 0.43, kw='giá xăng', c='yellow', size=64),
    cut('c04_xe_tai.png', 2, kw='vận chuyển', x=0.74, y=0.28, w=420),
    lab('VẬN CHUYỂN', 2, 0.74, 0.43, kw='vận chuyển', c='yellow', size=64),
    cut('c08_gio_hang.png', 2, kw='thực phẩm', x=0.5, y=0.63, w=440),
    wd('THỰC PHẨM & HÀNG THIẾT YẾU', 2, y=0.84, size=86, hl=['THIẾT', 'YẾU']),
]))
# ---------- 3–4: câu hỏi
S.append(dict(at=3, bg='grid', tint='blue', el=[
    cut('c09_qua_dia_cau.png', 3, y=0.3, w=560, bob=True),
    wd('CHIẾN SỰ BÊN KIA BÁN CẦU', 3, y=0.6, size=110),
    cut('c06_xap_do_la.png', 3, kw='túi tiền', x=0.5, y=0.78, w=380),
]))
S.append(dict(at=4, bg='grid', tint='blue', tr='cut', el=[
    wd('ẢNH HƯỞNG THỰC SỰ LỚN ĐẾN ĐÂU?', 4, size=150, hl=['ĐÂU?']),
]))
# ---------- 5–7: thế giới kết nối
S.append(photo(5, 'p09_ban_do_the_gioi.jpg', dim=0.3, overlay='blue', overlay_a=0.2, el=[
    wd('KHOẢNG CÁCH ĐỊA LÝ', 5, y=0.38, size=124),
    wd('KHÔNG CÒN QUYẾT ĐỊNH', 5, y=0.555, size=124, box=['KHÔNG', 'CÒN']),
]))
S.append(dict(at=6, bg='grid', tint='blue', el=[
    wd('CÁC QUỐC GIA KẾT NỐI QUA', 6, y=0.13, size=90, c='white'),
    cut('c05_tau_container.png', 6, kw='thương mại', x=0.28, y=0.32, w=440),
    lab('THƯƠNG MẠI', 6, 0.28, 0.43, kw='thương mại', size=58),
    cut('c02_thung_dau.png', 6, kw='năng lượng', x=0.74, y=0.3, w=220),
    lab('NĂNG LƯỢNG', 6, 0.74, 0.43, kw='năng lượng', size=58, c='yellow'),
    cut('c23_ngan_hang.png', 6, kw='tài chính', x=0.28, y=0.62, w=340),
    lab('TÀI CHÍNH', 6, 0.28, 0.74, kw='tài chính', size=58),
    cut('c15_may_bay_hang.png', 6, kw='vận tải', x=0.74, y=0.63, w=420),
    lab('VẬN TẢI', 6, 0.74, 0.74, kw='vận tải', size=58, c='yellow'),
]))
S.append(photo(7, 'p05_tau_dau.jpg', dim=0.35, el=[
    wd('MỘT BIẾN ĐỘNG LỚN', 7, y=0.34, size=120),
    cut('c12_chuoi_xich.png', 7, kw='truyền', y=0.5, w=760),
    wd('LAN XA HÀNG NGHÌN KILOMET', 7, y=0.66, size=104, box=['HÀNG', 'NGHÌN']),
]))
# ---------- 8–13: yếu tố 1 – năng lượng
S.append(dict(at=8, bg='grid', tint='gold', el=[
    big('01', 8, y=0.24, size=240),
    wd('MỸ VÀ CUBA ĐỐI ĐẦU', 8, y=0.42, size=110, hl=['ĐỐI', 'ĐẦU']),
]))
S.append(dict(at=8, kw='không phải là', bg='grid', tint='gold', tr='cut', el=[
    wd('KHÔNG PHẢI BẢN THÂN CUBA', 8, y=0.3, size=96, strike=['CUBA']),
    cut('c14_tau_chien.png', 8, kw='lan rộng', y=0.48, w=760, anim='left'),
    wd('XUNG ĐỘT LAN RỘNG', 8, y=0.62, size=110, hl=['LAN', 'RỘNG']),
    wd('THỊ TRƯỜNG NĂNG LƯỢNG', 8, y=0.76, size=110, box=['NĂNG', 'LƯỢNG']),
]))
S.append(dict(at=9, bg='grid', tint='gold', el=[
    cut('c02_thung_dau.png', 9, y=0.36, w=520, bob=True),
    wd('CUBA KHÔNG PHẢI NGUỒN CUNG DẦU LỚN', 9, y=0.72, size=112, strike=['LỚN']),
]))
VC = (CUBA[0], CUBA[1], 6.6)
S.append(dict(at=10, bg='sat', lat=VC[0], lon=VC[1], z0=4.6, z1=VC[2], zoom_dur=2.4, outline='https://raw.githubusercontent.com/johan/world.geo.json/master/countries/CUB.geo.json', overlay='red', overlay_a=0.18, el=[
    big('CUBA', 10, y=0.2, size=180, c='white', shake=False),
    wd('CHỈ GIỚI HẠN TRÊN HÒN ĐẢO', 10, y=0.74, size=104, box=['HÒN', 'ĐẢO']),
    wd('GIÁ DẦU CHƯA CÓ LÝ DO BIẾN ĐỘNG MẠNH', 10, y=0.86, size=70, c='yellow'),
]))
V11 = (35, -25, 3.2)
S.append(dict(at=11, bg='sat', lat=V11[0], lon=V11[1], z0=3.0, z1=V11[2], zoom_dur=1.8, overlay=[30, 4, 8], overlay_a=0.42, el=[
    big('NGA · TRUNG QUỐC CAN DỰ?', 11, y=0.14, size=104, c='white', shake=False),
    lab('CUBA', 11, 0.17, 0.58),
    lab('NGA', 11, 0.86, 0.36, kw='Nga'),
    arc(MOSCOW, HAVANA, 'red', V11, bend=0.18, at=11, kw='Nga', dur=1.0, lw=8),
    arc(BEIJING, HAVANA, 'yellow', V11, bend=0.3, at=11, kw='Trung Quốc', dur=1.2, lw=8),
    wd('RỦI RO ĐỊA CHÍNH TRỊ LAN RỘNG', 11, y=0.84, size=96, hl=['LAN', 'RỘNG']),
]))
S.append(photo(12, 'p15_loc_dau.jpg', dim=0.3, overlay='gold', overlay_a=0.12, el=[
    cut('c17_tau_dau.png', 12, kw='dầu mỏ', x=0.5, y=0.3, w=700),
    wd('DẦU MỎ VẬN TẢI TÀI CHÍNH', 12, y=0.5, size=116, hl=['DẦU', 'MỎ']),
    wd('SẼ PHẢN ỨNG', 12, y=0.64, size=120, box=['PHẢN', 'ỨNG']),
]))
S.append(dict(at=13, bg='grid', tint='red', tr='cut', el=[
    wd('ĐÂY LÀ LÚC', 13, y=0.38, size=120),
    big('VIỆT NAM', 13, kw='Việt Nam', y=0.52, size=170, c='red'),
    wd('BẮT ĐẦU CHỊU ẢNH HƯỞNG', 13, y=0.66, size=100),
]))
# ---------- 14–23: chuỗi chi phí
S.append(dict(at=14, bg='black', el=[
    vcard('p04_cang_container.jpg', 14, y=0.36, w=780, anim='up'),
    big('ĐỘ MỞ THƯƠNG MẠI LỚN', 14, kw='độ mở', y=0.77, size=84, c='white', shake=False),
    big('PHỤ THUỘC NĂNG LƯỢNG NHẬP KHẨU', 14, kw='phụ thuộc', y=0.88, size=74, c='yellow', shake=False),
]))
S.append(dict(at=15, bg='grid', tint='gold', el=[
    cut('c02_thung_dau.png', 15, x=0.34, y=0.36, w=440),
    cut('c10_mui_ten_tang.png', 15, kw='tăng', x=0.72, y=0.28, w=300),
    wd('GIÁ DẦU TĂNG', 15, y=0.62, size=130, box=['TĂNG']),
    wd('CHI PHÍ NHẬP KHẨU TĂNG THEO', 15, y=0.76, size=96, hl=['TĂNG', 'THEO']),
]))
S.append(dict(at=16, bg='grid', tint='gold', el=[
    wd('CÁC DOANH NGHIỆP', 16, y=0.12, size=96, c='white'),
    cut('c04_xe_tai.png', 16, kw='vận tải', x=0.27, y=0.26, w=360),
    lab('VẬN TẢI', 16, 0.27, 0.36, kw='vận tải', size=56),
    cut('c16_nha_may.png', 16, kw='sản xuất', x=0.73, y=0.26, w=340),
    lab('SẢN XUẤT', 16, 0.73, 0.36, kw='sản xuất', size=56),
    cut('c20_kien_hang.png', 16, kw='logistics', x=0.27, y=0.5, w=300),
    lab('LOGISTICS', 16, 0.27, 0.61, kw='logistics', size=56),
    cut('c15_may_bay_hang.png', 16, kw='hàng không', x=0.73, y=0.51, w=400),
    lab('HÀNG KHÔNG', 16, 0.73, 0.61, kw='hàng không', size=56),
    wd('CHI PHÍ ĐẦU VÀO CAO HƠN', 16, kw='chi phí', y=0.78, size=110, box=['CAO', 'HƠN']),
]))
S.append(photo(17, 'p03_cay_xang.jpg', punch=True, dim=0.25, overlay='gold', overlay_a=0.18, el=[
    wd('VÍ DỤ RẤT GẦN GŨI', 17, y=0.2, size=100, c='white'),
    big('GIÁ XĂNG', 17, kw='giá xăng', y=0.45, size=230, c='yellow'),
]))
S.append(dict(at=18, bg='grid', tint='gold', el=[
    cut('c17_tau_dau.png', 18, kw='dầu thô', y=0.26, w=640, anim='left'),
    wd('DẦU THÔ TĂNG', 18, y=0.4, size=110, hl=['TĂNG']),
    cut('c03_voi_xang.png', 18, kw='nhiên liệu', y=0.56, w=380),
    wd('GIÁ NHIÊN LIỆU CHỊU ÁP LỰC', 18, y=0.76, size=100, box=['ÁP', 'LỰC']),
]))
S.append(photo(19, 'p12_do_xang.jpg', dim=0.4, el=[
    wd('CHI NHIỀU TIỀN HƠN CHO ĐI LẠI', 19, y=0.3, size=110, hl=['NHIỀU', 'TIỀN', 'HƠN']),
    cut('c31_o_to.png', 19, kw='ô tô', x=0.27, y=0.58, w=420),
    lab('Ô TÔ', 19, 0.27, 0.68, kw='ô tô', size=70, c='yellow'),
    cut('c11_xe_may.png', 19, kw='xe máy', x=0.76, y=0.57, w=330),
    lab('XE MÁY', 19, 0.76, 0.68, kw='xe máy', size=70, c='yellow'),
]))
S.append(dict(at=20, bg='grid', tint='gold', tr='cut', el=[
    cut('c04_xe_tai.png', 20, y=0.36, w=720, anim='right'),
    wd('DOANH NGHIỆP VẬN TẢI TĂNG CHI PHÍ', 20, y=0.68, size=110, box=['TĂNG']),
]))
S.append(dict(at=21, bg='grid', tint='red', el=[
    wd('ĐỂ BÙ ĐẮP CHI PHÍ', 21, y=0.16, size=96, c='gray'),
    wd('GIÁ CƯỚC', 21, kw='giá cước', y=0.34, size=150, c='white'),
    cut('c20_kien_hang.png', 21, kw='giá cước', x=0.32, y=0.73, w=300),
    wd('GIÁ HÀNG HÓA', 21, kw='giá hàng', y=0.52, size=150, c='yellow'),
    cut('c10_mui_ten_tang.png', 21, kw='giá hàng', x=0.68, y=0.72, w=300),
]))
S.append(photo(22, 'p16_sieu_thi.jpg', dim=0.3, el=[
    cut('c24_hoa_don.png', 22, kw='chi tiêu', x=0.78, y=0.6, w=300),
    wd('NGƯỜI TIÊU DÙNG CẢM NHẬN CUỐI CÙNG', 22, y=0.36, size=112, box=['CUỐI', 'CÙNG']),
]))
S.append(photo(23, 'p08_xe_tai_nong_san.jpg', dim=0.3, el=[
    wd('XE GIAO HÀNG ĐẮT HƠN', 23, y=0.3, size=100),
]))
S.append(photo(23, 'p06_cho_rau.jpg', kw='nông sản', dim=0.3, tr='slide', el=[
    wd('VẬN CHUYỂN NÔNG SẢN TỐN KÉM', 23, y=0.3, size=100, hl=['TỐN', 'KÉM']),
]))
S.append(photo(23, 'p07_nha_may.jpg', kw='nguyên liệu', dim=0.35, tr='slide', el=[
    wd('NGUYÊN LIỆU NHÀ MÁY TĂNG', 23, y=0.3, size=100),
    big('MẶT BẰNG GIÁ LÊN CAO', 23, kw='mặt bằng', y=0.6, size=110, c='red'),
]))
# ---------- 24–26: điều kiện
S.append(dict(at=24, bg='grid', tint='blue', tr='cut', el=[
    wd('NHƯNG ĐÂY LÀ TÁC ĐỘNG CÓ ĐIỀU KIỆN', 24, size=140, box=['ĐIỀU', 'KIỆN']),
]))
VH = (HORMUZ[0], HORMUZ[1], 7.4)
S.append(dict(at=25, bg='sat', lat=VH[0], lon=VH[1], z0=5.2, z1=VH[2], zoom_dur=2.2, overlay='blue', overlay_a=0.2, el=[
    wd('CUBA KHÔNG NẰM TRÊN TUYẾN DẦU CHỦ CHỐT', 25, y=0.8, size=94, hl=['KHÔNG']),
    big('EO BIỂN HORMUZ', 25, kw='Hormuz', y=0.16, size=130, c='white', shake=False),
    cut('c17_tau_dau.png', 25, kw='Hormuz', y=0.5, w=520),
]))
S.append(dict(at=26, bg='grid', tint='blue', el=[
    cut('c03_voi_xang.png', 26, y=0.34, w=460),
    wd('GIÁ XĂNG KHÔNG CHẮC CHẮN TĂNG MẠNH', 26, y=0.7, size=122, strike=['CHẮC', 'CHẮN']),
]))
# ---------- 27–35: yếu tố 2 – tỷ giá, USD, vàng
S.append(dict(at=27, bg='grid', tint='green', el=[
    big('02', 27, y=0.3, size=260),
    wd('TỶ GIÁ & ĐỒNG USD', 27, y=0.56, size=150, box=['USD']),
]))
S.append(dict(at=28, bg='grid', tint='green', el=[
    wd('BẤT ỔN ĐỊA CHÍNH TRỊ', 28, y=0.16, size=100, c='red'),
    cut('c30_khien.png', 28, kw='trú ẩn', y=0.36, w=340),
    wd('NƠI TRÚ ẨN', 28, y=0.54, size=140, hl=['TRÚ', 'ẨN']),
    cut('c06_xap_do_la.png', 28, kw='đồng USD', x=0.3, y=0.7, w=340),
    lab('ĐỒNG USD', 28, 0.3, 0.8, kw='đồng USD', size=60, c='yellow'),
    cut('c07_thoi_vang.png', 28, kw='vàng', x=0.72, y=0.7, w=320),
    lab('VÀNG', 28, 0.72, 0.8, kw='vàng', size=60, c='yellow'),
]))
S.append(dict(at=29, bg='grid', tint='green', el=[
    wd('NẾU NHU CẦU USD TĂNG', 29, y=0.14, size=96, c='white'),
    cut('c06_xap_do_la.png', 29, kw='USD', x=0.32, y=0.34, w=420),
    cut('c10_mui_ten_tang.png', 29, kw='tăng', x=0.74, y=0.3, w=260),
    cut('c19_bieu_do_giam.png', 29, kw='mất giá', x=0.5, y=0.56, w=400),
    wd('USD TĂNG TIỀN KHÁC MẤT GIÁ', 29, y=0.78, size=120, box=['MẤT', 'GIÁ']),
]))
S.append(photo(30, 'p10_quay_doi_tien.jpg', dim=0.35, overlay='green', overlay_a=0.15, el=[
    big('USD/VND', 30, kw='tỷ giá', y=0.24, size=220, c='yellow'),
]))
S.append(dict(at=30, kw='máy móc', bg='grid', tint='green', tr='cut', el=[
    wd('VIỆT NAM NHẬP KHẨU LƯỢNG LỚN', 30, y=0.13, size=86, hl=['NHẬP', 'KHẨU']),
    cut('c22_banh_rang.png', 30, kw='máy móc', x=0.27, y=0.3, w=320),
    lab('MÁY MÓC', 30, 0.27, 0.42, kw='máy móc', size=58),
    cut('c20_kien_hang.png', 30, kw='nguyên liệu', x=0.73, y=0.3, w=300),
    lab('NGUYÊN LIỆU', 30, 0.73, 0.42, kw='nguyên liệu', size=58),
    cut('c21_chip.png', 30, kw='linh kiện', x=0.27, y=0.6, w=300),
    lab('LINH KIỆN', 30, 0.27, 0.72, kw='linh kiện', size=58),
    cut('c02_thung_dau.png', 30, kw='nhiên liệu', x=0.73, y=0.6, w=200),
    lab('NHIÊN LIỆU', 30, 0.73, 0.72, kw='nhiên liệu', size=58),
]))
S.append(dict(at=31, bg='grid', tint='green', el=[
    wd('KHI USD TĂNG GIÁ SO VỚI VND', 31, y=0.16, size=96, c='white'),
    cut('c06_xap_do_la.png', 31, kw='USD', x=0.5, y=0.32, w=460),
    wd('DOANH NGHIỆP NHẬP KHẨU', 31, kw='doanh nghiệp', y=0.5, size=100, c='yellow'),
    wd('TỐN NHIỀU TIỀN ĐỒNG HƠN', 31, kw='nhiều tiền', y=0.66, size=118, box=['TIỀN', 'ĐỒNG']),
    cut('c20_kien_hang.png', 31, kw='lượng hàng', x=0.5, y=0.82, w=260),
]))
S.append(dict(at=32, bg='grid', tint='red', tr='cut', el=[
    wd('CHI PHÍ SẢN XUẤT TĂNG', 32, y=0.28, size=100),
    big('LẠM PHÁT', 32, kw='lạm phát', y=0.46, size=230, c='red'),
    cut('c10_mui_ten_tang.png', 32, kw='lạm phát', y=0.66, w=320, dt=0.4),
]))
S.append(dict(at=33, bg='grid', tint='gold', el=[
    cut('c07_thoi_vang.png', 33, y=0.38, w=640, bob=True),
    wd('VÀNG CŨNG CHỊU TÁC ĐỘNG', 33, y=0.74, size=124, hl=['VÀNG']),
]))
S.append(dict(at=34, bg='grid', tint='gold', el=[
    wd('CÓ CHIẾN TRANH VÀNG CHẮC CHẮN TĂNG?', 34, size=134, strike=['CHẮC', 'CHẮN']),
]))
S.append(dict(at=35, bg='grid', tint='gold', el=[
    wd('GIÁ VÀNG CÒN PHỤ THUỘC', 35, y=0.13, size=90, c='white'),
    cut('c23_ngan_hang.png', 35, kw='lãi suất', x=0.27, y=0.3, w=290),
    lab('LÃI SUẤT MỸ', 35, 0.27, 0.41, kw='lãi suất', size=54, c='yellow'),
    cut('c06_xap_do_la.png', 35, kw='sức mạnh', x=0.73, y=0.3, w=320),
    lab('SỨC MẠNH USD', 35, 0.73, 0.41, kw='sức mạnh', size=54, c='yellow'),
    cut('c24_hoa_don.png', 35, kw='trái phiếu', x=0.27, y=0.6, w=210),
    lab('LỢI SUẤT TRÁI PHIẾU', 35, 0.27, 0.73, kw='trái phiếu', size=50, c='yellow', maxw=440),
    cut('c23_ngan_hang.png', 35, kw='ngân hàng trung ương', x=0.73, y=0.6, w=290),
    lab('NGÂN HÀNG TRUNG ƯƠNG', 35, 0.73, 0.73, kw='ngân hàng trung ương', size=50, c='yellow', maxw=440),
]))
# ---------- 36–45: yếu tố 3 – thương mại
S.append(dict(at=36, bg='grid', tint='purple', el=[
    big('03', 36, y=0.3, size=260),
    wd('THƯƠNG MẠI & XUẤT KHẨU', 36, y=0.56, size=140, box=['XUẤT', 'KHẨU']),
]))
S.append(dict(at=37, bg='black', el=[
    card('p04_cang_container.jpg', 37, y=0.36, w=900, rot=2),
    big('MỸ: THỊ TRƯỜNG XUẤT KHẨU QUAN TRỌNG NHẤT', 37, kw='quan trọng', y=0.74, size=86, c='yellow', shake=False),
]))
S.append(dict(at=38, bg='grid', tint='purple', el=[
    dict(type='article', at=38, y=0.32, w=960, title='Xuất khẩu sang Hoa Kỳ 11 tháng năm 2026 đạt 179,03 tỷ USD',
         source='Số liệu hải quan · 11 tháng 2026', body=['Hoa Kỳ tiếp tục là thị trường xuất khẩu lớn nhất, chiếm 31,7% kim ngạch.']),
    big('179 TỶ USD', 38, kw='179', y=0.72, size=200, c='lime', count=True, count_dur=1.0),
]))
S.append(dict(at=39, bg='grid', tint='purple', el=[
    dict(type='bars', at=39, vals=[179000, 199.3], cols=['green', 'red'], y=0.8, h=1000, bw=380, step=1.2,
         labels=['VN – MỸ', 'VN – CUBA'], tops=['179 TỶ USD', '199,3 TRIỆU USD']),
    big('NHỎ HƠN RẤT NHIỀU', 39, kw='nhỏ hơn', y=0.1, size=96, c='white', shake=False),
]))
S.append(dict(at=40, bg='grid', tint='purple', el=[
    dict(type='article', at=40, y=0.32, w=960, title='Thương mại Việt Nam – Cuba năm 2024 đạt 199,3 triệu USD',
         source='Bộ Công Thương · năm 2024', body=['Việt Nam xuất khẩu 193,7 triệu USD, nhập khẩu 5,6 triệu USD từ Cuba.']),
    big('199,3 TRIỆU USD', 40, kw='199', y=0.72, size=150, c='yellow', count=True),
]))
S.append(dict(at=41, bg='grid', tint='green', el=[
    cut('c26_can_dia.png', 41, y=0.32, w=520),
    wd('TÁC ĐỘNG TRỰC TIẾP TƯƠNG ĐỐI HẠN CHẾ', 41, y=0.66, size=120, box=['HẠN', 'CHẾ']),
]))
S.append(dict(at=42, bg='grid', tint='red', el=[
    wd('NẾU QUAN HỆ', 42, y=0.1, size=86, c='white'),
    wd('MỸ NGA TRUNG QUỐC', 42, y=0.31, size=170, hl=['NGA'], box=['TRUNG', 'QUỐC']),
    wd('CĂNG THẲNG HƠN', 42, y=0.52, size=100, c='red'),
    cut('c12_chuoi_xich.png', 42, kw='rủi ro', y=0.68, w=700),
    wd('RỦI RO PHỨC TẠP HƠN NHIỀU', 42, y=0.84, size=86, hl=['PHỨC', 'TẠP']),
]))
S.append(dict(at=43, bg='grid', tint='red', el=[
    cut('c27_o_khoa.png', 43, kw='trừng phạt', x=0.27, y=0.2, w=260),
    lab('TRỪNG PHẠT', 43, 0.27, 0.31, kw='trừng phạt', size=54, c='red'),
    cut('c21_chip.png', 43, kw='công nghệ', x=0.73, y=0.2, w=260),
    lab('KIỂM SOÁT CÔNG NGHỆ', 43, 0.73, 0.32, kw='công nghệ', size=50, maxw=440),
    cut('c28_the_ngan_hang.png', 43, kw='thanh toán', x=0.27, y=0.48, w=300),
    lab('HẠN CHẾ THANH TOÁN', 43, 0.27, 0.6, kw='thanh toán', size=50, maxw=440),
    cut('c12_chuoi_xich.png', 43, kw='chuỗi cung ứng', x=0.73, y=0.48, w=340),
    lab('CHUỖI CUNG ỨNG', 43, 0.73, 0.59, kw='chuỗi cung ứng', size=50, c='yellow', maxw=440),
    wd('ẢNH HƯỞNG DOANH NGHIỆP VIỆT NAM', 43, kw='ảnh hưởng', y=0.8, size=96, box=['VIỆT', 'NAM']),
]))
V44 = (30, -165, 3.0)
S.append(dict(at=44, bg='sat', lat=V44[0], lon=V44[1], z0=3.1, z1=V44[2], zoom_dur=1.8, overlay=DARK, overlay_a=0.42, el=[
    big('VIỆT NAM GIỮA MỸ VÀ TRUNG QUỐC', 44, y=0.14, size=100, c='white', shake=False),
    lab('MỸ', 44, 0.9, 0.42, kw='Mỹ', c='lime', size=64),
    arc(HANOI, WASH, 'lime', V44, bend=-0.22, at=44, kw='Mỹ', dur=1.2, lw=8),
    arc(HANOI, BEIJING, 'red', V44, bend=0.4, at=44, kw='Trung Quốc', dur=0.8, lw=8),
]))
S.append(photo(45, 'p17_linh_kien.jpg', dim=0.35, overlay='red', overlay_a=0.12, el=[
    wd('ÁP LỰC MỚI', 45, kw='áp lực', y=0.32, size=130, c='red'),
    wd('XUẤT NHẬP KHẨU & THU HÚT ĐẦU TƯ', 45, y=0.48, size=104, box=['ĐẦU', 'TƯ']),
]))
# ---------- 46–52: 3 kịch bản
S.append(dict(at=46, bg='grid', tint='blue', tr='cut', el=[
    wd('VẬY ẢNH HƯỞNG ĐẾN MỨC NÀO?', 46, size=160, hl=['MỨC', 'NÀO?']),
]))
S.append(dict(at=47, bg='grid', tint='green', el=[
    big('KỊCH BẢN 1', 47, y=0.28, size=150, c='lime'),
    wd('CHỈ TẠI CUBA', 47, y=0.46, size=130),
    wd('TÁC ĐỘNG THẤP', 47, y=0.6, size=130, box=['THẤP']),
]))
S.append(dict(at=48, bg='grid', tint='green', el=[
    cut('c26_can_dia.png', 48, y=0.32, w=480),
    wd('THƯƠNG MẠI SONG PHƯƠNG KHÔNG ĐỦ LỚN ĐỂ GÂY SỐC', 48, y=0.66, size=112, hl=['KHÔNG', 'ĐỦ', 'LỚN']),
]))
S.append(dict(at=49, bg='grid', tint='gold', el=[
    big('KỊCH BẢN 2', 49, y=0.24, size=150, c='yellow'),
    cut('c29_dong_ho_cat.png', 49, kw='kéo dài', y=0.42, w=230),
    wd('KÉO DÀI TÁC ĐỘNG GIÁN TIẾP TĂNG', 49, y=0.7, size=120, box=['GIÁN', 'TIẾP']),
]))
S.append(dict(at=50, bg='grid', tint='gold', el=[
    wd('NGƯỜI DÂN CẢM NHẬN QUA', 50, y=0.13, size=92, c='white'),
    cut('c03_voi_xang.png', 50, kw='nhiên liệu', x=0.28, y=0.3, w=310),
    lab('NHIÊN LIỆU', 50, 0.28, 0.42, kw='nhiên liệu', size=58, c='yellow'),
    cut('c04_xe_tai.png', 50, kw='vận chuyển', x=0.72, y=0.3, w=340),
    lab('VẬN CHUYỂN', 50, 0.72, 0.42, kw='vận chuyển', size=58, c='yellow'),
    cut('c06_xap_do_la.png', 50, kw='tỷ giá', x=0.28, y=0.6, w=320),
    lab('TỶ GIÁ', 50, 0.28, 0.71, kw='tỷ giá', size=58, c='yellow'),
    cut('c08_gio_hang.png', 50, kw='hàng hóa', x=0.72, y=0.6, w=320),
    lab('GIÁ CẢ HÀNG HÓA', 50, 0.72, 0.72, kw='hàng hóa', size=58, c='yellow', maxw=440),
]))
S.append(dict(at=51, bg='grid', tint='red', el=[
    big('KỊCH BẢN 3', 51, y=0.24, size=150, c='red'),
    cut('c13_den_bao_dong.png', 51, kw='khủng hoảng', y=0.42, w=300),
    wd('KHỦNG HOẢNG GIỮA CÁC CƯỜNG QUỐC', 51, y=0.62, size=120, box=['CƯỜNG', 'QUỐC']),
    wd('ẢNH HƯỞNG NHIỀU NỀN KINH TẾ', 51, y=0.8, size=80, c='gray'),
]))
S.append(dict(at=52, bg='black', el=[
    card('p13_kho_hang.jpg', 52, y=0.32, w=880, rot=-2),
    cut('c26_can_dia.png', 52, kw='vừa có cơ hội', x=0.5, y=0.6, w=360),
    wd('CƠ HỘI & RỦI RO', 52, y=0.8, size=150, hl=['CƠ', 'HỘI'], box=['RỦI', 'RO']),
]))
# ---------- 53–55: kết
S.append(dict(at=53, bg='grid', tint='blue', el=[
    cut('c09_qua_dia_cau.png', 53, y=0.34, w=640, bob=True),
    wd('KHÔNG Ở KHOẢNG CÁCH', 53, y=0.66, size=104, strike=['KHOẢNG', 'CÁCH']),
    wd('MÀ Ở SỰ LIÊN KẾT', 53, y=0.8, size=120, box=['LIÊN', 'KẾT']),
]))
V54 = (18, -168, 3.0)
S.append(dict(at=54, bg='sat', lat=V54[0], lon=V54[1], z0=3.05, z1=V54[2], zoom_dur=1.5, overlay=DARK, overlay_a=0.45, el=[
    wd('MỘT CUỘC XUNG ĐỘT', 54, y=0.13, size=96, c='white'),
    wd('BẮT ĐẦU TỪ MỘT HÒN ĐẢO NHỎ', 54, y=0.275, size=96, hl=['HÒN', 'ĐẢO']),
    arc(HAVANA, HANOI, 'yellow', V54, bend=0.3, at=54, kw='dầu mỏ', dur=2.6, lw=9),
    lab('DẦU MỎ', 54, 0.8, 0.45, size=50, kw='dầu mỏ', c='white'),
    lab('NGÂN HÀNG', 54, 0.62, 0.37, size=50, kw='ngân hàng', c='white'),
    lab('TỶ GIÁ', 54, 0.4, 0.45, size=50, kw='tỷ giá', c='white'),
    lab('CHUỖI CUNG ỨNG', 54, 0.25, 0.37, size=50, kw='chuỗi cung ứng', c='white'),
]))
S.append(photo(54, 'p02_bua_com.jpg', kw='bàn ăn', punch=True, dim=0.3, tr='zoom', el=[
    wd('ĐẾN TẬN BÀN ĂN NHÀ BẠN', 54, kw='bàn ăn', y=0.42, size=130, box=['BÀN', 'ĂN']),
    cut('c25_bat_com.png', 54, kw='gia đình', y=0.66, w=420),
]))
S.append(photo(55, 'p01_bo_bien_khoi.jpg', dim=0.4, overlay='red', overlay_a=0.15, el=[
    wd('KHÔNG SỐNG Ở VÙNG CHIẾN SỰ', 55, y=0.32, size=110),
    wd('VẪN TRẢ MỘT PHẦN CHI PHÍ CHIẾN TRANH', 55, y=0.5, size=118, box=['CHI', 'PHÍ']),
    wd('CHIA SẺ GÓC NHÌN – KHÔNG PHẢI KHUYẾN NGHỊ ĐẦU TƯ', 55, y=0.82, size=52, c='gray', sync=False, dt=3.0),
]))

if __name__ == '__main__':
    tts = json.load(open(sys.argv[1], encoding='utf-8'))
    spec = {k: tts[k] for k in ('texts', 'sents', 'voice_urls', 'pauses')}
    spec.update(scenes=S, tint='blue', music_db=-33,
                thumb=dict(lines=[dict(t='NẾU MỸ TẤN CÔNG CUBA', c='white', size=110),
                                  dict(t='VIỆT NAM CHỊU ẢNH HƯỞNG', c='lime', size=110),
                                  dict(t='TỚI ĐÂU?', c='yellow', size=130)],
                           img=J + 'p01_bo_bien_khoi.jpg', chip='Tư Duy Tài Chính'))
    if len(sys.argv) > 2:  # giữ 'wt' đã căn
        old = json.load(open(sys.argv[2], encoding='utf-8'))
        if old.get('wt'):
            spec['wt'] = old['wt']
    print(json.dumps(spec, ensure_ascii=False))
