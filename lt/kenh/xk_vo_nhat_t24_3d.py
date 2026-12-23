"""LIÊN THIÊN 2.5D – Vợ nhặt, Tập 24 «Đêm đầu tiên có điện» (24/12/2026 lượt 00:23). Ý 20 trong dàn ý của chủ: thắp sáng xưởng và vài nhà; tin đồn lan sang làng bên.
Toàn bộ phóng tác. Bối cảnh 3D 'xuong' + ban_thu + den_tre + gop + pha + XÓM MỚI (lang1945.xom_dien, dựng ở x≈60: 3 nhà tranh có đèn chai, cọc tre, dây, cổ chai làm sứ).
Nối tập 23: khuya 53, đèn lán sáng lại; mười cái chai làng góp sẽ thắp sáng mấy nóc nhà đầu tiên.
Thất bại/sửa: 10 chai chỉ 6 dùng được (3 nứt khi trát sáp nóng, 1 sợi gãy); lần 1 một máy phát nuôi 4 đèn → đỏ quạch → bánh gỗ to gấp đôi trên trục guồng
  (nam châm quay nhanh hơn), kè dồn nước, quấn thêm cuộn dây thứ hai; lần 2 sương làm ướt cọc tre, dây võng chạm cọc → rò điện, đèn nhà bà hàng nước tắt
  → cổ chai nứt úp đầu cọc làm sứ cách điện, căng dây.
Móc câu tập 25 «Không còn làm thuê»: trai làng bên xin vào xưởng làm thuê; Tràng không muốn ai ở đây phải làm thuê nữa.
python3 xk_vo_nhat_t24_3d.py <thu_muc> [landscape] -> spec.json
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'b3d'))
import goc
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
LAND = len(sys.argv) > 2 and sys.argv[2] == 'landscape'
N = 24
# CAST chép nguyên từ tập 23 (_khung_tap + lu/tho/mo/bh/bn/d1–d3)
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
NAMES = NAMES + ['Thọ']
TENTAP = 'Đêm đầu tiên có điện'
C = lambda c, w, **k: dict(c=c, w=list(w), **k)
K = lambda hd, kt, nvp='không', mt='theo nền', am='': dict(hd=hd, kt=kt, nvp=nvp, mt=mt, am=am)
TB = (.6, .9)                    # bàn thử
L1, R1 = (-.95, .65), (2.3, .7)
CT = [-.1, 4.6, 1.85]            # sợi tre trong chai treo giữa lán
XO = 60                          # góc xóm (lang1945.xom_dien)
X = lambda x, y: (XO + x, y)
LX = [None, (54.9, 2.5), (60.9, 2.8), (66.9, 2.5)]          # đèn chai hiên 3 nhà (x, y), sợi z 1.55
DN = lambda *ii, r=.4: [[LX[i][0], LX[i][1], 1.55, r] for i in ii]
NIGHT = dict(dem=1, dem_exp=-1.0, dem_op=.32, am=0)
LIT = dict(dem=1, dem_exp=-.6, dem_op=.2, am=.12, chai_treo=1, day_dien=1, may_guong=1, hop_may=1, quay_guong=1, den=CT, den_r=.9, gop=1, phen_xoa=1, chuong=1)
D54 = dict(chai_treo=1, day_dien=1, may_guong=1, hop_may=1, gop=1, phen_xoa=1, chuong=1, quay_guong=1)     # ngày ở lán
XD = dict(xom_day=1)                                                                                       # xóm ban ngày, đã chăng dây
XN = dict(dem=1, dem_exp=-.95, dem_op=.3, am=.04, xom_day=1)                                               # xóm đêm
XM = dict(XN, xd=[1, 2, 3], dens=DN(1, 2, 3, r=.3), den_mo=1)                                              # lần 1: đỏ quạch
XL = dict(XN, dem_exp=-.75, dem_op=.24, am=.1, xd=[1, 2, 3], dens=DN(1, 2, 3))                             # sáng vàng
XR = dict(XL, xd=[1, 2], dens=DN(1, 2), xom_ro=1)                                                          # nhà 3 tắt, dây chạm cọc ướt
XS = dict(XL, su=1)                                                                                        # đã có sứ cổ chai
DTA = lambda dx=0, dy=0, z=.82, xa=.75, cao=.45, l=40: goc.dac_ta(TB[0] + dx, TB[1] + dy, z, xa, cao, l)
TEN = ['Mười cái chai (lán xưởng, sáng ngày 54)', 'Kéo dây lên xóm (ngày 54)', 'Ngọn đèn đỏ quạch (xóm, tối 54)',
       'Cho nam châm quay nhanh hơn (guồng, ngày 55)', 'Lần thứ hai (xóm, tối 55)', 'Cổ chai làm sứ (đêm 55)',
       'Đêm đầu tiên có điện (xóm, đêm 55)', 'Tin đồn sang làng bên (bãi bồi, ngày 56)']
P = [
 [
  dict(say='Tôi là người xuyên không vào thân anh Tràng.', b3=dict(D54), c3=goc.toan(1.2, 1.0, xa=9.5, cao=3.2, lech=-2.0, day=3.5),
       cast=[C('toi', (3.0, .5), expr='happy', act=[[0, 'gat']])], kb=K('Tràng đứng trước lán xưởng', 'Tràng nhìn chõng chai', mt='sáng sớm', am='guồng kẽo kẹt, nước chảy')),
  dict(say='Tập trước, kẻ lạ đêm đến phá máy phát. Cả xóm cùng sửa, đèn trong lán sáng lại.', b3=dict(D54), c3=goc.trung(3.0, .5, lech=-.9, xa=4.4),
       cast=[C('toi', (3.0, .5), expr='normal', act=[[1, 'gat']])], kb=K('Tràng trước lán', 'Tràng quay vào', mt='sáng', am='nhạc mở')),
  dict(say='Sáng ngày năm mươi tư, tôi bày mười cái chai làng góp lên bàn thử.', b3=dict(D54), c3=goc.nghieng(2.6, .5, ben=1, xa=3.6),
       cast=[C('toi', (3.2, .5), tay='chi', expr='happy', act=[[0, 'dap']])], kb=K('Tràng bày chai', 'Tràng chỉ vào hàng chai', mt='sáng', am='leng keng thuỷ tinh')),
  dict(say='Chai xanh, chai nâu, có cái còn dính mảnh nhãn rượu Tây đã bạc màu.', b3=dict(D54), c3=goc.dac_ta(2.5, 1.25, .5, 1.7, .7, 34),
       cast=[], kb=K('đặc tả mười cái chai trên chõng', 'chai lấp lánh nắng', mt='sáng', am='')),
  dict(say='Bác Thọ hầm sợi tre trong ba ống sắt trên lò, suốt từ đêm qua.', b3=dict(D54, ong=1), c3=goc.trung(-2.4, 3.2, lech=2.3, xa=4.2),
       cast=[C('tho', (-2.75, 3.55), do='kim', expr='normal', act=[[0, 'dap']])], kb=K('bác Thọ gắp ống sắt hầm than trên lò', 'bác lau mồ hôi', mt='sáng', am='lò phì phò')),
  dict(say='Thị và các chị cắm sợi tre, trát sáp ong, đốt bấc cho ăn hết hơi rồi mới đậy nút.', b3=dict(D54, chai=1), c3=goc.trung(.6, .8, lech=-.8, xa=4.4),
       cast=[C('thi', L1, expr='normal', act=[[0, 'dap']]), C('bm', R1, face=-1, expr='normal', act=[[1, 'dap']])], kb=K('thị và mẹ bé Tí làm đèn bên bàn thử', 'đậy nút chai', 'mẹ bé Tí', 'sáng', '')),
  dict(say='Mười cái chai, làm xong chỉ còn sáu cái dùng được.', b3=dict(D54, chai=1), c3=DTA(.35, .02, z=.92, xa=.8, cao=.3, l=40),
       cast=[], kb=K('đặc tả chai đèn trên bàn', 'sợi tre đen trong chai', mt='sáng', am='')),
  dict(say='Ba cái nứt khi trát sáp nóng. Một sợi tre gãy ngay lúc cắm vào.', b3=dict(D54, chai=1), c3=goc.can(-.95, .65, lech=-.5),
       cast=[C('thi', L1, expr='sad', act=[[0, 'lac']])], kb=K('cận thị tiếc chai nứt', 'thị lắc đầu', mt='sáng', am='')),
  dict(say='Tôi không vứt ba cái chai nứt. Tôi bảo thị cất đi, rồi sẽ có lúc dùng đến.', b3=dict(D54, chai=1), c3=goc.can(2.3, .7, lech=.5),
       cast=[C('toi', R1, face=-1, expr='happy', act=[[1, 'gat']])], kb=K('cận Tràng dặn thị', 'Tràng gật', mt='sáng', am='')),
 ],
 [
  dict(say='Từ lán lên xóm ngụ cư, đường dài chừng ba trăm bước chân.', b3=dict(XD), c3=goc.toan(XO, 1.0, xa=10, cao=3.2, lech=-2.0, day=3),
       cast=[C('toi', X(-1.5, .6), expr='normal', act=[[0, 'gat']]), C('lu', X(1.5, .8), expr='happy')], kb=K('toàn cảnh xóm ngụ cư ban ngày, cọc tre dọc đường', 'Tràng nhìn dọc đường dây', 'Lù', 'trưa', 'gà gáy xa')),
  dict(say='Điện phải có đường đi và đường về, nên phải chăng hai sợi dây song song.', b3=dict(XD), c3=goc.can(XO - 1.5, .6, lech=-.5),
       cast=[C('toi', X(-1.5, .6), tay='chi', expr='normal', act=[[0, 'gat']])], kb=K('cận Tràng giảng', 'Tràng chỉ lên dây', mt='trưa', am='')),
  dict(say='Bác Thọ đã kéo sẵn dây từ chỗ đồng làng góp, cuộn thành hai cuộn to.', b3=dict(D54), c3=goc.trung(-1.9, 3.4, lech=1.6, xa=4.2),
       cast=[C('tho', (-2.75, 3.55), do='kim', expr='happy', act=[[0, 'dap']]), C('lu', (-1.0, 3.6), expr='happy', act=[[1, 'gat']])], kb=K('bác Thọ trao cuộn dây đồng', 'Lù đỡ cuộn dây', 'Lù', 'sáng', 'búa gõ')),
  dict(say='Dân xóm vác cọc tre đến, đào hố, đóng cọc dọc con đường.', b3=dict(XD), c3=goc.toan(XO + 1.0, .8, xa=9, cao=3.0, lech=1.8, day=2.5),
       cast=[C('d1', X(-3.6, .9), expr='happy', act=[[0, 'dap']], tag=False), C('xt', X(-.4, .7), expr='normal', act=[[1, 'dap']], tag=False),
             C('d2', X(2.4, .9), expr='happy', act=[[0, 'dap']], tag=False), C('toi', X(5.0, .7), expr='normal', tag=False)], kb=K('toàn cảnh dân xóm đóng cọc', 'cọc dựng thẳng hàng', 'dân làng, người xóm trên', 'trưa', 'tiếng vồ')),
  dict(say='Lù trèo lên từng cọc, buộc dây cao quá đầu người, để trâu bò đi qua không vướng.', b3=dict(XD), c3=goc.thap(XO - 2.6, 1.3),
       cast=[C('lu', X(-2.6, 1.3), tay='chi', expr='happy', act=[[0, 'dap'], [1, 'dap']])], kb=K('góc thấp Lù buộc dây trên cọc', 'dây căng', mt='trưa', am='')),
  dict(say='Bé Tí giơ tay định sờ vào dây. Tôi gạt tay con bé ra.', b3=dict(XD), c3=goc.trung(XO + 2.4, .9, lech=.8, xa=4.0),
       cast=[C('be', X(3.0, 1.1), s=.75, tay='chi', expr='happy'), C('toi', X(1.6, .8), tay='chi', expr='scared', act=[[1, 'lac']])], kb=K('bé Tí với tay lên dây, Tràng gạt ra', 'bé rụt tay', 'bé Tí', 'chiều', '')),
  dict(say='Tôi dặn cả xóm, dây này không ai được sờ, kể cả lúc chưa có đèn.', b3=dict(XD), c3=goc.can(XO + 1.6, .8, lech=-.5),
       cast=[C('toi', X(1.6, .8), expr='angry', act=[[0, 'lac']])], kb=K('cận Tràng nghiêm giọng', 'Tràng lắc đầu', mt='chiều', am='')),
  dict(say='Mẹ bé Tí nghe thế, kéo con vào lòng, cốc nhẹ vào trán nó.', b3=dict(XD), c3=goc.nghieng(XO + 3.6, 1.0, ben=1, xa=3.4),
       cast=[C('bm', X(4.3, 1.0), face=-1, expr='angry', act=[[0, 'dap']]), C('be', X(3.0, 1.1), s=.75, expr='sad')], kb=K('mẹ bé Tí kéo con lại', 'bé Tí xoa trán', 'bé Tí', 'chiều', '')),
 ],
 [
  dict(say='Tối ngày năm mươi tư, cả xóm đứng chờ trước ba nóc nhà.', b3=dict(XN), c3=goc.toan(XO, .9, xa=10, cao=3.0, lech=-2.0, day=3),
       cast=[C('me', X(-6.8, .9), expr='normal', tag=False), C('thi', X(-4.4, .6), expr='normal', tag=False), C('bm', X(-1.4, .8), expr='normal', tag=False),
             C('be', X(-.2, .5), s=.75, expr='happy', tag=False), C('d1', X(2.2, .7), expr='normal', tag=False), C('bh', X(4.8, .9), expr='normal', tag=False)],
       kb=K('toàn cảnh xóm tối, dân đứng chờ', 'mọi người ngóng lên hiên', 'bà cụ Tứ, thị, mẹ bé Tí, bé Tí, dân làng, bà hàng nước', 'tối, trời xanh sẫm', 'dế kêu')),
  dict(say='Dưới bãi, Lù rút cái chèn gỗ khỏi guồng.', b3=dict(LIT, quay_guong=0, den=0), c3=goc.trung(6.4, 3.3, lech=.6, xa=4.4),
       cast=[C('lu', (5.4, 3.3), pose='cui', px=[[0, 'cui']], expr='happy', act=[[0, 'dap']])], kb=K('Lù rút chèn guồng', 'guồng quay', mt='tối', am='nước ào')),
  dict(say='Ba cái chai trên hiên đỏ lên. Nhưng chỉ đỏ quạch, như hòn than sắp tàn.', b3=dict(XM, dens=DN(2, r=.25)), c3=goc.dac_ta(LX[2][0], LX[2][1], 1.55, 1.7, .15, 36),
       cast=[], kb=K('đặc tả đèn chai hiên đỏ quạch', 'sợi tre đỏ yếu', mt='tối', am='nhạc hụt')),
  dict(say='Trong lán, ngọn đèn chai cũng tối hẳn đi.', b3=dict(LIT, den=0, dens=[CT + [.3]], den_mo=1, am=.04), c3=goc.dac_ta(CT[0], CT[1], 1.85, 2.0, 0, 34),
       cast=[], kb=K('đặc tả chai treo trong lán tối đi', 'đèn yếu', mt='tối', am='')),
  dict(say='Bà hàng nước chép miệng, bảo thế này thì đèn dầu còn sáng hơn.', b3=dict(XM), c3=goc.can(XO + 4.8, .9, lech=.4),
       cast=[C('bh', X(4.8, .9), expr='sad', act=[[0, 'lac']])], kb=K('cận bà hàng nước chép miệng', 'bà lắc đầu', mt='tối, ánh đỏ yếu', am='')),
  dict(say='Có tiếng cười khẽ. Mấy người lục tục quay về.', b3=dict(XM), c3=goc.lia(XO + 1.0, XO + 4.0, y=.6, xa=5.0),
       cast=[C('d1', X(1.0, .6), wto=X(4.6, .4), mv=.8, expr='normal'), C('d2', X(2.4, .9), wto=X(6.0, .7), mv=.8, expr='happy', tag=False)], kb=K('dân làng bỏ về, máy lia theo', 'bóng người khuất', 'dân làng', 'tối', 'tiếng cười khẽ, bước chân')),
  dict(say='Tôi đứng dưới hiên, nhìn ngọn đèn đỏ quạch, nghĩ mãi.', b3=dict(XM), c3=goc.can(XO - 1.0, 1.0, lech=-.6),
       cast=[C('toi', X(-1.0, 1.0), expr='sad', act=[[1, 'lac']])], kb=K('cận Tràng trầm ngâm', 'Tràng nhìn lên đèn', mt='tối', am='nhạc trầm')),
  dict(say='Thị đứng cạnh, khẽ bảo, đèn đỏ thì vẫn hơn tối om như mọi năm.', b3=dict(XM), c3=goc.nghieng(XO - 1.7, 1.0, ben=-1, xa=3.4),
       cast=[C('thi', X(-2.4, 1.0), expr='happy', act=[[0, 'gat']]), C('toi', X(-1.0, 1.0), face=-1, expr='sad')], kb=K('thị an ủi Tràng', 'Tràng nhìn thị', 'Tràng', 'tối', ''),),
 ],
 [
  dict(say='Sáng ngày năm mươi lăm, tôi ngồi bên guồng, giảng cho bác Thọ và Lù.', b3=dict(D54), c3=goc.trung(5.6, 2.6, lech=-.9, xa=4.6),
       cast=[C('toi', (4.6, 2.6), pose='ngoi', expr='normal', act=[[0, 'gat']]), C('tho', (6.0, 2.3), face=-1, expr='normal'), C('lu', (7.4, 2.6), face=-1, expr='normal')],
       kb=K('Tràng ngồi bên guồng giảng', 'bác Thọ, Lù nghe', 'bác Thọ, Lù', 'sáng', 'nước chảy')),
  dict(say='Một máy phát nhỏ mà nuôi bốn ngọn đèn, chia nhau thì ngọn nào cũng yếu.', b3=dict(D54), c3=goc.can(4.6, 2.6, lech=-.5),
       cast=[C('toi', (4.6, 2.6), pose='ngoi', tay='chi', expr='normal', act=[[1, 'gat']])], kb=K('cận Tràng giảng', 'Tràng xoè bốn ngón tay', mt='sáng', am='')),
  dict(say='Nước sông thì thừa sức. Chỉ có thỏi nam châm quay chậm quá.', b3=dict(D54), c3=goc.can(6.0, 2.3, lech=.5),
       cast=[C('tho', (6.0, 2.3), face=-1, expr='surprised', act=[[0, 'gat']])], kb=K('cận bác Thọ nghe ra', 'bác gật gù', mt='sáng', am='')),
  dict(say='Nam châm lướt qua cuộn dây càng nhanh, điện sinh ra càng mạnh.', b3=dict(D54), c3=goc.dac_ta(6.0, 4.75, 1.0, 1.7, .5, 36),
       cast=[], kb=K('đặc tả hộp máy phát', 'dây mây chạy', mt='sáng', am='máy vù vù')),
  dict(say='Bác Thọ đẽo một bánh gỗ mới, to gấp đôi bánh cũ, lắp lên đầu trục guồng.', b3=dict(D54), c3=goc.trung(7.0, 3.6, lech=-1.0, xa=4.8),
       cast=[C('tho', (6.6, 3.4), do='bua', expr='normal', act=[[0, 'dap'], [1, 'dap']]), C('lu', (8.2, 3.2), expr='happy')], kb=K('bác Thọ lắp bánh gỗ to lên trục guồng', 'bánh gỗ ăn khớp', 'Lù', 'sáng', 'tiếng búa')),
  dict(say='Bánh to quay một vòng, thỏi nam châm trong hộp phải quay mười mấy vòng.', b3=dict(D54), c3=goc.dac_ta(7.6, 4.55, 1.7, 2.4, .2, 30),
       cast=[], kb=K('đặc tả bánh gỗ to trên trục guồng', 'bánh quay, dây mây chạy', mt='sáng', am='kẽo kẹt')),
  dict(say='Lù đóng thêm cọc kè, dồn nước chảy xiết hơn vào cánh guồng.', b3=dict(D54), c3=goc.lia(5.0, 7.0, y=3.4, xa=4.6),
       cast=[C('lu', (5.0, 3.4), wto=(7.0, 3.5), mv=.7, do='bua', expr='happy', act=[[1, 'dap']])], kb=K('Lù đóng cọc kè bên bờ lạch, máy lia theo', 'nước dồn vào guồng', mt='trưa', am='nước ào')),
  dict(say='Thị quấn thêm một cuộn dây thứ hai, đặt đối diện cuộn cũ.', b3=dict(D54, cuon=1, may=1), c3=goc.can(-.95, .65, lech=.5),
       cast=[C('thi', L1, expr='happy', act=[[0, 'dap']])], kb=K('cận thị quấn cuộn dây mới', 'thị thắt nút chỉ', mt='trưa', am='')),
  dict(say='Chiều ấy, máy phát trong hộp kêu vù vù, cao giọng hẳn lên.', b3=dict(D54), c3=goc.dac_ta(6.0, 4.75, 1.0, 1.4, .6, 40),
       cast=[], kb=K('đặc tả hộp máy phát quay nhanh', 'máy rung', mt='chiều', am='vù vù cao giọng')),
 ],
 [
  dict(say='Tối ngày năm mươi lăm, ba ngọn đèn trong xóm sáng vàng lên.', b3=dict(XL), c3=goc.toan(XO, .9, xa=10, cao=3.0, lech=2.0, day=3),
       cast=[C('thi', X(-4.4, .6), expr='happy', tag=False), C('bm', X(-1.4, .8), expr='happy', tag=False), C('d1', X(2.2, .7), expr='surprised', tag=False),
             C('bh', X(4.8, .9), expr='happy', tag=False), C('me', X(-6.8, .9), expr='happy', tag=False)], kb=K('toàn cảnh ba đèn xóm sáng vàng', 'mọi người ngửa nhìn', 'thị, mẹ bé Tí, dân làng, bà hàng nước, bà cụ Tứ', 'tối, quầng vàng', 'nhạc bật')),
  dict(say='Cả xóm ồ lên. Bé Tí nhảy cẫng dưới hiên nhà mình.', b3=dict(XL), c3=goc.can(XO - .6, 1.0, lech=-.6, xa=2.4),
       cast=[C('be', X(-.6, 1.0), s=.75, expr='happy', act=[[0, 'nhay'], [1, 'nhay']])], kb=K('cận bé Tí nhảy cẫng', 'bé vỗ tay', mt='tối, ánh vàng', am='tiếng reo')),
  dict(say='Được một lúc, ngọn đèn nhà bà hàng nước chập chờn, rồi tắt hẳn.', b3=dict(XR, xom_ro=0), c3=goc.dac_ta(LX[3][0], LX[3][1], 1.55, 1.7, .15, 36),
       cast=[], kb=K('đặc tả đèn nhà bà hàng nước tắt', 'sợi tre đen lại', mt='tối', am='nhạc hụt')),
  dict(say='Bà hàng nước đứng lặng dưới hiên tối, tay vẫn cầm cái ấm.', b3=dict(XR), c3=goc.can(XO + 5.4, 1.0, lech=-.5),
       cast=[C('bh', X(5.4, 1.0), expr='sad')], kb=K('cận bà hàng nước đứng lặng', 'bà cúi đầu', mt='tối', am='')),
  dict(say='Tôi cầm đuốc lần theo dây, đến cái cọc tre thứ ba thì dừng lại.', b3=dict(XR), c3=goc.lia(XO + .4, XO + 3.4, y=1.0, xa=4.8),
       cast=[C('toi', X(.4, 1.0), wto=X(3.8, 1.1), mv=.7, do='duoc', expr='normal')], kb=K('Tràng cầm đuốc lần theo dây, máy lia theo', 'Tràng dừng ở cọc', mt='tối', am='bước chân')),
  dict(say='Sương đêm xuống, thân cọc ướt đẫm. Sợi dây võng xuống, chạm vào thân cọc.', b3=dict(XR), c3=goc.dac_ta(XO + 3.0, 1.95, 1.95, 2.6, .2, 32),
       cast=[], kb=K('đặc tả dây võng chạm cọc tre ướt', 'giọt sương trên cọc', mt='tối', am='')),
  dict(say='Tre ướt thì dẫn điện. Điện theo thân cọc rò xuống đất, không tới được ngọn đèn.', b3=dict(XR), c3=goc.can(XO + 3.8, 1.1, lech=.5),
       cast=[C('toi', X(3.8, 1.1), do='duoc', expr='normal', act=[[1, 'gat']])], kb=K('cận Tràng hiểu ra', 'Tràng gật', mt='tối', am='')),
 ],
 [
  dict(say='Tôi chợt nhớ ba cái chai nứt thị cất đi hôm qua.', b3=dict(XR), c3=goc.thap(XO + 3.8, 1.1),
       cast=[C('toi', X(3.8, 1.1), do='duoc', expr='happy', act=[[0, 'nhay']])], kb=K('góc thấp Tràng sực nhớ', 'Tràng mỉm cười', mt='tối', am='nhạc bật')),
  dict(say='Thị chạy về lấy. Bác Thọ khía quanh cổ chai, gõ nhẹ, cổ chai rời ra gọn ghẽ.', b3=dict(XR), c3=goc.trung(XO + .55, .8, lech=-.8, xa=4.4),
       cast=[C('thi', X(-.9, .8), expr='happy', act=[[0, 'dap']]), C('tho', X(2.0, .6), face=-1, do='bua', expr='normal', act=[[1, 'dap']])], kb=K('thị đưa chai nứt, bác Thọ tách cổ chai', 'cổ chai rời ra', 'bác Thọ', 'tối', 'cạch khẽ')),
  dict(say='Thuỷ tinh không dẫn điện. Sương rơi xuống cũng trượt đi trên mặt kính.', b3=dict(XR), c3=goc.can(XO + 3.8, 1.1, lech=-.5),
       cast=[C('toi', X(3.8, 1.1), tay='chi', expr='normal', act=[[0, 'gat']])], kb=K('cận Tràng giảng', 'Tràng giơ cổ chai', mt='tối', am='')),
  dict(say='Lù trèo lên, úp cổ chai lên đầu cọc, quấn dây quanh cổ chai, căng lại cho khỏi võng.', b3=dict(XR, su=1, xom_ro=0), c3=goc.thap(XO + 2.4, 1.4),
       cast=[C('lu', X(2.4, 1.4), tay='chi', expr='happy', act=[[0, 'dap'], [1, 'dap']])], kb=K('góc thấp Lù úp cổ chai lên đầu cọc', 'dây căng lại', mt='tối', am='')),
  dict(say='Bốn cái cọc, bốn cái cổ chai úp ngược, lấp lánh trong ánh đuốc.', b3=dict(XR, su=1, xom_ro=0), c3=goc.dac_ta(XO - 3.0, 1.9, 2.5, 1.3, -.55, 40),
       cast=[], kb=K('đặc tả cổ chai úp đầu cọc làm sứ', 'kính lấp lánh', mt='tối', am='')),
  dict(say='Ngọn đèn nhà bà hàng nước sáng lên lần nữa, lần này không tắt.', b3=dict(XS, dens=DN(3, r=.25)), c3=goc.dac_ta(LX[3][0], LX[3][1], 1.55, 1.7, .15, 36),
       cast=[], kb=K('đặc tả đèn nhà bà hàng nước sáng lại', 'sợi tre vàng rực', mt='tối, quầng vàng', am='nhạc ấm')),
 ],
 [
  dict(say='Đêm ấy, xóm ngụ cư có ba ngọn đèn không cần một giọt dầu.', b3=dict(XS), c3=goc.toan(XO, 1.0, xa=11, cao=3.6, lech=-1.5, day=3),
       cast=[C('me', X(-6.8, .9), pose='ngoi', expr='happy', tag=False), C('bm', X(-1.4, .9), pose='ngoi', expr='happy', tag=False),
             C('d1', X(2.0, .6), pose='ngoi', expr='happy', tag=False), C('bh', X(5.0, .9), expr='happy', tag=False)], kb=K('toàn cảnh xóm đêm ba đèn sáng', 'người ngồi dưới hiên', 'bà cụ Tứ, mẹ bé Tí, dân làng, bà hàng nước', 'đêm, quầng vàng', 'dế kêu, nhạc ấm')),
  dict(say='Mẹ bé Tí ngồi khâu áo dưới hiên. Lần đầu chị khâu đêm mà không phải ghé sát ngọn lửa.', b3=dict(XS), c3=goc.can(XO - 1.4, .9, lech=-.5),
       cast=[C('bm', X(-1.4, .9), pose='ngoi', expr='happy', act=[[0, 'dap']])], kb=K('cận mẹ bé Tí khâu áo dưới đèn', 'chị mỉm cười', mt='đêm, ánh vàng', am='')),
  dict(say='Bé Tí ngồi dưới đèn, lấy que vạch lên đất hình cái guồng với cái chai.', b3=dict(XS), c3=goc.c3((XO - .4, -1.0, 2.2), (XO - .4, 1.1, .35), (XO - .2, -.7, 2.1), (XO - .4, 1.1, .35), 34, 38),
       cast=[C('be', X(-.4, .8), s=.75, pose='ngoi', expr='happy', act=[[0, 'dap']])], kb=K('góc cao bé Tí vẽ que lên đất', 'bé ngẩng lên cười', mt='đêm, ánh vàng', am=''),),
  dict(say='Bà hàng nước bày lại ấm chè, bảo đêm nay bán đến khuya.', b3=dict(XS), c3=goc.can(XO + 5.0, .9, lech=-.4),
       cast=[C('bh', X(5.0, .9), expr='happy', act=[[0, 'gat']])], kb=K('cận bà hàng nước bày ấm chè', 'bà cười', mt='đêm', am='rót nước')),
  dict(say='Mấy người đàn ông ngồi chẻ tre đan rổ. Việc ban ngày, giờ làm thêm được cả ban đêm.', b3=dict(XS), c3=goc.trung(XO + 2.6, .7, lech=-.9, xa=4.4),
       cast=[C('d1', X(2.0, .6), pose='ngoi', expr='happy', act=[[0, 'dap']]), C('xt', X(3.6, .8), pose='ngoi', expr='happy', act=[[1, 'dap']])], kb=K('đàn ông chẻ tre đan rổ dưới đèn', 'tay thoăn thoắt', 'người xóm trên', 'đêm', 'dao chẻ tre')),
  dict(say='Mẹ tôi ngồi lặng dưới ngọn đèn nhà mình rất lâu.', b3=dict(XS), c3=goc.trung(XO - 6.4, .9, lech=-.8, xa=4.0),
       cast=[C('me', X(-6.8, .9), pose='ngoi', expr='happy')], kb=K('bà cụ Tứ ngồi dưới đèn nhà mình', 'bà ngước nhìn', mt='đêm, ánh vàng', am='')),
  dict(say='Mẹ bảo, sống đến ngần này tuổi, mẹ mới thấy nhà mình sáng thế này.', b3=dict(XS), c3=goc.can(XO - 6.8, .9, lech=-.5),
       cast=[C('me', X(-6.8, .9), pose='ngoi', expr='happy', act=[[0, 'gat']])], kb=K('cận bà cụ Tứ nói', 'bà rưng rưng', mt='đêm', am='nhạc ấm')),
  dict(say='Thị không nói gì, chỉ nắm chặt tay tôi.', b3=dict(XS), c3=goc.nghieng(XO - 4.4, .8, ben=-1, xa=3.4),
       cast=[C('thi', X(-5.0, .8), expr='happy'), C('toi', X(-3.6, .8), face=-1, expr='happy')], kb=K('thị nắm tay Tràng', 'hai người nhìn đèn', 'Tràng', 'đêm', '')),
  dict(say='Dưới bãi, ngọn đèn trong lán vẫn sáng, guồng vẫn kẽo kẹt quay suốt đêm.', b3=dict(LIT), c3=goc.toan(2.0, 2.2, xa=10, cao=3.4, lech=-2.0, day=3),
       cast=[], kb=K('toàn cảnh lán sáng đèn trong đêm', 'guồng quay', mt='đêm, quầng vàng', am='guồng kẽo kẹt')),
 ],
 [
  dict(say='Sáng hôm sau, ông lái đò chở tin từ bên kia sông về.', b3=dict(D54), c3=goc.lia(5.2, 2.8, y=.2, xa=4.8),
       cast=[C('ld', (5.4, .2), wto=(2.6, .2), mv=.7, expr='happy')], kb=K('ông lái đò đi vào sân xưởng, máy lia theo', 'ông dừng lại', mt='sáng ngày 56', am='bước chân')),
  dict(say='Làng bên đồn, xóm ngụ cư có ma thắp đèn, đêm nào cũng sáng mà không thấy dầu.', b3=dict(D54), c3=goc.can(2.6, .2, lech=.5),
       cast=[C('ld', (2.6, .2), face=-1, expr='surprised', act=[[0, 'gat']])], kb=K('cận ông lái đò kể', 'ông khoát tay', mt='sáng', am='')),
  dict(say='Có người lại bảo đấy là đèn tiên, ai nhìn thấy thì năm ấy được mùa.', b3=dict(D54), c3=goc.trung(1.8, .4, lech=-.8, xa=4.2),
       cast=[C('ld', (2.6, .2), face=-1, expr='happy', act=[[1, 'lac']]), C('toi', (1.1, .5), expr='surprised')], kb=K('ông lái đò kể, Tràng nghe', 'Tràng bật cười', 'Tràng', 'sáng', '')),
  dict(say='Ông bảo, quản Tuất đứng ở đầu bến nghe hết, mặt sầm lại, vội vã về nhà ông Chánh.', b3=dict(D54), c3=goc.can(2.6, .2, lech=-.4),
       cast=[C('ld', (2.6, .2), face=-1, expr='normal', act=[[0, 'lac']])], kb=K('cận ông lái đò hạ giọng', 'ông liếc về phía làng', mt='sáng', am='nhạc căng')),
  dict(say='Tôi biết, tin đồn đã sang được sông thì sớm muộn cũng đến tai cả vùng.', b3=dict(D54), c3=goc.can(1.1, .5, lech=-.5),
       cast=[C('toi', (1.1, .5), expr='normal', act=[[1, 'lac']])], kb=K('cận Tràng trầm ngâm', 'Tràng nhìn ra sông', mt='sáng', am=''),),
  dict(say='Gần trưa, mấy chàng trai làng bên lội qua bãi bồi, đi thẳng đến lán.', b3=dict(D54), c3=goc.lia(6.4, 3.6, y=-.8, xa=5.2),
       cast=[C('tb', (7.2, -.8), wto=(4.2, -.8), mv=.8, expr='normal'), C('tb', (8.6, -.4), wto=(5.6, -.4), mv=.8, expr='normal', tag=False)], kb=K('trai làng bên đi vào, máy lia theo', 'họ dừng trước lán', 'trai làng bên', 'gần trưa', 'bước chân')),
  dict(say='Họ đứng nhìn ngọn đèn chai treo giữa xà, rồi nhìn cái guồng, mãi không nói.', b3=dict(D54), c3=goc.trung(4.8, -.4, lech=.9, xa=4.6),
       cast=[C('tb', (4.2, -.8), expr='surprised'), C('tb', (5.6, -.4), expr='surprised', tag=False)], kb=K('trai làng bên ngắm đèn và guồng', 'họ há miệng', 'trai làng bên', 'trưa', '')),
  dict(say='Một người bước lên, xin vào xưởng làm thuê, ăn gì cũng được.', b3=dict(D54), c3=goc.can(4.2, -.8, lech=.5),
       cast=[C('tb', (4.2, -.8), face=-1, expr='sad', act=[[0, 'gat']])], kb=K('cận trai làng bên xin việc', 'anh cúi đầu', mt='trưa', am='')),
  dict(say='Sau lưng anh ta, mấy người nữa cũng gật đầu.', b3=dict(D54), c3=goc.nghieng(5.0, -.6, ben=1, xa=3.8),
       cast=[C('tb', (5.6, -.4), expr='sad', act=[[0, 'gat']], tag=False), C('tb', (4.2, -.8), expr='sad', tag=False)], kb=K('các trai làng bên gật đầu', 'họ chờ', 'trai làng bên', 'trưa', '')),
  dict(say='Tôi nhìn họ, nhớ những ngày anh Tràng còn kéo xe thóc thuê, làm cả ngày chẳng đủ ăn.', b3=dict(D54), c3=goc.can(2.4, .4, lech=-.5),
       cast=[C('toi', (2.4, .4), expr='sad', act=[[1, 'lac']])], kb=K('cận Tràng nhìn họ', 'Tràng trầm ngâm', mt='trưa', am='nhạc trầm')),
  dict(say='Xưởng này cần thêm người. Nhưng tôi không muốn ai ở đây phải làm thuê nữa.', b3=dict(D54), c3=goc.can(2.4, .4, lech=-1.2, xa=2.4, l=34),
       cast=[C('toi', (2.4, .4), expr='happy', act=[[0, 'gat']])], kb=K('cận Tràng quả quyết', 'Tràng ngẩng lên', mt='trưa', am='nhạc bật, CÒN TIẾP')),
 ],
]

KIEM = ['Nối móc câu tập 23: khuya 53 đèn lán sáng lại; Tràng nhìn mười cái chai làng góp: đêm mai sẽ thắp sáng mấy nóc nhà đầu tiên.',
        'Giữ dữ kiện cũ: chai treo giữa xà (sợi tre hoá than trong chai, đốt bấc ăn hết hơi rồi đậy), máy phát trong hộp gỗ khoá ở guồng, chuông ống tre, phên chỉ còn guồng xay thóc, 10 chai + đồng làng góp, bác Thọ kéo dây.',
        'Khoa học đúng: điện cần mạch kín (hai dây đi – về); một máy phát nhỏ chia cho nhiều đèn mắc song song thì mỗi đèn yếu; nam châm quay nhanh hơn qua cuộn dây (bánh truyền to – puli nhỏ) và thêm cuộn dây thì điện mạnh hơn; tre ướt dẫn điện gây rò; thuỷ tinh cách điện → cổ chai làm sứ.',
        'Chi tiết nguyên tác: Tràng làm nghề kéo xe thóc thuê (Vợ nhặt – Kim Lân, SGK Ngữ văn 12). Nhân vật hư cấu: Chánh Hợi (chỉ nhắc), quản Tuất (chỉ nhắc), bác Thọ, Lù, bà hàng nước, trai làng bên. Không bạo lực.',
        'Kiểu hình 2.5D: thêm bối cảnh 3D lang1945.xom_dien (xóm ngụ cư ở x≈60: 3 nhà tranh có đèn chai treo hiên, cọc tre, dây đôi, cổ chai làm sứ, dây chạm cọc ướt) + nhiều quầng đèn b3.dens / den_mo trong lt_3d.',
        'Móc câu tập 25 «Không còn làm thuê»: trai làng bên xin vào xưởng làm thuê; Tràng không muốn ai ở đây phải làm thuê nữa.']
SO = ('Ngày 54–56. Sáng 54: 10 chai làng góp làm đèn (bác Thọ hầm sợi tre trong 3 ống sắt; thị + các chị cắm sợi, trát sáp ong, đốt bấc ăn hết hơi rồi đậy) – chỉ 6 dùng được (3 nứt khi trát sáp nóng, 1 sợi gãy); Tràng bảo thị cất 3 chai nứt. '
      'Ngày 54: chăng 2 dây đồng song song (đi – về) từ lán lên xóm ngụ cư (~300 bước), dân xóm đóng cọc tre, Lù buộc dây; Tràng cấm mọi người sờ dây (bé Tí). '
      'Tối 54: lán + 3 nhà (nhà Tràng ở xóm, mẹ bé Tí, bà hàng nước) – đèn đỏ quạch, đèn lán tối đi (một máy phát chia 4 đèn); bà hàng nước chê. '
      'Ngày 55: bánh gỗ mới to gấp đôi trên trục guồng (nam châm quay mười mấy vòng/1 vòng bánh), Lù đóng thêm cọc kè dồn nước, thị quấn cuộn dây thứ hai đặt đối diện. '
      'Tối 55: 3 đèn sáng vàng; đèn nhà bà hàng nước tắt do sương ướt cọc tre thứ ba, dây võng chạm cọc → rò điện; bác Thọ tách cổ 3 chai nứt, Lù úp cổ chai lên 4 đầu cọc làm sứ, căng dây → sáng lại. '
      'Đêm 55: mẹ bé Tí khâu đêm, bà hàng nước bán chè đến khuya, đàn ông chẻ tre đan rổ đêm; bà cụ Tứ: sống ngần này tuổi mới thấy nhà sáng thế. '
      'Sáng 56: ông lái đò kể làng bên đồn «ma thắp đèn»/«đèn tiên»; quản Tuất nghe ở đầu bến, vội về nhà Chánh Hợi. Trưa 56: trai làng bên (cast tb) xin vào xưởng làm thuê. Móc: Tràng không muốn ai phải làm thuê nữa (tập 25).')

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
          thumb=dict(text='Đêm có điện', hl='có điện', sub='Xuyên không – Vợ nhặt', badge=f'TẬP {N}'),
          b3d=dict(set='xuong', ban_thu=1, den_tre=1, gop=1, pha=1, xom=1, lens_mul=1.0 if LAND else 1.25))
os.makedirs(OUT, exist_ok=True)
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w', encoding='utf-8'), ensure_ascii=False)
if __name__ == '__main__':
    for i, s in enumerate(S):
        for q in re.split(r'(?<=[.?!…])\s+', s['say']):
            if len(q.split()) > 20: print('CÂU DÀI', i, q)
        if i and S[i - 1]['c3'] == s['c3']: print('TRÙNG GÓC', i)
    print(len(S), 'cảnh', sum(len(s['say'].split()) for s in S), 'từ')
