#!/usr/bin/env python3
"""Spec collage: Nhận định 26/12/2026 (thứ Bảy – không có phiên, bài "tuần tới") – luật/chính sách có hiệu lực 1/1/2027:
bỏ 6 giao dịch bắt buộc công chứng (Luật 04/2026/QH16), chủ xe (bỏ tem NĐ 89/2026, khí thải Mức 4 HN/HCM, TTĐB bán tải +3 điểm,
vùng phát thải thấp Hà Nội), chứng khoán tuần chốt năm (25/12 1.573,14; tuần -70,19). Mở kiểu B (lưới tím + con dấu, big "6 GIAO DỊCH")."""
import json, sys

d = json.load(open(sys.argv[1], encoding='utf-8'))
C = 'cp/nd261226/'
C24 = 'cp/nd241226/'
C23 = 'cp/nd231226/'
C22 = 'cp/nd221226/'
C21 = 'cp/nd211226/'
C20 = 'cp/nd201226/'
C14 = 'cp/nd141226/'
C9 = 'cp/nd191226/'
C8 = 'cp/nd181226/'
C7 = 'cp/nd171226/'
C6 = 'cp/nd161226/'
C2 = 'cp/nd121226/'
# ảnh mới hỏng/thiếu → ảnh cũ (điền sau khi soát lô ảnh 8pn)
MISSING = set(json.load(open(sys.argv[2]))) if len(sys.argv) > 2 else set()
FALLBACK = {'c01_con_dau': (C6, 'c05_bua_luat'), 'c02_hop_dong_but': (C24, 'c05_kinh_lup_hop_dong'),
            'c03_xe_ban_tai': (C23, 'c09_may_tinh_xu'), 'c04_chia_khoa_xe': (C6, 'c04_chum_chia_khoa'),
            'c05_ong_xa_khoi': (C8, 'c09_den_giao_thong'), 'c06_bien_cam': (C8, 'c09_den_giao_thong'),
            'c07_lich_2027': (C20, 'c09_lich_ban'), 'c08_khien_nha': (C20, 'c06_o_bao_ve'),
            'c09_dong_ho_do': (C8, 'c05_can_can'), 'c10_camera_giao_thong': (C8, 'c07_kinh_lup_bieu_do'),
            'p01_van_phong_cong_chung': (C21, 'p06_ky_hop_dong_vay'), 'p02_sang_tay_can_ho': (C6, 'p05_bat_tay_mua_nha'),
            'p03_dang_kiem': (C23, 'p06_cao_toc'), 'p04_kinh_lai': (C23, 'p06_cao_toc'),
            'p05_kiem_tra_khi_thai': (C22, 'p09_xe_container'), 'p06_ban_tai_duong': (C23, 'p06_cao_toc'),
            'p07_showroom_xe': (C6, 'p03_xem_nha'), 'p08_ho_guom_dem': (C8, 'p09_sai_gon_dem'),
            'p09_ket_xe_ha_noi': (C22, 'p09_xe_container'), 'p10_xem_giay_to_nha': (C24, 'p06_ky_so_tiet_kiem'),
            'p11_dem_giao_thua': (C14, 'p02_phao_hoa'), 'p12_mo_khoa_xe': (C20, 'p10_gia_dinh_chi_tieu')}


def w(text, at, **k):
    k['size'] = min(k.get('size', 110), int(940 / (len(text) * 0.5)))  # vừa 1 dòng
    k.setdefault('maxw', 980)
    return dict(type='words', text=text, at=at, **k)


def cut(src, at, x=.5, y=.5, wd=560, base=C, **k):
    if base == C and src in MISSING: base, src = FALLBACK[src]
    return dict(type='cut', src=base + src + '.png', at=at, x=x, y=y, w=wd, bob=True, **k)


def big(text, at, x=.5, y=.5, size=170, **k):
    return dict(type='big', text=text, at=at, x=x, y=y, size=size, **k)


