"""LIÊN THIÊN 2.5D (chủ chọn 21/12/2026): nền 3D dựng bằng Blender (lt/b3d), nhân vật CHIBI 2D GIỮ NGUYÊN (vv_chibi) đặt lên
đúng chỗ đứng trong cảnh theo máy quay 3D (lt/b3d/cam3d.py) – đi xa thì nhỏ, đi gần thì to, máy lia/đẩy thì nhân vật trôi theo nền.
Lớp này vẽ NỀN TRONG SUỐT (chibi + phụ đề + nhãn); ksc_svg.render_png đặt lên khung nền B3D_DIR/f_xxxxx.jpg.
Spec: như kiểu 'vv' + b3d=dict(set='san_tran', ...), format 'vertical' | 'landscape'.
Cảnh: c3=dict(p0, t0, p1, t1, l0, l1) (máy quay), b3=dict(bep='ba_hon'|'dap'|'xong'|'khoi', khoi_nhieu),
      cast=[dict(c, w=[x, y], wto=[x2, y2], mv, mv_at, run, s, face, expr, ex, pose, px, act, tay, do, at, until, tag)].
"""
import math
import os
import sys

import vv_chibi as V
from lt_vv import esc, ease, back, sent_t, _f, F

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'b3d'))
import cam3d  # noqa: E402

FIG_H = 460.0    # chiều cao hình chibi (đơn vị vẽ, s=1)
HUMAN = 1.52     # mét – người lớn chibi ở s=1.05


def world_pos(M, sh, c, ts, dk):
    x, y = c['w']; moving = False; step = 0.0; dirx = 0.0
    if 'wto' in c:
        t0 = sent_t(M, sh, c.get('mv_at', 0)); mv = c.get('mv', .5) * dk
        q = max(0.0, min(1.0, (ts - t0) / max(.4, mv)))
        qq = q if c.get('run') else ease(q)
        x2, y2 = c['wto']; x, y = x + (x2 - x) * qq, y + (y2 - y) * qq
        moving = 0 < q < 1; dirx = x2 - c['w'][0]
        if moving: step = (ts * (3.2 if c.get('run') else 1.8)) % 1
    return x, y, moving, step, dirx


def sp_b3d_den(sh):
    b3 = sh.get('b3') or {}
    if not b3.get('den'): return None
    return b3['den'] if isinstance(b3['den'], (list, tuple)) else DEN_MAC_DINH


DEN_MAC_DINH = (-.1, 4.6, 1.55)   # bóng đèn treo trong xưởng (lang1945.xuong_ren(-.5, 4.2))


