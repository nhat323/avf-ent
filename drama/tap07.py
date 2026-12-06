# SAU GIỜ TAN CA – Tập 07: CÔ ẤY BIẾT TẤT CẢ
import math
from daodien import Ep, VOICE  # noqa
from tap07_loi import TEN, KICH
import dienthoai as DT
import dienthoai2 as D2

E = Ep(7, TEN, KICH)
ANH = lambda t, tl, u: DT.khung(D2.anh_om(tl, zoom=1 + 0.06 * u), min(1, tl / 0.3))

# ===== CẢNH 1 – quán cà phê
c = E.scene(1, 'CUỘC GẶP TẠI QUÁN CÀ PHÊ', 'Quán cà phê gần công ty, buổi trưa.', 'cafe',
            dict(LAN=dict(x=260, sit=True, pose='desk', expr='sad'), THAO=dict(x=1420, facing=-1, alpha=0, expr='neutral', bag=False)), mood='cang')
c.beat(1.8, act={'LAN': dict(head_rot=10, look=-0.5, pose='hold')}, cam='LAN')
c.beat(2.6, act={'LAN': dict(head_rot=0, look=1, pose='desk'), 'THAO': dict(alpha=1, x=830, u=(0.05, 0.8))}, cam='wide', sfx=[(0.2, 'steps', 0.4)])
c.beat(0.8, act={'THAO': dict(sit=True, pose='desk', u=(0, 0))}, cam='LAN')
c.say('THAO', expr='neutral', to='LAN', cam=('two', 'LAN', 'THAO'))
c.beat(1.6, act={'LAN': dict(pose='show')}, cam=('two', 'LAN', 'THAO'), st={'phone_table': 'ring'}, sfx=[(0.6, 'thud', 0.4)])
c.say('LAN', expr='angry', phone=ANH)
c.beat(1.4, act={'THAO': dict(head_rot=8, pose='reach')}, cam='THAO')
c.say('THAO', expr='neutral', act={'THAO': dict(head_rot=0, pose='desk')})
c.say('LAN', expr='angry')
c.beat(1.8, act={'THAO': dict(head_rot=6)}, cam='THAO')
c.say('THAO', expr='neutral', act={'THAO': dict(head_rot=0)})
c.beat(1.0, act={'LAN': dict(expr='shock', pale=0.5)}, cam='LAN', trans='punch', sfx=[(0, 'hit', 0.5)])
c.say('LAN', expr='shock')
c.say('THAO', expr='neutral')
c.beat(1.2, act={'LAN': dict(expr='sad', pale=0)}, cam='LAN')
c.say('LAN', expr='sad')
c.beat(0.9, act={'THAO': dict(lean=-4, expr='smirk')}, cam='THAO')
c.say('THAO', expr='smirk', act={'THAO': dict(lean=0)})
c.beat(0.8, act={'LAN': dict(expr='angry')}, cam='LAN', sfx=[(0, 'whoosh', 0.3)])
c.say('LAN', expr='angry', shake=[(0.3, 0.6, 4)])
c.beat(1.0, act={'THAO': dict(look=1, expr='neutral')}, cam='THAO')
c.say('THAO', expr='smirk')
c.beat(2.2, act={'LAN': dict(head_rot=10, expr='sad')}, cam=[(0, 2.3, 300, 1190), (1, 2.6, 300, 1186)])

# ===== CẢNH 2 – những lời hứa giống nhau (tiếp tục ở quán)
c = E.scene(2, 'NHỮNG LỜI HỨA GIỐNG NHAU', 'Quán cà phê gần công ty, buổi trưa.', 'cafe',
            dict(LAN=dict(x=260, sit=True, pose='desk', expr='sad', head_rot=6), THAO=dict(x=830, sit=True, facing=-1, pose='cup', expr='neutral', bag=False)),
            mood='dieu_tra', est=2.2)
