"""PHIM (01/12/2026): canh dien bien theo TUNG CAU DOC, nhan vat dien xuat – khong de nhan vat dung yen.

Chu chot 01/12: "cho tao nhieu hinh minh hoa theo loi doc, khong de nhan vat dung yen, cho nhan vat hoac boi canh
dien bien theo loi doc truc tiep nhu kieu thanh 1 bo phim".

1) shot['beats'] = [beat_cau0, beat_cau1, ...] – moi cau doc (tach theo . ! ? …) 1 beat. Beat ghi de khoa cua shot
   trong dung cau do: bg, type ('stage' | 'insert' + prop...), cast, extras, icons, cards, label, cam ('wide' | 'mid:x' | 'two' | 'close:x,y').
   Thieu beat cho cau cuoi -> dung beat cuoi cung. Beat 'insert' chay dong ho rieng tu dau cau (vat chung hien lai tu dau).
2) cast[i]['act'] = hanh dong cua nhan vat, tinh tu luc cau bat dau:
   walk (can 'from'), run (can 'from'), exit (can 'to_x'), point, talk, nod, shake_head, look, search, read, write, phone,
   knock, shock, tremble, sad, turn, crouch, give, wait, argue, flee (can 'from'), sneak (can 'from').
   Co the noi nhieu hanh dong: 'act': 'walk>talk' (het walk thi talk).
Luat kenh CCK van giu: khong ve nan nhan, khong ve hung khi, khong mau me, khong canh danh nhau – hanh dong 'argue' chi la
hai nguoi chi tay, lui lai (giang co duoc ke bang loi + am thanh, hinh chi goi y).
"""
import math, random

SPLIT_DUR = {'walk': 1.6, 'run': .9, 'flee': .9, 'sneak': 2.4, 'exit': 1.4, 'shock': .5, 'turn': .7, 'crouch': .8, 'give': .9}


def _e(q): q = max(0.0, min(1.0, q)); return q * q * (3 - 2 * q)


def _sent(sh, t):
    se = sh.get('_sent') or [0.0]; j = 0
    for i, a in enumerate(se):
        if t >= a - .05: j = i
    return j, (se[j] if j < len(se) else 0.0)


INS_KEYS = ('stamp', 'stamp_at', 'tag1', 'tag2', 'l1', 'l2', 'ev', 'ev_at', 'blood_at', 'match')
SCENE_KEYS = ('cast', 'extras', 'cards', 'icons', 'ev', 'ev_at')


def view(sh, t):
    """-> (shot da tron beat cua cau dang doc, t dung de ve). Khong co beats -> tra nguyen.
    - beat doi bg/type: bo cast/extras/cards/icons cua shot (tru khi beat ghi lai) -> dung la 1 canh moi.
    - beat insert doi prop: bo stamp/tag/ev cua shot.
    - beat 'cont': True -> dong ho noi tiep beat truoc (vat chung khong chay lai tu dau).
    - 'stamp_s': k -> dau dong xuong dung luc cau k bat dau (+0.3 s)."""
    bs = sh.get('beats')
    if not bs: return sh, t
    se = sh.get('_sent') or [0.0]
    j, a = _sent(sh, t)
    jb = min(j, len(bs) - 1); b = bs[jb] or {}
    j0 = jb
    while j0 > 0 and (bs[j0] or {}).get('cont'): j0 -= 1
    a0 = se[j0] if j0 < len(se) else a
    if b.get('cont'):   # noi tiep: lay noi dung beat goc cua chuoi, ghi de bang khoa moi (vd stamp)
        bb = dict(bs[j0] or {})
        for i in range(j0 + 1, jb + 1): bb.update({k: v for k, v in (bs[i] or {}).items() if k not in ('cont', 'stamp_s')})
        bb['cont'] = True
        if 'stamp_s' in b: bb['stamp_s'] = b['stamp_s']
        b = bb
    m = {k: v for k, v in sh.items() if k != 'beats'}
    if b.get('type', sh.get('type')) != sh.get('type') or b.get('bg', sh.get('bg')) != sh.get('bg'):
        for k in SCENE_KEYS: m.pop(k, None)
    if b.get('type') == 'insert' and b.get('prop', sh.get('prop')) != sh.get('prop'):
        for k in INS_KEYS: m.pop(k, None)
    if b.get('keep_cast') is False or 'cast' in b: m['cast'] = b.get('cast', [])
    for k, v in b.items():
        if k in ('cam', 'keep_cast', 'cont', 'stamp_s'): continue
        m[k] = v
    if 'cast' in m and ('cast' in b or b.get('keep_cast') is False): m['_cast_b'] = True
    if b.get('cam'): m['cams'] = [b['cam']] * (j + 1)
    m['_b0'] = a0 if b.get('cont') else a; m['_bj'] = j
    if 'label' in b: m['_lab0'] = a0
    elif j > 0: m.pop('label', None)
    if b.get('cont') and m.get('type') == 'stage': m['_b0'] = a0
    if m.get('type') == 'insert' and b.get('type') == 'insert':
        if 'stamp_s' in b:
            k = int(b['stamp_s']); m['stamp_at'] = (se[k] if k < len(se) else a) - a0 + .3
        m['_sent'] = [x - a0 for x in se]; m['_lab0'] = 0.0
        return m, max(0.0, t - a0)
    return m, t


