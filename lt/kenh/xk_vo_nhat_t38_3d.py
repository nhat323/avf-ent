"""LIÊN THIÊN 2.5D – Vợ nhặt, Tập 38 «Người chết vì bệnh» (31/12/2026 lượt 00:23). Ý 34 trong dàn ý của chủ: dịch bệnh, vệ sinh kém; nước sạch, nhà vệ sinh, dạy vệ sinh cộng đồng.
Toàn bộ phóng tác. Bối cảnh 3D: kho chung (x 470) + LÀNG CHÀI mới (lang1945.lang_chai, x 580) + xưởng đêm (máy nổ gỉ).
Thất bại/sửa: lọc chum cát–than–sỏi làm nước trong → mấy nhà uống không đun → thêm 2 trẻ ốm → trong chưa phải là sạch, phải đun sôi; thiếu củi → trấu + bếp kín.
Móc câu tập 39: Lù đổi được máy nổ ô tô hỏng ở bãi sắt vụn phố tỉnh.
python3 xk_vo_nhat_t38_3d.py <thu_muc> [landscape] -> spec.json
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'b3d'))
import goc
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
LAND = len(sys.argv) > 2 and sys.argv[2] == 'landscape'
N = 38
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
TENTAP = 'Người chết vì bệnh'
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
TEN = ['Tin dữ từ làng chài (chiều 195)', 'Bãi bờ đầu nguồn (tối 195)', 'Đêm cứu người (đêm 195)', 'Nước phải trong (196–197)',
       'Trong chưa phải là sạch (198)', 'Củi từ trấu (199–202)', 'Tay sạch, đất sạch (203–207)', 'Không thêm ai (210)', 'Khối sắt gỉ (tối 210)']
P = [
 [
  dict(say='Tôi là người xuyên không vào thân anh Tràng.', b3=dict(KO), c3=goc.toan(KX + .4, .6, xa=7.0, cao=2.6, lech=1.2, day=1.5),
       cast=[C('thi', KK(-2.2, .8), expr='sad', tag=False), C('toi', KK(-.8, .5), expr='normal', tag=False), C('ld', KK(1.6, .6), face=-1, expr='sad', tag=False), C('me', KK(3.0, .9), face=-1, expr='sad', tag=False)],
       kb=K('toàn cảnh kho chung, ông lái đò vừa chạy tới', 'mọi người sững lại', 'thị, ông lái đò, bà cụ Tứ', 'chiều ngày 195', 'nhạc mở')),
  dict(say='Tập trước, năm làng có kho thóc chung. Nhưng làng chài bỗng có người ốm.', b3=dict(KO), c3=goc.can(KX - .8, .5, lech=.8),
       cast=[C('toi', KK(-.8, .5), expr='sad')], kb=K('cận Tràng', 'Tràng cau mày', mt='chiều')),
  dict(say='Ông lái đò thở dốc: mấy nhà ốm đã ba hôm, nằm li bì, ăn gì nôn nấy.', b3=dict(KO), c3=goc.can(KX + 1.6, .6, lech=-.8),
       cast=[C('ld', KK(1.6, .6), face=-1, expr='sad', act=[[0, 'lac']])], kb=K('cận ông lái đò', 'ông thở dốc, lắc đầu', mt='chiều')),
  dict(say='Bà cụ Tứ run giọng: năm nào đói to, sau là có dịch.', b3=dict(KO), c3=goc.can(KX + 3.0, .9, lech=.8),
       cast=[C('me', KK(3.0, .9), face=-1, expr='sad', act=[[0, 'run']])], kb=K('cận bà cụ Tứ', 'bà run run', mt='chiều', am='nhạc trầm')),
  dict(say='Tôi bảo Lù chèo đò sang ngay, chở theo hai chum nước đun sôi để nguội và một bao muối.', b3=dict(KO), c3=goc.trung(KX - .1, .55, lech=-.8, xa=4.6),
       cast=[C('toi', KK(-.8, .5), tay='chi', expr='normal', act=[[0, 'vay']]), C('lu', KK(.8, .6), face=-1, expr='surprised')], kb=K('Tràng giao việc cho Lù', 'Tràng chỉ tay về bến', 'Lù', 'chiều')),
  dict(say='Lù không hỏi lại một câu, chạy thẳng xuống bến.', b3=dict(KO), c3=goc.lia(KX + .8, KX + 5.0, y=.6, xa=5.0),
       cast=[C('lu', KK(.8, .6), wto=[KX + 5.4, .6], mv=.8, run=1, expr='normal')], kb=K('lia theo Lù chạy', 'Lù chạy', mt='chiều', am='nhạc gấp')),
 ],
 [
  dict(say='Chạng vạng, đò cập làng chài. Mùi tanh nồng xộc lên từ bãi bờ.', b3=dict(NBT), c3=goc.toan(NX - 1.5, .6, xa=10, cao=3.4, lech=1.2, day=1.5),
       cast=[C('toi', NN(-3.4, .6), expr='sad', tag=False), C('lu', NN(-1.8, .9), expr='sad', tag=False), C('lch', NN(.4, .6), face=-1, expr='sad', tag=False)],
       kb=K('toàn cảnh làng chài chạng vạng', 'đoàn Tràng lên bờ', 'Lù, người làng chài', 'chạng vạng 195', 'sóng vỗ')),
  dict(say='Rác, cá ươn, phân trâu dồn sát mép nước, ngay chỗ người ta múc nước về nấu.', b3=dict(NBT), c3=goc.dac_ta(NX - 3.2, 4.0, .1, 3.0, 1.6, 30),
       cast=[], kb=K('đặc tả bãi bẩn cạnh bến múc nước', 'rác, nước đọng', mt='chạng vạng')),
  dict(say='Người làng chài ra đón, mắt trũng sâu vì mấy đêm không ngủ.', b3=dict(NBT), c3=goc.can(NX + .4, .6, lech=-.8),
       cast=[C('lch', NN(.4, .6), face=-1, expr='sad')], kb=K('cận người làng chài', 'ông cúi đầu', mt='chạng vạng')),
  dict(say='Ông bảo nước sông đục thật, nhưng đời ông đời cha vẫn uống thế, có sao đâu.', b3=dict(NBT), c3=goc.can(NX + .4, .6, lech=.8, xa=2.4, l=40),
       cast=[C('lch', NN(.4, .6), face=-1, expr='normal', act=[[0, 'lac']])], kb=K('cận người làng chài nói', 'ông lắc đầu', mt='chạng vạng')),
  dict(say='Chum nước trong nhà gạn mãi vẫn vàng như nước vối.', b3=dict(NBT), c3=goc.dac_ta(NX - 5.35, 2.2, .55, 1.9, 1.3, 36),
       cast=[], kb=K('đặc tả ba chum nước sông vàng đục', 'nước vàng đục', mt='chạng vạng')),
  dict(say='Tôi biết bệnh này. Ở thời của tôi, người ta gọi là bệnh tả.', b3=dict(NBT), c3=goc.can(NX - 3.4, .6, lech=.8),
       cast=[C('toi', NN(-3.4, .6), expr='normal')], kb=K('cận Tràng', 'Tràng nhìn quanh', mt='chạng vạng', am='nhạc căng')),
  dict(say='Bệnh lây qua nước bẩn, qua tay bẩn, qua ruồi nhặng.', b3=dict(NBT), c3=goc.trung(NX - 2.6, .75, lech=-.8, xa=4.6),
       cast=[C('toi', NN(-3.4, .6), tay='chi', expr='normal', act=[[0, 'vay']]), C('lu', NN(-1.8, .9), face=-1, expr='surprised')], kb=K('Tràng giải thích cho Lù', 'Tràng chỉ ra bến', 'Lù', 'chạng vạng')),
  dict(say='Người ốm nôn và đi ngoài không dứt. Cái đáng sợ nhất là mất nước.', b3=dict(NBT), c3=goc.can(NX - 3.4, .6, lech=-1.0, xa=2.4, l=40),
       cast=[C('toi', NN(-3.4, .6), expr='sad')], kb=K('cận Tràng', 'Tràng trầm giọng', mt='chạng vạng')),
 ],
 [
  dict(say='Đêm ấy, chúng tôi dựng vội một cái lều riêng cho người ốm, cách xa bến nước.', b3=dict(NOM), c3=goc.toan(NX + 9.0, .6, xa=8.5, cao=3.0, lech=-1.0, day=1.5),
       cast=[C('lu', NN(7.2, .6), expr='normal', tag=False), C('toi', NN(8.8, .3), expr='normal', tag=False), C('thi', NN(11.4, .5), face=-1, expr='sad', tag=False)],
       kb=K('toàn cảnh lều cách ly đêm', 'mọi người dựng lều', 'Lù, thị', 'đêm 195', 'lửa lách tách')),
  dict(say='Thị nấu nước cháo loãng, nêm một nhúm muối, thêm chút đường phên.', b3=dict(NOM), c3=goc.can(NX + 11.4, .5, lech=-.8),
       cast=[C('thi', NN(11.4, .5), face=-1, do='noi', expr='normal')], kb=K('cận thị bưng nồi cháo', 'thị khuấy nồi', mt='đêm')),
  dict(say='Tôi dặn: cho người ốm uống từng thìa, liên tục. Nôn ra thì lại cho uống tiếp.', b3=dict(NOM), c3=goc.can(NX + 8.8, .3, lech=.8),
       cast=[C('toi', NN(8.8, .3), tay='chi', expr='normal', act=[[0, 'vay']])], kb=K('cận Tràng dặn', 'Tràng giơ tay', mt='đêm')),
  dict(say='Người mất bao nhiêu nước, phải bù lại bấy nhiêu.', b3=dict(NOM), c3=goc.thap(NX + 8.8, .3),
       cast=[C('toi', NN(8.8, .3), expr='normal', act=[[0, 'gat']])], kb=K('góc thấp Tràng', 'Tràng gật đầu', mt='đêm', am='nhạc lên')),
  dict(say='Bà cụ Tứ theo đò sang sau. Bà ngồi bón cho một đứa bé, cả đêm không chợp mắt.', b3=dict(NOM), c3=goc.can(NX + 10.0, .9, lech=.8),
       cast=[C('me', NN(10.0, .9), pose='ngoi', do='bat', expr='sad')], kb=K('cận bà cụ Tứ bón cháo', 'bà ngồi bón từng thìa', mt='đêm', am='nhạc ấm')),
  dict(say='Gần sáng, một cụ già làng chài không qua khỏi.', b3=dict(NOM), c3=goc.toan(NX + 9.0, .6, xa=9.5, cao=3.6, lech=1.0, day=.8),
       cast=[C('lch', NN(7.0, .6), expr='sad', tag=False), C('toi', NN(8.8, .3), expr='sad', tag=False), C('me', NN(10.0, .9), pose='ngoi', expr='sad', tag=False)],
       kb=K('toàn cảnh lều lúc gần sáng, lặng', 'mọi người cúi đầu', 'người làng chài, bà cụ Tứ', 'gần sáng 196', 'im lặng')),
  dict(say='Cả làng lặng đi. Không chặn từ gốc, sẽ còn nhiều người nữa.', b3=dict(NOM), c3=goc.can(NX + 8.8, .3, lech=-1.0, xa=2.4, l=40),
       cast=[C('toi', NN(8.8, .3), expr='sad')], kb=K('cận Tràng nắm chặt tay', 'Tràng siết tay', mt='đêm')),
  dict(say='Thị khẽ hỏi: gốc ở đâu hả mình? Tôi chỉ ra dòng sông.', b3=dict(NOM), c3=goc.trung(NX + 10.1, .4, lech=.8, xa=4.6),
       cast=[C('toi', NN(8.8, .3), tay='chi', expr='normal', act=[[1.0, 'vay']]), C('thi', NN(11.4, .5), face=-1, expr='sad')], kb=K('thị hỏi, Tràng chỉ ra sông', 'Tràng chỉ tay', 'thị', 'đêm')),
 ],
 [
  dict(say='Sáng hôm sau, tôi họp cả làng chài ngay bên bến.', b3=dict(N1), c3=goc.toan(NX - 1.2, .6, xa=9.5, cao=3.2, lech=1.2, day=1.5),
       cast=[C('tho', NN(-4.2, .9), expr='normal', tag=False), C('toi', NN(-2.6, .4), expr='normal', tag=False), C('lch', NN(-.8, .8), face=-1, expr='sad', tag=False), C('d3', NN(.8, .5), face=-1, expr='sad', tag=False)],
       kb=K('toàn cảnh họp ở bến làng chài', 'dân làng đứng quanh', 'bác Thọ, người làng chài, dân làng', 'sáng 196', 'tiếng sóng')),
  dict(say='Từ nay, không ai uống nước sông chưa đun sôi.', b3=dict(N1), c3=goc.can(NX - 2.6, .4, lech=.8),
       cast=[C('toi', NN(-2.6, .4), expr='normal', act=[[0, 'gat']])], kb=K('cận Tràng', 'Tràng dứt khoát', mt='sáng')),
  dict(say='Bác Thọ cắm cọc tre buộc vải đỏ ở bến. Chỗ này chỉ để giặt, không múc nước uống.', b3=dict(N1), c3=goc.dac_ta(NX - 1.8, 4.2, 1.2, 2.6, .3, 34),
       cast=[], kb=K('đặc tả cọc tre buộc vải đỏ ở bến', 'vải đỏ bay', mt='sáng')),
  dict(say='Người làng chài lắc đầu: cả làng uống nước đun thì lấy đâu ra củi?', b3=dict(N1), c3=goc.can(NX - .8, .8, lech=-.8),
       cast=[C('lch', NN(-.8, .8), face=-1, expr='sad', act=[[0, 'lac']])], kb=K('cận người làng chài', 'ông lắc đầu', mt='sáng')),
  dict(say='Tôi bảo: trước hết lọc cho trong, bớt bùn thì đun cũng đỡ tốn.', b3=dict(N1), c3=goc.can(NX - 2.6, .4, lech=-1.0, xa=2.4, l=40),
       cast=[C('toi', NN(-2.6, .4), expr='normal')], kb=K('cận Tràng', 'Tràng ngẫm nghĩ', mt='sáng')),
  dict(say='Tôi làm một cái mô hình nhỏ, bổ dọc cho mọi người cùng xem.', b3=dict(NL), c3=goc.trung(NX + 3.0, .9, lech=.8, xa=4.6),
       cast=[C('toi', NN(2.2, .9), tay='chi', expr='normal', act=[[0, 'vay']]), C('lch', NN(4.4, .9), face=-1, expr='surprised')], kb=K('Tràng bên mô hình lọc', 'Tràng chỉ mô hình', 'người làng chài', 'ngày 197')),
  dict(say='Dưới cùng là sỏi to, rồi sỏi nhỏ, rồi than củi đập vụn, trên cùng là cát mịn.', b3=dict(NL), c3=goc.dac_ta(NX + 3.4, 1.9, .75, 1.6, .3, 40),
       cast=[], kb=K('đặc tả mô hình lọc bổ dọc', 'các lớp sỏi, than, cát', mt='ngày')),
  dict(say='Cát giữ bùn, than khử mùi tanh, sỏi đỡ cát và cho nước thoát xuống.', b3=dict(NL), c3=goc.can(NX + 2.2, .9, lech=-.8),
       cast=[C('toi', NN(2.2, .9), expr='normal', act=[[0, 'gat']])], kb=K('cận Tràng giảng', 'Tràng gật đầu', mt='ngày')),
  dict(say='Bác Thọ khoan lỗ đáy một chum sành lớn, đổ đủ các lớp, đặt lên giá tre cao.', b3=dict(NL2), c3=goc.trung(NX + .8, .8, lech=-.8, xa=4.6),
       cast=[C('tho', NN(-.2, .8), do='bua', expr='happy'), C('kt', NN(2.4, .5), face=-1, expr='happy')], kb=K('bác Thọ và Khoát bên giá lọc', 'bác Thọ cầm búa', 'Khoát', 'ngày')),
  dict(say='Nước sông đổ vào trên, nhỏ giọt xuống chum dưới, trong veo.', b3=dict(NL2), c3=goc.dac_ta(NX + 1.6, 2.4, 1.0, 3.0, .6, 32),
       cast=[], kb=K('đặc tả giá lọc, nước nhỏ giọt', 'giọt nước trong', mt='ngày', am='tiếng nước nhỏ giọt')),
  dict(say='Người làng chài múc một bát, soi lên trời, trầm trồ mãi.', b3=dict(NL2), c3=goc.can(NX + 4.4, .9, lech=.8),
       cast=[C('lch', NN(4.4, .9), face=-1, do='bat', expr='happy', act=[[0, 'gat']])], kb=K('cận người làng chài cầm bát nước', 'ông soi bát nước', mt='ngày', am='nhạc ấm')),
 ],
 [
  dict(say='Nhưng hai hôm sau, thêm hai đứa trẻ lăn ra ốm.', b3=dict(NL2), c3=goc.lia(NX + 6.0, NX + 2.8, y=.6, xa=5.0),
       cast=[C('lu', NN(6.4, .6), wto=[NX + 2.8, .6], mv=.8, run=1, face=-1, expr='surprised')], kb=K('lia theo Lù chạy báo tin', 'Lù chạy', mt='ngày 198', am='nhạc hụt')),
  dict(say='Tôi chạy sang. Hoá ra mấy nhà thấy nước trong veo, múc uống luôn, không đun nữa.', b3=dict(NL2), c3=goc.trung(NX + 1.8, .7, lech=.8, xa=4.6),
       cast=[C('toi', NN(.8, .6), expr='surprised'), C('d3', NN(2.8, .8), face=-1, expr='sad')], kb=K('Tràng hỏi mẹ đứa bé', 'Tràng sững người', 'dân làng', 'ngày')),
  dict(say='Mẹ đứa bé khóc: nước trong thế, ai ngờ vẫn ốm.', b3=dict(NL2), c3=goc.can(NX + 2.8, .8, lech=-.8),
       cast=[C('d3', NN(2.8, .8), face=-1, expr='sad', act=[[0, 'run']])], kb=K('cận mẹ đứa bé', 'chị khóc', mt='ngày', am='nhạc trầm')),
  dict(say='Tôi lặng người. Lỗi ở tôi, vì đã không nói cho đủ.', b3=dict(NL2), c3=goc.can(NX + .8, .6, lech=.8),
       cast=[C('toi', NN(.8, .6), expr='sad')], kb=K('cận Tràng', 'Tràng cúi đầu', mt='ngày')),
  dict(say='Mầm bệnh nhỏ lắm, mắt không nhìn thấy. Cát và than không giữ được hết.', b3=dict(NL2), c3=goc.dac_ta(NX + 1.6, 2.35, .62, 1.6, .5, 40),
       cast=[], kb=K('đặc tả chum hứng nước trong', 'nước trong veo', mt='ngày')),
  dict(say='Trong chưa có nghĩa là sạch. Chỉ đun sôi mới giết được nó.', b3=dict(NL2), c3=goc.thap(NX + .8, .6),
       cast=[C('toi', NN(.8, .6), expr='normal', act=[[0, 'gat']])], kb=K('góc thấp Tràng', 'Tràng ngẩng lên', mt='ngày', am='nhạc lên')),
 ],
 [
  dict(say='Bài toán củi vẫn còn. Lù vỗ trán: máy xay ở xưởng ngày nào cũng thải cả đống trấu.', b3=dict(NL2), c3=goc.can(NX + 2.8, .6, lech=-.8),
       cast=[C('lu', NN(2.8, .6), face=-1, expr='happy', act=[[0, 'dap']])], kb=K('cận Lù vỗ trán', 'Lù vỗ trán', mt='ngày 199')),
  dict(say='Bè chở trấu sang, đổ thành đống cạnh bếp chung giữa làng.', b3=dict(ND), c3=goc.dac_ta(NX - 4.2, 2.4, .4, 2.8, .8, 34),
       cast=[], kb=K('đặc tả đống trấu và bao trấu', 'trấu vàng', mt='ngày 200')),
  dict(say='Bác Thọ đắp bếp đất kín, cửa nhỏ, có ống khói, như cái bếp đầu tiên của nhà tôi.', b3=dict(ND), c3=goc.trung(NX - 2.6, .7, lech=.8, xa=4.6),
       cast=[C('tho', NN(-3.6, .6), expr='happy', act=[[0, 'gat']]), C('toi', NN(-1.6, .8), face=-1, expr='happy')], kb=K('bác Thọ bên bếp đất', 'bác vỗ tay vào bếp', 'Tràng', 'ngày')),
  dict(say='Bếp kín giữ lửa, một nắm trấu cháy lâu, nồi đồng lớn sáng nào cũng sôi sùng sục.', b3=dict(ND), c3=goc.dac_ta(NX - 2.8, 1.9, .8, 2.6, .8, 34),
       cast=[], kb=K('đặc tả bếp và nồi đồng sôi', 'hơi nước bốc', mt='sáng', am='nước sôi')),
  dict(say='Nước sôi để nguội, đổ vào chum có nắp, múc bằng gáo riêng.', b3=dict(ND), c3=goc.dac_ta(NX - 1.45, 2.3, .6, 1.8, .6, 38),
       cast=[], kb=K('đặc tả hai chum nước sôi có nắp', 'gáo riêng', mt='ngày')),
  dict(say='Thị dặn từng nhà: không nhúng tay vào chum, không ăn chung bát với người ốm.', b3=dict(ND), c3=goc.can(NX - .2, .7, lech=-.8),
       cast=[C('thi', NN(-.2, .7), face=-1, expr='normal', act=[[0, 'vay']])], kb=K('cận thị dặn dò', 'thị giơ tay', mt='ngày')),
 ],
 [
  dict(say='Nước đã sạch, nhưng bệnh còn theo bàn tay mà đi.', b3=dict(NT), c3=goc.can(NX - 1.0, .6, lech=.8),
       cast=[C('toi', NN(-1.0, .6), expr='normal')], kb=K('cận Tràng', 'Tràng nhìn tay mình', mt='ngày 203')),
  dict(say='Cạnh mỗi bếp, thị đặt một chậu tro bếp và một chum nước rửa tay.', b3=dict(NT), c3=goc.dac_ta(NX + .9, 2.0, .5, 1.8, .7, 38),
       cast=[], kb=K('đặc tả chậu tro và chum rửa tay', 'tro bếp mịn', mt='ngày')),
  dict(say='Xà phòng hiếm, tro thay xà phòng. Trước khi ăn, sau khi đi ngoài, xát tro rồi dội nước.', b3=dict(NT), c3=goc.trung(NX + 1.1, .6, lech=-.8, xa=4.6),
       cast=[C('thi', NN(.2, .6), expr='happy', act=[[0, 'gat']]), C('be', NN(1.8, .6), face=-1, s=.75, expr='happy', act=[[0, 'nhay']])], kb=K('thị dạy bé Tí rửa tay', 'bé Tí xát tay', 'bé Tí', 'ngày', 'trẻ con cười')),
  dict(say='Bé Tí theo thị sang, dạy cả lũ trẻ làng chài xát tay, cười khúc khích.', b3=dict(NT), c3=goc.can(NX + 1.8, .6, lech=.8, xa=2.2, l=40),
       cast=[C('be', NN(1.8, .6), face=-1, s=.75, expr='happy', act=[[0, 'nhay']])], kb=K('cận bé Tí', 'bé nhảy cẫng', mt='ngày', am='nhạc vui')),
  dict(say='Còn cái bãi bẩn ven sông, phải dọn tận gốc.', b3=dict(NT), c3=goc.toan(NX - 2.4, .6, xa=9.5, cao=3.4, lech=-1.2, day=1.5),
       cast=[C('kt', NN(-5.0, .8), do='cuoc', expr='normal', tag=False), C('lch', NN(-3.0, .5), expr='normal', tag=False), C('lu', NN(-1.0, .9), do='cuoc', face=-1, expr='normal', tag=False)],
       kb=K('toàn cảnh cả làng ra dọn bãi', 'mọi người cầm cuốc', 'Khoát, người làng chài, Lù', 'ngày 204', 'nhạc ấm')),
  dict(say='Cả làng gom rác, vun phân ra xa, rắc vôi bột trắng xoá lên những chỗ bẩn.', b3=dict(NC), c3=goc.dac_ta(NX - 4.2, 4.0, .05, 1.8, 3.4, 30),
       cast=[], kb=K('đặc tả bãi bờ rắc vôi trắng', 'vôi trắng', mt='ngày')),
  dict(say='Bác Thọ với Khoát dựng một nhà tiêu hai ngăn, cách xa bến nước, cuối hướng gió.', b3=dict(NC), c3=goc.trung(NX - 9.7, .5, lech=.8, xa=5.0),
       cast=[C('tho', NN(-10.6, .4), expr='happy'), C('kt', NN(-8.8, .6), face=-1, expr='happy', act=[[0, 'gat']])], kb=K('bác Thọ và Khoát bên nhà tiêu', 'hai người phủi tay', 'Khoát', 'ngày 205')),
  dict(say='Dùng ngăn này thì đóng ngăn kia. Đi xong rắc một gáo tro lên trên.', b3=dict(NC), c3=goc.dac_ta(NX - 12.6, 1.6, .7, 3.6, .7, 30),
       cast=[], kb=K('đặc tả nhà tiêu hai ngăn, rổ tro', 'hai cửa ngăn', mt='ngày')),
  dict(say='Ủ đủ mấy tháng cho hoai mới đem ra ruộng, mầm bệnh chết hết, lại thành phân tốt.', b3=dict(NC), c3=goc.can(NX - 9.0, .6, lech=-.8),
       cast=[C('toi', NN(-9.0, .6), expr='normal', act=[[0, 'gat']])], kb=K('cận Tràng giảng', 'Tràng gật đầu', mt='ngày')),
  dict(say='Người làng chài gãi đầu: sống cả đời bên sông, chưa ai bày cho cái này.', b3=dict(NC), c3=goc.can(NX - 7.2, .8, lech=.8),
       cast=[C('lch', NN(-7.2, .8), face=-1, expr='happy', act=[[0, 'lac']])], kb=K('cận người làng chài', 'ông gãi đầu cười', mt='ngày', am='nhạc ấm')),
 ],
 [
  dict(say='Đến ngày hai trăm mười, cả làng chài không còn ai ốm thêm.', b3=dict(NV), c3=goc.toan(NX, .6, xa=10, cao=3.4, lech=1.2, day=1.5),
       cast=[C('me', NN(-3.0, .8), expr='happy', tag=False), C('toi', NN(-1.2, .4), expr='happy', tag=False), C('thi', NN(.6, .8), face=-1, expr='happy', tag=False), C('lch', NN(2.6, .5), face=-1, expr='happy', tag=False)],
       kb=K('toàn cảnh làng chài sạch sẽ', 'mọi người đứng giữa làng', 'bà cụ Tứ, thị, người làng chài', 'ngày 210', 'nhạc lên')),
  dict(say='Mấy đứa trẻ trong lều đã ngồi dậy, húp được bát cháo đặc.', b3=dict(NV), c3=goc.dac_ta(NX + 10.6, 1.9, .6, 4.0, 1.2, 30),
       cast=[C('be', NN(10.2, 1.0), s=.75, pose='ngoi', do='bat', expr='happy', tag=False)], kb=K('lều cách ly, trẻ đã ngồi dậy', 'trẻ ăn cháo', mt='ngày')),
  dict(say='Bà cụ Tứ cười, nếp nhăn giãn ra. Mấy đêm thức trắng như chưa từng có.', b3=dict(NV), c3=goc.can(NX - 3.0, .8, lech=.8),
       cast=[C('me', NN(-3.0, .8), expr='happy', act=[[0, 'gat']])], kb=K('cận bà cụ Tứ cười', 'bà gật gù', mt='ngày')),
  dict(say='Người làng chài đem sang một xâu cá khô, nhất định bắt tôi nhận.', b3=dict(NV), c3=goc.can(NX + 2.6, .5, lech=-.8),
       cast=[C('lch', NN(2.6, .5), face=-1, expr='happy', act=[[0, 'vay']])], kb=K('cận người làng chài biếu cá', 'ông chìa xâu cá', mt='ngày')),
  dict(say='Tôi lắc đầu. Đem cách này dạy cho làng gốm, làng trên, thế là tôi nhận rồi.', b3=dict(NV), c3=goc.can(NX - 1.2, .4, lech=-1.0, xa=2.4, l=40),
       cast=[C('toi', NN(-1.2, .4), expr='happy', act=[[0, 'lac']])], kb=K('cận Tràng từ chối', 'Tràng lắc đầu cười', mt='ngày')),
  dict(say='Ngay chiều đó, người làng gốm đã chèo thuyền sang xin học cách lọc nước.', b3=dict(NV), c3=goc.trung(NX + 2.0, .8, lech=.8, xa=4.8),
       cast=[C('lg', NN(1.0, .8), expr='happy', act=[[0, 'gat']]), C('lch', NN(3.0, .6), face=-1, expr='happy')], kb=K('người làng gốm sang học', 'hai người bắt tay', 'người làng gốm', 'chiều 210', 'nhạc ấm')),
 ],
 [
  dict(say='Tối hôm ấy về xưởng, Lù hì hục kéo về một khối sắt gỉ nặng trịch.', b3=dict(XN), c3=goc.toan(1.4, .1, xa=9.5, cao=3.0, lech=1.2, day=2),
       cast=[C('tho', (-1.4, .6), pose='ngoi', expr='surprised', tag=False), C('lu', (4.2, .3), face=-1, expr='happy', tag=False), C('toi', (1.0, -.4), expr='surprised', tag=False)],
       kb=K('toàn cảnh lán xưởng đêm, khối sắt gỉ trước lán', 'Lù chống nạnh', 'bác Thọ, Lù', 'tối 210', 'lửa lách tách')),
  dict(say='Đó là cái máy nổ của một chiếc ô tô hỏng, Lù đổi ở bãi sắt vụn phố tỉnh.', b3=dict(XN), c3=goc.dac_ta(2.4, .2, .4, 2.2, .9, 34),
       cast=[], kb=K('đặc tả máy nổ gỉ sét', 'xi lanh gỉ, bánh đà', mt='đêm', am='nhạc bí ẩn')),
  dict(say='Bác Thọ gõ gõ vào vỏ sắt: cái của nợ này thì làm được gì?', b3=dict(XN), c3=goc.can(-1.4, .6, lech=.8),
       cast=[C('tho', (-1.4, .6), pose='ngoi', expr='surprised', act=[[0, 'lac']])], kb=K('cận bác Thọ', 'bác lắc đầu', mt='đêm')),
  dict(say='Tôi lau lớp gỉ, tim đập mạnh. Nó mà chạy lại được, xưởng sẽ sang một thời khác.', b3=dict(XN), c3=goc.can(1.0, -.4, lech=-1.0, xa=2.4, l=40),
       cast=[C('toi', (1.0, -.4), expr='happy')], kb=K('cận Tràng', 'mắt Tràng sáng lên', mt='đêm', am='nhạc treo, CÒN TIẾP')),
 ],
]

KIEM = ['Nối móc câu tập 37: chiều ngày 195, ông lái đò hớt hải chạy lên kho chung báo làng chài mấy nhà ốm nôn, đi ngoài không dứt, cả trẻ con, vẫn uống nước sông đục; kẻ thù đến từ dòng nước.',
        'Giữ dữ kiện cũ: kho chung + ông lái đò + người làng chài (tập 36–37); bếp đất tiết kiệm củi đầu tiên ở sân nhà Tràng (tập 8); máy xay ở xưởng thải trấu (tập 17–18); bè + đò ông lái đò (tập 31, 36); bé Tí, thị, bà cụ Tứ; người làng gốm (tập 36).',
        'Kỹ thuật hợp lý 1945: bệnh tả lây qua nước bẩn, tay bẩn, ruồi; bù nước bằng nước cháo loãng + muối (+ đường) uống từng thìa liên tục (nguyên lý bù nước đường uống); cách ly người ốm xa nguồn nước; lọc chum cát – than – sỏi làm trong nước nhưng KHÔNG diệt mầm bệnh → phải đun sôi; bếp kín đun trấu; chum có nắp + gáo riêng; rửa tay bằng tro bếp; rắc vôi bột chỗ bẩn; nhà tiêu hai ngăn ủ phân có tro, xa nguồn nước.',
        'Thất bại/sửa: ngày 197 lọc nước trong veo → mấy nhà uống luôn không đun → ngày 198 thêm 2 trẻ ốm → «trong chưa có nghĩa là sạch», bắt buộc đun sôi; thiếu củi → trấu từ máy xay + bếp đất kín.',
        'Chi tiết nguyên tác: Tràng, thị, bà cụ Tứ, xóm ngụ cư, nạn đói 1945 (Vợ nhặt – Kim Lân, SGK Ngữ văn 12). Nhân vật hư cấu: ông lái đò, người làng chài, người làng gốm, bác Thọ, Lù, Khoát, mẹ đứa bé (dân làng).',
        'Kiểu hình 2.5D: kho chung (x 470), LÀNG CHÀI mới (lang1945.lang_chai, x 580: nhà sàn, bến tre, sông đục, bãi bẩn, chum nước sông, cọc đỏ, mô hình lọc, giá lọc, bếp đun + chum nắp, đống trấu, chậu tro, vôi, nhà tiêu hai ngăn, lều cách ly), xưởng đêm (máy nổ gỉ – may_no).',
        'Không tả bệnh chi tiết, không tả người chết (cụ già «không qua khỏi» kể 1 câu, toàn cảnh cúi đầu). Móc câu tập 39 «Căn phòng chế tạo máy»: Lù đổi được máy nổ ô tô hỏng ở bãi sắt vụn phố tỉnh.']
SO = ('Ngày 195–210. Chiều 195: ông lái đò báo làng chài mấy nhà ốm 3 hôm; Lù chở 2 chum nước sôi để nguội + bao muối sang. Chạng vạng 195 ở LÀNG CHÀI: bãi bờ đầy rác, cá ươn, phân trâu sát chỗ múc nước, chum nước vàng như nước vối; '
      'Tràng nhận ra bệnh tả (lây qua nước bẩn, tay bẩn, ruồi), sợ nhất mất nước. Đêm 195: LỀU CÁCH LY xa bến; thị nấu nước cháo loãng + muối + chút đường phên, uống từng thìa liên tục; bà cụ Tứ bón cho trẻ cả đêm; '
      'gần sáng 196 một cụ già làng chài không qua khỏi. Sáng 196: cấm uống nước sông chưa đun; cọc tre vải đỏ ở bến (chỉ giặt). Ngày 197: mô hình lọc bổ dọc (sỏi to – sỏi nhỏ – than – cát mịn); bác Thọ khoan đáy chum sành đặt giá tre, nước nhỏ giọt xuống chum hứng. '
      'Ngày 198: mấy nhà uống nước lọc không đun → thêm 2 trẻ ốm → phải đun sôi. Ngày 199–202: trấu từ máy xay xưởng chở bè sang; bếp đất kín có ống khói đun nồi đồng lớn; chum nước sôi để nguội có nắp + gáo riêng; không ăn chung bát với người ốm. '
      'Ngày 203–207: chậu tro + chum rửa tay cạnh mỗi bếp, bé Tí dạy trẻ làng chài; dọn bãi bờ, rắc vôi bột; NHÀ TIÊU HAI NGĂN xa bến cuối gió, rắc tro, ủ mấy tháng mới bón ruộng. '
      'Ngày 210: không ai ốm thêm, trẻ trong lều ăn được cháo; người làng chài biếu xâu cá khô, Tràng không nhận, dặn dạy lại làng gốm, làng trên; chiều 210 người làng gốm sang học lọc nước. '
      'Tối 210: Lù kéo về xưởng MÁY NỔ Ô TÔ HỎNG đổi ở bãi sắt vụn phố tỉnh; bác Thọ: làm được gì; Tràng: chạy lại được thì xưởng sang thời khác – tập 39.')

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
          thumb=dict(text='Kẻ thù trong nước', hl='trong nước', sub='Xuyên không – Vợ nhặt', badge=f'TẬP {N}'),
          b3d=dict(set='xuong', chay=1, dung=1, kho=1, nuoc=1, lens_mul=1.0 if LAND else 1.25))
os.makedirs(OUT, exist_ok=True)
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w', encoding='utf-8'), ensure_ascii=False)
if __name__ == '__main__':
    for i, s in enumerate(S):
        for q in re.split(r'(?<=[.?!…])\s+', s['say']):
            if len(q.split()) > 20: print('CÂU DÀI', i, q)
        if i and S[i - 1]['c3'] == s['c3']: print('TRÙNG GÓC', i)
    print(len(S), 'cảnh', sum(len(s['say'].split()) for s in S), 'từ')
