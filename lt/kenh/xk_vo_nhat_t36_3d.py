"""LIÊN THIÊN 2.5D – Vợ nhặt, Tập 36 «Một mạng lưới trao đổi» (30/12/2026 lượt 00:23). Ý 32 trong dàn ý của chủ: kết nối nhiều làng, cung ứng lương thực, dụng cụ, hàng hóa.
Toàn bộ phóng tác. Bối cảnh 3D: xưởng (lán mới tập 34, đêm đống lửa 2D) + bến sông/bè + phố tỉnh (van, x 360) + chợ bãi bồi (cho, x −60). Không có vật 3D mới.
Thất bại/sửa: bè chở 20 kiện mắc cạn ở lạch sỏi → đợi nước lên, chia hai bè nhẹ, khắc vạch chở tối đa.
Móc câu tập 37: hiệu buôn mua vét khoai thóc các làng giá gấp rưỡi – năm làng phải có một cái kho của chính mình.
python3 xk_vo_nhat_t36_3d.py <thu_muc> [landscape] -> spec.json
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'b3d'))
import goc
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
LAND = len(sys.argv) > 2 and sys.argv[2] == 'landscape'
N = 36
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
TENTAP = 'Một mạng lưới trao đổi'
C = lambda c, w, **k: dict(c=c, w=list(w), **k)
K = lambda hd, kt, nvp='không', mt='theo nền', am='': dict(hd=hd, kt=kt, nvp=nvp, mt=mt, am=am)
CAST['td'] = dict(tag='THỢ RÈN LÀNG ĐÔNG', toc='khan', mau_toc='#2a2420', mat='rau', da='#9a6a44', ao='#4e463e', quan='#2e2a26', tapde=1)   # tập 35, hư cấu
CAST['lch'] = dict(tag='NGƯỜI LÀNG CHÀI', toc='khan', mau_toc='#221c18', mat='rau', da='#8a5a38', ao='#3a5a6a', quan='#3a3630')        # tập 36, hư cấu
CAST['lg'] = dict(tag='NGƯỜI LÀNG GỐM', toc='non', mau_toc='#4a3a2a', mat='ria', da='#b0845a', ao='#7a5a3a', quan='#2e2a26')           # tập 36, hư cấu
NAMES = NAMES + ['Đông']
CX = -60                         # góc chợ bãi bồi (lang1945.cho_ngheo – tập 26)
M = lambda x, y: (CX + x, y)
VX = 360                         # góc bến sông + phố tỉnh (lang1945.van_chuyen – tập 31)
V = lambda x, y: (VX + x, y)
PL = dict(chum=1, cat=1, ranh_lua=1)
XONG = dict(PL, lan_cot=1, lan_keo=1, lo_sem=1, don_tro=1, tre_moi=1, ho_bun=1, tranh_bo=1, keo_doi=1, lan_lop=1, vach_dat=1)   # lán mới (tập 34)
XONGT = dict(XONG, dem=1, dem_exp=-.55, dem_op=.2, am=.1)                                         # chạng vạng
XONGN = dict(XONG, dem=1, dem_exp=-.8, dem_op=.26, am=.14, lua=[[.5, 1.3, .05, .55, .6]])           # đêm, đống lửa trước lán
BN = dict(be_noi=1)              # bến: bè phao ống bương
BC = dict(be_chim=1)             # bè chở nặng mắc cạn
CV = dict(cho_leu=1, cho_hang=1, cho_dau=1)                                                        # chợ phiên
PH = dict()                      # phố tỉnh ban ngày
TEN = ['Mọi đường qua bến tỉnh (chiều 170)', 'Một cái thước chung (đêm 170)', 'Chuyến bè đầu tiên (sáng 171)', 'Mắc cạn (trưa 171)',
       'Phiên chợ năm làng (175)', 'Sắt thành cuốc (176)', 'Hiệu buôn ngồi không (177)', 'Thóc rời làng (chiều 178)']
P = [
 [
  dict(say='Tôi là người xuyên không vào thân anh Tràng.', b3=dict(XONGT), c3=goc.toan(.6, -.1, xa=9.5, cao=3.0, lech=1.4, day=2),
       cast=[C('tho', (-2.6, .3), expr='normal', tag=False), C('toi', (-.6, .2), expr='normal', tag=False), C('ld', (1.4, .2), face=-1, expr='normal', tag=False), C('thi', (3.0, -.3), face=-1, expr='normal', tag=False)],
       kb=K('toàn cảnh lán mới chạng vạng, ông lái đò vừa về', 'mọi người đứng quanh ông lái đò', 'bác Thọ, ông lái đò, thị', 'chiều ngày 170', 'nhạc mở')),
  dict(say='Tập trước, hai làng đến học nghề, và năm làng đều muốn đổi hàng với bãi bồi.', b3=dict(XONGT), c3=goc.can(-.6, .2, lech=.8),
       cast=[C('toi', (-.6, .2), expr='normal')], kb=K('cận Tràng', 'Tràng nhìn ra sông', mt='chạng vạng', am='')),
  dict(say='Ông lái đò bảo, đò hàng sang làng chài, làng gốm đều phải xuôi qua bến tỉnh.', b3=dict(XONGT), c3=goc.can(1.4, .2, lech=-.8),
       cast=[C('ld', (1.4, .2), face=-1, expr='sad', act=[[0, 'lac']])], kb=K('cận ông lái đò', 'ông lắc đầu', mt='chạng vạng', am='')),
  dict(say='Bác Thọ cau mày: qua bến tỉnh thì nộp thuế bến, rồi hiệu buôn bao mua sạch.', b3=dict(XONGT), c3=goc.can(-2.6, .3, lech=.8),
       cast=[C('tho', (-2.6, .3), expr='angry', act=[[0, 'lac']])], kb=K('cận bác Thọ cau mày', 'bác khoanh tay', mt='chạng vạng', am='nhạc căng')),
  dict(say='Tôi nhớ chuyện thuyền muối. Hiệu buôn ngồi một chỗ mà nắm cổ họng cả vùng.', b3=dict(XONGT), c3=goc.thap(-.6, .2),
       cast=[C('toi', (-.6, .2), expr='angry', act=[[0, 'gat']])], kb=K('góc thấp Tràng', 'Tràng siết tay', mt='chạng vạng', am='')),
  dict(say='Ông lái đò gãi đầu, rồi chợt nhớ ra: còn con lạch cũ chảy vòng sau đồi.', b3=dict(XONGT), c3=goc.trung(.4, .2, lech=-.8, xa=4.6),
       cast=[C('ld', (1.4, .2), face=-1, expr='surprised', act=[[1.2, 'nhay']]), C('toi', (-.6, .2), expr='normal')], kb=K('ông lái đò chợt nhớ', 'ông vỗ trán', 'Tràng', 'chạng vạng', '')),
  dict(say='Lạch ấy nối làng chài, làng gốm, làng trên, không qua bến tỉnh. Nhưng nông lắm, đò to không đi được.', b3=dict(XONGT), c3=goc.can(1.4, .2, lech=.8, xa=2.4, l=40),
       cast=[C('ld', (1.4, .2), face=-1, tay='chi', expr='normal', act=[[0, 'vay']])], kb=K('cận ông lái đò chỉ về phía đồi', 'ông giơ tay', mt='chạng vạng', am='')),
  dict(say='Tôi bảo: đò to không đi được thì đi bè. Bè phao ống bương nổi trên một gang nước.', b3=dict(XONGT), c3=goc.can(-.6, .2, lech=-1.0, xa=2.4, l=40),
       cast=[C('toi', (-.6, .2), expr='happy', act=[[0, 'gat']])], kb=K('cận Tràng quyết', 'Tràng mỉm cười', mt='chạng vạng', am='nhạc bật')),
 ],
 [
  dict(say='Đêm ấy, quanh đống lửa trước lán, chúng tôi bàn chuyện đổi hàng giữa năm làng.', b3=dict(XONGN), c3=goc.toan(.5, .2, xa=10.0, cao=3.2, lech=-1.0, day=2),
       cast=[C('toi', (-.8, .4), pose='ngoi', expr='normal', tag=False), C('lu', (-2.0, -.3), pose='ngoi', expr='normal', tag=False), C('tho', (-3.0, .5), pose='ngoi', expr='normal', tag=False),
             C('thi', (1.8, .4), face=-1, pose='ngoi', expr='normal', tag=False), C('me', (3.0, -.3), face=-1, pose='ngoi', expr='normal', tag=False)],
       kb=K('toàn cảnh ngồi quanh đống lửa', 'cả nhà và thợ ngồi bàn', 'Lù, bác Thọ, thị, bà cụ Tứ', 'đêm 170', 'lửa lách tách')),
  dict(say='Lù gãi đầu: cá khô đổi chum, chum đổi sắt, sắt đổi khoai, rối như canh hẹ.', b3=dict(XONGN), c3=goc.can(-2.0, -.3, lech=-.8),
       cast=[C('lu', (-2.0, -.3), pose='ngoi', expr='sad', act=[[0, 'lac']])], kb=K('cận Lù gãi đầu', 'Lù nhăn mặt', mt='đêm', am='')),
  dict(say='Bác Thọ cũng chịu. Năm thứ hàng, mỗi đôi một giá, nhớ sao cho xuể.', b3=dict(XONGN), c3=goc.can(-3.0, .5, lech=.8),
       cast=[C('tho', (-3.0, .5), pose='ngoi', expr='sad', act=[[0, 'lac']])], kb=K('cận bác Thọ', 'bác đếm ngón tay rồi lắc đầu', mt='đêm', am='')),
  dict(say='Thị nghĩ một lúc, rồi bảo: thì cứ quy hết ra bơ gạo, đong bằng ống đấu chung.', b3=dict(XONGN), c3=goc.can(1.8, .4, lech=.9),
       cast=[C('thi', (1.8, .4), face=-1, pose='ngoi', expr='happy', act=[[.8, 'gat']])], kb=K('cận thị nảy ra ý', 'thị gật đầu', mt='đêm', am='nhạc bật')),
  dict(say='Một xâu cá khô mấy bơ, một chiếc chum mấy bơ. Ghi lên thẻ tre là xong.', b3=dict(XONGN), c3=goc.can(1.8, .4, lech=-.8, xa=2.4, l=40),
       cast=[C('thi', (1.8, .4), face=-1, pose='ngoi', tay='chi', expr='normal', act=[[0, 'vay']])], kb=K('cận thị giảng', 'thị giơ tay đếm', mt='đêm', am='')),
  dict(say='Tôi sững người. Thị vừa nghĩ ra một cái thước chung để đo giá mọi thứ hàng.', b3=dict(XONGN), c3=goc.can(-.8, .4, lech=-.8),
       cast=[C('toi', (-.8, .4), pose='ngoi', expr='surprised')], kb=K('cận Tràng sững người', 'Tràng nhìn thị', mt='đêm', am='')),
  dict(say='Chẳng cần tiền của hiệu buôn. Ống đấu ba làng y hệt nhau, gạo đâu cũng bằng gạo nấy.', b3=dict(XONGN), c3=goc.thap(-.8, .4),
       cast=[C('toi', (-.8, .4), tay='chi', expr='happy', act=[[0, 'vay']])], kb=K('góc thấp Tràng', 'Tràng đứng dậy giơ tay', mt='đêm', am='nhạc lên')),
  dict(say='Lù hỏi lại: làng chài, làng gốm chưa có ống đấu thì sao?', b3=dict(XONGN), c3=goc.can(-2.0, -.3, lech=.8, xa=2.4, l=40),
       cast=[C('lu', (-2.0, -.3), pose='ngoi', expr='surprised')], kb=K('cận Lù hỏi', 'Lù ngẩng lên', mt='đêm', am='')),
  dict(say='Bác Thọ cười, vỗ đùi: mai tôi khắc thêm hai ống y hệt.', b3=dict(XONGN), c3=goc.can(-3.0, .5, lech=-.8, xa=2.4, l=40),
       cast=[C('tho', (-3.0, .5), pose='ngoi', expr='happy', act=[[0, 'gat']])], kb=K('cận bác Thọ cười', 'bác vỗ đùi', mt='đêm', am='')),
  dict(say='Bà cụ Tứ dặn: đổi thì đổi cho thật thà, người ta mới quay lại.', b3=dict(XONGN), c3=goc.can(3.0, -.3, lech=.8),
       cast=[C('me', (3.0, -.3), face=-1, pose='ngoi', expr='happy', act=[[0, 'gat']])], kb=K('cận bà cụ Tứ dặn', 'bà gật gù', mt='đêm', am='nhạc ấm')),
 ],
 [
  dict(say='Sáng hôm sau, bè phao xếp đầy hàng: vải nâu, lưỡi cuốc, dao, rổ đan.', b3=dict(BN), c3=goc.toan(VX - 10.0, 4.6, xa=10, cao=3.4, lech=-1.5, day=2),
       cast=[C('ld', V(-12.0, 4.6), expr='normal', tag=False), C('toi', V(-9.8, 4.6), face=-1, expr='normal', tag=False), C('lu', V(-7.8, 4.6), face=-1, expr='happy', tag=False)],
       kb=K('toàn cảnh bến sông, bè chất hàng', 'ba người đứng trên bờ', 'ông lái đò, Lù', 'sáng ngày 171', 'tiếng nước')),
  dict(say='Kiện vải gói lá chuối, phủ áo tơi lá cọ, buộc chặt trên sàn tre.', b3=dict(BN), c3=goc.dac_ta(VX - 8.0, 8.3, .3, 4.0, 1.4, 30),
       cast=[], kb=K('đặc tả bè chất kiện hàng', 'kiện vải phủ áo tơi', mt='sáng', am='')),
  dict(say='Thị đưa Lù bó thẻ tre ghi giá, mỗi thứ hàng một thẻ, tính bằng bơ gạo.', b3=dict(BN), c3=goc.can(VX - 7.6, 4.6, lech=.7),
       cast=[C('thi', V(-7.6, 4.6), face=-1, do='so', expr='normal', act=[[0, 'gat']])], kb=K('cận thị trao bó thẻ', 'thị đưa thẻ tre', mt='sáng', am='')),
  dict(say='Tôi dặn Lù: đến làng nào cũng đong bằng đấu chung, ghi đủ vào thẻ.', b3=dict(BN), c3=goc.nghieng(VX - 8.7, 4.6, ben=1, xa=3.6),
       cast=[C('toi', V(-9.8, 4.6), expr='normal', act=[[0, 'gat']]), C('lu', V(-7.6, 4.6), face=-1, do='so', expr='happy')], kb=K('Tràng dặn Lù', 'Tràng vỗ vai Lù', 'Lù', 'sáng', '')),
  dict(say='Lù vỗ ngực: anh cứ yên tâm, em nhớ từng vạch.', b3=dict(BN), c3=goc.can(VX - 7.6, 4.6, lech=-.8),
       cast=[C('lu', V(-7.6, 4.6), face=-1, expr='happy', act=[[0, 'dap']])], kb=K('cận Lù vỗ ngực', 'Lù cười', mt='sáng', am='')),
  dict(say='Ông lái đò chống sào. Đò kéo bè rẽ vào con lạch cũ sau đồi.', b3=dict(BN), c3=goc.can(VX - 12.0, 4.6, lech=.7),
       cast=[C('ld', V(-12.0, 4.6), expr='happy', act=[[0, 'vay']])], kb=K('cận ông lái đò ra bến', 'ông vẫy tay', mt='sáng', am='tiếng sào')),
 ],
 [
  dict(say='Gần trưa, đến khúc lạch cạn, bè chở nặng sát đáy, mắc vào bãi sỏi.', b3=dict(BC), c3=goc.dac_ta(VX - 8.0, 8.3, .3, 4.0, 1.4, 30),
       cast=[], kb=K('đặc tả bè mắc cạn, nước tràn sàn', 'bè nghiêng chìm', mt='trưa 171', am='nhạc hụt')),
  dict(say='Nước tràn lên sàn tre. Lù lội xuống đẩy đến đỏ mặt, bè vẫn không nhích.', b3=dict(BC), c3=goc.trung(VX - 9.0, 4.6, lech=-.8, xa=4.6),
       cast=[C('lu', V(-10.0, 4.6), pose='cui', expr='angry', act=[[0, 'dap'], [1.2, 'dap']]), C('kt', V(-8.0, 4.6), face=-1, pose='cui', expr='sad', act=[[.5, 'dap']])],
       kb=K('Lù và Khoát đẩy bè', 'hai người cúi đẩy', 'Khoát', 'trưa', 'tiếng nước')),
  dict(say='Ông lái đò nhìn vạch khắc trên cọc tre: phải đợi xế chiều nước mới lên.', b3=dict(BC), c3=goc.can(VX - 12.0, 4.6, lech=-.7),
       cast=[C('ld', V(-12.0, 4.6), expr='normal', act=[[0, 'lac']])], kb=K('cận ông lái đò xem vạch nước', 'ông lắc đầu', mt='trưa', am='')),
  dict(say='Tôi tính lại. Bè chở hai mươi kiện, mà lạch chỉ sâu hơn một gang tay.', b3=dict(BC), c3=goc.can(VX - 9.8, 4.6, lech=.8),
       cast=[C('toi', V(-9.8, 4.6), expr='sad', act=[[0, 'gat']])], kb=K('cận Tràng tính', 'Tràng đếm ngón tay', mt='trưa', am='')),
  dict(say='Bè càng nặng càng chìm sâu. Phải chia hàng ra hai bè, mỗi bè nhẹ một nửa.', b3=dict(BC), c3=goc.thap(VX - 9.8, 4.6),
       cast=[C('toi', V(-9.8, 4.6), tay='chi', expr='happy', act=[[0, 'vay']])], kb=K('góc thấp Tràng ra lệnh', 'Tràng chỉ ra bè', mt='trưa', am='nhạc bật')),
  dict(say='Cả đội dỡ bớt hàng, buộc thêm một bè nữa bằng ống bương mang theo.', b3=dict(BN), c3=goc.trung(VX - 9.0, 4.6, lech=.8, xa=4.6),
       cast=[C('kt', V(-10.0, 4.6), pose='cui', expr='normal', act=[[0, 'dap']]), C('lu', V(-8.0, 4.6), face=-1, pose='cui', expr='happy', act=[[.4, 'dap']])],
       kb=K('buộc bè thứ hai', 'tay siết lạt', 'Khoát', 'chiều 171', 'tiếng lạt')),
  dict(say='Xế chiều nước lên. Hai bè nhẹ lướt qua bãi sỏi, đò kéo đi băng băng.', b3=dict(BN), c3=goc.dac_ta(VX - 8.0, 8.3, .3, 4.2, 1.6, 28),
       cast=[], kb=K('đặc tả bè nổi cao trở lại', 'bè lướt đi', mt='xế chiều', am='nhạc lên')),
  dict(say='Từ đó, Lù khắc lên mạn bè một vạch chở tối đa. Không ai được chất quá.', b3=dict(BN), c3=goc.can(VX - 8.0, 4.6, lech=.8, xa=2.4, l=40),
       cast=[C('lu', V(-8.0, 4.6), face=-1, do='so', expr='happy', act=[[0, 'dap']])], kb=K('cận Lù khắc vạch', 'Lù khắc dao', mt='xế chiều', am='')),
 ],
 [
  dict(say='Phiên chợ ngày một trăm bảy mươi lăm, người năm làng lần đầu gặp nhau ở bãi bồi.', b3=dict(CV), c3=goc.toan(CX, 1.0, xa=10, cao=3.4, lech=-1.6, day=2),
       cast=[C('lch', M(-2.4, .2), expr='happy', tag=False), C('lg', M(-.8, .9), expr='normal', tag=False), C('ln', M(.8, .2), face=-1, expr='happy', tag=False), C('td', M(2.4, .9), face=-1, expr='happy', tag=False)],
       kb=K('toàn cảnh chợ bãi bồi đông năm làng', 'người các làng gánh hàng', 'người làng chài, làng gốm, làng trên, làng Đông', 'phiên chợ ngày 175', 'tiếng chợ')),
  dict(say='Người làng chài gánh cá khô. Người làng gốm chở chum vại bằng bè.', b3=dict(CV), c3=goc.can(M(-2.4, 1.0)[0], 1.0, lech=-.8),
       cast=[C('lch', M(-2.4, 1.0), do='ganh', expr='happy', act=[[0, 'gat']])], kb=K('cận người làng chài gánh cá', 'anh cười', mt='ngày', am='')),
  dict(say='Họ mang cả lưỡi câu gỉ sang, xin đổi lưỡi câu thép tôi của xưởng.', b3=dict(CV), c3=goc.can(M(-2.4, 1.0)[0], 1.0, lech=.8, xa=2.4, l=40),
       cast=[C('lch', M(-2.4, 1.0), do='ganh', expr='normal', act=[[0, 'gat']])], kb=K('cận người làng chài xin đổi lưỡi câu', 'anh gật đầu', mt='ngày', am='')),
  dict(say='Làng trên gánh khoai, làng Đông gánh than củi và sắt vụn.', b3=dict(CV), c3=goc.trung(M(1.6, 1.0)[0], 1.0, lech=.8, xa=4.6),
       cast=[C('ln', M(.6, 1.0), do='ganh', expr='happy'), C('td', M(2.6, 1.0), face=-1, do='ganh', expr='happy')], kb=K('người làng trên và làng Đông gánh hàng', 'hai người gánh', mt='ngày', am='')),
  dict(say='Ai cũng đong qua cột đấu chung. Giá đổi treo trên thẻ tre, tính bằng bơ gạo.', b3=dict(CV), c3=goc.dac_ta(CX, 1.95, 1.3, 2.3, .3, 38),
       cast=[], kb=K('đặc tả cột đấu chung + thẻ giá', 'ống bương khắc vạch', mt='ngày', am='')),
  dict(say='Người làng gốm và người làng chài cãi nhau: một chiếc chum đổi mấy xâu cá?', b3=dict(CV), c3=goc.nghieng(M(.1, 1.0)[0], 1.0, ben=1, xa=3.6),
       cast=[C('lg', M(-1.0, 1.0), expr='angry', act=[[0, 'lac']]), C('lch', M(1.2, 1.0), face=-1, expr='angry', act=[[.6, 'vay']])], kb=K('hai người cãi giá', 'hai người khua tay', 'người làng chài', 'ngày', '')),
  dict(say='Thị chỉ lên thẻ: chum bốn bơ, xâu cá một bơ. Vậy bốn xâu một chum.', b3=dict(CV), c3=goc.can(M(-3.0, 1.0)[0], 1.0, lech=.8),
       cast=[C('thi', M(-3.0, 1.0), tay='chi', expr='normal', act=[[0, 'vay']])], kb=K('cận thị chỉ thẻ giá', 'thị giơ tay', mt='ngày', am='')),
  dict(say='Ông làng gốm nhẩm lại, gật đầu cái rụp. Chẳng ai phải cãi nữa.', b3=dict(CV), c3=goc.can(M(-1.0, 1.0)[0], 1.0, lech=-.8, xa=2.4, l=40),
       cast=[C('lg', M(-1.0, 1.0), expr='happy', act=[[.8, 'gat']])], kb=K('cận người làng gốm', 'ông gật đầu', mt='ngày', am='nhạc ấm')),
  dict(say='Khoai làng trên đổi sắt làng Đông. Vải xóm tôi đổi cá khô làng chài.', b3=dict(CV), c3=goc.trung(M(-.4, 1.0)[0], 1.0, lech=-.8, xa=4.8),
       cast=[C('thi', M(-1.4, 1.0), do='ro', expr='happy'), C('lch', M(.6, 1.0), face=-1, do='ganh', expr='happy', act=[[.6, 'gat']])], kb=K('thị đổi vải lấy cá', 'trao tay', 'người làng chài', 'ngày', 'tiếng chợ')),
  dict(say='Tôi đứng giữa chợ nghe tiếng đong đếm. Chẳng ai nhắc đến hiệu buôn.', b3=dict(CV), c3=goc.thap(M(.4, 1.0)[0], 1.0),
       cast=[C('toi', M(.4, 1.0), expr='happy', act=[[0, 'gat']])], kb=K('góc thấp Tràng giữa chợ', 'Tràng mỉm cười', mt='ngày', am='nhạc lên')),
 ],
 [
  dict(say='Sắt vụn làng Đông về đến xưởng, lò rèn đỏ lửa trở lại.', b3=dict(XONG), c3=goc.trung(-1.4, .3, lech=.8, xa=4.6),
       cast=[C('tho', (-2.4, .3), do='bua', expr='happy', act=[[0, 'dap'], [1.2, 'dap']]), C('td', (-.4, .3), face=-1, expr='happy')], kb=K('hai bác thợ ở xưởng', 'bác Thọ nện búa', 'thợ rèn làng Đông', 'ngày 176', 'tiếng búa')),
  dict(say='Bác thợ làng Đông rèn thô ngay ở làng mình, gánh sang phôi cuốc, phôi dao.', b3=dict(XONG), c3=goc.can(-.4, .3, lech=.8),
       cast=[C('td', (-.4, .3), face=-1, expr='normal', act=[[0, 'gat']])], kb=K('cận thợ làng Đông', 'bác gật đầu', mt='ngày', am='')),
  dict(say='Bác Thọ chỉ việc tôi nước, mài lưỡi. Mỗi ngày ra gấp đôi trước.', b3=dict(XONG), c3=goc.can(-2.4, .3, lech=-.8),
       cast=[C('tho', (-2.4, .3), do='bua', expr='happy', act=[[0, 'dap']])], kb=K('cận bác Thọ', 'bác cười', mt='ngày', am='tiếng búa')),
  dict(say='Lưỡi cuốc theo bè về làng trên đổi khoai. Lưỡi câu xuống làng chài đổi cá.', b3=dict(XONG), c3=goc.trung(.4, .2, lech=-.8, xa=4.6),
       cast=[C('lu', (-.6, .2), do='ganh', expr='happy'), C('toi', (1.4, .2), face=-1, expr='happy', act=[[.6, 'gat']])], kb=K('Lù gánh hàng ra bè', 'Lù gánh, Tràng tiễn', 'Lù', 'ngày', '')),
  dict(say='Hàng đi một vòng, không qua tay hiệu buôn nào, mà làng nào cũng có thứ mình thiếu.', b3=dict(XONG), c3=goc.thap(1.4, .2),
       cast=[C('toi', (1.4, .2), expr='happy', act=[[0, 'vay']])], kb=K('góc thấp Tràng', 'Tràng giơ tay vẽ vòng', mt='ngày', am='nhạc lên')),
  dict(say='Thị đếm hàng về: khoai, cá khô, chum vại, đủ cho cả xóm qua tháng này.', b3=dict(XONG), c3=goc.trung(3.0, .2, lech=.8, xa=4.6),
       cast=[C('thi', (2.0, .2), do='so', expr='happy', act=[[0, 'gat']]), C('me', (4.0, .2), face=-1, do='ro', expr='happy')], kb=K('thị và bà cụ Tứ kiểm hàng', 'thị đếm thẻ', 'bà cụ Tứ', 'chiều 176', 'nhạc ấm')),
 ],
 [
  dict(say='Ở phố tỉnh, chủ hiệu buôn ngồi nhìn ra bến, vắng hẳn đò hàng.', b3=dict(PH), c3=goc.toan(VX + 40, 1.0, xa=10, cao=3.0, lech=-1.6, day=2),
       cast=[C('tu', V(40.0, 1.0), pose='cui', expr='normal', tag=False), C('hb', V(42.0, 1.0), face=-1, expr='angry', tag=False)],
       kb=K('toàn cảnh phố tỉnh, trước hiệu buôn', 'quản Tuất khúm núm trước chủ hiệu buôn', 'quản Tuất, chủ hiệu buôn', 'ngày 177', 'nhạc căng')),
  dict(say='Quản Tuất khúm núm: bọn ngụ cư đi lạch sau đồi, không qua bến tỉnh nữa.', b3=dict(PH), c3=goc.can(VX + 40.0, 1.0, lech=-.7),
       cast=[C('tu', V(40.0, 1.0), pose='cui', expr='sad')], kb=K('cận quản Tuất', 'Tuất cúi đầu', mt='ngày', am='')),
  dict(say='Chủ hiệu buôn gõ quạt xuống tay: hàng không qua bến, thì ta lên tận làng mà mua.', b3=dict(PH), c3=goc.can(VX + 42.0, 1.0, lech=.8, xa=2.4, l=40),
       cast=[C('hb', V(42.0, 1.0), face=-1, tay='chi', expr='angry', act=[[0, 'vay']])], kb=K('cận chủ hiệu buôn', 'ông phẩy tay', mt='ngày', am='')),
  dict(say='Mua hết khoai, hết thóc từ gốc, trả giá cao gấp rưỡi.', b3=dict(PH), c3=goc.trung(VX + 41.0, 1.0, lech=-.8, xa=4.8),
       cast=[C('tu', V(40.0, 1.0), pose='cui', expr='surprised'), C('hb', V(42.0, 1.0), face=-1, expr='smug', act=[[.6, 'gat']])], kb=K('chủ hiệu buôn ra lệnh', 'ông gật gù', 'quản Tuất', 'ngày', '')),
  dict(say='Đến mùa giáp hạt, xem chúng lấy gì mà đổi.', b3=dict(PH), c3=goc.thap(VX + 42.0, 1.0),
       cast=[C('hb', V(42.0, 1.0), face=-1, expr='smug', act=[[0, 'lac']])], kb=K('góc thấp chủ hiệu buôn', 'ông cười nhạt', mt='ngày', am='nhạc căng')),
  dict(say='Quản Tuất cười, cúi rạp thêm lần nữa.', b3=dict(PH), c3=goc.can(VX + 40.0, 1.0, lech=.8, xa=2.4, l=40),
       cast=[C('tu', V(40.0, 1.0), pose='cui', expr='happy', act=[[0, 'gat']])], kb=K('cận quản Tuất cúi rạp', 'Tuất cười', mt='ngày', am='')),
 ],
 [
  dict(say='Mấy hôm sau, ông lái đò hớt hải chạy vào xưởng.', b3=dict(XONGT), c3=goc.lia(4.6, 1.8, y=.2, xa=5.0),
       cast=[C('ld', (5.2, .2), wto=[1.8, .2], mv=.9, face=-1, expr='surprised')], kb=K('lia theo ông lái đò chạy vào', 'ông chạy', mt='chiều 178', am='nhạc căng')),
  dict(say='Người của hiệu buôn đang đi khắp làng trên, mua khoai, mua thóc với giá rất cao.', b3=dict(XONGT), c3=goc.can(1.8, .2, lech=-.8),
       cast=[C('ld', (1.8, .2), face=-1, expr='sad', act=[[0, 'lac']])], kb=K('cận ông lái đò báo tin', 'ông thở dốc', mt='chiều', am='')),
  dict(say='Nhà nào túng tiền cũng bán. Bán cả phần thóc để dành cho mùa giáp hạt.', b3=dict(XONGT), c3=goc.can(1.8, .2, lech=.8, xa=2.4, l=40),
       cast=[C('ld', (1.8, .2), face=-1, expr='sad', act=[[0, 'lac']])], kb=K('cận ông lái đò', 'ông lắc đầu', mt='chiều', am='')),
  dict(say='Thị lo lắng: giá cao thì ai chẳng bán. Mình đâu cấm người ta được.', b3=dict(XONGT), c3=goc.can(3.4, .1, lech=.8),
       cast=[C('thi', (3.4, .1), face=-1, expr='sad')], kb=K('cận thị lo lắng', 'thị cúi mặt', mt='chiều', am='')),
  dict(say='Bác Thọ thở dài: hết khoai, làng trên lấy gì đổi cuốc của mình nữa.', b3=dict(XONGT), c3=goc.can(-2.6, .3, lech=-.8),
       cast=[C('tho', (-2.6, .3), expr='sad', act=[[0, 'lac']])], kb=K('cận bác Thọ thở dài', 'bác lắc đầu', mt='chiều', am='')),
  dict(say='Lù nóng nảy: hay mình cũng trả giá cao hơn hiệu buôn?', b3=dict(XONGT), c3=goc.can(1.6, .2, lech=-.8),
       cast=[C('lu', (1.6, .2), face=-1, expr='angry', act=[[0, 'dap']])], kb=K('cận Lù nóng nảy', 'Lù đập tay', mt='chiều', am='')),
  dict(say='Tôi lắc đầu. Đọ tiền với hiệu buôn thì mình thua chắc.', b3=dict(XONGT), c3=goc.trung(.6, .2, lech=-.8, xa=4.6),
       cast=[C('toi', (-.4, .2), expr='sad', act=[[0, 'lac']]), C('lu', (1.6, .2), face=-1, expr='sad')], kb=K('Tràng lắc đầu với Lù', 'Tràng lắc đầu', 'Lù', 'chạng vạng', '')),
  dict(say='Tôi nhớ nạn đói đầu năm. Cái đói không đến lúc chợ đông. Nó đến vào mùa giáp hạt.', b3=dict(XONGT), c3=goc.can(-.4, .2, lech=.8),
       cast=[C('toi', (-.4, .2), expr='sad')], kb=K('cận Tràng nhớ lại', 'Tràng trầm ngâm', mt='chạng vạng', am='nhạc trầm')),
  dict(say='Hiệu buôn đang vét thóc năm làng, chờ đến lúc mọi người không còn gì trong tay.', b3=dict(XONGT), c3=goc.thap(-.4, .2),
       cast=[C('toi', (-.4, .2), expr='angry', act=[[0, 'gat']])], kb=K('góc thấp Tràng', 'Tràng siết tay', mt='chạng vạng', am='')),
  dict(say='Muốn giữ mạng lưới này, năm làng phải có một cái kho của chính mình.', b3=dict(XONGT), c3=goc.can(-.4, .2, lech=-1.0, xa=2.4, l=40),
       cast=[C('toi', (-.4, .2), expr='normal')], kb=K('cận Tràng quyết', 'Tràng nhìn ra sông', mt='chạng vạng', am='nhạc treo, CÒN TIẾP')),
 ],
]

KIEM = ['Nối móc câu tập 35: chiều ngày 170, ông lái đò kể năm làng muốn đổi hàng (làng chài cá khô, làng gốm chum vại); mọi đường sông phải qua bến tỉnh, nơi hiệu buôn chờ.',
        'Giữ dữ kiện cũ: bè phao ống bương buộc mạn đò ông lái đò (tập 31); vạch nước ông lái đò khắc (tập 18); hiệu buôn tỉnh bao mua thuyền muối (tập 32); ống đấu chung 5–10 bơ, 3 ống y hệt cho 3 làng (tập 26, 35); thợ rèn làng Đông hứa gánh than củi + sắt vụn (tập 35); xưởng thiếu sắt sau đêm cháy (tập 33).',
        'Kỹ thuật/kinh tế hợp lý 1945: đi đường lạch nông bằng bè phao (lực nổi, mớn nước tăng theo tải → chia tải, khắc vạch chở tối đa, đi theo con nước); quy mọi hàng về một đơn vị chung (bơ gạo đong bằng đấu chung) để đổi nhiều thứ hàng; chia công đoạn rèn (rèn thô tại làng Đông, tôi + mài ở xưởng).',
        'Thất bại/sửa: bè chở 20 kiện mắc cạn ở lạch sỏi, nước tràn sàn → đợi nước lên + chia hai bè nhẹ → qua được; Lù khắc vạch chở tối đa trên mạn bè.',
        'Chi tiết nguyên tác: Tràng, thị, bà cụ Tứ, xóm ngụ cư, nạn đói 1945 (Vợ nhặt – Kim Lân, SGK Ngữ văn 12). Nhân vật hư cấu: Chánh Hợi (không xuất hiện), quản Tuất, chủ hiệu buôn, bác Thọ, Lù, Khoát, ông lái đò, người làng trên, thợ rèn làng Đông, người làng chài, người làng gốm (mới).',
        'Kiểu hình 2.5D: xưởng (lán mới, chạng vạng/đêm đống lửa 2D), bến sông + bè (van, x 360: be_noi/be_chim), phố tỉnh (x 400), chợ bãi bồi (x −60); không có vật 3D mới.',
        'Móc câu tập 37 «Kho lương thực chung»: hiệu buôn cho người lên tận làng mua vét khoai, thóc giá gấp rưỡi, nhà túng bán cả thóc để dành mùa giáp hạt; Tràng: năm làng phải có một cái kho của chính mình.']
SO = ('Ngày 170–178. Chiều 170: ông lái đò nhớ CON LẠCH CŨ chảy vòng sau đồi nối làng chài, làng gốm, làng trên, không qua bến tỉnh, nhưng nông – đò to không đi được → đi bè phao ống bương. '
      'Đêm 170 bên đống lửa: Lù, bác Thọ rối vì năm thứ hàng mỗi đôi một giá; THỊ nghĩ ra quy mọi hàng ra BƠ GẠO đong bằng đấu chung, giá ghi thẻ tre (cái thước chung); bà cụ Tứ: đổi cho thật thà. '
      'Sáng 171: bè đầu tiên (vải nâu, lưỡi cuốc, dao, rổ) + bó thẻ giá, Lù giữ thẻ; trưa 171 bè chở 20 kiện mắc cạn bãi sỏi, nước tràn sàn; ông lái đò: đợi xế chiều nước lên; chia hai bè nhẹ → qua; Lù khắc VẠCH CHỞ TỐI ĐA trên mạn bè. '
      'Phiên 175 ở chợ bãi bồi: người NĂM LÀNG gặp nhau – NGƯỜI LÀNG CHÀI (cast lch, hư cấu) gánh cá khô, NGƯỜI LÀNG GỐM (cast lg, hư cấu) chở chum vại bằng bè, làng trên khoai, làng Đông than củi + sắt vụn; giá: chum = 4 bơ, xâu cá khô = 1 bơ. '
      'Ngày 176: làng Đông rèn thô phôi cuốc, phôi dao; xưởng bác Thọ tôi nước, mài – sản lượng gấp đôi; lưỡi cuốc đổi khoai làng trên, lưỡi câu đổi cá làng chài; hàng về đủ cho xóm qua tháng. '
      'Ngày 177 ở phố tỉnh: chủ hiệu buôn biết đò hàng đi lạch sau đồi, ra lệnh lên tận làng mua vét khoai, thóc giá gấp rưỡi, «đến mùa giáp hạt xem chúng lấy gì mà đổi». '
      'Chiều 178: ông lái đò báo người hiệu buôn mua khắp làng trên, nhà túng bán cả thóc để dành; Tràng: năm làng phải có một cái kho của chính mình – tập 37.')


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
          thumb=dict(text='Mạng lưới năm làng', hl='năm làng', sub='Xuyên không – Vợ nhặt', badge=f'TẬP {N}'),
          b3d=dict(set='xuong', chay=1, dung=1, cho=1, van=1, lens_mul=1.0 if LAND else 1.25))
os.makedirs(OUT, exist_ok=True)
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w', encoding='utf-8'), ensure_ascii=False)
if __name__ == '__main__':
    for i, s in enumerate(S):
        for q in re.split(r'(?<=[.?!…])\s+', s['say']):
            if len(q.split()) > 20: print('CÂU DÀI', i, q)
        if i and S[i - 1]['c3'] == s['c3']: print('TRÙNG GÓC', i)
    print(len(S), 'cảnh', sum(len(s['say'].split()) for s in S), 'từ')
