/*POSE*/
// động tác thêm cho tập này
function pose2(c, act, lt, dur) {
  c.dep.visible = c.rau.visible = c.keys.visible = c.brd.visible = false;
  const sitBase = () => { c.legL.rotation.x = c.legR.rotation.x = -1.57; return -.75; };
  switch (act) {
    case 'laughfake': { const dy = pose(c, 'laugh', lt, dur); if (lt > dur * .45) { c.forceFace = 'sweat'; } return dy * (lt > dur * .45 ? .3 : 1); }
    case 'smile': pose(c, 'idle', lt, dur); c.forceFace = null; c.faceM.map = faceTex(c.sk, 'smile', c.o); c.faceM.needsUpdate = true; return 0;
    case 'hide': case 'hidefront': { pose(c, 'idle', lt, dur); c.dep.visible = true; c.armR.rotation.x = .9; c.armR.rotation.z = .2; c.faceM.map = faceTex(c.sk, 'smile', c.o); c.faceM.needsUpdate = true; return 0; }
    case 'hop': { pose(c, 'idle', lt, dur); c.legL.rotation.x = -1.2; c.armL.rotation.z = -1.3; c.armR.rotation.z = 1.3 + Math.sin(lt * 8) * .2; c.faceM.map = faceTex(c.sk, 'shock', c.o); c.faceM.needsUpdate = true; return Math.abs(Math.sin(lt * 7)) * .5; }
    case 'teach': { pose(c, 'idle', lt, dur); c.armR.rotation.x = -2.0; c.armR.rotation.z = -.4; c.head.rotation.y = .6; return 0; }
    case 'sitlaugh': { const dy = pose(c, 'laugh', lt, dur); return sitBase() + dy * .4; }
    case 'sitsad': { pose(c, 'sad', lt, dur); return sitBase(); }
    case 'sitfunny': { pose(c, 'laugh', lt, dur); c.armL.rotation.x = -2.4; c.armR.rotation.x = -2.4; c.armL.rotation.z = .5; c.armR.rotation.z = -.5; return sitBase(); }
    case 'sitfunny0': { pose(c, 'idle', lt, dur); return sitBase(); }
    case 'sitpick': case 'sitpick0': { pose(c, act === 'sitpick' ? 'sad' : 'idle', lt, dur); c.armL.rotation.x = c.armR.rotation.x = -.9 - Math.max(0, Math.sin(lt * 3)) * .15; return sitBase(); }
    case 'sitthink': { pose(c, 'idle', lt, dur); c.armR.rotation.x = -2.5; c.armR.rotation.z = -.7; c.head.rotation.z = .15; return sitBase(); }
    case 'sitsmile': { pose(c, 'idle', lt, dur); c.faceM.map = faceTex(c.sk, 'smile', c.o); c.faceM.needsUpdate = true; return sitBase(); }
    case 'sitcalm': { pose(c, 'idle', lt, dur); c.faceM.map = faceTex(c.sk, 'close', c.o); c.faceM.needsUpdate = true; c.head.rotation.z = c === CH.bin ? -.25 : .15; return sitBase(); }
    case 'sitstep': { pose(c, 'idle', lt, dur); return sitBase() + .35; }
    case 'touchpocket': { pose(c, 'idle', lt, dur); c.armR.rotation.x = -.5; c.armR.rotation.z = -.5; c.head.rotation.x = .3; return sitBase(); }
    case 'sitpocket': { pose(c, 'sad', lt, dur); c.armR.rotation.x = -.5; c.armR.rotation.z = -.5; return sitBase() + .55; }
    case 'standup': { const k = clamp(lt / .35, 0, 1); pose(c, 'shock', lt, dur); c.legL.rotation.x = c.legR.rotation.x = -1.57 * (1 - k); return -.75 * (1 - k); }
    case 'beg': { pose(c, 'sad', lt, dur); c.armL.rotation.x = c.armR.rotation.x = -1.5; c.body.rotation.x = .3; return 0; }
    case 'wash': case 'washtired': { pose(c, act === 'wash' ? 'idle' : 'tired', lt, dur); c.body.rotation.x = .55; c.armL.rotation.x = c.armR.rotation.x = -1.1 - Math.sin(lt * 6) * .35; return sitBase(); }
    case 'pull': { pose(c, 'angry', lt, dur); const k = clamp(lt / (dur * .55), 0, 1); c.armL.rotation.x = c.armR.rotation.x = -1.6; c.armL.rotation.z = -.2 - k * .9; c.armR.rotation.z = .2 + k * .9; return 0; }
    case 'carryduck': { pose(c, 'walk', lt, dur); c.armL.rotation.x = c.armR.rotation.x = -1.3; c.faceM.map = faceTex(c.sk, 'smile', c.o); c.faceM.needsUpdate = true; return 0; }
    case 'liftrau': { pose(c, 'idle', lt, dur); c.rau.visible = true; const k = clamp((lt - 1.2) / .3, 0, 1); c.armR.rotation.x = -1.0 - k * 2.0; c.faceM.map = faceTex(c.sk, 'laugh', c.o); c.faceM.needsUpdate = true; return sitBase() + .35 + k * .75 * 1.47; }
    case 'givekeys': { pose(c, 'sad', lt, dur); c.keys.visible = true; c.armR.rotation.x = -1.3; return 0; }
    case 'board': { pose(c, 'idle', lt, dur); c.brd.visible = true; c.armL.rotation.z = -2.7; c.armR.rotation.z = 2.7; c.faceM.map = faceTex(c.sk, 'smile', c.o); c.faceM.needsUpdate = true; return 0; }
    case 'sew': { pose(c, 'smile', lt, dur); c.armR.rotation.x = -1.0 - Math.abs(Math.sin(lt * 4)) * .4; c.armL.rotation.x = -.9; c.head.rotation.x = .3; return sitBase(); }
    case 'sitlaugh0': return sitBase();
    default: return pose(c, act, lt, dur);
  }
}
function duckPose(act, lt, dur) {
  const d = DUCK; d.neck.rotation.x = 0; d.head.rotation.x = 0; d.lL.rotation.x = d.lR.rotation.x = 0; d.root.rotation.z = 0; d.rau.visible = false; d.bk2.position.y = -.2; let dy = 0;
  if (act === 'waddle') { d.lL.rotation.x = Math.sin(lt * 9) * .6; d.lR.rotation.x = -Math.sin(lt * 9) * .6; d.root.rotation.z = Math.sin(lt * 9) * .12; }
  if (act === 'steal') { const k = (lt % 1.6) / 1.6; d.neck.rotation.x = k < .5 ? Math.sin(k * 2 * Math.PI) * .9 : 0; d.rau.visible = lt > .9; if (lt > dur * .55) { d.neck.rotation.x = 1.0 * Math.abs(Math.sin((lt - dur * .55) * 3)); } }
  if (act === 'bow') { d.neck.rotation.x = Math.max(0, Math.sin(lt * 3)) * 1.1; }
  if (act === 'quack') { d.bk2.position.y = -.2 - Math.max(0, Math.sin(lt * 14)) * .15; dy = Math.max(0, Math.sin(lt * 5)) * .3; d.lL.rotation.x = Math.sin(lt * 9) * .5; d.lR.rotation.x = -Math.sin(lt * 9) * .5; }
  return dy;
}