c.beat(2.0, act={'THAO': dict(head_rot=8)}, cam='THAO', sfx=[(0.2, 'glass', 0.3), (1.0, 'glass', 0.25)])
c.say('THAO', expr='neutral', act={'THAO': dict(head_rot=0)})
c.beat(0.9, act={'LAN': dict(expr='shock', head_rot=0)}, cam='LAN')
c.say('LAN', expr='shock')
c.say('THAO', expr='neutral', act={'THAO': dict(pose='desk')})
c.beat(1.2, act={'LAN': dict(expr='smirk', tears=0.3)}, cam='LAN')
c.say('LAN', expr='sad')
c.beat(0.9, act={'THAO': dict(expr='shock', head_rot=-6)}, cam='THAO')
c.beat(2.4, act={'THAO': dict(head_rot=0), 'LAN': dict(look=1)}, cam=('two', 'LAN', 'THAO'))
c.say('LAN', expr='sad')
c.beat(1.4, act={'THAO': dict(expr='neutral', head_rot=6)}, cam='THAO')
c.say('THAO', expr='smirk', act={'THAO': dict(head_rot=0)})
c.beat(0.8, act={'LAN': dict(head_rot=-6, expr='shock')}, cam='LAN')
c.say('LAN', expr='shock')
c.beat(2.0, act={'THAO': dict(pose='phone', prop='phone')}, cam='THAO', sfx=[(0.1, 'vibrate', 0.6)],
       phone=lambda t, tl, u: DT.khung(DT.goi_den('Anh Minh', tl), min(1, (tl - 0.3) / 0.3)))
c.beat(1.4, act={'THAO': dict(sit=False, pose='idle', prop=None, u=(0, 0))}, cam='wide')
c.say('THAO', expr='neutral', to='LAN')
c.beat(2.4, act={'THAO': dict(x=1500, u=(0.05, 0.75)), 'LAN': dict(expr='sad', head_rot=8)}, cam='wide', sfx=[(0.1, 'steps', 0.4)])

# ===== CẢNH 3 – phòng làm việc của Minh
c = E.scene(3, 'MINH BẮT ĐẦU LO SỢ', 'Phòng làm việc của Minh.', 'phong',
            dict(MINH=dict(x=960, facing=-1, expr='neutral'), THAO=dict(x=1420, facing=-1, alpha=0, expr='neutral', bag=False)), mood='cang')
c.beat(2.4, act={'THAO': dict(alpha=1, x=740, u=(0.05, 0.6)), 'MINH': dict(facing=1, u=(0.6, 0.6))}, cam='wide',
       sfx=[(0.1, 'door_open', 0.4), (1.6, 'thud', 0.6)])
c.say('MINH', expr='angry', to='THAO', cam=('two', 'THAO', 'MINH'))
c.say('THAO', expr='neutral', to='MINH')
c.beat(0.8, act={'MINH': dict(expr='angry', head_rot=-4)}, cam='MINH')
c.say('MINH', expr='angry')
c.say('THAO', expr='smirk')
c.say('MINH', expr='guilty')
c.beat(1.2, act={'THAO': dict(pose='hug', expr='neutral')}, cam='THAO')
c.say('THAO', expr='smirk')
c.beat(1.4, act={'MINH': dict(head_rot=8, expr='guilty')}, cam='MINH')
c.say('THAO', expr='angry')
c.say('MINH', expr='neutral', act={'MINH': dict(head_rot=0)})
c.say('THAO', expr='smirk')
c.beat(0.8, act={'MINH': dict(expr='angry')}, cam='MINH', sfx=[(0.1, 'whoosh', 0.3)])
c.say('MINH', expr='angry', shake=[(0.2, 0.4, 4)])
c.beat(1.2, act={'THAO': dict(expr='smirk', pose='idle')}, cam='THAO')
c.beat(2.4, act={'THAO': dict(x=-350, u=(0.05, 0.8))}, cam='wide', sfx=[(0.1, 'steps', 0.4), ('f0.85', 'door_slam', 0.6)])

# ===== CẢNH 4 – nhà Minh và Hương
ANHCH = lambda t, tl, u: DT.khung(D2.anh_canho(tl), min(1, tl / 0.3))
c = E.scene(4, 'HƯƠNG ĐỐI CHIẾU NHỮNG LỜI NÓI DỐI', 'Nhà riêng của Minh và Hương, buổi tối.', 'nha',
            dict(HUONG=dict(x=640, y=1520, sit=True, facing=1, pose='lap', bag=False, expr='neutral'), MINH=dict(x=1430, facing=-1, alpha=0, expr='neutral')),
            st={'phone_table': None}, mood='cang')
c.beat(2.2, cam='HUONG', phone=ANHCH)
c.beat(2.6, act={'MINH': dict(alpha=1, x=1040, u=(0.3, 0.8))}, st={'door': [(0.15, 0.3, 0, 1), (0.8, 0.95, 1, 0)]}, cam='wide',
       sfx=[('f0.15', 'door_open', 0.5), ('f0.4', 'steps', 0.4)])
