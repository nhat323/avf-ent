"""LIÊN THIÊN – XUYÊN KHÔNG: Lão Hạc, Tập 9/10 «Vườn ươm» (nối tập 8: Binh Tư cười nhạt, chê nuôi chó tốn gạo).
PHÓNG TÁC: lời rủ của Binh Tư, vườn ươm, đổi công, lá thư cuối tập là sáng tác. Chi tiết truyện gốc (Nam Cao, 1943), mỗi chi tiết ≥ 2 nguồn (kiểm 07/12):
- Binh Tư là người làm nghề ăn trộm trong làng (mytour phân-tích-nhân-vật: "người ta đã có thể ăn trộm… như Binh Tư chẳng hạn";
  vietjack soạn bài: ông giáo tưởng lão Hạc "bị tha hoá, xấu xa giống như Binh Tư", lão "nối gót" Binh Tư; luatminhkhue tóm tắt);
- sau trận ốm, lão Hạc kiệt quệ, túng quẫn (vietjack tóm-tắt; loigiaihay phân tích);
- bão phá sạch hoa màu (đã dùng tập 5, 7).
ĐÃ BỎ: mọi chi tiết bả chó/cái chết của lão Hạc (không đưa vào kênh).
Kiến thức hiện đại: ươm cây con trong bầu (lá chuối) bán/đổi cho hàng xóm; đổi công thay tiền; cải mọc lá thật sau khoảng 7–10 ngày;
lời mời "tiền nhanh, việc không rõ" thường là bẫy.
python3 xk_lao_hac_t09_vv.py <thu_muc_ra> -> spec.json + dry.json
"""
import json, os, re, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
CAST = {
    'toi': dict(tag='LÃO HẠC (TÔI)', toc='bac', mat='rau', ao='#8a7a62', quan='#cfc4ac'),
    'giao': dict(tag='ÔNG GIÁO', toc='ngan', mat='kinh', ao='#e8e0d0', quan='#4a4a52'),
    'binh': dict(tag='BINH TƯ', toc='khan', mat='seo', ao='#3a3a42', quan='#2a2a30'),
    'nguoi': dict(tag='HÀNG XÓM', toc='ngan', ao='#6a5a42', quan='#4a3e30'),
    'con': dict(tag='CON TRAI LÃO', toc='ngan', ao='#5a4a3a', quan='#3a3028'),
    'ba': dict(tag='BÀ HÀNG XÓM', toc='non', mau_toc='#c8a060', ao='#7a5a4a', quan='#3e3a34'),
    'cai': dict(tag='CAI ĐỒN ĐIỀN', toc='non', mau_toc='#e8e0c8', ao='#d8d0b8', quan='#c8c0a8'),
}
C = lambda c, x, **k: dict(c=c, x=x, **k)
V = lambda x, y=700, s=1.0, **k: dict(k='cho', x=x, y=y, s=s, **k)
I = lambda k, x, y=700, s=1.0, **kw: dict(k=k, x=x, y=y, s=s, **kw)
S = [
 dict(bg='nha', cast=[C('toi', 506, s=1.15, expr='surprised', act=[[0, 'run']])], cams=[[1.0, 506, 384], [2.2, 506, 330]],
      say='Tôi là người xuyên không vào thân lão Hạc.'),
 dict(bg='nha_dem', cast=[C('toi', 506, s=1.1, pose='ngoi', expr='sad', tay='om')], icons=[V(720, s=.7)],
      say='Tập trước, tôi qua trận ốm mà không đụng tiền của con, thì Binh Tư tới.'),
 dict(bg='ngo', cast=[C('binh', 700, face=-1, expr='smug'), C('toi', 300, expr='surprised')], icons=[V(420, s=.75)], nen=0,
      say='Hắn đứng ở đầu ngõ, mắt không rời cậu Vàng.'),
 dict(bg='mua', cast=[C('binh', 506, s=1.1, expr='smug')],
      say='Trong truyện, Binh Tư là kẻ làm nghề ăn trộm trong làng.'),
 dict(bg='san', cast=[C('binh', -100, to=640, mv=.8, expr='smug'), C('toi', 300, expr='normal')], icons=[V(160, s=.75)],
      say='Hắn bước vào sân, chẳng cần ai mời.'),
 dict(bg='san', cast=[C('binh', 640, face=-1, pose='cui', expr='happy', act=[[0, 'gat']]), C('toi', 280, expr='normal')], icons=[V(460, s=.8)], cams=[[1.0, 506, 384], [1.7, 540, 420]],
      say='Hắn ngồi xổm, búng tay gọi cậu Vàng, cậu Vàng không thèm nhúc nhích.'),
 dict(bg='san', cast=[C('binh', 660, face=-1, expr='happy', do='tien', tay='chia'), C('toi', 320, expr='normal')], icons=[V(180, s=.75)],
      say='Hắn bảo, con chó béo thế, bán cho hắn, tiền trao ngay.'),
 dict(bg='san', cast=[C('toi', 340, expr='normal', tay='chi'), C('binh', 680, face=-1, expr='smug')], icons=[V(180, s=.75)], cams=[[1.0, 506, 384], [1.6, 420, 400]],
      say='Tôi hỏi, mua về làm gì.'),
 dict(bg='san', cast=[C('binh', 660, face=-1, s=1.1, expr='happy', tay='chi'), C('toi', 320, expr='surprised')], icons=[V(180, s=.75)],
      say='Hắn cười, chó béo thì người ta mua về làm gì, cụ còn phải hỏi.'),
 dict(bg='san', cast=[C('toi', 460, s=1.1, expr='sad', tay='om')], icons=[V(560, s=.9)], cams=[[1.0, 506, 384], [1.8, 520, 440]],
      say='Cậu Vàng như hiểu, rúc vào sau chân tôi.'),
 dict(bg='san', cast=[C('binh', 660, face=-1, expr='smug', tay='chi'), C('toi', 340, expr='surprised')], icons=[V(180, s=.75)], cams=[[1.0, 506, 384], [1.6, 500, 360]],
      say='Rồi hắn ghé tai, rủ tối nay đi kiếm ăn với hắn, việc nhẹ mà tiền nhiều.'),
 dict(bg='san', cast=[C('toi', 320, expr='normal'), C('binh', 680, face=-1, expr='smug')], icons=[V(160, s=.75)],
      say='Tôi hỏi kiếm ăn ở đâu, hắn chỉ nhếch mép, không nói.'),
 dict(bg='san', cast=[C('toi', 360, expr='angry', act=[[0, 'lac']]), C('binh', 720, face=-1, expr='surprised')], icons=[V(540, s=.85)],
      say='Tôi lắc đầu, cậu Vàng gầm gừ, đứng chắn trước chân tôi.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='smug', tay='chi')],
      say='Ở thời tôi, việc gì hứa tiền nhanh mà không nói rõ làm gì, thường là cái bẫy.'),
 dict(bg='giay', lines=[dict(t='Tiền nhanh', at=0, fs=60, mark='x', col='#b8442e'), dict(t='việc không rõ', at=0, fs=60, mark='x', col='#b8442e'), dict(t='= cái bẫy', at=0, fs=64)], icons=[I('tien', 506, 1060, 2.4)],
      say='Một lần sa vào, cả đời không gỡ ra được.'),
 dict(bg='ngo', cast=[C('binh', 560, to=1100, mv=.9, expr='angry')], icons=[V(260, s=.75)], nen=0,
      say='Binh Tư nhổ toẹt bãi nước bọt, bỏ đi, còn ngoái lại cười khẩy.'),
 dict(bg='san', cast=[C('toi', 360, expr='normal')], icons=[V(700, s=.85)], nen=0,
      say='Cậu Vàng chạy ra tận cổng sủa theo mấy tiếng, rồi quay về liếm tay tôi.'),
 dict(bg='ngo', cast=[C('binh', 820, face=-1, expr='smug', tay='chi'), C('toi', 300, expr='sad')], icons=[V(420, s=.75)], nen=0,
      say='Hắn nói vọng lại, già yếu thế, rồi cũng có ngày phải bán.'),
 dict(bg='san', cast=[C('toi', 506, s=1.15, expr='sad', tay='om')], icons=[V(680, s=.75)], cams=[[1.0, 506, 384], [2.0, 506, 330]],
      say='Câu ấy làm tôi đứng lặng một lúc lâu.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='normal', tay='om')],
      say='Vì hắn nói đúng một điều, tôi cần một nguồn thu nhẹ việc hơn.'),
 dict(bg='nha_dem', cast=[C('toi', 460, pose='ngoi', expr='sad', tay='om')], icons=[V(700, s=.7), I('den', 300, 680, .6)],
      say='Tôi già rồi, ốm một trận là cả tuần không ra được vườn.'),
 dict(bg='lang', cast=[C('toi', -120, to=480, mv=.8, expr='normal', do='gay')], nen=3,
      say='Tôi chống gậy ra ngõ, nhìn khắp lượt cả xóm.'),
 dict(bg='dong', cast=[C('ba', 440, pose='cui', expr='sad', do='ro')], nen=2,
      say='Sau trận bão, vườn nhà nào cũng trơ đất, ai cũng muốn gieo lại.'),
 dict(bg='lang', cast=[C('ba', 660, face=-1, expr='sad', tay='chia'), C('toi', 320, expr='normal', do='gay')], nen=2, cams=[[1.0, 506, 384]],
      say='Bà hàng xóm than, hạt giống ngâm nước mục hết, lên chợ huyện mua thì xa.'),
 dict(bg='giay', lines=[dict(t='Gieo lại cần', at=0, fs=60), dict(t='hạt giống', at=0, fs=60, col='#2e7a3a'), dict(t='cây con', at=0, fs=60, col='#2e7a3a')], icons=[I('ong_tre', 506, 1060, 2.2)],
      say='Mà gieo lại thì phải có hạt giống, có cây con.'),
 dict(bg='nha', cast=[C('toi', -100, to=420, mv=.8, expr='normal', look=1)], icons=[I('ong_tre', 700, 560, .7)],
      say='Tôi về nhà, ngước nhìn ống tre trên xà.'),
 dict(bg='nha', cast=[C('toi', 400, expr='happy', do='ong_tre', act=[[0, 'lac']])], icons=[I('ong_tre', 700, 560, .7)], cams=[[1.0, 506, 384], [1.8, 620, 340]],
      say='Ống hạt giống khô tôi cất từ đêm bão lại là thứ cả xóm đang thiếu.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='smug', tay='chi')],
      say='Thời tôi gọi đây là vườn ươm, bán cây con trồng sẵn cho hàng xóm.'),
 dict(bg='giay', lines=[dict(t='Người mua', at=0, fs=56), dict(t='đỡ chờ nảy mầm', at=0, fs=56, mark='v', col='#2e7a3a'), dict(t='Mình bán công chăm', at=0, fs=56, mark='v', col='#2e7a3a')], icons=[I('quang_ganh', 506, 1080, 1.5)],
      say='Người mua đỡ mất nửa tháng chờ hạt nảy mầm, còn mình bán được công chăm.'),
 dict(bg='giay', lines=[dict(t='1. Bầu lá chuối', at=0, fs=60, mark='v', col='#2e7a3a'), dict(t='ghim nan tre', at=0, fs=56)], icons=[I('ong_tre', 506, 1060, 2.0)],
      say='Việc thứ nhất, tôi cuộn lá chuối thành từng bầu nhỏ, ghim bằng nan tre.'),
 dict(bg='san', cast=[C('toi', 400, pose='ngoi', expr='normal', act=[[0, 'gat']])], icons=[I('noi', 640, 700, .6), V(820, s=.65)], cams=[[1.0, 506, 384], [1.6, 460, 440]],
      say='Việc thứ hai, độn đất bùn ao phơi khô, trộn thêm tro bếp cho tơi.'),
 dict(bg='san', cast=[C('toi', 400, pose='cui', expr='normal', act=[[0, 'gat']])], icons=[I('thung', 640, 700, .6), I('thung', 720, 700, .6), V(860, s=.65)], cams=[[1.0, 506, 384], [1.6, 480, 440]],
      say='Mỗi bầu gieo vài hạt cải, xếp sát nhau dưới hiên cho đỡ nắng mưa.'),
 dict(bg='san', cast=[C('toi', 480, expr='happy', do='noi', act=[[0, 'lac']])], icons=[I('thung', 300, 700, .6), I('thung', 680, 700, .6)],
      say='Việc thứ ba, ngày tưới hai lần bằng gáo dừa đục lỗ, nước rơi như mưa phùn.'),
 dict(bg='giay', lines=[dict(t='Tưới mạnh: hạt trôi', at=0, fs=54, mark='x', col='#b8442e'), dict(t='Tưới nhẹ: mầm lên', at=0, fs=54, mark='v', col='#2e7a3a')], icons=[I('noi', 506, 1060, 2.0)],
      say='Tưới mạnh thì hạt trôi, tưới nhẹ thì mầm mới nhú lên được.'),
 dict(bg='san', cast=[C('toi', 300, pose='ngoi', expr='happy')], icons=[V(560, s=.8), I('thung', 720, 700, .6), I('thung', 800, 700, .6)], nen=0,
      say='Cậu Vàng nằm giữa hai hàng bầu, gà nhà ai sang là sủa đuổi.'),
 dict(bg='san', cast=[C('toi', 420, pose='cui', expr='surprised', act=[[0, 'gat']])], icons=[I('thung', 640, 700, .6), I('thung', 720, 700, .6)], cams=[[1.0, 506, 384], [1.8, 560, 440]],
      say='Ba hôm sau, mặt bầu lấm tấm những mầm trắng nhỏ.'),
 dict(bg='san', cast=[C('toi', 460, pose='cui', expr='happy')], icons=[I('thung', 620, 700, .6), V(800, s=.7)], cams=[[1.0, 506, 384], [1.8, 500, 420]],
      say='Tôi ngồi nhìn mãi, vui như hồi nhận tháng lương đầu tiên.'),
 dict(bg='san', cast=[C('toi', 420, pose='cui', expr='happy', act=[[0, 'gat']])], icons=[I('quang_ganh', 680, 700, .6)], cams=[[1.0, 506, 384], [1.8, 560, 440]],
      say='Chừng mười ngày, cây con đã ra mấy lá thật, xanh mướt.'),
 dict(bg='san', cast=[C('ba', 700, face=-1, expr='happy', do='ro'), C('toi', 340, expr='happy', tay='chia')], icons=[I('thung', 520, 700, .6)],
      say='Bà hàng xóm sang hỏi mua đầu tiên.'),
 dict(bg='san', cast=[C('toi', 340, expr='normal', tay='chi'), C('ba', 700, face=-1, expr='surprised')], icons=[I('thung', 520, 700, .6)], cams=[[1.0, 506, 384], [1.6, 440, 400]],
      say='Tôi không lấy tiền, xin đổi công. Bà cuốc giúp tôi hai luống đất.'),
 dict(bg='dong', cast=[C('ba', 400, pose='cui', expr='normal', do='gay', act=[[0, 'gat']]), C('toi', 700, face=-1, expr='happy')], nen=1, cams=[[1.0, 506, 384]],
      say='Người già như tôi khó làm việc nặng, nhưng cây giống thì đổi được sức người trẻ.'),
 dict(bg='san', cast=[C('ba', -80, to=640, mv=.8, expr='happy', do='ro'), C('toi', 300, expr='surprised')], nen=0,
      say='Bà cuốc xong, còn mang sang một rổ khoai làm quà.'),
 dict(bg='san', cast=[C('giao', -80, to=660, mv=.9, expr='surprised'), C('toi', 300, expr='happy')], icons=[I('thung', 480, 700, .6)], nen=0,
      say='Ông giáo sang chơi, thấy hai hàng bầu thì tròn mắt.'),
 dict(bg='ngo', cast=[C('giao', 400, expr='happy', do='giay', act=[[0, 'gat']]), C('toi', 720, face=-1, expr='happy')], nen=0,
      say='Ông kẻ giúp một tấm biển gỗ, treo ở đầu ngõ.'),
 dict(bg='giay', lines=[dict(t='CÓ CÂY GIỐNG CẢI', at=0, fs=60, col='#2e7a3a'), dict(t='bán hoặc đổi công', at=0, fs=56)], icons=[I('quang_ganh', 506, 1060, 1.5)],
      say='Có cây giống cải, bán hoặc đổi công.'),
 dict(bg='ngo', cast=[C('con', 640, face=-1, s=.8, expr='happy', tag=False), C('toi', 300, expr='happy')], nen=3,
      say='Mấy đứa trẻ trong xóm đánh vần to từng chữ, rồi chạy về gọi mẹ.'),
 dict(bg='ngo', cast=[C('ba', 300, expr='happy', do='ro'), C('nguoi', 560, expr='normal'), C('toi', 820, face=-1, expr='happy')], nen=2,
      say='Hôm sau đã có ba nhà sang hỏi.'),
 dict(bg='san', cast=[C('nguoi', 680, face=-1, expr='happy', do='tien'), C('toi', 340, expr='happy', tay='chia')], icons=[I('thung', 520, 700, .6)], nen=1, cams=[[1.0, 506, 384]],
      say='Nhà có tiền thì trả tiền, nhà không có thì trả bằng công, bằng gạo.'),
 dict(bg='lang', cast=[C('toi', -120, to=440, mv=.9, expr='happy', do='ro')], icons=[I('quang_ganh', 640, 700, .6)], nen=4,
      say='Phiên chợ sau, tôi gánh mấy chục bầu cây con ra chợ, chưa trưa đã hết sạch.'),
 dict(bg='lang', cast=[C('nguoi', 660, face=-1, expr='happy', tay='chia'), C('toi', 340, expr='happy', do='ro')], nen=4,
      say='Có người còn dặn trước, phiên sau để phần cho họ hai chục bầu.'),
 dict(bg='nha', cast=[C('toi', 420, pose='ngoi', expr='happy', do='tien')], icons=[I('so_mo', 640, 680, .9), I('ong_tre', 780, 700, .55)], cams=[[1.0, 506, 384], [1.8, 600, 420]],
      say='Tôi ghi vào sổ, chia ba phần, tiền ăn, tiền giống, và cột tiền của con.'),
 dict(bg='san', cast=[C('toi', 420, pose='cui', expr='normal', act=[[0, 'gat']])], icons=[I('thung', 600, 700, .6), I('thung', 680, 700, .6), V(840, s=.65)],
      say='Chiều ấy tôi gieo ngay lứa bầu mới, cứ mười ngày một lứa, quay vòng.'),
 dict(bg='ngo_dem', cast=[C('binh', 700, face=-1, expr='smug')], nen=0, cams=[[1.0, 506, 384], [1.8, 640, 360]],
      say='Tối ấy, tôi thấy bóng Binh Tư đứng nhìn sang vườn ươm khá lâu.'),
 dict(bg='san_dem', cast=[C('toi', 400, expr='normal', act=[[0, 'gat']])], icons=[V(620, s=.8), I('den', 760, 680, .6)],
      say='Tôi buộc chặt cổng, để cậu Vàng nằm canh ngay dưới hiên.'),
 dict(bg='mua', cast=[C('toi', 506, expr='sad')],
      say='Trong truyện, sau trận ốm, lão Hạc ngày càng túng quẫn.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='smug', tay='chi')],
      say='Còn tôi, mỗi phiên chợ lại có thêm vài đồng.'),
 dict(bg='san', cast=[C('giao', 1100, to=680, mv=1.0, run=True, face=-1, expr='surprised', do='thu'), C('toi', 300, expr='surprised')], nen=0,
      say='Chiều hôm sau, ông giáo chạy sang, tay cầm một lá thư đóng dấu đồn điền.'),
 dict(bg='san', cast=[C('giao', 700, face=-1, s=1.1, expr='happy', do='thu', act=[[0, 'lac']]), C('toi', 310, s=1.1, expr='cry')], icons=[V(160, s=.75)], cams=[[1.0, 506, 384], [2.0, 506, 340]],
      say='Ông bảo, con trai lão viết, tháng sau hết hạn, nó về.'),
]
for s in S: s['type'] = 'vv'
NAMES = ['Hạc', 'Vàng', 'Binh Tư', 'Nam Cao', 'Liên Thiên']
def tts(x):
    for n in sorted(NAMES, key=len, reverse=True):
        x = re.sub(r'(?<!\[\[)(?<![\wÀ-ỹ])' + re.escape(n) + r'(?![\wÀ-ỹ])(?!\]\])', '[[' + n + ']]', x)
    return x
