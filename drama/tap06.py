# SAU GIỜ TAN CA – Tập 06: BA NGƯỜI PHỤ NỮ, MỘT NGƯỜI ĐÀN ÔNG (dàn cảnh; lời lấy nguyên văn từ tap06_loi.py)
import math
from daodien import Ep, VOICE  # noqa
from tap06_loi import TEN, KICH
import dienthoai as DT
import dienthoai2 as D2

E = Ep(6, TEN, KICH)

# ===== CẢNH 1 – hành lang chung cư
c = E.scene(1, 'NGƯỜI VỢ TRONG CĂN HỘ BÍ MẬT', 'Hành lang căn hộ, buổi tối.', 'chungcu',
            dict(HUONG=dict(x=150, facing=1, expr='neutral'), THAO=dict(x=470, facing=1, alpha=0, bag=False)), mood='cang')
c.beat(2.6, act={'THAO': dict(alpha=1, u=(0.3, 0.45))}, st={'door': [(0.15, 0.35, 0, 1), (0.7, 0.9, 1, 0)]}, cam=('two', 'HUONG', 'THAO'),
       sfx=[('f0.15', 'door_open', 0.5), ('f0.85', 'tick', 0.5)])
c.beat(1.1, act={'THAO': dict(facing=-1, expr='shock', u=(0, 0.1))}, cam='THAO', sfx=[(0.05, 'hit', 0.6)], shake=[(0, 0.25, 6)])
c.say('THAO', expr='shock', to='HUONG', cam=('two', 'HUONG', 'THAO'))
c.beat(1.6, act={'HUONG': dict(head_rot=10, u=(0, 0.5))}, cam='HUONG')
c.say('HUONG', expr='neutral', act={'HUONG': dict(head_rot=0)})
c.beat(1.3, act={'THAO': dict(expr='shock', pale=0.6, u=(0, 0.2))}, cam='THAO')
c.say('THAO', expr='smirk', act={'THAO': dict(pale=0, u=(0, 0.4))})
c.say('HUONG', expr='smirk')
c.beat(1.4, act={'THAO': dict(head_rot=10, expr='guilty')}, cam='THAO')
c.beat(1.5, act={'HUONG': dict(head_rot=-6, look=1)}, cam='wide')
c.say('HUONG', expr='neutral')
c.say('THAO', expr='neutral', act={'THAO': dict(head_rot=0)})
c.beat(1.0, act={'HUONG': dict(expr='smirk')}, cam='HUONG')
c.say('HUONG', expr='angry')
c.beat(1.6, act={'THAO': dict(head_rot=14, expr='guilty')}, cam='THAO')
c.beat(3.2, act={'HUONG': dict(pose='phone', prop='phone', u=(0, 0.2))}, cam='HUONG',
       phone=lambda t, tl, u: DT.khung(D2.anh_canho(tl), (tl - 0.8) / 0.3) + (f'<rect width="1080" height="1920" fill="#fff" opacity="{max(0, 1 - abs(tl - 2.0) / 0.15) * 0.7:.2f}"/>'),
       sfx=[(2.0, 'tick', 0.8)])
c.beat(2.6, act={'HUONG': dict(pose='idle', prop=None, x=-380, u=(0.1, 0.95))}, cam='wide', sfx=[(0.3, 'steps', 0.5)])
c.beat(1.4, act={'THAO': dict(head_rot=-4, expr='smirk')}, cam=[(0, 2.4, 488, 1058), (1, 2.55, 488, 1056)])
c.beat(2.2, act={'THAO': dict(expr='neutral', u=(0.25, 0.4))}, cam=[(0, 2.55, 488, 1056), (1, 2.9, 488, 1054)], mood='cang')

# ===== CẢNH 2 – văn phòng kế toán
c = E.scene(2, 'LAN CHỜ MỘT LỜI GIẢI THÍCH', 'Văn phòng kế toán, sáng hôm sau.', 'vp',
            dict(LAN=dict(x=210, sit=True, pose='hold', prop='phone', expr='sad', head_rot=8),
                 THAO=dict(x=1350, facing=-1, alpha=0, expr='happy'), MINH=dict(x=-200, facing=1, alpha=0)), mood='buon')
c.beat(2.4, act={'LAN': dict(head_rot=4, u=(0.3, 0.6))}, cam='LAN')
c.beat(2.6, act={'THAO': dict(alpha=1, x=900, u=(0.0, 0.85))}, cam='wide', sfx=[(0.2, 'steps', 0.4), ('f0.9', 'thud', 0.3)])
c.say('THAO', expr='happy', to='LAN', cam=('two', 'LAN', 'THAO'))
c.say('LAN', expr='neutral', to='THAO')
c.say('THAO', expr='neutral')
c.beat(1.5, act={'LAN': dict(head_rot=8, look=-0.5), 'THAO': dict(sit=True, pose='desk', u=(0, 0))}, cam='LAN')
c.beat(1.2, act={'THAO': dict(expr='smirk', head_rot=-6)}, cam='THAO')
c.say('THAO', expr='smirk')
c.beat(0.8, act={'LAN': dict(expr='shock', head_rot=-4, look=1, u=(0, 0.15))}, cam='LAN', trans='punch', sfx=[(0, 'whoosh', 0.4)])
c.say('LAN', expr='angry', act={'LAN': dict(pose='desk', prop=None)})
c.say('THAO', expr='happy')
c.beat(2.6, act={'MINH': dict(alpha=1, x=520, u=(0.15, 0.8)), 'LAN': dict(look=-1), 'THAO': dict(expr='shock')},
       st={'door': [(0.05, 0.2, 0, 1), (0.6, 0.8, 1, 0)]}, cam='wide', sfx=[('f0.05', 'door_open', 0.5), ('f0.2', 'steps', 0.4)])
