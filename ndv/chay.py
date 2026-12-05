#!/usr/bin/env python3
"""Chạy máy vẽ nhận định vàng 2 ảnh (dùng trong .github/workflows/ndv.yml hoặc chạy tay).

SPEC_JSON = đường dẫn file hoặc chuỗi JSON:
{
  "candles": [...],                       # dùng chung cho mọi ảnh chart (ảnh nào có "candles" riêng thì dùng của nó)
  "items": [
    {"name": "smc1", "kind": "chart", "spec": {...ve_tpo...}},
    {"name": "smc2", "kind": "chu",   "spec": {...ve_chu...}}
  ]
}
Ra: out/<name>.jpg cho từng item + out/info.json.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ve_chu  # noqa: E402
import ve_tpo  # noqa: E402


def main():
    src = os.environ.get('SPEC_JSON') or (sys.argv[1] if len(sys.argv) > 1 else 'spec.json')
    sp = json.load(open(src, encoding='utf-8')) if os.path.exists(src) else json.loads(src)
    out = os.environ.get('OUT_DIR', 'out')
    os.makedirs(out, exist_ok=True)
    info = {}
    for it in sp['items']:
        name = it['name']
        if not name.replace('-', '').replace('_', '').isalnum():
            raise SystemExit('ten anh sai: ' + name)
        f = os.path.join(out, name + '.jpg')
        s = dict(it['spec'])
        if it.get('kind', 'chart') == 'chart':
            if 'candles' not in s:
                s['candles'] = sp['candles']
            info[name] = ve_tpo.ve(s, f)
        else:
            info[name] = ve_chu.ve(s, f)
        print('ok', name, os.path.getsize(f))
    json.dump(info, open(os.path.join(out, 'info.json'), 'w'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
