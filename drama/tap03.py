# SAU GIỜ TAN CA – Tập 03: NGƯỜI ĐÀN ÔNG CÓ HAI CUỘC ĐỜI
import math
from daodien import Ep, VOICE  # noqa
from tap03_loi import TEN, KICH
import dienthoai as DT
import dienthoai2 as D2
import dienthoai3 as D3

E = Ep(3, TEN, KICH)
VOICE = dict(VOICE, CON='sg_female_lantrinh_vdts_48k-fhg')


def nghi(c, who, **kw):
    sh = c.say(who, **kw)
    sh['mouth'] = None
    return sh


def tn(c, voice, contact, side, **kw):
    return c.msg(voice, contact, text=E.next(voice), side=side, **kw)


def goi_di(name, ch):
    return lambda t, tl, u: DT.khung(DT.goi_den(name, tl).replace('Cuộc gọi đến', 'Đang gọi').replace('>♥<', f'>{ch}<'), min(1, tl / 0.3))


# ===== CẢNH 1 – văn phòng
c = E.scene(1, 'LAN ÂM THẦM THEO DÕI', 'Văn phòng, sáng thứ Hai.', 'vp',
            dict(LAN=dict(x=210, sit=True, pose='type', expr='sad', head_rot=4), MINH=dict(x=900, sit=True, facing=-1, pose='type', expr='neutral'),
                 THAO=dict(x=-320, facing=1, alpha=0, pose='hold', expr='happy')), mood='dieu_tra')
c.beat(2.2, act={'LAN': dict(head_rot=-4, look=1)}, cam='LAN', sfx=[(0.2, 'typing', 0.3)])
c.beat(2.6, act={'THAO': dict(alpha=1, x=660, u=(0.0, 0.8))}, cam='wide', sfx=[(0.2, 'steps', 0.4)])
c.beat(1.0, act={'THAO': dict(pose='reach', facing=1)}, cam=('two', 'THAO', 'MINH'), sfx=[(0.5, 'paper', 0.5)])
c.say('THAO', expr='happy', to='MINH', cam=('two', 'THAO', 'MINH'), act={'THAO': dict(pose='hold')})
c.say('MINH', expr='neutral', act={'MINH': dict(pose='desk')})
c.say('THAO', expr='smirk', act={'THAO': dict(lean=6)})
c.beat(1.0, act={'MINH': dict(expr='shock', head_rot=-6), 'THAO': dict(lean=0)}, cam='MINH')
c.say('MINH', expr='neutral', act={'MINH': dict(head_rot=0)})
c.beat(1.6, act={'LAN': dict(pose='type', head_rot=6, look=0)}, cam='LAN', sfx=[(0.1, 'typing', 0.5)])
c.beat(1.0, act={'LAN': dict(pose='phone', prop='phone')}, cam='LAN')
tn(c, 'LAN', 'Anh Minh', 'out', who_screen='LAN', reset=True, sfx='tick')
c.beat(1.2, act={'MINH': dict(pose='phone', prop='phone')}, cam='MINH', sfx=[(0.2, 'vibrate', 0.5)])
tn(c, 'MINH', 'Anh Minh', 'in', who_screen='LAN')
c.beat(1.6, act={'LAN': dict(head_rot=-4, look=1, expr='sad')}, cam='LAN')
c.beat(2.2, act={'MINH': dict(expr='happy', head_rot=6)}, cam=[(0, 2.3, 915, 1190), (1, 2.6, 915, 1186)], sfx=[(0.6, 'notify', 0.4)])
c.beat(1.8, act={'LAN': dict(expr='angry')}, cam=[(0, 2.3, 225, 1190), (1, 2.6, 225, 1186)])

# ===== CẢNH 2 – quán cà phê, cuộc hẹn bị hủy
c = E.scene(2, 'MỘT CUỘC HẸN BỊ HỦY', 'Quán cà phê, buổi chiều.', 'cafe',
            dict(LAN=dict(x=260, sit=True, pose='desk', expr='neutral')), mood='buon')
