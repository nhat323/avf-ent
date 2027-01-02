"""LIÊN THIÊN 2.5D – Vợ nhặt, Tập 43 «Cuộc cách mạng ngoài sức tưởng tượng» (2/1/2027 lượt 10:23). Ý 39: biến động lịch sử 1945.
Mốc thật (≥ 2 nguồn): 15/8/1945 Nhật hoàng tuyên bố đầu hàng Đồng minh; 19/8/1945 Hà Nội mít tinh ở Nhà hát Lớn, giành chính quyền;
Tổng khởi nghĩa giành chính quyền cả nước trong khoảng 15 ngày cuối tháng Tám; phong trào phá kho thóc Nhật cứu đói. Tràng không đổi mốc nào.
Hư cấu: Tham Kỳ trốn, kho Tham Kỳ (nhà phố VX+46.5) được mở, anh tự vệ, ban cứu đói năm làng, quản Tuất giả danh.
Bối cảnh 3D: bến đêm/ngày (VX 360), PHỐ TỈNH có cờ + kho Tham Kỳ mở (VX+30..48), chợ bãi bồi ngày/đêm có cờ (CX −60), kho chung có cờ (KX 470).
Vật 3D mới: lang1945.cach_mang (co_pho, co_nha, kho_tk, bao_tk, thoc_vai, co_cho, co_kho); vv_chibi do='co' (cờ cầm tay).
Móc câu tập 44: ban cứu đói huyện xin xưởng rèn cuốc làm guồng không công, lái buôn đặt 500 tấm vải + 2 máy xay trả bạc trắng – xưởng chỉ làm được một.
python3 xk_vo_nhat_t43_3d.py <thu_muc> [landscape] -> spec.json
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'b3d'))
import goc
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
LAND = len(sys.argv) > 2 and sys.argv[2] == 'landscape'
N = 43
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
TENTAP = 'Cuộc cách mạng ngoài sức tưởng tượng'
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
CAST['tv'] = dict(tag='ANH TỰ VỆ', toc='ngan', mau_toc='#1c1a18', da='#b07c50', ao='#4e5a3a', quan='#3a3630')   # tập 43, hư cấu
PT = dict(co_pho=1, co_nha=1, kho_tk=1, bao_tk=1)                                                   # phố tỉnh cắm cờ, kho Tham Kỳ mở
PTV = dict(PT, thoc_vai=1)                                                                           # thóc vãi trên đường
CMC = dict(cho_leu=1, cho_vang=1, cho_dau=1, cao_thi=1)                                              # chợ sáng, còn cáo thị
CHN = dict(cho_leu=1, cho_vang=1, cho_dau=1, co_cho=1, dem=1, dem_exp=-.8, dem_op=.26, am=.14, lua=[[CX + .2, 1.0, .05, .55, .6]])   # đêm mít tinh, đống lửa
KCO = dict(KDY, co_kho=1)                                                                            # kho chung có cờ
KCN = dict(KN, co_kho=1)                                                                             # kho đêm đống lửa, có cờ
BKD = dict(BK)
TEN = ['Tin từ bến tỉnh (đêm)', 'Ông mõ và những mốc tôi nhớ (sáng hôm sau)', 'Kho Tham Kỳ mở cửa', 'Chia thóc có luật',
       'Tấm vải đỏ của quản Tuất', 'Thóc về năm làng', 'Đêm lửa ở chợ bãi bồi', 'Hai lời đề nghị (khuya)']
P_ = [
 [
  dict(say='Tôi là người xuyên không vào thân anh Tràng.', b3=dict(BKN), c3=goc.toan(VX - 6.0, 4.6, xa=10, cao=3.0, lech=-1.2, day=1.5),
       cast=[C('toi', V(-6.0, 4.5), expr='normal', tag=False), C('ld', V(-3.6, 4.5), face=-1, expr='surprised', tag=False)],
       kb=K('toàn cảnh bến đêm', 'Tràng và ông lái đò trên bờ', 'ông lái đò', 'đêm', 'trống xa')),
  dict(say='Tập trước, năm làng đi bộ qua vòng vây. Rồi một đêm, lính gác bến tỉnh bỏ đi hết.', b3=dict(BKN), c3=goc.dac_ta(VX - 8.0, 8.3, .3, 4.2, 1.6, 28),
       cast=[], kb=K('đặc tả bè khoai dưới bến đêm', 'bè nổi im', mt='đêm')),
  dict(say='Ông lái đò thở hổn hển: người trên tỉnh về kể, Nhật đầu hàng rồi!', b3=dict(BKN), c3=goc.can(VX - 3.6, 4.5, lech=-.8),
       cast=[C('ld', V(-3.6, 4.5), face=-1, expr='surprised', act=[[0, 'vay']])], kb=K('cận ông lái đò', 'ông vung tay', mt='đêm', am='nhạc căng')),
  dict(say='Tôi đứng lặng. Sách sử ghi: ngày mười lăm tháng Tám năm 1945, Nhật hoàng tuyên bố đầu hàng Đồng minh.', b3=dict(BKN), c3=goc.thap(VX - 6.0, 4.5),
       cast=[C('toi', V(-6.0, 4.5), expr='surprised')], kb=K('góc thấp Tràng', 'Tràng đứng lặng', mt='đêm', am='nhạc treo')),
  dict(say='Trong truyện của Kim Lân, anh Tràng chỉ kịp thấy đám người đói và lá cờ đỏ trong đầu.', b3=dict(BKN), c3=goc.can(VX - 6.0, 4.5, lech=.8),
       cast=[C('toi', V(-6.0, 4.5), expr='normal')], kb=K('cận Tràng', 'Tràng nhớ nguyên tác', mt='đêm')),
  dict(say='Lần này, tôi sẽ được đứng giữa những ngày ấy, tận mắt.', b3=dict(BKN), c3=goc.nghieng(VX - 4.8, 4.5, ben=1),
       cast=[C('toi', V(-6.0, 4.5), expr='happy'), C('ld', V(-3.6, 4.5), face=-1, expr='happy', act=[[0, 'gat']])], kb=K('Tràng và ông lái đò', 'ông lái đò gật', 'ông lái đò', 'đêm')),
 ],
 [
  dict(say='Sáng hôm sau, ông mõ chạy về chợ bãi bồi, tay không cầm mõ thúc thuế.', b3=dict(CMC), c3=goc.toan(CX + .3, .5, xa=9.5, cao=3.2, lech=1.0, day=1.5),
       cast=[C('toi', M(-3.4, .4), expr='normal', tag=False), C('lc', M(-1.6, .5), expr='normal', tag=False), C('mo', M(.3, .8), expr='happy', tag=False), C('bh', M(2.2, .6), face=-1, expr='surprised', tag=False)],
       kb=K('toàn cảnh chợ sáng, cáo thị còn trên cột', 'ông mõ chạy về', 'người lĩnh canh, ông mõ, bà hàng nước', 'sáng hôm sau', 'gà gáy')),
  dict(say='Ông kể: trên phủ, người ta mít tinh, treo cờ đỏ sao vàng, lính khố xanh nộp súng.', b3=dict(CMC), c3=goc.can(CX + .3, .8, lech=.8),
       cast=[C('mo', M(.3, .8), expr='happy', act=[[0, 'vay']])], kb=K('cận ông mõ', 'ông mõ kể, tay vung', mt='sáng')),
  dict(say='Người lĩnh canh bước tới bảng gỗ, giật phăng tờ cáo thị của Tham Kỳ.', b3=dict(CMC), c3=goc.trung(CX + .8, .8, lech=-.8, xa=4.2),
       cast=[C('lc', M(.4, .9), expr='angry', act=[[0, 'dap']])], kb=K('người lĩnh canh trước bảng cáo thị', 'anh ấy giật tờ giấy', mt='sáng')),
  dict(say='Bà hàng nước hỏi ngay: thế thóc trong kho Tham Kỳ, giờ ai giữ?', b3=dict(CMC), c3=goc.can(CX + 2.2, .6, lech=-.8),
       cast=[C('bh', M(2.2, .6), face=-1, expr='surprised')], kb=K('cận bà hàng nước', 'bà tròn mắt', mt='sáng')),
  dict(say='Tôi nhớ tiếp: ngày mười chín tháng Tám, Hà Nội mít tinh ở Nhà hát Lớn, rồi giành chính quyền.', b3=dict(CMC), c3=goc.can(CX - 3.4, .4, lech=.8),
       cast=[C('toi', M(-3.4, .4), expr='normal')], kb=K('cận Tràng', 'Tràng nhớ sách sử', mt='sáng')),
  dict(say='Chỉ trong khoảng mười lăm ngày cuối tháng Tám, chính quyền cả nước về tay nhân dân.', b3=dict(CMC), c3=goc.dac_ta(CX + 1.3, 2.0, 1.5, 1.6, .1, 40),
       cast=[], kb=K('đặc tả bảng cáo thị ở cột đấu', 'bảng gỗ', mt='sáng', am='nhạc trang trọng')),
  dict(say='Tôi không đổi được một ngày nào trong những mốc ấy, và cũng không nên đổi.', b3=dict(CMC), c3=goc.thap(CX - 3.4, .4),
       cast=[C('toi', M(-3.4, .4), expr='normal')], kb=K('góc thấp Tràng', 'Tràng ngẩng nhìn', mt='sáng')),
  dict(say='Nhưng tôi lo: người đói cả năm mà ùa vào kho, thóc sẽ vãi, người yếu sẽ bị xô ngã.', b3=dict(CMC), c3=goc.can(CX - 3.4, .4, lech=-.8, xa=2.4, l=40),
       cast=[C('toi', M(-3.4, .4), expr='sad')], kb=K('cận Tràng', 'Tràng nhíu mày', mt='sáng')),
  dict(say='Tôi gọi Lù với ông cụ làng trên, đi ngay lên tỉnh.', b3=dict(CMC), c3=goc.nghieng(CX - 2.6, .5, ben=-1),
       cast=[C('toi', M(-3.4, .4), expr='normal', act=[[0, 'vay']]), C('lu', M(-1.8, .6), face=-1, expr='normal', act=[[0, 'gat']])], kb=K('Tràng gọi Lù', 'Lù gật', 'Lù', 'sáng')),
 ],
 [
  dict(say='Phố tỉnh hôm ấy khác hẳn. Nhà nào cũng cắm cờ đỏ sao vàng trước cửa.', b3=dict(PT), c3=goc.toan(VX + 38.0, 1.0, xa=10, cao=3.0, lech=-1.0, day=1.5),
       cast=[C('d1', V(34.6, .4), do='co', expr='happy', tag=False), C('d2', V(36.4, .9), expr='happy', tag=False), C('d3', V(39.8, .4), face=-1, expr='happy', tag=False), C('d1', V(41.6, .9), face=-1, do='co', expr='happy', tag=False)],
       kb=K('toàn cảnh phố tỉnh cắm cờ', 'người đi trên phố', 'dân phố', 'ngày', 'tiếng hô xa')),
  dict(say='Trên cột tre cao trước hiệu buôn, lá cờ lớn nhất phố treo giữa trời.', b3=dict(PT), c3=goc.c3((VX + 38.0, -2.4, 3.6), (VX + 39.0, 2.2, 5.2), (VX + 38.4, -2.0, 3.8), (VX + 39.0, 2.2, 5.3), 30, 33),
       cast=[], kb=K('góc hất lên lá cờ lớn', 'lá cờ trên cột tre', mt='ngày', am='nhạc trang trọng')),
  dict(say='Dòng người từ các làng đổ về, vừa đi vừa hô, chẳng ai bảo ai.', b3=dict(PT), c3=goc.lia(VX + 33.2, VX + 36.8, y=.6, xa=5.0),
       cast=[C('d2', V(32.4, .6), wto=[VX + 36.0, .6], mv=.6, expr='happy', do='co', tag=False), C('d3', V(34.0, .6), wto=[VX + 37.6, .6], mv=.6, expr='happy', tag=False)],
       kb=K('lia theo dòng người', 'người đi, cờ trên tay', 'dân làng', 'ngày', 'tiếng hô')),
  dict(say='Người làm thuê trong kho kể: Tham Kỳ trốn khỏi tỉnh từ đêm, mang theo cả két bạc.', b3=dict(PT), c3=goc.can(VX + 44.4, .6, lech=.8),
       cast=[C('d2', V(44.4, .6), expr='normal', act=[[0, 'lac']])], kb=K('cận người làm thuê', 'anh ta lắc đầu', mt='ngày')),
  dict(say='Anh tự vệ đứng chắn trước kho Tham Kỳ, cửa kho mở toang.', b3=dict(PT), c3=goc.trung(VX + 46.5, .7, lech=.8, xa=5.2),
       cast=[C('tv', V(46.5, .7), do='co', expr='normal')], kb=K('trung cảnh anh tự vệ trước kho mở', 'anh đứng chắn', 'anh tự vệ', 'ngày')),
  dict(say='Bên trong, bao thóc chất cao quá đầu người, thóc găm từ mùa trước.', b3=dict(PT), c3=goc.dac_ta(VX + 46.5, 2.1, .5, 2.8, .9, 32),
       cast=[], kb=K('đặc tả đống bao thóc trước cửa kho', 'bao thóc chất cao', mt='ngày')),
  dict(say='Người đói ngoài đường chen nhau xô vào. Một bao rách toạc, thóc đổ tràn mặt đường.', b3=dict(PTV), c3=goc.dac_ta(VX + 46.2, 1.2, .05, 2.0, 1.4, 34),
       cast=[], kb=K('đặc tả thóc vãi trên đường lát đá', 'thóc tràn mặt đường', mt='ngày', am='ồn ào')),
  dict(say='Một bà cụ bị đẩy, suýt ngã. Lù lao tới đỡ kịp.', b3=dict(PTV), c3=goc.nghieng(VX + 44.1, .5, ben=1),
       cast=[C('d3', V(43.4, .5), expr='scared'), C('lu', V(44.8, .5), face=-1, expr='surprised', act=[[0, 'nhay']])], kb=K('Lù đỡ bà cụ', 'Lù lao tới', 'bà cụ', 'ngày')),
  dict(say='Anh tự vệ hô khản cổ mà không ai nghe. Chẳng có sổ sách, chẳng biết chia ai trước.', b3=dict(PTV), c3=goc.can(VX + 46.5, .7, lech=-.8),
       cast=[C('tv', V(46.5, .7), do='co', expr='sad', act=[[0, 'vay']])], kb=K('cận anh tự vệ', 'anh vung tay hô', mt='ngày')),
 ],
 [
  dict(say='Tôi bước lên bậc kho, nói to: năm làng bãi bồi chia thóc có luật, chưa ai đói thêm.', b3=dict(PTV), c3=goc.can(VX + 48.0, .6, lech=.8),
       cast=[C('toi', V(48.0, .6), face=-1, expr='normal', act=[[0, 'vay']])], kb=K('cận Tràng', 'Tràng nói to', mt='ngày')),
  dict(say='Trẻ con, người già, người ốm nhận trước. Mỗi xóm cử một người, nhận theo số miệng ăn.', b3=dict(PTV), c3=goc.nghieng(VX + 47.25, .65, ben=1),
       cast=[C('tv', V(46.5, .7), do='co', expr='normal'), C('toi', V(48.0, .6), face=-1, expr='normal', act=[[0, 'gat']])], kb=K('anh tự vệ và Tràng', 'Tràng giải thích', 'anh tự vệ', 'ngày')),
  dict(say='Ông cụ làng trên gõ gậy xuống đá: tôi đứng ra làm chứng cho năm làng.', b3=dict(PTV), c3=goc.can(VX + 44.8, .6, lech=-.8),
       cast=[C('ln', V(44.8, .6), expr='normal', act=[[0, 'gat']])], kb=K('cận ông cụ làng trên', 'ông gõ gậy', mt='ngày')),
  dict(say='Anh tự vệ nhìn tôi một lúc, rồi gật đầu. Đám đông im dần.', b3=dict(PTV), c3=goc.can(VX + 46.5, .7, lech=.8, xa=2.4, l=40),
       cast=[C('tv', V(46.5, .7), do='co', expr='happy', act=[[0, 'gat']])], kb=K('cận anh tự vệ', 'anh gật đầu', mt='ngày', am='nhạc lắng')),
  dict(say='Lù chạy về bãi bồi, gọi thị mang bó thẻ tre và ống đấu chung lên.', b3=dict(PTV), c3=goc.lia(VX + 44.0, VX + 40.4, y=.6, xa=5.0),
       cast=[C('lu', V(44.4, .6), wto=[VX + 40.0, .6], mv=1.1, run=1, face=-1, expr='normal')], kb=K('lia theo Lù chạy', 'Lù chạy', mt='ngày')),
  dict(say='Chiều ấy, thị ngồi trước kho. Mỗi xóm nhận một thẻ tre khắc dấu riêng.', b3=dict(PT), c3=goc.can(VX + 45.2, .8, lech=.8),
       cast=[C('thi', V(45.2, .8), pose='ngoi', expr='normal')], kb=K('cận thị ngồi phát thẻ', 'thị khắc thẻ', mt='chiều')),
  dict(say='Đong bằng ống đấu, đọc to từng số. Hàng người dài mà không ai chen.', b3=dict(PT), c3=goc.toan(VX + 47.0, .9, xa=8.0, cao=2.8, lech=1.0, day=1.0),
       cast=[C('thi', V(45.2, .8), pose='ngoi', expr='happy', tag=False), C('d1', V(46.6, .3), face=-1, expr='happy', tag=False), C('d2', V(48.0, .5), face=-1, expr='happy', tag=False), C('d3', V(49.4, .3), face=-1, expr='normal', tag=False)],
       kb=K('toàn cảnh hàng người trước kho', 'người xếp hàng', 'dân làng', 'chiều', 'tiếng đọc số')),
  dict(say='Bà cụ lúc nãy được đỡ ra chỗ mát, uống ngụm nước, rồi nhận bơ thóc đầu tiên.', b3=dict(PT), c3=goc.can(VX + 43.4, .5, lech=-.8),
       cast=[C('d3', V(43.4, .5), expr='happy', act=[[0, 'gat']])], kb=K('cận bà cụ nhận thóc', 'bà gật đầu', mt='chiều')),
 ],
 [
  dict(say='Đang chia thì quản Tuất chen lên, tay áo buộc một mảnh vải đỏ.', b3=dict(PT), c3=goc.lia(VX + 42.6, VX + 44.6, y=.5, xa=5.0),
       cast=[C('tu', V(42.2, .5), wto=[VX + 44.6, .5], mv=.7, expr='happy')], kb=K('lia theo quản Tuất chen lên', 'hắn đi tới', 'quản Tuất', 'chiều')),
  dict(say='Hắn nói to: tôi là người của cách mạng, sổ chia thóc phải để tôi giữ.', b3=dict(PT), c3=goc.can(VX + 44.6, .5, lech=.8),
       cast=[C('tu', V(44.6, .5), expr='happy', act=[[0, 'vay']])], kb=K('cận quản Tuất', 'hắn vung tay', mt='chiều', am='nhạc căng')),
  dict(say='Hai gia nhân cũ đứng sau hắn, gật gù hùa theo.', b3=dict(PT), c3=goc.trung(VX + 42.5, .5, lech=-.8, xa=4.6),
       cast=[C('gn', V(41.8, .4), expr='happy', act=[[0, 'gat']]), C('gn', V(43.2, .6), expr='happy', tag=False)], kb=K('hai gia nhân', 'chúng gật gù', 'gia nhân', 'chiều')),
  dict(say='Người lĩnh canh bật lên: ông là quản gia nhà Chánh Hợi, năm ngoái ông lấy ruộng nhà tôi!', b3=dict(PT), c3=goc.can(VX + 48.4, .5, lech=-.8),
       cast=[C('lc', V(48.4, .5), face=-1, expr='angry', act=[[0, 'dap']])], kb=K('cận người lĩnh canh', 'anh ấy chỉ tay', mt='chiều')),
  dict(say='Cả hàng người quay lại nhìn hắn. Không ai nói thêm một lời.', b3=dict(PT), c3=goc.trung(VX + 47.3, .4, lech=.8, xa=4.8),
       cast=[C('d1', V(46.6, .3), face=-1, expr='angry'), C('d2', V(48.0, .5), face=-1, expr='angry', tag=False)], kb=K('hàng người quay lại', 'mọi người nhìn', 'dân làng', 'chiều')),
  dict(say='Anh tự vệ hỏi: mảnh vải đỏ trên tay ông, ai trao cho ông?', b3=dict(PT), c3=goc.can(VX + 46.5, .7, lech=-.8, xa=2.4, l=40),
       cast=[C('tv', V(46.5, .7), do='co', expr='angry')], kb=K('cận anh tự vệ', 'anh nhìn thẳng', mt='chiều')),
  dict(say='Quản Tuất lúng túng, lùi dần, rồi lẩn vào đám đông.', b3=dict(PT), c3=goc.lia(VX + 44.2, VX + 41.8, y=.5, xa=5.0),
       cast=[C('tu', V(44.6, .5), wto=[VX + 41.4, .5], mv=.8, face=-1, expr='scared')], kb=K('lia theo quản Tuất lùi đi', 'hắn lẩn đi', 'quản Tuất', 'chiều')),
  dict(say='Thị cất bó thẻ tre vào vạt áo, rồi đọc tiếp số như chưa có gì xảy ra.', b3=dict(PT), c3=goc.can(VX + 45.2, .8, lech=-.8),
       cast=[C('thi', V(45.2, .8), pose='ngoi', expr='happy')], kb=K('cận thị', 'thị bình thản', mt='chiều')),
  dict(say='Tôi hiểu. Khi thời thế đổi, kẻ nhanh chân nhất thường là kẻ chỉ muốn giữ phần mình.', b3=dict(PT), c3=goc.thap(VX + 48.0, .6),
       cast=[C('toi', V(48.0, .6), face=-1, expr='normal')], kb=K('góc thấp Tràng', 'Tràng nhìn theo', mt='chiều')),
 ],
 [
  dict(say='Hai ngày liền, thóc kho Tham Kỳ theo đò và quang gánh về khắp các xóm.', b3=dict(BKD), c3=goc.lia(VX - 4.0, VX - 7.6, y=4.5, xa=5.0),
       cast=[C('lu', V(-3.4, 4.5), wto=[VX - 7.0, 4.5], mv=.6, face=-1, do='ganh', expr='happy'), C('tb', V(-1.8, 4.5), wto=[VX - 5.4, 4.5], mv=.6, face=-1, do='ganh', expr='happy')],
       kb=K('lia theo người gánh thóc ra bến', 'Lù và trai làng bên gánh thóc', 'trai làng bên', 'hai ngày sau', 'sóng')),
  dict(say='Người làng trên gánh thóc qua đường đê, chẳng còn gia nhân nào đứng chặn.', b3=dict(), c3=goc.lia(VX + 2.0, VX + 5.6, y=.8, xa=5.0),
       cast=[C('ln', V(1.4, .8), wto=[VX + 5.0, .8], mv=.6, do='ganh', expr='happy'), C('d2', V(3.0, .8), wto=[VX + 6.6, .8], mv=.6, do='ganh', expr='happy', tag=False)],
       kb=K('lia theo người gánh thóc trên đường', 'hai người gánh thóc', 'dân làng trên', 'ngày', 'bước chân')),
  dict(say='Thóc về tới đâu, thị ghi vạch thẻ tre tới đó. Không nhà nào hơn nhà nào.', b3=dict(KCO), c3=goc.dac_ta(KX + 3.4, 2.0, 1.3, 2.4, .3, 36),
       cast=[], kb=K('đặc tả bảng thẻ tre ở kho chung', 'thẻ tre thêm vạch', mt='ngày')),
  dict(say='Kho chung năm làng vẫn nguyên ba mươi hai thúng, để dành cho mùa giáp hạt.', b3=dict(KCO), c3=goc.toan(KX - 1.2, .9, xa=7.5, cao=2.8, lech=-1.0, day=.8),
       cast=[C('me', KK(-2.6, .5), expr='happy', tag=False), C('be', KK(-1.2, .7), s=.75, expr='happy', tag=False), C('thi', KK(.6, .6), face=-1, expr='happy', tag=False)],
       kb=K('toàn cảnh kho chung có cờ', 'bà cụ Tứ, bé Tí, thị trước kho', 'bà cụ Tứ, bé Tí, thị', 'ngày', 'gió')),
  dict(say='Bà cụ Tứ múc bát cháo đặc đầu tiên cho bé Tí, tay bà run run.', b3=dict(KCO), c3=goc.nghieng(KX - 1.9, .6, ben=-1),
       cast=[C('me', KK(-2.6, .5), do='bat', expr='happy'), C('be', KK(-1.2, .7), s=.75, face=-1, expr='happy')], kb=K('bà cụ Tứ đưa bát cháo cho bé Tí', 'bà đưa bát', 'bé Tí', 'ngày')),
  dict(say='Bé Tí ăn xong, ngửa bát cười: cháo có hạt gạo thật bà ơi!', b3=dict(KCO), c3=goc.c3((KX - 1.6, -1.3, 1.0), (KX - 1.2, .7, .8), (KX - 1.5, -1.0, 1.0), (KX - 1.2, .7, .82), 38, 42),
       cast=[C('be', KK(-1.2, .7), s=.75, face=-1, do='bat', expr='happy', act=[[0, 'nhay']])], kb=K('cận bé Tí', 'bé cười, nhảy', mt='ngày', am='nhạc ấm')),
  dict(say='Thị nhìn lá cờ, kể: ở quê thị, người ta cũng phá kho thóc Nhật chia cho người đói.', b3=dict(KCO), c3=goc.can(KX + .6, .6, lech=.8),
       cast=[C('thi', KK(.6, .6), face=-1, expr='happy')], kb=K('cận thị', 'thị nhìn lên lá cờ', mt='ngày')),
 ],
 [
  dict(say='Tối ấy, người năm làng đốt lửa giữa chợ bãi bồi, dưới lá cờ mới cắm.', b3=dict(CHN), c3=goc.toan(CX + .2, .3, xa=9.5, cao=3.2, lech=1.0, day=1.5),
       cast=[C('ln', M(-2.8, .2), pose='ngoi', expr='happy', tag=False), C('lch', M(-1.4, -.3), pose='ngoi', expr='happy', tag=False), C('lg', M(1.6, -.3), pose='ngoi', face=-1, expr='happy', tag=False), C('tho', M(3.0, .2), pose='ngoi', face=-1, expr='happy', tag=False)],
       kb=K('toàn cảnh chợ đêm, đống lửa, lá cờ', 'người năm làng ngồi quanh lửa', 'ông cụ làng trên, người làng chài, người làng gốm, bác Thọ', 'tối', 'lửa tí tách')),
  dict(say='Ông cụ làng trên đứng dậy: năm làng lập một ban cứu đói chung, ai cũng được nói.', b3=dict(CHN), c3=goc.can(CX - 2.8, .2, lech=-.8),
       cast=[C('ln', M(-2.8, .2), expr='normal', act=[[0, 'vay']])], kb=K('cận ông cụ làng trên', 'ông đứng dậy nói', mt='tối')),
  dict(say='Người làng chài nói trước: làng tôi góp cá khô, đổi lấy thóc giống cho vụ tới.', b3=dict(CHN), c3=goc.can(CX - 1.4, -.3, lech=.8),
       cast=[C('lch', M(-1.4, -.3), pose='ngoi', expr='happy')], kb=K('cận người làng chài', 'ông nói', mt='tối')),
  dict(say='Người làng gốm góp chum đựng nước sạch cho các xóm.', b3=dict(CHN), c3=goc.can(CX + 1.6, -.3, lech=-.8),
       cast=[C('lg', M(1.6, -.3), pose='ngoi', face=-1, expr='happy', act=[[0, 'gat']])], kb=K('cận người làng gốm', 'ông gật', mt='tối')),
  dict(say='Bác Thọ cười khà: còn xưởng tôi rèn cuốc, không lấy công nhà nào đói.', b3=dict(CHN), c3=goc.can(CX + 3.0, .2, lech=.8),
       cast=[C('tho', M(3.0, .2), pose='ngoi', face=-1, expr='happy')], kb=K('cận bác Thọ', 'bác cười', mt='tối')),
  dict(say='Bà cụ Tứ chỉ nói một câu: nhà nào còn đói thì cứ đến kho chung.', b3=dict(CHN), c3=goc.can(CX - .3, -.4, lech=-.8),
       cast=[C('me', M(-.3, -.4), pose='ngoi', expr='happy')], kb=K('cận bà cụ Tứ bên lửa', 'bà nói chậm', mt='tối')),
  dict(say='Rồi cả chợ quay sang nhìn tôi, chờ anh Tràng xưởng bãi bồi nói.', b3=dict(CHN), c3=goc.trung(CX - 4.2, .4, lech=-.8, xa=4.6),
       cast=[C('toi', M(-4.6, .5), expr='surprised')], kb=K('trung cảnh Tràng đứng bên lửa', 'Tràng lúng túng', mt='tối')),
  dict(say='Tôi cứ ngỡ máy móc với tiền bạc mới cứu được cái làng này.', b3=dict(CHN), c3=goc.can(CX - 4.6, .5, lech=.8),
       cast=[C('toi', M(-4.6, .5), expr='normal')], kb=K('cận Tràng', 'Tràng trầm ngâm', mt='tối', am='nhạc trầm')),
  dict(say='Nhưng đêm nay tôi thấy, thứ làm nên ngày mới là hàng trăm con người đứng cạnh nhau.', b3=dict(CHN), c3=goc.thap(CX - 4.6, .5),
       cast=[C('toi', M(-4.6, .5), expr='happy')], kb=K('góc thấp Tràng', 'Tràng mỉm cười', mt='tối')),
  dict(say='Tương lai không chỉ quyết bằng máy móc, tiền bạc. Nó được quyết bằng lòng người.', b3=dict(CHN), c3=goc.c3((CX + 2.6, -2.2, 2.6), (CX + 3.6, 1.95, 3.8), (CX + 2.9, -1.9, 2.7), (CX + 3.6, 1.95, 3.85), 30, 33),
       cast=[], kb=K('góc hất lên lá cờ chợ trong ánh lửa', 'lá cờ trên cột tre', mt='tối', am='nhạc lên')),
 ],
 [
  dict(say='Khuya, tôi về sân kho chung thì thấy hai người đang đợi.', b3=dict(KCN), c3=goc.toan(KX + .3, .9, xa=7.5, cao=2.8, lech=1.0, day=.8),
       cast=[C('tv', KK(-1.8, .5), expr='normal', tag=False), C('lb', KK(2.4, .6), face=-1, expr='normal', tag=False)],
       kb=K('toàn cảnh sân kho đêm, đống lửa', 'anh tự vệ và lái buôn chờ', 'anh tự vệ, lái buôn', 'khuya', 'lửa tí tách')),
  dict(say='Anh tự vệ nói: ban cứu đói cả huyện cần xưởng của anh, rèn cuốc, làm guồng cho các làng.', b3=dict(KCN), c3=goc.can(KX - 1.8, .5, lech=-.8),
       cast=[C('tv', KK(-1.8, .5), expr='normal', act=[[0, 'vay']])], kb=K('cận anh tự vệ', 'anh nói', mt='khuya')),
  dict(say='Mùa giáp hạt sắp tới, cả huyện còn hàng nghìn người thiếu ăn.', b3=dict(KCN), c3=goc.can(KX - 1.8, .5, lech=.8, xa=2.4, l=40),
       cast=[C('tv', KK(-1.8, .5), expr='sad')], kb=K('cận anh tự vệ', 'anh trầm giọng', mt='khuya')),
  dict(say='Lái buôn chợ huyện chìa tờ giấy: năm trăm tấm vải, hai máy xay, trả bằng bạc trắng.', b3=dict(KCN), c3=goc.can(KX + 2.4, .6, lech=.8),
       cast=[C('lb', KK(2.4, .6), face=-1, do='giay', expr='happy')], kb=K('cận lái buôn', 'hắn chìa tờ giấy', mt='khuya')),
  dict(say='Xưởng bãi bồi chỉ đủ người, đủ sắt để làm một trong hai việc.', b3=dict(KCN), c3=goc.nghieng(KX + .3, .6, ben=1),
       cast=[C('toi', KK(.3, .6), expr='sad')], kb=K('Tràng đứng giữa', 'Tràng nhìn hai người', mt='khuya')),
  dict(say='Tôi nhìn ngọn lửa, biết lựa chọn này khó hơn mọi cỗ máy tôi từng làm.', b3=dict(KCN), c3=goc.thap(KX + .3, .6),
       cast=[C('toi', KK(.3, .6), expr='normal')], kb=K('góc thấp Tràng', 'Tràng nhìn lửa', mt='khuya', am='nhạc treo, CÒN TIẾP')),
 ],
]
P = P_
KIEM = ['Nối móc câu tập 42: đêm lính gác bến tỉnh bỏ đi, kho Tham Kỳ đóng cửa, phía phủ trống và tiếng hô; ông lái đò mang tin Nhật đầu hàng.',
        'Mốc thật (≥ 2 nguồn): 15/8/1945 Nhật hoàng tuyên bố đầu hàng Đồng minh (Vietcetera; Luật Minh Khuê); 19/8/1945 mít tinh Nhà hát Lớn, Hà Nội giành chính quyền (Nhân Dân; Bộ Xây dựng); Tổng khởi nghĩa thắng lợi cả nước trong khoảng 15 ngày cuối tháng Tám (Nhân Dân 2 bài); phong trào phá kho thóc Nhật cứu đói (Tuổi Trẻ; VnExpress; Cổng TTĐT Hà Tĩnh).',
        'Nguyên tác (≥ 2 nguồn): cuối truyện Vợ nhặt, thị kể chuyện phá kho thóc Nhật, Tràng thấy đám người đói và lá cờ đỏ bay phấp phới (VietJack; Toplist; Lời giải hay).',
        'Tràng KHÔNG đổi mốc nào – chỉ lo cho người năm làng không ai chết đói giữa ngày vui. Ông mõ kể chuyện mít tinh ở phủ (hư cấu địa phương, không gắn ngày).',
        'Vấn đề: kho Tham Kỳ (hư cấu) mở, Tham Kỳ trốn từ đêm; người đói chen, bao rách, thóc vãi, bà cụ suýt ngã (Lù đỡ) – không bạo lực.',
        'Hành động: luật kho chung năm làng (tập 37) áp cho kho Tham Kỳ – trẻ con, người già, người ốm trước; mỗi xóm cử một người nhận theo số miệng ăn; thẻ tre khắc dấu riêng (tập 41); ống đấu chung.',
        'Bất ngờ: quản Tuất buộc vải đỏ tự xưng người của cách mạng đòi giữ sổ; người lĩnh canh vạch mặt, anh tự vệ hỏi ai trao vải, hắn lẩn đi.',
        'Kết quả: thóc về năm làng theo đò và gánh; kho chung vẫn 32 thúng để dành giáp hạt; cháo đặc cho trẻ; đêm lửa ở chợ lập ban cứu đói năm làng. Ý 39: tương lai không chỉ quyết bằng máy móc, tiền bạc.',
        'Móc câu tập 44 «Lựa chọn của Tràng»: ban cứu đói huyện xin xưởng rèn cuốc, làm guồng; lái buôn đặt 500 tấm vải + 2 máy xay trả bạc trắng; xưởng chỉ đủ sức làm một.']
SO = ('Ngày 245–248 (truyện không gắn số ngày với lịch thật; chỉ nói «những ngày cuối tháng Tám năm ấy»). Đêm 244: ông lái đò báo Nhật đầu hàng; Tràng nhớ mốc 15/8, 19/8, 15 ngày cuối tháng Tám. '
      'Sáng 245: ông mõ về chợ báo phủ mít tinh, treo cờ đỏ sao vàng, lính khố xanh nộp súng; người lĩnh canh giật cáo thị Tham Kỳ. Ngày 245 ở phố tỉnh: nhà nào cũng cắm cờ; Tham Kỳ trốn từ đêm mang két bạc; '
      'kho Tham Kỳ (nhà phố cuối dãy) mở, anh tự vệ (cast tv, hư cấu) chắn cửa; người đói chen, bao rách thóc vãi, Lù đỡ bà cụ; Tràng đề nghị chia theo luật kho chung, ông cụ làng trên làm chứng; chiều thị phát thẻ tre khắc dấu, đong ống đấu. '
      'Quản Tuất buộc vải đỏ đòi giữ sổ, người lĩnh canh vạch mặt, hắn lẩn đi. 246–247: thóc theo đò, gánh về năm làng, thị ghi vạch; kho chung vẫn 32 thúng; bà cụ Tứ múc cháo đặc cho bé Tí; thị kể quê thị cũng phá kho thóc Nhật. '
      'Tối 247: đốt lửa ở chợ bãi bồi dưới cờ, lập BAN CỨU ĐÓI NĂM LÀNG (làng chài góp cá khô đổi thóc giống, làng gốm góp chum nước sạch, bác Thọ rèn cuốc không công nhà đói). '
      'Khuya 247: anh tự vệ xin xưởng cho ban cứu đói huyện; lái buôn đặt 500 tấm vải + 2 máy xay trả bạc trắng – xưởng chỉ làm được một (tập 44).')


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
          thumb=dict(text='Cách mạng tháng Tám', hl='tháng Tám', sub='Xuyên không – Vợ nhặt', badge=f'TẬP {N}'),
          b3d=dict(set='xuong', kho=1, van=1, cho=1, lens_mul=1.0 if LAND else 1.25))
os.makedirs(OUT, exist_ok=True)
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w', encoding='utf-8'), ensure_ascii=False)
if __name__ == '__main__':
    for i, s in enumerate(S):
        for q in re.split(r'(?<=[.?!…])\s+', s['say']):
            if len(q.split()) > 20: print('CÂU DÀI', i, q)
        if i and S[i - 1]['c3'] == s['c3']: print('TRÙNG GÓC', i)
    print(len(S), 'cảnh', sum(len(s['say'].split()) for s in S), 'từ')
