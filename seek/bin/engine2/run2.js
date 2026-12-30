// Diễn viên + dòng thời gian + máy quay + chữ. window.seek(t) thuần theo t.
const SPEC = /*SPEC*/;
const TL = SPEC.timeline, END = SPEC.end || TL.total;
let R, S, CAM, ui, HEMI, SUN, DUCK, COMP, BOKEH, BLOOM;
const CH = {};
const LIGHT = { day: { top: '#5fb3ff', bot: '#d9f0ff', hemi: ['#ffffff', '#7d8a6a', 1.25], sun: ['#fff1d6', 2.6], fog: '#cfe9ff', exp: 1.0 },
  eve: { top: '#ff9a5c', bot: '#ffd9a8', hemi: ['#ffd2a8', '#6b4a3a', 1.0], sun: ['#ffb070', 2.4], fog: '#f6c08f', exp: 1.0, sunlow: 1 },
  night: { top: '#0d1433', bot: '#2a3566', hemi: ['#6f80c8', '#151826', .55], sun: ['#9fb2ff', .55], fog: '#1a2244', exp: 1.15, lamps: 1 },
  room: { top: '#f3d9a6', bot: '#f3d9a6', hemi: ['#fff1d6', '#8a6a4a', 1.35], sun: ['#ffe6bf', 1.2], fog: '#f3d9a6', exp: 1.05 },
  roomnight: { top: '#0d1433', bot: '#2a3566', hemi: ['#8a8fb8', '#2a2430', .5], sun: ['#7d8fd6', .2], fog: '#1a2244', exp: 1.1, lamps: 1 } };
const BG = {}; const LAMPS = [];
const BONES = ['root', 'torso', 'head', 'arm-left', 'arm-right', 'leg-left', 'leg-right'];
async function makeActor(id, c) {
  const g = await parseGLB('ch/character-' + c.m); const root = litify(g.scene); root.scale.setScalar(c.s || SC.ch);
  const grp = new THREE.Group(); grp.add(root); S.add(grp); grp.visible = false;
  const mixer = new THREE.AnimationMixer(root); const A = {}; for (const cl of g.animations) { const a = mixer.clipAction(cl); a.enabled = true; a.setEffectiveWeight(0); a.play(); A[cl.name] = { a, d: cl.duration }; }
  const B = {}; root.traverse(o => { if (BONES.includes(o.name)) B[o.name] = o; });
  const C = { id, c, grp, root, mixer, A, B, off: (c.off || 0) }; C.rest = {}; for (const n of BONES) if (B[n]) C.rest[n] = B[n].rotation.clone(); addLook(C); return C;
}
// ===== quỹ đạo: nội suy tuyến tính rồi làm mượt bằng trung bình cửa sổ (bo góc, tăng/giảm tốc tự nhiên)
function linPos(p, t) { if (t <= p[0][0]) return [p[0][1], p[0][2]]; const n = p.length - 1; if (t >= p[n][0]) return [p[n][1], p[n][2]];
  for (let i = 0; i < n; i++) if (t < p[i + 1][0]) { const k = (t - p[i][0]) / (p[i + 1][0] - p[i][0]); return [lerp(p[i][1], p[i + 1][1], k), lerp(p[i][2], p[i + 1][2], k)]; } }
