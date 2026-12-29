// ===== DỰNG THẾ GIỚI =====
const PAL = ['#ff6b6b','#4dabf7','#51cf66','#fcc419','#cc5de8','#ff922b','#20c997','#f06595','#748ffc','#94d82d'];
function canvasTex(w, h, draw) { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t; }
function mat(c, o = {}) { return new THREE.MeshLambertMaterial(Object.assign({ color: c }, o)); }
function box(w, h, d, c, x = 0, y = 0, z = 0, parent) { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), Array.isArray(c) ? c : (c.isMaterial ? c : mat(c))); m.position.set(x, y, z); m.castShadow = true; m.receiveShadow = true; if (parent) parent.add(m); return m; }
/*FACE_AND_CHAR*/
const SPECS = {
  bin: { shirt: '#4dabf7', pants: '#495057', hair: '#5c3a21', scale: .82, blush: 1 },
  mom: { shirt: '#e64980', pants: '#343a40', hair: '#2b1d14', bun: 1 },
  ong: { shirt: '#212529', pants: '#212529', tie: '#e0a800', hat: 1, stache: 1, scale: 1.12, wide: 1 },
  tu: { shirt: '#2f9e44', pants: '#5c3a21', apron: '#f1f3f5', hair: '#868e96', bun: 1 },
  huong: { shirt: '#f783ac', pants: '#7048e8', hair: '#3b2414', long: 1, blush: 1 },
  bay: { shirt: '#20c997', pants: '#343a40', hair: '#212529' },
  giao: { shirt: '#f8f9fa', pants: '#1c7ed6', hair: '#2b1d14', long: 1, glasses: 1 },
  phuc: { shirt: '#ff922b', pants: '#364fc7', hair: '#212529', scale: .74 },
  kid1: { shirt: '#94d82d', pants: '#495057', hair: '#a0522d', scale: .74 },
  kid2: { shirt: '#cc5de8', pants: '#495057', hair: '#212529', scale: .72, long: 1 },
  buy1: { shirt: '#9775fa', pants: '#343a40', hair: '#495057' },
  buy2: { shirt: '#ffa94d', pants: '#1c7ed6', hair: '#212529', long: 1 },
  man1: { shirt: '#fab005', pants: '#1864ab', cap: '#e03131' },
  bo: { shirt: '#1971c2', pants: '#343a40', cap: '#f8f9fa', skin: '#e8b98a' },
  binnho: { shirt: '#4dabf7', pants: '#495057', hair: '#5c3a21', scale: .64, blush: 1 },
};
const CROWD = [];
let DUCK, PAPERS = [], BELL, LAMP, LAMPL, NIGHT_L = [], FLYHAT;

function makeDuck() {
  const g = new THREE.Group(); const w = mat('#f8f9fa'), o = mat('#ff922b');
  box(1.1, .8, 1.5, w, 0, .9, 0, g); box(.5, .4, .4, w, 0, 1.1, -.85, g);
  const neck = new THREE.Group(); neck.position.set(0, 1.1, .6); g.add(neck);
  box(.42, .9, .42, w, 0, .45, 0, neck); const head = new THREE.Group(); head.position.set(0, .95, .05); neck.add(head);
  box(.6, .55, .6, w, 0, 0, 0, head); box(.12, .12, .05, mat('#1c1c1c'), .2, .08, .31, head); box(.12, .12, .05, mat('#1c1c1c'), -.2, .08, .31, head);
  const bk1 = box(.36, .1, .36, o, 0, -.1, .42, head), bk2 = box(.32, .08, .32, o, 0, -.2, .38, head);
  const lL = box(.12, .5, .12, o, -.25, .25, 0, g), lR = box(.12, .5, .12, o, .25, .25, 0, g);
  box(.3, .06, .4, o, -.25, .03, .1, g); box(.3, .06, .4, o, .25, .03, .1, g);
  const rau = new THREE.Group(); rau.visible = false; head.add(rau); rau.position.set(0, -.15, .65); box(.5, .14, .14, mat('#2f9e44'), 0, 0, 0, rau); box(.14, .35, .14, mat('#51cf66'), .15, .15, 0, rau);
  g.scale.setScalar(.9); S.add(g);
  return { root: g, neck, head, bk2, lL, lR, rau };
}
function addProps(c) {
  const dep = box(.5, .14, 1.0, '#e8590c', 0, -1.55, .2, c.armR); dep.visible = false; c.dep = dep;
  const rau = new THREE.Group(); rau.visible = false; c.armR.add(rau); rau.position.set(0, -1.6, .2); box(.25, .9, .25, mat('#2f9e44'), 0, .3, 0, rau); box(.6, .4, .5, mat('#51cf66'), 0, .8, 0, rau); c.rau = rau;
  const keys = new THREE.Group(); keys.visible = false; c.armR.add(keys); keys.position.set(0, -1.6, .3); box(.5, .08, .12, mat('#ffd43b'), 0, 0, 0, keys); box(.2, .2, .08, mat('#ffd43b'), -.3, 0, 0, keys); c.keys = keys;
  const brd = new THREE.Group(); brd.visible = false; c.body.add(brd); brd.position.set(0, 3.4, 0);
  const bt = canvasTex(256, 128, g => { g.fillStyle = '#2b3a2b'; g.fillRect(0, 0, 256, 128); g.fillStyle = '#fff'; g.font = '800 30px BVP'; g.textAlign = 'center'; g.fillText('NHÀ ÔNG TỐI', 128, 52); g.fillText('TRẢ HẾT NHÀ', 128, 96); });
  const bp = new THREE.Mesh(new THREE.PlaneGeometry(2.6, 1.3), new THREE.MeshLambertMaterial({ map: bt, side: THREE.DoubleSide })); brd.add(bp); bp.rotation.y = Math.PI; c.brd = brd;
}