def chars(M, sh, ts, dk, spc, cam, W, H):
    items = []
    for j, c in enumerate(sh.get('cast', [])):
        t_in = sent_t(M, sh, c.get('at', 0))
        if ts < t_in: continue
        if 'until' in c and ts >= sent_t(M, sh, c['until']): continue
        cfg = dict(spc.get(c['c'], {})); cfg.update({k: c[k] for k in ('tay', 'do', 'dai') if k in c})
        x, y, moving, step, dirx = world_pos(M, sh, c, ts, dk)
        hgt = HUMAN * c.get('s', 1.05) / 1.05
        a = cam3d.project(cam, (x, y, 0), W, H); b = cam3d.project(cam, (x, y, hgt), W, H)
        if not a or not b: continue
        sx, sy, depth = a; sp = (a[1] - b[1]) / FIG_H
        if sp <= 0: continue
        face = c.get('face', 1)
        if moving and 'face' not in c:
            a2 = cam3d.project(cam, (x + .01 * (1 if dirx >= 0 else -1), y, 0), W, H)
            face = 1 if (a2 and a2[0] >= sx) else -1
        ph = c.get('ph', j * .37)
        expr = c.get('expr', 'normal'); pose = c.get('pose', 'dung')
        for i, ex in c.get('ex', []):
            if ts >= sent_t(M, sh, i): expr = ex
        for i, p in c.get('px', []):
            if ts >= sent_t(M, sh, i): pose = p
        for i, tv_ in c.get('tay_at', []):
            if ts >= sent_t(M, sh, i): cfg['tay'] = tv_
        blink = ((ts + ph * 3) % 3.1) < .12 and expr not in ('happy', 'sleepy', 'cry')
        bob = (abs(math.sin(step * 2 * math.pi)) * -10) if moving else 3 * math.sin(2 * math.pi * (.7 * ts + ph))
        dx = 0.0; nod = 0.0; look = c.get('look', 0.0); wave = 0.0
        for i, act in c.get('act', []):
            ta = ts - sent_t(M, sh, i)
            if ta < 0: continue
            if act == 'nhay' and ta < .45: bob -= 70 * math.sin(math.pi * ta / .45)
            if act == 'lac' and ta < 1.0: look = 12 * math.sin(ta * 22); dx += 4 * math.sin(ta * 22)
            if act == 'gat' and ta < 1.0: nod = 12 * abs(math.sin(ta * 9))
            if act == 'run': dx += 3 * math.sin(ts * 55)
            if act == 'vay': wave = ts * 1.6
            if act == 'dap' and ta < 6.0: nod = 10 * abs(math.sin(ta * 5)); bob += 6 * abs(math.sin(ta * 5))   # 21/12: cúi đắp/nhào đất nhịp đều
        pop = back((ts - t_in) / .28) if c.get('at') else 1.0
        g = V.figure(cfg, expr, blink, False, step, pose, ts + ph, nod, look, wave)
        o = [f'<ellipse cx="{_f(sx)}" cy="{_f(sy + 2 * sp)}" rx="{_f(78 * sp)}" ry="{_f(16 * sp)}" fill="#2a1c10" opacity=".28"/>',
             f'<g transform="translate({_f(sx + dx * sp)} {_f(sy + bob * sp)}) scale({_f(sp * face * pop)} {_f(sp * pop)})">{g}</g>']
        tag = ''
        if c.get('tag', True) and cfg.get('tag') and pop >= .99 and pose != 'nam':
            hy = {'ngoi': 92, 'quy': 70}.get(pose, 0)
            ty = sy + (hy - 515) * sp
            if ty > 30: tag = V.tag(esc(cfg['tag']), sx, ty, 1.0 if W > H else 1.15)
        items.append((depth, ''.join(o), tag))
    glow = ''
    den = sp_b3d_den(sh)
    if den:   # 21/12: bóng đèn sáng – quầng vàng 2D đặt đúng chỗ bóng đèn 3D (Workbench không phát sáng được)
        g = cam3d.project(cam, den, W, H)
        if g:
            R_ = (sh.get('b3') or {}).get('den_r', .9)   # 22/12: quầng nhỏ cho chấm sáng nhỏ (sợi thép đỏ)
            g2 = cam3d.project(cam, (den[0] + R_, den[1], den[2]), W, H)
            r = max(12.0, g2[0] - g[0]) if g2 else 60
            fl = 1 + .06 * math.sin(ts * 9)
            if (sh.get('b3') or {}).get('den_nhay'):   # 22/12 (tập 21): đèn chập chờn khi dây mây trượt
                fl *= max(.15, abs(math.sin(ts * 5.3) * math.sin(ts * 2.1 + 1.3)) ** .6)
            glow = (f'<defs><radialGradient id="gl"><stop offset="0" stop-color="#fffbe0" stop-opacity="1"/><stop offset=".25" stop-color="#ffe680" stop-opacity=".85"/>'
                    f'<stop offset="1" stop-color="#ffd040" stop-opacity="0"/></radialGradient></defs>'
                    f'<circle cx="{_f(g[0])}" cy="{_f(g[1])}" r="{_f(abs(r) * 1.6 * fl)}" fill="url(#gl)"/>'
                    f'<circle cx="{_f(g[0])}" cy="{_f(g[1])}" r="{_f(abs(r) * .16)}" fill="#fffef2"/>')
    b3_ = sh.get('b3') or {}
    if b3_.get('dens'):   # 24/12 (tập 24): nhiều đèn chai (xóm) – mỗi phần tử [x, y, z, r]; den_mo 1 = sáng yếu đỏ (máy phát quá tải)
        mo = b3_.get('den_mo')
        c0, c1, c2, op = ('#ffd0a0', '#ff9040', '#ff6020', .55) if mo else ('#fffbe0', '#ffe680', '#ffd040', 1.0)
        glow += (f'<defs><radialGradient id="gm"><stop offset="0" stop-color="{c0}" stop-opacity="{op}"/><stop offset=".25" stop-color="{c1}" stop-opacity="{op * .8:.2f}"/>'
                 f'<stop offset="1" stop-color="{c2}" stop-opacity="0"/></radialGradient></defs>')
        for d in b3_['dens']:
            g = cam3d.project(cam, d[:3], W, H)
            if not g: continue
            R_ = d[3] if len(d) > 3 else .5
            g2 = cam3d.project(cam, (d[0] + R_, d[1], d[2]), W, H)
            r = max(8.0, g2[0] - g[0]) if g2 else 30
            fl = 1 + .06 * math.sin(ts * 9 + d[0])
            if mo: fl *= .55 + .1 * math.sin(ts * 3 + d[0])
            glow += (f'<circle cx="{_f(g[0])}" cy="{_f(g[1])}" r="{_f(abs(r) * 1.6 * fl)}" fill="url(#gm)"/>'
                     f'<circle cx="{_f(g[0])}" cy="{_f(g[1])}" r="{_f(abs(r) * (.08 if mo else .16))}" fill="{c0}"/>')
    items.sort(key=lambda it: -it[0])   # xa vẽ trước
    return glow, ''.join(i[1] for i in items), ''.join(i[2] for i in items)