function pos(p, t) { let x = 0, z = 0; const N = 9, Wd = .45; for (let i = 0; i < N; i++) { const q = linPos(p, t - Wd / 2 + Wd * i / (N - 1)); x += q[0]; z += q[1]; } return [x / N, z / N]; }
function speedAt(p, t) { const a = pos(p, t - .04), b = pos(p, t + .04); return [Math.hypot(b[0] - a[0], b[1] - a[1]) / .08, Math.atan2(b[0] - a[0], b[1] - a[1])]; }
function distAt(p, t) { const t0 = p[0][0] - .3; let d = 0, prev = pos(p, t0); const st = 1 / 30; for (let u = t0 + st; u <= t + 1e-6; u += st) { const q = pos(p, u); d += Math.hypot(q[0] - prev[0], q[1] - prev[1]); prev = q; } return d; }
const angLerp = (a, b, k) => { let d = ((b - a + Math.PI) % (2 * Math.PI) + 2 * Math.PI) % (2 * Math.PI) - Math.PI; return a + d * k; };
function shotAt(t) { let i = 0; for (let k = 0; k < SPEC.shots.length; k++) if (t >= SPEC.shots[k].t0) i = k; return [SPEC.shots[i], i]; }
function chPos(sh, id, t) { const d = sh.ch[id]; if (!d) return null; return pos(d.p, t); }
function faceYaw(sh, d, t, me) { let f = d.face; if (d.faces) for (const [ft, fv] of d.faces) if (t >= ft) f = fv;
  if (f == null) return null; if (typeof f === 'number') return f * Math.PI / 180;
  const q = typeof f === 'string' ? (f === 'cam' ? camAt(sh, t)[0].slice(0) : chPos(sh, f, t)) : f; if (!q) return null; const tx = f === 'cam' ? q[0] - SETX[sh.set] : q[0], tz = f === 'cam' ? q[2] : q[1]; return Math.atan2(tx - me[0], tz - me[1]); }