function buildSea() {
  const g = new THREE.Group(); SETS.bien = g; g.position.x = 5400; S.add(g);
  const wt = canvasTex(256, 256, c => { c.fillStyle = '#1b3a6b'; c.fillRect(0, 0, 256, 256); c.strokeStyle = 'rgba(160,200,255,.35)'; c.lineWidth = 4; for (let y = 8; y < 256; y += 24) { c.beginPath(); for (let x = 0; x <= 256; x += 8) c.lineTo(x, y + Math.sin(x / 20 + y) * 4); c.stroke(); } });
  wt.wrapS = wt.wrapT = THREE.RepeatWrapping; wt.repeat.set(20, 20);
  const sea = new THREE.Mesh(new THREE.PlaneGeometry(400, 400), new THREE.MeshLambertMaterial({ map: wt })); sea.rotation.x = -Math.PI / 2; sea.receiveShadow = true; g.add(sea); g.userData.sea = wt;
  const boat = new THREE.Group(); g.add(boat); g.userData.boat = boat;
  box(5, 1.6, 14, '#8b4513', 0, .8, 0, boat); box(5.4, .3, 14.4, '#f8f9fa', 0, 1.7, 0, boat); box(3.6, 2.6, 3.6, '#f1f3f5', 0, 3.1, -3.5, boat);
  box(.25, 9, .25, '#6b4f2a', 0, 6, 2.5, boat); box(4, .1, .1, '#6b4f2a', 0, 9, 2.5, boat);
  const lm = new THREE.Mesh(new THREE.BoxGeometry(.5, .5, .5), new THREE.MeshBasicMaterial({ color: '#ffe066' })); lm.position.set(0, 4.7, -3.5); boat.add(lm);
  const pl = new THREE.PointLight('#ffd27a', 25, 18, 2); pl.position.set(0, 4.6, -1.6); boat.add(pl);
  const moon = new THREE.Mesh(new THREE.SphereGeometry(5, 20, 16), new THREE.MeshBasicMaterial({ color: '#fff3bf' })); moon.position.set(-40, 38, -120); g.add(moon);
}
function buildWorld0() {
  const r = rng(77);
  const ground = (w, d, c1, c2, n) => canvasTex(512, 512, (g) => { const s = 512 / n; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { g.fillStyle = (i + j) % 2 ? c1 : c2; g.fillRect(i * s, j * s, s, s); } g.strokeStyle = 'rgba(0,0,0,.06)'; g.lineWidth = 2; for (let i = 0; i <= n; i++) { g.beginPath(); g.moveTo(i * s, 0); g.lineTo(i * s, 512); g.moveTo(0, i * s); g.lineTo(512, i * s); g.stroke(); } });
  const plane = (grp, w, d, tex, rep, y = 0) => { tex.wrapS = tex.wrapT = THREE.RepeatWrapping; tex.repeat.set(rep, rep * d / w); const m = new THREE.Mesh(new THREE.PlaneGeometry(w, d), new THREE.MeshLambertMaterial({ map: tex })); m.rotation.x = -Math.PI / 2; m.position.y = y; m.receiveShadow = true; grp.add(m); return m; };
  const winTex = canvasTex(64, 64, g => { g.fillStyle = '#9bd3ff'; g.fillRect(0, 0, 64, 64); g.fillStyle = 'rgba(255,255,255,.6)'; g.fillRect(6, 6, 18, 52); g.strokeStyle = '#fff'; g.lineWidth = 6; g.strokeRect(3, 3, 58, 58); g.beginPath(); g.moveTo(32, 0); g.lineTo(32, 64); g.stroke(); });
  const winM = new THREE.MeshLambertMaterial({ map: winTex });
  const house = (grp, x, z, w, h, d, c, ry = 0) => { const hg = new THREE.Group(); hg.position.set(x, 0, z); hg.rotation.y = ry; grp.add(hg); box(w, h, d, c, 0, h / 2, 0, hg); box(w + .6, .6, d + .6, '#495057', 0, h + .3, 0, hg); for (let fy = 2.2; fy < h - 1; fy += 3) for (let fx = -w / 2 + 1.6; fx < w / 2 - 1; fx += 2.6) { const wm = new THREE.Mesh(new THREE.PlaneGeometry(1.4, 1.6), winM); wm.position.set(fx, fy, d / 2 + .02); hg.add(wm); } box(1.6, 2.6, .1, '#8b5a2b', 0, 1.3, d / 2 + .04, hg); return hg; };
  const tree = (grp, x, z, s = 1) => { box(.6 * s, 2.4 * s, .6 * s, '#8b5a2b', x, 1.2 * s, z, grp); box(2.6 * s, 2.2 * s, 2.6 * s, '#40c057', x, 3.4 * s, z, grp); box(1.8 * s, 1.4 * s, 1.8 * s, '#51cf66', x, 4.9 * s, z, grp); };
  const lamp = (grp, x, z) => { box(.25, 5, .25, '#343a40', x, 2.5, z, grp); box(.7, .5, .7, '#ffe066', x, 5.2, z, grp); };
  // QUẢNG TRƯỜNG
  { const g = new THREE.Group(); SETS.square = g; g.position.x = 3000; S.add(g);
    plane(g, 120, 120, ground(0, 0, '#d9d4c7', '#cfc9ba', 8), 10);
    const cols = ['#ffd8a8', '#a5d8ff', '#ffc9c9', '#b2f2bb', '#e5dbff', '#fff3bf'];
    for (let i = 0; i < 9; i++) house(g, -32 + i * 8, -26 - (i % 2) * 2, 7, 9 + (i % 3) * 3, 6, cols[i % 6]);
    for (let i = 0; i < 6; i++) { house(g, -26, -14 + i * 8, 7, 8 + (i % 2) * 3, 6, cols[(i + 2) % 6], Math.PI / 2); house(g, 26, -14 + i * 8, 7, 8 + (i % 3) * 2, 6, cols[(i + 4) % 6], -Math.PI / 2); }
    // bục
    box(14, 2.2, 7, '#a0522d', 0, 1.1, -9, g); box(14.4, .25, 7.4, '#7f3f1d', 0, 2.25, -9, g);
    for (let k = 0; k < 3; k++) box(3, .7, .9, '#8b4513', 0, .35 + k * .7 - .0, -4.8 - k * .9, g);
    box(1.4, 1.8, 1, '#5c2e10', -4.5, 3.1, -10.6, g);
    const banner = canvasTex(512, 128, (c) => { c.fillStyle = '#c92a2a'; c.fillRect(0, 0, 512, 128); c.fillStyle = '#ffe066'; c.font = '800 54px BVP'; c.textAlign = 'center'; c.fillText(SPEC.banner || 'THỊ TRẤN', 256, 84); });
    const bn = new THREE.Mesh(new THREE.PlaneGeometry(11, 2.75), new THREE.MeshLambertMaterial({ map: banner })); bn.position.set(0, 7.8, -12.3); g.add(bn);
    box(.3, 7, .3, '#343a40', -5.7, 3.5, -12.4, g); box(.3, 7, .3, '#343a40', 5.7, 3.5, -12.4, g);
    // tấm hộp thuế
    const bx = box(1.6, 1.4, 1.2, '#e0a800', 0, 3.0, -6.6, g); bx.name = 'taxbox'; bx.visible = false; g.userData.taxbox = bx;
    tree(g, -18, 8, 1.2); tree(g, 18, 10, 1.2); tree(g, -16, -18); tree(g, 16, -18); lamp(g, -9, 4); lamp(g, 9, 4); lamp(g, -9, 16); lamp(g, 9, 16);
    // dân
    const rr = rng(9);
    for (let i = 0; i < 26; i++) {
      const row = Math.floor(i / 7), col = i % 7;
      const spec = { shirt: PAL[i % PAL.length], pants: ['#343a40', '#1864ab', '#5c3a21', '#495057'][i % 4], hair: rr() < .8 ? ['#212529', '#5c3a21', '#868e96', '#a0522d'][i % 4] : null, long: rr() < .3, cap: rr() < .2 ? PAL[(i + 3) % PAL.length] : null, scale: .9 + rr() * .2, skin: ['#f6d29b', '#e8b98a', '#f9dcb5'][i % 3] };
      const c = makeChar(spec); c.set = 'square'; c.home = [-9 + col * 3 + (row % 2) * 1.4 + (rr() - .5) * .8, 2 + row * 3.2 + (rr() - .5) * .8]; c.ph = rr() * 6.28; c.dir = rr() < .5 ? 1 : -1; CROWD.push(c);
    }
  }
  // CHỢ
  { const g = new THREE.Group(); SETS.market = g; g.position.x = 3300; S.add(g);
    plane(g, 80, 80, ground(0, 0, '#c8bfae', '#bdb3a1', 8), 8);
    const awn = canvasTex(128, 64, c => { for (let i = 0; i < 8; i++) { c.fillStyle = i % 2 ? '#fff' : '#e03131'; c.fillRect(i * 16, 0, 16, 64); } });
    const stall = (x, z, cl) => { box(5, 1.6, 2.4, '#a0703c', x, .8, z, g); const a = new THREE.Mesh(new THREE.BoxGeometry(5.6, .2, 3.2), [mat('#e03131'), mat('#e03131'), new THREE.MeshLambertMaterial({ map: awn }), mat('#e03131'), mat('#e03131'), mat('#e03131')]); a.position.set(x, 4.6, z + .4); a.rotation.x = .18; a.castShadow = true; g.add(a); box(.2, 4.4, .2, '#6b4f2a', x - 2.6, 2.2, z + 1.1, g); box(.2, 4.4, .2, '#6b4f2a', x + 2.6, 2.2, z + 1.1, g); for (let k = 0; k < 5; k++) box(.7, .25, .3, cl, x - 1.8 + k * .9, 1.75, z + .3, g); };
    stall(0, -2, '#74a9cf'); stall(-8, -3, '#ffa94d'); stall(8, -3, '#8ce99a'); stall(-15, -1, '#ff8787'); stall(15, -1, '#ffd43b');
    house(g, -10, -14, 8, 9, 6, '#ffe8cc'); house(g, 0, -15, 8, 11, 6, '#d0ebff'); house(g, 10, -14, 8, 9, 6, '#fff0f6');
    const sign = canvasTex(256, 96, c => { c.fillStyle = '#fff9db'; c.fillRect(0, 0, 256, 96); c.fillStyle = '#212529'; c.font = '800 44px BVP'; c.textAlign = 'center'; c.fillText('CÁ TƯƠI', 128, 64); });
    const sp = new THREE.Mesh(new THREE.PlaneGeometry(2.4, .9), new THREE.MeshLambertMaterial({ map: sign })); sp.position.set(0, 2.5, -.75); g.add(sp);
  }
  // CÔNG VIÊN
  { const g = new THREE.Group(); SETS.park = g; g.position.x = 3600; S.add(g);
    plane(g, 80, 80, ground(0, 0, '#8ce99a', '#7bd88a', 10), 8);
    box(4.6, .3, 1.4, '#a0703c', 0, 1.25, -.2, g); box(4.6, 1.2, .25, '#a0703c', 0, 2.0, -.85, g); box(.3, 1.2, 1.2, '#495057', -2, .6, -.2, g); box(.3, 1.2, 1.2, '#495057', 2, .6, -.2, g);
    tree(g, -6, -4, 1.3); tree(g, 6, -5, 1.1); tree(g, -12, -10, 1.4); tree(g, 12, -9);
    house(g, 9, -16, 8, 7, 6, '#ffdeeb'); lamp(g, -4, 2);
    const ts = canvasTex(256, 96, c => { c.fillStyle = '#5f3dc4'; c.fillRect(0, 0, 256, 96); c.fillStyle = '#fff'; c.font = '800 40px BVP'; c.textAlign = 'center'; c.fillText('TRÀ SỮA', 128, 62); });
    const tp = new THREE.Mesh(new THREE.PlaneGeometry(4, 1.5), new THREE.MeshLambertMaterial({ map: ts })); tp.position.set(9, 6, -12.9); g.add(tp);
  }
  // NGÕ + GÁNH CHÈ
  { const g = new THREE.Group(); SETS.ngo = g; g.position.x = 3900; S.add(g);
    plane(g, 80, 80, ground(0, 0, '#c9c1b1', '#bfb6a5', 10), 10);
    house(g, -8, -6, 7, 8, 8, '#ffe8cc', Math.PI / 2); house(g, -8, 4, 7, 9, 8, '#e3fafc', Math.PI / 2); house(g, 8, -6, 7, 9, 8, '#fff4e6', -Math.PI / 2); house(g, 8, 4, 7, 8, 8, '#f3f0ff', -Math.PI / 2); house(g, 0, -14, 10, 9, 6, '#ffe3e3');
    const st = new THREE.Group(); st.position.set(.8, 0, -3.2); g.add(st); g.userData.stall = st;
    box(3.6, 1.5, 1.6, '#a0703c', 0, .75, 0, st);
    const pot = new THREE.Mesh(new THREE.CylinderGeometry(.6, .5, .8, 18), mat('#868e96')); pot.position.set(-.9, 1.9, 0); pot.castShadow = true; st.add(pot);
    for (let k = 0; k < 4; k++) { const b = new THREE.Mesh(new THREE.CylinderGeometry(.3, .2, .24, 14), mat(['#f8f9fa', '#ffe066', '#b2f2bb', '#ffc9c9'][k])); b.position.set(.2 + k * .38, 1.63, .2); st.add(b); }
    const cs = canvasTex(256, 96, c => { c.fillStyle = '#e8590c'; c.fillRect(0, 0, 256, 96); c.fillStyle = '#fff'; c.font = '800 52px BVP'; c.textAlign = 'center'; c.fillText('CHÈ', 128, 68); });
    const cp = new THREE.Mesh(new THREE.PlaneGeometry(2.2, .82), new THREE.MeshLambertMaterial({ map: cs })); cp.position.set(0, .9, .81); st.add(cp);
    box(.8, .7, .8, '#ced4da', -2.4, .35, 1.4, st); lamp(g, 4, -2);
  }
  // PHÒNG NGỦ
  { const g = new THREE.Group(); SETS.phong = g; g.position.x = 4200; S.add(g);
    plane(g, 30, 30, ground(0, 0, '#d8b48a', '#cfa97e', 12), 3);
    box(16, 9, .4, '#fff3bf', 0, 4.5, -4, g); box(.4, 9, 12, '#ffe8a3', -6, 4.5, 2, g);
    box(5.4, 1.1, 2.8, '#8b5a2b', 0, .55, -1.6, g); box(5.2, .4, 2.6, '#f8f9fa', 0, 1.3, -1.6, g); box(1.4, .4, 2.0, '#ffffff', -2, 1.65, -1.6, g); box(3.4, .3, 2.7, '#748ffc', 1.0, 2.35, -1.6, g);
    const wm = new THREE.Mesh(new THREE.PlaneGeometry(3, 2.4), new THREE.MeshBasicMaterial({ color: '#ffd8a8' })); wm.position.set(3.5, 5, -3.78); g.add(wm);
  }
  // HẦM THÓC
  { const g = new THREE.Group(); SETS.cellar = g; g.position.x = 4500; S.add(g);
    plane(g, 40, 40, ground(0, 0, '#5c4a3a', '#544335', 8), 4);
    box(24, 10, .4, '#6b5b4b', 0, 5, -5, g); box(.4, 10, 14, '#62523f', -8, 5, 2, g); box(.4, 10, 14, '#62523f', 8, 5, 2, g);
    const full = new THREE.Group(); g.add(full); g.userData.full = full;
    for (let i = 0; i < 7; i++) for (let j = 0; j < 4; j++) for (let k = 0; k < 2; k++) box(1.6, 1.1, 1.1, j % 2 ? '#e9d8a6' : '#dfc890', -5.4 + i * 1.8, .55 + j * 1.1, -3.8 + k * 1.2, full);
    const empty = new THREE.Group(); g.add(empty); g.userData.empty = empty;
    box(1.6, 1.1, 1.1, '#dfc890', -1, .55, -3.6, empty); box(1.4, .5, 1.2, '#cdb47a', 1.2, .25, -3.4, empty);
    const rat = new THREE.Group(); g.add(rat); g.userData.rat = rat; box(.9, .5, .5, '#868e96', 0, .25, 0, rat); box(.4, .4, .4, '#adb5bd', .55, .4, 0, rat); box(.12, .25, .12, '#f783ac', .6, .7, .14, rat); box(.12, .25, .12, '#f783ac', .6, .7, -.14, rat); box(.8, .06, .06, '#f783ac', -.8, .2, 0, rat);
    const lb = box(.5, .5, .5, '#ffe066', 0, 8.5, 0, g); lb.material = new THREE.MeshBasicMaterial({ color: '#ffe066' });
  }
  // NHÀ TÙ
  { const g = new THREE.Group(); SETS.jail = g; g.position.x = 4800; S.add(g);
    plane(g, 30, 30, ground(0, 0, '#868e96', '#7d858c', 10), 3);
    const brick = canvasTex(256, 256, c => { c.fillStyle = '#a9a39a'; c.fillRect(0, 0, 256, 256); c.strokeStyle = '#8a847b'; c.lineWidth = 4; for (let y = 0; y < 256; y += 32) { c.beginPath(); c.moveTo(0, y); c.lineTo(256, y); c.stroke(); for (let x = (y / 32) % 2 ? 0 : 32; x < 256; x += 64) { c.beginPath(); c.moveTo(x, y); c.lineTo(x, y + 32); c.stroke(); } } });
    brick.wrapS = brick.wrapT = THREE.RepeatWrapping; brick.repeat.set(3, 2);
    const wl = new THREE.Mesh(new THREE.PlaneGeometry(16, 10), new THREE.MeshLambertMaterial({ map: brick })); wl.position.set(0, 5, -3); g.add(wl);
    box(3, .8, 1.6, '#5c4a3a', -2.4, .4, -2, g);
    for (let i = -6; i <= 6; i++) { const b = new THREE.Mesh(new THREE.CylinderGeometry(.09, .09, 9, 8), mat('#3b5bdb')); b.position.set(i * .62, 4.5, 1.6); b.castShadow = true; g.add(b); }
    box(8.4, .3, .3, '#3b5bdb', 0, 2.2, 1.6, g); box(8.4, .3, .3, '#3b5bdb', 0, 6.8, 1.6, g);
  }
}