c.beat(0.9, act={'MINH': dict(expr='angry')}, cam='MINH')
c.say('MINH', expr='angry', to='LAN')
c.say('MINH', expr='neutral', to='THAO')
c.say('THAO', expr='neutral', to='MINH')
c.beat(2.4, act={'MINH': dict(head_rot=10, u=(0, 0.15))}, cam='MINH')
c.beat(2.2, act={'MINH': dict(head_rot=0, x=1500, u=(0.05, 0.95))}, cam='wide', sfx=[(0.2, 'steps', 0.4)])
c.beat(2.4, act={'THAO': dict(expr='smirk', head_rot=-6, look=1)}, cam=[(0, 2.3, 905, 1196), (1, 2.6, 905, 1194)])

# ===== CẢNH 3 – phòng riêng của Minh
c = E.scene(3, 'CUỘC HẸN KHÔNG CÓ SỰ THẬT', 'Phòng làm việc riêng của Minh.', 'phong',
            dict(MINH=dict(x=560, sit=True, pose='type', facing=1, expr='neutral'), LAN=dict(x=1420, facing=-1, alpha=0, expr='sad')), mood='cang')
c.beat(2.6, act={'LAN': dict(alpha=1, x=1000, u=(0.05, 0.75))}, cam='wide', sfx=[(0.1, 'door_open', 0.5), ('f0.8', 'thud', 0.5)])
c.say('LAN', expr='sad', to='MINH', cam=('two', 'MINH', 'LAN'))
c.beat(1.6, act={'MINH': dict(pose='type', head_rot=6, look=0)}, cam='MINH', sfx=[(0.1, 'typing', 0.4)])
c.say('MINH', expr='neutral')
c.say('LAN', expr='angry')
c.beat(0.9, act={'MINH': dict(head_rot=-6, pose='desk', look=1)}, cam='MINH')
c.say('MINH', expr='smirk')
c.say('LAN', expr='angry')
c.beat(2.4, act={'MINH': dict(sit=False, pose='idle', u=(0, 0)), 'LAN': dict(expr='sad')}, cam='wide')
c.beat(1.2, act={'MINH': dict(x=840, u=(0, 0.9))}, cam=('two', 'MINH', 'LAN'), sfx=[(0, 'steps', 0.3)])
c.say('MINH', expr='neutral', to='LAN')
c.beat(1.4, act={'LAN': dict(tears=0.45, expr='sad')}, cam='LAN')
c.say('LAN', expr='sad', act={'LAN': dict(tears=0.6)})
c.beat(1.3, act={'MINH': dict(pose='grab'), 'LAN': dict(pose='reach')}, cam=('two', 'MINH', 'LAN'))
c.say('MINH', expr='sad')
c.beat(1.2, act={'LAN': dict(pose='chest', u=(0, 0.2)), 'MINH': dict(pose='idle', u=(0.1, 0.4))}, cam=('two', 'MINH', 'LAN'), sfx=[(0, 'whoosh', 0.3)])
c.say('LAN', expr='angry', act={'LAN': dict(tears=0.8)})
c.beat(2.6, act={'LAN': dict(x=1500, pose='idle', u=(0.1, 0.8))}, cam='wide', sfx=[(0.2, 'steps', 0.4), ('f0.85', 'door_slam', 0.6)])

# ===== CẢNH 4 – nhà vệ sinh nữ
c = E.scene(4, 'THẢO KHÔNG HỀ VÔ TÌNH', 'Nhà vệ sinh nữ công ty, buổi trưa.', 'wc',
            dict(THAO=dict(x=420, facing=1, pose='wipe', expr='neutral', bag=False), MAI=dict(x=1420, facing=-1, alpha=0)), mood='dieu_tra')