// ===== ĐÈN =====
function lampLevel(sh, t) {
  const L = sh.lamp || { st: 'on' }; const ta = L.at != null ? SF(sh.s, L.at) : 0;
  if (L.st === 'on') return L.boost ? 1.25 : 1; if (L.st === 'off') return 0; if (L.st === 'dim') return .32;
  if (L.st === 'flicker') { if (t < ta) return 1; const d = t - ta; if (d < .12) return 0; if (d < .24) return 1; if (d < .36) return 0; if (d < .48) return .9; return 0; }
  if (L.st === 'turnon') { if (t < ta) return .32; const d = t - ta; if (d < .1) return 1; if (d < .2) return .4; return clamp(.4 + (d - .2) * 4, 0, 1.1); }
  return 1;
}
function winLevel(sh, h, t) {
  const wn = sh.win === 'N_ON' || !sh.win ? (sh.light === 'night' ? N_ON : {}) : Object.assign({}, N_ON, sh.win);
  let v = wn[h] === 'on' ? 1 : 0;
  for (const e of sh.ev || []) { if (e.h !== h) continue; const ta = SF(sh.s, e.at), d = t - ta;
    if (e.e === 'turnon') v = d < 0 ? 0 : (d < .12 ? 1 : d < .24 ? .2 : clamp(.2 + (d - .24) * 3, 0, 1.3));
    if (e.e === 'flicker') v = d < 0 ? 1 : (d < .15 ? .05 : d < .3 ? 1 : d < .45 ? .05 : d < .6 ? .9 : 0); }
  if (sh.glow === h) v = 1.4 + Math.sin(t * 6) * .1;
  return v;
}
let HEMI, SUN, AMB;
const LIGHTS = {
  night: { bg: '#141b33', hemi: ['#5d6fb8', '#1a1a26', .55], sun: ['#9fb4ff', .7], amb: .12, fog: '#141b33', street: 9 },
  day: { bg: '#8fd3ff', hemi: ['#ffffff', '#8a7f6a', 1.2], sun: ['#fff3d6', 2.1], amb: .25, fog: '#bfe6ff', street: 0 },
  room: { bg: '#0f1424', hemi: ['#8790b8', '#2a2430', .32], sun: ['#7d8fd6', .25], amb: .08, fog: '#0f1424', street: 0 },
  eve: { bg: '#ffb27a', hemi: ['#ffd7b0', '#6b4b3b', 1.0], sun: ['#ffb36b', 1.8], amb: .25, fog: '#f7b98a', street: 0 },
  warm: { bg: '#f2c98a', hemi: ['#ffe2b3', '#7a5a3a', 1.05], sun: ['#ffd08a', 1.6], amb: .3, fog: '#e8c08a', street: 0 },
  cellar: { bg: '#2b2118', hemi: ['#ffd9a0', '#2b2118', .7], sun: ['#ffcf7a', 1.4], amb: .2, fog: '#2b2118', street: 0 },
  red: { bg: '#ff8787', hemi: ['#ffc9c9', '#6b2b2b', 1.1], sun: ['#ffb3b3', 1.9], amb: .25, fog: '#ffa8a8', street: 0 },
  sea: { bg: '#0d1730', hemi: ['#6d82c9', '#0b1020', .6], sun: ['#c8d6ff', .9], amb: .15, fog: '#0d1730', street: 0 },
  flash: { bg: '#f2c98a', hemi: ['#ffe2b3', '#7a5a3a', 1.05], sun: ['#ffd08a', 1.6], amb: .3, fog: '#e8c08a', street: 0 },
};
function setLight(sh, t, ox) {
  const L = LIGHTS[sh.light]; S.background = new THREE.Color(L.bg); S.fog.color.set(L.fog);
  HEMI.color.set(L.hemi[0]); HEMI.groundColor.set(L.hemi[1]); HEMI.intensity = L.hemi[2]; SUN.color.set(L.sun[0]); SUN.intensity = L.sun[1]; AMB.intensity = L.amb;
  SUN.position.set(ox + 18, 30, 20); SUN.target.position.set(ox, 0, 0); SUN.target.updateMatrixWorld();
  for (const p of NIGHT_L) p.intensity = L.street;
  if (sh.set === 'nha') {
    const lv = sh.light === 'room' ? lampLevel(sh, t) : (sh.light === 'flash' ? .6 : 0);
    LAMPL.intensity = 70 * lv; LAMP.material.color.set(lv > .05 ? new THREE.Color('#fff1c1').multiplyScalar(.5 + .5 * Math.min(lv, 1)) : new THREE.Color('#444'));
    if (sh.light === 'room') { HEMI.intensity = .32 + .55 * Math.min(lv, 1.2); AMB.intensity = .06 + .12 * lv; }
    SETS.nha.userData.win.material.color.set(sh.light === 'day' ? '#bfe6ff' : '#1c2541');
    const P = SETS.nha.userData.props; for (const k in P) P[k].visible = (sh.props || []).includes(k);
  }
  if (sh.set === 'pho') for (const h in HOUSE) { const v = (sh.light === 'day' || sh.light === 'eve') ? 0 : winLevel(sh, h, t); HOUSE[h].wm.emissiveIntensity = v * 1.1; HOUSE[h].dm.emissiveIntensity = v; HOUSE[h].gl.intensity = v * 28; }
}

