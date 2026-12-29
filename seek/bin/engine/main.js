// Máy dựng «Bin Đến Rồi» (bản chung). Dữ liệu tập nằm trong SPEC. window.seek(t) thuần theo t.
const SPEC = /*SPEC*/;
const TL = SPEC.timeline;
const W = 1080, H = 1920;
let THREE, R, S, CAM, UI, ui;
const SETS = {}, CH = {}, HOUSE = {};
const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
const lerp = (a, b, k) => a + (b - a) * k;
const ease = k => { k = clamp(k, 0, 1); return k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2; };
const easeOut = k => 1 - Math.pow(1 - clamp(k, 0, 1), 3);
const back = k => { k = clamp(k, 0, 1); const c = 1.9; return 1 + (c + 1) * Math.pow(k - 1, 3) + c * Math.pow(k - 1, 2); };
function rng(seed) { let s = seed >>> 0; return () => (s = (s * 1664525 + 1013904223) >>> 0) / 4294967296; }
const SENT = [];
for (const g of TL.segs) { const s = SENT[g.s] || (SENT[g.s] = { t0: g.t0, t1: g.t1 }); s.t1 = g.t1; }
const ST = i => SENT[i].t0;
const SF = (i, f) => SENT[i].t0 + (SENT[i].t1 - SENT[i].t0) * f;
const N_ON = Object.assign({ tu: 'on', huong: 'on', giao: 'on', n1: 'on', n2: 'off', bin: 'off', ong: 'on' }, SPEC.n_on || {});
const SHOTS = SPEC.shots;