def hold2(t, seed=0):
    r = random.Random(int(t * 15) + seed * 977); return r.uniform(-1, 1)


def act(c, t, tb, walk):
    """c = 1 nhan vat trong cast; t = gio canh; tb = gio tu luc cau bat dau. -> dict(x, y, face, expr, hands, head_rot, lean, bob)."""
    x = c.get('x', 540); y = c.get('y', 1290); face = c.get('face', 1); expr = c.get('expr', 'normal')
    base_h = list(c.get('hands') or []); prop = base_h[0][2] if base_h and len(base_h[0]) > 2 else c.get('prop')
    hr, lean, bob, hands = 0.0, 0.0, 0.0, base_h or None
    acts = (c.get('act') or '').split('>'); t0 = 0.0; a = acts[-1]
    for k, a_ in enumerate(acts):   # chuoi hanh dong: moi doan co do dai (SPLIT_DUR / 'dur'); doan cuoi keo dai den het cau
        dd = float(c.get('dur', SPLIT_DUR.get(a_, 1.2))) if k < len(acts) - 1 else 1e9
        if tb < t0 + dd or k == len(acts) - 1: a = a_; break
        t0 += dd
        if a_ in ('walk', 'run', 'flee', 'sneak') and c.get('from') is not None: pass
    u = max(0.0, tb - t0)
    moved = any(a_ in ('walk', 'run', 'flee', 'sneak') for a_ in acts)
    if moved and c.get('from') is not None:   # di chuyen tu 'from' toi 'x'
        mv = next(a_ for a_ in acts if a_ in ('walk', 'run', 'flee', 'sneak'))
        dur = float(c.get('dur', SPLIT_DUR[mv])); q = _e(tb / dur)
        fx = c['from']; x = fx + (c.get('x', 540) - fx) * q
        if 'face' not in c and c.get('x', 540) != fx: face = 1 if c.get('x', 540) > fx else -1
        if q < 1:
            sp = {'walk': 1.0, 'run': 1.9, 'flee': 2.1, 'sneak': .6}[mv]; bob = walk(t, sp) * (1.5 if mv in ('run', 'flee') else 1.0)
            lean = {'walk': 3, 'run': 9, 'flee': 11, 'sneak': 6}[mv] * face
            if mv == 'sneak': y += 10
            if mv == 'flee': expr = c.get('expr_move', 'scared')
    if a == 'exit':
        q = _e(u / float(c.get('dur', 1.4))); tx = c.get('to_x', 1500); x = x + (tx - x) * q
        face = 1 if tx > c.get('x', 540) else -1
        if q < 1: bob = walk(t, 1.2); lean = 4 * face
    elif a == 'point':
        q = _e(u / .35); hands = [(.5 + .45 * q, .3 - .9 * q, None)] + (base_h[1:] if base_h else [])
        hr = 3 * math.sin(t * 2.5)
    elif a == 'talk':
        g = math.sin(t * 5.3); g2 = math.sin(t * 3.1 + 1)
        hands = [(.55 + .1 * g, -.05 + .16 * g2, prop)] + ([(-.4, .05 + .12 * g, None)] if not prop else [])
        hr = 4 * math.sin(t * 2.7); lean = 2 * g2 * face
    elif a == 'argue':
        g = math.sin(t * 7.5)
        hands = [(.75 + .12 * g, -.35 + .1 * math.sin(t * 9), None), (-.3, .1, None)]
        hr = 6 * math.sin(t * 4); lean = 5 * face; expr = c.get('expr', 'angry')
    elif a == 'nod':
        hr = 9 * math.sin(u * 8) * (1 if u < 1.6 else 0)
    elif a == 'shake_head':
        face = face if int(u * 5) % 2 == 0 or u > 1.4 else -face; hr = 4
    elif a == 'look':   # nhin quanh: quay trai phai
        face = face if int(u / 1.1) % 2 == 0 else -face; hr = 6 * math.sin(u * 2)
    elif a == 'search':   # cui xuong soi kinh lup, tay quet qua lai
        lean = 10 * face; hr = -8
        hands = [(.7 + .18 * math.sin(t * 2.2), .15 + .1 * math.sin(t * 4.4), 'magnifier')]
    elif a == 'read':
        hands = [(.5, -.35 + .03 * math.sin(t * 1.5), prop or 'paper')]; hr = -7 + 3 * math.sin(t * .9)
    elif a == 'write':
        hands = [(.55 + .05 * math.sin(t * 11), .1 + .03 * math.sin(t * 17), 'pen'), (.35, .2, 'paper')]; hr = -9; lean = 4 * face
    elif a == 'phone':
        hands = [(.28, -.95, 'phone')]; hr = 4 * math.sin(t * 1.7)
    elif a == 'knock':
        k = max(0.0, math.sin(u * 16)) if u < 1.8 else 0.0
        hands = [(.7 + .16 * k, -.3, None)]; lean = 3 * face
    elif a == 'shock':   # giat minh: nay len, lui lai
        q = _e(u / .45); bump = math.sin(min(1.0, u / .3) * math.pi) * 40
        y -= bump; x -= face * 34 * q; expr = 'surprised' if u < 2.2 else c.get('expr', 'scared')
        hands = [(.55, -.5, None), (-.45, -.45, None)]
    elif a == 'tremble':
        x += hold2(t, 1) * 4; hr = 3 * hold2(t, 2); expr = c.get('expr', 'scared')
    elif a == 'sad':
        lean = 5 * face; hr = -12; expr = c.get('expr', 'sad')
    elif a == 'turn':
        face = face if u < .6 else -face
    elif a == 'crouch':   # cui xuong quan sat
        q = _e(u / .8); y += 26 * q; lean = 16 * face * q; hr = -10 * q
        if prop: hands = [(.7, .3 * q, prop)]
    elif a == 'give':
        q = _e(u / .9); hands = [(.4 + .55 * q, .1 - .2 * q, prop or 'paper')]
    elif a == 'wait':
        hr = 3 * math.sin(t * 1.3); lean = 1.5 * math.sin(t * .8)
        x += 6 * math.sin(t * .7)
    return dict(x=x, y=y, face=face, expr=expr, hands=hands, head_rot=hr, lean=lean, bob=bob)


def tb_of(sh, c, t, at_fn):
    """gio tinh tu luc cau bat dau (beat) hoac tu luc nhan vat xuat hien (c['at'])."""
    if sh.get('_cast_b'): return t - sh.get('_b0', 0.0)
    if c.get('at'): return t - at_fn(sh, int(c['at']), 0)
    return t
