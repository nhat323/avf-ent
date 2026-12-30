# Gói mô hình Kenney (GLB + texture) thành JSON base64 để nhúng vào trang.
# python3 pack.py <kenney_dir> out.json name1 name2 ...   (name dạng kit/file không đuôi)
import sys, json, base64, os, glob
root, out, names = sys.argv[1], sys.argv[2], sys.argv[3:]
KIT = {'ch': 'blocky-characters', 'city': 'city-kit-suburban', 'fur': 'furniture-kit', 'nat': 'nature-kit', 'pir': 'pirate-kit'}
A = {'glb': {}, 'tex': {}}
for n in names:
    k, f = n.split('/')
    p = glob.glob(os.path.join(root, k, f + '.glb'))  # thư viện gọn trong repo: assets/<kit>/<tên>.glb
    if not p: p = glob.glob(os.path.join(root, KIT[k], 'Models', 'GLB format', f + '.glb'))
    if not p: p = glob.glob(os.path.join(root, KIT[k], 'Models', 'GL*', f + '.glb'))
    assert p, n
    A['glb'][n] = base64.b64encode(open(p[0], 'rb').read()).decode()
    td = os.path.join(os.path.dirname(p[0]), 'Textures')
    if os.path.isdir(td):
        for t in os.listdir(td):
            A['tex'].setdefault(k, {})[t] = base64.b64encode(open(os.path.join(td, t), 'rb').read()).decode()
json.dump(A, open(out, 'w')); print(out, os.path.getsize(out) // 1024, 'KB', len(A['glb']), 'models')
