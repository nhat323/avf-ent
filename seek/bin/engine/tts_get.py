import json,urllib.request,concurrent.futures as cf,os,sys
U=os.environ['W87_URL']; t=open('kich_ban.txt').read().strip()
r=urllib.request.Request(U,data=json.dumps({'text':t,'speed':0.9,'tag':sys.argv[1]}).encode(),headers={'content-type':'application/json'},method='POST')
d=json.loads(urllib.request.urlopen(r,timeout=1200).read()); assert d.get('ok'),str(d)[:300]
os.makedirs('seg',exist_ok=True)
def get(i): urllib.request.urlretrieve(d['voice_urls'][i],f'seg/{i:03d}.mp3')
with cf.ThreadPoolExecutor(8) as ex: list(ex.map(get,range(d['n'])))
json.dump(d,open('tts.json','w'),ensure_ascii=False); print('n',d['n'],'cau',max(d['sents'])+1)
