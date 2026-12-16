"""LIÊN THIÊN – XUYÊN KHÔNG: Vợ nhặt, Tập 8 «Một chiếc bếp khác thường» (CHUẨN MỚI, theo kịch bản sản xuất 46 cú máy; 17/12/2026).
Thay bản tập 8 cũ («Lá cờ trên đê», đã gác). TOÀN PHÓNG TÁC theo dàn ý của chủ; không có chi tiết nguyên tác mới.
Kiến thức: bếp kín có cửa gió, miệng khít nồi nên đỡ tốn củi; đất sét trộn rơm, tro trấu; đất ướt gặp lửa to thì nứt; nấu ủ trong rơm; khoai lát phơi khô, gác bếp; nước uống đun sôi; đỗ ngâm nước ấm thì nứt nanh.
python3 xk_vo_nhat_t08_vv.py <thu_muc_ra> -> spec.json + dry.json"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _khung_tap import *
L = lambda t, c=None, m=None, fs=58: dict(t=t, at=0, fs=fs, **({'col': c} if c else {}), **({'mark': m} if m else {}))
XL, DO_ = '#2e7a3a', '#a83a2a'
P = [
 [ # P01 mở đầu
  dict(bg='xom', cast=[C('toi', 420, s=1.15, expr='surprised', act=[[0, 'run']])], icons=[I('bep_ba_hon', 800, 740, .9)], cams=[[1.0, 506, 384], [1.8, 430, 360]], say='Tôi là người xuyên không vào thân anh Tràng.'),
  dict(bg='xom', cast=[C('toi', 60, to=270, mv=.5, expr='normal'), C('thi', 840, face=-1, pose='ngoi', expr='sad', act=[[0, 'lam']])], icons=[I('bep_ba_hon', 560, 745, 1.0)], cams=WIDE, say='Tập trước, nồi cháo chung cứu được mẹ con bé Tí, nhưng cái bếp thì ăn sạch củi nhà tôi.'),
  dict(bg='xom', cast=[C('thi', 620, face=-1, pose='ngoi', expr='sad', act=[[0.5, 'gat']]), OT('toi')], icons=[I('bep_ba_hon', 850, 745, .8)], cams=[[1.2, 520, 440]], say='Thị còn nhắc chuyện mạn Thái Nguyên phá kho, nhưng trước mắt, nhà tôi cần lửa đã.'),
 ],
 [ # P02 hết củi
  dict(bg='xom', cast=[], icons=[I('om_cui', 506, 690, 1.6)], nen=0, cams=[[1.3, 506, 400], [1.7, 506, 560]], say='Đống củi góc sân chỉ còn đúng một ôm.'),
  dict(bg='xom', cast=[C('hx', 1000, to=640, mv=.6, expr='sad', do='cui'), C('be', 280, s=.78, pose='cui', expr='normal', do='ro', act=[[0, 'lam']])], nen=3, cams=WIDE, say='Cả xóm ngụ cư đi mót từng cành khô, còn rơm thì phải để dành lợp mái.'),
  dict(bg='xom', cast=[C('toi', 270, do='cui', expr='sad'), C('me', 980, to=700, mv=.5, face=-1, do='gay', expr='sad')], cams=MED, say='Mẹ tôi bảo, đói thì còn nhịn được, chứ không có lửa thì đến cháo cám cũng không nấu nổi.'),
  dict(bg='xom', cast=[C('toi', 330, pose='ngoi', expr='sad', act=[[0.4, 'gat']])], icons=[I('bep_ba_hon', 700, 745, 1.1)], cams=[[2.1, 330, 470], [1.6, 690, 520]], say='Tôi ngồi nhìn cái bếp ba hòn đầu rau, lửa phả ra tứ phía, nồi chỉ hứng được một ít.'),
  dict(bg='xom', cast=[C('toi', 300, pose='ngoi', expr='surprised', tay='chi', act=[[0, 'nhay']])], icons=[I('bep_ba_hon', 740, 745, 1.0)], cams=WIDE, say='Hóa ra nhà tôi không thiếu củi, mà là đang đốt củi để sưởi cho cái sân.'),
 ],
 [ # P03 vẽ bếp
  dict(bg='nha', cast=[C('toi', -200, to=430, mv=.6, expr='happy', do='ong_tre')], say='Ở thời tôi, người ta làm bếp kín, giữ lửa trong lòng bếp, dồn hết sức nóng lên đáy nồi.'),
  dict(bg='nha', cast=[C('toi', 560, s=1.1, tay='chi', expr='normal', act=[[0, 'lam']])], cams=CU(600, 400, 1.8), say='Tôi bẻ mẩu than, vẽ luôn lên vách đất.'),
  dict(bg='giay', lines=[L('1. Lòng bếp kín', None, 'v'), L('2. Cửa gió ở dưới', None, 'v'), L('3. Miệng khít nồi', None, 'v')], icons=[I('bep_cat', 540, 1210, 1.35)], say='Ba thứ thôi, lòng bếp kín, một cửa gió ở dưới, miệng bếp khít vừa đáy nồi.'),
  dict(bg='nha', cast=[C('toi', 270, tay='chi', expr='happy'), C('thi', 1100, to=720, mv=.5, face=-1, do='thung', expr='surprised')], cams=WIDE, say='Thị hỏi, bếp gì mà lắm cửa thế. Tôi bảo, bếp ăn ít củi.'),
  dict(bg='nha', cast=[C('me', 700, face=-1, do='gay', expr='happy', act=[[0.2, 'lac']])], cams=CU(700), say='Mẹ tôi lắc đầu cười, các cụ nấu ba hòn đầu rau cả đời, có làm sao đâu.'),
 ],
 [ # P04 đào đất
  dict(bg='ao', cast=[C('toi', -260, to=520, mv=.65, do='cuoc', expr='normal')], say='Tôi vác cuốc ra bờ ao, chỗ đất sét dẻo quánh mà mấy hôm trước tôi đã để ý.'),
  dict(bg='ao', cast=[C('toi', 430, do='cuoc', expr='normal', act=[[0, 'cuoc']])], cams=[[1.3, 470, 430]], say='Lớp trên là bùn đen, đào xuống một gang tay mới gặp đất sét vàng.'),
  dict(bg='ao', cast=[C('toi', 480, tay='gio', expr='happy', act=[[0.2, 'gat']])], cams=CU(480, 400, 1.9), say='Tôi nắm thử một nắm, bóp thật chặt, mở tay ra vẫn nguyên hình, không vỡ.'),
  dict(bg='ao', cast=[C('toi', 260, pose='ngoi', expr='normal'), C('thi', 1120, to=700, mv=.55, face=-1, do='thung', expr='happy')], cams=WIDE, say='Thị gánh ra một thúng rơm vụn với tro trấu xin ở nhà xay lúa đầu xóm.'),
  dict(bg='ao', cast=[], nen=0, icons=[I('nhao_dat', 506, 760, 1.6)], cams=[[1.3, 506, 430], [1.6, 506, 500]], say='Đất sét trộn rơm cho dai, trộn tro trấu cho giữ nóng, nhào đến khi không còn dính tay.'),
 ],
 [ # P05 đắp bếp
  dict(bg='xom', cast=[C('toi', 250, pose='ngoi', expr='normal', act=[[0, 'lam']]), C('thi', 810, face=-1, pose='cui', do='thung', expr='normal', act=[[0, 'lam']])], icons=[I('bep_dap', 530, 750, 1.15)], cams=[[1.0, 506, 384], [1.25, 506, 430]], say='Tôi đắp một cái lò thấp ngang đầu gối, lòng rỗng như cái chum nằm nghiêng.'),
  dict(bg='xom', cast=[], nen=0, icons=[I('bep_dat', 506, 760, 1.7)], cams=[[1.5, 506, 380], [1.9, 506, 560]], say='Phía dưới khoét một lỗ nhỏ bằng nắm tay, lửa sẽ hút gió từ đó lên.'),
  dict(bg='xom', cast=[C('toi', 240, pose='ngoi', expr='normal', tay='chi'), C('thi', 830, face=-1, expr='happy', act=[[0.3, 'gat']])], icons=[I('bep_noi', 530, 750, 1.1)], cams=[[1.2, 520, 430]], say='Thị úp cái nồi đất lên ướm, tôi gọt miệng bếp cho khít. Chỉ chừa một khe nhỏ cho khói thoát.'),
  dict(bg='xom', cast=[C('toi', 230, expr='happy', tay='gio'), C('thi', 700, face=-1, expr='happy'), C('me', 1000, to=880, mv=.5, face=-1, do='gay', expr='surprised', tag=False)], icons=[I('bep_dat', 460, 750, 1.0)], cams=WIDE, say='Chiều xuống, cái bếp đất nằm giữa sân, trông như một cái tổ mối.'),
 ],
 [ # P06 hỏng
  dict(bg='xom', cast=[C('toi', 270, pose='ngoi', expr='normal', do='cui', act=[[0, 'thoi']])], icons=[I('bep_noi', 660, 750, 1.2)], cams=MED, say='Đói quá, chiều ấy tôi không chờ đất khô, nhóm lửa thử luôn.'),
  dict(bg='xom', cast=[], nen=0, icons=[I('bep_nut', 506, 770, 1.6)], cams=[[1.5, 506, 450], [1.8, 520, 470]], say='Lửa vừa bén, thành bếp nứt toác một đường dài, khói phụt ra mù mịt.'),
  dict(bg='xom', cast=[C('toi', 230, expr='cry', tay='gio', act=[[0, 'vay'], [0, 'run']]), C('thi', 790, face=-1, expr='scared', act=[[0, 'run']])], icons=[I('bep_nut', 520, 750, 1.0)], cams=WIDE, say='Hai vợ chồng ho sặc sụa, tay quạt lia lịa mà khói vẫn cuốn kín cả sân.'),
  dict(bg='xom', cast=[C('hx', 560, expr='happy', act=[[0, 'cuoi']]), C('be', 860, to=800, mv=.3, s=.78, face=-1, expr='surprised', tag=False)], icons=[I('rao', 300, 745, 1.3)], cams=[[1.3, 520, 430]], say='Bà hàng xóm đứng bên rào cười ngặt nghẽo, bếp mới gì mà khói hơn cả bếp cũ.'),
  dict(bg='xom', cast=[C('toi', 480, pose='ngoi', expr='sad', act=[[0.5, 'gat']])], cams=[[2.0, 480, 470], [2.4, 480, 470]], say='Tôi ngồi phệt xuống, mặt lấm tro, biết ngay mình sai ở đâu.'),
 ],
 [ # P07 sửa
  dict(bg='giay', lines=[L('Đất còn ướt'), L('+ lửa to', DO_, 'x', 64), L('= nứt', DO_, None, 70)], icons=[I('bep_nut', 520, 1210, 1.25)], say='Đất sét còn ướt mà gặp lửa to, hơi nước bốc ra không kịp, thành bếp nứt là phải.'),
  dict(bg='xom', cast=[C('toi', 260, pose='ngoi', expr='normal', act=[[0, 'lam']])], icons=[I('bep_dap', 640, 750, 1.15)], cams=[[1.3, 480, 430]], say='Sáng hôm sau, tôi trộn thêm tro trấu, trát lại chỗ nứt, miết thật phẳng.'),
  dict(bg='xom', cast=[C('thi', 830, face=-1, do='la', expr='normal', act=[[0, 'lam']])], icons=[I('bep_che', 430, 750, 1.15)], cams=WIDE, say='Thị cắm hai cành tre, phủ tàu lá chuối che nắng, để bếp khô dần trong bóng râm hai ngày.'),
  dict(bg='xom_dem', cast=[C('toi', 290, pose='ngoi', expr='normal', do='cui', act=[[0.2, 'thoi']])], icons=[I('bep_lua_nho', 670, 750, 1.2)], nen=0, cams=[[1.15, 506, 430], [1.4, 520, 450]], say='Tối thứ hai, tôi nhóm một mồi lửa nhỏ, để bếp nóng lên từ từ. Giống như người ta nung nồi đất.'),
  dict(bg='xom', cast=[], nen=0, icons=[I('bep_dat', 506, 770, 1.7)], cams=CU(506, 480, 1.7), say='Sáng ra, thành bếp khô cứng, gõ vào kêu cốc cốc.'),
 ],
 [ # P08 bếp chạy
  dict(bg='xom', cast=[C('toi', 230, pose='ngoi', expr='normal', act=[[0, 'thoi']]), C('thi', 820, face=-1, do='cui', expr='surprised', act=[[0.4, 'gat']])], icons=[I('bep_chay', 535, 750, 1.1)], cams=[[1.08, 506, 400]], say='Lần này tôi chỉ đẩy ba que củi nhỏ, lửa hút gió phù phù, cháy đều mà gần như không có khói.'),
  dict(bg='giay', lines=[L('Lửa bám đáy nồi', XL, 'v', 64)], icons=[I('bep_cat', 540, 1225, 1.45)], say='Ngọn lửa bám sát đáy nồi, không phả ra ngoài nữa.'),
  dict(bg='xom', cast=[C('me', 640, face=-1, pose='ngoi', expr='surprised', act=[[0.6, 'gat']]), OT('toi', 120)], icons=[I('bep_chay', 860, 745, .9)], cams=[[1.2, 540, 440]], say='Nồi cháo sôi sớm hơn hẳn, mẹ tôi ngồi xuống, nhìn mãi không tin.'),
  dict(bg='xom', cast=[C('toi', 160, to=440, mv=.55, do='noi', expr='normal')], icons=[I('o_rom_trong', 740, 755, 1.1)], cams=WIDE, say='Cháo vừa sôi, tôi nhấc nồi đặt vào một ổ rơm khô, ủ kín, rút củi ra để dành.'),
  dict(bg='xom', cast=[C('thi', 270, pose='ngoi', expr='surprised', act=[[0, 'lam']])], icons=[I('o_rom', 660, 755, 1.2)], cams=MED, say='Ở thời tôi gọi là nấu ủ, hơi nóng tự làm chín nốt.'),
  dict(bg='xom', cast=[], nen=0, icons=[I('o_rom_mo', 506, 770, 1.6)], cams=[[1.4, 506, 450], [1.8, 506, 500]], say='Một lúc sau mở ra, cháo vẫn nóng hôi hổi, gạo nở mềm.'),
  dict(bg='xom', cast=[C('me', 480, do='bat', expr='happy', act=[[0.2, 'gat']])], cams=CU(480, 400, 2.1), say='Mẹ tôi húp thử một thìa, gật đầu, rồi đưa ngay bát cho con dâu.'),
  dict(bg='giay', lines=[L('1 bó củi'), L('trước, đủ 1 bữa', DO_), L('nay, dư gần nửa', XL, 'v')], icons=[I('om_cui', 520, 1200, 1.9)], say='Bó củi hôm trước chỉ đủ một bữa, nay dư ra gần một nửa.'),
 ],
 [ # P09 giữ đồ ăn
  dict(bg='xom', cast=[C('toi', 230, pose='ngoi', expr='normal'), C('thi', 820, face=-1, pose='ngoi', expr='happy', act=[[0, 'lam']])], icons=[I('met_khoai', 535, 735, 1.1)], cams=[[1.08, 506, 400]], say='Bếp kín giữ than hồng lâu, tôi tận dụng luôn hơi nóng đó để làm khô đồ ăn.'),
  dict(bg='xom', cast=[], nen=1, icons=[I('met_khoai', 506, 750, 1.6)], cams=[[1.5, 506, 520], [1.2, 506, 430]], say='Khoai thái lát mỏng, ban ngày đem phơi nắng cho se mặt.'),
  dict(bg='xom_dem', nen=0, cast=[C('toi', 240, tay='gio', expr='normal')], icons=[I('gac_bep', 650, 750, 1.15)], cams=WIDE, say='Tối gác lên trên bếp cho khô hẳn, để được lâu mà không mốc.'),
  dict(bg='xom', cast=[C('thi', 60, to=430, mv=.6, do='noi', expr='normal')], icons=[I('chum', 720, 750, 1.0)], cams=MED, say='Nồi nước đun bằng lửa thừa, để nguội rồi đổ vào ang, cả nhà uống nước chín.'),
  dict(bg='xom', cast=[C('me', 520, pose='ngoi', expr='happy', act=[[0.2, 'gat'], [0.2, 'cuoi']])], cams=CU(520, 480), say='Mẹ tôi gật gù, cái bếp này ăn ít củi mà làm được lắm việc.'),
 ],
 [ # P10 hàng xóm
  dict(bg='lang', cast=[C('hx', 520, expr='surprised', tay='chi', act=[[0.2, 'lac']])], nen=4, cams=[[1.0, 506, 384], [1.3, 420, 400]], say='Mấy hôm sau, cả xóm để ý, nhà anh Tràng nấu mà khói chẳng bay lên mấy.'),
  dict(bg='xom', cast=[C('hx', 1100, to=760, mv=.45, face=-1, expr='surprised'), C('ong', -200, to=230, mv=.5, do='gay', expr='normal')], icons=[I('bep_chay', 500, 750, 1.0)], nen=1, cams=WIDE, say='Bà hàng xóm với ông lão đầu xóm kéo sang trước, ngồi xổm quanh cái bếp đất.'),
  dict(bg='xom', cast=[C('be', 320, s=.78, expr='surprised', tay='chi', act=[[0.2, 'nhay']]), C('bm', 800, face=-1, expr='scared')], icons=[I('bep_chay', 560, 750, 1.0)], nen=0, cams=MED, say='Bé Tí thò tay định sờ thử, mẹ nó vội kéo lại, dặn nóng đấy con.'),
  dict(bg='xom', cast=[C('toi', 600, expr='happy', tay='chi'), OT('hx')], icons=[I('bep_dat', 870, 745, .85)], nen=0, cams=[[1.15, 540, 430]], say='Tôi chỉ cho họ ba điều, lòng bếp kín, cửa gió ở dưới, đất phải khô mới nhóm lửa.'),
  dict(bg='xom', cast=[C('ong', 500, s=1.1, expr='happy', act=[[0.1, 'gat'], [1.2, 'gat']])], cams=CU(500, 410, 2.0), say='Ông lão gõ gõ thành bếp, gật gù, bảo già này sống từng này tuổi mới thấy.'),
  dict(bg='xom', cast=[C('toi', 280, expr='normal'), C('hx', 900, to=720, mv=.4, face=-1, expr='sad', act=[[0.5, 'gat']])], nen=0, cams=WIDE, say='Bà hàng xóm ngượng ngùng nhờ tôi đắp cho một cái, bà bảo nhà không có tiền.'),
  dict(bg='xom', cast=[], nen=0, icons=[I('do_xanh', 506, 770, 1.6)], cams=[[1.4, 506, 440], [1.8, 506, 490]], say='Bà dúi vào tay tôi một bơ đỗ xanh, bảo trả công trước.'),
  dict(bg='xom', cast=[C('toi', 300, do='thung', expr='happy', act=[[0.1, 'gat']]), C('hx', 720, face=-1, expr='happy')], nen=0, cams=[[1.25, 506, 430]], say='Tôi nhận lời ngay, mai mốt đất phơi đủ nắng, tôi sang đắp cho bà.'),
 ],
 [ # P11 đêm
  dict(bg='nha_dem', cast=[C('thi', 270, pose='ngoi', expr='normal', act=[[0, 'lam']])], icons=[I('ngam_do', 640, 750, 1.15)], cams=[[1.0, 506, 384], [1.25, 480, 430]], say='Tối ấy, thị ngâm nắm đỗ trong cái rá, để sát chân bếp cho ấm, định mai nấu chè cho mẹ.'),
  dict(bg='xom_dem', nen=0, cast=[C('toi', 300, expr='normal', act=[[0.5, 'gat']])], icons=[I('bep_lua_nho', 680, 750, 1.1)], cams=WIDE, say='Ngoài trời gió lạnh, nhưng cái bếp đất vẫn còn ấm hơi than đến tận khuya.'),
  dict(bg='xom_dem', nen=0, cast=[C('toi', 480, s=1.1, expr='sad')], cams=CU(480, 400, 2.0), say='Tôi chưa ngủ được, lửa thì tạm yên, nhưng gạo trong nhà chỉ còn vài nắm.'),
 ],
 [ # P12 móc câu
  dict(bg='nha', cast=[C('toi', -200, to=270, mv=.6, expr='scared'), C('thi', 740, face=-1, expr='surprised', tay='gio', act=[[0, 'run']])], cams=WIDE, say='Sáng ra, thị gọi tôi, giọng thảng thốt.'),
  dict(bg='nha', cast=[], icons=[I('gia_do', 506, 740, 1.6)], cams=[[1.4, 506, 440], [1.8, 506, 510]], say='Nắm đỗ ngâm cạnh bếp ấm đã nứt nanh, nhú ra những mầm trắng nhỏ.'),
  dict(bg='nha', cast=[C('thi', 280, expr='sad'), C('toi', 720, face=-1, expr='surprised', act=[[0.3, 'nhay']])], cams=[[1.25, 506, 430]], say='Thị tiếc, tưởng đỗ hỏng mất rồi, còn tôi thì suýt reo lên.'),
  dict(bg='nha', cast=[C('toi', 280, pose='ngoi', expr='normal', tay='chi', act=[[0.1, 'gat']])], icons=[I('gia_do', 660, 745, 1.0)], cams=WIDE, say='Tôi bốc một nắm đỗ lên nhìn, tim đập thình thịch.'),
  dict(bg='nha', cast=[C('toi', 480, s=1.1, expr='happy')], cams=[[1.7, 480, 400], [2.4, 480, 380]], say='Món hàng đầu tiên nhà tôi có thể mang ra chợ, đang nằm ngay trong lòng tay.'),
 ],
]
if __name__ == '__main__': xuat(P, 8, 'Bếp không khói', 'không khói', sys.argv[1] if len(sys.argv) > 1 else '.')
