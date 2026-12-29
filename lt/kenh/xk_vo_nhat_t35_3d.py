"""LIÊN THIÊN 2.5D – Vợ nhặt, Tập 35 «Người từ làng khác đến» (29/12/2026 lượt 10:23). Ý 31 trong dàn ý của chủ: làng lân cận đến học cách sản xuất, buôn bán.
Toàn bộ phóng tác. Bối cảnh 3D 'xuong' (lán mới tập 34) + bến tưới (tuoi, x 190) + chợ bãi bồi (cho, x −60); đống lửa đêm = lớp lửa 2D. Không có vật 3D mới.
Thất bại/sửa: người làng trên tự buộc ống bương thẳng → nước đổ ra sau → tự quan sát, buộc nghiêng → nước vào máng. Dây đồng trần của máy nhái làng Đông → chập → bọc chỉ sáp ong.
Móc câu tập 36: năm làng, mỗi làng thừa một thứ thiếu một thứ – mọi đường sông phải qua bến tỉnh, nơi hiệu buôn chờ.
python3 xk_vo_nhat_t35_3d.py <thu_muc> [landscape] -> spec.json
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'b3d'))
import goc
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
LAND = len(sys.argv) > 2 and sys.argv[2] == 'landscape'
N = 35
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
TENTAP = 'Người từ làng khác đến'
C = lambda c, w, **k: dict(c=c, w=list(w), **k)
K = lambda hd, kt, nvp='không', mt='theo nền', am='': dict(hd=hd, kt=kt, nvp=nvp, mt=mt, am=am)
CAST['td'] = dict(tag='THỢ RÈN LÀNG ĐÔNG', toc='khan', mau_toc='#2a2420', mat='rau', da='#9a6a44', ao='#4e463e', quan='#2e2a26', tapde=1)   # tập 35, hư cấu
NAMES = NAMES + ['Đông']
TX = 190                         # góc bến tưới (lang1945.tuoi_nuoc – tập 29)
T = lambda x, y: (TX + x, y)
CX = -60                         # góc chợ bãi bồi (lang1945.cho_ngheo – tập 26)
M = lambda x, y: (CX + x, y)
PL = dict(chum=1, cat=1, ranh_lua=1)
XONG = dict(PL, lan_cot=1, lan_keo=1, lo_sem=1, don_tro=1, tre_moi=1, ho_bun=1, tranh_bo=1, keo_doi=1, lan_lop=1, vach_dat=1)   # lán mới (cuối tập 34)
XONGT = dict(XONG, dem=1, dem_exp=-.55, dem_op=.2, am=.1)                                         # chạng vạng
XONGN = dict(XONG, dem=1, dem_exp=-.8, dem_op=.26, am=.14, lua=[[.5, 1.3, .05, .55, .6]])           # đêm, đống lửa trước lán
T0 = dict(dong='manh', con=1, ke=1, mang=1)
TS = dict(T0, con_quay=.9, ong='nghieng', nuoc_vao=1, nuoc_mang=1, mang_sua=1, dap=1, dap_quay=1)   # bến tưới đang chạy (tập 29)
TT = dict(T0, con_quay=.9, ong='thang', nuoc_do=1)                                                 # buộc ống thẳng: nước đổ ra sau
TTM = dict(T0, con_quay=.9, ong='thang')                                                           # máng khô
TN = dict(T0, con_quay=.9, ong='nghieng', nuoc_vao=1)                                              # buộc lại nghiêng: nước vào máng
CV = dict(cho_leu=1, cho_hang=1, cho_dau=1)                                                        # chợ phiên
CS = dict(cho_leu=1, cho_vang=1, cho_dau=1, dem=1, dem_exp=-.4, dem_op=.15)                        # chợ mờ sáng
TEN = ['Hai đoàn khách lúc chạng vạng (165)', 'Dạy hay giấu (đêm 165)', 'Nhìn thì dễ (sáng 166)', 'Tự tìm ra (166)',
       'Dây đồng trần (chiều 166)', 'Ba cái ống đấu (phiên 167)', 'Quản Tuất ở chợ (167)', 'Tiễn khách (mờ sáng 170)', 'Năm làng một dòng sông (chiều 170)']
P = [
 [
  dict(say='Tôi là người xuyên không vào thân anh Tràng.', b3=dict(XONGT), c3=goc.toan(2.6, -.2, xa=9.5, cao=3.0, lech=1.4, day=2),
       cast=[C('toi', (-1.0, .1), expr='surprised', tag=False), C('ld', (1.0, -.2), face=-1, expr='normal', tag=False), C('ln', (2.6, -.8), face=-1, expr='normal', tag=False),
             C('ln', (4.0, .1), face=-1, expr='normal', tag=False), C('ln', (5.4, -.8), face=-1, expr='normal', tag=False)],
       kb=K('toàn cảnh bãi bồi chạng vạng, khách làng trên đứng trước lán mới', 'mọi người đứng nhìn ra bến', 'ông lái đò, người làng trên', 'chạng vạng ngày 165', 'nhạc mở')),
  dict(say='Tập trước, hơn hai trăm người dựng lại lán xưởng, rồi bảy người làng trên tìm đến.', b3=dict(XONGT), c3=goc.can(-1.0, .1, lech=.8),
       cast=[C('toi', (-1.0, .1), expr='normal')], kb=K('cận Tràng', 'Tràng nhìn khách', mt='chạng vạng', am='')),
  dict(say='Đoàn người phía sau cũng vừa lên tới bãi. Đi đầu là một bác thợ rèn râu quai nón.', b3=dict(XONGT), c3=goc.lia(7.4, 4.4, y=.0, xa=5.2),
       cast=[C('td', (8.2, .0), wto=[4.6, .0], mv=.7, face=-1, expr='sad'), C('d1', (9.2, -.3), wto=[6.4, -.3], mv=.7, face=-1, expr='normal', tag=False)],
       kb=K('lia theo đoàn làng Đông đi lên bãi', 'bác thợ rèn cúi đầu bước', 'dân làng Đông', 'chạng vạng', 'tiếng chân')),
  dict(say='Bác Thọ nhận ra ngay. Đó là lò rèn làng Đông, nơi từng rèn máy nhái cho nhà Chánh.', b3=dict(XONGT), c3=goc.can(-2.8, .3, lech=.8),
       cast=[C('tho', (-2.8, .3), expr='angry', act=[[0, 'lac']])], kb=K('cận bác Thọ nhận ra', 'bác nhíu mày', mt='chạng vạng', am='nhạc căng')),
  dict(say='Lù sấn lên, quát: các người còn dám sang đây à?', b3=dict(XONGT), c3=goc.thap(1.8, .2),
       cast=[C('lu', (1.8, .2), do='bua', expr='angry', act=[[0, 'dap']])], kb=K('góc thấp Lù sấn lên', 'Lù vung búa', mt='chạng vạng', am='')),
  dict(say='Bác thợ làng Đông lặng lẽ đặt xuống đất cái máy phát cháy đen, cuộn dây còn mùi khét.', b3=dict(XONGT), c3=goc.trung(4.0, .0, lech=-.8, xa=4.6),
       cast=[C('td', (4.6, .0), face=-1, pose='cui', expr='sad'), C('lu', (2.6, .1), do='bua', expr='angry')], kb=K('bác thợ đặt máy cháy xuống', 'bác cúi đặt máy', 'Lù', 'chạng vạng', '')),
  dict(say='Bác bảo, máy hỏng, nhà Chánh bắt đền, quỵt cả tiền công. Lò làng Đông nguội cả tháng nay.', b3=dict(XONGT), c3=goc.can(4.6, .0, lech=-.8, xa=2.4, l=40),
       cast=[C('td', (4.6, .0), face=-1, expr='sad', act=[[0, 'lac']])], kb=K('cận bác thợ làng Đông', 'bác lắc đầu', mt='chạng vạng', am='nhạc trầm')),
  dict(say='Bác cúi đầu: chúng tôi sang xin lỗi, và xin học cách làm cho ra hồn.', b3=dict(XONGT), c3=goc.nghieng(3.5, .0, ben=-1, xa=3.6),
       cast=[C('td', (4.6, .0), face=-1, pose='cui', expr='sad'), C('toi', (2.4, .1), expr='normal')], kb=K('bác thợ cúi chào Tràng', 'bác cúi gập người', 'Tràng', 'chạng vạng', '')),
 ],
 [
  dict(say='Tối ấy, chúng tôi ngồi quanh đống lửa trước lán mới, khoai nướng chuyền tay.', b3=dict(XONGN), c3=goc.toan(.5, .2, xa=10.0, cao=3.2, lech=-1.0, day=2),
       cast=[C('toi', (-.8, .4), pose='ngoi', expr='normal', tag=False), C('lu', (-2.0, -.3), pose='ngoi', expr='normal', tag=False), C('tho', (-3.0, .5), pose='ngoi', expr='normal', tag=False),
             C('td', (1.8, .4), face=-1, pose='ngoi', expr='normal', tag=False), C('ln', (3.0, -.3), face=-1, pose='ngoi', expr='normal', tag=False)],
       kb=K('toàn cảnh ngồi quanh đống lửa', 'khoai chuyền tay', 'Lù, bác Thọ, khách hai làng', 'đêm 165', 'lửa lách tách')),
  dict(say='Lù nói nhỏ với tôi: dạy hết cho họ, mai họ làm ra bán tranh với mình.', b3=dict(XONGN), c3=goc.nghieng(-1.9, .1, ben=1, xa=3.4),
       cast=[C('lu', (-3.0, .1), pose='ngoi', expr='angry', act=[[0, 'lac']]), C('toi', (-.8, .1), face=-1, pose='ngoi', expr='normal')], kb=K('Lù thì thầm với Tràng', 'Lù ghé tai', 'Tràng', 'đêm', '')),
  dict(say='Bác Thọ cũng ngần ngừ. Xưa nay nghề cha truyền con nối, ít ai dạy người ngoài.', b3=dict(XONGN), c3=goc.can(-3.0, .5, lech=.8),
       cast=[C('tho', (-3.0, .5), pose='ngoi', expr='sad', act=[[0, 'lac']])], kb=K('cận bác Thọ ngồi', 'bác gãi cằm', mt='đêm', am='')),
  dict(say='Tôi nghĩ đến cái phên bị rạch, cái máy bị chép trộm hôm nào.', b3=dict(XONGN), c3=goc.can(-.8, .4, lech=-.8),
       cast=[C('toi', (-.8, .4), pose='ngoi', expr='sad')], kb=K('cận Tràng nhìn lửa', 'Tràng trầm ngâm', mt='đêm', am='nhạc trầm')),
  dict(say='Giấu kỹ đến đâu, người ta vẫn tìm cách lấy cắp. Mà lấy cắp thì chỉ được cái vỏ.', b3=dict(XONGN), c3=goc.can(-.8, .4, lech=1.0, xa=2.4, l=40),
       cast=[C('toi', (-.8, .4), pose='ngoi', expr='normal', act=[[0, 'gat']])], kb=K('cận Tràng nghĩ', 'Tràng gật nhẹ', mt='đêm', am='')),
  dict(say='Tôi bảo: một làng no, làng bên đói thì vẫn kéo sang. Nhiều làng cùng no, chẳng ai ép được ai.', b3=dict(XONGN), c3=goc.thap(-.8, .4),
       cast=[C('toi', (-.8, .4), tay='chi', expr='happy', act=[[0, 'vay']])], kb=K('góc thấp Tràng nói', 'Tràng giơ tay', mt='đêm', am='nhạc lên')),
  dict(say='Thị gật đầu: người ta đi bộ hai ngày đến đây, đâu phải để về tay không.', b3=dict(XONGN), c3=goc.can(.6, -.6, lech=-.8),
       cast=[C('thi', (.6, -.6), pose='ngoi', expr='happy', act=[[0, 'gat']])], kb=K('cận thị bên lửa', 'thị gật đầu', mt='đêm', am='')),
  dict(say='Bà cụ Tứ dúi thêm củ khoai vào tay ông cụ làng trên. Thế là xong.', b3=dict(XONGN), c3=goc.trung(4.4, .2, lech=.8, xa=4.6),
       cast=[C('me', (3.4, .2), do='ro', expr='happy'), C('ln', (5.4, .2), face=-1, pose='ngoi', expr='happy', act=[[.6, 'gat']])], kb=K('bà cụ Tứ đưa khoai cho khách', 'bà dúi khoai', 'người làng trên', 'đêm', 'nhạc ấm')),
 ],
 [
  dict(say='Sáng hôm sau, tôi dẫn người làng trên ra bến tưới, nơi guồng ống bương đang quay.', b3=dict(TS), c3=goc.toan(TX, 1.4, xa=10, cao=3.4, lech=2.0, day=3),
       cast=[C('toi', T(-3.2, 1.0), expr='normal', tag=False), C('ln', T(-1.6, 1.2), expr='happy', tag=False), C('ln', T(.0, 1.0), expr='happy', tag=False), C('ln', T(1.6, 1.2), face=-1, expr='happy', tag=False)],
       kb=K('toàn cảnh bến tưới, guồng quay', 'khách đứng xem guồng', 'người làng trên', 'sáng ngày 166', 'tiếng nước')),
  dict(say='Nước đổ vào máng, chảy rì rào về ruộng thử. Họ đứng xem, tấm tắc mãi.', b3=dict(TS), c3=goc.dac_ta(TX - .5, 4.6, 2.5, 5.6, .7, 30),
       cast=[], kb=K('đặc tả nước đổ vào máng', 'nước tràn máng', mt='sáng', am='nước rì rào')),
  dict(say='Một người vỗ đùi: nhìn thế này thì về làm được ngay.', b3=dict(TS), c3=goc.can(T(-1.6, 1.2)[0], 1.2, lech=-.8),
       cast=[C('ln', T(-1.6, 1.2), expr='happy', act=[[0, 'nhay']])], kb=K('cận người làng trên', 'anh vỗ đùi', mt='sáng', am='')),
  dict(say='Tôi bảo bác Thọ tháo hết ống bương xuống, để chính họ tự buộc lại.', b3=dict(TS), c3=goc.nghieng(TX + 2.4, 1.1, ben=-1, xa=3.6),
       cast=[C('tho', T(3.5, 1.2), face=-1, expr='surprised'), C('toi', T(1.3, 1.0), expr='normal', act=[[0, 'gat']])], kb=K('Tràng dặn bác Thọ', 'Tràng chỉ guồng', 'bác Thọ', 'sáng', '')),
  dict(say='Họ buộc rất chắc, ống nào cũng thẳng tắp theo nan guồng.', b3=dict(TTM, con_quay=0), c3=goc.trung(TX - 1.0, 2.2, lech=.8, xa=4.6),
       cast=[C('ln', T(-2.0, 2.2), pose='cui', expr='normal', act=[[0, 'dap']]), C('ln', T(.0, 2.2), face=-1, pose='cui', expr='normal', act=[[.4, 'dap']])], kb=K('hai người làng trên buộc ống', 'tay siết lạt', mt='trưa', am='tiếng lạt')),
  dict(say='Thả guồng, guồng quay đều. Nhưng lên tới đỉnh, nước lại đổ ào ra sau, rơi tõm xuống sông.', b3=dict(TT), c3=goc.dac_ta(TX + .5, 5.2, 2.2, 6.0, .6, 30),
       cast=[], kb=K('đặc tả đỉnh guồng, nước đổ ra sau', 'nước rơi xuống sông', mt='trưa', am='nước ào')),
  dict(say='Máng khô không. Mấy người làng trên nhìn nhau, gãi đầu.', b3=dict(TTM), c3=goc.can(T(.0, 1.0)[0], 1.0, lech=.8),
       cast=[C('ln', T(.0, 1.0), face=-1, expr='sad', act=[[0, 'lac']])], kb=K('cận người làng trên', 'anh gãi đầu', mt='trưa', am='')),
  dict(say='Lù đứng sau tôi, cười khẩy. Tôi lườm nó một cái.', b3=dict(TTM), c3=goc.can(T(-4.0, 1.2)[0], 1.2, lech=-.8),
       cast=[C('lu', T(-4.0, 1.2), expr='smug', act=[[0, 'lac']])], kb=K('cận Lù cười khẩy', 'Lù khoanh tay', mt='trưa', am='')),
 ],
 [
  dict(say='Tôi không nói đáp án. Tôi chỉ bảo họ ngồi xuống, nhìn theo từng ống bương.', b3=dict(TTM), c3=goc.can(T(-2.2, 1.0)[0], 1.0, lech=.8),
       cast=[C('toi', T(-2.2, 1.0), tay='chi', expr='normal', act=[[0, 'gat']])], kb=K('cận Tràng', 'Tràng chỉ lên guồng', mt='trưa', am='')),
  dict(say='Ông cụ làng trên ngồi xem hết ba vòng, rồi tự đập đùi.', b3=dict(TTM), c3=goc.trung(TX - .2, 1.0, lech=-.8, xa=4.6),
       cast=[C('ln', T(-1.2, 1.0), pose='ngoi', expr='normal'), C('ln', T(.8, 1.0), face=-1, pose='ngoi', expr='surprised', act=[[1.6, 'nhay']])], kb=K('hai người ngồi nhìn guồng', 'ông cụ đập đùi', mt='chiều', am='')),
  dict(say='Ống buộc thẳng thì chưa tới đỉnh đã chúc miệng. Phải buộc nghiêng, đến đỉnh mới đổ.', b3=dict(TTM), c3=goc.can(T(.8, 1.0)[0], 1.0, lech=.8, xa=2.4, l=40),
       cast=[C('ln', T(.8, 1.0), face=-1, pose='ngoi', tay='chi', expr='happy', act=[[0, 'vay']])], kb=K('cận ông cụ làng trên giảng lại', 'ông giơ tay nghiêng', mt='chiều', am='nhạc bật')),
  dict(say='Đúng cái lỗi tôi mắc hôm làm guồng đầu tiên. Họ tự thấy, chỉ mất một buổi.', b3=dict(TTM), c3=goc.thap(T(-2.2, 1.0)[0], 1.0),
       cast=[C('toi', T(-2.2, 1.0), expr='happy', act=[[0, 'gat']])], kb=K('góc thấp Tràng mỉm cười', 'Tràng gật đầu', mt='chiều', am='')),
  dict(say='Họ tháo ra buộc lại, ống nào cũng lệch một góc như nhau.', b3=dict(TTM, con_quay=0), c3=goc.trung(TX + 1.0, 2.2, lech=-.8, xa=4.6),
       cast=[C('ln', T(.0, 2.2), pose='cui', expr='happy', act=[[0, 'dap']]), C('ln', T(2.0, 2.2), face=-1, pose='cui', expr='happy', act=[[.4, 'dap']])], kb=K('buộc lại ống nghiêng', 'tay siết lạt', mt='chiều', am='tiếng lạt')),
  dict(say='Lần này nước đổ trúng vào máng. Người làng trên reo lên như trẻ con.', b3=dict(TN), c3=goc.dac_ta(TX - .5, 4.6, 2.5, 5.6, .7, 30),
       cast=[], kb=K('đặc tả nước đổ trúng máng', 'nước vào máng', mt='chiều', am='tiếng reo')),
  dict(say='Ông cụ khắc lên thanh tre: vành guồng mấy sải, ống bương mấy đốt, nghiêng mấy ngón tay.', b3=dict(TN), c3=goc.can(T(3.0, 1.2)[0], 1.2, lech=-.8),
       cast=[C('ln', T(3.0, 1.2), face=-1, do='so', expr='normal', act=[[0, 'dap']])], kb=K('cận ông cụ khắc thanh tre', 'ông khắc vạch', mt='chiều', am='')),
  dict(say='Ông bảo, sông làng trên hẹp mà xiết, không cần kè, nhưng bờ cao, guồng phải to hơn.', b3=dict(TN), c3=goc.can(T(3.0, 1.2)[0], 1.2, lech=.8, xa=2.4, l=40),
       cast=[C('ln', T(3.0, 1.2), face=-1, do='so', expr='normal', act=[[0, 'gat']])], kb=K('cận ông cụ tính toán', 'ông gật gù', mt='chiều', am='')),
 ],
 [
  dict(say='Chiều ấy, bác thợ làng Đông ngồi cùng bác Thọ, gỡ từng vòng dây của cái máy cháy.', b3=dict(XONG), c3=goc.trung(-1.6, .2, lech=.8, xa=4.6),
       cast=[C('tho', (-2.6, .2), pose='ngoi', expr='normal', act=[[0, 'dap']]), C('td', (-.6, .2), face=-1, pose='ngoi', expr='normal', act=[[.5, 'dap']])], kb=K('hai bác thợ ngồi gỡ máy', 'tay gỡ dây', 'thợ rèn làng Đông', 'chiều 166', '')),
  dict(say='Dây đồng trần, quấn sát nhau. Điện không chạy hết vòng mà đi tắt qua chỗ chạm.', b3=dict(XONG), c3=goc.can(-2.6, .2, lech=-.8),
       cast=[C('tho', (-2.6, .2), pose='ngoi', tay='chi', expr='normal', act=[[0, 'gat']])], kb=K('cận bác Thọ giảng', 'bác chỉ cuộn dây', mt='chiều', am='')),
  dict(say='Đi tắt thì dây nóng lên, cháy khét, đèn không sáng.', b3=dict(XONG), c3=goc.can(-.6, .2, lech=.8, xa=2.4, l=40),
       cast=[C('td', (-.6, .2), face=-1, pose='ngoi', expr='sad', act=[[0, 'lac']])], kb=K('cận bác thợ làng Đông', 'bác thở dài', mt='chiều', am='')),
  dict(say='Tôi đưa bác cuộn dây bọc chỉ tẩm sáp ong, do thị và các chị quấn từng sải.', b3=dict(XONG), c3=goc.nghieng(1.0, .3, ben=1, xa=3.6),
       cast=[C('toi', (2.1, .3), face=-1, do='ro', expr='normal'), C('td', (-.1, .3), expr='normal')], kb=K('Tràng đưa cuộn dây', 'Tràng trao rổ dây', 'thợ rèn làng Đông', 'chiều', '')),
  dict(say='Bác thợ làng Đông sờ lớp chỉ, lắc đầu: có thế mà tôi nghĩ không ra.', b3=dict(XONG), c3=goc.can(-.1, .3, lech=-.8),
       cast=[C('td', (-.1, .3), expr='surprised', act=[[0, 'lac']])], kb=K('cận bác thợ ngạc nhiên', 'bác lắc đầu cười', mt='chiều', am='')),
  dict(say='Bác hứa, mỗi phiên chợ sẽ gánh sang than củi và sắt vụn của làng Đông.', b3=dict(XONG), c3=goc.thap(-.1, .3),
       cast=[C('td', (-.1, .3), expr='happy', act=[[0, 'gat']])], kb=K('góc thấp bác thợ hứa', 'bác vỗ ngực', mt='chiều', am='nhạc ấm')),
  dict(say='Xưởng đang thiếu sắt từ sau đêm cháy. Bác Thọ cười, đấm vai bác thợ một cái.', b3=dict(XONG), c3=goc.trung(-1.2, .3, lech=-.8, xa=4.6),
       cast=[C('tho', (-2.2, .3), expr='happy', act=[[0, 'dap']]), C('td', (-.2, .3), face=-1, expr='happy')], kb=K('hai bác thợ cười', 'bác Thọ đấm vai', 'thợ rèn làng Đông', 'chiều', 'tiếng cười')),
 ],
 [
  dict(say='Phiên chợ hôm sau, người hai làng theo thị ra chợ bãi bồi.', b3=dict(CV), c3=goc.toan(CX, 1.0, xa=10, cao=3.4, lech=-1.6, day=2),
       cast=[C('thi', M(-3.0, .8), expr='happy', tag=False), C('ln', M(-1.4, .2), expr='normal', tag=False), C('td', M(.2, .9), expr='normal', tag=False), C('ln', M(1.8, .2), face=-1, expr='normal', tag=False)],
       kb=K('toàn cảnh chợ bãi bồi đông người', 'thị dẫn khách đi', 'người hai làng', 'phiên chợ ngày 167', 'tiếng chợ')),
  dict(say='Họ hỏi: chợ làng chúng tôi thì có, nhưng lái buôn cứ ép giá, đong gian.', b3=dict(CV), c3=goc.can(M(-1.4, 1.0)[0], 1.0, lech=-.8),
       cast=[C('ln', M(-1.4, 1.0), expr='sad', act=[[0, 'lac']])], kb=K('cận người làng trên', 'anh than thở', mt='ngày', am='')),
  dict(say='Thị chỉ lên cột đấu chung giữa chợ, ống bương khắc vạch năm bơ, mười bơ.', b3=dict(CV), c3=goc.dac_ta(CX, 1.95, 1.3, 2.3, .3, 38),
       cast=[], kb=K('đặc tả cột đấu chung', 'ống bương khắc vạch', mt='ngày', am='')),
  dict(say='Ai đến chợ cũng đong bằng ống này, giá đổi ghi trên thẻ tre, không ai đong gian được.', b3=dict(CV), c3=goc.can(M(-2.0, 1.0)[0], 1.0, lech=.8),
       cast=[C('thi', M(-2.0, 1.0), tay='chi', expr='normal', act=[[0, 'gat']])], kb=K('cận thị giải thích', 'thị chỉ cột đấu', mt='ngày', am='')),
  dict(say='Bác Thọ khắc thêm ba ống đấu y hệt, mỗi làng mang về một ống.', b3=dict(CV), c3=goc.can(M(2.4, 1.0)[0], 1.0, lech=-.8),
       cast=[C('tho', M(2.4, 1.0), face=-1, do='ong_tre', expr='happy', act=[[0, 'dap']])], kb=K('cận bác Thọ khắc ống đấu', 'bác khắc vạch', mt='ngày', am='tiếng dao')),
  dict(say='Tôi bảo, đấu ba làng bằng nhau, thì một bơ gạo làng này đúng bằng một bơ làng kia.', b3=dict(CV), c3=goc.thap(M(.6, 1.0)[0], 1.0),
       cast=[C('toi', M(.6, 1.0), expr='happy', act=[[0, 'vay']])], kb=K('góc thấp Tràng', 'Tràng giơ tay', mt='ngày', am='nhạc lên')),
 ],
 [
  dict(say='Gần trưa, quản Tuất xuất hiện ở đầu chợ, hai gia nhân theo sau.', b3=dict(CV), c3=goc.lia(M(8.0, 1)[0], M(4.8, 1)[0], y=1.0, xa=5.0),
       cast=[C('tu', M(8.6, 1.0), wto=[CX + 4.8, 1.0], mv=.7, face=-1, expr='smug'), C('gn', M(10.2, .8), wto=[CX + 6.4, .8], mv=.7, face=-1, expr='normal', tag=False)],
       kb=K('lia theo quản Tuất vào chợ', 'Tuất chắp tay sau lưng', 'gia nhân', 'gần trưa 167', 'nhạc căng')),
  dict(say='Hắn hất hàm bảo người làng trên: lý trưởng làng các người là chỗ họ hàng với ông Chánh.', b3=dict(CV), c3=goc.can(M(4.8, 1.0)[0], 1.0, lech=-.8),
       cast=[C('tu', M(4.8, 1.0), face=-1, expr='smug', act=[[0, 'lac']])], kb=K('cận quản Tuất hất hàm', 'Tuất vênh mặt', mt='trưa', am='')),
  dict(say='Về mà làm guồng, làm chợ, rồi xem có yên được không.', b3=dict(CV), c3=goc.thap(M(4.8, 1.0)[0], 1.0),
       cast=[C('tu', M(4.8, 1.0), face=-1, tay='chi', expr='angry', act=[[0, 'vay']])], kb=K('góc thấp quản Tuất dọa', 'Tuất chỉ tay', mt='trưa', am='nhạc căng')),
  dict(say='Ông cụ làng trên chống gậy, đáp chậm rãi: ruộng làng tôi là ruộng công.', b3=dict(CV), c3=goc.can(M(2.4, 1.0)[0], 1.0, lech=.8),
       cast=[C('ln', M(2.4, 1.0), do='gay', expr='normal', act=[[0, 'gat']])], kb=K('cận ông cụ làng trên', 'ông chống gậy', mt='trưa', am='')),
  dict(say='Làng tôi không lĩnh canh nhà ai. Guồng dựng trên sông làng, chẳng nợ ai một hạt thóc.', b3=dict(CV), c3=goc.nghieng(M(3.6, 1.0)[0], 1.0, ben=1, xa=3.6),
       cast=[C('ln', M(2.5, 1.0), do='gay', expr='angry', act=[[0, 'dap']]), C('tu', M(4.7, 1.0), face=-1, expr='sad')], kb=K('ông cụ đối mặt quản Tuất', 'ông gõ gậy', 'quản Tuất', 'trưa', '')),
  dict(say='Bác thợ làng Đông bước lên: tiền công rèn máy, ông Chánh còn nợ tôi đấy.', b3=dict(CV), c3=goc.can(M(6.2, .9)[0], .9, lech=-.8),
       cast=[C('td', M(6.2, .9), face=-1, expr='angry', act=[[0, 'dap']])], kb=K('cận bác thợ làng Đông', 'bác chống nạnh', mt='trưa', am='')),
  dict(say='Tuất đỏ mặt, phất tay áo bỏ đi giữa tiếng cười của cả chợ.', b3=dict(CV), c3=goc.lia(M(4.8, 1)[0], M(8.2, 1)[0], y=1.0, xa=5.0),
       cast=[C('tu', M(4.8, 1.0), wto=[CX + 8.6, 1.2], mv=.8, expr='angry')], kb=K('lia theo Tuất bỏ đi', 'Tuất phất tay áo', mt='trưa', am='tiếng cười')),
 ],
 [
  dict(say='Ba ngày sau, trời mờ sáng, ông lái đò ghé đò vào bến chợ.', b3=dict(CS), c3=goc.toan(CX + 3.0, 1.0, xa=10, cao=3.4, lech=1.6, day=2),
       cast=[C('ld', M(6.2, 1.0), face=-1, expr='normal', tag=False), C('ln', M(3.2, .6), expr='normal', tag=False), C('td', M(1.6, 1.0), expr='normal', tag=False), C('toi', M(-.2, .6), expr='normal', tag=False)],
       kb=K('toàn cảnh bến chợ mờ sáng', 'mọi người ra bến', 'ông lái đò, khách hai làng', 'mờ sáng ngày 170', 'tiếng nước')),
  dict(say='Người làng trên gánh theo ống đấu, thanh tre khắc số đo và một bó ống bương mẫu.', b3=dict(CS), c3=goc.trung(CX + 3.6, 1.0, lech=-.8, xa=4.6),
       cast=[C('ln', M(2.6, 1.0), do='ganh', expr='happy'), C('ln', M(4.6, 1.0), do='ong_tre', expr='happy', tag=False)], kb=K('người làng trên gánh đồ', 'hai người gánh', mt='mờ sáng', am='')),
  dict(say='Mỗi người đã tự tay buộc ống, tự đong đấu. Không cần giấy, nghề nằm trong tay.', b3=dict(CS), c3=goc.can(M(-.2, .6)[0], .6, lech=.8),
       cast=[C('toi', M(-.2, .6), expr='happy', act=[[0, 'gat']])], kb=K('cận Tràng', 'Tràng mỉm cười', mt='mờ sáng', am='')),
  dict(say='Người làng Đông gánh về cuộn dây bọc chỉ, hẹn phiên sau mang than sang.', b3=dict(CS), c3=goc.can(M(1.6, 1.0)[0], 1.0, lech=-.8),
       cast=[C('td', M(1.6, 1.0), do='ganh', expr='happy', act=[[0, 'gat']])], kb=K('cận bác thợ làng Đông gánh dây', 'bác gật đầu', mt='mờ sáng', am='')),
  dict(say='Ông cụ làng trên nắm tay tôi: mùa sau làng tôi có guồng, sẽ chở khoai xuống đổi vải.', b3=dict(CS), c3=goc.nghieng(CX + 1.0, .8, ben=-1, xa=3.6),
       cast=[C('ln', M(2.1, .8), face=-1, do='gay', expr='happy'), C('toi', M(-.1, .8), expr='happy', act=[[0, 'gat']])], kb=K('ông cụ nắm tay Tràng', 'hai người bắt tay', 'người làng trên', 'mờ sáng', 'nhạc ấm')),
  dict(say='Thị nhẩm tính: làng trên thừa khoai, làng Đông thừa sắt, xóm mình thừa vải.', b3=dict(CS), c3=goc.can(M(-2.0, .8)[0], .8, lech=.8),
       cast=[C('thi', M(-2.0, .8), expr='normal', act=[[0, 'gat'], [1.4, 'gat']])], kb=K('cận thị nhẩm tính', 'thị đếm ngón tay', mt='mờ sáng', am='')),
  dict(say='Đò rời bến. Tôi đứng nhìn theo mãi.', b3=dict(CS), c3=goc.toan(CX + 2.0, 1.0, xa=10.5, cao=3.6, lech=-1.4, day=2),
       cast=[C('toi', M(.6, .6), expr='sad', tag=False), C('thi', M(-1.4, .8), expr='normal', tag=False)], kb=K('toàn cảnh bến, đò đi xa', 'Tràng và thị nhìn theo', 'thị', 'sáng', 'nhạc trầm')),
 ],
 [
  dict(say='Chiều ấy, ông lái đò quay về, kể dọc sông đâu đâu cũng nghe chuyện bãi bồi.', b3=dict(XONGT), c3=goc.trung(.4, .2, lech=-.8, xa=4.6),
       cast=[C('ld', (1.4, .2), face=-1, expr='happy', act=[[0, 'vay']]), C('toi', (-.6, .2), expr='normal')], kb=K('ông lái đò kể chuyện', 'ông khoa tay', 'Tràng', 'chiều 170', '')),
  dict(say='Làng chài muốn đổi cá khô, làng gốm bên kia đồi muốn đổi chum vại.', b3=dict(XONGT), c3=goc.can(1.4, .2, lech=.8),
       cast=[C('ld', (1.4, .2), face=-1, expr='happy', act=[[0, 'gat']])], kb=K('cận ông lái đò', 'ông đếm ngón tay', mt='chiều', am='')),
  dict(say='Năm làng, mỗi làng thừa một thứ, lại thiếu một thứ.', b3=dict(XONGT), c3=goc.can(-.6, .2, lech=-.8),
       cast=[C('toi', (-.6, .2), expr='normal', act=[[0, 'gat']])], kb=K('cận Tràng nghĩ', 'Tràng nhìn sông', mt='chạng vạng', am='')),
  dict(say='Tôi chợt hiểu, giờ thứ còn thiếu là một sợi dây nối các làng với nhau.', b3=dict(XONGT), c3=goc.thap(-.6, .2),
       cast=[C('toi', (-.6, .2), expr='happy')], kb=K('góc thấp Tràng', 'Tràng ngẩng lên', mt='chạng vạng', am='nhạc lên')),
  dict(say='Nhưng mọi đường sông đều phải qua bến tỉnh, nơi hiệu buôn đang chờ sẵn.', b3=dict(XONGT), c3=goc.can(-.6, .2, lech=1.0, xa=2.4, l=40),
       cast=[C('toi', (-.6, .2), expr='surprised')], kb=K('cận Tràng chợt lo', 'Tràng nhíu mày', mt='chạng vạng', am='nhạc treo, CÒN TIẾP')),
 ],
]

KIEM = ['Nối móc câu tập 34: chạng vạng ngày 165, ông lái đò chở 7 người làng trên mạn ngược xin học làm guồng; phía sau còn một đoàn người nữa xuống bến (đoàn làng Đông).',
        'Giữ dữ kiện cũ: lò rèn làng Đông (hư cấu) từng làm máy nhái cho nhà Chánh, quấn dây đồng trần nên chập, cuộn dây bốc khói (tập 23); dây đồng bọc chỉ tẩm sáp ong do thị và các chị quấn (tập 23); bến tưới guồng ống bương, buộc thẳng thì nước đổ ra sau, buộc nghiêng thì vào máng (tập 29); cột đấu chung ống bương khắc vạch 5 và 10 bơ ở chợ bãi bồi (tập 26); xưởng thiếu sắt sau đêm cháy (tập 33); lán mới lợp nửa mái (tập 34).',
        'Kỹ thuật hợp lý 1945: guồng ống bương (góc buộc ống quyết định điểm đổ nước); dây đồng trần quấn sát nhau → chập (dòng đi tắt, nóng, cháy) → bọc chỉ tẩm sáp ong cách điện; đấu đong chung cùng chuẩn cho nhiều chợ.',
        'Thất bại/sửa: người làng trên tự buộc ống thẳng → nước đổ ra sau sông, máng khô → tự quan sát ba vòng, tìm ra phải buộc nghiêng → nước vào máng.',
        'Kinh tế: dạy nghề không giấu; làng Đông đổi than củi + sắt vụn lấy cách quấn dây; 3 ống đấu chung cho 3 làng; làng trên hẹn mùa sau chở khoai đổi vải.',
        'Chi tiết nguyên tác: Tràng, thị, bà cụ Tứ, xóm ngụ cư (Vợ nhặt – Kim Lân, SGK Ngữ văn 12). Nhân vật hư cấu: Chánh Hợi (chỉ nhắc), quản Tuất, gia nhân, bác Thọ, Lù, ông lái đò, người làng trên, thợ rèn làng Đông, lý trưởng làng trên (chỉ nhắc).',
        'Kiểu hình 2.5D: xưởng (lán mới XONG, đêm có đống lửa lớp 2D), bến tưới (x 190), chợ bãi bồi (x −60); không có vật 3D mới.',
        'Móc câu tập 36 «Một mạng lưới trao đổi»: chiều 170, năm làng mỗi làng thừa một thứ thiếu một thứ (làng trên khoai, làng Đông sắt, xóm vải, làng chài cá khô, làng gốm chum vại); mọi đường sông phải qua bến tỉnh, nơi hiệu buôn chờ.']
SO = ('Ngày 165–170. Chạng vạng 165: đoàn thứ hai là người LÀNG ĐÔNG, đi đầu là THỢ RÈN LÀNG ĐÔNG (cast td, râu quai nón, tạp dề) mang theo cái máy phát nhái cháy đen; nhà Chánh bắt đền, quỵt tiền công, lò làng Đông nguội cả tháng; sang xin lỗi và xin học. Lù quát, bác Thọ nhận ra. '
      'Đêm 165 bên đống lửa trước lán mới: Lù sợ dạy rồi bị tranh mối, bác Thọ ngần ngừ (nghề cha truyền con nối); Tràng quyết dạy: «một làng no, làng bên đói thì vẫn kéo sang; nhiều làng cùng no, chẳng ai ép được ai». '
      'Sáng 166 ở bến tưới: Tràng để người làng trên tự tháo và tự buộc ống bương – buộc thẳng, nước đổ ra sau; ông cụ làng trên tự tìm ra phải buộc nghiêng; khắc số đo lên thanh tre (vành mấy sải, ống mấy đốt, nghiêng mấy ngón tay); sông làng trên hẹp xiết, không cần kè, bờ cao, guồng phải to hơn. '
      'Chiều 166 ở xưởng: bác Thọ + thợ làng Đông gỡ máy nhái (dây trần chập); Tràng đưa cuộn dây bọc chỉ sáp ong; làng Đông hứa mỗi phiên gánh than củi + sắt vụn sang. '
      'Phiên 167: bác Thọ khắc thêm 3 ống đấu chung y hệt cột đấu chợ bãi bồi, mỗi làng mang 1; quản Tuất dọa người làng trên (lý trưởng làng trên là họ hàng Chánh Hợi); ông cụ làng trên: ruộng làng là ruộng công, không lĩnh canh nhà ai; thợ làng Đông đòi nợ tiền công; Tuất bỏ đi giữa tiếng cười. '
      'Mờ sáng 170: tiễn khách ở bến chợ (ống đấu, thanh tre số đo, bó ống bương mẫu, cuộn dây bọc chỉ); làng trên hẹn mùa sau chở khoai đổi vải. Chiều 170: ông lái đò kể làng chài muốn đổi cá khô, làng gốm bên kia đồi muốn đổi chum vại; mọi đường sông phải qua bến tỉnh (hiệu buôn) – tập 36.')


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
          thumb=dict(text='Người làng khác', hl='làng khác', sub='Xuyên không – Vợ nhặt', badge=f'TẬP {N}'),
          b3d=dict(set='xuong', chay=1, dung=1, tuoi=1, cho=1, lens_mul=1.0 if LAND else 1.25))
os.makedirs(OUT, exist_ok=True)
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w', encoding='utf-8'), ensure_ascii=False)
if __name__ == '__main__':
    for i, s in enumerate(S):
        for q in re.split(r'(?<=[.?!…])\s+', s['say']):
            if len(q.split()) > 20: print('CÂU DÀI', i, q)
        if i and S[i - 1]['c3'] == s['c3']: print('TRÙNG GÓC', i)
    print(len(S), 'cảnh', sum(len(s['say'].split()) for s in S), 'từ')