def art(at, title, source, body, y=.42, **k):
    return dict(type='article', at=at, y=y, w=960, anim='up', title=title, source=source, body=body, **k)


def bars(at, vals, cols, labels, tops, **k):
    return dict(type='bars', at=at, vals=vals, cols=cols, labels=labels, tops=tops, y=k.pop('y', .84), h=k.pop('h', 720),
                bw=k.pop('bw', 260), step=k.pop('step', 1.0), **k)


def G(at, el, tint, **k):
    return dict(at=at, bg='grid', tint=tint, el=el, **k)


def P(at, src, el, ov, a=.25, base=C, **k):
    if base == C and src in MISSING: base, src = FALLBACK[src]
    return dict(at=at, bg='photo', src=base + src + '.jpg', dim=.2, overlay=ov, overlay_a=a, el=el, **k)


def SAT(at, lat, lon, el, ov, a=.24, z0=11, z1=16):
    return dict(at=at, bg='sat', lat=lat, lon=lon, z0=z0, z1=z1, zoom_dur=2.4, overlay=ov, overlay_a=a, el=el)


def split(at, sc, dt):
    """cảnh thứ 2 trong cùng câu: phần tử at=None tính từ đầu cảnh"""
    sc['at'] = at
    sc['dt'] = dt
    return sc


RED, GOLD, BLUE, GREEN, PUR, TEAL = 'red', 'gold', 'blue', 'green', 'purple', 'teal'
BLUEC = [40, 90, 200]
TEALC = [20, 150, 140]
REDC = [200, 40, 40]
PURC = [120, 50, 170]
GREENC = [30, 150, 70]
GOLDC = [190, 150, 20]
HOSE = (10.7713, 106.7040)      # Sở GDCK TP.HCM, Q1
BTP = (21.0306, 105.8395)       # Bộ Tư pháp, 60 Trần Phú, Hà Nội
QH = (21.0373, 105.8375)        # Nhà Quốc hội, Ba Đình
TT = (10.7740, 106.7180)        # Thủ Thiêm, TP.HCM
DK = (21.0283, 105.7826)        # Cục Đăng kiểm VN, Phạm Hùng, Hà Nội
HG = (21.0287, 105.8524)        # Hồ Hoàn Kiếm (vùng phát thải thấp)
S = []
A = S.append
# --- MỞ (B): lưới tím + con dấu công chứng
o = G(None, [cut('c01_con_dau', None, y=.32, wd=740, anim='pop', dt=-0.3),
             big('6 GIAO DỊCH', None, y=.6, size=190, dt=-0.3),
             w('BỎ BẮT BUỘC CÔNG CHỨNG', 0, size=100, y=.72, dt=1.2, hl=['BỎ']), w('TỪ 1/1/2027', 0, size=120, y=.82, dt=2.6, hl=['1/1/2027'])], PUR)
o['at'] = 0
A(o)
A(G(1, [cut('c02_hop_dong_but', 1, y=.3, wd=560), big('6 LOẠI', 1, y=.56, size=220, c='white', dt=0.3),
        w('KHÔNG CÒN BẮT BUỘC CÔNG CHỨNG', 1, size=90, y=.7, dt=0.8)], PUR))
A(P(2, 'p04_kinh_lai', [w('Ô TÔ', 2, size=150, y=.22), w('BỎ TEM KIỂM ĐỊNH TRÊN KÍNH', 2, size=96, y=.36, dt=0.8, hl=['BỎ', 'TEM'])], BLUEC, .26))
A(G(3, [cut('c03_xe_ban_tai', 3, y=.32, wd=760, anim='pop'), big('+30 TRIỆU', 3, y=.6, size=200, dt=1.4),
        w('BÁN TẢI GIÁ ≈ 1 TỶ', 3, size=110, y=.74, dt=0.6, hl=['1', 'TỶ'])], RED))