function rawYaw(sh, d, t) { const me = pos(d.p, t); const [v, mv] = speedAt(d.p, t); const fy = faceYaw(sh, d, t, me); const k = smooth((v - .15) / .5); if (fy == null) return mv; return angLerp(fy, mv, k); }
function yawAt(sh, d, t) { let sx = 0, sy = 0; for (let i = 0; i < 7; i++) { const a = rawYaw(sh, d, t - .32 * i / 6); const w = 1 - i / 8; sx += Math.sin(a) * w; sy += Math.cos(a) * w; } return Math.atan2(sx, sy); }
// ===== động tác thủ công cộng thêm (khớp: x = vung trước/sau, z = dang ngang)
function addPose(a, lt, B, dur) {
  const T = B.torso.rotation, Hd = B.head.rotation, aL = B['arm-left'].rotation, aR = B['arm-right'].rotation; let dy = 0;
  switch (a) {
    case 'sneeze': { const k = lt % (dur || 1.1); const inh = smooth(k / .5) * (k < .58 ? 1 : 0), ach = k >= .5 ? Math.max(0, 1 - (k - .58) / .45) * smooth((k - .5) / .08) : 0;
      Hd.x += -.55 * inh + .75 * ach; T.x += -.18 * inh + .5 * ach; aL.x += -.5 * inh + .6 * ach; aR.x += -.9 * inh - .2 * ach; aR.z += .3 * inh; dy = .04 * inh; break; }
    case 'crossarms': aL.x += -1.25; aR.x += -1.25; aL.z += -.75; aR.z += .75; Hd.x += -.12; break;
    case 'wave': aR.z += 2.5 + Math.sin(lt * 9) * .35; Hd.z += Math.sin(lt * 4.5) * .06; break;
    case 'talk': aR.x += -.7 - Math.max(0, Math.sin(lt * 5.2)) * .5; aR.z += .25; aL.x += -.3 - Math.max(0, Math.sin(lt * 4.1 + 1)) * .35; Hd.x += Math.sin(lt * 7) * .07; Hd.y += Math.sin(lt * 2.3) * .12; break;
    case 'laugh': T.x += -.15 - Math.abs(Math.sin(lt * 11)) * .1; Hd.x += -.35; aL.x += -.6; aR.x += -.6; aL.z += -.35; aR.z += .35; dy = Math.abs(Math.sin(lt * 11)) * .04; break;
    case 'shock': { const k = smooth(lt / .18); aL.z += -2.2 * k; aR.z += 2.2 * k; Hd.x += -.3 * k; T.x += -.2 * k; dy = Math.max(0, Math.sin(Math.min(lt, .3) / .3 * Math.PI)) * .12; break; }
    case 'point': aR.x += -1.55; Hd.y += .1; break;
    case 'shy': aL.x += -.4; aR.x += -.4; aL.z += -.5; aR.z += .5; Hd.x += .35; T.x += .1; break;
    case 'hipsangry': aL.z += -.9; aR.z += .9; aL.x += .35; aR.x += .35; Hd.x += -.1; T.x += -.05; break;
  }
  return dy;
}
const CUSTOM = new Set(['sneeze', 'crossarms', 'wave', 'talk', 'laugh', 'shock', 'point', 'shy', 'hipsangry']);
function evalActor(sh, id, t) {
  const C = CH[id], d = sh.ch[id]; if (!d) { C.grp.visible = false; return; } C.grp.visible = true;
  const ox = SETX[sh.set]; const [x, z] = pos(d.p, t); const [v] = speedAt(d.p, t); const yaw = yawAt(sh, d, t);
  C.grp.position.set(ox + x, 0, z); C.grp.rotation.y = yaw;
  // lớp động tác: tìm động tác đang diễn + trọng số chuyển 0.22 s
  let act = null, aw = 0, alt = 0; const acts = d.acts || [];
  for (const [t0, t1, name, rate, base] of acts) { if (t < t0 - .01 || t > t1 + .22) continue; const w = Math.min(smooth((t - t0 + .01) / .22), 1 - smooth((t - t1) / .22)); if (w > aw) { act = { name, rate: rate || 1, base, t0, t1 }; aw = w; alt = (t - t0) * (rate || 1); } }
  const ww = smooth((v - .15) / .6), runw = smooth((v - 2.6) / .8);
  for (const k in C.A) C.A[k].a.setEffectiveWeight(0);
  const set = (n, w, tm, loop = true) => { const q = C.A[n]; if (!q || w <= 0) return; q.a.setEffectiveWeight(w); q.a.time = loop ? ((tm % q.d) + q.d) % q.d : clamp(tm, 0, q.d - 1e-4); };
  const custom = act && CUSTOM.has(act.name); const baseW = custom ? 1 : 1 - aw;
  const ph = distAt(d.p, t) / (C.c.stride || 1.25) * C.A.walk.d;
  set('idle', baseW * (1 - ww), t * .9 + C.off);
  set('walk', baseW * ww * (1 - runw), ph);
  set('sprint', baseW * ww * runw, distAt(d.p, t) / 2.2 * C.A.sprint.d);
  if (act && !custom) { const one = ['die', 'pick-up', 'interact-right', 'interact-left', 'attack-kick-right', 'attack-melee-right', 'sit'].includes(act.name); set(act.name, aw, alt * (one ? .35 : 1), !one); }
  for (const n of BONES) if (C.B[n] && C.rest[n]) C.B[n].rotation.copy(C.rest[n]); // xoá dư quay đầu từ khung trước (clip thiếu rãnh, vd sit)
  C.mixer.update(0);
  let dy = 0; if (custom) { const B = C.B; const sv = BONES.map(n => B[n] ? B[n].rotation.clone() : null);
    dy = addPose(act.name, alt, B, act.base); BONES.forEach((n, i) => { if (!B[n] || !sv[i]) return; const r = B[n].rotation; r.x = lerp(sv[i].x, r.x, aw); r.y = lerp(sv[i].y, r.y, aw); r.z = lerp(sv[i].z, r.z, aw); }); dy *= aw; }
  // nhìn theo: xoay đầu về phía mục tiêu (giới hạn ±65°)
  let lk = d.look; if (d.looks) for (const [lt0, lv] of d.looks) if (t >= lt0) lk = lv;
  if (lk) { const q = lk === 'cam' ? (() => { const c = camAt(sh, t)[0]; return [c[0] - ox, c[2]]; })() : (typeof lk === 'string' ? chPos(sh, lk, t) : lk); if (q) { let rel = Math.atan2(q[0] - x, q[1] - z) - yaw; rel = Math.atan2(Math.sin(rel), Math.cos(rel)); C.B.head.rotation.y += clamp(rel, -1.15, 1.15); C.B.torso.rotation.y += clamp(rel, -1.15, 1.15) * .25; } }
  C.grp.position.y = dy;
  // nét mặt
  let ex = d.ex || null; if (d.exs) for (const [et, ev] of d.exs) if (t >= et) ex = ev;
  if (act && aw > .5 && AUTO_EX[act.name] && !(d.exlock)) ex = (d.exs || d.ex) && ex && ex !== 'normal' && !AUTO_EX[act.name] ? ex : AUTO_EX[act.name];
  if (!ex) ex = C.c.ex || 'normal';
  const bl = ((t + C.off * 2.3) % 3.4) < .11; C.faceM.map = faceTex(C.skin, ex, bl);
}
// ===== máy quay
function camAt(sh, t) { const c = sh.cam; const k = ease((t - sh.t0) / (sh.t1 - sh.t0)); const ox = SETX[sh.set];
  const p = [0, 1, 2].map(i => lerp(c[0][i], c[2][i], k)), q = [0, 1, 2].map(i => lerp(c[1][i], c[3][i], k));
  const hs = sh.still ? 0 : .025; p[0] += Math.sin(t * .9) * hs + ox; p[1] += Math.sin(t * 1.3 + 1) * hs; q[0] += ox + Math.sin(t * .7) * hs * .5; return [p, q]; }
