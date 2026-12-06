"""May dung LICH SU (Chien Su Ky / Ky Su Chien) – chu duyet 29/11/2026: nhan vat co chan (ls_chars), boi canh Dong Ho 5 lop (ls_canh),
dau trang + hook + nhan canh + ket cua Chien Su Ky (ksc_svg), phu de CSK KHONG khung, thap (day 1530).
Goi tu ksc_svg.frame_svg khi spec.style == 'ls'. Canh (shot) dang:
  dict(type='ls', bg='song_nhu_nguyet', tone='ngay'|'dem', cam=[a, b], zoom=[z0, z1], label='...', mood='mo',
       cast=[dict(c='ban_ly', x, y, h, face, expr, pose, hands, to=x2, run=False, mv=.6, at=cau, ex=[[cau, expr]], tag=True, ph=0)],
       fx=[dict(k='stone'|'bridge'|'broken'|'raft'|'fleet'|'fire'|'arrows'|'poem'|'map_arrow'|'dust'|'sick', ...)],
       cards=[dict(t='...', at=cau, y=640, col='#8F3029', tc='#fff', fs=44)], say='...')
"""
import math
import random
import re

import ls_canh as C
import ls_chars as L
import ls_fx as X
import rn_chars as R

W, H = 1080, 1920
F = 'Be Vietnam Pro, Inter, DejaVu Sans'
INK = '#2a211b'
SUB_BOT = 1530


def _f(v): return f'{v:.1f}'
def ease(q): q = max(0.0, min(1.0, q)); return q * q * (3 - 2 * q)


def sent_t(M, sh, i):
    if isinstance(i, str) and i.startswith('f'):   # 01/12: moc theo ty le do dai canh ('f0.5' = giua canh) – cho canh 1 cau nhieu nhip
        return float(i[1:]) * sh.get('_dk', 3.0)
    return M.V_at(sh, int(i)) if i else 0.0


def _cut(sh, ts, dk):
    """01/12 (chu: '1 giay 1 hinh'): canh co cuts=[dict(at='f0.4', bg=, cam=, zoom=, zy=, tone=, cast=, fx=, shake=)] -> doi khung giua cau.
    Tra ve (canh ao, ts trong khung, do dai khung, chi so khung)."""
    cs = sh.get('cuts')
    if not cs: return sh, ts, dk, 0
    bounds = [0.0] + [float(c['at'][1:]) * dk if isinstance(c['at'], str) else M_.V_at(sh, c['at']) for c in cs] + [dk]
    j = max(i for i in range(len(bounds) - 1) if bounds[i] <= ts)
    v = dict(sh)
    if j > 0: v.update({k_: x for k_, x in cs[j - 1].items() if k_ != 'at'})
    return v, ts - bounds[j], max(.2, bounds[j + 1] - bounds[j]), j


M_ = None