A(SAT(4, *HOSE, [w('VN-INDEX · 1 TUẦN', 4, size=110, y=.22), big('-70 ĐIỂM', 4, y=.38, size=200, c='white', dt=1.0)], REDC, .26, z0=12, z1=16))
A(P(5, 'p11_dem_giao_thua', [w('TRƯỚC NĂM MỚI', 5, size=130, y=.22), w('TIỀN NÊN CHUẨN BỊ THẾ NÀO?', 5, size=96, y=.36, dt=1.4, hl=['THẾ', 'NÀO?'])], TEALC, .26))
A(G(6, [w('HÔM NAY · 3 CHUYỆN', 6, size=110, y=.18, hl=['3']),
        w('01 CÔNG CHỨNG', 6, size=110, y=.33, dt=1.4, hl=['01']), w('02 CHI PHÍ CHỦ XE', 6, size=110, y=.45, dt=2.4, hl=['02']),
        w('03 CHỨNG KHOÁN CHỐT NĂM', 6, size=100, y=.57, dt=3.6, hl=['03']),
        cut('c07_lich_2027', 6, y=.8, wd=340, dt=0.6)], 'gray'))
# --- 01 CÔNG CHỨNG
A(G(7, [big('01', 7, y=.3, size=260), w('BỎ 6 GIAO DỊCH', 7, size=140, y=.52, hl=['6']), w('BẮT BUỘC CÔNG CHỨNG', 7, size=110, y=.62, dt=0.8)], PUR))
A(SAT(8, *QH, [w('LUẬT CÔNG CHỨNG SỬA ĐỔI', 8, size=100, y=.2), big('04/2026/QH16', 8, y=.34, size=140, c='white', dt=1.2),
               w('HIỆU LỰC 1/1/2027', 8, size=110, y=.48, dt=2.6, hl=['1/1/2027'])], PURC, .28, z0=12, z1=16))
A(G(9, [art(9, 'Từ 1/1/2027 bỏ bắt buộc công chứng với 6 loại giao dịch', 'Bộ Tư pháp · Luật số 04/2026/QH16 thông qua 23/4/2026',
            ['Giao dịch phải công chứng chỉ còn do luật quy định, không còn nằm trong nghị định.']),
        cut('c01_con_dau', 9, y=.8, wd=400, dt=1.6)], PUR))
A(G(10, [big('6 LOẠI', 10, y=.3, size=220), w('TRƯỚC ĐÂY DO NGHỊ ĐỊNH BẮT', 10, size=96, y=.48, dt=0.8, strike=['NGHỊ', 'ĐỊNH']),
         cut('c02_hop_dong_but', 10, y=.74, wd=420, dt=1.2)], PUR))
A(P(11, 'p02_sang_tay_can_ho', [w('ĐÁNG CHÚ Ý NHẤT', 11, size=120, y=.2, hl=['NHẤT']), w('CHUYỂN NHƯỢNG HỢP ĐỒNG', 11, size=104, y=.33, dt=1.2),
                                w('KINH DOANH BẤT ĐỘNG SẢN', 11, size=100, y=.44, dt=2.2)], PURC, .26))
A(SAT(12, *TT, [w('MUA CĂN HỘ · CHƯA CÓ SỔ', 12, size=104, y=.2), w('SANG TAY HỢP ĐỒNG', 12, size=130, y=.34, dt=1.8, hl=['SANG', 'TAY'])], PURC, .26, z0=12, z1=16))
A(G(13, [w('TRƯỚC ĐÂY', 13, size=120, y=.26), w('NGƯỜI BÁN LẠI LÀ CÁ NHÂN', 13, size=100, y=.4, dt=0.6),
         big('PHẢI CÔNG CHỨNG', 13, y=.56, size=130, c='white', dt=1.6), cut('c01_con_dau', 13, y=.78, wd=320, dt=0.8)], PUR))
A(G(14, [cut('c08_khien_nha', 14, y=.32, wd=460), w('THỎA THUẬN CHUNG ĐẤT', 14, size=110, y=.58, dt=0.4),
         w('KHI GÓP VỐN VÀO DOANH NGHIỆP', 14, size=90, y=.69, dt=1.6)], PUR))