function buildWorld() {
  const ground = (c1, c2, n) => canvasTex(512, 512, (g) => { const s = 512 / n; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { g.fillStyle = (i + j) % 2 ? c1 : c2; g.fillRect(i * s, j * s, s, s); } });
  const plane = (grp, w, d, tex, rep, y = 0) => { tex.wrapS = tex.wrapT = THREE.RepeatWrapping; tex.repeat.set(rep, rep * d / w); const m = new THREE.Mesh(new THREE.PlaneGeometry(w, d), new THREE.MeshLambertMaterial({ map: tex })); m.rotation.x = -Math.PI / 2; m.position.y = y; m.receiveShadow = true; grp.add(m); return m; };
  const house = (grp, id, x, z, w, h, d, c, ry, rows = 2) => {
    const hg = new THREE.Group(); hg.position.set(x, 0, z); hg.rotation.y = ry; grp.add(hg);
    box(w, h, d, c, 0, h / 2, 0, hg); box(w + .8, .7, d + .8, '#495057', 0, h + .35, 0, hg); box(w * .6, .9, d * .5, '#5c3a21', 0, h + 1.1, 0, hg);
    const wm = new THREE.MeshLambertMaterial({ color: '#28324a', emissive: '#ffc95e', emissiveIntensity: 0 });
    const wins = [];
    for (let r = 0; r < rows; r++) for (let fx = -w / 2 + 1.7; fx < w / 2 - 1.2; fx += 2.8) { if (r === 0 && Math.abs(fx) < 1.3) continue; const m = new THREE.Mesh(new THREE.PlaneGeometry(1.5, 1.7), wm); m.position.set(fx, 2.4 + r * 3.2, d / 2 + .03); hg.add(m); wins.push(m); box(1.8, .18, .2, '#f1f3f5', fx, 1.45 + r * 3.2, d / 2 + .1, hg); }
    const door = box(1.7, 2.8, .12, '#8b5a2b', 0, 1.4, d / 2 + .05, hg);
    const dm = new THREE.MeshLambertMaterial({ color: '#1f2433', emissive: '#ffc95e', emissiveIntensity: 0 }); const dw = new THREE.Mesh(new THREE.PlaneGeometry(1.2, .6), dm); dw.position.set(0, 2.5, d / 2 + .13); hg.add(dw);
    box(3, .35, 1.2, '#868e96', 0, .17, d / 2 + .6, hg);
    const gl = new THREE.PointLight('#ffc95e', 0, 14, 2); gl.position.set(0, 3, d / 2 + 2.5); hg.add(gl);
    HOUSE[id] = { wm, dm, gl, hg, curt: [] };
    return hg;
  };
  // PHỐ
  { const g = new THREE.Group(); SETS.pho = g; g.position.x = 0; S.add(g);
    plane(g, 140, 80, ground('#5f5a52', '#57524b', 10), 14);
    const road = new THREE.Mesh(new THREE.PlaneGeometry(140, 8), mat('#3d3a36')); road.rotation.x = -Math.PI / 2; road.position.y = .02; road.receiveShadow = true; g.add(road);
    house(g, 'n2', -26, -10, 8, 8, 6, '#ffd8a8', 0);
    house(g, 'tu', -16, -10, 8, 7.5, 6, '#b2f2bb', 0);
    house(g, 'bin', -6, -9, 7, 7, 6, '#ffe8cc', 0);
    house(g, 'huong', 4, -10, 8, 8.5, 6, '#ffc9c9', 0);
    house(g, 'giao', 14, -10, 8, 7.5, 6, '#d0ebff', 0);
    const og = house(g, 'ong', -4, 9, 13, 10, 6, '#e5dbff', Math.PI, 3);
    // rèm nhà ông
    for (const m of og.children.filter(o => o.isMesh && o.material === HOUSE.ong.wm)) {
      for (const sd of [-1, 1]) { const cu = new THREE.Mesh(new THREE.PlaneGeometry(.8, 1.8), mat('#a61e4d')); cu.position.set(m.position.x + sd * .38, m.position.y, m.position.z + .05); og.add(cu); HOUSE.ong.curt.push({ m: cu, x0: m.position.x + sd * .38, sd }); }
    }
    box(.5, 3.6, .5, '#ced4da', -10, 1.8, 7, g); box(.5, 3.6, .5, '#ced4da', 2, 1.8, 7, g);
    house(g, 'n1', 10, 10, 8, 8, 6, '#fff3bf', Math.PI);
    // tháp chuông
    box(4, 14, 4, '#adb5bd', 26, 7, -6, g); box(5, .6, 5, '#868e96', 26, 14.3, -6, g); box(4.6, 3.4, 4.6, '#c92a2a', 26, 17.3, -6, g);
    const piv = new THREE.Group(); piv.position.set(26, 14.2, -3.3); g.add(piv);
    const bell = new THREE.Mesh(new THREE.CylinderGeometry(.6, 1.2, 1.8, 18, 1, true), new THREE.MeshLambertMaterial({ color: '#e0a800', side: THREE.DoubleSide })); bell.position.y = -1.1; piv.add(bell); BELL = piv;
    // bảng giữa phố
    const bt = canvasTex(512, 256, c => { c.fillStyle = '#2b3a2b'; c.fillRect(0, 0, 512, 256); c.strokeStyle = '#8b5a2b'; c.lineWidth = 16; c.strokeRect(0, 0, 512, 256); c.fillStyle = '#fff'; c.font = '800 54px BVP'; c.textAlign = 'center'; c.fillText('NHÀ ÔNG TỐI', 256, 110); c.fillText('→ TRẢ HẾT NHÀ', 256, 190); });
    const bd = new THREE.Group(); bd.position.set(4.4, 0, 2.2); bd.rotation.y = Math.PI; g.add(bd); g.userData.board = bd;
    box(.2, 2.6, .2, '#6b4f2a', -1.5, 1.3, 0, bd); box(.2, 2.6, .2, '#6b4f2a', 1.5, 1.3, 0, bd);
    const bp = new THREE.Mesh(new THREE.PlaneGeometry(3.6, 1.8), new THREE.MeshLambertMaterial({ map: bt })); bp.position.set(0, 3.2, .12); bd.add(bp); box(3.8, 2, .1, '#5c3a21', 0, 3.2, 0, bd);
    for (const lx of [-12, 0, 12]) { box(.25, 5.5, .25, '#343a40', lx, 2.75, 4.6, g); const lm = new THREE.Mesh(new THREE.BoxGeometry(.7, .5, .7), new THREE.MeshBasicMaterial({ color: '#ffe8a3' })); lm.position.set(lx, 5.6, 4.6); g.add(lm); const pl = new THREE.PointLight('#ffe0a0', 0, 16, 2); pl.position.set(lx, 5.2, 4); g.add(pl); NIGHT_L.push(pl); }
    const rr = rng(5);
    for (let i = 0; i < 14; i++) { const c = makeChar({ shirt: PAL[i % PAL.length], pants: ['#343a40', '#1864ab', '#5c3a21'][i % 3], hair: ['#212529', '#5c3a21', '#868e96'][i % 3], long: rr() < .3, scale: .88 + rr() * .2, skin: ['#f6d29b', '#e8b98a', '#f9dcb5'][i % 3] }); c.set = 'pho'; c.home = [-20 + i * 3.2 + rr(), (i % 2 ? -4 : -2.6) + rr() * .6]; c.ph = rr() * 6.28; c.dir = rr() < .5 ? 1 : -1; CROWD.push(c); }
  }
  // TRONG NHÀ
  { const g = new THREE.Group(); SETS.nha = g; g.position.x = 300; S.add(g);
    plane(g, 30, 30, ground('#b08d6a', '#a7845f', 12), 3);
    box(16, 10, .4, '#fff3bf', 0, 5, -4, g); box(.4, 10, 14, '#ffe8a3', -6.5, 5, 2, g); box(.4, 10, 14, '#ffe8a3', 6.5, 5, 2, g);
    const win = new THREE.Mesh(new THREE.PlaneGeometry(2.6, 2.2), new THREE.MeshBasicMaterial({ color: '#1c2541' })); win.position.set(3.8, 5.4, -3.78); g.add(win); g.userData.win = win;
    box(.06, 2.2, .06, '#495057', 0, 8.9, -.5, g);
    LAMP = new THREE.Mesh(new THREE.SphereGeometry(.42, 16, 12), new THREE.MeshBasicMaterial({ color: '#555' })); LAMP.position.set(0, 7.6, -.5); g.add(LAMP);
    const shade = new THREE.Mesh(new THREE.ConeGeometry(.9, .6, 16, 1, true), new THREE.MeshLambertMaterial({ color: '#2f9e44', side: THREE.DoubleSide })); shade.position.set(0, 8.1, -.5); g.add(shade);
    LAMPL = new THREE.PointLight('#ffd7a0', 0, 30, 1.6); LAMPL.position.set(0, 7.3, -.5); LAMPL.castShadow = true; LAMPL.shadow.mapSize.set(1024, 1024); g.add(LAMPL);
    const P = g.userData.props = {};
    const grp = n => { const x = new THREE.Group(); g.add(x); P[n] = x; return x; };
    { const x = grp('veg'); box(5, 1.4, 2, '#a0703c', 0, .7, -2.6, x); for (let k = 0; k < 6; k++) box(.6, .5, .5, ['#2f9e44', '#51cf66', '#ff922b'][k % 3], -2 + k * .8, 1.65, -2.4, x); }
    { const x = grp('sofa'); box(4.6, 1.2, 1.8, '#4263eb', -1.6, .6, -2.4, x); box(4.6, 1.6, .4, '#364fc7', -1.6, 1.6, -3.2, x); }
    { const x = grp('board'); box(6, 3, .1, '#2b3a2b', -.5, 5, -3.75, x); box(5, 1, 2, '#a0703c', .6, .5, .6, x);
      const ct = canvasTex(512, 256, c => { c.fillStyle = '#2b3a2b'; c.fillRect(0, 0, 512, 256); c.fillStyle = '#fff'; c.font = '700 44px BVP'; c.fillText('Phúc  –  Phở ?', 40, 110); c.fillText('2 + 3 = 5', 40, 190); });
      const cp = new THREE.Mesh(new THREE.PlaneGeometry(5.6, 2.8), new THREE.MeshLambertMaterial({ map: ct })); cp.position.set(-.5, 5, -3.68); x.add(cp); }
    { const x = grp('rice'); const tr = new THREE.Mesh(new THREE.CylinderGeometry(1.2, 1.2, .15, 24), mat('#c9a063')); tr.position.set(0, .3, -.2); x.add(tr); box(1.8, .06, 1.8, '#f8f9fa', 0, .4, -.2, x); }
    { const x = grp('frame'); box(1.6, 2, .1, '#5c3a21', -3.2, 5.6, -3.75, x); const ft = canvasTex(128, 160, c => { c.fillStyle = '#ced4da'; c.fillRect(0, 0, 128, 160); c.fillStyle = '#495057'; c.fillRect(34, 30, 60, 60); c.fillRect(24, 96, 80, 60); c.fillStyle = '#111'; c.fillRect(0, 0, 30, 30); }); const fp = new THREE.Mesh(new THREE.PlaneGeometry(1.3, 1.7), new THREE.MeshLambertMaterial({ map: ft })); fp.position.set(-3.2, 5.6, -3.68); x.add(fp); box(.3, .6, .3, '#e8590c', -3.2, 4.1, -3.6, x); }
    { const x = grp('bed'); box(5.4, 1.1, 2.8, '#8b5a2b', 0, .55, -2.2, x); box(5.2, .4, 2.6, '#f8f9fa', 0, 1.3, -2.2, x); }
    { const x = grp('chair'); box(1, .9, 1, '#8b5a2b', 1.6, .45, -1.4, x); }
    { const x = grp('wash'); const b = new THREE.Mesh(new THREE.CylinderGeometry(1.1, .9, .7, 20), mat('#74c0fc')); b.position.set(0, .35, .4); x.add(b); for (let k = 0; k < 4; k++) box(.9, .1, .7, ['#fff', '#ffd8a8', '#a5d8ff', '#fff'][k], -.3 + k * .2, .75 + k * .05, .4, x); box(.06, 4, .06, '#495057', -4, 2, -3, x); box(.06, 4, .06, '#495057', 4, 2, -3, x); box(8, .04, .04, '#ced4da', 0, 3.9, -3, x); for (let k = 0; k < 5; k++) box(1.1, 1.4, .05, PAL[k], -3 + k * 1.5, 3.1, -3, x); }
    // giấy
    const pt = canvasTex(64, 80, c => { c.fillStyle = '#f8f9fa'; c.fillRect(0, 0, 64, 80); c.fillStyle = '#adb5bd'; for (let y = 12; y < 60; y += 9) c.fillRect(8, y, 48, 3); c.fillStyle = '#e03131'; c.beginPath(); c.ellipse(46, 66, 9, 7, 0, 0, 7); c.fill(); });
    const pm = new THREE.MeshLambertMaterial({ map: pt, side: THREE.DoubleSide }); const r = rng(31);
    for (let i = 0; i < 26; i++) { const p = new THREE.Mesh(new THREE.PlaneGeometry(.5, .62), pm); p.userData = { x: 1.3 + (r() - .5) * 3.2, z: -.4 + (r() - .5) * 2.6, ry: r() * 6.28, d: r() * .5, sw: r() * 6.28 }; g.add(p); PAPERS.push(p); }
  }
  buildWorld0(); buildSea();
  for (const k in SPECS) { CH[k] = makeChar(SPECS[k]); addProps(CH[k]); }
  box(.4, .3, .06, '#a61e4d', .4, .3, .35, CH.mom.body); // túi gấu áo
  CH.ong.hats = CH.ong.head.children.filter(m => m.isMesh && m.geometry.type === 'CylinderGeometry');
  FLYHAT = new THREE.Group(); for (const m of CH.ong.hats) { const k = m.clone(); k.position.y -= 1.2; FLYHAT.add(k); } FLYHAT.scale.setScalar(1.12); FLYHAT.visible = false; S.add(FLYHAT);
  DUCK = makeDuck();
}