function evalDuck(sh, t) { const d = sh.duck; DUCK.root.visible = !!d; if (!d) return; const ox = SETX[sh.set]; const [x, z] = pos(d.p, t); const [v, mv] = speedAt(d.p, t);
  DUCK.root.position.set(ox + x, 0, z); DUCK.root.rotation.y = v > .1 ? mv : (d.face || 0) * Math.PI / 180; const w = Math.min(1, v * 2);
  DUCK.lL.rotation.x = Math.sin(t * 14) * .6 * w; DUCK.lR.rotation.x = -Math.sin(t * 14) * .6 * w; DUCK.root.rotation.z = Math.sin(t * 14) * .1 * w; DUCK.neck.rotation.x = Math.sin(t * 7) * .15 * w + (d.bow && t > d.bow ? Math.max(0, Math.sin((t - d.bow) * 5)) * .8 : 0); }
function place(t) {
  const [sh, si] = shotAt(t); const ln = sh.light || (sh.set === 'phong' ? 'room' : 'day'); const L = LIGHT[ln];
  if (!BG[ln]) BG[ln] = canvasTex(4, 256, (c, w, h) => { const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, L.top); g.addColorStop(1, L.bot); c.fillStyle = g; c.fillRect(0, 0, w, h); if (ln === 'night') { } });
  S.background = BG[ln]; S.fog.color.set(L.fog); for (const lp of LAMPS) lp.intensity = L.lamps ? lp.userData.on : lp.userData.off;
  HEMI.color.set(L.hemi[0]); HEMI.groundColor.set(L.hemi[1]); HEMI.intensity = L.hemi[2]; SUN.color.set(L.sun[0]); SUN.intensity = L.sun[1]; R.toneMappingExposure = L.exp;
  for (const id in CH) evalActor(sh, id, t); evalDuck(sh, t);
  const [p, q] = camAt(sh, t); CAM.position.set(...p); CAM.lookAt(...q); CAM.fov = sh.fov || 50; CAM.updateProjectionMatrix();
  SUN.position.set(q[0] + 14, L.sunlow ? 9 : 26, q[2] + 12); SUN.target.position.set(q[0], 0, q[2]); SUN.target.updateMatrixWorld();
  return { sh, si, lt: t - sh.t0 };
}
// ===== lớp chữ (cụm ý, chữ đang đọc sáng vàng)
const KEYW = new RegExp(SPEC.keyw || 'bin', 'i');
const SEGS = TL.segs.filter(g => g.t0 < END).map(g => { const w = g.text.replace(/[,.]+$/, '').split(/\s+/).filter(Boolean); const syl = w.map(x => x.length + 2); const tot = syl.reduce((a, b) => a + b, 0); let acc = 0; const wt = w.map(x => { const t0 = g.t0 + (g.t1 - g.t0) * acc / tot; acc += x.length + 2; return t0; }); return { t0: g.t0, t1: g.t1, w, wt }; });
for (let i = 0; i < SEGS.length - 1; i++) if (SEGS[i + 1].t0 - SEGS[i].t1 < .7) SEGS[i].t1 = SEGS[i + 1].t0;
function stroked(txt, x, y, size, fill, sw, rot = 0, sc = 1) { ui.save(); ui.translate(x, y); ui.rotate(rot); ui.scale(sc, sc); ui.font = `800 ${size}px BVP`; ui.textAlign = 'center'; ui.textBaseline = 'middle'; ui.lineJoin = 'round'; ui.lineWidth = sw; ui.strokeStyle = '#111'; ui.strokeText(txt, 0, 0); ui.fillStyle = fill; ui.fillText(txt, 0, 0); ui.restore(); }
function drawSub(t) {
  const g = SEGS.find(s => t >= s.t0 && t < s.t1); if (!g) return;
  ui.font = '800 84px BVP'; const size = ui.measureText(g.w.join(' ')).width > 1700 ? 70 : 84; ui.font = `800 ${size}px BVP`; const sp = ui.measureText(' ').width;
  const lines = [[]]; let lw = 0; const totw = g.w.reduce((a, x) => a + ui.measureText(x).width + sp, 0); const lim = totw > 900 ? Math.min(900, totw / 2 + 60) : 900;
  for (let i = 0; i < g.w.length; i++) { const ww = ui.measureText(g.w[i]).width; if (lw + ww > lim && lines[lines.length - 1].length) { lines.push([]); lw = 0; } lines[lines.length - 1].push(i); lw += ww + sp; }
  if (lines.length > 1 && lines[lines.length - 1].length === 1 && lines[lines.length - 2].length >= 3) lines[lines.length - 1].unshift(lines[lines.length - 2].pop());
  const pk = back((t - g.t0) / .16); const y0 = 1300 - (lines.length - 1) * 50;
  lines.forEach((ln, li) => { const tw = ln.reduce((a, i) => a + ui.measureText(g.w[i]).width, 0) + sp * (ln.length - 1); let x = W / 2 - tw / 2;
    for (const i of ln) { const ww = ui.measureText(g.w[i]).width; const cur = t >= g.wt[i]; const kw = KEYW.test(g.w[i]);
      ui.save(); ui.translate(x + ww / 2, y0 + li * size * 1.18); ui.scale(.75 + .25 * pk, .75 + .25 * pk); ui.textAlign = 'center'; ui.textBaseline = 'middle'; ui.lineJoin = 'round'; ui.lineWidth = 18; ui.strokeStyle = '#111'; ui.strokeText(g.w[i], 0, 0);
      ui.fillStyle = cur ? (kw ? '#ffd60a' : '#fff3a6') : 'rgba(255,255,255,.92)'; if (cur && !kw && t > (g.wt[i + 1] || g.t1)) ui.fillStyle = '#ffffff'; ui.fillText(g.w[i], 0, 0); ui.restore(); x += ww + sp; } });
}
function headScreen(C) { const v = new THREE.Vector3(); C.B.head.getWorldPosition(v); v.y += .25; v.project(CAM); return [(v.x + 1) / 2 * W, (1 - v.y) / 2 * H, v.z < 1]; }
function drawUI(t, info) {
  ui.clearRect(0, 0, W, H); const sh = info.sh;
  // viền tối nhẹ cho chiều sâu
  const vg = ui.createRadialGradient(W / 2, H * .45, 500, W / 2, H * .45, 1250); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(0,0,0,.28)'); ui.fillStyle = vg; ui.fillRect(0, 0, W, H);
  if (sh.sign) { const st = sh.sign.at; if (t >= st) { ui.font = '800 92px BVP'; const fs = Math.min(92, Math.floor(92 * 960 / ui.measureText(sh.sign.t).width)); stroked(sh.sign.t, W / 2, 400, fs, sh.sign.c || '#ffd60a', Math.max(12, fs / 5), -.04, back((t - st) / .35)); } }
  for (const f of SPEC.fx || []) { const d = t - f.t; if (d < 0 || d > 1.0) continue; const C = CH[f.who]; if (!C || !C.grp.visible) continue; const [x, y, ok] = headScreen(C); if (!ok) continue; const big = f.big || 1;
    for (let r = 0; r < 3; r++) { const rd = d - r * .1; if (rd < 0) continue; ui.strokeStyle = `rgba(255,255,255,${(1 - rd / .7) * .9})`; ui.lineWidth = 10 * big; ui.beginPath(); ui.arc(x, y, (30 + rd * 420) * big, 0, 7); ui.stroke(); }
    if (d < .85) stroked(f.txt, clamp(x + 110 * big, 250, 830), Math.max(250, y - 150 * big), 104 * big, f.c || '#ffd60a', 20 * big, -.15, back(d / .22)); }
  drawSub(t);
}
window.seek = function (t) { t += SEG_OFF; const info = place(t); const sh = info.sh; const [p, q] = camAt(sh, t);
  const fd = sh.focus || Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]); BOKEH.uniforms.focus.value = fd; BOKEH.uniforms.aperture.value = sh.ap != null ? sh.ap : (fd < 6 ? .03 : fd < 12 ? .014 : .004); BOKEH.uniforms.maxblur.value = .012;
  COMP.render(); drawUI(t, info); };