def fire_svg(cam, b3, ts, W, H):
    """28/12 (tập 33): lửa + khói 2D đặt theo toạ độ 3D (Workbench không phát sáng).
    b3.lua=[[x, y, z, rong, cao], ...] (chân ngọn lửa, mét), b3.khoi_den=[[x, y, z, co], ...] (khói xám bốc lên), b3.lua_nho 1 = lửa tàn."""
    o = []
    for i, d in enumerate(b3.get('khoi_den') or []):
        co = d[3] if len(d) > 3 else 1.0
        for k in range(6):
            q = ((ts * .22 + k / 6 + i * .37) % 1)
            pt = (d[0] + .5 * math.sin(k * 2.1 + i) + q * .9 * co, d[1], d[2] + q * 3.2 * co)
            g = cam3d.project(cam, pt, W, H); g2 = cam3d.project(cam, (pt[0] + (.4 + q * 1.1) * co, pt[1], pt[2]), W, H)
            if not g or not g2: continue
            r = abs(g2[0] - g[0]); op = (.5 if b3.get('dem') else .3) * (1 - q) * min(1, q * 6)
            o.append(f'<circle cx="{_f(g[0])}" cy="{_f(g[1])}" r="{_f(r)}" fill="#3a3634" opacity="{op:.2f}"/>')
    lua = b3.get('lua') or []
    if lua:
        nho = b3.get('lua_nho')
        o.append('<defs><radialGradient id="lg"><stop offset="0" stop-color="#ffd27a" stop-opacity=".75"/><stop offset=".45" stop-color="#ff7a20" stop-opacity=".35"/>'
                 '<stop offset="1" stop-color="#ff4000" stop-opacity="0"/></radialGradient>'
                 '<linearGradient id="lf" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#fff2a0"/><stop offset=".35" stop-color="#ffb020"/>'
                 '<stop offset=".75" stop-color="#ff5a10"/><stop offset="1" stop-color="#d02008" stop-opacity=".6"/></linearGradient></defs>')
        for i, d in enumerate(lua):
            x, y, z, rong, cao = d[:5]
            if nho: cao *= .35
            g = cam3d.project(cam, (x, y, z), W, H); g2 = cam3d.project(cam, (x + rong / 2, y, z), W, H); g3 = cam3d.project(cam, (x, y, z + cao), W, H)
            if not g or not g2 or not g3: continue
            hw = abs(g2[0] - g[0]); hh = abs(g[1] - g3[1])
            o.append(f'<ellipse cx="{_f(g[0])}" cy="{_f(g[1] - hh * .3)}" rx="{_f(hw * 2.6)}" ry="{_f(hh * 1.5)}" fill="url(#lg)"/>')
            n = 7
            for k in range(n):
                fx = g[0] - hw + 2 * hw * (k + .5) / n
                fl = .65 + .35 * abs(math.sin(ts * (6.3 + k * .9) + k * 1.7 + i))
                th = hh * fl * (1 - .55 * abs((k + .5) / n - .5) * 2)
                bw = hw * 2 / n * 1.5; sw = math.sin(ts * 4.1 + k * 2.3) * bw * .6
                o.append(f'<path d="M{_f(fx - bw)} {_f(g[1])} Q{_f(fx - bw * .6 + sw * .3)} {_f(g[1] - th * .55)} {_f(fx + sw)} {_f(g[1] - th)} '
                         f'Q{_f(fx + bw * .6 + sw * .3)} {_f(g[1] - th * .55)} {_f(fx + bw)} {_f(g[1])} Z" fill="url(#lf)" opacity=".92"/>')
            for k in range(5):   # tàn lửa bay
                q = (ts * .6 + k / 5 + i * .21) % 1
                ex = g[0] + math.sin(k * 3.7 + ts) * hw * 1.2; ey = g[1] - hh * (.6 + q * 1.4)
                o.append(f'<circle cx="{_f(ex)}" cy="{_f(ey)}" r="{_f(max(2.0, hw * .03))}" fill="#ffd060" opacity="{1 - q:.2f}"/>')
    return ''.join(o)


