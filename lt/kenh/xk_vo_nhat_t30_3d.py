"""LIÊN THIÊN 2.5D – Vợ nhặt, Tập 30 «Xưởng dệt của người phụ nữ» (27/12/2026 lượt 00:23). Ý 26 trong dàn ý của chủ: người vợ nhặt lập nhóm phụ nữ dệt vải, may, bán hàng.
Toàn bộ phóng tác. Bối cảnh 3D 'xuong' + xom + cho + BỐI CẢNH MỚI lang1945.det_vai (lán dệt ở bãi bồi x≈250: 3 khung cửi, guồng xe sợi, cán bông, cung bật bông, hố ngâm gai, bãi gai dại, sào phơi, nồi nhuộm nâu).
Nối tập 29: tối 115 thị lôi khung cửi cũ của bà cụ Tứ (gãy chân).
Thất bại/sửa: sợi bông chợ huyện đắt → tước gai bãi bồi + đổi bông xóm đồi; xe tay sợi không đều → guồng xe sợi bánh to suốt nhỏ; luồn thoi tay chậm → thoi bay, lần đầu văng ra → thêm gờ + lót da.
Móc câu tập 31 «Con đường vận chuyển»: lái buôn đặt 50 tấm vải lên chợ tỉnh, nhà Chánh Hợi cấm đò, xe chở hàng cho xóm ngụ cư.
python3 xk_vo_nhat_t30_3d.py <thu_muc> [landscape] -> spec.json
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'b3d'))
import goc
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
LAND = len(sys.argv) > 2 and sys.argv[2] == 'landscape'
N = 30
# CAST chép nguyên từ tập 29 (_khung_tap + lu/tho/mo/bh/bn/d1–d3/tb/kt/lb/nl)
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
TENTAP = 'Xưởng dệt của người phụ nữ'
C = lambda c, w, **k: dict(c=c, w=list(w), **k)
K = lambda hd, kt, nvp='không', mt='theo nền', am='': dict(hd=hd, kt=kt, nvp=nvp, mt=mt, am=am)
XO = 60                          # góc xóm (lang1945.xom_dien)
X = lambda x, y: (XO + x, y)
CX = -60                         # góc chợ bãi bồi (lang1945.cho_ngheo)
M = lambda x, y: (CX + x, y)
DX = 250                         # góc lán dệt (lang1945.det_vai – mới tập 30)
D = lambda x, y: (DX + x, y)
LX = [None, (54.9, 2.5), (60.9, 2.8), (66.9, 2.5)]
DN = lambda *ii, r=.4: [[LX[i][0], LX[i][1], 1.55, r] for i in ii]
XN = dict(dem=1, dem_exp=-.75, dem_op=.24, am=.1, xom_day=1, su=1, xd=[1, 2, 3], dens=DN(1, 2, 3))    # xóm tối có đèn
XD = dict(xom_day=1, su=1)                                                                       # xóm ban ngày
B0 = dict()                                                                                      # bãi bồi trống (gai dại)
BG = dict(ngam_gai=1, gai_bo=1)                                                                  # ngâm gai
BS = dict(BG, phoi_soi=1, bong=1)                                                                # phơi sợi, có bông
BC = dict(BS, cung=1)                                                                            # thêm cung bật bông
BT = dict(BC, xa_tay=1)                                                                          # xe sợi tay
BX = dict(BC, xa=1)                                                                              # guồng xe sợi
BXQ = dict(BX, xa_quay=1)
L3 = dict(BC, xa=2, xa_quay=1, det_lan=1, det_k=[1, 2, 3], vai_cuon=1)                           # lán dệt 3 khung
LT = dict(L3, thoi_bay=1)                                                                        # thoi bay ở khung 2
LR = dict(LT, thoi_roi=1)                                                                        # thoi văng xuống đất
LD = dict(LT, dem=1, dem_exp=-.6, dem_op=.2, am=.12, det_den=1, xa_quay=0, dens=[[DX, 2.2, 2.0, .45]])   # lán đêm có đèn
LN = dict(LT, phoi_vai=1, nhuom=1, vai_chong=1)                                                  # nhuộm, phơi vải nâu
CV = dict(cho_leu=1, cho_hang=1, cho_dau=1, cho_vai=1)                                           # chợ phiên có vải
TEN = ['Khung cửi cũ (tối 115 – sáng 116)', 'Không có sợi, cây gai bãi bồi (116)', 'Tước gai, cán bông (117–120)', 'Guồng xe sợi (120–122)',
       'Lán dệt và con thoi bay (123–126)', 'Nhóm dệt của thị (127–130)', 'Nhuộm nâu, may áo, phiên chợ (131–134)', 'Năm mươi tấm vải (134)']
P = [
 [
  dict(say='Tôi là người xuyên không vào thân anh Tràng.', b3=dict(XN, kc_gay=1), c3=goc.toan(XO, .9, xa=10, cao=3.0, lech=2.0, day=3),
       cast=[C('me', X(-3.4, 1.1), pose='ngoi', expr='normal', tag=False), C('thi', X(.6, 1.0), expr='normal', tag=False), C('toi', X(2.6, 1.0), expr='normal', tag=False)],
       kb=K('toàn cảnh xóm tối, đèn hiên, khung cửi cũ', 'ba người quanh khung cửi', 'bà cụ Tứ, thị', 'tối ngày 115', 'nhạc mở')),
  dict(say='Tập trước, guồng tưới đưa nước sông lên ruộng, và thị lôi ra chiếc khung cửi cũ của mẹ tôi.', b3=dict(XN, kc_gay=1), c3=goc.dac_ta(XO - 1.4, 2.4, .7, 2.4, .7, 36),
       cast=[], kb=K('đặc tả khung cửi gãy chân', 'bụi bám khung', mt='tối', am='')),
  dict(say='Đêm ấy, mẹ tôi ngồi lau từng thanh gỗ, kể ngày xưa dệt vải đổi gạo.', b3=dict(XN, kc_gay=1), c3=goc.can(XO - 3.4, 1.1, lech=-.7),
       cast=[C('me', X(-3.4, 1.1), pose='ngoi', expr='happy', act=[[0, 'gat']])], kb=K('cận bà cụ Tứ lau khung', 'bà kể chuyện', mt='tối', am='nhạc ấm')),
  dict(say='Thị nói, đàn bà xóm này chỉ cần một cái nghề cầm được trong tay.', b3=dict(XN, kc_gay=1), c3=goc.can(XO + .6, 1.0, lech=.8, xa=2.4, l=36),
       cast=[C('thi', X(.6, 1.0), face=-1, expr='normal', act=[[0, 'gat']])], kb=K('cận thị', 'thị nắm tay lại', mt='tối', am='')),
  dict(say='Sáng hôm sau, bác Thọ mang sang một khúc gỗ lim, đẽo lại cái chân gãy.', b3=dict(XD, kc_gay=1), c3=goc.trung(XO - .4, 1.0, lech=-.8, xa=4.8),
       cast=[C('tho', X(-1.4, 1.2), do='bua', expr='normal', act=[[0, 'dap'], [1, 'dap']]), C('toi', X(.6, 1.0), face=-1, expr='normal')],
       kb=K('bác Thọ sửa khung cửi', 'bác gõ đục', 'Tràng', 'sáng ngày 116', 'tiếng đục gỗ')),
  dict(say='Mẹ tôi chỉ cách mắc go, lắp lại cái lược sợi.', b3=dict(XD, kc_lanh=1), c3=goc.can(XO - 3.4, 1.1, lech=.7),
       cast=[C('me', X(-3.4, 1.1), face=1, tay='chi', expr='normal', act=[[0, 'gat']])], kb=K('cận bà cụ Tứ chỉ dẫn', 'bà chỉ tay vào khung', mt='sáng', am='')),
  dict(say='Khung cửi đứng vững. Nhưng cả xóm không có lấy một sợi chỉ.', b3=dict(XD, kc_lanh=1), c3=goc.dac_ta(XO - 1.4, 2.4, .8, 2.6, .5, 34),
       cast=[], kb=K('đặc tả khung cửi đã sửa, trống sợi', 'khung đứng thẳng', mt='sáng', am='nhạc hụt')),
 ],
 [
  dict(say='Trưa ấy, thị với mẹ bé Tí đi chợ huyện về, mặt buồn thiu.', b3=dict(XD, kc_lanh=1), c3=goc.trung(XO + 2.0, 1.0, lech=.8, xa=4.6),
       cast=[C('thi', X(1.0, 1.0), expr='sad'), C('bm', X(3.0, 1.0), face=-1, do='ro', expr='sad')], kb=K('thị và mẹ bé Tí về', 'hai người bước vào xóm', 'mẹ bé Tí', 'trưa ngày 116', '')),
  dict(say='Sợi bông ở chợ huyện đắt gấp ba năm ngoái, lại toàn hàng của lái buôn nhà Chánh Hợi.', b3=dict(XD), c3=goc.can(XO + 3.0, 1.0, lech=.7),
       cast=[C('bm', X(3.0, 1.0), face=-1, expr='angry', act=[[0, 'lac']])], kb=K('cận mẹ bé Tí kể', 'chị lắc đầu', mt='trưa', am='')),
  dict(say='Một con sợi đổi nửa bơ gạo. Dệt xong tấm vải, bán chẳng bù tiền sợi.', b3=dict(XD), c3=goc.can(XO + 1.0, 1.0, lech=-.7),
       cast=[C('thi', X(1.0, 1.0), expr='sad', act=[[1, 'lac']])], kb=K('cận thị thất vọng', 'thị cúi mặt', mt='trưa', am='nhạc trầm')),
  dict(say='Vải nhà máy còn đắt hơn. Người làm thuê cả năm không sắm nổi một bộ áo lành.', b3=dict(XD), c3=goc.can(XO - 3.4, 1.1, lech=-.8, xa=2.4, l=40),
       cast=[C('me', X(-3.4, 1.1), expr='sad', act=[[0, 'lac']])], kb=K('cận bà cụ Tứ thở dài', 'bà kéo vạt áo vá', mt='trưa', am='')),
  dict(say='Chiều ấy, tôi đi dọc bãi bồi, nghĩ cách.', b3=dict(B0), c3=goc.lia(DX - 16, DX - 21, y=1.0, xa=5.6),
       cast=[C('toi', D(-16, 1.0), wto=[DX - 21, 1.0], mv=.9, expr='normal')], kb=K('Tràng đi dọc bãi', 'máy lia theo Tràng', mt='chiều', am='gió')),
  dict(say='Dọc bờ mọc đầy một thứ cây thân thẳng, lá to, mặt dưới trắng bạc.', b3=dict(B0), c3=goc.dac_ta(DX - 22, 3.5, .9, 4.0, .4, 30),
       cast=[], kb=K('đặc tả bãi gai dại', 'lá gai lay trong gió', mt='chiều', am='')),
  dict(say='Đó là cây gai. Sợi gai dai hơn sợi bông, ngày xưa người ta tước làm áo, bện lưới.', b3=dict(B0), c3=goc.can(DX - 21, 1.0, lech=-.8),
       cast=[C('toi', D(-21, 1.0), expr='happy', act=[[0, 'gat']])], kb=K('cận Tràng nhận ra', 'Tràng bẻ một nhánh gai', mt='chiều', am='nhạc bật')),
  dict(say='Gai mọc hoang trên đất công, không ai đứng tên, cắt hết lại mọc.', b3=dict(B0), c3=goc.thap(DX - 21, 1.0),
       cast=[C('toi', D(-21, 1.0), tay='chi', expr='happy', act=[[0, 'vay']])], kb=K('góc thấp Tràng', 'Tràng chỉ bãi gai', mt='chiều', am='')),
 ],
 [
  dict(say='Sáng ngày một trăm mười bảy, các chị trong xóm theo thị ra bãi cắt gai.', b3=dict(B0), c3=goc.toan(DX - 19, 1.2, xa=10, cao=3.4, lech=2.0, day=3),
       cast=[C('thi', D(-22.2, 1.2), do='cuoc', expr='happy', tag=False), C('bm', D(-20.8, 1.1), expr='happy', tag=False), C('bh', D(-19.4, 1.2), expr='happy', tag=False),
             C('hx', D(-18.0, 1.1), expr='normal', tag=False)],
       kb=K('toàn cảnh bãi gai, các chị ra cắt', 'mọi người đứng trước bãi gai', 'mẹ bé Tí, bà hàng nước, bà hàng xóm', 'sáng ngày 117', 'nhạc ấm')),
  dict(say='Thân gai bó thành từng bó, đem ngâm xuống hố nước cạnh bãi.', b3=dict(BG), c3=goc.dac_ta(DX - 15.8, 2.8, .1, 3.0, 1.6, 32),
       cast=[], kb=K('đặc tả hố ngâm gai và bó gai', 'nước sẫm ngập thân gai', mt='ngày', am='')),
  dict(say='Ngâm ba ngày, vỏ mềm ra. Các chị tước vỏ, cạo sạch lớp xanh, còn lại thớ sợi trắng.', b3=dict(BG), c3=goc.trung(DX - 16.5, 1.2, lech=-.8, xa=4.8),
       cast=[C('bh', D(-17.5, 1.2), pose='cui', expr='normal', act=[[0, 'dap'], [1, 'dap']]), C('hx', D(-15.5, 1.2), face=-1, pose='cui', expr='normal', act=[[1, 'dap']])],
       kb=K('hai bà tước gai bên hố', 'cúi tước vỏ', 'bà hàng xóm', 'ngày 120', 'tiếng cạo')),
  dict(say='Sợi gai phơi trên sào tre, trắng muốt.', b3=dict(BS), c3=goc.dac_ta(DX + 10, 2.5, 1.4, 3.6, .3, 32),
       cast=[], kb=K('đặc tả sào phơi sợi gai', 'sợi trắng lay nhẹ', mt='ngày', am='')),
  dict(say='Ông già xóm đồi gánh xuống hai bồ bông, đổi lấy mười cái rổ.', b3=dict(BS), c3=goc.can(DX - 10.4, 1.3, lech=.7),
       cast=[C('gd', D(-10.4, 1.3), face=-1, do='ganh', expr='happy', act=[[0, 'gat']])], kb=K('cận ông già xóm đồi gánh bông', 'ông đặt gánh xuống', mt='ngày', am='')),
  dict(say='Bông còn lẫn hạt. Bác Thọ đẽo hai trục gỗ nhỏ, quay ngược chiều nhau.', b3=dict(BS), c3=goc.can(DX - 14.0, 1.6, lech=-.7),
       cast=[C('tho', D(-14.0, 1.6), expr='normal', act=[[0, 'dap'], [1, 'dap']])], kb=K('cận bác Thọ quay cán bông', 'tay bác quay trục', mt='ngày', am='tiếng trục kẽo kẹt')),
  dict(say='Bông lọt qua khe, hạt bị giữ lại phía bên kia.', b3=dict(BS), c3=goc.dac_ta(DX - 12.2, 2.6, .85, 2.0, .5, 36),
       cast=[], kb=K('đặc tả hai trục cán bông', 'bông trắng lọt khe', mt='ngày', am='')),
  dict(say='Mẹ tôi treo cái cung tre lên, bật cho bông tơi ra như mây.', b3=dict(BC), c3=goc.nghieng(DX - 11.0, 1.5, ben=1, xa=3.8),
       cast=[C('me', D(-10.2, 1.6), face=-1, expr='happy', act=[[0, 'dap'], [1, 'dap']])], kb=K('bà cụ Tứ bật bông', 'bà gảy dây cung', mt='ngày', am='tiếng dây cung bật')),
 ],
 [
  dict(say='Có bông, có gai rồi, giờ phải xe thành sợi.', b3=dict(BT), c3=goc.trung(DX - 6.0, 1.4, lech=.8, xa=4.6),
       cast=[C('thi', D(-5.0, 1.4), face=-1, expr='normal'), C('me', D(-7.0, 1.7), pose='ngoi', expr='normal')], kb=K('thị và bà cụ Tứ bên đống bông', 'hai người nhìn nhau', 'bà cụ Tứ', 'ngày 120', '')),
  dict(say='Mẹ tôi xe bằng con suốt tay, vừa kéo vừa xoắn, cả buổi được một con sợi.', b3=dict(BT), c3=goc.can(DX - 7.0, 1.7, lech=-.8, xa=2.4, l=40),
       cast=[C('me', D(-7.0, 1.7), pose='ngoi', expr='normal', act=[[0, 'dap'], [1, 'dap']])], kb=K('cận bà cụ Tứ xe sợi tay', 'tay bà xoắn sợi', mt='ngày', am='')),
  dict(say='Các chị học theo, sợi chỗ to chỗ nhỏ.', b3=dict(BT), c3=goc.can(DX - 4.6, 1.2, lech=.7),
       cast=[C('bm', D(-4.6, 1.2), face=-1, expr='sad', act=[[0, 'lac']])], kb=K('cận mẹ bé Tí lúng túng', 'chị nhìn sợi rối', mt='ngày', am='')),
  dict(say='Thị mắc lên khung dệt thử, sợi đứt liên tục, cả ngày chưa được hai thước vải.', b3=dict(XD, kc_lanh=1), c3=goc.can(XO - 1.4, 1.5, lech=-.7),
       cast=[C('thi', X(-1.4, 1.5), pose='ngoi', expr='sad', act=[[0, 'lac'], [1, 'lac']])], kb=K('cận thị ngồi dệt', 'thị nối sợi đứt', mt='chiều 121', am='nhạc hụt')),
  dict(say='Tôi nhớ cái máy xay. Bánh to quay một vòng, bánh nhỏ quay được mấy vòng.', b3=dict(XD, kc_lanh=1), c3=goc.can(XO + 1.4, 1.0, lech=.9, xa=2.4, l=36),
       cast=[C('toi', X(1.4, 1.0), face=-1, tay='chi', expr='happy', act=[[0, 'gat']])], kb=K('cận Tràng nhớ ra', 'Tràng vẽ vòng tròn trên không', mt='chiều', am='nhạc bật')),
  dict(say='Bác Thọ làm một cái bánh xe tre to, dây gai truyền sang con suốt nhỏ.', b3=dict(BX), c3=goc.trung(DX - 6.0, 1.3, lech=-.8, xa=4.6),
       cast=[C('tho', D(-6.6, 1.3), face=1, expr='happy', act=[[0, 'gat']]), C('toi', D(-5.0, 1.2), face=-1, expr='normal')], kb=K('bác Thọ bên guồng xe sợi', 'bác vỗ bánh xe', 'Tràng', 'ngày 122', '')),
  dict(say='Bánh xe to gấp mười lần con suốt. Tay quay một vòng, suốt quay mười vòng, sợi xoắn đều tăm tắp.', b3=dict(BXQ), c3=goc.dac_ta(DX - 7.4, 2.4, .6, 2.0, .6, 36),
       cast=[], kb=K('đặc tả guồng xe sợi quay', 'bánh xe quay, suốt vù vù', mt='ngày', am='tiếng xe sợi rù rì')),
  dict(say='Mẹ bé Tí ngồi xe thử, mỗi buổi được sáu con sợi.', b3=dict(BXQ), c3=goc.can(DX - 6.5, 1.7, lech=.7),
       cast=[C('bm', D(-6.5, 1.7), pose='ngoi', face=-1, expr='happy', act=[[0, 'dap'], [1, 'dap']])], kb=K('cận mẹ bé Tí xe sợi', 'chị quay đều tay', mt='ngày', am='')),
 ],
 [
  dict(say='Lù với Khoát dựng một cái lán tre trên bãi bồi. Bác Thọ đóng thêm hai khung cửi mới.', b3=dict(L3), c3=goc.toan(DX, 1.2, xa=11, cao=3.6, lech=-2.0, day=3),
       cast=[C('lu', D(-1.6, .8), do='bua', expr='happy', tag=False), C('kt', D(1.4, .8), expr='happy', tag=False), C('tho', D(4.0, .9), expr='happy', tag=False)],
       kb=K('toàn cảnh lán dệt mới, ba khung cửi', 'ba người đứng trước lán', 'Lù, Khoát, bác Thọ', 'ngày 123', 'nhạc ấm')),
  dict(say='Mỗi lần dệt, người ngồi phải luồn con thoi bằng tay từ bên này sang bên kia.', b3=dict(L3), c3=goc.can(DX, 2.3, lech=-.7),
       cast=[C('thi', D(0, 2.3), pose='ngoi', expr='normal', act=[[0, 'dap'], [1, 'dap']])], kb=K('cận thị luồn thoi', 'tay thị đưa thoi', mt='ngày', am='tiếng go dập')),
  dict(say='Vải chỉ rộng bằng sải tay, mà luồn mãi thì mỏi rã cả vai.', b3=dict(L3), c3=goc.can(DX, 2.3, lech=.8, xa=2.3, l=40),
       cast=[C('thi', D(0, 2.3), pose='ngoi', expr='sad', act=[[0, 'lac']])], kb=K('cận thị xoa vai', 'thị nhăn mặt', mt='ngày', am='')),
  dict(say='Bên trời Tây, từ hơn hai trăm năm trước, người ta đã thôi luồn thoi bằng tay.', b3=dict(L3), c3=goc.can(DX + 1.6, 1.0, lech=.8, xa=2.4, l=36),
       cast=[C('toi', D(1.6, 1.0), face=-1, expr='normal', act=[[0, 'gat']])], kb=K('cận Tràng nhớ kiến thức đời sau', 'Tràng gật đầu', mt='ngày 124', am='')),
  dict(say='Tôi vẽ cho bác Thọ một cái ray gỗ dài, hai đầu có hộp đựng thoi.', b3=dict(L3), c3=goc.nghieng(DX + 2.5, 1.0, ben=-1, xa=3.6),
       cast=[C('toi', D(1.6, 1.0), pose='cui', expr='normal', act=[[0, 'dap']]), C('tho', D(3.4, 1.0), face=-1, expr='normal')], kb=K('Tràng vẽ, bác Thọ xem', 'Tràng cúi vẽ xuống đất', 'bác Thọ', 'ngày 124', '')),
  dict(say='Giữa khung treo một sợi dây. Giật sang trái, thoi bay sang trái. Giật sang phải, thoi bay sang phải.', b3=dict(L3), c3=goc.can(DX + 1.6, 1.0, lech=-.8),
       cast=[C('toi', D(1.6, 1.0), tay='chi', expr='happy', act=[[0, 'vay'], [2, 'vay']])], kb=K('cận Tràng giảng', 'Tràng giật tay qua lại', mt='ngày', am='')),
  dict(say='Bác Thọ đẽo con thoi bằng gỗ ổi, hai đầu bịt sắt cho nặng tay.', b3=dict(L3), c3=goc.can(DX + 3.4, 1.0, lech=.7),
       cast=[C('tho', D(3.4, 1.0), face=-1, expr='normal', act=[[0, 'dap'], [1, 'dap']])], kb=K('cận bác Thọ đẽo thoi', 'bác gọt gỗ', mt='ngày', am='tiếng dao gọt')),
  dict(say='Lần đầu thị giật mạnh tay, con thoi vọt khỏi ray, văng xuống đất.', b3=dict(LR), c3=goc.dac_ta(DX + .8, 2.4, .4, 2.6, .9, 30),
       cast=[], kb=K('đặc tả thoi văng khỏi khung', 'con thoi nằm dưới đất', mt='ngày 125', am='tiếng cạch')),
  dict(say='Mẹ bé Tí đứng cạnh suýt bị thoi văng trúng, cả lán giật mình.', b3=dict(LR), c3=goc.can(DX + 2.0, 1.2, lech=.7),
       cast=[C('bm', D(2.0, 1.2), face=-1, expr='surprised', act=[[0, 'run']])], kb=K('cận mẹ bé Tí giật mình', 'chị lùi lại', mt='ngày', am='')),
  dict(say='Bác Thọ đóng thêm gờ chắn hai bên ray, lót da trâu vào hộp thoi cho êm.', b3=dict(LT), c3=goc.trung(DX + 1.2, 1.2, lech=.8, xa=4.6),
       cast=[C('tho', D(.2, 1.2), pose='cui', do='bua', expr='normal', act=[[0, 'dap'], [1, 'dap']]), C('thi', D(2.2, 1.2), face=-1, expr='normal')], kb=K('bác Thọ sửa ray thoi', 'bác gõ búa', 'thị', 'ngày 126', 'tiếng búa nhỏ')),
  dict(say='Thị giật nhẹ, đều tay. Con thoi chạy lạch cạch qua lại, nhanh như con chim nhỏ.', b3=dict(LT), c3=goc.dac_ta(DX, 3.0, .95, 2.6, .7, 32),
       cast=[], kb=K('đặc tả thoi bay trên khung 2', 'thoi chạy qua lại', mt='ngày', am='tiếng thoi lạch cạch')),
  dict(say='Một ngày, khung của thị dệt được hơn mười thước, khổ vải rộng gấp rưỡi.', b3=dict(LT), c3=goc.thap(DX, 2.3),
       cast=[C('thi', D(0, 2.3), pose='ngoi', expr='happy', act=[[0, 'gat']])], kb=K('góc thấp thị bên khung cửi', 'thị cười tươi', mt='chiều', am='nhạc bật')),
 ],
 [
  dict(say='Thị chia việc như hồi cả xóm đan rổ. Người tước gai, người cán bông, người xe sợi, người dệt.', b3=dict(LT), c3=goc.trung(DX - 5.0, 1.0, lech=-.8, xa=4.6),
       cast=[C('thi', D(-5.8, 1.0), tay='chi', expr='happy', act=[[0, 'gat'], [1, 'vay']]), C('bh', D(-4.0, 1.0), face=-1, expr='normal')], kb=K('thị phân việc', 'thị chỉ từng chỗ', 'bà hàng nước', 'ngày 127', '')),
  dict(say='Mẹ tôi ngồi đầu lán. Chị nào vụng, bà cầm tay chỉ từng đường.', b3=dict(LT), c3=goc.can(DX - 3.0, 2.3, lech=-.7),
       cast=[C('me', D(-3.0, 2.3), pose='ngoi', expr='happy', act=[[0, 'gat']])], kb=K('cận bà cụ Tứ dạy dệt', 'bà cầm tay chỉ', mt='ngày', am='nhạc ấm')),
  dict(say='Bà hàng xóm, mấy chị làng bên cũng xin vào học.', b3=dict(LT), c3=goc.toan(DX, 1.2, xa=12, cao=3.8, lech=1.0, day=2),
       cast=[C('me', D(-3.0, 2.3), pose='ngoi', expr='happy', tag=False), C('thi', D(0, 2.3), pose='ngoi', expr='happy', tag=False), C('bm', D(3.0, 2.3), pose='ngoi', expr='happy', tag=False),
             C('hx', D(-4.6, .8), expr='normal', tag=False), C('d3', D(4.6, .8), expr='happy', tag=False), C('d2', D(1.4, .5), expr='normal', tag=False)],
       kb=K('toàn cảnh lán dệt đông người', 'ba khung cửi đều có người', 'bà cụ Tứ, mẹ bé Tí, bà hàng xóm, dân làng bên', 'ngày 128', 'tiếng thoi rộn rã')),
  dict(say='Mỗi thước vải dệt xong, thị khắc một vạch vào thẻ tre của người làm.', b3=dict(LT), c3=goc.can(DX - 5.8, 1.0, lech=.8, xa=2.4, l=40),
       cast=[C('thi', D(-5.8, 1.0), face=-1, do='so', expr='normal', act=[[0, 'dap']])], kb=K('cận thị khắc vạch', 'thị cầm thẻ tre', mt='ngày', am='')),
  dict(say='Tối đến, ngọn đèn chai trong lán sáng lên. Các chị dệt thêm đến khuya.', b3=dict(LD), c3=goc.trung(DX - 2.0, 1.2, lech=.6, xa=5.0),
       cast=[C('me', D(-3.0, 2.3), pose='ngoi', expr='happy', tag=False), C('bm', D(-1.8, 1.0), do='ro', face=-1, expr='happy', tag=False)],
       kb=K('lán dệt đêm sáng đèn', 'hai người ngồi dệt', 'bà cụ Tứ, mẹ bé Tí', 'tối ngày 128', 'côn trùng kêu, tiếng thoi')),
  dict(say='Tiếng thoi lạch cạch vang khắp bãi bồi.', b3=dict(LD), c3=goc.dac_ta(DX + 3.0, 3.0, .95, 2.6, .8, 32),
       cast=[], kb=K('đặc tả khung cửi dưới đèn', 'sợi căng dưới ánh đèn', mt='đêm', am='tiếng thoi')),
 ],
 [
  dict(say='Vải mộc trắng ngà, mặc ra đồng mấy hôm là lấm.', b3=dict(LN, phoi_vai=0), c3=goc.dac_ta(DX + 6.7, 2.2, .6, 2.2, .7, 36),
       cast=[], kb=K('đặc tả chồng vải mộc', 'vải trắng xếp chồng', mt='ngày 131', am='')),
  dict(say='Mẹ tôi bảo đi đào củ nâu, giã nhỏ, nấu lấy nước nhuộm.', b3=dict(LN, phoi_vai=0), c3=goc.can(DX + 12.4, 1.4, lech=-.7),
       cast=[C('me', D(12.4, 1.4), expr='normal', tay='chi', act=[[0, 'gat']])], kb=K('cận bà cụ Tứ bên nồi nhuộm', 'bà chỉ nồi nước nâu', mt='ngày', am='tiếng lửa reo')),
  dict(say='Ngày bà còn con gái, cả làng mặc áo nâu nhuộm bằng thứ củ này.', b3=dict(LN, phoi_vai=0), c3=goc.can(DX + 12.4, 1.4, lech=.8, xa=2.4, l=40),
       cast=[C('me', D(12.4, 1.4), face=-1, expr='happy', act=[[0, 'gat']])], kb=K('cận bà cụ Tứ nhớ chuyện cũ', 'bà khuấy nồi', mt='ngày', am='nhạc ấm')),
  dict(say='Vải nhúng ba lượt, phơi ba nắng, lên màu nâu sồng, mặc bền mà không phai.', b3=dict(LN), c3=goc.dac_ta(DX + 10, 3.6, 1.2, 4.2, .3, 30),
       cast=[], kb=K('đặc tả vải nâu phơi trên sào', 'vải nâu bay nhẹ', mt='ngày 132', am='nhạc ấm')),
  dict(say='Bà hàng nước khéo kim chỉ, cắt may áo cánh, khăn vuông, cả bao đựng thóc.', b3=dict(LN), c3=goc.can(DX + 5.2, 1.3, lech=-.7),
       cast=[C('bh', D(5.2, 1.3), pose='ngoi', expr='happy', act=[[0, 'dap'], [1, 'dap']])], kb=K('cận bà hàng nước may', 'tay bà đưa kim', mt='ngày', am='')),
  dict(say='Phiên chợ bãi bồi ngày một trăm ba mươi tư, chõng hàng của thị bày đầy vải nâu.', b3=dict(CV), c3=goc.toan(CX, 1.0, xa=10, cao=3.4, lech=1.5, day=2),
       cast=[C('thi', M(-1.5, 1.3), expr='happy', tag=False), C('bm', M(.6, 1.0), expr='happy', tag=False), C('d1', M(-3.0, .6), expr='normal', tag=False), C('kh', M(3.0, .6), expr='normal', tag=False)],
       kb=K('toàn cảnh chợ bãi bồi', 'người xem vải', 'mẹ bé Tí, dân làng, khách chợ', 'sáng ngày 134', 'tiếng chợ')),
  dict(say='Một tấm vải đổi được hai bơ gạo. Áo cánh đổi một bơ rưỡi.', b3=dict(CV), c3=goc.dac_ta(CX - 1.5, 2.8, .7, 2.4, .6, 36),
       cast=[], kb=K('đặc tả chõng vải nâu, áo treo', 'vải xếp chồng', mt='sáng', am='')),
  dict(say='Sợi gai không mất tiền, bông đổi bằng rổ. Mỗi tấm vải chỉ tốn công tay người trong xóm.', b3=dict(CV), c3=goc.can(CX - 1.5, 1.3, lech=-.8, xa=2.4, l=40),
       cast=[C('thi', M(-1.5, 1.3), expr='happy', act=[[0, 'gat']])], kb=K('cận thị tính lãi', 'thị đếm ngón tay', mt='sáng', am='')),
  dict(say='Người làm ruộng mua được áo mới, rẻ hơn hẳn vải chợ huyện.', b3=dict(CV), c3=goc.can(CX - 3.0, .6, lech=-.7),
       cast=[C('d1', M(-3.0, .6), expr='happy', act=[[0, 'gat']])], kb=K('cận dân làng ướm áo', 'ông cười', mt='sáng', am='')),
  dict(say='Chưa tan phiên, chõng hàng đã hết sạch.', b3=dict(CV, cho_vai=0), c3=goc.can(CX - 1.5, 1.3, lech=.7),
       cast=[C('thi', M(-1.5, 1.3), face=-1, expr='happy', act=[[0, 'gat']])], kb=K('cận thị bên chõng trống', 'thị mỉm cười', mt='trưa', am='nhạc bật')),
  dict(say='Thị chia tiền cho từng chị, theo đúng vạch trên thẻ tre.', b3=dict(CV, cho_vai=0), c3=goc.nghieng(CX - .5, 1.2, ben=1, xa=3.6),
       cast=[C('thi', M(-1.5, 1.3), do='tien', expr='happy', act=[[0, 'dap']]), C('bm', M(.6, 1.0), face=-1, expr='happy')], kb=K('thị chia tiền', 'thị đưa tiền', 'mẹ bé Tí', 'trưa', '')),
  dict(say='Mẹ bé Tí nắm chặt tiền. Lần đầu tiên chị tự tay làm ra bát gạo cho con.', b3=dict(CV, cho_vai=0), c3=goc.can(CX + .6, 1.0, lech=.7, xa=2.4, l=40),
       cast=[C('bm', M(.6, 1.0), face=-1, expr='happy', act=[[0, 'gat']])], kb=K('cận mẹ bé Tí xúc động', 'chị rưng rưng', mt='trưa', am='nhạc ấm')),
 ],
 [
  dict(say='Lái buôn chợ huyện ghé vào, sờ mặt vải, gật gù.', b3=dict(CV), c3=goc.trung(CX + 2.2, 1.0, lech=-.8, xa=4.6),
       cast=[C('lb', M(1.2, 1.0), expr='happy', act=[[0, 'gat']]), C('thi', M(3.2, 1.1), face=-1, expr='normal')], kb=K('lái buôn xem vải', 'ông xoa mặt vải', 'thị', 'chiều ngày 134', '')),
  dict(say='Ông đặt năm mươi tấm vải nâu, mang lên bán ở chợ tỉnh.', b3=dict(CV), c3=goc.can(CX + 1.2, 1.0, lech=-.7),
       cast=[C('lb', M(1.2, 1.0), tay='chi', expr='happy', act=[[0, 'gat']])], kb=K('cận lái buôn đặt hàng', 'ông giơ năm ngón tay', mt='chiều', am='')),
  dict(say='Rồi ông nói nhỏ. Nhà Chánh Hợi đã dặn các chủ đò, chủ xe không được chở hàng cho xóm ngụ cư.', b3=dict(CV), c3=goc.can(CX + 1.2, 1.0, lech=.8, xa=2.3, l=40),
       cast=[C('lb', M(1.2, 1.0), face=-1, expr='sad', act=[[1, 'lac']])], kb=K('cận lái buôn hạ giọng', 'ông liếc quanh', mt='chiều', am='nhạc căng')),
  dict(say='Ông lái đò đứng cạnh, im lặng. Ông chỉ có một chiếc đò nhỏ.', b3=dict(CV), c3=goc.can(CX + 4.2, 1.0, lech=.7),
       cast=[C('ld', M(4.2, 1.0), face=-1, expr='sad')], kb=K('cận ông lái đò', 'ông cúi đầu', mt='chiều', am='')),
  dict(say='Thị nhìn tôi. Năm mươi tấm vải, chợ tỉnh cách hơn ba mươi cây số.', b3=dict(CV), c3=goc.can(CX + 3.2, 1.1, lech=-.7),
       cast=[C('thi', M(3.2, 1.1), expr='sad', act=[[0, 'lac']])], kb=K('cận thị lo lắng', 'thị nhìn Tràng', mt='chiều', am='')),
  dict(say='Lù ở xưởng chạy sang, nắm chặt tay. Không ai chở thì mình tự gánh đi.', b3=dict(CV), c3=goc.can(CX - 5.0, .8, lech=.7),
       cast=[C('lu', M(-5.0, .8), face=-1, expr='angry', act=[[1, 'dap']])], kb=K('cận Lù hăng hái', 'Lù nắm tay', mt='chiều', am='')),
  dict(say='Tôi nhìn con đường đất chạy dọc bãi bồi. Muốn bán được xa, chúng tôi phải tự mở lấy đường.', b3=dict(CV), c3=goc.thap(CX - 3.0, .6),
       cast=[C('toi', M(-3.0, .6), tay='chi', expr='happy', act=[[1, 'vay']])], kb=K('góc thấp Tràng quyết', 'Tràng nhìn ra con đường', mt='hoàng hôn', am='nhạc bật, CÒN TIẾP')),
 ],
]

KIEM = ['Nối móc câu tập 29: tối 115 ở xóm, thị lôi khung cửi cũ của bà cụ Tứ (mọt ăn gãy 1 chân), muốn dạy các chị dệt vải.',
        'Giữ dữ kiện cũ: bác Thọ (gỗ, búa), Lù, Khoát, mẹ bé Tí, bà hàng nước, bà hàng xóm, ông già xóm đồi (đổi hàng lấy rổ), máy xay bánh to bánh nhỏ (tập 17), chợ bãi bồi đất công (tập 26), thẻ tre khắc vạch chia theo công (tập 25–27), lái buôn chợ huyện (tập 27), ông lái đò, đèn chai.',
        'Kỹ thuật hợp lý 1945: tước gai (ngâm nước cho vỏ rã, cạo lấy thớ sợi); cán bông bằng hai trục gỗ quay ngược; cung bật bông; xe sợi bằng con suốt tay → guồng xe sợi (bánh xe to + dây truyền sang con suốt nhỏ quay nhanh); khung cửi đạp go; thoi bay (ray gỗ + hai hộp thoi + dây giật, thoi gỗ ổi bịt sắt); nhuộm củ nâu.',
        'Thất bại/sửa: sợi bông chợ huyện đắt (nhà Chánh nắm) → sợi gai bãi bồi + bông đổi rổ; xe tay sợi không đều, dệt đứt sợi → guồng xe sợi; luồn thoi tay chậm, vải hẹp → thoi bay; giật mạnh thoi văng → gờ chắn + lót da trâu.',
        'Chi tiết nguyên tác: Tràng, bà cụ Tứ, thị, xóm ngụ cư (Vợ nhặt – Kim Lân, SGK Ngữ văn 12). Nhân vật hư cấu: Chánh Hợi (chỉ nhắc), lái buôn, bác Thọ, Lù, Khoát, mẹ bé Tí, bà hàng nước, ông già xóm đồi, ông lái đò. Không bạo lực.',
        'Kiểu hình 2.5D: bối cảnh 3D mới lang1945.det_vai (lán dệt ở bãi bồi x≈250: 3 khung cửi, thoi bay, guồng xe sợi, cán bông, cung bật bông, hố ngâm gai, bãi gai dại, sào phơi sợi/vải nâu, nồi nhuộm, chõng vải) + khung cửi sửa ở xóm + vải ở chợ.',
        'Móc câu tập 31 «Con đường vận chuyển»: lái buôn đặt 50 tấm vải lên chợ tỉnh (>30 cây số), nhà Chánh Hợi cấm chủ đò, chủ xe chở hàng cho xóm ngụ cư → tự mở đường vận chuyển.']
SO = ('Ngày 115–134. Tối 115: bà cụ Tứ lau khung cửi, kể ngày xưa dệt vải đổi gạo; thị: đàn bà xóm cần một cái nghề. Sáng 116: bác Thọ đẽo chân gỗ lim, bà cụ Tứ chỉ mắc go, lắp lược – nhưng không có sợi. '
      'Trưa 116: sợi bông chợ huyện đắt gấp 3 năm ngoái, toàn hàng lái buôn nhà Chánh Hợi, 1 con sợi = nửa bơ gạo. Chiều 116: Tràng thấy bãi gai dại trên đất công bãi bồi. '
      'Ngày 117–120: các chị cắt gai, ngâm hố nước 3 ngày, tước vỏ cạo lấy thớ sợi trắng, phơi sào tre; ông già xóm đồi đổi 2 bồ bông lấy 10 rổ; bác Thọ làm cán bông 2 trục gỗ quay ngược; bà cụ Tứ bật bông bằng cung tre. '
      'Ngày 120–122: xe sợi tay (bà cụ Tứ 1 con/buổi), sợi các chị không đều, thị dệt thử ở xóm đứt liên tục (<2 thước/ngày); Tràng nhớ máy xay (bánh to bánh nhỏ) → bác Thọ làm guồng xe sợi bánh tre to + dây gai truyền sang con suốt; mẹ bé Tí 6 con sợi/buổi. '
      'Ngày 123–126: Lù + Khoát dựng LÁN DỆT ở bãi bồi, bác Thọ đóng thêm 2 khung (3 khung); luồn thoi tay chậm, vải hẹp → THOI BAY (ray gỗ dài + 2 hộp thoi + dây giật, thoi gỗ ổi bịt sắt); lần đầu thị giật mạnh, thoi văng suýt trúng mẹ bé Tí → gờ chắn + lót da trâu; >10 thước/ngày, khổ rộng gấp rưỡi. '
      'Ngày 127–130: thị chia khâu (tước gai – cán bông – xe sợi – dệt), bà cụ Tứ dạy; bà hàng xóm + chị em làng bên xin học; mỗi thước khắc 1 vạch thẻ tre; tối dệt dưới đèn chai trong lán. '
      'Ngày 131–134: nhuộm củ nâu (3 lượt, 3 nắng) → vải nâu sồng; bà hàng nước may áo cánh, khăn vuông, bao thóc; phiên chợ bãi bồi 134: 1 tấm vải = 2 bơ gạo, áo cánh = 1,5 bơ, hết hàng trước tan phiên; thị chia tiền theo vạch, mẹ bé Tí lần đầu tự làm ra gạo cho con. '
      'Chiều 134: lái buôn chợ huyện đặt 50 tấm vải nâu lên chợ tỉnh (>30 cây số) nhưng nhà Chánh Hợi dặn chủ đò, chủ xe không chở hàng cho xóm ngụ cư; ông lái đò chỉ có 1 đò nhỏ – Tràng: phải tự mở đường (tập 31).')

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
          thumb=dict(text='Xưởng dệt bãi bồi', hl='dệt', sub='Xuyên không – Vợ nhặt', badge=f'TẬP {N}'),
          b3d=dict(set='xuong', xom=1, cho=1, det=1, lens_mul=1.0 if LAND else 1.25))
os.makedirs(OUT, exist_ok=True)
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w', encoding='utf-8'), ensure_ascii=False)
if __name__ == '__main__':
    for i, s in enumerate(S):
        for q in re.split(r'(?<=[.?!…])\s+', s['say']):
            if len(q.split()) > 20: print('CÂU DÀI', i, q)
        if i and S[i - 1]['c3'] == s['c3']: print('TRÙNG GÓC', i)
    print(len(S), 'cảnh', sum(len(s['say'].split()) for s in S), 'từ')