# ---------------- hieu ung ----------------
def fx_svg(M, sh, e, ts, dk, cam):
    k = e['k']; o = []
    ta = sent_t(M, sh, e.get('at', 0)) if e.get('at') else 0.0
    if ts < ta: return ''
    if 'until' in e and ts >= sent_t(M, sh, e['until']): return ''
    lt = ts - ta
    if k == 'warships':   # doan chien thuyen di tren song (canh), burn_at = cau bat dau chay
        o = []; n = e.get('n', 4); f = e.get('face', 1)
        burn = 0.0
        if 'burn_at' in e:
            tb = sent_t(M, sh, e['burn_at']); burn = max(0.0, min(1.0, (ts - tb) / 1.2)) if ts >= tb else 0.0
        q = min(1.0, lt / max(1.0, e.get('dur', dk)))
        for j in range(n):
            x = e['x0'] + (e['x1'] - e['x0']) * q - j * e.get('gap', 260) * f - cam * e.get('kk', .5)
            y = e.get('y', 1150) + (j % 2) * e.get('dy', 50)
            o.append(X.warship(x, y, e.get('s', 1.0) * (1 - (j % 2) * .15), ts, e.get('flag', '#2a3a6a'), f, burn * (1 if j % 3 != 1 else .6), j))
        return ''.join(o)
    if k == 'guns':   # phao nap sau bui o bo gan; fire_at = cau bat dau ban; ban trung song (te nuoc)
        o = []; fire = 'fire_at' in e and ts >= sent_t(M, sh, e['fire_at'])
        for j, (x, y) in enumerate(e.get('pos', [(180, 1330), (860, 1340)])):
            fc = e.get('face', 1) if j % 2 == 0 else -e.get('face', 1)
            fc = 1 if x < 540 else -1
            o.append(X.cannon(x - cam, y, e.get('s', 1.4), fc, ts, 1.6 if fire else 0.0, j * .7))
            if e.get('hide', True): o.append(X.bush(x - cam - fc * 30, y + 10, e.get('s', 1.4) * .9))
            if fire:
                qq = ((ts + j * .7) % 1.6) / 1.6
                o.append(X.splash(540 + (j - .5) * 260 - cam * .5, 1150, (qq - .3) / .5, 1.3))
        return ''.join(o)
    if k == 'tac':   # ban do chien thuat: phan tu hien theo cau
        o = []
        for it in e['items']:
            typ = it[0]; ta_ = sent_t(M, sh, it[-1]) if isinstance(it[-1], int) else 0.0
            if ts < ta_: continue
            l2 = ts - ta_; qa = ease(l2 / .6)
            if typ == 'zone':
                _, x0, x1, lab, _a = it
                o.append(f'<rect x="{x0}" y="895" width="{x1 - x0}" height="{_f(275 * qa)}" fill="#c4281f" fill-opacity=".12" stroke="#c4281f" stroke-width="5" stroke-dasharray="18 10"/>')
                if qa > .9: o.append(f'<text x="{(x0 + x1) / 2}" y="884" font-family="{F}" font-weight="800" font-size="36" fill="#c4281f" text-anchor="middle">{M.esc(lab)}</text>')
            elif typ == 'ships':   # ('ships', x0, x1, y, n, col, dur, at)
                _, x0, x1, y, n, col, dur, _a = it; q = ease(l2 / dur)
                for j in range(n):
                    x = x0 + (x1 - x0) * q - j * 46; yy = y + (j % 3 - 1) * 26
                    if x > 30: o.append(X.ship_icon(x, yy, 1.0, col))
            elif typ == 'boats':   # ('boats', x, y, n, col, at) – nap trong rach
                _, x, y, n, col, _a = it
                for j in range(n): o.append(f'<g opacity="{qa:.2f}">{X.ship_icon(x + (j % 2) * 30 - 15, y - j * 50, .9, col)}</g>')
            elif typ == 'guns':   # ('guns', [(x,y)...], at)
                for (x, y) in it[1]: o.append(f'<g opacity="{qa:.2f}">{X.gun_icon(x, y, 1.2)}</g>')
            elif typ == 'fire':   # ('fire', [(x,y)...], at) – no tren ban do
                for j, (x, y) in enumerate(it[1]): o.append(X.boom(x, y, ((l2 + j * .37) % 1.1) / 1.1, 1.0))
            elif typ == 'arrow':   # ('arrow', x0,y0,x1,y1,col,at)
                _, x0, y0, x1, y1, col, _a = it
                xe, ye = x0 + (x1 - x0) * qa, y0 + (y1 - y0) * qa
                o.append(f'<path d="M{x0},{y0} L{_f(xe)},{_f(ye)}" stroke="{INK}" stroke-width="20" stroke-linecap="round"/><path d="M{x0},{y0} L{_f(xe)},{_f(ye)}" stroke="{col}" stroke-width="12" stroke-linecap="round"/>')
                if qa > .95:
                    ang = math.atan2(y1 - y0, x1 - x0)
                    p1 = (x1 - 34 * math.cos(ang - .55), y1 - 34 * math.sin(ang - .55)); p2 = (x1 - 34 * math.cos(ang + .55), y1 - 34 * math.sin(ang + .55))
                    o.append(f'<path d="M{_f(p1[0])},{_f(p1[1])} L{x1},{y1} L{_f(p2[0])},{_f(p2[1])}Z" fill="{col}" stroke="{INK}" stroke-width="3"/>')
            elif typ == 'xmark':   # ('xmark', x, y, ten, tre_giay, at) – dong dau X do len vung bi chiem
                _, x, y, nm, dl, _a = it; q3 = (l2 - dl)
                if q3 >= 0:
                    sc = 1.6 - .6 * min(1.0, q3 / .2)
                    o.append(f'<text x="{x}" y="{y}" font-family="{F}" font-weight="800" font-size="36" fill="#2a3a6a" text-anchor="middle" stroke="#efe1b8" stroke-width="6" paint-order="stroke">{M.esc(nm)}</text>'
                             f'<g transform="translate({x} {y - 12}) scale({sc:.2f})"><path d="M-34,-34 L34,34 M34,-34 L-34,34" stroke="#c4281f" stroke-width="12" stroke-linecap="round" opacity=".85"/></g>')
            elif typ == 'label':   # ('label', x, y, text, col, at)
                _, x, y, txt, col, _a = it
                o.append(f'<text x="{x}" y="{y}" font-family="{F}" font-weight="800" font-size="34" fill="{col}" text-anchor="middle" opacity="{qa:.2f}" stroke="#efe1b8" stroke-width="6" paint-order="stroke">{M.esc(txt)}</text>')
        return ''.join(o)
    if k == 'ruler2':   # thuoc ngang tren ban do
        y = e.get('y', 1290); x0, x1 = e.get('x0', 260), e.get('x1', 840); q = ease(lt / .8); xe = x0 + (x1 - x0) * q
        return (f'<path d="M{x0},{y} L{_f(xe)},{y}" stroke="#c4281f" stroke-width="6"/><path d="M{x0},{y - 16} l0,32" stroke="#c4281f" stroke-width="6"/>'
                + (f'<path d="M{x1},{y - 16} l0,32" stroke="#c4281f" stroke-width="6"/><text x="{(x0 + x1) / 2}" y="{y + 50}" font-family="{F}" font-weight="800" font-size="38" fill="#c4281f" text-anchor="middle">~7 km · rộng 1–2 km</text>' if q > .95 else ''))
    # ---- 01/12 CSK xuyen khong – Chi Lang ----
    if k == 'cavalry':   # ky binh (ngua + nguoi) phi x0 -> x1; sink_at = cau/ty le bat dau sa lay
        o = []; n = e.get('n', 5); f = 1 if e['x1'] > e['x0'] else -1
        sk = 0.0
        if 'sink_at' in e:
            tsk = sent_t(M, sh, e['sink_at']); sk = max(0.0, min(e.get('sink_max', .8), (ts - tsk) / 1.2)) if ts >= tsk else 0.0
        for j in range(n):
            q = max(0.0, min(1.0, (lt - j * e.get('stg', .18)) / e.get('dur', 2.5)))
            if sk > 0: q = min(q, e.get('stop', 1.0))
            x = e['x0'] + (e['x1'] - e['x0']) * q - j * e.get('gap', 150) * f - cam * e.get('kk', .9)
            y = e.get('y', 1320) + (j % 3) * e.get('dy', 34); s_ = e.get('s', 1.0) * (1 + (j % 3) * .06)
            o.append(X.horse(x, y, s_, ts, f, ['#7a5a3a', '#5a4030', '#a07a4a', '#3a2e26'][j % 4], sk < .2, sk, (e.get('rc', '#8a2a22'), e.get('rh', '#3a3a42')), rearing=e.get('rear', False) and int(ts * 2 + j) % 2 == 0, ph=j * .37))
        return ''.join(o)
    if k == 'vortex': return X.vortex(e.get('x', 540) - cam * .5, e.get('y', 900), e.get('r', 320), ts, ease(lt / .6))
    if k == 'glints':   # guong chop tren dinh nui: seq=[(at, so_lan)], pos=[(x,y)...] (chop dong loat)
        o = []
        for at_, nn in e['seq']:
            t0 = sent_t(M, sh, at_)
            for m in range(nn):
                a = ts - t0 - m * .42
                if 0 <= a < .3:
                    q = math.sin(a / .3 * math.pi)
                    for (x, y) in e['pos']: o.append(X.glint(x - cam * e.get('kk', .55), y, q, e.get('s', 1.0)))
        return ''.join(o)
    if k == 'volley':   # 3 hang linh Lam Son luan phien ban hoa dong (chi hinh, khong chi tiet che tao)
        o = []; per = e.get('per', 1.1); f = e.get('face', 1); kq = int(lt // per); ph_ = (lt % per) / per
        x0, yb, hh, n = e.get('x', 200), e.get('y', 1420), e.get('h', 300), e.get('n', 3)
        def slot_pos(sl): return (x0 - f * sl * 70, yb - sl * 46, hh * (1 - sl * .1))
        items = []
        for r in range(3):
            sl = (r - kq) % 3; slp = (r - kq + 1) % 3
            a, b = slot_pos(slp), slot_pos(sl); mq = ease(min(1.0, ph_ / .3))
            x, y, h = [a[i] + (b[i] - a[i]) * mq for i in range(3)]
            items.append((sl, r, x, y, h))
        items.sort(key=lambda z: -z[0])
        for sl, r, x, y, h in items:
            for m in range(n):
                xx = x + f * m * e.get('gap', 160) - cam; yy = y + (m % 2) * 10
                fire = sl == 0 and ph_ >= .45
                g, _, tips = L.figure(L.CHARS[e.get('c', 'linhls')], xx, yy, h, f, 'shout' if fire else 'determined', 'kneel' if sl == 0 else 'stand', 0, ts, [(1.0, -.42, 'gun', -6)] if sl == 0 else [(.8, -.1, 'gun', -60)])
                o.append(g)
                if sl == 0 and tips:
                    tx, ty = tips[0]
                    o.append(X.muzzle(tx, ty, (ph_ - .45) / .25, f, h / 300))
                    for back in range(3):   # khoi cua cac loat truoc con lo lung
                        tf = lt - ((kq - back) * per + .45 * per)
                        if 0 <= tf < 2.4: o.append(X.smoke(tx + f * 30, ty, tf / 2.4, h / 300, seed=m * 7 + (kq - back)))
        return ''.join(o)
    if k == 'ambush':   # phuc binh tran xuong suon nui (x0,y0) -> (x1,y1)
        o = []; n = e.get('n', 10)
        for j in range(n):
            q = max(0.0, min(1.0, (lt - j * e.get('stg', .12)) / e.get('dur', 1.4)))
            if lt - j * e.get('stg', .12) < 0: continue
            jx, jy = (j % 4) * 50, (j % 3) * 40
            x = e['x0'] + jx + (e['x1'] - e['x0']) * q - cam * e.get('kk', .8); y = e['y0'] + jy + (e['y1'] - e['y0']) * q
            o.append(X.mini(x, y, e.get('s', 1.2) * (.8 + .4 * q), e.get('col', '#5a6a44'), e.get('helm', '#2a211b'), 1 if e['x1'] > e['x0'] else -1, (ts * 2.4 + j * .3) % 1, True, True, '#d9a070'))
        return ''.join(o)
    if k == 'rain':   # mua giong: vet xien
        r = random.Random(7); o = []
        for i in range(e.get('n', 90)):
            x0 = r.uniform(-200, 1200); sp = r.uniform(900, 1400); y = (r.uniform(0, 1920) + ts * sp) % 1920
            x = x0 + (y / 1920) * 160 - cam * .3
            o.append(f'<path d="M{_f(x)},{_f(y)} l-18,60" stroke="#dfe6ea" stroke-width="3" opacity="{e.get("op", .55)}"/>')
        return ''.join(o)
    if k == 'lightning':   # chop: loe trang + tia set o cac moc 'at_list'
        o = []
        for i, a in enumerate(e.get('times', [0])):
            d = ts - sent_t(M, sh, a)
            if 0 <= d < .35:
                q = 1 - d / .35; r = random.Random(i * 13); x = e.get('x', 700) + r.uniform(-200, 200); y = 280; pts = [(x, y)]
                for _ in range(7): x += r.uniform(-60, 60); y += r.uniform(60, 110); pts.append((x, y))
                o.append(f'<rect width="{W}" height="{H}" fill="#fff" opacity="{.55 * q:.2f}"/>'
                         f'<polyline points="{" ".join(f"{_f(a_)},{_f(b_)}" for a_, b_ in pts)}" fill="none" stroke="#fffbe0" stroke-width="10" opacity="{q:.2f}"/>')
        return ''.join(o)
    if k == 'phone_big':   # can dien thoai het pin, pin do nhap nhay
        x, y, sc = e.get('x', 540), e.get('y', 860), ease(lt / .35)
        bl = 1.0 if int(ts * 3) % 2 == 0 else .25
        return (f'<g transform="translate({x} {y}) scale({sc:.2f}) rotate(-8)"><rect x="-120" y="-220" width="240" height="440" rx="34" fill="#1a1a20" stroke="{INK}" stroke-width="8"/>'
                f'<rect x="-104" y="-196" width="208" height="380" rx="14" fill="#262a32"/>'
                f'<rect x="-46" y="-20" width="80" height="40" rx="6" fill="none" stroke="#c4281f" stroke-width="6" opacity="{bl:.2f}"/><rect x="34" y="-8" width="10" height="16" fill="#c4281f" opacity="{bl:.2f}"/>'
                f'<rect x="-40" y="-14" width="10" height="28" fill="#c4281f" opacity="{bl:.2f}"/><text x="0" y="80" font-family="{F}" font-weight="800" font-size="36" fill="#c4281f" text-anchor="middle" opacity="{bl:.2f}">{e.get("pct", "0%")}</text>'
                + (f'<text x="0" y="-130" font-family="{F}" font-weight="800" font-size="30" fill="#e8e4da" text-anchor="middle">{M.esc(e["top"])}</text>' if e.get('top') else '') + '</g>')
    if k == 'fallen_flag':   # co giac gay do ben mom da (thay cho canh tu tran – khong mau)
        x, y, q = e.get('x', 560) - cam, e.get('y', 1450), ease(lt / .8); a = -88 + 50 * q
        tx, ty = x + math.cos(math.radians(a)) * 260, y + math.sin(math.radians(a)) * 260
        return (f'<path d="M{_f(x)},{_f(y)} L{_f(tx)},{_f(ty)}" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><path d="M{_f(x)},{_f(y)} L{_f(tx)},{_f(ty)}" stroke="#8a5e34" stroke-width="7" stroke-linecap="round"/>'
                f'<g transform="rotate({_f(a + 90)} {_f(tx)} {_f(ty)})"><path d="M{_f(tx)},{_f(ty)} l110,10 l-14,70 l-96,-8Z" fill="{e.get("col", "#d9a52a")}" stroke="{INK}" stroke-width="4"/></g>')
    if k == 'army': return X.army(ts, cam, e.get('kk', .4), e.get('y', 1048), e.get('rows', 3), e.get('n', 26), ease(lt / e.get('sweep', 1.6)) if e.get('at') else 1.0, e.get('col', '#4a4a52'), e.get('helm', '#3a3a42'), e.get('ban', '#3a3a42'), e.get('s', .34), e.get('gap', 46))
    if k == 'runners':
        return X.runners(lt, cam * e.get('kk', 1.0), e['x0'], e['x1'], e['y'], e.get('n', 5), e.get('s', .8), e.get('dur', 3.0), e.get('col', '#4a4a52'), e.get('helm', '#3a3a42'),
                         skin=e.get('skin', '#e0b08a'), spear=e.get('spear', True), run=e.get('run', True))
    if k == 'so_linh': return X.so_linh(ease(lt / .7), e.get('x', 540), e.get('y', 560), e.get('hl', True), title=e.get('title', 'SỔ LÍNH'))
    if k == 'net_cast': return X.net_cast(e.get('x', 600) - cam * .5, e.get('y', 1080), e.get('s', 1.0), ts, ease(((lt % 3.0) / 1.2)))
    if k == 'crowns':   # mu mien roi tren nen, hien theo cau: items [(x, y, tilt, at)]
        return ''.join(X.crown(x - cam, y, e.get('s', 1.0), tl) for x, y, tl, a in e['items'] if ts >= sent_t(M, sh, a))
    if k == 'strings':   # day roi: tu tay nguoi giat (x0,y0) toi cac diem
        q = ease(lt / .6); x0, y0 = e['x0'] - cam, e['y0']
        return ''.join(f'<path d="M{_f(x0)},{_f(y0)} L{_f(x0 + (x - cam - x0) * q)},{_f(y0 + (y - y0) * q)}" stroke="#efe1b8" stroke-width="4"/>' + (f'<circle cx="{_f(x - cam)}" cy="{_f(y)}" r="6" fill="#2a211b"/>' if q > .95 else '') for x, y in e['pts'])
    if k == 'tablets':   # bai vi ten nguoi da mat: items [(x, y, ten, at)]
        return ''.join(X.tablet(x - cam * .6, y, nm, ease((ts - sent_t(M, sh, a)) / .5)) for x, y, nm, a in e['items'] if ts >= sent_t(M, sh, a))
    if k == 'books':   # sach su: items [(x, y, 'ten|dong 2', so, mau, at)]
        return ''.join(X.book(x, y, ti, nu, ease((ts - sent_t(M, sh, a)) / .4), col) for x, y, ti, nu, col, a in e['items'] if ts >= sent_t(M, sh, a))
    if k == 'exam': return X.exam_hall(ts, cam, e.get('y', 1280), e.get('n', 5), e.get('s', 1.0))
    if k == 'kneelers':   # hang quan quy lay (co the buoc day co): nhan vat ls nho, pose kneel
        o = []
        for j in range(e.get('n', 6)):
            x = e.get('x0', 100) + j * e.get('gap', 150) - cam * e.get('kk', .9); y = e.get('y', 1250) + (j % 2) * e.get('dy', 30)
            ch = dict(L.CHARS[e.get('c', 'quan_le')]); ch['rope'] = e.get('rope', False)
            g, _, _ = L.figure(ch, x, y, e.get('h', 200), e.get('face', 1), e.get('expr', 'sad'), 'kneel', 0, ts, None, lean=e.get('lean', 0))
            o.append(g)
        return ''.join(o)
    if k == 'crowd':   # 01/12 TMDV: dam dong dan lang dung lop sau (nhan vat ls nho, xen ke cs), tay gio len o 'shout'
        o = []; cs = e.get('cs', ['danlang', 'danlang_nu']); r = random.Random(e.get('seed', 7))
        for j in range(e.get('n', 7)):
            x = e.get('x0', 60) + j * e.get('gap', 150) + r.uniform(-20, 20) - cam * e.get('kk', .8); y = e.get('y', 1240) + (j % 2) * e.get('dy', 24)
            ch = dict(L.CHARS[cs[j % len(cs)]]); ex = e.get('expr', 'angry')
            hands = [(1.0, -.9)] if ex in ('shout', 'angry') and j % 2 == 0 else None
            g, _, _ = L.figure(ch, x, y, e.get('h', 230), e.get('face', 1), ex, 'stand', (ts + j * .3) % 1, ts, hands)
            o.append(g)
        return ''.join(o)
    if k == 'but_dam':   # 02/12 TMDV: to giay but dam (net but long tuong trung + giai nghia quoc ngu)
        return X.but_dam(e.get('x', 540) - cam * e.get('kk', 0), e.get('y', 700), min(1.0, lt / e.get('per', 1.4)), e['rows'], w=e.get('w', 640), seed=e.get('seed', 3))
    if k == 'so_cot':   # 02/12 TMDV: so ke cot cua Khai
        return X.so_cot(e.get('x', 540), e.get('y', 700), min(1.0, lt / e.get('per', 1.6)), e['head'], e['rows'], e.get('hl'), w=e.get('w', 720), title=e.get('title', ''))
    if k == 'hai_dau':   # 02/12 TMDV: hai cai dau dong thoc to nho khac nhau
        return X.hai_dau(e.get('x', 540) - cam * .5, e.get('y', 1250), min(1.0, lt / e.get('per', 1.5)), ts, labels=tuple(e.get('labels', ('ĐẤU CHÙA', 'ĐẤU HÀO TRƯỞNG'))), k2=e.get('k2', .88))
    if k == 'mound': return X.mound(cam, .7, e.get('y', 1262), min(1.0, ts / max(1.0, dk * .9)))
    if k == 'porters': return X.porters(ts, cam * .7, e.get('y', 1250), e.get('n', 4), e.get('s', .75))
    if k == 'stake_tiers': return X.stake_tiers(lt / e.get('per', .9), cam, y=e.get('y', 1640))
    if k == 'ruler': return X.ruler(ease(lt / .8), e.get('x', 560) - cam * .45)
    if k == 'letter': return X.letter(e['x'] - cam, e['y'], ease(lt / .6), t=e.get('t', 'HÒA'))
    if k == 'sick':
        r = random.Random(3)
        return ''.join(X.mini(e.get('x', 120) + i * 230 - cam * .8 + r.uniform(-20, 20), e.get('y', 1300) + (i % 2) * 60, 2.0, lie=True) for i in range(e.get('n', 6)))
    if k == 'inset_tl':   # o tron goc: 'sau lung la Thang Long'
        q = ease(lt / .5)
        return (f'<g opacity="{q:.2f}"><circle cx="{e.get("x", 790)}" cy="{e.get("y", 640)}" r="150" fill="#efe1b8" stroke="#2a211b" stroke-width="6"/>'
                f'<clipPath id="tl"><circle cx="{e.get("x", 790)}" cy="{e.get("y", 640)}" r="146"/></clipPath><g clip-path="url(#tl)">'
                f'<rect x="{e.get("x", 790) - 150}" y="{e.get("y", 640) + 40}" width="300" height="120" fill="#a8b878"/>{X.thang_long(e.get("x", 790), e.get("y", 640) + 50, .6)}</g>'
                f'<rect x="{e.get("x", 790) - 130}" y="{e.get("y", 640) + 130}" width="260" height="52" rx="12" fill="#8F3029" stroke="#2a211b" stroke-width="4"/>'
                f'<text x="{e.get("x", 790)}" y="{e.get("y", 640) + 168}" font-family="{F}" font-weight="800" font-size="32" fill="#fff" text-anchor="middle">THĂNG LONG</text></g>')
    if k == 'cay':   # BAN cay ruong: trau + cay + nguoi giu cay, di cung nhau
        q = ease(ts / max(1.0, dk * e.get('mv', .9))); bx = e['x'] + (e['to'] - e['x']) * q - cam; f = e.get('face', 1); y = e.get('y', 1340)
        o.append(X.furrows(-100, bx - f * 260, y + 4, 0))
        bsvg, hitch = X.buffalo(bx, y, e.get('s', 1.0), ts, f)
        px = bx - f * 300 * e.get('s', 1.0)
        g, top, tips = L.figure(L.CHARS[e.get('c', 'ban_ly')], px, y + 6, e.get('h', 360), f, e.get('expr', 'happy'), 'walk', (ts * .9) % 1, ts, [(1.0, .15)])
        hx, hy = tips[0] if tips else (px + f * 60, y - 180)
        o.append(g); o.append(X.plough(hitch[0], hitch[1], hx, hy, y, e.get('s', 1.0))); o.append(bsvg)
        if e.get('tag', True): o.append(R.plaque(M.esc(L.CHARS[e.get('c', 'ban_ly')]['tag']), top[0], top[1] - 6, 22))
        return ''.join(o)
    if k == 'stone':   # da may ban bay tu bo bac sang, roi xuong bo nam
        per = e.get('per', 2.2)
        for j in range(e.get('n', 2)):
            q = ((ts + j * per / 2) % per) / per
            x0, y0, x1, y1 = e.get('x0', 160) - cam * .4, e.get('y0', 1040), e.get('x1', 720) - cam, e.get('y1', 1290)
            if q < .7:
                p = q / .7; x = x0 + (x1 - x0) * p; y = y0 + (y1 - y0) * p - math.sin(p * math.pi) * 420; r = 10 + 16 * p
                o.append(f'<circle cx="{_f(x)}" cy="{_f(y)}" r="{_f(r)}" fill="#8a7a6a" stroke="{INK}" stroke-width="3"/>'
                         f'<path d="M{_f(x - 30 * p)},{_f(y + 10)} l{_f(-40)},{_f(14)}" stroke="#d8cdb4" stroke-width="6" stroke-linecap="round" opacity=".6"/>')
            else:
                p = (q - .7) / .3
                for a in range(8):
                    ang = a * math.pi / 4; d = 20 + 90 * p
                    o.append(f'<circle cx="{_f(x1 + math.cos(ang) * d)}" cy="{_f(y1 - abs(math.sin(ang)) * d * .7)}" r="{_f(16 * (1 - p) + 4)}" fill="#c9b89a" stroke="{INK}" stroke-width="2" opacity="{1 - p:.2f}"/>')
    elif k in ('bridge', 'broken'):   # cau phao bac qua song (song_nhu_nguyet: nuoc y 1080-1230)
        xb = e.get('x', 560) - cam * .5; brk = k == 'broken'
        nseg = 7 if not e.get('build') else max(1, min(7, int(1 + lt / e.get('per', .45))))
        for j in range(nseg):
            q = j / 6; y = 1090 + q * 140; w = 50 + 40 * q; dx = (q - .5) * 30
            if brk and 2 <= j <= 4:
                dx += (j - 3) * 60 + math.sin(ts * 2 + j) * 8; rot = (j - 3) * 18
            else: rot = 0
            o.append(f'<g transform="rotate({rot} {_f(xb + dx)} {_f(y)})"><ellipse cx="{_f(xb + dx)}" cy="{_f(y)}" rx="{_f(w)}" ry="{_f(9 + 5 * q)}" fill="#6a4a2a" stroke="{INK}" stroke-width="2.5"/>'
                     f'<rect x="{_f(xb + dx - w * .7)}" y="{_f(y - 6 - 3 * q)}" width="{_f(w * 1.4)}" height="{_f(7 + 3 * q)}" fill="#c4a060" stroke="{INK}" stroke-width="2"/></g>')
        if not brk and nseg == 7:
            for m in range(e.get('men', 4)):
                q = ((ts * .12 + m / e.get('men', 4)) % 1)
                g, _, _ = L.figure(L.CHARS['linhtong'], xb + (q - .5) * 30, 1088 + q * 140, 70 + 70 * q, 1, 'determined', 'walk', (ts + m * .3) % 1, ts, [(.9, .35, 'spear', -80)])
                o.append(g)
    elif k == 'raft':   # be cho quan Tong sang song
        for j in range(e.get('n', 2)):
            q = min(1.0, max(0.0, (ts - j * 1.2) / max(1.0, dk * .8)))
            x = e.get('x', 380) + j * 300 - cam * .5 + math.sin(ts + j) * 6; y = 1095 + q * 110; s_ = .7 + .5 * q
            o.append(f'<rect x="{_f(x - 70 * s_)}" y="{_f(y - 8 * s_)}" width="{_f(140 * s_)}" height="{_f(16 * s_)}" fill="#a07a4a" stroke="{INK}" stroke-width="2.5"/>')
            for m in range(3):
                g, _, _ = L.figure(L.CHARS['linhtong'], x + (m - 1) * 36 * s_, y - 4 * s_, 80 * s_, 1, 'fear' if q > .7 else 'determined', 'stand', 0, ts, None)
                o.append(g)
    elif k == 'fleet':   # doan thuyen chien
        for j in range(e.get('n', 5)):
            x = (e.get('x', -100) + j * 230 + ts * e.get('v', 40) - cam * .5) % 1500 - 200; y = e.get('y', 1150) + (j % 2) * 40; s_ = e.get('s', 1.0)
            o.append(C.boat_small(x, y, s_ * 1.3))
            o.append(C.flag(x + 10, y - 10, 70 * s_, ts, e.get('col', '#8F3029'), j))
    elif k == 'fire':
        for j, (x, y) in enumerate(e.get('pos', [(300, 1190), (700, 1210)])):
            x -= cam * .7
            for m in range(3):
                fl = 30 + 20 * math.sin(ts * 9 + j + m * 2)
                o.append(f'<path d="M{_f(x - 30 + m * 30)},{_f(y)} q{_f(-20)},{_f(-fl)} {_f(10)},{_f(-fl * 2.2)} q{_f(25)},{_f(fl)} {_f(10)},{_f(fl * 2.2)}Z" fill="{["#e2582a", "#f2a23a", "#e2582a"][m]}" stroke="{INK}" stroke-width="2"/>')
            for m in range(2):
                ph = (ts * .5 + m * .5 + j * .2) % 1
                o.append(f'<circle cx="{_f(x + 20 * math.sin(ph * 4))}" cy="{_f(y - 120 - ph * 260)}" r="{_f(30 + 40 * ph)}" fill="#5a5048" opacity="{.5 * (1 - ph):.2f}"/>')
    elif k == 'arrows':
        for j in range(e.get('n', 10)):
            q = ((ts * .8 + j * .13) % 1); x0 = e.get('x0', 900) - cam * .5; x1 = e.get('x1', 200) - cam
            x = x0 + (x1 - x0) * q + (j % 4) * 40; y = 1050 + j % 3 * 30 - math.sin(q * math.pi) * 300 + q * 200
            a = math.degrees(math.atan2(-math.cos(q * math.pi) * 300 + 200, x1 - x0))
            o.append(f'<g transform="translate({_f(x)} {_f(y)}) rotate({_f(a)})"><path d="M-34,0 L30,0" stroke="{INK}" stroke-width="4"/><path d="M30,0 l-12,-6 l0,12Z" fill="{INK}"/></g>')
    elif k == 'poem':   # cuon giay bai tho hien tren khong (chu quoc ngu, khong chu Han)
        q = ease((ts - sent_t(M, sh, e.get('at', 0))) / .8)
        if q > 0:
            lines = e['lines']; y0 = e.get('y', 560); hh = 70 * len(lines) + 60
            o.append(f'<g opacity="{q:.2f}"><rect x="150" y="{y0}" width="780" height="{_f(hh * q)}" rx="12" fill="#efe1b8" stroke="{INK}" stroke-width="4"/>'
                     f'<rect x="136" y="{y0 - 14}" width="808" height="24" rx="12" fill="#8F3029" stroke="{INK}" stroke-width="3"/>'
                     f'<rect x="136" y="{_f(y0 + hh * q - 10)}" width="808" height="24" rx="12" fill="#8F3029" stroke="{INK}" stroke-width="3"/>')
            if q > .8:
                for i, ln in enumerate(lines):
                    o.append(f'<text x="540" y="{y0 + 80 + i * 70}" font-family="{F}" font-weight="800" font-size="46" fill="#5a1a14" text-anchor="middle">{M.esc(ln)}</text>')
            o.append('</g>')
    elif k == 'map_arrow':
        for a in e['arrows']:
            x0, y0, x1, y1, col, at = a
            q = ease((ts - sent_t(M, sh, at)) / 1.2)
            if q <= 0: continue
            mx, my = (x0 + x1) / 2 + (y1 - y0) * .15, (y0 + y1) / 2 - (x1 - x0) * .15
            xe, ye = (1 - q) ** 2 * x0 + 2 * (1 - q) * q * mx + q * q * x1, (1 - q) ** 2 * y0 + 2 * (1 - q) * q * my + q * q * y1
            o.append(f'<path d="M{x0},{y0} Q{_f(x0 + (mx - x0) * q)},{_f(y0 + (my - y0) * q)} {_f(xe)},{_f(ye)}" stroke="{INK}" stroke-width="22" fill="none" stroke-linecap="round"/>'
                     f'<path d="M{x0},{y0} Q{_f(x0 + (mx - x0) * q)},{_f(y0 + (my - y0) * q)} {_f(xe)},{_f(ye)}" stroke="{col}" stroke-width="14" fill="none" stroke-linecap="round"/>')
            if q > .95:
                ang = math.atan2(y1 - my, x1 - mx)
                p1 = (x1 - 40 * math.cos(ang - .5), y1 - 40 * math.sin(ang - .5)); p2 = (x1 - 40 * math.cos(ang + .5), y1 - 40 * math.sin(ang + .5))
                o.append(f'<path d="M{_f(p1[0])},{_f(p1[1])} L{x1},{y1} L{_f(p2[0])},{_f(p2[1])}Z" fill="{col}" stroke="{INK}" stroke-width="4"/>')
    elif k == 'dust':
        r = random.Random(int(ts * 6))
        for _ in range(6):
            x = e.get('x', 540) - cam + r.uniform(-90, 90); y = e.get('y', 1300) + r.uniform(-10, 10)
            o.append(f'<circle cx="{_f(x)}" cy="{_f(y)}" r="{_f(r.uniform(6, 16))}" fill="#c9b89a" opacity=".6"/>')
    return ''.join(o)


# ---------------- nhan vat ----------------
def cast_svg(M, sh, ts, dk, cam, front=False):
    o, tags = [], []
    for c in sh.get('cast', []):
        if bool(c.get('front')) != front: continue
        t_in = sent_t(M, sh, c.get('at', 0))
        if ts < t_in: continue
        if 'until' in c and ts >= sent_t(M, sh, c['until']): continue
        a_in = min(1.0, (ts - t_in) / .25) if c.get('at') else 1.0
        x = c['x']; pose = c.get('pose', 'stand'); face = c.get('face', 1)
        if 'to' in c:
            t0 = sent_t(M, sh, c.get('mv_at', 0)); mv = c.get('mv', .6) * dk
            q = max(0.0, min(1.0, (ts - t0) / max(.5, mv)))
            x = c['x'] + (c['to'] - c['x']) * q
            if 0 < q < 1: pose = 'run' if c.get('run') else 'walk'
            face = c.get('face', 1 if c['to'] >= c['x'] else -1)
        expr = c.get('expr', 'neutral')
        for i, ex in c.get('ex', []):
            if ts >= sent_t(M, sh, i): expr = ex
        hands = [tuple(h) for h in c['hands']] if c.get('hands') and pose not in ('walk', 'run') else None
        if c.get('hands_walk'): hands = [tuple(h) for h in c['hands']]
        ch = L.CHARS[c['c']]
        g, top, _ = L.figure(ch, x - cam, c.get('y', 1300), c.get('h', 400), face, expr, pose, (ts * c.get('spd', 1.0) + c.get('ph', 0)) % 1, ts, hands)
        if a_in < 1: g = f'<g opacity="{a_in:.2f}">{g}</g>'
        o.append(g)
        if c.get('tag', True) and ch.get('tag') and c.get('h', 400) >= 200:
            tags.append(R.plaque(M.esc(ch['tag']), top[0], top[1] - 6, max(22, c.get('h', 400) * .05)))
    return ''.join(o), tags


def card_svg(M, sh, ts):
    o = []
    for cd in sh.get('cards', []):
        t0 = sent_t(M, sh, cd.get('at', 0))
        if ts < t0: continue
        if 'until' in cd and ts >= sent_t(M, sh, cd['until']): continue
        q = min(1.0, (ts - t0) / .18); sc = 1.18 - .18 * q
        t = M.esc(cd['t']); fs = cd.get('fs', 46)
        while fs * .7 * len(t) + 60 > 860 and fs > 28: fs -= 2
        bw = fs * .7 * len(t) + 60; y = cd.get('y', 640)
        o.append(f'<g transform="translate(540 {y}) scale({_f(sc)}) translate(-540 {-y})" opacity="{q:.2f}">'
                 f'<rect x="{_f(540 - bw / 2)}" y="{_f(y - fs * .9)}" width="{_f(bw)}" height="{_f(fs * 1.55)}" rx="16" fill="{cd.get("col", "#8F3029")}" stroke="{INK}" stroke-width="5"/>'
                 f'<text x="540" y="{_f(y + fs * .3)}" font-family="{F}" font-weight="800" font-size="{fs}" fill="{cd.get("tc", "#fff")}" text-anchor="middle">{t}</text></g>')
    return ''.join(o)


def world(M, sh, ts, dk):
    global M_
    M_ = M; sh['_dk'] = dk
    v, tc, dc, j = _cut(sh, ts, dk)
    v['_dk'] = dk
    w, tg = _world(M, v, ts, dk, tc, dc)
    if j > 0 and tc < .1: w += f'<rect width="{W}" height="{H}" fill="#fff" opacity="{.5 * (1 - tc / .1):.2f}"/>'   # nhay khung nhe khi cat
    sk = v.get('shake', 0)
    if sk:
        r = random.Random(int(ts * 15)); a = sk * max(0.0, 1 - tc / max(.3, dc))
        w = f'<g transform="translate({r.uniform(-a, a):.1f} {r.uniform(-a, a):.1f})">{w}</g>'
    return w, tg


def _world(M, sh, ts, dk, tc, dc):
    """ts = gio trong canh (cho at/until), tc/dc = gio va do dai trong khung cat (cho may quay)."""
    c0, c1 = sh.get('cam', [0, 0]); cam = c0 + (c1 - c0) * ease(tc / max(dc, .1))
    back, front = C.bg(sh.get('bg', 'song_nhu_nguyet'), cam, ts, sh.get('tone', 'ngay'))
    fxb = ''.join(fx_svg(M, sh, e, ts, dk, cam) for e in sh.get('fx', []) if not e.get('front'))
    fxf = ''.join(fx_svg(M, sh, e, ts, dk, cam) for e in sh.get('fx', []) if e.get('front'))
    cs, tags = cast_svg(M, sh, ts, dk, cam)
    csf, tags2 = cast_svg(M, sh, ts, dk, cam, front=True)
    w = back + fxb + cs + csf + fxf + front
    z0, z1 = sh.get('zoom', [1.0, 1.06]); z = z0 + (z1 - z0) * ease(tc / max(dc, .1))
    zy = sh.get('zy', 1250)
    if M.G['sp'].get('feet_lock') and sh.get('cast'): zy = M.G['sp']['feet_lock']   # 01/12: zoom quanh muc chan -> nhan vat khong bi day xuong phu de
    if abs(z - 1) > 1e-3: w = f'<g transform="translate(540 {zy}) scale({z:.4f}) translate(-540 {-zy})">{w}</g>'
    if abs(z - 1) > 1e-3 and tags + tags2:   # bang ten di theo zoom
        tg = f'<g transform="translate(540 {zy}) scale({z:.4f}) translate(-540 {-zy})">{"".join(tags + tags2)}</g>'
    else: tg = ''.join(tags + tags2)
    return w, tg


def sub_ls(M, txt, cur, tv):
    g = M.sub_svg(txt, cur, tv)
    g = re.sub(r'<rect [^>]*opacity="\.62"/>', '', g, count=1).replace('stroke-width="5" paint-order', 'stroke-width="8" paint-order').replace('fill-opacity=".45"', 'fill-opacity="1"')
    if M.G['sp'].get('bw'): g = g.replace(M.YEL, '#ffffff').replace('#ffd400', '#ffffff')   # 01/12: phu de chu trang vien den, khong to vang
    return f'<g transform="translate(0 {SUB_BOT - (M.SAFE[3] - 12)})">{g}</g>'


FIC_DY = 50   # nhan canh / hook ha xuong duoi nhan 'TRUYEN HU CAU' (y 414-452)


def bw(g):
    """01/12 chu: nen chu / bang chu dang DEN TRANG (bo do sam, vang, nau go) – chi ap cho lop chu, khong dong vao hinh ve."""
    for a, b in (('#46100e', '#ffffff'), ('#781f16', '#ffffff'), ('fill="#ffd400"', 'fill="#111"'), ('stroke="#ffd400"', 'stroke="#111"'),
                 ('fill="#140808" opacity=".92"', 'fill="#ffffff" opacity=".96"'), ('fill="#111" opacity=".85"', 'fill="#ffffff" opacity=".95" stroke="#111" stroke-width="4"'),
                 ('fill="#7a4a24"', 'fill="#ffffff"'), ('fill="#f6e3b0"', 'fill="#111"'), ('stroke="#C5A059" stroke-width="2"', 'stroke="#111" stroke-width="2"')):
        g = g.replace(a, b)
    g = re.sub(r'(<text[^>]*?)fill="#111"([^>]*?)stroke="#111"', r'\1fill="#111"\2stroke="#fff"', g)
    return g


def frame_svg(fi, M):
    G = M.G; sp, st, ends, D, LEAD, TAIL, subs = G['sp'], G['st'], G['ends'], G['D'], G['LEAD'], G['TAIL'], G['subs']
    tt = fi / M.FPS; tv = tt - LEAD; n = len(sp['shots'])
    k = max(i for i in range(n) if st[i] <= max(0.0, tv)); sh = sp['shots'][k]; ts = max(0.0, tv - st[k]); dk = ends[k] - st[k]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
    w, tg = world(M, sh, ts, dk); o.append(w)
    if k > 0 and ts < .3 and sp['shots'][k - 1].get('bg') != sh.get('bg'):   # lat trang giay khi doi boi canh
        if sp.get('fic'): o.append(tg); tg = ''   # 01/12: bang ten nam duoi lop giay lat, khong lo lung
        o.append(f'<rect width="{W}" height="{H}" fill="{L.PAPER}" opacity="{1 - ts / .3:.2f}"/>')
    hooking = bool(sp.get('hook_text')) and k == 0
    B = bw if sp.get('bw') else (lambda g: g)
    tail = tt >= D - TAIL - .05
    shv = _cut(sh, ts, dk)[0]; shv['_dk'] = dk   # 01/12: the chu / nhan theo khung cat
    if sp.get('bw'):
        for cd in shv.get('cards', []): cd['col'] = '#ffffff'; cd['tc'] = '#111'
    card_on = any(sent_t(M, shv, cd.get('at', 0)) <= ts and not ('until' in cd and ts >= sent_t(M, shv, cd['until'])) for cd in shv.get('cards', []))
    if not tail and not (card_on and sp.get('fic')): o.append(B(tg))   # 01/12: co the chu thi an bang ten (khong de nhau)
    if not tail: o.append(card_svg(M, shv, ts))
    o.append(B(M.header_svg(sp)))
    if sp.get('fic'):   # 01/12 CSK xuyen khong: nhan hu cau co dinh duoi bang tieu de
        fw = len(sp['fic']) * 15 + 40
        fb, ft = ('#ffffff', '#111') if sp.get('bw') else ('#111', '#f2e6c8')
        o.append(f'<rect x="{540 - fw / 2:.0f}" y="414" width="{fw:.0f}" height="38" rx="10" fill="{fb}" opacity=".9" stroke="#111" stroke-width="{2 if sp.get("bw") else 0}"/>'
                 f'<text x="540" y="441" font-family="{F}" font-weight="700" font-size="24" fill="{ft}" text-anchor="middle">{M.esc(sp["fic"])}</text>')
    if hooking:   # bia ngay khung 0, giu suot canh 1 (chu chot 29/11)
        hk = B(M.hook_svg(sp['hook_text'], 1.0 if ts < dk - .3 else max(0.0, (dk - ts) / .3)))
        o.append(f'<g transform="translate(0 {FIC_DY})">{hk}</g>' if sp.get('fic') else hk)   # 01/12: chua cho nhan hu cau, khong de chu
    elif shv.get('label') and not tail and not (card_on and sp.get('fic')):   # nhan doi trong khung cat thi tinh gio tu luc cat; co the chu thi nhuong cho the
        lt_ = ts if shv.get('label') == sh.get('label') else _cut(sh, ts, dk)[1]
        if lt_ < 2.6:
            lb = B(M.label_svg(shv['label'], lt_))
            o.append(f'<g transform="translate(0 {FIC_DY})">{lb}</g>' if sp.get('fic') else lb)
    cur = next((s for s in subs if s[0] - .05 <= tv < s[1] + .1), None)
    if cur and tt < D - TAIL: o.append(sub_ls(M, cur[2], cur, tv))
    if tt >= D - TAIL: o.append(M.end_svg(sp, ease((tt - (D - TAIL)) / .35)))
    o.append('</svg>')
    g = ''.join(o)
    if sp.get('font'):   # 01/12 chu: doi font toan bo chu (vd 'Bitter' cho CSK xuyen khong)
        g = re.sub(r'font-family="[^"]*"', f'font-family="{sp["font"]}"', g)
    return g