def sub_svg(M, txt, W, H):
    txt = esc(txt); land = W > H; fs = 46 if not land else 50
    mw = W * (.87 if not land else .7)
    lines = [l.replace(M.JN, ' ') for l in M.split_lines(txt, 32 if not land else 40)]
    while max(len(l) for l in lines) * fs * .53 > mw and fs > 32: fs -= 2
    if len(lines) > 2: lines = [l.replace(M.JN, ' ') for l in M.split_lines(txt, 44 if not land else 56)]; fs = min(fs, 38)
    lh = fs * 1.16; yc = H * .79 if not land else H - 92 - lh * (len(lines) - 1) / 2
    y0 = yc - lh * (len(lines) - 1) / 2 + fs * .34
    return ''.join(f'<text x="{W / 2}" y="{_f(y0 + i * lh)}" text-anchor="middle" font-family="{F}" font-weight="800" font-size="{fs}" fill="#fff" '
                   f'stroke="#10241d" stroke-width="{_f(fs * .2)}" stroke-linejoin="round" paint-order="stroke">{l}</text>' for i, l in enumerate(lines))


def frame(fi, M):
    G = M.G; sp, st, ends, D, LEAD, TAIL, subs = G['sp'], G['st'], G['ends'], G['D'], G['LEAD'], G['TAIL'], G['subs']
    W, H = M.W, M.H; land = W > H
    tt = fi / M.FPS; tv = tt - LEAD; n = len(sp['shots'])
    k = max(i for i in range(n) if st[i] <= max(0.0, tv)); sh = sp['shots'][k]
    ts = max(0.0, tv - st[k]); dk = ends[k] - st[k]
    tl = dict(st=st, ends=ends, LEAD=LEAD)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">', V.DEFS]
    end = tt >= D - TAIL
    if end:
        q = ease((tt - (D - TAIL)) / .4); et = esc(sp.get('end_text', 'CÒN TIẾP'))
        o.append(f'<rect width="{W}" height="{H}" fill="#f3e6c4"/><g opacity="{q:.2f}" transform="translate({W / 2} {H / 2}) scale({_f(1.15 - .15 * q)})">'
                 f'<text x="0" y="40" text-anchor="middle" font-family="{F}" font-weight="900" font-size="132" fill="#8a2a1e" stroke="#2b1d16" stroke-width="4" paint-order="stroke">{et}</text></g>')
    else:
        cam = cam3d.cam_of(sp, tl, cam3d.tq(tt))
        glow, body, tags = chars(M, sh, ts, dk, sp.get('cast', {}), cam, W, H)
        b3f = sh.get('b3') or {}
        fire = fire_svg(cam, b3f, ts, W, H) if (b3f.get('lua') or b3f.get('khoi_den')) else ''
        if fire and b3f.get('dem'):   # 28/12 (tập 33): đêm cháy – phủ đêm lên nền, rồi lửa sáng, rồi nhân vật (được lửa rọi) đứng trước lửa
            o.append(f'<rect width="{W}" height="{H}" fill="#0a1030" opacity="{b3f.get("dem_op", .38)}"/>')
            if b3f.get('am'): o.append(f'<rect width="{W}" height="{H}" fill="#ff7a30" opacity="{b3f["am"]}"/>')
            o.append(fire); o.append(glow); o.append(body)
        elif fire:
            o.append(fire); o.append(glow); o.append(body)
        elif (sh.get('b3') or {}).get('dem'):   # 22/12: cảnh đêm – phủ xanh tối lên nền lẫn chibi, quầng đèn vẽ sau để vẫn sáng
            b3_ = sh.get('b3') or {}
            o.append(body); o.append(f'<rect width="{W}" height="{H}" fill="#0a1030" opacity="{b3_.get("dem_op", .38)}"/>')
            if b3_.get('am'): o.append(f'<rect width="{W}" height="{H}" fill="#ffa040" opacity="{b3_["am"] if b3_["am"] is not True and b3_["am"] != 1 else .12}"/>')   # 22/12: lán sáng đèn – phủ ấm
            o.append(glow)
        else:
            o.append(glow); o.append(body)
        o.append(tags)
        if k > 0 and ts < .08: o.append(f'<rect width="{W}" height="{H}" fill="#fff" opacity="{(1 - ts / .08) * .25:.2f}"/>')
    # nhãn kênh + tên truyện/tập (chữ to như bản 2D 16/12)
    ch = esc("LIÊN THIÊN · "); tp = esc(f"{sp.get('title', '')} {sp.get('part', '')}".strip())
    fs2 = 58 if not land else 46; f1 = 34 if not land else 28
    while (len("LIÊN THIÊN · ") * f1 * .55 + len(tp) * fs2 * .5 + 50) > 900 and fs2 > 40: fs2 -= 2
    wl = len("LIÊN THIÊN · ") * f1 * .55 + len(tp) * fs2 * .5 + 50
    lx, ly = (70, 244) if not land else (44, 36)
    o.append(f'<rect x="{lx}" y="{ly}" width="{_f(wl)}" height="{_f(fs2 + 34)}" rx="{_f((fs2 + 34) / 2)}" fill="#10241d" opacity=".72"/>'
             f'<text x="{lx + 28}" y="{_f(ly + (fs2 + 34) / 2 + fs2 * .36)}" font-family="{F}" font-weight="800">'
             f'<tspan font-size="{f1}" fill="#fff">{ch}</tspan><tspan font-size="{fs2}" font-weight="900" fill="#ffd21f">{tp}</tspan></text>')
    if k == 0 and sp.get('hook_text') and tv < 2.6:
        hq = 1.0 if tv < 2.3 else max(0.0, 1 - (tv - 2.3) / .3)
        ht = esc(sp['hook_text'].upper()); fs = 92
        rows = M.split_lines(ht, 16 if not land else 26)
        while max(len(r) for r in rows) * fs * .6 > W * .85 and fs > 52: fs -= 4
        top = 370 if not land else 150
        o.append(f'<g opacity="{hq:.2f}"><rect x="0" y="{top}" width="{W}" height="{_f(fs * 1.2 * len(rows) + 80)}" fill="#10241d" opacity=".72"/>'
                 + ''.join(f'<text x="{W / 2}" y="{_f(top + 100 + i * fs * 1.2)}" text-anchor="middle" font-family="{F}" font-weight="900" font-size="{fs}" fill="#ffd21f" '
                           f'stroke="#10241d" stroke-width="{_f(fs * .14)}" paint-order="stroke">{r}</text>' for i, r in enumerate(rows)) + '</g>')
    cur = next((s for s in subs if s[0] - .05 <= tv < s[1] + .1), None)
    if cur and not end: o.append(sub_svg(M, cur[2], W, H))
    o.append('</svg>')
    return ''.join(o)
