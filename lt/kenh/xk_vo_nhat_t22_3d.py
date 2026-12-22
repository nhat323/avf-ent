"""LIÊN THIÊN 2.5D – Vợ nhặt, Tập 22 «Cả làng kéo đến» (23/12/2026 lượt 00:23). Ý 18 trong dàn ý của chủ: dân kéo đến xem; có người sợ, bảo trái tự nhiên.
Toàn bộ phóng tác. Bối cảnh 3D 'xuong' + bàn thử (ban_thu) + đèn tre (den_tre) + đồ làng góp (b3d.gop: chõng tre 10 chai, rổ đồng vụn, nồi đồng thủng; phên bị rạch b3.phen_rach).
Nối tập 21: gần sáng ngày 51, xóm bên kia sông thấy đốm sáng lạ, có người bảo trái tự nhiên; quản Tuất đứng trên bờ nhìn.
Thất bại/sửa: người làng sợ đèn ma (→ để chính bà hàng nước đóng/rút chèn guồng: nước dừng thì tắt, nước quay thì sáng);
  kim la bàn lệch cạnh dây (dòng chạy trong dây như nước trong ống bương); người chen vướng dây, mối nối bật, đèn tắt, đám đông dạt ra (→ thị nối lại, quấn chỉ sáp ong).
Móc câu tập 23 «Cỗ máy bị phá hoại»: đêm 51 có bóng người bên máy phát; sáng ra dấu chân lạ quanh giá máy, phên vẽ bị rạch mất một góc – có người đến chép máy.
python3 xk_vo_nhat_t22_3d.py <thu_muc> [landscape] -> spec.json
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'b3d'))
import goc
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
LAND = len(sys.argv) > 2 and sys.argv[2] == 'landscape'
N = 22
# CAST chép nguyên từ tập 21 (_khung_tap + lu/tho/mo) + cast thêm tập 22 (bh, d1–d3)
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
NAMES = NAMES + ['Thọ']
TENTAP = 'Cả làng kéo đến'
C = lambda c, w, **k: dict(c=c, w=list(w), **k)
K = lambda hd, kt, nvp='không', mt='theo nền', am='': dict(hd=hd, kt=kt, nvp=nvp, mt=mt, am=am)
TB = (.6, .9)                    # bàn thử
L1, R1 = (-.95, .65), (2.3, .7)
GU = (7.6, 5.4)
CT = [-.1, 4.6, 1.85]            # sợi tre trong chai treo giữa lán
MG = (6.0, 4.65)                 # máy phát ở guồng
PH = (-3.3, 1.3)                 # phên vẽ than
DB = dict(chai_treo=1, day_dien=1, may_guong=1)                 # ban ngày, guồng đang chèn, đèn tắt
DL = dict(DB, quay_guong=1, den=CT, den_r=.45)                  # ban ngày, guồng quay, đèn sáng
GP = dict(gop=1)
NG = dict(dem=1)
LIT = dict(dem=1, dem_exp=-.6, dem_op=.2, am=.12, chai_treo=1, day_dien=1, may_guong=1, quay_guong=1, den=CT, den_r=.9)
CAO_IN = lambda x, y, l=30: goc.c3((x, y - 2.0, 2.3), (x, y + .3, .4), (x + .2, y - 1.7, 2.25), (x, y + .3, .4), l, l + 4)   # góc cao dưới mái lán
DTA = lambda dx=0, dy=0, z=.82, xa=.75, cao=.45, l=40: goc.dac_ta(TB[0] + dx, TB[1] + dy, z, xa, cao, l)
# đám đông buổi sáng trước lán (cách nhau ≥ 1,2 m)
MO, ONG, BM, BE, BAN, LD, D1, BH, D2, D3, XT = (2.2, -.3), (3.5, -.1), (4.8, -.4), (1.2, -1.3), (3.0, -1.5), (4.3, -1.7), (5.9, -.9), (6.6, -2.0), (6.1, .4), (5.4, -2.4), (2.0, -2.6)
TEN = ['Bãi bồi rạng sáng (sân xưởng, ngày 51)', 'Cả làng kéo đến (sân xưởng, sáng ngày 51)', 'Đèn sáng giữa ban ngày (guồng + lán)',
       'Cái kim la bàn (bàn thử)', 'Ma giận rồi (cọc dây điện)', 'Nhà cháu có đèn được không (sân xưởng, trưa ngày 51)',
       'Quản Tuất đến (sân xưởng, chiều ngày 51)', 'Bà hàng nước quay lại (tối ngày 51)', 'Bóng người bên guồng (đêm 51 – sáng ngày 52)']
P = [
 [
  dict(say='Tôi là người xuyên không vào thân anh Tràng.', b3=dict(DB), c3=goc.toan(.4, 1.0, xa=10, cao=3.4, lech=-2.5, day=4),
       cast=[C('toi', (.0, .4), expr='surprised', act=[[0, 'lac']])], kb=K('Tràng đứng giữa sân xưởng rạng sáng', 'Tràng đứng yên', mt='rạng sáng, sương', am='nước chảy, gà gáy')),
  dict(say='Tập trước, ngọn đèn sợi tre sáng suốt đêm, và xóm bên kia sông đã nhìn thấy.', b3=dict(DB), c3=goc.trung(.0, .5, lech=-1.0, xa=4.4),
       cast=[C('toi', (-.6, .3), expr='normal', act=[[0, 'gat']]), C('thi', (.8, .4), expr='normal')], kb=K('Tràng và thị trước lán', 'Tràng gật đầu', 'thị', 'rạng sáng', 'nhạc mở')),
  dict(say='Trời vừa rạng, ngoài bãi bồi đã ồn ào tiếng người.', b3=dict(DB), c3=goc.can(-.6, .3, lech=.5),
       cast=[C('toi', (-.6, .3), expr='surprised', act=[[0, 'lac']])], kb=K('cận Tràng nghe ngóng', 'Tràng quay về phía bãi', mt='rạng sáng', am='tiếng người lao xao')),
  dict(say='Lù chạy vào, mặt tái đi. Nó bảo người kéo đến đông lắm, có cả người cầm gậy.', b3=dict(DB), c3=goc.lia(4.6, 1.6, y=.5, xa=4.8),
       cast=[C('lu', (4.8, .5), wto=(1.6, .5), mv=.55, run=1, expr='scared')], kb=K('Lù chạy vào, máy lia theo', 'Lù dừng lại thở dốc', mt='sáng', am='bước chạy')),
  dict(say='Bác Thọ đặt cái búa xuống, đứng chắn ngay trước cửa lán.', b3=dict(DB), c3=goc.trung(-1.6, .9, lech=-.8, xa=4.2),
       cast=[C('tho', (-2.2, 2.2), wto=(-1.6, .9), mv=.6, do='bua', expr='angry')], kb=K('bác Thọ bước ra chắn cửa lán', 'bác đứng dang chân', mt='sáng', am='búa đặt xuống cộp')),
  dict(say='Tôi bảo bác, cứ để họ vào. Người ta chỉ sợ cái mình chưa hiểu thôi.', b3=dict(DB), c3=goc.nghieng(-.4, .5, ben=1, xa=3.6),
       cast=[C('toi', (-.2, .4), tay='chi', expr='normal', act=[[0, 'gat']]), C('tho', (-1.6, .9), face=1, expr='normal')], kb=K('Tràng nói với bác Thọ', 'bác Thọ nghe', 'bác Thọ', 'sáng', '')),
  dict(say='Bác Thọ nhìn tôi một lúc, rồi lùi sang bên.', b3=dict(DB), c3=goc.can(-1.6, .9, lech=-.4),
       cast=[C('tho', (-1.6, .9), expr='normal', act=[[0, 'gat']])], kb=K('cận bác Thọ gật', 'bác lùi sang bên', mt='sáng', am='')),
 ],
 [
  dict(say='Đi đầu là ông mõ, rồi ông lão, mẹ bé Tí, bà hàng bánh đúc, và mấy chục người nữa.', b3=dict(DB), c3=goc.toan(2.4, -.6, xa=10.5, cao=3.4, lech=2.2, day=3),
       cast=[C('toi', (-.6, .4), expr='normal', tag=False), C('thi', (-1.9, .5), expr='normal', tag=False), C('tho', (-3.2, .7), expr='normal', tag=False),
             C('mo', (5.2, -.4), wto=MO, mv=.8, expr='normal'), C('ong', (6.5, -.1), wto=ONG, mv=.8, expr='normal'), C('bm', (7.8, -.4), wto=BM, mv=.8, expr='normal'),
             C('be', (4.2, -1.3), wto=BE, mv=.8, s=.75, expr='happy', tag=False), C('ban', (6.0, -1.5), wto=BAN, mv=.8, expr='normal', tag=False), C('ld', (7.3, -1.7), wto=LD, mv=.8, expr='normal', tag=False),
             C('d1', (8.9, -.9), wto=D1, mv=.8, expr='normal', tag=False), C('bh', (9.6, -2.0), wto=BH, mv=.8, expr='scared', tag=False)],
       kb=K('toàn cảnh dân làng kéo vào sân xưởng', 'đám đông đứng lại trước lán', 'ông mõ, ông lão, mẹ bé Tí, bé Tí, hàng bánh đúc, ông lái đò, dân làng', 'sáng', 'tiếng người ồn ào')),
  dict(say='Bà hàng nước đứng tít đằng sau, miệng lẩm nhẩm khấn.', b3=dict(DB), c3=goc.can(BH[0], BH[1], lech=-.5),
       cast=[C('bh', BH, expr='scared', act=[[0, 'run']])], kb=K('cận bà hàng nước khấn', 'bà chắp tay', mt='sáng', am='tiếng khấn lầm rầm')),
  dict(say='Bà nói to, đèn không dầu mà sáng là đèn ma, là trái tự nhiên.', b3=dict(DB), c3=goc.trung(6.0, -1.6, lech=1.0, xa=4.4),
       cast=[C('bh', BH, tay='chi', expr='angry', act=[[0, 'lac']]), C('d1', D1, face=1, expr='scared'), C('d3', D3, face=1, expr='scared')], kb=K('bà hàng nước chỉ tay vào lán', 'người bên cạnh sợ hãi', 'dân làng', 'sáng', '')),
  dict(say='Đám đông xôn xao. Mấy người đứng trước vội lùi lại một bước.', b3=dict(DB), c3=goc.cao(3.6, -.8),
       cast=[C('mo', MO, expr='normal'), C('ong', ONG, wto=(3.5, -.6), mv=.4, expr='scared'), C('bm', BM, wto=(4.8, -.9), mv=.4, expr='scared'),
             C('be', BE, s=.75, expr='happy'), C('ban', BAN, expr='scared'), C('ld', LD, expr='normal'), C('d1', D1, wto=(5.9, -1.3), mv=.4, expr='scared')], kb=K('góc cao: đám đông lùi lại', 'đám đông dạt ra', 'dân làng', 'sáng', 'tiếng xôn xao')),
  dict(say='Ông mõ bước lên, hỏi to, cái đèn ấy là thế nào, anh Tràng nói cho làng nghe.', b3=dict(DB), c3=goc.trung(1.6, -.2, lech=.8, xa=4.2),
       cast=[C('mo', MO, wto=(1.8, -.1), mv=.4, face=-1, expr='normal', act=[[0, 'gat']]), C('toi', (.3, .3), expr='normal')], kb=K('ông mõ bước lên hỏi', 'ông chống nạnh chờ', 'Tràng', 'sáng', '')),
  dict(say='Còn bé Tí thì len qua chân người lớn, ngước nhìn lên xà lán.', b3=dict(DB), c3=goc.thap(BE[0], BE[1]),
       cast=[C('be', BE, wto=(.9, -.9), mv=.5, s=.75, expr='happy', act=[[0, 'nhay']])], kb=K('góc thấp bé Tí ngước nhìn', 'bé há miệng', mt='sáng', am='')),
  dict(say='Tôi bảo, đèn này ban ngày cũng sáng được. Mời mọi người lại gần mà xem.', b3=dict(DB), c3=goc.can(.3, .3, lech=-.5),
       cast=[C('toi', (.3, .3), tay='chi', expr='happy', act=[[0, 'gat']])], kb=K('cận Tràng mời mọi người', 'Tràng chỉ vào lán', mt='sáng', am='')),
 ],
 [
  dict(say='Lù chạy ra lạch, rút cái chèn gỗ khỏi guồng.', b3=dict(DB), c3=goc.trung(6.4, 3.3, lech=.6, xa=4.4),
       cast=[C('lu', (5.4, 3.3), pose='cui', px=[[0, 'cui']], expr='happy', act=[[0, 'dap']])], kb=K('Lù rút chèn guồng', 'guồng bắt đầu quay', mt='sáng', am='nước ào')),
  dict(say='Bánh xe quay, dây mây chạy, máy phát kêu vù vù.', b3=dict(DL), c3=goc.dac_ta(MG[0], MG[1], 1.0, 1.6, .5, 36),
       cast=[], kb=K('đặc tả máy phát quay', 'máy quay đều', mt='sáng', am='máy vù vù')),
  dict(say='Trong lán, sợi tre trong chai đỏ lên rồi vàng dần, ngay giữa ban ngày.', b3=dict(DL, den_r=.3), c3=goc.dac_ta(CT[0], CT[1], 1.85, 2.0, 0, 34),
       cast=[], kb=K('đặc tả chai treo sáng vàng', 'đèn sáng đều', mt='trong lán, quầng vàng', am='nhạc bật')),
  dict(say='Cả bãi bồi ồ lên. Có người kêu trời, có người vái lấy vái để.', b3=dict(DL), c3=goc.toan(2.4, -.6, xa=9.5, cao=3.0, lech=-1.6, day=2.5),
       cast=[C('toi', (-.6, .4), tag=False, expr='happy'), C('mo', MO, tag=False, expr='surprised', act=[[0, 'nhay']]), C('ong', ONG, tag=False, expr='surprised', act=[[0, 'gat'], [1, 'gat']]),
             C('bm', BM, tag=False, expr='surprised'), C('be', BE, tag=False, s=.75, expr='happy', act=[[0, 'nhay']]), C('ban', BAN, tag=False, expr='surprised', act=[[1, 'gat']]),
             C('ld', LD, tag=False, expr='happy'), C('d1', D1, tag=False, expr='scared', act=[[1, 'gat']]), C('bh', BH, tag=False, expr='scared', act=[[0, 'run']])], kb=K('toàn cảnh đám đông ồ lên', 'người vái lạy', 'dân làng', 'sáng, lán có đốm vàng', 'tiếng ồ')),
  dict(say='Bà hàng nước kéo tay con dâu, bảo về thôi, ma nó theo bây giờ.', b3=dict(DL), c3=goc.trung(6.0, -2.2, lech=-.8, xa=4.2),
       cast=[C('bh', BH, wto=(7.4, -2.3), mv=.5, expr='scared'), C('d3', D3, wto=(6.0, -2.6), mv=.5, expr='scared')], kb=K('bà hàng nước kéo con dâu bỏ đi', 'hai người quay lưng', 'con dâu', 'sáng', '')),
  dict(say='Tôi gọi bà lại, nhờ bà tự tay đóng cái chèn vào guồng.', b3=dict(DL), c3=goc.nghieng(6.4, -2.2, ben=-1, xa=3.6),
       cast=[C('toi', (4.9, -2.0), tay='chi', expr='happy', act=[[0, 'gat']]), C('bh', (6.5, -2.3), face=-1, expr='scared')], kb=K('Tràng gọi bà hàng nước', 'bà ngập ngừng', 'bà hàng nước', 'sáng', '')),
  dict(say='Bà run run làm theo. Guồng dừng, ngọn đèn trong lán tắt phụt.', b3=dict(DB), c3=goc.trung(5.0, 3.1, lech=-.6, xa=4.6),
       cast=[C('bh', (5.6, 3.2), pose='cui', expr='scared', act=[[0, 'run']]), C('toi', (4.2, 3.0), expr='normal')], kb=K('bà hàng nước đóng chèn guồng', 'guồng dừng, đèn tắt', 'Tràng', 'sáng', 'nước dội')),
  dict(say='Bà rút chèn ra. Guồng quay, ngọn đèn lại sáng.', b3=dict(DL, den_r=.3), c3=goc.dac_ta(CT[0], CT[1], 1.85, 1.6, .2, 38),
       cast=[], kb=K('đặc tả chai treo sáng lại', 'đèn sáng', mt='trong lán, quầng vàng', am='máy vù vù')),
  dict(say='Tôi bảo, nước quay thì sáng, nước dừng thì tắt. Ma nào lại đi nghe lời cái guồng.', b3=dict(DL), c3=goc.can(4.2, 3.0, lech=-1.2),
       cast=[C('toi', (4.2, 3.0), tay='chi', expr='happy', act=[[1, 'gat']])], kb=K('cận Tràng giảng giải', 'Tràng mỉm cười', mt='sáng', am='')),
  dict(say='Bà hàng nước đứng ngẩn ra, rồi bật cười, cái cười còn run.', b3=dict(DL), c3=goc.can(5.6, 3.2, lech=.5),
       cast=[C('bh', (5.6, 3.2), expr='happy', act=[[0, 'run']])], kb=K('cận bà hàng nước bật cười', 'bà lau mồ hôi', mt='sáng', am='tiếng cười khẽ')),
 ],
 [
  dict(say='Ông lão hỏi, thế cái gì chạy trong sợi dây ấy hả anh.', b3=dict(DL, day_kim=1), c3=goc.can(2.6, .2, lech=.5),
       cast=[C('ong', (2.6, .2), face=-1, expr='surprised', act=[[0, 'lac']])], kb=K('cận ông lão hỏi', 'ông nhìn sợi dây', mt='sáng', am='')),
  dict(say='Tôi đặt cái la bàn của ông lái đò sát cạnh sợi dây đồng.', b3=dict(DL, day_kim=1), c3=DTA(-.05, -.1, xa=.8, cao=.45, l=38),
       cast=[], kb=K('đặc tả la bàn cạnh dây đồng', 'kim đứng yên', mt='sáng', am='')),
  dict(say='Đèn vừa sáng, cái kim la bàn quay lệch hẳn sang một bên.', b3=dict(DL, day_kim=1, kim='lech', kim_at=1.0), c3=DTA(-.05, -.1, xa=.6, cao=.3, l=44),
       cast=[], kb=K('đặc tả kim la bàn lệch', 'kim lệch hẳn', mt='sáng', am='tích')),
  dict(say='Tôi bảo, trong dây có một dòng chạy, như nước chạy trong ống bương. Chỉ là mắt mình không thấy.', b3=dict(DL, day_kim=1, kim='lech', kim_at=0), c3=goc.thap(L1[0], L1[1]),
       cast=[C('toi', L1, tay='chi', expr='normal', act=[[1, 'gat']])], kb=K('góc thấp Tràng giảng', 'Tràng chỉ vào dây', mt='sáng', am='')),
  dict(say='Ông lái đò gật gù. Ông bảo, cái kim của bố ông chưa nói dối ai bao giờ.', b3=dict(DL), c3=goc.can(R1[0], R1[1], lech=.4),
       cast=[C('ld', R1, face=-1, expr='happy', act=[[0, 'gat'], [1, 'gat']])], kb=K('cận ông lái đò gật gù', 'ông cười', mt='sáng', am='')),
 ],
 [
  dict(say='Người kéo đến mỗi lúc một đông, chen nhau vào sát cửa lán.', b3=dict(DL), c3=goc.cao(2.6, -.6),
       cast=[C('mo', (1.4, -.2), expr='normal'), C('ong', (2.7, .0), expr='happy'), C('bm', (4.0, -.3), expr='normal'), C('ban', (2.1, -1.3), expr='happy'),
             C('ld', (3.4, -1.4), expr='normal'), C('d1', (4.7, -1.5), wto=(4.4, -1.1), mv=.5, expr='normal'), C('d2', (5.5, -.4), wto=(5.0, -.2), mv=.5, expr='happy'),
             C('xt', (3.0, -2.7), wto=(3.1, -2.3), mv=.5, expr='normal', tag=False)], kb=K('góc cao: đám đông chen vào lán', 'người đứng kín sân', 'dân làng', 'trưa', 'tiếng ồn')),
  dict(say='Một anh xóm trên lùi lại, vướng chân vào sợi dây đồng chăng qua cọc tre.', b3=dict(DL), c3=goc.trung(4.6, 2.8, lech=-.8, xa=4.4),
       cast=[C('xt', (3.8, 2.4), wto=(4.6, 2.9), mv=.45, expr='scared', act=[[0, 'nhay']])], kb=K('anh xóm trên vấp dây ở cọc tre', 'anh loạng choạng', mt='trưa', am='phựt')),
  dict(say='Mối nối bật ra. Ngọn đèn trong lán tắt phụt.', b3=dict(DB, quay_guong=1), c3=goc.dac_ta(CT[0], CT[1], 1.85, 1.8, .1, 36),
       cast=[], kb=K('đặc tả chai treo tắt', 'đèn tắt', mt='trong lán tối', am='nhạc hụt')),
  dict(say='Bà hàng nước hét lên, ma giận rồi. Đám đông dạt cả ra bãi.', b3=dict(DB, quay_guong=1), c3=goc.toan(2.4, -.8, xa=10, cao=3.4, lech=1.8, day=2),
       cast=[C('mo', (1.4, -.2), wto=(1.8, -1.8), mv=.5, run=1, expr='scared'), C('ong', (2.7, .0), wto=(3.4, -1.2), mv=.5, run=1, expr='scared'),
             C('bm', (4.0, -.3), wto=(5.4, -1.6), mv=.5, run=1, expr='scared'), C('ban', (2.1, -1.3), wto=(2.2, -3.0), mv=.5, run=1, expr='scared'),
             C('d2', (5.0, -.2), wto=(7.0, -.8), mv=.5, run=1, expr='scared'), C('bh', (6.6, -1.6), tay='chi', expr='scared', act=[[0, 'run']])], kb=K('toàn cảnh đám đông dạt ra', 'sân xưởng trống một khoảng', 'dân làng', 'trưa', 'tiếng hét')),
  dict(say='Thị không chạy. Thị lần theo sợi dây, tìm ra chỗ đứt ngay chân cọc tre.', b3=dict(DB, quay_guong=1), c3=goc.lia(3.0, 4.4, y=3.0, xa=4.6),
       cast=[C('thi', (2.9, 2.9), wto=(4.4, 3.1), mv=.6, expr='normal')], kb=K('thị lần theo dây, máy lia theo', 'thị cúi xuống chân cọc', mt='trưa', am='')),
  dict(say='Thị xoắn hai đầu đồng vào nhau, quấn chỉ tẩm sáp ong thật chặt.', b3=dict(DB, quay_guong=1), c3=goc.can(4.4, 3.1, lech=-.4),
       cast=[C('thi', (4.4, 3.1), pose='ngoi', expr='normal', act=[[0, 'dap']])], kb=K('cận thị nối dây', 'mối nối quấn chặt', mt='trưa', am='')),
  dict(say='Đèn sáng lại. Tôi bảo, đứt dây thì tắt, nối dây thì sáng. Ma đâu có biết nối dây.', b3=dict(DL), c3=goc.nghieng(1.2, -.2, ben=1, xa=3.4),
       cast=[C('toi', (1.2, -.2), tay='chi', expr='happy', act=[[1, 'gat']]), C('bh', (2.6, -.6), face=-1, expr='surprised')], kb=K('Tràng nói với bà hàng nước, lán sáng sau lưng', 'bà hàng nước gật', 'bà hàng nước', 'trưa', '')),
  dict(say='Cả bãi bồi cười ồ. Người ta lại kéo vào, lần này đứng gần hơn.', b3=dict(DL), c3=goc.toan(2.4, -.6, xa=9.5, cao=3.0, lech=-2.0, day=3),
       cast=[C('mo', (1.8, -1.8), wto=MO, mv=.6, expr='happy'), C('ong', (3.4, -1.2), wto=ONG, mv=.6, expr='happy'), C('bm', (5.4, -1.6), wto=BM, mv=.6, expr='happy'),
             C('ban', (2.2, -3.0), wto=BAN, mv=.6, expr='happy'), C('d2', (7.0, -.8), wto=D2, mv=.6, expr='happy'), C('ld', LD, expr='happy', act=[[0, 'gat']])], kb=K('toàn cảnh đám đông kéo vào lại', 'mọi người đứng sát lán', 'dân làng', 'trưa', 'tiếng cười')),
 ],
 [
  dict(say='Bé Tí kéo áo tôi, hỏi, chú ơi, nhà cháu có đèn được không.', b3=dict(DL), c3=goc.nghieng(.4, .0, ben=1, xa=3.2),
       cast=[C('be', (1.1, -.2), face=-1, s=.75, expr='happy', act=[[0, 'nhay']]), C('toi', (-.3, .2), expr='happy')], kb=K('bé Tí kéo áo Tràng', 'Tràng cúi xuống', 'Tràng', 'trưa', '')),
  dict(say='Thế là ai cũng hỏi. Nhà tôi được không. Bao giờ đến lượt nhà tôi.', b3=dict(DL), c3=goc.trung(3.6, -.6, lech=.8, xa=5.2),
       cast=[C('ong', ONG, expr='happy', act=[[0, 'gat']]), C('bm', BM, expr='happy', act=[[1, 'nhay']]), C('ban', BAN, expr='happy', act=[[2, 'gat']]),
             C('d1', D1, expr='happy', act=[[1, 'gat']]), C('d2', D2, expr='happy')], kb=K('dân làng nhao nhao hỏi', 'mọi người giơ tay', 'dân làng', 'trưa', 'tiếng nhao nhao')),
  dict(say='Tôi nói thật. Dây đồng còn ít, chai phải đổi từng cái, sợi tre phải hầm cả đêm.', b3=dict(DL), c3=goc.can(-.3, .2, lech=.5),
       cast=[C('toi', (-.3, .2), expr='normal', act=[[0, 'lac']])], kb=K('cận Tràng nói thật', 'Tràng lắc đầu', mt='trưa', am='')),
  dict(say='Một ngọn đèn treo giữa lán thì được. Mười ngọn cho mười nhà thì chưa.', b3=dict(DL), c3=goc.trung(.4, .4, lech=-1.0, xa=4.0),
       cast=[C('toi', (-.3, .2), tay='chi', expr='normal'), C('thi', (-1.7, .4), expr='normal'), C('mo', (1.3, .0), face=-1, expr='sad')], kb=K('Tràng nói, ông mõ nghe', 'ông mõ trầm ngâm', 'thị, ông mõ', 'trưa', '')),
  dict(say='Ông mõ gõ cái mõ một tiếng. Ông bảo, thế thì nhà nào có gì góp nấy.', b3=dict(DL), c3=goc.can(1.3, .0, lech=.5),
       cast=[C('mo', (1.3, .0), face=-1, expr='happy', act=[[0, 'gat'], [1, 'gat']])], kb=K('cận ông mõ gõ mõ', 'ông giơ dùi mõ', mt='trưa', am='cốc')),
  dict(say='Ông lão về nhà, mang ra cái chai rượu thuốc đã cạn từ năm ngoái.', b3=dict(DL), c3=goc.lia(5.6, 2.8, y=-.2, xa=4.8),
       cast=[C('ong', (5.8, -.3), wto=(2.8, -.1), mv=.7, do='chai', expr='happy')], kb=K('ông lão mang chai tới, máy lia theo', 'ông đặt chai xuống', mt='trưa', am='bước chân')),
  dict(say='Mẹ bé Tí đưa cái nồi đồng thủng đáy, bảo nấu chảy ra kéo dây được thì cứ lấy.', b3=dict(DL), c3=goc.can(BM[0], BM[1], lech=-.4),
       cast=[C('bm', BM, do='noi', expr='happy', act=[[0, 'gat']])], kb=K('cận mẹ bé Tí đưa nồi đồng', 'chị cười', mt='trưa', am='')),
  dict(say='Bà hàng bánh đúc góp hai cái chai. Ông lái đò góp cả đoạn xích đồng cũ.', b3=dict(DL), c3=goc.trung(3.2, -.4, lech=-.8, xa=4.6),
       cast=[C('ban', (2.6, -.6), do='chai', expr='happy', act=[[0, 'gat']]), C('ld', (4.0, -.3), face=-1, expr='happy', act=[[1, 'gat']])], kb=K('hàng bánh đúc và ông lái đò góp đồ', 'hai người đưa đồ', 'ông lái đò', 'trưa', '')),
  dict(say='Đến trưa, trên chõng tre cạnh bàn thử đã có mười cái chai và một rổ đồng vụn.', b3=dict(DL, gop=1), c3=goc.dac_ta(2.5, 1.25, .5, 1.7, .7, 34),
       cast=[], kb=K('đặc tả chõng tre đầy chai, rổ đồng vụn, nồi đồng', 'đồ góp xếp hàng', mt='trưa', am='nhạc ấm')),
  dict(say='Thị đếm từng cái, ghi tên từng nhà vào thẻ tre.', b3=dict(DL, gop=1), c3=goc.can(R1[0], R1[1], lech=-.4),
       cast=[C('thi', R1, expr='happy', act=[[0, 'dap']])], kb=K('cận thị ghi thẻ tre', 'thị gật gù', mt='trưa', am='dao khắc tre')),
 ],
 [
  dict(say='Chiều, quản Tuất đến, hai gia nhân theo sau, đứng chắn giữa bãi.', b3=dict(DL, gop=1), c3=goc.lia(6.4, 3.6, y=-.8, xa=5.4),
       cast=[C('tu', (6.6, -.7), wto=(3.4, -.6), mv=.7, do='so', expr='angry'), C('gn', (8.0, -1.0), wto=(4.8, -1.0), mv=.7, expr='normal'),
             C('gn', (9.3, -.6), wto=(6.1, -.6), mv=.7, expr='normal', tag=False)], kb=K('quản Tuất và gia nhân đi vào, máy lia theo', 'cả ba đứng lại', 'gia nhân', 'chiều', 'bước chân nặng')),
  dict(say='Hắn nói to, ông Chánh bảo đèn này là yêu thuật, để lâu làng mất mùa, phải dỡ ngay.', b3=dict(DL, gop=1), c3=goc.trung(3.4, -.6, lech=1.0, xa=4.0),
       cast=[C('tu', (3.4, -.6), tay='chi', face=-1, expr='angry', act=[[0, 'lac']])], kb=K('quản Tuất chỉ tay vào lán', 'hắn trợn mắt', mt='chiều', am='')),
  dict(say='Mấy người vừa góp chai cúi gằm mặt xuống.', b3=dict(DL, gop=1), c3=goc.can(1.65, -.7, lech=-.5, xa=3.6),
       cast=[C('ban', (1.0, -.8), expr='sad'), C('bm', (2.3, -.6), expr='sad')], kb=K('cận hàng bánh đúc và mẹ bé Tí cúi mặt', 'hai người im lặng', 'mẹ bé Tí', 'chiều', 'gió')),
  dict(say='Ông mõ bước ra. Ông bảo, bãi bồi là đất công, làng đã công nhận ở đình rồi.', b3=dict(DL, gop=1), c3=goc.nghieng(2.6, -.6, ben=-1, xa=3.6),
       cast=[C('mo', (1.8, -.5), expr='angry', act=[[1, 'gat']]), C('tu', (3.4, -.6), face=-1, expr='angry')], kb=K('ông mõ đối mặt quản Tuất', 'quản Tuất nheo mắt', 'quản Tuất', 'chiều', '')),
  dict(say='Ông lão nói thêm, đèn này cho thóc xay được ban đêm. Mất mùa là vì thiếu cơm, chẳng vì cái đèn.', b3=dict(DL, gop=1), c3=goc.can(ONG[0], ONG[1] + .3, lech=.4),
       cast=[C('ong', (ONG[0], ONG[1] + .3), face=-1, expr='angry', act=[[0, 'lac'], [1, 'gat']])], kb=K('cận ông lão nói', 'ông chống gậy', mt='chiều', am='')),
  dict(say='Quản Tuất không cãi. Hắn đi một vòng quanh lán, dừng rất lâu trước tấm phên vẽ than.', b3=dict(DL, gop=1), c3=goc.trung(-2.6, .3, lech=1.6, xa=4.2),
       cast=[C('tu', (-.6, .0), wto=(-2.5, .4), mv=.6, do='so', expr='normal')], kb=K('quản Tuất đi tới phên vẽ', 'hắn đứng nhìn phên', mt='chiều', am='')),
  dict(say='Trên phên, tôi vẽ guồng, trục, nam châm trong cuộn dây, và ngọn đèn.', b3=dict(DL, gop=1), c3=goc.dac_ta(PH[0], PH[1], 1.25, 1.8, .2, 34),
       cast=[], kb=K('đặc tả phên vẽ than', 'nét vẽ rõ', mt='chiều', am='')),
  dict(say='Hắn cười nhạt, bảo để xem cái đèn ma này sáng được bao lâu, rồi bỏ đi.', b3=dict(DL, gop=1), c3=goc.can(-2.5, .4, lech=.5),
       cast=[C('tu', (-2.5, .4), expr='angry', act=[[0, 'lac']])], kb=K('cận quản Tuất cười nhạt', 'hắn quay đi', mt='chiều', am='')),
  dict(say='Bác Thọ nhìn theo, khẽ bảo tôi, thằng ấy nhìn cái phên như nhìn cái kho thóc.', b3=dict(DL, gop=1), c3=goc.trung(-.8, .6, lech=-.8, xa=4.0),
       cast=[C('tho', (-1.5, .7), expr='angry', act=[[0, 'gat']]), C('toi', (.0, .5), face=-1, expr='normal')], kb=K('bác Thọ nói nhỏ với Tràng', 'Tràng nhíu mày', 'Tràng', 'chiều', '')),
 ],
 [
  dict(say='Tối hôm ấy, đèn lại sáng giữa lán. Người làng ngồi kín sân, chẳng ai muốn về.', b3=dict(LIT, gop=1), c3=goc.toan(.6, 1.2, xa=9.0, cao=3.0, lech=-1.5, day=2.5),
       cast=[C('me', (-2.4, 2.6), pose='ngoi', expr='happy'), C('ong', (-1.0, .2), pose='ngoi', expr='happy'), C('bm', (.3, .0), pose='ngoi', expr='happy'),
             C('ban', (1.6, -.2), pose='ngoi', expr='happy'), C('ld', (2.9, .0), pose='ngoi', expr='happy'), C('d1', (4.2, .3), pose='ngoi', expr='happy'),
             C('d2', (-2.2, -.6), pose='ngoi', expr='happy'), C('lu', (1.0, 2.8), pose='ngoi', expr='happy')], kb=K('toàn cảnh tối, người ngồi kín sân dưới ánh đèn', 'mọi người ngước nhìn', 'dân làng', 'đêm, quầng vàng', 'guồng kẽo kẹt, tiếng chuyện trò')),
  dict(say='Bà hàng nước cũng quay lại, tay ôm một cái chai, đứng nép bên đống rơm.', b3=dict(LIT, gop=1), c3=goc.trung(-5.0, .5, lech=1.2, xa=4.2),
       cast=[C('bh', (-5.0, .4), do='chai', expr='sad')], kb=K('bà hàng nước đứng nép đống rơm', 'bà ngập ngừng', mt='đêm', am='dế kêu')),
  dict(say='Bà đặt cái chai lên chõng, nói lí nhí, sáng nay tôi nói dại.', b3=dict(LIT, gop=1), c3=goc.can(R1[0], R1[1], lech=.4),
       cast=[C('bh', R1, expr='sad', act=[[0, 'gat']])], kb=K('cận bà hàng nước xin lỗi', 'bà cúi đầu', mt='đêm, ánh vàng', am='')),
  dict(say='Mẹ tôi nắm tay bà, kéo ngồi xuống cạnh mình, dưới ánh đèn.', b3=dict(LIT, gop=1), c3=goc.trung(1.6, 1.4, lech=.8, xa=4.2),
       cast=[C('me', (1.0, 1.6), pose='ngoi', expr='happy'), C('bh', (2.3, 1.4), pose='ngoi', expr='happy')], kb=K('bà cụ Tứ kéo bà hàng nước ngồi', 'hai bà ngồi cạnh nhau', 'bà hàng nước', 'đêm, ánh vàng', 'nhạc ấm')),
  dict(say='Bé Tí ngủ gục trong lòng mẹ, mặt vẫn hướng về phía ngọn đèn.', b3=dict(LIT, gop=1), c3=goc.can(.55, -.1, lech=-.4, xa=3.0),
       cast=[C('bm', (.3, .0), pose='ngoi', expr='happy'), C('be', (.9, -.3), pose='ngoi', s=.75, expr='sleepy', tag=False)], kb=K('cận bé Tí ngủ trong lòng mẹ', 'mẹ vỗ lưng bé', 'mẹ bé Tí', 'đêm, ánh vàng', 'tiếng ru khe khẽ')),
 ],
 [
  dict(say='Khuya, người về hết. Lù ở lại canh lán, ngồi tựa cột ngủ gà ngủ gật.', b3=dict(LIT, gop=1, dem_exp=-1.0, dem_op=.32, am=0), c3=CAO_IN(.4, 2.4),
       cast=[C('lu', (.4, 2.4), pose='ngoi', expr='sleepy', act=[[1, 'gat']])], kb=K('góc cao: Lù ngồi gật gù', 'Lù gục đầu', mt='khuya', am='guồng kẽo kẹt')),
  dict(say='Gần sáng, Lù choàng dậy. Bên máy phát ngoài guồng có một bóng người.', b3=dict(LIT, gop=1, dem_exp=-1.0, dem_op=.32, am=0), c3=goc.trung(5.6, 2.6, lech=-1.6, xa=5.0),
       cast=[C('lu', (4.2, 2.4), expr='scared', act=[[0, 'nhay']]), C('bn', (6.8, 3.9), face=-1, expr='normal')], kb=K('Lù choàng dậy thấy bóng người bên máy phát', 'bóng người khựng lại', 'bóng người lạ', 'đêm', 'nhạc căng')),
  dict(say='Lù hét lên. Cái bóng chạy vụt vào bụi tre, mất hút.', b3=dict(LIT, gop=1, dem_exp=-1.0, dem_op=.32, am=0), c3=goc.lia(6.8, 8.8, y=3.6, xa=5.6),
       cast=[C('bn', (6.8, 3.9), wto=(9.6, 3.2), mv=.45, run=1, expr='scared', tag=False)], kb=K('bóng người chạy vào bụi tre, máy lia theo', 'bóng mất hút', mt='đêm', am='lá tre xào xạc')),
  dict(say='Sáng ra, tôi thấy dấu chân lạ quanh giá máy. Tấm phên vẽ thì bị rạch mất một góc.', b3=dict(DB, gop=1, phen_rach=1), c3=goc.trung(-2.7, .6, lech=1.2, xa=4.0),
       cast=[C('toi', (-1.9, .3), expr='angry', act=[[1, 'lac']])], kb=K('Tràng đứng trước phên bị rạch', 'Tràng siết tay', mt='sáng ngày 52', am='nhạc trầm')),
  dict(say='Có kẻ đã lén đến chép cái máy của tôi.', b3=dict(DB, gop=1, phen_rach=1), c3=goc.thap(-1.9, .3),
       cast=[C('toi', (-1.9, .3), expr='angry', act=[[0, 'gat']])], kb=K('góc thấp Tràng nhìn về phía làng', 'Tràng quay đi', mt='sáng', am='nhạc bật, CÒN TIẾP')),
 ],
]

KIEM = ['Nối móc câu tập 21: gần sáng ngày 51 xóm bên kia sông thấy đốm sáng lạ, có người bảo trái tự nhiên; quản Tuất đứng trên bờ nhìn; «sáng mai cả làng sẽ kéo đến».',
        'Giữ dữ kiện cũ: chai rượu Tây treo giữa xà (sợi tre hoá than), máy phát ở bờ lạch trên giá gỗ + bánh gỗ to ở trục guồng + dây mây, dây đồng bọc chỉ chăng qua cọc tre, la bàn của bố ông lái đò, bãi bồi là đất công làng đã công nhận (tập 19), ông mõ đứng về phía làng.',
        'Khoa học đúng: guồng dừng thì máy phát dừng → đèn tắt; dây có dòng điện làm lệch kim la bàn đặt sát dây; mối nối đứt → mạch hở → đèn tắt; nối xoắn đồng + quấn chỉ sáp ong → sáng lại. Không nói quá: dây đồng, chai, sợi tre còn ít → chưa thắp được cho mười nhà.',
        'Không có mốc lịch sử thật. Nhân vật hư cấu: Chánh Hợi (chỉ nhắc), quản Tuất, bác Thọ, Lù, bà hàng nước (mới, dân làng).',
        'Kiểu hình 2.5D: thêm vật 3D b3d.gop (chõng tre 10 chai, rổ đồng vụn, nồi đồng thủng – b3.gop) và phên bị rạch góc (b3.phen_rach); đám đông chibi trước lán (cast thêm bh, d1–d3).',
        'Móc câu tập 23 «Cỗ máy bị phá hoại»: gần sáng ngày 52 có bóng người bên máy phát, chạy vào bụi tre; sáng ra dấu chân lạ quanh giá máy, phên vẽ bị rạch mất một góc – có người chép máy.']
SO = ('Ngày 51–52. Rạng sáng 51: dân làng kéo đến bãi bồi (ông mõ, ông lão, mẹ bé Tí, bé Tí, bà hàng bánh đúc, ông lái đò, bà hàng nước và mấy chục người); bà hàng nước bảo đèn ma, trái tự nhiên. '
      'Lù rút chèn guồng → đèn sáng giữa ban ngày; bà hàng nước tự tay đóng chèn → đèn tắt, rút chèn → sáng («nước quay thì sáng, nước dừng thì tắt»). La bàn ông lái đò đặt sát dây → kim lệch khi đèn sáng (dòng chạy trong dây như nước trong ống bương). '
      'Trưa: anh xóm trên vướng dây ở cọc tre, mối nối bật, đèn tắt, đám đông dạt ra; thị nối xoắn đồng, quấn chỉ sáp ong → sáng lại. Làng góp đồ: ông lão 1 chai rượu thuốc cạn, mẹ bé Tí nồi đồng thủng, bà hàng bánh đúc 2 chai, ông lái đò đoạn xích đồng → 10 chai + 1 rổ đồng vụn trên chõng tre; thị ghi tên từng nhà vào thẻ tre. Tràng: chưa đủ thắp mười nhà. '
      'Chiều: quản Tuất + 2 gia nhân truyền lời Chánh Hợi «đèn yêu thuật, làng mất mùa, phải dỡ»; ông mõ: bãi bồi đất công; ông lão: mất mùa vì thiếu cơm; Tuất đứng rất lâu trước phên vẽ (guồng, trục, nam châm trong cuộn dây, đèn). '
      'Tối 51: dân ngồi kín sân dưới đèn; bà hàng nước mang chai đến xin lỗi, bà cụ Tứ kéo ngồi cạnh. Gần sáng 52: Lù canh lán thấy bóng người bên máy phát, chạy vào bụi tre; sáng ra dấu chân lạ quanh giá máy, phên vẽ bị rạch một góc. Móc: có người chép máy (tập 23).')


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
          thumb=dict(text='Cả làng kéo đến', hl='kéo đến', sub='Xuyên không – Vợ nhặt', badge=f'TẬP {N}'),
          b3d=dict(set='xuong', ban_thu=1, den_tre=1, gop=1, lens_mul=1.0 if LAND else 1.25))
os.makedirs(OUT, exist_ok=True)
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w', encoding='utf-8'), ensure_ascii=False)
if __name__ == '__main__':
    for i, s in enumerate(S):
        for q in re.split(r'(?<=[.?!…])\s+', s['say']):
            if len(q.split()) > 20: print('CÂU DÀI', i, q)
        if i and S[i - 1]['c3'] == s['c3']: print('TRÙNG GÓC', i)
    print(len(S), 'cảnh', sum(len(s['say'].split()) for s in S), 'từ')