A(G(15, [w('MỘT SỐ GIẤY ỦY QUYỀN', 15, size=110, y=.3), w('NHƯ ỦY QUYỀN KHIẾU NẠI', 15, size=104, y=.44, dt=1.2),
         cut('c02_hop_dong_but', 15, y=.72, wd=380, dt=0.6)], GOLD))
A(G(16, [w('ĐIỀU ĐÁNG CHÚ Ý', 16, size=130, y=.38, hl=['ĐÁNG', 'CHÚ', 'Ý']),
         w('KHÔNG NẰM Ở CHỮ BỎ', 16, size=120, y=.54, dt=0.8, strike=['BỎ'])], GOLD))
A(P(17, 'p01_van_phong_cong_chung', [w('MUA BÁN NHÀ · CHUYỂN NHƯỢNG ĐẤT', 17, size=84, y=.2),
                                     w('LUẬT ĐẤT ĐAI · LUẬT NHÀ Ở', 17, size=96, y=.32, dt=1.6),
                                     big('VẪN CÔNG CHỨNG', 17, y=.46, size=130, dt=3.4)], PURC, .28))
A(G(18, [w('PHẦN LỚN GIAO DỊCH NHÀ ĐẤT', 18, size=96, y=.3), w('CHƯA ĐỔI GÌ', 18, size=150, y=.45, dt=1.2, hl=['CHƯA']),
         w('NGAY TỪ 1/1', 18, size=110, y=.58, dt=2.2)], PUR))
A(G(19, [w('THAY ĐỔI THẬT', 19, size=130, y=.28, hl=['THẬT']), w('GIAO DỊCH NGÁCH', 19, size=120, y=.42, dt=1.0),
         w('SANG TAY HỢP ĐỒNG CĂN HỘ', 19, size=100, y=.54, dt=2.2), cut('c04_chum_chia_khoa', 19, y=.78, wd=320, base=C6, dt=1.0)], PUR))
A(SAT(20, *BTP, [w('GÓC NHÌN CỦA MÌNH', 20, size=120, y=.24, hl=['GÓC', 'NHÌN'])], PURC, .28, z0=12, z1=16))
A(G(21, [w('BỎ BẮT BUỘC CÔNG CHỨNG', 21, size=104, y=.3), w('KHÔNG PHẢI BỎ RỦI RO', 21, size=120, y=.45, dt=1.2, strike=['BỎ']),
         cut('c08_khien_nha', 21, y=.74, wd=380, dt=0.6)], RED))
A(P(22, 'p10_xem_giay_to_nha', [w('KÊ BIÊN? THẾ CHẤP?', 22, size=120, y=.22, hl=['KÊ', 'BIÊN?']),
                                w('TRƯỚC ĐÂY CÔNG CHỨNG VIÊN KIỂM TRA', 22, size=80, y=.36, dt=1.4)], PURC, .26))
A(G(23, [w('GIỜ CHUYỂN SANG', 23, size=120, y=.32), big('NGƯỜI MUA', 23, y=.48, size=200, dt=1.0),
         cut('c02_hop_dong_but', 23, y=.76, wd=340, dt=1.4)], RED))
A(G(24, [w('GIAO DỊCH LỚN', 24, size=130, y=.22, hl=['LỚN']), w('TỰ NGUYỆN CÔNG CHỨNG', 24, size=110, y=.35, dt=1.0),
         w('TÀI KHOẢN PHONG TỎA', 24, size=110, y=.47, dt=2.6, hl=['PHONG', 'TỎA']),
         w('KIỂM TRA PHÁP LÝ RỒI MỚI TRẢ TIỀN', 24, size=84, y=.59, dt=4.2), cut('c08_khien_nha', 24, y=.8, wd=300, dt=1.6)], TEAL))
