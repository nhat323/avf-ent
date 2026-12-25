"""LIÊN THIÊN 2.5D – Vợ nhặt, Tập 28 «Cánh đồng thử nghiệm» (26/12/2026 lượt 00:23). Ý 24 trong dàn ý của chủ: chọn giống, xử lý hạt giống, luân canh, cải tiến canh tác.
Toàn bộ phóng tác. Bối cảnh 3D 'xuong' + xom + BỐI CẢNH MỚI lang1945.ruong_thu (ruộng thử ở góc x≈125: thửa A cách cũ / thửa B cách mới, luống mạ, bãi đỗ, mương; chậu nước muối, nồi ngâm, rổ ủ ở xóm).
Tắt ban_thu/den_tre/gop/pha/cong/cho/von cho nền dựng nhanh (tập 27 sát timeout bước Nen 3D).
Nối tập 27: trưa 73 thóc giống để dành của xóm lép quá nửa.
Thất bại/sửa: nước lã chưa tách được hạt lửng → muối quá mặn, hạt chắc cũng nổi → quả trứng làm chuẩn độ mặn; thử một nắm trước khi ngâm cả mẻ ba sôi hai lạnh.
Móc câu tập 29 «Nước không còn là vấn đề»: nhà Chánh Hợi đắp bờ chặn mương, ruộng thử cạn.
python3 xk_vo_nhat_t28_3d.py <thu_muc> [landscape] -> spec.json
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'b3d'))
import goc
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
LAND = len(sys.argv) > 2 and sys.argv[2] == 'landscape'
N = 28
# CAST chép nguyên từ tập 27 (_khung_tap + lu/tho/mo/bh/bn/d1–d3/tb/kt/lb/nl)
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
TENTAP = 'Cánh đồng thử nghiệm'
C = lambda c, w, **k: dict(c=c, w=list(w), **k)
K = lambda hd, kt, nvp='không', mt='theo nền', am='': dict(hd=hd, kt=kt, nvp=nvp, mt=mt, am=am)
XO = 60                          # góc xóm (lang1945.xom_dien)
X = lambda x, y: (XO + x, y)
RX = 125                         # góc ruộng thử (lang1945.ruong_thu)
R = lambda x, y: (RX + x, y)
XB = dict(xom_day=1, su=1)
X73 = dict(XB, nong_giong=1)                                            # trưa 73: nong thóc giống
X73c = dict(X73, chau=1)                                                # chậu nước
X73h = dict(X73c, hat_noi=1)                                            # hạt nổi
X73t = dict(X73h, trung=1)                                              # + quả trứng
X74 = dict(XB, chau=1, noi=1, u_mam=1)                                  # sáng 74: nồi ngâm, rổ ủ
R75 = dict(luong=1, bien=1)                                             # ngày 75: ruộng trống, luống đất
R75m = dict(luong_ma=1, bien=1)                                         # mạ lên
R93 = dict(luong_ma=1, bien=1, ma_cu=1, ma_moi=1, day_cang=1)           # ngày cấy
R93d = dict(R93, do_luong=1)                                            # + đỗ ở bãi cạn
R103 = dict(bien=1, ma_cu=1, ma_moi=1, lon=1, do_luong=1)               # mười ngày sau
R106 = dict(R103, kho=1, bo_chan=1)                                     # ruộng cạn, mương bị chặn
TEN = ['Thóc giống lép (trưa 73)', 'Thử bằng nước lã (chiều 73)', 'Quả trứng đo độ mặn (chiều 73)', 'Ba sôi hai lạnh (sáng 74)',
       'Hai thửa ruộng (ngày 75)', 'Cấy thưa thẳng hàng (ngày 93)', 'Trồng đỗ, ủ phân (ngày 93)', 'Nước bị chặn (ngày 103–106)']
P = [
 [
  dict(say='Tôi là người xuyên không vào thân anh Tràng.', b3=dict(X73), c3=goc.toan(XO, 1.0, xa=10, cao=3.2, lech=-2.0, day=3),
       cast=[C('me', X(-3.4, 1.0), pose='ngoi', expr='normal', tag=False), C('ong', X(-2.0, .9), expr='normal', tag=False), C('toi', X(-.2, .6), expr='normal', tag=False),
             C('thi', X(1.6, .8), expr='normal', tag=False), C('bh', X(3.4, .7), expr='normal', tag=False)],
       kb=K('toàn cảnh xóm, nong thóc giống giữa sân', 'Tràng đứng giữa', 'bà cụ Tứ, ông lão, thị, bà hàng nước', 'trưa ngày 73', 'nhạc mở')),
  dict(say='Tập trước, mười nhà góp vốn đan đủ hai trăm rổ, nhưng thóc giống của xóm lép quá nửa.', b3=dict(X73), c3=goc.trung(XO - .2, .6, lech=.9, xa=4.4),
       cast=[C('toi', X(-.2, .6), face=-1, expr='normal', act=[[1, 'gat']])], kb=K('Tràng trước nong thóc', 'Tràng quay sang', mt='trưa', am='')),
  dict(say='Trưa ấy, ông lão đổ cả túi thóc giống ra nong giữa xóm.', b3=dict(X73), c3=goc.can(XO - 2.0, .9, lech=-.6),
       cast=[C('ong', X(-2.0, .9), do='thung', expr='normal', act=[[0, 'dap']])], kb=K('cận ông lão đổ thóc', 'ông nghiêng túi', mt='trưa', am='thóc rơi')),
  dict(say='Mấy nhà khác cũng mang giống để dành ra. Hạt nào cũng lép kẹp, lẫn cả hạt cỏ.', b3=dict(X73), c3=goc.dac_ta(XO - 1.4, 2.3, .05, 2.0, 1.1, 34),
       cast=[], kb=K('đặc tả nong thóc giống', 'hạt lép lẫn cỏ', mt='trưa', am='')),
  dict(say='Ông lão thở dài. Nạn đói, nhà nào có hạt chắc thì đã giã ăn cả rồi.', b3=dict(X73), c3=goc.can(XO - 2.0, .9, lech=.7, xa=2.3, l=40),
       cast=[C('ong', X(-2.0, .9), expr='sad', act=[[0, 'lac']])], kb=K('cận ông lão thở dài', 'ông lắc đầu', mt='trưa', am='nhạc trầm')),
  dict(say='Mẹ tôi bảo, giống xấu thì mạ yếu, lúa trổ ra toàn bông lép.', b3=dict(X73), c3=goc.can(XO - 3.4, 1.0, lech=-.6),
       cast=[C('me', X(-3.4, 1.0), pose='ngoi', expr='sad', act=[[0, 'gat']])], kb=K('cận bà cụ Tứ', 'bà nói chậm', mt='trưa', am='')),
  dict(say='Thị hỏi, hay ra chợ huyện mua giống mới?', b3=dict(X73), c3=goc.can(XO + 1.6, .8, lech=-.7),
       cast=[C('thi', X(1.6, .8), face=-1, expr='normal', act=[[0, 'gat']])], kb=K('cận thị hỏi', 'thị nghiêng đầu', mt='trưa', am='')),
  dict(say='Bà hàng nước lắc đầu. Giống ở chợ huyện cũng là thóc kho nhà ông Chánh, giá cắt cổ.', b3=dict(X73), c3=goc.nghieng(XO + 2.5, .75, ben=1, xa=3.6),
       cast=[C('thi', X(1.6, .8), expr='normal'), C('bh', X(3.4, .7), face=-1, expr='angry', act=[[0, 'lac']])], kb=K('bà hàng nước nói, thị nghe', 'bà lắc đầu', 'thị', 'trưa', '')),
  dict(say='Tôi bảo, không cần mua. Trong đống thóc lép này vẫn còn hạt chắc, chỉ cần tách nó ra.', b3=dict(X73), c3=goc.thap(XO - .2, .6),
       cast=[C('toi', X(-.2, .6), tay='chi', expr='happy', act=[[1, 'vay']])], kb=K('góc thấp Tràng quyết', 'Tràng giơ tay', mt='trưa', am='nhạc bật')),
 ],
 [
  dict(say='Chiều ấy, thị bưng chậu gỗ ra sân, đổ đầy nước giếng.', b3=dict(X73c), c3=goc.trung(XO + 2.2, .8, lech=-.6, xa=4.6),
       cast=[C('thi', X(3.0, 1.0), pose='ngoi', expr='normal', act=[[0, 'dap']]), C('toi', X(1.4, .6), expr='normal', tag=False)], kb=K('thị bên chậu gỗ', 'thị đổ nước', 'Tràng', 'chiều 73', 'nước chảy')),
  dict(say='Tôi đổ một bát thóc vào, khuấy đều. Hạt lép nhẹ, nổi lên mặt nước.', b3=dict(X73h), c3=goc.dac_ta(XO + 4.0, 2.0, .3, 1.3, .7, 40),
       cast=[], kb=K('đặc tả chậu, hạt nổi', 'hạt lép nổi', mt='chiều', am='tiếng khuấy')),
  dict(say='Lù vớt hết lớp hạt nổi. Nhưng bóc thử hạt chìm, vẫn còn nhiều hạt lửng.', b3=dict(X73c), c3=goc.can(XO + 5.2, .7, lech=.6),
       cast=[C('lu', X(5.2, .7), face=-1, do='bat', expr='surprised', act=[[1, 'lac']])], kb=K('cận Lù bóc hạt', 'Lù nhíu mày', mt='chiều', am='')),
  dict(say='Nước lã nhẹ quá, chưa đủ sức đẩy hạt lửng lên.', b3=dict(X73c), c3=goc.can(XO + 1.4, .6, lech=-.8, xa=2.4, l=36),
       cast=[C('toi', X(1.4, .6), expr='normal', act=[[0, 'gat']])], kb=K('cận Tràng suy nghĩ', 'Tràng gật', mt='chiều', am='')),
  dict(say='Tôi nhớ cách chọn giống bằng nước muối. Nước mặn nặng hơn, hạt không chắc đều phải nổi.', b3=dict(X73c), c3=goc.can(XO + 1.4, .6, lech=1.0),
       cast=[C('toi', X(1.4, .6), tay='chi', expr='happy', act=[[0, 'gat']])], kb=K('cận Tràng nhớ ra', 'Tràng chỉ tay', mt='chiều', am='nhạc bật')),
  dict(say='Muối lúc ấy quý như vàng. Bà hàng nước mang ra nửa hũ muối để dành nấu chè.', b3=dict(X73c), c3=goc.can(XO + 6.6, .7, lech=.6, l=36),
       cast=[C('bh', X(6.6, .7), face=-1, do='noi', expr='normal', act=[[0, 'gat']])], kb=K('cận bà hàng nước mang hũ muối', 'bà ôm hũ', mt='chiều', am='')),
 ],
 [
  dict(say='Lù hăng hái đổ ngay một vốc to vào chậu.', b3=dict(X73c), c3=goc.trung(XO + 4.4, .8, lech=.9, xa=4.4),
       cast=[C('thi', X(3.0, 1.0), pose='ngoi', expr='surprised'), C('lu', X(5.2, .7), face=-1, expr='happy', act=[[0, 'dap']])], kb=K('Lù đổ muối, thị nhìn', 'Lù đổ mạnh tay', 'thị', 'chiều', '')),
  dict(say='Lần này gần hết thóc nổi lềnh bềnh. Cả hạt chắc cũng nổi.', b3=dict(X73h), c3=goc.dac_ta(XO + 4.0, 2.0, .3, 1.2, .8, 42),
       cast=[], kb=K('đặc tả chậu, gần hết hạt nổi', 'mặt nước kín hạt', mt='chiều', am='nhạc hụt')),
  dict(say='Lù gãi đầu. Mặn quá thì hạt tốt cũng bị vớt bỏ, lại phí muối.', b3=dict(X73c), c3=goc.can(XO + 5.2, .7, lech=-.6, xa=2.3, l=40),
       cast=[C('lu', X(5.2, .7), expr='sad', act=[[0, 'lac']])], kb=K('cận Lù gãi đầu', 'Lù ngượng', mt='chiều', am='')),
  dict(say='Phải có cái gì đo được độ mặn. Mẹ tôi lặng lẽ vào bếp.', b3=dict(X73c), c3=goc.lia(XO - 2.4, XO - 4.6, y=.9, xa=5.0),
       cast=[C('me', X(-2.4, 1.0), wto=X(-4.6, 1.0), mv=.8, expr='normal')], kb=K('bà cụ Tứ đi vào bếp, máy lia theo', 'bà chống gậy', mt='chiều', am='bước chân')),
  dict(say='Bà mang ra quả trứng vịt cuối cùng trong nhà, đặt vào tay tôi.', b3=dict(X73c), c3=goc.nghieng(XO + .5, .8, ben=-1, xa=3.6),
       cast=[C('me', X(-.4, 1.0), do='bat', expr='happy'), C('toi', X(1.4, .6), face=-1, expr='surprised')], kb=K('bà cụ Tứ trao trứng', 'Tràng đỡ lấy', 'Tràng', 'chiều', 'nhạc ấm')),
  dict(say='Tôi đổ nước muối đi, pha lại. Thả trứng vào nước lã, trứng chìm nghỉm.', b3=dict(X73c), c3=goc.can(XO + 3.0, 1.0, lech=-.9, xa=2.4, l=36),
       cast=[C('thi', X(3.0, 1.0), pose='ngoi', expr='normal', act=[[1, 'dap']])], kb=K('cận thị bên chậu', 'thị khuấy', mt='chiều', am='')),
  dict(say='Thêm từng nhúm muối, khuấy, chờ. Đến khi trứng nổi lên, nhô khỏi mặt nước bằng đồng xu thì dừng.', b3=dict(X73t), c3=goc.dac_ta(XO + 4.05, 1.95, .32, 1.0, .6, 44),
       cast=[], kb=K('đặc tả quả trứng nổi', 'trứng nhô lên', mt='chiều', am='nhạc bật')),
  dict(say='Đổ thóc vào. Hạt lép, hạt lửng nổi lên. Hạt chắc nằm im dưới đáy.', b3=dict(X73t), c3=goc.c3((XO + 4.0, .5, 2.3), (XO + 4.0, 2.0, .3), (XO + 4.1, .7, 2.2), (XO + 4.0, 2.0, .3), 34, 38),
       cast=[], kb=K('góc cao nhìn xuống chậu', 'hạt tách lớp', mt='chiều', am='')),
  dict(say='Thị đếm lại: mười phần thóc, giữ được bốn phần chắc mẩy.', b3=dict(X73t), c3=goc.can(XO + 3.0, 1.0, lech=.8),
       cast=[C('thi', X(3.0, 1.0), pose='ngoi', expr='happy', act=[[0, 'gat'], [1, 'gat']])], kb=K('cận thị đếm', 'thị mỉm cười', mt='chiều', am='')),
  dict(say='Vớt thóc chắc ra, đãi ngay hai lượt nước lã cho sạch muối, kẻo muối ăn mầm.', b3=dict(X73t), c3=goc.trung(XO + 4.1, .85, lech=-.9, xa=4.6),
       cast=[C('thi', X(3.0, 1.0), pose='ngoi', do='ro', expr='normal', act=[[0, 'dap']]), C('lu', X(5.2, .7), face=-1, do='bat', expr='happy', act=[[0, 'dap']])], kb=K('thị và Lù đãi thóc', 'hai người làm nhịp', 'Lù', 'chiều', 'nước chảy')),
  dict(say='Nước muối không đổ đi, để chọn tiếp giống cho các nhà khác.', b3=dict(X73t), c3=goc.can(XO + 6.6, .7, lech=-.6, xa=2.3, l=40),
       cast=[C('bh', X(6.6, .7), face=-1, expr='happy', act=[[0, 'gat']])], kb=K('cận bà hàng nước yên tâm', 'bà gật', mt='hoàng hôn', am='')),
 ],
 [
  dict(say='Sáng hôm sau, mẹ tôi bày cách ngâm giống của các cụ ngày xưa: ba sôi hai lạnh.', b3=dict(X74), c3=goc.toan(XO - 3.0, 1.0, xa=9.5, cao=3.0, lech=2.0, day=3),
       cast=[C('me', X(-4.0, .9), pose='ngoi', expr='normal', tag=False), C('thi', X(-2.4, .8), expr='normal', tag=False), C('toi', X(-.6, .6), expr='normal', tag=False)],
       kb=K('toàn cảnh sân nhà, nồi nước trên bếp', 'mọi người quanh bếp', 'bà cụ Tứ, thị', 'sáng ngày 74', 'gà gáy')),
  dict(say='Ba gáo nước sôi, hai gáo nước lạnh, trộn lại. Nhúng tay vào thấy nóng rát mà vẫn chịu được.', b3=dict(X74), c3=goc.can(XO - 4.0, .9, lech=-.7),
       cast=[C('me', X(-4.0, .9), pose='ngoi', do='bat', expr='normal', act=[[0, 'dap'], [1, 'dap']])], kb=K('cận bà cụ Tứ pha nước', 'bà nhúng tay', mt='sáng', am='nước sôi')),
  dict(say='Ngâm như thế thì mầm bệnh bám vỏ hạt chết đi, hạt lại hút nước đều.', b3=dict(X74), c3=goc.dac_ta(XO - 4.6, 2.15, .4, 1.6, .9, 38),
       cast=[], kb=K('đặc tả nồi nước trên bếp ba hòn', 'hơi nước bốc', mt='sáng', am='lửa tí tách')),
  dict(say='Thị sợ nước nóng quá thì chín mất hạt giống.', b3=dict(X74), c3=goc.can(XO - 2.4, .8, lech=.7),
       cast=[C('thi', X(-2.4, .8), face=-1, expr='scared', act=[[0, 'lac']])], kb=K('cận thị lo', 'thị lắc đầu', mt='sáng', am='')),
  dict(say='Tôi bảo, cứ thử một nắm trước. Hỏng một nắm còn hơn hỏng cả mùa.', b3=dict(X74), c3=goc.nghieng(XO - 1.5, .7, ben=1, xa=3.6),
       cast=[C('thi', X(-2.4, .8), expr='normal'), C('toi', X(-.6, .6), face=-1, tay='chi', expr='happy', act=[[0, 'gat']])], kb=K('Tràng nói, thị nghe', 'Tràng chỉ nắm thóc', 'thị', 'sáng', '')),
  dict(say='Nắm thử ủ hai đêm trong rổ lót lá chuối. Sáng ra hạt nứt nanh trắng đều.', b3=dict(X74), c3=goc.dac_ta(XO - 5.8, 2.3, .15, 1.4, .8, 40),
       cast=[], kb=K('đặc tả rổ ủ lá chuối', 'hạt nứt nanh', mt='sáng ngày 76', am='nhạc ấm')),
  dict(say='Bấy giờ mới ngâm cả mẻ. Ngày thay nước, đêm ủ ấm bằng rơm.', b3=dict(X74), c3=goc.can(XO - .6, .6, lech=-.9, xa=2.4, l=36),
       cast=[C('toi', X(-.6, .6), expr='happy', act=[[1, 'gat']])], kb=K('cận Tràng yên tâm', 'Tràng gật', mt='sáng', am='')),
 ],
 [
  dict(say='Ông lão có hai sào ruộng trũng, bỏ hoang từ đầu nạn đói, ngay sát bãi bồi.', b3=dict(R75), c3=goc.toan(RX, 1.6, xa=9.5, cao=4.2, lech=-2.0, day=3),
       cast=[C('ong', R(-3.2, .7), expr='normal', tag=False), C('toi', R(-1.0, .5), expr='normal', tag=False), C('thi', R(1.4, .8), expr='normal', tag=False),
             C('lu', R(3.4, .6), expr='normal', tag=False)], kb=K('toàn cảnh ruộng trũng, hai thửa', 'mọi người trên bờ', 'ông lão, thị, Lù', 'ngày 75', 'gió đồng')),
  dict(say='Tôi xin ông chia làm hai thửa sát nhau.', b3=dict(R75), c3=goc.trung(RX - 2.1, .6, lech=-.8, xa=4.4),
       cast=[C('ong', R(-3.2, .7), expr='normal', act=[[0, 'gat']]), C('toi', R(-1.0, .5), face=-1, tay='chi', expr='normal')], kb=K('Tràng hỏi ông lão', 'Tràng chỉ ruộng', 'ông lão', 'ngày', '')),
  dict(say='Thửa bên trái cấy theo cách cũ của xóm. Thửa bên phải cấy theo cách mới.', b3=dict(R75), c3=goc.dac_ta(RX, 3.4, .1, 3.6, 3.0, 26),
       cast=[], kb=K('đặc tả hai thửa nước', 'bờ chia đôi', mt='ngày', am='')),
  dict(say='Hai thửa cùng đất, cùng nước, cùng công chăm. Đến mùa gặt so bông là biết.', b3=dict(R75), c3=goc.can(RX - 1.0, .5, lech=1.0),
       cast=[C('toi', R(-1.0, .5), expr='happy', act=[[0, 'gat']])], kb=K('cận Tràng giải thích', 'Tràng gật', mt='ngày', am='')),
  dict(say='Ông lão cắm hai thẻ tre đầu bờ. Một vạch là cách cũ, hai vạch là cách mới.', b3=dict(R75), c3=goc.dac_ta(RX, 1.7, .8, 2.6, .4, 34),
       cast=[], kb=K('đặc tả hai thẻ tre', 'một vạch, hai vạch', mt='ngày', am='')),
  dict(say='Luống mạ đắp ở góc ruộng, đất nhuyễn như bột, hạt gieo thưa tay.', b3=dict(R75), c3=goc.trung(RX - 8.6, .5, lech=.9, xa=4.6),
       cast=[C('thi', R(-9.4, .6), do='ro', expr='happy', act=[[0, 'dap'], [1, 'dap']]), C('lu', R(-7.6, .5), face=-1, do='cuoc', expr='happy', act=[[0, 'dap']])], kb=K('thị gieo mạ, Lù san luống', 'tay vung đều', 'Lù', 'ngày', '')),
  dict(say='Hạt đã chọn, đã ngâm, mọc đều tăm tắp. Mạ xanh mập như lá hẹ.', b3=dict(R75m), c3=goc.dac_ta(RX - 9.6, 3.6, .1, 3.0, 1.4, 32),
       cast=[], kb=K('đặc tả luống mạ xanh', 'mạ đều', mt='ngày 85', am='nhạc ấm')),
 ],
 [
  dict(say='Mười tám ngày sau, mạ đủ tuổi, cả xóm ra đồng cấy.', b3=dict(R93), c3=goc.toan(RX, 1.6, xa=9.5, cao=4.2, lech=2.0, day=3),
       cast=[C('hx', R(-2.6, 3.4), pose='cui', expr='normal', tag=False), C('bm', R(-4.0, 2.6), pose='cui', expr='normal', tag=False), C('toi', R(2.4, 3.0), pose='cui', expr='normal', tag=False),
             C('ong', R(-1.2, .6), expr='normal', tag=False), C('thi', R(3.8, .6), expr='normal', tag=False)], kb=K('toàn cảnh cấy ở hai thửa', 'người lội ruộng', 'bà hàng xóm, mẹ bé Tí, ông lão, thị', 'ngày 93', 'tiếng lội nước')),
  dict(say='Thửa cũ, các bà cấy dày như mọi năm. Mỗi khóm năm sáu dảnh, khóm nọ sát khóm kia.', b3=dict(R93), c3=goc.can(RX - 2.6, 3.4, lech=-.7),
       cast=[C('hx', R(-2.6, 3.4), pose='cui', expr='normal', act=[[0, 'dap'], [1, 'dap']])], kb=K('cận bà hàng xóm cấy dày', 'tay cấy liên hồi', mt='ngày', am='')),
  dict(say='Thửa mới, tôi căng một sợi dây, cấy thẳng hàng. Khóm cách khóm một gang rưỡi, mỗi khóm hai ba dảnh.', b3=dict(R93), c3=goc.dac_ta(RX + 2.5, 3.0, .1, 3.0, 1.4, 30),
       cast=[], kb=K('đặc tả thửa mới, dây căng, khóm thưa', 'hàng thẳng tắp', mt='ngày', am='')),
  dict(say='Bà hàng xóm kêu lên: cấy thưa thế, ruộng trống trơn, lấy đâu ra thóc.', b3=dict(R93), c3=goc.can(RX - 2.6, 3.4, lech=.8, xa=2.3, l=40),
       cast=[C('hx', R(-2.6, 3.4), face=1, expr='angry', act=[[0, 'lac']])], kb=K('cận bà hàng xóm phản đối', 'bà lắc đầu', mt='ngày', am='nhạc căng')),
  dict(say='Ông lão cũng ngần ngừ. Ông cấy dày cả đời, chưa thấy ai cấy thưa mà được mùa.', b3=dict(R93), c3=goc.can(RX - 1.2, .6, lech=-.6),
       cast=[C('ong', R(-1.2, .6), expr='sad', act=[[0, 'lac']])], kb=K('cận ông lão ngần ngừ', 'ông gãi cằm', mt='ngày', am='')),
  dict(say='Tôi bảo, cây lúa cũng như người. Đứng chen chúc thì tranh nhau ăn, tranh nhau nắng.', b3=dict(R93), c3=goc.can(RX + 2.4, 3.0, lech=.8),
       cast=[C('toi', R(2.4, 3.0), face=-1, expr='normal', act=[[0, 'gat']])], kb=K('cận Tràng đứng giữa thửa mới', 'Tràng đứng thẳng lên', mt='ngày', am='')),
  dict(say='Đứng thưa thì đẻ nhiều nhánh, gió lùa vào tận gốc, ít sâu bệnh.', b3=dict(R93), c3=goc.thap(RX + 2.4, 3.0),
       cast=[C('toi', R(2.4, 3.0), tay='chi', expr='happy', act=[[0, 'vay']])], kb=K('góc thấp Tràng giữa ruộng', 'Tràng giơ tay', mt='ngày', am='')),
  dict(say='Cấy thẳng hàng còn để người lội vào làm cỏ, bón phân, không giẫm nát lúa.', b3=dict(R93), c3=goc.nghieng(RX + 3.1, 1.8, ben=1, xa=3.8),
       cast=[C('toi', R(2.4, 3.0), expr='normal', act=[[0, 'gat']]), C('thi', R(3.8, .6), face=-1, expr='happy')], kb=K('Tràng giải thích, thị nghe', 'thị gật', 'thị', 'ngày', '')),
  dict(say='Thị cười: thì cứ để ruộng nói. Mùa gặt thửa nào hơn, cả xóm theo thửa ấy.', b3=dict(R93), c3=goc.can(RX + 3.8, .6, lech=-.7, xa=2.4, l=36),
       cast=[C('thi', R(3.8, .6), face=-1, expr='happy', act=[[0, 'gat'], [1, 'nhay']])], kb=K('cận thị cười', 'thị nhún vai', mt='ngày', am='nhạc ấm')),
 ],
 [
  dict(say='Còn dải bãi cạn bên phải không giữ được nước. Năm nào cũng cấy, năm nào cũng mất.', b3=dict(R93), c3=goc.trung(RX + 7.8, .6, lech=-.9, xa=5.0),
       cast=[C('ong', R(7.0, .6), expr='sad', act=[[0, 'lac']]), C('toi', R(8.8, .5), face=-1, expr='normal')], kb=K('Tràng và ông lão bên bãi cạn', 'ông chỉ đất khô', 'ông lão', 'chiều 93', '')),
  dict(say='Tôi bảo năm nay trồng đỗ ở đó. Rễ đỗ có những nốt nhỏ làm đất béo lên.', b3=dict(R93), c3=goc.can(RX + 8.8, .5, lech=.8),
       cast=[C('toi', R(8.8, .5), face=-1, tay='chi', expr='happy', act=[[0, 'gat']])], kb=K('cận Tràng', 'Tràng chỉ bãi', mt='chiều', am='')),
  dict(say='Vụ sau cấy lúa trên đất ấy, đỡ hẳn phân. Đổi cây mỗi vụ, đất không bạc màu.', b3=dict(R93d), c3=goc.dac_ta(RX + 9.1, 3.6, .1, 3.4, 1.7, 30),
       cast=[], kb=K('đặc tả hàng đỗ ở bãi cạn', 'đỗ lên xanh', mt='ngày 100', am='')),
  dict(say='Đỗ giống thì ông già xóm đồi gửi sang mấy bơ, trừ vào tiền rổ phiên sau.', b3=dict(R93d), c3=goc.can(RX + 7.0, .6, lech=-.6, xa=2.3, l=40),
       cast=[C('ong', R(7.0, .6), do='bat', expr='happy', act=[[0, 'gat']])], kb=K('cận ông lão cầm bát đỗ giống', 'ông cười', mt='chiều', am='')),
  dict(say='Phân thì không có tiền mua. Lù với Khoát gom tro bếp, rơm mục, phân trâu, ủ thành đống.', b3=dict(R93d), c3=goc.trung(RX - 6.6, .5, lech=.9, xa=4.6),
       cast=[C('lu', R(-7.4, .5), do='cuoc', expr='happy', act=[[0, 'dap'], [1, 'dap']]), C('kt', R(-5.8, .6), face=-1, do='ro', expr='happy', act=[[0, 'dap']])], kb=K('Lù và Khoát ủ phân', 'hai người xúc', 'Khoát', 'chiều', '')),
  dict(say='Trộn thêm bùn ao, phủ rơm kín, ủ cho hoai rồi mới bón.', b3=dict(R93d), c3=goc.can(RX - 5.8, .6, lech=.7),
       cast=[C('kt', R(-5.8, .6), face=-1, expr='happy', act=[[0, 'gat']])], kb=K('cận Khoát', 'Khoát lau mồ hôi', mt='hoàng hôn', am='')),
 ],
 [
  dict(say='Mười ngày sau, hai thửa ruộng đã khác hẳn nhau.', b3=dict(R103), c3=goc.toan(RX, 1.6, xa=9.5, cao=4.2, lech=-2.0, day=3),
       cast=[C('hx', R(-2.4, .6), expr='normal', tag=False), C('ong', R(-.8, .7), expr='normal', tag=False), C('toi', R(1.4, .5), expr='normal', tag=False)],
       kb=K('toàn cảnh hai thửa đã khác', 'mọi người ra xem', 'bà hàng xóm, ông lão', 'ngày 103', 'nhạc bật')),
  dict(say='Thửa cũ, lúa vàng vọt, ken dày, khóm nào cũng gầy.', b3=dict(R103), c3=goc.dac_ta(RX - 2.5, 3.2, .15, 2.6, 1.1, 32),
       cast=[], kb=K('đặc tả thửa cũ vàng gầy', 'lúa ken dày', mt='ngày', am='')),
  dict(say='Thửa mới, khóm nào cũng đẻ thêm nhánh, xanh đậm, xòe rộng ra.', b3=dict(R103), c3=goc.dac_ta(RX + 2.5, 3.2, .2, 2.6, 1.1, 32),
       cast=[], kb=K('đặc tả thửa mới xanh đậm', 'khóm xòe rộng', mt='ngày', am='nhạc ấm')),
  dict(say='Bà hàng xóm lội xuống đếm nhánh, rồi đứng im một lúc lâu.', b3=dict(R103), c3=goc.can(RX - 2.4, .6, lech=.7),
       cast=[C('hx', R(-2.4, .6), expr='surprised')], kb=K('cận bà hàng xóm sững sờ', 'bà im lặng', mt='ngày', am='')),
  dict(say='Ông lão bảo, vụ sau cả hai sào sẽ chọn giống bằng nước muối.', b3=dict(R103), c3=goc.nghieng(RX + .3, .6, ben=1, xa=3.6),
       cast=[C('ong', R(-.8, .7), expr='happy', act=[[0, 'gat']]), C('toi', R(1.4, .5), face=-1, expr='happy')], kb=K('ông lão nói, Tràng nghe', 'ông gật gù', 'Tràng', 'ngày', '')),
  dict(say='Ba hôm sau, trời nắng gắt. Sáng ra đồng, mặt ruộng đã cạn trơ, nứt chân chim.', b3=dict(R106), c3=goc.trung(RX + 1.4, .5, lech=-.9, xa=4.6),
       cast=[C('toi', R(1.4, .5), expr='scared')], kb=K('Tràng trước ruộng cạn', 'Tràng sững lại', mt='sáng ngày 106, nắng gắt', am='nhạc căng')),
  dict(say='Tôi lần theo bờ mương lên đầu nguồn. Lòng mương khô cong.', b3=dict(R106), c3=goc.lia(RX - 9.0, RX - 13.0, y=.6, xa=5.0),
       cast=[C('toi', R(-8.6, .6), wto=R(-13.4, .6), mv=.8, expr='scared')], kb=K('Tràng đi dọc bờ, máy lia theo', 'Tràng bước nhanh', mt='sáng', am='bước chân')),
  dict(say='Một bờ đất mới đắp chặn ngang lòng mương, ngay đầu ruộng nhà Chánh Hợi.', b3=dict(R106), c3=goc.dac_ta(RX - 16.0, 6.4, .2, 2.6, 1.2, 32),
       cast=[], kb=K('đặc tả bờ đất chặn mương', 'đất mới đắp', mt='sáng', am='nhạc bật')),
  dict(say='Quản Tuất đứng trên bờ, chắp tay sau lưng: nước này là nước ruộng ông Chánh.', b3=dict(R106), c3=goc.can(RX - 17.2, 7.0, lech=.6),
       cast=[C('tu', R(-17.2, 7.0), face=-1, expr='smug')], kb=K('cận quản Tuất', 'hắn nhếch mép', mt='sáng', am='')),
  dict(say='Ruộng thử của tôi mới cấy được hơn mười ngày. Không có nước, chỉ ba hôm nữa là mạ héo.', b3=dict(R106), c3=goc.can(RX - 13.4, .6, lech=-1.0, xa=2.4, l=34),
       cast=[C('toi', R(-13.4, .6), face=-1, expr='angry')], kb=K('cận Tràng nhìn bờ chặn', 'Tràng nắm chặt tay', mt='sáng', am='nhạc bật, CÒN TIẾP')),
 ],
]

KIEM = ['Nối móc câu tập 27: trưa 73 ông lão giữ lãi để mua thóc giống, nhưng giống để dành của xóm lép quá nửa.',
        'Giữ dữ kiện cũ: xóm ngụ cư có đèn (dây trên cọc tre, sứ cổ chai), ông lão + con trâu già, Lù và Khoát, bà hàng nước, ông già xóm đồi (mạng lưới tập 11, phiên rổ tập 27), Chánh Hợi + quản Tuất.',
        'Kỹ thuật hợp lý 1945: chọn hạt bằng nước muối, lấy quả trứng làm chuẩn độ mặn, đãi lại nước lã; ngâm nước «ba sôi hai lạnh», thử một nắm trước; cấy thưa thẳng hàng có dây căng; luân canh đỗ ở bãi cạn (nốt rễ làm đất béo); ủ phân tro bếp, rơm mục, phân trâu, bùn ao.',
        'Thất bại/sửa: nước lã không tách được hạt lửng → muối quá mặn, hạt chắc cũng nổi, phí muối → trứng làm chuẩn; nước ngâm sợ quá nóng → thử một nắm. Hai thửa đối chứng (cùng đất, cùng nước, cùng công), bà hàng xóm và ông lão nghi ngờ cấy thưa.',
        'Chi tiết nguyên tác: Tràng, bà cụ Tứ, thị, xóm ngụ cư (Vợ nhặt – Kim Lân, SGK Ngữ văn 12). Nhân vật hư cấu: Chánh Hợi (chỉ nhắc), quản Tuất, Lù, Khoát, ông lão, ông già xóm đồi, bà hàng nước, bà hàng xóm. Không bạo lực.',
        'Kiểu hình 2.5D: bối cảnh 3D mới lang1945.ruong_thu (ruộng thử x≈125: thửa A/B, thẻ tre, luống mạ, mạ dày/thưa/lớn, bãi đỗ, mương, ruộng nứt, bờ chặn) + đồ chọn/ngâm giống ở xóm (chậu nước muối, hạt nổi, quả trứng, nồi ngâm, rổ ủ lá chuối, nong giống).',
        'Móc câu tập 29 «Nước không còn là vấn đề»: nhà Chánh Hợi đắp bờ chặn mương, ruộng thử cạn, ba hôm nữa mạ héo.']
SO = ('Ngày 73–106. Trưa 73: thóc giống để dành của xóm lép kẹp, lẫn hạt cỏ (nhà nào có hạt chắc đã giã ăn); giống chợ huyện là thóc kho nhà Chánh Hợi, giá cắt cổ. '
      'Chiều 73: chậu gỗ nước giếng – hạt lép nổi nhưng còn hạt lửng; muối (bà hàng nước, nửa hũ để nấu chè) – Lù đổ quá tay, hạt chắc cũng nổi; quả trứng vịt cuối cùng của bà cụ Tứ làm chuẩn: trứng nhô khỏi mặt nước bằng đồng xu thì đủ mặn; giữ 4/10 phần thóc; đãi 2 lượt nước lã; nước muối để chọn giống nhà khác. '
      'Sáng 74: ngâm «ba sôi hai lạnh» (3 gáo sôi + 2 gáo lạnh), thử một nắm ủ 2 đêm trong rổ lót lá chuối – nứt nanh đều – rồi ngâm cả mẻ, ngày thay nước, đêm ủ rơm. '
      'Ngày 75: 2 sào ruộng trũng bỏ hoang của ông lão sát bãi bồi chia 2 thửa đối chứng (trái cách cũ – thẻ 1 vạch, phải cách mới – thẻ 2 vạch); luống mạ góc ruộng gieo thưa. Ngày 93: cấy – thửa cũ dày 5–6 dảnh/khóm, thửa mới dây căng thẳng hàng, khóm cách khóm gang rưỡi, 2–3 dảnh; bà hàng xóm + ông lão nghi ngờ. '
      'Bãi cạn bên phải trồng đỗ (giống ông già xóm đồi gửi, trừ tiền rổ phiên sau); Lù + Khoát ủ phân tro bếp, rơm mục, phân trâu, bùn ao. Ngày 103: thửa cũ vàng gầy, thửa mới đẻ nhánh xanh đậm; ông lão: vụ sau chọn giống nước muối cả 2 sào. '
      'Ngày 106: nắng gắt, ruộng cạn nứt; nhà Chánh Hợi đắp bờ chặn đầu mương, quản Tuất: «nước này là nước ruộng ông Chánh»; ba hôm nữa mạ héo (tập 29).')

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
          thumb=dict(text='Ruộng thử nghiệm', hl='thử nghiệm', sub='Xuyên không – Vợ nhặt', badge=f'TẬP {N}'),
          b3d=dict(set='xuong', xom=1, ruong=1, lens_mul=1.0 if LAND else 1.25))
os.makedirs(OUT, exist_ok=True)
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w', encoding='utf-8'), ensure_ascii=False)
if __name__ == '__main__':
    for i, s in enumerate(S):
        for q in re.split(r'(?<=[.?!…])\s+', s['say']):
            if len(q.split()) > 20: print('CÂU DÀI', i, q)
        if i and S[i - 1]['c3'] == s['c3']: print('TRÙNG GÓC', i)
    print(len(S), 'cảnh', sum(len(s['say'].split()) for s in S), 'từ')
