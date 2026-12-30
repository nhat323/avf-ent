// Lõi máy dựng v2 (Kenney CC0): nạp THREE + GLTFLoader từ chuỗi nhúng, nạp mô hình base64.
let THREE, GLTFLoader, PP;
const W = 1080, H = 1920;
const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
const lerp = (a, b, k) => a + (b - a) * k;
const ease = k => { k = clamp(k, 0, 1); return k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2; };
const easeOut = k => 1 - Math.pow(1 - clamp(k, 0, 1), 3);
const back = k => { k = clamp(k, 0, 1); const c = 1.9; return 1 + (c + 1) * Math.pow(k - 1, 3) + c * Math.pow(k - 1, 2); };
const smooth = k => { k = clamp(k, 0, 1); return k * k * (3 - 2 * k); };
function rng(seed) { let s = seed >>> 0; return () => (s = (s * 1664525 + 1013904223) >>> 0) / 4294967296; }
const b64buf = s => { const b = atob(s), u = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); return u.buffer; };
async function loadLibs() {
  const txt = id => document.getElementById(id).textContent;
  const blob = s => URL.createObjectURL(new Blob([s], { type: 'text/javascript' }));
  const tu = blob(txt('threesrc')); THREE = await import(tu);
  const JM = JSON.parse(txt('jsmsrc')), URLS = {};
  const res = (from, rel) => { const parts = from.split('/'); parts.pop(); for (const p of rel.split('/')) { if (p === '..') parts.pop(); else if (p !== '.') parts.push(p); } return parts.join('/'); };
  const url = k => { if (URLS[k]) return URLS[k]; const s = JM[k].replace(/from\s*'three'/g, `from '${tu}'`).replace(/from\s*'(\.[^']+)'/g, (m, r) => `from '${url(res(k, r))}'`); return (URLS[k] = blob(s)); };
  const imp = async k => await import(url(k));
  GLTFLoader = (await imp('loaders/GLTFLoader.js')).GLTFLoader;
  PP = { EffectComposer: (await imp('postprocessing/EffectComposer.js')).EffectComposer, RenderPass: (await imp('postprocessing/RenderPass.js')).RenderPass, BokehPass: (await imp('postprocessing/BokehPass.js')).BokehPass, UnrealBloomPass: (await imp('postprocessing/UnrealBloomPass.js')).UnrealBloomPass, OutputPass: (await imp('postprocessing/OutputPass.js')).OutputPass };
}
const ASSETS = JSON.parse(document.getElementById('assets').textContent);
const LOADERS = {};
function loaderFor(kit) {
  if (LOADERS[kit]) return LOADERS[kit];
  const m = new THREE.LoadingManager(); const tex = ASSETS.tex[kit] || {};
  m.setURLModifier(u => { const f = u.split('/').pop(); return tex[f] ? 'data:image/png;base64,' + tex[f] : u; });
  return (LOADERS[kit] = new GLTFLoader(m));
}
// chuyển vật liệu unlit sang vật liệu có ánh sáng để có bóng đổ, khối nổi
function litify(root, opt = {}) {
  root.traverse(o => { if (!o.isMesh) return; o.castShadow = true; o.receiveShadow = opt.recv !== false;
    const old = o.material; const mats = Array.isArray(old) ? old : [old];
    const nm = mats.map(m => { const n = new THREE.MeshStandardMaterial({ map: m.map || null, color: m.color ? m.color.clone() : 0xffffff, vertexColors: !!m.vertexColors, roughness: .85, metalness: 0, transparent: m.transparent, opacity: m.opacity, side: m.side });
      if (n.map) { n.map.colorSpace = THREE.SRGBColorSpace; n.map.magFilter = THREE.NearestFilter; n.map.minFilter = THREE.LinearMipmapLinearFilter; n.map.anisotropy = 4; } return n; });
    o.material = Array.isArray(old) ? nm : nm[0]; });
  return root;
}
const GLB = {};
async function parseGLB(name) { const k = name.split('/')[0]; return await loaderFor(k).parseAsync(b64buf(ASSETS.glb[name]), ''); }
async function model(name, opt) { if (!GLB[name]) GLB[name] = await parseGLB(name); const s = GLB[name].scene.clone(true); return litify(s, opt); }
