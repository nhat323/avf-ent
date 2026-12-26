"""LIÊN THIÊN 2.5D – Vợ nhặt, Tập 29 «Nước không còn là vấn đề» (26/12/2026 lượt 10:23). Ý 25 trong dàn ý của chủ: dẫn nước, tưới tiêu bằng guồng nước, bơm cơ khí đơn giản.
Toàn bộ phóng tác. Bối cảnh 3D 'xuong' + xom + ruong + BỐI CẢNH MỚI lang1945.tuoi_nuoc (bến tưới x≈190: sông thấp hơn bờ, guồng tưới ống bương, máng, kè, gầu dai, guồng đạp).
Nối tập 28: sáng 106 bờ chặn mương, ruộng thử cạn.
Thất bại/sửa: gầu dai không kham nổi → guồng tưới; guồng quay chậm → kè cọc phễu; ống buộc thẳng đổ ra sau → buộc nghiêng; máng rò → đất sét trộn rơm.
Móc câu tập 30 «Xưởng dệt của người phụ nữ»: khung cửi cũ của bà cụ Tứ.
python3 xk_vo_nhat_t29_3d.py <thu_muc> [landscape] -> spec.json
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'b3d'))
import goc
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
LAND = len(sys.argv) > 2 and sys.argv[2] == 'landscape'
N = 29
# CAST chép nguyên từ tập 28 (_khung_tap + lu/tho/mo/bh/bn/d1–d3/tb/kt/lb/nl)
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
CAST['nl'] = dict(tag='NGƯỜI BÁN TRE', toc='non', mau_toc='#5a4a30', mat='ria', da='#b0845a', ao='#4a3e34', quan='#2e2a26')
NAMES = NAMES + ['Thọ', 'Khoát']
TENTAP = 'Nước không còn là vấn đề'
C = lambda c, w, **k: dict(c=c, w=list(w), **k)
K = lambda hd, kt, nvp='không', mt='theo nền', am='': dict(hd=hd, kt=kt, nvp=nvp, mt=mt, am=am)
XO = 60                          # góc xóm (lang1945.xom_dien)
X = lambda x, y: (XO + x, y)
RX = 125                         # góc ruộng thử (lang1945.ruong_thu)
R = lambda x, y: (RX + x, y)
TX = 190                         # góc bến tưới (lang1945.tuoi_nuoc – mới tập 29)
T = lambda x, y: (TX + x, y)
LX = [None, (54.9, 2.5), (60.9, 2.8), (66.9, 2.5)]
DN = lambda *ii, r=.4: [[LX[i][0], LX[i][1], 1.55, r] for i in ii]
R106 = dict(bien=1, ma_cu=1, ma_moi=1, lon=1, do_luong=1, kho=1, bo_chan=1)    # ruộng cạn, mương bị chặn (cuối tập 28)
R108 = dict(R106, mang_r=1)                                                     # nước máng đổ vào ruộng nứt
R109 = dict(bien=1, ma_cu=1, ma_moi=1, lon=1, do_luong=1, bo_chan=1, mang_r=1)  # ruộng ngập lại
T0 = dict(dong='cham')                                                          # bến: sông cạn, chưa có gì
TG = dict(T0, gau=1, ranh=1)                                                    # tát gầu dai
TC = dict(T0, con=1, con_quay=.22, ong='thang')                                  # guồng mới thả, quay chậm rì
TK = dict(TC, ke=1, dong='manh', con_quay=.9)                                   # có kè: quay đều
TKD = dict(TK, nuoc_do=1)                                                       # nước đổ ra sau
TKM = dict(TK, mang=1)                                                          # máng khô
TN = dict(TK, ong='nghieng', mang=1, nuoc_vao=1)                                # buộc ống nghiêng: nước vào máng
TR = dict(TN, nuoc_mang=1, mang_ro=1)                                           # máng rò
TS = dict(TN, nuoc_mang=1, mang_sua=1)                                          # đã trát đất sét
TD = dict(TS, dap=1, dap_quay=1)                                                # thêm guồng đạp
XN = dict(dem=1, dem_exp=-.75, dem_op=.24, am=.1, xom_day=1, su=1, xd=[1, 2, 3], dens=DN(1, 2, 3))   # xóm tối có đèn
TEN = ['Bờ chặn mương (sáng 106)', 'Tát gầu dai (106)', 'Bản vẽ guồng tưới (chiều 106–107)', 'Guồng quay mà nước không lên (ngày 108)',
       'Máng rò và đất sét (108)', 'Nước về ruộng, guồng đạp chân (108–110)', 'Quản Tuất đòi tiền nước (ngày 111)', 'Ruộng xanh lại và khung cửi cũ (ngày 115)']
P = [
 [
  dict(say='Tôi là người xuyên không vào thân anh Tràng.', b3=dict(R106), c3=goc.toan(RX - 10, 1.4, xa=10, cao=3.4, lech=2.0, day=3),
       cast=[C('ong', R(-11.6, .7), expr='sad', tag=False), C('toi', R(-9.8, .5), expr='normal', tag=False), C('lu', R(-8.0, .6), expr='angry', tag=False)],
       kb=K('toàn cảnh ruộng cạn, bờ chặn đầu mương', 'ba người đứng trên bờ', 'ông lão, Lù', 'sáng ngày 106, nắng gắt', 'nhạc mở')),
  dict(say='Tập trước, ruộng thử vừa xanh tốt thì nhà Chánh Hợi đắp bờ chặn mương, ruộng cạn nứt.', b3=dict(R106), c3=goc.dac_ta(RX + 2.5, 3.2, .1, 2.8, 1.3, 32),
       cast=[], kb=K('đặc tả thửa mới nứt nẻ', 'mạ xanh trên đất nứt', mt='sáng', am='')),
  dict(say='Sáng ngày một trăm linh sáu, tôi đứng trước bờ đất chặn ngang lòng mương.', b3=dict(R106), c3=goc.trung(RX - 14.0, .8, lech=.9, xa=4.6),
       cast=[C('toi', R(-13.4, .6), face=-1, expr='angry')], kb=K('Tràng trước bờ chặn', 'Tràng đứng sững', mt='sáng', am='gió khô')),
  dict(say='Quản Tuất chắp tay sau lưng. Mương chảy qua ruộng ông Chánh thì nước là của ông Chánh.', b3=dict(R106), c3=goc.can(RX - 17.2, 7.0, lech=.7),
       cast=[C('tu', R(-17.2, 7.0), face=-1, expr='smug', act=[[0, 'lac']])], kb=K('cận quản Tuất', 'hắn hất hàm', mt='sáng', am='')),
  dict(say='Lù xắn tay áo, vác cuốc đòi phá bờ.', b3=dict(R106), c3=goc.can(RX - 11.4, .6, lech=-.7),
       cast=[C('lu', R(-11.4, .6), do='cuoc', expr='angry', act=[[0, 'dap']])], kb=K('cận Lù giận', 'Lù giơ cuốc', mt='sáng', am='nhạc căng')),
  dict(say='Tôi giữ tay Lù lại. Phá bờ hôm nay, mai họ đắp bờ khác, lại có cớ bắt người.', b3=dict(R106), c3=goc.nghieng(RX - 12.4, .6, ben=1, xa=3.6),
       cast=[C('lu', R(-11.4, .6), do='cuoc', expr='angry'), C('toi', R(-13.4, .6), expr='normal', act=[[0, 'lac']])], kb=K('Tràng can Lù', 'Tràng lắc đầu', 'Lù', 'sáng', '')),
  dict(say='Ông lão nói, con mương này cả làng đào từ đời ông nội ông.', b3=dict(R106), c3=goc.can(RX - 9.6, .7, lech=.7, xa=2.4, l=40),
       cast=[C('ong', R(-9.6, .7), face=-1, expr='sad', act=[[0, 'gat']])], kb=K('cận ông lão', 'ông chống gậy', mt='sáng', am='')),
  dict(say='Nhưng ruộng đầu nguồn đều đứng tên nhà Chánh Hợi.', b3=dict(R106), c3=goc.dac_ta(RX - 16.0, 6.4, .2, 2.8, 1.4, 30),
       cast=[], kb=K('đặc tả bờ chặn', 'đất mới đắp', mt='sáng', am='')),
  dict(say='Quản Tuất cười khẩy: nước sông thì thấp hơn ruộng cả sải tay, chúng mày gánh à?', b3=dict(R106), c3=goc.can(RX - 17.2, 7.0, lech=-.6, xa=2.3, l=40),
       cast=[C('tu', R(-17.2, 7.0), face=-1, expr='smug', act=[[1, 'lac']])], kb=K('cận quản Tuất cười khẩy', 'hắn nhếch mép', mt='sáng', am='')),
  dict(say='Tôi nhìn về phía bãi bồi. Không giành nước mương nữa, mình lấy thẳng nước sông.', b3=dict(R106), c3=goc.thap(RX - 13.4, .6),
       cast=[C('toi', R(-13.4, .6), tay='chi', expr='happy', act=[[1, 'vay']])], kb=K('góc thấp Tràng quyết', 'Tràng chỉ về phía sông', mt='sáng', am='nhạc bật')),
 ],
 [
  dict(say='Khúc sông sát bãi bồi mùa này cạn trơ, mặt nước thấp hơn bờ hơn một sải tay.', b3=dict(T0), c3=goc.toan(TX, 1.4, xa=10, cao=3.4, lech=-2.0, day=3),
       cast=[C('toi', T(-1.6, 1.0), expr='normal', tag=False), C('thi', T(.4, 1.1), expr='normal', tag=False), C('bm', T(2.4, 1.0), expr='normal', tag=False)],
       kb=K('toàn cảnh bến sông cạn', 'mọi người đứng trên bờ cao', 'thị, mẹ bé Tí', 'ngày 106', 'nước chảy lững lờ')),
  dict(say='Việc trước mắt là cứu mạ. Cả xóm mang gầu ra tát.', b3=dict(TG), c3=goc.trung(TX + 5.5, 2.0, lech=-.9, xa=5.0),
       cast=[C('thi', T(4.4, 2.2), expr='normal', act=[[0, 'dap'], [1, 'dap']]), C('bm', T(6.6, 2.2), face=-1, expr='normal', act=[[0, 'dap'], [1, 'dap']])],
       kb=K('thị và mẹ bé Tí tát gầu dai', 'hai người đưa dây nhịp nhàng', 'mẹ bé Tí', 'ngày', 'tiếng nước hắt')),
  dict(say='Hai người đứng hai bên, mỗi người hai sợi dây, đưa chiếc gầu múc nước hắt lên bờ.', b3=dict(TG), c3=goc.dac_ta(TX + 5.5, 3.6, -.3, 2.8, 2.0, 34),
       cast=[], kb=K('đặc tả gầu dai', 'gầu chao xuống nước', mt='ngày', am='')),
  dict(say='Nước theo rãnh đất chảy đi, được mấy bước đã ngấm hết vào cát.', b3=dict(TG), c3=goc.dac_ta(TX + 1.0, 2.6, .02, 2.2, 2.6, 30),
       cast=[], kb=K('đặc tả rãnh nước ngấm', 'nước rút vào cát', mt='trưa', am='')),
  dict(say='Thị với mẹ bé Tí tát từ sáng đến trưa, tay phồng rộp.', b3=dict(TG), c3=goc.can(TX + 4.4, 2.2, lech=-.7),
       cast=[C('thi', T(4.4, 2.2), expr='sad', act=[[0, 'lac']])], kb=K('cận thị mệt', 'thị xoa tay', mt='trưa', am='')),
  dict(say='Cả buổi chỉ ướt được một góc ruộng. Nắng chiều lại hút khô.', b3=dict(TG), c3=goc.can(TX + 6.6, 2.2, lech=.7, xa=2.4, l=40),
       cast=[C('bm', T(6.6, 2.2), face=-1, expr='sad', act=[[0, 'lac']])], kb=K('cận mẹ bé Tí thở dài', 'chị lau mồ hôi', mt='chiều', am='nhạc trầm')),
  dict(say='Tôi tính nhẩm. Hai sào ruộng, mỗi ngày cần hàng trăm gánh nước. Sức người không kham nổi.', b3=dict(TG), c3=goc.can(TX - 1.6, 1.0, lech=-.8),
       cast=[C('toi', T(-1.6, 1.0), expr='normal', act=[[0, 'gat']])], kb=K('cận Tràng tính toán', 'Tràng nhíu mày', mt='chiều', am='')),
  dict(say='Rồi tôi nhớ cái guồng ở khúc gốc gạo, vẫn quay cối ngày đêm không nghỉ.', b3=dict(TG), c3=goc.can(TX - 1.6, 1.0, lech=1.0, xa=2.4, l=36),
       cast=[C('toi', T(-1.6, 1.0), face=-1, expr='happy', act=[[0, 'gat']])], kb=K('cận Tràng nhớ ra', 'mắt Tràng sáng lên', mt='chiều', am='nhạc bật')),
  dict(say='Sông đã quay được cối, thì cũng tự múc được nước lên bờ.', b3=dict(TG), c3=goc.thap(TX - 1.6, 1.0),
       cast=[C('toi', T(-1.6, 1.0), tay='chi', expr='happy', act=[[0, 'vay']])], kb=K('góc thấp Tràng', 'Tràng giơ tay', mt='chiều', am='')),
 ],
 [
  dict(say='Chiều ấy, tôi vẽ xuống đất cho bác Thọ một chiếc guồng khác.', b3=dict(T0), c3=goc.nghieng(TX + .9, 1.1, ben=-1, xa=3.6),
       cast=[C('toi', T(-.2, 1.0), pose='cui', expr='normal', act=[[0, 'dap']]), C('tho', T(2.0, 1.2), face=-1, expr='normal')], kb=K('Tràng vẽ xuống đất, bác Thọ xem', 'Tràng cúi vẽ', 'bác Thọ', 'chiều 106', '')),
  dict(say='Quanh vành guồng buộc những ống bương. Chạm nước thì ống ngập, múc đầy.', b3=dict(T0), c3=goc.can(TX - .2, 1.0, lech=-.8),
       cast=[C('toi', T(-.2, 1.0), tay='chi', expr='normal', act=[[0, 'gat']])], kb=K('cận Tràng giảng', 'Tràng vẽ vòng tròn trên không', mt='chiều', am='')),
  dict(say='Lên tới đỉnh, ống chúc miệng xuống, nước đổ vào một cái máng đặt sẵn.', b3=dict(T0), c3=goc.can(TX - .2, 1.0, lech=.9, xa=2.4, l=36),
       cast=[C('toi', T(-.2, 1.0), expr='happy', act=[[0, 'vay']])], kb=K('cận Tràng', 'tay Tràng chúc xuống', mt='chiều', am='')),
  dict(say='Bác Thọ gãi đầu. Guồng xay chỉ đẩy chày, guồng này phải nhấc cả nước lên cao.', b3=dict(T0), c3=goc.can(TX + 2.0, 1.2, lech=.7),
       cast=[C('tho', T(2.0, 1.2), face=-1, expr='surprised', act=[[0, 'lac']])], kb=K('cận bác Thọ băn khoăn', 'bác gãi đầu', mt='chiều', am='')),
  dict(say='Ông lái đò chỉ cho chỗ dòng chảy mạnh nhất mùa cạn, ngay đầu bãi.', b3=dict(T0), c3=goc.can(TX + 4.2, 1.0, lech=-.6),
       cast=[C('ld', T(4.2, 1.0), face=-1, tay='chi', expr='normal', act=[[0, 'gat']])], kb=K('cận ông lái đò chỉ dòng sông', 'ông chỉ tay', mt='chiều', am='')),
  dict(say='Hai ngày liền, Lù với Khoát chặt tre, bác Thọ đẽo trục gỗ, đóng giá giữa dòng.', b3=dict(T0), c3=goc.trung(TX - 3.4, 1.4, lech=.9, xa=4.8),
       cast=[C('lu', T(-4.4, 1.4), do='bua', expr='happy', act=[[0, 'dap'], [1, 'dap']]), C('kt', T(-2.4, 1.5), face=-1, do='cuoc', expr='happy', act=[[0, 'dap']])],
       kb=K('Lù và Khoát làm tre', 'hai người làm nhịp', 'Khoát', 'ngày 107', 'tiếng dao chặt tre')),
  dict(say='Vành guồng cao hơn hai người đứng chồng lên nhau, mười hai cánh, mười hai ống bương.', b3=dict(TC, con_quay=0), c3=goc.dac_ta(TX, 5.4, 1.4, 6.5, 1.0, 26),
       cast=[], kb=K('đặc tả guồng tưới mới dựng', 'guồng đứng im trên giá', mt='chiều 107', am='nhạc ấm')),
 ],
 [
  dict(say='Sáng ngày một trăm linh tám, cả xóm ra bến xem thả guồng.', b3=dict(TC), c3=goc.toan(TX, 1.4, xa=10, cao=3.4, lech=2.0, day=3),
       cast=[C('me', T(-4.6, 1.0), expr='normal', tag=False), C('ong', T(-3.0, 1.1), expr='normal', tag=False), C('toi', T(-1.2, 1.0), expr='normal', tag=False),
             C('thi', T(1.6, 1.1), expr='normal', tag=False), C('tho', T(3.4, 1.3), expr='normal', tag=False)],
       kb=K('toàn cảnh bến, guồng mới', 'cả xóm đứng xem', 'bà cụ Tứ, ông lão, thị, bác Thọ', 'sáng ngày 108', 'tiếng nước')),
  dict(say='Guồng quay chậm rì, nhích từng nấc. Nước mùa cạn lững lờ, đẩy không nổi.', b3=dict(TC), c3=goc.dac_ta(TX, 5.4, 1.4, 6.0, .9, 28),
       cast=[], kb=K('đặc tả guồng quay chậm', 'guồng nhích từng nấc', mt='sáng', am='nhạc hụt')),
  dict(say='Tôi nhớ cái kè hồi làm guồng xay. Đóng hai hàng cọc chéo như cái phễu, dồn nước vào chân guồng.', b3=dict(TC), c3=goc.can(TX - 1.2, 1.0, lech=-.8),
       cast=[C('toi', T(-1.2, 1.0), tay='chi', expr='normal', act=[[0, 'gat']])], kb=K('cận Tràng', 'Tràng chỉ xuống dòng', mt='sáng', am='')),
  dict(say='Lù với Khoát lội xuống đóng cọc, chèn đá suốt buổi sáng.', b3=dict(TC), c3=goc.trung(TX - 4.0, 2.0, lech=.8, xa=4.8),
       cast=[C('lu', T(-5.0, 2.3), pose='cui', do='bua', expr='happy', act=[[0, 'dap'], [1, 'dap']]), C('kt', T(-3.0, 2.3), face=-1, pose='cui', expr='happy', act=[[0, 'dap']])],
       kb=K('Lù và Khoát đóng cọc kè', 'hai người cúi đóng cọc', 'Khoát', 'sáng', 'tiếng búa')),
  dict(say='Dòng nước bị dồn lại, chảy xiết qua chân guồng. Guồng quay đều hẳn.', b3=dict(TK), c3=goc.dac_ta(TX - 3.6, 5.2, -.6, 4.2, 2.6, 30),
       cast=[], kb=K('đặc tả kè cọc phễu', 'dòng nước xiết', mt='trưa', am='nước réo')),
  dict(say='Nhưng lên tới đỉnh, nước trong ống lại đổ ào ra phía sau, rơi tõm xuống sông.', b3=dict(TKD), c3=goc.dac_ta(TX + .5, 5.2, 2.2, 6.0, .6, 30),
       cast=[], kb=K('đặc tả đỉnh guồng, nước đổ ra sau', 'nước rơi xuống sông', mt='trưa', am='tiếng nước đổ')),
  dict(say='Máng hứng khô không. Cả bờ thở dài.', b3=dict(TKM), c3=goc.can(TX + 1.6, 1.1, lech=.7),
       cast=[C('thi', T(1.6, 1.1), face=-1, expr='sad', act=[[0, 'lac']])], kb=K('cận thị thất vọng', 'thị lắc đầu', mt='trưa', am='')),
  dict(say='Tôi ngồi nhìn từng ống bương quay lên. Ống buộc thẳng quá, chưa tới đỉnh đã chúc miệng.', b3=dict(TKM), c3=goc.can(TX - 1.2, 1.0, lech=-1.0, xa=2.4, l=36),
       cast=[C('toi', T(-1.2, 1.0), pose='ngoi', expr='normal', act=[[1, 'gat']])], kb=K('cận Tràng ngồi quan sát', 'Tràng nheo mắt', mt='trưa', am='')),
  dict(say='Phải buộc ống nghiêng thêm, để đến đúng đỉnh mới đổ.', b3=dict(TKM), c3=goc.thap(TX - 1.2, 1.0),
       cast=[C('toi', T(-1.2, 1.0), tay='chi', expr='happy', act=[[0, 'vay']])], kb=K('góc thấp Tràng đứng bật dậy', 'Tràng chỉ lên đỉnh guồng', mt='trưa', am='nhạc bật')),
  dict(say='Bác Thọ tháo từng ống, buộc lại, ống nào cũng lệch một góc như nhau.', b3=dict(TKM, con_quay=0), c3=goc.can(TX + 3.4, 1.3, lech=.7),
       cast=[C('tho', T(3.4, 1.3), face=-1, do='ong_tre', expr='normal', act=[[0, 'dap'], [1, 'dap']])], kb=K('cận bác Thọ buộc ống', 'tay bác siết lạt', mt='chiều', am='')),
  dict(say='Lần này nước đổ trúng vào máng.', b3=dict(TN), c3=goc.dac_ta(TX - .5, 4.6, 2.5, 5.6, .7, 30),
       cast=[], kb=K('đặc tả nước đổ vào máng', 'nước tràn máng', mt='chiều', am='nhạc ấm')),
 ],
 [
  dict(say='Máng là những cây bương bổ đôi, nối dài từ guồng về ruộng thử.', b3=dict(TR), c3=goc.lia(TX - 2.0, TX - 9.0, y=1.6, xa=5.4),
       cast=[], kb=K('máy lia theo máng', 'nước chạy trong máng', mt='chiều', am='nước chảy')),
  dict(say='Nước chảy được nửa đường thì rò ở các khớp nối, rỉ tong tong xuống đất.', b3=dict(TR), c3=goc.dac_ta(TX - 8.2, 3.0, .9, 2.4, .6, 36),
       cast=[], kb=K('đặc tả khớp máng rò', 'nước rỉ xuống đất', mt='chiều', am='tiếng nhỏ giọt')),
  dict(say='Tới đầu ruộng chỉ còn một dòng nhỏ như sợi chỉ.', b3=dict(TR), c3=goc.can(TX - 9.6, 1.2, lech=-.7),
       cast=[C('lu', T(-9.6, 1.2), expr='sad', act=[[0, 'lac']])], kb=K('cận Lù cuối máng', 'Lù lắc đầu', mt='chiều', am='')),
  dict(say='Mẹ tôi bảo, ngày xưa chum vỡ thì trát bằng đất sét trộn rơm.', b3=dict(TR), c3=goc.can(TX - 6.4, 1.0, lech=.7),
       cast=[C('me', T(-6.4, 1.0), face=-1, expr='normal', act=[[0, 'gat']])], kb=K('cận bà cụ Tứ', 'bà chống gậy chỉ', mt='chiều', am='')),
  dict(say='Thị với mẹ bé Tí nhào đất sét, trát kín từng khớp, lót thêm lá chuối.', b3=dict(TR), c3=goc.trung(TX - 7.4, 1.4, lech=.8, xa=4.6),
       cast=[C('thi', T(-8.4, 1.6), pose='cui', expr='happy', act=[[0, 'dap'], [1, 'dap']]), C('bm', T(-6.4, 1.5), face=-1, pose='cui', expr='happy', act=[[0, 'dap']])],
       kb=K('thị và mẹ bé Tí trát máng', 'hai người cúi trát', 'mẹ bé Tí', 'chiều', '')),
  dict(say='Chiều ấy, nước chảy kín máng, rì rào về tới ruộng thử.', b3=dict(TS), c3=goc.dac_ta(TX - 8.2, 3.0, .9, 2.6, .8, 34),
       cast=[], kb=K('đặc tả máng đã trát, nước đầy', 'nước chảy kín máng', mt='hoàng hôn', am='nhạc ấm')),
 ],
 [
  dict(say='Nước đổ xuống góc thửa ruộng nứt nẻ. Mặt đất sủi bọt, thấm dần từng vết nứt.', b3=dict(R108), c3=goc.dac_ta(RX + 5.0, 5.3, .1, 2.6, 2.2, 32),
       cast=[], kb=K('đặc tả nước vào ruộng nứt', 'đất sủi bọt', mt='hoàng hôn 108', am='nước đổ')),
  dict(say='Bà hàng xóm ngồi thụp xuống bờ, vốc nước lên tay.', b3=dict(R108), c3=goc.can(RX + 2.4, .8, lech=-.7),
       cast=[C('hx', R(2.4, .8), pose='ngoi', expr='surprised', act=[[0, 'dap']])], kb=K('cận bà hàng xóm', 'bà vốc nước', mt='hoàng hôn', am='')),
  dict(say='Đến tối hôm sau, cả hai thửa đã ngập lấp xấp.', b3=dict(R109), c3=goc.toan(RX, 1.6, xa=9.5, cao=4.2, lech=-2.0, day=3),
       cast=[C('hx', R(-2.4, .6), expr='happy', tag=False), C('ong', R(-.6, .7), expr='happy', tag=False), C('toi', R(1.6, .5), expr='happy', tag=False)],
       kb=K('toàn cảnh hai thửa ngập nước', 'mọi người đứng trên bờ', 'bà hàng xóm, ông lão', 'ngày 109', 'nhạc ấm')),
  dict(say='Nhưng một guồng chỉ đủ cho hai sào. Ruộng các nhà trong xóm vẫn khô.', b3=dict(R109), c3=goc.can(RX - .6, .7, lech=.7),
       cast=[C('ong', R(-.6, .7), face=-1, expr='sad', act=[[0, 'lac']])], kb=K('cận ông lão lo', 'ông lắc đầu', mt='ngày', am='')),
  dict(say='Bác Thọ đóng thêm một chiếc guồng đạp chân, đặt ở đoạn sông nước chảy chậm.', b3=dict(TD), c3=goc.trung(TX + 9.4, 1.6, lech=-.8, xa=5.0),
       cast=[C('tho', T(8.3, 1.4), expr='happy', act=[[0, 'gat']]), C('toi', T(10.5, 1.3), face=-1, expr='normal')], kb=K('bác Thọ bên guồng đạp', 'bác vỗ máng gỗ', 'Tràng', 'ngày 110', '')),
  dict(say='Máng gỗ dài đặt dốc từ sông lên bờ. Trong lòng máng là một chuỗi bàn gỗ nối bằng chốt.', b3=dict(TD), c3=goc.dac_ta(TX + 10.6, 3.6, .2, 4.0, 1.8, 30),
       cast=[], kb=K('đặc tả guồng đạp', 'chuỗi bàn gỗ trong máng', mt='ngày', am='')),
  dict(say='Hai người đạp trục ở đầu trên. Chuỗi bàn gỗ chạy vòng, gạt nước theo máng lên bờ.', b3=dict(TD), c3=goc.trung(TX + 9.4, 1.9, lech=.9, xa=4.6),
       cast=[C('lu', T(8.7, 1.9), expr='happy', act=[[0, 'dap'], [1, 'dap']]), C('kt', T(10.1, 1.9), face=-1, expr='happy', act=[[0, 'dap'], [1, 'dap']])],
       kb=K('Lù và Khoát đạp guồng', 'hai người đạp đều chân', 'Khoát', 'ngày', 'tiếng guồng lạch cạch')),
  dict(say='Nước theo rãnh chảy sang ruộng mấy nhà trong xóm.', b3=dict(TD, ranh=1), c3=goc.dac_ta(TX + 1.0, 2.6, .02, 2.2, 2.6, 30),
       cast=[], kb=K('đặc tả rãnh nước', 'nước chảy theo rãnh', mt='ngày', am='')),
  dict(say='Ông lão chia lượt. Nhà nào có nước thì góp công đạp, ghi vào bảng công.', b3=dict(TD), c3=goc.can(TX + 5.2, 1.2, lech=-.6),
       cast=[C('ong', T(5.2, 1.2), face=-1, expr='happy', act=[[0, 'gat'], [1, 'gat']])], kb=K('cận ông lão chia lượt', 'ông giơ ngón tay đếm', mt='ngày', am='')),
 ],
 [
  dict(say='Ngày một trăm mười một, quản Tuất dẫn hai gia nhân ra bến.', b3=dict(TD), c3=goc.trung(TX + 3.0, 1.2, lech=-.8, xa=5.0),
       cast=[C('gn', T(1.4, 1.2), expr='angry'), C('tu', T(3.0, 1.0), expr='smug'), C('gn', T(4.6, 1.3), expr='angry', tag=False)], kb=K('quản Tuất và gia nhân đến', 'hắn chắp tay sau lưng', 'hai gia nhân', 'ngày 111', 'nhạc căng')),
  dict(say='Hắn bảo nước sông chảy qua đất làng, dân múc lên thì phải nộp tiền nước cho ông Chánh.', b3=dict(TD), c3=goc.can(TX + 3.0, 1.0, lech=.7),
       cast=[C('tu', T(3.0, 1.0), face=-1, expr='smug', act=[[0, 'lac']])], kb=K('cận quản Tuất', 'hắn trỏ vào guồng', mt='ngày', am='')),
  dict(say='Ông lái đò rút xấp biên lai thuế bến. Sông này nhà nước thu thuế bến, chưa ai thu tiền nước.', b3=dict(TD), c3=goc.can(TX - 1.0, 1.1, lech=-.7),
       cast=[C('ld', T(-1.0, 1.1), do='giay', expr='angry', act=[[0, 'dap']])], kb=K('cận ông lái đò giơ biên lai', 'ông đập xấp giấy', mt='ngày', am='')),
  dict(say='Ông mõ đứng cạnh. Bãi bồi là đất công, cả làng đã công nhận.', b3=dict(TD), c3=goc.nghieng(TX - 1.9, 1.1, ben=-1, xa=3.6),
       cast=[C('mo', T(-2.8, 1.0), expr='normal', act=[[0, 'gat']]), C('ld', T(-1.0, 1.1), face=-1, do='giay', expr='normal')], kb=K('ông mõ nói, ông lái đò đứng cạnh', 'ông mõ gật', 'ông lái đò', 'ngày', '')),
  dict(say='Quản Tuất nhìn chiếc guồng quay đều, nhìn dòng nước trong máng, rồi quay đi không nói.', b3=dict(TD), c3=goc.can(TX + 3.0, 1.0, lech=-.7, xa=2.3, l=40),
       cast=[C('tu', T(3.0, 1.0), expr='angry')], kb=K('cận quản Tuất cứng họng', 'hắn mím môi', mt='ngày', am='')),
  dict(say='Tôi biết ông Chánh chưa chịu thôi. Nhưng từ nay, ruộng thử không phải chờ ai mở nước.', b3=dict(TD), c3=goc.can(TX - 3.6, 1.2, lech=.9, xa=2.4, l=36),
       cast=[C('toi', T(-3.6, 1.2), face=-1, expr='happy', act=[[0, 'gat']])], kb=K('cận Tràng nhìn guồng', 'Tràng mỉm cười', mt='chiều', am='nhạc ấm')),
 ],
 [
  dict(say='Bảy ngày sau, hai thửa xanh lại. Mạ thửa mới đẻ nhánh, lá dựng đứng.', b3=dict(R109), c3=goc.dac_ta(RX + 2.5, 3.2, .2, 2.6, 1.1, 32),
       cast=[], kb=K('đặc tả thửa mới xanh lại', 'lá mạ dựng đứng', mt='ngày 115', am='nhạc ấm')),
  dict(say='Ông lão đứng trên bờ, cười móm mém.', b3=dict(R109), c3=goc.can(RX - .6, .7, lech=-.6, xa=2.4, l=40),
       cast=[C('ong', R(-.6, .7), expr='happy', act=[[0, 'gat']])], kb=K('cận ông lão cười', 'ông vuốt râu', mt='ngày', am='')),
  dict(say='Tối ấy, ngồi dưới ánh đèn hiên, thị nhìn mấy chị trong xóm ngồi không.', b3=dict(XN), c3=goc.toan(XO, .9, xa=10, cao=3.0, lech=2.0, day=3),
       cast=[C('thi', X(-1.2, 1.0), pose='ngoi', expr='normal', tag=False), C('bm', X(1.6, 1.0), pose='ngoi', expr='normal', tag=False), C('bh', X(4.0, 1.0), pose='ngoi', expr='normal', tag=False)],
       kb=K('toàn cảnh xóm tối, đèn hiên', 'các chị ngồi không', 'mẹ bé Tí, bà hàng nước', 'tối ngày 115', 'côn trùng kêu')),
  dict(say='Nước đã có, việc đồng nhẹ đi. Đàn bà xóm ngụ cư lại chẳng có việc gì ra tiền.', b3=dict(XN), c3=goc.can(XO - 1.2, 1.0, lech=-.7),
       cast=[C('thi', X(-1.2, 1.0), pose='ngoi', expr='sad', act=[[0, 'lac']])], kb=K('cận thị suy nghĩ', 'thị chống cằm', mt='tối', am='')),
  dict(say='Thị trèo lên gác bếp, lôi xuống chiếc khung cửi cũ của mẹ tôi. Mọt đã ăn gãy một chân.', b3=dict(XN, khung_cui=1), c3=goc.dac_ta(XO - 1.4, 2.4, .7, 2.4, .7, 36),
       cast=[], kb=K('đặc tả khung cửi cũ gãy chân', 'bụi bám khung', mt='tối', am='')),
  dict(say='Mẹ tôi sờ khung cửi, mắt rưng rưng. Ngày con gái, bà dệt vải nổi tiếng cả xóm.', b3=dict(XN, khung_cui=1), c3=goc.can(XO - 3.4, 1.1, lech=-.7),
       cast=[C('me', X(-3.4, 1.1), face=1, expr='sad', act=[[0, 'gat']])], kb=K('cận bà cụ Tứ xúc động', 'bà sờ khung cửi', mt='tối', am='nhạc ấm')),
  dict(say='Thị quay sang tôi. Em muốn dạy các chị trong xóm dệt vải.', b3=dict(XN, khung_cui=1), c3=goc.can(XO - 1.2, 1.0, lech=.8, xa=2.4, l=36),
       cast=[C('thi', X(-1.2, 1.0), face=-1, expr='happy', act=[[0, 'gat']])], kb=K('cận thị quyết', 'thị mỉm cười', mt='tối', am='nhạc bật, CÒN TIẾP')),
 ],
]

KIEM = ['Nối móc câu tập 28: sáng 106 ruộng thử cạn nứt, nhà Chánh Hợi đắp bờ chặn đầu mương, quản Tuất «nước này là nước ruộng ông Chánh».',
        'Giữ dữ kiện cũ: guồng xay ở khúc gốc gạo (tập 18) và kè cọc phễu, bác Thọ, Lù, Khoát, ông lão (2 sào, 2 thửa đối chứng), ông lái đò (biên lai thuế bến), ông mõ (bãi bồi đất công), bảng công, xóm có đèn.',
        'Kỹ thuật hợp lý 1945: gầu dai tát nước; guồng tưới (cọn) ống bương buộc nghiêng trên vành tre, dòng chảy đẩy cánh; kè cọc phễu dồn dòng; máng bương bổ đôi trên cọc chéo; trát khớp bằng đất sét trộn rơm + lá chuối; guồng đạp chân (máng gỗ + chuỗi bàn gỗ) cho đoạn nước chậm.',
        'Thất bại/sửa: tát gầu không kham nổi; guồng quay chậm vì nước cạn lững lờ → đóng kè; ống buộc thẳng đổ nước ra sau → buộc nghiêng; máng rò ở khớp → trát đất sét.',
        'Chi tiết nguyên tác: Tràng, bà cụ Tứ, thị, xóm ngụ cư (Vợ nhặt – Kim Lân, SGK Ngữ văn 12). Nhân vật hư cấu: Chánh Hợi (chỉ nhắc), quản Tuất, gia nhân, Lù, Khoát, bác Thọ, ông lão, ông lái đò, ông mõ, bà hàng xóm. Không bạo lực.',
        'Kiểu hình 2.5D: bối cảnh 3D mới lang1945.tuoi_nuoc (bến tưới x≈190: sông thấp hơn bờ, guồng tưới ống bương quay, máng bương, kè, gầu dai, rãnh, guồng đạp) + máng vào ruộng thử + khung cửi ở xóm.',
        'Móc câu tập 30 «Xưởng dệt của người phụ nữ»: thị lôi khung cửi cũ của bà cụ Tứ, muốn dạy các chị trong xóm dệt vải.']
SO = ('Ngày 106–115. Sáng 106: bờ chặn đầu mương, quản Tuất: mương qua ruộng ông Chánh thì nước của ông Chánh; Lù đòi phá bờ, Tràng can (phá thì có cớ bắt người); '
      'ông lão: mương cả làng đào từ đời ông nội, nhưng ruộng đầu nguồn đứng tên Chánh Hợi; Tuất: nước sông thấp hơn ruộng cả sải tay. '
      'Ngày 106: khúc sông sát bãi bồi cạn, mặt nước thấp hơn bờ hơn một sải tay; thị + mẹ bé Tí tát gầu dai sáng đến trưa, nước ngấm cát, chỉ ướt một góc ruộng. '
      'Chiều 106–107: Tràng vẽ guồng tưới ống bương cho bác Thọ; ông lái đò chỉ chỗ dòng mạnh đầu bãi; Lù, Khoát chặt tre, bác Thọ đẽo trục; vành guồng cao hơn hai người, 12 cánh, 12 ống bương. '
      'Ngày 108: guồng quay chậm → kè cọc phễu (Lù, Khoát) → quay đều; ống buộc thẳng đổ nước ra sau → bác Thọ buộc nghiêng → nước vào máng; máng bương bổ đôi rò khớp → đất sét trộn rơm + lá chuối (thị, mẹ bé Tí) → nước về ruộng thử tối 108. '
      'Ngày 109: hai thửa ngập lấp xấp. Ngày 110: guồng đạp chân của bác Thọ ở đoạn nước chậm (Lù, Khoát đạp), nước theo rãnh sang ruộng xóm; ông lão chia lượt, góp công đạp ghi bảng công. '
      'Ngày 111: quản Tuất + 2 gia nhân đòi tiền nước → ông lái đò (biên lai thuế bến, chưa ai thu tiền nước) + ông mõ (bãi bồi đất công) → Tuất bỏ đi. '
      'Ngày 115: hai thửa xanh lại; tối thị thấy các chị ngồi không, lôi khung cửi cũ của bà cụ Tứ (mọt ăn gãy 1 chân, ngày con gái bà dệt giỏi nhất xóm) – muốn dạy các chị dệt vải (tập 30).')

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
          thumb=dict(text='Guồng đưa nước lên', hl='nước lên', sub='Xuyên không – Vợ nhặt', badge=f'TẬP {N}'),
          b3d=dict(set='xuong', xom=1, ruong=1, tuoi=1, lens_mul=1.0 if LAND else 1.25))
os.makedirs(OUT, exist_ok=True)
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w', encoding='utf-8'), ensure_ascii=False)
if __name__ == '__main__':
    for i, s in enumerate(S):
        for q in re.split(r'(?<=[.?!…])\s+', s['say']):
            if len(q.split()) > 20: print('CÂU DÀI', i, q)
        if i and S[i - 1]['c3'] == s['c3']: print('TRÙNG GÓC', i)
    print(len(S), 'cảnh', sum(len(s['say'].split()) for s in S), 'từ')
