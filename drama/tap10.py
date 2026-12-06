# SAU GIỜ TAN CA – Tập 10: TÔI ĐÃ KÝ VÀO THỨ GÌ?
import math
from daodien import Ep, VOICE  # noqa
from tap10_loi import TEN, KICH
import dienthoai as DT
import dienthoai2 as D2

E = Ep(10, TEN, KICH)
E.end_text = 'HẾT PHẦN 2.'


def lich(tl, u):
    """Lịch làm việc cũ: ngày 14/10 đánh dấu NGHỈ PHÉP."""
    x0, y0 = D2.MX - D2.MW / 2, D2.MY - D2.MH / 2
    s = [f'<rect x="{x0}" y="{y0}" width="{D2.MW}" height="{D2.MH}" fill="#ffffff"/>',
         f'<rect x="{x0}" y="{y0}" width="{D2.MW}" height="70" fill="#2f4f7f"/>',
         f'<text x="{x0 + 30}" y="{y0 + 47}" font-family="Montserrat" font-weight="800" font-size="30" fill="#fff">Lịch làm việc · Tháng 10</text>']
    for i in range(28):
        r, cc = divmod(i, 7)
        x, y = x0 + 30 + cc * 130, y0 + 100 + r * 120
        d = i + 1
        hl = d == 14
        s.append(f'<rect x="{x}" y="{y}" width="120" height="110" rx="8" fill="{"#ffd9d9" if hl and u > 0.3 else "#f2f4f8"}" stroke="#d0d5de" stroke-width="2"/>'
                 f'<text x="{x + 12}" y="{y + 34}" font-family="Montserrat" font-weight="700" font-size="26" fill="#333">{d}</text>')
        if hl:
            s.append(f'<text x="{x + 60}" y="{y + 82}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="20" fill="#c0392b">NGHỈ PHÉP</text>')
            if u > 0.3:
                s.append(f'<rect x="{x - 4}" y="{y - 4}" width="128" height="118" rx="10" fill="none" stroke="#e02a2a" stroke-width="6"/>')
    return ''.join(s)


# ===== CẢNH 1 – phòng kế toán, sáng sớm
c = E.scene(1, 'HỢP ĐỒNG LẠ', 'Phòng kế toán, sáng sớm.', 'vp',
            dict(LAN=dict(x=210, sit=True, pose='type', expr='neutral'), THAO=dict(x=1350, facing=-1, alpha=0, expr='neutral', bag=False)), mood='dieu_tra')
c.beat(2.4, cam='LAN', phone=lambda t, tl, u: D2.may_tinh(D2.hop_dong(tl), min(1, (tl - 0.3) / 0.3)), sfx=[(0.2, 'typing', 0.4)])
c.beat(2.8, cam='LAN', phone=lambda t, tl, u: D2.may_tinh(D2.hop_dong(tl, zoom=1 + 0.9 * min(1, u / 0.6), zx=0.25, zy=0.68, ngay_hl=u > 0.5), 1.0))
c.beat(2.8, cam='LAN', phone=lambda t, tl, u: D2.may_tinh(lich(tl, u), min(1, tl / 0.3)), sfx=[(0.9, 'hit', 0.5)])
c.beat(1.4, act={'LAN': dict(expr='shock', pale=0.4)}, cam='LAN')
c.beat(2.4, act={'THAO': dict(alpha=1, x=900, u=(0.0, 0.7))}, cam='wide', sfx=[(0.1, 'steps', 0.4)])
c.say('THAO', expr='happy', to='LAN', cam=('two', 'LAN', 'THAO'))
c.say('LAN', expr='neutral', act={'LAN': dict(facing=1, lock_face=True)}, cam='LAN')
c.beat(1.8, act={'THAO': dict(x=560, u=(0.0, 0.7)), 'LAN': dict(lock_face=False)}, cam=('two', 'LAN', 'THAO'), sfx=[(0.1, 'steps', 0.3)])
c.beat(1.4, act={'LAN': dict(pose='reach')}, cam='LAN', phone=lambda t, tl, u: D2.may_tinh(D2.hop_dong(tl, zoom=1.6, zx=0.68, zy=0.88, ky_hl=True), 1.0))
c.say('LAN', expr='sad', act={'LAN': dict(pose='type')})
c.beat(1.2, act={'THAO': dict(head_rot=10, lean=6)}, cam='THAO')
c.say('THAO', expr='neutral', act={'THAO': dict(head_rot=0, lean=0)})
c.say('LAN', expr='angry')
c.beat(2.2, act={'THAO': dict(expr='guilty', head_rot=8)}, cam=[(0, 2.3, 575, 1062), (1, 2.6, 575, 1058)])