// ===== ĐẶT CẢNH =====
function shotAt(t) { let k = 0; for (let i = 0; i < SHOTS.length; i++) if (t >= ST(SHOTS[i].s) - .02) k = i; return k; }
function place(t) {
  const si = shotAt(t), sh = SHOTS[si];
  const t0 = si === 0 ? 0 : ST(sh.s), t1 = si + 1 < SHOTS.length ? ST(SHOTS[si + 1].s) : TL.total;
  const lt = t - t0, dur = t1 - t0, k = clamp(lt / dur, 0, 1);
  for (const n in SETS) SETS[n].visible = n === sh.set;
  const G = SETS[sh.set], ox = G.position.x;
  setLight(sh, t, ox);
  if (sh.set === 'pho') { G.userData.board.visible = true;
    const op = sh.curtain ? (sh.curtain.already ? 1 : easeOut((lt - dur * (sh.curtain.open || 0)) / .5) * (lt > dur * (sh.curtain.open || 0) ? 1 : 0)) : 0;
    const oc = sh.curtain && sh.curtain.already ? 1 : op;
    for (const c of HOUSE.ong.curt) c.m.position.x = c.x0 + c.sd * oc * .75;
    // chuông
    let sw = 0; if (sh.bell) { const tb = SF(sh.s, sh.s === 15 ? .3 : .05); const d = t - tb; sw = d > 0 ? Math.sin(d * 7) * Math.exp(-d * 1.2) * .6 : 0; } BELL.rotation.x = sw;
  }
  if (sh.set === 'square' && G.userData.taxbox) G.userData.taxbox.visible = !!sh.box;
  if (sh.set === 'cellar') { G.userData.full.visible = !!sh.sacksFull; G.userData.empty.visible = !sh.sacksFull; G.userData.rat.visible = !!sh.rat; G.userData.rat.position.set(-3 + lt * 1.2, 0, -1.5); }
  if (sh.set === 'bien') { G.userData.sea.offset.set(t * .02, t * .05); const bt = G.userData.boat; bt.rotation.z = Math.sin(t * 1.1) * .05; bt.rotation.x = Math.sin(t * .8) * .03; bt.position.y = Math.sin(t * 1.3) * .15; }
  // mũ chóp bay / nằm dưới đất
  if (CH.ong.hats) { const fly = sh.hatfly != null, gr = !!sh.hatground; const off = fly && t >= SF(sh.s, sh.hatfly); for (const m of CH.ong.hats) m.visible = !(off || gr);
    FLYHAT.visible = off || gr;
    if (off) { const d = t - SF(sh.s, sh.hatfly), hp = new THREE.Vector3(); CH.ong.head.getWorldPosition(hp); const k = clamp(d / 1.4, 0, 1); FLYHAT.position.set(hp.x - k * 3.5, hp.y + 1.2 + Math.sin(k * Math.PI) * 2.5 - k * (hp.y + .6), hp.z + k * 2.5); FLYHAT.rotation.set(d * 6, 0, d * 4); }
    if (gr) { FLYHAT.position.set(G.position.x + 1.2, .45, -5.2); FLYHAT.rotation.set(0, 0, 1.4); } }
  // giấy
  for (const p of PAPERS) { const u = p.userData; p.visible = !!sh.papers && sh.set === 'nha';
    if (!p.visible) continue;
    if (sh.papers === 'fall') { const f = clamp((lt - u.d) / 1.4, 0, 1); p.position.set(lerp(1.3, u.x, f) + Math.sin(lt * 3 + u.sw) * .2 * (1 - f), lerp(1.9, .03, easeOut(f)), lerp(-.4, u.z, f)); p.rotation.set(f >= 1 ? -Math.PI / 2 : -Math.PI / 2 + Math.sin(lt * 5 + u.sw) * .9, 0, u.ry + lt); }
    else { p.position.set(u.x, .03, u.z); p.rotation.set(-Math.PI / 2, 0, u.ry); } }
  // nhân vật
  for (const n in CH) { const c = CH[n]; const d = sh.ch[n]; c.root.visible = !!d; c.forceFace = null; if (!d) continue;
    let [x, z, ry, act, y0] = d; y0 = y0 || 0; let px = x, pz = z;
    if (act === 'walk2') { pz = z + (k - .5) * 3; }
    if (act === 'runback') { px = x + (k < .5 ? -k * 14 : -(1 - k) * 14); }
    if (act === 'walk' || act === 'carryduck' || act === 'carrywalk' || act === 'march') { const dx = Math.sin(ry), dz = Math.cos(ry); px = x + dx * (k - .5) * 5; pz = z + dz * (k - .5) * 5; }
    if (act === 'hop') { px = x + Math.sin(ry) * (k - .5) * 4; pz = z + Math.cos(ry) * (k - .5) * 4; }
    c.root.position.set(ox + px, y0, pz); c.root.rotation.set(0, ry, 0);
    const dy = pose2(c, act, lt, dur); c.root.position.y += dy;
    if (act === 'climb') c.root.position.z = z - clamp(lt / dur, 0, 1) * 3;
    if (sh.onboat && G.userData.boat) { c.root.position.y += G.userData.boat.position.y + 1.85; } }
  // quay đầu nhìn về một người
  if (sh.turn) { const tg = CH[sh.turn.to]; const kk = easeOut((t - SF(sh.s, sh.turn.at)) / .35);
    for (const n in sh.ch) { const c = CH[n]; if (!c || n === sh.turn.to || !c.root.visible) continue; const a = Math.atan2(tg.root.position.x - c.root.position.x, tg.root.position.z - c.root.position.z); c.root.rotation.y = lerp(c.root.rotation.y, a, kk); } }
  // vịt
  const dd = sh.ch.duck; DUCK.root.visible = !!dd; if (dd) { let [x, z, ry, act] = dd; if (act === 'waddle') x += (k - .5) * 3; DUCK.root.position.set(ox + x, 0, z); DUCK.root.rotation.set(0, ry, 0); DUCK.root.position.y = duckPose(act, lt, dur); }
  if (sh.ch.tu && sh.ch.tu[3] === 'carryduck') { DUCK.root.visible = true; const tp = CH.tu.root.position; DUCK.root.position.set(tp.x + Math.sin(sh.ch.tu[2]) * 1.2, 1.6, tp.z + Math.cos(sh.ch.tu[2]) * 1.2); DUCK.root.rotation.set(0, sh.ch.tu[2], 0); duckPose('quack', lt, dur); DUCK.root.position.y = 1.6; }
  // đám đông (mỗi set một nhóm)
  const cm = sh.ch.crowd; for (const c of CROWD) { c.root.visible = !!cm && c.set === sh.set; c.forceFace = null; if (!c.root.visible) continue;
    const O = SETS[c.set].position.x; let [hx, hz] = c.home, ry = c.set === 'square' ? Math.PI : 0, act = 'idle';
    if (cm === 'stroll' || cm === 'walk') { act = 'walk'; hx += c.dir * ((lt * 1.4 + c.ph * 3) % 14 - 7); ry = c.dir > 0 ? Math.PI / 2 : -Math.PI / 2; if (c.set === 'square') hz += 4; }
    else if (cm === 'march') { act = 'march'; hz = hz - lt * 3.2; ry = Math.PI; }
    else if (cm === 'face_ong' || cm === 'stare') { if (c.set === 'pho') hz = hz + 2; const op = CH.ong.root.position; ry = Math.atan2(op.x - (O + hx), op.z - hz); act = cm === 'stare' ? 'stare' : 'idle'; }
    else act = cm;
    let near = false; for (const n in sh.ch) { const m = CH[n]; if (m && m.root.visible && Math.hypot(m.root.position.x - (O + hx), m.root.position.z - hz) < 1.6) near = true; } if (near) { c.root.visible = false; continue; }
    c.root.position.set(O + hx, 0, hz); c.root.rotation.set(0, ry, 0); c.root.position.y = pose(c, act, lt + c.ph, dur); }
  // máy quay
  const [p0, q0, p1, q1] = sh.cam, e = ease(k);
  CAM.position.set(ox + lerp(p0[0], p1[0], e) + Math.sin(t * .7) * .04, lerp(p0[1], p1[1], e) + Math.sin(t * .9) * .03, lerp(p0[2], p1[2], e));
  CAM.lookAt(ox + lerp(q0[0], q1[0], e), lerp(q0[1], q1[1], e), lerp(q0[2], q1[2], e));
  const pk = clamp(lt / .18, 0, 1); CAM.fov = 50 + (1 - easeOut(pk)) * 8 * (si > 0 ? 1 : 0); CAM.updateProjectionMatrix();
  return { sh, lt, dur, k, si };
}

