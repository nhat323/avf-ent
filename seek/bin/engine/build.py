# Ghép máy dựng + dữ liệu tập thành 1 trang HTML cho seek2mp4.
# python3 build.py spec.json three.module.min.js out.html
import json, sys, os
spec, three, out = sys.argv[1:4]
D = os.path.dirname(os.path.abspath(__file__)); rd = lambda n: open(os.path.join(D, n), encoding='utf-8').read()
src = open(three, encoding='utf-8').read(); assert '</script' not in src.lower()
sp = json.load(open(spec, encoding='utf-8'))
js = rd('main.js').replace('/*SPEC*/', json.dumps(sp, ensure_ascii=False)) + '\n' + rd('world.js').replace('/*FACE_AND_CHAR*/', rd('face.js')) + '\n' + rd('run.js').replace('/*POSE*/', rd('pose.js'))
html = '''<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><title>Bin Den Roi</title>
<style>@font-face{font-family:BVP;src:url(fonts/BeVietnamPro-ExtraBold.ttf);font-weight:800}@font-face{font-family:BVP;src:url(fonts/BeVietnamPro-Bold.ttf);font-weight:700}
html,body{margin:0;background:#000;overflow:hidden;width:1080px;height:1920px}canvas{position:absolute;left:0;top:0;width:1080px;height:1920px}</style></head>
<body><canvas id="gl" width="1080" height="1920"></canvas><canvas id="ui" width="1080" height="1920"></canvas>
<script type="text/plain" id="threesrc">''' + src + '</script>\n<script>\n' + js + '\n</script></body></html>'
open(out, 'w', encoding='utf-8').write(html); print(out, len(html))