# --- 02 CHỦ XE
A(G(25, [big('02', 25, y=.3, size=260), w('CHỦ XE TRẢ THÊM GÌ?', 25, size=130, y=.54, hl=['THÊM', 'GÌ?']),
         cut('c04_chia_khoa_xe', 25, y=.78, wd=340, dt=0.6)], BLUE))
A(P(26, 'p04_kinh_lai', [w('NGHỊ ĐỊNH 89/2026', 26, size=110, y=.2), w('BỎ TEM TRÊN KÍNH LÁI', 26, size=120, y=.33, dt=1.4, hl=['BỎ', 'TEM']),
                         w('TỪ 1/1/2027', 26, size=110, y=.46, dt=2.6)], BLUEC, .26))
A(G(27, [art(27, 'Từ 1/1/2027 ô tô không còn dán tem kiểm định trên kính lái', 'Nghị định 89/2026/NĐ-CP · Báo Đại Đoàn Kết, Báo Lào Cai 23/12/2026',
             ['Giấy chứng nhận kiểm định bản điện tử, tra cứu bằng biển số và số khung.']),
         cut('c10_camera_giao_thong', 27, y=.8, wd=360, dt=1.6)], BLUE))
A(P(28, 'p03_dang_kiem', [w('NGHĨA VỤ ĐĂNG KIỂM', 28, size=120, y=.22), w('VẪN GIỮ NGUYÊN', 28, size=130, y=.36, dt=1.0, hl=['GIỮ', 'NGUYÊN'])], BLUEC, .26))
A(G(29, [w('QUÁ HẠN DƯỚI 1 THÁNG', 29, size=110, y=.26), big('3 – 4 TRIỆU', 29, y=.44, size=190, c='white', dt=1.2),
         w('MỨC PHẠT', 29, size=110, y=.6, dt=2.2, hl=['PHẠT'])], RED))
A(SAT(30, *DK, [w('HÀ NỘI · TP.HCM', 30, size=110, y=.2), w('XE ĐỜI 2017 – 2021', 30, size=120, y=.33, dt=1.4, hl=['2017', '2021']),
                big('KHÍ THẢI MỨC 4', 30, y=.48, size=140, c='white', dt=3.0)], BLUEC, .28, z0=12, z1=16))
A(G(31, [bars(31, [3, 0.5], ['gray', 'green'], ['MỨC 3', 'MỨC 4'], ['3%', '0,5%']),
         big('GIỚI HẠN CO · XE XĂNG', 31, y=.14, size=100, c='white', dt=0.4)], BLUE))
A(P(32, 'p05_kiem_tra_khi_thai', [w('ĐẾN KỲ ĐĂNG KIỂM TIẾP THEO', 32, size=96, y=.2),
                                  w('KHÔNG ĐẠT · KHÔNG CẤP GIẤY', 32, size=104, y=.33, dt=1.8, strike=['KHÔNG', 'ĐẠT'])], REDC, .26))
A(G(33, [cut('c03_xe_ban_tai', 33, y=.3, wd=640), w('THUẾ TIÊU THỤ ĐẶC BIỆT', 33, size=104, y=.56, dt=0.6),
         big('+3 ĐIỂM %', 33, y=.7, size=170, dt=1.8)], RED))
A(G(34, [bars(34, [15, 18], ['gray', 'red'], ['2026', '2027'], ['15%', '18%']),
         big('BÁN TẢI ≤ 2,5 LÍT', 34, y=.14, size=110, c='white', dt=0.4)], RED))
A(G(35, [w('MỖI NĂM +3 ĐIỂM', 35, size=120, y=.26, hl=['+3']), w('ĐẾN 2029', 35, size=120, y=.38, dt=1.2),
         big('24% – 34%', 35, y=.54, size=170, c='white', dt=2.2), cut('c07_lich_2027', 35, y=.78, wd=280, dt=0.8)], RED))
