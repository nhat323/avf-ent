// ================= ĐỘNG TÁC =================
function pose(c, act, lt, dur) {
  const sw = Math.sin(lt * 7), br = Math.sin(lt * 2.2) * .03;
  c.armL.rotation.set(0, 0, 0); c.armR.rotation.set(0, 0, 0); c.legL.rotation.set(0, 0, 0); c.legR.rotation.set(0, 0, 0);
  c.head.rotation.set(0, 0, 0); c.body.rotation.set(0, 0, 0); c.body.position.y = 1.4; c.root.rotation.x = 0; c.root.rotation.z = 0;
  c.spoon.visible = c.bowl.visible = c.cup.visible = c.fishP.visible = c.pole.visible = false;
  let face = 'normal', dy = 0;
  c.armL.rotation.z = -.05 - br; c.armR.rotation.z = .05 + br; c.head.rotation.x = br;
  const walkCycle = k => { c.legL.rotation.x = Math.sin(lt * k) * .7; c.legR.rotation.x = -Math.sin(lt * k) * .7; c.armL.rotation.x = -Math.sin(lt * k) * .7; c.armR.rotation.x = Math.sin(lt * k) * .7; dy = Math.abs(Math.cos(lt * k)) * .12; };
  switch (act) {
    case 'walk': case 'walk2': case 'march': walkCycle(act === 'march' ? 9 : 7); if (act === 'march') face = 'angry'; break;
    case 'carrywalk': walkCycle(6); c.pole.visible = true; c.armR.rotation.x = -2.9; c.armR.rotation.z = .3; break;
    case 'carry': c.pole.visible = true; c.armR.rotation.x = -2.9; c.armR.rotation.z = .3; face = 'tired'; break;
    case 'talk': c.head.rotation.x = Math.sin(lt * 9) * .08; c.armR.rotation.x = -.6 - Math.sin(lt * 5) * .3; c.armR.rotation.z = .2; face = Math.sin(lt * 9) > 0 ? 'smile' : 'normal'; break;
    case 'hold': c.fishP.visible = true; c.armR.rotation.x = -1.3; face = 'smile'; break;
    case 'sad': c.head.rotation.x = .25; face = 'sad'; c.armL.rotation.z = -.02; c.armR.rotation.z = .02; break;
    case 'cheer': c.armL.rotation.z = -2.6 + sw * .2; c.armR.rotation.z = 2.6 - sw * .2; face = 'laugh'; dy = Math.abs(sw) * .25; break;
    case 'sit': c.legL.rotation.x = c.legR.rotation.x = -1.57; dy = -.75; c.root.position.z += 0; break;
    case 'sitcross': c.legL.rotation.x = c.legR.rotation.x = -1.57; dy = -.75; c.armL.rotation.x = c.armR.rotation.x = -1.4; c.armL.rotation.z = .9; c.armR.rotation.z = -.9; face = 'angry'; c.head.rotation.y = -.35; break;
    case 'runback': { const k = lt / dur; walkCycle(11); c.cup.visible = k > .55; c.root.rotation.y = k < .45 ? -1.57 : 1.57; face = 'shock'; break; }
    case 'hug': c.armL.rotation.x = c.armR.rotation.x = -1.4; c.armL.rotation.z = .5; c.armR.rotation.z = -.5; face = 'close'; break;
    case 'thump': { const k = (lt * 2.2) % 1; c.armR.rotation.x = -1.3; c.armR.rotation.z = -.7 + (k < .3 ? .25 : 0); c.armL.rotation.z = -1.0; face = 'smile'; c.head.rotation.x = -.15; break; }
    case 'nod': c.head.rotation.x = Math.max(0, Math.sin(lt * 6 + (c.ph || 0))) * .3; face = 'smile'; break;
    case 'give': c.armR.rotation.x = -1.4; c.head.rotation.x = .2; face = 'sad'; break;
    case 'angry': face = 'angry'; c.armL.rotation.z = -.6; c.armR.rotation.z = .6; c.armL.rotation.x = c.armR.rotation.x = -.4; break;
    case 'point': c.armR.rotation.x = -1.57; face = act === 'point' && c.o.scale < 1 ? 'laugh' : 'angry'; break;
    case 'pointup': c.armR.rotation.x = -2.2; face = 'angry'; break;
    case 'shock': face = 'shock'; c.armL.rotation.z = -.9; c.armR.rotation.z = .9; dy = lt < .3 ? Math.sin(lt / .3 * Math.PI) * .3 : 0; break;
    case 'laugh': face = 'laugh'; dy = Math.abs(Math.sin(lt * 10 + (c.ph || 0))) * .22; c.body.rotation.x = -.12; c.armL.rotation.z = -.5; c.armR.rotation.z = .5; break;
    case 'tap': case 'tapsmile': case 'tapme': c.bowl.visible = true; c.spoon.visible = true; c.armL.rotation.x = -1.2; c.armL.rotation.z = .35; { const tk = act === 'tapme' ? clamp((lt - 1.6) / .25, 0, 1) : (Math.sin(lt * 5) * .5 + .5); c.armR.rotation.x = -1.0 - (act === 'tapme' ? (1 - Math.abs(tk * 2 - 1)) * .6 : tk * .35); c.armR.rotation.z = -.45; } face = act === 'tapsmile' ? 'smile' : (act === 'tapme' ? 'smile' : 'normal'); break;
    case 'sleep': case 'sleephand': c.root.rotation.x = -Math.PI / 2; dy = 1.95; face = act === 'sleep' ? 'sleep' : 'tired'; if (act === 'sleephand') { c.armR.rotation.z = 1.3; } break;
    case 'climb': walkCycle(6); dy = clamp(lt / dur, 0, 1) * 2.2; break;
    case 'lean': c.body.rotation.x = .35; c.head.rotation.x = .2; face = 'angry'; c.armR.rotation.x = -1.1; break;
    case 'eat': c.bowl.visible = true; c.spoon.visible = true; c.armL.rotation.x = -1.2; c.armL.rotation.z = .35; c.armR.rotation.x = -1.9 - Math.max(0, Math.sin(lt * 4)) * .5; c.armR.rotation.z = -.4; face = 'smile'; c.head.rotation.y = .5; break;
    case 'freeze': face = 'shock'; break;
    case 'stare': face = 'normal'; break;
    case 'sweat': face = 'sweat'; c.armL.rotation.z = -.3; c.armR.rotation.x = -.5; break;
    case 'shout': face = 'shout'; c.armR.rotation.x = -1.57; c.armL.rotation.z = -.7; c.head.rotation.x = -.1; dy = Math.abs(Math.sin(lt * 14)) * .05; break;
    case 'tired': face = 'tired'; c.bowl.visible = true; c.armL.rotation.x = -1.2; c.armL.rotation.z = .35; c.head.rotation.x = .12; break;
    case 'idle': default: break;
  }
  if (c.forceFace) face = c.forceFace;
  const ft = faceTex(c.sk, face, c.o); if (c.faceM.map !== ft) { c.faceM.map = ft; c.faceM.needsUpdate = true; }
  return dy;
}

