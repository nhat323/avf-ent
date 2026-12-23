"""Giong Vbee cho may vtc (chu chot 24/12/2026: 2 kenh vang dung Vbee Manh Dung).
Tach cau giong W87 v2 (cau + dau phay), goi W88 tung cum, ra tts.json cung dang W87
{ok, provider, texts, sents, voice_urls, pauses, speeds}.
Dung: W88_URL=<url webhook production W88> python3 tts_vbee.py voice.txt vtcNN > vtcNN_tts.json
URL webhook KHONG ghi vao repo: lay bang n8n get_workflow_details NwrHmQXdZEmyy6cF.
"""
import json, os, re, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor

VOICE = os.environ.get('VBEE_VOICE', 'hn_male_manhdung_news_48k-fhg')
BASE = float(os.environ.get('VBEE_SPEED', '1.0'))
URL = os.environ['W88_URL']
TWIST = re.compile(r'^(Và|Nhưng|Thế nhưng|Vậy mà|Rồi đột nhiên|Đột nhiên|Không ai)(?=[\s,])')


def tach(raw):
    paras = [p.strip() for p in raw.strip().split('\n') if p.strip()]
    out = []
    for pi, p in enumerate(paras):
        ss = [s.strip() for s in re.split(r'(?<=[.!?…])\s+(?=\S)', p) if s.strip()]
        for si, t in enumerate(ss):
            last_para = si == len(ss) - 1
            last_all = last_para and pi == len(paras) - 1
            words = len(t.split())
            prev = out[-1]['text'] if out else ''
            if re.search(r'\?["”\']?$', t): pause = 0.85
            elif re.search(r'(\.\.\.|…)["”\']?$', t): pause = 0.35
            elif re.search(r'!["”\']?$', t): pause = 0.5
            else: pause = 0.45
            if words <= 6 and pause < 0.6: pause = 0.6
            if last_para and pause < 0.7: pause = 0.7
            punch = (words <= 10 and TWIST.search(t)) or (words <= 8 and (re.search(r'(\?|\.\.\.|…)["”\']?$', prev) or last_para))
            sp = round(BASE * 0.9, 2) if (punch or last_all) else BASE
            if last_all: pause = 0
            sent = len(set(o['sent'] for o in out))
            parts = [x.strip() for x in re.split(r'(?<=[,;:])\s+(?=\S)|\s+(?=[–—]\s)', t) if re.search(r'\w', x)]
            for i, x in enumerate(parts):
                out.append(dict(text=x, speed=sp, pause=0.25 if i < len(parts) - 1 else pause, sent=sent))
    return out


def goi(args):
    i, o, tag = args
    body = json.dumps(dict(text=o['text'], tag=f'{tag}-{i}', speed=o['speed'], voice_code=VOICE)).encode()
    for k in range(4):
        try:
            r = urllib.request.Request(URL, body, {'content-type': 'application/json'})
            j = json.load(urllib.request.urlopen(r, timeout=300))
            u = (j.get('voice_urls') or [None])[0]
            if j.get('ok') and u: return u
        except Exception as e:
            print('loi cum', i, e, file=sys.stderr)
        time.sleep(15 * (k + 1))
    raise SystemExit(f'vbee_loi cum {i}: {o["text"]}')


def main():
    raw = open(sys.argv[1], encoding='utf-8').read()
    tag = sys.argv[2]
    cums = tach(raw)
    with ThreadPoolExecutor(3) as ex:
        urls = list(ex.map(goi, [(i, o, tag) for i, o in enumerate(cums)]))
    print(json.dumps(dict(ok=True, n=len(cums), provider='vbee', voice=VOICE, texts=[o['text'] for o in cums],
                          sents=[o['sent'] for o in cums], voice_urls=urls, pauses=[o['pause'] for o in cums],
                          speeds=[o['speed'] for o in cums]), ensure_ascii=False))


if __name__ == '__main__':
    main()
