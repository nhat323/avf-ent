"""LIÊN THIÊN 2.5D – Vợ nhặt, Tập 27 «Một đồng vốn, mười người làm» (25/12/2026 lượt 10:23). Ý 23 trong dàn ý của chủ: nhóm góp vốn nhỏ mua nguyên liệu, mở rộng sản xuất.
Toàn bộ phóng tác. Bối cảnh 3D 'xuong' + ban_thu + den_tre + gop + pha + xom + cong + cho + VẬT MỚI lang1945.tre_von (đống tre ở bến chợ, tre/nan/rổ ở xóm, hố bùn ngâm tre).
Nối tập 26: chiều 63 lái buôn đặt 200 rổ cho chợ tỉnh, không nhà nào đủ tiền mua tre; mười nhà góp lại thì đủ.
Thất bại/sửa: mua vội 3 gánh tre non của người bán lạ → nan gãy, mất gần nửa vốn, bà hàng nước đòi rút → hai người cùng xem tre, ông già xóm đồi dạy chọn tre bánh tẻ, tre non ngâm bùn làm cột; chia khâu như xưởng.
Móc câu tập 28 «Cánh đồng thử nghiệm»: lãi để mua thóc giống, nhưng giống của xóm lép quá nửa.
python3 xk_vo_nhat_t27_3d.py <thu_muc> [landscape] -> spec.json
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'b3d'))
import goc
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
LAND = len(sys.argv) > 2 and sys.argv[2] == 'landscape'
N = 27
# CAST chép nguyên từ tập 26 (_khung_tap + lu/tho/mo/bh/bn/d1–d3/tb/kt/lb) + 'nl' (NGƯỜI BÁN TRE, mới)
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
TENTAP = 'Một đồng vốn, mười người làm'
C = lambda c, w, **k: dict(c=c, w=list(w), **k)
K = lambda hd, kt, nvp='không', mt='theo nền', am='': dict(hd=hd, kt=kt, nvp=nvp, mt=mt, am=am)
L1, R1 = (-.95, .65), (2.3, .7)
CT = [-.1, 4.6, 1.85]            # sợi tre trong chai treo giữa lán
XO = 60                          # góc xóm (lang1945.xom_dien)
X = lambda x, y: (XO + x, y)
CX = -60                         # góc chợ bãi bồi (lang1945.cho_ngheo)
M = lambda x, y: (CX + x, y)
LIT = dict(dem=1, dem_exp=-.6, dem_op=.2, am=.12, chai_treo=1, day_dien=1, may_guong=1, hop_may=1, quay_guong=1, den=CT, den_r=.9, gop=1, phen_xoa=1, chuong=1)
N63 = dict(LIT, cong=1, cong_them=1)                                   # tối 63 lán sáng đèn
B64 = dict(cho_leu=1, tre_ben=1)                                       # sáng 64 bến chợ, đống tre
X65 = dict(xom_day=1, su=1, tre_xom=1, nan=1)                          # xóm chẻ tre, vót nan
X66 = dict(X65, ngam=1)                                                # + hố bùn ngâm tre
X67 = dict(X66, ro_xep=1)                                              # + chồng rổ thành phẩm
CF = dict(cho_leu=1, cho_hang=1, cho_dau=1, cho_ro=1)                  # phiên chợ đông
TP = (-1.95, -.5)                # Lù ở lán
TEN = ['Hai trăm cái rổ (tối 63)', 'Ống vốn chung (tối 63)', 'Mua tre tận gốc (sáng 64)', 'Nan gãy (ngày 65)',
       'Người xin rút vốn (chiều 65)', 'Chọn tre, ngâm bùn (ngày 66)', 'Mỗi nhà một khâu (ngày 67–72)', 'Ngày giao rổ (sáng 73)']
P = [
 [
  dict(say='Tôi là người xuyên không vào thân anh Tràng.', b3=dict(N63), c3=goc.toan(1.0, .6, xa=9.0, cao=3.0, lech=-2.0, day=3),
       cast=[C('toi', (2.4, .3), expr='normal', tag=False), C('bm', (.2, -.2), pose='ngoi', expr='normal', tag=False), C('bh', (4.6, -.3), pose='ngoi', expr='normal', tag=False),
             C('ong', (6.0, -.1), expr='normal', tag=False)],
       kb=K('toàn cảnh lán sáng đèn, người xóm ngồi trước lán', 'Tràng đứng giữa', 'mẹ bé Tí, bà hàng nước, ông lão', 'tối ngày 63, quầng vàng', 'dế kêu')),
  dict(say='Tập trước, chợ bãi bồi đã họp được, và lái buôn đặt hai trăm cái rổ cho chợ tỉnh.', b3=dict(N63), c3=goc.trung(2.4, .3, lech=.9, xa=4.4),
       cast=[C('toi', (2.4, .3), face=-1, expr='normal', act=[[1, 'gat']])], kb=K('Tràng trước lán đêm', 'Tràng quay sang', mt='tối', am='nhạc mở')),
  dict(say='Tối ấy, những nhà đan rổ trong xóm kéo nhau đến, ngồi chật trước lán xưởng.', b3=dict(N63), c3=goc.trung(2.2, -.2, lech=-1.2, xa=7.0, l=28),
       cast=[C('bm', (.2, -.2), pose='ngoi', do='ro', expr='normal'), C('bh', (4.6, -.3), pose='ngoi', expr='normal'), C('ong', (6.0, -.1), expr='normal'),
             C('toi', (2.4, .3), expr='normal', tag=False)], kb=K('người xóm ngồi chật trước lán', 'mọi người nhìn nhau', 'mẹ bé Tí, bà hàng nước, ông lão', 'tối', 'tiếng xì xào')),
  dict(say='Mẹ bé Tí tính trên đầu ngón tay: hai trăm cái rổ cần chừng mười gánh tre.', b3=dict(N63), c3=goc.can(.2, -.2, lech=-.9, l=36),
       cast=[C('bm', (.2, -.2), pose='ngoi', do='ro', expr='normal', act=[[0, 'gat'], [1, 'gat']])], kb=K('cận mẹ bé Tí đếm ngón tay', 'chị nhẩm tính', mt='tối', am='')),
  dict(say='Tre ở chợ huyện mỗi gánh hai hào. Cả xóm lục hết ống tiền, chưa đủ một gánh.', b3=dict(N63), c3=goc.can(.2, -.2, lech=.8, xa=2.3, l=40),
       cast=[C('bm', (.2, -.2), pose='ngoi', expr='sad', act=[[0, 'lac']])], kb=K('cận mẹ bé Tí lo', 'chị lắc đầu', mt='tối', am='')),
  dict(say='Bà hàng nước bảo, hay là sang vay nhà ông Chánh.', b3=dict(N63), c3=goc.can(4.6, -.3, lech=.6, l=36),
       cast=[C('bh', (4.6, -.3), pose='ngoi', face=-1, expr='sad', act=[[0, 'gat']])], kb=K('cận bà hàng nước', 'bà ngập ngừng', mt='tối', am='')),
  dict(say='Ông lão lắc đầu ngay. Vay nhà ấy, giáp hạt mượn một thúng, mùa gặt phải trả hai.', b3=dict(N63), c3=goc.can(6.0, -.1, lech=.6),
       cast=[C('ong', (6.0, -.1), face=-1, expr='angry', act=[[0, 'lac']])], kb=K('cận ông lão gạt đi', 'ông lắc đầu', mt='tối', am='nhạc trầm')),
  dict(say='Tôi bảo, mình không vay ai cả. Mười nhà, mỗi nhà góp một ít là đủ.', b3=dict(N63), c3=goc.thap(2.4, .3),
       cast=[C('toi', (2.4, .3), tay='chi', expr='happy', act=[[1, 'vay']])], kb=K('góc thấp Tràng quyết', 'Tràng giơ tay', mt='tối', am='nhạc bật')),
  dict(say='Có tiền góp tiền, có gạo góp gạo. Không có gì thì góp công.', b3=dict(N63), c3=goc.can(2.4, .3, lech=-1.0, xa=2.4),
       cast=[C('toi', (2.4, .3), expr='happy', act=[[0, 'gat']])], kb=K('cận Tràng giải thích', 'Tràng gật', mt='tối', am='')),
 ],
 [
  dict(say='Thị mang ra một ống bương mới, khoét khe trên nắp, đặt lên chõng.', b3=dict(N63), c3=goc.can(-.95, .65, lech=-.9),
       cast=[C('thi', L1, pose='ngoi', do='ong_tre', expr='normal', act=[[0, 'dap']])], kb=K('cận thị đặt ống bương', 'thị đặt ống xuống', mt='tối', am='')),
  dict(say='Thị bảo, đây là ống vốn chung. Tiền gạo của ai bỏ vào đều có thẻ ghi.', b3=dict(N63), c3=goc.nghieng(.6, .5, ben=-1, xa=5.0),
       cast=[C('thi', L1, pose='ngoi', do='ong_tre', expr='happy', act=[[0, 'gat']]), C('toi', (2.4, .3), face=-1, expr='happy')], kb=K('thị nói, Tràng nghe', 'Tràng gật', 'Tràng', 'tối', '')),
  dict(say='Bà hàng nước góp ba hào, dành dụm từ mấy đêm bán chè khuya.', b3=dict(N63), c3=goc.can(4.6, -.3, lech=-.6, xa=2.3, l=40),
       cast=[C('bh', (4.6, -.3), pose='ngoi', face=-1, do='tien', expr='happy', act=[[0, 'dap']])], kb=K('cận bà hàng nước góp tiền', 'bà thả tiền vào ống', mt='tối', am='tiền leng keng')),
  dict(say='Mẹ bé Tí góp một bơ gạo. Bà hàng xóm trông trẻ góp nửa bơ đỗ.', b3=dict(N63), c3=goc.trung(.2, -.2, lech=.9, xa=4.4),
       cast=[C('bm', (.2, -.2), pose='ngoi', do='bat', expr='happy', act=[[0, 'dap']]), C('d3', (1.6, -.6), face=-1, do='bat', expr='happy', act=[[1, 'dap']])], kb=K('mẹ bé Tí và bà hàng xóm góp gạo, đỗ', 'hai người đổ vào thúng', 'bà hàng xóm', 'tối', 'gạo rơi')),
  dict(say='Ông lão không có tiền, xin góp con trâu già, kéo tre từ bến về xóm.', b3=dict(N63), c3=goc.can(6.0, -.1, lech=-.6, xa=2.3, l=40),
       cast=[C('ong', (6.0, -.1), face=-1, expr='happy', act=[[0, 'gat']])], kb=K('cận ông lão', 'ông vỗ ngực', mt='tối', am='')),
  dict(say='Lù với Khoát góp công chẻ tre. Một ngày công cũng tính như một hào.', b3=dict(N63), c3=goc.trung(-2.6, -.5, lech=-.8, xa=4.4),
       cast=[C('lu', (-3.3, -.5), expr='happy', act=[[0, 'gat']]), C('kt', (-1.9, -.6), face=-1, expr='happy', act=[[1, 'gat']])], kb=K('Lù và Khoát xin góp công', 'hai người cười', 'Khoát', 'tối', '')),
  dict(say='Thị khắc vào thẻ tre của từng nhà. Góp một phần, khắc một vạch.', b3=dict(N63), c3=goc.can(-.95, .65, lech=1.0, xa=2.3, l=40),
       cast=[C('thi', L1, pose='ngoi', expr='normal', act=[[0, 'dap'], [1, 'dap']])], kb=K('cận thị khắc thẻ tre', 'thị chăm chú', mt='tối', am='dao khắc')),
  dict(say='Trên bảng công trước lán, thị kẻ thêm một hàng mới: hàng vốn góp.', b3=dict(N63), c3=goc.dac_ta(4.7, 1.3, 1.25, 2.5, .3, 36),
       cast=[], kb=K('đặc tả bảng công thêm hàng vốn', 'vạch than mới', mt='tối', am='')),
  dict(say='Tôi nói rõ trước mặt mọi người: bán rổ xong, trả đủ vốn cho từng nhà trước.', b3=dict(N63), c3=goc.can(2.4, .3, lech=1.0),
       cast=[C('toi', (2.4, .3), face=-1, tay='chi', expr='normal', act=[[0, 'gat']])], kb=K('cận Tràng nói rõ', 'Tràng chỉ tay', mt='tối', am='')),
  dict(say='Lãi còn lại chia theo số vạch. Góp tiền hay góp công, ai cũng có phần.', b3=dict(N63), c3=goc.trung(3.4, .0, lech=-.9, xa=5.0),
       cast=[C('toi', (2.4, .3), face=-1, expr='happy', act=[[0, 'gat']]), C('bh', (4.6, -.3), pose='ngoi', face=-1, expr='happy', act=[[1, 'gat']], tag=False)], kb=K('Tràng nói, bà hàng nước gật', 'mọi người gật', 'bà hàng nước', 'tối', 'nhạc ấm')),
  dict(say='Đếm lại, ống vốn đủ mua sáu gánh tre. Còn thiếu bốn, nhưng đủ để bắt đầu.', b3=dict(N63), c3=goc.can(-.95, .65, lech=1.2, xa=2.5, l=36),
       cast=[C('thi', L1, pose='ngoi', do='ong_tre', expr='happy', act=[[1, 'gat']])], kb=K('cận thị ôm ống vốn', 'thị mỉm cười', mt='tối', am='')),
 ],
 [
  dict(say='Sáng ngày sáu mươi tư, ông già xóm đồi chống bè tre xuôi về bến gốc gạo.', b3=dict(B64), c3=goc.toan(CX + 3.0, 1.4, xa=10, cao=3.2, lech=-2.0, day=3),
       cast=[C('lu', M(1.0, .6), expr='normal', tag=False), C('toi', M(2.6, .5), expr='normal', tag=False), C('ld', M(4.4, .4), expr='happy', tag=False),
             C('gd', M(6.2, .6), face=-1, expr='happy', tag=False)],
       kb=K('toàn cảnh bến chợ, đống tre bên bến', 'ông già xóm đồi chỉ đống tre', 'Lù, ông lái đò, ông già xóm đồi', 'sáng ngày 64', 'sóng vỗ')),
  dict(say='Ông lái đò đã nhắn từ hôm trước. Mua thẳng ở người trồng, không qua lái buôn.', b3=dict(B64), c3=goc.can(CX + 4.4, .4, lech=-.5),
       cast=[C('ld', M(4.4, .4), expr='happy', act=[[0, 'gat']])], kb=K('cận ông lái đò', 'ông gật gù', mt='sáng', am='')),
  dict(say='Ông già bảo, tre chặt ở bụi nhà ông, mỗi gánh một hào rưỡi.', b3=dict(B64), c3=goc.can(CX + 6.2, .6, lech=.5),
       cast=[C('gd', M(6.2, .6), face=-1, tay='chi', expr='happy', act=[[0, 'gat']])], kb=K('cận ông già xóm đồi', 'ông chỉ đống tre', mt='sáng', am='')),
  dict(say='Rẻ hơn chợ huyện, nhưng ông chỉ có ba gánh.', b3=dict(B64), c3=goc.nghieng(CX + 5.0, .55, ben=1, xa=4.0),
       cast=[C('toi', M(4.0, .5), expr='normal', act=[[0, 'gat']]), C('gd', M(6.2, .6), face=-1, expr='sad', act=[[1, 'lac']])], kb=K('Tràng và ông già mặc cả', 'ông giơ ba ngón', 'ông già xóm đồi', 'sáng', '')),
  dict(say='Đang lúc ấy, một người lạ chở thêm bè tre đến, rao bán rẻ hơn nữa.', b3=dict(B64), c3=goc.lia(CX + 9.2, CX + 7.8, y=.3, xa=5.0),
       cast=[C('nl', M(9.4, .3), wto=M(8.0, .3), mv=.8, expr='happy', act=[[1, 'vay']])], kb=K('người bán tre lạ đi vào, máy lia theo', 'hắn vẫy gọi', mt='sáng', am='tiếng rao')),
  dict(say='Lù mừng quá, mua luôn ba gánh. Tre còn xanh mướt, lá chưa kịp héo.', b3=dict(B64), c3=goc.can(CX + 1.0, .6, lech=-.5),
       cast=[C('lu', M(1.0, .6), do='tien', expr='happy', act=[[0, 'nhay']])], kb=K('cận Lù trả tiền', 'Lù cười tươi', mt='sáng', am='')),
  dict(say='Sáu gánh tre chất bên bến. Ông lão dắt trâu kéo từng bó về xóm.', b3=dict(B64), c3=goc.dac_ta(CX + 7.6, 5.2, .2, 2.6, .8, 34),
       cast=[], kb=K('đặc tả đống tre bên bến', 'tre xếp lớp', mt='sáng', am='nước vỗ')),
  dict(say='Tôi gõ thử một cây của người lạ. Tiếng đục, thân nhẹ hẫng. Tôi thoáng chột dạ.', b3=dict(B64), c3=goc.can(CX + 2.6, .5, lech=-1.0, xa=2.4, l=34),
       cast=[C('toi', M(2.6, .5), expr='surprised')], kb=K('cận Tràng gõ tre', 'Tràng nhíu mày', mt='sáng', am='nhạc căng')),
 ],
 [
  dict(say='Ngày sáu mươi lăm, cả xóm ngụ cư rộn tiếng dao chẻ tre.', b3=dict(X65), c3=goc.toan(XO, 1.0, xa=10, cao=3.2, lech=-2.0, day=3),
       cast=[C('lu', X(-3.6, .6), do='bua', expr='happy', act=[[0, 'dap'], [1, 'dap']], tag=False), C('kt', X(-2.2, .4), expr='happy', act=[[1, 'dap']], tag=False),
             C('me', X(-.6, 1.0), pose='ngoi', expr='normal', tag=False), C('bm', X(2.0, 1.0), pose='ngoi', do='ro', expr='normal', tag=False), C('thi', X(.7, .7), expr='normal', tag=False)],
       kb=K('toàn cảnh xóm chẻ tre, vót nan', 'ai cũng làm', 'Lù, Khoát, bà cụ Tứ, mẹ bé Tí, thị', 'ngày 65', 'tiếng dao chẻ')),
  dict(say='Lù và Khoát chẻ cây, các bà các chị ngồi vót nan trước hiên.', b3=dict(X65), c3=goc.trung(XO - 2.9, .5, lech=-.8, xa=4.4),
       cast=[C('lu', X(-3.6, .6), do='bua', expr='happy', act=[[0, 'dap'], [1, 'dap']]), C('kt', X(-2.2, .4), face=-1, expr='happy', act=[[0, 'dap']])], kb=K('Lù và Khoát chẻ tre', 'nan bật ra', 'Khoát', 'ngày', 'dao chẻ')),
  dict(say='Nhưng tre của người lạ, nan vừa uốn vòng đã gãy rắc.', b3=dict(X65), c3=goc.can(XO + 2.0, 1.0, lech=.7, l=36),
       cast=[C('bm', X(2.0, 1.0), pose='ngoi', do='ro', expr='scared', act=[[1, 'run']])], kb=K('cận mẹ bé Tí, nan gãy', 'chị giật mình', mt='ngày', am='tiếng rắc')),
  dict(say='Gãy cây này, sang cây khác. Đến trưa, rổ nan chỉ còn một nắm vụn.', b3=dict(X65), c3=goc.dac_ta(XO + 2.2, 2.2, .05, 2.0, 1.0, 34),
       cast=[], kb=K('đặc tả nan và rổ đang đan', 'nan gãy vụn', mt='trưa 65', am='nhạc hụt')),
  dict(say='Mẹ tôi cầm một mảnh nan lên soi, bảo đây là tre non, chặt chưa đầy năm.', b3=dict(X65), c3=goc.can(XO - .6, 1.0, lech=-.6),
       cast=[C('me', X(-.6, 1.0), pose='ngoi', expr='sad', act=[[0, 'lac']])], kb=K('cận bà cụ Tứ soi nan', 'bà lắc đầu', mt='trưa', am='')),
  dict(say='Tre non ruột ướt, phơi khô thì giòn, lại dễ mọt.', b3=dict(X65), c3=goc.trung(XO + .05, .85, lech=.9, xa=4.4),
       cast=[C('me', X(-.6, 1.0), pose='ngoi', expr='sad'), C('thi', X(.7, .7), face=-1, expr='scared', act=[[0, 'gat']])], kb=K('bà cụ Tứ nói, thị nghe', 'thị lo', 'thị', 'trưa', '')),
  dict(say='Còn tre của ông già xóm đồi thì khác hẳn. Nan dẻo, uốn tròn không gãy.', b3=dict(X65), c3=goc.can(XO + .7, .7, lech=.6),
       cast=[C('thi', X(.7, .7), face=-1, do='ro', expr='happy', act=[[0, 'gat']])], kb=K('cận thị uốn nan tốt', 'thị gật', mt='trưa', am='')),
  dict(say='Ba gánh tre non, mất gần nửa ống vốn chung. Lù đứng lặng, mặt cúi gằm.', b3=dict(X65), c3=goc.can(XO - 3.6, .6, lech=-.6),
       cast=[C('lu', X(-3.6, .6), pose='cui', expr='sad')], kb=K('cận Lù cúi đầu', 'Lù đứng lặng', mt='trưa', am='nhạc trầm')),
 ],
 [
  dict(say='Chiều ấy, bà hàng nước đến tìm tôi, xin rút lại ba hào.', b3=dict(X65), c3=goc.lia(XO + 6.0, XO + 3.4, y=.6, xa=5.2),
       cast=[C('bh', X(6.4, .6), wto=X(3.6, .6), mv=.8, expr='sad'), C('toi', X(1.9, .7), face=1, expr='normal', tag=False)], kb=K('bà hàng nước đi tới, máy lia theo', 'bà dừng trước Tràng', 'Tràng', 'chiều 65', 'bước chân')),
  dict(say='Bà bảo, ba hào ấy là tiền thuốc cho đứa cháu. Mất thì bà biết lấy gì.', b3=dict(X65), c3=goc.can(XO + 3.6, .6, lech=.6),
       cast=[C('bh', X(3.6, .6), face=-1, expr='sad', act=[[0, 'lac']])], kb=K('cận bà hàng nước', 'bà rơm rớm', mt='chiều', am='')),
  dict(say='Mấy nhà khác nghe thế cũng nhìn nhau, lưỡng lự.', b3=dict(X65), c3=goc.trung(XO + .7, .85, lech=-.9, xa=4.6),
       cast=[C('me', X(-.6, 1.0), pose='ngoi', expr='sad'), C('bm', X(2.0, 1.0), pose='ngoi', face=-1, expr='scared', tag=False)], kb=K('bà cụ Tứ, mẹ bé Tí nhìn nhau', 'không ai nói', 'mẹ bé Tí', 'chiều', 'nhạc căng')),
  dict(say='Lù bước ra, nói lỗi là ở cậu. Cậu xin làm không công bù lại.', b3=dict(X65), c3=goc.can(XO - 3.6, .6, lech=.6, xa=2.3, l=40),
       cast=[C('lu', X(-3.6, .6), expr='sad', act=[[0, 'gat']])], kb=K('cận Lù nhận lỗi', 'Lù cúi đầu', mt='chiều', am='')),
  dict(say='Tôi lắc đầu. Mua phải tre non là cái giá chung của cả mười nhà.', b3=dict(X65), c3=goc.can(XO + 1.9, .7, lech=-.7),
       cast=[C('toi', X(1.9, .7), expr='normal', act=[[0, 'lac']])], kb=K('cận Tràng', 'Tràng lắc đầu', mt='chiều', am='')),
  dict(say='Ai muốn rút thì cứ rút. Sau phiên giao rổ, phần còn lại sẽ trả đủ.', b3=dict(X65), c3=goc.nghieng(XO + 2.75, .65, ben=1, xa=3.8),
       cast=[C('toi', X(1.9, .7), expr='normal', act=[[0, 'gat']]), C('bh', X(3.6, .6), face=-1, expr='surprised')], kb=K('Tràng nói, bà hàng nước nghe', 'bà sững lại', 'bà hàng nước', 'chiều', '')),
  dict(say='Nhưng ai ở lại thì từ giờ, mua tre phải có hai người cùng xem.', b3=dict(X65), c3=goc.thap(XO + 1.9, .7),
       cast=[C('toi', X(1.9, .7), tay='chi', expr='happy', act=[[0, 'vay']])], kb=K('góc thấp Tràng', 'Tràng giơ hai ngón', mt='chiều', am='nhạc bật')),
  dict(say='Bà hàng nước đứng nghĩ một lúc, rồi để ba hào lại trong ống vốn.', b3=dict(X65), c3=goc.can(XO + 3.6, .6, lech=-.6, xa=2.4, l=36),
       cast=[C('bh', X(3.6, .6), face=-1, expr='happy', act=[[1, 'gat']])], kb=K('cận bà hàng nước ở lại', 'bà mỉm cười', mt='hoàng hôn', am='nhạc ấm')),
 ],
 [
  dict(say='Sáng hôm sau, ông già xóm đồi sang tận xóm, dạy mọi người cách chọn tre.', b3=dict(X66), c3=goc.toan(XO - 2.0, 1.0, xa=10, cao=3.2, lech=2.0, day=3),
       cast=[C('gd', X(-4.0, .8), expr='happy', tag=False), C('lu', X(-5.6, .5), expr='normal', tag=False), C('ong', X(-2.4, .9), expr='normal', tag=False),
             C('me', X(-.6, 1.0), pose='ngoi', expr='normal', tag=False), C('toi', X(1.0, .6), expr='normal', tag=False)],
       kb=K('toàn cảnh xóm, hố ngâm tre, ông già xóm đồi giảng', 'mọi người vây quanh', 'ông già xóm đồi, Lù, ông lão, bà cụ Tứ', 'sáng ngày 66', 'gà gáy')),
  dict(say='Ông bảo, tre bánh tẻ chừng ba năm, vỏ có vệt rêu, gốc ngả vàng.', b3=dict(X66), c3=goc.can(XO - 4.0, .8, lech=.5),
       cast=[C('gd', X(-4.0, .8), tay='chi', expr='happy', act=[[0, 'gat']])], kb=K('cận ông già xóm đồi giảng', 'ông chỉ vỏ tre', mt='sáng', am='')),
  dict(say='Gõ vào nghe tiếng đanh, cầm thấy nặng tay. Tre non thì xanh bóng, nhẹ bẫng.', b3=dict(X66), c3=goc.trung(XO - 4.8, .65, lech=-.8, xa=4.4),
       cast=[C('lu', X(-5.6, .5), expr='surprised', act=[[0, 'gat']]), C('gd', X(-4.0, .8), face=-1, do='ong_tre', expr='happy', act=[[0, 'dap']])], kb=K('ông già gõ tre, Lù nghe', 'Lù gật lia lịa', 'Lù', 'sáng', 'tiếng gõ')),
  dict(say='Còn mấy gánh tre non, mẹ tôi bảo đừng vứt.', b3=dict(X66), c3=goc.can(XO - .6, 1.0, lech=.7, xa=2.3, l=40),
       cast=[C('me', X(-.6, 1.0), pose='ngoi', expr='normal', act=[[0, 'lac']])], kb=K('cận bà cụ Tứ', 'bà xua tay', mt='sáng', am='')),
  dict(say='Dìm xuống bùn ao một con trăng, nhựa ngọt trôi đi, mọt không ăn được nữa.', b3=dict(X66), c3=goc.dac_ta(XO - 8.6, -1.7, .1, 2.4, 1.0, 34),
       cast=[], kb=K('đặc tả hố bùn ngâm tre', 'đầu tre nhô lên', mt='sáng', am='bùn lép bép')),
  dict(say='Lù với Khoát đào hố, dìm tre xuống bùn. Sau này làm cột lều, làm vành phên.', b3=dict(X66), c3=goc.trung(XO - 8.6, -.1, lech=.9, xa=4.6),
       cast=[C('lu', X(-9.6, .0), do='cuoc', expr='happy', act=[[0, 'dap'], [1, 'dap']]), C('kt', X(-7.6, .1), face=-1, expr='happy', act=[[1, 'dap']])], kb=K('Lù và Khoát bên hố ngâm', 'hai người dìm tre', 'Khoát', 'sáng', 'bùn')),
  dict(say='Lần này tôi và ông lão cùng sang tận bụi tre xóm đồi, gõ từng cây.', b3=dict(X66), c3=goc.can(XO - 2.4, .9, lech=-.6),
       cast=[C('ong', X(-2.4, .9), expr='happy', act=[[0, 'gat']])], kb=K('cận ông lão', 'ông gật', mt='trưa 66', am='')),
  dict(say='Nửa ống vốn còn lại mua được năm gánh tre bánh tẻ, cây nào cũng đanh tiếng.', b3=dict(X66), c3=goc.can(XO + 1.0, .6, lech=1.0, xa=2.4, l=36),
       cast=[C('toi', X(1.0, .6), expr='happy', act=[[1, 'gat']])], kb=K('cận Tràng', 'Tràng yên tâm', mt='chiều', am='nhạc ấm')),
 ],
 [
  dict(say='Có tre tốt rồi, nhưng nhà nào cũng tự đan trọn một cái rổ thì vẫn chậm.', b3=dict(X67), c3=goc.trung(XO + 1.0, .6, lech=-.9, xa=4.6),
       cast=[C('toi', X(1.0, .6), expr='normal', act=[[0, 'gat']])], kb=K('Tràng nhìn xóm làm', 'Tràng suy tính', mt='ngày 67', am='')),
  dict(say='Tôi chia việc như ở xưởng xay: mỗi nhà chỉ làm một khâu.', b3=dict(X67), c3=goc.can(XO + 1.0, .6, lech=-1.0, xa=2.4, l=34),
       cast=[C('toi', X(1.0, .6), tay='chi', expr='happy', act=[[0, 'vay']])], kb=K('cận Tràng chia việc', 'Tràng chỉ tay', mt='ngày', am='')),
  dict(say='Lù với Khoát chỉ chẻ cây. Mấy ông chỉ vót nan, cho sợi nào cũng đều.', b3=dict(X67), c3=goc.trung(XO - 2.9, .5, lech=.9, xa=4.6),
       cast=[C('lu', X(-3.6, .6), do='bua', expr='happy', act=[[0, 'dap'], [1, 'dap']]), C('kt', X(-2.2, .4), face=-1, expr='happy', act=[[0, 'dap']])], kb=K('Lù và Khoát chẻ tre', 'nhịp đều', 'Khoát', 'ngày', 'dao chẻ')),
  dict(say='Các bà các chị chỉ đan lòng rổ. Mẹ tôi và ông lão nẹp vành, buộc lạt.', b3=dict(X67), c3=goc.nghieng(XO - 1.5, .9, ben=-1, xa=3.8),
       cast=[C('me', X(-.6, 1.0), pose='ngoi', do='ro', expr='happy', act=[[0, 'dap']]), C('ong', X(-2.4, .9), pose='ngoi', expr='happy', act=[[1, 'dap']])], kb=K('bà cụ Tứ và ông lão nẹp vành', 'tay thoăn thoắt', 'ông lão', 'ngày', '')),
  dict(say='Làm mãi một việc, tay quen dần. Nan vót ra đều như một.', b3=dict(X67), c3=goc.can(XO + 2.0, 1.0, lech=-.7, l=36),
       cast=[C('bm', X(2.0, 1.0), pose='ngoi', do='ro', expr='happy', act=[[0, 'dap'], [1, 'dap']])], kb=K('cận mẹ bé Tí đan nhanh', 'chị cười', mt='ngày', am='')),
  dict(say='Trước kia một người đan một cái rổ mất nửa đêm.', b3=dict(X67), c3=goc.c3((XO + 2.0, -1.0, 2.2), (XO + 2.0, 1.1, .35), (XO + 2.2, -.7, 2.1), (XO + 2.0, 1.1, .35), 34, 38),
       cast=[C('bm', X(2.0, 1.0), pose='ngoi', do='ro', expr='normal', act=[[0, 'dap']])], kb=K('góc cao nhìn tay đan', 'nan đan đều', mt='ngày', am='')),
  dict(say='Giờ mười nhà làm chung, mỗi ngày ra hơn hai chục cái.', b3=dict(X67), c3=goc.dac_ta(XO + 4.25, 2.35, .45, 2.2, .7, 34),
       cast=[], kb=K('đặc tả chồng rổ thành phẩm', 'rổ cao dần', mt='ngày 70', am='nhạc bật')),
  dict(say='Tối nào thị cũng đếm rổ, khắc thêm vạch công vào thẻ từng nhà.', b3=dict(X67), c3=goc.can(XO + .7, .7, lech=-.6, xa=2.3, l=40),
       cast=[C('thi', X(.7, .7), expr='normal', act=[[0, 'dap'], [1, 'dap']])], kb=K('cận thị khắc thẻ', 'thị chăm chú', mt='chiều', am='dao khắc')),
  dict(say='Chiều ngày bảy mươi hai, thị đếm đi đếm lại. Đủ hai trăm cái.', b3=dict(X67), c3=goc.thap(XO + .7, .7),
       cast=[C('thi', X(.7, .7), expr='happy', act=[[1, 'nhay']])], kb=K('góc thấp thị reo', 'thị nhún nhảy', mt='chiều 72', am='tiếng reo')),
 ],
 [
  dict(say='Sáng ngày bảy mươi ba, cả xóm gánh rổ ra chợ bãi bồi.', b3=dict(CF), c3=goc.toan(CX, 1.0, xa=10, cao=3.2, lech=-2.0, day=3),
       cast=[C('ong', M(-4.4, .6), expr='happy', tag=False), C('bh', M(-2.6, .8), expr='happy', tag=False), C('toi', M(-.8, .4), expr='happy', tag=False),
             C('thi', M(1.2, .9), expr='happy', tag=False), C('bm', M(3.7, .9), pose='ngoi', expr='happy', tag=False), C('lb', M(5.4, .3), face=-1, expr='normal', tag=False)],
       kb=K('toàn cảnh chợ, chồng rổ, lái buôn đến', 'cả xóm chờ', 'ông lão, bà hàng nước, thị, mẹ bé Tí, lái buôn', 'sáng ngày 73', 'chợ ồn ào')),
  dict(say='Lái buôn đếm từng chồng, gõ thử vành, uốn thử lòng rổ.', b3=dict(CF), c3=goc.can(CX + 5.4, .3, lech=.6),
       cast=[C('lb', M(5.4, .3), face=-1, do='ro', expr='normal', act=[[0, 'dap'], [1, 'dap']])], kb=K('cận lái buôn thử rổ', 'hắn uốn lòng rổ', mt='sáng', am='')),
  dict(say='Hắn gật gù, trả đủ tiền như đã hẹn, còn đặt thêm cho phiên sau.', b3=dict(CF), c3=goc.nghieng(CX + 4.5, .6, ben=1, xa=3.8),
       cast=[C('bm', M(3.7, .9), pose='ngoi', expr='happy', act=[[1, 'gat']]), C('lb', M(5.4, .3), face=-1, do='tien', expr='happy', act=[[0, 'gat']])], kb=K('lái buôn trả tiền, mẹ bé Tí nhận', 'chị cười', 'mẹ bé Tí', 'sáng', 'tiền leng keng')),
  dict(say='Thị mở ống vốn ngay giữa chợ. Trả đủ vốn từng nhà trước, rồi chia lãi theo vạch.', b3=dict(CF), c3=goc.trung(CX + .3, .85, lech=-.9, xa=4.6),
       cast=[C('thi', M(1.2, .9), do='ong_tre', expr='happy', act=[[0, 'dap']]), C('bh', M(-.4, .8), face=-1, expr='happy', tag=False)], kb=K('thị chia tiền ở cột đấu', 'mọi người vây quanh', 'bà hàng nước', 'sáng', '')),
  dict(say='Bà hàng nước nhận lại ba hào, thêm hai hào lãi. Bà cười, bảo phiên sau góp gấp đôi.', b3=dict(CF), c3=goc.can(CX - .4, .8, lech=-.6),
       cast=[C('bh', M(-.4, .8), do='tien', expr='happy', act=[[0, 'gat'], [1, 'nhay']])], kb=K('cận bà hàng nước nhận lãi', 'bà cười', mt='sáng', am='nhạc ấm')),
  dict(say='Ông lão giữ phần lãi của mình, bảo để mua thóc giống cho vụ tới.', b3=dict(CF), c3=goc.can(CX - 4.4, .6, lech=.5),
       cast=[C('ong', M(-4.4, .6), expr='happy', act=[[0, 'gat']])], kb=K('cận ông lão', 'ông gói tiền', mt='trưa', am='')),
  dict(say='Rồi ông mở túi thóc giống để dành của xóm. Tôi bốc một nắm, thổi nhẹ.', b3=dict(CF), c3=goc.nghieng(CX - 3.5, .55, ben=1, xa=3.6),
       cast=[C('ong', M(-4.4, .6), do='thung', expr='normal'), C('toi', M(-2.6, .5), face=-1, expr='normal', act=[[1, 'gat']])], kb=K('ông lão mở túi giống, Tràng bốc', 'Tràng thổi hạt', 'ông lão', 'trưa', 'gió')),
  dict(say='Quá nửa là hạt lép. Có rổ để bán rồi, nhưng ruộng xóm vẫn chưa có giống tốt.', b3=dict(CF), c3=goc.can(CX - 2.6, .5, lech=-1.0, xa=2.4, l=34),
       cast=[C('toi', M(-2.6, .5), face=-1, expr='surprised')], kb=K('cận Tràng nhìn hạt lép', 'Tràng sững lại', mt='trưa', am='nhạc bật, CÒN TIẾP')),
 ],
]

KIEM = ['Nối móc câu tập 26: chiều 63 lái buôn đặt 200 rổ cho chợ tỉnh (hẹn 10 ngày), không nhà nào đủ tiền mua tre; Tràng: mười nhà góp lại thì đủ.',
        'Giữ dữ kiện cũ: lán sáng đèn chai, bảng công trước lán (thêm hàng vốn góp), thẻ tre khắc vạch của thị, chợ bãi bồi đất công + cột đấu chung, Lù và Khoát làm ở xưởng, ông già xóm đồi (mạng lưới tập 11).',
        'Kinh tế hợp lý: không vay nặng lãi nhà Chánh Hợi (giáp hạt 1 thúng trả 2); ống vốn chung, góp tiền/gạo/công đều tính phần, khắc thẻ; trả đủ vốn trước, lãi chia theo vạch; ai muốn rút được trả sau phiên giao.',
        'Thất bại/sửa: mua vội 3 gánh tre non của người bán lạ → nan gãy, mất gần nửa vốn → hai người cùng xem tre; chọn tre bánh tẻ (vỏ rêu, gốc vàng, tiếng đanh, nặng tay); tre non ngâm bùn ao chống mọt làm cột lều; chia khâu (chẻ – vót – đan lòng – nẹp vành) tăng lên hơn 20 rổ/ngày.',
        'Chi tiết nguyên tác: Tràng, bà cụ Tứ, thị, xóm ngụ cư (Vợ nhặt – Kim Lân, SGK Ngữ văn 12). Nhân vật hư cấu: Chánh Hợi (chỉ nhắc), Lù, Khoát, ông lão, ông lái đò, ông già xóm đồi, bà hàng nước, lái buôn, người bán tre lạ. Không bạo lực.',
        'Kiểu hình 2.5D: vật 3D mới lang1945.tre_von (đống tre ở bến chợ, đống tre + nan + rổ đang đan + chồng rổ ở xóm, hố bùn ngâm tre).',
        'Móc câu tập 28 «Cánh đồng thử nghiệm»: ông lão giữ lãi mua thóc giống, nhưng giống để dành của xóm lép quá nửa.']
SO = ('Ngày 63–73. Tối 63: tre chợ huyện 2 hào/gánh, cần ~10 gánh; không vay nhà Chánh Hợi (giáp hạt 1 thúng, gặt trả 2). ỐNG VỐN CHUNG (ống bương khoét khe, thị giữ): bà hàng nước 3 hào, mẹ bé Tí 1 bơ gạo, bà hàng xóm nửa bơ đỗ, ông lão góp trâu kéo tre, Lù + Khoát góp công (1 ngày công = 1 hào = 1 phần); thẻ tre khắc vạch; bảng công thêm hàng vốn; luật: trả đủ vốn trước, lãi chia theo vạch. Đủ 6 gánh. '
      'Sáng 64: ông già xóm đồi chống bè tre về bến gốc gạo, 1 hào rưỡi/gánh, chỉ 3 gánh; người bán tre lạ (cast nl) bán rẻ hơn, Lù mua vội 3 gánh. Ngày 65: tre lạ là tre non (chặt chưa đầy năm) – nan gãy, mất gần nửa vốn. Chiều 65: bà hàng nước xin rút 3 hào (tiền thuốc cho cháu), Lù nhận lỗi; Tràng: ai rút được trả sau phiên giao, ai ở lại thì mua tre phải 2 người cùng xem – bà để tiền lại. '
      'Ngày 66: ông già xóm đồi dạy chọn tre bánh tẻ (~3 năm, vỏ vệt rêu, gốc ngả vàng, gõ đanh, nặng tay); tre non dìm hố bùn trước nhà 1 ở xóm (một con trăng, chống mọt) để làm cột lều, vành phên; Tràng + ông lão mua 5 gánh bánh tẻ. '
      'Ngày 67–72: chia khâu – Lù/Khoát chẻ, mấy ông vót nan, các bà các chị đan lòng, bà cụ Tứ + ông lão nẹp vành buộc lạt; >20 rổ/ngày; chiều 72 đủ 200. Sáng 73: lái buôn trả đủ, đặt thêm phiên sau; thị mở ống vốn giữa chợ trả vốn rồi chia lãi (bà hàng nước nhận 3 hào + 2 hào lãi). Móc: ông lão giữ lãi mua thóc giống, giống để dành của xóm lép quá nửa (tập 28).')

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
          thumb=dict(text='Mười nhà góp vốn', hl='góp vốn', sub='Xuyên không – Vợ nhặt', badge=f'TẬP {N}'),
          b3d=dict(set='xuong', ban_thu=1, den_tre=1, gop=1, pha=1, xom=1, cong=1, cho=1, von=1, lens_mul=1.0 if LAND else 1.25))
os.makedirs(OUT, exist_ok=True)
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w', encoding='utf-8'), ensure_ascii=False)
if __name__ == '__main__':
    for i, s in enumerate(S):
        for q in re.split(r'(?<=[.?!…])\s+', s['say']):
            if len(q.split()) > 20: print('CÂU DÀI', i, q)
        if i and S[i - 1]['c3'] == s['c3']: print('TRÙNG GÓC', i)
    print(len(S), 'cảnh', sum(len(s['say'].split()) for s in S), 'từ')
