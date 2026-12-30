# python3 mk.py assets.json out.html js1 js2 ... ; spec (nếu có) thay /*SPEC*/
import sys, json, os
D = os.path.dirname(os.path.abspath(__file__)); L = os.path.join(D, 'lib')
assets, out, *js = sys.argv[1:]
spec = None
if js and js[0].endswith('.json'): spec = open(js.pop(0), encoding='utf-8').read()
src = lambda p: open(p, encoding='utf-8').read()
body = '\n'.join(src(os.path.join(D, j) if not os.path.isabs(j) else j) for j in js)
if spec: body = body.replace('/*SPEC*/', spec)
assert '</script' not in src(os.path.join(L, 'three.module.min.js')).lower()
import glob
JM = {os.path.relpath(p, os.path.join(L, 'jsm')).replace(os.sep, '/'): src(p) for p in glob.glob(os.path.join(L, 'jsm', '*', '*.js'))}
jsm = json.dumps(JM).replace('</', '<\\/')
html = f'''<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><title>Bin v2</title>
<style>@font-face{{font-family:BVP;src:url(fonts/BeVietnamPro-ExtraBold.ttf);font-weight:800}}
html,body{{margin:0;background:#000;overflow:hidden;width:1080px;height:1920px}}canvas{{position:absolute;left:0;top:0;width:1080px;height:1920px}}#gl{{filter:saturate(1.18) contrast(1.06) brightness(1.02)}}</style></head>
<body><canvas id="gl" width="1080" height="1920"></canvas><canvas id="ui" width="1080" height="1920"></canvas>
<script type="text/plain" id="threesrc">{src(os.path.join(L,'three.module.min.js'))}</script>
<script type="application/json" id="jsmsrc">{jsm}</script>
<script type="application/json" id="assets">{src(assets)}</script>
<script>
{body}
</script></body></html>'''
open(out, 'w', encoding='utf-8').write(html); print(out, len(html) // 1024, 'KB')