# ===== CẢNH 2 – phòng trưởng phòng kinh doanh
HD = lambda t, tl, u: D2.may_tinh(D2.hop_dong(tl, zoom=1.15, zx=0.6, zy=0.7, ky_hl=True), min(1, tl / 0.3))
c = E.scene(2, 'MINH PHỦ NHẬN', 'Phòng trưởng phòng kinh doanh.', 'phong',
            dict(MINH=dict(x=560, sit=True, pose='desk', facing=1, expr='neutral'), LAN=dict(x=1420, facing=-1, alpha=0, expr='angry', pose='show')), mood='cang')
c.beat(2.4, act={'LAN': dict(alpha=1, x=900, u=(0.05, 0.7))}, cam='wide', st={'hoso': True}, sfx=[(0.1, 'door_open', 0.4), ('f0.85', 'paper', 0.6)])
c.say('LAN', expr='angry', to='MINH', cam=('two', 'MINH', 'LAN'), act={'LAN': dict(pose='idle')})
c.beat(1.2, act={'MINH': dict(head_rot=10, pose='hold')}, cam='MINH', phone=HD)
c.say('MINH', expr='neutral', act={'MINH': dict(head_rot=0, pose='desk')})
c.say('LAN', expr='angry')
c.beat(1.0, act={'MINH': dict(lean=-8, pose='lap')}, cam='MINH')
c.say('MINH', expr='smirk')
c.say('LAN', expr='angry')
c.beat(0.8, act={'MINH': dict(expr='angry', lean=0)}, cam='MINH')
c.say('MINH', expr='angry')
c.beat(1.0, act={'LAN': dict(look=1)}, cam='LAN')
c.say('LAN', expr='angry')
c.beat(1.6, act={'MINH': dict(head_rot=8, expr='guilty')}, cam='MINH')
c.say('LAN', expr='angry')
c.beat(1.0, act={'MINH': dict(sit=False, pose='idle', head_rot=0, u=(0, 0))}, cam='wide')
c.say('MINH', expr='angry', to='LAN')
c.beat(2.4, act={'LAN': dict(pose='show', x=1500, u=(0.1, 0.8))}, cam='wide', sfx=[(0.2, 'steps', 0.4), ('f0.85', 'door_slam', 0.6)])

# ===== CẢNH 3 – quán ăn nhỏ
SK = lambda t, tl, u: DT.khung(D2.sao_ke(tl, nhan=1.0).replace(f'x="{D2.MX - D2.MW / 2}"', 'x="0"'), 1.0) if False else D2.may_tinh(D2.sao_ke(tl, nhan=1.0), min(1, tl / 0.3))
c = E.scene(3, 'HAI NGƯỜI PHỤ NỮ CÙNG MỘT NỖI NGHI NGỜ', 'Quán ăn nhỏ gần công ty.', 'quanan',
            dict(HUONG=dict(x=260, sit=True, pose='desk', expr='neutral', bag=False), LAN=dict(x=1420, facing=-1, alpha=0, expr='sad')), mood='dieu_tra')
