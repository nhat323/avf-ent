# SAU GIỜ TAN CA – Tập 01 (dàn cảnh). Lời thoại nguyên văn ở t01_loi.py
import math
from t01_loi import LINES  # noqa
import dienthoai as DT

INK = '#1a1414'


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def wrap(txt, n):
    out, cur = [], ''
    for w in txt.split():
        if len(cur) + len(w) + 1 > n and cur:
            out.append(cur); cur = w
        else:
            cur = (cur + ' ' + w).strip()
    if cur:
        out.append(cur)
    return out


def shots(EP):
    T = {i: txt for (i, w, txt, k) in LINES}
    S = []

    def add(**kw):
        S.append(kw)

    def chat_over(contact, msgs, appear_from=0.0, sub='đang hoạt động', unknown=False, slide=True):
        def f(t, tl, u):
            ap = 1.0 if not slide else (tl - appear_from) / 0.35
            return DT.khung(DT.chat(contact, msgs, tl, sub=sub, unknown=unknown), ap)
        return f

    # ================= MỞ ĐẦU
    def ep_title(t, tl, u):
        al = min(1.0, tl / 0.5, max(0.0, 4.2 - tl) / 0.4)
        ls = wrap('TÔI ĐÃ TRỞ THÀNH NGƯỜI THỨ BA MÀ KHÔNG HỀ HAY BIẾT', 16)
        s = [f'<g opacity="{al:.2f}"><rect width="1080" height="1920" fill="#000" opacity="0.45"/>',
             '<text x="540" y="560" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="64" fill="#FFD400" letter-spacing="6">SAU GIỜ TAN CA</text>',
             '<rect x="390" y="600" width="300" height="6" fill="#ff5a4f"/>',
             '<text x="540" y="690" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="46" fill="#fff" letter-spacing="4">TẬP 01</text>']
        for i, l in enumerate(ls):
            s.append(f'<text x="540" y="{800 + i * 84}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="70" fill="#fff" stroke="#000" stroke-width="3" paint-order="stroke">{esc(l)}</text>')
        s.append('</g>')
        return ''.join(s)

    C1 = dict(LAN=dict(x=210, sit=True, pose='type', expr='neutral'),
              THAO=dict(x=900, sit=True, facing=-1, pose='type', expr='neutral'))
    add(bg='vp', st={}, cast=C1, dur=4.4, noband=True, over=ep_title, trans='fade', mood='mo',
        cam=[(0, 1.0, 540, 1150), (1, 1.08, 520, 1160)], sfx=[(0.3, 'typing', 0.4), (2.3, 'typing', 0.4)])
    # ================= CẢNH 1
    add(bg='vp', cast=C1, dur=3.4, title=('CẢNH 1', 'MỘT MỐI QUAN HỆ BÍ MẬT', 'Văn phòng công ty, buổi sáng.'), mood='mo',
        keys=[(0.62, 0.8, 'LAN', dict(pose='phone', head_rot=6)), (0.7, 0.7, 'LAN', dict(prop='phone', expr='happy'))],
        cam=[(0, 1.15, 450, 1190), (1, 1.6, 320, 1200)], sfx=[('f0.55', 'vibrate', 0.6)])
    L1 = dict(C1, LAN=dict(C1['LAN'], pose='phone', prop='phone', expr='happy', head_rot=6))
    m1 = [('in', T['01'], 0.25)]
    add(bg='vp', cast=L1, line='01', pre=0.6, cam=[(0, 1.9, 255, 1180), (1, 2.05, 250, 1180)],
        phone=chat_over('Anh Minh', m1), sfx=[(0.25, 'notify', 0.6)])
    m2 = [('in', T['01'], -9), ('out', T['02'], 0.35)]
    add(bg='vp', cast=L1, line='02', pre=0.6, cam=[(0, 2.05, 250, 1180), (1, 2.15, 250, 1180)],
        phone=chat_over('Anh Minh', m2, slide=False), sfx=[(0.0, 'typing', 0.5)])
    m3 = m2[:1] + [('out', T['02'], -9), ('in', T['03'], 0.3)]
    add(bg='vp', cast=L1, line='03', pre=0.5, cam=[(0, 2.15, 250, 1180), (1, 2.2, 250, 1180)],
        phone=chat_over('Anh Minh', m3, slide=False), sfx=[(0.3, 'notify', 0.6)])
    add(bg='vp', cast=L1, dur=2.4, keys=[(0.1, 0.5, 'LAN', dict(head_rot=-8, look=0.6, pose='chest'))],
        cam=[(0, 2.2, 255, 1180), (1, 2.6, 250, 1175)])
    add(bg='vp', cast=L1, dur=1.8, keys=[(0.1, 0.4, 'THAO', dict(head_rot=-6, pose='desk')), (0.5, 0.5, 'THAO', dict(expr='smirk'))],
        cam=[(0, 2.0, 880, 1200), (1, 2.2, 885, 1195)])
    add(bg='vp', cast=dict(L1, THAO=dict(C1['THAO'], expr='happy', pose='desk')), line='04',
        keys=[(0, 0.3, 'THAO', dict(lean=-6, x=880))], cam=[(0, 1.35, 560, 1230), (1, 1.45, 560, 1220)], mood='mo')
    add(bg='vp', cast=dict(L1, THAO=dict(C1['THAO'], expr='happy', pose='desk', lean=-6, x=880)), line='05', trans='punch', pre=0.4,
        keys=[(0, 0.08, 'LAN', dict(expr='shock', pose='desk', head_rot=0)), (0.1, 0.1, 'LAN', dict(prop=None)), (0.3, 0.3, 'LAN', dict(expr='guilty')),
              (0.35, 0.6, 'LAN', dict(pose='type'))],
        cam=[(0, 2.0, 260, 1190), (1, 1.9, 270, 1195)], sfx=[(0.08, 'thud', 0.6)])
    add(bg='vp', cast=dict(LAN=dict(C1['LAN'], expr='guilty'), THAO=dict(C1['THAO'], expr='happy', pose='desk', lean=-6, x=880)), dur=2.2,
        keys=[(0.1, 0.3, 'THAO', dict(head_rot=-10)), (0.3, 0.5, 'THAO', dict(head_rot=4)), (0.5, 0.7, 'THAO', dict(head_rot=-8))],
        cam=[(0, 2.0, 875, 1200), (1, 2.2, 880, 1195)], out='fade')

    # ================= CẢNH 2 – quán cà phê
    C2 = dict(LAN=dict(x=260, sit=True, pose='desk', expr='neutral'), MINH=dict(x=830, sit=True, facing=-1, pose='desk', expr='neutral'))
    add(bg='cafe', cast=C2, dur=3.6, title=('CẢNH 2', 'LỜI HỨA CỦA MINH', 'Quán cà phê gần công ty, buổi trưa.'), trans='fade', mood='ket',
        cam=[(0, 1.0, 540, 1150), (1, 1.2, 540, 1200)])
    add(bg='cafe', cast=dict(C2, LAN=dict(C2['LAN'], expr='sad')), line='06', cam=[(0, 1.8, 340, 1200), (1, 1.95, 320, 1195)])
    add(bg='cafe', cast=C2, dur=1.4, keys=[(0.1, 0.6, 'MINH', dict(head_rot=10, expr='guilty'))], cam=[(0, 1.9, 790, 1200), (1, 2.0, 790, 1195)])
    add(bg='cafe', cast=dict(C2, MINH=dict(C2['MINH'], expr='sad', head_rot=6)), line='07', cam=[(0, 2.0, 790, 1195), (1, 2.2, 795, 1190)])
    add(bg='cafe', cast=dict(C2, LAN=dict(C2['LAN'], expr='sad')), line='08', cam=[(0, 2.1, 300, 1190), (1, 2.2, 290, 1188)])
    add(bg='cafe', cast=dict(C2, LAN=dict(C2['LAN'], expr='sad'), MINH=dict(C2['MINH'], expr='neutral')), line='09',
        keys=[(0.05, 0.3, 'MINH', dict(pose='reach')), (0.1, 0.35, 'LAN', dict(pose='reach', look=0.8))],
        cam=[(0, 1.45, 550, 1230), (1, 1.6, 550, 1220)])
    C2h = dict(LAN=dict(C2['LAN'], expr='sad', pose='reach'), MINH=dict(C2['MINH'], pose='reach'))
    add(bg='cafe', cast=C2h, dur=1.4, keys=[(0.1, 0.6, 'LAN', dict(head_rot=10, look=-0.5))], cam=[(0, 2.2, 290, 1190), (1, 2.3, 290, 1188)])
    add(bg='cafe', cast=dict(C2h, LAN=dict(C2h['LAN'], head_rot=4)), line='10', cam=[(0, 2.2, 290, 1188), (1, 2.45, 285, 1186)])
    add(bg='cafe', cast=dict(C2h, MINH=dict(C2h['MINH'], look=1)), line='11', pre=0.7, post=0.9, cam=[(0, 2.4, 795, 1185), (1, 2.75, 795, 1182)])
    add(bg='cafe', st={'phone_table': 'ring'}, cast=C2h, dur=2.6, trans='punch', mood='dieu_tra',
        phone=lambda t, tl, u: DT.khung(DT.goi_den('Vợ yêu', tl), min(1, tl / 0.25), tilt=math.sin(tl * 30) * 1.2),
        sfx=[(0.0, 'phone', 0.7)])
    add(bg='cafe', st={'phone_table': [(0, 0.25, 'ring', 'ring'), (0.3, 0.3, None, None)]}, cast=C2h, dur=2.2,
        keys=[(0.05, 0.22, 'MINH', dict(pose='show', expr='guilty')), (0.3, 0.55, 'MINH', dict(pose='desk')), (0.05, 0.3, 'LAN', dict(pose='desk'))],
        cam=[(0, 1.5, 560, 1230), (1, 1.55, 560, 1228)], sfx=[('f0.28', 'thud', 0.8)])
    add(bg='cafe', cast=dict(C2, LAN=dict(C2['LAN'], expr='sad', look=0.8, head_rot=8), MINH=dict(C2['MINH'], expr='guilty')), dur=2.6,
        cam=[(0, 2.3, 285, 1188), (1, 2.6, 280, 1186)], out='fade')

    # ================= CẢNH 3 – căn hộ
    C3 = dict(CON=dict(x=330, y=1465, sit=True, facing=-1, expr='happy', pose='lap'),
              HUONG=dict(x=640, y=1520, sit=True, facing=-1, pose='lap', bag=False, expr='neutral'),
              MINH=dict(x=1430, facing=-1, expr='neutral', alpha=0))
    add(bg='nha', st={'door': [(0.2, 0.4, 0, 1)]}, cast=C3, dur=4.4, title=('CẢNH 3', 'SỰ THẬT ĐẰNG SAU CÁNH CỬA', 'Căn hộ của Minh, buổi tối.'),
        trans='fade', mood='mo', keys=[(0.3, 0.4, 'MINH', dict(alpha=1)), (0.35, 0.95, 'MINH', dict(x=1080, walk=True))],
        cam=[(0, 1.0, 640, 1150), (1, 1.1, 720, 1180)], sfx=[('f0.2', 'door_open', 0.6), ('f0.4', 'steps', 0.5)])
    C3b = dict(C3, MINH=dict(x=1080, facing=-1, expr='neutral'), HUONG=dict(C3['HUONG'], facing=1, expr='happy'))
    add(bg='nha', st={'door': 1}, cast=C3b, line='12', keys=[(0, 0.15, 'HUONG', dict(head_rot=-4))], cam=[(0, 1.9, 660, 1170), (1, 2.0, 665, 1168)])
    add(bg='nha', st={'door': 1}, cast=dict(C3b, MINH=dict(x=1080, facing=-1, expr='happy'), CON=dict(C3['CON'], facing=1)), line='13', pre=1.0,
        keys=[(0, 0.35, 'MINH', dict(x=560, walk=True)), (0.38, 0.5, 'MINH', dict(pose='pat')), (0.4, 0.5, 'CON', dict(head_rot=-12))],
        cam=[(0, 1.3, 760, 1200), (1, 1.6, 520, 1210)], sfx=[(0.0, 'steps', 0.4)])
    C3c = dict(C3b, MINH=dict(x=560, facing=-1, expr='happy', pose='pat'), CON=dict(C3['CON'], facing=1, head_rot=-12), HUONG=dict(C3b['HUONG'], look=1))
    add(bg='nha', st={'door': 1}, cast=C3c, line='14', keys=[(0, 0.3, 'MINH', dict(pose='idle', facing=1))],
        cam=[(0, 1.55, 600, 1200), (1, 1.65, 610, 1195)])
    add(bg='nha', st={'door': 1, 'phone_table': [(0.42, 0.42, 'dark', 'dark')]}, dur=3.4,
        cast=dict(C3c, MINH=dict(x=560, facing=1, expr='neutral')),
        keys=[(0.05, 0.15, 'MINH', dict(head_rot=10)), (0.15, 0.25, 'MINH', dict(head_rot=0)), (0.2, 0.32, 'MINH', dict(x=900, walk=True)),
              (0.33, 0.42, 'MINH', dict(pose='show')), (0.45, 0.5, 'MINH', dict(pose='idle')), (0.5, 1.0, 'MINH', dict(x=1500, walk=True))],
        cam=[(0, 1.15, 700, 1180), (1, 1.15, 760, 1180)], sfx=[('f0.2', 'steps', 0.4), ('f0.42', 'thud', 0.3), ('f0.55', 'steps', 0.4)])
    C3d = dict(CON=C3c['CON'], HUONG=dict(C3['HUONG'], facing=-1, expr='happy'))
    add(bg='nha', st={'door': 1, 'phone_table': 'lit'}, cast=C3d, line='15', pre=0.6, mood='dieu_tra',
        cam=[(0, 2.2, 1000, 1380), (1, 2.4, 1015, 1395)], sfx=[(0.3, 'notify', 0.7)],
        phone=lambda t, tl, u: DT.khung(DT.khoa('Lan', T['15'], tl, 0.3), min(1, (tl - 0.15) / 0.3)))
    add(bg='nha', st={'door': 1, 'phone_table': [(0, 0.3, 'lit', 'lit'), (0.32, 0.32, None, None)]}, cast=C3d, dur=5.0, mood='cang',
        keys=[(0.0, 0.1, 'HUONG', dict(facing=1, look=1)), (0.08, 0.28, 'HUONG', dict(pose='reach', lean=10)), (0.3, 0.3, 'HUONG', dict(prop='phone')),
              (0.3, 0.45, 'HUONG', dict(pose='phone', lean=0)), (0.5, 0.5, 'HUONG', dict(expr='neutral')), (0.72, 0.72, 'HUONG', dict(expr='sad')),
              (0.88, 0.88, 'HUONG', dict(expr='angry'))],
        cam=[(0, 1.6, 720, 1210), (0.4, 1.9, 680, 1170), (1, 2.7, 660, 1150)], sfx=[('f0.86', 'hit', 0.6)], out='fade')

    # ================= CẢNH 4 – vợ tìm đến công ty
    C4 = dict(LAN=dict(x=210, sit=True, pose='desk', prop='pen', expr='neutral', head_rot=8),
              THAO=dict(x=900, sit=True, facing=-1, pose='type', expr='neutral'),
              HUONG=dict(x=-150, facing=1, expr='neutral'))
    add(bg='vp', st={'door': [(0.15, 0.3, 0, 1)]}, cast=C4, dur=4.6, title=('CẢNH 4', 'NGƯỜI VỢ TÌM ĐẾN CÔNG TY', 'Văn phòng, sáng hôm sau.'),
        trans='fade', mood='dieu_tra', keys=[(0.3, 0.92, 'HUONG', dict(x=480, walk=True)), (0.93, 0.93, 'HUONG', dict(facing=-1)),
                                            (0.85, 0.95, 'THAO', dict(head_rot=-8, look=-1))],
        cam=[(0, 1.05, 420, 1150), (1, 1.25, 380, 1170)], sfx=[('f0.15', 'door_open', 0.5), ('f0.35', 'steps', 0.5)])
    C4b = dict(C4, HUONG=dict(x=480, facing=-1, expr='neutral'), THAO=dict(C4['THAO'], head_rot=-8, look=-1))
    add(bg='vp', st={'door': 1}, cast=C4b, line='16', cam=[(0, 1.7, 380, 1150), (1, 1.75, 380, 1148)])
    C4c = dict(C4b, LAN=dict(C4['LAN'], head_rot=-10, look=1))
    add(bg='vp', st={'door': 1}, cast=C4c, line='17', keys=[(0, 0.2, 'LAN', dict(head_rot=-10))], cam=[(0, 2.2, 260, 1185), (1, 2.3, 260, 1183)])
    add(bg='vp', st={'door': 1}, cast=C4c, dur=1.8, keys=[(0.65, 0.65, 'HUONG', dict(expr='smirk'))], cam=[(0, 2.3, 480, 1065), (1, 2.45, 480, 1062)])
    add(bg='vp', st={'door': 1}, cast=dict(C4c, HUONG=dict(C4b['HUONG'], expr='smirk')), line='18', post=0.3, mood='soc',
        cam=[(0, 2.45, 480, 1062), (1, 2.8, 482, 1058)], sfx=[('f0.97', 'hit', 0.9)])

    def pen_fall(t, tl, u):
        a = 0.55
        if tl < a:
            return ''
        k = min(1.0, (tl - a) / 0.35)
        y = 1384 + 26 * k * k - (math.sin(min(1, (tl - a - 0.35) / 0.25) * math.pi) * 10 if tl > a + 0.35 else 0)
        x = 430 + 20 * k
        r = -35 + 60 * k
        return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({r:.1f})"><path d="M-34,0 L34,0" stroke="{INK}" stroke-width="11" stroke-linecap="round"/>'
                f'<path d="M-34,0 L34,0" stroke="#2f5fd0" stroke-width="6" stroke-linecap="round"/></g>')
    add(bg='vp', st={'door': 1}, cast=C4c, dur=2.2, trans='punch', extra=pen_fall,
        keys=[(0, 0.05, 'LAN', dict(expr='shock')), (0.2, 0.8, 'LAN', dict(pale=1)), (0.25, 0.25, 'LAN', dict(prop=None)), (0.25, 0.4, 'LAN', dict(pose='lap'))],
        shake=[(0.0, 0.3, 7)], cam=[(0, 2.4, 270, 1200), (1, 2.5, 270, 1198)], sfx=[('f0.27', 'tick', 0.7)])
    C4d = dict(C4c, LAN=dict(C4['LAN'], expr='shock', pale=1, prop=None, pose='lap', head_rot=-10, look=1))
    add(bg='vp', st={'door': 1}, cast=C4d, line='19', cam=[(0, 2.4, 260, 1185), (1, 2.5, 260, 1183)])
    add(bg='vp', st={'door': 1}, cast=C4d, line='20', keys=[(0.0, 0.3, 'HUONG', dict(pose='show', expr='neutral')), (0.0, 0.0, 'HUONG', dict(prop='phone'))],
        cam=[(0, 1.7, 380, 1150), (1, 1.8, 380, 1150)])
    add(bg='vp', st={'door': 1}, cast=C4d, dur=3.2, mood='cang',
        phone=lambda t, tl, u: DT.khung(DT.anh('giadinh', tl, zoom=1 + 0.12 * u, zx=0.5, zy=0.6), min(1, tl / 0.3)))
    C4e = dict(C4d, LAN=dict(C4d['LAN'], expr='sad', tears=0.4), HUONG=dict(C4b['HUONG'], pose='show', prop='phone'))
    add(bg='vp', st={'door': 1}, cast=C4e, line='21', cam=[(0, 2.4, 260, 1185), (1, 2.55, 258, 1183)])
    add(bg='vp', st={'door': 1}, cast=dict(C4e, HUONG=dict(C4e['HUONG'], expr='smirk', pose='idle', prop=None)), line='22',
        keys=[(0.15, 0.15, 'HUONG', dict(expr='sad')), (0.2, 0.6, 'HUONG', dict(tears=0.35))],
        cam=[(0, 2.2, 480, 1065), (1, 2.4, 480, 1062)])
    add(bg='vp', st={'door': 1}, cast=C4e, dur=2.4, keys=[(0.1, 0.8, 'LAN', dict(tears=0.9, head_rot=4))],
        cam=[(0, 2.4, 262, 1186), (1, 2.75, 258, 1183)], out='fade')

    # ================= CẢNH 5 – hành lang
    C5 = dict(MINH=dict(x=120, facing=1, expr='neutral', alpha=0), HUONG=dict(x=760, facing=1, expr='neutral'),
              LAN=dict(x=1030, facing=-1, expr='sad', tears=0.6))
    add(bg='hanhlang', st={'lift': [(0.12, 0.35, 0, 1)]}, cast=C5, dur=3.8, title=('CẢNH 5', 'CUỘC ĐỐI CHẤT', 'Hành lang công ty.'), trans='fade', mood='cang',
        keys=[(0.3, 0.4, 'MINH', dict(alpha=1)), (0.4, 0.75, 'MINH', dict(x=300, walk=True)), (0.82, 0.82, 'MINH', dict(expr='shock')),
              (0.82, 0.95, 'MINH', dict(pale=0.7))],
        cam=[(0, 1.0, 560, 1150), (1, 1.1, 520, 1165)], sfx=[(0.1, 'ding', 0.6), ('f0.45', 'steps', 0.4), ('f0.82', 'hit', 0.5)])
    C5b = dict(C5, MINH=dict(x=300, facing=1, expr='shock', pale=0.7))
    add(bg='hanhlang', st={'lift': 1}, cast=C5b, line='23', trans='punch', cam=[(0, 2.2, 320, 1060), (1, 2.3, 320, 1058)])
    add(bg='hanhlang', st={'lift': 1}, cast=dict(C5b, HUONG=dict(C5['HUONG'], facing=-1, expr='neutral')), line='24',
        keys=[(0.45, 0.45, 'HUONG', dict(expr='angry'))], cam=[(0, 2.2, 740, 1060), (1, 2.35, 740, 1058)])
    C5c = dict(C5b, HUONG=dict(C5['HUONG'], facing=-1, expr='angry'))
    add(bg='hanhlang', st={'lift': 1}, cast=C5c, dur=1.8, keys=[(0.1, 0.4, 'MINH', dict(look=1, head_rot=-4))],
        cam=[(0, 1.3, 680, 1150), (1, 1.35, 690, 1148)])
    add(bg='hanhlang', st={'lift': 1}, cast=dict(C5c, MINH=dict(C5b['MINH'], expr='guilty')), line='25', keys=[(0.05, 0.3, 'MINH', dict(pose='show'))],
        cam=[(0, 2.0, 380, 1080), (1, 2.1, 385, 1078)])
    C5d = dict(C5c, MINH=dict(C5b['MINH'], expr='guilty', pose='show'))
    add(bg='hanhlang', st={'lift': 1}, cast=C5d, line='26', post=0.8, cam=[(0, 2.0, 740, 1065), (1, 2.45, 742, 1060)])
    add(bg='hanhlang', st={'lift': 1}, cast=C5d, dur=1.8, keys=[(0.1, 0.5, 'MINH', dict(head_rot=12, pose='idle'))],
        cam=[(0, 2.2, 310, 1060), (1, 2.3, 310, 1060)])
    C5e = dict(C5d, MINH=dict(C5b['MINH'], expr='guilty', head_rot=12))
    add(bg='hanhlang', st={'lift': 1}, cast=C5e, line='27', keys=[(0, 0.25, 'LAN', dict(x=930, walk=True, tears=0.8))],
        cam=[(0, 1.9, 930, 1080), (1, 2.0, 920, 1078)], sfx=[(0.0, 'steps', 0.3)])
    C5f = dict(C5e, LAN=dict(C5['LAN'], x=930, tears=0.8))
    add(bg='hanhlang', st={'lift': 1}, cast=C5f, dur=1.2, keys=[(0.1, 0.6, 'MINH', dict(head_rot=16))], cam=[(0, 2.3, 310, 1062), (1, 2.35, 310, 1062)])
    add(bg='hanhlang', st={'lift': 1}, cast=dict(C5f, LAN=dict(C5f['LAN'], tears=1, pose='chest')), line='28', mood='buon',
        cam=[(0, 2.3, 920, 1072), (1, 2.5, 920, 1070)])
    C5g = dict(C5f, LAN=dict(C5f['LAN'], tears=1, pose='chest'), MINH=dict(C5e['MINH'], head_rot=16))
    add(bg='hanhlang', st={'lift': 1}, cast=C5g, dur=2.4, cam=[(0, 1.2, 620, 1160), (1, 1.28, 620, 1160)])
    add(bg='hanhlang', st={'lift': 1}, cast=dict(C5g, HUONG=dict(C5['HUONG'], facing=1, expr='sad')), line='29',
        cam=[(0, 1.9, 845, 1080), (1, 2.0, 845, 1078)])
    add(bg='hanhlang', st={'lift': 1}, cast=dict(C5g, HUONG=dict(C5['HUONG'], facing=-1, expr='sad')), dur=2.8,
        keys=[(0.05, 1.0, 'HUONG', dict(x=-300, walk=True)), (0.35, 0.36, 'MINH', dict(facing=-1, expr='shock')),
              (0.4, 0.75, 'MINH', dict(x=230, walk=True)), (0.35, 0.85, 'LAN', dict(x=440, walk=True)), (0.85, 0.95, 'LAN', dict(pose='grab'))],
        cam=[(0, 1.1, 620, 1150), (1, 1.3, 400, 1150)], sfx=[(0.1, 'steps', 0.5)])
    C5h = dict(MINH=dict(x=230, facing=-1, expr='guilty'), LAN=dict(x=440, facing=-1, expr='sad', tears=1, pose='grab'))
    add(bg='hanhlang', st={'lift': 1}, cast=C5h, line='30', cam=[(0, 1.9, 340, 1080), (1, 2.05, 340, 1078)])
    add(bg='hanhlang', st={'lift': 1}, cast=C5h, dur=2.6, cam=[(0, 2.3, 240, 1062), (1, 2.7, 240, 1058)], out='fade')

    # ================= CẢNH 6 – cuối giờ chiều
    C6 = dict(LAN=dict(x=210, sit=True, pose='desk', expr='sad', head_rot=6))
    add(bg='vp', st={'light': 'chieu'}, cast=C6, dur=3.6, title=('CẢNH 6', 'CÁI KẾT', 'Văn phòng cuối giờ chiều.'), trans='fade', mood='buon',
        cam=[(0, 1.05, 480, 1150), (1, 1.35, 330, 1190)], sfx=[('f0.35', 'vibrate', 0.5), ('f0.75', 'vibrate', 0.5)])
    mm = [('in', T['31'], 0.3)]
    add(bg='vp', st={'light': 'chieu'}, cast=C6, line='31', pre=0.6, phone=chat_over('Anh Minh', mm, sub='5 cuộc gọi nhỡ'),
        cam=[(0, 1.9, 255, 1180), (1, 2.0, 255, 1180)], sfx=[(0.3, 'notify', 0.5)])
    mm2 = [('in', T['31'], -9), ('in', T['32'], 0.25)]
    add(bg='vp', st={'light': 'chieu'}, cast=C6, line='32', pre=0.5, phone=chat_over('Anh Minh', mm2, sub='5 cuộc gọi nhỡ', slide=False),
        cam=[(0, 2.0, 255, 1180), (1, 2.05, 255, 1180)], sfx=[(0.25, 'notify', 0.5)])
    mm3 = mm2[:1] + [('in', T['32'], -9), ('in', T['33'], 0.25)]
    add(bg='vp', st={'light': 'chieu'}, cast=C6, line='33', pre=0.5, phone=chat_over('Anh Minh', mm3, sub='5 cuộc gọi nhỡ', slide=False),
        cam=[(0, 2.05, 255, 1180), (1, 2.1, 255, 1180)], sfx=[(0.25, 'notify', 0.5)])
    add(bg='vp', st={'light': 'chieu'}, cast=C6, dur=2.8, keys=[(0.05, 0.9, 'LAN', dict(tears=1, head_rot=10))],
        cam=[(0, 2.3, 255, 1185), (1, 2.65, 252, 1183)])
    C6b = dict(LAN=dict(C6['LAN'], tears=1, head_rot=10), THAO=dict(x=1300, facing=-1, expr='sad', prop='cup', pose='cup'))
    add(bg='vp', st={'light': 'chieu', 'cup': [(0.9, 0.9, 0, 1)]}, cast=C6b, dur=2.8,
        keys=[(0.0, 0.78, 'THAO', dict(x=500, walk=True)), (0.8, 0.88, 'THAO', dict(pose='show')), (0.9, 0.9, 'THAO', dict(prop=None)),
              (0.92, 1.0, 'THAO', dict(pose='idle'))],
        cam=[(0, 1.15, 640, 1160), (1, 1.4, 420, 1160)], sfx=[(0.0, 'steps', 0.4), ('f0.9', 'glass', 0.6)])
    C6c = dict(LAN=dict(C6['LAN'], tears=1, head_rot=10), THAO=dict(x=500, facing=-1, expr='sad'))
    add(bg='vp', st={'light': 'chieu', 'cup': 1}, cast=C6c, line='34', cam=[(0, 1.9, 390, 1110), (1, 2.0, 390, 1108)])
    add(bg='vp', st={'light': 'chieu', 'cup': 1}, cast=C6c, dur=1.6,
        keys=[(0.05, 0.45, 'LAN', dict(pose='wipe')), (0.2, 0.7, 'LAN', dict(tears=0.2)), (0.6, 0.95, 'LAN', dict(pose='desk', head_rot=-4))],
        cam=[(0, 2.3, 255, 1185), (1, 2.35, 255, 1185)])
    add(bg='vp', st={'light': 'chieu', 'cup': 1}, cast=dict(C6c, LAN=dict(C6['LAN'], tears=0.2, head_rot=-4, expr='happy', look=1)), line='35',
        cam=[(0, 2.35, 255, 1185), (1, 2.45, 255, 1183)])
    add(bg='vp', st={'light': 'chieu', 'cup': 1}, cast=dict(C6c, LAN=dict(C6['LAN'], tears=0.2, head_rot=-4, look=1)), dur=2.0,
        cam=[(0, 2.2, 500, 1062), (1, 2.3, 500, 1060)])
    C6d = dict(LAN=dict(C6['LAN'], tears=0.2, head_rot=6), THAO=dict(x=500, facing=-1, expr='sad'))
    ms = [('in', T['36'], 0.3)]
    add(bg='vp', st={'light': 'chieu', 'cup': 1}, cast=C6d, line='36', pre=0.7, mood='dieu_tra', post=0.3,
        phone=chat_over('+84 9•• ••• 218', ms, sub='Số lạ', unknown=True), sfx=[(0.3, 'notify', 0.7)],
        cam=[(0, 2.0, 255, 1180), (1, 2.1, 255, 1180)])
    ms2 = [('in', T['36'], -9), ('in', '[Hình ảnh đính kèm]', 0.2)]
    add(bg='vp', st={'light': 'chieu', 'cup': 1}, cast=C6d, dur=1.6,
        phone=chat_over('+84 9•• ••• 218', ms2, sub='Số lạ', unknown=True, slide=False), sfx=[(0.2, 'notify', 0.5)])
    add(bg='vp', st={'light': 'chieu', 'cup': 1}, cast=C6d, dur=4.0, mood='soc',
        phone=lambda t, tl, u: DT.khung(DT.anh('nhahang', tl, zoom=1 + 1.4 * max(0, (u - 0.3) / 0.7) ** 1.5, zx=0.82, zy=0.56), 1.0),
        sfx=[('f0.72', 'hit', 0.9)])
    add(bg='vp', st={'light': 'chieu', 'cup': 1}, cast=dict(C6d, LAN=dict(C6['LAN'], expr='shock', pale=1, head_rot=0)), dur=2.6, trans='punch',
        shake=[(0, 0.35, 8)], cam=[(0, 2.4, 255, 1185), (1, 2.9, 252, 1182)], out='fade')

    # ================= CUỐI TẬP
    def end_card(t, tl, u):
        s = ['<rect width="1080" height="1920" fill="#000"/>']
        al = min(1.0, tl / 0.6)
        ls = wrap(T['37'], 20)
        for i, l in enumerate(ls):
            s.append(f'<text x="540" y="{780 + i * 80}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="58" fill="#fff" opacity="{al:.2f}">{esc(l)}</text>')
        k = max(0.0, min(1.0, (tl - (EP.durs['37'] + 1.0)) / 0.5))
        s.append(f'<text x="540" y="{820 + len(ls) * 80 + 120}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="54" fill="#FFD400" letter-spacing="6" opacity="{k:.2f}">HẾT TẬP 01.</text>')
        return ''.join(s)
    add(bg='vp', cast={}, line='37', pre=0.8, post=3.2, noband=True, over=end_card, mood='soc')
    return S
