# SAU GIỜ TAN CA – Tập 09: KHI NGƯỜI ĐÀN ÔNG BỊ DỒN VÀO GÓC
import math
from daodien import Ep, VOICE  # noqa
from tap09_loi import TEN, KICH
import dienthoai as DT
import dienthoai2 as D2

E = Ep(9, TEN, KICH)
TIEU_DE = 'CÔ KHÔNG NÊN KÝ VÀO NHỮNG GÌ MÌNH CHƯA ĐỌC.'   # nguyên văn kịch bản (dòng Tiêu đề)

# ===== CẢNH 1 – phòng giám đốc
c = E.scene(1, 'CUỘC THẨM VẤN TRONG PHÒNG GIÁM ĐỐC', 'Phòng giám đốc, buổi sáng.', 'phong',
            dict(TUAN=dict(x=560, sit=True, pose='desk', facing=1, expr='angry'), MINH=dict(x=1000, sit=True, facing=-1, pose='lap', expr='neutral')),
            st={'gd': True, 'hoso': True}, mood='cang')
c.say('TUAN', expr='angry', to='MINH', cam=('two', 'TUAN', 'MINH'), act={'TUAN': dict(pose='reach')})
c.beat(1.4, act={'MINH': dict(head_rot=12, pose='hold'), 'TUAN': dict(pose='desk')}, cam='MINH', sfx=[(0.3, 'paper', 0.5)],
       phone=lambda t, tl, u: D2.may_tinh(D2.sao_ke(tl, nhan=1.0), min(1, (tl - 0.4) / 0.3)))
c.say('MINH', expr='neutral', act={'MINH': dict(head_rot=0)})
c.say('TUAN', expr='angry')
c.beat(1.0, act={'MINH': dict(expr='guilty', head_rot=6)}, cam='MINH')
c.say('MINH', expr='guilty', act={'MINH': dict(head_rot=0)})
c.beat(1.0, act={'TUAN': dict(lean=6, look=1)}, cam='TUAN')
c.say('TUAN', expr='angry', act={'TUAN': dict(lean=0)})
c.beat(0.6, act={'MINH': dict(head_rot=10)}, cam='MINH')
c.say('MINH', expr='guilty', act={'MINH': dict(head_rot=0)})
c.beat(1.6, cam=[(0, 1.3, 780, 1180), (1, 1.4, 780, 1180)])

# ===== CẢNH 2 – phòng kế toán
c = E.scene(2, 'LAN PHÁT HIỆN CHỨNG TỪ BẤT THƯỜNG', 'Phòng kế toán.', 'vp',
            dict(LAN=dict(x=210, sit=True, pose='type', expr='neutral'), THAO=dict(x=1350, facing=-1, alpha=0, expr='neutral', bag=False)), mood='dieu_tra')
c.beat(2.6, cam='LAN', sfx=[(0.1, 'typing', 0.4)], phone=lambda t, tl, u: D2.may_tinh(D2.sao_ke(tl, nhan=u * 1.2), min(1, (tl - 0.3) / 0.3)))
c.beat(1.2, act={'LAN': dict(expr='shock')}, cam='LAN')
c.beat(2.4, act={'THAO': dict(alpha=1, x=560, u=(0.0, 0.8))}, cam='wide', sfx=[(0.1, 'steps', 0.4)])
c.say('THAO', expr='neutral', to='LAN', cam=('two', 'LAN', 'THAO'))
c.say('LAN', expr='neutral', to='THAO', act={'LAN': dict(facing=1)})
c.beat(1.0, act={'THAO': dict(expr='shock', head_rot=8)}, cam='THAO', phone=lambda t, tl, u: D2.may_tinh(D2.sao_ke(tl, nhan=1.0), 1.0))
c.say('THAO', expr='smirk', act={'THAO': dict(head_rot=0)})
c.beat(0.8, act={'LAN': dict(look=1, head_rot=-4)}, cam='LAN')
c.say('LAN', expr='neutral')
c.say('THAO', expr='neutral')
c.beat(1.4, act={'LAN': dict(pose='reach')}, cam='LAN', phone=lambda t, tl, u: D2.may_tinh(D2.hop_dong(tl, zoom=1 + 0.4 * u, zx=0.68, zy=0.85, ky_hl=tl > 0.7), 1.0))
c.say('LAN', expr='sad', act={'LAN': dict(pose='type')})
c.beat(1.0, act={'THAO': dict(head_rot=10)}, cam='THAO')
c.say('THAO', expr='neutral', act={'THAO': dict(head_rot=0)})
c.beat(1.4, act={'LAN': dict(head_rot=8)}, cam='LAN')

# ===== CẢNH 3 – hành lang công ty (cuộc gọi)
c = E.scene(3, 'CUỘC ĐIỆN THOẠI ĐE DỌA', 'Hành lang công ty.', 'hanhlang',
            dict(LAN=dict(x=600, facing=1, pose='wipe', prop='phone', expr='neutral')), st={'lift': 0}, mood='cang')
c.call('Anh Minh')
c.say('LAN', expr='neutral', cam='LAN')
c.say('MINH', cam='LAN')
c.say('LAN', expr='sad')
c.beat(1.8, cam=[(0, 2.3, 610, 1062), (1, 2.45, 610, 1060)])
c.say('MINH', cam='LAN')
c.say('LAN', expr='angry')
c.say('MINH', cam=[(0, 2.4, 610, 1062), (1, 2.8, 610, 1058)], sfx=[(0.0, 'whoosh', 0.2)])
c.hangup()
c.beat(1.0, act={'LAN': dict(expr='shock')}, cam='LAN', sfx=[(0.1, 'tick', 0.5)])
c.beat(2.6, act={'LAN': dict(pose='chest', pale=0.5)}, cam=[(0, 1.2, 600, 1140), (1, 1.05, 600, 1140)])

