"""LIÊN THIÊN 2.5D – Vợ nhặt, Tập 41 «Bản danh sách bị đánh cắp» (1/1/2027 lượt 10:23). Ý 37: người trong nhóm phản bội, lộ mạng lưới và kho hàng.
Phóng tác; Tham Kỳ, quản Tuất, Khoát đều hư cấu. Không mốc lịch sử mới.
Bối cảnh 3D: gian chế tạo (x 690) đêm/ngày + bồ giống; kho chung (KX 470) ngày/đêm + kho thấp cũ; bến sông (VX 360) + bè chở khoai.
Kẻ phản bội: KHOÁT (trai làng bên, theo xưởng từ tập 25, người biết chữ chép giấy đối chiếu) – bị nợ nhà Chánh trói. Bẫy 3 chỗ giấu bồ giống, chỉ kho thấp bị lục.
Móc câu tập 42: bến tỉnh + miệng lạch cũ bị chặn, không hạt thóc nào ra vào bãi bồi.
python3 xk_vo_nhat_t41_3d.py <thu_muc> [landscape] -> spec.json
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'b3d'))
import goc
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
LAND = len(sys.argv) > 2 and sys.argv[2] == 'landscape'
N = 41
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
TENTAP = 'Bản danh sách bị đánh cắp'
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
TEN = ['Người có danh sách (đêm 233)', 'Tờ giấy đối chiếu (đêm 233)', 'Ba chỗ giấu (234)', 'Đêm ở kho thấp (235)', 'Khoát (236)',
       'Đuổi đi thì về với ai (236)', 'Trước sân kho (chiều 236)', 'Thẻ tre mới (237)', 'Bến bị chặn (237)']
P_ = [
 [
  dict(say='Tôi là người xuyên không vào thân anh Tràng.', b3=dict(PNB), c3=goc.toan(PX + .5, .6, xa=9.5, cao=3.2, lech=1.0, day=1.5),
       cast=[C('toi', P(-1.6, .4), expr='normal', tag=False)], kb=K('toàn cảnh gian máy đêm sáng đèn', 'Tràng đứng một mình', mt='đêm 233', am='tiếng máy đều')),
  dict(say='Tập trước, Tham Kỳ đọc đúng danh sách bốn mươi mốt nhà gửi thóc, không sai một vạch.', b3=dict(PNB), c3=goc.can(PX - 1.6, .4, lech=.8),
       cast=[C('toi', P(-1.6, .4), expr='sad')], kb=K('cận Tràng', 'Tràng trầm ngâm', mt='đêm')),
  dict(say='Bồ thóc giống buộc vải đỏ vẫn nằm trong góc, ổ khoá vẫn nguyên.', b3=dict(PNB), c3=goc.dac_ta(PX - 3.3, 4.7, .7, 2.2, .7, 36),
       cast=[], kb=K('đặc tả bồ giống trong góc gian máy', 'vải đỏ dưới đèn', mt='đêm')),
  dict(say='Tôi tự hỏi: danh sách ấy ra khỏi tay thị bằng cách nào?', b3=dict(PNB), c3=goc.can(PX - 1.6, .4, lech=-1.0, xa=2.4, l=40),
       cast=[C('toi', P(-1.6, .4), expr='normal')], kb=K('cận Tràng', 'Tràng nhíu mày', mt='đêm', am='nhạc căng')),
  dict(say='Cửa gian kẹt mở. Thị bước vào, tay ôm bó thẻ tre.', b3=dict(PNB), c3=goc.lia(PX - 6.0, PX - 3.6, y=.5, xa=5.0),
       cast=[C('thi', P(-6.4, .5), wto=[PX - 3.3, .5], mv=.6, expr='normal')],
       kb=K('lia theo thị bước vào', 'thị ôm bó thẻ', 'thị', 'đêm')),
  dict(say='Thị giở từng thẻ: mỗi thẻ một nhà, mỗi vạch một thúng.', b3=dict(PNB), c3=goc.can(PX - 3.3, .5, lech=.8),
       cast=[C('thi', P(-3.3, .5), expr='normal')], kb=K('cận thị giở thẻ', 'thị lần từng thẻ', mt='đêm')),
  dict(say='Chiều hai trăm ba mươi, chín nhà rút thóc, em đã chẻ trả đủ cả.', b3=dict(PNB), c3=goc.nghieng(PX - 2.45, .45, ben=1),
       cast=[C('toi', P(-1.6, .4), expr='normal'), C('thi', P(-3.3, .5), expr='sad', act=[[0, 'gat']])], kb=K('hai người đối chiếu thẻ', 'thị gật đầu', 'thị', 'đêm')),
  dict(say='Vậy mà hắn vẫn đọc đủ bốn mươi mốt nhà, kể cả chín nhà đã rút.', b3=dict(PNB), c3=goc.can(PX - 1.6, .4, lech=.8, xa=2.4, l=40),
       cast=[C('toi', P(-1.6, .4), expr='surprised')], kb=K('cận Tràng sững lại', 'Tràng chợt hiểu', mt='đêm')),
  dict(say='Nghĩa là danh sách của hắn được chép từ trước chiều hôm ấy.', b3=dict(PNB), c3=goc.thap(PX - 1.6, .4),
       cast=[C('toi', P(-1.6, .4), expr='angry')], kb=K('góc thấp Tràng', 'Tràng siết tay', mt='đêm', am='nhạc lên')),
 ],
 [
  dict(say='Thị nhíu mày, nhớ lại phiên gửi cuối, ngày hai trăm hai mươi sáu.', b3=dict(PNB), c3=goc.can(PX - 3.3, .5, lech=-.8),
       cast=[C('thi', P(-3.3, .5), expr='sad')], kb=K('cận thị nhớ lại', 'thị nhíu mày', mt='đêm')),
  dict(say='Hôm ấy đông quá, Khoát xin chép thẻ ra giấy bản cho dễ đối chiếu.', b3=dict(PNB), c3=goc.trung(PX - 2.45, .45, lech=-.8, xa=4.6),
       cast=[C('toi', P(-1.6, .4), expr='normal'), C('thi', P(-3.3, .5), expr='normal', act=[[0, 'vay']])], kb=K('thị kể, Tràng nghe', 'thị khoát tay', 'thị', 'đêm')),
  dict(say='Khoát là trai làng bên, biết chữ, theo xưởng từ những ngày đầu có bảng công.', b3=dict(PNB), c3=goc.dac_ta(PX - .4, 5.5, 1.1, 3.0, .7, 30),
       cast=[], kb=K('đặc tả bàn thợ gian máy', 'dụng cụ trên bàn', mt='đêm', am='nhạc trầm')),
  dict(say='Chép xong, cậu ấy bảo đã đốt tờ giấy ấy đi rồi.', b3=dict(PNB), c3=goc.can(PX - 3.3, .5, lech=.8, xa=2.4, l=40),
       cast=[C('thi', P(-3.3, .5), expr='sad')], kb=K('cận thị', 'thị cúi mặt', mt='đêm')),
  dict(say='Tôi nhớ đêm hai trăm ba mươi mốt, Khoát cũng ở lại xây nốt bệ lò khí.', b3=dict(PNB), c3=goc.dac_ta(PX + 6.4, 3.0, 1.1, 3.0, .6, 30),
       cast=[], kb=K('đặc tả lò khí than cạnh gian', 'bệ gạch mới', mt='đêm')),
  dict(say='Cậu ấy có thể đã thấy tôi với bác Thọ khiêng bồ giống vào gian.', b3=dict(PNB), c3=goc.can(PX - 1.6, .4, lech=-.8),
       cast=[C('toi', P(-1.6, .4), expr='sad')], kb=K('cận Tràng', 'Tràng nhìn ra cửa', mt='đêm')),
  dict(say='Thị run giọng: không lẽ là Khoát? Cậu ấy từng vác vải ra khỏi đám cháy.', b3=dict(PNB), c3=goc.can(PX - 3.3, .5, lech=-1.0),
       cast=[C('thi', P(-3.3, .5), expr='scared', act=[[0, 'lac']])], kb=K('cận thị hoảng', 'thị lắc đầu', mt='đêm')),
  dict(say='Tôi đáp: chưa có bằng cớ thì không được nói là ai.', b3=dict(PNB), c3=goc.trung(PX - 2.45, .45, lech=.8, xa=4.6),
       cast=[C('toi', P(-1.6, .4), expr='normal', act=[[0, 'lac']]), C('thi', P(-3.3, .5), expr='sad')], kb=K('hai người', 'Tràng lắc đầu', 'thị', 'đêm')),
 ],
 [
  dict(say='Sáng hôm sau, tôi gọi bác Thọ, Lù và Khoát ra gian máy như mọi ngày.', b3=dict(PDB), c3=goc.toan(PX + .5, .5, xa=10, cao=3.4, lech=1.0, day=1.5),
       cast=[C('tho', P(-2.6, .5), expr='normal', tag=False), C('lu', P(-1.0, .4), expr='normal', tag=False), C('kt', P(.6, .5), expr='normal', tag=False), C('toi', P(2.4, .5), face=-1, expr='normal', tag=False)],
       kb=K('toàn cảnh sân gian máy buổi sáng', 'bốn người đứng trước gian', 'bác Thọ, Lù, Khoát', 'sáng 234', 'tiếng máy nổ')),
  dict(say='Tôi nói to: bồ giống để gian máy không yên, tối mai phải dời đi.', b3=dict(PDB), c3=goc.can(PX + 2.4, .5, lech=-.8),
       cast=[C('toi', P(2.4, .5), face=-1, expr='normal', act=[[0, 'vay']])], kb=K('cận Tràng', 'Tràng vung tay', mt='sáng')),
  dict(say='Rồi tôi gọi riêng từng người ra một góc, dặn mỗi người một chỗ khác nhau.', b3=dict(PDB), c3=goc.dac_ta(PX - 3.3, 4.7, .7, 2.2, .7, 36),
       cast=[], kb=K('đặc tả bồ giống', 'bồ vải đỏ ban ngày', mt='sáng')),
  dict(say='Với bác Thọ, tôi bảo dời về lò rèn ở xưởng.', b3=dict(PDB), c3=goc.nghieng(PX + 5.9, .9, ben=1),
       cast=[C('tho', P(5.0, .9), expr='normal', act=[[0, 'gat']]), C('toi', P(6.8, 1.0), face=-1, expr='normal')], kb=K('Tràng dặn bác Thọ cạnh lò khí', 'bác Thọ gật', 'bác Thọ', 'sáng')),
  dict(say='Với Lù, tôi bảo đem gửi nhà người làng chài.', b3=dict(PDB), c3=goc.nghieng(PX - 5.1, .6, ben=-1),
       cast=[C('toi', P(-6.0, .6), expr='normal'), C('lu', P(-4.2, .6), face=-1, expr='happy', act=[[0, 'gat']])], kb=K('Tràng dặn Lù ở đầu sân', 'Lù gật', 'Lù', 'sáng')),
  dict(say='Với Khoát, tôi bảo đem giấu vào kho thấp cũ ở kho chung, nơi bỏ không.', b3=dict(PDB), c3=goc.trung(PX + .4, 2.65, lech=.8, xa=4.6),
       cast=[C('kt', P(-.6, 2.6), expr='normal'), C('toi', P(1.4, 2.7), face=-1, expr='normal', tay='chi')], kb=K('Tràng dặn Khoát trong gian', 'Tràng chỉ tay', 'Khoát', 'sáng')),
  dict(say='Khoát gật đầu rất nhanh, mắt không nhìn tôi.', b3=dict(PDB), c3=goc.can(PX - .6, 2.6, lech=-.8),
       cast=[C('kt', P(-.6, 2.6), expr='scared', act=[[0, 'gat']])], kb=K('cận Khoát', 'Khoát lảng mắt', mt='sáng', am='nhạc treo')),
  dict(say='Thật ra, bồ giống vẫn nằm yên trong gian máy, không đi đâu cả.', b3=dict(PDB), c3=goc.can(PX + 1.4, 2.7, lech=.8),
       cast=[C('toi', P(1.4, 2.7), face=-1, expr='normal')], kb=K('cận Tràng', 'Tràng bình thản', mt='sáng')),
  dict(say='Tôi nhờ người làng chài để ý nhà mình, ông mõ canh xưởng, còn tôi nấp ở kho chung.', b3=dict(PDB), c3=goc.thap(PX + 1.4, 2.7),
       cast=[C('toi', P(1.4, 2.7), face=-1, expr='happy')], kb=K('góc thấp Tràng', 'Tràng quả quyết', mt='sáng')),
 ],
 [
  dict(say='Đêm hai trăm ba mươi lăm, trăng khuyết. Tôi với ông cụ làng trên nấp cạnh đống rơm.', b3=dict(KDN), c3=goc.toan(KX + 5.0, .8, xa=9.0, cao=3.0, lech=1.0, day=1.0),
       cast=[C('ln', KK(6.6, .9), pose='ngoi', face=-1, expr='normal', tag=False), C('toi', KK(8.0, .8), pose='ngoi', face=-1, expr='normal', tag=False)],
       kb=K('toàn cảnh sân kho đêm', 'hai người ngồi nấp bên đống rơm', 'ông cụ làng trên', 'đêm 235', 'côn trùng kêu')),
  dict(say='Gần nửa đêm, có hai bóng đuốc từ phía bờ đê đi lại.', b3=dict(KDN), c3=goc.lia(KX - 13.0, KX - 9.4, y=.8, xa=5.0),
       cast=[C('gn', KK(-14.2, .8), wto=[KX - 10.0, .8], mv=.6, do='duoc', expr='normal'), C('gn', KK(-12.6, .8), wto=[KX - 8.4, .8], mv=.6, do='duoc', expr='normal', tag=False)],
       kb=K('lia theo hai bóng đuốc', 'gia nhân rón rén', 'gia nhân', 'đêm', 'bước chân')),
  dict(say='Hai gia nhân nhà Chánh rón rén tới kho thấp, soi đuốc vào từng bồ.', b3=dict(KDN), c3=goc.trung(KX - 7.8, .9, lech=-.8, xa=5.2),
       cast=[C('gn', KK(-8.7, .9), do='duoc', expr='normal'), C('gn', KK(-6.9, .9), do='duoc', face=-1, expr='normal', tag=False)], kb=K('hai gia nhân trước kho thấp', 'soi đuốc', 'gia nhân', 'đêm')),
  dict(say='Một đứa lật nắp bồ, chửi khẽ: trống trơn, làm gì có vải đỏ nào.', b3=dict(KDN), c3=goc.can(KX - 8.7, .9, lech=.8),
       cast=[C('gn', KK(-8.7, .9), do='duoc', expr='angry', act=[[0, 'lac']])], kb=K('cận gia nhân', 'hắn lắc đầu', mt='đêm')),
  dict(say='Đứa kia càu nhàu: nó bảo chắc chắn là đêm nay cơ mà.', b3=dict(KDN), c3=goc.can(KX - 6.9, .9, lech=-.8),
       cast=[C('gn', KK(-6.9, .9), do='duoc', face=-1, expr='angry', tag=False)], kb=K('cận gia nhân thứ hai', 'hắn càu nhàu', mt='đêm')),
  dict(say='Chúng lục thêm một lúc, rồi tắt đuốc, lủi về phía bờ đê.', b3=dict(KDN), c3=goc.dac_ta(KX - 7.5, 3.4, .4, 3.4, 1.4, 32),
       cast=[], kb=K('đặc tả kho thấp trống', 'bồ mở nắp', mt='đêm', am='nhạc trầm')),
  dict(say='Ông cụ làng trên thở dài: thế là rõ rồi, người ấy là Khoát.', b3=dict(KDN), c3=goc.can(KX + 6.6, .9, lech=.8),
       cast=[C('ln', KK(6.6, .9), pose='ngoi', face=-1, expr='sad')], kb=K('cận ông cụ làng trên', 'ông thở dài', mt='đêm')),
  dict(say='Sáng ra, người làng chài và ông mõ đều báo: đêm qua không ai đến.', b3=dict(KDY), c3=goc.trung(KX - .6, .7, lech=.8, xa=4.6),
       cast=[C('lch', KK(-1.5, .7), expr='normal'), C('mo', KK(.3, .7), face=-1, expr='normal', act=[[0, 'lac']])], kb=K('người làng chài, ông mõ báo tin', 'ông mõ lắc đầu', 'người làng chài, ông mõ', 'sáng 236')),
 ],
 [
  dict(say='Trưa ấy, tôi gọi Khoát vào gian máy, khép cửa lại.', b3=dict(PDB), c3=goc.trung(PX + .4, 2.65, lech=-.8, xa=4.6),
       cast=[C('kt', P(-.6, 2.6), expr='scared'), C('toi', P(1.4, 2.7), face=-1, expr='normal')], kb=K('Tràng và Khoát trong gian', 'hai người đối diện', 'Khoát', 'sáng 236')),
  dict(say='Tôi không quát. Tôi chỉ kể lại chuyện đêm qua ở kho thấp.', b3=dict(PDB), c3=goc.can(PX + 1.4, 2.7, lech=-.8),
       cast=[C('toi', P(1.4, 2.7), face=-1, expr='sad')], kb=K('cận Tràng', 'Tràng nói chậm', mt='sáng')),
  dict(say='Khoát đứng lặng rất lâu, rồi quỳ sụp xuống nền đất.', b3=dict(PDB), c3=goc.can(PX - .6, 2.6, lech=.8, xa=3.0, l=34),
       cast=[C('kt', P(-.6, 2.6), pose='quy', expr='sad')], kb=K('cận Khoát quỳ', 'Khoát quỳ xuống', mt='sáng', am='nhạc buồn')),
  dict(say='Em xin lỗi anh. Mẹ em ốm, nhà em còn nợ nhà Chánh năm thúng thóc.', b3=dict(PDB), c3=goc.can(PX - .6, 2.6, lech=-.8, xa=3.0, l=34),
       cast=[C('kt', P(-.6, 2.6), pose='quy', expr='sad')], kb=K('cận Khoát', 'Khoát khóc', mt='sáng')),
  dict(say='Quản Tuất bảo không đưa danh sách thì lấy lại ruộng, đuổi mẹ em ra đường.', b3=dict(PDB), c3=goc.nghieng(PX + .4, 2.65, ben=-1),
       cast=[C('kt', P(-.6, 2.6), pose='quy', expr='scared'), C('toi', P(1.4, 2.7), face=-1, expr='sad')], kb=K('góc nghiêng hai người', 'Khoát kể', 'Tràng', 'sáng')),
  dict(say='Hắn hứa đưa xong thì xoá nợ. Em chép từ tờ giấy đối chiếu, chưa hề đốt.', b3=dict(PDB), c3=goc.can(PX - .6, 2.6, lech=.8, xa=3.0, l=34),
       cast=[C('kt', P(-.6, 2.6), pose='quy', expr='sad')], kb=K('cận Khoát', 'Khoát cúi đầu', mt='sáng')),
  dict(say='Em còn khai cả đường bè qua con lạch cũ, ngày nào bè chở hàng.', b3=dict(PDB), c3=goc.can(PX - .6, 2.6, lech=-1.0, xa=3.0, l=34),
       cast=[C('kt', P(-.6, 2.6), pose='quy', expr='scared')], kb=K('cận Khoát', 'Khoát run', mt='sáng')),
  dict(say='Tôi chết lặng. Cả mạng lưới năm làng đã phơi ra trước mặt Tham Kỳ.', b3=dict(PDB), c3=goc.thap(PX + 1.4, 2.7),
       cast=[C('toi', P(1.4, 2.7), face=-1, expr='surprised')], kb=K('góc thấp Tràng', 'Tràng chết lặng', mt='sáng', am='nhạc căng')),
  dict(say='Cửa bật mở. Lù lao vào, mặt đỏ gay: đồ phản bội, cút khỏi bãi bồi!', b3=dict(PDB), c3=goc.trung(PX - 1.9, 2.6, lech=-.8, xa=4.6),
       cast=[C('lu', P(-3.2, 2.7), expr='angry', act=[[0, 'dap']]), C('kt', P(-.6, 2.6), pose='quy', face=-1, expr='scared')], kb=K('Lù xông vào', 'Lù dậm chân', 'Khoát', 'sáng')),
  dict(say='Bác Thọ theo sau, giữ chặt tay Lù: đuổi nó thì hả giận, nhưng được gì?', b3=dict(PDB), c3=goc.nghieng(PX - 3.9, 2.7, ben=-1),
       cast=[C('tho', P(-4.6, 2.8), expr='sad', act=[[0, 'lac']]), C('lu', P(-3.2, 2.7), face=-1, expr='angry')], kb=K('bác Thọ giữ Lù', 'bác lắc đầu', 'Lù', 'sáng')),
 ],
 [
  dict(say='Bà cụ Tứ chống gậy bước vào, nhìn Khoát hồi lâu.', b3=dict(PDB), c3=goc.lia(PX + 4.6, PX + 2.6, y=2.0, xa=5.0),
       cast=[C('me', P(5.4, 2.0), wto=[PX + 2.8, 2.2], mv=.5, face=-1, expr='sad')], kb=K('lia theo bà cụ Tứ vào', 'bà chống gậy', 'bà cụ Tứ', 'sáng')),
  dict(say='Bà nói chậm: đuổi nó đi thì nó về với ai? Về với quản Tuất à?', b3=dict(PDB), c3=goc.can(PX + 2.8, 2.2, lech=-.8),
       cast=[C('me', P(2.8, 2.2), face=-1, expr='sad')], kb=K('cận bà cụ Tứ', 'bà nói chậm', mt='sáng')),
  dict(say='Chồng tôi ngày trước cũng vay một thúng thóc nhà Chánh, làm trả ba năm.', b3=dict(PDB), c3=goc.can(PX + 2.8, 2.2, lech=.8, xa=2.4, l=40),
       cast=[C('me', P(2.8, 2.2), face=-1, expr='sad', act=[[0, 'lac']])], kb=K('cận bà cụ Tứ', 'bà lắc đầu', mt='sáng', am='nhạc trầm')),
  dict(say='Tôi hiểu. Thứ đáng sợ nhất là món nợ đang trói chân người nghèo.', b3=dict(PDB), c3=goc.can(PX + 1.4, 2.7, lech=.8),
       cast=[C('toi', P(1.4, 2.7), face=-1, expr='normal')], kb=K('cận Tràng', 'Tràng gật đầu', mt='sáng')),
  dict(say='Tôi bảo Khoát: chuyện này không giấu được. Cậu phải tự nói với bốn mươi mốt nhà.', b3=dict(PDB), c3=goc.trung(PX + .4, 2.65, lech=.8, xa=4.6),
       cast=[C('kt', P(-.6, 2.6), pose='quy', expr='sad'), C('toi', P(1.4, 2.7), face=-1, expr='normal', tay='chi')], kb=K('Tràng nói với Khoát', 'Tràng chỉ tay', 'Khoát', 'sáng')),
  dict(say='Khoát gạt nước mắt, đứng dậy, gật đầu. Cậu ấy không xin ở lại.', b3=dict(PDB), c3=goc.can(PX - .6, 2.6, lech=-.8),
       cast=[C('kt', P(-.6, 2.6), expr='sad', act=[[0, 'gat']])], kb=K('cận Khoát đứng dậy', 'Khoát gật đầu', mt='sáng')),
 ],
 [
  dict(say='Chiều ấy, Khoát đứng giữa sân kho, trước mặt người năm làng.', b3=dict(KDY), c3=goc.toan(KX, .9, xa=7.5, cao=2.8, lech=1.0, day=.8),
       cast=[C('lc', KK(-3.0, .4), expr='normal', tag=False), C('ln', KK(-1.6, 1.0), expr='normal', tag=False), C('kt', KK(0, .5), expr='sad', tag=False), C('lch', KK(1.6, 1.0), face=-1, expr='normal', tag=False), C('toi', KK(3.0, .4), face=-1, expr='normal', tag=False)],
       kb=K('toàn cảnh sân kho đông người', 'Khoát đứng giữa', 'dân năm làng', 'chiều 236', 'xì xào')),
  dict(say='Cậu ấy kể hết, giọng lạc đi, không giấu một chữ.', b3=dict(KDY), c3=goc.can(KX, .5, lech=.8),
       cast=[C('kt', KK(0, .5), expr='sad')], kb=K('cận Khoát', 'Khoát kể', mt='chiều')),
  dict(say='Có người chửi, có người bỏ về. Nhưng phần đông vẫn đứng lại.', b3=dict(KDY), c3=goc.trung(KX - 2.3, .7, lech=-.8, xa=4.8),
       cast=[C('lc', KK(-3.0, .4), expr='angry', act=[[0, 'lac']]), C('ln', KK(-1.6, 1.0), face=-1, expr='sad')], kb=K('người lĩnh canh, ông cụ làng trên', 'người lắc đầu', 'người lĩnh canh', 'chiều')),
  dict(say='Người lĩnh canh nói: nhà tôi cũng nợ nhà Chánh. Đổi là tôi, chưa chắc tôi đã khác.', b3=dict(KDY), c3=goc.can(KX - 3.0, .4, lech=.8),
       cast=[C('lc', KK(-3.0, .4), expr='sad')], kb=K('cận người lĩnh canh', 'người ấy cúi mặt', mt='chiều')),
  dict(say='Ông cụ làng trên gõ gậy: từ nay thóc gửi có việc gì, năm làng cùng bàn.', b3=dict(KDY), c3=goc.can(KX - 1.6, 1.0, lech=-.8),
       cast=[C('ln', KK(-1.6, 1.0), expr='normal', act=[[0, 'gat']])], kb=K('cận ông cụ làng trên', 'ông gõ gậy', mt='chiều')),
  dict(say='Khoát xin làm công ở lò không lấy thóc, đến khi nào năm làng tha.', b3=dict(KDY), c3=goc.thap(KX, .5),
       cast=[C('kt', KK(0, .5), expr='normal')], kb=K('góc thấp Khoát', 'Khoát ngẩng lên', mt='chiều', am='nhạc lên')),
 ],
 [
  dict(say='Đêm ấy, thị ngồi khắc lại toàn bộ thẻ tre của kho.', b3=dict(KTH), c3=goc.dac_ta(KX + 3.4, 2.0, 1.3, 2.4, .3, 36),
       cast=[], kb=K('đặc tả bảng thẻ tre ở kho', 'thẻ tre mới khắc', mt='đêm 236')),
  dict(say='Không ghi tên nữa. Mỗi nhà một dấu riêng, chỉ nhà ấy và thị biết.', b3=dict(KTH), c3=goc.can(KX + 1.6, .6, lech=.8),
       cast=[C('thi', KK(1.6, .6), face=-1, expr='normal')], kb=K('cận thị', 'thị giơ thẻ', mt='sáng 237')),
  dict(say='Người ngoài cầm thẻ cũng chỉ thấy một rừng vạch, không biết của ai.', b3=dict(KTH), c3=goc.nghieng(KX + 2.5, .6, ben=1),
       cast=[C('thi', KK(1.6, .6), face=-1, expr='happy'), C('toi', KK(3.4, .6), face=-1, expr='happy', act=[[0, 'gat']])], kb=K('thị và Tràng trước bảng thẻ', 'Tràng gật', 'Tràng', 'sáng')),
  dict(say='Còn bồ giống, tôi chia ra năm phần, mỗi làng giữ một phần.', b3=dict(KTH), c3=goc.can(KX + 3.4, .6, lech=-.8),
       cast=[C('toi', KK(3.4, .6), face=-1, expr='normal', act=[[0, 'vay']])], kb=K('cận Tràng', 'Tràng xoè tay', mt='sáng')),
  dict(say='Mất một chỗ thì còn bốn chỗ. Không kẻ nào lấy trọn được nữa.', b3=dict(KTH), c3=goc.thap(KX + 3.4, .6),
       cast=[C('toi', KK(3.4, .6), face=-1, expr='happy')], kb=K('góc thấp Tràng', 'Tràng quả quyết', mt='sáng')),
 ],
 [
  dict(say='Sáng hai trăm ba mươi bảy, tôi với Lù ra bến đưa bè khoai đi con lạch cũ.', b3=dict(BK), c3=goc.toan(VX - 6.0, 4.6, xa=10, cao=3.0, lech=-1.2, day=1.5),
       cast=[C('lu', V(-7.6, 4.4), expr='normal', tag=False), C('toi', V(-6.0, 4.5), expr='normal', tag=False)],
       kb=K('toàn cảnh bến, bè chở khoai', 'Tràng, Lù ra bến', 'Lù', 'sáng 237', 'tiếng sóng')),
  dict(say='Ông lái đò hớt hải chạy ngược lên bến, quần áo ướt sũng.', b3=dict(BK), c3=goc.lia(VX - 1.0, VX - 3.8, y=4.5, xa=5.0),
       cast=[C('ld', V(0.0, 4.5), wto=[VX - 3.6, 4.5], mv=.9, face=-1, expr='scared')],
       kb=K('lia theo ông lái đò chạy tới', 'ông chạy hớt hải', 'ông lái đò', 'sáng')),
  dict(say='Lính với gia nhân của Tham Kỳ chặn cả bến tỉnh lẫn miệng lạch cũ rồi!', b3=dict(BK), c3=goc.can(VX - 3.6, 4.5, lech=-.8),
       cast=[C('ld', V(-3.6, 4.5), face=-1, expr='scared', act=[[0, 'vay']])], kb=K('cận ông lái đò', 'ông vung tay', mt='sáng', am='nhạc căng')),
  dict(say='Chúng bảo: từ hôm nay, không một hạt thóc nào được ra vào bãi bồi.', b3=dict(BK), c3=goc.can(VX - 3.6, 4.5, lech=.8, xa=2.4, l=40),
       cast=[C('ld', V(-3.6, 4.5), face=-1, expr='angry', act=[[0, 'lac']])], kb=K('cận ông lái đò', 'ông lắc đầu', mt='sáng')),
  dict(say='Tôi nhìn con bè chất đầy khoai, nằm im dưới bến.', b3=dict(BK), c3=goc.dac_ta(VX - 8.0, 8.3, .3, 4.2, 1.6, 28),
       cast=[], kb=K('đặc tả bè khoai nằm im', 'bè nổi dưới bến', mt='sáng')),
  dict(say='Tham Kỳ không cần cân kho nữa. Hắn muốn bóp nghẹt cả năm làng.', b3=dict(BK), c3=goc.thap(VX - 6.0, 4.5),
       cast=[C('toi', V(-6.0, 4.5), expr='angry')], kb=K('góc thấp Tràng', 'Tràng siết tay', mt='sáng', am='nhạc treo, CÒN TIẾP')),
 ],
]
P = P_
KIEM = ['Nối móc câu tập 40: đêm 233 ở gian máy, ổ khoá nguyên, bồ giống vải đỏ vẫn trong góc; Tham Kỳ đã đọc đúng danh sách 41 nhà trong khi bó thẻ tre thị khâu vạt áo vẫn nguyên.',
        'Suy luận: danh sách Tham Kỳ đọc còn đủ 9 nhà đã rút chiều 230 → chép trước 230; phiên gửi cuối ngày 226 Khoát (biết chữ) xin chép thẻ ra giấy bản đối chiếu, bảo đã đốt; đêm 231 Khoát ở lại xây nốt bệ lò khí cạnh gian máy.',
        'Bẫy: Tràng dặn 3 người 3 chỗ giấu khác nhau (bác Thọ – lò rèn xưởng, Lù – nhà người làng chài, Khoát – kho thấp cũ); thật ra bồ giống không đi đâu. Đêm 235 chỉ kho thấp bị 2 gia nhân nhà Chánh lục.',
        'Ý 37 (Series Bible: kẻ phản bội là người trong nhóm ghi sổ, gieo từ tập 25, đã xuất hiện ≥ 5 tập): KHOÁT (trai làng bên, tập 25, 26, 31, 33, 34, 37, 39) – mẹ ốm, nợ nhà Chánh 5 thúng, quản Tuất doạ lấy ruộng lĩnh canh; khai cả danh sách lẫn đường bè con lạch cũ → lộ mạng lưới và kho hàng.',
        'Không bạo lực: Lù định đuổi, bác Thọ giữ lại; bà cụ Tứ (chồng từng vay một thúng thóc nhà Chánh, làm trả ba năm – đã có ở tập 12) «đuổi nó đi thì nó về với ai»; Khoát tự nói trước người năm làng, xin làm công ở lò không lấy thóc.',
        'Sửa hệ thống: thẻ tre không ghi tên, mỗi nhà một dấu riêng; bồ giống chia 5 phần cho 5 làng.',
        'Không mốc lịch sử mới (phần phóng tác). Kiểu hình 2.5D: bối cảnh cũ gian máy (x 690), kho chung (x 470, kho thấp cũ), bến sông (x 360, bè nổi); không vật 3D mới.',
        'Móc câu tập 42 «Ngày cả làng bị phong toả»: sáng 237 lính và gia nhân Tham Kỳ chặn bến tỉnh lẫn miệng lạch cũ, không hạt thóc nào ra vào bãi bồi.']
SO = ('Ngày 233–237. Đêm 233: thị đối chiếu – danh sách Tham Kỳ còn đủ 9 nhà đã rút chiều 230 → chép trước đó; phiên gửi cuối ngày 226 KHOÁT (biết chữ) chép thẻ ra giấy bản, bảo đã đốt; đêm 231 Khoát ở lại xây nốt bệ lò khí. '
      'Sáng 234: Tràng dặn 3 chỗ giấu bồ giống khác nhau (Thọ – lò rèn xưởng, Lù – nhà người làng chài, Khoát – kho thấp cũ ở kho chung), bồ giống vẫn ở gian máy; người làng chài canh nhà mình, ông mõ canh xưởng. '
      'Đêm 235: Tràng + ông cụ làng trên nấp cạnh đống rơm sân kho; 2 gia nhân nhà Chánh cầm đuốc lục kho thấp («nó bảo chắc chắn đêm nay»), chỗ khác không ai đến. '
      'Sáng 236: Khoát nhận – mẹ ốm, nợ nhà Chánh 5 thúng thóc, quản Tuất doạ lấy ruộng lĩnh canh, hứa xoá nợ; chép từ tờ giấy đối chiếu chưa đốt; khai cả đường bè con lạch cũ và ngày bè chở hàng. Lù đòi đuổi, bác Thọ giữ; bà cụ Tứ: đuổi đi thì nó về với ai. '
      'Chiều 236: Khoát tự kể trước người năm làng; người lĩnh canh: nhà tôi cũng nợ nhà Chánh; ông cụ làng trên: việc thóc gửi năm làng cùng bàn; Khoát làm công ở lò không lấy thóc. '
      'Đêm 236 – sáng 237: thị khắc lại thẻ tre không ghi tên (mỗi nhà 1 dấu riêng); bồ giống chia 5 phần, mỗi làng giữ 1. Sáng 237: bè khoai sắp đi lạch cũ thì ông lái đò báo lính + gia nhân Tham Kỳ chặn bến tỉnh lẫn miệng lạch cũ – không hạt thóc nào ra vào bãi bồi (tập 42).')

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
          thumb=dict(text='Kẻ phản bội', hl='phản bội', sub='Xuyên không – Vợ nhặt', badge=f'TẬP {N}'),
          b3d=dict(set='xuong', may=1, kho=1, van=1, lens_mul=1.0 if LAND else 1.25))
os.makedirs(OUT, exist_ok=True)
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w', encoding='utf-8'), ensure_ascii=False)
if __name__ == '__main__':
    for i, s in enumerate(S):
        for q in re.split(r'(?<=[.?!…])\s+', s['say']):
            if len(q.split()) > 20: print('CÂU DÀI', i, q)
        if i and S[i - 1]['c3'] == s['c3']: print('TRÙNG GÓC', i)
    print(len(S), 'cảnh', sum(len(s['say'].split()) for s in S), 'từ')