A(G(36, [w('THỬ TÍNH NHANH', 36, size=140, y=.36, hl=['TÍNH']), cut('c09_may_tinh_xu', 36, y=.66, wd=440, base=C23, dt=0.3)], GOLD))
A(G(37, [w('GIÁ TÍNH THUẾ GIẢ ĐỊNH', 37, size=100, y=.22), big('600 TRIỆU', 37, y=.36, size=170, dt=0.6),
         w('THUẾ TĂNG THÊM', 37, size=110, y=.52, dt=2.4), big('≈ 18 TRIỆU', 37, y=.66, size=170, c='white', dt=3.2)], GOLD))
A(P(38, 'p07_showroom_xe', [w('DOANH NGHIỆP ƯỚC TÍNH', 38, size=104, y=.2), w('XE TỪ 1 TỶ', 38, size=120, y=.32, dt=1.0),
                            big('+30 TRIỆU', 38, y=.46, size=180, dt=2.0)], REDC, .26))
A(SAT(39, *HG, [w('HÀ NỘI · 2027', 39, size=110, y=.2), w('VÙNG PHÁT THẢI THẤP', 39, size=120, y=.33, dt=1.0, hl=['PHÁT', 'THẢI']),
                w('GIAI ĐOẠN 2', 39, size=120, y=.46, dt=2.4)], TEALC, .28, z0=12, z1=16))
A(P(40, 'p08_ho_guom_dem', [w('HOÀN KIẾM · CỬA NAM', 40, size=104, y=.18), big('CẤM XE 19H – 24H', 40, y=.32, size=120, dt=1.6),
                            w('TỐI THỨ SÁU · THỨ BẢY · CHỦ NHẬT', 40, size=80, y=.45, dt=3.4)], REDC, .26))
A(G(41, [w('ĐIỀU ĐÁNG CHÚ Ý', 41, size=130, y=.38, hl=['ĐÁNG', 'CHÚ', 'Ý']),
         w('KHÔNG NẰM Ở TỪNG QUY ĐỊNH', 41, size=104, y=.54, dt=0.8, strike=['TỪNG'])], GOLD))
A(P(42, 'p09_ket_xe_ha_noi', [w('CHI PHÍ SỞ HỮU XE XĂNG DẦU', 42, size=92, y=.2), w('ĐẨY LÊN TỪNG NĂM', 42, size=130, y=.33, dt=1.8, hl=['TỪNG', 'NĂM']),
                              cut('c05_ong_xa_khoi', 42, y=.74, wd=440, dt=1.0)], REDC, .26))
A(SAT(43, *DK, [w('GÓC NHÌN CỦA MÌNH', 43, size=120, y=.24, hl=['GÓC', 'NHÌN'])], BLUEC, .28, z0=12, z1=16))
A(P(44, 'p12_mo_khoa_xe', [w('ĐỊNH MUA XE 1 – 2 NĂM TỚI', 44, size=96, y=.2), w('ĐỪNG CHỈ NHÌN GIÁ LĂN BÁNH', 44, size=96, y=.33, dt=1.8, strike=['LĂN', 'BÁNH'])], BLUEC, .26))
A(G(45, [w('CỘNG THÊM', 45, size=130, y=.2, hl=['CỘNG']), w('ĐĂNG KIỂM', 45, size=110, y=.34, dt=0.8),
         w('KHÍ THẢI SAU VÀI NĂM', 45, size=110, y=.45, dt=1.6), w('GIÁ BÁN LẠI', 45, size=110, y=.56, dt=2.6),
         cut('c09_dong_ho_do', 45, y=.8, wd=320, dt=1.0)], BLUE))
A(G(46, [w('XE ĐỜI 2017 – 2021', 46, size=120, y=.26), w('KIỂM TRA KHÍ THẢI SỚM', 46, size=110, y=.4, dt=1.4, hl=['SỚM']),
         cut('c09_dong_ho_do', 46, y=.7, wd=420, dt=0.6)], TEAL))
