"""LIÊN THIÊN 2.5D – Vợ nhặt, Tập 21 «Ngọn đèn không cần dầu» (22/12/2026 lượt 10:23). Ý 17 trong dàn ý của chủ: sau nhiều lần thất bại, có đèn điện đơn giản từ nguồn tự chế.
Toàn bộ phóng tác. Bối cảnh 3D 'xuong' + bàn thử (ban_thu) + đèn tre (b3d.den_tre: chai thuỷ tinh trên bàn / treo giữa lán, ống sắt hầm than trên lò, máy phát ở guồng + puli to + dây mây, dây điện vào lán).
Nối tập 20: đêm 47 sợi thép cháy đứt; «ngọn đèn của mình sẽ thắp bằng một sợi tre».
Thất bại/sửa: nan tre ném vào lò thành tro (→ hầm trong ống sắt kín, cát, đất sét); sợi than trần ngún lửa đứt (→ nhốt trong chai);
  chai còn không khí, mờ rồi tắt (→ đốt bấc sáp ong ăn hết hơi trước khi đậy); nút hở (→ trát thêm đất sét); pin chồng yếu (→ máy phát ở guồng);
  dây mây ướt trượt, đèn chập chờn (→ xát nhựa thông, buộc đá căng).
Móc câu tập 22 «Cả làng kéo đến»: xóm bên kia sông thấy đốm sáng lạ, có người bảo trái tự nhiên; quản Tuất đứng trên bờ nhìn.
python3 xk_vo_nhat_t21_3d.py <thu_muc> [landscape] -> spec.json
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'b3d'))
import goc
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
LAND = len(sys.argv) > 2 and sys.argv[2] == 'landscape'
N = 21
# CAST chép nguyên từ tập 19 (_khung_tap + lu/tho/mo)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _khung_tap import CAST as _CAST, NAMES
CAST = dict(_CAST)
CAST['lu'] = dict(CAST['lu'], tag='LÙ')
CAST['tho'] = dict(tag='BÁC PHÓ RÈN THỌ', toc='khan', mau_toc='#3a3028', mat='ria', da='#a0704a', ao='#5a5048', quan='#3a3028', tapde=1, khanvai=1)
CAST['mo'] = dict(tag='ÔNG MÕ', toc='khan', mat='ria', ao='#3a3a4a', quan='#cfc4ac')
NAMES = NAMES + ['Thọ']
TENTAP = 'Ngọn đèn không cần dầu'
C = lambda c, w, **k: dict(c=c, w=list(w), **k)
K = lambda hd, kt, nvp='không', mt='theo nền', am='': dict(hd=hd, kt=kt, nvp=nvp, mt=mt, am=am)
TB = (.6, .9)                    # bàn thử
L1, R1, R2, L2 = (-.95, .65), (2.3, .7), (3.6, 1.2), (-2.1, .35)
DE_T, DE_L = (-2.75, 3.55), (-1.0, 3.6)   # cạnh đe: bác Thọ, Lù
GU = (7.6, 5.4)
CH = (TB[0] + .35, TB[1] + .02)  # chai thử trên bàn
CT = [-.1, 4.6, 1.85]            # sợi tre trong chai treo giữa lán
MG = (6.0, 4.65)                 # máy phát ở guồng
NG = dict(dem=1)
GG = dict(may_guong=1, quay_guong=1)
LIT = dict(dem=1, dem_exp=-.6, dem_op=.2, am=.12, chai_treo=1, day_dien=1, may_guong=1, quay_guong=1, den=CT, den_r=.9)
CAO_IN = lambda x, y, l=30: goc.c3((x, y - 2.0, 2.3), (x, y + .3, .4), (x + .2, y - 1.7, 2.25), (x, y + .3, .4), l, l + 4)   # góc cao dưới mái lán
DTA = lambda dx=0, dy=0, z=.82, xa=.75, cao=.45, l=40: goc.dac_ta(TB[0] + dx, TB[1] + dy, z, xa, cao, l)
DCH = lambda xa=.75, cao=.28, l=40: goc.dac_ta(CH[0], CH[1], .93, xa, cao, l)
TEN = ['Nan tre già (sân xưởng, sáng ngày 48)', 'Ống sắt hầm than (lò rèn, ngày 48)', 'Sợi than trần (bàn thử, ngày 49)', 'Cái chai rượu Tây (bàn thử, ngày 49)',
       'Ăn hết hơi trong chai (bàn thử, chiều ngày 49)', 'Để sông làm việc (guồng, ngày 50)', 'Dây mây trượt (lán xưởng, tối ngày 50)',
       'Ngọn đèn không cần dầu (lán xưởng, đêm ngày 50)', 'Máy xay chạy đêm (lán xưởng, đêm ngày 50)', 'Đốm sáng bên bãi bồi (gần sáng ngày 51)']
P = [
 [
  dict(say='Tôi là người xuyên không vào thân anh Tràng.', c3=goc.toan(.4, 1.0, xa=10, cao=3.4, lech=-2.5, day=4),
       cast=[C('toi', (.0, .4), expr='surprised', act=[[0, 'lac']])], kb=K('Tràng đứng giữa sân xưởng buổi sáng', 'Tràng đứng yên', mt='sáng sớm, guồng quay', am='nước chảy, guồng kẽo kẹt')),
  dict(say='Tập trước, sợi thép đỏ lên rồi cháy đứt, nên tôi quyết thắp đèn bằng một sợi tre.', b3=dict(pin=2, soi='dut'), c3=goc.trung(.7, .7, lech=-1.0, xa=4.4),
       cast=[C('toi', L1, expr='normal', act=[[0, 'gat']]), C('thi', R1, expr='normal')], kb=K('Tràng và thị bên bàn thử, sợi thép đứt', 'Tràng gật đầu', 'thị', 'sáng', 'nhạc mở')),
  dict(say='Sáng hôm ấy, tôi chẻ một nan tre già, mảnh hơn cả que tăm.', b3=dict(pin=2, soi='dut'), c3=goc.can(L1[0], L1[1], lech=-.5),
       cast=[C('toi', L1, expr='normal', act=[[0, 'dap'], [1, 'dap']])], kb=K('cận Tràng chẻ nan tre', 'Tràng giơ nan tre mảnh lên', mt='sáng', am='dao chẻ tre xoẹt xoẹt')),
  dict(say='Bác Thọ cầm lên ngắm, bảo tre gặp lửa thì thành tro, sáng làm sao được.', c3=goc.trung(-1.4, .8, lech=-.8, xa=3.8),
       cast=[C('tho', (-2.2, .9), expr='normal', act=[[0, 'lac']]), C('toi', (-.6, .7), face=-1, expr='normal')], kb=K('bác Thọ ngắm nan tre, lắc đầu', 'bác trả nan tre', 'Tràng đứng nghe', 'sáng', '')),
  dict(say='Tôi bảo, đốt tre ở chỗ không có gió thì nó không thành tro. Nó thành than.', c3=goc.can(-.6, .7, lech=.5),
       cast=[C('toi', (-.6, .7), tay='chi', expr='happy', act=[[1, 'gat']])], kb=K('cận Tràng giảng', 'Tràng mỉm cười', mt='sáng', am='')),
  dict(say='Bác Thọ nheo mắt, như nhớ ra cách người ta hầm than củi trong lò đất.', c3=goc.can(-2.2, .9, lech=-.4),
       cast=[C('tho', (-2.2, .9), expr='surprised', act=[[0, 'gat']])], kb=K('cận bác Thọ chợt hiểu', 'bác gật gù', mt='sáng', am='')),
 ],
 [
  dict(say='Lù nóng ruột, ném luôn mấy nan tre vào lò.', c3=goc.trung(-2.3, 3.6, lech=1.6),
       cast=[C('tho', DE_T, do='kim', expr='normal'), C('lu', DE_L, expr='happy', act=[[0, 'nhay']])], kb=K('Lù ném nan tre vào lò', 'bác Thọ quay lại', 'bác Thọ', 'lò than đỏ', 'lửa phụt')),
  dict(say='Lửa bùng một cái. Nan tre cong queo rồi rụng thành tro trắng.', c3=goc.dac_ta(-3.5, 5.5, 1.0, 1.8, .7, 36),
       cast=[], kb=K('đặc tả lò than đỏ', 'tro trắng rơi', mt='lò đỏ', am='lửa bùng, tàn lách tách')),
  dict(say='Bà cụ Tứ đứng ngoài cửa lán lắc đầu. Tre nào chịu nổi lửa lò rèn.', c3=goc.can(.4, 1.0, lech=.4),
       cast=[C('me', (.4, 1.0), expr='sad', act=[[0, 'lac']])], kb=K('cận bà cụ Tứ lắc đầu', 'bà chống gậy', mt='sáng', am='')),
  dict(say='Tôi nhờ bác Thọ rèn một cái ống sắt, bịt kín một đầu.', c3=goc.trung(-2.0, 3.6, lech=2.0, xa=4.2),
       cast=[C('tho', DE_T, do='bua', expr='normal', act=[[0, 'dap']]), C('toi', DE_L, expr='normal', tay='chi')], kb=K('bác Thọ rèn ống sắt bên đe', 'bác giơ ống lên soi', 'Tràng', 'lò đỏ', 'búa chan chát')),
  dict(say='Tôi xếp nan tre vào ống, đổ cát mịn cho đầy, trát đất sét kín miệng.', c3=CAO_IN(-1.0, 3.4),
       cast=[C('toi', DE_L, pose='cui', expr='normal', act=[[0, 'dap'], [2, 'dap']])], kb=K('góc cao: Tràng cúi nhồi cát, trát đất sét', 'miệng ống trát kín', mt='lò đỏ', am='cát chảy sột soạt')),
  dict(say='Ống sắt vùi vào than hồng suốt buổi chiều. Trong ống không có gió, tre không cháy được.', b3=dict(ong=1), c3=goc.dac_ta(-3.5, 5.5, 1.0, 1.5, .5, 40),
       cast=[], kb=K('đặc tả ống sắt nằm trên than hồng', 'ống đỏ dần', mt='lò đỏ', am='lửa reo')),
  dict(say='Đêm ấy để nguội. Sáng ra, bác Thọ mới đập vỡ lớp đất sét.', c3=goc.trung(-2.4, 3.6, lech=2.4, xa=4.0, l=32),
       cast=[C('tho', DE_T, do='bua', expr='normal', act=[[1, 'dap']])], kb=K('bác Thọ gõ vỡ đất sét miệng ống', 'cát đổ ra', mt='sáng', am='cộp')),
  dict(say='Nan tre đen bóng, nhẹ tênh, vẫn giữ nguyên hình. Gõ vào nghe lanh canh như sành.', c3=goc.can(DE_L[0], DE_L[1], lech=.6),
       cast=[C('toi', DE_L, expr='happy', act=[[0, 'gat'], [1, 'gat']])], kb=K('cận Tràng giơ nan than đen bóng', 'Tràng gõ nhẹ nghe tiếng', mt='sáng', am='lanh canh')),
  dict(say='Lù reo lên, bảo tre cháy mà không mất, như có phép.', c3=goc.trung(-.3, 3.4, lech=-.6, xa=3.8),
       cast=[C('toi', DE_L, expr='happy'), C('lu', (.4, 3.3), face=-1, expr='happy', act=[[0, 'nhay']])], kb=K('Lù nhảy cẫng bên Tràng', 'Lù chìa tay xin cầm', 'Tràng', 'sáng', 'tiếng reo')),
  dict(say='Tôi bảo, chẳng phép gì. Lửa cần gió mới cháy, không có gió thì chỉ hun được thôi.', c3=goc.thap(DE_L[0], DE_L[1]),
       cast=[C('toi', DE_L, tay='chi', expr='normal', act=[[1, 'gat']])], kb=K('góc thấp Tràng giảng', 'Tràng đặt nan than vào hộp', mt='sáng', am='')),
 ],
 [
  dict(say='Hôm sau, tôi kẹp sợi than vào hai cọc đồng, nối vào hai chồng pin.', b3=dict(pin=2, soi='tat'), c3=goc.toan(TB[0], TB[1], xa=8.0, lech=-1.6, day=3),
       cast=[C('toi', L1, expr='normal', act=[[0, 'dap']]), C('thi', R1, expr='normal')], kb=K('toàn cảnh bàn thử, Tràng nối dây', 'mọi người chờ', 'thị', 'sáng ngày 49', '')),
  dict(say='Sợi than đỏ lên, sáng hơn hẳn sợi thép hôm trước.', b3=dict(pin=2, soi='do', den=[TB[0] + .2, TB[1] + .22, .97], den_r=.08), c3=DTA(.2, .22, z=.95, xa=.8, cao=.25, l=40),
       cast=[], kb=K('đặc tả sợi than đỏ rực', 'chấm sáng cam', mt='quầng cam', am='xì nhẹ')),
  dict(say='Nhưng chỉ được mấy nhịp thở, nó cũng ngún lửa rồi đứt làm đôi.', b3=dict(pin=2, soi='dut'), c3=goc.trung(.7, .7, lech=1.0, xa=4.0),
       cast=[C('toi', L1, expr='sad', act=[[0, 'lac']]), C('thi', R1, face=-1, expr='surprised')], kb=K('sợi than đứt, hai người nhìn nhau', 'Tràng thở dài', 'thị', 'sáng', 'tách')),
  dict(say='Thị hỏi khẽ, vẫn tại gió phải không mình.', b3=dict(pin=2, soi='dut'), c3=goc.can(R1[0], R1[1], lech=.4),
       cast=[C('thi', R1, expr='sad')], kb=K('cận thị hỏi', 'thị chờ', mt='sáng', am='')),
  dict(say='Tôi gật. Than gặp gió thì cháy. Phải nhốt nó vào một cái bầu thật kín.', b3=dict(pin=2, soi='dut'), c3=goc.nghieng(L1[0], L1[1], ben=-1, xa=3.2),
       cast=[C('toi', L1, expr='normal', act=[[0, 'gat']]), C('thi', (.6, .1), face=-1, expr='normal')], kb=K('Tràng nói với thị', 'thị gật đầu', 'thị', 'sáng', '')),
 ],
 [
  dict(say='Cả làng không ai có bóng đèn. Nhưng hàng đồng nát có chai thủy tinh cũ.', b3=dict(pin=2), c3=goc.lia(4.2, 2.6, y=.9, xa=4.8),
       cast=[C('thi', (4.4, .9), wto=R1, mv=.6, expr='happy')], kb=K('thị đi tới bàn, tay cầm chai', 'thị đặt chai lên bàn', mt='trưa', am='bước chân trên cát')),
  dict(say='Thị đổi hai bơ sắn lấy một cái chai rượu Tây, cổ dài, thành dày.', b3=dict(pin=2, chai=1), c3=goc.can(R1[0], R1[1], lech=-.4),
       cast=[C('thi', R1, expr='happy', act=[[0, 'gat']])], kb=K('cận thị kể chuyện đổi chai', 'thị cười', mt='trưa', am='')),
  dict(say='Bác Thọ dùi hai sợi đồng xuyên qua nút gỗ. Đầu trong kẹp sợi than.', b3=dict(pin=2, chai=1), c3=goc.trung(-1.1, .6, lech=-.6, xa=3.4),
       cast=[C('tho', (-1.1, .6), do='kim', expr='normal', act=[[0, 'dap']])], kb=K('bác Thọ dùi nút gỗ bên bàn', 'bác giơ nút có hai sợi đồng', mt='trưa', am='dùi lạo xạo')),
  dict(say='Tôi thả sợi than vào chai, trát kín nút bằng sáp ong trộn nhựa thông.', b3=dict(pin=2, chai=1), c3=DCH(),
       cast=[], kb=K('đặc tả chai thuỷ tinh, sợi than chữ U bên trong', 'nút trát sáp vàng', mt='trưa', am='')),
  dict(say='Chạm dây. Sợi than sáng lên trong lòng chai, lâu hơn hẳn.', b3=dict(pin=2, chai=1, den=[CH[0], CH[1], .86], den_r=.12, den_o='ban'), c3=goc.cao(TB[0] + .2, TB[1] - .2),
       cast=[C('toi', L1, pose='cui', expr='surprised'), C('thi', R1, expr='happy'), C('me', (3.4, 1.3), expr='surprised')], kb=K('góc cao: mọi người chụm quanh chai sáng', 'chai sáng đều', 'thị, bà cụ Tứ', 'quầng vàng', 'nhạc bật')),
  dict(say='Được chừng nửa khắc, thành chai mờ đi như có khói. Sợi than tắt lịm.', b3=dict(pin=2, chai=1), c3=DCH(xa=.6, cao=.2, l=44),
       cast=[], kb=K('đặc tả chai mờ, sợi than tắt', 'chai tối', mt='chiều', am='nhạc hụt')),
 ],
 [
  dict(say='Trong chai vẫn còn không khí. Than cứ thế cháy dần cho đến hết.', b3=dict(pin=2, chai=1), c3=goc.can(L1[0], L1[1], lech=-.4),
       cast=[C('toi', L1, expr='sad', act=[[0, 'lac']])], kb=K('cận Tràng nhíu mày', 'Tràng nhìn cái chai', mt='chiều', am='')),
  dict(say='Tôi nghĩ ra cách. Trước khi đậy nút, đốt một mẩu bấc sáp ong ngay trong chai.', b3=dict(pin=2, chai=1), c3=goc.nghieng(L1[0], L1[1], ben=1, xa=3.4),
       cast=[C('toi', L1, tay='chi', expr='happy', act=[[0, 'gat']]), C('lu', (.7, .1), face=-1, expr='surprised')], kb=K('Tràng giảng, Lù nghe', 'Lù gãi đầu', 'Lù', 'chiều', '')),
  dict(say='Lửa ăn hết hơi trong chai. Bấc vừa lụi là phải đậy nút thật nhanh.', b3=dict(pin=2, chai=1), c3=DCH(xa=.9, cao=.35, l=38),
       cast=[], kb=K('đặc tả chai, nút ấn xuống', 'nút đã đậy', mt='chiều', am='xèo')),
  dict(say='Lần đầu, nút hở một khe nhỏ. Sợi than sáng được một lúc lại tắt.', b3=dict(pin=2, chai=1), c3=goc.trung(.7, .7, lech=-.8, xa=5.0),
       cast=[C('toi', L1, expr='sad', act=[[0, 'lac']]), C('lu', R1, face=-1, expr='sad')], kb=K('Tràng lắc đầu, Lù tiu nghỉu', 'hai người nhìn chai', 'Lù', 'chiều', '')),
  dict(say='Lần thứ hai, thị trát thêm một vòng đất sét ngoài lớp sáp. Kín như hũ tương.', b3=dict(pin=2, chai=1), c3=goc.can(1.9, .7, lech=.4),
       cast=[C('thi', (1.9, .7), pose='ngoi', expr='normal', act=[[0, 'dap'], [1, 'dap']])], kb=K('cận thị trát đất sét quanh nút', 'thị miết tay', mt='chiều', am='')),
  dict(say='Lần này, sợi than sáng đều. Không khói, không mờ.', b3=dict(pin=2, chai=1, den=[CH[0], CH[1], .86], den_r=.05, den_o='ban'), c3=DCH(xa=.8, cao=.3, l=40),
       cast=[], kb=K('đặc tả chai sáng đều', 'chai sáng vàng', mt='quầng vàng', am='nhạc ấm')),
  dict(say='Mẹ tôi chắp tay, khấn khe khẽ như đứng trước bàn thờ.', b3=dict(pin=2, chai=1, den=[CH[0], CH[1], .86], den_r=.14, den_o='ban'), c3=goc.can(3.4, 1.2, lech=-.4),
       cast=[C('me', (3.4, 1.2), expr='happy', act=[[0, 'gat']])], kb=K('cận bà cụ Tứ chắp tay', 'bà mỉm cười', mt='chiều', am='')),
 ],
 [
  dict(say='Nhưng pin chồng chỉ chạy được một lúc là vải khô, đèn lịm dần.', b3=dict(pin=2, chai=1), c3=goc.can(L1[0], L1[1], lech=.6, l=42),
       cast=[C('toi', L1, expr='sad')], kb=K('cận Tràng trầm ngâm', 'Tràng ngẩng nhìn ra lạch', mt='chiều', am='')),
  dict(say='Tôi nhìn ra cái guồng ngoài lạch. Đã đến lúc để sông làm việc.', b3=dict(pin=2, chai=1), c3=goc.trung(GU[0] - 1.5, 2.6, lech=-2.0, xa=6.0, l=28),
       cast=[C('toi', (5.0, 1.4), face=1, expr='normal')], kb=K('Tràng đứng nhìn guồng quay', 'guồng quay đều', mt='chiều', am='nước ào')),
  dict(say='Bác Thọ hỏi, sông quay chậm như thế, nam châm có kịp quay không.', b3=dict(pin=2, chai=1), c3=goc.can(-2.2, .9, lech=.5),
       cast=[C('tho', (-2.2, .9), expr='surprised', act=[[0, 'lac']])], kb=K('cận bác Thọ hỏi', 'bác gãi cằm', mt='chiều', am='')),
  dict(say='Tôi bảo, thì lại làm bánh to bánh nhỏ, như cái máy xay mình làm hôm trước.', b3=dict(pin=2, chai=1), c3=goc.nghieng(-.9, .8, ben=1, xa=3.6),
       cast=[C('toi', (-.6, .7), tay='chi', expr='happy', act=[[0, 'gat']]), C('tho', (-2.2, .9), expr='happy')], kb=K('Tràng giảng, bác Thọ gật', 'bác Thọ xắn tay', 'bác Thọ', 'chiều', '')),
  dict(say='Sáng hôm sau, bác Thọ đẽo một cái bánh gỗ to, lắp vào đầu trục guồng.', b3=dict(GG), c3=goc.trung(7.0, 3.3, lech=-1.0, xa=4.8),
       cast=[C('tho', (7.0, 3.3), do='bua', expr='normal', act=[[0, 'dap']])], kb=K('bác Thọ lắp bánh gỗ vào trục guồng', 'bánh to quay theo guồng', mt='sáng ngày 50', am='đục gỗ cốc cốc')),
  dict(say='Cái máy phát quay tay được bắt lên giá gỗ, ngay bên bờ lạch.', b3=dict(GG), c3=goc.dac_ta(MG[0], MG[1], 1.0, 1.8, .6, 36),
       cast=[], kb=K('đặc tả máy phát trên giá gỗ cạnh guồng', 'máy đứng vững', mt='sáng', am='nước chảy')),
  dict(say='Lù vắt dây mây từ bánh to sang bánh nhỏ của máy.', b3=dict(GG), c3=goc.trung(6.2, 3.4, lech=.8, xa=4.0),
       cast=[C('lu', (5.3, 3.4), expr='normal', act=[[0, 'dap']])], kb=K('Lù vắt dây mây', 'dây căng', mt='sáng', am='')),
  dict(say='Guồng quay một vòng, nam châm quay hơn hai chục vòng.', b3=dict(GG), c3=goc.dac_ta(MG[0], MG[1], 1.0, 1.3, .4, 40),
       cast=[], kb=K('đặc tả nam châm quay tít', 'máy vù vù', mt='sáng', am='máy vù vù')),
  dict(say='Thị và mẹ tôi chăng sợi đồng bọc chỉ từ giá máy vào tận giữa lán.', b3=dict(GG, day_dien=1), c3=goc.lia(5.2, 2.2, y=3.0, xa=5.5),
       cast=[C('thi', (5.2, 3.0), wto=(2.4, 3.0), mv=.8, expr='normal'), C('me', (6.5, 3.2), wto=(3.7, 3.2), mv=.8, expr='normal')], kb=K('thị và bà cụ Tứ kéo dây vào lán, máy lia theo', 'dây đã vào lán', mt='trưa', am='')),
  dict(say='Cái chai sợi tre được treo lên xà, ngay trên chỗ đặt máy xay.', b3=dict(GG, day_dien=1, chai_treo=1), c3=goc.dac_ta(CT[0], CT[1], 1.9, 1.8, .2, 36),
       cast=[], kb=K('đặc tả chai treo giữa xà', 'chai đung đưa', mt='trưa', am='')),
 ],
 [
  dict(say='Tối hôm ấy, cả nhóm ngồi trong lán, ngước nhìn cái chai treo giữa xà.', b3=dict(NG, **GG, day_dien=1, chai_treo=1), c3=goc.toan(-.1, 3.0, xa=8.0, cao=3.0, lech=-1.5, day=2.5),
       cast=[C('toi', (-1.6, 2.9), pose='ngoi', expr='normal'), C('me', (-3.0, 3.1), pose='ngoi', expr='normal'), C('thi', (-.3, 2.6), pose='ngoi', expr='normal'),
             C('lu', (1.2, 2.7), pose='ngoi', expr='normal'), C('tho', (2.5, 3.1), pose='ngoi', expr='normal')], kb=K('cả nhóm ngồi trong lán tối', 'mọi người ngước nhìn', 'bà cụ Tứ, thị, Lù, bác Thọ', 'đêm', 'guồng kẽo kẹt')),
  dict(say='Bác Thọ bảo, lần này mà không sáng thì bác đi ngủ, mai còn đốt lò sớm.', b3=dict(NG, **GG, day_dien=1, chai_treo=1), c3=goc.can(2.5, 3.1, lech=-.4),
       cast=[C('tho', (2.5, 3.1), pose='ngoi', expr='normal', act=[[0, 'lac']])], kb=K('cận bác Thọ nói đùa', 'bác ngáp', mt='đêm', am='tiếng cười khẽ')),
  dict(say='Lù chạy ra tháo cái chèn guồng. Bánh xe bắt đầu quay.', b3=dict(NG, **GG, day_dien=1), c3=goc.trung(6.4, 3.3, lech=.6, xa=4.4),
       cast=[C('lu', (5.4, 3.3), expr='happy', act=[[0, 'nhay']])], kb=K('Lù tháo chèn guồng', 'guồng quay', mt='đêm', am='nước ào')),
  dict(say='Sợi tre đỏ lên, chập chờn, lúc sáng lúc tắt như con đom đóm.', b3=dict(NG, **GG, day_dien=1, chai_treo=1, den=CT, den_r=.3, den_nhay=1), c3=goc.dac_ta(CT[0], CT[1], 1.85, 1.8, .1, 36),
       cast=[], kb=K('đặc tả chai chập chờn', 'đèn tắt phụt', mt='đêm', am='')),
  dict(say='Tôi chạy ra xem. Dây mây ướt nước, trượt trên bánh gỗ.', b3=dict(NG, **GG, day_dien=1), c3=goc.lia(4.6, 6.0, y=3.3, xa=4.6),
       cast=[C('toi', (4.4, 3.2), wto=(6.0, 3.3), mv=.6, run=1, expr='scared')], kb=K('Tràng chạy ra guồng, máy lia theo', 'Tràng cúi nhìn dây', mt='đêm', am='dây mây rít')),
  dict(say='Bác Thọ bảo, để tôi. Bác xát nhựa thông vào dây, buộc thêm hòn đá cho căng.', b3=dict(NG, **GG, day_dien=1), c3=goc.can(7.0, 3.3, lech=-.4),
       cast=[C('tho', (7.0, 3.3), expr='normal', act=[[0, 'gat'], [1, 'dap']])], kb=K('cận bác Thọ xát nhựa thông', 'bác buộc hòn đá', mt='đêm', am='')),
 ],
 [
  dict(say='Guồng quay lại. Lần này dây mây bám chặt, không trượt nữa.', b3=dict(NG, **GG, day_dien=1), c3=goc.dac_ta(MG[0], MG[1], 1.0, 1.6, .5, 36),
       cast=[], kb=K('đặc tả dây mây chạy đều qua máy phát', 'máy quay đều', mt='đêm', am='máy vù vù')),
  dict(say='Trong lán, sợi tre trong chai đỏ lên, rồi vàng dần, sáng đều mà không cần một giọt dầu.', b3=dict(LIT, den_r=.3), c3=goc.dac_ta(CT[0], CT[1], 1.85, 2.0, 0, 34),
       cast=[], kb=K('đặc tả chai treo sáng vàng', 'đèn sáng đều', mt='đêm, quầng vàng', am='nhạc bật lên')),
  dict(say='Ánh sáng vàng ấm trải khắp lán, soi rõ cái đe, cái lò, từng khuôn mặt.', b3=dict(LIT), c3=goc.toan(-.5, 3.0, xa=8.0, cao=2.6, lech=1.5, day=2.5),
       cast=[C('toi', (-1.6, 2.9), expr='happy'), C('me', (-3.0, 3.1), expr='surprised'), C('thi', (-.3, 2.6), expr='happy'),
             C('lu', (1.2, 2.7), expr='happy'), C('tho', (2.5, 3.1), expr='happy')], kb=K('toàn cảnh lán sáng đèn', 'mọi người đứng dậy', 'cả nhóm', 'đêm sáng ấm', 'nhạc ấm')),
  dict(say='Mẹ tôi đưa tay ra, như muốn sờ vào ánh sáng.', b3=dict(LIT), c3=goc.can(-2.0, 3.0, lech=.4),
       cast=[C('me', (-2.0, 3.0), tay='chi', expr='surprised', act=[[0, 'gat']])], kb=K('cận bà cụ Tứ đưa tay', 'bà rụt tay', mt='ánh vàng', am='')),
  dict(say='Bà bảo, sống ngần này tuổi, chưa thấy cái đèn nào không dầu mà sáng.', b3=dict(LIT), c3=goc.nghieng(-2.0, 3.0, ben=-1, xa=3.4),
       cast=[C('me', (-2.0, 3.0), expr='happy', act=[[0, 'lac']]), C('toi', (-.6, 2.8), face=-1, expr='happy')], kb=K('bà cụ Tứ nói với Tràng', 'Tràng cười', 'Tràng', 'ánh vàng', '')),
  dict(say='Lù hét lên một tiếng, nhảy cẫng quanh cái cột tre.', b3=dict(LIT), c3=goc.trung(1.6, 2.9, lech=.8, xa=4.2),
       cast=[C('lu', (1.0, 2.9), wto=(2.2, 3.0), mv=.7, expr='happy', act=[[0, 'nhay']])], kb=K('Lù nhảy quanh cột', 'Lù dừng thở hổn hển', mt='ánh vàng', am='tiếng reo')),
  dict(say='Thị không nói gì. Thị chỉ nắm tay tôi, mắt long lanh dưới ánh đèn.', b3=dict(LIT), c3=goc.can(-.4, 2.7, lech=-.4),
       cast=[C('thi', (-.4, 2.7), expr='happy')], kb=K('cận thị mắt long lanh', 'thị cúi đầu cười', mt='ánh vàng', am='nhạc lắng')),
  dict(say='Bác Thọ xoa đầu Lù, bảo mai thằng này phải đi kể cho cả làng nghe.', b3=dict(LIT), c3=goc.trung(2.0, 3.0, lech=-1.0, xa=4.2),
       cast=[C('lu', (1.3, 2.9), expr='happy'), C('tho', (2.6, 3.1), face=-1, expr='happy', act=[[0, 'gat']])], kb=K('bác Thọ xoa đầu Lù', 'hai người cười', 'Lù', 'ánh vàng', 'tiếng cười')),
 ],
 [
  dict(say='Đêm ấy, máy xay lại chạy dưới ngọn đèn. Lù đổ thóc, thị hứng gạo.', b3=dict(LIT), c3=CAO_IN(-.2, 3.0),
       cast=[C('lu', (1.0, 3.2), do='thung', expr='happy', act=[[0, 'dap']]), C('thi', (-1.0, 3.0), pose='ngoi', expr='normal', act=[[1, 'dap']])], kb=K('góc cao: Lù đổ thóc, thị hứng gạo', 'máy xay chạy', 'thị', 'ánh vàng', 'máy xay rì rì')),
  dict(say='Gần sáng, sợi tre trong chai vẫn sáng. Nó không đứt.', b3=dict(LIT, den_r=.25), c3=goc.dac_ta(CT[0], CT[1], 1.85, 1.5, .15, 40),
       cast=[], kb=K('đặc tả chai vẫn sáng', 'đèn sáng đều', mt='gần sáng', am='gà gáy xa')),
  dict(say='Thị lau cái đèn dầu cũ, cất lên gác bếp. Thị bảo, giữ lại để nhớ những đêm tối.', b3=dict(LIT), c3=goc.trung(-.6, 2.8, lech=-.8, xa=4.0),
       cast=[C('thi', (-1.2, 2.8), expr='happy', act=[[0, 'dap']]), C('toi', (.3, 2.9), face=-1, expr='happy')], kb=K('thị lau đèn dầu cũ', 'thị cất đèn', 'Tràng', 'ánh vàng', '')),
  dict(say='Tôi tính, mỗi đêm đỡ được nửa chai dầu hỏa mà Chánh Hợi cấm bán.', b3=dict(LIT), c3=goc.thap(-1.6, 2.8),
       cast=[C('toi', (-1.6, 2.8), expr='normal', act=[[0, 'gat']])], kb=K('góc thấp Tràng tính toán', 'Tràng gật đầu', mt='ánh vàng', am='')),
  dict(say='Thóc xay đêm lại đủ mười thúng như trước.', b3=dict(LIT), c3=goc.trung(.6, 3.0, lech=1.0, xa=4.0),
       cast=[C('toi', (-.4, 2.9), expr='happy'), C('lu', (1.2, 3.1), do='thung', expr='happy', act=[[0, 'gat']])], kb=K('Lù khoe thúng gạo đầy', 'Tràng cười', 'Tràng', 'ánh vàng', '')),
 ],
 [
  dict(say='Gần sáng, bên kia sông có tiếng chó sủa, rồi tiếng người gọi nhau.', b3=dict(LIT, dem_exp=-1.0, dem_op=.32, am=0), c3=goc.toan(.0, 1.6, xa=10, cao=3.6, lech=2.5, day=3),
       cast=[], kb=K('toàn cảnh bãi bồi tối, lán sáng một đốm vàng', 'đốm sáng giữa đêm', mt='đêm, đốm vàng trong lán', am='chó sủa xa, tiếng gọi')),
  dict(say='Ông lái đò chạy vào lán, thở không ra hơi.', b3=dict(LIT, dem_exp=-1.0, dem_op=.32, am=0), c3=goc.lia(4.0, 2.0, y=1.4, xa=4.6),
       cast=[C('ld', (4.4, 1.2), wto=(1.8, 1.4), mv=.6, run=1, expr='scared')], kb=K('ông lái đò chạy vào, máy lia theo', 'ông dừng lại thở dốc', mt='đêm', am='bước chạy')),
  dict(say='Ông bảo, xóm bên kia thấy đốm sáng lạ bên bãi bồi. Có người bảo là trái tự nhiên.', b3=dict(LIT, dem_exp=-1.0, dem_op=.32, am=0), c3=goc.can(1.8, 1.4, lech=.4),
       cast=[C('ld', (1.8, 1.4), expr='scared', act=[[0, 'run'], [1, 'lac']])], kb=K('cận ông lái đò hốt hoảng kể', 'ông chỉ sang sông', mt='đêm', am='')),
  dict(say='Quản Tuất cũng đứng trên bờ, nhìn sang lán không chớp mắt.', b3=dict(NG), c3=goc.trung(4.8, -.6, lech=1.2, xa=4.2),
       cast=[C('tu', (4.8, -.6), face=-1, do='so', expr='angry')], kb=K('quản Tuất đứng trên bờ trong tối', 'hắn siết cuốn sổ', mt='đêm', am='gió')),
  dict(say='Tôi biết, sáng mai cả làng sẽ kéo đến.', b3=dict(LIT, dem_exp=-1.0, dem_op=.32, am=0, den_r=.35), c3=goc.thap(.4, 1.2),
       cast=[C('toi', (1.3, 1.2), expr='normal', act=[[0, 'gat']])], kb=K('góc thấp Tràng đứng trước lán sáng đèn', 'Tràng nhìn về phía làng', mt='đêm, lán sáng sau lưng', am='nhạc bật, CÒN TIẾP')),
 ],
]

KIEM = ['Nối móc câu tập 20: đêm 47 sợi thép đỏ lên rồi cháy đứt; Tràng: sợi đốt phải trong bầu kín, không phải sắt – «ngọn đèn của mình sẽ thắp bằng một sợi tre».',
        'Giữ dữ kiện cũ: pin chồng 2 cột 20 tầng (yếu, vải khô), dây đồng bọc chỉ sáp ong, máy phát khung gỗ mít (nam châm giữa 2 cuộn), guồng tre bên lạch, máy xay đêm dừng vì không dầu (Chánh Hợi cấm bán dầu), quản Tuất theo dõi.',
        'Khoa học đúng: tre nung trong ống sắt kín (cát + đất sét, không gió) thành than giữ nguyên hình, dẫn điện; sợi than trần nóng đỏ cháy trong không khí; '
        'trong chai kín còn không khí thì vẫn cháy dần (chai mờ); đốt bấc ăn hết khí cháy rồi đậy kín → sợi than sáng lâu; nút hở → tắt; guồng chậm nên puli to → puli nhỏ cho nam châm quay nhanh; dây mây ướt trượt → xát nhựa thông, căng đá.',
        'Không có mốc lịch sử thật, không tên nhà khoa học. Nhân vật hư cấu: Chánh Hợi (chỉ nhắc), quản Tuất, bác Thọ, Lù.',
        'Kiểu hình 2.5D: thêm vật 3D (b3d.den_tre): chai thuỷ tinh sợi tre trên bàn + treo giữa lán, ống sắt hầm than trên lò, máy phát + puli to ở guồng + dây mây, dây điện cọc tre vào lán; đèn chập chờn (den_nhay), lán sáng ấm (dem_exp/dem_op/am).',
        'Móc câu tập 22 «Cả làng kéo đến»: xóm bên kia sông thấy đốm sáng lạ, có người bảo trái tự nhiên; quản Tuất đứng trên bờ nhìn; «sáng mai cả làng sẽ kéo đến».']
SO = ('Ngày 48–51. Sáng 48: Tràng chẻ nan tre già; Lù ném nan vào lò → thành tro; bác Thọ rèn ống sắt bịt một đầu, xếp nan + cát mịn, trát đất sét, vùi than hồng cả chiều, để nguội qua đêm → nan than đen bóng giữ nguyên hình. '
      'Ngày 49: sợi than trần nối pin 20 tầng → đỏ sáng hơn sợi thép rồi ngún lửa đứt; thị đổi 2 bơ sắn lấy chai rượu Tây ở hàng đồng nát; bác Thọ dùi 2 sợi đồng qua nút gỗ; trát sáp ong + nhựa thông → sáng lâu hơn, nửa khắc thì chai mờ, tắt; '
      'đốt bấc sáp ong trong chai trước khi đậy → lần 1 nút hở tắt, lần 2 thị trát thêm vòng đất sét → sáng đều. Pin yếu → ngày 50 bác Thọ lắp bánh gỗ to vào trục guồng, máy phát lên giá gỗ bờ lạch, dây mây sang bánh nhỏ (guồng 1 vòng = nam châm >20 vòng); '
      'thị + bà cụ Tứ chăng dây đồng bọc chỉ vào giữa lán, chai treo giữa xà. Tối 50: dây mây ướt trượt, đèn chập chờn → bác Thọ xát nhựa thông, buộc đá căng → đèn sáng đều cả đêm; máy xay chạy đêm lại, đủ 10 thúng; mỗi đêm đỡ nửa chai dầu hoả. '
      'Gần sáng 51: xóm bên kia sông thấy đốm sáng lạ, có người bảo trái tự nhiên (ông lái đò báo); quản Tuất đứng trên bờ nhìn. Móc: «sáng mai cả làng sẽ kéo đến» (tập 22).')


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
          thumb=dict(text='Đèn không cần dầu', hl='không cần dầu', sub='Xuyên không – Vợ nhặt', badge=f'TẬP {N}'),
          b3d=dict(set='xuong', ban_thu=1, den_tre=1, lens_mul=1.0 if LAND else 1.25))
os.makedirs(OUT, exist_ok=True)
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w', encoding='utf-8'), ensure_ascii=False)
if __name__ == '__main__':
    for i, s in enumerate(S):
        for q in re.split(r'(?<=[.?!…])\s+', s['say']):
            if len(q.split()) > 20: print('CÂU DÀI', i, q)
        if i and S[i - 1]['c3'] == s['c3']: print('TRÙNG GÓC', i)
    print(len(S), 'cảnh', sum(len(s['say'].split()) for s in S), 'từ')
