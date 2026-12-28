"""LIÊN THIÊN 2.5D – Vợ nhặt, Tập 33 «Một đêm cháy lớn» (28/12/2026 lượt 10:23). Ý 29 trong dàn ý của chủ: kho và xưởng bị đốt; nhiều người mất việc, làng khủng hoảng.
Toàn bộ phóng tác. Bối cảnh 3D 'xuong' + xom + den_tre/pha (hộp máy ở guồng) + VẬT MỚI tập 33 (lang1945.chay_lan): chum nước, cát, rãnh, mái sém, lán cháy rụi, kho cháy, can dầu, sắt trên tro; lửa + khói 2D (lt_3d.fire_svg).
Thất bại/sửa: phòng lửa (chum nước, cát, rãnh, canh đêm) → kẻ lạ đốt từ phía sau lúc người canh ra bến → hắt nước vào lửa dầu thì lửa loang → phủ cát/đất dập lửa dưới đất, bỏ lán, cứu người + đồ quý, dội ướt rơm/tre giữ bến.
Móc câu tập 34: Tràng nhờ ông mõ rao ai muốn dựng lại xưởng thì sáng mai ra bãi bồi – không biết có mấy người đến.
python3 xk_vo_nhat_t32_3d.py <thu_muc> [landscape] -> spec.json
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'b3d'))
import goc
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
LAND = len(sys.argv) > 2 and sys.argv[2] == 'landscape'
N = 33
# CAST chép nguyên từ tập 32 (_khung_tap + lu/tho/mo/bh/bn/d1–d3/tb/kt/lb/nl)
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
CAST['hb'] = dict(tag='CHỦ HIỆU BUÔN', toc='khan', mau_toc='#141418', mat='ria', da='#e0bc98', ao='#2a3a4a', quan='#efe8d8', dai=True, beo=1)   # tập 31, hư cấu
CAST['nl'] = dict(tag='NGƯỜI BÁN TRE', toc='non', mau_toc='#5a4a30', mat='ria', da='#b0845a', ao='#4a3e34', quan='#2e2a26')
CAST['tm'] = dict(tag='CHỦ THUYỀN MUỐI', toc='khan', mau_toc='#2a221c', mat='rau', da='#8a5a38', ao='#3e4a52', quan='#3a3630')   # tập 32, hư cấu
NAMES = NAMES + ['Thọ', 'Khoát']
TENTAP = 'Một đêm cháy lớn'
C = lambda c, w, **k: dict(c=c, w=list(w), **k)
K = lambda hd, kt, nvp='không', mt='theo nền', am='': dict(hd=hd, kt=kt, nvp=nvp, mt=mt, am=am)
XO = 60                          # góc xóm ngụ cư (lang1945.xom_dien)
X = lambda x, y: (XO + x, y)
XN = dict(dem=1, dem_exp=-.75, dem_op=.24)                                                       # xưởng tối (trăng)
PL = dict(chum=1, cat=1, ranh_lua=1, kho_vai=1)                                                  # đồ phòng lửa đã làm (156)
XD = dict(PL)                                                                                    # sân xưởng ngày, có chum/cát/rãnh
XNP = dict(XN, **PL)                                                                             # đêm canh, có đồ phòng lửa
LUA0 = [[-3.0, 5.4, 3.2, 2.2, 1.4]]                                                              # lửa mới bén mái sau
LUA1 = [[-3.0, 4.5, 3.0, 2.6, 2.2], [-.3, 4.3, 3.4, 2.8, 2.8], [2.4, 4.5, 3.0, 2.4, 2.2]]           # cháy rực cả mái
LUA2 = LUA1 + [[2.9, 3.1, .5, 1.8, 1.8]]                                                         # lan xuống góc kho
CH0 = dict(XNP, dem_op=.3, am=.08, lua=LUA0)
CH1 = dict(XNP, dem_op=.3, am=.16, mai_sem=1, lua=LUA1, khoi_den=[[-1.0, 4.4, 4.0, 1.6]])
CH2 = dict(CH1, lua=LUA2, kho_vai=0, kho_chay=1)
SUP = dict(XN, dem_op=.3, am=.14, chum=1, cat=1, ranh_lua=1, chay_xong=1, kho_chay=1,
           lua=[[-2.6, 4.2, .2, 3.0, 1.6], [1.0, 4.4, .2, 3.2, 2.0]], khoi_den=[[-.5, 4.2, 1.5, 1.6]])
TRO = dict(chum=1, cat=1, ranh_lua=1, chay_xong=1, kho_chay=1, khoi_den=[[-1.6, 4.0, .3, 1.0], [2.6, 3.4, .3, .8]])
TRON = dict(XN, chum=1, cat=1, ranh_lua=1, chay_xong=1, kho_chay=1, khoi_den=[[-1.6, 4.0, .3, .7]])
TEN = ['Mùi dầu hỏa (tối 155)', 'Phòng lửa (156–158)', 'Đêm gió (159)', 'Nước không dập được lửa dầu', 'Cứu thứ quý nhất',
       'Lán sụp (gần sáng 160)', 'Tro tàn (160)', 'Lời đồn', 'Thứ không cháy được']
P = [
 [
  dict(say='Tôi là người xuyên không vào thân anh Tràng.', b3=dict(XN), c3=goc.toan(.5, .6, xa=9.5, cao=3.4, lech=-1.4, day=2),
       cast=[C('toi', (1.0, .4), face=-1, expr='sad', tag=False)], kb=K('toàn cảnh lán xưởng mái tranh trong đêm', 'Tràng đứng nhìn mái', 'không', 'tối ngày 155', 'nhạc mở')),
  dict(say='Tập trước, Lù thấy quản Tuất chở cả chục can dầu hỏa về nhà Chánh Hợi.', b3=dict(XN), c3=goc.can(-1.0, .6, lech=-.7),
       cast=[C('lu', (-1.0, .6), tay='chi', expr='surprised', act=[[0, 'vay']])], kb=K('cận Lù kể lại', 'Lù chỉ về phía tỉnh', mt='tối', am='')),
  dict(say='Đêm ấy, tôi gọi mọi người ra sân xưởng, kể về đống dầu ấy.', b3=dict(XN), c3=goc.trung(1.0, .6, lech=.8, xa=4.8),
       cast=[C('ong', (.0, .6), expr='normal'), C('toi', (2.0, .6), face=-1, expr='sad', act=[[0, 'gat']])], kb=K('Tràng kể với ông lão', 'Tràng nói nhỏ', 'ông lão', 'tối 155', 'côn trùng kêu')),
  dict(say='Ông lão bảo, nhà Chánh đâu cần thắp đèn. Thứ dầu ấy là để đốt.', b3=dict(XN), c3=goc.can(.0, .6, lech=-.8, xa=2.4, l=40),
       cast=[C('ong', (.0, .6), expr='angry', act=[[0, 'lac']])], kb=K('cận ông lão', 'ông nghiêm mặt', mt='tối', am='nhạc căng')),
  dict(say='Bác Thọ nhìn lên mái. Cả cái lán này toàn tre với tranh khô.', b3=dict(XN), c3=goc.can(-2.6, .7, lech=.8),
       cast=[C('tho', (-2.6, .7), expr='sad', act=[[1, 'lac']])], kb=K('cận bác Thọ', 'bác ngước nhìn mái', mt='tối', am='')),
  dict(say='Tôi bảo, mình không có bằng chứng, chẳng bắt được ai. Việc của mình là phòng lửa.', b3=dict(XN), c3=goc.thap(2.0, .6),
       cast=[C('toi', (2.0, .6), face=-1, expr='angry', act=[[0, 'gat']])], kb=K('góc thấp Tràng', 'Tràng quả quyết', mt='tối', am='')),
 ],
 [
  dict(say='Sáng hôm sau, cả xóm chia nhau mỗi người một việc.', b3=dict(XD), c3=goc.toan(.0, .4, xa=9.5, cao=3.2, lech=1.6, day=2),
       cast=[C('thi', (-3.6, .4), do='ganh', expr='normal', tag=False), C('bh', (-1.6, .3), do='ganh', expr='normal', tag=False), C('lu', (2.6, .4), face=-1, expr='happy', tag=False)],
       kb=K('toàn cảnh sân xưởng ban ngày', 'mọi người tất bật', 'thị, bà hàng nước, Lù', 'sáng ngày 156', 'nhạc ấm')),
  dict(say='Các chị gánh nước sông đổ đầy bốn chum sành, đặt quanh bốn góc lán.', b3=dict(XD), c3=goc.dac_ta(-2.6, 1.25, .5, 1.8, .7, 38),
       cast=[], kb=K('đặc tả chum nước sành', 'nước đầy miệng chum', mt='ngày', am='tiếng nước')),
  dict(say='Lù với Khoát cuốc một rãnh đất trống quanh lán, phát sạch cỏ khô.', b3=dict(XD), c3=goc.trung(-6.4, .3, lech=.8, xa=4.6),
       cast=[C('lu', (-7.4, .3), do='cuoc', expr='normal', act=[[0, 'dap']]), C('kt', (-5.4, .3), face=-1, do='cuoc', expr='normal', act=[[0, 'dap']])], kb=K('Lù và Khoát cuốc rãnh', 'hai người cuốc đất', 'Khoát', 'ngày 156', 'tiếng cuốc')),
  dict(say='Đống rơm sát lán, ông lão bảo phải dời ra xa hai chục bước.', b3=dict(XD), c3=goc.can(-4.2, .5, lech=-.8),
       cast=[C('ong', (-4.2, .5), tay='chi', expr='normal', act=[[0, 'vay']])], kb=K('cận ông lão chỉ đống rơm', 'ông giơ tay', mt='ngày', am='')),
  dict(say='Tôi cho đổ hai thúng cát cạnh kho. Lửa dầu mà gặp nước thì càng loang.', b3=dict(XD), c3=goc.dac_ta(5.8, 1.4, .3, 2.0, .8, 36),
       cast=[], kb=K('đặc tả đống cát và thúng cát', 'cát vàng', mt='ngày', am='')),
  dict(say='Phải lấy cát, lấy đất mà phủ, cho lửa ngạt rồi tắt.', b3=dict(XD), c3=goc.can(4.4, .5, lech=.7),
       cast=[C('toi', (4.4, .5), face=-1, expr='normal', act=[[0, 'gat']])], kb=K('cận Tràng giảng giải', 'Tràng xoa tay', mt='ngày', am='')),
  dict(say='Đêm đêm, Lù và Khoát thay phiên thức canh, tay cầm ống mõ tre.', b3=dict(XNP), c3=goc.trung(1.2, .5, lech=-.8, xa=4.8),
       cast=[C('lu', (.2, .5), expr='normal'), C('kt', (2.2, .5), face=-1, expr='normal')], kb=K('Lù và Khoát canh đêm', 'hai người ngồi canh', 'Khoát', 'đêm 156', 'côn trùng kêu')),
  dict(say='Ba đêm trôi qua yên ả. Nhà Chánh Hợi im hơi lặng tiếng, như chưa từng có chuyện gì.', b3=dict(XNP), c3=goc.c3((.6, -2.6, 2.4), (.4, .9, .5), (.6, -2.0, 2.2), (.4, .9, .5), 32, 34),
       cast=[C('lu', (.2, .5), pose='ngoi', expr='normal')], kb=K('góc cao sân xưởng đêm yên', 'Lù ngồi gà gật', mt='đêm 157–158', am='')),
  dict(say='Bà cụ Tứ bảo, chắc họ chỉ dọa thôi. Tôi thì không tin thế.', b3=dict(XD), c3=goc.can(-1.2, .6, lech=.8, xa=2.4, l=40),
       cast=[C('me', (-1.2, .6), expr='normal', act=[[0, 'gat']])], kb=K('cận bà cụ Tứ', 'bà chống gậy', mt='chiều 158', am='')),
 ],
 [
  dict(say='Đêm thứ tư, trời hanh khô, gió thổi ào ào từ phía bụi tre sau lán.', b3=dict(XNP), c3=goc.toan(-2.0, .4, xa=10, cao=3.6, lech=-1.6, day=2),
       cast=[C('lu', (1.6, .3), expr='normal', tag=False)], kb=K('toàn cảnh lán và bụi tre trong gió', 'tre nghiêng ngả', 'Lù', 'đêm 159', 'gió rít')),
  dict(say='Gần nửa đêm, Lù nghe tiếng chèo khua nước ngoài bến, liền đi ra xem.', b3=dict(XNP), c3=goc.can(1.6, .3, lech=.7),
       cast=[C('lu', (1.6, .3), expr='surprised', wto=[2.3, .2], mv=.6, mv_at=0)], kb=K('cận Lù nghe động', 'Lù đứng dậy đi ra', mt='đêm', am='tiếng chèo')),
  dict(say='Ngoài bến tối om, chẳng thấy ai. Chỉ còn một vệt sóng gợn, như vừa có chiếc thuyền con lướt qua.', b3=dict(XNP), c3=goc.trung(3.6, .1, lech=-.8, xa=4.8),
       cast=[C('lu', (3.6, .1), face=-1, expr='surprised')], kb=K('Lù đứng nhìn ra bến', 'Lù ngó quanh', mt='nửa đêm', am='tiếng nước')),
  dict(say='Chỉ trong lúc ấy, phía sau lán bỗng đỏ rực.', b3=dict(CH0), c3=goc.toan(-.5, .4, xa=10, cao=3.4, lech=1.4, day=2.5),
       cast=[C('lu', (4.6, -.2), face=-1, expr='surprised', tag=False)], kb=K('toàn cảnh lửa bén mái sau', 'Lù quay lại', 'Lù', 'nửa đêm 159', 'lửa reo')),
  dict(say='Lửa liếm lên mái tranh. Gió thổi, lửa chạy dọc nóc nhanh như rắc thuốc súng.', b3=dict(CH1), c3=goc.dac_ta(-1.0, 3.6, 3.0, 5.2, .2, 30),
       cast=[], kb=K('đặc tả mái tranh bốc cháy', 'lửa chạy dọc nóc', mt='đêm', am='lửa reo, gió')),
  dict(say='Lù gào lên, đập ống mõ tre inh ỏi.', b3=dict(CH1), c3=goc.can(4.2, -.3, lech=-.8, xa=2.4, l=40),
       cast=[C('lu', (4.2, -.3), face=-1, expr='angry', act=[[0, 'dap']])], kb=K('cận Lù đập mõ', 'Lù hét', mt='đêm', am='tiếng mõ dồn')),
  dict(say='Tôi ngủ ở xóm, nghe tiếng mõ thì chân đất chạy một mạch ra bãi bồi.', b3=dict(CH1), c3=goc.lia(-6.0, -2.0, y=-.6, xa=5.0),
       cast=[C('toi', (-7.0, -.6), wto=[-2.0, -.6], mv=.8, run=1, expr='surprised')], kb=K('lia theo Tràng chạy tới', 'Tràng chạy', mt='đêm', am='tiếng chân')),
 ],
 [
  dict(say='Cả xóm ùa ra. Người xách gáo, người bưng chậu, người cầm thúng.', b3=dict(CH1), c3=goc.toan(.0, .0, xa=10, cao=3.4, lech=-1.4, day=2),
       cast=[C('toi', (-3.4, -.4), expr='surprised', tag=False), C('kt', (-1.6, -.2), expr='angry', tag=False), C('d1', (.4, -.4), expr='surprised', tag=False),
             C('thi', (2.2, -.3), face=-1, expr='sad', tag=False), C('lu', (4.0, -.4), face=-1, expr='angry', tag=False)],
       kb=K('toàn cảnh cả xóm chạy tới đám cháy', 'mọi người hớt hải', 'Khoát, dân làng, thị, Lù', 'đêm 159', 'lửa reo, tiếng hô')),
  dict(say='Khoát múc nước chum, hắt thẳng lên chân vách đang cháy.', b3=dict(CH1), c3=goc.can(-1.6, -.2, lech=.8),
       cast=[C('kt', (-1.6, -.2), expr='angry', act=[[0, 'vay']])], kb=K('cận Khoát hắt nước', 'Khoát vung tay', mt='đêm', am='tiếng nước')),
  dict(say='Nhưng chỗ tẩm dầu, lửa chỉ xèo lên một tiếng rồi bùng to hơn.', b3=dict(CH1, lua=LUA1 + [[-2.0, 1.9, .2, 1.6, 1.4]]), c3=goc.dac_ta(-2.0, 1.9, .6, 2.6, .5, 34),
       cast=[], kb=K('đặc tả lửa bùng ở chân vách', 'lửa bùng lên', mt='đêm', am='xèo, bùng')),
  dict(say='Dầu nhẹ, nổi lên mặt nước. Nước chảy đến đâu, lửa loang theo đến đấy.', b3=dict(CH1, lua=LUA1 + [[-2.0, 1.9, .2, 1.6, 1.4], [-.6, 1.4, .05, 1.8, .6]]), c3=goc.cao(-1.2, .9),
       cast=[], kb=K('góc cao lửa loang theo nước', 'vệt lửa chạy trên đất', mt='đêm', am='')),
  dict(say='Tôi hét lên: đừng hắt nước vào chỗ dầu! Lấy cát, lấy đất mà phủ!', b3=dict(CH1), c3=goc.can(-3.4, -.4, lech=-.8, xa=2.4, l=40),
       cast=[C('toi', (-3.4, -.4), tay='chi', expr='angry', act=[[0, 'vay']])], kb=K('cận Tràng hét', 'Tràng vung tay', mt='đêm', am='')),
  dict(say='Mọi người xúc cát, xúc đất ném vào chân vách. Lửa dưới đất tắt dần.', b3=dict(CH1), c3=goc.trung(-1.0, -.3, lech=.8, xa=4.8),
       cast=[C('kt', (-2.0, -.3), do='cuoc', expr='angry', act=[[0, 'dap']]), C('d1', (.0, -.3), face=-1, do='cuoc', expr='angry', act=[[0, 'dap']])], kb=K('Khoát và dân làng xúc đất', 'xúc đất ném lửa', 'dân làng', 'đêm', 'tiếng xẻng')),
  dict(say='Nhưng lửa trên mái thì cao quá đầu người, chẳng ai với tới.', b3=dict(CH1), c3=goc.thap(1.0, -.3, xa=3.0, l=24),
       cast=[C('d1', (1.0, -.3), face=-1, expr='sad')], kb=K('góc thấp nhìn lên mái cháy', 'người đứng bất lực', mt='đêm', am='lửa reo')),
 ],
 [
  dict(say='Tôi biết lán không giữ nổi nữa. Phải cứu người trước, rồi cứu thứ quý nhất.', b3=dict(CH1), c3=goc.can(-3.4, -.4, lech=.8),
       cast=[C('toi', (-3.4, -.4), expr='sad', act=[[0, 'gat']])], kb=K('cận Tràng quyết định', 'Tràng cắn răng', mt='đêm', am='nhạc dồn')),
  dict(say='Bác Thọ trùm áo ướt, lôi được búa, kìm từ chỗ lò rèn ra.', b3=dict(CH1), c3=goc.trung(-4.6, -.2, lech=-.8, xa=4.6),
       cast=[C('tho', (-4.6, -.2), do='bua', expr='angry', wto=[-4.6, -.6], mv=.5)], kb=K('bác Thọ ôm đồ nghề ra', 'bác chạy ra', mt='đêm', am='')),
  dict(say='Thị ôm ống vốn chung và bó thẻ tre ghi công của cả xóm chạy ra.', b3=dict(CH1), c3=goc.can(2.2, -.3, lech=.7),
       cast=[C('thi', (2.2, -.3), face=-1, do='so', expr='sad')], kb=K('cận thị ôm thẻ tre', 'thị ôm chặt', mt='đêm', am='')),
  dict(say='Lù với Khoát vừa vác được hai kiện vải, thì mái phía kho đã sụp.', b3=dict(CH2), c3=goc.trung(3.6, -.4, lech=.8, xa=4.8),
       cast=[C('lu', (2.6, -.4), expr='surprised'), C('kt', (4.6, -.4), face=-1, expr='surprised')], kb=K('Lù và Khoát lùi lại', 'mái kho sụp', 'Khoát', 'đêm', 'rầm')),
  dict(say='Mọi người chuyền nước từ lạch, dội ướt đống rơm và bụi tre quanh bến.', b3=dict(CH2), c3=goc.toan(-3.0, -.2, xa=10, cao=3.4, lech=-1.6, day=2),
       cast=[C('d2', (-6.6, -.2), expr='angry', tag=False), C('bh', (-4.8, -.3), expr='angry', tag=False), C('d3', (-3.0, -.2), face=-1, expr='angry', tag=False), C('ld', (-1.2, -.3), face=-1, expr='angry', tag=False)],
       kb=K('toàn cảnh dân chuyền nước', 'hàng người chuyền chậu', 'dân làng, bà hàng nước, ông lái đò', 'đêm', 'tiếng nước')),
  dict(say='Ông lái đò bảo, phải giữ lửa đừng lan ra bến, nơi bè với đò đang buộc.', b3=dict(CH2), c3=goc.can(-1.2, -.3, lech=.8, xa=2.4, l=40),
       cast=[C('ld', (-1.2, -.3), face=-1, tay='chi', expr='angry', act=[[0, 'vay']])], kb=K('cận ông lái đò', 'ông chỉ ra bến', mt='đêm', am='')),
  dict(say='Tôi gọi to: không ai được vào lán nữa! Lán cháy thì còn dựng lại được.', b3=dict(CH2), c3=goc.thap(-3.0, -.4),
       cast=[C('toi', (-3.0, -.4), tay='chi', expr='angry', act=[[0, 'vay']])], kb=K('góc thấp Tràng ra lệnh', 'Tràng dang tay chặn', mt='đêm', am='nhạc dồn')),
  dict(say='Hơi nóng hắt ra rát mặt. Đứng cách hai chục bước, tóc tai vẫn khét lẹt.', b3=dict(CH2), c3=goc.dac_ta(1.0, 3.6, 2.4, 6.4, .6, 28),
       cast=[], kb=K('đặc tả lán cháy rực', 'lửa ngùn ngụt', mt='đêm', am='lửa reo')),
 ],
 [
  dict(say='Gần sáng, cột lán cuối cùng gãy, cả mái đổ ụp xuống.', b3=dict(SUP), c3=goc.toan(.0, .2, xa=10, cao=3.0, lech=1.4, day=2),
       cast=[C('toi', (-3.6, -.6), expr='sad', tag=False), C('me', (4.0, -.6), face=-1, expr='sad', tag=False)], kb=K('toàn cảnh lán đổ sụp', 'mọi người đứng nhìn', 'bà cụ Tứ', 'gần sáng 160', 'rầm, lửa tàn')),
  dict(say='Một cột tàn lửa bốc lên trời, rồi tắt dần.', b3=dict(SUP), c3=goc.dac_ta(-.5, 4.2, 1.2, 6.0, .4, 28),
       cast=[], kb=K('đặc tả tàn lửa bốc lên', 'tàn lửa bay', mt='gần sáng', am='lửa lách tách')),
  dict(say='Cả xóm đứng lặng. Có người ngồi bệt xuống bãi cát mà khóc.', b3=dict(SUP), c3=goc.trung(1.4, -.4, lech=-.8, xa=4.8),
       cast=[C('bh', (.4, -.4), pose='ngoi', expr='sad'), C('d3', (2.4, -.4), face=-1, expr='sad')], kb=K('bà hàng nước ngồi khóc', 'bà gục đầu', 'dân làng', 'gần sáng', 'nhạc buồn')),
  dict(say='May mà không ai bị thương nặng. Lù chỉ sém tóc, rát tay.', b3=dict(SUP), c3=goc.can(3.0, -.5, lech=.7, xa=3.0),
       cast=[C('lu', (3.0, -.5), pose='ngoi', expr='sad')], kb=K('cận Lù ngồi thổi tay', 'Lù nhăn mặt', mt='gần sáng', am='')),
  dict(say='Bà cụ Tứ chống gậy lại gần, run run nắm lấy tay tôi, không nói được câu nào.', b3=dict(SUP), c3=goc.nghieng(-2.5, -.6, ben=-1, xa=3.6),
       cast=[C('me', (-1.4, -.6), face=-1, expr='sad'), C('toi', (-3.6, -.6), expr='sad')], kb=K('bà cụ Tứ nắm tay Tràng', 'bà run run', 'bà cụ Tứ', 'gần sáng', 'nhạc buồn')),
 ],
 [
  dict(say='Sáng ra, chỗ cái lán chỉ còn mấy cột cháy đen và đống tro còn bốc khói.', b3=dict(TRO), c3=goc.toan(-.5, .4, xa=10, cao=3.6, lech=-1.4, day=2),
       cast=[C('toi', (1.2, .0), face=-1, expr='sad', tag=False)], kb=K('toàn cảnh lán cháy rụi ban ngày', 'Tràng đứng giữa tro', 'không', 'sáng ngày 160', 'nhạc trầm')),
  dict(say='Trục gỗ máy xay cháy cụt. Bễ lò, bàn thợ, phên vẽ đều thành than.', b3=dict(TRO), c3=goc.dac_ta(-3.0, 5.0, .5, 4.2, 1.5, 30),
       cast=[], kb=K('đặc tả lò rèn sém đen, xà đổ', 'tro than', mt='sáng', am='')),
  dict(say='Góc kho cháy rụi sáu chục tấm vải chờ giao và ba thúng thóc giống.', b3=dict(TRO), c3=goc.dac_ta(2.9, 3.0, .3, 2.4, 1.0, 34),
       cast=[], kb=K('đặc tả góc kho cháy đen', 'đống kiện thành than', mt='sáng', am='')),
  dict(say='Mấy chị dệt đứng nhìn, tiếc từng sợi gai đã tước bằng tay suốt mấy tuần.', b3=dict(TRO), c3=goc.can(4.0, .1, lech=.8),
       cast=[C('d3', (4.0, .1), face=-1, expr='sad', act=[[0, 'lac']])], kb=K('cận chị dệt tiếc vải', 'chị lắc đầu', mt='sáng', am='')),
  dict(say='Ông mõ đếm lại. Hơn ba chục người làm ở xưởng, giờ không còn việc.', b3=dict(TRO), c3=goc.can(-2.4, .2, lech=-.8),
       cast=[C('mo', (-2.4, .2), expr='sad', act=[[0, 'lac']])], kb=K('cận ông mõ', 'ông lắc đầu', mt='sáng', am='')),
  dict(say='Khoát với mấy trai làng bên ngồi thừ, không biết mai lấy gì đong gạo.', b3=dict(TRO), c3=goc.trung(1.6, .0, lech=.8, xa=4.8),
       cast=[C('kt', (.6, .0), pose='ngoi', expr='sad'), C('tb', (2.6, .0), face=-1, pose='ngoi', expr='sad')], kb=K('Khoát và trai làng bên ngồi thừ', 'hai người cúi mặt', 'trai làng bên', 'sáng', '')),
  dict(say='Lái buôn đến lấy hàng, đứng xa xa nhìn đống tro, lắc đầu rồi bỏ đi.', b3=dict(TRO), c3=goc.can(4.6, -.4, lech=-.8, xa=2.4, l=40),
       cast=[C('lb', (4.6, -.4), face=-1, expr='sad', act=[[0, 'lac']])], kb=K('cận lái buôn', 'ông lắc đầu', mt='sáng', am='')),
  dict(say='Xa xa trên bờ bãi, quản Tuất đứng nhìn xuống đống tro rất lâu.', b3=dict(TRO), c3=goc.can(7.0, -1.6, lech=.8),
       cast=[C('tu', (7.0, -1.6), face=-1, expr='happy')], kb=K('cận quản Tuất', 'Tuất nhếch mép', mt='sáng', am='nhạc căng')),
 ],
 [
  dict(say='Đến trưa, gia nhân nhà Chánh đi khắp làng, rêu rao rằng trời phạt cái đèn yêu thuật.', b3=dict(), c3=goc.toan(XO, .8, xa=9, cao=3.0, lech=1.5, day=2),
       cast=[C('gn', X(-1.0, .7), wto=[XO + 1.4, .7], mv=.9, expr='happy', tag=False), C('hx', X(3.0, .8), face=-1, expr='surprised', tag=False)],
       kb=K('toàn cảnh xóm, gia nhân rêu rao', 'gia nhân đi giữa xóm', 'hàng xóm', 'trưa 160', 'nhạc căng')),
  dict(say='Mấy người lĩnh canh sợ, lại lén lên nhà Chánh xin vay thóc.', b3=dict(), c3=goc.trung(XO - 4.0, .8, lech=-.8, xa=4.6),
       cast=[C('d1', X(-5.0, .8), expr='sad'), C('d2', X(-3.0, .8), expr='sad')], kb=K('hai người lĩnh canh lén đi', 'họ cúi đầu', 'dân làng', 'trưa', '')),
  dict(say='Bà hàng xóm bảo tôi: đấy, đã bảo đừng có dây vào nhà quyền thế.', b3=dict(), c3=goc.can(XO + 3.0, .8, lech=.7),
       cast=[C('hx', X(3.0, .8), face=-1, expr='sad', act=[[0, 'lac']])], kb=K('cận bà hàng xóm', 'bà chép miệng', mt='trưa', am='')),
  dict(say='Cả làng như hụt hơi. Mấy tháng gây dựng, một đêm thành tro.', b3=dict(), c3=goc.c3((XO + .6, -1.6, 2.6), (XO + .6, 1.0, .6), (XO + .6, -1.2, 2.4), (XO + .6, 1.0, .6), 30, 32),
       cast=[C('toi', X(.6, .8), expr='sad')], kb=K('góc cao Tràng giữa xóm', 'Tràng đứng một mình', mt='trưa', am='nhạc trầm')),
  dict(say='Lù cầm về một cái can tây méo, còn sực mùi dầu hỏa.', b3=dict(TRO, can_dau=1), c3=goc.dac_ta(-7.05, 3.15, .2, 1.8, .8, 38),
       cast=[], kb=K('đặc tả can dầu trong bụi tre', 'can sắt méo', mt='trưa', am='')),
  dict(say='Nó nhặt trong bụi tre sau lán, cạnh mấy dấu chân lội từ lạch lên.', b3=dict(TRO), c3=goc.can(-4.6, .2, lech=-.8),
       cast=[C('lu', (-4.6, .2), tay='chi', expr='angry', act=[[0, 'vay']])], kb=K('cận Lù chỉ bụi tre', 'Lù giận dữ', mt='trưa', am='')),
  dict(say='Lù đòi lên nhà Chánh hỏi tội. Tôi giữ chặt tay nó lại.', b3=dict(TRO), c3=goc.nghieng(-3.5, .2, ben=1, xa=3.6),
       cast=[C('lu', (-4.6, .2), expr='angry', act=[[0, 'dap']]), C('toi', (-2.4, .2), face=-1, expr='sad')], kb=K('Tràng giữ Lù lại', 'Lù vùng vằng', 'Lù', 'trưa', '')),
  dict(say='Tôi bảo, một cái can không mang tên ai. Lên đó, họ chỉ chờ mình gây sự.', b3=dict(TRO), c3=goc.can(-2.4, .2, lech=.8, xa=2.4, l=40),
       cast=[C('toi', (-2.4, .2), face=-1, expr='normal', act=[[0, 'lac']])], kb=K('cận Tràng can ngăn', 'Tràng lắc đầu', mt='trưa', am='')),
 ],
 [
  dict(say='Chiều ấy, tôi một mình bới đống tro.', b3=dict(TRO), c3=goc.trung(.6, 1.2, lech=-.8, xa=4.8),
       cast=[C('toi', (.6, 1.2), pose='cui', expr='sad')], kb=K('Tràng cúi bới tro', 'Tràng bới than', mt='chiều 160', am='nhạc trầm')),
  dict(say='Dưới lớp than, bánh răng sắt, đai sắt, lưỡi cuốc vẫn còn nguyên.', b3=dict(TRO, sat_tro=1), c3=goc.dac_ta(.6, 2.6, .1, 1.8, 1.0, 38),
       cast=[], kb=K('đặc tả sắt còn nguyên trên tro', 'bánh răng, đai sắt', mt='chiều', am='nhạc bật nhẹ')),
  dict(say='Hộp gỗ khóa máy phát ở guồng nằm xa lán, chỉ bị ám khói.', b3=dict(TRO, may_guong=1, hop_may=1), c3=goc.dac_ta(6.0, 4.75, 1.0, 1.7, .5, 36),
       cast=[], kb=K('đặc tả hộp máy phát ở guồng', 'hộp gỗ ám khói', mt='chiều', am='tiếng guồng')),
  dict(say='Thị mở bó thẻ tre ra. Từng vạch công của từng nhà vẫn còn đủ.', b3=dict(TRO), c3=goc.can(-1.4, .2, lech=.7),
       cast=[C('thi', (-1.4, .2), do='so', expr='happy', act=[[0, 'gat']])], kb=K('cận thị mở thẻ tre', 'thị mỉm cười', mt='chiều', am='')),
  dict(say='Bác Thọ gõ búa vào lưỡi đe cháy đen. Tiếng sắt vẫn kêu vang.', b3=dict(TRO), c3=goc.can(-2.75, 3.55, lech=2.4),
       cast=[C('tho', (-2.75, 3.55), do='bua', expr='happy', act=[[0, 'dap'], [1, 'dap']])], kb=K('cận bác Thọ bên đe cháy', 'bác gõ búa', mt='chiều', am='tiếng búa')),
  dict(say='Tôi nói: lán cháy được, nhưng cái mình biết làm thì không ai đốt được.', b3=dict(TRO), c3=goc.thap(1.2, .2),
       cast=[C('toi', (1.2, .2), face=-1, expr='angry', act=[[0, 'gat']])], kb=K('góc thấp Tràng', 'Tràng đứng thẳng', mt='chiều', am='nhạc lên')),
  dict(say='Tôi nhờ ông mõ đi rao: ai muốn dựng lại xưởng, sáng mai ra bãi bồi.', b3=dict(TRO), c3=goc.can(-2.0, .2, lech=-.8, xa=2.4, l=40),
       cast=[C('mo', (-2.0, .2), expr='normal', act=[[0, 'gat']])], kb=K('cận ông mõ nhận lời', 'ông gật đầu', mt='chiều', am='')),
  dict(say='Đêm ấy, tôi ngồi bên đống tro, không biết sáng mai sẽ có mấy người đến.', b3=dict(TRON), c3=goc.toan(.5, .4, xa=9.5, cao=3.2, lech=1.4, day=2),
       cast=[C('toi', (1.4, .0), pose='ngoi', expr='sad', tag=False)], kb=K('toàn cảnh tro tàn trong đêm', 'Tràng ngồi một mình', 'không', 'đêm 160', 'nhạc trầm, CÒN TIẾP')),
 ],
]

KIEM = ['Nối móc câu tập 32: tối 155, Lù kể quản Tuất chở cả chục can dầu hỏa về nhà Chánh Hợi giữa lúc cả vùng khan dầu; mái lán xưởng tranh khô.',
        'Giữ dữ kiện cũ: lán xưởng tre mái tranh ở bãi bồi cạnh bến (tập 15–18), lò rèn + đe bác Thọ, máy xay trục gỗ (tập 17–18), hộp gỗ khoá máy phát ở guồng (tập 23), thẻ tre ghi công + ống vốn chung thị giữ (tập 25–27), vải nâu chờ giao lái buôn (tập 30–32), bè và đò ông lái đò buộc ở bến (tập 31).',
        'Kỹ thuật hợp lý 1945: chum nước, cát, rãnh đất trống, dời rơm, canh đêm; dầu hỏa nhẹ hơn nước, nổi lên nên hắt nước thì lửa loang – phải phủ cát/đất cho ngạt; dội ướt rơm, tre để chặn lửa lan; sắt (bánh răng, đai, lưỡi cuốc, đe) không cháy.',
        'Thất bại/sửa: phòng lửa kỹ vẫn bị đốt từ phía sau lúc người canh ra bến → hắt nước vào lửa dầu thì lửa loang → đổi sang phủ cát/đất, bỏ lán, cứu người + thẻ tre + đồ nghề, giữ lửa không lan ra bến.',
        'Chi tiết nguyên tác: Tràng, thị, bà cụ Tứ, xóm ngụ cư (Vợ nhặt – Kim Lân, SGK Ngữ văn 12). Nhân vật hư cấu: Chánh Hợi (chỉ nhắc), quản Tuất, gia nhân, lái buôn, bác Thọ, Lù, Khoát, ông lái đò, ông mõ, ông lão, bà hàng nước. Không tả người bị thương nặng, không bạo lực – chỉ kể thiệt hại.',
        'Kiểu hình 2.5D: xưởng + xóm; vật 3D mới (lang1945.chay_lan): chum nước, cát, rãnh, mái sém, lán cháy rụi, kho cháy, can dầu, sắt trên tro; lửa + khói là lớp 2D theo toạ độ 3D (lt_3d.fire_svg).',
        'Móc câu tập 34 «Người dân đứng về phía ai?»: Tràng nhờ ông mõ rao ai muốn dựng lại xưởng thì sáng mai ra bãi bồi – đêm ngồi bên tro, không biết sẽ có mấy người đến.']
SO = ('Ngày 155–160. Tối 155: Lù kể chuyện can dầu, ông lão: dầu ấy để đốt; Tràng: không có bằng chứng, việc của mình là phòng lửa. '
      '156: 4 chum nước sành quanh lán, rãnh đất trống quanh lán (Lù, Khoát), dời đống rơm, 2 thúng cát cạnh kho; đêm Lù và Khoát thay phiên canh với ống mõ tre; 3 đêm yên. '
      'Đêm 159 (hanh, gió từ bụi tre): Lù ra bến vì nghe tiếng chèo, lửa bén mái sau rồi chạy dọc nóc; Lù đập mõ; Tràng từ xóm chạy ra. '
      'Hắt nước vào chỗ tẩm dầu thì lửa loang → phủ cát, đất dập lửa dưới đất; lửa mái quá cao. Bác Thọ cứu búa, kìm; thị cứu ống vốn chung + bó thẻ tre ghi công; Lù, Khoát vác được 2 kiện vải trước khi mái kho sụp; dân chuyền nước dội ướt rơm, tre giữ bến (bè, đò). '
      'Gần sáng 160: lán đổ; không ai bị thương nặng (Lù sém tóc, rát tay). Thiệt hại: lán, trục gỗ máy xay, bễ lò, bàn thợ, phên vẽ, 60 tấm vải chờ giao, 3 thúng thóc giống; hơn 30 người mất việc; lái buôn bỏ đi; quản Tuất đứng nhìn. '
      'Trưa 160: gia nhân nhà Chánh rêu rao trời phạt đèn yêu thuật; vài người lĩnh canh lén lên nhà Chánh vay thóc; bà hàng xóm: đừng dây vào nhà quyền thế. Lù nhặt can tây méo sực mùi dầu trong bụi tre sau lán + dấu chân từ lạch lên; Tràng giữ Lù lại (can không mang tên ai). '
      'Chiều 160: còn nguyên bánh răng sắt, đai sắt, lưỡi cuốc, đe; hộp máy phát ở guồng chỉ ám khói; thẻ tre còn đủ vạch công. Tràng nhờ ông mõ rao: ai muốn dựng lại xưởng thì sáng mai ra bãi bồi (tập 34).')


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
          thumb=dict(text='Đêm cháy lớn', hl='cháy', sub='Xuyên không – Vợ nhặt', badge=f'TẬP {N}'),
          b3d=dict(set='xuong', xom=1, den_tre=1, pha=1, chay=1, lens_mul=1.0 if LAND else 1.25))
os.makedirs(OUT, exist_ok=True)
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w', encoding='utf-8'), ensure_ascii=False)
if __name__ == '__main__':
    for i, s in enumerate(S):
        for q in re.split(r'(?<=[.?!…])\s+', s['say']):
            if len(q.split()) > 20: print('CÂU DÀI', i, q)
        if i and S[i - 1]['c3'] == s['c3']: print('TRÙNG GÓC', i)
    print(len(S), 'cảnh', sum(len(s['say'].split()) for s in S), 'từ')