const SEG_OFF = /*SEG_OFF*/0;
window.ready = (async () => {
  await loadLibs(); await document.fonts.load('800 60px BVP'); await document.fonts.ready;
  R = new THREE.WebGLRenderer({ canvas: document.getElementById('gl'), antialias: true, preserveDrawingBuffer: true });
  R.setPixelRatio(1); R.setSize(W, H, false); R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap; R.outputColorSpace = THREE.SRGBColorSpace; R.toneMapping = THREE.ACESFilmicToneMapping;
  S = new THREE.Scene(); const L = LIGHT.day;
  S.background = canvasTex(4, 256, (c, w, h) => { const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, L.top); g.addColorStop(1, L.bot); c.fillStyle = g; c.fillRect(0, 0, w, h); });
  S.fog = new THREE.Fog(L.fog, 45, 150);
  CAM = new THREE.PerspectiveCamera(50, W / H, .1, 400);
  HEMI = new THREE.HemisphereLight('#fff', '#888', 1.2); S.add(HEMI);
  SUN = new THREE.DirectionalLight('#fff', 2); SUN.castShadow = true; SUN.shadow.mapSize.set(2048, 2048); Object.assign(SUN.shadow.camera, { left: -22, right: 22, top: 22, bottom: -22, near: 1, far: 80 }); SUN.shadow.bias = -.0004; SUN.shadow.normalBias = .02; S.add(SUN, SUN.target);
  ui = document.getElementById('ui').getContext('2d');
  const US = new Set(SPEC.shots.map(s => s.set)); if (US.has("pho")) await buildPho(); if (US.has("cho")) await buildCho(); if (SPEC.shots.some(s => s.set === "phong")) await buildPhong(); DUCK = buildDuck();
  for (const id in SPEC.cast) CH[id] = await makeActor(id, SPEC.cast[id]);
  COMP = new PP.EffectComposer(R); COMP.setPixelRatio(1); COMP.setSize(W, H); COMP.addPass(new PP.RenderPass(S, CAM));
  BOKEH = new PP.BokehPass(S, CAM, { focus: 5, aperture: .01, maxblur: .009 }); COMP.addPass(BOKEH);
  BLOOM = new PP.UnrealBloomPass(new THREE.Vector2(W / 2, H / 2), .22, .5, .92); COMP.addPass(BLOOM); COMP.addPass(new PP.OutputPass());
  window.seek(0);
})();
