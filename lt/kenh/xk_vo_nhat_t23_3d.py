"""LIÊN THIÊN 2.5D – Vợ nhặt, Tập 23 «Cỗ máy bị phá hoại» (23/12/2026 lượt 10:23). Ý 19 trong dàn ý của chủ: địa chủ thuê người phá xưởng, lấy cắp thiết kế; Tràng bảo vệ thành quả.
Toàn bộ phóng tác. Bối cảnh 3D 'xuong' + ban_thu + den_tre + gop + b3d.pha (lang1945.pha_hoai: may_vo, day_cat, dau_chan, dep, chuong, hop_may, phen_xoa, mo_nam).
Nối tập 22: sáng ngày 52, dấu chân lạ quanh giá máy phát, phên vẽ bị rạch mất một góc.
Thất bại/sửa: bị chép hình → điều cốt yếu (bọc dây, hầm sợi tre, đậy chai) không nằm trên phên; chuông ống tre trên dây gai báo động;
  đêm 52 hai kẻ phá máy phát + cắt dây, ném nam châm xuống lạch → mò bằng lưỡi cuốc sắt (nam châm hút sắt); quấn lại cuộn dây bọc chỉ sáp ong; hộp gỗ khoá.
  Bản chép ở lò làng Đông (nhà Chánh Hợi thuê) quấn dây đồng trần → chập, cuộn dây nóng bốc khói, đèn không sáng.
Móc câu tập 24 «Đêm đầu tiên có điện»: mười cái chai làng góp sẽ thắp sáng mấy nóc nhà đầu tiên.
python3 xk_vo_nhat_t23_3d.py <thu_muc> [landscape] -> spec.json
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'b3d'))
import goc
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
LAND = len(sys.argv) > 2 and sys.argv[2] == 'landscape'
N = 23
# CAST chép nguyên từ tập 22 (_khung_tap + lu/tho/mo/bh/bn/d1–d3)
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
TENTAP = 'Cỗ máy bị phá hoại'
C = lambda c, w, **k: dict(c=c, w=list(w), **k)
K = lambda hd, kt, nvp='không', mt='theo nền', am='': dict(hd=hd, kt=kt, nvp=nvp, mt=mt, am=am)
TB = (.6, .9)                    # bàn thử
L1, R1 = (-.95, .65), (2.3, .7)
CT = [-.1, 4.6, 1.85]            # sợi tre trong chai treo giữa lán
PH = (-3.3, 1.3)                 # phên vẽ than
NIGHT = dict(dem=1, dem_exp=-1.0, dem_op=.32, am=0)
LIT = dict(dem=1, dem_exp=-.6, dem_op=.2, am=.12, chai_treo=1, day_dien=1, may_guong=1, quay_guong=1, den=CT, den_r=.9)
D52 = dict(chai_treo=1, day_dien=1, may_guong=1, gop=1, dau_chan=1, dep=1, phen_rach=1)   # sáng 52
D52b = dict(chai_treo=1, day_dien=1, may_guong=1, gop=1, phen_xoa=1)                      # sau khi lau phên
N52 = dict(LIT, gop=1, phen_xoa=1, chuong=1)                                              # đêm 52, đèn sáng
N52x = dict(NIGHT, chai_treo=1, day_cat=1, may_vo=1, gop=1, phen_xoa=1, chuong=1)         # đêm 52 sau khi bị phá
D53 = dict(chai_treo=1, day_cat=1, may_vo=1, gop=1, phen_xoa=1, chuong=1)                 # sáng 53, máy hỏng
D53f = dict(chai_treo=1, day_dien=1, may_guong=1, hop_may=1, gop=1, phen_xoa=1, chuong=1) # chiều 53, đã sửa + hộp khoá
N53 = dict(LIT, hop_may=1, gop=1, phen_xoa=1, chuong=1)
CAO_IN = lambda x, y, l=30: goc.c3((x, y - 2.0, 2.3), (x, y + .3, .4), (x + .2, y - 1.7, 2.25), (x, y + .3, .4), l, l + 4)
DTA = lambda dx=0, dy=0, z=.82, xa=.75, cao=.45, l=40: goc.dac_ta(TB[0] + dx, TB[1] + dy, z, xa, cao, l)
TEN = ['Dấu chân lạ (bờ lạch, sáng ngày 52)', 'Góc phên bị rạch (lán xưởng)', 'Cái bãi biết tự kêu (quanh guồng, chiều 52)',
       'Hai bóng đen (đêm 52)', 'Máy phát nằm lăn (bờ lạch, sáng 53)', 'Mò nam châm (lòng lạch)', 'Quấn lại từng vòng (bàn thử, ngày 53)',
       'Đèn sáng lại (tối ngày 53)', 'Cái máy chép ở làng Đông (khuya 53)']
P = [
 [
  dict(say='Tôi là người xuyên không vào thân anh Tràng.', b3=dict(D52), c3=goc.toan(5.4, 2.4, xa=9.5, cao=3.2, lech=-2.2, day=3.5),
       cast=[C('toi', (5.6, 3.2), expr='angry', act=[[0, 'lac']])], kb=K('Tràng đứng bên giá máy phát ở bờ lạch', 'Tràng nhìn xuống đất', mt='sáng sớm, sương', am='nước chảy, guồng kẽo kẹt')),
  dict(say='Tập trước, cả làng kéo đến xem đèn. Rồi đêm ấy, có kẻ lén rạch mất góc phên vẽ.', b3=dict(D52), c3=goc.trung(5.8, 3.2, lech=-.9, xa=4.4),
       cast=[C('toi', (5.6, 3.2), expr='normal', act=[[0, 'gat']])], kb=K('Tràng bên giá máy', 'Tràng quay lại', mt='sáng sớm', am='nhạc mở')),
  dict(say='Sáng ngày năm mươi hai, tôi ngồi xổm bên giá máy phát, nhìn những dấu chân lạ.', b3=dict(D52), c3=goc.nghieng(6.0, 3.5, ben=-1, xa=3.6),
       cast=[C('toi', (5.5, 3.4), pose='cui', px=[[0, 'cui']], expr='normal')], kb=K('Tràng ngồi xổm soi dấu chân', 'Tràng chạm tay xuống đất', mt='sáng', am='')),
  dict(say='Dấu chân to, gót lún sâu, đi thẳng từ bụi tre đến chỗ cái máy.', b3=dict(D52), c3=goc.dac_ta(7.6, 3.3, .02, 2.2, 1.5, 30),
       cast=[], kb=K('đặc tả hàng dấu chân từ bụi tre tới giá máy', 'dấu chân dẫn về giá máy', mt='sáng', am='nhạc căng')),
  dict(say='Bác Thọ ướm chân mình vào, lắc đầu. Bác bảo, người xóm mình đói, chẳng ai đạp đất sâu thế.', b3=dict(D52), c3=goc.can(7.2, 3.1, lech=.5),
       cast=[C('tho', (7.2, 3.1), expr='angry', act=[[0, 'lac']])], kb=K('cận bác Thọ ướm chân', 'bác lắc đầu', mt='sáng', am='')),
  dict(say='Lù nhặt được một chiếc dép quai ở mép bụi tre, quai vải đỏ còn mới.', b3=dict(D52), c3=goc.trung(6.8, 2.1, lech=.8, xa=4.4),
       cast=[C('lu', (6.4, 2.0), pose='cui', px=[[0, 'cui']], expr='surprised', act=[[1, 'nhay']])], kb=K('Lù cúi nhặt dép ở mép bụi tre', 'Lù giơ dép lên', mt='sáng', am='lá tre xào xạc')),
  dict(say='Cả xóm ngụ cư này, chưa ai có tiền mua một chiếc dép như thế.', b3=dict(D52), c3=goc.dac_ta(7.0, 2.2, .03, .9, .6, 40),
       cast=[], kb=K('đặc tả chiếc dép quai đỏ', 'dép nằm trên đất', mt='sáng', am='')),
 ],
 [
  dict(say='Tôi quay vào lán, đứng trước tấm phên bị rạch.', b3=dict(D52, dep=0), c3=goc.trung(-2.7, .6, lech=1.2, xa=4.0),
       cast=[C('toi', (-1.9, .3), expr='angry', act=[[1, 'lac']])], kb=K('Tràng đứng trước phên rạch', 'Tràng nhìn góc rách', mt='sáng', am='')),
  dict(say='Góc mất là góc vẽ cái đèn, có cả cuộn dây và thỏi nam châm.', b3=dict(D52, dep=0), c3=goc.dac_ta(PH[0], PH[1], 1.25, 1.8, .2, 34),
       cast=[], kb=K('đặc tả phên bị rạch góc', 'góc rách đen ngòm', mt='sáng', am='')),
  dict(say='Thị lo lắng hỏi, người ta chép được rồi thì mình làm sao.', b3=dict(D52, dep=0), c3=goc.nghieng(-1.2, .4, ben=1, xa=3.4),
       cast=[C('thi', (-.4, .3), face=-1, expr='sad'), C('toi', (-1.9, .3), expr='normal')], kb=K('thị hỏi Tràng', 'Tràng nghe', 'Tràng', 'sáng', '')),
  dict(say='Tôi bảo, hình thì chép được. Còn cái hiểu vì sao nó sáng thì không ai chép được.', b3=dict(D52, dep=0), c3=goc.can(-1.9, .3, lech=-.5),
       cast=[C('toi', (-1.9, .3), tay='chi', expr='normal', act=[[1, 'gat']])], kb=K('cận Tràng nói', 'Tràng chỉ lên đầu', mt='sáng', am='')),
  dict(say='Bọc dây thế nào, hầm sợi tre bao lâu, đậy chai ra sao, những thứ ấy nằm trong đầu mình.', b3=dict(D52, dep=0), c3=goc.thap(-1.9, .3),
       cast=[C('toi', (-1.9, .3), expr='happy', act=[[0, 'gat']])], kb=K('góc thấp Tràng quả quyết', 'Tràng mỉm cười', mt='sáng', am='')),
  dict(say='Tôi lấy giẻ ướt lau sạch phên, vá lại góc rách, chỉ vẽ lại cái guồng xay thóc.', b3=dict(D52b), c3=goc.trung(-2.9, .6, lech=-1.0, xa=3.8),
       cast=[C('toi', (-1.9, .4), tay='chi', expr='normal', act=[[0, 'dap']])], kb=K('Tràng lau phên, vẽ lại guồng', 'phên chỉ còn hình guồng', mt='sáng', am='giẻ chà phên')),
  dict(say='Những điều cốt yếu, thị khắc bằng dấu riêng lên thẻ tre, khâu vào trong vạt áo.', b3=dict(D52b), c3=goc.can(-.4, .3, lech=.5),
       cast=[C('thi', (-.4, .3), expr='happy', act=[[0, 'dap']])], kb=K('cận thị khâu thẻ tre vào vạt áo', 'thị vỗ vạt áo', mt='sáng', am='')),
 ],
 [
  dict(say='Bác Thọ đập bàn, bảo phải canh. Đêm nay bác thức, Lù thức, hai anh em đầu ngõ thức.', b3=dict(D52b), c3=goc.trung(-.3, .6, lech=-.8, xa=4.2),
       cast=[C('tho', (-.95, .65), expr='angry', act=[[0, 'dap']]), C('toi', (.4, .4), face=-1, expr='normal')], kb=K('bác Thọ đập bàn thử', 'Tràng nghe', 'Tràng', 'trưa', 'cộp')),
  dict(say='Tôi bảo, người thì phải ngủ. Mình làm cho cái bãi này biết tự kêu.', b3=dict(D52b), c3=goc.can(.4, .4, lech=.5),
       cast=[C('toi', (.4, .4), expr='happy', act=[[0, 'lac'], [1, 'gat']])], kb=K('cận Tràng nói', 'Tràng cười', mt='trưa', am='')),
  dict(say='Chiều ấy, chúng tôi đóng bốn cọc tre quanh guồng, căng một sợi dây gai thấp sát mặt đất.', b3=dict(D52b, chuong=1), c3=goc.toan(6.8, 2.6, xa=9.0, cao=3.2, lech=-1.8, day=3),
       cast=[C('toi', (4.4, 2.7), do='bua', expr='normal', act=[[0, 'dap']]), C('lu', (6.0, 2.4), expr='happy', act=[[1, 'dap']]), C('tho', (8.0, 2.5), expr='normal', act=[[0, 'dap']])],
       kb=K('toàn cảnh đóng cọc, căng dây quanh guồng', 'dây gai căng sát đất', 'Lù, bác Thọ', 'chiều', 'tiếng vồ đóng cọc')),
  dict(say='Đầu dây buộc vào một chùm ống tre khô treo trên cọc.', b3=dict(D52b, chuong=1), c3=goc.dac_ta(6.6, 3.0, .85, 1.6, .3, 36),
       cast=[], kb=K('đặc tả chùm ống tre báo động', 'ống tre đung đưa', mt='chiều', am='lốc cốc khẽ')),
  dict(say='Bé Tí chạy thử qua. Chân vướng dây, chùm ống tre khua lốc cốc vang cả bãi.', b3=dict(D52b, chuong=1), c3=goc.lia(5.2, 7.4, y=2.7, xa=4.6),
       cast=[C('be', (5.0, 2.6), wto=(7.6, 2.9), mv=.6, run=1, s=.75, expr='happy', act=[[1, 'nhay']])], kb=K('bé Tí chạy vướng dây, máy lia theo', 'ống tre khua', mt='chiều', am='lốc cốc')),
  dict(say='Bé Tí cười khanh khách, đòi chạy thêm lần nữa.', b3=dict(D52b, chuong=1), c3=goc.can(7.6, 2.9, lech=-.4, xa=2.4),
       cast=[C('be', (7.6, 2.9), s=.75, expr='happy', act=[[0, 'nhay']])], kb=K('cận bé Tí cười', 'bé nhảy cẫng', mt='chiều', am='tiếng cười trẻ con')),
  dict(say='Còn cái máy phát, tôi định sáng mai đóng cho nó một cái hộp gỗ. Tôi đã chậm mất một đêm.', b3=dict(D52b, chuong=1), c3=goc.trung(5.8, 3.2, lech=.9, xa=4.2),
       cast=[C('toi', (5.3, 3.2), expr='sad', act=[[1, 'lac']])], kb=K('Tràng nhìn máy phát trên giá', 'Tràng thở dài', mt='chiều tà', am='nhạc trầm')),
 ],
 [
  dict(say='Đêm ấy trời không trăng. Đèn trong lán vẫn sáng, guồng vẫn kẽo kẹt quay.', b3=dict(N52), c3=goc.toan(2.0, 2.2, xa=10, cao=3.4, lech=-2.0, day=3),
       cast=[C('lu', (.4, 2.4), pose='ngoi', expr='sleepy', act=[[1, 'gat']])], kb=K('toàn cảnh đêm, lán sáng đèn', 'Lù ngồi canh', mt='đêm, quầng vàng', am='guồng kẽo kẹt, dế')),
  dict(say='Quá nửa đêm, chùm ống tre bỗng khua loạn lên.', b3=dict(N52, dem_exp=-1.0, dem_op=.32, am=0), c3=goc.dac_ta(6.6, 3.0, .85, 1.4, .2, 38),
       cast=[], kb=K('đặc tả ống tre khua trong đêm', 'ống tre lắc mạnh', mt='đêm', am='lốc cốc dồn dập')),
  dict(say='Lù bật dậy, vớ cái gậy, hét to gọi bác Thọ.', b3=dict(N52), c3=CAO_IN(.4, 2.4),
       cast=[C('lu', (.4, 2.4), do='gay', expr='scared', act=[[0, 'nhay']])], kb=K('góc cao: Lù bật dậy cầm gậy', 'Lù hét', mt='đêm', am='tiếng hét')),
  dict(say='Hai bóng đen đang lúi húi bên giá máy. Một tiếng rắc khô khốc vang lên.', b3=dict(N52, dem_exp=-1.0, dem_op=.32, am=0), c3=goc.trung(6.4, 3.3, lech=-1.2, xa=5.0),
       cast=[C('bn', (5.6, 3.6), pose='cui', expr='angry', act=[[1, 'dap']]), C('bn', (7.2, 3.3), expr='angry', tag=False)], kb=K('hai bóng đen phá máy phát', 'giá máy đổ', 'bóng người lạ', 'đêm', 'rắc')),
  dict(say='Ngọn đèn trong lán tắt phụt. Cả bãi bồi tối om.', b3=dict(N52x), c3=goc.dac_ta(CT[0], CT[1], 1.85, 1.8, .1, 36),
       cast=[], kb=K('đặc tả chai treo tắt', 'đèn tắt', mt='đêm tối om', am='nhạc hụt')),
  dict(say='Bác Thọ cầm bó đuốc chạy ra. Hai cái bóng nhảy qua dây gai, lao vào bụi tre.', b3=dict(N52x), c3=goc.lia(6.6, 8.8, y=3.0, xa=5.4),
       cast=[C('bn', (6.4, 3.5), wto=(9.8, 2.6), mv=.5, run=1, expr='scared'), C('bn', (7.2, 3.3), wto=(10.4, 3.0), mv=.5, run=1, expr='scared', tag=False),
             C('tho', (5.0, 2.2), wto=(6.4, 2.3), mv=.6, run=1, expr='angry')], kb=K('hai bóng chạy vào bụi tre, bác Thọ đuổi, máy lia theo', 'bóng mất hút', 'bác Thọ', 'đêm', 'chân chạy, lá tre')),
  dict(say='Lù đuổi đến mép tre thì tôi gọi giật lại, không cho nó đuổi vào chỗ tối.', b3=dict(N52x), c3=goc.nghieng(7.8, 2.4, ben=-1, xa=3.6),
       cast=[C('lu', (8.4, 2.4), do='gay', expr='angry'), C('toi', (7.0, 2.3), tay='chi', expr='scared', act=[[0, 'lac']])], kb=K('Tràng gọi Lù lại', 'Lù dừng ở mép tre', 'Lù', 'đêm', '')),
  dict(say='Đồ mất thì còn làm lại được. Người thì không.', b3=dict(N52x), c3=goc.can(7.0, 2.3, lech=.5),
       cast=[C('toi', (7.0, 2.3), expr='sad', act=[[0, 'gat']])], kb=K('cận Tràng trong đêm', 'Tràng đặt tay lên vai Lù', mt='đêm', am='nhạc trầm')),
 ],
 [
  dict(say='Sáng ra, cả xóm kéo đến bờ lạch.', b3=dict(D53), c3=goc.toan(5.4, 2.2, xa=9.5, cao=3.2, lech=-2.0, day=3),
       cast=[C('toi', (5.0, 3.0), expr='sad', tag=False), C('tho', (2.6, 3.0), expr='angry', tag=False), C('me', (3.6, 2.4), expr='sad', tag=False),
             C('thi', (4.2, 1.7), expr='sad', tag=False), C('bh', (7.8, 2.2), expr='scared', tag=False), C('mo', (6.4, 1.6), expr='sad', tag=False), C('lu', (6.6, 2.9), expr='sad', tag=False)],
       kb=K('toàn cảnh dân xóm quanh máy phát bị phá', 'mọi người đứng lặng', 'bác Thọ, bà cụ Tứ, thị, bà hàng nước, ông mõ, Lù', 'sáng ngày 53', 'tiếng xì xào')),
  dict(say='Giá gỗ bị đạp đổ. Máy phát lật nghiêng dưới đất, dây mây bị cắt đứt.', b3=dict(D53), c3=goc.dac_ta(5.9, 4.3, .2, 2.0, 1.1, 32),
       cast=[], kb=K('đặc tả giá đổ, máy lật, dây mây đứt', 'máy nằm im', mt='sáng', am='nước chảy')),
  dict(say='Cuộn dây đồng bị giật bung ra từng vòng. Thỏi nam châm thì không thấy đâu.', b3=dict(D53), c3=goc.dac_ta(5.5, 4.1, .05, 1.2, .8, 38),
       cast=[], kb=K('đặc tả dây đồng bung vòng', 'không có nam châm', mt='sáng', am='')),
  dict(say='Sợi dây điện vào lán cũng bị cắt ngang ngay chân cọc tre.', b3=dict(D53), c3=goc.dac_ta(5.1, 3.5, 1.0, 2.4, .3, 30),
       cast=[], kb=K('đặc tả dây điện bị cắt ở cọc tre', 'đầu dây rủ xuống đất', mt='sáng', am='')),
  dict(say='Bà hàng nước mếu máo. Bà bảo, người ta phá thế này thì làng mình còn trông vào đâu.', b3=dict(D53), c3=goc.can(7.8, 2.2, lech=.4),
       cast=[C('bh', (7.8, 2.2), expr='sad', act=[[0, 'run']])], kb=K('cận bà hàng nước mếu máo', 'bà lau nước mắt', mt='sáng', am='')),
  dict(say='Mẹ tôi chống gậy, không nói gì, chỉ nhìn mãi cái máy nằm lăn dưới đất.', b3=dict(D53), c3=goc.can(3.6, 2.4, lech=.4),
       cast=[C('me', (3.6, 2.4), do='gay', expr='sad')], kb=K('cận bà cụ Tứ lặng nhìn', 'bà cúi đầu', mt='sáng', am='')),
  dict(say='Đúng lúc ấy, quản Tuất đi ngang qua bãi, dừng lại, nhìn xuống và cười.', b3=dict(D53), c3=goc.lia(-.4, 2.0, y=-1.2, xa=5.0),
       cast=[C('tu', (-1.0, -1.2), wto=(2.0, -1.2), mv=.7, do='so', expr='happy')], kb=K('quản Tuất đi ngang, máy lia theo', 'hắn dừng lại cười', mt='sáng', am='bước chân')),
  dict(say='Hắn bảo, tao đã bảo đèn ma không sáng được lâu mà.', b3=dict(D53), c3=goc.can(2.0, -1.2, lech=.5),
       cast=[C('tu', (2.0, -1.2), face=1, expr='happy', act=[[0, 'lac']])], kb=K('cận quản Tuất cười nhạt', 'hắn lắc đầu', mt='sáng', am='')),
  dict(say='Bác Thọ siết nắm tay, định xông lên. Tôi giữ tay bác lại.', b3=dict(D53), c3=goc.trung(3.2, 1.0, lech=-.8, xa=4.2),
       cast=[C('tho', (3.8, 1.2), wto=(3.2, .6), mv=.4, expr='angry', act=[[0, 'nhay']]), C('toi', (2.0, 1.0), tay='chi', expr='normal')], kb=K('bác Thọ định xông lên, Tràng giữ lại', 'bác dừng', 'Tràng', 'sáng', '')),
  dict(say='Tôi bảo, hắn chỉ mong mình nổi nóng. Mình mà đánh nhau, hắn có cớ dỡ cả xưởng.', b3=dict(D53), c3=goc.nghieng(2.6, .8, ben=1, xa=3.4),
       cast=[C('toi', (2.0, 1.0), expr='normal', act=[[1, 'lac']]), C('tho', (3.3, .6), face=-1, expr='angry')], kb=K('Tràng nói nhỏ với bác Thọ', 'bác Thọ buông tay', 'bác Thọ', 'sáng', '')),
 ],
 [
  dict(say='Việc đầu tiên là tìm thỏi nam châm. Không có nó, máy phát chỉ là đống gỗ với đồng.', b3=dict(D53), c3=goc.can(4.8, 3.2, lech=-.5),
       cast=[C('toi', (4.8, 3.2), expr='normal', act=[[0, 'gat']])], kb=K('cận Tràng bên bờ lạch', 'Tràng nhìn xuống nước', mt='sáng', am='nước chảy')),
  dict(say='Chắc kẻ phá đã ném nó xuống lạch. Nước đục thế này, lặn mò cả ngày chưa chắc thấy.', b3=dict(D53), c3=goc.trung(5.4, 3.2, lech=1.0, xa=4.4),
       cast=[C('toi', (4.8, 3.2), expr='normal'), C('lu', (6.2, 3.3), face=-1, expr='sad', act=[[1, 'lac']])], kb=K('Tràng và Lù nhìn lạch', 'Lù lắc đầu', 'Lù', 'sáng', '')),
  dict(say='Tôi buộc một lưỡi cuốc sắt vào sợi dây gai, thả xuống nước, kéo dọc lòng lạch.', b3=dict(D53), c3=goc.lia(4.4, 6.4, y=3.3, xa=4.6),
       cast=[C('toi', (4.4, 3.3), wto=(6.6, 3.4), mv=.8, do='cuoc', expr='normal')], kb=K('Tràng kéo dây cuốc dọc bờ lạch, máy lia theo', 'Tràng bước chậm', mt='sáng', am='nước róc rách')),
  dict(say='Nam châm hút sắt. Nó nằm đâu, lưỡi cuốc đi qua là sẽ hút nó dính vào.', b3=dict(D53), c3=goc.thap(6.6, 3.4),
       cast=[C('toi', (6.6, 3.4), do='cuoc', expr='happy', act=[[1, 'gat']])], kb=K('góc thấp Tràng giải thích', 'Tràng gật', mt='sáng', am='')),
  dict(say='Kéo đến lần thứ bảy, Lù reo lên.', b3=dict(D53), c3=goc.can(5.6, 3.3, lech=.5),
       cast=[C('lu', (5.6, 3.3), expr='surprised', act=[[0, 'nhay']])], kb=K('cận Lù reo', 'Lù nhảy cẫng', mt='trưa', am='tiếng reo')),
  dict(say='Thỏi nam châm đỏ dính chặt vào lưỡi cuốc, còn nhỏ nước tong tong.', b3=dict(D53, mo_nam=1), c3=goc.dac_ta(5.3, 3.85, .05, .9, .6, 40),
       cast=[], kb=K('đặc tả nam châm dính lưỡi cuốc', 'nước nhỏ giọt', mt='trưa', am='nhạc bật')),
 ],
 [
  dict(say='Cuộn dây thì phải quấn lại từ đầu, từng vòng một, không để hai vòng đồng trần chạm vào nhau.', b3=dict(D53, cuon=1, may=1), c3=goc.trung(.6, .8, lech=-.8, xa=4.4),
       cast=[C('thi', L1, expr='normal', act=[[0, 'dap']]), C('toi', R1, face=-1, expr='normal', act=[[1, 'gat']])], kb=K('thị và Tràng bên bàn thử', 'thị bắt đầu quấn', 'Tràng', 'trưa', '')),
  dict(say='Thị gọi mẹ bé Tí và mấy chị trong xóm, đứng kín quanh bàn thử.', b3=dict(D53, cuon=1, may=1), c3=goc.cao(.6, .4),
       cast=[C('thi', L1, expr='happy', act=[[0, 'dap']]), C('bm', (2.3, .5), expr='happy', act=[[1, 'dap']]), C('d3', (.6, -.6), expr='happy', act=[[0, 'dap']]),
             C('bh', (1.9, -.7), expr='normal', act=[[2, 'dap']])], kb=K('góc cao: các chị quanh bàn thử', 'tay quấn chỉ', 'mẹ bé Tí, dân làng, bà hàng nước', 'trưa', 'tiếng chuyện trò')),
  dict(say='Bác Thọ đem cái nồi đồng thủng và đoạn xích đồng làng góp, nấu chảy, kéo thêm dây.', b3=dict(D53), c3=goc.trung(-2.4, 3.2, lech=1.6, xa=4.2),
       cast=[C('tho', (-2.75, 3.55), do='kim', expr='normal', act=[[0, 'dap'], [1, 'dap']]), C('lu', (-1.0, 3.6), do='bua', expr='normal', act=[[1, 'dap']])], kb=K('bác Thọ kéo dây đồng bên lò', 'Lù giữ búa', 'Lù', 'trưa', 'búa gõ, lò phì phò')),
  dict(say='Mỗi sải dây, các chị quấn chỉ tẩm sáp ong, rồi mới quấn vào lõi.', b3=dict(D53, cuon=1, may=1), c3=DTA(.25, -.27, xa=.8, cao=.45, l=40),
       cast=[], kb=K('đặc tả cuộn dây quấn chỉ sáp ong', 'cuộn dây dày dần', mt='chiều', am='')),
  dict(say='Bác Thọ với Lù đóng cho máy phát một cái hộp gỗ có khoá sắt. Quanh giá, cắm cọc tre vót nhọn.', b3=dict(D53f), c3=goc.trung(6.0, 3.6, lech=-.9, xa=4.6),
       cast=[C('tho', (5.0, 3.3), do='bua', expr='normal', act=[[0, 'dap']]), C('lu', (7.0, 3.1), expr='happy')], kb=K('hộp gỗ khoá quanh máy phát', 'bác Thọ đóng đinh cuối', 'Lù', 'chiều', 'tiếng búa')),
  dict(say='Chìa khoá, tôi đưa cho mẹ tôi giữ.', b3=dict(D53f), c3=goc.nghieng(4.2, 2.4, ben=1, xa=3.4),
       cast=[C('toi', (4.9, 2.4), tay='chi', expr='happy'), C('me', (3.6, 2.4), expr='surprised')], kb=K('Tràng trao chìa khoá cho mẹ', 'bà cụ Tứ nhận', 'bà cụ Tứ', 'chiều', '')),
  dict(say='Mẹ tôi buộc chìa vào dải yếm, vỗ vỗ mấy cái, bảo, để mẹ giữ cho.', b3=dict(D53f), c3=goc.can(3.6, 2.4, lech=.5),
       cast=[C('me', (3.6, 2.4), expr='happy', act=[[0, 'gat'], [1, 'gat']])], kb=K('cận bà cụ Tứ buộc chìa khoá', 'bà mỉm cười', mt='chiều', am='nhạc ấm')),
 ],
 [
  dict(say='Tối ngày năm mươi ba, Lù rút cái chèn gỗ khỏi guồng.', b3=dict(N53, quay_guong=0, den=0), c3=goc.trung(6.4, 3.3, lech=.6, xa=4.4),
       cast=[C('lu', (5.4, 3.3), pose='cui', px=[[0, 'cui']], expr='happy', act=[[0, 'dap']])], kb=K('Lù rút chèn guồng', 'guồng quay', mt='tối', am='nước ào')),
  dict(say='Máy phát trong hộp gỗ lại kêu vù vù.', b3=dict(N53), c3=goc.dac_ta(6.0, 4.75, 1.0, 1.7, .5, 36),
       cast=[], kb=K('đặc tả hộp gỗ khoá, máy quay bên trong', 'dây mây chạy', mt='tối', am='máy vù vù')),
  dict(say='Sợi tre trong chai đỏ lên, rồi vàng rực giữa xà lán.', b3=dict(N53, den_r=.3), c3=goc.dac_ta(CT[0], CT[1], 1.85, 2.0, 0, 34),
       cast=[], kb=K('đặc tả chai treo sáng', 'đèn sáng đều', mt='trong lán, quầng vàng', am='nhạc bật')),
  dict(say='Người xóm ngồi quanh sân. Không ai reo, chỉ thở ra một hơi thật dài.', b3=dict(N53), c3=goc.toan(.6, 1.2, xa=9.0, cao=3.0, lech=-1.5, day=2.5),
       cast=[C('me', (-2.4, 2.6), pose='ngoi', expr='happy', tag=False), C('thi', (-1.0, .2), pose='ngoi', expr='happy', tag=False), C('bm', (.3, .0), pose='ngoi', expr='happy', tag=False),
             C('bh', (1.6, -.2), pose='ngoi', expr='happy', tag=False), C('mo', (2.9, .0), pose='ngoi', expr='happy', tag=False), C('tho', (4.2, .3), pose='ngoi', expr='happy', tag=False),
             C('lu', (1.0, 2.8), pose='ngoi', expr='happy', tag=False)], kb=K('toàn cảnh tối, người ngồi quanh sân dưới đèn', 'mọi người thở phào', 'bà cụ Tứ, thị, mẹ bé Tí, bà hàng nước, ông mõ, bác Thọ, Lù', 'đêm, quầng vàng', 'guồng kẽo kẹt')),
 ],
 [
  dict(say='Khuya, ông lái đò chèo sang từ bến bên kia, kể một chuyện lạ.', b3=dict(N53, den_r=.4), c3=goc.lia(5.2, 2.8, y=.2, xa=4.8),
       cast=[C('ld', (5.4, .2), wto=(2.6, .2), mv=.7, expr='surprised')], kb=K('ông lái đò đi vào sân, máy lia theo', 'ông dừng lại', mt='khuya', am='mái chèo, bước chân')),
  dict(say='Lò rèn làng Đông vừa được nhà ông Chánh thuê làm một cái máy y hệt máy tôi.', b3=dict(N53, den_r=.4), c3=goc.can(2.6, .2, lech=.5),
       cast=[C('ld', (2.6, .2), face=-1, expr='surprised', act=[[0, 'gat']])], kb=K('cận ông lái đò kể', 'ông chỉ về phía làng Đông', mt='khuya, ánh vàng', am='')),
  dict(say='Máy làm xong, quay cả buổi chiều mà đèn không sáng. Cuộn dây nóng ran, bốc khói khét lẹt.', b3=dict(N53, den_r=.4), c3=goc.trung(1.8, .4, lech=-.8, xa=4.2),
       cast=[C('ld', (2.6, .2), face=-1, expr='happy', act=[[1, 'lac']]), C('toi', (1.1, .5), expr='surprised')], kb=K('ông lái đò kể, Tràng nghe', 'Tràng nhướn mày', 'Tràng', 'khuya', '')),
  dict(say='Tôi hiểu ngay. Họ quấn dây đồng trần, các vòng chạm nhau, dòng điện chạy tắt, chẳng tới được ngọn đèn.', b3=dict(N53, den_r=.4), c3=goc.can(1.1, .5, lech=-.5),
       cast=[C('toi', (1.1, .5), expr='happy', act=[[0, 'gat']])], kb=K('cận Tràng hiểu ra', 'Tràng mỉm cười', mt='khuya', am='')),
  dict(say='Góc phên ấy chỉ có nét than. Lớp chỉ tẩm sáp ong thì không ai vẽ lên phên cả.', b3=dict(N53, den_r=.4), c3=goc.thap(1.1, .5),
       cast=[C('toi', (1.1, .5), tay='chi', expr='happy', act=[[1, 'gat']])], kb=K('góc thấp Tràng nói', 'Tràng chỉ vào cuộn dây', mt='khuya', am='')),
  dict(say='Bác Thọ cười khà khà, lần đầu tiên kể từ sáng đến giờ.', b3=dict(N53, den_r=.4), c3=goc.can(4.2, .3, lech=.4),
       cast=[C('tho', (4.2, .3), pose='ngoi', expr='happy', act=[[0, 'gat'], [1, 'gat']])], kb=K('cận bác Thọ cười', 'bác vỗ đùi', mt='khuya', am='tiếng cười')),
  dict(say='Nhưng tôi biết, Chánh Hợi không dừng ở đây. Hắn càng thua, càng muốn có cho bằng được.', b3=dict(N53, den_r=.4), c3=goc.trung(1.0, .9, lech=.9, xa=4.2),
       cast=[C('toi', (1.1, .5), expr='normal', act=[[1, 'lac']]), C('thi', (-.4, .9), expr='sad')], kb=K('Tràng trầm ngâm, thị bên cạnh', 'thị nắm tay Tràng', 'thị', 'khuya', 'nhạc trầm')),
  dict(say='Tôi nhìn mười cái chai làng góp trên chõng tre.', b3=dict(N53, den_r=.4), c3=goc.dac_ta(2.5, 1.25, .5, 1.7, .7, 34),
       cast=[], kb=K('đặc tả mười cái chai trên chõng', 'chai lấp lánh ánh đèn', mt='khuya, ánh vàng', am='nhạc ấm')),
  dict(say='Đêm mai, những cái chai này sẽ thắp sáng mấy nóc nhà đầu tiên trong xóm.', b3=dict(N53, den_r=.4), c3=goc.can(1.1, .5, lech=-1.2, xa=2.4, l=34),
       cast=[C('toi', (1.1, .5), expr='happy', act=[[0, 'gat']])], kb=K('cận Tràng nhìn về phía xóm', 'Tràng quay đi', mt='khuya', am='nhạc bật, CÒN TIẾP')),
 ],
]

KIEM = ['Nối móc câu tập 22: sáng ngày 52 dấu chân lạ quanh giá máy phát, phên vẽ bị rạch mất một góc; đêm trước Lù thấy bóng người chạy vào bụi tre.',
        'Giữ dữ kiện cũ: chai treo giữa xà (sợi tre hoá than), máy phát trên giá gỗ ở bờ lạch + bánh gỗ to ở trục guồng + dây mây, dây đồng bọc chỉ sáp ong qua cọc tre, nồi đồng thủng + xích đồng + 10 chai làng góp trên chõng, quản Tuất đã nhìn lâu phên vẽ.',
        'Khoa học đúng: nam châm hút sắt → kéo lưỡi cuốc sắt dọc lòng lạch để tìm; cuộn dây phải bọc cách điện, dây đồng trần quấn chạm nhau → chập (dòng đi tắt, cuộn dây nóng, đèn không sáng); dây gai + ống tre báo động là cách làm thủ công hợp năm 1945.',
        'Không có mốc lịch sử thật. Nhân vật hư cấu: Chánh Hợi (chỉ nhắc), quản Tuất, bác Thọ, Lù, bà hàng nước, lò rèn làng Đông (hư cấu). Không bạo lực: kẻ phá bỏ chạy, Tràng không cho đuổi vào chỗ tối, không đánh nhau.',
        'Kiểu hình 2.5D: thêm vật 3D lang1945.pha_hoai (máy phát bị phá, dây cắt, dấu chân, dép quai, chuông ống tre, hộp gỗ khoá, phên lau, nam châm dính lưỡi cuốc).',
        'Móc câu tập 24 «Đêm đầu tiên có điện»: mười cái chai làng góp sẽ thắp sáng mấy nóc nhà đầu tiên trong xóm; Chánh Hợi càng thua càng muốn có.']
SO = ('Ngày 52–53. Sáng 52: dấu chân to gót sâu từ bụi tre tới giá máy phát; Lù nhặt chiếc dép quai vải đỏ còn mới (xóm ngụ cư không ai có); phên bị rạch đúng góc vẽ đèn, cuộn dây, nam châm. '
      'Tràng: hình chép được, cái hiểu thì không (bọc dây, hầm sợi tre, đậy chai); lau phên, vá góc rách, chỉ vẽ guồng xay thóc; thị khắc điều cốt yếu bằng dấu riêng lên thẻ tre, khâu vào vạt áo. '
      'Chiều 52: 4 cọc tre + dây gai thấp quanh guồng nối chùm ống tre báo động (bé Tí chạy thử). Đêm 52: ống tre khua, hai bóng đen đạp đổ giá, lật máy phát, cắt dây mây và dây điện ở cọc tre, ném nam châm xuống lạch; đèn tắt; bỏ chạy vào bụi tre, Tràng không cho Lù đuổi. '
      'Sáng 53: quản Tuất đi ngang cười «đèn ma không sáng được lâu»; Tràng giữ bác Thọ (đánh nhau là cho hắn cớ dỡ xưởng). Mò nam châm bằng lưỡi cuốc sắt buộc dây gai kéo dọc lạch (lần thứ 7 dính). '
      'Quấn lại cuộn dây, mỗi sải bọc chỉ sáp ong (thị, mẹ bé Tí, các chị); bác Thọ nấu nồi đồng thủng + xích đồng kéo thêm dây; hộp gỗ có khoá sắt bao máy phát + cọc tre vót nhọn quanh giá; bà cụ Tứ giữ chìa khoá (buộc dải yếm). '
      'Tối 53 đèn sáng lại. Khuya 53: ông lái đò kể lò rèn làng Đông được nhà Chánh Hợi thuê làm máy y hệt, quay cả chiều không sáng, cuộn dây nóng bốc khói (quấn dây đồng trần → chập). Móc: 10 chai sẽ thắp mấy nóc nhà đầu tiên (tập 24).')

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
          thumb=dict(text='Cỗ máy bị phá', hl='bị phá', sub='Xuyên không – Vợ nhặt', badge=f'TẬP {N}'),
          b3d=dict(set='xuong', ban_thu=1, den_tre=1, gop=1, pha=1, lens_mul=1.0 if LAND else 1.25))
os.makedirs(OUT, exist_ok=True)
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w', encoding='utf-8'), ensure_ascii=False)
if __name__ == '__main__':
    for i, s in enumerate(S):
        for q in re.split(r'(?<=[.?!…])\s+', s['say']):
            if len(q.split()) > 20: print('CÂU DÀI', i, q)
        if i and S[i - 1]['c3'] == s['c3']: print('TRÙNG GÓC', i)
    print(len(S), 'cảnh', sum(len(s['say'].split()) for s in S), 'từ')