# --- 03 CHỨNG KHOÁN
A(G(47, [big('03', 47, y=.3, size=260), w('CHỨNG KHOÁN CHỐT NĂM', 47, size=120, y=.54, hl=['CHỐT', 'NĂM'])], GREEN))
A(SAT(48, *HOSE, [w('PHIÊN 25/12 · CÓ LÚC 1.556', 48, size=96, y=.2), big('1.573,14', 48, y=.36, size=200, c='white', dt=2.0),
                  w('+2,03 ĐIỂM', 48, size=120, y=.52, dt=3.4, hl=['+2,03'])], GREENC, .28, z0=12, z1=16))
A(G(49, [bars(49, [143, 73], ['gray', 'red'], ['18/12', '25/12'], ['1.643,33', '1.573,14']),
         big('TUẦN -70,19 · -4,27%', 49, y=.14, size=96, c='white', dt=0.4)], RED))
A(G(50, [art(50, 'VN-Index giảm 70 điểm trong tuần, lùi về vùng 1.570 điểm', 'Phiên 25/12/2026 · Công Luận, VnBusiness, FireAnt',
             ['Giá trị giao dịch HOSE phiên cuối tuần ≈ 13.031 tỷ đồng.']), cut('c08_bieu_do_nen', 50, y=.8, wd=400, base=C6, dt=1.6)], RED))
A(P(51, 'p01_phong_giao_dich', [w('KHỐI NGOẠI BÁN RÒNG', 51, size=110, y=.2), big('≈ 500 TỶ', 51, y=.34, size=170, dt=1.0),
                                w('CẢ TUẦN ≈ 966 TỶ', 51, size=110, y=.48, dt=2.8, hl=['966'])], REDC, .26, base=C8))
A(G(52, [bars(52, [284, 73], ['gray', 'red'], ['31/12/2025', '25/12/2026'], ['1.784,49', '1.573,14']),
         big('≈ -11,8% TỪ ĐẦU NĂM', 52, y=.14, size=96, c='white', dt=0.4)], RED))
A(G(53, [w('ĐIỀU ĐÁNG CHÚ Ý', 53, size=130, y=.38, hl=['ĐÁNG', 'CHÚ', 'Ý']),
         w('KHÔNG NẰM Ở 2 ĐIỂM HỒI', 53, size=110, y=.54, dt=0.8, strike=['2', 'ĐIỂM'])], GOLD))
A(G(54, [w('MÀ Ở SỐ CỔ PHIẾU', 54, size=120, y=.32), w('CÒN GIỮ XU HƯỚNG', 54, size=130, y=.46, dt=0.8, hl=['XU', 'HƯỚNG']),
         cut('c07_kinh_lup_bieu_do', 54, y=.74, wd=420, base=C8, dt=0.6)], GOLD))
A(G(55, [bars(55, [36, 18.4], ['green', 'red'], ['TUẦN TRƯỚC', 'TUẦN NÀY'], ['≈ 36%', '≈ 18,4%']),
         big('CỔ PHIẾU TRÊN MA20', 55, y=.14, size=100, c='white', dt=0.4)], RED))
A(G(56, [w('CÒN 4 PHIÊN', 56, size=140, y=.22, hl=['4']), w('28 – 31/12', 56, size=130, y=.35, dt=0.8),
         w('NGHỈ TẾT DƯƠNG LỊCH 1 – 3/1', 56, size=96, y=.5, dt=2.8), cut('c07_lich_2027', 56, y=.76, wd=320, dt=1.2)], TEAL))
A(SAT(57, *HOSE, [w('GÓC NHÌN CỦA MÌNH', 57, size=120, y=.24, hl=['GÓC', 'NHÌN'])], GREENC, .28, z0=13, z1=16))
A(G(58, [w('GIỮ 1.556 – 1.570', 58, size=120, y=.22, hl=['1.556', '1.570']), w('THANH KHOẢN TĂNG TRỞ LẠI', 58, size=100, y=.35, dt=1.6),
         big('HỒI KỸ THUẬT', 58, y=.52, size=150, dt=3.2), w('KỊCH BẢN CÓ ĐIỀU KIỆN', 58, size=96, y=.66, dt=4.2),
         cut('c08_mui_ten_xanh', 58, y=.82, wd=240, base=C2, dt=2.4)], GREEN))
