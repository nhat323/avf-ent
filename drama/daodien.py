# Đạo diễn tự động cho drama 2D: dàn cảnh gọn -> danh sách shot cho dung2d.py
# Mỗi cảnh giữ trạng thái nhân vật liên tục; máy quay tự chọn cận/2 người/toàn theo người nói.
import math
from nv import CAST
import dienthoai as DT
import dienthoai2 as D2

VOICE = {
    'MINH': 'hn_male_manhdung_news_48k-fhg', 'LAN': 'hn_female_ngochuyen_full_24k-st',
    'HUONG': 'sg_female_thaotrinh_full_48k-fhg', 'THAO': 'hn_female_maiphuong_vdts_48k-fhg',
    'KE': 'sg_male_minhhoang_full_48k-fhg', 'LA': 'sg_male_minhhoang_full_48k-fhg',
    'MAI': 'sg_female_lantrinh_vdts_48k-fhg', 'TUAN': 'hn_male_phuthang_stor80dt_48k-fhg',
    'NV1': 'sg_male_trungkien_vdts_48k-fhg', 'NV2': 'hue_female_huonggiang_full_48k-fhg',
}
BASE = dict(x=540, y=1560, facing=1, sit=False, expr='neutral', pose='idle', prop=None, head_rot=0, lean=0, look=0,
            tears=0, pale=0, alpha=1, walk=False, tag=True, bag=True, H=100, wet=0, stain=0)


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


def face(st):
    c = CAST.get(st.get('name'), {})
    k = st.get('H', 100) * c.get('h', 1.0)
    hk = k * c.get('headk', 1.45)
    hip = -1.45 * k if st.get('sit') else -2.75 * k
    return st['x'] + st.get('facing', 1) * 0.04 * k, st['y'] + hip - 1.5 * k - 0.3 * k - 0.5 * hk


class Ep:
    def __init__(self, so, ten, kich=None, tag=None):
        self.so, self.ten = so, ten
        self.q = list(kich or [])
        self.tag = tag or f'd2t{so:02d}'
        self.LINES, self.shots, self.scenes = [], [], []
        self.series, self.slot = 'SAU GIỜ TAN CA', 'Sau giờ tan ca · 19:00 mỗi tối'

    def next(self, who):
        w, t = self.q.pop(0)
        assert w == who or (w == 'Q' and who == 'Q'), f'sai thu tu loi: can {who}, kich ban la {w}: {t[:30]}'
        return t

    def line(self, who, text, kind):
        i = f'{len(self.LINES) + 1:03d}'
        self.LINES.append((i, who, text, kind))
        return i

    def scene(self, no, ten, place, bg, cast, st=None, mood='mo', wide=(1.05, 540, 1150), est=2.8):
        sc = Scene(self, no, ten, place, bg, cast, st or {}, mood, wide)
        self.scenes.append(sc)
        sc.establish(est)
        return sc

    def build(self, EP):
        assert not self.q, f'con {len(self.q)} cau chua dung: {self.q[0]}'
        out = []
        for k, sc in enumerate(self.scenes):
            sh = sc.shots
            if not sh:
                continue
            nxt = self.scenes[k + 1] if k + 1 < len(self.scenes) else None
            sh[0]['trans'] = 'cut' if getattr(sc, 'cut', False) else 'fade'
            if not (nxt is not None and getattr(nxt, 'cut', False)):
                sh[-1].setdefault('out', 'fade')
            out += sh
        # mở tập: thẻ tên tập đè lên cảnh đầu
        so, ten = self.so, self.ten
        first = dict(out[0]); first.pop('title', None)
        sr = self.series
        first.update(dur=4.2, line=None, noband=True, phone=None, over=lambda t, tl, u: ep_card(so, ten, tl, sr), trans='fade', out=None, sfx=[])
        out.insert(0, first)
        hk = getattr(self, 'hook', None)
        if hk:   # HOOK mở đầu: lấy hình của câu gay cấn nhất, chữ to hiện ngay khung đầu (không đọc)
            src = next(s for s in out if s.get('line') == hk['line'])
            h = dict(src)
            for k in ('line', 'title', 'phone', 'pre', 'post'):
                h.pop(k, None)
            c0 = (src.get('cam') or [(0, 1.05, 540, 1150)])[0]
            l1, l2a, l2b, d = hk['l1'], hk['l2a'], hk['l2b'], hk.get('dur', 3.4)
            h.update(dur=d, mouth=None, noband=True, trans='cut', out=None, mood='soc', keys=[(0, 0, w_, {a: b for a, b in ch_.items() if a != 'walk'}) for (_, _, w_, ch_) in src.get('keys', [])],
                     cam=[(0, c0[1] * 0.92, c0[2], c0[3]), (0.3, c0[1] * 1.08, c0[2], c0[3]), (1, c0[1] * 1.22, c0[2], c0[3] - 10)],
                     sfx=[(0.05, 'hit', 0.8), (1.1, 'hit', 0.5), (d - 0.5, 'whoosh', 0.4)], shake=[(0.05, 0.4, 6), (1.1, 1.35, 4)],
                     over=lambda t, tl, u: hook_card(tl, d, l1, l2a, l2b))
            h['keys'] += [(0, 0, w_, dict(ch_)) for w_, ch_ in hk.get('act', {}).items()]
            out[0]['dur'] = 3.0; out[0]['out'] = 'fade'
            out.insert(0, h)
        endtxt = self.end_text if hasattr(self, 'end_text') else f'HẾT TẬP {so:02d}.'
        out.append(dict(bg=out[-1]['bg'], st=out[-1].get('st', {}), cast={}, dur=3.4, noband=True,
                        over=lambda t, tl, u, sl=self.slot: end_card(endtxt, tl, sl), mood=out[-1].get('mood')))
        return out


