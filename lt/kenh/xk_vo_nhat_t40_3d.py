"""LIÊN THIÊN 2.5D – Vợ nhặt, Tập 40 «Một thế lực không muốn anh tồn tại» (1/1/2027 lượt 00:23). Ý 36: kẻ có quyền muốn kiểm soát lương thực và việc làm ăn.
Phóng tác; THAM KỲ (cast 'tk') là nhân vật hư cấu. Mốc thật: Nhật bắt nhổ lúa trồng đay, thu thóc giá rẻ (1945); Tuyên ngôn Độc lập ghi hơn hai triệu đồng bào chết đói.
Bối cảnh 3D: gian chế tạo (x 690) + Ô TÔ ĐEN mới + bồ giống trong gian; bến sông (VX 360); chợ bãi bồi (CX −60) + CÁO THỊ mới; kho chung (KX 470) + cáo thị vách kho + CÂN THÓC.
Thất bại: chín nhà rút thóc bán vội, kho vơi một phần tư. Móc câu tập 41: Tham Kỳ có danh sách 41 nhà gửi thóc – trong nhóm có người đưa cho hắn, người ấy cũng biết bồ giống ở đâu.
python3 xk_vo_nhat_t40_3d.py <thu_muc> [landscape] -> spec.json
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'b3d'))
import goc
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
LAND = len(sys.argv) > 2 and sys.argv[2] == 'landscape'
N = 40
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
TENTAP = 'Một thế lực không muốn anh tồn tại'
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
TEN = ['Chiếc ô tô đen (227)', 'Lời đề nghị (227)', 'Người đứng sau (228)', 'Tờ cáo thị (230)', 'Chín nhà rút thóc (230)',
       'Ba người giữ chìa (đêm 230)', 'Bồ thóc giống (231)', 'Ngày cân kho (233)', 'Người trong nhóm (đêm 233)']
P_ = [
 [
  dict(say='Tôi là người xuyên không vào thân anh Tràng.', b3=dict(PDC), c3=goc.toan(PX - 5.2, .3, xa=10, cao=3.2, lech=1.2, day=1.5),
       cast=[C('tu', P(-7.4, -.2), pose='cui', expr='normal', tag=False), C('tk', P(-5.8, .2), expr='normal', tag=False), C('toi', P(-3.4, .4), face=-1, expr='surprised', tag=False)],
       kb=K('toàn cảnh sân gian máy, ô tô đen đỗ đầu bãi', 'quản Tuất khom lưng, người áo trắng bước tới', 'quản Tuất, Tham Kỳ', 'chiều 227', 'tiếng máy nổ xa')),
  dict(say='Tập trước, máy nổ ăn than đã chạy, đèn gian máy sáng đều.', b3=dict(PDC), c3=goc.can(PX - 3.4, .4, lech=.8),
       cast=[C('toi', P(-3.4, .4), face=-1, expr='surprised')], kb=K('cận Tràng', 'Tràng nhìn ra đầu bãi', mt='chiều')),
  dict(say='Chiếc ô tô đen bóng đỗ ngay đầu bãi bồi, bụi đường còn bám bánh xe.', b3=dict(PDC), c3=goc.dac_ta(PX - 9.6, .9, .8, 4.2, .9, 32),
       cast=[], kb=K('đặc tả ô tô đen', 'đèn pha, mâm crôm', mt='chiều', am='nhạc căng')),
  dict(say='Người bước xuống mặc com-lê trắng, đeo kính, tay chống cây gậy song.', b3=dict(PDC), c3=goc.can(PX - 5.8, .2, lech=-.8),
       cast=[C('tk', P(-5.8, .2), expr='normal')], kb=K('cận Tham Kỳ', 'hắn chống gậy nhìn quanh', mt='chiều')),
  dict(say='Quản Tuất khom lưng giới thiệu: đây là quan Tham Kỳ, người lo việc thu thóc cả phủ.', b3=dict(PDC), c3=goc.can(PX - 7.4, -.2, lech=.8),
       cast=[C('tu', P(-7.4, -.2), pose='cui', expr='happy')], kb=K('cận quản Tuất', 'Tuất cúi rạp', mt='chiều')),
  dict(say='Ông ta đi một vòng quanh gian máy, lấy gậy gõ gõ lên bánh đà.', b3=dict(PDC), c3=goc.trung(PX - .4, 2.65, lech=.8, xa=4.6),
       cast=[C('tk', P(-1.4, 2.6), expr='normal', act=[[0, 'gat']]), C('toi', P(.8, 2.7), face=-1, expr='normal')], kb=K('Tham Kỳ xem máy, Tràng đứng cạnh', 'hắn gõ gậy', 'Tràng', 'chiều', 'tiếng gõ sắt')),
  dict(say='Máy chạy bằng than, đèn không cần dầu. Anh Tràng giỏi thật.', b3=dict(PDC), c3=goc.can(PX - 1.4, 2.6, lech=-.8),
       cast=[C('tk', P(-1.4, 2.6), expr='happy', act=[[0, 'gat']])], kb=K('cận Tham Kỳ', 'hắn cười mỏng', mt='chiều')),
  dict(say='Giọng ông ta mềm mỏng, nhưng đôi mắt sau cặp kính không cười.', b3=dict(PDC), c3=goc.can(PX + .8, 2.7, lech=.8),
       cast=[C('toi', P(.8, 2.7), face=-1, expr='normal')], kb=K('cận Tràng nghe', 'Tràng dè chừng', mt='chiều', am='nhạc trầm')),
 ],
 [
  dict(say='Ông ta nói chậm rãi: từ nay xưởng, chợ, kho thóc bãi bồi về chung một mối.', b3=dict(PDC), c3=goc.nghieng(PX - .3, 2.65, ben=-1),
       cast=[C('tk', P(-1.4, 2.6), expr='normal', act=[[0, 'vay']]), C('toi', P(.8, 2.7), face=-1, expr='normal')], kb=K('Tham Kỳ ra điều kiện', 'hắn vung tay', 'Tràng', 'chiều')),
  dict(say='Mối ấy là hội buôn thóc của tôi. Anh Tràng về làm quản xưởng, có lương tháng.', b3=dict(PDC), c3=goc.can(PX - 1.4, 2.6, lech=.8),
       cast=[C('tk', P(-1.4, 2.6), expr='happy')], kb=K('cận Tham Kỳ', 'hắn mỉm cười', mt='chiều')),
  dict(say='Quản Tuất chêm vào: thóc trong kho phải bán theo giá quan định.', b3=dict(PDC), c3=goc.can(PX - 3.4, 2.8, lech=.8),
       cast=[C('tu', P(-3.4, 2.8), expr='happy', act=[[0, 'gat']])], kb=K('cận quản Tuất', 'Tuất gật gù', mt='chiều')),
  dict(say='Tôi đáp: thóc trong kho là thóc gửi của năm làng. Tôi không có quyền bán.', b3=dict(PDC), c3=goc.thap(PX + .8, 2.7),
       cast=[C('toi', P(.8, 2.7), face=-1, expr='normal')], kb=K('góc thấp Tràng', 'Tràng đứng thẳng', mt='chiều', am='nhạc lên')),
  dict(say='Tham Kỳ cười nhạt, phủi bụi trên tay áo trắng.', b3=dict(PDC), c3=goc.can(PX - 1.4, 2.6, lech=-1.0, xa=2.4, l=40),
       cast=[C('tk', P(-1.4, 2.6), expr='normal', act=[[0, 'lac']])], kb=K('cận Tham Kỳ', 'hắn phủi tay áo', mt='chiều')),
  dict(say='Năm nay thóc là việc của nhà nước. Ba ngày nữa, tôi cho người đến cân kho.', b3=dict(PDC), c3=goc.trung(PX - .3, 2.65, lech=-.8, xa=4.6),
       cast=[C('tk', P(-1.4, 2.6), tay='chi', expr='angry', act=[[0, 'vay']]), C('toi', P(.8, 2.7), face=-1, expr='normal')], kb=K('Tham Kỳ hăm doạ', 'hắn chỉ gậy', 'Tràng', 'chiều')),
  dict(say='Ô tô đi rồi, bụi còn bay mù đầu bãi. Bác Thọ đứng lặng hồi lâu.', b3=dict(BUI), c3=goc.toan(PX - 4.4, .4, xa=10, cao=3.2, lech=-1.0, day=1.5),
       cast=[C('tho', P(-2.6, .5), expr='sad', tag=False), C('toi', P(-.8, .4), face=-1, expr='normal', tag=False)], kb=K('toàn cảnh sân, bụi mù đầu bãi', 'hai người nhìn theo', 'bác Thọ', 'chiều', 'gió')),
  dict(say='Bác hỏi khẽ: hắn là quan gì mà Chánh Hợi cũng phải cúi đầu?', b3=dict(BUI), c3=goc.can(PX - 2.6, .5, lech=.8),
       cast=[C('tho', P(-2.6, .5), expr='sad', act=[[0, 'lac']])], kb=K('cận bác Thọ', 'bác lo lắng', mt='chiều')),
 ],
 [
  dict(say='Sáng hôm sau, tôi với Lù đi bè lên bến tỉnh dò hỏi.', b3=dict(BM), c3=goc.toan(VX - 6.0, 4.6, xa=10, cao=3.0, lech=-1.2, day=1.5),
       cast=[C('lu', V(-7.6, 4.4), expr='normal', tag=False), C('toi', V(-6.0, 4.5), expr='normal', tag=False), C('tm', V(-3.8, 4.5), face=-1, expr='normal', tag=False)],
       kb=K('toàn cảnh bến tỉnh, thuyền muối', 'Tràng, Lù gặp chủ thuyền muối', 'Lù, chủ thuyền muối', 'sáng 228', 'tiếng sóng')),
  dict(say='Chủ thuyền muối kéo tôi ra sau đống thúng, hạ giọng thì thầm.', b3=dict(BM), c3=goc.trung(VX - 4.9, 4.5, lech=.8, xa=4.6),
       cast=[C('toi', V(-6.0, 4.5), expr='normal'), C('tm', V(-3.8, 4.5), face=-1, expr='normal', act=[[0, 'vay']])], kb=K('hai người nói nhỏ', 'ông lão ngoắc tay', 'chủ thuyền muối', 'sáng')),
  dict(say='Tham Kỳ thầu việc thu thóc cho cả phủ. Kho hắn ở bến tỉnh, thóc chất cao hơn mái nhà.', b3=dict(BM), c3=goc.can(VX - 3.8, 4.5, lech=-.8),
       cast=[C('tm', V(-3.8, 4.5), face=-1, expr='normal')], kb=K('cận chủ thuyền muối', 'ông lão kể', mt='sáng')),
  dict(say='Chủ hiệu buôn, Chánh Hợi, đều ăn theo hắn cả.', b3=dict(BM), c3=goc.nghieng(VX - 3.8, 4.5, ben=1),
       cast=[C('tm', V(-3.8, 4.5), face=-1, expr='angry', act=[[0, 'lac']])], kb=K('góc nghiêng chủ thuyền muối', 'ông lão lắc đầu', mt='sáng')),
  dict(say='Tôi hỏi: hắn gom ngần ấy thóc để làm gì?', b3=dict(BM), c3=goc.can(VX - 6.0, 4.5, lech=.8),
       cast=[C('toi', V(-6.0, 4.5), expr='normal')], kb=K('cận Tràng hỏi', 'Tràng nhíu mày', mt='sáng')),
  dict(say='Ông lão nhổ toẹt: nộp cho lính Nhật, phần còn lại găm đến mùa giáp hạt bán giá cắt cổ.', b3=dict(BM), c3=goc.can(VX - 3.8, 4.5, lech=.8),
       cast=[C('tm', V(-3.8, 4.5), face=-1, expr='angry')], kb=K('cận chủ thuyền muối', 'ông lão bực', mt='sáng')),
  dict(say='Sách sử ghi: năm ấy, quân Nhật bắt dân nhổ lúa trồng đay, thu thóc với giá rẻ mạt.', b3=dict(BM), c3=goc.toan(VX - 15, 4.6, xa=10, cao=3.0, lech=-1.4, day=1.0),
       cast=[], kb=K('toàn cảnh bến sông, thuyền buồm', 'sông lặng', mt='sáng', am='nhạc trầm')),
  dict(say='Sau này, Tuyên ngôn Độc lập ghi: hơn hai triệu đồng bào ta bị chết đói.', b3=dict(BM), c3=goc.can(VX - 6.0, 4.5, lech=-1.0, xa=2.4, l=40),
       cast=[C('toi', V(-6.0, 4.5), expr='sad')], kb=K('cận Tràng lặng người', 'Tràng cúi mặt', mt='sáng')),
  dict(say='Tôi hiểu rồi. Hắn không cần cái xưởng. Hắn cần không ai có thóc, ngoài hắn.', b3=dict(BM), c3=goc.thap(VX - 6.0, 4.5),
       cast=[C('toi', V(-6.0, 4.5), expr='angry')], kb=K('góc thấp Tràng', 'Tràng siết tay', mt='sáng', am='nhạc căng')),
 ],
 [
  dict(say='Ngày hai trăm ba mươi, một tờ cáo thị đóng dấu đỏ dán ngay cạnh cột đấu chợ bãi bồi.', b3=dict(CM), c3=goc.toan(CX + .3, .5, xa=9.5, cao=3.2, lech=1.0, day=1.5),
       cast=[C('toi', M(-3.4, .4), expr='normal', tag=False), C('d1', M(-1.6, .5), expr='surprised', tag=False), C('mo', M(.3, .8), expr='normal', tag=False), C('ln', M(2.2, .6), face=-1, expr='surprised', tag=False)],
       kb=K('toàn cảnh chợ bãi bồi, cáo thị trên bảng gỗ', 'dân làng xúm lại', 'ông mõ, dân làng, người làng trên', 'ngày 230', 'tiếng xì xào')),
  dict(say='Chợ họp phải có giấy phép của phủ. Kho thóc phải khai từng thúng. Ai giấu, tịch thu.', b3=dict(CM), c3=goc.dac_ta(CX + 1.3, 2.0, 1.5, 1.6, .1, 40),
       cast=[], kb=K('đặc tả tờ cáo thị, dấu son đỏ', 'giấy trắng chữ đen', mt='ngày')),
  dict(say='Ông mõ đọc to từng chữ, giọng run run.', b3=dict(CM), c3=goc.can(CX + .3, .8, lech=.8),
       cast=[C('mo', M(.3, .8), expr='sad')], kb=K('cận ông mõ đọc', 'ông mõ run giọng', mt='ngày')),
  dict(say='Có người xì xào: thế thóc gửi kho có bị tịch thu không?', b3=dict(CM), c3=goc.can(CX - 1.6, .5, lech=-.8),
       cast=[C('d1', M(-1.6, .5), expr='scared', act=[[0, 'lac']])], kb=K('cận dân làng lo sợ', 'người kia lắc đầu', mt='ngày')),
  dict(say='Tôi nhìn quanh. Nhiều người không dám nhìn thẳng vào tờ giấy.', b3=dict(CM), c3=goc.can(CX - 3.4, .4, lech=.8),
       cast=[C('toi', M(-3.4, .4), expr='sad')], kb=K('cận Tràng', 'Tràng nhìn quanh', mt='ngày', am='nhạc trầm')),
 ],
 [
  dict(say='Chiều ấy, mấy nhà gánh thúng ra kho, xin rút thóc về bán vội.', b3=dict(KR), c3=goc.toan(KX - .3, .9, xa=7.0, cao=2.6, lech=1.0, day=1.2),
       cast=[C('toi', KK(-3.0, .5), expr='sad', tag=False), C('d1', KK(-1.4, .7), do='ganh', expr='scared', tag=False), C('thi', KK(.6, .5), face=-1, expr='normal', tag=False), C('lu', KK(2.4, .6), face=-1, expr='angry', tag=False)],
       kb=K('toàn cảnh kho chung mở cửa, người gánh thúng', 'dân làng xin rút thóc', 'thị, Lù, dân làng', 'chiều 230', 'tiếng thúng va nhau')),
  dict(say='Một người nói: bán ngay còn được đồng nào hay đồng ấy, để quan cân thì mất trắng.', b3=dict(KR), c3=goc.can(KX - 1.4, .7, lech=.8),
       cast=[C('d1', KK(-1.4, .7), do='ganh', expr='scared')], kb=K('cận dân làng gánh thúng', 'người ấy cúi mặt', mt='chiều')),
  dict(say='Lù đỏ mặt: bán cho ai? Cho chính người của Tham Kỳ chứ ai!', b3=dict(KR), c3=goc.can(KX + 2.4, .6, lech=-.8),
       cast=[C('lu', KK(2.4, .6), face=-1, expr='angry', act=[[0, 'dap']])], kb=K('cận Lù tức giận', 'Lù dậm chân', mt='chiều')),
  dict(say='Thị lặng lẽ chẻ thẻ tre, trả đủ từng thúng, không giữ một nhà nào.', b3=dict(KR), c3=goc.can(KX + .6, .5, lech=.8),
       cast=[C('thi', KK(.6, .5), face=-1, expr='sad')], kb=K('cận thị trả thóc', 'thị chẻ thẻ tre', mt='chiều')),
  dict(say='Đến tối, chín nhà đã rút. Kho vơi đi gần một phần tư.', b3=dict(KR), c3=goc.dac_ta(KX, 2.6, 1.4, 3.2, .4, 32),
       cast=[], kb=K('đặc tả cửa kho mở, bồ vơi', 'bồ thóc thấp xuống', mt='chạng vạng', am='nhạc hụt')),
  dict(say='Tôi bảo Lù: thóc của ai, người ấy quyết. Giữ người bằng lòng tin, không bằng ổ khoá.', b3=dict(KR), c3=goc.can(KX - 3.0, .5, lech=.8),
       cast=[C('toi', KK(-3.0, .5), expr='normal', act=[[0, 'gat']])], kb=K('cận Tràng', 'Tràng điềm tĩnh', mt='chạng vạng')),
 ],
 [
  dict(say='Đêm ấy, ba người giữ chìa họp ở sân kho: ông cụ làng trên, người làng chài, bà cụ Tứ.', b3=dict(KN), c3=goc.toan(KX + .3, .5, xa=8.0, cao=2.8, lech=-1.0, day=1.5),
       cast=[C('ln', KK(-2.4, .3), pose='ngoi', expr='normal', tag=False), C('me', KK(-.8, .0), pose='ngoi', expr='sad', tag=False), C('lch', KK(1.4, .1), pose='ngoi', face=-1, expr='normal', tag=False), C('toi', KK(3.0, .4), face=-1, expr='normal', tag=False)],
       kb=K('toàn cảnh sân kho đêm, đống lửa', 'mọi người ngồi quanh lửa', 'ông cụ làng trên, bà cụ Tứ, người làng chài', 'đêm 230', 'lửa lách tách')),
  dict(say='Ông cụ làng trên gõ gậy: cân rồi thì họ đong đi, có bao giờ trả lại.', b3=dict(KN), c3=goc.can(KX - 2.4, .3, lech=.8),
       cast=[C('ln', KK(-2.4, .3), pose='ngoi', expr='angry', act=[[0, 'gat']])], kb=K('cận ông cụ làng trên', 'ông gõ gậy', mt='đêm')),
  dict(say='Bà cụ Tứ nói chậm: năm đói trước, làng không còn một hạt để cứu nhau.', b3=dict(KN), c3=goc.can(KX - .8, .0, lech=-.8),
       cast=[C('me', KK(-.8, .0), pose='ngoi', expr='sad')], kb=K('cận bà cụ Tứ', 'bà nhìn lửa', mt='đêm', am='nhạc trầm')),
  dict(say='Người làng chài hỏi nhỏ: hay mình giấu thóc đi?', b3=dict(KN), c3=goc.can(KX + 1.4, .1, lech=.8),
       cast=[C('lch', KK(1.4, .1), pose='ngoi', face=-1, expr='scared')], kb=K('cận người làng chài', 'người ấy thì thầm', mt='đêm')),
  dict(say='Tôi lắc đầu. Giấu cả kho thì họ có cớ lục từng nhà, bắt từng người.', b3=dict(KN), c3=goc.can(KX + 3.0, .4, lech=-.8),
       cast=[C('toi', KK(3.0, .4), face=-1, expr='normal', act=[[0, 'lac']])], kb=K('cận Tràng', 'Tràng lắc đầu', mt='đêm')),
  dict(say='Kho này có tên bốn mươi mốt nhà gửi. Nó không phải kho của riêng ai.', b3=dict(KN), c3=goc.trung(KX + 2.2, .25, lech=.8, xa=4.6),
       cast=[C('lch', KK(1.4, .1), pose='ngoi', face=-1, expr='normal'), C('toi', KK(3.0, .4), face=-1, expr='normal', act=[[0, 'vay']])], kb=K('Tràng nói với mọi người', 'Tràng giơ tay', 'người làng chài', 'đêm')),
  dict(say='Ngày họ đến cân, người năm làng cùng ra đứng xem. Đông người thì khó làm càn.', b3=dict(KN), c3=goc.thap(KX + 3.0, .4),
       cast=[C('toi', KK(3.0, .4), face=-1, expr='happy')], kb=K('góc thấp Tràng', 'Tràng quả quyết', mt='đêm', am='nhạc lên')),
  dict(say='Bà cụ Tứ gật đầu. Ông cụ làng trên nắm chặt chiếc chìa trong tay.', b3=dict(KN), c3=goc.can(KX - .8, .0, lech=.8, xa=2.4, l=40),
       cast=[C('me', KK(-.8, .0), pose='ngoi', expr='happy', act=[[0, 'gat']])], kb=K('cận bà cụ Tứ gật đầu', 'bà gật đầu', mt='đêm')),
 ],
 [
  dict(say='Riêng bồ thóc giống buộc vải đỏ thì phải giữ bằng mọi giá.', b3=dict(KN), c3=goc.dac_ta(KX - 3.0, 2.2, .8, 2.0, .6, 36),
       cast=[], kb=K('đặc tả bồ giống buộc vải đỏ', 'vải đỏ trong ánh lửa', mt='đêm')),
  dict(say='Đêm hai trăm ba mươi mốt, tôi với bác Thọ khiêng bồ giống sang gian máy.', b3=dict(PNB), c3=goc.trung(PX - .9, 2.65, lech=-.8, xa=4.6),
       cast=[C('toi', P(-1.6, 2.6), expr='normal'), C('tho', P(-.2, 2.7), face=-1, expr='normal', act=[[0, 'gat']])], kb=K('Tràng và bác Thọ trong gian máy đêm', 'hai người đặt bồ', 'bác Thọ', 'đêm 231', 'tiếng máy đều')),
  dict(say='Gian máy mái ngói, tường đất, cửa khoá sắt. Bác Thọ tự tay khoá cửa.', b3=dict(PNB), c3=goc.dac_ta(PX - 3.3, 4.7, .7, 2.2, .7, 36),
       cast=[], kb=K('đặc tả bồ giống trong góc gian máy', 'bồ thóc vải đỏ', mt='đêm')),
  dict(say='Chuyện ấy chỉ mấy người trong nhóm biết. Không ai ghi vào thẻ tre.', b3=dict(PNB), c3=goc.can(PX - 1.6, 2.6, lech=-.8),
       cast=[C('toi', P(-1.6, 2.6), expr='normal')], kb=K('cận Tràng', 'Tràng dặn khẽ', mt='đêm')),
 ],
 [
  dict(say='Sáng ngày hai trăm ba mươi ba, người năm làng đã đứng kín sân kho từ sớm.', b3=dict(KD, can_thoc=0), c3=goc.toan(KX, .9, xa=7.5, cao=2.8, lech=1.0, day=1.5),
       cast=[C('lc', KK(-3.0, .4), expr='normal', tag=False), C('ln', KK(-1.6, 1.0), expr='normal', tag=False), C('me', KK(0, 1.1), expr='normal', tag=False), C('lch', KK(1.6, 1.0), face=-1, expr='normal', tag=False), C('toi', KK(3.0, .4), face=-1, expr='normal', tag=False)],
       kb=K('toàn cảnh sân kho đông người', 'dân năm làng đứng chờ', 'ông cụ làng trên, bà cụ Tứ, người làng chài, người lĩnh canh', 'sáng 233', 'tiếng xì xào')),
  dict(say='Quản Tuất dẫn bốn gia nhân khiêng cân đến. Thấy đông người, chúng khựng lại.', b3=dict(KD), c3=goc.lia(KX - 6.2, KX - 4.0, y=.6, xa=5.0),
       cast=[C('gn', KK(-8.0, .6), wto=[KX - 5.6, .6], mv=.6, expr='surprised'), C('tu', KK(-6.6, .6), wto=[KX - 4.0, .6], mv=.6, expr='surprised')], kb=K('lia theo quản Tuất đi tới', 'Tuất khựng bước', 'gia nhân', 'sáng', 'nhạc căng')),
  dict(say='Tuất hất hàm: mở kho ra, quan Tham cho cân.', b3=dict(KD), c3=goc.can(KX - 4.0, .6, lech=.8),
       cast=[C('tu', KK(-4.0, .6), expr='angry', act=[[0, 'vay']])], kb=K('cận quản Tuất', 'Tuất hất hàm', mt='sáng')),
  dict(say='Ông cụ làng trên đáp: kho ba khoá, ba chìa. Thiếu một làng thì không mở.', b3=dict(KD), c3=goc.can(KX - 1.6, 1.0, lech=-.8),
       cast=[C('ln', KK(-1.6, 1.0), expr='normal', act=[[0, 'lac']])], kb=K('cận ông cụ làng trên', 'ông lắc đầu', mt='sáng')),
  dict(say='Người làng chài khoanh tay: làng chài chưa bàn xong, chìa còn để ở nhà.', b3=dict(KD), c3=goc.can(KX + 1.6, 1.0, lech=.8),
       cast=[C('lch', KK(1.6, 1.0), face=-1, expr='happy')], kb=K('cận người làng chài', 'người ấy khoanh tay', mt='sáng')),
  dict(say='Bà cụ Tứ chống gậy đứng trước cửa kho, không nói một lời.', b3=dict(KD), c3=goc.thap(KX, 1.1),
       cast=[C('me', KK(0, 1.1), expr='normal')], kb=K('góc thấp bà cụ Tứ trước cửa kho', 'bà đứng im', mt='sáng', am='nhạc lên')),
  dict(say='Tham Kỳ từ đầu sân bước tới. Đám đông tự rẽ ra một lối.', b3=dict(KD), c3=goc.lia(KX - 6.0, KX - 3.2, y=.4, xa=5.0),
       cast=[C('tk', KK(-6.6, .4), wto=[KX - 3.2, .4], mv=.6, expr='normal')], kb=K('lia theo Tham Kỳ', 'hắn chống gậy đi', mt='sáng')),
  dict(say='Hắn rút trong túi áo ra một tờ giấy gấp tư, giở ra đọc.', b3=dict(KD), c3=goc.can(KX - 3.2, .4, lech=.8),
       cast=[C('tk', KK(-3.2, .4), do='giay', expr='normal')], kb=K('cận Tham Kỳ cầm giấy', 'hắn giở giấy', mt='sáng')),
  dict(say='Bốn mươi mốt nhà gửi thóc. Tên từng người, số thúng từng nhà, không sai một vạch.', b3=dict(KD), c3=goc.thap(KX - 3.2, .4),
       cast=[C('tk', KK(-3.2, .4), do='giay', expr='happy')], kb=K('góc thấp Tham Kỳ đọc', 'hắn đọc rành rọt', mt='sáng', am='nhạc treo')),
  dict(say='Tim tôi thắt lại. Danh sách ấy chỉ có trong bó thẻ tre của thị.', b3=dict(KD), c3=goc.can(KX + 3.0, .4, lech=-.8),
       cast=[C('toi', KK(3.0, .4), face=-1, expr='surprised')], kb=K('cận Tràng sững sờ', 'Tràng chết lặng', mt='sáng')),
  dict(say='Thị sờ bó thẻ tre khâu trong vạt áo. Nó vẫn còn nguyên.', b3=dict(KD), c3=goc.can(KX + 4.4, .7, lech=.8),
       cast=[C('thi', KK(4.4, .7), face=-1, expr='scared')], kb=K('cận thị sờ vạt áo', 'thị hoảng hốt', mt='sáng')),
  dict(say='Tham Kỳ gấp giấy, mỉm cười: hôm nay tôi chưa cân. Tôi để các nhà tự nghĩ.', b3=dict(KD), c3=goc.can(KX - 3.2, .4, lech=-1.0, xa=2.4, l=40),
       cast=[C('tk', KK(-3.2, .4), do='giay', expr='happy')], kb=K('cận Tham Kỳ cười', 'hắn gấp giấy', mt='sáng')),
  dict(say='Hắn đi rồi. Đám đông vẫn đứng đó, nhưng nhiều người cúi mặt, liếc nhìn nhau.', b3=dict(KD), c3=goc.toan(KX, .9, xa=7.5, cao=2.8, lech=-1.0, day=1.0),
       cast=[C('lc', KK(-3.0, .4), expr='sad', tag=False), C('ln', KK(-1.6, 1.0), expr='sad', tag=False), C('me', KK(0, 1.1), expr='sad', tag=False), C('lch', KK(1.6, 1.0), face=-1, expr='sad', tag=False), C('toi', KK(3.0, .4), face=-1, expr='sad', tag=False)],
       kb=K('toàn cảnh sân kho, đám đông lặng im', 'mọi người cúi mặt', 'dân năm làng', 'trưa 233', 'im lặng')),
 ],
 [
  dict(say='Đêm ấy, tôi ra gian máy. Ổ khoá vẫn nguyên, bồ giống vẫn nằm trong góc.', b3=dict(PNB), c3=goc.toan(PX + .5, .6, xa=9.5, cao=3.2, lech=1.0, day=1.5),
       cast=[C('toi', P(-1.6, .4), expr='normal', tag=False)], kb=K('toàn cảnh gian máy đêm sáng đèn', 'Tràng đứng một mình', mt='đêm 233', am='tiếng máy đều')),
  dict(say='Nhưng hắn có danh sách, nghĩa là trong nhóm của tôi có người đã đưa cho hắn.', b3=dict(PNB), c3=goc.can(PX - 1.6, .4, lech=.8),
       cast=[C('toi', P(-1.6, .4), expr='sad')], kb=K('cận Tràng đêm', 'Tràng trầm ngâm', mt='đêm', am='nhạc căng')),
  dict(say='Và người ấy cũng biết bồ thóc giống đang nằm ở đâu.', b3=dict(PNB), c3=goc.can(PX - 1.6, .4, lech=-1.0, xa=2.4, l=40),
       cast=[C('toi', P(-1.6, .4), expr='surprised')], kb=K('cận Tràng quay nhìn gian máy', 'Tràng sững lại', mt='đêm', am='nhạc treo, CÒN TIẾP')),
 ],
]
P = P_
KIEM = ['Nối móc câu tập 39: chiều 227 ô tô đen đỗ đầu bãi bồi, quản Tuất mở cửa xe cúi rạp, người bước xuống không phải Chánh Hợi, nhìn thẳng vào gian máy → THAM KỲ (hư cấu) – người thầu thu thóc cả phủ.',
        'Giữ dữ kiện cũ: gian chế tạo mái ngói + máy nổ ăn than + đèn (tập 39); kho chung năm làng, 3 khoá 3 chìa (ông cụ làng trên, người làng chài, bà cụ Tứ), thẻ tre chẻ đôi, bồ giống vải đỏ (tập 37); thị khâu thẻ tre vào vạt áo (tập 23); chủ thuyền muối, chủ hiệu buôn (tập 31–32); cột đấu chợ bãi bồi (tập 26); ông mõ.',
        'Ý 36: kẻ có quyền muốn kiểm soát lương thực và việc làm ăn – Tham Kỳ đòi gom xưởng, chợ, kho về hội buôn thóc của hắn, bán thóc theo giá quan định; cáo thị: chợ phải có giấy phép, kho phải khai, giấu thì tịch thu.',
        'Mốc lịch sử (2 nguồn): 1945 Nhật bắt nhổ lúa trồng đay, thu mua thóc giá rẻ (vi.wikipedia.org/wiki/Nạn_đói_năm_Ất_Dậu; Báo Quân đội nhân dân / Tạp chí Cộng sản về nạn đói 1945); Tuyên ngôn Độc lập 2/9/1945 ghi «hơn hai triệu đồng bào ta bị chết đói» (văn bản Tuyên ngôn – vi.wikisource.org; Bảo tàng Hồ Chí Minh).',
        'Thất bại: chín nhà rút thóc bán vội, kho vơi gần một phần tư; Tràng không giữ ai («thóc của ai người ấy quyết»). Phản công mềm: ngày cân kho năm làng cùng đứng xem, 3 chìa chưa đủ thì không mở – Tham Kỳ chưa cân.',
        'Kiểu hình 2.5D: bối cảnh cũ gian chế tạo (x 690), bến sông (x 360), chợ (x −60), kho chung (x 470); vật 3D mới trong lang1945.the_luc: ô tô đen (oto), cáo thị chợ (cao_thi), cáo thị vách kho (cao_kho), cân thóc (can_thoc), bồ giống trong gian máy (bo_may).',
        'Móc câu tập 41 «Bản danh sách bị đánh cắp»: Tham Kỳ đọc đúng danh sách 41 nhà gửi thóc – chỉ người trong nhóm mới có; người ấy cũng biết bồ giống đã chuyển sang gian máy.']
SO = ('Ngày 227–233. Chiều 227: ô tô đen ở sân gian máy; THAM KỲ (hư cấu: com-lê trắng, kính, gậy song) – quản Tuất giới thiệu là người lo thu thóc cả phủ; khen máy, đòi gom xưởng, chợ, kho bãi bồi về hội buôn thóc của hắn, Tràng làm quản xưởng có lương, thóc bán theo giá quan định; '
      'Tràng: thóc gửi của năm làng, không có quyền bán; hắn hẹn 3 ngày nữa cho người đến cân kho. Sáng 228 ở bến tỉnh: chủ thuyền muối kể Tham Kỳ thầu thu thóc cả phủ, kho ở bến tỉnh, chủ hiệu buôn và Chánh Hợi ăn theo hắn; nộp cho lính Nhật, phần còn găm đến giáp hạt. '
      'Ngày 230: cáo thị dấu đỏ cạnh cột đấu chợ (chợ phải có giấy phép phủ, kho phải khai từng thúng, giấu thì tịch thu); chiều 230 chín nhà rút thóc bán vội, kho vơi gần một phần tư, thị trả đủ. Đêm 230: ba người giữ chìa họp – không giấu kho; ngày cân năm làng cùng ra đứng. '
      'Đêm 231: Tràng + bác Thọ chuyển bồ giống vải đỏ sang gian máy (mái ngói, khoá sắt), chỉ mấy người trong nhóm biết. Sáng 233: người năm làng kín sân kho; quản Tuất + 4 gia nhân khiêng cân đến; 3 chìa chưa đủ (làng chài «chìa còn để ở nhà»), bà cụ Tứ đứng chắn cửa; '
      'Tham Kỳ đọc danh sách 41 nhà gửi thóc, số thúng không sai một vạch (bó thẻ tre của thị vẫn nguyên); hắn chưa cân, «để các nhà tự nghĩ». Đêm 233: trong nhóm có người đưa danh sách cho hắn, người ấy cũng biết chỗ bồ giống – tập 41.')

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
          thumb=dict(text='Thế lực áo trắng', hl='áo trắng', sub='Xuyên không – Vợ nhặt', badge=f'TẬP {N}'),
          b3d=dict(set='xuong', may=1, kho=1, cho=1, van=1, lens_mul=1.0 if LAND else 1.25))
os.makedirs(OUT, exist_ok=True)
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w', encoding='utf-8'), ensure_ascii=False)
if __name__ == '__main__':
    for i, s in enumerate(S):
        for q in re.split(r'(?<=[.?!…])\s+', s['say']):
            if len(q.split()) > 20: print('CÂU DÀI', i, q)
        if i and S[i - 1]['c3'] == s['c3']: print('TRÙNG GÓC', i)
    print(len(S), 'cảnh', sum(len(s['say'].split()) for s in S), 'từ')
