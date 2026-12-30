"""LIÊN THIÊN 2.5D – Vợ nhặt, Tập 37 «Kho lương thực chung» (30/12/2026 lượt 10:23). Ý 33 trong dàn ý của chủ: kho dự trữ, quy định phần cho mùa đói, tình huống khẩn cấp.
Toàn bộ phóng tác. Bối cảnh 3D: xưởng (lán mới, chạng vạng/đêm đống lửa 2D) + bến sông (van, x 360) + KHO CHUNG mới (lang1945.kho_chung, x 470).
Thất bại/sửa: kho nền đất, thóc chưa phơi kỹ → mưa ba đêm, thóc bốc nóng nảy mầm, chuột khoét bồ → kho sàn cao 9 cột, chậu sành úp đầu cột chống chuột,
sàn nan thưa, khe thoáng, mái chìa; phơi lại đến khi cắn kêu tách, để nguội mới đổ bồ, tro bếp + lá xoan đuổi mọt.
Móc câu tập 38: làng chài nhiều nhà ốm nôn, tháo dạ – uống nước sông đục; kẻ thù đến từ dòng nước.
python3 xk_vo_nhat_t36_3d.py <thu_muc> [landscape] -> spec.json
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'b3d'))
import goc
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
LAND = len(sys.argv) > 2 and sys.argv[2] == 'landscape'
N = 37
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
TENTAP = 'Kho lương thực chung'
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
TEN = ['Thóc rời làng (chiều 178)', 'Không mua bằng tiền (đêm 178)', 'Làng trên giữ thóc (180)', 'Kho đầu tiên (181–184)',
       'Cột cao, chậu úp (185–189)', 'Luật của kho (190)', 'Giá gấp đôi (192)', 'Kho đầy dần (195)']
P = [
 [
  dict(say='Tôi là người xuyên không vào thân anh Tràng.', b3=dict(XONGT), c3=goc.toan(.6, -.1, xa=9.5, cao=3.0, lech=1.4, day=2),
       cast=[C('tho', (-2.6, .3), expr='normal', tag=False), C('toi', (-.6, .2), expr='normal', tag=False), C('ld', (1.4, .2), face=-1, expr='normal', tag=False), C('thi', (3.0, -.3), face=-1, expr='normal', tag=False)],
       kb=K('toàn cảnh lán mới chạng vạng, ông lái đò vừa báo tin', 'mọi người lặng đi', 'bác Thọ, ông lái đò, thị', 'chiều ngày 178', 'nhạc mở')),
  dict(say='Tập trước, năm làng nối được mạng lưới đổi hàng, nhưng hiệu buôn lên tận làng mua vét thóc.', b3=dict(XONGT), c3=goc.can(-.6, .2, lech=.8),
       cast=[C('toi', (-.6, .2), expr='sad')], kb=K('cận Tràng', 'Tràng nhìn ra sông', mt='chạng vạng')),
  dict(say='Ông lái đò kể, có nhà ở làng trên bán sạch cả thúng thóc giống.', b3=dict(XONGT), c3=goc.can(1.4, .2, lech=-.8),
       cast=[C('ld', (1.4, .2), face=-1, expr='sad', act=[[0, 'lac']])], kb=K('cận ông lái đò', 'ông lắc đầu', mt='chạng vạng')),
  dict(say='Thị nắm chặt vạt áo. Thị biết mùa giáp hạt không có thóc thì sẽ thế nào.', b3=dict(XONGT), c3=goc.can(3.0, -.3, lech=.8),
       cast=[C('thi', (3.0, -.3), face=-1, expr='sad')], kb=K('cận thị lo lắng', 'thị cúi mặt', mt='chạng vạng', am='nhạc trầm')),
  dict(say='Bác Thọ hỏi: kho thì dựng được, nhưng lấy thóc đâu mà đổ vào?', b3=dict(XONGT), c3=goc.can(-2.6, .3, lech=.8),
       cast=[C('tho', (-2.6, .3), expr='sad', act=[[0, 'lac']])], kb=K('cận bác Thọ hỏi', 'bác khoanh tay', mt='chạng vạng')),
  dict(say='Nhà người ta túng, hiệu buôn trả gấp rưỡi, ai mà chẳng bán.', b3=dict(XONGT), c3=goc.trung(-1.6, .25, lech=-.8, xa=4.6),
       cast=[C('tho', (-2.6, .3), expr='sad', act=[[0, 'lac']]), C('toi', (-.6, .2), face=-1, expr='sad')], kb=K('bác Thọ và Tràng', 'bác lắc đầu', 'Tràng', 'chạng vạng')),
  dict(say='Tôi chưa trả lời được. Tối ấy, tôi ngồi lật từng thẻ tre trong ống vốn chung.', b3=dict(XONGT), c3=goc.can(-.6, .2, lech=-1.0, xa=2.4, l=40),
       cast=[C('toi', (-.6, .2), do='so', expr='normal')], kb=K('cận Tràng cầm bó thẻ', 'Tràng lật thẻ tre', mt='chạng vạng')),
 ],
 [
  dict(say='Đêm ấy, quanh đống lửa trước lán, tôi nói ý mình với cả nhà.', b3=dict(XONGN), c3=goc.toan(.5, .2, xa=10.0, cao=3.2, lech=-1.0, day=2),
       cast=[C('toi', (-.8, .4), pose='ngoi', expr='normal', tag=False), C('lu', (-2.0, -.3), pose='ngoi', expr='normal', tag=False), C('tho', (-3.0, .5), pose='ngoi', expr='normal', tag=False),
             C('thi', (1.8, .4), face=-1, pose='ngoi', expr='normal', tag=False), C('me', (3.0, -.3), face=-1, pose='ngoi', expr='normal', tag=False)],
       kb=K('toàn cảnh ngồi quanh đống lửa', 'cả nhà và thợ ngồi bàn', 'Lù, bác Thọ, thị, bà cụ Tứ', 'đêm 178', 'lửa lách tách')),
  dict(say='Mình không mua thóc bằng tiền. Mình nhận thóc gửi, và trả ngay bằng hàng của xưởng.', b3=dict(XONGN), c3=goc.can(-.8, .4, lech=.8),
       cast=[C('toi', (-.8, .4), pose='ngoi', expr='normal', act=[[0, 'gat']])], kb=K('cận Tràng nói ý', 'Tràng gật đầu', mt='đêm')),
  dict(say='Gửi một thúng thóc, nhận ngay lưỡi cuốc hay tấm vải, tính theo bơ gạo như ở chợ.', b3=dict(XONGN), c3=goc.thap(-.8, .4),
       cast=[C('toi', (-.8, .4), tay='chi', expr='happy', act=[[0, 'vay']])], kb=K('góc thấp Tràng', 'Tràng đứng dậy giơ tay', mt='đêm', am='nhạc bật')),
  dict(say='Lù gãi đầu: thế thì thóc thành của mình, khác gì hiệu buôn?', b3=dict(XONGN), c3=goc.can(-2.0, -.3, lech=-.8),
       cast=[C('lu', (-2.0, -.3), pose='ngoi', expr='surprised', act=[[0, 'lac']])], kb=K('cận Lù thắc mắc', 'Lù gãi đầu', mt='đêm')),
  dict(say='Tôi lắc đầu. Thóc vẫn là của nhà gửi. Giáp hạt, ai đói thì được lấy lại trước.', b3=dict(XONGN), c3=goc.can(-.8, .4, lech=-.8, xa=2.4, l=40),
       cast=[C('toi', (-.8, .4), pose='ngoi', expr='normal', act=[[0, 'lac']])], kb=K('cận Tràng giải thích', 'Tràng lắc đầu', mt='đêm')),
  dict(say='Hiệu buôn trả tiền một lần. Kho chung giữ cơm cho cả mùa giáp hạt.', b3=dict(XONGN), c3=goc.trung(-1.4, .05, lech=-.8, xa=4.6),
       cast=[C('lu', (-2.0, -.3), pose='ngoi', expr='happy', act=[[.6, 'gat']]), C('toi', (-.8, .4), pose='ngoi', face=-1, expr='happy')], kb=K('Tràng và Lù', 'Lù gật gù hiểu ra', 'Lù', 'đêm')),
  dict(say='Thị tính ngay: phần thúng chung của xưởng góp vào, làm vốn đầu tiên cho kho.', b3=dict(XONGN), c3=goc.can(1.8, .4, lech=.9),
       cast=[C('thi', (1.8, .4), face=-1, pose='ngoi', expr='happy', act=[[.6, 'gat']])], kb=K('cận thị góp ý', 'thị gật đầu', mt='đêm', am='nhạc ấm')),
  dict(say='Bà cụ Tứ lặng đi. Bà bảo năm đói, cả làng chẳng còn hạt nào mà cứu nhau.', b3=dict(XONGN), c3=goc.can(3.0, -.3, lech=.8),
       cast=[C('me', (3.0, -.3), face=-1, pose='ngoi', expr='sad')], kb=K('cận bà cụ Tứ nhớ năm đói', 'bà lặng người', mt='đêm', am='nhạc trầm')),
  dict(say='Có cái kho, người đói còn biết chạy về đâu.', b3=dict(XONGN), c3=goc.can(3.0, -.3, lech=-.8, xa=2.4, l=40),
       cast=[C('me', (3.0, -.3), face=-1, pose='ngoi', expr='happy', act=[[0, 'gat']])], kb=K('cận bà cụ Tứ', 'bà gật gù', mt='đêm')),
  dict(say='Bác Thọ vỗ đùi: mai tôi đi chặt cột.', b3=dict(XONGN), c3=goc.can(-3.0, .5, lech=.8),
       cast=[C('tho', (-3.0, .5), pose='ngoi', expr='happy', act=[[0, 'dap']])], kb=K('cận bác Thọ', 'bác vỗ đùi', mt='đêm', am='nhạc lên')),
 ],
 [
  dict(say='Hai hôm sau, bè của Lù về bến, chất đầy thúng thóc làng trên gửi sang.', b3=dict(BN), c3=goc.toan(VX - 9.0, 4.6, xa=10, cao=3.4, lech=-1.5, day=2),
       cast=[C('ld', V(-12.0, 4.6), expr='normal', tag=False), C('toi', V(-10.0, 4.6), expr='normal', tag=False), C('ln', V(-8.0, 4.6), face=-1, expr='happy', tag=False), C('lu', V(-6.0, 4.6), face=-1, expr='happy', tag=False)],
       kb=K('toàn cảnh bến sông, bè chở thóc về', 'mọi người đứng trên bờ', 'ông lái đò, người làng trên, Lù', 'ngày 180', 'tiếng nước')),
  dict(say='Ông cụ làng trên chống gậy lên bờ, kể chuyện quản Tuất.', b3=dict(BN), c3=goc.can(VX - 8.0, 4.6, lech=.7),
       cast=[C('ln', V(-8.0, 4.6), face=-1, expr='normal', act=[[0, 'gat']])], kb=K('cận người làng trên', 'ông cụ chống gậy', mt='ngày')),
  dict(say='Quản Tuất dẫn người hiệu buôn đến từng nhà, đếm tiền ra trước mặt.', b3=dict(BN), c3=goc.can(VX - 8.0, 4.6, lech=-.8, xa=2.4, l=40),
       cast=[C('ln', V(-8.0, 4.6), face=-1, expr='angry', act=[[0, 'lac']])], kb=K('cận ông cụ kể', 'ông lắc đầu', mt='ngày')),
  dict(say='Ông cụ bảo: bán thì có tiền một lần. Gửi kho thì có cơm cả mùa giáp hạt.', b3=dict(BN), c3=goc.nghieng(VX - 9.0, 4.6, ben=1, xa=3.6),
       cast=[C('toi', V(-10.0, 4.6), expr='happy'), C('ln', V(-8.0, 4.6), face=-1, expr='happy', act=[[0, 'gat']])], kb=K('ông cụ nói với Tràng', 'ông cụ gật đầu', 'Tràng', 'ngày')),
  dict(say='Mười hai nhà làng trên gửi thóc, đổi lấy lưỡi cuốc và vải.', b3=dict(BN), c3=goc.can(VX - 10.0, 4.6, lech=.8),
       cast=[C('toi', V(-10.0, 4.6), expr='happy', act=[[0, 'gat']])], kb=K('cận Tràng mừng', 'Tràng mỉm cười', mt='ngày', am='nhạc ấm')),
  dict(say='Lù chìa bó thẻ tre: mỗi thúng một vạch, khắc tên từng nhà.', b3=dict(BN), c3=goc.can(VX - 6.0, 4.6, lech=-.8),
       cast=[C('lu', V(-6.0, 4.6), face=-1, do='so', expr='happy', act=[[0, 'gat']])], kb=K('cận Lù cầm thẻ', 'Lù giơ bó thẻ tre', mt='ngày')),
 ],
 [
  dict(say='Chúng tôi dựng vội một cái kho trên bãi đất cao, vách phên, nền đất nện.', b3=dict(KT0), c3=goc.toan(KX - 7.5, 1.0, xa=8.5, cao=3.0, lech=1.2, day=2),
       cast=[C('tho', KK(-9.4, .8), expr='happy', tag=False), C('toi', KK(-7.8, .4), expr='happy', tag=False), C('lu', KK(-6.2, .8), face=-1, expr='happy', tag=False)],
       kb=K('toàn cảnh kho nền đất mới dựng', 'ba người đứng trước kho', 'bác Thọ, Lù', 'ngày 181', 'nhạc ấm')),
  dict(say='Ba cái bồ tre đổ đầy thóc. Lần đầu tiên, năm làng có chung một chỗ để thóc.', b3=dict(KT0), c3=goc.dac_ta(KX - 7.5, 3.4, .4, 3.4, 1.4, 32),
       cast=[], kb=K('đặc tả ba bồ thóc đầy', 'bồ tre trát đất', mt='ngày')),
  dict(say='Rồi trời đổ mưa ba đêm liền, gió quất cả vào vách phên.', b3=dict(KTM), c3=goc.trung(KX - 7.5, 1.2, lech=.8, xa=5.0),
       cast=[C('toi', KK(-8.5, 1.2), expr='sad'), C('thi', KK(-6.5, 1.2), face=-1, expr='sad')], kb=K('Tràng và thị nhìn trời mưa', 'hai người đứng lặng', 'thị', 'mưa, u ám', 'tiếng mưa')),
  dict(say='Sáng ra, nền kho ướt sũng. Thò tay vào bồ, thóc ấm sực như vừa luộc.', b3=dict(KTA), c3=goc.can(KX - 8.3, 1.2, lech=.8),
       cast=[C('toi', KK(-8.3, 1.2), expr='surprised', act=[[0, 'run']])], kb=K('cận Tràng sửng sốt', 'Tràng rụt tay', mt='ngày 184', am='nhạc hụt')),
  dict(say='Mặt bồ lấm tấm mầm xanh. Chân bồ thấm nước, sẫm lại.', b3=dict(KTA), c3=goc.dac_ta(KX - 7.2, 3.2, .5, 2.6, .9, 34),
       cast=[], kb=K('đặc tả bồ ẩm, mầm, vũng nước', 'thóc nảy mầm', mt='ngày')),
  dict(say='Lù kêu lên: chuột khoét thủng chân bồ, thóc vãi thành vệt ra tận cửa.', b3=dict(KTA), c3=goc.can(KX - 6.5, 1.2, lech=-.8),
       cast=[C('lu', KK(-6.5, 1.2), face=-1, tay='chi', expr='angry', act=[[0, 'vay']])], kb=K('cận Lù chỉ lỗ chuột', 'Lù chỉ tay', mt='ngày')),
  dict(say='Bác Thọ ngồi thụp xuống. Mới mấy hôm, đã hỏng gần hai thúng thóc.', b3=dict(KTA), c3=goc.can(KX - 9.6, 1.0, lech=.8),
       cast=[C('tho', KK(-9.6, 1.0), pose='ngoi', expr='sad', act=[[0, 'lac']])], kb=K('cận bác Thọ ngồi thụp', 'bác ôm đầu', mt='ngày')),
  dict(say='Tôi đứng lặng một lúc. Tôi biết mình sai ở đâu.', b3=dict(KTA), c3=goc.thap(KX - 8.3, 1.2),
       cast=[C('toi', KK(-8.3, 1.2), expr='normal')], kb=K('góc thấp Tràng', 'Tràng đứng thẳng', mt='ngày')),
  dict(say='Thóc gom vội chưa phơi kỹ, lại nằm trên nền đất hút nước. Ẩm và ấm, thóc tự nảy mầm.', b3=dict(KTA), c3=goc.can(KX - 8.3, 1.2, lech=-1.0, xa=2.4, l=40),
       cast=[C('toi', KK(-8.3, 1.2), tay='chi', expr='normal', act=[[0, 'vay']])], kb=K('cận Tràng giải thích', 'Tràng chỉ nền đất', mt='ngày')),
  dict(say='Còn chuột thì cứ thế chui thẳng vào bồ.', b3=dict(KTA), c3=goc.dac_ta(KX - 6.8, 3.0, .15, 2.4, 1.0, 36),
       cast=[], kb=K('đặc tả chuột và vệt thóc vãi', 'chuột rúc thóc', mt='ngày')),
 ],
 [
  dict(say='Lần này, kho phải đứng cao hơn mặt đất.', b3=dict(KC1), c3=goc.toan(KX - 1.0, 1.0, xa=7.0, cao=2.6, lech=-1.2, day=1.5),
       cast=[C('tho', KK(-2.4, .8), do='bua', expr='happy', tag=False), C('toi', KK(-.6, .6), expr='normal', tag=False), C('kt', KK(1.2, .8), face=-1, expr='happy', tag=False)],
       kb=K('toàn cảnh dựng kho cao bên cạnh kho cũ', 'mọi người dựng cột', 'bác Thọ, Khoát', 'ngày 185', 'tiếng búa')),
  dict(say='Bác Thọ dựng chín cột gỗ, chân kê đá, sàn cao ngang bụng người.', b3=dict(KC1), c3=goc.dac_ta(KX, 3.6, .7, 6.0, 1.2, 28),
       cast=[], kb=K('đặc tả chín cột và sàn', 'cột gỗ kê đá', mt='ngày')),
  dict(say='Sàn lát nan tre thưa, gió lùa từ dưới lên, hơi ẩm không đọng lại.', b3=dict(KC1), c3=goc.dac_ta(KX + 1.0, 3.0, .95, 2.4, 1.0, 34),
       cast=[], kb=K('đặc tả sàn nan thưa', 'nan tre có khe', mt='ngày')),
  dict(say='Đầu mỗi cột, tôi úp một cái chậu sành, miệng chậu loe ra như vành nón.', b3=dict(KC1), c3=goc.dac_ta(KX + 2.15, 2.85, .6, 2.4, .3, 36),
       cast=[], kb=K('đặc tả chậu sành úp đầu cột', 'vành chậu loe', mt='ngày')),
  dict(say='Chuột leo đến đó thì vướng vành chậu, không bám được, đành tụt xuống.', b3=dict(KC1), c3=goc.can(KX - .6, .6, lech=.8),
       cast=[C('toi', KK(-.6, .6), tay='chi', expr='happy', act=[[0, 'vay']])], kb=K('cận Tràng giảng', 'Tràng chỉ lên cột', mt='ngày')),
  dict(say='Vách phên trát đất sét trộn rơm. Dưới mái chừa một hàng khe cho thoáng hơi.', b3=dict(KC), c3=goc.dac_ta(KX, 2.4, 2.2, 3.6, .3, 30),
       cast=[], kb=K('đặc tả vách và khe thoáng', 'vách trát đất', mt='ngày 188')),
  dict(say='Mái tranh chìa rộng, mưa hắt thế nào cũng không tới vách.', b3=dict(KC), c3=goc.thap(KX + 1.2, .8),
       cast=[C('kt', KK(1.2, .8), face=-1, expr='happy', act=[[0, 'gat']])], kb=K('góc thấp Khoát dưới mái', 'Khoát ngước nhìn mái', mt='ngày')),
  dict(say='Còn thóc thì thị đem ra sân, phơi lại ba nắng liền.', b3=dict(KC), c3=goc.trung(KX + 6.8, .5, lech=.8, xa=4.8),
       cast=[C('thi', KK(5.8, .5), expr='happy', act=[[0, 'gat']]), C('me', KK(7.8, .5), face=-1, expr='happy')], kb=K('thị và bà cụ Tứ phơi thóc', 'thị cào thóc', 'bà cụ Tứ', 'nắng to', 'nhạc ấm')),
  dict(say='Bà cụ Tứ bốc một hạt cắn thử, nghe đánh tách mới gật đầu.', b3=dict(KC), c3=goc.can(KX + 7.8, .5, lech=-.8),
       cast=[C('me', KK(7.8, .5), face=-1, expr='happy', act=[[.8, 'gat']])], kb=K('cận bà cụ Tứ cắn hạt thóc', 'bà gật đầu', mt='nắng')),
  dict(say='Phơi xong phải để nguội hẳn mới đổ vào bồ, kẻo hơi nóng đọng thành nước.', b3=dict(KC), c3=goc.can(KX + 5.8, .5, lech=.8, xa=2.4, l=40),
       cast=[C('thi', KK(5.8, .5), expr='normal', act=[[0, 'gat']])], kb=K('cận thị dặn', 'thị gật đầu', mt='nắng')),
  dict(say='Mặt bồ rắc một lớp tro bếp, lót lá xoan phơi khô cho mọt chê.', b3=dict(KC), c3=goc.dac_ta(KX + 2.5, 1.4, .1, 1.6, .9, 38),
       cast=[], kb=K('đặc tả rổ tro và lá xoan', 'tro bếp, lá xoan', mt='ngày')),
 ],
 [
  dict(say='Ngày một trăm chín mươi, kho mới đã đầy hơn nửa. Người năm làng kéo đến đông đủ.', b3=dict(KF), c3=goc.toan(KX, .9, xa=7.0, cao=2.6, lech=-1.2, day=1.5),
       cast=[C('ln', KK(-2.6, .6), expr='happy', tag=False), C('lch', KK(-1.3, 1.1), expr='happy', tag=False), C('toi', KK(0, .4), expr='normal', tag=False),
             C('me', KK(1.3, 1.1), face=-1, expr='happy', tag=False), C('td', KK(2.6, .6), face=-1, expr='happy', tag=False)],
       kb=K('toàn cảnh kho cao trước người năm làng', 'mọi người đứng quanh kho', 'người làng trên, làng chài, bà cụ Tứ, thợ làng Đông', 'ngày 190', 'nhạc lên')),
  dict(say='Tôi nói luật của kho, để ai cũng nghe rõ.', b3=dict(KF), c3=goc.can(KX, .4, lech=.8),
       cast=[C('toi', KK(0, .4), expr='normal', act=[[0, 'gat']])], kb=K('cận Tràng nói luật', 'Tràng đứng giữa', mt='ngày')),
  dict(say='Nhà nào gửi thóc thì nhận thẻ tre. Mỗi thúng một vạch, thẻ chẻ đôi, kho giữ một nửa.', b3=dict(KF), c3=goc.dac_ta(KX + 3.4, 2.0, 1.3, 2.4, .3, 36),
       cast=[], kb=K('đặc tả bảng thẻ kho', 'thẻ tre khắc vạch', mt='ngày')),
  dict(say='Cửa kho ba ổ khoá. Ba chìa giao cho ba làng, không ai tự mở một mình.', b3=dict(KF), c3=goc.dac_ta(KX, 2.38, 1.8, 1.8, .2, 38),
       cast=[], kb=K('đặc tả cửa kho ba ổ khoá', 'ba ổ khoá trên then', mt='ngày')),
  dict(say='Bồ thóc giống buộc vải đỏ để riêng. Đói mấy cũng không được đụng.', b3=dict(KF), c3=goc.dac_ta(KX - 3.0, 2.2, .8, 2.0, .6, 36),
       cast=[], kb=K('đặc tả bồ giống buộc vải đỏ', 'bồ trên chân chống chuột', mt='ngày')),
  dict(say='Giáp hạt, kho chia theo miệng ăn. Trẻ con, người già, người ốm được nhận trước.', b3=dict(KF), c3=goc.can(KX, .4, lech=-1.0, xa=2.4, l=40),
       cast=[C('toi', KK(0, .4), tay='chi', expr='normal', act=[[0, 'vay']])], kb=K('cận Tràng nói luật chia', 'Tràng giơ tay', mt='ngày')),
  dict(say='Cháy nhà, lụt lội thì mở kho ngay, không phải đợi phiên.', b3=dict(KF), c3=goc.thap(KX, .4),
       cast=[C('toi', KK(0, .4), expr='happy', act=[[0, 'gat']])], kb=K('góc thấp Tràng', 'Tràng dứt khoát', mt='ngày', am='nhạc lên')),
  dict(say='Ông cụ làng trên giơ tay nhận chiếc chìa khoá đầu tiên.', b3=dict(KF), c3=goc.can(KX - 2.6, .6, lech=.8),
       cast=[C('ln', KK(-2.6, .6), expr='happy', act=[[0, 'vay']])], kb=K('cận ông cụ nhận chìa', 'ông giơ tay', mt='ngày')),
  dict(say='Người làng chài nhận chìa thứ hai. Chìa thứ ba, mọi người đẩy bà cụ Tứ lên.', b3=dict(KF), c3=goc.trung(KX, 1.1, lech=.8, xa=4.8),
       cast=[C('lch', KK(-1.3, 1.1), expr='happy', act=[[0, 'gat']]), C('me', KK(1.3, 1.1), face=-1, expr='surprised')], kb=K('người làng chài và bà cụ Tứ', 'mọi người vỗ tay', 'người làng chài', 'ngày')),
  dict(say='Bà cụ Tứ cầm chìa khoá, tay run run, mắt đỏ hoe.', b3=dict(KF), c3=goc.can(KX + 1.3, 1.1, lech=-.8),
       cast=[C('me', KK(1.3, 1.1), face=-1, expr='sad', act=[[0, 'run']])], kb=K('cận bà cụ Tứ cầm chìa', 'bà run run', mt='ngày', am='nhạc ấm')),
 ],
 [
  dict(say='Hai hôm sau, quản Tuất đến tận cửa kho.', b3=dict(KF), c3=goc.lia(KX + 5.0, KX + 1.8, y=.6, xa=5.0),
       cast=[C('tu', KK(5.6, .6), wto=[KX + 1.8, .6], mv=.9, face=-1, expr='smug')], kb=K('lia theo quản Tuất đi tới', 'Tuất đi vênh váo', mt='ngày 192', am='nhạc căng')),
  dict(say='Hắn cười: hiệu buôn mua cả kho này, trả giá gấp đôi.', b3=dict(KF), c3=goc.can(KX + 1.8, .6, lech=-.8),
       cast=[C('tu', KK(1.8, .6), face=-1, expr='smug', act=[[0, 'gat']])], kb=K('cận quản Tuất', 'Tuất cười nhạt', mt='ngày')),
  dict(say='Bà cụ Tứ chống gậy bước ra: kho này đâu phải của thằng Tràng mà bán.', b3=dict(KF), c3=goc.can(KX - .4, .6, lech=.8),
       cast=[C('me', KK(-.4, .6), expr='angry', act=[[0, 'lac']])], kb=K('cận bà cụ Tứ', 'bà chống gậy', mt='ngày')),
  dict(say='Thóc của năm làng, chìa khoá ở ba làng. Muốn mua thì đi hỏi từng nhà.', b3=dict(KF), c3=goc.trung(KX + .7, .6, lech=-.8, xa=4.6),
       cast=[C('me', KK(-.4, .6), expr='angry', act=[[0, 'vay']]), C('tu', KK(1.8, .6), face=-1, expr='surprised')], kb=K('bà cụ Tứ đối mặt quản Tuất', 'bà chỉ tay', 'quản Tuất', 'ngày')),
  dict(say='Quản Tuất cứng họng, lườm mấy cái chậu sành úp đầu cột, rồi bỏ về.', b3=dict(KF), c3=goc.can(KX + 1.8, .6, lech=.8, xa=2.4, l=40),
       cast=[C('tu', KK(1.8, .6), face=-1, expr='angry')], kb=K('cận quản Tuất cứng họng', 'Tuất lườm', mt='ngày')),
  dict(say='Khoát cười khà: chuột hai chân cũng chẳng leo qua được.', b3=dict(KF), c3=goc.can(KX - 2.2, .8, lech=-.8),
       cast=[C('kt', KK(-2.2, .8), expr='happy', act=[[0, 'gat']])], kb=K('cận Khoát cười', 'Khoát cười', mt='ngày', am='nhạc ấm')),
 ],
 [
  dict(say='Đến ngày một trăm chín mươi lăm, kho đã có hơn bốn mươi thúng thóc.', b3=dict(KO), c3=goc.dac_ta(KX, 2.6, 1.4, 3.2, .4, 32),
       cast=[], kb=K('đặc tả cửa kho mở, bồ thóc bên trong', 'bồ đầy thóc', mt='ngày 195')),
  dict(say='Thị tính: đủ cứu những nhà túng nhất năm làng qua một tháng giáp hạt.', b3=dict(KO), c3=goc.can(KX + 1.2, .6, lech=.8),
       cast=[C('thi', KK(1.2, .6), face=-1, do='so', expr='happy', act=[[0, 'gat']])], kb=K('cận thị tính thẻ', 'thị đếm thẻ', mt='ngày')),
  dict(say='Còn ít, nhưng mỗi phiên chợ, các làng lại gửi thêm.', b3=dict(KO), c3=goc.can(KX - .8, .5, lech=-.8),
       cast=[C('toi', KK(-.8, .5), expr='happy')], kb=K('cận Tràng mỉm cười', 'Tràng nhìn kho', mt='ngày')),
  dict(say='Chiều ấy, ông lái đò hớt hải chạy lên kho.', b3=dict(KO), c3=goc.lia(KX + 5.0, KX + 1.6, y=.6, xa=5.0),
       cast=[C('ld', KK(5.6, .6), wto=[KX + 1.6, .6], mv=.9, face=-1, expr='surprised')], kb=K('lia theo ông lái đò chạy tới', 'ông chạy', mt='chiều 195', am='nhạc căng')),
  dict(say='Làng chài có mấy nhà lăn ra ốm, nôn và đi ngoài không dứt, cả trẻ con.', b3=dict(KO), c3=goc.can(KX + 1.6, .6, lech=-.8),
       cast=[C('ld', KK(1.6, .6), face=-1, expr='sad', act=[[0, 'lac']])], kb=K('cận ông lái đò báo tin', 'ông thở dốc', mt='chiều')),
  dict(say='Họ vẫn múc nước sông đục ngầu mà uống.', b3=dict(KO), c3=goc.trung(KX + .4, .55, lech=.8, xa=4.6),
       cast=[C('toi', KK(-.8, .5), expr='surprised'), C('ld', KK(1.6, .6), face=-1, expr='sad')], kb=K('Tràng nghe ông lái đò', 'Tràng sững người', 'ông lái đò', 'chiều')),
  dict(say='Tôi lạnh người. Kho thóc giữ được cái ăn, nhưng lần này, kẻ thù đến từ chính dòng nước.', b3=dict(KO), c3=goc.can(KX - .8, .5, lech=-1.0, xa=2.4, l=40),
       cast=[C('toi', KK(-.8, .5), expr='normal')], kb=K('cận Tràng', 'Tràng nhìn về phía sông', mt='chiều', am='nhạc treo, CÒN TIẾP')),
 ],
]

KIEM = ['Nối móc câu tập 36: chiều ngày 178, ông lái đò báo người hiệu buôn mua vét khoai, thóc làng trên giá gấp rưỡi, nhà túng bán cả thóc để dành; Tràng: năm làng phải có một cái kho của chính mình.',
        'Giữ dữ kiện cũ: thước chung bơ gạo + đấu chung (tập 26, 36); ống vốn chung + thẻ tre ghi vạch (tập 27); thúng chung có nắp cho mùa giáp hạt từ lãi chia ba (tập 25); bè phao ống bương (tập 31, 36); người làng trên ông cụ chống gậy (tập 35); quản Tuất làm tay sai cho hiệu buôn (tập 32, 36).',
        'Kỹ thuật hợp lý 1945: thóc ẩm + nền đất hút nước → bốc nóng, nảy mầm, mốc; kho sàn cao trên cột kê đá, sàn nan thưa thông gió, khe thoáng dưới mái, mái chìa; chậu sành úp đầu cột chặn chuột leo (vành loe); phơi đến khi cắn hạt kêu tách, để nguội mới đổ bồ (tránh đọng hơi); tro bếp, lá xoan khô đuổi mọt.',
        'Thất bại/sửa: kho nền đất ngày 181 → mưa ba đêm, ngày 184 thóc ấm, nảy mầm, chuột khoét chân bồ, hỏng gần 2 thúng → kho cao 9 cột + chậu úp + phơi lại.',
        'Chi tiết nguyên tác: Tràng, thị, bà cụ Tứ, xóm ngụ cư, nạn đói 1945 (Vợ nhặt – Kim Lân, SGK Ngữ văn 12). Nhân vật hư cấu: quản Tuất, chủ hiệu buôn (chỉ nhắc), bác Thọ, Lù, Khoát, ông lái đò, người làng trên, người làng chài, thợ rèn làng Đông.',
        'Kiểu hình 2.5D: xưởng (lán mới, chạng vạng/đêm đống lửa 2D), bến sông (van, x 360: be_noi), KHO CHUNG mới (kho, x 470: kho thấp/ẩm/chuột, kho cao 9 cột + chậu sành, vách, mái, 3 ổ khoá, bảng thẻ, bồ giống, sân phơi, hàng thúng, tro + lá xoan, cửa mở).',
        'Không tả bệnh chi tiết, không tả người chết. Móc câu tập 38 «Người chết vì bệnh»: làng chài nhiều nhà ốm nôn, đi ngoài không dứt, cả trẻ con, vẫn uống nước sông đục.']
SO = ('Ngày 178–195. Đêm 178 bên đống lửa: Tràng đề ra KHO CHUNG – không mua thóc bằng tiền, nhận thóc GỬI, trả ngay bằng hàng xưởng (lưỡi cuốc, vải) theo bơ gạo; thóc vẫn của nhà gửi, giáp hạt nhà đói được lấy trước; '
      'thị góp phần thúng chung của xưởng làm vốn đầu tiên; bà cụ Tứ nhớ năm đói làng không còn hạt nào để cứu nhau. Ngày 180: bè Lù chở thóc làng trên về; ông cụ làng trên kể quản Tuất dẫn người hiệu buôn đếm tiền từng nhà; '
      '12 nhà làng trên gửi thóc đổi cuốc, vải; mỗi thúng một vạch thẻ tre. Ngày 181: KHO THẤP nền đất, vách phên, 3 bồ tre; mưa 3 đêm → ngày 184 thóc bốc nóng nảy mầm, chuột khoét chân bồ, hỏng gần 2 thúng. '
      'Ngày 185–189: KHO CAO 9 cột gỗ kê đá, CHẬU SÀNH ÚP đầu cột chống chuột, sàn nan thưa, vách phên trát đất rơm, khe thoáng dưới mái, mái tranh chìa; thị + bà cụ Tứ phơi lại 3 nắng (cắn kêu tách), để nguội mới đổ bồ, tro bếp + lá xoan khô. '
      'Ngày 190 LUẬT KHO: thẻ tre chẻ đôi mỗi thúng 1 vạch (kho giữ nửa); cửa 3 ổ khoá, 3 chìa: ông cụ làng trên, người làng chài, bà cụ Tứ; bồ giống buộc vải đỏ không được đụng; giáp hạt chia theo miệng ăn, trẻ con, người già, người ốm trước; cháy, lụt mở ngay. '
      'Ngày 192: quản Tuất đòi mua cả kho giá gấp đôi – bà cụ Tứ: thóc của năm làng, muốn mua đi hỏi từng nhà; Tuất bỏ về. Ngày 195: kho hơn 40 thúng, đủ cứu nhà túng nhất qua 1 tháng giáp hạt, mỗi phiên gửi thêm; '
      'chiều 195 ông lái đò báo làng chài mấy nhà ốm nôn, đi ngoài không dứt, cả trẻ con, vẫn uống nước sông đục – tập 38.')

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
          thumb=dict(text='Kho thóc năm làng', hl='Kho thóc', sub='Xuyên không – Vợ nhặt', badge=f'TẬP {N}'),
          b3d=dict(set='xuong', chay=1, dung=1, van=1, kho=1, lens_mul=1.0 if LAND else 1.25))
os.makedirs(OUT, exist_ok=True)
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w', encoding='utf-8'), ensure_ascii=False)
if __name__ == '__main__':
    for i, s in enumerate(S):
        for q in re.split(r'(?<=[.?!…])\s+', s['say']):
            if len(q.split()) > 20: print('CÂU DÀI', i, q)
        if i and S[i - 1]['c3'] == s['c3']: print('TRÙNG GÓC', i)
    print(len(S), 'cảnh', sum(len(s['say'].split()) for s in S), 'từ')
