// Thế giới v2: phố ngoại ô + chợ, dựng từ bộ Kenney (CC0). Đơn vị: mét.
const SC = { ch: .65, city: 6, nat: 4, pir: .75, fur: 2.1 };
const SETX = { pho: 0, cho: 400 };
const SOLID = []; // vật cản cho kiểm tra va chạm (x,z,r)
function mat(c, o = {}) { return new THREE.MeshStandardMaterial(Object.assign({ color: c, roughness: .9 }, o)); }
function box(w, h, d, c, x, y, z, parent, o) { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), typeof c === 'object' ? c : mat(c)); m.position.set(x, y, z); m.castShadow = !(o && o.noCast); m.receiveShadow = true; (parent || S).add(m); return m; }
function canvasTex(w, h, draw, rep) { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; if (rep) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rep[0], rep[1]); } t.anisotropy = 8; return t; }
// biến thể màu mái nhà: xoay sắc độ texture colormap của bộ city
const HUE = {};
function hueTex(map, deg) { const k = deg; if (HUE[k]) return HUE[k]; const img = map.image; const c = document.createElement('canvas'); c.width = img.width; c.height = img.height; const g = c.getContext('2d'); g.filter = `hue-rotate(${deg}deg) saturate(${deg ? 1.1 : 1})`; g.drawImage(img, 0, 0); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.flipY = map.flipY; t.magFilter = THREE.NearestFilter; return (HUE[k] = t); }
async function put(name, x, z, ry = 0, s, parent, opt = {}) {
  const k = name.split('/')[0]; const m = await model(name); m.scale.setScalar(s || SC[k]); m.position.set(x, opt.y || 0, z); m.rotation.y = ry;
  if (opt.hue != null) m.traverse(o => { if (o.isMesh && o.material.map) { o.material = o.material.clone(); o.material.map = hueTex(o.material.map, opt.hue); } });
  if (opt.solid) SOLID.push([x, z, opt.solid]);
  (parent || S).add(m); return m;
}
const HOUSES = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u'];
const HUES = [0, 150, 200, 320, 25, 0, 180];
async function buildPho() {
  const ox = SETX.pho; const g = new THREE.Group(); g.position.x = ox; S.add(g);
  // mặt đất cỏ có vân
  const grass = canvasTex(256, 256, (c, w, h) => { c.fillStyle = '#7cc35c'; c.fillRect(0, 0, w, h); const r = rng(3); for (let i = 0; i < 2600; i++) { c.fillStyle = r() < .5 ? 'rgba(60,120,40,.25)' : 'rgba(170,220,120,.25)'; c.fillRect(r() * w, r() * h, 2, 3); } }, [60, 60]);
  const gr = new THREE.Mesh(new THREE.PlaneGeometry(300, 300), new THREE.MeshStandardMaterial({ map: grass, roughness: 1 })); gr.rotation.x = -Math.PI / 2; gr.receiveShadow = true; g.add(gr);
  // đường nhựa + vạch + vỉa hè
  const road = canvasTex(256, 512, (c, w, h) => { c.fillStyle = '#4b4f57'; c.fillRect(0, 0, w, h); const r = rng(5); for (let i = 0; i < 3000; i++) { c.fillStyle = `rgba(${r() < .5 ? 20 : 120},${r() < .5 ? 20 : 120},${r() < .5 ? 25 : 130},.18)`; c.fillRect(r() * w, r() * h, 2, 2); } c.fillStyle = '#f4f1e6'; for (let y = 0; y < h; y += 128) c.fillRect(w / 2 - 5, y + 20, 10, 70); }, [1, 20]);
  const rd = new THREE.Mesh(new THREE.PlaneGeometry(7, 200), new THREE.MeshStandardMaterial({ map: road, roughness: .95 })); rd.rotation.x = -Math.PI / 2; rd.position.set(0, .02, -40); rd.receiveShadow = true; g.add(rd);
  const tile = canvasTex(128, 128, (c, w, h) => { c.fillStyle = '#d8d2c4'; c.fillRect(0, 0, w, h); c.strokeStyle = '#b9b2a2'; c.lineWidth = 3; for (let i = 0; i <= w; i += 32) { c.beginPath(); c.moveTo(i, 0); c.lineTo(i, h); c.stroke(); c.beginPath(); c.moveTo(0, i); c.lineTo(w, i); c.stroke(); } }, [2, 100]);
  for (const sx of [-1, 1]) { const sw = new THREE.Mesh(new THREE.BoxGeometry(3, .16, 200), new THREE.MeshStandardMaterial({ map: tile, roughness: .9 })); sw.position.set(sx * 5, .08, -40); sw.receiveShadow = true; g.add(sw); box(.25, .2, 200, '#bdb6a6', sx * 3.55, .1, -40, g); }
  // nhà hai bên, cửa quay ra đường
  let hi = 0;
  for (const sx of [-1, 1]) for (let z = 18; z > -110; z -= 10.5) {
    const hn = HOUSES[(hi * 7 + (sx > 0 ? 3 : 0)) % HOUSES.length]; const hue = HUES[hi % HUES.length]; hi++;
    await put('city/building-type-' + hn, sx * 13.5, z, sx > 0 ? -Math.PI / 2 : Math.PI / 2, 6.2, g, { hue });
    // lối đi vào nhà, hàng rào, chậu cây, cây
    for (let k = 0; k < 2; k++) await put('city/path-long', sx * (8.1 + k * 2.4), z, Math.PI / 2, 6, g);
    for (const dz of [-4.2, 4.2]) { await put('city/fence-1x3', sx * 7.2, z + dz * .72, Math.PI / 2, 5, g); }
    await put('city/planter', sx * 7.0, z + 1.6, 0, 5, g); await put('city/planter', sx * 7.0, z - 1.6, 0, 5, g);
    if (hi % 2) await put(hi % 4 === 1 ? 'nat/tree_oak' : 'nat/tree_default', sx * 7.6, z - 5.2, hi, 3.6, g, { solid: .6 });
    else await put('nat/plant_bushLarge', sx * 7.4, z - 5, hi, 3.5, g);
  }
  // cột đèn
  for (let z = 21; z > -100; z -= 14) for (const sx of [-1, 1]) { box(.14, 4.4, .14, '#3b3f47', sx * 6.45, 2.2, z, g); box(1.1, .1, .14, '#3b3f47', sx * 5.95, 4.4, z, g); const lm = mat('#fff7d6', { emissive: '#ffd27a', emissiveIntensity: .6 }); const l = box(.45, .14, .3, lm, sx * 5.5, 4.33, z, g); LAMPS.push({ set intensity(v) { lm.emissiveIntensity = v; }, userData: { on: 4, off: .4 } }); if (Math.abs(z - 7) < 1 || Math.abs(z + 7) < 1) { const pl = new THREE.PointLight('#ffc977', 0, 14, 1.4); pl.position.set(sx * 5.5, 4.0, z); g.add(pl); LAMPS.push({ set intensity(v) { pl.intensity = v; }, userData: { on: 30, off: 0 } }); } }
  // đồi xa + hàng cây cuối phố
  for (let i = 0; i < 26; i++) { const r = rng(40 + i); const x = (r() - .5) * 160, z = -115 - r() * 40; await put(r() < .5 ? 'nat/tree_pineTallA' : 'nat/tree_default', x, z, r() * 6, 5 + r() * 3, g); }
}
async function buildCho() {
  const ox = SETX.cho; const g = new THREE.Group(); g.position.x = ox; S.add(g);
  const stone = canvasTex(256, 256, (c, w, h) => { c.fillStyle = '#c9b99a'; c.fillRect(0, 0, w, h); const r = rng(9); for (let y = 0; y < h; y += 32) for (let x = (y / 32 % 2) * 16; x < w; x += 32) { c.fillStyle = `hsl(35,${20 + r() * 15}%,${62 + r() * 12}%)`; c.fillRect(x + 1, y + 1, 30, 30); } }, [40, 40]);
  const gr = new THREE.Mesh(new THREE.PlaneGeometry(200, 200), new THREE.MeshStandardMaterial({ map: stone, roughness: 1 })); gr.rotation.x = -Math.PI / 2; gr.receiveShadow = true; g.add(gr);
  // dãy nhà phía sau chợ
  for (let i = -4; i <= 4; i++) await put('city/building-type-' + HOUSES[(i + 10) * 3 % 21], i * 9, -16, 0, 6.2, g, { hue: HUES[(i + 9) % 7] });
  for (let i = -5; i <= 5; i += 2) await put('nat/tree_oak', i * 4.6, -9.5, i, 3.4, g);
  // sạp hàng: bàn + mái bạt sọc + rau củ + thùng
  const stripe = (c1, c2) => canvasTex(128, 64, (c, w, h) => { for (let x = 0; x < w; x += 16) { c.fillStyle = (x / 16) % 2 ? c1 : c2; c.fillRect(x, 0, 16, h); } c.fillStyle = 'rgba(0,0,0,.15)'; c.fillRect(0, h - 8, w, 8); });
  const STALLS = [[0, 0, '#e8463c'], [-8, 1.5, '#2f7de1'], [8, 1.5, '#f2a516'], [-15, 3, '#2fb37a'], [15, 3, '#e8463c']];
  for (const [x, z, col] of STALLS) {
    box(3.6, .12, 1.6, '#9b6b3e', x, .95, z + .6, g); for (const dx of [-1.6, 1.6]) for (const dz of [-.1, 1.3]) box(.12, .95, .12, '#7a5230', x + dx, .47, z + dz, g);
    for (const dx of [-1.9, 1.9]) for (const dz of [-.4, 1.9]) box(.1, 2.6, .1, '#e9e2d2', x + dx, 1.3, z + dz, g);
    const aw = new THREE.Mesh(new THREE.BoxGeometry(4.2, .08, 2.8), new THREE.MeshStandardMaterial({ map: stripe(col, '#fbf6ea'), roughness: .8 })); aw.position.set(x, 2.65, z + .75); aw.rotation.x = .12; aw.castShadow = true; g.add(aw);
    const fr = new THREE.Mesh(new THREE.BoxGeometry(4.2, .4, .05), new THREE.MeshStandardMaterial({ map: stripe(col, '#fbf6ea') })); fr.position.set(x, 2.38, z + 2.1); g.add(fr);
    // rau củ: rổ + quả
    const r = rng(x * 7 + 11); for (let b = 0; b < 4; b++) { const bx = x - 1.3 + b * .87; box(.7, .18, .6, '#c89b5c', bx, 1.1, z + .6, g); const fc = ['#3fa34d', '#e94b3c', '#f6c431', '#8a4fbf', '#f08a24'][Math.floor(r() * 5)];
      for (let q = 0; q < 6; q++) { const s = new THREE.Mesh(new THREE.SphereGeometry(.11, 10, 8), mat(fc, { roughness: .6 })); s.position.set(bx - .22 + (q % 3) * .22, 1.27 + Math.floor(q / 3) * .1, z + .5 + Math.floor(q / 3) * .18); s.castShadow = true; g.add(s); } }
    await put('pir/crate', x - 2.6, z + .2, .3, .75, g); await put('pir/barrel', x + 2.6, z, 0, .6, g);
    SOLID.push([ox + x, z + .6, 2.0]);
  }
  for (const [x, z] of [[-3.2, 3.6], [3.4, 4.2], [-11, 5], [11.5, 5.5]]) await put('pir/crate', x, z, x, .7, g);
  await put('fur/pottedPlant', -2.6, -2, 0, 2.4, g);
}
// vịt khối (tự dựng, cùng phong cách khối vuông)
function buildDuck() { const root = new THREE.Group(); const w = mat('#fbfbf6'), o = mat('#f59f1b'); const body = box(.5, .36, .7, w, 0, .42, 0, root); const neck = new THREE.Group(); neck.position.set(0, .55, .25); root.add(neck); box(.26, .34, .26, w, 0, .17, 0, neck); const head = box(.3, .28, .32, w, 0, .42, .04, neck); box(.2, .07, .2, o, 0, .38, .25, neck); box(.04, .06, .02, '#111', .1, .48, .17, neck); box(.04, .06, .02, '#111', -.1, .48, .17, neck); const lL = box(.08, .26, .08, o, .12, .13, 0, root), lR = box(.08, .26, .08, o, -.12, .13, 0, root); box(.3, .12, .3, w, 0, .5, -.38, root).rotation.x = -.5; root.traverse(m => { if (m.isMesh) m.castShadow = true; }); S.add(root); return { root, neck, lL, lR }; }
// ===== phòng khách nhà Bin (bộ furniture-kit), mặt mở về +z cho máy quay
SETX.phong = 800;
async function buildPhong() {
  const ox = SETX.phong; const g = new THREE.Group(); g.position.x = ox; S.add(g); const F = 2.1;
  const wood = canvasTex(256, 256, (c, w, h) => { const r = rng(21); for (let y = 0; y < h; y += 32) { c.fillStyle = `hsl(28,${45 + r() * 10}%,${46 + r() * 8}%)`; c.fillRect(0, y, w, 31); c.fillStyle = 'rgba(60,30,10,.35)'; c.fillRect(0, y + 31, w, 1); c.fillRect(Math.floor(r() * w), y, 2, 32); } }, [4, 4]);
  const fl = new THREE.Mesh(new THREE.PlaneGeometry(10, 9), new THREE.MeshStandardMaterial({ map: wood, roughness: .7 })); fl.rotation.x = -Math.PI / 2; fl.position.set(0, 0, 0); fl.receiveShadow = true; g.add(fl);
  const wallT = canvasTex(256, 256, (c, w, h) => { c.fillStyle = '#f6d98b'; c.fillRect(0, 0, w, h); c.fillStyle = 'rgba(255,255,255,.18)'; for (let x = 0; x < w; x += 32) c.fillRect(x, 0, 12, h); }, [6, 2]);
  const wm = new THREE.MeshStandardMaterial({ map: wallT, roughness: .95 });
  const back = new THREE.Mesh(new THREE.BoxGeometry(10, 4, .2), wm); back.position.set(0, 2, -4.1); back.receiveShadow = true; g.add(back);
  const left = new THREE.Mesh(new THREE.BoxGeometry(.2, 4, 9), wm); left.position.set(-5, 2, 0); left.receiveShadow = true; g.add(left);
  const right = new THREE.Mesh(new THREE.BoxGeometry(.2, 4, 9), wm); right.position.set(5, 2, 0); right.receiveShadow = true; g.add(right);
  box(10, .5, .25, '#8a5a3a', 0, .25, -3.95, g); box(.25, .5, 9, '#8a5a3a', -4.87, .25, 0, g); box(.25, .5, 9, '#8a5a3a', 4.87, .25, 0, g);
  box(10, .2, 9, '#fff6e6', 0, 4.1, 0, g, { noCast: true });
  // cửa sổ có trời + rèm
  const sky = canvasTex(64, 64, (c, w, h) => { const gr = c.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#6cc3ff'); gr.addColorStop(1, '#d9f3ff'); c.fillStyle = gr; c.fillRect(0, 0, w, h); c.fillStyle = '#8fd17a'; c.fillRect(0, h * .75, w, h * .25); });
  const win = new THREE.Mesh(new THREE.PlaneGeometry(2.6, 1.7), new THREE.MeshBasicMaterial({ map: sky })); win.position.set(1.6, 2.2, -3.99); g.add(win);
  for (const [w, h, x, y] of [[2.8, .12, 1.6, 3.1], [2.8, .12, 1.6, 1.3], [.12, 1.9, .25, 2.2], [.12, 1.9, 2.95, 2.2], [.08, 1.7, 1.6, 2.2], [2.6, .08, 1.6, 2.2]]) box(w, h, .12, '#fbf7ef', x, y, -3.95, g);
  for (const s of [-1, 1]) { const cu = box(.7, 2.4, .1, '#e2574c', 1.6 + s * 1.65, 2.05, -3.88, g); }
  box(3.6, .14, .14, '#6b4a2e', 1.6, 3.3, -3.85, g);
  // tranh treo tường
  const pic = canvasTex(128, 96, (c, w, h) => { c.fillStyle = '#8bd0ff'; c.fillRect(0, 0, w, h); c.fillStyle = '#4caf50'; c.beginPath(); c.moveTo(0, h); c.lineTo(40, 40); c.lineTo(80, h); c.fill(); c.fillStyle = '#2e7d32'; c.beginPath(); c.moveTo(50, h); c.lineTo(95, 30); c.lineTo(128, h); c.fill(); c.fillStyle = '#ffd54f'; c.beginPath(); c.arc(100, 22, 10, 0, 7); c.fill(); });
  box(1.25, .95, .06, '#5d3b22', -2.4, 2.5, -3.97, g); const pm = new THREE.Mesh(new THREE.PlaneGeometry(1.1, .8), new THREE.MeshStandardMaterial({ map: pic })); pm.position.set(-2.4, 2.5, -3.93); g.add(pm);
  // đồ đạc
  await put('fur/rugRectangle', -1.65, 1.9, 0, F, g);
  await put('fur/loungeSofa', -2.63, -2.25, 0, F, g);
  await put('fur/tableCoffee', -.15, .3, 0, F, g);
  await put('fur/cabinetTelevision', 4.6, -1.7, -Math.PI / 2, F, g); await put('fur/televisionModern', 4.3, -.85, -Math.PI / 2, F, g, { y: .65 });
  await put('fur/bookcaseOpen', -4.85, -2.2, Math.PI / 2, F, g); for (let i = 0; i < 3; i++) await put('fur/books', -4.75, -1.95 + i * .25, Math.PI / 2, F, g, { y: .62 + i * .55 });
  await put('fur/pottedPlant', -4.3, -3.4, 0, F, g); await put('fur/pottedPlant', 3.7, -3.4, 1, F, g);
  await put('fur/lampSquareFloor', 3.0, -3.6, 0, F, g);
  await put('fur/loungeChair', 2.6, 1.0, -Math.PI / 2, F, g);
  // đèn trần ấm
  const lp = new THREE.PointLight('#ffd9a0', 6, 12, 1.6); lp.position.set(0, 3.6, -.5); g.add(lp); LAMPS.push({ set intensity(v) { lp.intensity = v; }, userData: { on: 14, off: 6 } });
  const shade = box(.9, .25, .9, mat('#fff3d6', { emissive: '#ffd58a', emissiveIntensity: .8 }), 0, 3.9, -.5, g, { noCast: true });
}