def ep_card(so, ten, tl, series='SAU GIỜ TAN CA'):
    al = min(1.0, tl / 0.5, max(0.0, 4.2 - tl) / 0.4)
    ls = wrap(ten, 16)
    s = [f'<g opacity="{al:.2f}"><rect width="1080" height="1920" fill="#000" opacity="0.5"/>',
         '<text x="540" y="560" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="64" fill="#FFD400" letter-spacing="6">' + esc(series) + '</text>',
         '<rect x="390" y="600" width="300" height="6" fill="#ff5a4f"/>',
         f'<text x="540" y="690" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="46" fill="#fff" letter-spacing="4">TẬP {so:02d}</text>']
    for i, l in enumerate(ls):
        s.append(f'<text x="540" y="{800 + i * 84}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="70" fill="#fff" stroke="#000" stroke-width="3" paint-order="stroke">{esc(l)}</text>')
    return ''.join(s) + '</g>'


def hook_card(tl, d, l1, l2a, l2b):
    """Hook mở video: dòng 1 hiện ngay khung 0, dòng 2 bung ra ở giây 1,1."""
    k2 = min(1.0, max(0.0, (tl - 1.1) / 0.2))
    sc = 1.0 + 0.12 * max(0.0, 1 - (tl - 1.1) / 0.2) if tl > 1.1 else 1.0
    o = min(1.0, max(0.0, (d - tl) / 0.25))
    f1 = 58 if len(l1) <= 24 else 48
    f2 = 66 if len(l2b) <= 22 else 54
    return (f'<g opacity="{o:.2f}"><rect x="60" y="370" width="960" height="330" rx="30" fill="#000" opacity="0.72"/>'
            f'<text x="540" y="470" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="{f1}" fill="#fff" stroke="#000" stroke-width="3" paint-order="stroke">{esc(l1)}</text>'
            f'<g opacity="{k2:.2f}" transform="translate(540,600) scale({sc:.3f}) translate(-540,-600)">'
            f'<text x="540" y="565" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="44" fill="#FFD400">{esc(l2a)}</text>'
            f'<text x="540" y="650" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="{f2}" fill="#ff3b30" stroke="#000" stroke-width="3" paint-order="stroke">{esc(l2b)}</text></g></g>')