c.beat(2.6, act={'MAI': dict(alpha=1, x=820, u=(0.1, 0.8))}, cam='wide', sfx=[(0.1, 'door_open', 0.4), (0.3, 'steps', 0.4)])
c.say('MAI', expr='neutral', to='THAO', cam=('two', 'THAO', 'MAI'))
c.beat(0.9, act={'THAO': dict(expr='shock', pose='idle', u=(0, 0.15))}, cam='THAO')
c.say('THAO', expr='angry', to='MAI')
c.say('MAI', expr='neutral')
c.beat(1.0, act={'THAO': dict(expr='happy', head_rot=-6)}, cam='THAO')
c.say('THAO', expr='smirk', act={'THAO': dict(head_rot=0)})
c.say('MAI', expr='sad')
c.beat(1.5, act={'THAO': dict(head_rot=-4, look=1)}, cam=('two', 'THAO', 'MAI'), sfx=[(0.2, 'tick', 0.4)])
c.say('THAO', expr='smirk')
c.beat(0.9, act={'MAI': dict(expr='shock')}, cam='MAI')
c.say('MAI', expr='shock')
c.say('THAO', expr='smirk')
c.beat(0.6, act={'MAI': dict(head_rot=9, expr='sad')}, cam='MAI')
c.beat(0.6, act={'MAI': dict(head_rot=-9)}, cam='MAI')
c.say('MAI', expr='sad', act={'MAI': dict(head_rot=0)})
c.beat(2.4, act={'THAO': dict(expr='neutral', head_rot=4)}, cam=[(0, 2.4, 440, 1058), (1, 2.75, 440, 1055)])

# ===== CẢNH 5 – căn hộ của Lan
OLD = [('in', 'Trưa nay đợi anh nhé. Anh có chuyện muốn nói với em.', -9), ('out', 'Vâng. Nhưng anh đừng để mọi người trong công ty nghi ngờ nữa nhé.', -9),
       ('in', 'Em yên tâm. Chuyện của chúng mình anh sẽ sớm giải quyết.', -9)]


def soan(t, tl, u):
    base = DT.khung(DT.chat('Anh Minh', OLD, tl, sub='hoạt động 2 giờ trước'), 1.0 if tl > 0 else 0)
    full = 'Anh ơi, em muốn hỏi anh'
    k = tl / 2.4
    n = int(len(full) * (k * 2 if k < 0.5 else (1 - k) * 2)) if k < 1 else 0
    return base + (f'<text x="{540 - 620 / 2 + 44}" y="{905 + 960 / 2 - 26}" font-family="Montserrat" font-weight="600" font-size="28" fill="#333">{full[:max(0, n)]}|</text>')


c = E.scene(5, 'BỨC ẢNH GỬI ĐẾN LAN', 'Căn hộ của Lan, buổi tối.', 'canholan',
            dict(LAN=dict(x=40, y=1410, sit=True, pose='phone', prop='phone', expr='sad', head_rot=6)), st={'dem': True}, mood='buon')
c.beat(2.8, cam='LAN', phone=lambda t, tl, u: DT.khung(DT.chat('Anh Minh', OLD, tl, sub='hoạt động 2 giờ trước'), tl / 0.35))
c.beat(2.6, phone=soan, cam='LAN', sfx=[(0.2, 'typing', 0.4)])
c.beat(1.6, cam='LAN', act={'LAN': dict(expr='shock', head_rot=0)}, sfx=[(0.1, 'vibrate', 0.6)], mood='dieu_tra')
c.beat(2.0, cam='LAN', phone=lambda t, tl, u: DT.khung(DT.chat('+84 9•• ••• 504', [('in', '[Hình ảnh]', 0.2)], tl, sub='Số lạ', unknown=True), tl / 0.3),
       sfx=[(0.2, 'notify', 0.6)])
c.beat(3.4, cam='LAN', phone=lambda t, tl, u: DT.khung(D2.anh_om(tl, zoom=1 + 0.05 * u), 1.0))
c.beat(1.6, cam='LAN', act={'LAN': dict(expr='angry')})
c.msg('KE', '+84 9•• ••• 504', unknown=True, sub='Số lạ', who_screen='LAN', reset=True)
c.beat(1.1, act={'LAN': dict(expr='shock', y=1395, head_rot=-4, u=(0, 0.15))}, cam='LAN', trans='punch', shake=[(0, 0.3, 7)], sfx=[(0, 'whoosh', 0.5)])
c.beat(3.8, cam='LAN', phone=lambda t, tl, u: DT.khung(D2.anh_om(tl, zoom=1 + 1.7 * min(1, u / 0.75) ** 1.4, zx=0.76, zy=0.33), 1.0), mood='soc')
c.beat(1.8, cam='LAN', phone=lambda t, tl, u: DT.khung(D2.anh_om(tl, zoom=2.7 + 0.1 * u, zx=0.76, zy=0.33), 1.0) +
       '<rect x="300" y="1500" width="480" height="80" rx="20" fill="#000" opacity="0.7"/><text x="540" y="1555" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="44" fill="#ffa62b">THẢO?!</text>',
       sfx=[(0.05, 'hit', 0.9)], shake=[(0, 0.2, 6)])
c.say('LAN', kind='q', expr='sad', act={'LAN': dict(tears=0.5)}, cam=[(0, 2.5, 60, 1070), (1, 3.0, 60, 1066)], pre=0.8, post=1.4)

E.hook = dict(act={'HUONG': dict(expr='angry')}, line='007', l1='VỢ ĐẾN TẬN CĂN HỘ BÍ MẬT', l2a='…và người ở trong đó là', l2b='CÔ NHÂN VIÊN MỚI')
LINES = E.LINES


def shots(EP):
    return E.build(EP)
