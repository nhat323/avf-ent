"""LIÊN THIÊN 2.5D – Vợ nhặt, Tập 26 «Chợ của người nghèo» (25/12/2026 lượt 00:23). Ý 22 trong dàn ý của chủ: khu chợ trao đổi, giảm trung gian, người làm ra bán được giá.
Toàn bộ phóng tác. Bối cảnh 3D 'xuong' + ban_thu + den_tre + gop + pha + xom + cong + BỐI CẢNH MỚI lang1945.cho_ngheo (chợ bãi bồi ở x≈-60: lều tre, mẹt hàng, cột đấu chung, chồng rổ, cây gạo, bến đò).
Nối tập 25: chiều 59 lái buôn ép nửa giá rổ của mẹ bé Tí theo lệnh nhà Chánh Hợi; người làm ra cần cái chợ của chính mình.
Thất bại/sửa: phiên đầu vắng (gia nhân Chánh Hợi dọa người làng bên lĩnh canh) + cãi nhau vì đấu to nhỏ → ống bương đấu chung khắc vạch treo cột giữa chợ, thẻ tre giá đổi, ông mõ/ông lão đi từng nhà.
Móc câu tập 27 «Một đồng vốn, mười người làm»: lái buôn đặt 200 rổ cho chợ tỉnh, xóm không nhà nào đủ vốn mua tre.
python3 xk_vo_nhat_t26_3d.py <thu_muc> [landscape] -> spec.json
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'b3d'))
import goc
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
LAND = len(sys.argv) > 2 and sys.argv[2] == 'landscape'
N = 26
# CAST chép nguyên từ tập 25 (_khung_tap + lu/tho/mo/bh/bn/d1–d3/tb/kt) + 'lb' (LÁI BUÔN, mới)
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
NAMES = NAMES + ['Thọ', 'Khoát']
TENTAP = 'Chợ của người nghèo'
C = lambda c, w, **k: dict(c=c, w=list(w), **k)
K = lambda hd, kt, nvp='không', mt='theo nền', am='': dict(hd=hd, kt=kt, nvp=nvp, mt=mt, am=am)
TB = (.6, .9)                    # bàn thử
L1, R1 = (-.95, .65), (2.3, .7)
CT = [-.1, 4.6, 1.85]            # sợi tre trong chai treo giữa lán
XO = 60                          # góc xóm (lang1945.xom_dien)
X = lambda x, y: (XO + x, y)
CX = -60                         # góc chợ bãi bồi (lang1945.cho_ngheo)
M = lambda x, y: (CX + x, y)
LIT = dict(dem=1, dem_exp=-.6, dem_op=.2, am=.12, chai_treo=1, day_dien=1, may_guong=1, hop_may=1, quay_guong=1, den=CT, den_r=.9, gop=1, phen_xoa=1, chuong=1)
N59 = dict(LIT, cong=1, cong_them=1)                                                                      # tối 59/61 lán sáng đèn
CT0 = dict()                                                                                               # bãi bồi trống
CL = dict(cho_leu=1)                                                                                       # đã dựng lều
CV = dict(cho_leu=1, cho_vang=1, cho_ro=1)                                                                 # phiên đầu vắng
CF = dict(cho_leu=1, cho_hang=1, cho_dau=1, cho_ro=1)                                                      # phiên hai đông, có cột đấu chung
DAU = lambda xa=2.3, cao=.3, l=38: goc.dac_ta(CX, 1.95, 1.3, xa, cao, l)
DE = (-2.75, 3.55); DL = (-1.0, 3.6)
TEN = ['Hai gánh rổ ế (lán, tối 59)', 'Khoảng bãi bồi (sáng 60)', 'Dựng chợ (ngày 60)', 'Phiên chợ đầu tiên (sáng 61)',
       'Cái đấu ai đúng (trưa 61)', 'Ống bương khắc vạch (tối 61)', 'Phiên thứ hai (sáng 63)', 'Hai trăm cái rổ (chiều 63)']
P = [
 [
  dict(say='Tôi là người xuyên không vào thân anh Tràng.', b3=dict(N59), c3=goc.toan(1.0, .6, xa=9.0, cao=3.0, lech=-2.0, day=3),
       cast=[C('toi', (2.4, .3), expr='normal', tag=False), C('bm', (.2, -.2), pose='ngoi', do='ro', expr='sad', tag=False), C('bh', (4.6, -.3), pose='ngoi', expr='normal', tag=False)],
       kb=K('toàn cảnh lán sáng đèn, mẹ bé Tí ngồi bên gánh rổ', 'Tràng đứng nhìn', 'mẹ bé Tí, bà hàng nước', 'tối ngày 59, quầng vàng', 'dế kêu')),
  dict(say='Tập trước, xưởng đã chia thóc theo công, nhưng lái buôn lại ép nửa giá rổ của xóm.', b3=dict(N59), c3=goc.trung(2.4, .3, lech=.9, xa=4.4),
       cast=[C('toi', (2.4, .3), face=-1, expr='normal', act=[[1, 'gat']])], kb=K('Tràng trong lán đêm', 'Tràng quay sang', mt='tối', am='nhạc mở')),
  dict(say='Tối ấy, mẹ bé Tí ngồi dưới đèn chai, xếp lại hai gánh rổ ế.', b3=dict(N59), c3=goc.can(.2, -.2, lech=-.9, l=36),
       cast=[C('bm', (.2, -.2), pose='ngoi', do='ro', expr='sad', act=[[0, 'dap']])], kb=K('cận mẹ bé Tí xếp rổ', 'chị thở dài', mt='tối', am='')),
  dict(say='Chị bảo, đan một cái rổ mất nửa đêm, bán ra chẳng đủ một bơ gạo.', b3=dict(N59), c3=goc.can(.2, -.2, lech=.8, xa=2.3, l=40),
       cast=[C('bm', (.2, -.2), pose='ngoi', do='ro', expr='sad', act=[[0, 'lac']])], kb=K('cận mẹ bé Tí kể', 'chị lắc đầu', mt='tối', am='')),
  dict(say='Bà hàng nước thêm, lái buôn mua rẻ ở đây, mang lên tỉnh bán gấp ba.', b3=dict(N59), c3=goc.can(4.6, -.3, lech=.6, l=36),
       cast=[C('bh', (4.6, -.3), pose='ngoi', face=-1, expr='angry', act=[[0, 'lac']])], kb=K('cận bà hàng nước', 'bà chép miệng', mt='tối', am='')),
  dict(say='Tôi hỏi, sao mình không tự bán. Chị lắc đầu, chợ huyện là chợ của nhà ông Chánh.', b3=dict(N59), c3=goc.nghieng(1.3, .0, ben=-1, xa=3.8),
       cast=[C('bm', (.2, -.2), pose='ngoi', expr='sad', act=[[1, 'lac']]), C('toi', (2.4, .3), face=-1, expr='normal', act=[[0, 'gat']])], kb=K('Tràng hỏi, mẹ bé Tí trả lời', 'chị lắc đầu', 'mẹ bé Tí', 'tối', '')),
  dict(say='Ai bày hàng ở đó cũng phải nộp tiền chỗ cho người nhà Chánh Hợi.', b3=dict(N59), c3=goc.trung(4.6, -.3, lech=-.9, xa=4.2),
       cast=[C('bh', (4.6, -.3), pose='ngoi', face=-1, expr='sad', act=[[0, 'lac']])], kb=K('bà hàng nước ngồi kể', 'bà cúi xuống', mt='tối', am='nhạc trầm')),
  dict(say='Tôi nghĩ một lúc, rồi bảo: vậy mình dựng một cái chợ khác, ngay trên bãi bồi này.', b3=dict(N59), c3=goc.thap(2.4, .3),
       cast=[C('toi', (2.4, .3), tay='chi', expr='happy', act=[[1, 'vay']])], kb=K('góc thấp Tràng quyết', 'Tràng giơ tay', mt='tối', am='nhạc bật')),
  dict(say='Bãi bồi là đất công. Ai làm ra cái gì cũng được mang đến bán, không ai thu tiền chỗ.', b3=dict(N59), c3=goc.can(2.4, .3, lech=-1.0, xa=2.4),
       cast=[C('toi', (2.4, .3), expr='happy', act=[[0, 'gat']])], kb=K('cận Tràng giải thích', 'Tràng gật', mt='tối', am='')),
 ],
 [
  dict(say='Sáng ngày sáu mươi, tôi dẫn mọi người ra khoảng bãi bồi cạnh bến gốc gạo.', b3=dict(CT0), c3=goc.toan(CX, 1.0, xa=10, cao=3.2, lech=-2.0, day=3),
       cast=[C('toi', M(-1.2, .6), expr='normal', tag=False), C('thi', M(-2.8, .9), expr='normal', tag=False), C('ong', M(.6, .9), expr='normal', tag=False),
             C('ld', M(3.6, .5), face=-1, expr='happy', tag=False), C('mo', M(-4.6, .7), expr='normal', tag=False)],
       kb=K('toàn cảnh bãi bồi trống, cây gạo, bến đò', 'mọi người đứng nhìn quanh', 'thị, ông lão, ông lái đò, ông mõ', 'sáng ngày 60', 'sóng vỗ bến')),
  dict(say='Chỗ này đò làng bên cập bến hằng ngày, người qua lại đông nhất vùng.', b3=dict(CT0), c3=goc.lia(CX - 1.2, CX + 3.0, y=.6, xa=5.2),
       cast=[C('toi', M(-1.2, .6), wto=M(2.2, .5), mv=.6, tay='chi', expr='normal')], kb=K('Tràng đi về phía bến, máy lia theo', 'Tràng chỉ ra bến', mt='sáng', am='bước chân')),
  dict(say='Ông lái đò gật gù, bảo sáng nào đò ông cũng chở cả chục người đi chợ huyện.', b3=dict(CT0), c3=goc.can(CX + 3.6, .5, lech=.5),
       cast=[C('ld', M(3.6, .5), face=-1, expr='happy', act=[[0, 'gat']])], kb=K('cận ông lái đò', 'ông gật gù', mt='sáng', am='')),
  dict(say='Ông lão lo lắng hỏi, chợ mới thì lấy đâu ra người mua.', b3=dict(CT0), c3=goc.can(CX + .6, .9, lech=-.5),
       cast=[C('ong', M(.6, .9), expr='sad', act=[[0, 'lac']])], kb=K('cận ông lão lo', 'ông lắc đầu', mt='sáng', am='')),
  dict(say='Tôi bảo, người bán ở xóm này cũng là người mua ở xóm kia.', b3=dict(CT0), c3=goc.nghieng(CX + 1.4, .7, ben=1, xa=3.6),
       cast=[C('ong', M(.6, .9), expr='surprised'), C('toi', M(2.2, .5), face=-1, expr='happy', act=[[0, 'gat']])], kb=K('Tràng giảng, ông lão nghe', 'ông ngẫm', 'ông lão', 'sáng', '')),
  dict(say='Nhà này có rổ, cần gạo. Nhà kia có gạo, cần rổ. Chỉ thiếu một chỗ gặp nhau.', b3=dict(CT0), c3=goc.can(CX + 2.2, .5, lech=.6),
       cast=[C('toi', M(2.2, .5), face=-1, tay='chi', expr='happy', act=[[1, 'gat']])], kb=K('cận Tràng', 'Tràng xoè hai tay', mt='sáng', am='')),
  dict(say='Ông mõ vỗ đùi, hứa mai sẽ gõ mõ rao khắp hai làng.', b3=dict(CT0), c3=goc.can(CX - 4.6, .7, lech=-.5),
       cast=[C('mo', M(-4.6, .7), expr='happy', act=[[0, 'gat']])], kb=K('cận ông mõ hứa', 'ông cười', mt='sáng', am='tiếng mõ')),
  dict(say='Thị hỏi, họp chợ ngày nào. Tôi bảo, phiên đầu là sáng ngày sáu mươi mốt.', b3=dict(CT0), c3=goc.trung(CX - 2.0, .8, lech=-.8, xa=4.4),
       cast=[C('thi', M(-2.8, .9), expr='normal', act=[[0, 'gat']]), C('toi', M(-1.2, .6), face=-1, expr='happy')], kb=K('thị hỏi, Tràng đáp', 'hai người nhìn ra bãi', 'Tràng', 'sáng', '')),
 ],
 [
  dict(say='Cả ngày hôm ấy, xưởng không xay thóc mà chẻ tre dựng lều.', b3=dict(CL), c3=goc.toan(CX, 1.0, xa=10, cao=3.2, lech=2.0, day=3),
       cast=[C('lu', M(-4.0, .6), do='bua', expr='happy', act=[[0, 'dap'], [1, 'dap']], tag=False), C('kt', M(-1.0, .5), expr='happy', act=[[0, 'dap']], tag=False),
             C('tho', M(2.0, .6), expr='happy', act=[[1, 'dap']], tag=False), C('toi', M(4.8, .4), expr='normal', tag=False)],
       kb=K('toàn cảnh chợ đang dựng, lều tre đã lên', 'ai cũng làm', 'Lù, Khoát, bác Thọ', 'ngày 60', 'vồ gõ cột')),
  dict(say='Lù và Khoát chôn cột, bác Thọ buộc lạt, mái lợp bằng lá cọ.', b3=dict(CL), c3=goc.trung(CX - 2.5, .6, lech=-.8, xa=4.4),
       cast=[C('lu', M(-4.0, .6), do='bua', expr='happy', act=[[0, 'dap'], [1, 'dap']]), C('kt', M(-1.0, .5), face=-1, expr='happy', act=[[1, 'dap']])], kb=K('Lù và Khoát chôn cột', 'cột đứng vững', 'Khoát', 'ngày', 'tiếng vồ')),
  dict(say='Bốn cái lều tre mọc lên bên gốc gạo già, mỗi lều kê một chõng tre.', b3=dict(CL), c3=goc.trung(CX - 1.5, 2.2, lech=-1.4, xa=6.4, l=28),
       cast=[], kb=K('bốn lều tre dưới gốc gạo', 'lá cọ xào xạc', mt='ngày', am='gió')),
  dict(say='Mẹ tôi ngồi xuống chõng đầu tiên, vỗ tay lên mặt tre, bảo chắc như giường nhà mình.', b3=dict(CL), c3=goc.can(CX - 4.5, 1.1, lech=.6),
       cast=[C('me', M(-4.5, 1.1), pose='ngoi', expr='happy', act=[[0, 'gat']])], kb=K('cận bà cụ Tứ ngồi chõng', 'bà cười', mt='ngày', am='')),
  dict(say='Thị hỏi, nếu người ta đến mà không có tiền thì sao.', b3=dict(CL), c3=goc.can(CX + 1.5, .7, lech=-.5),
       cast=[C('thi', M(1.5, .7), expr='surprised', act=[[0, 'gat']])], kb=K('cận thị hỏi', 'thị nghiêng đầu', mt='ngày', am='')),
  dict(say='Tôi bảo, không có tiền thì đổi hàng. Rổ đổi gạo, khoai đổi muối.', b3=dict(CL), c3=goc.nghieng(CX + 2.3, .6, ben=1, xa=3.6),
       cast=[C('thi', M(1.5, .7), expr='normal'), C('toi', M(3.0, .5), face=-1, tay='chi', expr='happy', act=[[0, 'gat']])], kb=K('Tràng giải thích, thị nghe', 'thị gật', 'thị', 'ngày', '')),
  dict(say='Năm đói, đồng tiền chẳng mua được bao nhiêu, nhưng một bơ gạo vẫn là một bơ gạo.', b3=dict(CL), c3=goc.thap(CX + 3.0, .5),
       cast=[C('toi', M(3.0, .5), face=-1, expr='normal', act=[[1, 'gat']])], kb=K('góc thấp Tràng', 'Tràng nhìn ra sông', mt='chiều 60', am='nhạc ấm')),
 ],
 [
  dict(say='Sáng ngày sáu mươi mốt, phiên chợ đầu tiên họp bên gốc gạo.', b3=dict(CV), c3=goc.toan(CX, 1.0, xa=10, cao=3.2, lech=-2.0, day=3),
       cast=[C('me', M(-4.5, 1.1), pose='ngoi', expr='normal', tag=False), C('bh', M(-1.5, .9), expr='normal', tag=False), C('thi', M(1.5, .8), expr='normal', tag=False),
             C('bm', M(3.7, .8), pose='ngoi', expr='normal', tag=False)],
       kb=K('toàn cảnh phiên chợ đầu, hàng thưa', 'người bán chờ khách', 'bà cụ Tứ, bà hàng nước, thị, mẹ bé Tí', 'sáng ngày 61', 'gà gáy xa')),
  dict(say='Mẹ bé Tí bày rổ, bà hàng nước đặt ấm chè, thị bày mẹt đậu phụ.', b3=dict(CV), c3=goc.trung(CX + 1.1, .8, lech=.9, xa=4.6),
       cast=[C('thi', M(.3, .8), expr='happy', act=[[0, 'dap']]), C('bm', M(2.2, .8), face=-1, do='ro', expr='happy', act=[[1, 'dap']])], kb=K('thị và mẹ bé Tí bày hàng', 'hai người cười', 'mẹ bé Tí', 'sáng', '')),
  dict(say='Nhưng đến trưa, cả chợ chỉ lèo tèo mươi người.', b3=dict(CV), c3=goc.lia(CX - 4.5, CX + 1.5, y=.6, xa=5.0),
       cast=[], kb=K('lia qua các lều vắng', 'mẹt hàng còn nguyên', mt='trưa 61', am='gió, nhạc hụt')),
  dict(say='Đò làng bên cập bến, người ta nhìn sang, rồi lại đi thẳng lên đường chợ huyện.', b3=dict(CV), c3=goc.lia(CX + 4.0, CX + 8.0, y=.2, xa=5.2),
       cast=[C('d1', M(4.2, .2), wto=M(8.6, .2), mv=.6, expr='scared'), C('tb', M(5.6, -.4), wto=M(9.8, -.4), mv=.6, expr='normal', tag=False)], kb=K('người làng bên đi qua chợ, máy lia theo', 'họ không dừng', 'dân làng bên', 'trưa', 'bước chân')),
  dict(say='Ông lái đò kể, ở đầu bến có hai gia nhân nhà Chánh Hợi đứng nhìn.', b3=dict(CV), c3=goc.can(CX + 6.4, .4, lech=-.5),
       cast=[C('ld', M(6.4, .4), face=-1, expr='sad', act=[[0, 'lac']])], kb=K('cận ông lái đò kể', 'ông nhìn về bến', mt='trưa', am='nhạc căng')),
  dict(say='Chúng dọa, ai họp chợ bãi bồi thì đừng hòng thuê ruộng nhà ông Chánh nữa.', b3=dict(CV), c3=goc.can(CX + 9.0, .3, lech=.5),
       cast=[C('gn', M(9.0, .3), face=-1, expr='angry', act=[[0, 'lac']])], kb=K('cận gia nhân dọa', 'hắn khoanh tay', mt='trưa', am='')),
  dict(say='Người làng bên phần nhiều lĩnh canh ruộng nhà Chánh Hợi. Không ai dám liều.', b3=dict(CV), c3=goc.nghieng(CX + 6.0, .2, ben=1, xa=3.8),
       cast=[C('d1', M(5.3, .2), expr='scared'), C('d2', M(6.8, .1), face=-1, expr='scared')], kb=K('hai người làng bên rụt rè', 'họ quay đi', 'dân làng bên', 'trưa', '')),
  dict(say='Mẹ bé Tí ngồi bên chồng rổ, cả buổi chỉ đổi được hai cái.', b3=dict(CV), c3=goc.can(CX + 3.7, .8, lech=-.7, l=36),
       cast=[C('bm', M(3.7, .8), pose='ngoi', do='ro', expr='sad')], kb=K('cận mẹ bé Tí bên chồng rổ', 'chị thở dài', mt='trưa', am='')),
 ],
 [
  dict(say='Rồi giữa trưa, chợ vắng lại nổ ra một trận cãi nhau.', b3=dict(CV), c3=goc.trung(CX - .8, .7, lech=-.9, xa=4.6),
       cast=[C('d3', M(-2.0, .7), do='thung', expr='angry', act=[[0, 'lac']]), C('bh', M(-.4, .8), face=-1, expr='angry', act=[[1, 'lac']])], kb=K('bà làng bên và bà hàng nước cãi nhau', 'hai người to tiếng', 'bà hàng nước', 'trưa 61', 'tiếng cãi')),
  dict(say='Một bà làng bên đổi khoai lấy gạo, mang theo cái đấu nhà mình.', b3=dict(CV), c3=goc.can(CX - 2.0, .7, lech=-.5),
       cast=[C('d3', M(-2.0, .7), do='thung', expr='normal', act=[[0, 'gat']])], kb=K('cận bà làng bên cầm đấu', 'bà giơ đấu', mt='trưa', am='')),
  dict(say='Bà hàng nước đong lại bằng đấu của mình, thấy hụt gần một phần mười.', b3=dict(CV), c3=goc.can(CX - .4, .8, lech=.6),
       cast=[C('bh', M(-.4, .8), face=-1, expr='angry', act=[[0, 'dap']])], kb=K('cận bà hàng nước đong lại', 'bà cau mày', mt='trưa', am='gạo rào rào')),
  dict(say='Hai bên mỗi người cầm một cái đấu, ai cũng bảo đấu mình mới đúng.', b3=dict(CV), c3=goc.nghieng(CX - 1.2, .75, ben=-1, xa=3.6),
       cast=[C('d3', M(-2.0, .7), do='thung', expr='angry', act=[[0, 'lac']]), C('bh', M(-.4, .8), face=-1, expr='angry', act=[[1, 'lac']])], kb=K('hai người giằng co', 'không ai chịu', 'bà hàng nước', 'trưa', '')),
  dict(say='Bà làng bên giận dỗi gánh khoai về, bảo chợ này cũng chẳng thật thà gì.', b3=dict(CV), c3=goc.lia(CX - 2.0, CX + 2.0, y=.6, xa=5.0),
       cast=[C('d3', M(-2.0, .7), wto=M(2.6, .5), mv=.7, do='ganh', expr='angry')], kb=K('bà làng bên bỏ đi, máy lia theo', 'bà không ngoảnh lại', mt='trưa', am='bước chân')),
  dict(say='Tôi đứng nhìn theo, hiểu rằng chợ không chỉ cần chỗ bày hàng.', b3=dict(CV), c3=goc.can(CX + .9, .4, lech=-.6),
       cast=[C('toi', M(.9, .4), expr='sad')], kb=K('cận Tràng nhìn theo', 'Tràng trầm ngâm', mt='trưa', am='nhạc trầm')),
  dict(say='Chợ cần một thứ mà người bán và người mua cùng tin.', b3=dict(CV), c3=goc.thap(CX + .9, .4),
       cast=[C('toi', M(.9, .4), expr='normal', act=[[1, 'gat']])], kb=K('góc thấp Tràng', 'Tràng ngẩng lên', mt='trưa', am='')),
 ],
 [
  dict(say='Tối ấy, tôi nhờ bác Thọ chọn một ống bương thật thẳng, thành dày.', b3=dict(N59), c3=goc.trung(-1.9, 3.4, lech=1.8, xa=4.2),
       cast=[C('tho', DE, do='ong_tre', expr='normal', act=[[0, 'gat']]), C('toi', DL, face=-1, expr='normal')], kb=K('bác Thọ cầm ống bương bên đe, Tràng đứng cạnh', 'bác ngắm ống', 'Tràng', 'tối 61, quầng vàng', 'dế kêu')),
  dict(say='Thị lấy cái bơ sữa bò cũ, đong đúng mười bơ gạo đổ vào ống.', b3=dict(N59), c3=goc.can(-.95, .65, lech=-.9),
       cast=[C('thi', L1, pose='ngoi', do='bat', expr='normal', act=[[0, 'dap'], [1, 'dap']])], kb=K('cận thị đong gạo', 'thị đếm', mt='tối', am='gạo rơi')),
  dict(say='Mặt gạo lên đến đâu, bác Thọ khắc một vạch sâu đến đấy.', b3=dict(N59), c3=goc.can(-2.75, 3.55, lech=2.4),
       cast=[C('tho', DE, do='ong_tre', expr='normal', act=[[0, 'dap'], [1, 'dap']])], kb=K('cận bác Thọ khắc vạch', 'bác thổi mạt tre', mt='tối', am='dao khắc')),
  dict(say='Cứ thế, ống có vạch năm bơ, vạch mười bơ. Ai không biết chữ cũng đếm được.', b3=dict(N59), c3=goc.nghieng(.6, .65, ben=-1, xa=3.6),
       cast=[C('thi', L1, pose='ngoi', expr='happy', act=[[0, 'gat']]), C('toi', R1, face=-1, expr='happy')], kb=K('thị và Tràng bên bàn', 'thị gật', 'Tràng', 'tối', '')),
  dict(say='Tôi bảo, ống này sẽ treo ở cột giữa chợ. Ai nghi đấu nhà ai, cứ đong lại bằng ống chung.', b3=dict(N59), c3=goc.can(2.3, .7, lech=1.0),
       cast=[C('toi', R1, face=-1, tay='chi', expr='happy', act=[[0, 'gat']])], kb=K('cận Tràng', 'Tràng chỉ tay', mt='tối', am='')),
  dict(say='Thị khắc thêm thẻ tre ghi giá đổi phiên trước. Người đến sau nhìn vào mà mặc cả.', b3=dict(N59), c3=goc.can(-.95, .65, lech=1.0, xa=2.3, l=40),
       cast=[C('thi', L1, pose='ngoi', expr='normal', act=[[0, 'dap']])], kb=K('cận thị khắc thẻ tre', 'thị chăm chú', mt='tối', am='')),
  dict(say='Còn chuyện gia nhân dọa dẫm, ông mõ và ông lão xin đi gặp từng nhà làng bên.', b3=dict(N59), c3=goc.trung(4.6, .0, lech=-.9, xa=4.4),
       cast=[C('mo', (3.8, .0), expr='normal', act=[[0, 'gat']]), C('ong', (5.4, -.2), face=-1, expr='normal')], kb=K('ông mõ và ông lão đứng trước lán', 'hai ông bàn nhau', 'ông lão', 'tối', '')),
  dict(say='Ông lão bảo, ruộng nhà Chánh Hợi thì phải thuê, nhưng cái bụng đói là của mình.', b3=dict(N59), c3=goc.can(5.4, -.2, lech=.6),
       cast=[C('ong', (5.4, -.2), face=-1, expr='angry', act=[[0, 'gat']])], kb=K('cận ông lão', 'ông nắm chặt gậy', mt='tối', am='nhạc bật')),
 ],
 [
  dict(say='Sáng ngày sáu mươi ba, phiên thứ hai, chợ bãi bồi đông nghịt người.', b3=dict(CF), c3=goc.toan(CX, 1.0, xa=10, cao=3.2, lech=-2.0, day=3),
       cast=[C('d1', M(-5.6, .2), expr='happy', tag=False), C('bh', M(-3.2, .9), expr='happy', tag=False), C('d2', M(-1.6, -.4), expr='happy', tag=False),
             C('thi', M(1.2, .9), expr='happy', tag=False), C('tb', M(2.6, -.3), expr='happy', tag=False), C('bm', M(3.7, .9), pose='ngoi', expr='happy', tag=False),
             C('d3', M(5.6, .0), do='ganh', expr='happy', tag=False), C('ld', M(7.2, .5), expr='happy', tag=False)],
       kb=K('toàn cảnh phiên chợ đông', 'người qua lại', 'dân hai làng', 'sáng ngày 63', 'chợ ồn ào')),
  dict(say='Ông mõ gõ mõ rao: chợ đất công, không thu tiền chỗ, ai nghi đấu thì đong ống chung.', b3=dict(CF), c3=goc.can(CX - 5.0, .6, lech=.5),
       cast=[C('mo', M(-5.0, .6), expr='happy', act=[[0, 'dap'], [1, 'dap']])], kb=K('cận ông mõ rao', 'ông gõ mõ', mt='sáng', am='tiếng mõ')),
  dict(say='Ông lái đò chở không công mấy chuyến người làng bên sang chợ.', b3=dict(CF), c3=goc.trung(CX + 7.2, .5, lech=.9, xa=4.6),
       cast=[C('ld', M(7.2, .5), face=-1, expr='happy', act=[[0, 'vay']]), C('d1', M(8.8, .2), face=-1, expr='happy')], kb=K('ông lái đò đón khách lên bến', 'ông vẫy', 'dân làng bên', 'sáng', 'mái chèo')),
  dict(say='Dưới cột giữa chợ, người ta xếp hàng, đong lại gạo bằng ống bương.', b3=dict(CF), c3=goc.trung(CX, .6, lech=-1.0, xa=4.8),
       cast=[C('thi', M(-1.0, .7), expr='normal', act=[[0, 'dap']]), C('d2', M(1.0, .5), face=-1, do='thung', expr='happy')], kb=K('thị đứng cột đấu, người làng bên đong', 'đong gạo', 'dân làng bên', 'sáng', 'gạo rào rào')),
  dict(say='Ống bương khắc vạch treo trên cột, bên cạnh là mấy thẻ tre giá đổi.', b3=dict(CF), c3=DAU(),
       cast=[], kb=K('đặc tả ống đấu chung và thẻ tre giá', 'ống đung đưa', mt='sáng', am='')),
  dict(say='Bà làng bên hôm trước cũng quay lại, gánh theo hai thúng khoai.', b3=dict(CF), c3=goc.can(CX - 2.2, .6, lech=-.5),
       cast=[C('d3', M(-2.2, .6), do='ganh', expr='happy', act=[[0, 'gat']])], kb=K('cận bà làng bên quay lại', 'bà cười', mt='sáng', am='')),
  dict(say='Đong bằng ống chung, hai bên đều đủ, chẳng ai hụt của ai.', b3=dict(CF), c3=goc.nghieng(CX - 1.4, .7, ben=1, xa=3.6),
       cast=[C('d3', M(-2.2, .6), expr='happy', act=[[0, 'gat']]), C('bh', M(-.6, .8), face=-1, expr='happy', act=[[1, 'gat']])], kb=K('bà hàng nước và bà làng bên cười', 'hai người gật', 'bà hàng nước', 'sáng', '')),
  dict(say='Rổ của mẹ bé Tí đổi được gạo, đổi được muối. Chồng rổ vơi dần.', b3=dict(CF), c3=goc.can(CX + 3.7, .9, lech=.7, l=36),
       cast=[C('bm', M(3.7, .9), pose='ngoi', do='ro', expr='happy', act=[[0, 'gat']])], kb=K('cận mẹ bé Tí bên chồng rổ', 'chị cười', mt='sáng', am='')),
  dict(say='Gần trưa, quản Tuất đến, chống gậy đứng giữa chợ.', b3=dict(CF), c3=goc.lia(CX + 5.5, CX + 1.6, y=.2, xa=5.2),
       cast=[C('tu', M(6.0, .1), wto=M(1.8, .1), mv=.8, do='gay', expr='angry')], kb=K('quản Tuất đi vào chợ, máy lia theo', 'hắn dừng giữa chợ', mt='trưa 63', am='nhạc căng')),
  dict(say='Hắn bảo, họp chợ thì phải nộp tiền chỗ cho ông Chánh, như chợ huyện.', b3=dict(CF), c3=goc.can(CX + 1.8, .1, lech=.6),
       cast=[C('tu', M(1.8, .1), do='gay', expr='angry', act=[[0, 'lac']])], kb=K('cận quản Tuất đòi tiền chỗ', 'hắn gõ gậy', mt='trưa', am='')),
  dict(say='Ông lái đò giơ xấp biên lai thuế bến, bảo bãi bồi này làng đã công nhận là đất công.', b3=dict(CF), c3=goc.can(CX + 4.0, .3, lech=-.5),
       cast=[C('ld', M(4.0, .3), face=-1, do='giay', expr='angry', act=[[0, 'vay']])], kb=K('cận ông lái đò giơ biên lai', 'ông giơ cao', mt='trưa', am='')),
  dict(say='Ông mõ thêm, chợ của làng họp trên đất làng, không nhà nào được thu riêng.', b3=dict(CF), c3=goc.can(CX - .8, .4, lech=-.6),
       cast=[C('mo', M(-.8, .4), expr='angry', act=[[0, 'gat']])], kb=K('cận ông mõ', 'ông nói dõng dạc', mt='trưa', am='')),
  dict(say='Quản Tuất nhìn đám đông im lặng nhìn mình, rồi hậm hực bỏ đi.', b3=dict(CF), c3=goc.lia(CX + 1.8, CX + 6.0, y=.2, xa=5.4),
       cast=[C('tu', M(1.8, .1), wto=M(6.6, .1), mv=.8, do='gay', expr='angry'), C('d2', M(-.4, -.5), expr='normal', tag=False)], kb=K('quản Tuất bỏ đi, máy lia theo', 'người làng nhìn theo', 'dân làng', 'trưa', 'bước chân')),
 ],
 [
  dict(say='Chiều ấy, tay lái buôn hôm trước cũng cập đò vào chợ.', b3=dict(CF), c3=goc.lia(CX + 7.0, CX + 4.8, y=.3, xa=5.0),
       cast=[C('lb', M(7.4, .3), wto=M(5.2, .3), mv=.8, expr='normal')], kb=K('lái buôn đi từ bến vào, máy lia theo', 'hắn dừng trước chồng rổ', mt='chiều 63', am='bước chân')),
  dict(say='Hắn lại trả nửa giá, nhưng lần này mẹ bé Tí lắc đầu.', b3=dict(CF), c3=goc.can(CX + 3.7, .9, lech=-.7, xa=2.3, l=40),
       cast=[C('bm', M(3.7, .9), pose='ngoi', expr='normal', act=[[0, 'lac']])], kb=K('cận mẹ bé Tí lắc đầu', 'chị điềm tĩnh', mt='chiều', am='')),
  dict(say='Chị bảo, người làng bên vừa đổi đúng giá. Ông muốn mua thì mua như họ.', b3=dict(CF), c3=goc.nghieng(CX + 4.4, .6, ben=1, xa=3.8),
       cast=[C('bm', M(3.7, .9), pose='ngoi', expr='happy', act=[[0, 'gat']]), C('lb', M(5.2, .3), face=-1, expr='surprised')], kb=K('mẹ bé Tí nói, lái buôn nghe', 'lái buôn sững', 'lái buôn', 'chiều', '')),
  dict(say='Lái buôn nhìn quanh, thấy ai cũng cầm rổ của xóm, đành trả đủ giá.', b3=dict(CF), c3=goc.can(CX + 5.2, .3, lech=.6),
       cast=[C('lb', M(5.2, .3), face=-1, do='tien', expr='sad', act=[[1, 'gat']])], kb=K('cận lái buôn trả tiền', 'hắn miễn cưỡng', mt='chiều', am='')),
  dict(say='Rồi hắn đặt luôn hai trăm cái rổ, hẹn mười ngày nữa mang lên chợ tỉnh.', b3=dict(CF), c3=goc.thap(CX + 5.2, .3),
       cast=[C('lb', M(5.2, .3), face=-1, expr='happy', act=[[0, 'gat']])], kb=K('góc thấp lái buôn đặt hàng', 'hắn giơ hai ngón', mt='chiều', am='nhạc bật')),
  dict(say='Mẹ bé Tí sững người. Cả xóm đan ngày đêm cũng chẳng kịp, tre lại phải đi mua.', b3=dict(CF), c3=goc.can(CX + 3.7, .9, lech=.7, xa=2.3, l=40),
       cast=[C('bm', M(3.7, .9), pose='ngoi', expr='scared')], kb=K('cận mẹ bé Tí sững sờ', 'chị nhìn chồng rổ', mt='chiều', am='')),
  dict(say='Mà nhà nào trong xóm cũng không đủ tiền mua một gánh tre.', b3=dict(CF), c3=goc.trung(CX + 2.6, .7, lech=-.9, xa=4.4),
       cast=[C('toi', M(1.6, .5), expr='normal'), C('bm', M(3.7, .9), pose='ngoi', face=-1, expr='sad', tag=False)], kb=K('Tràng nhìn mẹ bé Tí', 'Tràng trầm ngâm', 'mẹ bé Tí', 'hoàng hôn', 'nhạc trầm')),
  dict(say='Tôi nghĩ: một nhà không đủ vốn. Nhưng mười nhà góp lại thì đủ.', b3=dict(CF), c3=goc.can(CX + 1.6, .5, lech=-1.2, xa=2.4, l=34),
       cast=[C('toi', M(1.6, .5), expr='happy', act=[[0, 'gat']])], kb=K('cận Tràng quả quyết', 'Tràng ngẩng lên', mt='hoàng hôn', am='nhạc bật, CÒN TIẾP')),
 ],
]

KIEM = ['Nối móc câu tập 25: chiều 59 lái buôn chợ huyện ép nửa giá rổ của mẹ bé Tí theo lệnh nhà Chánh Hợi; Tràng: người làm ra cần cái chợ của chính mình.',
        'Giữ dữ kiện cũ: lán sáng đèn chai, bảng công trước lán, bãi bồi là đất công (biên lai thuế bến của ông lái đò, tập 19), Khoát và trai làng bên làm ở xưởng.',
        'Kinh tế hợp lý: chợ trên đất công không thu tiền chỗ, đổi hàng trực tiếp (rổ đổi gạo, khoai đổi muối), thất bại vì sợ địa chủ + đấu to nhỏ → ống bương đấu chung khắc vạch 5/10 bơ treo cột giữa chợ, thẻ tre giá đổi phiên trước; có người mua khác nên lái buôn phải trả đúng giá.',
        'Chi tiết nguyên tác: Tràng, bà cụ Tứ, thị, xóm ngụ cư (Vợ nhặt – Kim Lân, SGK Ngữ văn 12). Nhân vật hư cấu: Chánh Hợi (chỉ nhắc), quản Tuất, bác Thọ, Lù, Khoát, ông lão, ông mõ, ông lái đò, bà hàng nước, lái buôn. Không bạo lực.',
        'Kiểu hình 2.5D: bối cảnh 3D mới lang1945.cho_ngheo (chợ bãi bồi ở x≈-60: 4 lều tre, chõng, mẹt hàng, cột đấu chung, chồng rổ, cây gạo, bến đò).',
        'Móc câu tập 27 «Một đồng vốn, mười người làm»: lái buôn đặt 200 rổ cho chợ tỉnh, không nhà nào đủ vốn mua tre; Tràng: mười nhà góp lại thì đủ.']
SO = ('Ngày 59–63. Tối 59: mẹ bé Tí ngồi lán với 2 gánh rổ ế (đan 1 rổ nửa đêm, bán không đủ 1 bơ gạo); lái buôn mua rẻ mang lên tỉnh bán gấp ba; chợ huyện phải nộp tiền chỗ cho người nhà Chánh Hợi. Tràng: dựng chợ trên bãi bồi đất công, không thu tiền chỗ. '
      'Sáng 60: chọn khoảng bãi bồi cạnh bến gốc gạo (đò làng bên cập hằng ngày); ông mõ hứa rao hai làng. Ngày 60: xưởng dựng 4 lều tre mái lá cọ + chõng tre; đổi hàng không cần tiền. '
      'Sáng 61 – phiên đầu vắng: gia nhân Chánh Hợi đứng đầu bến dọa người lĩnh canh; mẹ bé Tí chỉ đổi được 2 rổ; bà làng bên và bà hàng nước cãi nhau vì đấu hụt gần 1/10, bà làng bên bỏ về. '
      'Tối 61: bác Thọ làm ống bương ĐẤU CHUNG – thị đong đúng 10 bơ gạo, khắc vạch 5 và 10 bơ; treo cột giữa chợ; thẻ tre giá đổi phiên trước; ông mõ + ông lão đi gặp từng nhà làng bên. '
      'Sáng 63 – phiên hai đông: ông mõ rao, ông lái đò chở không công; bà làng bên quay lại; quản Tuất đòi tiền chỗ, ông lái đò giơ biên lai thuế bến (đất công), ông mõ: chợ làng không nhà nào thu riêng – Tuất bỏ đi. '
      'Chiều 63: lái buôn (cast lb) phải trả đủ giá vì có người mua khác; đặt 200 rổ cho chợ tỉnh, hẹn 10 ngày; xóm không nhà nào đủ tiền mua tre. Móc: mười nhà góp lại thì đủ vốn (tập 27).')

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
          thumb=dict(text='Chợ của người nghèo', hl='người nghèo', sub='Xuyên không – Vợ nhặt', badge=f'TẬP {N}'),
          b3d=dict(set='xuong', ban_thu=1, den_tre=1, gop=1, pha=1, xom=1, cong=1, cho=1, lens_mul=1.0 if LAND else 1.25))
os.makedirs(OUT, exist_ok=True)
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w', encoding='utf-8'), ensure_ascii=False)
if __name__ == '__main__':
    for i, s in enumerate(S):
        for q in re.split(r'(?<=[.?!…])\s+', s['say']):
            if len(q.split()) > 20: print('CÂU DÀI', i, q)
        if i and S[i - 1]['c3'] == s['c3']: print('TRÙNG GÓC', i)
    print(len(S), 'cảnh', sum(len(s['say'].split()) for s in S), 'từ')
