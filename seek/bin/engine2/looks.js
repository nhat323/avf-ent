// Mặt hoạt hình to + tóc/phụ kiện khối, gắn vào đầu nhân vật Kenney (đơn vị đầu: khối -4..4, cao 0..8, mặt hướng +z).
const FACE_CACHE = {};
function skinOf(head) { // lấy màu da ở giữa mặt trước của texture
  const g = head.geometry, uv = g.attributes.uv, nm = g.attributes.normal, img = head.material.map && head.material.map.image; if (!uv || !img) return '#f1c79b';
  let u = 0, v = 0, n = 0; for (let i = 0; i < nm.count; i++) if (nm.getZ(i) > .9) { u += uv.getX(i); v += uv.getY(i); n++; } if (!n) return '#f1c79b'; u /= n; v /= n;
  const c = document.createElement('canvas'); c.width = img.width; c.height = img.height; const x = c.getContext('2d'); x.drawImage(img, 0, 0);
  const px = Math.floor(u * img.width), py = Math.floor((head.material.map.flipY ? 1 - v : v) * img.height);
  // lấy màu xuất hiện nhiều nhất quanh vùng má (tránh mắt/miệng cũ)
  const d = x.getImageData(Math.max(0, px - 3), Math.max(0, py - 3), 7, 7).data; const cnt = {}; for (let i = 0; i < d.length; i += 4) { const k = `${d[i]},${d[i + 1]},${d[i + 2]}`; cnt[k] = (cnt[k] || 0) + 1; }
  const best = Object.entries(cnt).sort((a, b) => b[1] - a[1])[0][0]; return `rgb(${best})`;
}
function faceTex(skin, ex, blink) {
  const key = skin + ex + (blink ? 'b' : ''); if (FACE_CACHE[key]) return FACE_CACHE[key];
  const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d');
  g.fillStyle = skin; g.fillRect(0, 0, 256, 256); g.translate(128, 124); g.scale(1.22, 1.22); g.translate(-128, -124); g.lineCap = 'round'; g.lineJoin = 'round'; const K = '#1d1a1a';
  const eye = (x, y, rx, ry, px, py, pr) => { g.fillStyle = '#fff'; g.strokeStyle = K; g.lineWidth = 6; g.beginPath(); g.ellipse(x, y, rx, ry, 0, 0, 7); g.fill(); g.stroke(); g.fillStyle = K; g.beginPath(); g.ellipse(x + px, y + py, pr, pr * 1.3, 0, 0, 7); g.fill(); g.fillStyle = '#fff'; g.beginPath(); g.arc(x + px - pr * .35, y + py - pr * .5, pr * .32, 0, 7); g.fill(); };
  const line = pts => { g.beginPath(); g.moveTo(pts[0], pts[1]); for (let i = 2; i < pts.length; i += 2) g.lineTo(pts[i], pts[i + 1]); g.stroke(); };
  const arc = (x, y, r, a0, a1, w = 7) => { g.lineWidth = w; g.strokeStyle = K; g.beginPath(); g.arc(x, y, r, a0, a1); g.stroke(); };
  const brows = (l, r) => { g.lineWidth = 11; g.strokeStyle = K; line(l); line(r); };
  const blush = () => { g.fillStyle = 'rgba(255,110,120,.45)'; g.beginPath(); g.ellipse(58, 168, 22, 13, 0, 0, 7); g.ellipse(198, 168, 22, 13, 0, 0, 7); g.fill(); };
  const mouthO = (x, y, rx, ry) => { g.fillStyle = '#5a1f22'; g.strokeStyle = K; g.lineWidth = 6; g.beginPath(); g.ellipse(x, y, rx, ry, 0, 0, 7); g.fill(); g.stroke(); g.fillStyle = '#e66a73'; g.beginPath(); g.ellipse(x, y + ry * .45, rx * .6, ry * .4, 0, 0, 7); g.fill(); };
  const mouthD = (y, w, h) => { g.fillStyle = '#5a1f22'; g.strokeStyle = K; g.lineWidth = 6; g.beginPath(); g.moveTo(128 - w, y); g.quadraticCurveTo(128, y + h * 2, 128 + w, y); g.closePath(); g.fill(); g.stroke(); g.fillStyle = '#fff'; g.fillRect(128 - w * .7, y + 3, w * 1.4, 9); g.fillStyle = '#e66a73'; g.beginPath(); g.ellipse(128, y + h * .9, w * .45, h * .35, 0, 0, 7); g.fill(); };
  const closedEye = (x, y, up = true) => arc(x, y + (up ? 10 : -10), 22, up ? Math.PI * 1.15 : Math.PI * .15, up ? Math.PI * 1.85 : Math.PI * .85, 8);
  const lineEye = (x, y) => { g.lineWidth = 8; g.strokeStyle = K; line([x - 22, y, x + 22, y]); };
  const E = ex;
  const openEyes = (rx = 27, ry = 34, px = 0, py = 3, pr = 12) => { if (blink) { lineEye(88, 112); lineEye(168, 112); } else { eye(88, 108, rx, ry, px, py, pr); eye(168, 108, rx, ry, px, py, pr); } };
  switch (E) {
    case 'smile': openEyes(); brows([66, 62, 106, 58], [150, 58, 190, 62]); arc(128, 160, 34, .15 * Math.PI, .85 * Math.PI); break;
    case 'laugh': closedEye(88, 108); closedEye(168, 108); brows([66, 58, 106, 52], [150, 52, 190, 58]); mouthD(168, 44, 34); blush(); break;
    case 'shock': if (blink) openEyes(); else { eye(88, 104, 31, 40, 0, 0, 8); eye(168, 104, 31, 40, 0, 0, 8); } brows([64, 50, 106, 40], [150, 40, 192, 50]); mouthO(128, 192, 18, 24); break;
    case 'angry': openEyes(26, 28, 0, 6, 12); brows([62, 66, 108, 88], [148, 88, 194, 66]); g.lineWidth = 8; g.strokeStyle = K; line([96, 200, 128, 192, 160, 200]); break;
    case 'sad': openEyes(26, 32, 0, 8, 12); brows([66, 78, 106, 64], [150, 64, 190, 78]); arc(128, 218, 30, 1.2 * Math.PI, 1.8 * Math.PI); break;
    case 'cry': closedEye(88, 112, false); closedEye(168, 112, false); brows([66, 80, 106, 64], [150, 64, 190, 80]); g.fillStyle = 'rgba(90,170,255,.85)'; g.fillRect(74, 120, 14, 90); g.fillRect(168, 120, 14, 90); g.lineWidth = 7; g.strokeStyle = K; line([98, 205, 113, 195, 128, 205, 143, 195, 158, 205]); break;
    case 'shy': if (blink) openEyes(); else { eye(88, 110, 25, 30, 10, 4, 11); eye(168, 110, 25, 30, 10, 4, 11); } brows([66, 70, 106, 62], [150, 62, 190, 70]); blush(); g.lineWidth = 7; g.strokeStyle = K; line([108, 190, 120, 184, 132, 190, 144, 184]); break;
    case 'smug': g.fillStyle = skin; openEyes(27, 30, 6, 6, 12); g.fillStyle = skin; g.fillRect(55, 66, 150, 34); g.lineWidth = 8; g.strokeStyle = K; line([60, 100, 116, 100]); line([140, 100, 196, 100]); brows([66, 70, 106, 66], [150, 60, 190, 56]); arc(140, 168, 28, .1 * Math.PI, .6 * Math.PI); break;
    case 'sneeze': g.lineWidth = 9; g.strokeStyle = K; line([66, 98, 104, 112, 66, 126]); line([190, 98, 152, 112, 190, 126]); brows([66, 74, 106, 82], [150, 82, 190, 74]); mouthO(128, 190, 30, 26); break;
    case 'close': lineEye(88, 112); lineEye(168, 112); brows([66, 66, 106, 64], [150, 64, 190, 66]); arc(128, 170, 22, .2 * Math.PI, .8 * Math.PI, 6); break;
    case 'think': openEyes(26, 32, -9, -10, 11); brows([66, 60, 106, 64], [150, 54, 190, 58]); g.lineWidth = 7; g.strokeStyle = K; line([104, 192, 150, 186]); break;
    case 'talk': openEyes(); brows([66, 62, 106, 58], [150, 58, 190, 62]); mouthO(128, 186, 22, 14); break;
    default: openEyes(); brows([66, 64, 106, 60], [150, 60, 190, 64]); arc(128, 150, 30, .3 * Math.PI, .7 * Math.PI, 7);
  }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return (FACE_CACHE[key] = t);
}
function hairMat(c) { return new THREE.MeshStandardMaterial({ color: c, roughness: .75 }); }
function hb(p, m, w, h, d, x, y, z, rx = 0, ry = 0, rz = 0) { const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); b.position.set(x, y, z); b.rotation.set(rx, ry, rz); b.castShadow = true; p.add(b); return b; }
function addLook(C) {
  const head = C.B.head, L = C.c; head.scale.multiplyScalar(L.head || 1.2); const skin = skinOf(head); C.skin = skin;
  const fm = new THREE.MeshStandardMaterial({ map: faceTex(skin, 'normal'), roughness: .8 }); const fp = new THREE.Mesh(new THREE.PlaneGeometry(8.02, 8.02), fm); fp.position.set(0, 4, 4.03); head.add(fp); C.faceM = fm;
  const m = hairMat(L.hc || '#2a1f1a'); const hr = L.hair || 'short';
  if (hr !== 'none') {
    if (['short', 'spiky', 'long', 'bun', 'curly', 'side'].includes(hr)) { hb(head, m, 8.8, 2.2, 8.8, 0, 8.6, 0); hb(head, m, 8.8, 5.2, 1.4, 0, 6.2, -4.1); for (const s of [-1, 1]) hb(head, m, 1.2, 3.4, 8.6, s * 4.1, 6.9, -.1); hb(head, m, 8.8, 1.6, 1.4, 0, 8.0, 4.05); }
    if (hr === 'spiky') { const r = rng(7); for (let i = 0; i < 9; i++) { const x = -3 + (i % 3) * 3, z = -3 + Math.floor(i / 3) * 3; hb(head, m, 2.4, 3.2 + r() * 1.6, 2.4, x, 10, z, (r() - .5) * .7 - .25, 0, (r() - .5) * .7); } hb(head, m, 7, 1.8, 2, 0, 8.4, 4.5, .5, 0, 0); }
    if (hr === 'side') hb(head, m, 6.4, 2.2, 2.2, -1.2, 8.3, 4.4, .25, 0, .15);
    if (hr === 'long') { hb(head, m, 8.8, 9.5, 1.6, 0, 3.6, -4.4); for (const s of [-1, 1]) hb(head, m, 1.5, 8.5, 3.2, s * 4.3, 3.9, -2.7); hb(head, m, 8.8, 1.6, 1.6, 0, 7.6, 4.3); }
    if (hr === 'bun') { hb(head, m, 4.2, 4.2, 4.2, 0, 9.8, -3.2, .3, .4, 0); }
    if (hr === 'curly') { const r = rng(11); for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 2; hb(head, m, 3, 3, 3, Math.cos(a) * 3.6, 8.6 + r() * 1.4, Math.sin(a) * 3.6 - .5, r(), r(), r()); } }
    if (hr === 'gray') { const g2 = hairMat(L.hc || '#d9d9dc'); for (const s of [-1, 1]) { hb(head, g2, 2.2, 4, 7, s * 4.4, 6.0, -.4, 0, 0, s * .15); hb(head, g2, 2.6, 2.6, 2.6, s * 4.4, 8.2, 1.5, .3, .3, .3); } hb(head, g2, 8.8, 4, 2, 0, 5.6, -4.3); hb(head, g2, 6, 1.4, 6, 0, 8.5, -.8); }
  }
  for (const a of L.acc || []) {
    if (a === 'glasses') { const gm = new THREE.MeshStandardMaterial({ color: '#3b2a20', roughness: .5 }); for (const s of [-1, 1]) { const r = new THREE.Mesh(new THREE.TorusGeometry(1.7, .35, 6, 18), gm); r.position.set(s * 2.1, 4.9, 4.4); head.add(r); } hb(head, gm, 1.2, .4, .4, 0, 5.1, 4.4); }
    if (a === 'non') { const nm = new THREE.MeshStandardMaterial({ color: '#e8d08a', roughness: .9 }); const cn = new THREE.Mesh(new THREE.ConeGeometry(8.5, 4.6, 24), nm); cn.position.set(0, 10.6, 0); cn.castShadow = true; head.add(cn); }
    if (a === 'khan') { const km = new THREE.MeshStandardMaterial({ color: L.kc || '#c83a4a', roughness: .9 }); hb(head, km, 9.2, 2.6, 9.2, 0, 8.6, 0); hb(head, km, 9.2, 6, 1.4, 0, 5.4, -4.3); hb(head, km, 2.4, 2.4, 2.4, 0, 7.6, -5.4, .5, .5, 0); }
    if (a === 'cap') { const km = new THREE.MeshStandardMaterial({ color: L.kc || '#2f6fd6', roughness: .8 }); hb(head, km, 9, 2.6, 9, 0, 9, 0); hb(head, km, 8, .6, 4, 0, 8, 6, -.1, 0, 0); }
    if (a === 'mustache') hb(head, hairMat(L.hc || '#2a1f1a'), 4.4, 1, .5, 0, 2.6, 4.1);
  }
}
const AUTO_EX = { sneeze: 'sneeze', laugh: 'laugh', shock: 'shock', crossarms: 'angry', hipsangry: 'angry', shy: 'shy', wave: 'smile', talk: 'talk', point: 'smug', 'emote-yes': 'smile', 'emote-no': 'angry', die: 'close', 'pick-up': 'normal' };