c.beat(2.6, cam='LAN', act={'LAN': dict(head_rot=-6, look=-1)}, sfx=[(0.3, 'tick', 0.3), (1.3, 'tick', 0.3), (2.3, 'tick', 0.3)])
c.beat(2.0, cam=[(0, 1.7, 540, 1300), (1, 1.9, 540, 1310)], sfx=[(0.3, 'glass', 0.2)],
       over=lambda t, tl, u: '<rect x="380" y="560" width="320" height="110" rx="20" fill="#000" opacity="0.6"/>'
       '<text x="540" y="636" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="58" fill="#FFD400">+30 PHÚT</text>')
c.beat(1.0, act={'LAN': dict(pose='phone', prop='phone', expr='sad')}, cam='LAN', sfx=[(0.1, 'vibrate', 0.6)])
tn(c, 'MINH', 'Anh Minh', 'in', who_screen='LAN', reset=True)
c.beat(2.4, act={'LAN': dict(pose='wipe')}, cam='LAN', phone=goi_di('Anh Minh', 'M'), sfx=[(0.4, 'tick', 0.4), (1.4, 'tick', 0.4)])
c.beat(1.0, act={'LAN': dict(pose='desk', prop=None, expr='sad', head_rot=-10, look=-1)}, cam='LAN')
c.beat(3.2, cam=[(0, 1.6, 40, 760), (1, 1.75, 60, 760)], extra=D3.xe_qua, sfx=[(0.3, 'whoosh', 0.4)])
c.beat(1.2, act={'LAN': dict(expr='shock')}, cam='LAN', sfx=[(0.1, 'hit', 0.6)])
c.beat(2.2, act={'LAN': dict(sit=False, pose='idle', x=-80, facing=-1, u=(0.0, 0.7))}, cam='wide', sfx=[(0.2, 'steps', 0.4)])
c.beat(2.0, cam=[(0, 1.4, 60, 900), (1, 1.55, 40, 900)], extra=lambda t, tl, u: D3.xe_qua(t, tl, 0.85 + 0.15 * u))
nghi(c, 'LAN', expr='angry', act={'LAN': dict(tears=0.4)}, cam=[(0, 2.4, -60, 1060), (1, 2.7, -60, 1056)])

# ===== CẢNH 3 – căn hộ bí mật
c = E.scene(3, 'CĂN HỘ BÍ MẬT', 'Căn hộ dịch vụ, buổi tối.', 'canho',
            dict(THAO=dict(x=1450, facing=-1, alpha=0, expr='happy'), MINH=dict(x=1480, facing=-1, alpha=0, expr='neutral')), mood='cang')
c.beat(3.0, act={'THAO': dict(alpha=1, x=900, u=(0.2, 0.7)), 'MINH': dict(alpha=1, x=1160, u=(0.35, 0.85))},
       st={'door': [(0.05, 0.2, 0, 1), (0.85, 0.98, 1, 0)]}, cam='wide', sfx=[(0.1, 'door_open', 0.5), (2.7, 'door_slam', 0.3)])
c.beat(1.2, act={'THAO': dict(pose='reach')}, st={'tui': True}, cam='THAO', sfx=[(0.6, 'thud', 0.4)])
c.say('THAO', expr='happy', to='MINH', act={'THAO': dict(pose='idle', facing=1)}, cam=('two', 'THAO', 'MINH'))
c.say('MINH', expr='angry')
c.beat(0.8, act={'THAO': dict(head_rot=-6)}, cam='THAO')
c.say('THAO', expr='smirk')
c.beat(0.8, act={'MINH': dict(expr='angry')}, cam='MINH')
c.say('MINH', expr='angry', act={'MINH': dict(lean=-6)})
c.beat(0.8, act={'THAO': dict(expr='happy')}, cam='THAO')
c.say('THAO', expr='sad', act={'MINH': dict(lean=0)})
c.beat(1.6, act={'MINH': dict(x=1000, pose='hug', u=(0, 0.6)), 'THAO': dict(pose='hug')}, cam=('two', 'THAO', 'MINH'), sfx=[(0.2, 'steps', 0.3)])
c.say('MINH', expr='neutral', cam=('two', 'THAO', 'MINH'))
c.beat(1.0, act={'THAO': dict(head_rot=14, lean=10)}, cam=('two', 'THAO', 'MINH'))
c.say('THAO', expr='sad', cam=[(0, 2.0, 950, 1080), (1, 2.2, 950, 1076)])
c.beat(2.6, act={'MINH': dict(head_rot=-8, look=-1, expr='guilty')}, cam=[(0, 2.2, 1005, 1060), (1, 2.6, 1005, 1056)])