for s in S: s['tts'] = tts(s['say'])
sp = dict(style='vv', full=True, dao_dien=False, grade='none', format='vertical', title='Lão Hạc', part='(Tập 9)', series='LIÊN THIÊN – XUYÊN KHÔNG', badge='TẬP 9/10',
          hook_text='Xuyên không thành lão Hạc', end_text='CÒN TIẾP', tts=True, speed=0.9, tag='lt-xklh9b', cast=CAST, shots=S,
          thumb=dict(text='Vườn ươm', hl='ươm', sub='Xuyên không – Lão Hạc', badge='TẬP 9/10'))
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w'), ensure_ascii=False)
t = json.loads(json.dumps(sp)); t['tts'] = False
for s in t['shots']:
    n = [x for x in re.split(r'(?<=[.?!…])\s+', s['say']) if x]; d = 0.0; se = []
    for x in n: se.append(round(d, 2)); d += .3 * len(x.split()) + .35
    s['dur'] = d + .5; s['_sent'] = se
t['durs'] = [s['dur'] for s in t['shots']]
json.dump(t, open(os.path.join(OUT, 'dry.json'), 'w'), ensure_ascii=False)
print(len(S), 'canh', sum(len(s['say'].split()) for s in S), 'tu', round(sum(t['durs'])), 's')