def end_card(txt, tl, slot='Sau giờ tan ca · 19:00 mỗi tối'):
    al = min(1.0, tl / 0.5)
    return (f'<rect width="1080" height="1920" fill="#000"/><text x="540" y="940" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="60" '
            f'fill="#FFD400" letter-spacing="6" opacity="{al:.2f}">{esc(txt)}</text>'
            f'<text x="540" y="1020" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="34" fill="#fff" opacity="{al * 0.85:.2f}">{esc(slot)}</text>')


class Scene:
    def __init__(self, ep, no, ten, place, bg, cast, st, mood, wide):
        self.ep, self.no, self.ten, self.place, self.bg, self.st, self.mood, self.wide = ep, no, ten, place, bg, dict(st), mood, wide
        self.state = {n: dict(BASE, name=n, **v) for n, v in cast.items()}
        self.shots, self.chat, self.oncall, self.last_cam = [], None, None, None

    # ---------------- tiện ích
    def _cast(self):
        return {n: {k: v for k, v in s.items() if k != 'name'} for n, s in self.state.items()}

    def _apply(self, act, dur):
        """act: {tên: {thay đổi}} -> keys động (u0..u1) + cập nhật trạng thái cuối."""
        keys = []
        for name, ch in (act or {}).items():
            ch = dict(ch)
            u0, u1 = ch.pop('u', (0.0, 0.3))
            if name not in self.state:
                self.state[name] = dict(BASE, name=name, alpha=0)
            s = self.state[name]
            if 'x' in ch and not s.get('sit') and abs(ch['x'] - s['x']) > 30:
                if 'u' not in (act or {}).get(name, {}):
                    u1 = min(0.95, max(u1, min(0.9, abs(ch['x'] - s['x']) / 260 / max(0.5, dur))))
                if 'facing' not in ch:
                    keys.append((u0, u0, name, dict(facing=1 if ch['x'] > s['x'] else -1)))
                    s['facing'] = 1 if ch['x'] > s['x'] else -1
                ch['walk'] = True
            keys.append((u0, u1, name, ch))
            for k, v in ch.items():
                if k != 'walk':
                    s[k] = v
        return keys

    def _cam(self, mode, who=None, to=None):
        if isinstance(mode, list):
            return mode
        if mode == 'wide' or (who is None and mode is None):
            z, x, y = self.wide
            return [(0, z, x, y), (1, z * 1.05, x, y)]
        if isinstance(mode, tuple) and mode and mode[0] == 'two':
            names = mode[1:]
        elif mode == 'two' and who and to:
            names = (who, to)
        else:
            names = None
        if names:
            fs = [face(self.state[n]) for n in names if n in self.state and self.state[n].get('alpha', 1) > 0.5]
            if len(fs) >= 2:
                xs = [f[0] for f in fs]; ys = [f[1] for f in fs]
                dx = max(xs) - min(xs)
                z = max(1.05, min(2.0, 900 / (dx + 420)))
                cx, cy = (max(xs) + min(xs)) / 2, sum(ys) / len(ys) + 70
                return [(0, z, cx, cy), (1, z * 1.04, cx, cy)]
        tgt = mode if isinstance(mode, str) and mode in self.state else who
        if tgt in self.state:
            fx, fy = face(self.state[tgt])
            z = 2.35 if not self.state[tgt].get('sit') else 2.3
            return [(0, z, fx, fy + 10), (1, z * 1.06, fx, fy + 6)]
        z, x, y = self.wide
        return [(0, z, x, y), (1, z * 1.05, x, y)]

    def _shot(self, **kw):
        sh = dict(bg=self.bg, st=dict(self.st, **kw.pop('st', {})), mood=kw.pop('mood', None) or self.mood, **kw)
        if self.oncall and 'over' not in sh:
            name = self.oncall; t0 = len(self.shots)
            sh['over'] = lambda t, tl, u, n=name: D2.dang_goi(n, tl + 4 + t0 * 2.5)
        self.shots.append(sh)
        return sh

    # ---------------- lệnh dàn cảnh
    def establish(self, dur):
        z, x, y = self.wide
        self._shot(cast=self._cast(), dur=dur, title=(f'CẢNH {self.no}', self.ten, self.place or ''),
                   cam=[(0, z * 0.98, x, y), (1, z * 1.1, x, y)])

    def beat(self, dur, act=None, cam=None, focus=None, sfx=None, phone=None, over=None, st=None, extra=None, shake=None, mood=None, trans=None, out=None):
        cast = self._cast()
        keys = self._apply(act, dur)
        if focus and cam is None:
            cam = focus
        sh = self._shot(cast=cast, keys=keys, dur=dur, cam=self._cam(cam if cam is not None else 'wide'), sfx=sfx or [],
                        st=st or {}, mood=mood)
        if phone:
            sh['phone'] = phone
        if over:
            sh['over'] = over
        if extra:
            sh['extra'] = extra
        if shake:
            sh['shake'] = shake
        if trans:
            sh['trans'] = trans
        if out:
            sh['out'] = out
        if st:
            self.st.update({k: (v[-1][3] if isinstance(v, list) else v) for k, v in st.items()})
        return sh

    def say(self, who, text=None, expr=None, to=None, cam=None, act=None, react=None, sfx=None, mood=None, phone=None,
            pre=0.35, post=0.45, kind='say', st=None, shake=None, trans=None):
        if text is None:
            text = self.ep.next('Q' if kind == 'q' else who)
            if kind == 'q':
                kind = 'say'
        lid = self.ep.line(who, text, kind)
        if who in self.state:
            s = self.state[who]
            if to is None:
                others = [n for n, v in self.state.items() if n != who and v.get('alpha', 1) > 0.5]
                to = others[0] if len(others) == 1 else None
            act = dict(act or {})
            a = dict(act.get(who, {}))
            if expr:
                a['expr'] = expr
            if to in self.state and 'facing' not in a and not s.get('lock_face'):
                f = 1 if self.state[to]['x'] > s['x'] else -1
                if f != s['facing']:
                    a['facing'] = f
            if a:
                a.setdefault('u', (0.0, 0.15))
                act[who] = a
        cast = self._cast()
        keys = self._apply(act, 3.0)
        cm = cam if cam is not None else ('two' if (to and self.last_cam is None) else who if who in self.state else 'wide')
        self.last_cam = cm
        sh = self._shot(cast=cast, keys=keys, line=lid, pre=pre, post=post, cam=self._cam(cm, who, to), sfx=sfx or [],
                        mood=mood, st=st or {})
        if phone:
            sh['phone'] = phone
        if shake:
            sh['shake'] = shake
        if trans:
            sh['trans'] = trans
        if react:
            n, e = react[0], react[1]
            dur = react[2] if len(react) > 2 else 1.0
            self.beat(dur, act={n: dict(expr=e)}, cam=n)
        return sh

    def msg(self, voice, contact, text=None, side='in', unknown=False, sub='đang hoạt động', who_screen=None, sfx='notify', cam=None, reset=False, pre=0.6):
        """Tin nhắn hiện trên điện thoại (đọc bằng giọng người gửi)."""
        if text is None:
            text = self.ep.next('Q')
        if reset or self.chat is None or self.chat[0] != contact:
            self.chat = (contact, [], sub, unknown)
            slide = True
        else:
            slide = False
        hist = [(sd, tx, -9) for sd, tx, _ in self.chat[1]]
        hist.append((side, text, 0.3))
        self.chat[1].append((side, text, 0))
        c, u_, sb = contact, unknown, sub
        ph = lambda t, tl, u, h=list(hist), sl=slide: DT.khung(DT.chat(c, h, tl, sub=sb, unknown=u_), (tl / 0.35) if sl else 1.0)
        return self.say(voice, text=text, kind='msg', phone=ph, sfx=[(0.3, sfx, 0.6)] if sfx else [], cam=cam or who_screen, pre=pre)

    def call(self, name):
        self.oncall = name

    def hangup(self):
        self.oncall = None
