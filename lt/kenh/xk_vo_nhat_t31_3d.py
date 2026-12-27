"""LIÊN THIÊN 2.5D – Vợ nhặt, Tập 31 «Con đường vận chuyển» (27/12/2026 lượt 10:23). Ý 27 trong dàn ý của chủ: đội vận chuyển xe kéo, xe đạp, thuyền đưa hàng đi xa.
Toàn bộ phóng tác. Bối cảnh 3D 'xuong' + cho + BỐI CẢNH MỚI lang1945.van_chuyen (đường đi tỉnh x≈360).
Thất bại/sửa: gánh chậm → xe cút kít; bánh gỗ lún bùn nứt → đai sắt + trục lót đồng + đắp đường; xe một bánh chậm → xe đạp thồ; bè tre chìm → phao ống bương; đường xa → tiếp sức 3 chặng.
Móc câu tập 32: quản Tuất cúi chào chủ hiệu buôn lớn nhất tỉnh.
python3 xk_vo_nhat_t31_3d.py <thu_muc> [landscape] -> spec.json
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'b3d'))
import goc
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
LAND = len(sys.argv) > 2 and sys.argv[2] == 'landscape'
N = 31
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
CAST['hb'] = dict(tag='CHỦ HIỆU BUÔN', toc='khan', mau_toc='#141418', mat='ria', da='#e0bc98', ao='#2a3a4a', quan='#efe8d8', dai=True, beo=1)   # tập 31, hư cấu
CAST['nl'] = dict(tag='NGƯỜI BÁN TRE', toc='non', mau_toc='#5a4a30', mat='ria', da='#b0845a', ao='#4a3e34', quan='#2e2a26')
NAMES = NAMES + ['Thọ', 'Khoát']
TENTAP = 'Con đường vận chuyển'
C = lambda c, w, **k: dict(c=c, w=list(w), **k)
K = lambda hd, kt, nvp='không', mt='theo nền', am='': dict(hd=hd, kt=kt, nvp=nvp, mt=mt, am=am)
CX = -60                         # góc chợ bãi bồi (lang1945.cho_ngheo)
M = lambda x, y: (CX + x, y)
VX = 360                         # góc đường đi tỉnh (lang1945.van_chuyen – mới tập 31)
V = lambda x, y: (VX + x, y)
CV = dict(cho_leu=1, cho_hang=1, cho_dau=1)                                                      # chợ phiên
XN = dict(dem=1, dem_exp=-.75, dem_op=.24)                                                       # xưởng tối (trăng)
XD = dict()                                                                                      # sân xưởng ngày
TK = dict(van_cut=1, van_cut_hang=1, van_kien=1)                                                 # bãi tập kết có xe + kiện
TD = dict(TK, van_dap=1, van_dap_hang=1)                                                         # có thêm xe thồ
BUN = dict(bun=1)
LAT = dict(lat=1)
PD = dict(dem=1, dem_exp=-.8, dem_op=.26)                                                        # phố tỉnh gần sáng
TEN = ['Năm mươi tấm vải (chiều – tối 134)', 'Chiếc xe một bánh (135–137)', 'Khúc đường trũng (137–138)', 'Đai sắt và con đường đắp (138–140)',
       'Con ngựa thồ hai bánh (140–142)', 'Chiếc bè có phao (142–143)', 'Đội vận chuyển tiếp sức (144–145)', 'Phố tỉnh (145–146)']
P = [
 [
  dict(say='Tôi là người xuyên không vào thân anh Tràng.', b3=dict(CV), c3=goc.toan(CX, 1.0, xa=10, cao=3.4, lech=1.5, day=2),
       cast=[C('thi', M(-1.5, 1.2), expr='normal', tag=False), C('toi', M(.4, 1.0), expr='normal', tag=False), C('lb', M(2.4, 1.0), face=-1, expr='normal', tag=False)],
       kb=K('toàn cảnh chợ bãi bồi chiều', 'thị, Tràng, lái buôn đứng giữa chợ', 'thị, lái buôn', 'chiều ngày 134', 'nhạc mở')),
  dict(say='Tập trước, xưởng dệt của thị ra đời, và lái buôn đặt năm mươi tấm vải mang lên chợ tỉnh.', b3=dict(CV), c3=goc.can(CX - 1.5, 1.2, lech=-.7),
       cast=[C('thi', M(-1.5, 1.2), expr='happy', act=[[0, 'gat']])], kb=K('cận thị', 'thị gật đầu', mt='chiều', am='')),
  dict(say='Ông hẹn mười ngày nữa, hàng phải có mặt ở chợ tỉnh, cách hơn ba mươi cây số.', b3=dict(CV), c3=goc.can(CX + 2.4, 1.0, lech=.8, xa=2.4, l=40),
       cast=[C('lb', M(2.4, 1.0), face=-1, tay='chi', expr='normal', act=[[0, 'vay']])], kb=K('cận lái buôn hẹn ngày', 'ông chỉ về phía xa', mt='chiều', am='')),
  dict(say='Nhưng nhà Chánh Hợi đã dặn khắp các bến. Không đò nào, xe nào được chở hàng cho xóm ngụ cư.', b3=dict(CV), c3=goc.trung(CX + 3.4, 1.0, lech=-.8, xa=4.6),
       cast=[C('toi', M(2.4, 1.0), expr='sad'), C('ld', M(4.4, 1.0), face=-1, expr='sad', act=[[0, 'lac']])], kb=K('Tràng và ông lái đò', 'ông lái đò lắc đầu', 'ông lái đò', 'chiều', 'nhạc căng')),
  dict(say='Tối ấy ở xưởng, Lù đặt lên vai đôi quang gánh, chất thử mười tấm vải.', b3=dict(XN), c3=goc.trung(1.2, .6, lech=.8, xa=4.8),
       cast=[C('lu', (.2, .6), do='ganh', expr='normal', act=[[0, 'run']]), C('toi', (2.2, .6), face=-1, expr='normal')], kb=K('Lù thử gánh vải', 'Lù nhấc gánh lên vai', 'Tràng', 'tối ngày 134', 'côn trùng kêu')),
  dict(say='Mới đi một vòng bãi bồi, vai Lù đã đỏ tấy.', b3=dict(XN), c3=goc.can(.2, .6, lech=-.7),
       cast=[C('lu', (.2, .6), expr='sad', act=[[0, 'lac']])], kb=K('cận Lù xoa vai', 'Lù nhăn mặt', mt='tối', am='')),
  dict(say='Một người gánh mười tấm, đi bộ mất trọn một ngày.', b3=dict(XN), c3=goc.can(2.2, .6, lech=.8, xa=2.4, l=40),
       cast=[C('toi', (2.2, .6), face=-1, expr='normal', act=[[0, 'gat']])], kb=K('cận Tràng tính toán', 'Tràng đếm ngón tay', mt='tối', am='')),
  dict(say='Năm mươi tấm phải năm người, đi về mất mấy ngày công.', b3=dict(XN), c3=goc.can(-1.4, .7, lech=-.8),
       cast=[C('thi', (-1.4, .7), expr='sad', act=[[0, 'lac']])], kb=K('cận thị lo', 'thị lắc đầu', mt='tối', am='')),
  dict(say='Tôi nghĩ, cái cần không phải là thêm vai người, mà là bánh xe.', b3=dict(XN), c3=goc.thap(2.2, .6),
       cast=[C('toi', (2.2, .6), expr='happy', act=[[0, 'gat']])], kb=K('góc thấp Tràng', 'Tràng ngẩng lên', mt='tối', am='nhạc bật')),
 ],
 [
  dict(say='Sáng hôm sau, tôi lấy than vẽ xuống sân xưởng một chiếc xe chỉ có một bánh, hai càng dài.', b3=dict(XD, ve_xe=1), c3=goc.trung(1.0, .9, lech=-.8, xa=4.8),
       cast=[C('toi', (.0, .9), pose='cui', expr='normal', act=[[0, 'dap']]), C('tho', (2.0, .9), face=-1, expr='normal')], kb=K('Tràng vẽ xe xuống sân', 'Tràng cúi vẽ than', 'bác Thọ', 'sáng ngày 135', '')),
  dict(say='Bánh xe ở đầu, thùng chở đặt ngay trên bánh, phía sau là hai càng tay cầm.', b3=dict(XD, ve_xe=1), c3=goc.dac_ta(1.0, .1, .05, 2.0, 1.7, 34),
       cast=[], kb=K('đặc tả hình xe vẽ than', 'nét than trên đất', mt='sáng', am='')),
  dict(say='Bác Thọ nhìn mãi. Một bánh thì đổ, đẩy làm sao?', b3=dict(XD, ve_xe=1), c3=goc.can(2.0, .8, lech=.7),
       cast=[C('tho', (2.0, .8), face=-1, expr='surprised', act=[[0, 'lac']])], kb=K('cận bác Thọ nghi ngờ', 'bác gãi đầu', mt='sáng', am='')),
  dict(say='Tôi bảo, hàng đặt trên bánh, bánh chịu gần hết sức nặng, người chỉ giữ thăng bằng và đẩy.', b3=dict(XD, ve_xe=1), c3=goc.can(.0, .8, lech=-.8, xa=2.4, l=40),
       cast=[C('toi', (.0, .8), tay='chi', expr='happy', act=[[0, 'vay']])], kb=K('cận Tràng giảng', 'Tràng chỉ hình vẽ', mt='sáng', am='')),
  dict(say='Bác Thọ gãi đầu, rồi bật cười. Thế thì như đòn gánh có bánh xe.', b3=dict(XD, ve_xe=1), c3=goc.can(2.0, .8, lech=-.7, xa=2.4, l=40),
       cast=[C('tho', (2.0, .8), face=-1, expr='happy', act=[[1, 'gat']])], kb=K('cận bác Thọ hiểu ra', 'bác cười', mt='sáng', am='nhạc ấm')),
  dict(say='Một bánh thì lách được bờ ruộng, qua được cầu tre, đường hẹp mấy cũng đi.', b3=dict(XD, ve_xe=1), c3=goc.nghieng(1.0, .8, ben=1, xa=3.6),
       cast=[C('toi', (.0, .8), tay='chi', expr='happy', act=[[0, 'vay']]), C('tho', (2.0, .8), face=-1, expr='happy')], kb=K('Tràng và bác Thọ', 'Tràng vẽ thêm', 'bác Thọ', 'sáng', '')),
  dict(say='Bác Thọ đẽo bánh xe bằng gỗ mít, khung bằng tre đực. Lù với Khoát đan thùng.', b3=dict(XD, banh_go=1), c3=goc.dac_ta(-1.5, 4.2, .5, 2.4, .7, 34),
       cast=[], kb=K('đặc tả bánh gỗ mít cạnh đe', 'bánh gỗ dựng đứng', mt='ngày 136', am='tiếng đục gỗ')),
  dict(say='Ngày một trăm ba mươi bảy, chiếc xe đầu tiên chất hai mươi tấm vải lăn ra bãi bồi.', b3=dict(TK), c3=goc.toan(VX, 1.2, xa=8.5, cao=3.0, lech=-1.6, day=2.5),
       cast=[C('lu', V(-2.8, .9), expr='happy', tag=False), C('kt', V(-.4, .9), expr='happy', tag=False), C('tho', V(2.0, .9), expr='happy', tag=False)],
       kb=K('toàn cảnh bãi tập kết, xe cút kít chất vải', 'ba người đứng trước xe', 'Lù, Khoát, bác Thọ', 'ngày 137', 'nhạc ấm')),
  dict(say='Chiếc xe lăn đều trên con đường đất.', b3=dict(cut_di=[3.0, 1.9, .45]), c3=goc.trung(VX + 5.0, 1.4, lech=-.6, xa=5.4, l=28),
       cast=[], kb=K('xe cút kít chạy trên đường', 'xe lăn từ trái sang phải', mt='ngày', am='tiếng bánh lăn')),
  dict(say='Lù đẩy một mình, còn nhẹ hơn gánh mười tấm.', b3=dict(TK), c3=goc.can(VX - 3.6, .9, lech=-.7),
       cast=[C('lu', V(-3.6, .9), expr='happy', act=[[0, 'gat']])], kb=K('cận Lù hớn hở', 'Lù xoa tay', mt='ngày', am='')),
 ],
 [
  dict(say='Nhưng ra tới khúc đường trũng, đất còn nhão sau trận mưa đêm.', b3=dict(BUN, cut_di=[10.0, 2.0, 0]), c3=goc.dac_ta(VX + 10.4, 1.6, .3, 3.2, 1.4, 30),
       cast=[], kb=K('đặc tả khúc đường trũng, xe sa bùn', 'bánh xe ngập bùn', mt='ngày 137', am='tiếng bùn lép nhép')),
  dict(say='Bánh xe lún sâu xuống bùn, càng đẩy càng ngập.', b3=dict(BUN, cut_di=[10.0, 2.0, 0]), c3=goc.can(VX + 8.8, .9, lech=-.7),
       cast=[C('lu', V(8.8, .9), expr='angry', act=[[0, 'run'], [1, 'run']])], kb=K('cận Lù gồng đẩy', 'Lù dồn sức', mt='ngày', am='')),
  dict(say='Lù gồng mình đẩy mạnh. Rắc một tiếng, vành bánh gỗ nứt toác.', b3=dict(BUN, xe_gay=1), c3=goc.dac_ta(VX + 10.8, 1.8, .2, 2.6, 1.0, 32),
       cast=[], kb=K('đặc tả bánh xe vỡ', 'xe chúi xuống bùn', mt='ngày', am='tiếng gỗ nứt')),
  dict(say='Kiện vải đổ nghiêng. May mà có lá chuối gói ngoài, vải không lấm.', b3=dict(BUN, xe_gay=1), c3=goc.cao(VX + 10.6, 1.6),
       cast=[C('lu', V(9.8, .9), pose='cui', expr='sad')], kb=K('góc cao xe đổ giữa bùn', 'Lù cúi nhặt kiện vải', mt='ngày', am='')),
  dict(say='Lù ngồi bệt xuống vệ đường, mặt mũi lấm lem.', b3=dict(BUN, xe_gay=1), c3=goc.can(VX + 8.6, .8, lech=.7, xa=3.0, l=36),
       cast=[C('lu', V(8.6, .8), pose='ngoi', expr='sad')], kb=K('cận Lù ngồi bệt', 'Lù thở dốc', mt='ngày', am='nhạc hụt')),
  dict(say='Bác Thọ nhặt cái bánh vỡ lên, lắc đầu. Gỗ trơn thì chịu sao nổi đường này.', b3=dict(BUN, xe_gay=1), c3=goc.trung(VX + 12.2, .9, lech=.8, xa=4.6),
       cast=[C('tho', V(11.2, .9), expr='sad', act=[[1, 'lac']]), C('toi', V(13.2, .9), face=-1, expr='sad')], kb=K('bác Thọ và Tràng bên xe hỏng', 'bác lắc đầu', 'Tràng', 'chiều 137', '')),
 ],
 [
  dict(say='Bác Thọ nung một vòng sắt cho đỏ rực, rồi nong vào vành bánh gỗ.', b3=dict(XD, banh_go=1, dai_sat=1), c3=goc.dac_ta(-1.7, 4.3, .8, 2.4, .8, 34),
       cast=[], kb=K('đặc tả đai sắt nung đỏ trên đe', 'sắt đỏ rực', mt='ngày 138', am='tiếng búa, lửa reo')),
  dict(say='Sắt nguội đi co lại, ôm chặt lấy vành gỗ như đai thùng.', b3=dict(XD, banh_go=1, dai_sat=1), c3=goc.can(-2.75, 3.55, lech=2.4),
       cast=[C('tho', (-2.75, 3.55), do='kim', expr='happy', act=[[0, 'dap'], [1, 'dap']])], kb=K('cận bác Thọ bên đe', 'bác gõ búa', mt='ngày', am='tiếng búa')),
  dict(say='Trục xe tôi bảo lót ống đồng, bôi sáp ong, quay trơn không còn kẽo kẹt.', b3=dict(XD), c3=goc.can(1.4, .6, lech=.8, xa=2.4, l=38),
       cast=[C('toi', (1.4, .6), face=-1, expr='normal', act=[[0, 'gat']])], kb=K('cận Tràng', 'Tràng xoay tay như trục quay', mt='ngày', am='')),
  dict(say='Nhưng sửa xe thôi chưa đủ. Khúc đường trũng kia cũng phải sửa.', b3=dict(BUN), c3=goc.thap(VX + 9.0, .9),
       cast=[C('toi', V(9.0, .9), tay='chi', expr='normal', act=[[1, 'vay']])], kb=K('góc thấp Tràng trên đường bùn', 'Tràng chỉ khúc trũng', mt='ngày 139', am='')),
  dict(say='Cả xóm kéo ra đắp đường. Đàn ông gánh đất đồi, đá ong vỡ, rải lên chỗ lún.', b3=dict(BUN), c3=goc.toan(VX + 10.5, 1.0, xa=10, cao=3.4, lech=1.8, day=2),
       cast=[C('d1', V(7.6, .9), do='ganh', expr='normal', tag=False), C('tb', V(9.6, 1.0), do='ganh', expr='normal', tag=False), C('kt', V(11.6, .9), pose='cui', expr='normal', tag=False),
             C('lu', V(13.6, 1.0), do='bua', expr='happy', tag=False)],
       kb=K('toàn cảnh đắp đường', 'người gánh đất, người nện', 'dân làng, trai làng bên, Khoát, Lù', 'ngày 139', 'tiếng nện đất')),
  dict(say='Chỗ trũng nhất, Lù với trai làng bên lát tre bổ đôi, rồi nện đất lên trên.', b3=dict(LAT), c3=goc.trung(VX + 10.8, .9, lech=-.8, xa=4.6),
       cast=[C('lu', V(9.8, .9), pose='cui', do='bua', expr='normal', act=[[0, 'dap'], [1, 'dap']]), C('tb', V(11.8, .9), pose='cui', expr='normal', act=[[1, 'dap']])],
       kb=K('Lù và trai làng bên lát tre', 'cúi nện đất', 'trai làng bên', 'ngày 140', 'tiếng nện')),
  dict(say='Ba ngày sau, khúc đường lầy đã thành con đường khô cứng.', b3=dict(LAT), c3=goc.dac_ta(VX + 10.5, 1.2, .2, 4.0, 1.6, 30),
       cast=[], kb=K('đặc tả đường đắp tre và đá ong', 'mặt đường phẳng', mt='ngày 140', am='nhạc ấm')),
  dict(say='Ông lão đứng xem, bảo mấy đời nay chưa ai sửa con đường này.', b3=dict(LAT), c3=goc.can(VX + 13.4, .9, lech=.7),
       cast=[C('ong', V(13.4, .9), face=-1, expr='happy', act=[[0, 'gat']])], kb=K('cận ông lão', 'ông gật gù', mt='ngày', am='')),
  dict(say='Chiếc xe đã có đai sắt lăn băng băng qua khúc trũng.', b3=dict(LAT, cut_di=[7.0, 1.9, .55]), c3=goc.trung(VX + 10.0, 1.4, lech=.6, xa=5.6, l=28),
       cast=[], kb=K('xe cút kít chạy qua đường đắp', 'xe lăn qua', mt='ngày', am='tiếng bánh lăn')),
 ],
 [
  dict(say='Nhưng xe một bánh đi ba mươi cây số vẫn mất trọn một ngày.', b3=dict(TK), c3=goc.can(VX + 2.6, .9, lech=.8, xa=2.4, l=40),
       cast=[C('toi', V(2.6, .9), face=-1, expr='normal', act=[[0, 'lac']])], kb=K('cận Tràng suy tính', 'Tràng nhìn xa', mt='ngày 140', am='')),
  dict(say='Ông lái đò nhớ ra, ông giáo làng bên có chiếc xe đạp cũ, gãy giá, vứt xó bếp.', b3=dict(TK), c3=goc.can(VX + 4.6, .9, lech=-.7),
       cast=[C('ld', V(4.6, .9), face=-1, expr='happy', act=[[0, 'gat']])], kb=K('cận ông lái đò nhớ ra', 'ông vỗ trán', mt='ngày', am='')),
  dict(say='Thị mang sang hai tấm vải nâu, đổi được chiếc xe về.', b3=dict(TK, van_dap=1), c3=goc.dac_ta(VX + 4.0, 2.4, .7, 2.4, .6, 34),
       cast=[], kb=K('đặc tả chiếc xe đạp cũ', 'xe dựng bên đường', mt='ngày 141', am='')),
  dict(say='Bác Thọ rèn nối chỗ gãy. Săm thủng, thị vá bằng miếng cao su cắt từ dép cũ.', b3=dict(XD), c3=goc.trung(.4, .7, lech=.8, xa=4.6),
       cast=[C('tho', (-.6, .7), pose='cui', do='bua', expr='normal', act=[[0, 'dap'], [1, 'dap']]), C('thi', (1.4, .7), face=-1, pose='cui', expr='normal')],
       kb=K('bác Thọ và thị sửa xe', 'bác gõ búa, thị vá săm', 'thị', 'ngày 141', 'tiếng búa nhỏ')),
  dict(say='Tôi không cho ai ngồi lên đạp. Tôi buộc một cây tre dài vào ghi đông để lái.', b3=dict(TK, van_dap=1), c3=goc.can(VX + 2.6, .9, lech=-.8),
       cast=[C('toi', V(2.6, .9), tay='chi', expr='happy', act=[[1, 'vay']])], kb=K('cận Tràng chỉ cây tre lái', 'Tràng giơ tay', mt='ngày 142', am='')),
  dict(say='Người đi bộ bên cạnh, tay cầm cây tre, xe thành con ngựa thồ hai bánh.', b3=dict(TD), c3=goc.dac_ta(VX + 3.8, 2.4, .8, 2.6, .7, 32),
       cast=[], kb=K('đặc tả xe đạp thồ chất vải', 'kiện vải treo hai bên', mt='ngày', am='nhạc bật')),
  dict(say='Khoát thồ thử một chuyến, chở được ba mươi tấm, gấp rưỡi xe một bánh.', b3=dict(TK, dap_di=[1.0, 1.9, .5]), c3=goc.trung(VX + 4.0, 1.0, lech=.8, xa=5.0),
       cast=[C('kt', V(2.8, .7), wto=[VX + 5.4, .7], mv=.9, run=1, expr='happy')], kb=K('Khoát thồ xe đạp', 'Khoát đi bên xe', mt='ngày', am='')),
 ],
 [
  dict(say='Đường đi tỉnh còn phải qua một con sông.', b3=dict(), c3=goc.toan(VX - 10.0, 4.6, xa=10, cao=3.4, lech=-1.5, day=2),
       cast=[C('ld', V(-12.0, 4.6), expr='normal', tag=False), C('toi', V(-9.8, 4.6), expr='normal', tag=False), C('lu', V(-7.8, 4.6), expr='normal', tag=False)],
       kb=K('toàn cảnh bến sông, đò nhỏ', 'ba người đứng bờ sông', 'ông lái đò, Lù', 'ngày 142', 'tiếng nước')),
  dict(say='Ông lái đò chỉ có chiếc đò nhỏ, chở được hai người với vài kiện hàng.', b3=dict(), c3=goc.can(VX - 12.0, 4.6, lech=-.7),
       cast=[C('ld', V(-12.0, 4.6), expr='sad', act=[[0, 'lac']])], kb=K('cận ông lái đò', 'ông nhìn chiếc đò', mt='ngày', am='')),
  dict(say='Tôi bảo Lù chặt tre đực, kết thành một cái bè, buộc sát mạn đò.', b3=dict(), c3=goc.can(VX - 9.8, 4.6, lech=.8, xa=2.4, l=40),
       cast=[C('toi', V(-9.8, 4.6), tay='chi', expr='normal', act=[[0, 'vay']])], kb=K('cận Tràng', 'Tràng chỉ ra sông', mt='ngày', am='')),
  dict(say='Lần đầu chất hàng, bè ngấm nước, chìm sát mặt sông. Kiện dưới cùng ướt sũng.', b3=dict(be_chim=1), c3=goc.dac_ta(VX - 8.4, 8.2, .2, 4.4, 1.6, 30),
       cast=[], kb=K('đặc tả bè chìm', 'kiện vải ướt sẫm', mt='ngày 142', am='tiếng nước ọc ọc')),
  dict(say='Thị phải mang vải về giặt lại, phơi mất hai ngày.', b3=dict(be_chim=1), c3=goc.can(VX - 7.6, 4.6, lech=.7),
       cast=[C('thi', V(-7.6, 4.6), face=-1, expr='sad', act=[[0, 'lac']])], kb=K('cận thị buồn', 'thị ôm vải ướt', mt='ngày', am='nhạc hụt')),
  dict(say='Ông lái đò cười. Ngày trẻ, ông buộc ống bương kín hai đầu làm phao.', b3=dict(be_chim=1), c3=goc.can(VX - 12.0, 4.6, lech=.8, xa=2.4, l=40),
       cast=[C('ld', V(-12.0, 4.6), face=1, expr='happy', act=[[0, 'gat']])], kb=K('cận ông lái đò mách nước', 'ông cười hiền', mt='ngày', am='')),
  dict(say='Lù buộc hai hàng ống bương dọc hai bên bè, đóng chốt tre giữ chặt. Bè nổi cao hẳn lên.', b3=dict(be_noi=1), c3=goc.trung(VX - 9.0, 4.6, lech=-.8, xa=4.6),
       cast=[C('lu', V(-10.0, 4.6), pose='cui', expr='normal', act=[[0, 'dap']]), C('kt', V(-8.0, 4.6), face=-1, expr='happy')], kb=K('Lù buộc phao', 'Lù cúi buộc dây', 'Khoát', 'ngày 143', '')),
  dict(say='Kiện vải gói lá chuối, phủ áo tơi lá cọ, xếp trên sàn tre cao.', b3=dict(be_noi=1), c3=goc.dac_ta(VX - 8.0, 8.3, .3, 4.0, 1.4, 30),
       cast=[], kb=K('đặc tả bè có phao, kiện phủ áo tơi', 'bè nổi cao', mt='ngày', am='nhạc ấm')),
  dict(say='Đò kéo bè, mỗi chuyến qua sông chở được cả trăm tấm vải.', b3=dict(be_noi=1), c3=goc.thap(VX - 9.8, 4.6),
       cast=[C('toi', V(-9.8, 4.6), expr='happy', act=[[0, 'gat']])], kb=K('góc thấp Tràng bên bến', 'Tràng cười', mt='ngày', am='')),
 ],
 [
  dict(say='Tôi lập đội vận chuyển. Lù làm đội trưởng, Khoát với mấy trai làng bên theo.', b3=dict(TD), c3=goc.trung(VX - 1.0, .9, lech=.8, xa=4.8),
       cast=[C('toi', V(-2.0, .9), expr='happy', act=[[0, 'gat']]), C('lu', V(.0, .9), face=-1, expr='happy')], kb=K('Tràng giao việc cho Lù', 'Tràng vỗ vai Lù', 'Lù', 'ngày 144', '')),
  dict(say='Không ai phải đi trọn ba mươi cây số. Đường chia làm ba chặng, mỗi chặng mười cây số.', b3=dict(TD), c3=goc.can(VX - 2.0, .9, lech=-.8, xa=2.4, l=40),
       cast=[C('toi', V(-2.0, .9), tay='chi', expr='normal', act=[[0, 'vay'], [1, 'vay']])], kb=K('cận Tràng chia chặng', 'Tràng đếm một, hai, ba', mt='ngày', am='')),
  dict(say='Cuối mỗi chặng là một quán nước ven đường, cạnh cột cây số.', b3=dict(tram=1), c3=goc.toan(VX + 19.5, 1.0, xa=9, cao=3.0, lech=-1.5, day=2),
       cast=[C('kt', V(16.8, .9), expr='normal', tag=False), C('tb', V(19.0, 1.0), expr='happy', tag=False)], kb=K('toàn cảnh quán nước ven đường', 'hai người gặp nhau', 'Khoát, trai làng bên', 'ngày 145', 'chim hót')),
  dict(say='Người chặng trước giao xe, uống bát nước chè. Người chặng sau đẩy tiếp.', b3=dict(tram=1), c3=goc.nghieng(VX + 18.0, .9, ben=1, xa=3.6),
       cast=[C('kt', V(17.0, .9), expr='happy', act=[[0, 'gat']]), C('tb', V(19.0, .9), face=-1, expr='happy', act=[[1, 'vay']])], kb=K('Khoát giao xe cho trai làng bên', 'hai người trao tay', 'trai làng bên', 'ngày 145', '')),
  dict(say='Thị dặn, mỗi chuyến xe khắc một vạch vào thẻ tre của người đẩy.', b3=dict(TD), c3=goc.can(VX - 4.2, .9, lech=.8, xa=2.4, l=40),
       cast=[C('thi', V(-4.2, .9), face=-1, do='so', expr='normal', act=[[0, 'dap']])], kb=K('cận thị khắc vạch', 'thị cầm thẻ tre', mt='ngày', am='')),
  dict(say='Sáng ngày một trăm bốn mươi lăm, hai xe một bánh, một xe thồ rời bãi bồi.', b3=dict(TD), c3=goc.toan(VX + .6, 1.2, xa=11, cao=3.8, lech=1.8, day=3),
       cast=[C('lu', V(-2.0, .9), expr='happy', tag=False), C('kt', V(.2, .9), expr='happy', tag=False), C('tb', V(2.4, .9), expr='happy', tag=False), C('thi', V(4.4, .9), face=-1, expr='happy', tag=False)],
       kb=K('toàn cảnh đoàn xe xuất phát', 'cả đội đứng cạnh xe', 'Lù, Khoát, trai làng bên, thị', 'sáng ngày 145', 'nhạc bật')),
 ],
 [
  dict(say='Xế chiều, đoàn xe đã tới đầu phố tỉnh, mái ngói đỏ san sát.', b3=dict(dap_di=[33.0, 1.9, .3]), c3=goc.toan(VX + 38, 1.0, xa=10, cao=3.0, lech=-2, day=2),
       cast=[C('lu', V(35.0, .8), expr='happy', tag=False), C('kt', V(37.6, .8), expr='happy', tag=False)], kb=K('toàn cảnh phố tỉnh nhà ngói', 'đoàn xe vào phố', 'Lù, Khoát', 'chiều ngày 145', 'tiếng phố')),
  dict(say='Lái buôn đứng chờ sẵn. Ông đếm đủ năm mươi tấm, sớm hơn hẹn năm ngày.', b3=dict(), c3=goc.can(VX + 39.6, .9, lech=-.7),
       cast=[C('lb', V(39.6, .9), expr='happy', act=[[1, 'gat']])], kb=K('cận lái buôn đếm vải', 'ông gật gù', mt='chiều', am='')),
  dict(say='Ông trả tiền ngay, còn đặt thêm một trăm tấm cho tháng sau.', b3=dict(), c3=goc.trung(VX + 40.6, .9, lech=.8, xa=4.6),
       cast=[C('lb', V(39.6, .9), do='tien', expr='happy', act=[[0, 'dap']]), C('toi', V(41.6, .9), face=-1, expr='happy')], kb=K('lái buôn trả tiền cho Tràng', 'ông đưa tiền', 'Tràng', 'chiều', '')),
  dict(say='Lù ôm chặt túi tiền, cười toe.', b3=dict(), c3=goc.can(VX + 37.0, .9, lech=.7, xa=2.4, l=40),
       cast=[C('lu', V(37.0, .9), do='tien', face=-1, expr='happy', act=[[0, 'gat']])], kb=K('cận Lù ôm tiền', 'Lù cười toe', mt='chiều', am='nhạc ấm')),
  dict(say='Tôi không để xe về tay không. Chợ tỉnh không ai cấm, xe chở về muối, kim chỉ, sắt vụn.', b3=dict(), c3=goc.can(VX + 41.6, .9, lech=-.8),
       cast=[C('toi', V(41.6, .9), tay='chi', expr='normal', act=[[1, 'vay']])], kb=K('cận Tràng', 'Tràng chỉ về phía chợ', mt='chiều', am='')),
  dict(say='Đi có hàng, về có hàng. Mỗi chuyến, xóm ngụ cư lời hai lần.', b3=dict(dap_di=[36.0, 2.0, 0]), c3=goc.dac_ta(VX + 36.0, 2.0, .8, 2.6, .7, 32),
       cast=[], kb=K('đặc tả xe thồ chất hàng chiều về', 'kiện hàng mới', mt='chiều', am='')),
  dict(say='Đêm ấy, cả đội ngủ nhờ hiên một nhà quen ở đầu phố.', b3=dict(PD), c3=goc.trung(VX + 31.0, .9, lech=.8, xa=4.8),
       cast=[C('lu', V(30.0, .9), pose='ngoi', expr='normal'), C('toi', V(32.0, .9), pose='ngoi', face=-1, expr='normal')], kb=K('cả đội ngủ hiên nhà', 'hai người ngồi tựa vách', 'Lù', 'đêm 145', 'côn trùng kêu')),
  dict(say='Gần sáng, Lù khẽ lay tôi, chỉ sang hiệu buôn lớn bên kia đường.', b3=dict(PD), c3=goc.can(VX + 30.0, .9, lech=-.7, xa=3.0),
       cast=[C('lu', V(30.0, .9), pose='ngoi', tay='chi', expr='surprised', act=[[0, 'vay']])], kb=K('cận Lù đánh thức Tràng', 'Lù chỉ tay', mt='gần sáng 146', am='nhạc căng')),
  dict(say='Quản Tuất bước ra, cúi chào một người đàn ông béo trắng mặc áo the.', b3=dict(PD), c3=goc.trung(VX + 41.0, 1.0, lech=-.8, xa=4.8),
       cast=[C('tu', V(40.0, 1.0), pose='cui', expr='normal'), C('hb', V(42.0, 1.0), face=-1, expr='normal')], kb=K('quản Tuất trước hiệu buôn', 'Tuất cúi chào', 'chủ hiệu buôn', 'gần sáng', '')),
  dict(say='Đó là ông chủ hiệu buôn lớn nhất chợ tỉnh, nắm mối muối và dầu cả vùng.', b3=dict(PD), c3=goc.can(VX + 42.0, 1.0, lech=.7),
       cast=[C('hb', V(42.0, 1.0), face=-1, expr='happy', act=[[0, 'gat']])], kb=K('cận chủ hiệu buôn', 'ông cười nhạt', mt='gần sáng', am='')),
  dict(say='Tôi hiểu. Chánh Hợi không còn đánh một mình nữa.', b3=dict(PD), c3=goc.thap(VX + 32.0, .9),
       cast=[C('toi', V(32.0, .9), expr='angry', act=[[0, 'gat']])], kb=K('góc thấp Tràng', 'Tràng nắm chặt tay', mt='gần sáng', am='nhạc căng, CÒN TIẾP')),
 ],
]

KIEM = ['Nối móc câu tập 30: chiều 134 ở chợ bãi bồi, lái buôn đặt 50 tấm vải nâu lên chợ tỉnh (>30 cây số), nhà Chánh Hợi dặn chủ đò, chủ xe không chở hàng cho xóm ngụ cư; ông lái đò chỉ có 1 đò nhỏ; Lù: tự gánh.',
        'Giữ dữ kiện cũ: bác Thọ (rèn, gỗ), Lù, Khoát, trai làng bên, ông lái đò (đò nhỏ, đứng về phía xóm), ông lão, lái buôn chợ huyện, thị giữ thẻ tre khắc vạch (tập 25–30), sáp ong (tập 20–21), quản Tuất làm tay sai Chánh Hợi.',
        'Kỹ thuật hợp lý 1945: xe cút kít một bánh (bánh chịu tải, người giữ thăng bằng); đai sắt nong nóng (sắt nở khi nóng, co khi nguội ôm chặt vành); trục lót ống đồng bôi sáp ong; đắp đường bằng đất, đá ong, tre bổ đôi, nện chặt; xe đạp cũ làm xe thồ (cây tre lái buộc ghi đông, người đi bộ đẩy); bè tre buộc phao ống bương kín đốt, sàn cao, áo tơi lá cọ; tiếp sức 3 chặng.',
        'Thất bại/sửa: gánh mỏi, chậm → xe một bánh; bánh gỗ lún bùn nứt vành → đai sắt + trục lót đồng + đắp đường; xe một bánh vẫn chậm → xe đạp thồ; bè chìm ướt hàng → phao ống bương + sàn cao.',
        'Chi tiết nguyên tác: Tràng, thị, xóm ngụ cư (Vợ nhặt – Kim Lân, SGK Ngữ văn 12). Nhân vật hư cấu: Chánh Hợi (chỉ nhắc), quản Tuất, chủ hiệu buôn tỉnh (mới), ông giáo làng bên (chỉ nhắc), lái buôn, bác Thọ, Lù, Khoát, ông lái đò. Không bạo lực.',
        'Kiểu hình 2.5D: bối cảnh 3D mới lang1945.van_chuyen (đường đi tỉnh x≈360: bãi tập kết, xe cút kít, xe đạp thồ, khúc trũng bùn/đường đắp, bến sông đò + bè, quán nước cột cây số, phố tỉnh nhà ngói) + bánh gỗ, đai sắt, hình vẽ than ở xưởng.',
        'Móc câu tập 32 «Kẻ thua cuộc trong cuộc chơi»: gần sáng 146 ở phố tỉnh, quản Tuất cúi chào chủ hiệu buôn lớn nhất tỉnh (nắm mối muối, dầu) – Chánh Hợi liên kết thế lực khác.']
SO = ('Ngày 134–146. Chiều 134: lái buôn hẹn 10 ngày phải có 50 tấm vải ở chợ tỉnh (>30 cây số); nhà Chánh Hợi dặn các bến không đò, xe nào chở hàng cho xóm ngụ cư. Tối 134: Lù gánh thử 10 tấm, một vòng bãi bồi vai đỏ tấy. '
      'Sáng 135: Tràng vẽ than xuống sân xưởng xe một bánh (bánh ở đầu, thùng trên bánh, hai càng); bác Thọ: «như đòn gánh có bánh xe». 136: bánh gỗ mít, khung tre đực, Lù + Khoát đan thùng. 137: xe đầu tiên chở 20 tấm. '
      'Chiều 137: khúc đường trũng sau mưa, bánh lún bùn, vành gỗ nứt; kiện vải gói lá chuối không lấm. 138: bác Thọ nong đai sắt nóng vào vành bánh, trục lót ống đồng bôi sáp ong. 139–140: cả xóm đắp khúc trũng (đất đồi, đá ong vỡ, tre bổ đôi, nện đất); ông lão: mấy đời chưa ai sửa đường. '
      '140–142: thị đổi 2 tấm vải nâu lấy xe đạp cũ gãy giá của ông giáo làng bên; bác Thọ rèn nối giá, thị vá săm bằng cao su dép cũ; buộc cây tre lái vào ghi đông, không ngồi đạp – XE THỒ chở 30 tấm (gấp rưỡi xe một bánh). '
      '142–143: bến sông – ông lái đò chỉ có đò nhỏ; bè tre buộc mạn đò lần đầu chìm, kiện dưới ướt (thị giặt phơi lại 2 ngày); ông lái đò mách buộc ống bương kín làm phao → bè nổi cao, sàn tre cao, kiện phủ áo tơi lá cọ; mỗi chuyến qua sông cả trăm tấm. '
      '144: ĐỘI VẬN CHUYỂN (Lù đội trưởng, Khoát, trai làng bên), tiếp sức 3 chặng × 10 cây số, đổi xe ở quán nước cạnh cột cây số; mỗi chuyến 1 vạch thẻ tre người đẩy. Sáng 145: 2 xe một bánh + 1 xe thồ lên đường. '
      'Chiều 145: tới phố tỉnh, lái buôn nhận đủ 50 tấm (sớm 5 ngày), trả tiền ngay, đặt thêm 100 tấm tháng sau; xe chở về muối, kim chỉ, sắt vụn («đi có hàng, về có hàng»). Đêm 145 ngủ nhờ hiên đầu phố. '
      'Gần sáng 146: quản Tuất cúi chào chủ hiệu buôn lớn nhất chợ tỉnh (hư cấu, nắm mối muối và dầu cả vùng) – Chánh Hợi không còn đánh một mình (tập 32).')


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
          thumb=dict(text='Mở đường đi tỉnh', hl='đường', sub='Xuyên không – Vợ nhặt', badge=f'TẬP {N}'),
          b3d=dict(set='xuong', cho=1, van=1, lens_mul=1.0 if LAND else 1.25))
os.makedirs(OUT, exist_ok=True)
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w', encoding='utf-8'), ensure_ascii=False)
if __name__ == '__main__':
    for i, s in enumerate(S):
        for q in re.split(r'(?<=[.?!…])\s+', s['say']):
            if len(q.split()) > 20: print('CÂU DÀI', i, q)
        if i and S[i - 1]['c3'] == s['c3']: print('TRÙNG GÓC', i)
    print(len(S), 'cảnh', sum(len(s['say'].split()) for s in S), 'từ')