# ===== CẢNH 4 – nhà Minh, phòng ăn
c = E.scene(4, 'HƯƠNG NHÌN THẤY ĐIỀU BẤT THƯỜNG', 'Nhà Minh, buổi tối.', 'bep',
            dict(HUONG=dict(x=420, facing=1, pose='hold', expr='neutral', bag=False), CON=dict(x=-300, facing=1, alpha=0, expr='neutral')), mood='buon')
c.beat(2.4, act={'HUONG': dict(pose='reach')}, cam='wide', sfx=[(0.6, 'glass', 0.3), (1.6, 'glass', 0.3)])
c.beat(1.4, act={'HUONG': dict(pose='phone', prop='phone', head_rot=-6, look=-1)}, cam='HUONG',
       over=lambda t, tl, u: '<rect x="380" y="560" width="320" height="110" rx="20" fill="#000" opacity="0.6"/>'
       '<text x="540" y="636" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="58" fill="#FFD400">19:45</text>')
c.beat(2.6, act={'HUONG': dict(pose='wipe', head_rot=0, look=0)}, cam='HUONG', phone=goi_di('Chồng', 'C'), sfx=[(0.4, 'tick', 0.4), (1.4, 'tick', 0.4)])
c.beat(0.8, act={'HUONG': dict(pose='phone', expr='sad')}, cam='HUONG')
tn(c, 'HUONG', 'Chồng', 'out', who_screen='HUONG', reset=True, sfx='tick')
tn(c, 'MINH', 'Chồng', 'in', who_screen='HUONG')
c.beat(1.4, act={'HUONG': dict(pose='idle', prop=None, expr='sad', head_rot=8)}, cam='HUONG', sfx=[(0.3, 'thud', 0.3)])
c.beat(2.0, act={'CON': dict(alpha=1, x=150, u=(0.0, 0.8))}, cam='wide', sfx=[(0.2, 'steps', 0.3)])
c.say('CON', expr='neutral', to='HUONG', cam=('two', 'CON', 'HUONG'))
c.beat(0.9, act={'HUONG': dict(expr='happy', head_rot=0, facing=-1)}, cam='HUONG')
c.say('HUONG', expr='happy', act={'HUONG': dict(pose='pat')})
c.beat(1.8, act={'CON': dict(head_rot=-8, look=1)}, cam=[(0, 1.6, 860, 1250), (1, 1.8, 870, 1260)])
c.say('CON', expr='sad', cam=('two', 'CON', 'HUONG'))
c.beat(1.0, act={'HUONG': dict(expr='shock', pose='idle')}, cam='HUONG')
c.beat(2.6, act={'HUONG': dict(facing=1, head_rot=12, expr='sad', tears=0.5)}, cam=[(0, 2.3, 435, 1070), (1, 2.6, 435, 1066)])

# ===== CẢNH 5 – căn hộ bí mật, đêm
c = E.scene(5, 'THẢO MUỐN MỘT DANH PHẬN', 'Căn hộ bí mật, đêm.', 'canho',
            dict(THAO=dict(x=400, y=1520, sit=True, facing=1, pose='lap', expr='sad'), MINH=dict(x=1000, facing=-1, pose='hold', expr='neutral')),
            st={'tui': True}, mood='cang')