A(G(59, [cut('c07_mui_ten_do', 59, y=.28, wd=380, base=C14), w('THỦNG VÙNG NÀY · KHỐI LƯỢNG LỚN', 59, size=90, y=.52, hl=['THỦNG']),
         w('ĐIỀU CHỈNH CÓ THỂ SANG 2027', 59, size=96, y=.64, dt=1.8, hl=['2027'])], RED))
# --- KẾT
A(P(60, 'p11_dem_giao_thua', [w('NHÀ ĐẦU TƯ NHỎ', 60, size=130, y=.4), w('NÊN NHÌN THẾ NÀO?', 60, size=130, y=.54, dt=0.8, hl=['THẾ', 'NÀO?'])], TEALC, .24))
A(G(61, [big('1', 61, y=.2, size=220), w('TỰ KIỂM TRA PHÁP LÝ', 61, size=116, y=.38, dt=0.3, hl=['PHÁP', 'LÝ']),
         w('BỎ CÔNG CHỨNG KHÔNG PHẢI AN TOÀN HƠN', 61, size=80, y=.5, dt=2.4, strike=['AN', 'TOÀN']),
         cut('c08_khien_nha', 61, y=.76, wd=380, dt=1.0)], TEAL))
A(G(62, [big('2', 62, y=.2, size=220), w('MUA XE', 62, size=130, y=.36, dt=0.3), w('TÍNH TỔNG CHI PHÍ NHIỀU NĂM', 62, size=96, y=.47, dt=1.0, hl=['TỔNG']),
         cut('c04_chia_khoa_xe', 62, y=.74, wd=360, dt=1.0)], TEAL))
A(G(63, [big('3', 63, y=.2, size=220), w('4 PHIÊN CUỐI NĂM', 63, size=120, y=.36, dt=0.3), w('ĐỪNG VAY THÊM ĐỂ BẮT ĐÁY', 63, size=100, y=.47, dt=1.0, strike=['VAY', 'THÊM']),
         w('GIỮ TIỀN MẶT', 63, size=120, y=.58, dt=2.4, hl=['TIỀN', 'MẶT']), cut('c06_heo_dat', 63, y=.78, wd=320, base=C8, dt=1.2)], TEAL))
A(SAT(64, *HG, [w('QUY ĐỊNH MỚI NÀO TỪ 2027', 64, size=100, y=.26), w('ẢNH HƯỞNG BẠN NHIỀU NHẤT?', 64, size=100, y=.4, dt=1.8, hl=['NHIỀU', 'NHẤT?'])], TEALC, .28, z0=11, z1=15))
A(G(65, [w('BÌNH LUẬN CHO MÌNH BIẾT NHÉ', 65, size=110, y=.5, maxw=940, hl=['BÌNH', 'LUẬN']), cut('c01_con_dau', 65, y=.76, wd=420, dt=0.4)], PUR))
A(G(66, [w('CHIA SẺ GÓC NHÌN', 66, size=110, y=.44), w('KHÔNG PHẢI KHUYẾN NGHỊ ĐẦU TƯ', 66, size=90, y=.55, dt=1.0)], 'gray'))

thumb = dict(lines=[dict(t='TỪ 1/1/2027', c='white', size=112),
                    dict(t='BỎ CÔNG CHỨNG', c='red', size=84),
                    dict(t='BÁN TẢI +30 TR', c='yellow', size=92)],
             img=(FALLBACK['p01_van_phong_cong_chung'][0] + FALLBACK['p01_van_phong_cong_chung'][1] if 'p01_van_phong_cong_chung' in MISSING
                  else C + 'p01_van_phong_cong_chung') + '.jpg', chip='Nhận định 26/12')
spec = dict(d, scenes=S, music_db=-30, tint='purple', thumb=thumb)
print(json.dumps(spec, ensure_ascii=False))