c.beat(1.0, act={'MINH': dict(expr='shock')}, cam='MINH', sfx=[(0, 'hit', 0.4)])
c.say('HUONG', expr='neutral', to='MINH')
c.beat(1.2, act={'MINH': dict(pose='show')}, cam='MINH', sfx=[(0.6, 'tick', 0.5)])
c.say('MINH', expr='smirk', act={'MINH': dict(pose='idle')})
c.beat(1.0, act={'HUONG': dict(pose='reach', lean=8)}, cam='HUONG')
c.say('HUONG', expr='angry', act={'HUONG': dict(pose='lap', lean=0)})
c.beat(1.6, act={'MINH': dict(head_rot=10, expr='guilty')}, cam='MINH', phone=ANHCH)
c.say('MINH', expr='neutral', act={'MINH': dict(head_rot=0)})
c.beat(0.9, act={'HUONG': dict(expr='smirk')}, cam='HUONG')
c.say('HUONG', expr='angry')
c.beat(1.4, act={'MINH': dict(head_rot=10, expr='guilty')}, cam='MINH')
c.say('HUONG', expr='angry', act={'HUONG': dict(tears=0.3)})
c.beat(2.6, act={'HUONG': dict(sit=False, y=1560, pose='idle', u=(0, 0)), 'MINH': dict(head_rot=4)}, cam='wide')
c.beat(2.2, act={'HUONG': dict(x=-350, u=(0.0, 0.85))}, cam='wide', sfx=[(0.1, 'steps', 0.4), ('f0.9', 'door_slam', 0.6)])

# ===== CẢNH 5 – căn hộ của Lan, đêm khuya
OLD = [('in', 'Trưa nay đợi anh nhé. Anh có chuyện muốn nói với em.', -9), ('in', 'Em yên tâm. Chuyện của chúng mình anh sẽ sớm giải quyết.', -9)]
c = E.scene(5, 'SỰ THẬT ĐAU ĐỚN', 'Căn hộ của Lan, đêm khuya.', 'canholan',
            dict(LAN=dict(x=760, sit=True, pose='phone', prop='phone', expr='sad', head_rot=6)), st={'dem': True, 'giuong': True}, mood='buon')
c.beat(2.6, cam='LAN', phone=lambda t, tl, u: DT.khung(DT.chat('Anh Minh', OLD, tl, sub='hoạt động 1 giờ trước'), tl / 0.35))
c.beat(1.6, cam='LAN', act={'LAN': dict(head_rot=10)})
c.msg('MINH', 'Anh Minh', who_screen='LAN', reset=True, sfx=None)
c.beat(1.8, act={'LAN': dict(expr='smirk', tears=0.6)}, cam='LAN')
c.beat(2.0, act={'LAN': dict(expr='sad')}, cam='LAN', sfx=[(0.1, 'vibrate', 0.6)],
       phone=lambda t, tl, u: DT.khung(DT.goi_den('Anh Minh', tl), min(1, tl / 0.3)))
c.beat(1.4, act={'LAN': dict(pose='wipe', u=(0.4, 0.7))}, cam='LAN')
c.call('Anh Minh')
c.say('MINH', cam='LAN')
c.say('LAN', expr='sad')
c.say('MINH', cam='LAN')
c.say('LAN', expr='sad', act={'LAN': dict(tears=0.8)})
c.beat(2.4, cam=[(0, 2.4, 765, 1186), (1, 2.6, 765, 1184)], sfx=[(0.6, 'whoosh', 0.15)])
c.say('LAN', expr='sad', act={'LAN': dict(tears=1)})
c.hangup()
c.beat(1.2, act={'LAN': dict(pose='desk', prop=None)}, cam='LAN', sfx=[(0.2, 'tick', 0.5)])
c.beat(2.6, act={'LAN': dict(facing=-1, head_rot=-6, look=1)}, cam=[(0, 1.6, 700, 1050), (1, 1.75, 690, 1040)])
c.msg('THAO', 'Thảo', who_screen='LAN', reset=True, sub='đang hoạt động', pre=0.8)

E.hook = dict(act={'LAN': dict(expr='shock')}, line='015', l1='HAI NGƯỜI PHỤ NỮ', l2a='…cùng nghe một', l2b='LỜI HỨA DỐI TRÁ')
LINES = E.LINES


def shots(EP):
    return E.build(EP)