// ===== LỚP CHỮ =====
const KEYW = new RegExp(SPEC.keyw || 'bin', 'i');
// mỗi màn hình = một cụm ý (một đoạn giọng, ngắt ở dấu phẩy/chấm), không chẻ từ; chữ đang đọc sáng vàng
const SEGS = TL.segs.map(g => { const w = g.text.replace(/[,.]+$/,'').split(/\s+/).filter(Boolean); const syl = w.map(x => x.length + 2); const tot = syl.reduce((a, b) => a + b, 0); let acc = 0; const wt = w.map((x, i) => { const t0 = g.t0 + (g.t1 - g.t0) * acc / tot; acc += syl[i]; return t0; }); return { t0: g.t0, t1: g.t1, w, wt }; });
for (let i = 0; i < SEGS.length - 1; i++) if (SEGS[i + 1].t0 - SEGS[i].t1 < .7) SEGS[i].t1 = SEGS[i + 1].t0;
function drawSub(t) {
  const g = SEGS.find(s => t >= s.t0 && t < s.t1); if (!g) return;
  ui.font = '800 84px BVP'; const tw0 = ui.measureText(g.w.join(' ')).width; const size = tw0 > 1700 ? 70 : 84; ui.font = `800 ${size}px BVP`; const sp = ui.measureText(' ').width;
  const lines = [[]]; let lw = 0; const totw = g.w.reduce((a, x) => a + ui.measureText(x).width + sp, 0); const lim = totw > 900 ? Math.min(900, totw / 2 + 60) : 900;
  for (let i = 0; i < g.w.length; i++) { const ww = ui.measureText(g.w[i]).width; if (lw + ww > lim && lines[lines.length - 1].length) { lines.push([]); lw = 0; } lines[lines.length - 1].push(i); lw += ww + sp; }
  if (lines.length > 1 && lines[lines.length - 1].length === 1 && lines[lines.length - 2].length >= 3) lines[lines.length - 1].unshift(lines[lines.length - 2].pop());
  const pk = back((t - g.t0) / .16); const y0 = 1270 - (lines.length - 1) * 50;
  lines.forEach((ln, li) => { const tw = ln.reduce((a, i) => a + ui.measureText(g.w[i]).width, 0) + sp * (ln.length - 1); let x = W / 2 - tw / 2;
    for (const i of ln) { const ww = ui.measureText(g.w[i]).width; const cur = t >= g.wt[i]; const kw = KEYW.test(g.w[i]);
      ui.save(); ui.translate(x + ww / 2, y0 + li * size * 1.18); ui.scale(.75 + .25 * pk, .75 + .25 * pk); ui.textAlign = 'center'; ui.textBaseline = 'middle'; ui.lineJoin = 'round'; ui.lineWidth = 18; ui.strokeStyle = '#111'; ui.strokeText(g.w[i], 0, 0);
      ui.fillStyle = cur ? (kw ? '#ffd60a' : '#fff3a6') : 'rgba(255,255,255,.92)'; if (cur && !kw && t > (g.wt[i + 1] || g.t1)) ui.fillStyle = '#ffffff'; ui.fillText(g.w[i], 0, 0); ui.restore(); x += ww + sp; } });
}
function stroked(txt, x, y, size, fill, sw, rot = 0, sc = 1) { ui.save(); ui.translate(x, y); ui.rotate(rot); ui.scale(sc, sc); ui.font = `800 ${size}px BVP`; ui.textAlign = 'center'; ui.textBaseline = 'middle'; ui.lineJoin = 'round'; ui.lineWidth = sw; ui.strokeStyle = '#111'; ui.strokeText(txt, 0, 0); ui.fillStyle = fill; ui.fillText(txt, 0, 0); ui.restore(); }
const SFXTXT = SPEC.sfx || []; const FX = SPEC.fx || [];
function drawUI(t, info) {
  ui.clearRect(0, 0, W, H); const sh = info.sh;
  if (sh.flash) { const g = ui.createRadialGradient(W / 2, H / 2, 380, W / 2, H / 2, 1150); g.addColorStop(0, 'rgba(60,35,10,0)'); g.addColorStop(1, 'rgba(60,35,10,.65)'); ui.fillStyle = g; ui.fillRect(0, 0, W, H); ui.fillStyle = 'rgba(255,200,120,.12)'; ui.fillRect(0, 0, W, H); }
  if (info.si > 0 && info.lt < .1) { ui.fillStyle = `rgba(255,255,255,${.3 * (1 - info.lt / .1)})`; ui.fillRect(0, 0, W, H); }
  if (sh.sign) { const st = SF(sh.s, sh.sign.at); if (t >= st) ui.font = '800 92px BVP'; const sw0 = ui.measureText(sh.sign.t).width; const fs = Math.min(92, Math.floor(92 * 960 / sw0)); stroked(sh.sign.t, W / 2, 430, fs, sh.sign.c, Math.max(12, fs / 5), -.04, back((t - st) / .35)); }
  for (const x of SFXTXT) { const d = t - x.t; if (d < 0 || d > .9) continue; stroked(x.txt, x.x, x.y, 120, x.c, 20, x.r, back(d / .22) * (d > .7 ? 1 - (d - .7) / .2 : 1)); }
  drawFX(t); drawSub(t);
  if (t > TL.total - 1.5) { const a = clamp((t - (TL.total - 1.5)) / .4, 0, 1); ui.fillStyle = `rgba(0,0,0,${a * .55})`; ui.fillRect(0, 0, W, H); stroked(SPEC.title || 'BIN ĐẾN RỒI', W / 2, 860, 124, '#ffd60a', 22, 0, back(a)); }
}
// vòng sáng + chữ ở ngực nhân vật (KENG!, HẮT XÌ!...)
function chestScreen(c) { const v = new THREE.Vector3(); c.head.getWorldPosition(v); v.project(CAM); return [(v.x + 1) / 2 * W, (1 - v.y) / 2 * H, v.z < 1]; }
function drawFX(t) {
  for (const f of FX) { const d = t - f.t; if (d < 0 || d > 1.1) continue; const c = CH[f.who]; if (!c || !c.root.visible) continue; const [x, y, ok] = chestScreen(c); if (!ok) continue; const big = f.soft ? .6 : 1;
    for (let r = 0; r < 3; r++) { const rd = d - r * .12; if (rd < 0) continue; ui.strokeStyle = `rgba(255,214,10,${(1 - rd / .8) * .85})`; ui.lineWidth = 12 * big; ui.beginPath(); ui.arc(x, y, (40 + rd * 480) * big, 0, 7); ui.stroke(); }
    if (d < .9) stroked(f.txt, clamp(x + 130 * big, 230, 850), Math.max(260, y - 170 * big), 110 * big, f.c || '#ffd60a', 20 * big, -.15, back(d / .25)); }
}
window.seek = function (t) { const info = place(t); R.render(S, CAM); drawUI(t, info); };
window.ready = (async () => {
  const src = document.getElementById('threesrc').textContent;
  THREE = await import(URL.createObjectURL(new Blob([src], { type: 'text/javascript' })));
  await document.fonts.load('800 60px BVP'); await document.fonts.ready;
  R = new THREE.WebGLRenderer({ canvas: document.getElementById('gl'), antialias: true, preserveDrawingBuffer: true });
  R.setPixelRatio(1); R.setSize(W, H, false); R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap; R.outputColorSpace = THREE.SRGBColorSpace;
  S = new THREE.Scene(); S.fog = new THREE.Fog('#141b33', 50, 120);
  CAM = new THREE.PerspectiveCamera(50, W / H, .1, 300);
  HEMI = new THREE.HemisphereLight('#fff', '#888', 1.2); S.add(HEMI); AMB = new THREE.AmbientLight('#ffffff', .25); S.add(AMB);
  SUN = new THREE.DirectionalLight('#fff', 2); SUN.castShadow = true; SUN.shadow.mapSize.set(2048, 2048);
  Object.assign(SUN.shadow.camera, { left: -32, right: 32, top: 32, bottom: -32, near: 1, far: 90 }); SUN.shadow.bias = -.0006; S.add(SUN, SUN.target);
  UI = document.getElementById('ui'); ui = UI.getContext('2d');
  buildWorld(); window.seek(0);
})();