c.beat(2.6, act={'LAN': dict(alpha=1, x=830, u=(0.05, 0.75))}, cam='wide', sfx=[(0.1, 'steps', 0.4)])
c.beat(0.8, act={'LAN': dict(sit=True, pose='desk', u=(0, 0))}, cam='HUONG')
c.beat(1.6, act={'HUONG': dict(pose='show')}, cam=('two', 'HUONG', 'LAN'), st={'dt_ban': 1}, sfx=[(0.6, 'thud', 0.4)])
c.say('HUONG', expr='neutral', to='LAN', act={'HUONG': dict(pose='desk')})
c.beat(2.0, act={'LAN': dict(head_rot=10)}, cam='LAN', phone=SK)
c.say('LAN', expr='sad', act={'LAN': dict(head_rot=0)})
c.say('HUONG', expr='neutral')
c.beat(1.0, act={'LAN': dict(head_rot=8)}, cam='LAN')
c.say('LAN', expr='sad', act={'LAN': dict(head_rot=0)})
c.beat(0.8, act={'HUONG': dict(look=1)}, cam='HUONG')
c.say('HUONG', expr='neutral')
c.beat(1.0, act={'LAN': dict(head_rot=12, expr='guilty')}, cam='LAN')
c.say('LAN', expr='guilty', act={'LAN': dict(tears=0.4)})
c.beat(1.6, act={'HUONG': dict(head_rot=6)}, cam='HUONG')
c.say('HUONG', expr='neutral', act={'HUONG': dict(head_rot=0)})
c.beat(2.0, act={'LAN': dict(pose='show', prop='phone', head_rot=0)}, cam=('two', 'HUONG', 'LAN'))
c.beat(2.4, act={'HUONG': dict(lean=8, head_rot=8)}, cam='HUONG', phone=lambda t, tl, u: DT.khung(
    f'<rect x="{540 - 310}" y="{905 - 480}" width="620" height="960" fill="#d6d9de"/>' +
    f'<g transform="translate(0,0)">{D2.hop_dong(tl, zoom=0.7, zx=0.5, zy=0.5)}</g>', min(1, tl / 0.3)))
c.beat(1.4, act={'HUONG': dict(expr='shock', lean=0)}, cam='HUONG', sfx=[(0.1, 'hit', 0.6)])
c.say('HUONG', expr='shock')
c.beat(0.8, act={'LAN': dict(head_rot=-6, look=-1, pose='desk', prop=None)}, cam='LAN')
c.say('LAN', expr='shock')
c.say('HUONG', expr='angry')
c.beat(2.4, cam=('two', 'HUONG', 'LAN'), mood='cang')

# ===== CẢNH 4 – bãi đỗ xe (cuộc gọi nặc danh)
c = E.scene(4, 'CUỘC GỌI NẶC DANH', 'Bãi đỗ xe công ty, chiều.', 'baixe',
            dict(LAN=dict(x=-200, facing=1, expr='sad', pose='show')), mood='cang')
c.beat(2.4, act={'LAN': dict(x=520, u=(0.0, 0.7))}, cam='wide', sfx=[(0.1, 'steps', 0.4), (1.7, 'vibrate', 0.6)])
c.beat(2.0, act={'LAN': dict(pose='phone', prop='phone')}, cam='LAN', phone=lambda t, tl, u: DT.khung(DT.goi_den('Số lạ', tl), min(1, (tl - 0.3) / 0.3)))
c.beat(0.8, act={'LAN': dict(pose='wipe')}, cam='LAN')
c.call('Số lạ')
c.say('LAN', expr='neutral', cam='LAN')
c.say('LA', cam='LAN')
c.say('LAN', expr='neutral')
c.say('LA', cam='LAN')
c.beat(1.6, act={'LAN': dict(head_rot=-10, expr='shock', facing=-1)}, cam='wide')
c.beat(0.8, act={'LAN': dict(head_rot=8, facing=1)}, cam='wide')
c.say('LAN', expr='shock')
c.say('LA', cam='LAN')
c.beat(1.0, act={'LAN': dict(pale=0.5)}, cam='LAN')
c.say('LAN', expr='shock')
c.beat(2.0, cam=[(0, 2.3, 525, 1062), (1, 2.5, 525, 1060)])
c.say('LA', cam='LAN')
c.hangup()
c.beat(2.4, act={'LAN': dict(pose='chest', prop='phone')}, cam=[(0, 1.3, 520, 1140), (1, 1.05, 520, 1140)], sfx=[(0.1, 'tick', 0.5)])

