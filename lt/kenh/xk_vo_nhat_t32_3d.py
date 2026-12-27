"""LIÊN THIÊN 2.5D – Vợ nhặt, Tập 32 «Kẻ thua cuộc trong cuộc chơi» (28/12/2026 lượt 00:23). Ý 28 trong dàn ý của chủ: địa chủ mất khách, liên kết thế lực khác để triệt hạ Tràng.
Toàn bộ phóng tác. Bối cảnh 3D 'xuong' + cho + xom + van (đường đi tỉnh x≈360) + VẬT MỚI tập 32: thuyền muối, thúng muối, đồ đổi cho dân biển (dao, lưỡi câu, vải buồm).
Thất bại/sửa: hiệu buôn cấm bán muối + ép lái buôn bỏ vải → đón thuyền muối ở khúc sông dưới → chủ thuyền sợ mất mối, từ chối → đổi đồ dân biển cần (thuyền xuôi về khoang rỗng) → thuyền ghé đổi muối.
Móc câu tập 33: quản Tuất chở về cả chục can dầu hỏa giữa lúc cả vùng khan dầu; mái lán xưởng toàn tranh khô.
python3 xk_vo_nhat_t32_3d.py <thu_muc> [landscape] -> spec.json
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'b3d'))
import goc
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
LAND = len(sys.argv) > 2 and sys.argv[2] == 'landscape'
N = 32
# CAST chép nguyên từ tập 31 (_khung_tap + lu/tho/mo/bh/bn/d1–d3/tb/kt/lb/nl)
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
TENTAP = 'Kẻ thua cuộc trong cuộc chơi'
C = lambda c, w, **k: dict(c=c, w=list(w), **k)
K = lambda hd, kt, nvp='không', mt='theo nền', am='': dict(hd=hd, kt=kt, nvp=nvp, mt=mt, am=am)
CX = -60                         # góc chợ bãi bồi (lang1945.cho_ngheo)
M = lambda x, y: (CX + x, y)
XO = 60                          # góc xóm ngụ cư (lang1945.xom_dien)
X = lambda x, y: (XO + x, y)
VX = 360                         # góc đường đi tỉnh + bến sông + phố tỉnh (lang1945.van_chuyen)
V = lambda x, y: (VX + x, y)
CV = dict(cho_leu=1, cho_hang=1, cho_dau=1)                                                      # chợ phiên
XN = dict(dem=1, dem_exp=-.75, dem_op=.24)                                                       # xưởng tối (trăng)
XD = dict()                                                                                      # sân xưởng ngày
PD = dict(dem=1, dem_exp=-.8, dem_op=.26)                                                        # phố tỉnh gần sáng
TH = dict(be_noi=1, thuyen_muoi=1, muoi_thuyen=1)                                                # bến: bè + thuyền muối còn đầy
TEN = ['Lời hứa ở hiệu buôn (gần sáng 146)', 'Kẻ mất khách (147)', 'Không một hạt muối (148–149)', 'Muối từ biển (149–150)',
       'Thuyền muối nói không (151)', 'Khoang thuyền rỗng (151–153)', 'Đổi chứ không bán (153–154)', 'Mùi dầu hỏa (154–155)']
P = [
 [
  dict(say='Tôi là người xuyên không vào thân anh Tràng.', b3=dict(PD), c3=goc.toan(VX + 40, 1.0, xa=10, cao=3.0, lech=-1.6, day=2),
       cast=[C('tu', V(40.0, 1.0), pose='cui', expr='normal', tag=False), C('hb', V(42.0, 1.0), face=-1, expr='normal', tag=False)],
       kb=K('toàn cảnh phố tỉnh gần sáng, trước hiệu buôn', 'quản Tuất cúi chào chủ hiệu buôn', 'quản Tuất, chủ hiệu buôn', 'gần sáng ngày 146', 'nhạc mở')),
  dict(say='Tập trước, đội vận chuyển lên tỉnh, và tôi thấy quản Tuất cúi chào chủ hiệu buôn.', b3=dict(PD), c3=goc.can(VX + 40.0, 1.0, lech=-.7),
       cast=[C('tu', V(40.0, 1.0), pose='cui', expr='normal')], kb=K('cận quản Tuất', 'Tuất khúm núm', mt='gần sáng', am='')),
  dict(say='Lù nép sau hiên, nghe lỏm được mấy câu bên kia đường.', b3=dict(PD), c3=goc.can(VX + 30.0, .9, lech=.7, xa=3.0),
       cast=[C('lu', V(30.0, .9), pose='ngoi', expr='surprised')], kb=K('cận Lù ngồi nghe lỏm', 'Lù nghiêng tai', mt='gần sáng', am='nhạc căng')),
  dict(say='Chủ hiệu buôn nói, từ mai không bán muối, bán dầu cho ai buôn bán với xóm ngụ cư.', b3=dict(PD), c3=goc.can(VX + 42.0, 1.0, lech=.8, xa=2.4, l=40),
       cast=[C('hb', V(42.0, 1.0), face=-1, tay='chi', expr='angry', act=[[0, 'vay']])], kb=K('cận chủ hiệu buôn ra lệnh', 'ông phẩy tay', mt='gần sáng', am='')),
  dict(say='Còn vải của xóm ngụ cư, hiệu sẽ dặn các lái buôn đừng mua.', b3=dict(PD), c3=goc.trung(VX + 41.0, 1.0, lech=-.8, xa=4.8),
       cast=[C('tu', V(40.0, 1.0), pose='cui', expr='happy'), C('hb', V(42.0, 1.0), face=-1, expr='normal', act=[[1, 'gat']])], kb=K('quản Tuất và chủ hiệu buôn', 'chủ hiệu gật gù', 'quản Tuất', 'gần sáng', '')),
  dict(say='Quản Tuất cười, cúi rạp thêm một lần nữa.', b3=dict(PD), c3=goc.can(VX + 40.0, 1.0, lech=.8, xa=2.4, l=40),
       cast=[C('tu', V(40.0, 1.0), pose='cui', expr='happy', act=[[0, 'gat']])], kb=K('cận quản Tuất cúi rạp', 'Tuất cười', mt='gần sáng', am='')),
  dict(say='Tôi hiểu. Chánh Hợi đánh không nổi, giờ đi tìm người đánh hộ.', b3=dict(PD), c3=goc.thap(VX + 32.0, .9),
       cast=[C('toi', V(32.0, .9), expr='angry', act=[[0, 'gat']])], kb=K('góc thấp Tràng', 'Tràng siết tay', mt='gần sáng', am='nhạc căng')),
 ],
 [
  dict(say='Trên đường về, tôi mới thấy hết vì sao Chánh Hợi phải đi cầu cứu.', b3=dict(lat=1, van_cut=1, van_dap=1), c3=goc.toan(VX + 9.0, 1.0, xa=9, cao=3.0, lech=1.6, day=2),
       cast=[C('lu', V(7.6, .9), expr='normal', tag=False), C('toi', V(9.8, .9), expr='normal', tag=False), C('kt', V(12.0, .9), expr='normal', tag=False)],
       kb=K('toàn cảnh đường đắp, đội về làng', 'ba người đi trên đường', 'Lù, Khoát', 'ngày 147', 'nhạc trầm')),
  dict(say='Cối giã cho thuê của nhà Chánh bỏ không, vì tá điền mang thóc ra xưởng xay.', b3=dict(XD), c3=goc.trung(1.4, .6, lech=.8, xa=4.8),
       cast=[C('d1', (.4, .6), do='ganh', expr='happy'), C('tho', (2.4, .6), face=-1, expr='happy', act=[[1, 'gat']])], kb=K('tá điền gánh thóc tới xưởng', 'bác Thọ đón', 'tá điền', 'ngày 147', 'tiếng chày')),
  dict(say='Xay ở xưởng nửa bơ gạo một thúng, rẻ bằng nửa cối nhà Chánh.', b3=dict(XD), c3=goc.can(.4, .6, lech=-.7),
       cast=[C('d1', (.4, .6), do='ganh', expr='happy', act=[[0, 'gat']])], kb=K('cận tá điền', 'anh gật đầu', mt='ngày', am='')),
  dict(say='Thóc nhà Chánh trước bán giá cắt cổ. Nay chợ bãi bồi có đấu chung, chẳng ai mua.', b3=dict(CV), c3=goc.dac_ta(CX, 1.95, 1.3, 2.3, .3, 38),
       cast=[], kb=K('đặc tả cột đấu chung ở chợ', 'ống bương khắc vạch', mt='ngày 147', am='tiếng chợ')),
  dict(say='Ông mõ kể, kho nhà Chánh ứ thóc, mấy bao dưới đáy đã bắt đầu mốc.', b3=dict(CV), c3=goc.can(CX + 1.6, 1.0, lech=.7),
       cast=[C('mo', M(1.6, 1.0), face=-1, expr='normal', act=[[0, 'lac']])], kb=K('cận ông mõ kể chuyện', 'ông lắc đầu', mt='ngày', am='')),
  dict(say='Người lĩnh canh trước kia cúi đầu xin vay, nay có việc làm, ăn theo vạch thẻ tre.', b3=dict(CV), c3=goc.trung(CX - .6, 1.0, lech=-.8, xa=4.6),
       cast=[C('d2', M(-1.6, 1.0), expr='happy'), C('d3', M(.4, 1.0), face=-1, expr='happy', act=[[0, 'gat']])], kb=K('hai người lĩnh canh ở chợ', 'họ cười nói', 'dân làng', 'ngày', '')),
  dict(say='Ông lão bảo tôi, kẻ quen thắng mà thua thì không bao giờ chịu nhận thua.', b3=dict(CV), c3=goc.can(CX + 3.4, 1.0, lech=-.8, xa=2.4, l=40),
       cast=[C('ong', M(3.4, 1.0), face=-1, expr='sad', act=[[0, 'lac']])], kb=K('cận ông lão', 'ông nhìn xa', mt='chiều 147', am='nhạc trầm')),
 ],
 [
  dict(say='Hai hôm sau, bà hàng nước gánh đôi quang gánh rỗng từ chợ huyện về xóm.', b3=dict(), c3=goc.toan(XO, .8, xa=9, cao=3.0, lech=1.5, day=2),
       cast=[C('bh', X(-1.0, .7), do='ganh', wto=[XO + 1.2, .7], mv=.9, expr='sad', tag=False), C('thi', X(2.6, .8), face=-1, expr='normal', tag=False)],
       kb=K('toàn cảnh xóm ngụ cư', 'bà hàng nước gánh gánh rỗng về', 'thị', 'ngày 149', 'nhạc hụt')),
  dict(say='Hàng xén nào cũng lắc đầu. Người xóm ngụ cư thì không bán một hạt muối.', b3=dict(), c3=goc.can(XO + 1.2, .7, lech=-.7),
       cast=[C('bh', X(1.2, .7), do='ganh', expr='sad', act=[[0, 'lac']])], kb=K('cận bà hàng nước', 'bà lắc đầu', mt='ngày', am='')),
  dict(say='Dầu hỏa cũng thế. Nhưng xóm tôi đã có đèn điện, chẳng còn cần dầu.', b3=dict(), c3=goc.can(XO - 3.0, .8, lech=.8, xa=2.4, l=40),
       cast=[C('toi', X(-3.0, .8), expr='normal', act=[[1, 'gat']])], kb=K('cận Tràng', 'Tràng bình thản', mt='ngày', am='')),
  dict(say='Muối thì khác. Không có muối thì không muối được dưa cà, không giữ được mắm cá.', b3=dict(), c3=goc.can(XO + 2.6, .8, lech=.7),
       cast=[C('thi', X(2.6, .8), face=-1, expr='sad', act=[[0, 'lac']])], kb=K('cận thị lo', 'thị nhíu mày', mt='ngày', am='')),
  dict(say='Thị đi một vòng xóm. Nhà nào cũng chỉ còn đáy hũ muối.', b3=dict(), c3=goc.trung(XO + 5.0, .8, lech=-.8, xa=4.6),
       cast=[C('thi', X(4.0, .8), expr='sad'), C('d3', X(6.0, .8), face=-1, expr='sad', act=[[0, 'lac']])], kb=K('thị hỏi nhà hàng xóm', 'người hàng xóm lắc đầu', 'dân làng', 'ngày 149', '')),
  dict(say='Người làm lụng đổ mồ hôi cả ngày, thiếu muối thì chân tay rã rời.', b3=dict(), c3=goc.can(XO - 5.0, .8, lech=.7),
       cast=[C('lu', X(-5.0, .8), pose='ngoi', expr='sad')], kb=K('cận Lù ngồi mệt', 'Lù lau mồ hôi', mt='chiều', am='')),
  dict(say='Tối ấy, lái buôn cũng sang báo. Hiệu buôn ép, ông không dám nhận một trăm tấm vải nữa.', b3=dict(XN), c3=goc.trung(1.2, .6, lech=.8, xa=4.8),
       cast=[C('lb', (.2, .6), expr='sad', act=[[1, 'lac']]), C('toi', (2.2, .6), face=-1, expr='surprised')], kb=K('lái buôn báo hủy đơn', 'ông cúi mặt', 'Tràng', 'tối ngày 149', 'nhạc căng')),
  dict(say='Một tay chặn muối, một tay chặn vải. Họ muốn xóm ngụ cư nghẹt thở.', b3=dict(XN), c3=goc.thap(2.2, .6),
       cast=[C('toi', (2.2, .6), face=-1, expr='angry', act=[[0, 'gat']])], kb=K('góc thấp Tràng', 'Tràng nắm chặt tay', mt='tối', am='nhạc căng')),
 ],
 [
  dict(say='Tôi nhớ, muối đâu có mọc ở tỉnh. Muối làm từ nước biển, phơi trên ruộng muối miền biển.', b3=dict(be_noi=1), c3=goc.can(VX - 9.8, 4.6, lech=.8, xa=2.4, l=40),
       cast=[C('toi', V(-9.8, 4.6), expr='normal', act=[[0, 'gat']])], kb=K('cận Tràng bên bến sông', 'Tràng nhìn xuôi dòng', mt='sáng ngày 149', am='tiếng nước')),
  dict(say='Ông lái đò kể, cứ đầu tháng lại có thuyền muối từ biển ngược sông lên.', b3=dict(be_noi=1), c3=goc.toan(VX - 10.0, 4.6, xa=10, cao=3.4, lech=-1.5, day=2),
       cast=[C('ld', V(-12.0, 4.6), expr='normal', tag=False), C('toi', V(-9.8, 4.6), face=-1, expr='normal', tag=False), C('lu', V(-7.8, 4.6), face=-1, expr='normal', tag=False)],
       kb=K('toàn cảnh bến sông', 'ông lái đò chỉ xuôi dòng', 'ông lái đò, Lù', 'ngày 149', 'tiếng nước')),
  dict(say='Nhưng thuyền vừa cập bến tỉnh, hiệu buôn đã bao mua sạch cả khoang.', b3=dict(be_noi=1), c3=goc.can(VX - 12.0, 4.6, lech=-.7),
       cast=[C('ld', V(-12.0, 4.6), expr='sad', act=[[0, 'lac']])], kb=K('cận ông lái đò', 'ông lắc đầu', mt='ngày', am='')),
  dict(say='Tôi bảo, vậy thì mình đón thuyền ở khúc sông dưới, trước khi nó tới bến tỉnh.', b3=dict(be_noi=1), c3=goc.can(VX - 9.8, 4.6, lech=-.8),
       cast=[C('toi', V(-9.8, 4.6), tay='chi', face=-1, expr='happy', act=[[0, 'vay']])], kb=K('cận Tràng chỉ xuôi sông', 'Tràng giơ tay', mt='ngày', am='nhạc bật')),
  dict(say='Thị lo lắng hỏi, mình lấy tiền đâu ra mà mua cả khoang muối?', b3=dict(be_noi=1), c3=goc.can(VX - 7.6, 4.6, lech=.7),
       cast=[C('thi', V(-7.6, 4.6), face=-1, expr='sad')], kb=K('cận thị hỏi', 'thị lo', mt='ngày', am='')),
  dict(say='Tôi bảo, không mua bằng tiền. Mình mang vải đi đổi.', b3=dict(be_noi=1), c3=goc.nghieng(VX - 8.7, 4.6, ben=1, xa=3.6),
       cast=[C('toi', V(-9.8, 4.6), expr='happy', act=[[0, 'gat']]), C('thi', V(-7.6, 4.6), face=-1, expr='normal')], kb=K('Tràng và thị', 'Tràng trấn an thị', 'thị', 'ngày', '')),
 ],
 [
  dict(say='Sáng ngày một trăm năm mươi mốt, đò kéo bè chở hai mươi tấm vải xuôi khúc sông dưới.', b3=dict(be_noi=1), c3=goc.dac_ta(VX - 8.0, 8.3, .3, 4.0, 1.4, 30),
       cast=[], kb=K('đặc tả bè có phao chở vải', 'bè nổi trên sông', mt='sáng ngày 151', am='tiếng nước')),
  dict(say='Gần trưa, cánh buồm nâu của thuyền muối hiện ra ở khúc quanh.', b3=dict(TH), c3=goc.toan(VX - 15.0, 4.6, xa=10, cao=3.0, lech=-1.4, day=2),
       cast=[C('toi', V(-13.2, 4.6), expr='surprised', tag=False), C('lu', V(-11.0, 4.6), face=-1, expr='happy', tag=False)],
       kb=K('toàn cảnh thuyền muối buồm nâu', 'Tràng và Lù đứng bờ nhìn', 'Lù', 'trưa ngày 151', 'nhạc bật')),
  dict(say='Chủ thuyền là một ông già da sạm nắng, đôi tay nứt nẻ vì muối mặn.', b3=dict(TH), c3=goc.can(VX - 16.0, 4.6, lech=.7),
       cast=[C('tm', V(-16.0, 4.6), expr='normal')], kb=K('cận chủ thuyền muối lên bờ', 'ông đứng thẳng', mt='trưa', am='')),
  dict(say='Ông sờ tấm vải, gật gù khen vải dày. Nhưng rồi ông lắc đầu.', b3=dict(TH), c3=goc.trung(VX - 15.0, 4.6, lech=-.8, xa=4.6),
       cast=[C('tm', V(-16.0, 4.6), expr='normal', act=[[0, 'gat'], [1, 'lac']]), C('toi', V(-14.0, 4.6), face=-1, expr='happy')], kb=K('chủ thuyền xem vải', 'ông gật rồi lắc', 'Tràng', 'trưa', '')),
  dict(say='Hiệu buôn mua muối của ông quanh năm. Bán cho tôi, sang năm ông mất mối.', b3=dict(TH), c3=goc.can(VX - 16.0, 4.6, lech=-.8, xa=2.4, l=40),
       cast=[C('tm', V(-16.0, 4.6), expr='sad', act=[[0, 'lac']])], kb=K('cận chủ thuyền từ chối', 'ông xua tay', mt='trưa', am='nhạc hụt')),
  dict(say='Thuyền nhổ sào đi tiếp. Đội tôi kéo bè về tay không.', b3=dict(be_noi=1), c3=goc.trung(VX - 12.1, 4.6, lech=.8, xa=4.8),
       cast=[C('toi', V(-13.2, 4.6), expr='sad'), C('lu', V(-11.0, 4.6), face=-1, expr='sad')], kb=K('Tràng và Lù đứng nhìn theo', 'hai người buồn', 'Lù', 'chiều 151', '')),
  dict(say='Lù ngồi phịch xuống bờ sông, đấm tay xuống cát.', b3=dict(be_noi=1), c3=goc.can(VX - 11.0, 4.6, lech=-.7, xa=3.0),
       cast=[C('lu', V(-11.0, 4.6), pose='ngoi', expr='angry', act=[[0, 'dap']])], kb=K('cận Lù ngồi bệt', 'Lù đấm tay', mt='chiều', am='')),
 ],
 [
  dict(say='Đêm ấy, tôi nghĩ mãi câu của ông chủ thuyền. Ông không chê vải, ông chỉ sợ mất mối.', b3=dict(XN), c3=goc.can(2.2, .6, lech=.8, xa=2.4, l=40),
       cast=[C('toi', (2.2, .6), face=-1, expr='normal')], kb=K('cận Tràng ngồi nghĩ', 'Tràng trầm ngâm', mt='đêm 151', am='côn trùng kêu')),
  dict(say='Thuyền muối ngược sông thì đầy khoang, nhưng xuôi về biển thì khoang rỗng.', b3=dict(XN), c3=goc.thap(2.2, .6),
       cast=[C('toi', (2.2, .6), face=-1, expr='happy', act=[[1, 'gat']])], kb=K('góc thấp Tràng nảy ý', 'Tràng ngẩng lên', mt='đêm', am='nhạc bật')),
  dict(say='Hiệu buôn chỉ biết mua muối, chưa từng bán cho dân biển thứ họ cần.', b3=dict(XN), c3=goc.can(-1.4, .7, lech=-.8),
       cast=[C('thi', (-1.4, .7), expr='surprised')], kb=K('cận thị lắng nghe', 'thị chăm chú', mt='đêm', am='')),
  dict(say='Dân biển cần gì? Ông lái đò bảo: lưỡi câu, dao, và vải dày làm buồm.', b3=dict(XN), c3=goc.can(.2, .6, lech=.7),
       cast=[C('ld', (.2, .6), expr='happy', act=[[0, 'gat']])], kb=K('cận ông lái đò', 'ông đếm ngón tay', mt='đêm', am='')),
  dict(say='Bác Thọ đốt lò suốt hai đêm, rèn lưỡi câu thép tôi có ngạnh, và những con dao mỏng.', b3=dict(XD), c3=goc.can(-2.75, 3.55, lech=2.4),
       cast=[C('tho', (-2.75, 3.55), do='kim', expr='happy', act=[[0, 'dap'], [1, 'dap']])], kb=K('cận bác Thọ bên đe', 'bác gõ búa', mt='ngày 152', am='tiếng búa')),
  dict(say='Thị cùng các chị dệt vải gai sợi to, dày gấp đôi vải thường.', b3=dict(XD), c3=goc.trung(.4, .7, lech=.8, xa=4.6),
       cast=[C('thi', (-.6, .7), pose='ngoi', expr='normal', act=[[0, 'dap']]), C('bh', (1.4, .7), face=-1, pose='ngoi', expr='happy')], kb=K('thị và bà hàng nước dệt vải gai', 'tay thoăn thoắt', 'bà hàng nước', 'ngày 152', 'tiếng thoi')),
  dict(say='Vải nhúng nước củ nâu thì ngấm nước biển cũng lâu mục.', b3=dict(do_bien=1), c3=goc.dac_ta(VX - 1.4, 5.2, .25, 2.2, .7, 34),
       cast=[], kb=K('đặc tả cuộn vải buồm nhuộm nâu', 'cuộn vải dày', mt='ngày 153', am='')),
  dict(say='Tôi tính, thuyền muối ghé bãi bồi, xuôi về có hàng để bán, mỗi chuyến lời gấp đôi.', b3=dict(XD), c3=goc.can(2.0, .7, lech=-.8, xa=2.4, l=40),
       cast=[C('toi', (2.0, .7), face=-1, tay='chi', expr='happy', act=[[0, 'vay']])], kb=K('cận Tràng tính toán', 'Tràng đếm ngón tay', mt='ngày', am='')),
  dict(say='Không bắt ông bỏ hiệu buôn. Chỉ xin ông chia cho xóm ngụ cư một phần khoang.', b3=dict(XD), c3=goc.nghieng(1.0, .7, ben=1, xa=3.6),
       cast=[C('tho', (.0, .7), expr='happy', act=[[1, 'gat']]), C('toi', (2.0, .7), face=-1, expr='happy')], kb=K('Tràng và bác Thọ', 'bác gật gù', 'bác Thọ', 'ngày', 'nhạc ấm')),
 ],
 [
  dict(say='Ngày một trăm năm mươi ba, chúng tôi bày dao, lưỡi câu, cuộn vải buồm lên bờ sông chờ thuyền.', b3=dict(TH, do_bien=1), c3=goc.toan(VX - 6.0, 4.4, xa=10, cao=3.2, lech=1.4, day=2),
       cast=[C('toi', V(-8.0, 4.4), expr='normal', tag=False), C('lu', V(-5.8, 4.4), face=-1, expr='normal', tag=False)],
       kb=K('toàn cảnh bờ sông bày đồ đổi', 'Tràng và Lù chờ thuyền', 'Lù', 'ngày 153', 'tiếng nước')),
  dict(say='Chủ thuyền ghé vào, cầm con dao lên, búng thử vào lưỡi. Tiếng thép kêu trong.', b3=dict(TH, do_bien=1), c3=goc.can(VX - 3.0, 4.4, lech=.7),
       cast=[C('tm', V(-3.0, 4.4), face=-1, expr='surprised', act=[[1, 'gat']])], kb=K('cận chủ thuyền thử dao', 'ông búng lưỡi dao', mt='ngày', am='tiếng thép')),
  dict(say='Ông thử bẻ một lưỡi câu. Lưỡi cong đi rồi bật lại, không gãy.', b3=dict(TH, do_bien=1), c3=goc.dac_ta(VX - .3, 5.25, .07, 1.3, .9, 40),
       cast=[], kb=K('đặc tả mẹt dao và lưỡi câu', 'thép sáng', mt='ngày', am='')),
  dict(say='Ông bảo, ngoài biển, một lưỡi câu tốt quý hơn bơ gạo, vì nó câu được cả trăm con cá.', b3=dict(TH, do_bien=1), c3=goc.can(VX - 3.0, 4.4, lech=-.8, xa=2.4, l=40),
       cast=[C('tm', V(-3.0, 4.4), face=-1, expr='happy', act=[[0, 'gat']])], kb=K('cận chủ thuyền vui', 'ông cười', mt='ngày', am='')),
  dict(say='Ông lấy vải gai buộc thử lên cột buồm, kéo căng, vải không rách.', b3=dict(TH), c3=goc.dac_ta(VX - 19.1, 8.9, 2.6, 7.0, .3, 30),
       cast=[], kb=K('đặc tả cánh buồm thuyền muối', 'buồm căng gió', mt='ngày', am='tiếng gió')),
  dict(say='Rồi ông cười. Lần này không phải bán, mà là đổi. Hiệu buôn đâu cấm được ai đổi hàng.', b3=dict(TH, do_bien=1), c3=goc.trung(VX - 4.1, 4.4, lech=-.8, xa=4.6),
       cast=[C('toi', V(-5.2, 4.4), expr='happy'), C('tm', V(-3.0, 4.4), face=-1, expr='happy', act=[[0, 'gat']])], kb=K('Tràng và chủ thuyền bắt tay', 'hai người cười', 'chủ thuyền muối', 'ngày', 'nhạc ấm')),
  dict(say='Năm thúng muối đổi lấy dao, lưỡi câu với ba cuộn vải. Ông hẹn chuyến nào cũng ghé.', b3=dict(be_noi=1, thuyen_muoi=1, muoi_bo=1), c3=goc.toan(VX - 8.0, 4.4, xa=10, cao=3.2, lech=-1.4, day=2),
       cast=[C('tm', V(-10.0, 4.4), expr='happy', tag=False), C('toi', V(-7.8, 4.4), face=-1, expr='happy', tag=False)],
       kb=K('toàn cảnh bến, muối đã lên bờ', 'chủ thuyền chào từ biệt', 'chủ thuyền muối', 'chiều 153', 'nhạc bật')),
  dict(say='Lù với Khoát khiêng từng thúng muối trắng lên bờ, cười như được mùa.', b3=dict(be_noi=1, thuyen_muoi=1, muoi_bo=1), c3=goc.dac_ta(VX - 4.7, 5.3, .4, 2.6, .8, 34),
       cast=[], kb=K('đặc tả các thúng muối trắng', 'muối trắng xóa', mt='chiều', am='')),
  dict(say='Ông còn mua thêm mười tấm vải nâu, đem bán cho các làng chài dưới biển.', b3=dict(be_noi=1, thuyen_muoi=1, muoi_bo=1), c3=goc.can(VX - 10.0, 4.4, lech=.7),
       cast=[C('tm', V(-10.0, 4.4), expr='happy', act=[[0, 'gat']])], kb=K('cận chủ thuyền ôm vải', 'ông gật gù', mt='chiều', am='')),
 ],
 [
  dict(say='Muối về xóm, thị đong bằng ống đấu chung, đổi đúng giá phiên trước.', b3=dict(CV), c3=goc.trung(CX - 1.0, 1.0, lech=.8, xa=4.6),
       cast=[C('thi', M(-2.0, 1.0), expr='happy', act=[[0, 'dap']]), C('d2', M(.0, 1.0), face=-1, expr='happy')], kb=K('thị đong muối ở chợ', 'thị đong từng bơ', 'dân làng', 'ngày 154', 'tiếng chợ')),
  dict(say='Nhà nào thiếu tiền thì ghi công vào thẻ tre, làm trả dần.', b3=dict(CV), c3=goc.can(CX - 2.0, 1.0, lech=-.7),
       cast=[C('thi', M(-2.0, 1.0), do='so', expr='normal', act=[[0, 'dap']])], kb=K('cận thị khắc thẻ tre', 'thị khắc vạch', mt='ngày', am='')),
  dict(say='Bà hàng nước lại có muối nấu nồi canh cua bán khuya.', b3=dict(CV), c3=goc.can(CX + 1.6, 1.0, lech=.8, xa=2.4, l=40),
       cast=[C('bh', M(1.6, 1.0), face=-1, expr='happy', act=[[0, 'gat']])], kb=K('cận bà hàng nước vui', 'bà cười', mt='ngày', am='nhạc ấm')),
  dict(say='Đêm ấy, lái buôn cũng lén sang, xin mua lại vải theo giá cũ.', b3=dict(XN), c3=goc.trung(1.2, .6, lech=-.8, xa=4.8),
       cast=[C('lb', (.2, .6), expr='happy', act=[[0, 'gat']]), C('toi', (2.2, .6), face=-1, expr='happy')], kb=K('lái buôn quay lại', 'ông cười xòa', 'Tràng', 'tối ngày 154', '')),
  dict(say='Hiệu buôn đóng một cánh cửa. Con sông lại mở cho chúng tôi một cánh cửa khác.', b3=dict(XN), c3=goc.thap(2.2, .6),
       cast=[C('toi', (2.2, .6), face=-1, expr='happy', act=[[1, 'gat']])], kb=K('góc thấp Tràng', 'Tràng mỉm cười', mt='tối', am='nhạc ấm')),
  dict(say='Nhưng tối ngày một trăm năm mươi lăm, Lù đi chuyến xe chiều về, mặt tái mét.', b3=dict(XN), c3=goc.trung(1.4, .6, lech=.8, xa=4.8),
       cast=[C('lu', (.4, .6), expr='surprised'), C('toi', (2.4, .6), face=-1, expr='surprised')], kb=K('Lù hớt hải về xưởng', 'Lù thở dốc', 'Tràng', 'tối ngày 155', 'nhạc căng')),
  dict(say='Ở bến tỉnh, Lù thấy quản Tuất chất lên xe bò cả chục can dầu hỏa.', b3=dict(XN), c3=goc.can(.4, .6, lech=-.7),
       cast=[C('lu', (.4, .6), tay='chi', expr='surprised', act=[[0, 'vay']])], kb=K('cận Lù kể', 'Lù chỉ về phía tỉnh', mt='tối', am='')),
  dict(say='Cả vùng đang khan dầu, vậy mà nhà Chánh Hợi gom về ngần ấy.', b3=dict(XN), c3=goc.can(2.4, .6, lech=.8, xa=2.4, l=40),
       cast=[C('toi', (2.4, .6), face=-1, expr='sad')], kb=K('cận Tràng lo', 'Tràng nhíu mày', mt='tối', am='')),
  dict(say='Ông lão nhíu mày. Thắp đèn cả năm cũng không hết ngần ấy dầu.', b3=dict(XN), c3=goc.can(-1.0, .7, lech=-.8),
       cast=[C('ong', (-1.0, .7), expr='sad', act=[[0, 'lac']])], kb=K('cận ông lão', 'ông lắc đầu', mt='tối', am='')),
  dict(say='Tôi quay nhìn mái lán xưởng. Mái tranh khô, phơi suốt mấy tháng nắng.', b3=dict(XN), c3=goc.toan(.5, .6, xa=9.5, cao=3.4, lech=-1.4, day=2),
       cast=[C('toi', (1.0, .4), face=-1, expr='sad', tag=False)], kb=K('toàn cảnh lán xưởng mái tranh trong đêm', 'Tràng đứng nhìn mái', 'không', 'đêm 155', 'gió thổi')),
  dict(say='Một cơn gió thổi qua. Tôi bỗng thấy lạnh gáy.', b3=dict(XN), c3=goc.can(1.0, .4, lech=.8, xa=2.4, l=40),
       cast=[C('toi', (1.0, .4), face=-1, expr='surprised')], kb=K('cận Tràng lạnh gáy', 'Tràng rùng mình', mt='đêm', am='nhạc căng, CÒN TIẾP')),
 ],
]

KIEM = ['Nối móc câu tập 31: gần sáng 146 ở phố tỉnh, quản Tuất cúi chào chủ hiệu buôn lớn nhất chợ tỉnh (nắm mối muối, dầu cả vùng) – Chánh Hợi không còn đánh một mình.',
        'Giữ dữ kiện cũ: xưởng xay nửa bơ gạo/thúng (tập 17–18), cột đấu chung ở chợ bãi bồi (tập 26), thẻ tre khắc vạch (tập 25–31), đèn điện ở xóm (tập 24), bè phao ống bương của đội vận chuyển (tập 31), lái buôn đặt 100 tấm (tập 31), vải nhuộm củ nâu (tập 30), bác Thọ rèn thép tôi (tập 15–16).',
        'Kỹ thuật/kinh tế hợp lý 1945: muối làm từ nước biển ở ruộng muối miền biển, thuyền buồm chở muối ngược sông; đổi hàng (barter) thay mua bán; hàng hai chiều (thuyền xuôi về khoang rỗng → có hàng bán); lưỡi câu thép tôi có ngạnh, dao mỏng, vải gai sợi to dày làm buồm, nhuộm củ nâu cho bền nước.',
        'Thất bại/sửa: hiệu buôn cấm muối + ép lái buôn bỏ đơn 100 tấm → đón thuyền muối trước bến tỉnh → chủ thuyền sợ mất mối, từ chối → đổi thứ dân biển cần, không bắt bỏ hiệu buôn → thuyền ghé đổi, còn mua vải bán làng chài.',
        'Chi tiết nguyên tác: Tràng, thị, xóm ngụ cư (Vợ nhặt – Kim Lân, SGK Ngữ văn 12). Nhân vật hư cấu: Chánh Hợi (chỉ nhắc), quản Tuất, chủ hiệu buôn tỉnh, chủ thuyền muối (mới), lái buôn, bác Thọ, Lù, Khoát, ông lái đò, ông mõ, ông lão, bà hàng nước. Không bạo lực.',
        'Kiểu hình 2.5D: dùng lại phố tỉnh/đường/bến (x≈360), chợ (−60), xóm (+60), xưởng; vật 3D mới: thuyền muối buồm nâu (VX−18.5, 9.8), thúng muối trên thuyền và trên bờ, mẹt dao + lưỡi câu + cuộn vải buồm.',
        'Móc câu tập 33 «Một đêm cháy lớn»: tối 155, Lù thấy quản Tuất chất cả chục can dầu hỏa lên xe bò ở bến tỉnh giữa lúc cả vùng khan dầu; mái lán xưởng tranh khô.']
SO = ('Ngày 146–155. Gần sáng 146: ở phố tỉnh, Lù nghe lỏm chủ hiệu buôn hứa với quản Tuất: không bán muối, dầu cho ai buôn bán với xóm ngụ cư, dặn lái buôn không mua vải xóm. '
      '147: trên đường về – cối giã cho thuê nhà Chánh bỏ không (tá điền xay ở xưởng nửa bơ/thúng, rẻ bằng nửa), thóc nhà Chánh giá cắt cổ không ai mua vì đã có đấu chung, ông mõ: kho nhà Chánh ứ thóc, bao đáy mốc; người lĩnh canh có việc ăn theo vạch thẻ tre; ông lão: kẻ quen thắng không chịu nhận thua. '
      '149: bà hàng nước gánh không từ chợ huyện (không bán muối cho người xóm ngụ cư); dầu cũng cấm nhưng xóm đã có đèn điện; hũ muối nhà nào cũng cạn. Tối 149: lái buôn hủy đơn 100 tấm vì hiệu buôn ép. '
      '149: ông lái đò kể thuyền muối từ biển ngược sông lên đầu tháng, hiệu buôn bao mua ở bến tỉnh → Tràng: đón thuyền ở khúc sông dưới, mang vải đi đổi. '
      '151: bè chở 20 tấm vải xuôi; chủ thuyền muối (hư cấu, ông già da sạm) khen vải nhưng từ chối – sợ mất mối hiệu buôn; về tay không. '
      'Đêm 151–153: thuyền xuôi về biển khoang rỗng → bác Thọ rèn lưỡi câu thép tôi có ngạnh + dao mỏng, thị và các chị dệt vải gai sợi to dày làm buồm, nhuộm củ nâu. '
      '153: chủ thuyền thử dao (tiếng thép trong), bẻ lưỡi câu không gãy, buộc thử vải lên cột buồm; đổi 5 thúng muối lấy dao, lưỡi câu, 3 cuộn vải, mua thêm 10 tấm vải nâu bán làng chài; hẹn chuyến nào cũng ghé bãi bồi. '
      '154: thị đong muối bằng ống đấu chung theo giá phiên trước, thiếu tiền ghi công thẻ tre; bà hàng nước lại nấu canh cua bán khuya; lái buôn lén sang mua vải giá cũ. '
      'Tối 155: Lù thấy ở bến tỉnh quản Tuất chất cả chục can dầu hỏa lên xe bò về nhà Chánh Hợi giữa lúc cả vùng khan dầu; ông lão: thắp cả năm không hết; mái lán xưởng tranh khô (tập 33).')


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
          thumb=dict(text='Cấm bán muối', hl='muối', sub='Xuyên không – Vợ nhặt', badge=f'TẬP {N}'),
          b3d=dict(set='xuong', cho=1, xom=1, van=1, lens_mul=1.0 if LAND else 1.25))
os.makedirs(OUT, exist_ok=True)
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w', encoding='utf-8'), ensure_ascii=False)
if __name__ == '__main__':
    for i, s in enumerate(S):
        for q in re.split(r'(?<=[.?!…])\s+', s['say']):
            if len(q.split()) > 20: print('CÂU DÀI', i, q)
        if i and S[i - 1]['c3'] == s['c3']: print('TRÙNG GÓC', i)
    print(len(S), 'cảnh', sum(len(s['say'].split()) for s in S), 'từ')
