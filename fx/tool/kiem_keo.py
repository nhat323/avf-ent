#!/usr/bin/env python3
"""Kiem keo truoc khi ve/dang: python3 kiem_keo.py spec_chart.json [--dinh-i 3684 --canh iv]
- Vung vao CACH gia hien tai (Limit chua cham): Sell thi ca 2 gia vao > gia hien tai, Buy thi < .
- Thu tu: Sell: SL > e > TP1 > TP2 ; Buy: SL < e < TP1 < TP2.
- TP1 >= 2R cho CA 2 lenh (R tinh rieng tung lenh).
- Elliott dang canh song (iv): Sell thi vung vao + SL nam DUOI day song (i)? -> e_max < dinh_i va SL > dinh_i khong bat buoc;
  Buy thi e_min > dinh song (i). Truyen --dinh-i <muc song (i)> de kiem.
In 'OK' hoac danh sach loi, ma thoat 1 neu co loi.
"""
import json, sys

sp = json.load(open(sys.argv[1], encoding='utf-8'))
od = sp['order']; side = od['side'].lower()
last = [c for c in sp['candles'] if c['h'] - c['l'] >= 1][-1]['c']
e = sorted([od['e1'], od['e2']])
err = []
if side == 'sell':
    if e[0] <= last: err.append(f'vung Sell {e} khong cach gia hien tai {last}')
    if not (od['sl'] > e[1] > e[0] > od['tp1'] > od['tp2']): err.append('thu tu SL > vao > TP1 > TP2 sai')
    for x in e:
        if (x - od['tp1']) < 2 * (od['sl'] - x): err.append(f'lenh {x}: TP1 chua du 2R ({(x - od["tp1"]) / (od["sl"] - x):.2f}R)')
else:
    if e[1] >= last: err.append(f'vung Buy {e} khong cach gia hien tai {last}')
    if not (od['sl'] < e[0] < e[1] < od['tp1'] < od['tp2']): err.append('thu tu SL < vao < TP1 < TP2 sai')
    for x in e:
        if (od['tp1'] - x) < 2 * (x - od['sl']): err.append(f'lenh {x}: TP1 chua du 2R ({(od["tp1"] - x) / (x - od["sl"]):.2f}R)')
if '--dinh-i' in sys.argv:
    m = float(sys.argv[sys.argv.index('--dinh-i') + 1])
    if side == 'sell' and e[1] >= m: err.append(f'song (iv) giam: vung Sell {e} cham vung song (i) {m}')
    if side == 'buy' and e[0] <= m: err.append(f'song (iv) tang: vung Buy {e} cham vung song (i) {m}')
print('OK' if not err else '\n'.join('LOI: ' + x for x in err))
sys.exit(1 if err else 0)