# ===== CẢNH 5 – phòng Lan, cái tên trên màn hình
c = E.scene(5, 'CÁI TÊN TRÊN MÀN HÌNH', 'Phòng Lan, buổi tối.', 'canholan',
            dict(LAN=dict(x=760, sit=True, pose='type', expr='neutral')), st={'dem': True}, mood='dieu_tra')
c.beat(2.6, cam='LAN', phone=lambda t, tl, u: D2.may_tinh(D2.lich_su(tl, n_show=1 + int(u * 4)), min(1, tl / 0.3)), sfx=[(0.2, 'typing', 0.4)])
DONG = E.next('Q')
c.say('KE', text=DONG, kind='msg', cam='LAN', pre=0.8, post=0.8, phone=lambda t, tl, u: D2.may_tinh(D2.lich_su(tl, n_show=5, hl=4), 1.0), sfx=[(0.5, 'hit', 0.5)])
c.beat(2.4, cam='LAN', phone=lambda t, tl, u: D2.may_tinh(D2.lich_su(tl, n_show=5, hl=int(1 + u * 3.9)), 1.0))
c.beat(1.8, act={'LAN': dict(expr='shock', pale=0.6, pose='chest')}, cam='LAN', shake=[(0, 1.8, 2)])
c.beat(2.0, cam='LAN', sfx=[(0.1, 'vibrate', 0.6)], phone=lambda t, tl, u: DT.khung(DT.goi_den('Anh Minh', tl), min(1, tl / 0.3)))
c.beat(1.4, act={'LAN': dict(pose='wipe', prop='phone', u=(0.4, 0.7))}, cam='LAN')
c.call('Anh Minh')
c.say('MINH', cam='LAN')
c.say('LAN', expr='angry')
c.say('MINH', cam='LAN')
c.say('LAN', expr='angry')
c.beat(1.8, cam=[(0, 2.3, 765, 1186), (1, 2.45, 765, 1184)])
c.say('LAN', expr='angry', act={'LAN': dict(tears=0.4)})
c.beat(1.4, cam='LAN')
c.hangup()
c.beat(1.0, act={'LAN': dict(pose='type', prop=None)}, cam='LAN', sfx=[(0.2, 'tick', 0.5)])
c.beat(2.8, cam='LAN', phone=lambda t, tl, u: D2.may_tinh(D2.lich_su(tl, n_show=6, hl=5 if u > 0.4 else 4), 1.0), sfx=[(1.2, 'notify', 0.6)])
c.beat(2.6, cam='LAN', phone=lambda t, tl, u: D2.may_tinh(
    f'<g transform="translate(540,880) scale({1 + 1.2 * min(1, u / 0.7):.3f}) translate(-650,-1120)">{D2.lich_su(tl, n_show=6, hl=5)}</g>', 1.0), mood='soc', sfx=[('f0.7', 'hit', 0.8)])
c.say('LAN', kind='q', expr='shock', act={'LAN': dict(pale=0.6)}, cam=[(0, 2.5, 765, 1186), (1, 3.0, 765, 1180)], pre=0.8, post=1.4)

E.hook = dict(act={'LAN': dict(expr='angry')}, line='008', l1='AI DÙNG CHỮ KÝ CỦA TÔI?', l2a='…kẻ đứng sau', l2b='KHÔNG CHỈ MỘT NGƯỜI')
LINES = E.LINES


def shots(EP):
    return E.build(EP)
