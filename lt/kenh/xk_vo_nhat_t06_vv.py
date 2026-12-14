"""LIÊN THIÊN – XUYÊN KHÔNG: Vợ nhặt, Tập 6/10 «Phiên chợ rổ rá».
PHÓNG TÁC: thị đan rổ, tôi đổi công lấy tre, cả nhà chia khâu chẻ–vót–đan, ngâm nan dưới bùn ao rồi gác bếp hun khói; phiên chợ vắng thì nhận vá rổ cũ,
lấy công bằng khoai/gạo; tôi khuân hàng thuê; ghi sổ, tiền bỏ ống tre để dành đóng thuế; đứa bé đói ở đầu chợ (kết) là sáng tác.
Chi tiết truyện gốc (Kim Lân), mỗi chi tiết ≥ 2 nguồn (kiểm 15/12 lượt 00:23):
- nhà văn không đặt tên cho người vợ nhặt, chỉ gọi "thị", "người đàn bà", "cô ả" (luatduonggia "nhân vật vợ nhặt vô danh nhưng không vô nghĩa"; luatminhkhue cảm nhận nhân vật thị; loigiaihay phân tích nhân vật vợ Tràng);
- Tràng dân ngụ cư, kéo xe thuê ở chợ tỉnh, nạn đói Ất Dậu (vietjack tóm tắt; loigiaihay phân tích Tràng; hoatieu tóm tắt);
- tiếng trống thúc thuế (tập 5: tuyensinh247; letrandieuthu).
ĐÃ BỎ: chuyện Thái Nguyên, Bắc Giang phá kho thóc – để tập 8; mọi giá cả cụ thể (không có nguồn); tả người chết đói (luật).
Kiến thức hiện đại: chia khâu như dây chuyền; ngâm tre/nan trong nước bùn cho bớt tinh bột rồi hun khói gác bếp để đỡ mọt (cách cổ truyền, đúng khoa học);
năm đói người ít mua đồ mới → nhận sửa đồ cũ, ít vốn; nhận trả bằng hiện vật; ghi sổ, tách tiền thuế riêng. Không hứa thu nhập.
python3 xk_vo_nhat_t06_vv.py <thu_muc_ra> -> spec.json + dry.json
"""
import json, os, re, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
CAST = {
    'toi': dict(tag='TRÀNG (TÔI)', toc='ngan', mat='rau', da='#b8865a', ao='#5a4a3a', quan='#3a3028'),
    'thi': dict(tag='THỊ', toc='mai', ao='#7a6a62', dai=True, quan='#3e3a34'),
    'me': dict(tag='BÀ CỤ TỨ', toc='bac', ao='#4a4a52', quan='#3e3a34', dai=True),
    'hx': dict(tag='HÀNG XÓM', toc='khan', ao='#6a5a4a', quan='#cfc4ac'),
    'mo': dict(tag='ÔNG MÕ', toc='khan', mat='ria', ao='#3a3a4a', quan='#cfc4ac'),
    'ong': dict(tag='ÔNG LÃO', toc='bac', mat='rau', ao='#6a5a42', quan='#cfc4ac'),
}
C = lambda c, x, **k: dict(c=c, x=x, **k)
I = lambda k, x, y=700, s=1.0, **kw: dict(k=k, x=x, y=y, s=s, **kw)
P2 = [[1.0, 506, 384]]
Z1 = [[1.0, 506, 384], [1.25, 506, 430]]
ZI = [[1.25, 506, 430]]
S = [
 dict(bg='nha_dem', cast=[C('toi', 506, s=1.15, expr='surprised', act=[[0, 'run']])], cams=[[1.0, 506, 384], [2.2, 506, 330]],
      say='Tôi là người xuyên không vào thân anh Tràng.'),
 dict(bg='nha_dem', cast=[C('thi', 300, expr='happy', do='ro'), C('toi', 720, face=-1, pose='ngoi', expr='surprised')], cams=P2,
      say='Tập trước, trống thúc thuế nổi lên, rồi thị giơ cho tôi xem cái rổ con vừa đan.'),
 dict(bg='nha_dem', cast=[C('toi', 480, s=1.15, expr='happy', do='ro')], cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Tôi lật cái rổ, nan khít, vành tròn, chẳng kém rổ ngoài chợ.'),
 dict(bg='nha_dem', cast=[C('thi', 480, s=1.1, pose='ngoi', expr='normal')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Thị cúi mặt, bảo hồi còn ở với mẹ, thị vẫn ngồi đan rổ thuê cho người ta.'),
 dict(bg='giay', lines=[dict(t='Truyện gốc', at=0, fs=62), dict(t='THỊ KHÔNG CÓ TÊN', at=0, fs=66, mark='v', col='#a83a2a'), dict(t='chỉ gọi là "thị"', at=0, fs=58)], icons=[I('dan_ro', 506, 1200, 1.3)],
      say='Trong truyện gốc, Kim Lân không đặt tên cho thị, chỉ gọi là thị, là người đàn bà.'),
 dict(bg='nha_dem', cast=[C('thi', 280, pose='ngoi', expr='happy')], icons=[I('dan_ro', 690, 740, 1.0)], cams=ZI,
      say='Vậy mà đôi bàn tay ấy, lúc này là vốn quý nhất của nhà tôi.'),
 dict(bg='xom', cast=[C('toi', 280, expr='sad', tay='chi')], icons=[I('rao_do', 700, 740, 1.5)], cams=ZI,
      say='Có điều, đan rổ thì phải có tre, mà nhà tôi chỉ còn cái rào tre đổ.'),
 dict(bg='xom', cast=[C('toi', -300, to=440, mv=0.6, expr='normal')], nen=1,
      say='Sáng hôm sau, tôi sang nhà ông lão đầu xóm, chỗ có bụi tre già.'),
 dict(bg='xom', cast=[C('toi', 300, expr='normal', tay='chi'), C('ong', 720, face=-1, expr='surprised')], cams=P2,
      say='Tôi xin đổi công, cuốc cho ông nửa sào vườn, lấy ba cây tre.'),
 dict(bg='xom', cast=[C('ong', 480, s=1.15, expr='happy')], cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Ông lão gật đầu, bảo lúc này sức trai còn quý hơn tiền.'),
 dict(bg='xom', cast=[C('toi', 480, s=1.1, pose='cui', expr='normal', act=[[0, 'gat'], [0.6, 'gat'], [1.2, 'gat']])], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Cả buổi sáng tôi cuốc đất, mồ hôi ướt đẫm lưng áo.'),
 dict(bg='xom', cast=[C('thi', 300, expr='happy'), C('toi', 1000, to=720, mv=0.6, face=-1, expr='happy', do='gay')], nen=0,
      say='Trưa, tôi vác ba cây tre về, thị đã đứng đợi ở đầu ngõ.'),
 dict(bg='xom', cast=[C('toi', 280, pose='cui', expr='normal', act=[[0, 'gat'], [0.5, 'gat'], [1.0, 'gat']])], icons=[I('bo_nan', 700, 760, 1.0)], cams=ZI,
      say='Tôi chẻ tre thành nan, mẹ ngồi vót cho mỏng, còn thị ngồi đan.'),
 dict(bg='giay', lines=[dict(t='Tôi chẻ', at=0, fs=66), dict(t='U VÓT – THỊ ĐAN', at=0.6, fs=68, mark='v', col='#2e7a3a'), dict(t='mỗi người một khâu', at=1.2, fs=56)], icons=[I('bo_nan', 506, 1220, 1.2)],
      say='Mỗi người một khâu, như một cái xưởng nhỏ, nhanh hơn hẳn ai nấy tự làm.'),
 dict(bg='xom', cast=[C('toi', 300, expr='normal', tay='chi'), C('me', 720, face=-1, pose='ngoi', expr='surprised')], cams=P2,
      say='Nhưng trước khi đan, tôi bắt cả nhà làm thêm một việc.'),
 dict(bg='ao', cast=[C('toi', 480, s=1.1, pose='cui', expr='normal', act=[[0.3, 'gat'], [0.9, 'gat']])], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Tôi đem cả bó nan dìm xuống bùn ao, ngâm ba hôm.'),
 dict(bg='giay', lines=[dict(t='Ngâm nan dưới ao', at=0, fs=60), dict(t='RỔ ĐỠ MỌT', at=0, fs=76, mark='v', col='#2e7a3a'), dict(t='rồi gác bếp hun khói', at=0, fs=54)], icons=[I('bo_nan', 506, 1220, 1.2)],
      say='Ngâm cho tre ra bớt chất bột, rồi gác bếp hun khói, rổ đan ra đỡ mọt.'),
 dict(bg='nha', cast=[C('me', 480, s=1.15, pose='ngoi', expr='happy')], cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Mẹ tôi cười, bảo cách này các cụ ngày xưa vẫn làm, sao mày biết?'),
 dict(bg='nha', cast=[C('toi', 480, s=1.1, expr='happy')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Tôi gãi đầu, bảo con nghe người ta nói ngoài chợ tỉnh.'),
 dict(bg='nha', cast=[C('thi', 280, pose='ngoi', expr='normal')], icons=[I('dan_ro', 690, 740, 1.0)], cams=ZI,
      say='Trong ba hôm chờ nan, thị đan bằng mấy nan tre cũ còn trong nhà.'),
 dict(bg='nha', cast=[C('thi', 480, s=1.15, pose='ngoi', expr='happy')], icons=[I('dan_ro', 506, 760, 0.9)], cams=[[1.0, 506, 384], [1.6, 506, 440]],
      say='Tay thị luồn nan thoăn thoắt, cái rổ nhỏ cứ thế thành hình.'),
 dict(bg='nha_dem', cast=[C('me', 280, pose='ngoi', expr='normal'), C('thi', 600, pose='ngoi', expr='happy'), C('toi', 900, face=-1, pose='ngoi', expr='normal')], cams=P2,
      say='Tối nào cũng vậy, ba người ngồi quanh ngọn đèn dầu, tiếng nan sột soạt.'),
 dict(bg='nha', cast=[C('thi', 280, expr='happy')], icons=[I('sap_ro', 720, 760, 1.0)], cams=ZI,
      say='Đến phiên chợ, nhà tôi có năm cái rổ, hai cái thúng con và một cái mẹt.'),
 dict(bg='xom', cast=[C('toi', -300, to=420, mv=0.6, expr='normal', do='gay'), C('thi', -560, to=160, mv=0.6, expr='happy', tag=False)], nen=0,
      say='Tôi gánh hàng, thị đi bên cạnh, ra chợ tỉnh từ lúc gà gáy.'),
 dict(bg='cho_tinh', cast=[C('toi', 280, expr='sad')], nen=1, cams=ZI,
      say='Chợ phiên năm đói vắng hoe, người đi chợ ít, người có tiền lại càng ít.'),
 dict(bg='cho_tinh', cast=[C('thi', 280, pose='ngoi', expr='sad')], icons=[I('sap_ro', 720, 760, 1.0)], cams=ZI,
      say='Thị bày hàng lên tấm phên, ngồi chờ, mà cả buổi sáng chẳng ai hỏi.'),
 dict(bg='cho_tinh', cast=[C('toi', 780, face=-1, s=1.15, expr='normal')], cams=[[1.0, 506, 384], [1.25, 620, 430]],
      say='Tôi nhìn một lúc thì hiểu, năm đói, chẳng ai mua rổ mới.'),
 dict(bg='cho_tinh', cast=[C('toi', 780, face=-1, s=1.1, expr='happy', tay='chi')], cams=[[1.0, 506, 384], [1.25, 620, 430]],
      say='Nhưng nhà nào cũng có cái rổ cũ, thủng đáy, long vành.'),
 dict(bg='cho_tinh', cast=[C('toi', 300, expr='happy', tay='chi'), C('thi', 720, face=-1, pose='ngoi', expr='surprised')], cams=P2,
      say='Tôi bảo thị, mình không chỉ bán rổ, mình nhận vá rổ cũ ngay tại chỗ.'),
 dict(bg='cho_tinh', cast=[C('toi', 780, face=-1, s=1.1, pose='cui', expr='normal', act=[[0.3, 'gat'], [0.9, 'gat']])], cams=[[1.0, 506, 384], [1.25, 620, 430]],
      say='Tôi lấy than viết mấy chữ lên mảnh gỗ, dựng trước gian hàng.'),
 dict(bg='giay', lines=[dict(t='VÁ RỔ CŨ', at=0, fs=84, mark='v', col='#a83a2a'), dict(t='lấy công rẻ', at=0.6, fs=62), dict(t='trả khoai cũng được', at=1.2, fs=50)], icons=[I('sap_ro', 506, 1210, 1.1)],
      say='Vá rổ cũ, công rẻ, không có tiền thì trả khoai, trả gạo cũng được.'),
 dict(bg='cho_tinh', cast=[C('hx', -300, to=300, mv=0.6, expr='normal', do='ro'), C('thi', 720, face=-1, pose='ngoi', expr='happy')], nen=1,
      say='Một bà cụ ôm cái rổ thủng lại hỏi, vá cái này bao nhiêu.'),
 dict(bg='cho_tinh', cast=[C('thi', 280, pose='ngoi', expr='happy')], icons=[I('dan_ro', 690, 740, 1.0)], cams=ZI,
      say='Thị rút nan gãy, luồn nan mới vào, chỉ một lúc là đáy rổ kín lại.'),
 dict(bg='cho_tinh', cast=[C('hx', 300, expr='happy'), C('thi', 720, face=-1, pose='ngoi', expr='happy')], cams=P2,
      say='Bà cụ trả hai củ khoai, rồi đi gọi thêm mấy người hàng xóm nữa.'),
 dict(bg='cho_tinh', cast=[C('thi', 280, pose='ngoi', expr='happy')], nen=1, icons=[I('sap_ro', 720, 760, 1.0)], cams=ZI,
      say='Đến trưa, quanh gian hàng đã có cả một dãy rổ rá chờ vá.'),
 dict(bg='cho_tinh', cast=[C('hx', 780, face=-1, s=1.15, expr='happy', do='ro')], cams=[[1.0, 506, 384], [1.25, 620, 430]],
      say='Người mang rổ đến vá, thấy rổ mới đan đẹp, lại mua luôn một cái.'),
 dict(bg='cho_tinh', cast=[C('hx', 300, expr='normal'), C('thi', 720, face=-1, pose='ngoi', expr='surprised')], cams=P2,
      say='Có người hỏi thị tên gì, để phiên sau còn tìm.'),
 dict(bg='cho_tinh', cast=[C('thi', 780, face=-1, s=1.15, pose='ngoi', expr='happy')], cams=[[1.0, 506, 384], [1.25, 620, 430]],
      say='Thị ngập ngừng, rồi cười, cứ gọi là vợ anh Tràng ở xóm ngụ cư.'),
 dict(bg='cho_tinh', cast=[C('toi', 780, face=-1, s=1.15, expr='happy')], cams=[[1.0, 506, 384], [1.25, 620, 430]],
      say='Tôi đứng sau lưng thị, thấy mặt mình nóng ran.'),
 dict(bg='cho_tinh', cast=[C('toi', 280, expr='normal', do='thung')], icons=[I('xe_thoc', 740, 760, 1.0)], cams=ZI,
      say='Thị vá rổ, còn tôi đi khuân hàng thuê cho mấy gian gạo.'),
 dict(bg='cho_tinh', cast=[C('toi', 780, face=-1, s=1.1, expr='normal', do='thung')], nen=1, cams=[[1.0, 506, 384], [1.25, 620, 430]],
      say='Ai cần vác bao, kéo xe, tôi đều làm, lấy công bằng tiền hay bằng gạo.'),
 dict(bg='cho_tinh', cast=[C('toi', 280, pose='ngoi', expr='normal', do='so')], icons=[I('sap_ro', 720, 760, 1.0)], cams=ZI,
      say='Chiều tan chợ, tôi ghi vào cuốn sổ con từng thứ thu được.'),
 dict(bg='giay', lines=[dict(t='Bán 3 rổ mới', at=0, fs=62), dict(t='Vá 9 rổ cũ', at=0.6, fs=62), dict(t='+ CÔNG KHUÂN HÀNG', at=1.2, fs=58, mark='v', col='#2e7a3a')],
      say='Bán ba rổ mới, vá chín rổ cũ, cộng tiền công khuân hàng của tôi.'),
 dict(bg='cho_tinh', cast=[C('toi', 300, pose='ngoi', expr='happy', do='so'), C('thi', 720, face=-1, pose='ngoi', expr='happy')], cams=P2,
      say='Được mấy hào bạc, bảy củ khoai và gần một bơ gạo.'),
 dict(bg='cho_tinh', cast=[C('thi', 780, face=-1, s=1.1, pose='ngoi', expr='happy', tay='chi')], cams=[[1.0, 506, 384], [1.25, 620, 430]],
      say='Lại có bốn nhà đặt đan rổ mới, hẹn phiên sau đến lấy.'),
 dict(bg='cho_tinh', cast=[C('toi', 780, face=-1, s=1.1, pose='ngoi', expr='normal', do='ong_tre')], cams=[[1.0, 506, 384], [1.25, 620, 430]],
      say='Tôi chia làm hai phần, tiền thì bỏ vào ống tre, để dành đóng thuế.'),
 dict(bg='giay', lines=[dict(t='TIỀN → ỐNG TRE', at=0, fs=68, mark='v', col='#a83a2a'), dict(t='để dành đóng thuế', at=0.6, fs=56), dict(t='Khoai, gạo → ăn', at=1.2, fs=62)],
      say='Khoai, gạo mang về ăn, còn ống tiền thuế thì không ai được đụng.'),
 dict(bg='cho_tinh', cast=[C('thi', 780, face=-1, s=1.15, pose='ngoi', expr='happy')], cams=[[1.0, 506, 384], [1.25, 620, 430]],
      say='Thị nhìn cái ống tre, mắt sáng lên, bảo phiên sau em đan gấp đôi.'),
 dict(bg='cho_tinh', cast=[C('toi', 300, expr='normal', tay='chi'), C('thi', 720, face=-1, pose='ngoi', expr='happy')], cams=P2,
      say='Tôi dặn đừng thức khuya, đang đói mà làm quá sức thì dễ ốm.'),
 dict(bg='cho_tinh', cast=[C('toi', 420, to=900, mv=0.6, expr='happy', do='gay'), C('thi', 160, to=620, mv=0.6, expr='happy', tag=False)], nen=0,
      say='Hai vợ chồng thu phên, gánh đồ ra về, nắng đã ngả sang chiều.'),
 dict(bg='cho_tinh', cast=[C('toi', 280, expr='surprised')], nen=1, cams=ZI,
      say='Ra đến đầu chợ, tôi thấy một đám người gầy rộc ngồi dọc vệ đường.'),
 dict(bg='cho_tinh', cast=[C('toi', 720, face=-1, expr='surprised', do='thung')], cams=P2,
      say='Một đứa bé chừng sáu tuổi đứng chắn trước mặt tôi, mắt không rời mấy củ khoai trong thúng.'),
 dict(bg='cho_tinh', cast=[C('toi', 780, face=-1, s=1.15, expr='sad', do='thung')], cams=[[1.0, 506, 384], [1.25, 620, 430]],
      say='Nó chìa hai bàn tay gầy guộc ra, mà không nói được câu nào.'),
]
for s in S: s['type'] = 'vv'
NAMES = ['Tràng', 'bà cụ Tứ', 'Chí Phèo', 'Kim Lân', 'Liên Thiên', 'Ất Dậu', 'Liên đoàn']
def tts(x):
    for n in sorted(NAMES, key=len, reverse=True):
        x = re.sub(r'(?<!\[\[)(?<![\wÀ-ỹ])' + re.escape(n) + r'(?![\wÀ-ỹ])(?!\]\])', '[[' + n + ']]', x)
    return x
for s in S: s['tts'] = tts(s['say'])
sp = dict(style='vv', full=True, dao_dien=False, grade='none', format='vertical', title='Vợ nhặt', part='(Tập 6)', series='LIÊN THIÊN – XUYÊN KHÔNG', badge='TẬP 6/10',
          hook_text='Xuyên không thành anh Tràng', end_text='CÒN TIẾP', tts=True, speed=0.9, tag='lt-xkvn6', cast=CAST, shots=S,
          thumb=dict(text='Phiên chợ rổ rá', hl='rổ rá', sub='Xuyên không – Vợ nhặt', badge='TẬP 6/10'))
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w'), ensure_ascii=False)
t = json.loads(json.dumps(sp)); t['tts'] = False
for s in t['shots']:
    n = [x for x in re.split(r'(?<=[.?!…])\s+', s['say']) if x]; d = 0.0; se = []
    for x in n: se.append(round(d, 2)); d += .3 * len(x.split()) + .35
    s['dur'] = d + .5; s['_sent'] = se
t['durs'] = [s['dur'] for s in t['shots']]
json.dump(t, open(os.path.join(OUT, 'dry.json'), 'w'), ensure_ascii=False)
print(len(S), 'canh', sum(len(s['say'].split()) for s in S), 'tu', round(sum(t['durs'])), 's')
