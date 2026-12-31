"""LIÊN THIÊN 2.5D – Vợ nhặt, Tập 39 «Căn phòng chế tạo máy» (31/12/2026 lượt 10:23). Ý 35 trong dàn ý của chủ: mở rộng xưởng, động cơ đốt trong, máy phát điện.
Toàn bộ phóng tác. Bối cảnh 3D: xưởng đêm (máy nổ gỉ, cần nuoc=1) + GIAN CHẾ TẠO mới (lang1945.phong_may, x 690: máy nổ, lò khí than, thùng lọc, máy phát).
Thất bại/sửa: khí than nóng mang nhựa → hắc ín bết ống, máy tắt → ống làm nguội + thùng lọc; không có tia lửa → nam châm máy đánh lửa yếu → từ hoá lại bằng cuộn dây + pin chồng.
Móc câu tập 40: ô tô đen đỗ đầu bãi bồi, quản Tuất cúi rạp, người bước xuống không phải Chánh Hợi.
python3 xk_vo_nhat_t39_3d.py <thu_muc> [landscape] -> spec.json
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'b3d'))
import goc
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
LAND = len(sys.argv) > 2 and sys.argv[2] == 'landscape'
N = 39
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
TENTAP = 'Căn phòng chế tạo máy'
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
TEN = ['Khối sắt gỉ (tối 210)', 'Một gian cho máy (211–214)', 'Tháo từng con ốc (215–219)', 'Cái lò ăn than (220–221)',
       'Hắc ín (222)', 'Làm nguội và lọc (223–224)', 'Tia lửa (225)', 'Máy nổ (226)', 'Chiếc ô tô đen (227)']
P_ = [
 [
  dict(say='Tôi là người xuyên không vào thân anh Tràng.', b3=dict(XN), c3=goc.toan(1.4, .1, xa=9.5, cao=3.0, lech=1.2, day=2),
       cast=[C('tho', (-1.4, .6), pose='ngoi', expr='surprised', tag=False), C('lu', (4.2, .3), face=-1, expr='happy', tag=False), C('toi', (1.0, -.4), expr='normal', tag=False)],
       kb=K('toàn cảnh lán xưởng đêm, máy nổ gỉ trước lán', 'mọi người quanh khối sắt', 'bác Thọ, Lù', 'tối 210', 'lửa lách tách')),
  dict(say='Tập trước, làng chài đã sạch bệnh. Tối ấy, Lù kéo về một cái máy nổ ô tô hỏng.', b3=dict(XN), c3=goc.can(1.0, -.4, lech=.8),
       cast=[C('toi', (1.0, -.4), expr='normal')], kb=K('cận Tràng', 'Tràng nhìn khối sắt', mt='đêm')),
  dict(say='Tôi cạo gỉ, chỉ cho bác Thọ bốn cái ống tròn: đây là bốn xi lanh.', b3=dict(XN), c3=goc.dac_ta(2.4, .2, .5, 2.0, .9, 36),
       cast=[], kb=K('đặc tả bốn xi lanh gỉ', 'lớp gỉ bong', mt='đêm', am='tiếng cạo sắt')),
  dict(say='Trong mỗi ống có một pít-tông. Hơi đốt nổ bên trong, đẩy pít-tông, quay bánh đà.', b3=dict(XN), c3=goc.can(1.0, -.4, lech=-1.0, xa=2.4, l=40),
       cast=[C('toi', (1.0, -.4), tay='chi', expr='normal', act=[[0, 'vay']])], kb=K('cận Tràng giảng', 'Tràng chỉ tay', mt='đêm')),
  dict(say='Bác Thọ nhíu mày: chạy bằng gì? Xăng bây giờ còn quý hơn gạo.', b3=dict(XN), c3=goc.can(-1.4, .6, lech=.8),
       cast=[C('tho', (-1.4, .6), pose='ngoi', expr='surprised', act=[[0, 'lac']])], kb=K('cận bác Thọ', 'bác lắc đầu', mt='đêm')),
  dict(say='Lù gãi đầu: thế thì kéo về làm gì cho nặng?', b3=dict(XN), c3=goc.can(4.2, .3, lech=-.8),
       cast=[C('lu', (4.2, .3), face=-1, expr='sad', act=[[0, 'lac']])], kb=K('cận Lù', 'Lù gãi đầu', mt='đêm')),
  dict(say='Tôi cười: cái máy này sẽ không uống xăng. Nó sẽ ăn than.', b3=dict(XN), c3=goc.thap(1.0, -.4),
       cast=[C('toi', (1.0, -.4), expr='happy', act=[[0, 'gat']])], kb=K('góc thấp Tràng', 'Tràng cười', mt='đêm', am='nhạc lên')),
 ],
 [
  dict(say='Sáng hôm sau, tôi chọn một khoảnh đất cao cạnh xưởng, cách xa lò rèn.', b3=dict(PC), c3=goc.toan(PX + .5, .6, xa=10, cao=3.4, lech=1.2, day=1.5),
       cast=[C('toi', P(-2.6, .6), expr='normal', tag=False), C('tho', P(-.8, .9), expr='normal', tag=False), C('kt', P(1.0, .5), face=-1, expr='normal', tag=False)],
       kb=K('toàn cảnh khoảnh đất mới, khung cột đang dựng', 'mọi người đứng ngắm', 'bác Thọ, Khoát', 'sáng 211', 'chim hót')),
  dict(say='Máy có những chi tiết nhỏ như hạt đỗ. Bụi lọt vào thì mòn, mưa hắt vào thì gỉ.', b3=dict(PC), c3=goc.can(PX - 2.6, .6, lech=.8),
       cast=[C('toi', P(-2.6, .6), expr='normal')], kb=K('cận Tràng', 'Tràng giơ tay', mt='sáng')),
  dict(say='Phải có một gian riêng, kín gió, sáng sủa, khoá được cửa.', b3=dict(PC), c3=goc.trung(PX - 1.7, .75, lech=-.8, xa=4.6),
       cast=[C('toi', P(-2.6, .6), tay='chi', expr='normal', act=[[0, 'vay']]), C('tho', P(-.8, .9), face=-1, expr='normal', act=[[1, 'gat']])], kb=K('Tràng bàn với bác Thọ', 'Tràng chỉ khung cột', 'bác Thọ', 'sáng')),
  dict(say='Bác Thọ với Khoát dựng cột, đắp tường đất trộn rơm, lợp ngói đổi của làng gốm.', b3=dict(PC), c3=goc.trung(PX + .1, .7, lech=.8, xa=4.6),
       cast=[C('tho', P(-.8, .9), do='bua', expr='happy'), C('kt', P(1.0, .5), face=-1, expr='happy', act=[[0, 'gat']])], kb=K('bác Thọ và Khoát dựng gian', 'bác Thọ cầm búa', 'Khoát', 'ngày 212')),
  dict(say='Mái ngói không bén lửa như mái tranh. Đêm cháy lán năm nào, tôi chưa quên.', b3=dict(PT), c3=goc.can(PX - 2.6, .6, lech=-1.0, xa=2.4, l=40),
       cast=[C('toi', P(-2.6, .6), expr='sad')], kb=K('cận Tràng', 'Tràng nhìn mái', mt='ngày 213', am='nhạc trầm')),
  dict(say='Thị kê một chiếc bàn thợ dài dọc tường sau, đóng giá gỗ để đồ.', b3=dict(PT), c3=goc.dac_ta(PX - .4, 5.5, 1.1, 3.0, .7, 30),
       cast=[], kb=K('đặc tả bàn thợ và giá đồ', 'bàn gỗ, hộp xếp ngăn', mt='ngày')),
  dict(say='Mỗi ngăn một thứ: bu-lông, đinh, dây đồng, giẻ lau. Không ai được để lẫn.', b3=dict(PT), c3=goc.can(PX + 1.6, 2.7, lech=.8),
       cast=[C('thi', P(1.6, 2.7), face=-1, expr='normal', act=[[0, 'vay']])], kb=K('cận thị trong gian', 'thị dặn dò', mt='ngày')),
  dict(say='Chiều ngày hai trăm mười bốn, gian chế tạo máy đầu tiên của làng đã xong.', b3=dict(PT), c3=goc.toan(PX, .6, xa=10, cao=3.2, lech=-1.2, day=1.5),
       cast=[C('thi', P(-2.4, .5), expr='happy', tag=False), C('tho', P(-.6, .8), expr='happy', tag=False), C('toi', P(1.2, .4), face=-1, expr='happy', tag=False)],
       kb=K('toàn cảnh gian chế tạo xong', 'mọi người ngắm gian mới', 'thị, bác Thọ', 'chiều 214', 'nhạc ấm')),
  dict(say='Bác Thọ chống nạnh ngắm mãi: cả đời rèn cuốc, chưa từng có cái xưởng tử tế thế này.', b3=dict(PT), c3=goc.can(PX - .6, .8, lech=.8),
       cast=[C('tho', P(-.6, .8), expr='happy', act=[[0, 'gat']])], kb=K('cận bác Thọ', 'bác chống nạnh cười', mt='chiều')),
 ],
 [
  dict(say='Chúng tôi dựng palăng tre, treo khối máy lên giá, rồi bắt đầu tháo.', b3=dict(PTH), c3=goc.trung(PX, 2.7, lech=-.8, xa=4.8),
       cast=[C('toi', P(-1.5, 2.6), expr='normal'), C('lu', P(1.5, 2.7), face=-1, expr='normal', act=[[0, 'gat']])], kb=K('Tràng và Lù bên giá máy', 'hai người tháo máy', 'Lù', 'ngày 215', 'tiếng cờ lê')),
  dict(say='Tháo con ốc nào, Lù buộc một thẻ tre đánh số, xếp lên chiếu đúng thứ tự.', b3=dict(PTH), c3=goc.dac_ta(PX - 2.6, 2.8, .1, 1.9, 1.3, 36),
       cast=[], kb=K('đặc tả chiếu bày chi tiết có thẻ tre', 'pít-tông, bugi, bu-lông', mt='ngày')),
  dict(say='Tôi dặn: tháo ra mà không nhớ đường lắp lại, thì chỉ còn là đống sắt vụn.', b3=dict(PTH), c3=goc.can(PX - 1.5, 2.6, lech=.8),
       cast=[C('toi', P(-1.5, 2.6), expr='normal', act=[[0, 'gat']])], kb=K('cận Tràng dặn', 'Tràng nghiêm mặt', mt='ngày')),
  dict(say='Nắp máy mở ra. Bốn pít-tông gỉ bó cứng trong xi lanh.', b3=dict(PTH), c3=goc.dac_ta(PX, 3.6, 1.2, 1.8, .8, 38),
       cast=[], kb=K('đặc tả bốn miệng xi lanh', 'gỉ bám đen', mt='ngày', am='nhạc hụt')),
  dict(say='Lù định lấy búa nện. Bác Thọ vội giữ tay lại.', b3=dict(PTH), c3=goc.trung(PX + 2.3, 2.7, lech=.8, xa=4.6),
       cast=[C('lu', P(1.5, 2.7), do='bua', expr='normal'), C('tho', P(3.2, 2.8), face=-1, expr='surprised', act=[[0, 'lac']])], kb=K('Lù cầm búa, bác Thọ ngăn', 'bác Thọ xua tay', 'Lù', 'ngày')),
  dict(say='Bác đổ dầu lạc ngâm suốt hai đêm, rồi gõ nhè nhẹ bằng khúc gỗ.', b3=dict(PTH), c3=goc.can(PX + 3.2, 2.8, lech=-.8),
       cast=[C('tho', P(3.2, 2.8), face=-1, expr='normal', act=[[0, 'gat']])], kb=K('cận bác Thọ', 'bác gõ khẽ', mt='ngày 216', am='tiếng gõ gỗ')),
  dict(say='Sáng thứ ba, từng pít-tông trượt ra. Gỉ chỉ bám ngoài, lòng xi lanh vẫn nhẵn.', b3=dict(PTH), c3=goc.dac_ta(PX - 2.75, 2.65, .15, 1.4, .8, 42),
       cast=[], kb=K('đặc tả bốn pít-tông trên chiếu', 'thép sáng dưới gỉ', mt='sáng 218', am='nhạc lên')),
  dict(say='Thị lấy tro mịn với giẻ, kỳ cọ từng chi tiết cho sáng lên.', b3=dict(PTH), c3=goc.can(PX - 2.0, 2.4, lech=.8, xa=2.4),
       cast=[C('thi', P(-2.0, 2.4), pose='ngoi', expr='normal')], kb=K('cận thị ngồi lau chi tiết', 'thị kỳ cọ', mt='ngày')),
  dict(say='Ngày hai trăm mười chín, máy lắp lại đủ, không thừa một con ốc nào.', b3=dict(PM), c3=goc.dac_ta(PX - .1, 3.6, 1.0, 2.2, .7, 34),
       cast=[], kb=K('đặc tả máy lắp xong, sạch bóng', 'máy sáng', mt='ngày 219')),
 ],
 [
  dict(say='Giờ đến cái bụng của máy. Tôi vẽ lên tường một cái lò đứng, cao hơn đầu người.', b3=dict(PM), c3=goc.can(PX - 1.5, 2.6, lech=-.8),
       cast=[C('toi', P(-1.5, 2.6), tay='chi', expr='normal', act=[[0, 'vay']])], kb=K('cận Tràng vẽ lò', 'Tràng chỉ tường', mt='ngày 220')),
  dict(say='Than củi đổ từ trên xuống, đốt ở dưới, chỉ cho vào rất ít gió.', b3=dict(PLK), c3=goc.dac_ta(PX + 6.4, 3.0, 1.1, 3.0, .6, 30),
       cast=[], kb=K('đặc tả lò khí than', 'than hồng ở cửa gió', mt='ngày 221')),
  dict(say='Than cháy thiếu gió sinh ra một thứ khí đốt được. Dẫn khí ấy vào máy thay xăng.', b3=dict(PLK), c3=goc.can(PX + 5.4, 1.4, lech=.8),
       cast=[C('toi', P(5.4, 1.4), expr='normal', act=[[0, 'gat']])], kb=K('cận Tràng bên lò', 'Tràng giảng', mt='ngày')),
  dict(say='Mấy năm chiến tranh ở trời Tây, xăng khan, người ta cho ô tô chạy bằng lò than.', b3=dict(PLK), c3=goc.thap(PX + 5.4, 1.4),
       cast=[C('toi', P(5.4, 1.4), expr='normal')], kb=K('góc thấp Tràng', 'Tràng ngẩng nhìn lò', mt='ngày')),
  dict(say='Ở Sài Gòn, từ mấy năm trước cũng đã có xưởng lắp lò than cho xe.', b3=dict(PLK), c3=goc.can(PX + 5.4, 1.4, lech=-1.0, xa=2.4, l=40),
       cast=[C('toi', P(5.4, 1.4), expr='normal')], kb=K('cận Tràng', 'Tràng gật gù', mt='ngày')),
  dict(say='Bác Thọ cuốn tôn thành thân lò, Khoát xây bệ gạch, Lù gánh than từ bãi hầm về.', b3=dict(PLK), c3=goc.trung(PX + 7.4, 1.2, lech=.8, xa=4.8),
       cast=[C('tho', P(6.5, 1.3), expr='happy', act=[[0, 'gat']]), C('lu', P(8.4, 1.1), face=-1, do='ganh', expr='happy')], kb=K('bác Thọ và Lù bên lò', 'Lù gánh than', 'Lù, bác Thọ', 'ngày')),
  dict(say='Một đường ống sắt nối từ lò, chạy xuyên tường, vào thẳng cổ máy.', b3=dict(PLK), c3=goc.dac_ta(PX + 5.6, 3.4, 1.5, 3.0, .3, 30),
       cast=[], kb=K('đặc tả ống khí chạy xuyên tường', 'ống sắt', mt='ngày')),
 ],
 [
  dict(say='Sáng ngày hai trăm hai mươi hai, cả xóm kéo đến xem. Lò đỏ lửa, khói bốc ngùn ngụt.', b3=dict(PH, hac_in=0), c3=goc.toan(PX + 2.5, .5, xa=10.5, cao=3.4, lech=1.2, day=1.5),
       cast=[C('d1', P(-2.6, .4), expr='surprised', tag=False), C('me', P(-.8, .7), expr='normal', tag=False), C('kt', P(1.0, .6), expr='normal', tag=False), C('toi', P(3.0, .4), expr='normal', tag=False), C('d2', P(4.8, .6), face=-1, expr='surprised', tag=False)],
       kb=K('toàn cảnh xóm kéo đến xem lò', 'dân làng đứng xem', 'dân làng, bà cụ Tứ, Khoát', 'sáng 222', 'tiếng xì xào')),
  dict(say='Lù với Khoát thay nhau quay tay. Máy ho lụ khụ mấy tiếng rồi tắt ngấm.', b3=dict(PH, hac_in=0), c3=goc.trung(PX + .2, 2.6, lech=.8, xa=4.8),
       cast=[C('kt', P(-1.0, 2.5), expr='normal'), C('lu', P(1.4, 2.5), face=-1, expr='normal', act=[[0, 'run']])], kb=K('Lù quay máy, Khoát chờ', 'Lù quay tay', 'Khoát', 'sáng', 'máy ho lụ khụ')),
  dict(say='Quay đến lần thứ mười thì máy chẳng nổ nữa.', b3=dict(PH, hac_in=0), c3=goc.can(PX + 1.4, 2.5, lech=-.8),
       cast=[C('lu', P(1.4, 2.5), face=-1, expr='sad', act=[[0, 'lac']])], kb=K('cận Lù mệt', 'Lù thở hổn hển', mt='sáng', am='nhạc hụt')),
  dict(say='Tôi tháo ống ra xem. Bên trong bết một lớp nhựa đen, nhớp nháp như hắc ín.', b3=dict(PH), c3=goc.dac_ta(PX + 7.4, 2.2, .05, 1.8, 1.3, 36),
       cast=[], kb=K('đặc tả vũng hắc ín và giẻ đen', 'nhựa đen', mt='sáng')),
  dict(say='Khí ra khỏi lò còn nóng, mang theo hơi nước, bụi than và nhựa. Vào máy là dính bết.', b3=dict(PH), c3=goc.can(PX + 5.6, 1.2, lech=.8),
       cast=[C('toi', P(5.6, 1.2), expr='sad')], kb=K('cận Tràng', 'Tràng cau mày', mt='sáng')),
  dict(say='Có người cười khẩy: máy ăn than, ăn xong thì chết nghẹn.', b3=dict(PH), c3=goc.can(PX + 3.6, .5, lech=-.8),
       cast=[C('d2', P(3.6, .5), face=-1, expr='happy', act=[[0, 'lac']])], kb=K('cận dân làng cười khẩy', 'người kia lắc đầu', mt='sáng')),
  dict(say='Thị lặng lẽ cầm giẻ, ngồi lau từng đoạn ống.', b3=dict(PH), c3=goc.can(PX + 7.0, 1.4, lech=-.8, xa=2.4),
       cast=[C('thi', P(7.0, 1.4), pose='ngoi', face=-1, expr='sad')], kb=K('cận thị ngồi lau ống', 'thị lau ống', mt='chiều', am='nhạc trầm')),
 ],
 [
  dict(say='Tôi nghĩ suốt đêm. Khí phải được làm nguội và lọc sạch trước khi vào máy.', b3=dict(PLK), c3=goc.can(PX + 5.6, 1.2, lech=-1.0, xa=2.4, l=40),
       cast=[C('toi', P(5.6, 1.2), expr='normal')], kb=K('cận Tràng', 'Tràng ngẫm nghĩ', mt='ngày 223')),
  dict(say='Bác Thọ uốn ống sắt thành mấy khúc gấp. Khí đi qua nguội dần, nhựa đọng lại.', b3=dict(PLC), c3=goc.dac_ta(PX + 7.2, 3.0, 1.3, 2.8, .4, 32),
       cast=[], kb=K('đặc tả ống làm nguội uốn khúc', 'ống gấp khúc', mt='ngày')),
  dict(say='Rồi đến một thùng gỗ, xếp lớp than vụn, rơm khô, vải gai. Khí lách qua, bụi ở lại.', b3=dict(PLC), c3=goc.dac_ta(PX + 8.2, 3.0, .7, 2.2, .8, 36),
       cast=[], kb=K('đặc tả thùng lọc gỗ đai sắt', 'thùng lọc', mt='ngày 224')),
  dict(say='Lù hỏi: giống cái chum lọc nước ở làng chài hả anh?', b3=dict(PLC), c3=goc.trung(PX + 6.8, 1.2, lech=-.8, xa=4.6),
       cast=[C('toi', P(5.8, 1.2), expr='happy'), C('lu', P(7.8, 1.1), face=-1, expr='surprised')], kb=K('Lù hỏi Tràng', 'Lù chỉ thùng lọc', 'Lù', 'ngày')),
  dict(say='Tôi gật đầu. Chỉ khác là lần này mình lọc khí, không lọc nước.', b3=dict(PLC), c3=goc.can(PX + 5.8, 1.2, lech=.8),
       cast=[C('toi', P(5.8, 1.2), expr='happy', act=[[0, 'gat']])], kb=K('cận Tràng gật đầu', 'Tràng cười', mt='ngày', am='nhạc ấm')),
 ],
 [
  dict(say='Khí đã sạch, nhưng máy vẫn không nổ. Thiếu một tia lửa.', b3=dict(PLC), c3=goc.can(PX - 1.5, 2.6, lech=.8),
       cast=[C('toi', P(-1.5, 2.6), expr='sad')], kb=K('cận Tràng trong gian', 'Tràng lắc đầu', mt='ngày 225')),
  dict(say='Bugi phải bật tia lửa đúng lúc mới đốt được khí. Tia lửa ấy do máy đánh lửa sinh ra.', b3=dict(PTU), c3=goc.dac_ta(PX - 1.0, 5.4, 1.0, 1.5, .45, 40),
       cast=[], kb=K('đặc tả máy đánh lửa trên bàn thợ', 'nam châm móng ngựa', mt='ngày')),
  dict(say='Trong máy đánh lửa có cục nam châm. Nằm bãi sắt vụn lâu năm, nó đã yếu hẳn.', b3=dict(PTU), c3=goc.can(PX - 1.5, 2.6, lech=-1.0, xa=2.4, l=40),
       cast=[C('toi', P(-1.5, 2.6), expr='normal')], kb=K('cận Tràng', 'Tràng trầm ngâm', mt='ngày')),
  dict(say='Tôi nhớ thanh thép ngày trước, từ hoá được nhờ cuộn dây đồng và pin chồng.', b3=dict(PTU), c3=goc.thap(PX - 1.5, 2.6),
       cast=[C('toi', P(-1.5, 2.6), expr='happy', act=[[0, 'gat']])], kb=K('góc thấp Tràng', 'mắt Tràng sáng lên', mt='ngày', am='nhạc lên')),
  dict(say='Bác Thọ quấn lại cuộn nam châm điện. Thị xếp lại pin đồng kẽm, vải tẩm nước muối.', b3=dict(PTU), c3=goc.trung(PX + .1, 2.6, lech=.8, xa=4.6),
       cast=[C('tho', P(-1.0, 2.6), expr='normal', act=[[0, 'gat']]), C('thi', P(1.2, 2.7), face=-1, expr='normal')], kb=K('bác Thọ và thị làm việc', 'hai người cặm cụi', 'thị', 'ngày')),
  dict(say='Áp nam châm vào cuộn dây, gõ khẽ mấy lần. Nó hút bật cả cái kìm của bác Thọ.', b3=dict(PTU), c3=goc.dac_ta(PX - 1.3, 5.4, .95, 1.2, .6, 44),
       cast=[], kb=K('đặc tả cuộn nam châm điện, pin chồng', 'cuộn dây đồng', mt='ngày', am='tiếng kim loại bật')),
  dict(say='Bác Thọ trố mắt, rồi cười khà khà.', b3=dict(PTU), c3=goc.can(PX - 1.0, 2.6, lech=-.8),
       cast=[C('tho', P(-1.0, 2.6), expr='happy', act=[[0, 'gat']])], kb=K('cận bác Thọ cười', 'bác cười khà', mt='ngày')),
 ],
 [
  dict(say='Sáng ngày hai trăm hai mươi sáu, lò lại đỏ lửa. Lù xoa tay, nắm lấy tay quay.', b3=dict(PLC, khoi_den=KL), c3=goc.trung(PX + .6, 2.6, lech=-.8, xa=4.6),
       cast=[C('toi', P(-.6, 2.5), expr='normal'), C('lu', P(1.4, 2.6), face=-1, expr='happy', act=[[0, 'gat']])], kb=K('Lù chuẩn bị quay máy', 'Lù xoa tay', 'Tràng', 'sáng 226')),
  dict(say='Một vòng, hai vòng. Máy giật mạnh, rồi nổ phành phạch, khói phụt ra đằng ống xả.', b3=dict(PR), c3=goc.dac_ta(PX - .1, 3.6, 1.0, 2.0, .6, 36),
       cast=[], kb=K('đặc tả máy nổ, bánh đà quay', 'bánh đà quay tít', mt='sáng', am='máy nổ phành phạch')),
  dict(say='Bánh đà quay tít. Cả xóm reo ầm lên.', b3=dict(PR), c3=goc.toan(PX + 1.0, .5, xa=10, cao=3.4, lech=-1.2, day=1.5),
       cast=[C('d1', P(-2.6, .4), expr='happy', act=[[0, 'nhay']], tag=False), C('me', P(-.8, .7), expr='happy', tag=False), C('be', P(.8, .3), s=.75, expr='happy', act=[[0, 'nhay']], tag=False), C('d2', P(2.4, .6), face=-1, expr='happy', act=[[0, 'vay']], tag=False), C('thi', P(4.0, .5), face=-1, expr='happy', tag=False)],
       kb=K('toàn cảnh xóm reo hò', 'mọi người nhảy cẫng', 'dân làng, bà cụ Tứ, bé Tí, thị', 'sáng', 'tiếng reo')),
  dict(say='Bà cụ Tứ bịt tai, nhưng mắt vẫn cười.', b3=dict(PR), c3=goc.can(PX - .8, .7, lech=.8),
       cast=[C('me', P(-.8, .7), expr='happy', act=[[0, 'gat']])], kb=K('cận bà cụ Tứ', 'bà bịt tai cười', mt='sáng')),
  dict(say='Tôi lắp dây cu-roa từ bánh đà sang máy phát.', b3=dict(PD), c3=goc.dac_ta(PX + 1.4, 3.7, .95, 2.2, .6, 34),
       cast=[], kb=K('đặc tả dây cu-roa và máy phát', 'cu-roa chạy', mt='ngày')),
  dict(say='Đêm ấy, bóng đèn trong gian máy sáng rực, không chập chờn như khi guồng nước yếu.', b3=dict(PDN), c3=goc.toan(PX + .5, .6, xa=9.5, cao=3.2, lech=1.0, day=1.5),
       cast=[C('thi', P(-2.6, .6), expr='happy', tag=False), C('toi', P(-.8, .4), expr='happy', tag=False), C('tho', P(2.8, .7), face=-1, expr='happy', tag=False)],
       kb=K('toàn cảnh gian máy sáng đèn ban đêm', 'mọi người ngắm đèn', 'thị, bác Thọ', 'đêm 226', 'tiếng máy đều')),
  dict(say='Mùa cạn sắp đến, nước sông xuống, guồng quay chậm. Có máy nổ, đèn vẫn sáng.', b3=dict(PDN), c3=goc.can(PX - .8, .4, lech=-1.0, xa=2.4, l=40),
       cast=[C('toi', P(-.8, .4), expr='happy')], kb=K('cận Tràng đêm', 'Tràng mỉm cười', mt='đêm')),
  dict(say='Bác Thọ ngồi nhìn bóng đèn rất lâu: hoá ra sắt vụn cũng biết làm việc.', b3=dict(PDN), c3=goc.can(PX + 2.8, .7, lech=.8),
       cast=[C('tho', P(2.8, .7), pose='ngoi', face=-1, expr='happy')], kb=K('cận bác Thọ ngồi ngắm đèn', 'bác ngồi lặng', mt='đêm', am='nhạc ấm')),
 ],
 [
  dict(say='Nhưng tiếng máy nổ vọng đi rất xa, sang tận bến tỉnh.', b3=dict(PD), c3=goc.toan(PX + 2.0, .6, xa=11, cao=3.8, lech=-1.0, day=1.0),
       cast=[], kb=K('toàn cảnh gian máy, khói xả bay xa', 'khói bay', mt='ngày 227', am='tiếng máy vọng')),
  dict(say='Chiều hôm sau, Lù chạy vào báo: có chiếc ô tô đen đỗ ở đầu bãi bồi.', b3=dict(PD), c3=goc.lia(PX - 6.0, PX - 2.2, y=.6, xa=5.0),
       cast=[C('lu', P(-6.4, .6), wto=[PX - 2.0, .6], mv=.8, run=1, expr='surprised')], kb=K('lia theo Lù chạy vào', 'Lù chạy', mt='chiều 227', am='nhạc căng')),
  dict(say='Quản Tuất mở cửa xe, cúi rạp người.', b3=dict(PD), c3=goc.can(PX - 6.4, .4, lech=.8),
       cast=[C('tu', P(-6.4, .4), pose='cui', expr='normal')], kb=K('cận quản Tuất cúi rạp', 'Tuất cúi người', mt='chiều')),
  dict(say='Người bước xuống không phải Chánh Hợi. Ông ta nhìn thẳng vào gian máy của tôi.', b3=dict(PD), c3=goc.can(PX - 1.2, .5, lech=-1.0, xa=2.4, l=40),
       cast=[C('toi', P(-1.2, .5), expr='surprised')], kb=K('cận Tràng sững lại', 'Tràng nhìn ra bãi', mt='chiều', am='nhạc treo, CÒN TIẾP')),
 ],
]
P = P_
KIEM = ['Nối móc câu tập 38: tối ngày 210 ở xưởng, Lù kéo về máy nổ ô tô hỏng đổi ở bãi sắt vụn phố tỉnh; bác Thọ hỏi làm được gì; Tràng: chạy lại được thì xưởng sang thời khác.',
        'Giữ dữ kiện cũ: bác Thọ, Lù, Khoát, thị, bà cụ Tứ, bé Tí; làng gốm (tập 36) đổi ngói; lán tranh từng bị đốt (tập 33) → gian mới lợp ngói; thanh thép từ hoá bằng cuộn dây + pin chồng (tập 20); guồng nước + máy phát (tập 21, 24); chum lọc nước làng chài (tập 38); quản Tuất.',
        'Kỹ thuật hợp lý 1945: máy nổ 4 xi lanh (pít-tông, bánh đà, bugi, máy đánh lửa có nam châm); gỉ bó pít-tông → ngâm dầu + gõ gỗ; tháo có đánh số; LÒ KHÍ THAN (gazogène: than củi cháy thiếu gió sinh khí đốt được) – thời chiến xăng khan, châu Âu và Đông Dương dùng xe chạy lò than; khí nóng mang nhựa/hắc ín làm bết máy → ống làm nguội + thùng lọc (than vụn, rơm, vải); nam châm máy đánh lửa yếu → từ hoá lại bằng nam châm điện; máy nổ kéo máy phát bằng dây cu-roa.',
        'Thất bại/sửa: ngày 222 máy ho rồi tắt, ống bết hắc ín → làm nguội + lọc; ngày 225 khí sạch nhưng không có tia lửa → từ hoá lại nam châm; ngày 226 máy nổ, chạy máy phát.',
        'Nguồn chi tiết lò than: louwmanmuseum.nl (Hotchkiss Gazogène), en.wikipedia.org/wiki/Wood_gas_generator (nhựa làm bết máy, làm nguội + lọc), entreprises-coloniales.fr (Gazauto Saigon – xưởng lắp gazogène ở Sài Gòn năm 1939). Nguyên tác: Tràng, thị, bà cụ Tứ, xóm ngụ cư (Vợ nhặt – Kim Lân).',
        'Kiểu hình 2.5D: xưởng đêm (máy nổ gỉ – may_no, cần nuoc=1), GIAN CHẾ TẠO mới (lang1945.phong_may, x 690: khung cột, tường đất, mái ngói, bàn thợ, giá đồ, máy nổ gỉ/tháo/lắp, chiếu chi tiết, palăng, lò khí than, ống làm nguội, thùng lọc, hắc ín, bàn từ hoá, máy phát + cu-roa, bóng đèn).',
        'Móc câu tập 40 «Một thế lực không muốn anh tồn tại»: chiều 227 ô tô đen đỗ đầu bãi bồi, quản Tuất cúi rạp, người bước xuống không phải Chánh Hợi (nhân vật hư cấu, chưa lộ tên).']
SO = ('Ngày 210–227. Tối 210: máy nổ ô tô 4 xi lanh gỉ ở sân xưởng; xăng khan quý hơn gạo; Tràng: máy sẽ ăn than. Ngày 211–214: GIAN CHẾ TẠO trên khoảnh đất cao cạnh xưởng, xa lò rèn – cột gỗ, tường đất trộn rơm, cửa sổ chấn song, '
      'MÁI NGÓI đổi của làng gốm (không bén lửa), bàn thợ dài + giá ngăn (bu-lông, đinh, dây đồng, giẻ), khoá được cửa. Ngày 215–219: palăng tre, tháo máy, thẻ tre đánh số, chiếu chi tiết; pít-tông gỉ bó → bác Thọ ngâm dầu lạc 2 đêm, gõ gỗ; '
      'thị lau bằng tro + giẻ; máy lắp lại đủ. Ngày 220–221: LÒ KHÍ THAN (thân tôn, bệ gạch, than củi Lù gánh từ bãi hầm), ống sắt xuyên tường vào máy. Ngày 222: cả xóm xem, máy ho rồi tắt, ống bết hắc ín; người cười «ăn than chết nghẹn». '
      'Ngày 223–224: ống làm nguội uốn khúc + thùng lọc gỗ (than vụn, rơm khô, vải gai). Ngày 225: không có tia lửa – nam châm máy đánh lửa yếu → từ hoá lại bằng cuộn nam châm điện + pin đồng kẽm. '
      'Ngày 226: máy nổ, bánh đà quay; dây cu-roa kéo máy phát; đêm 226 bóng đèn gian máy sáng đều (mùa cạn guồng yếu vẫn có điện). Chiều 227: ô tô đen đỗ đầu bãi bồi, quản Tuất cúi rạp, người bước xuống không phải Chánh Hợi – tập 40.')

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
          thumb=dict(text='Máy nổ ăn than', hl='ăn than', sub='Xuyên không – Vợ nhặt', badge=f'TẬP {N}'),
          b3d=dict(set='xuong', chay=1, dung=1, nuoc=1, may=1, lens_mul=1.0 if LAND else 1.25))
os.makedirs(OUT, exist_ok=True)
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w', encoding='utf-8'), ensure_ascii=False)
if __name__ == '__main__':
    for i, s in enumerate(S):
        for q in re.split(r'(?<=[.?!…])\s+', s['say']):
            if len(q.split()) > 20: print('CÂU DÀI', i, q)
        if i and S[i - 1]['c3'] == s['c3']: print('TRÙNG GÓC', i)
    print(len(S), 'cảnh', sum(len(s['say'].split()) for s in S), 'từ')
