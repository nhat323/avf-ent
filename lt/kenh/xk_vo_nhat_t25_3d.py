"""LIÊN THIÊN 2.5D – Vợ nhặt, Tập 25 «Không còn làm thuê» (24/12/2026 lượt 10:23). Ý 21 trong dàn ý của chủ: trả công theo sản lượng, chia lợi nhuận cho người lao động.
Toàn bộ phóng tác. Bối cảnh 3D 'xuong' + ban_thu + den_tre + gop + pha + xom + VẬT MỚI lang1945.cong_chia (bảng công, vạch thêm, thúng thóc chia ở xóm, cuốc nứt, gạo vỡ).
Nối tập 24: trưa 56 trai làng bên (Khoát) xin vào xưởng làm thuê.
Thất bại/sửa: trả theo vạch → chạy theo số, gạo vỡ, cuốc nứt bị trả lại → chỉ ghi vạch sau khi sàng thử / gõ thử; hỏng làm lại không tính công.
Móc câu tập 26 «Chợ của người nghèo»: lái buôn ép nửa giá theo lệnh nhà Chánh Hợi; người làm ra cần cái chợ của chính mình.
python3 xk_vo_nhat_t25_3d.py <thu_muc> [landscape] -> spec.json
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'b3d'))
import goc
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
LAND = len(sys.argv) > 2 and sys.argv[2] == 'landscape'
N = 25
# CAST chép nguyên từ tập 24 (_khung_tap + lu/tho/mo/bh/bn/d1–d3/tb) + 'kt' (Khoát = trai làng bên đứng đầu ở tập 24, giữ y hình)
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
NAMES = NAMES + ['Thọ', 'Khoát']
TENTAP = 'Không còn làm thuê'
C = lambda c, w, **k: dict(c=c, w=list(w), **k)
K = lambda hd, kt, nvp='không', mt='theo nền', am='': dict(hd=hd, kt=kt, nvp=nvp, mt=mt, am=am)
TB = (.6, .9)                    # bàn thử
L1, R1 = (-.95, .65), (2.3, .7)
CT = [-.1, 4.6, 1.85]            # sợi tre trong chai treo giữa lán
XO = 60                          # góc xóm (lang1945.xom_dien)
X = lambda x, y: (XO + x, y)
BC = (4.7, 1.3)                  # bảng công (lang1945.cong_chia)
LIT = dict(dem=1, dem_exp=-.6, dem_op=.2, am=.12, chai_treo=1, day_dien=1, may_guong=1, hop_may=1, quay_guong=1, den=CT, den_r=.9, gop=1, phen_xoa=1, chuong=1)
D54 = dict(chai_treo=1, day_dien=1, may_guong=1, hop_may=1, gop=1, phen_xoa=1, chuong=1, quay_guong=1)     # ngày ở lán
D56 = dict(D54, cong=1)                                                                                    # đã dựng bảng công
D57 = dict(D56, cong_them=1)                                                                               # bảng dày vạch
N57 = dict(LIT, cong=1, cong_them=1)                                                                       # tối 57 lán sáng đèn
N58 = dict(LIT, cong=1)
XC = dict(xom_day=1, chia=1)                                                                               # xóm ngày chia thóc
XD = dict(xom_day=1)
BANG = lambda xa=2.6, cao=.3, l=36, dx=0, z=1.25: goc.dac_ta(BC[0] + dx, BC[1], z, xa, cao, l)
DE = (-2.75, 3.55); DL = (-1.0, 3.6)                                                                       # chỗ đứng cạnh đe: Thọ, người thứ hai
TEN = ['Người xin làm thuê (lán xưởng, trưa ngày 56)', 'Bảng công (lán, chiều 56)', 'Chạy theo vạch (ngày 57)',
       'Đếm lại cho đúng (tối 57)', 'Ngày thứ hai (ngày 58)', 'Chia làm ba phần (tối 58)', 'Ngày chia thóc (xóm, sáng 59)',
       'Cái chợ của mình (chiều 59)']
P = [
 [
  dict(say='Tôi là người xuyên không vào thân anh Tràng.', b3=dict(D54), c3=goc.toan(2.6, .6, xa=9.5, cao=3.2, lech=-2.0, day=3.5),
       cast=[C('toi', (2.4, .4), expr='normal', act=[[0, 'gat']]), C('kt', (4.6, -.6), face=-1, expr='normal', tag=False), C('tb', (6.0, -.3), face=-1, expr='normal', tag=False)],
       kb=K('Tràng đứng trước lán, trai làng bên trước mặt', 'Tràng nhìn họ', 'trai làng bên', 'trưa ngày 56', 'guồng kẽo kẹt')),
  dict(say='Tập trước, ba nóc nhà trong xóm có đèn, và trai làng bên kéo đến xin làm thuê.', b3=dict(D54), c3=goc.trung(2.4, .4, lech=-.9, xa=4.4),
       cast=[C('toi', (2.4, .4), expr='normal', act=[[1, 'gat']])], kb=K('Tràng trước lán', 'Tràng quay sang khách', mt='trưa', am='nhạc mở')),
  dict(say='Người đứng đầu tên là Khoát, vai u, hai bàn tay chai sần như mo cau.', b3=dict(D54), c3=goc.can(4.6, -.6, lech=.5),
       cast=[C('kt', (4.6, -.6), face=-1, expr='normal', act=[[0, 'gat']])], kb=K('cận Khoát', 'Khoát xoè bàn tay chai', mt='trưa', am='')),
  dict(say='Khoát bảo, nhà Chánh Hợi thuê gặt, một ngày công trả hai bát gạo hẩm.', b3=dict(D54), c3=goc.nghieng(5.3, -.5, ben=1, xa=3.8),
       cast=[C('kt', (4.6, -.6), face=-1, expr='sad', act=[[0, 'lac']]), C('tb', (6.0, -.3), face=-1, expr='sad')], kb=K('Khoát kể, bạn đứng sau', 'Khoát cúi đầu', 'trai làng bên', 'trưa', '')),
  dict(say='Làm từ gà gáy đến tối mịt, về đến nhà thì con đã ngủ.', b3=dict(D54), c3=goc.can(4.6, -.6, lech=-.4, xa=2.3, l=40),
       cast=[C('kt', (4.6, -.6), face=-1, expr='sad')], kb=K('cận Khoát buồn', 'Khoát nhìn xuống', mt='trưa', am='nhạc trầm')),
  dict(say='Tôi lắc đầu. Ở xưởng này, tôi không trả công theo ngày.', b3=dict(D54), c3=goc.can(2.4, .4, lech=-.5),
       cast=[C('toi', (2.4, .4), expr='normal', act=[[0, 'lac']])], kb=K('cận Tràng lắc đầu', 'Tràng nghiêm mặt', mt='trưa', am='')),
  dict(say='Khoát tái mặt, tưởng tôi không nhận. Mấy người sau lưng đã quay đi.', b3=dict(D54), c3=goc.lia(4.6, 6.6, y=-.5, xa=5.0),
       cast=[C('kt', (4.6, -.6), expr='scared'), C('tb', (6.0, -.3), wto=(7.6, -.4), mv=.4, expr='sad', tag=False)], kb=K('trai làng bên quay đi, máy lia theo', 'Khoát đứng sững', 'trai làng bên', 'trưa', 'bước chân')),
  dict(say='Tôi gọi giật họ lại. Ai làm ra bao nhiêu, người đó hưởng bấy nhiêu.', b3=dict(D54), c3=goc.thap(2.4, .4),
       cast=[C('toi', (2.4, .4), tay='chi', expr='happy', act=[[0, 'vay']])], kb=K('góc thấp Tràng gọi lại', 'Tràng giơ tay', mt='trưa', am='nhạc bật')),
  dict(say='Xưởng có lãi thì cuối tuần chia cho tất cả những người làm ra nó.', b3=dict(D54), c3=goc.can(2.4, .4, lech=.6, xa=2.4),
       cast=[C('toi', (2.4, .4), expr='happy', act=[[1, 'gat']])], kb=K('cận Tràng hứa', 'Tràng gật', mt='trưa', am='')),
 ],
 [
  dict(say='Nghe thế, bác Thọ đặt búa xuống đe, nhíu mày nhìn tôi.', b3=dict(D54), c3=goc.trung(-1.9, 3.4, lech=1.6, xa=4.2),
       cast=[C('tho', DE, do='bua', expr='normal', act=[[0, 'dap']]), C('toi', DL, face=-1, expr='normal')], kb=K('bác Thọ bên đe, Tràng đứng cạnh', 'bác đặt búa', 'Tràng', 'chiều 56', 'búa gõ rồi im')),
  dict(say='Bác bảo, trả theo ngày cho dễ tính. Tính theo cái làm ra thì rối lắm.', b3=dict(D54), c3=goc.can(-2.75, 3.55, lech=2.4),
       cast=[C('tho', DE, expr='angry', act=[[0, 'lac']])], kb=K('cận bác Thọ cãi', 'bác lắc đầu', mt='chiều', am='')),
  dict(say='Tôi bảo, làm thuê theo ngày thì người ta làm cho hết ngày.', b3=dict(D54), c3=goc.can(-1.0, 3.6, lech=.5),
       cast=[C('toi', DL, face=-1, expr='normal', act=[[0, 'gat']])], kb=K('cận Tràng giảng', 'Tràng giơ ngón tay', mt='chiều', am='')),
  dict(say='Làm theo sản phẩm thì người ta làm cho ra việc, vì việc ấy là của mình.', b3=dict(D54), c3=goc.nghieng(-1.9, 3.5, ben=1, xa=3.6),
       cast=[C('tho', DE, expr='surprised'), C('toi', DL, face=-1, tay='chi', expr='happy', act=[[1, 'gat']])], kb=K('Tràng nói, bác Thọ nghe', 'bác ngẫm', 'bác Thọ', 'chiều', '')),
  dict(say='Chiều ấy, Lù và Khoát dựng một tấm phên tre mới trước cửa lán.', b3=dict(D56), c3=goc.trung(4.7, .4, lech=-.8, xa=4.6),
       cast=[C('lu', (3.4, .4), do='bua', expr='happy', act=[[0, 'dap']]), C('kt', (6.0, .3), face=-1, expr='happy', act=[[1, 'dap']])], kb=K('Lù và Khoát dựng bảng công', 'phên đứng vững', 'Lù, Khoát', 'chiều', 'tiếng vồ')),
  dict(say='Thị lấy than kẻ phên thành từng hàng, mỗi người một hàng.', b3=dict(D56), c3=goc.can(3.4, .3, lech=-.5),
       cast=[C('thi', (3.4, .3), tay='chi', expr='normal', act=[[0, 'dap']])], kb=K('cận thị kẻ than lên phên', 'thị lùi lại nhìn', mt='chiều', am='')),
  dict(say='Đầu mỗi hàng treo một thẻ tre khắc dấu riêng, vì nhiều người không biết chữ.', b3=dict(D56), c3=BANG(),
       cast=[], kb=K('đặc tả bảng công, thẻ tre đầu hàng', 'thẻ tre đung đưa', mt='chiều', am='')),
  dict(say='Xay xong một thúng thóc, một vạch. Sửa xong một lưỡi cuốc, một vạch.', b3=dict(D56), c3=goc.nghieng(3.9, .3, ben=-1, xa=3.6),
       cast=[C('thi', (3.4, .3), expr='happy', act=[[0, 'gat']]), C('toi', (2.0, .2), tay='chi', expr='normal', act=[[1, 'gat']])], kb=K('Tràng giảng cách ghi vạch, thị nghe', 'thị gật', 'thị', 'chiều', '')),
  dict(say='Đủ năm vạch thì gạch chéo một nét, nhìn vào là đếm được ngay.', b3=dict(D56), c3=BANG(xa=1.6, cao=0, l=42, dx=-.2, z=1.5),
       cast=[], kb=K('đặc tả vạch than gạch chéo', 'nét than', mt='chiều', am='')),
 ],
 [
  dict(say='Sáng ngày năm mươi bảy, cả xưởng làm như chưa bao giờ được làm.', b3=dict(D56), c3=goc.toan(1.0, 1.0, xa=9.5, cao=3.2, lech=-2.0, day=3.5),
       cast=[C('lu', (-1.0, 3.6), do='bua', expr='happy', act=[[0, 'dap'], [1, 'dap']], tag=False), C('tho', DE, do='bua', expr='happy', act=[[0, 'dap']], tag=False),
             C('kt', (1.6, .2), expr='happy', act=[[0, 'dap'], [1, 'dap']], tag=False), C('thi', L1, expr='normal', act=[[1, 'dap']], tag=False)],
       kb=K('toàn cảnh xưởng hối hả', 'ai cũng cắm cúi', 'Lù, bác Thọ, Khoát, thị', 'sáng ngày 57', 'búa, cối, guồng')),
  dict(say='Thúng nào xay xong, Khoát cũng chạy ngay ra phên, giục thị ghi vạch cho mình.', b3=dict(D56), c3=goc.nghieng(4.0, .3, ben=1, xa=3.8),
       cast=[C('thi', (3.2, .2), expr='normal', act=[[1, 'dap']]), C('kt', (4.7, .3), face=-1, do='thung', expr='happy', act=[[0, 'nhay']])], kb=K('Khoát chạy ra bảng công giục ghi vạch', 'thị ghi vạch', 'thị', 'sáng 57', '')),
  dict(say='Khoát quay máy xay không nghỉ tay. Lù quai búa đến ướt đẫm lưng áo.', b3=dict(D56), c3=goc.trung(-1.0, 3.6, lech=.9, xa=4.2),
       cast=[C('lu', DL, do='bua', expr='angry', act=[[0, 'dap'], [1, 'dap']])], kb=K('Lù quai búa', 'mồ hôi', mt='sáng', am='búa dồn dập')),
  dict(say='Đến trưa, hàng nào trên phên cũng dày vạch.', b3=dict(D57), c3=BANG(xa=2.3, cao=.2, l=38, dx=.1),
       cast=[], kb=K('đặc tả bảng công dày vạch', 'vạch kín hàng', mt='trưa', am='')),
  dict(say='Nhưng chiều ấy, bà hàng bánh đúc mang trả lại nửa thúng gạo.', b3=dict(D57, gao_vo=1), c3=goc.lia(6.2, 4.0, y=-.6, xa=5.0),
       cast=[C('ban', (6.4, -.6), wto=(4.2, -.6), mv=.7, do='thung', expr='angry')], kb=K('bà hàng bánh đúc đi vào, máy lia theo', 'bà dừng lại', mt='chiều 57', am='bước chân')),
  dict(say='Gạo vỡ vụn, lẫn cả thóc chưa bóc. Bà bảo thế này thì đổ bánh không được.', b3=dict(D57, gao_vo=1), c3=goc.dac_ta(3.2, 0, .05, 1.2, .9, 40),
       cast=[], kb=K('đặc tả nong gạo vỡ lẫn thóc', 'tay bốc gạo', mt='chiều', am='')),
  dict(say='Ông lão cũng cầm lưỡi cuốc quay lại. Một vết nứt chạy dọc lưỡi.', b3=dict(D57, gao_vo=1), c3=goc.can(1.2, -.4, lech=-.5),
       cast=[C('ong', (1.2, -.4), expr='sad', act=[[0, 'lac']])], kb=K('cận ông lão cầm cuốc nứt', 'ông lắc đầu', mt='chiều', am='')),
  dict(say='Lưỡi cuốc ấy Lù rèn vội, chưa kịp tôi kỹ đã đem giao.', b3=dict(D57, cuoc_nut=1), c3=goc.dac_ta(-1.9, 4.4, .8, 1.3, .5, 40),
       cast=[], kb=K('đặc tả lưỡi cuốc nứt trên đe', 'vết nứt đen', mt='chiều', am='nhạc hụt')),
  dict(say='Lù đứng cúi gằm. Khoát cũng không dám ngẩng lên.', b3=dict(D57, cuoc_nut=1), c3=goc.nghieng(.9, -.35, ben=1, xa=3.6),
       cast=[C('lu', (.2, -.4), expr='sad'), C('kt', (1.6, -.3), expr='sad')], kb=K('Lù và Khoát cúi đầu', 'im lặng', 'Khoát', 'chiều', '')),
  dict(say='Bác Thọ thở dài, bảo tôi đã nói mà, chạy theo vạch thì hỏng việc.', b3=dict(D57, cuoc_nut=1), c3=goc.can(-2.75, 3.55, lech=2.4, xa=2.4),
       cast=[C('tho', DE, expr='angry', act=[[1, 'lac']])], kb=K('cận bác Thọ thở dài', 'bác lắc đầu', mt='chiều', am='')),
 ],
 [
  dict(say='Tối ấy, tôi gọi cả xưởng ngồi quanh tấm phên, dưới ngọn đèn chai.', b3=dict(N57), c3=goc.toan(3.6, .4, xa=9.0, cao=3.0, lech=-2.0, day=3),
       cast=[C('toi', (3.4, .2), expr='normal', tag=False), C('thi', (1.8, -.2), pose='ngoi', expr='normal', tag=False), C('tho', (5.2, -.4), pose='ngoi', expr='normal', tag=False),
             C('lu', (6.6, .0), pose='ngoi', expr='sad', tag=False), C('kt', (.4, -.4), pose='ngoi', expr='sad', tag=False)],
       kb=K('toàn cảnh lán sáng đèn, mọi người ngồi quanh bảng công', 'Tràng đứng giữa', 'thị, bác Thọ, Lù, Khoát', 'tối 57, quầng vàng', 'dế kêu')),
  dict(say='Tôi bảo, cái sai không ở người làm. Cái sai ở cách tôi đếm.', b3=dict(N57), c3=goc.can(3.4, .2, lech=-.5),
       cast=[C('toi', (3.4, .2), expr='normal', act=[[0, 'gat']])], kb=K('cận Tràng nhận lỗi', 'Tràng chỉ vào mình', mt='tối', am='')),
  dict(say='Tôi chỉ đếm cái làm ra, mà quên đếm cái làm được việc.', b3=dict(N57), c3=goc.thap(3.4, .2),
       cast=[C('toi', (3.4, .2), tay='chi', expr='normal', act=[[1, 'gat']])], kb=K('góc thấp Tràng chỉ lên bảng', 'Tràng ngẩng nhìn bảng', mt='tối', am='')),
  dict(say='Từ mai, mỗi thúng gạo phải qua tay thị sàng thử, mới được ghi vạch.', b3=dict(N57), c3=goc.can(1.8, -.2, lech=-.5, l=36),
       cast=[C('thi', (1.8, -.2), pose='ngoi', expr='happy', act=[[0, 'gat']])], kb=K('cận thị nhận việc', 'thị gật', mt='tối', am='')),
  dict(say='Mỗi lưỡi cuốc, bác Thọ gõ thử. Tiếng kêu trong thì ghi, tiếng rè thì rèn lại.', b3=dict(N57), c3=goc.can(5.2, -.4, lech=.5, l=36),
       cast=[C('tho', (5.2, -.4), pose='ngoi', face=-1, expr='surprised', act=[[1, 'gat']])], kb=K('cận bác Thọ nghe', 'bác gật gù', mt='tối', am='keng khẽ')),
  dict(say='Hàng hỏng thì làm lại, không tính công, nhưng cũng không ai bị phạt.', b3=dict(N57), c3=goc.nghieng(4.9, .0, ben=1, xa=3.8),
       cast=[C('toi', (3.4, .2), expr='happy'), C('lu', (6.6, .0), pose='ngoi', face=-1, expr='surprised')], kb=K('Tràng nói với Lù', 'Lù ngẩng lên', 'Lù', 'tối', '')),
  dict(say='Bác Thọ gật gù, bảo thế thì mới ra cái nghề của thợ.', b3=dict(N57), c3=goc.trung(5.9, -.2, lech=.9, xa=4.2),
       cast=[C('tho', (5.2, -.4), pose='ngoi', face=-1, expr='happy', act=[[0, 'gat']]), C('lu', (6.6, .0), pose='ngoi', face=-1, expr='happy')], kb=K('bác Thọ đồng ý, Lù bên cạnh', 'bác vỗ vai Lù', 'Lù', 'tối', '')),
  dict(say='Lù xin rèn lại lưỡi cuốc nứt cho ông lão, ngay trong đêm.', b3=dict(LIT, cuoc_nut=1, cong=1), c3=goc.trung(-1.9, 3.4, lech=1.6, xa=4.0),
       cast=[C('lu', DL, do='bua', expr='happy', act=[[0, 'dap'], [1, 'dap']])], kb=K('Lù rèn lại cuốc bên lò đêm', 'tia lửa', mt='đêm', am='búa đêm')),
 ],
 [
  dict(say='Ngày năm mươi tám, vạch trên phên thưa hơn hôm trước.', b3=dict(D56), c3=BANG(xa=2.5, cao=.4, l=36, dx=-.1),
       cast=[], kb=K('đặc tả bảng công thưa vạch', 'vạch đều', mt='ngày 58', am='')),
  dict(say='Nhưng không có thúng gạo nào bị trả lại.', b3=dict(D56), c3=goc.can(-.95, .65, lech=.5),
       cast=[C('thi', L1, expr='happy', act=[[0, 'gat']])], kb=K('cận thị bên bàn', 'thị mỉm cười', mt='ngày', am='')),
  dict(say='Thị sàng gạo, nhặt từng hạt thóc sót. Gạo trắng, hạt nào ra hạt nấy.', b3=dict(D56), c3=goc.trung(-.3, .7, lech=-.8, xa=4.2),
       cast=[C('thi', L1, expr='normal', act=[[0, 'dap'], [1, 'dap']]), C('bm', (.5, .1), face=-1, do='thung', expr='happy')], kb=K('thị sàng gạo, mẹ bé Tí bưng thúng', 'gạo trắng', 'mẹ bé Tí', 'ngày', 'tiếng sàng')),
  dict(say='Bác Thọ gõ thử lưỡi cuốc Lù rèn lại. Tiếng kêu ngân lên, trong vắt.', b3=dict(D56), c3=goc.trung(-1.9, 3.4, lech=1.8, xa=4.4),
       cast=[C('tho', DE, do='bua', expr='happy', act=[[0, 'dap']]), C('lu', DL, face=-1, expr='happy')], kb=K('bác Thọ gõ thử cuốc, Lù hồi hộp', 'bác gật', 'Lù', 'ngày', 'keng ngân')),
  dict(say='Ông lão cầm lưỡi cuốc mới, cười móm mém, bảo cuốc này dùng đến đời cháu.', b3=dict(D56), c3=goc.can(1.2, -.4, lech=.5),
       cast=[C('ong', (1.2, -.4), face=-1, expr='happy', act=[[0, 'gat']])], kb=K('cận ông lão cười', 'ông giơ cuốc', mt='ngày', am='')),
  dict(say='Khoát đứng trước phên, đếm vạch của mình. Ít hơn hôm qua, nhưng mặt anh tươi hẳn.', b3=dict(D56), c3=goc.can(4.0, .3, lech=.5),
       cast=[C('kt', (4.0, .3), face=-1, tay='chi', expr='happy', act=[[1, 'gat']])], kb=K('cận Khoát đếm vạch', 'Khoát cười', mt='trưa 58', am='')),
  dict(say='Khoát học xay rất nhanh. Chiều ấy, anh tự chỉnh được cái chày bị lệch.', b3=dict(D56), c3=goc.trung(1.6, .2, lech=-.8, xa=4.4),
       cast=[C('kt', (1.6, .2), expr='happy', act=[[0, 'dap'], [1, 'gat']])], kb=K('Khoát chỉnh máy', 'anh cười', mt='chiều 58', am='')),
 ],
 [
  dict(say='Tối ngày năm mươi tám, tôi và thị ngồi tính sổ dưới đèn.', b3=dict(N58), c3=goc.trung(.6, .6, lech=-.8, xa=4.4),
       cast=[C('thi', L1, pose='ngoi', do='so', expr='normal', act=[[0, 'dap']]), C('toi', R1, pose='ngoi', face=-1, expr='normal')], kb=K('Tràng và thị tính sổ bên bàn', 'thị ghi', 'thị', 'tối 58, quầng vàng', 'lạch cạch bàn tính')),
  dict(say='Tiền công xay, tiền sửa nông cụ, trừ sắt, trừ than, trừ dây mây.', b3=dict(N58), c3=goc.can(-.95, .65, lech=-.9),
       cast=[C('thi', L1, pose='ngoi', do='so', expr='normal', act=[[0, 'dap'], [1, 'dap']])], kb=K('cận thị cộng trừ', 'thị đếm ngón tay', mt='tối', am='')),
  dict(say='Phần còn lại, tôi chia làm ba.', b3=dict(N58), c3=goc.can(2.3, .7, lech=1.0),
       cast=[C('toi', R1, pose='ngoi', face=-1, tay='chi', expr='normal', act=[[0, 'gat']])], kb=K('cận Tràng giơ ba ngón', 'Tràng nói', mt='tối', am='')),
  dict(say='Một phần để dành mua sắt, sửa máy, phòng khi guồng hỏng.', b3=dict(N58), c3=goc.dac_ta(6.0, 4.75, 1.0, 1.7, .5, 36),
       cast=[], kb=K('đặc tả hộp máy phát ở guồng trong đêm', 'máy quay', mt='đêm', am='vù vù')),
  dict(say='Một phần cất vào thúng chung có nắp, để dành cho mùa giáp hạt.', b3=dict(N58), c3=goc.nghieng(.6, .6, ben=-1, xa=3.6),
       cast=[C('thi', L1, pose='ngoi', expr='happy', act=[[0, 'gat']]), C('toi', R1, pose='ngoi', face=-1, expr='normal')], kb=K('thị gật, Tràng nói', 'hai người nhìn nhau', 'Tràng', 'tối', '')),
  dict(say='Một phần chia cho người làm, theo đúng số vạch trên phên.', b3=dict(N58), c3=BANG(xa=2.8, cao=.2, l=34),
       cast=[], kb=K('đặc tả bảng công dưới ánh đèn', 'vạch than', mt='tối', am='')),
  dict(say='Thị hỏi phần nhà mình lấy thế nào. Tôi bảo, cũng theo vạch như mọi người.', b3=dict(N58), c3=goc.can(2.3, .7, lech=-.3, xa=2.3, l=40),
       cast=[C('toi', R1, pose='ngoi', face=-1, expr='happy', act=[[1, 'gat']])], kb=K('cận Tràng trả lời', 'Tràng cười', mt='tối', am='')),
  dict(say='Thị nhìn tôi một lúc lâu, rồi khẽ gật đầu, mắt sáng lên dưới ngọn đèn chai.', b3=dict(N58), c3=goc.can(-.95, .65, lech=1.0, xa=2.3, l=40),
       cast=[C('thi', L1, pose='ngoi', expr='happy', act=[[0, 'gat']])], kb=K('cận thị gật đầu', 'thị mỉm cười', mt='tối', am='nhạc ấm')),
 ],
 [
  dict(say='Sáng ngày năm mươi chín, sáu thúng thóc xếp hàng giữa xóm ngụ cư.', b3=dict(XC), c3=goc.toan(XO, 1.0, xa=10, cao=3.2, lech=-2.0, day=3),
       cast=[C('thi', X(-1.4, .9), expr='happy', tag=False), C('me', X(.2, 1.0), expr='happy', tag=False), C('kt', X(2.2, .6), expr='surprised', tag=False),
             C('tho', X(4.4, .8), expr='happy', tag=False), C('lu', X(-3.6, .7), expr='happy', tag=False)],
       kb=K('toàn cảnh xóm, sáu thúng thóc trước hiên', 'mọi người đứng quanh', 'thị, bà cụ Tứ, Khoát, bác Thọ, Lù', 'sáng ngày 59', 'gà gáy')),
  dict(say='Thị đọc từng dấu khắc. Mẹ tôi cầm đấu, đong thóc cho từng người.', b3=dict(XC), c3=goc.trung(XO - .6, 1.0, lech=-.8, xa=4.2),
       cast=[C('thi', X(-1.4, .9), tay='chi', expr='normal', act=[[0, 'gat']]), C('me', X(.2, 1.0), face=-1, expr='happy', act=[[1, 'dap']])], kb=K('thị đọc dấu, bà cụ Tứ đong thóc', 'thóc rơi vào thúng', 'bà cụ Tứ', 'sáng', 'thóc rào rào')),
  dict(say='Khoát nhận phần đầu tiên. Anh ôm thúng thóc, mãi không nói được câu nào.', b3=dict(XC), c3=goc.can(XO + 2.2, .6, lech=.5),
       cast=[C('kt', X(2.2, .6), do='thung', expr='surprised')], kb=K('cận Khoát ôm thúng thóc', 'Khoát rưng rưng', mt='sáng', am='nhạc ấm')),
  dict(say='Ba ngày làm ở đây, anh được bằng mười ngày đi gặt thuê.', b3=dict(XC), c3=goc.thap(XO + 2.2, .6),
       cast=[C('kt', X(2.2, .6), do='thung', expr='happy', act=[[1, 'nhay']])], kb=K('góc thấp Khoát cười', 'Khoát nhún nhảy', mt='sáng', am='')),
  dict(say='Lù nhận phần, ôm thúng thóc chạy một vòng quanh xóm như đứa trẻ.', b3=dict(XC), c3=goc.lia(XO - 3.6, XO - 7.0, y=.7, xa=5.0),
       cast=[C('lu', X(-3.6, .7), wto=X(-7.4, .6), mv=.5, run=1, do='thung', expr='happy')], kb=K('Lù chạy ôm thúng, máy lia theo', 'Lù cười to', mt='sáng', am='tiếng cười')),
  dict(say='Phần thóc chung, thị đổ vào cái thúng lớn có nắp, để riêng một chỗ cho mùa giáp hạt.', b3=dict(XC), c3=goc.dac_ta(XO - 3.6, 2.2, .45, 1.8, .7, 36),
       cast=[], kb=K('đặc tả thúng chung có nắp dưới hiên', 'nắp đậy lại', mt='sáng', am='')),
  dict(say='Bác Thọ được nhiều vạch nhất. Bác cười, bảo lần đầu thấy công mình được đếm cho đúng.', b3=dict(XC), c3=goc.can(XO + 4.4, .8, lech=-.5),
       cast=[C('tho', X(4.4, .8), face=-1, expr='happy', act=[[0, 'gat']])], kb=K('cận bác Thọ cười', 'bác vuốt râu', mt='sáng', am='')),
  dict(say='Lù hỏi tôi, anh làm ra cái máy, sao không lấy phần nhiều hơn.', b3=dict(XC), c3=goc.nghieng(XO - 2.6, .8, ben=-1, xa=3.6),
       cast=[C('lu', X(-3.4, .8), do='thung', expr='surprised', act=[[0, 'gat']]), C('toi', X(-1.9, .9), face=-1, expr='normal')], kb=K('Lù hỏi Tràng', 'Tràng quay sang', 'Tràng', 'sáng', '')),
  dict(say='Tôi bảo, máy không tự quay. Không có người làm, cái máy chỉ là đống gỗ.', b3=dict(XC), c3=goc.can(XO - 1.9, .9, lech=.5),
       cast=[C('toi', X(-1.9, .9), face=-1, expr='happy', act=[[0, 'lac'], [1, 'gat']])], kb=K('cận Tràng trả lời', 'Tràng mỉm cười', mt='sáng', am='')),
  dict(say='Mẹ tôi đứng nhìn hàng thúng thóc, lấy vạt áo lau khoé mắt.', b3=dict(XC), c3=goc.can(XO + .2, 1.0, lech=-.5),
       cast=[C('me', X(.2, 1.0), expr='sad')], kb=K('cận bà cụ Tứ lau mắt', 'bà rưng rưng', mt='sáng', am='nhạc ấm')),
  dict(say='Mẹ bảo, năm đói này, lần đầu mẹ thấy người nghèo được chia thóc, chứ không phải đi xin.', b3=dict(XC), c3=goc.nghieng(XO - .6, 1.0, ben=1, xa=3.6),
       cast=[C('thi', X(-1.4, .9), expr='happy'), C('me', X(.2, 1.0), face=-1, expr='happy', act=[[0, 'gat']])], kb=K('bà cụ Tứ nói, thị bên cạnh', 'thị nắm tay bà', 'thị', 'sáng', '')),
 ],
 [
  dict(say='Trưa ấy Khoát về làng bên. Chiều đã thấy hơn chục người theo anh lội qua bãi bồi.', b3=dict(D56), c3=goc.lia(6.6, 3.8, y=-.8, xa=5.2),
       cast=[C('kt', (7.0, -.8), wto=(4.2, -.8), mv=.8, expr='happy'), C('tb', (8.4, -.4), wto=(5.6, -.4), mv=.8, expr='normal', tag=False),
             C('d1', (9.8, -.9), wto=(7.0, -.9), mv=.8, expr='normal', tag=False)], kb=K('Khoát dẫn người làng bên đến, máy lia theo', 'họ dừng trước bảng công', 'trai làng bên, dân làng', 'chiều 59', 'bước chân lội nước')),
  dict(say='Nhưng cũng chiều ấy, mẹ bé Tí gánh rổ đan đêm ra chợ huyện, rồi lại gánh nguyên về.', b3=dict(XD), c3=goc.lia(XO + 4.4, XO + 1.6, y=.8, xa=5.0),
       cast=[C('bm', X(4.8, .8), wto=X(1.6, .8), mv=.9, do='ganh', expr='sad')], kb=K('mẹ bé Tí gánh rổ về, máy lia theo', 'chị đặt gánh xuống', mt='chiều', am='bước chân nặng')),
  dict(say='Chị bảo, lái buôn chỉ trả nửa giá. Họ nói đấy là lệnh của nhà ông Chánh.', b3=dict(XD), c3=goc.can(XO + 1.6, .8, lech=.5),
       cast=[C('bm', X(1.6, .8), face=-1, expr='sad', act=[[0, 'lac']])], kb=K('cận mẹ bé Tí kể', 'chị lắc đầu', mt='chiều', am='nhạc căng')),
  dict(say='Bà hàng nước cũng kể, gạo xóm mình mang ra chợ đều bị ép giá như thế.', b3=dict(XD), c3=goc.can(XO + 5.0, .9, lech=-.4),
       cast=[C('bh', X(5.0, .9), face=-1, expr='angry', act=[[0, 'lac']])], kb=K('cận bà hàng nước kể', 'bà chép miệng', mt='chiều', am='')),
  dict(say='Tôi nhìn hai gánh rổ còn thơm mùi tre mới, và hiểu ra một điều.', b3=dict(XD), c3=goc.trung(XO - .2, .8, lech=-.9, xa=4.2),
       cast=[C('toi', X(-.6, .8), expr='normal'), C('bm', X(1.6, .8), face=-1, do='ganh', expr='sad', tag=False)], kb=K('Tràng nhìn gánh rổ', 'Tràng trầm ngâm', 'mẹ bé Tí', 'hoàng hôn', 'nhạc trầm')),
  dict(say='Người làm ra đã được chia công bằng. Giờ họ cần một cái chợ của chính mình.', b3=dict(XD), c3=goc.can(XO - .6, .8, lech=-1.2, xa=2.4, l=34),
       cast=[C('toi', X(-.6, .8), expr='happy', act=[[0, 'gat']])], kb=K('cận Tràng quả quyết', 'Tràng ngẩng lên', mt='hoàng hôn', am='nhạc bật, CÒN TIẾP')),
 ],
]

KIEM = ['Nối móc câu tập 24: trưa 56 trai làng bên (Khoát đứng đầu) xin vào xưởng làm thuê; Tràng không muốn ai phải làm thuê nữa.',
        'Giữ dữ kiện cũ: chai treo giữa xà, máy phát trong hộp gỗ khoá ở guồng, bánh gỗ to, chuông ống tre, phên chỉ còn guồng xay thóc, chõng đồ làng góp, 3 nhà trong xóm có đèn.',
        'Kinh tế hợp lý: trả công theo sản phẩm (vạch than trên bảng công, thẻ tre khắc dấu cho người không biết chữ), thất bại vì chạy theo số (gạo vỡ, cuốc nứt) → kiểm chất lượng trước khi ghi vạch (sàng thử, gõ nghe tiếng); lãi chia ba: quỹ sửa máy, kho phòng đói, chia theo công.',
        'Chi tiết nguyên tác: Tràng vốn kéo xe thóc thuê, bà cụ Tứ, thị (Vợ nhặt – Kim Lân, SGK Ngữ văn 12). Nhân vật hư cấu: Chánh Hợi (chỉ nhắc), bác Thọ, Lù, Khoát, bà hàng bánh đúc, ông lão, bà hàng nước. Không bạo lực.',
        'Kiểu hình 2.5D: thêm vật 3D lang1945.cong_chia (bảng công + vạch thêm, 6 thúng thóc + thúng chung ở xóm, lưỡi cuốc nứt trên đe, nong gạo vỡ).',
        'Móc câu tập 26 «Chợ của người nghèo»: lái buôn ép nửa giá theo lệnh nhà Chánh Hợi; Tràng: người làm ra cần một cái chợ của chính mình.']
SO = ('Ngày 56–59. Trưa 56: Khoát (trai làng bên đứng đầu, cast kt) kể nhà Chánh Hợi thuê gặt 2 bát gạo hẩm/ngày; Tràng không trả công theo ngày – ai làm ra bao nhiêu hưởng bấy nhiêu, lãi chia cuối tuần. '
      'Chiều 56: bác Thọ nghi ngờ; dựng BẢNG CÔNG (phên tre trước lán, bên phải): thị kẻ hàng, thẻ tre khắc dấu đầu hàng, 1 thúng xay / 1 lưỡi cuốc = 1 vạch, 5 vạch gạch chéo. '
      'Ngày 57: chạy theo vạch → bà hàng bánh đúc trả nửa thúng gạo vỡ lẫn thóc, ông lão trả lưỡi cuốc nứt (Lù rèn vội). Tối 57: luật mới – thị sàng thử từng thúng, bác Thọ gõ thử từng lưỡi cuốc rồi mới ghi vạch; hỏng làm lại không tính công, không phạt; Lù rèn lại cuốc trong đêm. '
      'Ngày 58: vạch thưa hơn, không thúng nào bị trả; ông lão khen cuốc mới; Khoát tự chỉnh chày lệch. Tối 58: tính sổ, lãi chia ba – quỹ mua sắt/sửa máy, thúng chung có nắp cho mùa giáp hạt, chia theo vạch (nhà Tràng cũng theo vạch). '
      'Sáng 59: chia thóc ở xóm (6 thúng); Khoát 3 ngày = 10 ngày gặt thuê; bác Thọ nhiều vạch nhất; bà cụ Tứ: lần đầu thấy người nghèo được chia thóc. '
      'Chiều 59: hơn chục người làng bên theo Khoát đến; lái buôn chợ huyện chỉ trả nửa giá rổ của mẹ bé Tí theo lệnh nhà Chánh Hợi, gạo xóm cũng bị ép. Móc: cần một cái chợ của chính mình (tập 26).')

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
          thumb=dict(text='Không còn làm thuê', hl='làm thuê', sub='Xuyên không – Vợ nhặt', badge=f'TẬP {N}'),
          b3d=dict(set='xuong', ban_thu=1, den_tre=1, gop=1, pha=1, xom=1, cong=1, lens_mul=1.0 if LAND else 1.25))
os.makedirs(OUT, exist_ok=True)
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w', encoding='utf-8'), ensure_ascii=False)
if __name__ == '__main__':
    for i, s in enumerate(S):
        for q in re.split(r'(?<=[.?!…])\s+', s['say']):
            if len(q.split()) > 20: print('CÂU DÀI', i, q)
        if i and S[i - 1]['c3'] == s['c3']: print('TRÙNG GÓC', i)
    print(len(S), 'cảnh', sum(len(s['say'].split()) for s in S), 'từ')
