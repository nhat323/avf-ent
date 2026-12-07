"""LIÊN THIÊN – XUYÊN KHÔNG: Lão Hạc, Tập 10/10 «Ngày con về» (HẾT) – nối tập 9: vườn ươm, thư đồn điền báo con trai tháng sau về.
PHÓNG TÁC: ngày con về, sửa nhà, bàn giao sổ, con ở lại mở rộng vườn ươm là sáng tác. Chi tiết truyện gốc (Nam Cao, 1943), mỗi chi tiết ≥ 2 nguồn (kiểm 08/12):
- con trai lão Hạc nghèo, không cưới được vợ vì nhà gái thách cưới cao, phẫn chí đi làm phu đồn điền cao su
  (vietjack tóm tắt Lão Hạc; loigiaihay soạn bài Lão Hạc; luatminhkhue tóm tắt);
- cậu Vàng là con chó của anh con trai để lại, lão coi như kỷ vật của con (vietjack phân tích; mytour phân tích nhân vật lão Hạc);
- lão giữ trọn mảnh vườn cho con, không tiêu vào tiền dành cho con (vietjack; loigiaihay);
- lão sống kham khổ, ăn củ chuối, sung luộc, rau má (nguyên văn truyện in SGK Ngữ văn 8; vietjack soạn bài);
- bán cậu Vàng xong lão khóc hu hu như con nít (nguyên văn SGK Ngữ văn 8; loigiaihay).
ĐÃ BỎ: mọi chi tiết bả chó/cái chết của lão Hạc (không đưa vào kênh); số tiền cụ thể của cột tiền con (không có nguồn).
Kiến thức hiện đại: giao tiền kèm sổ sách rõ ràng; đổi công; vườn ươm quay vòng.
python3 xk_lao_hac_t10_vv.py <thu_muc_ra> -> spec.json + dry.json
"""
import json, os, re, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
CAST = {
    'toi': dict(tag='LÃO HẠC (TÔI)', toc='bac', mat='rau', ao='#8a7a62', quan='#cfc4ac'),
    'giao': dict(tag='ÔNG GIÁO', toc='ngan', mat='kinh', ao='#e8e0d0', quan='#4a4a52'),
    'con': dict(tag='CON TRAI LÃO', toc='ngan', ao='#5a4a3a', quan='#3a3028'),
    'ba': dict(tag='BÀ HÀNG XÓM', toc='non', mau_toc='#c8a060', ao='#7a5a4a', quan='#3e3a34'),
    'tre': dict(tag='TRẺ CON', toc='ngan', ao='#9a6a3a', quan='#4a3e30'),
}
C = lambda c, x, **k: dict(c=c, x=x, **k)
V = lambda x, y=700, s=1.0, **k: dict(k='cho', x=x, y=y, s=s, **k)
I = lambda k, x, y=700, s=1.0, **kw: dict(k=k, x=x, y=y, s=s, **kw)
S = [
 dict(bg='nha', cast=[C('toi', 506, s=1.15, expr='surprised', act=[[0, 'run']])], cams=[[1.0, 506, 384], [2.2, 506, 330]],
      say='Tôi là người xuyên không vào thân lão Hạc.'),
 dict(bg='san', cast=[C('giao', 700, face=-1, expr='happy', do='thu'), C('toi', 320, expr='cry')], icons=[V(160, s=.75)], cams=[[1.0, 506, 384]],
      say='Tập trước, tôi mở vườn ươm, rồi thư đồn điền báo con trai lão sắp về.'),
 dict(bg='nha', cast=[C('toi', 400, expr='happy', tay='chi', act=[[0, 'gat']])], icons=[V(720, s=.7)], cams=[[1.0, 506, 384], [1.8, 560, 360]],
      say='Cả tháng ấy, ngày nào tôi cũng gạch một vạch than lên vách để đếm ngày.'),
 dict(bg='mua', cast=[C('con', 506, s=1.1, expr='sad')],
      say='Trong truyện, con trai lão Hạc nghèo quá, không cưới được vợ.'),
 dict(bg='mua', cast=[C('con', 300, to=1100, mv=.9, expr='angry')],
      say='Nhà gái thách cưới cao, anh phẫn chí bỏ đi làm phu đồn điền cao su.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='smug', tay='chi')],
      say='Lần này, tôi muốn anh về một ngôi nhà khác hẳn ngày anh ra đi.'),
 dict(bg='san', cast=[C('toi', 380, expr='normal', do='gay', act=[[0, 'gat']])], icons=[V(760, s=.7)], cams=[[1.0, 506, 384], [1.7, 420, 300]],
      say='Việc đầu tiên, tôi lợp lại mấy chỗ mái gianh bị bão làm thủng.'),
 dict(bg='san', cast=[C('giao', 300, expr='happy', tay='chia'), C('toi', 680, face=-1, expr='normal', do='gay')], icons=[V(500, s=.75, run=1)], cams=[[1.0, 506, 384]],
      say='Ông giáo sang giữ thang, cậu Vàng chạy quanh chân thang sủa inh ỏi.'),
 dict(bg='lang', cast=[C('toi', 420, pose='cui', expr='normal', act=[[0, 'gat']])], icons=[V(760, s=.7)], nen=2,
      say='Việc thứ hai, tôi chằng lại cổng tre, vá mấy lỗ thủng trên hàng rào.'),
 dict(bg='dong', cast=[C('ba', 380, pose='cui', expr='happy', do='gay', act=[[0, 'gat']]), C('toi', 720, face=-1, expr='happy')], nen=1, cams=[[1.0, 506, 384]],
      say='Bà hàng xóm sang trả công cây giống, cuốc giúp tôi thêm hai luống đất mới.'),
 dict(bg='dong', cast=[C('toi', 460, pose='cui', expr='happy', do='ro', act=[[0, 'gat']])], icons=[V(760, s=.7)], nen=1,
      say='Tôi trồng kín cải và rau muống, để anh về là có rau ăn ngay.'),
 dict(bg='nha', cast=[C('toi', 420, pose='ngoi', expr='normal')], icons=[I('so_mo', 640, 680, .9)], cams=[[1.0, 506, 384], [1.8, 600, 420]],
      say='Mỗi chiều, tôi lại giở cuốn sổ thu chi, cộng lại từng dòng.'),
 dict(bg='giay', lines=[dict(t='Tiền ăn', at=0, fs=60), dict(t='Tiền giống', at=0, fs=60), dict(t='TIỀN CỦA CON', at=0, fs=64, mark='v', col='#2e7a3a')], icons=[I('tien', 506, 1060, 2.2)],
      say='Cột tiền của con chưa bao giờ phải đụng tới, kể cả trận ốm vừa rồi.'),
 dict(bg='giay', lines=[dict(t='Giao tiền', at=0, fs=62), dict(t='kèm sổ sách', at=0, fs=62, mark='v', col='#2e7a3a'), dict(t='rõ từng đồng', at=0, fs=62, mark='v', col='#2e7a3a')], icons=[I('so_mo', 506, 1060, 2.0)],
      say='Ở thời tôi, giao tiền cho ai thì phải giao kèm sổ sách, rõ ràng từng đồng.'),
 dict(bg='san_dem', cast=[C('toi', 420, pose='ngoi', expr='sad', tay='om')], icons=[V(600, s=.8), I('den', 780, 680, .6)], cams=[[1.0, 506, 384], [2.0, 480, 420]],
      say='Tối trước hôm con về, tôi trằn trọc mãi không ngủ được.'),
 dict(bg='san_dem', cast=[C('toi', 400, pose='ngoi', expr='happy', tay='om')], icons=[V(560, s=.85)], cams=[[1.0, 506, 384], [1.8, 470, 440]],
      say='Tôi ra ngồi ngoài hiên, cậu Vàng gác mõm lên đùi tôi.'),
 dict(bg='san_dem', cast=[C('toi', 400, pose='ngoi', expr='happy', tay='chi')], icons=[V(560, s=.85)],
      say='Tôi bảo nó, mai anh về, mày nhớ đừng sủa anh đấy.'),
 dict(bg='nha', cast=[C('toi', 440, expr='happy', do='noi', act=[[0, 'lac']])], icons=[V(760, s=.7)],
      say='Sáng hôm sau, tôi dậy từ lúc gà gáy, thổi nồi cơm trắng, luộc mớ rau trong vườn.'),
 dict(bg='ngo', cast=[C('tre', 300, s=.8, expr='happy', act=[[0, 'nhay']], tag=False), C('tre', 700, s=.8, face=-1, expr='happy', act=[[0, 'vay']], tag=False)], nen=0,
      say='Gần trưa, ở đầu ngõ có tiếng trẻ con reo ầm lên.'),
 dict(bg='ngo', cast=[C('con', 1100, to=640, mv=.9, face=-1, expr='normal', do='ro')], nen=0, cams=[[1.0, 506, 384], [2.0, 620, 360]],
      say='Một người đàn ông gầy, da sạm nắng, vai đeo bọc vải, đứng lặng ở đầu ngõ.'),
 dict(bg='san', cast=[C('toi', 300, expr='surprised')], icons=[V(380, s=.8, to=1000, run=1)], nen=0,
      say='Tôi chưa kịp nhận ra, cậu Vàng đã lao vút ra trước.'),
 dict(bg='ngo', cast=[C('con', 620, face=-1, expr='happy', act=[[0, 'run']])], icons=[V(460, s=.85)], nen=0, cams=[[1.0, 506, 384], [1.8, 560, 400]],
      say='Nó chồm lên ngực anh, sủa mừng, đuôi quẫy tít.'),
 dict(bg='mua', cast=[C('con', 506, s=1.1, expr='happy')], icons=[V(300, s=.8)],
      say='Trong truyện, cậu Vàng chính là con chó anh để lại trước khi đi.'),
 dict(bg='ngo', cast=[C('con', 620, face=-1, pose='quy', expr='cry', tay='om')], icons=[V(460, s=.85)], nen=0, cams=[[1.0, 506, 384], [1.8, 580, 440]],
      say='Anh quỳ xuống ôm nó, rồi ngẩng lên nhìn về phía tôi.'),
 dict(bg='ngo', cast=[C('toi', 260, expr='cry'), C('con', 700, face=-1, expr='cry', tay='chia')], icons=[V(480, s=.75)], nen=0, cams=[[1.0, 506, 384]],
      say='Anh gọi, thầy ơi, rồi nghẹn lại, không nói thêm được gì.'),
 dict(bg='ngo', cast=[C('toi', 360, expr='cry', tay='chia'), C('con', 680, face=-1, expr='cry', tay='chia')], icons=[V(520, s=.7)], nen=0, cams=[[1.0, 506, 384], [1.8, 520, 380]],
      say='Tôi bước tới, nắm lấy đôi bàn tay chai sần của anh.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.15, expr='cry', tay='om')], cams=[[1.0, 506, 384], [2.0, 506, 330]],
      say='Trong thân lão Hạc, nước mắt tôi cứ thế chảy ra, không cản được.'),
 dict(bg='san', cast=[C('con', 300, expr='surprised', do='ro'), C('toi', 700, face=-1, expr='happy')], icons=[V(500, s=.75)], nen=0, cams=[[1.0, 506, 384]],
      say='Anh đứng ở cổng, nhìn vào vườn mà ngẩn cả người.'),
 dict(bg='san', cast=[C('con', 300, expr='sad', tay='chia'), C('toi', 700, face=-1, expr='happy')], icons=[V(500, s=.75)], nen=0, cams=[[1.0, 506, 384]],
      say='Anh bảo, con cứ tưởng về thì vườn đã bán mất rồi.'),
 dict(bg='san', cast=[C('toi', 340, expr='smug', tay='chi'), C('con', 700, face=-1, expr='surprised')], icons=[V(520, s=.75)], nen=0, cams=[[1.0, 506, 384], [1.6, 440, 400]],
      say='Tôi bảo, vườn của con, thầy giữ, không bán một sào nào.'),
 dict(bg='dong', cast=[C('toi', -120, to=360, mv=.9, expr='happy', do='gay'), C('con', -400, to=720, mv=.9, expr='happy')], nen=1,
      say='Tôi dắt anh đi một vòng, qua luống cải, luống rau muống xanh mướt.'),
 dict(bg='san', cast=[C('con', 400, pose='cui', expr='surprised')], icons=[I('bau', 600, 700, 1.3), I('bau', 820, 700, 1.3)], cams=[[1.0, 506, 384], [1.8, 560, 440]],
      say='Rồi tới hai hàng bầu cây giống dưới hiên, xếp thẳng tắp.'),
 dict(bg='san', cast=[C('con', 480, s=1.1, expr='happy', do='bat', act=[[0, 'lac']])], icons=[I('bau', 700, 700, 1.3)], cams=[[1.0, 506, 384], [1.8, 500, 360]],
      say='Anh cầm một bầu lá chuối lên, xoay đi xoay lại, rồi bật cười.'),
 dict(bg='nha', cast=[C('toi', 220, pose='ngoi', expr='happy'), C('con', 520, pose='ngoi', expr='happy'), C('giao', 820, face=-1, pose='ngoi', expr='happy')], icons=[I('noi', 370, 700, .6)], cams=[[1.0, 506, 384]],
      say='Bữa trưa, cả nhà ngồi quanh mâm, có cả ông giáo.'),
 dict(bg='nha', cast=[C('toi', 400, pose='ngoi', expr='normal', do='tien')], icons=[I('so_mo', 640, 680, .9)], cams=[[1.0, 506, 384], [1.8, 560, 420]],
      say='Ăn xong, tôi đặt lên chõng cuốn sổ thu chi và một gói vải buộc kỹ.'),
 dict(bg='nha', cast=[C('toi', 300, pose='ngoi', expr='happy', tay='chia'), C('con', 680, face=-1, pose='ngoi', expr='surprised')], icons=[I('so_mo', 490, 690, .7)], cams=[[1.0, 506, 384]],
      say='Tôi nói, đây là tiền của con, thầy để riêng một cột, chưa tiêu đồng nào.'),
 dict(bg='giay', lines=[dict(t='Tiền rau', at=0, fs=60), dict(t='Tiền cây giống', at=0, fs=60), dict(t='Tiền đổi công', at=0, fs=60)], icons=[I('so_mo', 506, 1060, 2.0)],
      say='Anh mở sổ, đọc từng dòng, tiền rau, tiền cây giống, tiền đổi công.'),
 dict(bg='nha', cast=[C('con', 440, pose='ngoi', expr='cry', do='giay')], icons=[I('so_mo', 660, 680, .8)], cams=[[1.0, 506, 384], [2.0, 470, 400]],
      say='Đến trang cuối, anh dừng ở dòng cộng, ngẩng lên nhìn tôi rất lâu.'),
 dict(bg='nha', cast=[C('giao', 700, face=-1, pose='ngoi', expr='happy', act=[[0, 'gat']]), C('con', 340, pose='ngoi', expr='surprised')], cams=[[1.0, 506, 384]],
      say='Ông giáo gật gù, bảo số tiền ấy đủ lo một đám cưới tử tế.'),
 dict(bg='nha', cast=[C('con', 340, pose='ngoi', expr='sad', act=[[0, 'lac']]), C('toi', 700, face=-1, pose='ngoi', expr='happy')], cams=[[1.0, 506, 384]],
      say='Anh lắc đầu, bảo con không muốn thầy phải nhịn ăn để dành cho con.'),
 dict(bg='nha', cast=[C('toi', 340, pose='ngoi', expr='happy', tay='chi'), C('con', 700, face=-1, pose='ngoi', expr='happy')], icons=[I('so_mo', 520, 690, .7)], cams=[[1.0, 506, 384], [1.6, 440, 420]],
      say='Tôi cười, thầy không nhịn, thầy bán rau mà ăn, sổ ghi cả đấy.'),
 dict(bg='dong', cast=[C('con', 300, pose='cui', expr='happy', do='gay', act=[[0, 'gat']]), C('toi', 760, face=-1, expr='happy')], icons=[V(580, s=.7)], nen=1, cams=[[1.0, 506, 384]],
      say='Chiều ấy, anh xắn quần, ra vườn cuốc đất cùng tôi.'),
 dict(bg='san', cast=[C('toi', 300, expr='happy', do='noi', tay='chi'), C('con', 680, face=-1, pose='cui', expr='normal')], icons=[I('bau', 500, 700, 1.3)], cams=[[1.0, 506, 384]],
      say='Tôi chỉ cho anh cách đảo bầu, cách tưới bằng gáo dừa đục lỗ.'),
 dict(bg='san', cast=[C('con', 400, expr='happy', do='noi', act=[[0, 'lac']])], icons=[V(-60, s=.75, to=760, run=1), I('bau', 600, 700, 1.3), I('bau', 820, 700, 1.3)],
      say='Anh học nhanh, tay làm thoăn thoắt, cậu Vàng chạy theo từng luống.'),
 dict(bg='san_dem', cast=[C('con', 340, expr='happy', tay='chi'), C('toi', 700, face=-1, expr='cry')], icons=[V(520, s=.75), I('den', 860, 680, .6)], cams=[[1.0, 506, 384]],
      say='Tối đó, anh bảo sẽ ở nhà mở rộng vườn ươm, không đi đồn điền nữa.'),
 dict(bg='mua', cast=[C('toi', 506, expr='sad')],
      say='Trong truyện, lão Hạc giữ trọn mảnh vườn cho con, còn mình thì sống rất kham khổ.'),
 dict(bg='mua', cast=[C('toi', 506, s=1.1, pose='ngoi', expr='sad', do='bat')],
      say='Lão ăn củ chuối, ăn sung luộc, ăn rau má, để không phạm vào đồng nào của con.'),
 dict(bg='mua', cast=[C('toi', 506, s=1.1, expr='cry', tay='om')],
      say='Lão bán cậu Vàng, rồi khóc hu hu như con nít.'),
 dict(bg='san', cast=[C('toi', 300, expr='happy'), C('con', 700, face=-1, expr='happy')], icons=[V(500, s=.8)], cams=[[1.0, 506, 384]],
      say='Ở đây, cậu Vàng vẫn còn, vườn vẫn xanh, và người cha được thấy con về.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='smug', tay='chi')],
      say='Kinh nghiệm hiện đại tôi mang theo chẳng có gì to tát.'),
 dict(bg='giay', lines=[dict(t='Ghi sổ', at=0, fs=60, mark='v', col='#2e7a3a'), dict(t='Đổi công', at=0, fs=60, mark='v', col='#2e7a3a'), dict(t='Giữ thứ mình thương', at=0, fs=56, mark='v', col='#2e7a3a')], icons=[V(506, 1080, 2.0)],
      say='Chỉ là ghi sổ, chia tiền, đổi công, và không bán đi thứ mình thương.'),
 dict(bg='san_dem', cast=[C('toi', 300, pose='ngoi', expr='happy'), C('con', 700, face=-1, pose='ngoi', expr='happy')], icons=[V(500, s=.8)], cams=[[1.0, 506, 384]],
      say='Đêm ấy, hai cha con và cậu Vàng ngồi ngoài hiên, nhìn trăng lên trên vườn rau.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.15, expr='happy')], icons=[V(720, s=.8)], cams=[[1.0, 506, 384], [2.2, 506, 330]],
      say='Hóa ra thứ giữ được con về không phải sự hy sinh cay đắng, mà là một người cha sống đàng hoàng.'),
]
for s in S: s['type'] = 'vv'
NAMES = ['Hạc', 'Vàng', 'Nam Cao', 'Liên Thiên']
def tts(x):
    for n in sorted(NAMES, key=len, reverse=True):
        x = re.sub(r'(?<!\[\[)(?<![\wÀ-ỹ])' + re.escape(n) + r'(?![\wÀ-ỹ])(?!\]\])', '[[' + n + ']]', x)
    return x
for s in S: s['tts'] = tts(s['say'])
sp = dict(style='vv', full=True, dao_dien=False, grade='none', format='vertical', title='Lão Hạc', part='(Tập 10)', series='LIÊN THIÊN – XUYÊN KHÔNG', badge='TẬP 10/10',
          hook_text='Xuyên không thành lão Hạc', end_text='HẾT', tts=True, speed=0.9, tag='lt-xklh10', cast=CAST, shots=S,
          thumb=dict(text='Ngày con về', hl='con về', sub='Xuyên không – Lão Hạc', badge='TẬP 10/10'))
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w'), ensure_ascii=False)
t = json.loads(json.dumps(sp)); t['tts'] = False
for s in t['shots']:
    n = [x for x in re.split(r'(?<=[.?!…])\s+', s['say']) if x]; d = 0.0; se = []
    for x in n: se.append(round(d, 2)); d += .3 * len(x.split()) + .35
    s['dur'] = d + .5; s['_sent'] = se
t['durs'] = [s['dur'] for s in t['shots']]
json.dump(t, open(os.path.join(OUT, 'dry.json'), 'w'), ensure_ascii=False)
print(len(S), 'canh', sum(len(s['say'].split()) for s in S), 'tu', round(sum(t['durs'])), 's')