c.beat(2.2, act={'MINH': dict(pose='reach')}, cam='wide', sfx=[(0.5, 'paper', 0.3)])
c.say('THAO', expr='sad', to='MINH', cam=('two', 'THAO', 'MINH'))
c.say('MINH', expr='angry', act={'MINH': dict(pose='idle')})
c.say('THAO', expr='sad')
c.beat(1.0, act={'MINH': dict(head_rot=8, expr='guilty')}, cam='MINH')
c.say('MINH', expr='neutral', act={'MINH': dict(head_rot=0)})
c.say('THAO', expr='angry')
c.beat(1.4, act={'THAO': dict(sit=False, y=1560, pose='idle', x=660, u=(0, 0.6))}, cam='wide', sfx=[(0.2, 'steps', 0.3)])
c.say('THAO', expr='angry', act={'THAO': dict(tears=0.4)}, cam=('two', 'THAO', 'MINH'), shake=[(0.2, 0.4, 3)])
c.beat(1.2, act={'MINH': dict(x=860, pose='grab', u=(0, 0.6))}, cam=('two', 'THAO', 'MINH'), sfx=[(0.1, 'steps', 0.3)])
c.say('MINH', expr='sad')
c.beat(0.9, act={'THAO': dict(head_rot=-4, look=1)}, cam='THAO')
c.say('THAO', expr='angry', cam=[(0, 2.3, 675, 1062), (1, 2.6, 675, 1058)])
c.beat(1.8, act={'MINH': dict(pose='idle', expr='guilty', head_rot=8)}, cam='MINH')
c.beat(2.6, act={'MINH': dict(x=1500, u=(0.05, 0.6))}, st={'door': [(0.45, 0.55, 0, 1), (0.85, 0.98, 1, 0)]}, cam='wide',
       sfx=[(0.2, 'steps', 0.4), ('f0.5', 'door_open', 0.4), ('f0.95', 'door_slam', 0.6)])
c.beat(2.0, act={'THAO': dict(expr='sad', tears=0.8)}, cam=[(0, 2.2, 675, 1065), (1, 2.6, 675, 1060)])

# ===== CẢNH 6 – căn hộ của Lan, khuya
LA = '+84 9•• ••• 318'
c = E.scene(6, 'BẰNG CHỨNG TRÊN ĐIỆN THOẠI', 'Căn hộ của Lan, khuya.', 'canholan',
            dict(LAN=dict(x=40, y=1410, sit=True, pose='phone', prop='phone', expr='sad', head_rot=6)), st={'dem': True}, mood='buon')
c.beat(2.6, cam='LAN', phone=lambda t, tl, u: DT.khung(DT.anh('nhahang', tl, zoom=1 + 0.2 * u), min(1, tl / 0.3)))
c.beat(1.0, cam='LAN', act={'LAN': dict(expr='shock')}, sfx=[(0.1, 'notify', 0.7)], mood='dieu_tra')
tn(c, 'KE', LA, 'in', who_screen='LAN', reset=True, unknown=True, sub='Tài khoản lạ', sfx=None)
c.beat(1.0, cam='LAN', act={'LAN': dict(expr='angry')}, sfx=[(0.2, 'typing', 0.4)])
tn(c, 'LAN', LA, 'out', who_screen='LAN', unknown=True, sub='Tài khoản lạ', sfx='tick')
q1, q2 = E.LINES[-2][2], E.LINES[-1][2]
c.beat(1.4, cam='LAN', sfx=[(0.3, 'notify', 0.7)],
      phone=lambda t, tl, u: DT.khung(DT.chat(LA, [('in', q1, -9), ('out', q2, -9), ('in', '[Hình ảnh]', 0.3)], tl, sub='Tài khoản lạ', unknown=True), 1.0))
c.beat(3.6, cam='LAN', phone=lambda t, tl, u: DT.khung(D3.anh_canh('cua', tl, zoom=1 + 0.8 * min(1, u / 0.7) ** 1.3, zx=0.55, zy=0.62), 1.0),
       sfx=[('f0.7', 'hit', 0.8)], mood='soc')
c.beat(1.2, act={'LAN': dict(pale=0.8, expr='shock')}, cam='LAN', shake=[(0, 0.3, 6)], sfx=[(0, 'whoosh', 0.4)])
tn(c, 'KE', LA, 'in', who_screen='LAN', unknown=True, sub='Tài khoản lạ', sfx='notify')
c.beat(2.4, act={'LAN': dict(tears=1, expr='sad', pale=0.3)}, cam=[(0, 2.6, 60, 1070), (1, 2.9, 60, 1066)],
       over=lambda t, tl, u: ''.join(f'<ellipse cx="{540 + 40 * k}" cy="{1100 + ((tl * 300 + k * 160) % 400):.0f}" rx="9" ry="14" fill="#bfe6ff" opacity="0.8"/>' for k in range(2)))
c.say('LAN', expr='sad', cam=[(0, 2.9, 60, 1066), (1, 3.1, 60, 1064)], pre=0.6, post=1.4)

LINES = E.LINES


def shots(EP):
    return E.build(EP)
