# Nhạc nền + tiếng động + giọng -> am_thanh.m4a.  python3 am_thanh.py <thư mục tập> (cần spec.json, timeline.json, giong.wav)
import numpy as np, json, subprocess, wave, sys, os
os.chdir(sys.argv[1]); sr = 44100
sp = json.load(open('spec.json')); T = sp['timeline']['total']; N = int(T * sr); M = sp.get('music', {})
def inr(t, k): return any(a <= t < b for a, b in M.get(k, []))
def bell():
    t = np.arange(int(3 * sr)) / sr; y = sum(a * np.sin(2*np.pi*f*t) * np.exp(-dc*t) for f, a, dc in [(196,1,.9),(392,.6,1.2),(494,.35,1.6),(588,.3,2),(784,.2,3)]); return y * np.minimum(1, t/.004) * .38
def keng():
    t = np.arange(int(1.6 * sr)) / sr; y = sum(a * np.sin(2*np.pi*f*t) * np.exp(-dc*t) for f, a, dc in [(1568,1,2.2),(2350,.55,3),(3136,.35,4),(784,.25,1.5)]); return y * np.minimum(1, t/.003) * .4
def quac(n=1):
    out = []
    for _ in range(n):
        d = .22; t = np.arange(int(d*sr)) / sr; ph = 2*np.pi*np.cumsum(520*(1-.25*t/d))/sr
        y = (np.sign(np.sin(ph))*.6 + np.sin(2*ph)*.3) * np.sin(np.pi*t/d)**.6; out += [np.convolve(y, np.ones(6)/6, 'same')*.25, np.zeros(int(.08*sr))]
    return np.concatenate(out)
def noise(d, seed): return np.random.RandomState(seed).uniform(-1, 1, int(d*sr))
def tach(): n = int(.08*sr); return noise(.08, 3) * np.exp(-60*np.arange(n)/sr) * .35
def rip(): t = np.arange(int(.45*sr))/sr; return np.convolve(noise(.45, 5), np.ones(3)/3, 'same') * np.sin(np.pi*t/.45) * .22
def hatxi(big=1.0):
    a = int(.18*sr); t1 = np.arange(a)/sr; inh = noise(.18, 7) * (t1/.18)**2 * .05          # hít vào "hắt"
    b = int(.35*sr); t2 = np.arange(b)/sr; burst = np.convolve(noise(.35, 9), np.ones(4)/4, 'same') * np.exp(-7*t2) * .5   # "xì"
    tone = np.sin(2*np.pi*np.cumsum(420 - 200*t2/.35)/sr) * np.exp(-9*t2) * .18
    return np.concatenate([inh, burst + tone]) * big
def pluck(f, a):
    n = int(sr); L = int(sr/f); buf = np.random.RandomState(int(f*10)).uniform(-1, 1, L); out = np.zeros(n)
    for i in range(n): out[i] = buf[i % L]; buf[i % L] = .5*(buf[i % L] + buf[(i+1) % L])*.996
    return out * a
notes = {'C':[261.6,329.6,392.0],'G':[196.0,246.9,392.0],'Am':[220.0,261.6,329.6],'F':[174.6,220.0,349.2]}
cache = {}; mus = np.zeros(N); beat = 60/100; t = 0; i = 0
while t < T - 1:
    soft, sad = inr(t, 'soft') or inr(t, 'sad'), inr(t, 'sad')
    prog = ['Am','F','C','G'] if sad else (['C','Am','F','G'] if soft else ['C','G','Am','F'])
    ch = notes[prog[(i//8) % 4]]; st = i % 8
    if soft and st % 2: t += beat/2; i += 1; continue
    f = ch[[0,1,2,1,0,2,1,2][st]] * (2 if (st % 4 == 3 and not soft) else 1); a = .07 if soft else .095
    for ff, aa in [(f, a)] + ([(ch[0]/2, a*1.2)] if st == 0 else []):
        k = (round(ff, 1), aa); y = cache.setdefault(k, pluck(ff, aa)); s = int(t*sr); e = min(N, s+len(y)); mus[s:e] += y[:e-s]
    t += beat/2; i += 1
for a, b in M.get('mute', []):
    s, e = int(a*sr), int(b*sr); r = int(.3*sr); m = np.ones(e-s); m[:r] = np.linspace(1, 0, r); m[r:-r] = 0; m[-r:] = np.linspace(0, 1, r); mus[s:e] *= m
mus[-int(1.6*sr):] *= np.linspace(1, 0, int(1.6*sr))
sfx = np.zeros(N); K = {'bell': bell, 'keng': keng, 'quac': lambda: quac(1), 'quac2': lambda: quac(2), 'tach': tach, 'rip': rip, 'hatxi': hatxi}
ev = [(x['t'], x['k']) for x in sp.get('sfx', []) if x.get('k')] + [(f['t'], f.get('k', 'hatxi' if 'HẮT' in f['txt'] else '')) for f in sp.get('fx', [])]
for tt, k in ev:
    if k not in K: continue
    y = K[k](); s = int(tt*sr); e = min(N, s+len(y)); sfx[s:e] += y[:e-s]
def save(n, x):
    x = np.clip(x, -1, 1); w = wave.open(n, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x*32767).astype(np.int16).tobytes()); w.close()
save('nhac.wav', mus); save('sfx.wav', sfx)
subprocess.run(['ffmpeg','-v','error','-y','-i','giong.wav','-i','nhac.wav','-i','sfx.wav','-filter_complex','[0:a]volume=1.6,acompressor=threshold=-18dB:ratio=3,asplit=2[v1][v2];[1:a]volume=0.9[m];[m][v1]sidechaincompress=threshold=0.05:ratio=6:release=300[md];[md][v2][2:a]amix=inputs=3:normalize=0,alimiter=limit=0.95[o]','-map','[o]','-ar','44100','-c:a','aac','-b:a','160k','am_thanh.m4a'], check=True)
print('am_thanh.m4a ok')
