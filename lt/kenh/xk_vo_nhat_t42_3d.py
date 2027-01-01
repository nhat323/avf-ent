"""LIÊN THIÊN 2.5D – Vợ nhặt, Tập 42 «Ngày cả làng bị phong toả» (2/1/2027 lượt 00:23). Ý 38: vận chuyển lương thực bị chặn; bảo vệ nguồn sống người dân.
Phóng tác; Tham Kỳ, quản Tuất, Khoát, chủ thuyền muối đều hư cấu. Không mốc lịch sử có ngày tháng (móc câu chỉ là tiếng trống phía phủ).
Bối cảnh 3D: bến sông (VX 360) ngày/đêm + đường đi tỉnh đêm; kho chung (KX 470) mở cửa/đêm đống lửa; chợ bãi bồi (CX −60) vắng/đông. Không vật 3D mới.
Móc câu tập 43: đêm 244 lính gác bến tỉnh bỏ đi, kho Tham Kỳ đóng cửa, phía phủ trống và tiếng hô suốt đêm.
python3 xk_vo_nhat_t42_3d.py <thu_muc> [landscape] -> spec.json
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'b3d'))
import goc
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
LAND = len(sys.argv) > 2 and sys.argv[2] == 'landscape'
N = 42
# CAST chép nguyên từ tập 33 (_khung_tap + lu/tho/mo/bh/bn/d1–d3/tb/kt/lb/hb/nl/tm) + 'ln' mới
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _khung_tap import CAST as _CAST, NAMES
CAST = dict(_CAST)
CAST['lu'] = dict(CAST['lu'], tag='LÙ')
CAST['tho'] = dict(tag='BÁC PHÓ RÈN THỌ', toc='khan', mau_toc='#3a3028', mat='ria', da='#a0704a', ao='#5a5048', quan='#3a3028', tapde=1, khanvai=1)
CAST['mo'] = dict(tag='ÔNG MÕ', toc='khan', mat='ria', ao='#3a3a4a', quan='#cfc4ac')
CAST['bh'] = dict(tag='BÀ HÀNG NƯỚC', toc='khan', mau_toc='#3a2a2a', ao='#5a4a5a', quan='#3e3a34', dai=True, va=1)
CAST['bn'] = dict(tag='BÓNG NGƯỜI LẠ', toc='khan', mau_toc='#1a1a1a', ao='#22222a', quan='#2a2a30')
CAST['d1'] = dict(tag='DÂN LÀNG', toc='khan', mau_toc='#4a3a2a', mat='ria', ao='#6a5a3e', quan='#cfc4ac')
CAST['d2'] = dict(tag='DÂN LÀNG', toc='non', mau_toc='#c8a060', ao='#5a5a4a', quan='#3e3a34')
CAST['d3'] = dict(tag='DÂN LÀNG', toc='khan', mau_toc='#5a3a3a', ao='#7a5a5a', quan='#3e3a34', dai=True, va=1)
CAST['tb'] = dict(tag='TRAI LÀNG BÊN', toc='ngan', mau_toc='#221e1a', da='#b07c50', ao='#4e5a6a', quan='#3a3630')
CAST['kt'] = dict(CAST['tb'], tag='KHOÁT')
CAST['lb'] = dict(tag='LÁI BUÔN', toc='non', mau_toc='#3a2c22', mat='ria', da='#b88a60', ao='#6a3e2e', quan='#2e2a26')
CAST['hb'] = dict(tag='CHỦ HIỆU BUÔN', toc='khan', mau_toc='#141418', mat='ria', da='#e0bc98', ao='#2a3a4a', quan='#efe8d8', dai=True, beo=1)
CAST['nl'] = dict(tag='NGƯỜI BÁN TRE', toc='non', mau_toc='#5a4a30', mat='ria', da='#b0845a', ao='#4a3e34', quan='#2e2a26')
CAST['tm'] = dict(tag='CHỦ THUYỀN MUỐI', toc='khan', mau_toc='#2a221c', mat='rau', da='#8a5a38', ao='#3e4a52', quan='#3a3630')
CAST['lc'] = dict(CAST['d1'], tag='NGƯỜI LĨNH CANH')                                                           # tập 34
CAST['ln'] = dict(tag='NGƯỜI LÀNG TRÊN', toc='khan', mau_toc='#3a2e22', mat='rau', da='#a8784c', ao='#55603e', quan='#3a3630')   # tập 34, hư cấu
NAMES = NAMES + ['Thọ', 'Khoát']
TENTAP = 'Ngày cả làng bị phong toả'
C = lambda c, w, **k: dict(c=c, w=list(w), **k)
K = lambda hd, kt, nvp='không', mt='theo nền', am='': dict(hd=hd, kt=kt, nvp=nvp, mt=mt, am=am)
CAST['td'] = dict(tag='THỢ RÈN LÀNG ĐÔNG', toc='khan', mau_toc='#2a2420', mat='rau', da='#9a6a44', ao='#4e463e', quan='#2e2a26', tapde=1)   # tập 35, hư cấu
CAST['lch'] = dict(tag='NGƯỜI LÀNG CHÀI', toc='khan', mau_toc='#221c18', mat='rau', da='#8a5a38', ao='#3a5a6a', quan='#3a3630')        # tập 36, hư cấu
CAST['lg'] = dict(tag='NGƯỜI LÀNG GỐM', toc='non', mau_toc='#4a3a2a', mat='ria', da='#b0845a', ao='#7a5a3a', quan='#2e2a26')           # tập 36, hư cấu
NAMES = NAMES + ['Đông']
CX = -60
M = lambda x, y: (CX + x, y)
VX = 360                         # bến sông (lang1945.van_chuyen – tập 31)
V = lambda x, y: (VX + x, y)
KX = 470                         # KHO CHUNG (lang1945.kho_chung – tập 37)
KK = lambda x, y: (KX + x, y)
PL = dict(chum=1, cat=1, ranh_lua=1)
XONG = dict(PL, lan_cot=1, lan_keo=1, lo_sem=1, don_tro=1, tre_moi=1, ho_bun=1, tranh_bo=1, keo_doi=1, lan_lop=1, vach_dat=1)   # lán mới (tập 34)
XONGT = dict(XONG, dem=1, dem_exp=-.55, dem_op=.2, am=.1)                                         # chạng vạng
XONGN = dict(XONG, dem=1, dem_exp=-.8, dem_op=.26, am=.14, lua=[[.5, 1.3, .05, .55, .6]])           # đêm, đống lửa trước lán
BN = dict(be_noi=1)
KT0 = dict(kho_thap=1)                                                                             # kho nền đất mới dựng
KTM = dict(kho_thap=1, dem=1, dem_exp=-.5, dem_op=.18)                                             # trời mưa u ám
KTA = dict(kho_thap=1, kho_am=1, chuot=1)                                                          # kho ẩm, mầm, chuột
KC1 = dict(KTA, kho_cot=1, kho_chuot=1)                                                            # đang dựng kho cao
KC = dict(kho_thap=1, kho_cot=1, kho_chuot=1, kho_vach=1, kho_mai=1, phoi=1, tro_xoan=1)           # kho cao xong, phơi thóc
KF = dict(KC, khoa3=1, kho_the=1, bo_giong=1, thung_gui=1)                                         # kho có luật
KO = dict(KF, cua_mo=1)
NX = 580                         # LÀNG CHÀI (lang1945.lang_chai – tập 38)
NN = lambda x, y: (NX + x, y)
NB = dict(ban=1, chum_song=1)                                                                       # làng chài lúc đầu: bãi bẩn, chum nước sông
NBT = dict(NB, dem=1, dem_exp=-.55, dem_op=.2, am=.1)                                               # chạng vạng
NOM = dict(NB, leu_om=1, dem=1, dem_exp=-.8, dem_op=.26, am=.14, lua=[[NX + 9.0, .9, .05, .45, .5]])   # đêm, lều người ốm, bếp lửa nhỏ
N1 = dict(NB, leu_om=1, coc_do=1)
NL = dict(N1, loc_mat=1)
NL2 = dict(N1, loc=1, loc_chay=1, nuoc_trong=1)
ND = dict(NL2, trau=1, dun=1, chum_nap=1, khoi_den=[[NX - 2.4, 2.25, 1.4, .45]])
NT = dict(ND, tro_rua=1)
NV = dict(leu_om=1, coc_do=1, loc=1, loc_chay=1, nuoc_trong=1, trau=1, dun=1, chum_nap=1, tro_rua=1, voi=1, xi=1, khoi_den=[[NX - 2.4, 2.25, 1.4, .45]])
NC = dict(NT, voi=1, xi=1, ban=0)
XN = dict(XONGN, may_no=1)
PX = 690                         # GIAN CHẾ TẠO (lang1945.phong_may – tập 39)
P = lambda x, y: (PX + x, y)
PC = dict(pm_cot=1, pm_ke=1, pm_gi=1, than_bao=1)                                                      # đang dựng gian
ROOM = dict(pm_cot=1, pm_tuong=1, pm_mai=1, pm_ban=1, pm_ke=1)
PT = dict(ROOM, pm_gi=1)
PTH = dict(ROOM, pm_thao=1, pm_chieu=1, pm_xich=1)
PM = dict(ROOM, pm_may=1)
PLK = dict(PM, lo_khi=1, ong_khi=1, than_bao=1)
KL = [[PX + 6.4, 3.0, 2.3, .45]]                                                                        # khói lò
PH = dict(PLK, hac_in=1, khoi_den=KL)
PLC = dict(PLK, loc_khi=1)
PTU = dict(PLC, pm_tu=1)
PR = dict(PLC, pm_chay=1, khoi_den=KL + [[PX + 1.0, 3.4, 1.15, .3]])
PD = dict(PR, pm_phat=1, pm_den=1)
PDN = dict(PD, dem=1, dem_exp=-.8, dem_op=.26, am=.12, den=[PX + 1.2, 3.2, 2.47], den_r=.45)
CAST['tk'] = dict(tag='THAM KỲ', toc='ngan', mau_toc='#141414', mat='kinh', da='#e6c8a6', ao='#ece6d6', quan='#ece6d6', do='gay')   # tập 40, hư cấu: com-lê trắng, kính, gậy song
NAMES = NAMES + ['Kỳ']
PDC = dict(PD, oto=1)                                                                                    # chiều 227, ô tô đen ở sân gian máy
BUI = dict(PD, khoi_den=KL + [[PX + 1.0, 3.4, 1.15, .3], [PX - 9.6, .9, .4, .9]])                         # ô tô đi rồi, bụi mù
PNB = dict(PDN, bo_may=1)                                                                                 # đêm, bồ giống trong gian máy
BM = dict(thuyen_muoi=1, muoi_bo=1)                                                                       # bến tỉnh, thuyền muối
CM = dict(cho_leu=1, cho_vang=1, cho_dau=1, cao_thi=1)                                                    # chợ bãi bồi có cáo thị
KR = dict(KO, cao_kho=1)                                                                                  # kho mở cửa, nhà rút thóc
KN = dict(KF, cao_kho=1, dem=1, dem_exp=-.8, dem_op=.26, am=.14, lua=[[KX + .3, 1.25, .05, .5, .55]])      # đêm họp ở sân kho, đống lửa
KD = dict(KF, cao_kho=1, bo_giong=0, can_thoc=1)                                                          # ngày cân kho (bồ giống đã cất đi)
PDB = dict(PD, bo_may=1)                                                                                  # ngày, gian máy có bồ giống
KDY = dict(KF, cao_kho=1, bo_giong=0)                                                                     # kho ngày (bồ giống đã cất)
KDN = dict(KDY, dem=1, dem_exp=-.95, dem_op=.32, am=.06)                                                  # kho đêm trăng khuyết
KTH = dict(KF, cao_kho=1, bo_giong=0, kho_the=1)                                                          # kho, bảng thẻ
BK = dict(BM, be_noi=1)                                                                                   # bến, bè chở khoai

BKN = dict(BK, dem=1, dem_exp=-.95, dem_op=.32, am=.06)                                               # bến đêm trăng
VN_ = dict(dem=1, dem_exp=-.95, dem_op=.32, am=.06)                                                   # đường đi tỉnh đêm
CH = dict(cho_leu=1, cho_hang=1, cho_dau=1, cao_thi=1)                                                # chợ đông
TEN = ['Miệng lạch bị chặn (237)', 'Mở kho tính sổ (trưa 237)', 'Tờ cáo thị mới (238)', 'Bảy thúng muối (239)', 'Giá đỗ trong kho thấp (239)',
       'Đường mòn qua đồi (đêm 240)', 'Lời bà cụ Tứ (241)', 'Phiên chợ đi bộ (243)', 'Nồi cháo chung (tối 243)', 'Tiếng trống phía phủ (đêm 244)']
P_ = [
 [
  dict(say='Tôi là người xuyên không vào thân anh Tràng.', b3=dict(BK), c3=goc.toan(VX - 6.0, 4.6, xa=10, cao=3.0, lech=-1.2, day=1.5),
       cast=[C('lu', V(-7.6, 4.4), expr='normal', tag=False), C('toi', V(-6.0, 4.5), expr='normal', tag=False)],
       kb=K('toàn cảnh bến, bè khoai nằm im', 'Tràng, Lù đứng trên bờ', 'Lù', 'sáng 237', 'tiếng sóng')),
  dict(say='Tập trước, kẻ phản bội lộ mặt, rồi Tham Kỳ chặn cả bến tỉnh lẫn con lạch cũ.', b3=dict(BK), c3=goc.dac_ta(VX - 8.0, 8.3, .3, 4.2, 1.6, 28),
       cast=[], kb=K('đặc tả bè khoai dưới bến', 'bè nổi im', mt='sáng')),
  dict(say='Tôi với Lù men bờ sông ra miệng lạch, muốn nhìn tận mắt.', b3=dict(BK), c3=goc.lia(VX - 6.0, VX - 10.0, y=4.5, xa=5.0),
       cast=[C('toi', V(-5.6, 4.5), wto=[VX - 9.6, 4.5], mv=.6, face=-1, expr='normal'), C('lu', V(-4.0, 4.5), wto=[VX - 8.0, 4.5], mv=.6, face=-1, expr='normal')],
       kb=K('lia theo hai người men bờ', 'hai người đi nhanh', 'Lù', 'sáng')),
  dict(say='Hai gia nhân ngồi chắn trên mô đất. Sau lưng chúng có cả lính tỉnh đứng gác.', b3=dict(BK), c3=goc.trung(VX - 14.2, 4.5, lech=.8, xa=4.8),
       cast=[C('gn', V(-15.0, 4.5), expr='angry'), C('gn', V(-13.4, 4.5), face=-1, expr='normal', tag=False)], kb=K('hai gia nhân chắn miệng lạch', 'chúng ngồi chắn', 'gia nhân', 'sáng')),
  dict(say='Một đứa quát: bè nào qua đây, thóc khoai tịch thu hết!', b3=dict(BK), c3=goc.can(VX - 15.0, 4.5, lech=.8),
       cast=[C('gn', V(-15.0, 4.5), expr='angry', act=[[0, 'vay']])], kb=K('cận gia nhân quát', 'hắn vung tay', mt='sáng', am='nhạc căng')),
  dict(say='Lù nắm chặt mái chèo, mặt đỏ gay, định xông lên.', b3=dict(BK), c3=goc.can(VX - 8.0, 4.5, lech=-.8),
       cast=[C('lu', V(-8.0, 4.5), face=-1, expr='angry', act=[[0, 'dap']])], kb=K('cận Lù', 'Lù dậm chân', mt='sáng')),
  dict(say='Tôi giữ tay Lù lại. Mình lao vào thì người năm làng phải chịu đòn thay.', b3=dict(BK), c3=goc.nghieng(VX - 8.8, 4.5, ben=1),
       cast=[C('toi', V(-9.6, 4.5), face=-1, expr='sad', act=[[0, 'lac']]), C('lu', V(-8.0, 4.5), face=-1, expr='angry')], kb=K('Tràng giữ Lù', 'Tràng lắc đầu', 'Lù', 'sáng')),
  dict(say='Tôi quay về, trong đầu chỉ còn một câu hỏi: năm làng ăn được bao lâu?', b3=dict(BK), c3=goc.thap(VX - 9.6, 4.5),
       cast=[C('toi', V(-9.6, 4.5), expr='sad')], kb=K('góc thấp Tràng', 'Tràng trầm ngâm', mt='sáng', am='nhạc trầm')),
 ],
 [
  dict(say='Trưa ấy, ba người giữ chìa mở kho chung trước mặt người năm làng.', b3=dict(KR), c3=goc.toan(KX, .9, xa=7.5, cao=2.8, lech=1.0, day=.8),
       cast=[C('ln', KK(-3.0, .5), expr='normal', tag=False), C('lch', KK(-1.5, 1.0), expr='normal', tag=False), C('me', KK(0, .5), expr='normal', tag=False), C('thi', KK(1.5, 1.0), face=-1, expr='normal', tag=False), C('toi', KK(3.0, .5), face=-1, expr='normal', tag=False)],
       kb=K('toàn cảnh sân kho, cửa kho mở', 'người năm làng đứng quanh', 'ông cụ làng trên, người làng chài, bà cụ Tứ, thị', 'trưa 237', 'xì xào')),
  dict(say='Thị đếm từng bồ: còn ba mươi hai thúng thóc, hai bồ khoai khô.', b3=dict(KR), c3=goc.dac_ta(KX, 2.6, 1.4, 3.2, .4, 32),
       cast=[], kb=K('đặc tả cửa kho mở, bồ thóc bên trong', 'bồ thóc trong kho', mt='trưa')),
  dict(say='Năm làng hơn bốn trăm miệng ăn. Giáp hạt thì còn hơn một tháng nữa.', b3=dict(KR), c3=goc.can(KX + 1.5, 1.0, lech=.8),
       cast=[C('thi', KK(1.5, 1.0), face=-1, expr='sad')], kb=K('cận thị', 'thị lo lắng', mt='trưa')),
  dict(say='Ông cụ làng trên lắc đầu: chia đều thì mỗi người chưa được một bát cháo mỗi ngày.', b3=dict(KR), c3=goc.can(KX - 3.0, .5, lech=-.8),
       cast=[C('ln', KK(-3.0, .5), expr='sad', act=[[0, 'lac']])], kb=K('cận ông cụ làng trên', 'ông lắc đầu', mt='trưa')),
  dict(say='Người làng chài nói: làng tôi còn cá, nhưng hết muối thì ba ngày là cá ươn.', b3=dict(KR), c3=goc.can(KX - 1.5, 1.0, lech=.8),
       cast=[C('lch', KK(-1.5, 1.0), expr='sad')], kb=K('cận người làng chài', 'ông nhăn mặt', mt='trưa')),
  dict(say='Tôi bảo: thóc trong kho là để giữ mạng người, không phải để ăn cho no.', b3=dict(KR), c3=goc.can(KX + 3.0, .5, lech=-.8),
       cast=[C('toi', KK(3.0, .5), face=-1, expr='normal', act=[[0, 'vay']])], kb=K('cận Tràng', 'Tràng xoè tay', mt='trưa')),
  dict(say='Bà cụ Tứ nhắc luật kho: trẻ con, người già, người ốm được phần trước.', b3=dict(KR), c3=goc.can(KX, .5, lech=.8),
       cast=[C('me', KK(0, .5), expr='normal', act=[[0, 'gat']])], kb=K('cận bà cụ Tứ', 'bà gật đầu', mt='trưa')),
  dict(say='Người khoẻ ăn độn khoai, rau, cá. Thóc chỉ để nấu cháo cho trẻ.', b3=dict(KR), c3=goc.nghieng(KX + 2.25, .75, ben=1),
       cast=[C('thi', KK(1.5, 1.0), face=-1, expr='normal', act=[[0, 'gat']]), C('toi', KK(3.0, .5), face=-1, expr='normal')], kb=K('thị và Tràng bàn cách chia', 'thị gật đầu', 'thị', 'trưa')),
 ],
 [
  dict(say='Chiều hai trăm ba mươi tám, chợ bãi bồi vắng hoe.', b3=dict(CM), c3=goc.toan(CX + .3, .5, xa=9.5, cao=3.2, lech=1.0, day=1.5),
       cast=[C('toi', M(-3.4, .4), expr='normal', tag=False), C('lc', M(-1.6, .5), expr='normal', tag=False), C('mo', M(.3, .8), expr='normal', tag=False), C('bh', M(2.2, .6), face=-1, expr='sad', tag=False)],
       kb=K('toàn cảnh chợ vắng, cáo thị mới', 'mấy người đứng đọc', 'người lĩnh canh, ông mõ, bà hàng nước', 'chiều 238', 'gió')),
  dict(say='Cạnh cột đấu, người của Tham Kỳ lại dán thêm một tờ cáo thị mới.', b3=dict(CM), c3=goc.dac_ta(CX + 1.3, 2.0, 1.5, 1.6, .1, 40),
       cast=[], kb=K('đặc tả cáo thị dấu đỏ', 'tờ giấy mới dán', mt='chiều')),
  dict(say='Ông mõ đọc to: nhà nào bỏ bãi bồi, lên kho tỉnh làm thuê thì được vay thóc.', b3=dict(CM), c3=goc.can(CX + .3, .8, lech=.8),
       cast=[C('mo', M(.3, .8), expr='sad')], kb=K('cận ông mõ đọc', 'ông mõ đọc chậm', mt='chiều')),
  dict(say='Người lĩnh canh đứng nghe, mặt lo âu. Nhà anh ấy đã hết gạo từ hôm qua.', b3=dict(CM), c3=goc.can(CX - 1.6, .5, lech=-.8),
       cast=[C('lc', M(-1.6, .5), expr='scared')], kb=K('cận người lĩnh canh', 'anh ấy cúi mặt', mt='chiều')),
  dict(say='Bà hàng nước thì thầm: vay thóc Tham Kỳ thì cả đời trả không hết.', b3=dict(CM), c3=goc.can(CX + 2.2, .6, lech=-.8),
       cast=[C('bh', M(2.2, .6), face=-1, expr='sad', act=[[0, 'lac']])], kb=K('cận bà hàng nước', 'bà lắc đầu', mt='chiều')),
  dict(say='Tôi hiểu. Chặn đường là để năm làng đói, rồi tự tan.', b3=dict(CM), c3=goc.thap(CX - 3.4, .4),
       cast=[C('toi', M(-3.4, .4), expr='angry')], kb=K('góc thấp Tràng', 'Tràng siết tay', mt='chiều', am='nhạc trầm')),
 ],
 [
  dict(say='Sáng hôm sau, tôi ra bến đếm số muối còn lại.', b3=dict(BK), c3=goc.toan(VX - 6.0, 4.6, xa=10, cao=3.0, lech=-1.2, day=1.5),
       cast=[C('toi', V(-6.0, 4.5), expr='normal', tag=False), C('tm', V(-2.0, 4.5), face=-1, expr='normal', tag=False)],
       kb=K('toàn cảnh bến có thuyền muối', 'Tràng đến gặp chủ thuyền', 'chủ thuyền muối', 'sáng 239', 'sóng vỗ')),
  dict(say='Chủ thuyền muối bị kẹt lại từ hôm chặn bến, trên bờ còn bảy thúng muối.', b3=dict(BK), c3=goc.dac_ta(VX - 4.7, 5.3, .4, 2.6, .8, 34),
       cast=[], kb=K('đặc tả bảy thúng muối trên bờ', 'thúng muối xếp hàng', mt='sáng')),
  dict(say='Ông bảo: muối này tôi định đổi lấy thóc, mà giờ thóc quý hơn vàng.', b3=dict(BK), c3=goc.can(VX - 2.0, 4.5, lech=.8),
       cast=[C('tm', V(-2.0, 4.5), face=-1, expr='sad', act=[[0, 'lac']])], kb=K('cận chủ thuyền muối', 'ông lắc đầu', mt='sáng')),
  dict(say='Tôi xin đổi muối lấy công: đội vận chuyển sửa thuyền, thị vá buồm cho ông.', b3=dict(BK), c3=goc.nghieng(VX - 3.0, 4.5, ben=1),
       cast=[C('toi', V(-4.0, 4.5), expr='normal', act=[[0, 'vay']]), C('tm', V(-2.0, 4.5), face=-1, expr='normal')], kb=K('Tràng và chủ thuyền muối', 'Tràng xoè tay', 'chủ thuyền muối', 'sáng')),
  dict(say='Ông cười móm: được, đằng nào tôi cũng chẳng đi đâu được.', b3=dict(BK), c3=goc.can(VX - 2.0, 4.5, lech=-.8, xa=2.4, l=40),
       cast=[C('tm', V(-2.0, 4.5), face=-1, expr='happy', act=[[0, 'gat']])], kb=K('cận chủ thuyền muối', 'ông cười', mt='sáng')),
  dict(say='Bảy thúng muối chia cho năm làng, đong bằng ống đấu chung, không ai hơn ai.', b3=dict(BK), c3=goc.can(VX - 4.0, 4.5, lech=-.8),
       cast=[C('toi', V(-4.0, 4.5), expr='happy')], kb=K('cận Tràng', 'Tràng yên tâm', mt='sáng')),
  dict(say='Người làng chài mổ cá, xát muối thật kỹ, phơi kín mui thuyền.', b3=dict(BK), c3=goc.dac_ta(VX - 19.1, 8.9, 2.6, 7.0, .3, 30),
       cast=[], kb=K('đặc tả thuyền buồm nâu', 'cá phơi trên mui', mt='sáng', am='gió biển')),
  dict(say='Cá khô nắng to, xát muối đủ thì để được cả tháng mà không ươn.', b3=dict(BK), c3=goc.can(VX - 6.0, 4.5, lech=.8),
       cast=[C('toi', V(-6.0, 4.5), expr='normal')], kb=K('cận Tràng', 'Tràng gật gù', mt='sáng')),
 ],
 [
  dict(say='Còn rau xanh, tôi nhớ đến mẻ giá đỗ đầu tiên, những ngày mới xuyên không.', b3=dict(KDY), c3=goc.can(KX - 6.2, .8, lech=-.8),
       cast=[C('toi', KK(-6.2, .8), expr='normal')], kb=K('cận Tràng trước kho thấp', 'Tràng nhớ lại', mt='trưa 239')),
  dict(say='Kho thấp cũ tối và mát, rất hợp để ủ giá.', b3=dict(KDY), c3=goc.dac_ta(KX - 7.5, 3.4, .4, 3.4, 1.4, 32),
       cast=[], kb=K('đặc tả kho thấp', 'bồ trống trong kho', mt='trưa')),
  dict(say='Thị lấy đỗ xanh trong kho, ngâm nước ấm, ủ trong thúng lót lá chuối.', b3=dict(KDY), c3=goc.can(KX - 8.2, .9, lech=.8),
       cast=[C('thi', KK(-8.2, .9), pose='cui', expr='normal')], kb=K('cận thị ủ đỗ', 'thị cúi ủ thúng', mt='trưa')),
  dict(say='Mẻ đầu thị ủ chặt quá, nóng hầm, giá thối nhũn cả thúng.', b3=dict(KDY), c3=goc.can(KX - 8.2, .9, lech=-.8),
       cast=[C('thi', KK(-8.2, .9), expr='sad', act=[[0, 'lac']])], kb=K('cận thị', 'thị lắc đầu', mt='ngày 240', am='nhạc hụt')),
  dict(say='Tôi bảo thị tưới nước lạnh ngày ba lần, để thúng thoáng hơi. Mẻ sau, giá trắng mập.', b3=dict(KDY), c3=goc.nghieng(KX - 7.2, .85, ben=-1),
       cast=[C('thi', KK(-8.2, .9), expr='happy'), C('toi', KK(-6.2, .8), face=-1, expr='happy', act=[[0, 'gat']])], kb=K('thị và Tràng trước kho thấp', 'Tràng gật', 'thị', 'ngày 242')),
  dict(say='Một nắm đỗ khô, ba ngày sau thành cả rổ rau xanh cho nồi cháo.', b3=dict(KDY), c3=goc.thap(KX - 8.2, .9),
       cast=[C('thi', KK(-8.2, .9), expr='happy')], kb=K('góc thấp thị', 'thị bưng rổ giá', mt='ngày 242')),
 ],
 [
  dict(say='Nhưng khoai thì phải lấy từ làng trên, bên kia quả đồi.', b3=dict(VN_), c3=goc.toan(VX + 6.0, .8, xa=9.0, cao=3.0, lech=1.0, day=1.0),
       cast=[C('lu', V(4.6, .8), do='ganh', expr='normal', tag=False), C('kt', V(7.2, .8), do='ganh', expr='normal', tag=False)],
       kb=K('toàn cảnh đường đêm', 'Lù và Khoát gánh muối', 'Khoát', 'đêm 240', 'côn trùng kêu')),
  dict(say='Đêm hai trăm bốn mươi, Lù với Khoát gánh muối đi đường mòn qua đồi.', b3=dict(VN_), c3=goc.lia(VX + .6, VX + 4.6, y=.8, xa=5.0),
       cast=[C('lu', V(1.2, .8), wto=[VX + 5.2, .8], mv=.6, do='ganh', expr='normal'), C('kt', V(-.4, .8), wto=[VX + 3.6, .8], mv=.6, do='ganh', expr='normal')],
       kb=K('lia theo hai người gánh', 'hai người đi nhanh', 'Khoát', 'đêm', 'bước chân')),
  dict(say='Khoát xin đi, vì cậu ấy thuộc lối mòn ấy từ nhỏ.', b3=dict(VN_), c3=goc.can(VX + 3.6, .8, lech=.8),
       cast=[C('kt', V(3.6, .8), do='ganh', expr='normal')], kb=K('cận Khoát', 'Khoát quả quyết', mt='đêm')),
  dict(say='Gần sáng, hai người quay về, quang gánh trống không.', b3=dict(VN_), c3=goc.lia(VX + 9.8, VX + 6.2, y=.8, xa=5.0),
       cast=[C('kt', V(9.2, .8), wto=[VX + 5.6, .8], mv=.5, face=-1, do='ganh', expr='sad'), C('lu', V(10.8, .8), wto=[VX + 7.2, .8], mv=.5, face=-1, do='ganh', expr='angry')],
       kb=K('lia theo hai người trở về', 'hai người cúi đầu', 'Lù', 'gần sáng 241')),
  dict(say='Lù nghiến răng: gia nhân nhà Chánh rình sẵn ở đỉnh dốc, thu cả muối lẫn khoai.', b3=dict(VN_), c3=goc.can(VX + 7.2, .8, lech=-.8),
       cast=[C('lu', V(7.2, .8), face=-1, expr='angry', act=[[0, 'dap']])], kb=K('cận Lù', 'Lù dậm chân', mt='gần sáng')),
  dict(say='Khoát cúi gằm: lối mòn ấy, em đã khai với quản Tuất từ trước.', b3=dict(VN_), c3=goc.can(VX + 5.6, .8, lech=.8),
       cast=[C('kt', V(5.6, .8), face=-1, expr='sad')], kb=K('cận Khoát', 'Khoát cúi gằm', mt='gần sáng', am='nhạc buồn')),
  dict(say='Tôi lạnh người. Mọi con đường tôi biết, Tham Kỳ cũng đã biết.', b3=dict(VN_), c3=goc.thap(VX + 5.6, .8),
       cast=[C('kt', V(5.6, .8), face=-1, expr='sad', tag=False)], kb=K('góc thấp Khoát trên đường', 'Khoát đứng lặng', mt='gần sáng')),
 ],
 [
  dict(say='Sáng ra, bà cụ Tứ ngồi bên thúng giá, nói một câu làm tôi sững lại.', b3=dict(KDY), c3=goc.nghieng(KX - 7.2, .85, ben=1),
       cast=[C('me', KK(-8.2, .9), pose='ngoi', expr='normal'), C('toi', KK(-6.2, .8), face=-1, expr='normal')], kb=K('bà cụ Tứ và Tràng trước kho thấp', 'bà ngồi, Tràng đứng', 'bà cụ Tứ', 'sáng 241')),
  dict(say='Năm đói ngày xưa, lính chặn xe thóc, nhưng chẳng ai chặn được đàn bà đi chợ.', b3=dict(KDY), c3=goc.can(KX - 8.2, .9, lech=.8),
       cast=[C('me', KK(-8.2, .9), pose='ngoi', expr='sad')], kb=K('cận bà cụ Tứ', 'bà nói chậm', mt='sáng', am='nhạc trầm')),
  dict(say='Tôi chợt hiểu. Cáo thị chặn bè, chặn xe, chặn hàng buôn.', b3=dict(KDY), c3=goc.can(KX - 6.2, .8, lech=-.8),
       cast=[C('toi', KK(-6.2, .8), face=-1, expr='surprised')], kb=K('cận Tràng', 'Tràng chợt hiểu', mt='sáng')),
  dict(say='Nó không cấm người ta đi thăm họ hàng, mang cho nhau vài củ khoai.', b3=dict(KDY), c3=goc.can(KX - 6.2, .8, lech=.8, xa=2.4, l=40),
       cast=[C('toi', KK(-6.2, .8), face=-1, expr='happy')], kb=K('cận Tràng', 'Tràng mỉm cười', mt='sáng')),
  dict(say='Ông cụ làng trên gật gù: làng tôi nhà nào cũng có họ hàng dưới bãi bồi.', b3=dict(KDY), c3=goc.can(KX - 1.6, 1.0, lech=-.8),
       cast=[C('ln', KK(-1.6, 1.0), expr='happy', act=[[0, 'gat']])], kb=K('cận ông cụ làng trên', 'ông gõ gậy', mt='sáng')),
  dict(say='Năm làng hẹn nhau: phiên sau, mỗi nhà đi một người, chỉ mang vừa đủ ăn.', b3=dict(KDY), c3=goc.trung(KX - .6, .8, lech=.8, xa=4.6),
       cast=[C('ln', KK(-1.6, 1.0), expr='normal'), C('lch', KK(.4, .7), face=-1, expr='happy', act=[[0, 'gat']])], kb=K('ông cụ làng trên và người làng chài', 'hai người bàn', 'người làng chài', 'sáng')),
 ],
 [
  dict(say='Sáng hai trăm bốn mươi ba, đường đê về chợ đông như ngày hội.', b3=dict(CH), c3=goc.toan(CX + .3, .5, xa=9.5, cao=3.2, lech=1.0, day=1.5),
       cast=[C('d3', M(-3.6, .4), expr='happy', tag=False), C('d2', M(-2.0, .9), expr='happy', tag=False), C('ln', M(-.4, .4), expr='happy', tag=False), C('lch', M(1.2, .9), face=-1, expr='happy', tag=False), C('d1', M(2.8, .4), face=-1, expr='happy', tag=False)],
       kb=K('toàn cảnh chợ đông người', 'người năm làng kéo đến', 'dân năm làng', 'sáng 243', 'ồn ào')),
  dict(say='Đàn bà làng trên đội thúng khoai, trẻ con xách giỏ cá khô, ông già gánh mấy bó rau.', b3=dict(CH), c3=goc.trung(CX - 2.8, .6, lech=-.8, xa=4.8),
       cast=[C('d3', M(-3.6, .4), expr='happy'), C('d2', M(-2.0, .9), face=-1, expr='happy', act=[[0, 'vay']])], kb=K('dân làng mang hàng', 'người vẫy tay', 'dân làng', 'sáng')),
  dict(say='Gia nhân đứng chặn đầu đê, nhìn hàng trăm người đi qua mà không biết giữ ai.', b3=dict(CH), c3=goc.can(CX + 5.2, .6, lech=-.8),
       cast=[C('gn', M(5.2, .6), face=-1, expr='surprised')], kb=K('cận gia nhân lúng túng', 'hắn ngơ ngác', mt='sáng')),
  dict(say='Hắn túm một bà, cả chục người đứng lại nhìn. Hắn đành buông tay, quay đi.', b3=dict(CH), c3=goc.can(CX + 5.2, .6, lech=.8, xa=2.4, l=40),
       cast=[C('gn', M(5.2, .6), face=-1, expr='sad', act=[[0, 'lac']])], kb=K('cận gia nhân', 'hắn lắc đầu bỏ đi', mt='sáng', am='nhạc lên')),
  dict(say='Thị đứng cạnh cột đấu, đong đổi theo bơ gạo như mọi phiên.', b3=dict(CH), c3=goc.can(CX - 1.0, .9, lech=.8),
       cast=[C('thi', M(-1.0, .9), expr='happy')], kb=K('cận thị bên cột đấu', 'thị đong đổi', mt='sáng')),
  dict(say='Người làng chài mang cá khô lên, đổi khoai về cho cả làng mình.', b3=dict(CH), c3=goc.can(CX + 1.2, .9, lech=-.8),
       cast=[C('lch', M(1.2, .9), face=-1, expr='happy', act=[[0, 'gat']])], kb=K('cận người làng chài', 'ông gật gù', mt='sáng')),
  dict(say='Khoai làng trên đổi cá khô làng chài, lưỡi cuốc xưởng đổi muối. Không ai phải vay một hạt.', b3=dict(CH), c3=goc.dac_ta(CX, 1.95, 1.3, 2.3, .3, 38),
       cast=[], kb=K('đặc tả cột đấu chung', 'ống đấu khắc vạch', mt='sáng')),
 ],
 [
  dict(say='Tối ấy, thị kiểm lại kho: ba mươi hai thúng thóc vẫn còn nguyên.', b3=dict(KN), c3=goc.dac_ta(KX + 3.4, 2.0, 1.3, 2.4, .3, 36),
       cast=[], kb=K('đặc tả bảng thẻ tre ở kho đêm', 'thẻ tre không thêm vạch rút', mt='tối 243')),
  dict(say='Nồi cháo chung ở sân kho vẫn đỏ lửa cho trẻ con năm làng.', b3=dict(KN), c3=goc.toan(KX + .3, .9, xa=7.5, cao=2.8, lech=1.0, day=.8),
       cast=[C('me', KK(-1.8, .5), expr='happy', tag=False), C('thi', KK(2.2, .6), face=-1, expr='happy', tag=False)],
       kb=K('toàn cảnh sân kho đêm, đống lửa nấu cháo', 'bà cụ Tứ và thị nấu cháo', 'bà cụ Tứ, thị', 'tối', 'lửa tí tách')),
  dict(say='Bà cụ Tứ múc cháo, nói khẽ: đói thì đói chung, no thì no chung.', b3=dict(KN), c3=goc.can(KX - 1.8, .5, lech=-.8),
       cast=[C('me', KK(-1.8, .5), expr='happy')], kb=K('cận bà cụ Tứ', 'bà mỉm cười', mt='tối')),
  dict(say='Chặn được thuyền, chặn được xe, nhưng không chặn được người ta đùm bọc nhau.', b3=dict(KN), c3=goc.can(KX + 2.2, .6, lech=.8),
       cast=[C('thi', KK(2.2, .6), face=-1, expr='happy', act=[[0, 'gat']])], kb=K('cận thị', 'thị gật đầu', mt='tối', am='nhạc ấm')),
  dict(say='Bè khoai vẫn nằm im dưới bến, nhưng chưa một nhà nào phải bỏ bãi bồi mà đi.', b3=dict(KN), c3=goc.thap(KX - 1.8, .5),
       cast=[C('me', KK(-1.8, .5), expr='normal')], kb=K('góc thấp bà cụ Tứ', 'bà nhìn ra xa', mt='tối')),
 ],
 [
  dict(say='Đêm hai trăm bốn mươi tư, ông lái đò hớt hải gọi tôi ra bến.', b3=dict(BKN), c3=goc.lia(VX - 1.0, VX - 3.8, y=4.5, xa=5.0),
       cast=[C('ld', V(0.0, 4.5), wto=[VX - 3.6, 4.5], mv=.9, face=-1, expr='surprised')],
       kb=K('lia theo ông lái đò chạy tới', 'ông chạy hớt hải', 'ông lái đò', 'đêm 244', 'sóng')),
  dict(say='Lính gác bến tỉnh bỏ đi hết rồi! Kho Tham Kỳ đóng cửa im ỉm.', b3=dict(BKN), c3=goc.can(VX - 3.6, 4.5, lech=-.8),
       cast=[C('ld', V(-3.6, 4.5), face=-1, expr='surprised', act=[[0, 'vay']])], kb=K('cận ông lái đò', 'ông vung tay', mt='đêm', am='nhạc căng')),
  dict(say='Xa xa phía phủ, tiếng trống và tiếng người hô vang suốt đêm.', b3=dict(BKN), c3=goc.toan(VX - 6.0, 4.6, xa=10, cao=3.0, lech=-1.2, day=1.5),
       cast=[C('toi', V(-6.0, 4.5), expr='surprised', tag=False), C('ld', V(-3.6, 4.5), face=-1, expr='normal', tag=False)],
       kb=K('toàn cảnh bến đêm', 'hai người nhìn về phía phủ', 'ông lái đò', 'đêm', 'trống xa')),
  dict(say='Tôi biết ngày ấy đã đến. Lịch sử đang rẽ sang một khúc quanh lớn.', b3=dict(BKN), c3=goc.thap(VX - 6.0, 4.5),
       cast=[C('toi', V(-6.0, 4.5), expr='happy')], kb=K('góc thấp Tràng', 'Tràng ngẩng nhìn', mt='đêm', am='nhạc treo, CÒN TIẾP')),
 ],
]
P = P_
KIEM = ['Nối móc câu tập 41: sáng 237 ở bến, bè khoai nằm im; Tham Kỳ cho gia nhân + lính chặn bến tỉnh lẫn miệng lạch cũ, không hạt thóc nào ra vào bãi bồi.',
        'Tính sổ kho: còn 32 thúng thóc + 2 bồ khoai khô (kho ~3/4 sau 9 nhà rút ở tập 40), năm làng hơn 400 miệng ăn, giáp hạt còn hơn 1 tháng. Luật kho cũ (tập 37): trẻ con, người già, người ốm trước; người khoẻ ăn độn, thóc chỉ nấu cháo trẻ.',
        'Tham Kỳ dán cáo thị mới ở cột đấu chợ: bỏ bãi bồi lên kho tỉnh làm thuê thì được vay thóc – chặn đường để năm làng đói mà tự tan.',
        'Muối: chủ thuyền muối kẹt ở bến (7 thúng muối trên bờ – vật 3D muoi_bo), đổi muối lấy công (đội vận chuyển sửa thuyền, thị vá buồm); chia 5 làng bằng ống đấu chung; làng chài xát muối phơi cá khô để cả tháng.',
        'Giá đỗ (nối tập 9): ủ trong kho thấp tối mát, đỗ xanh ngâm nước ấm, thúng lót lá chuối; mẻ đầu ủ chặt, nóng hầm → thối; sửa: tưới nước lạnh ngày 3 lần, để thoáng hơi.',
        'Thất bại: đêm 240 Lù + Khoát gánh muối qua đường mòn đồi sang làng trên, gia nhân nhà Chánh rình ở đỉnh dốc thu cả muối lẫn khoai – Khoát đã khai lối mòn với quản Tuất từ trước (nối tập 41).',
        'Cao trào: bà cụ Tứ «không ai chặn được đàn bà đi chợ»; cáo thị chỉ chặn bè, xe, hàng buôn – mỗi nhà một người, mang vừa đủ ăn, đi thăm họ hàng; phiên 243 hàng trăm người đi bộ qua đê, gia nhân không giữ được.',
        'Kết quả: chợ đổi hàng bằng bơ gạo, không ai vay thóc Tham Kỳ; kho vẫn 32 thúng; nồi cháo chung cho trẻ năm làng. Không bạo lực.',
        'Móc câu tập 43 «Cuộc cách mạng ngoài sức tưởng tượng»: đêm 244 lính gác bến tỉnh bỏ đi, kho Tham Kỳ đóng cửa, phía phủ trống và tiếng hô suốt đêm (chưa nêu mốc có ngày tháng – tập 43 kể mốc thật có nguồn).']
SO = ('Ngày 237–244. Sáng 237: miệng lạch cũ có 2 gia nhân + lính tỉnh gác, «bè nào qua tịch thu hết»; Tràng giữ Lù không xông lên. Trưa 237: 3 chìa mở kho – còn 32 thúng thóc + 2 bồ khoai khô, năm làng hơn 400 miệng ăn, giáp hạt còn hơn 1 tháng; '
      'trẻ con, người già, người ốm trước; người khoẻ ăn độn khoai rau cá, thóc chỉ nấu cháo trẻ. Chiều 238: cáo thị mới ở cột đấu chợ – bỏ bãi bồi lên kho tỉnh làm thuê thì được vay thóc; người lĩnh canh hết gạo. '
      'Sáng 239: chủ thuyền muối kẹt ở bến, 7 thúng muối đổi lấy công (đội vận chuyển sửa thuyền, thị vá buồm), chia 5 làng bằng ống đấu; làng chài xát muối phơi cá khô. 239–242: giá đỗ ủ ở kho thấp (mẻ đầu thối vì ủ chặt, sửa tưới nước lạnh 3 lần/ngày, để thoáng). '
      'Đêm 240: Lù + Khoát gánh muối qua đường mòn đồi, gia nhân nhà Chánh thu cả muối lẫn khoai ở đỉnh dốc (Khoát đã khai lối mòn từ trước). Sáng 241: bà cụ Tứ «không ai chặn được đàn bà đi chợ»; năm làng hẹn mỗi nhà một người mang vừa đủ ăn. '
      'Sáng 243: phiên chợ đi bộ – hàng trăm người qua đê, gia nhân không giữ được; đổi theo bơ gạo, không ai vay thóc Tham Kỳ. Tối 243: kho vẫn 32 thúng; nồi cháo chung cho trẻ ở sân kho. '
      'Đêm 244: lính gác bến tỉnh bỏ đi, kho Tham Kỳ đóng cửa, phía phủ trống + tiếng hô suốt đêm (tập 43).')

def tts(x):
    for n in sorted(NAMES, key=len, reverse=True):
        x = re.sub(r'(?<!\[\[)(?<![\wÀ-ỹ])' + re.escape(n) + r'(?![\wÀ-ỹ])(?!\]\])', '[[' + n + ']]', x)
    return x


S = []
for seg in P:
    seen = set()
    for s in seg:
        s = dict(s); s.pop('kb', None); s['type'] = 'vv'; s['bg'] = 'san'
        assert 'c3' in s
        if LAND and s['c3']['l0'] >= 28:   # khung ngang thấp: cận/thấp bớt chật, người không bị phụ đề che
            s['c3'] = dict(s['c3'], l0=round(s['c3']['l0'] * .75, 1), l1=round(s['c3']['l1'] * .75, 1))
        cs = []
        for c in s.get('cast', []):
            c = dict(c)
            if 'tag' not in c:
                if c['c'] in seen: c['tag'] = False
                else: seen.add(c['c'])
            cs.append(c)
        s['cast'] = cs; s['tts'] = tts(s['say']); S.append(s)
sp = dict(style='vv', full=True, dao_dien=False, grade='none', format='landscape' if LAND else 'vertical', title='Vợ nhặt', part=f'(Tập {N})',
          series='LIÊN THIÊN – XUYÊN KHÔNG', badge=f'TẬP {N}', hook_text='Xuyên không thành anh Tràng', end_text='CÒN TIẾP', tts=True, speed=0.9,
          tag=f'lt-xkvn{N}' + ('n' if LAND else 'd'), cast=CAST, shots=S,
          thumb=dict(text='Làng bị phong toả', hl='phong toả', sub='Xuyên không – Vợ nhặt', badge=f'TẬP {N}'),
          b3d=dict(set='xuong', kho=1, van=1, cho=1, lens_mul=1.0 if LAND else 1.25))
os.makedirs(OUT, exist_ok=True)
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w', encoding='utf-8'), ensure_ascii=False)
if __name__ == '__main__':
    for i, s in enumerate(S):
        for q in re.split(r'(?<=[.?!…])\s+', s['say']):
            if len(q.split()) > 20: print('CÂU DÀI', i, q)
        if i and S[i - 1]['c3'] == s['c3']: print('TRÙNG GÓC', i)
    print(len(S), 'cảnh', sum(len(s['say'].split()) for s in S), 'từ')
