"""LIÊN THIÊN 2.5D – Vợ nhặt, Tập 34 «Người dân đứng về phía ai?» (29/12/2026 lượt 00:23). Ý 30 trong dàn ý của chủ: kêu gọi dựng lại xưởng; hàng trăm người tự nguyện theo.
Toàn bộ phóng tác. Bối cảnh 3D 'xuong' + xom + chay (tro) + VẬT MỚI tập 34 (lang1945.dung_lai): cột tre mới, vì kèo, kèo đôi, kèo gãy, mái tranh trát bùn, vách đất, đống tre mới, bó tranh, hố bùn, đống tro vun, lò sém.
Thất bại/sửa: tranh nhúng bùn đất sét cho khó cháy → nặng, kèo cũ oằn gãy, mảng tranh rơi → thêm kèo xen giữa (kèo đôi), đòn tay dày gấp đôi, bùn trát mỏng một lượt, phơi khô mới lợp, buộc dây gai.
Móc câu tập 35: chạng vạng ngày 165, ông lái đò chở 7 người làng trên mạn ngược sang xin học làm guồng – phía sau còn một đoàn người nữa xuống bến.
python3 xk_vo_nhat_t34_3d.py <thu_muc> [landscape] -> spec.json
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'b3d'))
import goc
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
LAND = len(sys.argv) > 2 and sys.argv[2] == 'landscape'
N = 34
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
TENTAP = 'Người dân đứng về phía ai?'
C = lambda c, w, **k: dict(c=c, w=list(w), **k)
K = lambda hd, kt, nvp='không', mt='theo nền', am='': dict(hd=hd, kt=kt, nvp=nvp, mt=mt, am=am)
XN = dict(dem=1, dem_exp=-.75, dem_op=.24)
PL = dict(chum=1, cat=1, ranh_lua=1)
TRO = dict(PL, chay_xong=1, kho_chay=1, khoi_den=[[-1.6, 4.0, .3, .6]])                          # tro tàn còn khói (sáng 161)
TRON = dict(XN, **PL, chay_xong=1, kho_chay=1, khoi_den=[[-1.6, 4.0, .3, .6]])                     # đêm 160 bên tro
SUONG = dict(TRO, dem=1, dem_exp=-.4, dem_op=.15)                                                  # gà gáy, sương
DON = dict(PL, chay_xong=1, kho_chay=1, tre_moi=1, ho_bun=1, tranh_bo=1)                          # chiều 161: chặt tre, dọn tro, hố bùn
COT = dict(PL, lan_cot=1, lan_keo=1, lo_sem=1, don_tro=1, tre_moi=1, ho_bun=1, tranh_bo=1)        # 164: khung lán mới
GAY = dict(COT, keo_gay=1)
DOI = dict(COT, keo_doi=1)
XONG = dict(DOI, lan_lop=1, vach_dat=1)                                                           # 165: khung xong, mái lợp nửa
XONGT = dict(XONG, dem=1, dem_exp=-.55, dem_op=.2, am=.1)                                         # chạng vạng 165
TEN = ['Đêm bên đống tro (160–161)', 'Chín người đầu tiên', 'Bãi bồi kín người', 'Cuốn sổ nợ', 'Đứng về phía ai',
       'Lán khó cháy', 'Kèo gãy (164)', 'Kèo đôi', 'Chạng vạng ngày 165']
P = [
 [
  dict(say='Tôi là người xuyên không vào thân anh Tràng.', b3=dict(TRON), c3=goc.toan(.5, .4, xa=9.5, cao=3.2, lech=-1.4, day=2),
       cast=[C('toi', (1.4, .0), pose='ngoi', expr='sad', tag=False)], kb=K('toàn cảnh tro tàn lán xưởng trong đêm', 'Tràng ngồi một mình bên tro', 'không', 'đêm 160', 'nhạc mở')),
  dict(say='Tập trước, lán xưởng cháy rụi, tôi nhờ ông mõ rao ai muốn dựng lại thì ra bãi bồi.', b3=dict(TRON), c3=goc.can(1.4, .0, lech=.8, xa=2.6),
       cast=[C('toi', (1.4, .0), pose='ngoi', expr='sad')], kb=K('cận Tràng ngồi bên tro', 'Tràng nhìn đống tro', mt='đêm', am='')),
  dict(say='Cả đêm tôi ngồi đấy, nghe guồng nước ngoài lạch vẫn quay kẽo kẹt.', b3=dict(TRON), c3=goc.dac_ta(7.6, 5.0, 1.6, 6.0, .6, 30),
       cast=[], kb=K('đặc tả guồng nước quay trong đêm', 'guồng quay đều', mt='đêm', am='tiếng guồng kẽo kẹt')),
  dict(say='Gà gáy canh tư, bãi bồi mờ sương, chưa thấy bóng một ai.', b3=dict(SUONG), c3=goc.toan(-.5, .2, xa=10, cao=3.4, lech=1.6, day=2),
       cast=[C('toi', (1.4, .0), face=-1, expr='sad', tag=False)], kb=K('toàn cảnh bãi bồi sương sớm', 'Tràng đứng dậy nhìn quanh', 'không', 'gà gáy ngày 161', 'gà gáy')),
  dict(say='Tôi nghĩ, sau một đêm như thế, còn ai dám dây vào cái xưởng này.', b3=dict(SUONG), c3=goc.thap(1.4, .0),
       cast=[C('toi', (1.4, .0), face=-1, expr='sad', act=[[0, 'lac']])], kb=K('góc thấp Tràng', 'Tràng thở dài', mt='sương', am='nhạc trầm')),
 ],
 [
  dict(say='Rồi Lù đến trước, vác theo cây búa tạ, tóc vẫn còn sém.', b3=dict(SUONG), c3=goc.trung(-1.0, .2, lech=-.8, xa=4.8),
       cast=[C('lu', (-3.2, .2), wto=[-1.0, .2], mv=.6, do='bua', expr='normal')], kb=K('Lù đi vào sân', 'Lù vác búa', mt='sương', am='tiếng chân')),
  dict(say='Khoát đến sau, dắt theo bốn trai làng bên, mỗi người một con dao rựa.', b3=dict(TRO), c3=goc.toan(-1.0, .2, xa=9.5, cao=3.0, lech=-1.4, day=2),
       cast=[C('kt', (-4.6, .2), expr='happy', tag=False), C('tb', (-3.2, -.4), expr='normal', tag=False), C('tb', (-1.8, .3), expr='normal', tag=False),
             C('tb', (-.4, -.4), face=-1, expr='normal', tag=False), C('tb', (1.0, .2), face=-1, expr='normal', tag=False)], kb=K('toàn cảnh Khoát dẫn trai làng bên tới', 'năm người đi vào', 'trai làng bên', 'sáng sớm 161', 'nhạc ấm')),
  dict(say='Bác Thọ gánh hai bó lạt tre, bảo đêm qua ngồi chẻ đến sáng.', b3=dict(TRO), c3=goc.can(-2.6, .4, lech=.8),
       cast=[C('tho', (-2.6, .4), do='ganh', expr='happy', act=[[0, 'gat']])], kb=K('cận bác Thọ gánh lạt', 'bác cười', mt='sáng sớm', am='')),
  dict(say='Thị và bà cụ Tứ bưng ra một rổ khoai luộc còn nóng hổi.', b3=dict(TRO), c3=goc.trung(2.2, .4, lech=.8, xa=4.8),
       cast=[C('thi', (1.2, .4), do='ro', expr='happy'), C('me', (3.2, .4), face=-1, expr='normal')], kb=K('thị và bà cụ Tứ mang khoai', 'thị bưng rổ', 'bà cụ Tứ', 'sáng sớm', '')),
  dict(say='Bà cụ Tứ bảo, người đến làm thì phải có cái ăn trước đã.', b3=dict(TRO), c3=goc.can(3.2, .4, lech=-.8, xa=2.4, l=40),
       cast=[C('me', (3.2, .4), face=-1, expr='happy', act=[[0, 'gat']])], kb=K('cận bà cụ Tứ', 'bà gật gù', mt='sáng', am='')),
  dict(say='Tôi đếm, được chín người. Chín người thì cũng đủ dọn tro.', b3=dict(TRO), c3=goc.can(.4, .2, lech=.8),
       cast=[C('toi', (.4, .2), expr='happy', act=[[0, 'gat']])], kb=K('cận Tràng mỉm cười', 'Tràng gật đầu', mt='sáng', am='')),
 ],
 [
  dict(say='Mặt trời vừa lên, ông lão dẫn cả xóm ngụ cư ra, người vác cuốc, người mang thúng.', b3=dict(TRO), c3=goc.toan(.0, -.2, xa=10.5, cao=3.4, lech=1.4, day=2),
       cast=[C('ong', (-5.2, .2), expr='happy', tag=False), C('hx', (-3.8, -.8), do='thung', expr='normal', tag=False), C('d1', (-2.4, .2), do='cuoc', expr='normal', tag=False),
             C('bm', (-1.0, -.8), expr='normal', tag=False), C('be', (.2, -.2), s=.75, expr='happy', tag=False), C('d2', (1.4, .3), face=-1, do='cuoc', expr='normal', tag=False),
             C('d3', (2.8, -.7), face=-1, expr='normal', tag=False), C('xt', (4.2, .2), face=-1, do='cuoc', expr='normal', tag=False)],
       kb=K('toàn cảnh cả xóm kéo ra bãi bồi', 'dòng người đi tới', 'xóm ngụ cư', 'mặt trời lên 161', 'nhạc lên')),
  dict(say='Ông lái đò chở không công từng chuyến người làng bên sang sông.', b3=dict(TRO), c3=goc.can(5.6, .2, lech=-.8),
       cast=[C('ld', (5.6, .2), face=-1, expr='happy', act=[[0, 'vay']])], kb=K('cận ông lái đò', 'ông vẫy gọi', mt='sáng', am='tiếng nước')),
  dict(say='Bà hàng nước gánh cả nồi chè xanh ra, đặt ngay đầu bãi.', b3=dict(TRO), c3=goc.trung(-4.4, .4, lech=.8, xa=4.6),
       cast=[C('bh', (-4.4, .4), do='ganh', expr='happy')], kb=K('bà hàng nước gánh chè', 'bà đặt gánh', mt='sáng', am='')),
  dict(say='Mấy chị dệt mang theo cuộn dây gai, bảo để buộc kèo.', b3=dict(TRO), c3=goc.can(2.8, .3, lech=.8),
       cast=[C('d3', (2.8, .3), face=-1, expr='happy', act=[[0, 'gat']])], kb=K('cận chị dệt', 'chị giơ cuộn dây', mt='sáng', am='')),
  dict(say='Đến trưa, ông mõ đếm đi đếm lại, rồi tròn mắt. Hơn hai trăm người.', b3=dict(TRO), c3=goc.thap(-2.0, .2),
       cast=[C('mo', (-2.0, .2), expr='surprised', act=[[0, 'nhay']])], kb=K('góc thấp ông mõ', 'ông sững sờ', mt='trưa 161', am='nhạc bật')),
  dict(say='Có cả mấy nhà lĩnh canh, hôm qua vừa lén lên nhà Chánh vay thóc.', b3=dict(TRO), c3=goc.trung(5.0, -.4, lech=-.8, xa=4.6),
       cast=[C('lc', (4.0, -.4), do='cuoc', expr='sad'), C('d2', (6.0, -.4), face=-1, expr='sad')], kb=K('hai nhà lĩnh canh đứng rìa bãi', 'họ cúi mặt', 'dân làng', 'trưa', '')),
  dict(say='Họ đứng nép ở rìa bãi, mắt cứ ngó về phía đường làng.', b3=dict(TRO), c3=goc.can(4.0, -.4, lech=.8, xa=2.4, l=40),
       cast=[C('lc', (4.0, -.4), do='cuoc', expr='sad', act=[[1, 'lac']])], kb=K('cận người lĩnh canh', 'ông ngó quanh', mt='trưa', am='')),
 ],
 [
  dict(say='Quá trưa, quản Tuất dẫn hai gia nhân xuống bãi, tay cầm cuốn sổ nợ.', b3=dict(TRO), c3=goc.lia(8.0, 4.6, y=-1.2, xa=5.0),
       cast=[C('tu', (8.6, -1.2), wto=[5.0, -1.2], mv=.7, do='so', face=-1, expr='happy'), C('gn', (10.0, -1.3), wto=[6.4, -1.3], mv=.7, face=-1, expr='normal', tag=False)],
       kb=K('lia theo quản Tuất đi xuống bãi', 'Tuất cầm sổ', 'gia nhân', 'quá trưa 161', 'nhạc căng')),
  dict(say='Hắn mở sổ, đọc to tên từng nhà lĩnh canh, giọng the thé.', b3=dict(TRO), c3=goc.can(5.0, -1.2, lech=-.8),
       cast=[C('tu', (5.0, -1.2), do='so', face=-1, expr='angry', act=[[0, 'lac']])], kb=K('cận quản Tuất đọc sổ', 'Tuất vênh mặt', mt='trưa', am='')),
  dict(say='Ai đã ăn thóc ông Chánh mà còn đi dựng xưởng, thì trả ngay, cả gốc lẫn lãi.', b3=dict(TRO), c3=goc.thap(5.0, -1.2),
       cast=[C('tu', (5.0, -1.2), do='so', face=-1, tay='chi', expr='angry', act=[[0, 'vay']])], kb=K('góc thấp quản Tuất đe dọa', 'Tuất chỉ tay', mt='trưa', am='nhạc căng')),
  dict(say='Bãi bồi im phăng phắc. Một ông lĩnh canh lặng lẽ đặt cái cuốc xuống.', b3=dict(TRO), c3=goc.trung(2.6, -.4, lech=.8, xa=4.6),
       cast=[C('lc', (2.6, -.4), pose='cui', expr='sad')], kb=K('người lĩnh canh đặt cuốc', 'ông cúi đặt cuốc', mt='trưa', am='im lặng')),
  dict(say='Lù nắm chặt búa, định bước lên. Tôi khẽ giữ vai nó lại.', b3=dict(TRO), c3=goc.nghieng(-1.0, .0, ben=-1, xa=3.6),
       cast=[C('lu', (.1, .0), do='bua', face=-1, expr='angry', act=[[0, 'dap']]), C('toi', (-2.1, .0), expr='sad')], kb=K('Tràng giữ Lù lại', 'Lù vùng lên', 'Lù', 'trưa', '')),
  dict(say='Tôi biết, cãi nhau với Tuất lúc này là đúng ý hắn.', b3=dict(TRO), c3=goc.can(-2.1, .0, lech=.8, xa=2.4, l=40),
       cast=[C('toi', (-2.1, .0), expr='normal', act=[[0, 'lac']])], kb=K('cận Tràng nghĩ', 'Tràng nén giận', mt='trưa', am='')),
 ],
 [
  dict(say='Tôi quay sang hỏi thị: ống vốn chung còn bao nhiêu?', b3=dict(TRO), c3=goc.nghieng(-2.1, .4, ben=1, xa=3.6),
       cast=[C('toi', (-3.2, .4), expr='normal'), C('thi', (-1.0, .4), face=-1, do='so', expr='normal')], kb=K('Tràng hỏi thị', 'Tràng nói nhỏ', 'thị', 'trưa', '')),
  dict(say='Thị mở bó thẻ tre, nói nhỏ: đủ trả nợ thóc cho năm nhà.', b3=dict(TRO), c3=goc.can(-1.0, .4, lech=.8),
       cast=[C('thi', (-1.0, .4), face=-1, do='so', expr='normal', act=[[0, 'gat']])], kb=K('cận thị xem thẻ tre', 'thị gật đầu', mt='trưa', am='')),
  dict(say='Tôi nói to cho cả bãi nghe: nhà nào nợ thóc, ống vốn chung trả thay.', b3=dict(TRO), c3=goc.thap(-3.2, .4),
       cast=[C('toi', (-3.2, .4), tay='chi', expr='angry', act=[[0, 'vay']])], kb=K('góc thấp Tràng tuyên bố', 'Tràng giơ tay', mt='trưa', am='nhạc lên')),
  dict(say='Rồi các nhà trả dần cho ống vốn bằng công dựng xưởng, mỗi ngày công một vạch.', b3=dict(TRO), c3=goc.can(-3.2, .4, lech=-.8, xa=2.4, l=40),
       cast=[C('toi', (-3.2, .4), expr='normal', act=[[0, 'gat']])], kb=K('cận Tràng giải thích', 'Tràng gật đầu', mt='trưa', am='')),
  dict(say='Ông lão gõ cây gậy tre xuống đất. Cả xóm ồ lên đồng tình.', b3=dict(TRO), c3=goc.toan(.0, -.2, xa=10, cao=3.2, lech=-1.4, day=2),
       cast=[C('ong', (-4.6, .2), do='gay', expr='happy', act=[[0, 'nhay']], tag=False), C('d1', (-3.2, -.7), expr='happy', act=[[0, 'nhay']], tag=False), C('hx', (-1.8, .2), expr='happy', tag=False),
             C('d3', (-.4, -.7), face=-1, expr='happy', act=[[.5, 'nhay']], tag=False), C('bm', (1.0, .2), face=-1, expr='happy', tag=False), C('xt', (2.4, -.7), face=-1, expr='happy', act=[[0, 'nhay']], tag=False)],
       kb=K('toàn cảnh cả xóm đồng tình', 'mọi người reo', 'ông lão, dân làng', 'trưa', 'tiếng reo')),
  dict(say='Thị đếm từng đồng trả ngay trước mặt quản Tuất, ông mõ đứng làm chứng.', b3=dict(TRO), c3=goc.trung(4.0, -1.0, lech=.8, xa=4.8),
       cast=[C('thi', (3.0, -1.0), do='tien', expr='normal'), C('tu', (5.0, -1.2), face=-1, do='so', expr='sad')], kb=K('thị trả tiền cho Tuất', 'thị đếm tiền', 'quản Tuất', 'trưa', 'tiếng xu')),
  dict(say='Tuất cầm tiền, mặt tái đi. Nợ đã trả, hắn chẳng còn cớ gì mà đòi.', b3=dict(TRO), c3=goc.can(5.0, -1.2, lech=.8, xa=2.4, l=40),
       cast=[C('tu', (5.0, -1.2), face=-1, do='tien', expr='sad')], kb=K('cận quản Tuất tái mặt', 'Tuất cầm tiền', mt='trưa', am='')),
  dict(say='Ông lĩnh canh nhặt cái cuốc lên, đi thẳng vào giữa bãi.', b3=dict(TRO), c3=goc.trung(1.6, -.4, lech=-.8, xa=4.8),
       cast=[C('lc', (2.6, -.4), wto=[.6, -.2], mv=.6, do='cuoc', expr='happy')], kb=K('người lĩnh canh trở lại', 'ông vác cuốc đi vào', mt='trưa', am='nhạc ấm')),
  dict(say='Tuất bỏ đi, ngoái lại buông một câu: để xem các người dựng được mấy hôm.', b3=dict(TRO), c3=goc.lia(5.0, 8.2, y=-1.2, xa=5.0),
       cast=[C('tu', (5.0, -1.2), wto=[8.6, -1.4], mv=.8, face=-1, expr='angry')], kb=K('lia theo Tuất bỏ đi', 'Tuất ngoái lại', mt='trưa', am='nhạc căng')),
 ],
 [
  dict(say='Chiều ấy cả bãi chia việc. Đàn ông chặt tre, đàn bà dọn tro.', b3=dict(DON), c3=goc.toan(.5, .2, xa=10.5, cao=3.4, lech=1.6, day=2),
       cast=[C('kt', (-5.0, .2), do='cuoc', expr='normal', act=[[0, 'dap']], tag=False), C('tb', (-3.4, -.6), do='cuoc', expr='normal', act=[[.3, 'dap']], tag=False),
             C('thi', (-1.6, .3), pose='cui', expr='normal', tag=False), C('d3', (.2, -.4), pose='cui', expr='normal', tag=False), C('lu', (2.0, .3), face=-1, do='cui', expr='normal', tag=False),
             C('d1', (4.0, -.5), face=-1, do='cuoc', expr='normal', act=[[0, 'dap']], tag=False)],
       kb=K('toàn cảnh cả bãi chia việc', 'chặt tre, dọn tro', 'Khoát, thị, Lù, dân làng', 'chiều 161', 'tiếng dao, tiếng cuốc')),
  dict(say='Tôi bảo, lán mới không thể dựng y như lán cũ. Nó phải khó cháy hơn.', b3=dict(DON), c3=goc.can(.6, -.2, lech=-.8),
       cast=[C('toi', (.6, -.2), expr='normal', act=[[0, 'gat']])], kb=K('cận Tràng', 'Tràng quả quyết', mt='chiều', am='')),
  dict(say='Thứ nhất, vách không đan phên tre nữa, mà trát đất sét trộn rơm.', b3=dict(DON), c3=goc.dac_ta(-8.6, .1, .05, 2.4, 1.4, 34),
       cast=[], kb=K('đặc tả hố bùn đất sét trộn rơm', 'bùn sệt lẫn rơm', mt='chiều', am='tiếng bùn')),
  dict(say='Đất sét gặp lửa chỉ nung cứng lại, không bén như phên khô.', b3=dict(DON), c3=goc.can(-7.8, -.8, lech=1.0),
       cast=[C('toi', (-7.8, -.8), expr='normal', act=[[0, 'gat']])], kb=K('cận Tràng bên hố bùn', 'Tràng bốc nắm bùn', mt='chiều', am='')),
  dict(say='Thứ hai, tranh lợp phải nhúng nước bùn đất sét, phơi khô rồi mới lợp.', b3=dict(DON), c3=goc.dac_ta(-8.6, 1.7, .55, 2.4, .5, 36),
       cast=[], kb=K('đặc tả những bó tranh dựng', 'bó tranh', mt='chiều', am='')),
  dict(say='Bùn bám kín từng sợi tranh, lửa khó liếm vào hơn.', b3=dict(DON), c3=goc.trung(-8.0, -.6, lech=.8, xa=4.6),
       cast=[C('d3', (-9.0, -.6), pose='cui', expr='normal'), C('bh', (-7.0, -.6), face=-1, pose='cui', expr='normal')], kb=K('các chị nhúng tranh vào bùn', 'hai người cúi nhúng', 'bà hàng nước', 'chiều', 'tiếng bùn')),
  dict(say='Thứ ba, lò rèn dời ra gian riêng, cách lán mười bước, có tường đất bao quanh.', b3=dict(DON), c3=goc.can(-2.6, .2, lech=.8),
       cast=[C('tho', (-2.6, .2), tay='chi', expr='normal', act=[[0, 'vay']])], kb=K('cận bác Thọ chỉ chỗ đặt lò', 'bác chỉ tay', mt='chiều', am='')),
  dict(say='Kho vải, kho thóc cũng tách riêng. Chỗ này có cháy, chỗ kia vẫn còn.', b3=dict(DON), c3=goc.can(2.4, .2, lech=-.8, xa=2.4, l=40),
       cast=[C('thi', (2.4, .2), face=-1, do='so', expr='normal', act=[[0, 'gat']])], kb=K('cận thị', 'thị gật đầu', mt='chiều', am='')),
  dict(say='Ba ngày sau, tám cột tre mới đã đứng thẳng trên nền cũ, khung kèo gác lên đầu cột.', b3=dict(COT), c3=goc.toan(-.5, .4, xa=10, cao=3.4, lech=-1.4, day=2),
       cast=[C('tho', (-3.0, .0), expr='happy', tag=False), C('lu', (2.2, .0), face=-1, expr='happy', tag=False)], kb=K('toàn cảnh khung lán mới', 'cột tre xanh, kèo tre', 'bác Thọ, Lù', 'sáng ngày 164', 'nhạc ấm')),
 ],
 [
  dict(say='Sáng ngày thứ tư, mọi người hì hục lợp những tấm tranh trát bùn đầu tiên.', b3=dict(COT), c3=goc.trung(.4, .6, lech=.8, xa=4.8),
       cast=[C('kt', (-.6, .6), do='la', expr='normal'), C('lu', (1.4, .6), face=-1, do='la', expr='normal')], kb=K('Khoát và Lù chuyền tranh', 'hai người đưa tranh lên', 'Khoát', 'sáng 164', 'tiếng lạt')),
  dict(say='Đến trưa, trên đầu bỗng có tiếng răng rắc.', b3=dict(COT), c3=goc.c3((1.0, -1.2, .6), (1.0, 3.0, 3.0), (1.0, -1.0, .6), (1.0, 3.0, 3.2), 26, 26),
       cast=[], kb=K('góc thấp nhìn lên kèo', 'kèo rung', mt='trưa 164', am='răng rắc')),
  dict(say='Một cây kèo oằn xuống, gãy đôi. Cả mảng tranh rơi ụp xuống nền.', b3=dict(GAY), c3=goc.dac_ta(1.0, 2.4, 1.2, 4.2, .6, 28),
       cast=[], kb=K('đặc tả kèo gãy, tranh rơi', 'mảng tranh bùn rơi', mt='trưa', am='rầm')),
  dict(say='Lù đứng ngay bên dưới, nhảy lùi kịp, chỉ dính một vệt bùn trên vai.', b3=dict(GAY), c3=goc.can(2.6, .2, lech=.8),
       cast=[C('lu', (2.6, .2), face=-1, expr='surprised', act=[[0, 'nhay']])], kb=K('cận Lù hoảng hồn', 'Lù nhảy lùi', mt='trưa', am='')),
  dict(say='Bác Thọ nhặt một tấm tranh lên cân thử trên tay, rồi lắc đầu.', b3=dict(GAY), c3=goc.trung(-.6, .2, lech=-.8, xa=4.6),
       cast=[C('tho', (-.6, .2), do='la', expr='sad', act=[[1, 'lac']])], kb=K('bác Thọ cân tấm tranh', 'bác lắc đầu', mt='trưa', am='')),
  dict(say='Tranh trát bùn còn ướt nặng gấp mấy lần tranh khô. Kèo cũ chịu không nổi.', b3=dict(GAY), c3=goc.can(-.6, .2, lech=.8, xa=2.4, l=40),
       cast=[C('tho', (-.6, .2), expr='sad', act=[[0, 'gat']])], kb=K('cận bác Thọ giải thích', 'bác nhíu mày', mt='trưa', am='')),
  dict(say='Tôi lặng người. Tôi mải nghĩ cách cho khó cháy, mà quên mất sức nặng.', b3=dict(GAY), c3=goc.thap(-2.6, .2),
       cast=[C('toi', (-2.6, .2), expr='sad', act=[[0, 'lac']])], kb=K('góc thấp Tràng tự trách', 'Tràng cúi đầu', mt='trưa', am='nhạc trầm')),
 ],
 [
  dict(say='Bác Thọ bảo, thêm kèo xen giữa, mỗi gian hai kèo, đòn tay dày gấp đôi.', b3=dict(DOI), c3=goc.can(-.6, .2, lech=-.8),
       cast=[C('tho', (-.6, .2), tay='chi', expr='normal', act=[[0, 'vay']])], kb=K('cận bác Thọ bày cách', 'bác chỉ lên mái', mt='chiều 164', am='')),
  dict(say='Tôi bảo, bùn chỉ trát mỏng một lượt, phơi thật khô mới lợp, cho nhẹ bớt.', b3=dict(DOI), c3=goc.nghieng(-1.7, .2, ben=1, xa=3.6),
       cast=[C('toi', (-2.8, .2), expr='normal', act=[[0, 'gat']]), C('tho', (-.6, .2), face=-1, expr='normal')], kb=K('Tràng bàn với bác Thọ', 'Tràng gật đầu', 'bác Thọ', 'chiều', '')),
  dict(say='Mấy chị dệt xe dây gai, buộc từng đòn tay vào kèo, chặt như đan.', b3=dict(DOI), c3=goc.trung(3.0, .4, lech=.8, xa=4.6),
       cast=[C('d3', (2.0, .4), expr='normal', act=[[0, 'gat']]), C('bm', (4.0, .4), face=-1, expr='normal')], kb=K('các chị buộc dây gai', 'tay thoăn thoắt', 'mẹ bé Tí', 'chiều', '')),
  dict(say='Lần này lợp đến đâu, bác Thọ lấy vai đẩy thử kèo đến đấy.', b3=dict(DOI), c3=goc.thap(-2.0, 1.4, xa=2.6, l=26),
       cast=[C('tho', (-2.0, 1.4), expr='angry', act=[[0, 'dap']])], kb=K('góc thấp bác Thọ đẩy kèo', 'bác ghé vai đẩy', mt='sáng 165', am='')),
  dict(say='Kèo đứng im, không oằn xuống chút nào nữa.', b3=dict(DOI), c3=goc.c3((0, -.8, 1.4), (0, 4.2, 3.4), (0, -.6, 1.4), (0, 4.2, 3.6), 24, 24),
       cast=[], kb=K('góc thấp nhìn lên kèo đôi', 'kèo vững', mt='sáng', am='nhạc bật nhẹ')),
  dict(say='Ông lão châm một nắm tranh trát bùn đã khô, giơ lên trước mặt cả bãi.', b3=dict(DOI), c3=goc.trung(-.6, .0, lech=.8, xa=4.6),
       cast=[C('ong', (-1.6, .0), expr='normal'), C('mo', (.4, .0), face=-1, expr='surprised')], kb=K('ông lão châm nắm tranh', 'ông giơ nắm tranh', 'ông mõ', 'sáng', '')),
  dict(say='Tranh chỉ cháy xém, bốc khói rồi tắt. Tranh khô thường thì đã bùng lên ngay.', b3=dict(DOI, lua=[[-1.35, -.05, 1.25, .22, .3]], lua_nho=1, khoi_den=[[-1.35, -.05, 1.5, .35]]),
       c3=goc.can(-1.6, .0, lech=-.8, xa=2.4, l=40),
       cast=[C('ong', (-1.6, .0), expr='happy', act=[[1.2, 'gat']])], kb=K('cận ông lão, nắm tranh cháy xém', 'khói bốc rồi tắt', mt='sáng', am='lách tách')),
  dict(say='Mọi người reo lên. Có người đòi lợp ngay mái nhà mình bằng tranh trát bùn.', b3=dict(DOI), c3=goc.toan(.0, -.2, xa=10, cao=3.2, lech=1.4, day=2),
       cast=[C('d1', (-4.6, -.6), expr='happy', act=[[0, 'nhay']], tag=False), C('hx', (-3.2, .2), expr='happy', tag=False), C('ong', (-1.8, -.6), expr='happy', tag=False),
             C('mo', (-.4, .2), face=-1, expr='happy', act=[[.4, 'nhay']], tag=False), C('d2', (1.0, -.6), face=-1, expr='happy', tag=False), C('lc', (2.4, .2), face=-1, expr='happy', act=[[0, 'nhay']], tag=False)],
       kb=K('toàn cảnh mọi người reo', 'người nhảy lên', 'dân làng', 'sáng 165', 'tiếng reo')),
 ],
 [
  dict(say='Chiều ngày thứ năm, lán mới đã đủ khung, mái lợp được một nửa.', b3=dict(XONG), c3=goc.toan(-.5, .4, xa=10, cao=3.4, lech=-1.6, day=2),
       cast=[C('toi', (1.6, .0), face=-1, expr='happy', tag=False)], kb=K('toàn cảnh lán mới lợp nửa mái', 'Tràng đứng ngắm', 'không', 'chiều 165', 'nhạc ấm')),
  dict(say='Vách sau trát đất xong, nhẵn như lưng chum.', b3=dict(XONG), c3=goc.dac_ta(-1.5, 6.5, 1.2, 4.2, .2, 30),
       cast=[], kb=K('đặc tả vách đất sau lán', 'vách nhẵn', mt='chiều', am='')),
  dict(say='Bác Thọ đắp xong lò rèn ở gian riêng. Tiếng búa đầu tiên vang khắp bãi.', b3=dict(XONG), c3=goc.can(-3.6, .4, lech=1.0),
       cast=[C('tho', (-3.6, .4), do='bua', expr='happy', act=[[0, 'dap'], [1, 'dap']])], kb=K('cận bác Thọ gõ búa', 'bác nện búa', mt='chiều', am='tiếng búa')),
  dict(say='Thị khắc vạch công lên thẻ tre. Năm nhà trả nợ đã được gần nửa.', b3=dict(XONG), c3=goc.can(2.4, .2, lech=.8),
       cast=[C('thi', (2.4, .2), face=-1, do='so', expr='happy', act=[[0, 'gat']])], kb=K('cận thị khắc thẻ tre', 'thị mỉm cười', mt='chiều', am='')),
  dict(say='Bà cụ Tứ bảo tôi: hôm cháy, mẹ cứ tưởng cả xóm sẽ bỏ mình.', b3=dict(XONG), c3=goc.nghieng(.4, .2, ben=-1, xa=3.6),
       cast=[C('me', (1.5, .2), face=-1, expr='sad'), C('toi', (-.7, .2), expr='happy')], kb=K('bà cụ Tứ nói với Tràng', 'bà rưng rưng', 'bà cụ Tứ', 'chiều', 'nhạc ấm')),
  dict(say='Tôi nhìn hơn hai trăm người trên bãi. Họ đã chọn đứng về phía nhau.', b3=dict(XONG), c3=goc.thap(-.7, .2),
       cast=[C('toi', (-.7, .2), expr='happy', act=[[0, 'gat']])], kb=K('góc thấp Tràng', 'Tràng ngẩng nhìn', mt='chiều', am='nhạc lên')),
  dict(say='Chạng vạng, ông lái đò chèo đò sang bãi, chở theo bảy người lạ mặt.', b3=dict(XONGT), c3=goc.toan(4.0, -.2, xa=9.5, cao=3.0, lech=1.4, day=2),
       cast=[C('ld', (1.4, -.2), expr='normal', tag=False), C('ln', (3.0, -.8), face=-1, expr='normal', tag=False), C('ln', (4.4, .1), face=-1, expr='normal', tag=False),
             C('ln', (5.8, -.8), face=-1, expr='normal', tag=False), C('toi', (-1.0, .1), face=1, expr='surprised', tag=False)],
       kb=K('toàn cảnh khách lạ lên bãi', 'đoàn người lạ đi tới', 'ông lái đò, người làng trên', 'chạng vạng 165', 'tiếng nước')),
  dict(say='Họ bảo đi bộ hai ngày từ làng trên mạn ngược, xin học cách làm guồng nước.', b3=dict(XONGT), c3=goc.can(3.0, -.8, lech=-.8),
       cast=[C('ln', (3.0, -.8), face=-1, expr='normal', act=[[0, 'gat']])], kb=K('cận người làng trên', 'ông cúi chào', mt='chạng vạng', am='')),
  dict(say='Tôi chưa kịp trả lời, thì phía sau họ, còn một đoàn người nữa đang xuống bến.', b3=dict(XONGT), c3=goc.can(-1.0, .1, lech=.8),
       cast=[C('toi', (-1.0, .1), expr='surprised')], kb=K('cận Tràng sững sờ', 'Tràng nhìn ra bến', mt='chạng vạng', am='nhạc treo, CÒN TIẾP')),
 ],
]

KIEM = ['Nối móc câu tập 33: đêm 160 Tràng ngồi bên đống tro lán xưởng, đã nhờ ông mõ rao ai muốn dựng lại xưởng thì sáng mai ra bãi bồi.',
        'Giữ dữ kiện cũ: búa, kìm bác Thọ cứu; ống vốn chung + bó thẻ tre ghi công thị giữ (tập 27, 33); chum, cát, rãnh phòng lửa (tập 33); guồng nước ở lạch vẫn quay; ông lái đò chở không công (tập 26); người lĩnh canh lén vay thóc nhà Chánh (tập 33); quản Tuất ghi sổ.',
        'Kỹ thuật hợp lý 1945: vách trát đất sét trộn rơm (khó cháy hơn phên tre), tranh nhúng bùn đất sét phơi khô (khó bén lửa), tách lò rèn và kho riêng; tranh bùn ướt nặng → kèo gãy → thêm kèo xen giữa, đòn tay dày, bùn mỏng, phơi khô, buộc dây gai.',
        'Thất bại/sửa: kèo cũ oằn gãy vì tranh trát bùn ướt quá nặng → kèo đôi + bùn mỏng một lượt + phơi khô; thử lửa nắm tranh bùn khô chỉ cháy xém.',
        'Kinh tế: ống vốn chung trả thay nợ thóc cho 5 nhà lĩnh canh, các nhà trả lại bằng ngày công dựng xưởng (1 công = 1 vạch).',
        'Chi tiết nguyên tác: Tràng, thị, bà cụ Tứ, xóm ngụ cư (Vợ nhặt – Kim Lân, SGK Ngữ văn 12). Nhân vật hư cấu: Chánh Hợi (chỉ nhắc), quản Tuất, gia nhân, bác Thọ, Lù, Khoát, ông lái đò, ông mõ, ông lão, bà hàng nước, người lĩnh canh, người làng trên.',
        'Kiểu hình 2.5D: xưởng; vật 3D mới (lang1945.dung_lai): cột tre mới, vì kèo, kèo đôi, kèo gãy, mái tranh trát bùn, vách đất, đống tre, bó tranh, hố bùn, đống tro vun, lò sém.',
        'Móc câu tập 35 «Người từ làng khác đến»: chạng vạng 165, 7 người làng trên mạn ngược xin học làm guồng, phía sau còn một đoàn người nữa xuống bến.']
SO = ('Ngày 161–165. Gà gáy 161: Lù đến trước (búa tạ, tóc sém), Khoát + 4 trai làng bên (dao rựa), bác Thọ gánh 2 bó lạt, thị + bà cụ Tứ mang rổ khoai – 9 người. '
      'Sáng 161: ông lão dẫn cả xóm ngụ cư, ông lái đò chở không công người làng bên, bà hàng nước mang chè xanh, các chị dệt mang dây gai; trưa ông mõ đếm hơn 200 người, có cả mấy nhà lĩnh canh vừa vay thóc nhà Chánh. '
      'Quá trưa 161: quản Tuất mang sổ nợ đòi nhà lĩnh canh trả ngay thóc cả gốc lẫn lãi; một người đặt cuốc xuống; Tràng giữ Lù lại; ống vốn chung (thị giữ) đủ trả nợ cho 5 nhà – trả thay ngay trước mặt Tuất, ông mõ làm chứng; các nhà trả dần bằng ngày công (1 công = 1 vạch); Tuất bỏ đi: «để xem dựng được mấy hôm». '
      'Lán mới khó cháy: vách trát đất sét trộn rơm, tranh nhúng bùn đất sét phơi khô, lò rèn dời ra gian riêng cách 10 bước có tường đất, kho vải + kho thóc tách riêng. 164: 8 cột tre mới + khung kèo; tranh bùn ướt quá nặng → 1 kèo gãy, mảng tranh rơi (Lù dính bùn, không ai bị thương) → kèo xen giữa (mỗi gian 2 kèo), đòn tay dày gấp đôi, bùn mỏng 1 lượt phơi khô, buộc dây gai; ông lão thử lửa: tranh bùn khô chỉ cháy xém. '
      'Chiều 165: khung xong, mái lợp một nửa, vách sau trát xong, bác Thọ nhóm lò ở gian riêng; 5 nhà trả nợ được gần nửa công. Chạng vạng 165: ông lái đò chở 7 người làng trên mạn ngược (đi bộ 2 ngày) xin học làm guồng; phía sau còn một đoàn người nữa xuống bến (tập 35).')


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
          thumb=dict(text='Hai trăm người', hl='Hai trăm', sub='Xuyên không – Vợ nhặt', badge=f'TẬP {N}'),
          b3d=dict(set='xuong', chay=1, dung=1, lens_mul=1.0 if LAND else 1.25))
os.makedirs(OUT, exist_ok=True)
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w', encoding='utf-8'), ensure_ascii=False)
if __name__ == '__main__':
    for i, s in enumerate(S):
        for q in re.split(r'(?<=[.?!…])\s+', s['say']):
            if len(q.split()) > 20: print('CÂU DÀI', i, q)
        if i and S[i - 1]['c3'] == s['c3']: print('TRÙNG GÓC', i)
    print(len(S), 'cảnh', sum(len(s['say'].split()) for s in S), 'từ')
