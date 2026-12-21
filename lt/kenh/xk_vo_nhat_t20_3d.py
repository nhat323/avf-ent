"""LIÊN THIÊN 2.5D – Vợ nhặt, Tập 20 «Thử nghiệm ánh sáng» (22/12/2026 lượt 00:23). Ý 16 trong dàn ý của chủ: pin điện, máy phát quay tay, nguyên lý điện cơ bản.
Toàn bộ phóng tác. Bối cảnh 3D 'xuong' + bàn thử ngoài sân (b3d.ban_thu: pin chồng, la bàn, sợi thử, cuộn nam châm điện, máy phát quay tay, phên vẽ than).
Nối tập 19: tối ngày 44 đèn dầu cuối cùng tắt (Chánh Hợi cấm bán dầu cho xóm ngụ cư), máy xay phải dừng; Tràng vẽ guồng → nam châm → cuộn dây → đèn.
Thất bại/sửa: sợi đồng đứt khi kéo (nung lại cho mềm); pin chồng ướt sũng chập qua nước muối (vắt gần khô + nẹp tre); dây trần chạm vòng (thị bọc chỉ tẩm sáp ong);
  máy quay tay: kim rung (điện đổi chiều); sợi thép đỏ lên rồi cháy đứt trong không khí.
Móc câu tập 21 «Ngọn đèn không cần dầu»: sợi đốt phải nằm trong bầu kín không có gió, và phải là sợi tre hóa than.
python3 xk_vo_nhat_t20_3d.py <thu_muc> [landscape] -> spec.json (+ dry.json)
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'b3d'))
import goc
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
LAND = len(sys.argv) > 2 and sys.argv[2] == 'landscape'
N = 20
# CAST chép nguyên từ tập 19 (_khung_tap + lu/tho/mo)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _khung_tap import CAST as _CAST, NAMES
CAST = dict(_CAST)
CAST['lu'] = dict(CAST['lu'], tag='LÙ')
CAST['tho'] = dict(tag='BÁC PHÓ RÈN THỌ', toc='khan', mau_toc='#3a3028', mat='ria', da='#a0704a', ao='#5a5048', quan='#3a3028', tapde=1, khanvai=1)
CAST['mo'] = dict(tag='ÔNG MÕ', toc='khan', mat='ria', ao='#3a3a4a', quan='#cfc4ac')
NAMES = NAMES + ['Thọ']
TENTAP = 'Thử nghiệm ánh sáng'
C = lambda c, w, **k: dict(c=c, w=list(w), **k)
K = lambda hd, kt, nvp='không', mt='theo nền', am='': dict(hd=hd, kt=kt, nvp=nvp, mt=mt, am=am)
TB = (.6, .9)                    # bàn thử
L1, R1, R2, L2 = (-.95, .65), (2.3, .7), (3.6, 1.2), (-2.1, .35)
PH = (-1.95, .75)                # chỗ đứng cạnh phên vẽ
DE_T, DE_L = (-2.75, 3.55), (-1.0, 3.6)   # cạnh đe: bác Thọ, Lù
GU = (7.6, 5.4)
NG = dict(dem=1)
DTA = lambda dx=0, dy=0, z=.82, xa=.75, cao=.45, l=40: goc.dac_ta(TB[0] + dx, TB[1] + dy, z, xa, cao, l)
TEN = ['Đêm không dầu (xưởng, tối ngày 44)', 'Ba thứ phải có (xưởng, sáng ngày 45)', 'Kéo sợi đồng (lò rèn, ngày 45)', 'Cái la bàn của ông lái đò (bàn thử, sáng ngày 46)',
       'Chồng đĩa đồng kẽm (bàn thử, ngày 46)', 'Lần thứ hai (bàn thử, chiều ngày 46)', 'Thỏi nam châm (bàn thử, ngày 47)', 'Cái máy quay tay (bàn thử, chiều ngày 47)',
       'Sợi thép đỏ lên (bàn thử, tối ngày 47)', 'Sợi tre (xưởng, đêm ngày 47)']
P = [
 [
  dict(say='Tôi là người xuyên không vào thân anh Tràng.', b3=dict(NG), c3=goc.toan(.4, 1.0, xa=10, cao=3.4, lech=-2.5, day=4),
       cast=[C('toi', (.0, .4), expr='surprised', act=[[0, 'lac']])], kb=K('Tràng đứng giữa sân xưởng tối, nhìn quanh', 'Tràng đứng yên', mt='trời đêm, guồng quay', am='nước chảy, guồng kẽo kẹt')),
  dict(say='Tập trước, cả làng giữ được bãi bồi. Nhưng Chánh Hợi cấm mọi hàng bán dầu cho xóm ngụ cư.', b3=dict(NG), c3=goc.trung(-1.0, 3.2, lech=1.2),
       cast=[C('thi', (-1.9, 3.2), expr='sad'), C('lu', (-.2, 3.4), do='thung', expr='sad')], kb=K('thị và Lù đứng trong lán tối', 'hai người nhìn nhau', mt='lán tối', am='nhạc trầm')),
  dict(say='Tối ấy, ngọn đèn dầu cuối cùng trong lán tắt phụt. Máy xay đành phải dừng.', b3=dict(NG), c3=goc.can(-.2, 3.4, lech=-.6),
       cast=[C('lu', (-.2, 3.4), do='thung', expr='scared', act=[[0, 'run']])], kb=K('cận Lù ôm thúng trong bóng tối', 'Lù đứng sững', mt='lán tối hẳn', am='tiếng máy xay ngừng')),
  dict(say='Ngoài lạch, cái guồng tre vẫn quay kẽo kẹt trong bóng tối, chẳng cần ai trông.', b3=dict(NG), c3=goc.trung(GU[0] - .5, 3.0, lech=-1.5, xa=6.5, l=28),
       cast=[], kb=K('guồng quay đều trên lạch', 'guồng vẫn quay', mt='nước lấp lánh tối', am='nước ào, guồng kẽo kẹt')),
  dict(say='Tôi lấy than vẽ lên tấm phên. Guồng quay thỏi nam châm, nam châm quay trong cuộn dây đồng.', b3=dict(NG), c3=goc.nghieng(-2.6, 1.0, ben=1, xa=3.8),
       cast=[C('toi', PH, face=-1, tay='chi', expr='normal', act=[[0, 'gat']])], kb=K('Tràng chỉ vào hình vẽ trên phên', 'Tràng quay lại nhìn mọi người', 'không', 'tấm phên vẽ than', 'bút than sột soạt')),
  dict(say='Lù gãi đầu hỏi, nam châm quay thì ra cái gì hả anh.', b3=dict(NG), c3=goc.can(.3, .6, lech=.5),
       cast=[C('lu', (.3, .6), expr='surprised', act=[[0, 'lac']])], kb=K('cận Lù gãi đầu', 'Lù chờ câu trả lời', mt='tối', am='')),
  dict(say='Tôi bảo, ra điện. Thứ ấy làm một sợi dây nóng đỏ lên mà không cần giọt dầu nào.', b3=dict(NG), c3=goc.thap(PH[0], PH[1]),
       cast=[C('toi', PH, expr='happy', tay='chi')], kb=K('góc thấp Tràng nói chắc nịch', 'Tràng gật đầu', mt='tối, sau lưng là phên vẽ', am='nhạc hé mở')),
 ],
 [
  dict(say='Sáng ra, tôi đếm trên đầu ngón tay ba thứ phải có.', c3=goc.toan(.0, 1.2, xa=8.5, lech=2.0, day=3),
       cast=[C('toi', (-.3, .5), expr='normal', act=[[0, 'gat']]), C('tho', (-2.2, 1.0), expr='normal'), C('lu', (1.6, .3), expr='normal')], kb=K('cả nhóm đứng trước xưởng buổi sáng', 'Tràng giơ tay đếm', 'bác Thọ, Lù đứng nghe', 'nắng sớm', 'chim sáng, nước chảy')),
  dict(say='Một là dây đồng thật dài. Hai là nam châm thật khỏe. Ba là thứ để biết có điện hay không.', c3=goc.can(-.3, .5),
       cast=[C('toi', (-.3, .5), tay='chi', expr='normal', act=[[0, 'gat'], [1, 'gat'], [2, 'gat']])], kb=K('cận Tràng đếm từng ngón', 'Tràng dừng ở ngón thứ ba', mt='nắng sớm', am='')),
  dict(say='Bác Thọ cầm cái mâm đồng thủng của nhà ông lão, lật đi lật lại.', c3=goc.trung(-2.2, 1.0, lech=-.8, xa=3.6),
       cast=[C('tho', (-2.2, 1.0), expr='normal', act=[[0, 'lac']]), C('ong', (-3.6, .6), expr='normal')], kb=K('bác Thọ xem mâm đồng thủng', 'bác ngẩng lên', 'ông lão đứng cạnh', 'nắng sớm', '')),
  dict(say='Bác bảo, đồng thì có. Nhưng kéo thành sợi nhỏ như sợi chỉ thì bác chưa làm bao giờ.', c3=goc.can(-2.2, 1.0, lech=.5),
       cast=[C('tho', (-2.2, 1.0), expr='surprised', act=[[.5, 'lac']])], kb=K('cận bác Thọ lắc đầu', 'bác nhìn Tràng', mt='nắng sớm', am='')),
  dict(say='Tôi vạch xuống đất một tấm sắt dày, đục những cái lỗ to rồi nhỏ dần.', c3=goc.cao(-.6, .8),
       cast=[C('toi', (-.6, .8), pose='cui', expr='normal', act=[[0, 'dap']]), C('tho', (-2.2, 1.0), expr='normal')], kb=K('góc cao: Tràng cúi vạch đất', 'hình vạch xong', 'bác Thọ cúi nhìn', 'nắng', 'que vạch đất')),
  dict(say='Sợi đồng kéo qua từng lỗ một, lỗ sau nhỏ hơn lỗ trước. Sợi sẽ dài ra và mảnh dần.', c3=goc.nghieng(-1.3, .9, ben=-1),
       cast=[C('toi', (-.6, .8), expr='normal', tay='chi'), C('tho', (-2.2, 1.0), expr='happy', act=[[1, 'gat']])], kb=K('Tràng giảng, bác Thọ gật', 'bác Thọ xắn tay', mt='nắng', am='')),
 ],
 [
  dict(say='Bác Thọ đốt lò, đục bảy cái lỗ trên tấm sắt. Lỗ cuối bé bằng que tăm.', c3=goc.trung(-2.3, 3.6, lech=1.6),
       cast=[C('tho', DE_T, do='bua', expr='normal', act=[[0, 'dap']])], kb=K('bác Thọ đục lỗ bên đe, lò đỏ phía sau', 'bác giơ tấm sắt lên soi', mt='lò than đỏ', am='búa gõ chan chát')),
  dict(say='Đồng nung đỏ rồi để nguội cho mềm. Lù cầm kìm kéo, mặt đỏ tía tai.', c3=goc.can(DE_L[0], DE_L[1], lech=.6),
       cast=[C('lu', DE_L, do='kim', expr='angry', act=[[0, 'run']])], kb=K('cận Lù gồng kéo kìm', 'Lù nghiến răng', mt='lò đỏ', am='tiếng kim loại rít')),
  dict(say='Sợi đồng chui đến lỗ thứ ba thì đứt đánh tách.', c3=goc.trung(-1.9, 3.6, lech=1.4, xa=4.0),
       cast=[C('tho', DE_T, do='kim', expr='surprised'), C('lu', DE_L, expr='surprised', act=[[0, 'nhay']])], kb=K('sợi đứt, Lù ngã chúi', 'hai người nhìn đoạn dây đứt', mt='lò đỏ', am='tách!')),
  dict(say='Bác Thọ bảo, đồng kéo nhiều thì cứng lại. Phải nung lại mới kéo tiếp được.', c3=goc.can(DE_T[0], DE_T[1], lech=-.5),
       cast=[C('tho', DE_T, do='kim', expr='normal', act=[[0, 'gat']])], kb=K('cận bác Thọ giảng', 'bác quay vào lò', mt='lò đỏ', am='')),
  dict(say='Cứ qua hai lỗ lại nung một lần. Đến chiều, sợi đồng đã dài hơn hai chục sải tay.', c3=goc.lia(-2.6, -.4, y=3.4, xa=5.2),
       cast=[C('lu', (-2.6, 3.4), wto=(-.4, 3.4), mv=.8, do='kim', expr='happy')], kb=K('Lù kéo sợi đồng đi dọc lán, máy lia theo', 'Lù dừng, giơ sợi dây dài', mt='nắng chiều', am='nhạc vui')),
  dict(say='Thị ngồi quấn sợi đồng vào một ống tre, mắt không rời từng vòng.', c3=goc.trung(1.9, .7, lech=.8, xa=3.4),
       cast=[C('thi', (1.9, .7), pose='ngoi', expr='normal', act=[[0, 'dap']])], kb=K('thị ngồi quấn dây vào ống tre', 'thị giơ cuộn dây lên', mt='nắng chiều', am='')),
 ],
 [
  dict(say='Còn chuyện thử điện mới là khó nhất. Mắt người đâu có nhìn thấy điện.', c3=goc.toan(TB[0], TB[1], xa=8.0, lech=-1.6, day=3),
       cast=[C('toi', L1, expr='normal', act=[[0, 'lac']])], kb=K('toàn cảnh bàn thử ngoài sân, Tràng đứng cạnh', 'Tràng chống tay lên bàn', mt='sáng ngày 46', am='')),
  dict(say='Tôi nhớ ông lái đò có cái la bàn, kim lúc nào cũng chỉ về một hướng.', c3=goc.can(L1[0], L1[1], lech=-.4),
       cast=[C('toi', L1, expr='happy', act=[[0, 'gat']])], kb=K('cận Tràng chợt nhớ ra', 'Tràng búng tay', mt='sáng', am='')),
  dict(say='Ông lái đò ôm la bàn đến, dặn đi dặn lại. Của bố ông để lại, vỡ là ông buồn lắm.', c3=goc.lia(4.2, 2.6, y=.9, xa=4.8),
       cast=[C('ld', (4.4, .9), wto=R1, mv=.6, expr='scared')], kb=K('ông lái đò ôm hộp gỗ đi tới bàn', 'ông đứng cạnh bàn, ôm chặt', mt='sáng', am='bước chân trên cát')),
  dict(say='Tôi đặt la bàn lên bàn, căng một đoạn dây đồng ngay trên lưng kim.', b3=dict(day_kim=1), c3=DTA(-.05, -.1),
       cast=[], kb=K('đặc tả la bàn, sợi dây đồng căng ngang trên kim', 'kim đứng yên chỉ hướng bắc', mt='sáng', am='')),
  dict(say='Có điện chạy qua dây, cái kim sẽ quay lệch đi. Đấy là con mắt của mình.', b3=dict(day_kim=1), c3=goc.nghieng(L1[0], L1[1], ben=-1, xa=3.2),
       cast=[C('toi', L1, tay='chi', expr='normal', act=[[1, 'gat']]), C('ld', R1, face=-1, expr='surprised')], kb=K('Tràng giảng, ông lái đò nghe', 'ông lái đò gật gù', mt='sáng', am='')),
 ],
 [
  dict(say='Muốn thử thì phải có điện trước đã. Tôi làm một cái pin chồng.', b3=dict(day_kim=1), c3=goc.trung(.3, .7, lech=-1.0, xa=4.0),
       cast=[C('toi', L1, expr='normal'), C('thi', (2.1, .5), expr='normal')], kb=K('Tràng và thị bên bàn thử', 'thị đặt gói đồ lên bàn', mt='sáng', am='')),
  dict(say='Thị mua ở hàng đồng nát một tấm kẽm lá thợ hàn thiếc bỏ đi.', b3=dict(day_kim=1), c3=goc.can(2.1, .5, lech=.4),
       cast=[C('thi', (2.1, .5), expr='happy', act=[[0, 'gat']])], kb=K('cận thị kể chuyện mua kẽm', 'thị cười', mt='sáng', am='')),
  dict(say='Bác Thọ cắt kẽm, cắt đồng thành những miếng tròn bằng đồng xu.', b3=dict(day_kim=1), c3=goc.trung(-1.1, .6, lech=-.6, xa=3.4),
       cast=[C('tho', (-1.1, .6), do='kim', expr='normal', act=[[0, 'dap']])], kb=K('bác Thọ cắt miếng tròn', 'bác xếp miếng lên bàn', mt='sáng', am='kéo sắt lách cách')),
  dict(say='Một miếng đồng, một miếng kẽm, một miếng vải ngâm nước muối. Cứ thế chồng lên mười tầng.', b3=dict(day_kim=1, pin=1), c3=DTA(-.72, .05, z=.9, xa=.7, cao=.35),
       cast=[], kb=K('đặc tả chồng đĩa đồng–kẽm–vải', 'chồng đủ mười tầng', mt='sáng', am='lách cách')),
  dict(say='Xếp xong, tôi nối hai đầu dây vào. Cả xưởng nín thở nhìn cái kim.', b3=dict(day_kim=1, pin=1), c3=goc.cao(TB[0] - .4, TB[1] - .3),
       cast=[C('toi', L1, pose='cui', expr='normal'), C('thi', R1, expr='surprised'), C('me', (3.4, 1.3), expr='normal')], kb=K('góc cao: mọi người chụm quanh bàn', 'Tràng chạm dây', 'thị, bà cụ Tứ chồm tới', 'sáng', 'im lặng')),
  dict(say='Kim không nhúc nhích.', b3=dict(day_kim=1, pin=1), c3=DTA(-.05, -.1, xa=.6, cao=.4, l=44),
       cast=[], kb=K('đặc tả kim đứng yên', 'kim vẫn yên', mt='sáng', am='một tiếng ve')),
  dict(say='Lù bảo, hay là điện nó sợ ban ngày. Bà cụ Tứ cốc vào đầu nó một cái.', b3=dict(day_kim=1, pin=1), c3=goc.trung(3.0, 1.0, lech=.8, xa=3.8),
       cast=[C('lu', (2.4, .7), expr='surprised'), C('me', (3.8, 1.2), face=-1, expr='angry', act=[[1, 'gat']])], kb=K('Lù nói đùa, bà cụ Tứ cốc đầu', 'Lù ôm đầu', mt='sáng', am='cốc!')),
  dict(say='Tôi sờ chồng đĩa, ướt sũng. Nước muối chảy tràn xuống, nối các tầng với nhau.', b3=dict(day_kim=1, pin=1), c3=goc.can(L1[0], L1[1], lech=.6, l=42),
       cast=[C('toi', L1, expr='sad', act=[[0, 'lac']])], kb=K('cận Tràng nhìn ngón tay ướt', 'Tràng nhíu mày', mt='sáng', am='')),
  dict(say='Điện chạy tắt qua dòng nước muối bên ngoài, chẳng thèm đi vào sợi dây.', b3=dict(day_kim=1, pin=1), c3=DTA(-.72, .05, z=.85, xa=.9, cao=.6, l=36),
       cast=[], kb=K('đặc tả chồng đĩa rỉ nước', 'nước đọng dưới chân chồng', mt='sáng', am='nước nhỏ giọt')),
 ],
 [
  dict(say='Tôi bảo thị vắt vải thật khô, chỉ để hơi ẩm như lá chuối buổi sớm.', b3=dict(day_kim=1, pin=1), c3=goc.trung(1.05, .4, lech=.6, xa=4.4),
       cast=[C('thi', (2.1, .5), expr='normal', act=[[0, 'dap']]), C('toi', (.0, .3), face=1, expr='normal')], kb=K('thị vắt vải bên bàn', 'thị trải vải phẳng', 'Tràng đứng chỉ dẫn', 'chiều', 'nước nhỏ giọt')),
  dict(say='Bác Thọ kẹp chồng đĩa giữa hai nẹp tre cho các tầng áp sát vào nhau.', b3=dict(day_kim=1, pin=1), c3=DTA(-.72, .05, z=.9, xa=.65, cao=.25, l=38),
       cast=[], kb=K('đặc tả nẹp tre ép chồng đĩa', 'chồng đĩa thẳng tắp', mt='chiều', am='dây buộc kẽo kẹt')),
  dict(say='Tôi chạm dây lần nữa. Cái kim giật một cái, quay lệch hẳn sang một bên.', b3=dict(day_kim=1, pin=1, kim='lech', kim_at=1.6), c3=DTA(-.05, -.1, xa=.6, cao=.42, l=44),
       cast=[], kb=K('đặc tả kim la bàn giật lệch', 'kim đứng lệch', mt='chiều', am='tách nhẹ, nhạc bật lên')),
  dict(say='Ông lái đò rụt tay lại như bị bỏng. Ông bảo, nó tự quay, không ai đụng vào.', b3=dict(day_kim=1, pin=1, kim='lech', kim_at=0), c3=goc.can(R1[0], R1[1], lech=.5),
       cast=[C('ld', R1, expr='scared', act=[[0, 'nhay']])], kb=K('cận ông lái đò giật mình', 'ông chỉ vào la bàn', mt='chiều', am='')),
  dict(say='Tôi đổi hai đầu dây cho nhau. Kim quay ngược sang phía bên kia.', b3=dict(day_kim=1, pin=1, kim='lech2', kim_at=1.5), c3=goc.dac_ta(TB[0] - .05, TB[1] - .1, .82, .85, .55, 36),
       cast=[], kb=K('đặc tả kim quay ngược', 'kim đứng lệch phía kia', mt='chiều', am='')),
  dict(say='Thị nói khẽ, vậy là có thật. Có cái gì đó đang chạy trong sợi dây.', b3=dict(day_kim=1, pin=1, kim='lech2', kim_at=0), c3=goc.trung(1.3, .6, lech=1.2, xa=4.2),
       cast=[C('toi', L1, expr='happy'), C('thi', R1, face=-1, expr='happy', act=[[0, 'gat']]), C('ld', R2, face=-1, expr='surprised')], kb=K('thị, Tràng, ông lái đò nhìn nhau', 'mọi người cười', mt='chiều', am='nhạc ấm')),
 ],
 [
  dict(say='Nhưng pin chồng yếu lắm. Được một lúc là vải khô, kẽm xỉn đi. Không thắp nổi một đêm.', b3=dict(day_kim=1, pin=1), c3=goc.can(L1[0], L1[1], lech=-.6),
       cast=[C('toi', L1, expr='sad')], kb=K('cận Tràng trầm ngâm', 'Tràng ngẩng nhìn ra lạch', mt='sáng ngày 47', am='')),
  dict(say='Phải để sông quay ra điện. Muốn thế, cần một thỏi nam châm thật khỏe.', b3=dict(pin=1), c3=goc.trung(GU[0] - 1.5, 2.6, lech=-2.0, xa=6.0, l=28),
       cast=[C('toi', (5.0, 1.4), face=1, expr='normal')], kb=K('Tràng đứng nhìn guồng quay', 'guồng quay đều', mt='sáng', am='nước ào')),
  dict(say='Bác Thọ rèn một thanh thép từ lưỡi dũa gãy, rồi nhúng nước cho cứng.', c3=goc.trung(-2.4, 3.6, lech=2.2, xa=4.0),
       cast=[C('tho', DE_T, do='bua', expr='normal', act=[[0, 'dap']])], kb=K('bác Thọ rèn thanh thép bên đe', 'thép nhúng nước xèo xèo', mt='lò đỏ', am='búa chan chát, xèo')),
  dict(say='Tôi quấn sợi đồng quanh thanh thép, nối vào pin chồng, chạm rồi nhả, mấy chục lần liền.', b3=dict(pin=1, cuon=1), c3=DTA(.25, -.27, z=.8, xa=.55, cao=.3, l=40),
       cast=[], kb=K('đặc tả cuộn dây quanh thanh thép', 'cuộn dây nằm yên', mt='sáng', am='tách tách')),
  dict(say='Thanh thép hút được mũi kim khâu, rồi hút được cả cái đinh nhỏ.', b3=dict(pin=1, cuon=1), c3=goc.can(L1[0], L1[1], lech=.5, l=40),
       cast=[C('toi', L1, expr='happy', act=[[0, 'nhay']])], kb=K('cận Tràng giơ thanh thép', 'Tràng reo lên', mt='sáng', am='cạch – đinh dính vào')),
  dict(say='Nhưng sợi đồng trần quấn sát, các vòng chạm nhau, lúc được lúc không.', b3=dict(pin=1, cuon=1), c3=goc.trung(.0, .6, lech=-.8, xa=3.8),
       cast=[C('toi', L1, expr='sad', act=[[0, 'lac']]), C('thi', (1.4, .2), expr='normal')], kb=K('Tràng lắc đầu, thị đứng xem', 'thị nhìn cuộn dây', mt='sáng', am='')),
  dict(say='Thị nghĩ ra cách. Thị lấy chỉ tẩm sáp ong quấn bọc sợi đồng, vòng nào ra vòng ấy.', b3=dict(pin=1, cuon=1), c3=goc.can(1.9, .7, lech=.4),
       cast=[C('thi', (1.9, .7), pose='ngoi', expr='happy', act=[[0, 'dap']])], kb=K('cận thị bọc chỉ sáp ong', 'thị giơ sợi dây đã bọc', mt='trưa', am='')),
  dict(say='Bà cụ Tứ bảo, việc quấn chỉ thì đàn bà nhà này quen tay hơn đàn ông.', b3=dict(pin=1, cuon=1), c3=goc.nghieng(3.2, 1.0, ben=1, xa=3.6),
       cast=[C('thi', (1.9, .7), pose='ngoi', expr='happy'), C('me', (3.4, 1.1), face=-1, expr='happy', act=[[0, 'gat']])], kb=K('bà cụ Tứ cười nói', 'thị cười theo', mt='trưa', am='tiếng cười')),
 ],
 [
  dict(say='Chiều hôm ấy, chúng tôi lắp cái máy đầu tiên trên khung gỗ mít.', b3=dict(pin=1, may=1), c3=goc.toan(TB[0] + .4, TB[1], xa=7.5, lech=1.8, day=2.5),
       cast=[C('toi', L1, expr='normal'), C('tho', (-2.3, .9), expr='normal'), C('lu', R1, expr='happy'), C('thi', R2, expr='normal')], kb=K('toàn cảnh cả nhóm quanh bàn có máy', 'mọi người đứng quanh', 'bác Thọ, Lù, thị', 'chiều', 'đục gỗ cốc cốc')),
  dict(say='Thỏi nam châm nằm trên trục, ở giữa hai cuộn dây đã bọc chỉ.', b3=dict(pin=1, may=1), c3=DTA(.66, 0, z=.98, xa=1.0, cao=.4, l=38),
       cast=[], kb=K('đặc tả máy: nam châm đỏ giữa hai cuộn dây', 'máy đứng yên', mt='chiều', am='')),
  dict(say='Tay quay qua bánh to bánh nhỏ, như cái máy xay hôm trước, cho nam châm quay thật nhanh.', b3=dict(pin=1, may=1), c3=goc.can(R1[0], R1[1], lech=-.5),
       cast=[C('toi', R1, tay='chi', expr='normal', act=[[0, 'gat']])], kb=K('cận Tràng chỉ vào tay quay', 'Tràng đặt tay lên tay quay', mt='chiều', am='')),
  dict(say='Lù quay. Kim la bàn rung qua rung lại theo từng vòng tay.', b3=dict(pin=1, may=1, quay=1, kim='rung'), c3=goc.dac_ta(TB[0] + .2, TB[1] - .05, .85, 1.35, .7, 30),
       cast=[], kb=K('đặc tả máy quay tít, kim la bàn rung', 'kim vẫn rung', mt='chiều', am='máy vù vù')),
  dict(say='Tôi giải thích, nam châm quay thì điện đổi chiều liên tục. Nên kim rung chứ không lệch hẳn.', b3=dict(pin=1, may=1, quay=1, kim='rung'), c3=goc.trung(.7, .7, lech=-.8, xa=5.0),
       cast=[C('toi', L1, tay='chi', expr='normal', act=[[1, 'gat']]), C('lu', R1, face=-1, expr='happy', act=[[0, 'dap']])], kb=K('Lù quay máy, Tràng giảng', 'Lù vẫn quay', mt='chiều', am='máy vù vù')),
  dict(say='Quản Tuất đi qua bờ bãi, dừng lại cười khẩy. Không dầu thì thắp bằng nước sông à.', b3=dict(pin=1, may=1), c3=goc.trung(4.8, -.6, lech=1.2, xa=4.2),
       cast=[C('tu', (4.8, -.6), face=-1, do='so', expr='happy', act=[[0, 'lac']])], kb=K('quản Tuất đứng trên bờ cười khẩy', 'hắn chắp tay sau lưng', mt='chiều', am='tiếng cười khẩy')),
  dict(say='Tôi không đáp. Tôi chỉ cần hắn nhìn thấy cái kim đang rung.', b3=dict(pin=1, may=1, quay=1, kim='rung'), c3=goc.thap(L1[0], L1[1]),
       cast=[C('toi', L1, expr='normal')], kb=K('góc thấp Tràng điềm tĩnh', 'Tràng quay lại bàn', mt='chiều', am='máy vù vù')),
 ],
 [
  dict(say='Tối đó, tôi nối hai chồng pin, hai mươi tầng, vào một sợi thép mảnh như sợi tóc.', b3=dict(NG, pin=2, may=1, soi='tat'), c3=goc.dac_ta(TB[0] - .45, TB[1] + .05, .92, 1.0, .35, 34),
       cast=[], kb=K('đặc tả hai chồng pin nối vào sợi thép', 'sợi thép căng giữa hai cọc đồng', mt='tối', am='dế kêu')),
  dict(say='Cả nhóm ngồi quanh bàn trong bóng tối, nghe rõ cả tiếng guồng ngoài lạch.', b3=dict(NG, pin=2, may=1, soi='tat'), c3=goc.toan(TB[0], TB[1], xa=7.0, lech=-1.5, day=2),
       cast=[C('toi', L1, pose='ngoi', expr='normal'), C('me', L2, pose='ngoi', expr='normal'), C('thi', R1, pose='ngoi', expr='normal'), C('lu', R2, pose='ngoi', expr='normal')], kb=K('cả nhóm ngồi quanh bàn tối', 'mọi người chờ', 'bà cụ Tứ, thị, Lù', 'đêm', 'guồng kẽo kẹt')),
  dict(say='Tôi chạm dây. Sợi thép đỏ lên, một chấm sáng cam nhỏ xíu giữa sân xưởng.', b3=dict(NG, pin=2, may=1, soi='do', den=[TB[0] + .2, TB[1] + .22, .97], den_r=.05), c3=DTA(.2, .22, z=.95, xa=.8, cao=.25, l=40),
       cast=[], kb=K('đặc tả sợi thép đỏ rực', 'chấm sáng cam', mt='đêm, quầng cam', am='xì nhẹ, nhạc bật')),
  dict(say='Lù kêu lên. Mẹ tôi chắp tay. Thị nắm chặt vạt áo tôi.', b3=dict(NG, pin=2, may=1, soi='do', den=[TB[0] + .2, TB[1] + .22, .97], den_r=.07), c3=goc.trung(.5, .5, lech=.5, xa=4.6),
       cast=[C('toi', L1, pose='ngoi', expr='surprised'), C('thi', (.3, -.1), pose='ngoi', expr='surprised'), C('lu', R1, pose='ngoi', expr='happy', act=[[0, 'nhay']])], kb=K('mọi người sững sờ trong ánh cam', 'thị bám áo Tràng', mt='đêm, quầng cam', am='tiếng reo')),
  dict(say='Chưa đến hai nhịp thở, sợi thép cháy đứt, bốc mùi khét lẹt.', b3=dict(NG, pin=2, may=1, soi='dut'), c3=DTA(.2, .22, z=.95, xa=.7, cao=.3, l=44),
       cast=[], kb=K('đặc tả sợi thép đứt đôi', 'hai đầu đứt nguội đen', mt='đêm tối lại', am='tách, xì')),
  dict(say='Bác Thọ bảo, sắt đỏ gặp gió là cháy. Nó không chịu nổi đâu.', b3=dict(NG, pin=2, may=1, soi='dut'), c3=goc.can(-2.2, .8, lech=-.4),
       cast=[C('tho', (-2.2, .8), expr='sad', act=[[0, 'lac']])], kb=K('cận bác Thọ lắc đầu', 'bác thở dài', mt='đêm', am='')),
 ],
 [
  dict(say='Tôi biết, sợi tóc của cái đèn phải nằm trong một cái bầu kín, không có gió lọt vào.', b3=dict(NG, pin=2, may=1, soi='dut'), c3=goc.nghieng(PH[0], PH[1], ben=1, xa=3.6),
       cast=[C('toi', PH, face=-1, tay='chi', expr='normal', act=[[0, 'gat']])], kb=K('Tràng đứng bên phên vẽ, chỉ vào hình bóng đèn', 'Tràng hạ tay', mt='đêm', am='')),
  dict(say='Và sợi ấy không thể là sắt.', b3=dict(NG, pin=2, may=1, soi='dut'), c3=goc.can(PH[0], PH[1], lech=.4, l=44),
       cast=[C('toi', PH, expr='normal')], kb=K('cận Tràng nói khẽ', 'Tràng nhìn ra ngoài', mt='đêm', am='nhạc lắng')),
  dict(say='Tôi nhìn ra bụi tre bên lạch, nhìn mấy khúc tre bác Thọ đốt thành than trong lò.', b3=dict(NG), c3=goc.lia(-2.0, -6.5, y=2.5, xa=6.5, cao_=2.0),
       cast=[C('toi', (-2.4, .4), face=-1, expr='normal')], kb=K('máy lia từ Tràng sang bụi tre tối', 'máy dừng trên bụi tre', mt='đêm', am='tre kẽo kẹt')),
  dict(say='Tôi nói, ngọn đèn của mình sẽ thắp bằng một sợi tre.', b3=dict(NG), c3=goc.thap(-2.4, .4, xa=2.6),
       cast=[C('toi', (-2.4, .4), expr='happy', act=[[0, 'gat']])], kb=K('góc thấp Tràng nói chắc nịch', 'Tràng mỉm cười', mt='đêm', am='nhạc bật, CÒN TIẾP')),
 ],
]

KIEM = ['Nối móc câu tập 19: tối ngày 44 đèn dầu cuối cùng trong lán tắt (Chánh Hợi cấm bán dầu), máy xay phải dừng; guồng vẫn quay; Tràng vẽ guồng → nam châm → cuộn dây đồng → đèn lên phên.',
        'Giữ dữ kiện cũ: xưởng lán tre bãi bồi cạnh bến, guồng tre bên lạch, bác Thọ có lò rèn + đe, ông lão có mâm đồng, ông lái đò; Lù kéo kìm; bà cụ Tứ hay mắng yêu Lù.',
        'Khoa học đúng: pin chồng đồng–kẽm–vải nước muối (vải ướt sũng chập tầng → hỏng; vắt gần khô + nẹp tre → được); dây có điện làm kim la bàn lệch, đổi đầu dây thì lệch ngược; '
        'cuộn dây có điện từ hoá thanh thép tôi cứng; dây trần chạm vòng → bọc chỉ tẩm sáp ong; nam châm quay trong cuộn dây ra điện xoay chiều → kim rung; sợi thép nóng đỏ cháy đứt trong không khí → cần bầu kín, sợi than tre.',
        'Không có mốc lịch sử thật trong tập (không nêu tên nhà khoa học, năm). Nhân vật hư cấu: Chánh Hợi, quản Tuất (chỉ đi ngang), bác Thọ.',
        'Kiểu hình 2.5D: bối cảnh 3D xưởng + bàn thử điện mới (pin chồng, la bàn, sợi thử, cuộn nam châm điện, máy phát quay tay, phên vẽ than), cảnh đêm (b3.dem).',
        'Móc câu tập 21 «Ngọn đèn không cần dầu»: sợi đốt phải nằm trong bầu kín, và là sợi tre hoá than.']
SO = ('Ngày 44–47. Tối 44 đèn dầu cuối cùng tắt, máy xay dừng. Ngày 45: ba thứ cần (dây đồng, nam châm, cách biết có điện); bác Thọ kéo dây đồng từ mâm đồng thủng của ông lão qua tấm sắt đục 7 lỗ nhỏ dần, '
      'cứ hai lỗ nung lại một lần, đến chiều dài hơn 20 sải tay; thị quấn vào ống tre. Ngày 46: mượn la bàn ông lái đò (của bố ông); thị mua kẽm lá ở hàng đồng nát; pin chồng 10 tầng đồng–kẽm–vải nước muối – '
      'lần 1 kim không nhúc nhích (vải ướt sũng chập); lần 2 vắt gần khô + nẹp tre → kim lệch, đổi đầu dây lệch ngược. Ngày 47: thép từ lưỡi dũa gãy, quấn dây chạm pin nhiều lần → hút được kim khâu, đinh nhỏ; '
      'thị bọc dây bằng chỉ tẩm sáp ong; máy phát quay tay khung gỗ mít, nam châm giữa 2 cuộn dây, bánh to bánh nhỏ → kim la bàn rung (điện xoay chiều); quản Tuất cười khẩy «thắp bằng nước sông à». '
      'Tối 47: pin 20 tầng nối sợi thép mảnh → đỏ lên chưa đến hai nhịp thở rồi cháy đứt. Kết: sợi đốt phải trong bầu kín, không phải sắt – «ngọn đèn của mình sẽ thắp bằng một sợi tre» (tập 21).')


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
          thumb=dict(text='Thử nghiệm ánh sáng', hl='ánh sáng', sub='Xuyên không – Vợ nhặt', badge=f'TẬP {N}'),
          b3d=dict(set='xuong', ban_thu=1, lens_mul=1.0 if LAND else 1.25))
os.makedirs(OUT, exist_ok=True)
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w', encoding='utf-8'), ensure_ascii=False)
if __name__ == '__main__':
    for i, s in enumerate(S):
        for q in re.split(r'(?<=[.?!…])\s+', s['say']):
            if len(q.split()) > 20: print('CÂU DÀI', i, q)
        if i and S[i - 1]['c3'] == s['c3']: print('TRÙNG GÓC', i)
    print(len(S), 'cảnh', sum(len(s['say'].split()) for s in S), 'từ')
