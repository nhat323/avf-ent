# Cắt lặng đầu/cuối từng đoạn giọng W87, ghép lại với khoảng nghỉ chuẩn kênh (phẩy 0,25 s, cuối câu 0,6 s).
# python3 timeline.py <thư mục có tts.json + seg/> [câu:giây,...]   -> timeline.json, giong.wav
import json, subprocess, sys, os
d0 = sys.argv[1]; os.chdir(d0)
LONG = {int(a): float(b) for a, b in (x.split(':') for x in (sys.argv[2].split(',') if len(sys.argv) > 2 and sys.argv[2] else []))}
d = json.load(open('tts.json')); n = d['n']; os.makedirs('seg2', exist_ok=True)
segs = []; t = 0.2
for i in range(n):
    o = f'seg2/{i:03d}.wav'
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'seg/{i:03d}.mp3','-af','silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.03,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.08,areverse','-ar','44100','-ac','1',o], check=True)
    du = float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',o], capture_output=True, text=True).stdout)
    s = d['sents'][i]; last = (i == n-1) or d['sents'][i+1] != s
    segs.append({'i': i, 's': s, 'text': d['texts'][i], 't0': round(t, 3), 't1': round(t+du, 3)})
    t += du + (LONG.get(s, 0.6) if last else 0.25)
total = round(t + 1.6, 2)
json.dump({'segs': segs, 'total': total}, open('timeline.json', 'w'), ensure_ascii=False)
flt = ''.join(f'[{k}:a]adelay={int(g["t0"]*1000)}|{int(g["t0"]*1000)}[a{k}];' for k, g in enumerate(segs))
inp = []; [inp.extend(['-i', f'seg2/{k:03d}.wav']) for k in range(n)]
flt += ''.join(f'[a{k}]' for k in range(n)) + f'amix=inputs={n}:normalize=0,apad=whole_dur={total}[o]'
subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',flt,'-map','[o]','-t',str(total),'giong.wav'], check=True)
S = {}
for g in segs: S.setdefault(g['s'], [g['t0'], g['t1']]); S[g['s']][1] = g['t1']
print('total', total)
for k in sorted(S): print(k, S[k][0], S[k][1], ' | '.join(x['text'] for x in segs if x['s'] == k)[:80])
