// ---- mặt nhân vật ----
const FACE = {};
function faceTex(skin, kind, ex) {
  const key = skin + kind + JSON.stringify(ex); if (FACE[key]) return FACE[key];
  return FACE[key] = canvasTex(256, 256, (g, w, h) => {
    g.fillStyle = skin; g.fillRect(0, 0, w, h);
    g.fillStyle = '#1c1c1c'; g.strokeStyle = '#1c1c1c'; g.lineCap = 'round';
    const eye = (x, y) => {
      if (kind === 'close' || kind === 'sleep') { g.lineWidth = 9; g.beginPath(); g.arc(x, y - 4, 16, .2 * Math.PI, .8 * Math.PI); g.stroke(); return; }
      if (kind === 'laugh') { g.lineWidth = 10; g.beginPath(); g.arc(x, y + 10, 16, 1.15 * Math.PI, 1.85 * Math.PI); g.stroke(); return; }
      const r = kind === 'shock' ? 20 : 15; g.beginPath(); g.ellipse(x, y, r * .8, r, 0, 0, 7); g.fill();
      g.fillStyle = '#fff'; g.beginPath(); g.arc(x - 4, y - 6, 5, 0, 7); g.fill(); g.fillStyle = '#1c1c1c';
    };
    eye(88, 112); eye(168, 112);
    g.lineWidth = 9;
    if (kind === 'angry' || kind === 'shout') { g.beginPath(); g.moveTo(60, 74); g.lineTo(112, 92); g.moveTo(196, 74); g.lineTo(144, 92); g.stroke(); }
    if (kind === 'sad' || kind === 'sweat' || kind === 'tired') { g.beginPath(); g.moveTo(64, 90); g.lineTo(110, 78); g.moveTo(192, 90); g.lineTo(146, 78); g.stroke(); }
    g.beginPath();
    if (kind === 'smile' || kind === 'laugh') { g.fillStyle = '#7a1f1f'; g.beginPath(); g.moveTo(92, 168); g.quadraticCurveTo(128, 222, 164, 168); g.closePath(); g.fill(); }
    else if (kind === 'shock' || kind === 'shout') { g.fillStyle = '#7a1f1f'; g.beginPath(); g.ellipse(128, 182, 20, kind === 'shout' ? 26 : 18, 0, 0, 7); g.fill(); }
    else if (kind === 'sad' || kind === 'tired') { g.beginPath(); g.arc(128, 206, 30, 1.2 * Math.PI, 1.8 * Math.PI); g.stroke(); }
    else if (kind === 'sleep') { g.beginPath(); g.moveTo(112, 186); g.lineTo(144, 186); g.stroke(); }
    else { g.beginPath(); g.arc(128, 160, 30, .2 * Math.PI, .8 * Math.PI); g.stroke(); }
    if (kind === 'sweat' || kind === 'sleep' || kind === 'tired') { g.fillStyle = '#74c0fc'; g.beginPath(); g.moveTo(212, 60); g.quadraticCurveTo(230, 96, 212, 104); g.quadraticCurveTo(194, 96, 212, 60); g.fill(); }
    if (ex.blush) { g.fillStyle = 'rgba(255,120,120,.45)'; g.beginPath(); g.ellipse(60, 150, 18, 10, 0, 0, 7); g.ellipse(196, 150, 18, 10, 0, 0, 7); g.fill(); }
    if (ex.glasses) { g.lineWidth = 7; g.strokeStyle = '#222'; g.strokeRect(58, 88, 60, 48); g.strokeRect(138, 88, 60, 48); g.beginPath(); g.moveTo(118, 106); g.lineTo(138, 106); g.stroke(); }
    if (ex.stache) { g.fillStyle = '#2b2b2b'; g.beginPath(); g.ellipse(104, 150, 26, 10, -.2, 0, 7); g.ellipse(152, 150, 26, 10, .2, 0, 7); g.fill(); }
  });
}
// ---- nhân vật khối vuông ----
function makeChar(o) {
  const root = new THREE.Group(); const sk = o.skin || '#f6d29b';
  const skinM = mat(sk);
  const hip = new THREE.Group(); hip.position.y = 1.4; root.add(hip);
  const legL = new THREE.Group(), legR = new THREE.Group(); legL.position.set(-.33, 1.4, 0); legR.position.set(.33, 1.4, 0); root.add(legL, legR);
  box(.6, 1.4, .62, o.pants || '#3b5bdb', 0, -.7, 0, legL); box(.6, 1.4, .62, o.pants || '#3b5bdb', 0, -.7, 0, legR);
  const body = new THREE.Group(); body.position.y = 1.4; root.add(body);
  box(1.32, 1.4, .66, o.shirt || '#ff6b6b', 0, .7, 0, body);
  if (o.tie) box(.22, 1.0, .05, o.tie, 0, .8, .35, body);
  if (o.apron) box(1.0, 1.1, .05, o.apron, 0, .6, .35, body);
  const armL = new THREE.Group(), armR = new THREE.Group(); armL.position.set(-.94, 1.32, 0); armR.position.set(.94, 1.32, 0); body.add(armL, armR);
  box(.56, 1.36, .6, o.sleeve || o.shirt || '#ff6b6b', 0, -.6, 0, armL); box(.56, 1.36, .6, o.sleeve || o.shirt || '#ff6b6b', 0, -.6, 0, armR);
  box(.52, .3, .56, skinM, 0, -1.3, 0, armL); box(.52, .3, .56, skinM, 0, -1.3, 0, armR);
  const head = new THREE.Group(); head.position.y = 1.4; body.add(head);
  const faceM = new THREE.MeshLambertMaterial({ map: faceTex(sk, 'normal', o) });
  const hm = box(1.14, 1.14, 1.14, [skinM, skinM, skinM, skinM, faceM, skinM], 0, .6, 0, head);
  if (o.hair) { box(1.24, .34, 1.24, o.hair, 0, 1.28, 0, head); box(1.24, .9, .3, o.hair, 0, .86, -.5, head); if (o.long) box(1.24, 1.5, .32, o.hair, 0, .4, -.58, head); if (o.bun) box(.5, .5, .5, o.hair, 0, 1.4, -.5, head); }
  if (o.hat) { const c = new THREE.Mesh(new THREE.CylinderGeometry(.5, .5, .9, 20), mat('#1b1b1b')); c.position.y = 1.65; head.add(c); const b = new THREE.Mesh(new THREE.CylinderGeometry(.85, .85, .08, 20), mat('#1b1b1b')); b.position.y = 1.2; head.add(b); const band = new THREE.Mesh(new THREE.CylinderGeometry(.51, .51, .16, 20), mat('#e0a800')); band.position.y = 1.32; head.add(band); }
  if (o.cap) { box(1.22, .3, 1.22, o.cap, 0, 1.3, 0, head); box(1.0, .1, .5, o.cap, 0, 1.18, .78, head); }
  // đạo cụ tay phải
  const spoon = new THREE.Group(); spoon.visible = false; armR.add(spoon); spoon.position.set(0, -1.5, .25);
  box(.08, .08, .8, '#dcdcdc', 0, 0, .35, spoon); box(.22, .06, .3, '#dcdcdc', 0, 0, .82, spoon);
  const bowl = new THREE.Mesh(new THREE.CylinderGeometry(.42, .26, .3, 16), mat('#f8f9fa')); bowl.visible = false; armL.add(bowl); bowl.position.set(0, -1.6, .35);
  const cup = new THREE.Mesh(new THREE.CylinderGeometry(.22, .18, .6, 12), mat('#e8c39e')); cup.visible = false; armR.add(cup); cup.position.set(0, -1.6, .2);
  const fishP = box(1.2, .4, .14, '#74a9cf', 0, -1.6, .5, armR); fishP.visible = false;
  const pole = new THREE.Group(); pole.visible = false; root.add(pole); pole.position.set(0, 2.95, 0);
  const pl = new THREE.Mesh(new THREE.CylinderGeometry(.07, .07, 4.4, 8), mat('#a0703c')); pl.rotation.z = Math.PI / 2; pole.add(pl);
  for (const sx of [-2, 2]) { const s = new THREE.Mesh(new THREE.CylinderGeometry(.03, .03, 1.6, 4), mat('#6b4f2a')); s.position.set(sx, -.8, 0); pole.add(s); const bk = new THREE.Mesh(new THREE.CylinderGeometry(.55, .45, .6, 14), mat('#c9a063')); bk.position.set(sx, -1.7, 0); bk.castShadow = true; pole.add(bk); }
  root.traverse(m => { if (m.isMesh) m.castShadow = true; });
  root.rotation.order = 'YXZ';
  root.scale.setScalar(o.scale || 1);
  if (o.wide) { body.scale.x = 1.25; }
  S.add(root);
  return { root, hip, body, head, armL, armR, legL, legR, faceM, o, sk, spoon, bowl, cup, fishP, pole, chest: new THREE.Vector3() };
}