# ===== CẢNH 4 – nhà Minh và Hương
c = E.scene(4, 'HƯƠNG TÌM THẤY DÒNG TIỀN', 'Nhà riêng của Minh và Hương, buổi tối.', 'nha',
            dict(HUONG=dict(x=640, y=1520, sit=True, facing=1, pose='type', bag=False, expr='neutral'), MINH=dict(x=1430, facing=-1, alpha=0, expr='neutral')),
            mood='dieu_tra')
c.beat(3.0, cam='HUONG', phone=lambda t, tl, u: D2.may_tinh(D2.sao_ke(tl, nhan=u * 1.1), min(1, (tl - 0.3) / 0.3)), sfx=[(0.2, 'typing', 0.4)])
c.beat(1.0, act={'HUONG': dict(expr='shock')}, cam='HUONG')
c.beat(2.4, act={'HUONG': dict(pose='phone', prop='phone')}, cam='HUONG', sfx=[(0.8, 'tick', 0.6), (1.4, 'tick', 0.6), (2.0, 'tick', 0.6)],
       over=lambda t, tl, u: ''.join(f'<rect width="1080" height="1920" fill="#fff" opacity="{max(0, 1 - abs(tl - a) / 0.12) * 0.5:.2f}"/>' for a in (0.8, 1.4, 2.0)))
c.beat(2.4, act={'MINH': dict(alpha=1, x=1060, u=(0.2, 0.8))}, st={'door': [(0.1, 0.25, 0, 1), (0.8, 0.95, 1, 0)]}, cam='wide',
       sfx=[(0.2, 'door_open', 0.5), (0.6, 'steps', 0.4)])
c.say('MINH', expr='neutral', to='HUONG', cam=('two', 'HUONG', 'MINH'))
c.beat(0.8, act={'HUONG': dict(pose='lap', prop=None)}, cam='HUONG', sfx=[(0.2, 'thud', 0.5)])
c.say('HUONG', expr='neutral')
c.beat(1.0, act={'MINH': dict(pose='show')}, cam='MINH', sfx=[(0.6, 'thud', 0.4)])
c.say('MINH', expr='angry', act={'MINH': dict(pose='idle')})
c.say('HUONG', expr='angry')
c.beat(1.4, act={'MINH': dict(head_rot=8, expr='guilty')}, cam='MINH')
c.beat(1.0, act={'HUONG': dict(look=1)}, cam='HUONG')
c.say('HUONG', expr='angry')
c.say('MINH', expr='neutral', act={'MINH': dict(head_rot=0)})
c.beat(2.2, act={'MINH': dict(x=1500, u=(0.05, 0.8))}, cam='wide', sfx=[(0.1, 'steps', 0.4)])
c.beat(2.4, act={'HUONG': dict(expr='angry', facing=1, look=1)}, cam=[(0, 2.2, 660, 1170), (1, 2.6, 660, 1166)])

# ===== CẢNH 5 – phòng Lan, email nặc danh
c = E.scene(5, 'EMAIL NẶC DANH', 'Phòng Lan, đêm khuya.', 'canholan',
            dict(LAN=dict(x=760, sit=True, pose='type', expr='neutral')), st={'dem': True}, mood='dieu_tra')
c.beat(2.6, cam='LAN', phone=lambda t, tl, u: D2.may_tinh(D2.sao_ke(tl, nhan=1.0), min(1, tl / 0.3)), sfx=[(0.2, 'typing', 0.4)])
c.beat(3.2, cam='LAN', phone=lambda t, tl, u: D2.may_tinh(D2.email(TIEU_DE, '', tl, t_open=9), 1.0), sfx=[(0.3, 'notify', 0.7)])
c.beat(1.2, act={'LAN': dict(expr='shock')}, cam='LAN')
BODY = E.next('Q')
c.say('KE', text=BODY, kind='msg', cam='LAN', pre=0.9, post=0.8,
      phone=lambda t, tl, u: D2.may_tinh(D2.email(TIEU_DE, BODY, tl, t_open=0.3), 1.0))
c.beat(1.8, act={'LAN': dict(pose='type')}, cam='LAN', sfx=[(0.1, 'typing', 0.6)])
c.beat(2.4, cam='LAN', phone=lambda t, tl, u: D2.may_tinh(D2.hop_dong(tl), min(1, tl / 0.3)))
c.beat(1.6, act={'LAN': dict(pale=1, expr='shock')}, cam=[(0, 2.3, 765, 1186), (1, 2.7, 765, 1182)], mood='soc')
c.beat(3.6, cam='LAN', phone=lambda t, tl, u: D2.may_tinh(D2.hop_dong(tl, zoom=1 + 1.8 * min(1, u / 0.7) ** 1.3, zx=0.68, zy=0.88, ky_hl=u > 0.75), 1.0),
       sfx=[('f0.75', 'hit', 0.9)], shake=[(2.7, 3.0, 6)])

E.hook = dict(act={'LAN': dict(expr='shock')}, line='012', l1='CHỮ KÝ CỦA TÔI', l2a='…nằm trên giấy tờ', l2b='TÔI CHƯA TỪNG KÝ')
LINES = E.LINES


def shots(EP):
    return E.build(EP)
