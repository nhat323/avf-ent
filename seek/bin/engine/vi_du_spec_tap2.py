import json
tl=json.load(open('timeline.json'))
S={}
for g in tl['segs']: S.setdefault(g['s'],[g['t0'],g['t1']]); S[g['s']][1]=g['t1']
SF=lambda i,f: round(S[i][0]+(S[i][1]-S[i][0])*f,3)
ST=[3,1.2,3.14]  # Bin hàng đầu đám đông
sq=lambda **k: dict(set='square', **k)
STAGE=2.25
shots=[
 dict(s=0,set='pho',light='day',cam=[[14,15,5],[-4,3,-9],[6,12,3.5],[-5,3,-9]],ch={'crowd':'stroll','man1':[1,-1,.3,'idle']}),
 dict(s=1,set='pho',light='day',cam=[[2.4,4.4,3.4],[1,3.4,-1],[2,4.2,2.6],[1,3.4,-1]],ch={'man1':[1,-1,.3,'shock']},sign={'t':'NHỚ NHIỀU = HẮT TO','at':.35,'c':'#ffd60a'}),
 dict(s=2,set='market',light='day',cam=[[0,10,26],[0,2.5,0],[0,8,18],[0,2.5,0]],ch={'tu':[0,-.5,0,'smile'],'buy1':[-3,4,.6,'walk2']}),
 dict(s=3,set='market',light='day',cam=[[1.5,4.6,9],[0,2,1],[1,4.2,7],[0,2,1]],ch={'tu':[0,-.5,0,'laugh'],'buy1':[-2.6,3,.6,'idle'],'duck':[-1.4,1.6,.6,'waddle']}),
 dict(s=4,set='ngo',light='day',cam=[[0,5.2,9],[.6,2.4,-1.4],[0,4.8,7.5],[.6,2.4,-1.4]],ch={'huong':[-1.4,-.8,.5,'sitcross'],'bay':[2.8,-.8,-.5,'sit']}),
 dict(s=5,set='ngo',light='day',cam=[[3.6,4,3.4],[2.8,2.8,-.8],[3.4,3.8,2.6],[2.8,2.8,-.8]],ch={'huong':[-1.4,-.8,.5,'smile'],'bay':[2.8,-.8,-.5,'shock']}),
 dict(s=6,set='phong',light='warm',cam=[[5,7.5,10],[0,1.8,-1.4],[4,6.5,8],[0,1.8,-1.4]],ch={'phuc':[1.6,-1.6,1.57,'sleep']}),
 dict(s=7,set='phong',light='warm',cam=[[1,4.2,4.4],[0,1.8,-1.6],[.8,3.8,3.6],[0,1.8,-1.6]],ch={'phuc':[1.6,-1.6,1.57,'sleephand']},sign={'t':'CÔ ĐANG NHỚ!','at':.3,'c':'#ffd60a'}),
 dict(s=8,set='nha',light='room',lamp={'st':'on'},props=['board'],cam=[[1.6,4.2,5.4],[0,2.4,0],[1.2,3.9,4.4],[0,2.4,0]],ch={'bin':[0,.6,0,'smile'],'kid1':[-2.4,.2,.6,'point'],'kid2':[2.4,.2,-.6,'point']},sign={'t':'BIN MŨI ẦM','at':.5,'c':'#ffffff'}),
 dict(s=9,set='nha',light='room',lamp={'st':'on'},props=['board'],cam=[[0,4.4,6],[0,2.6,0],[0,4.2,5],[0,2.6,0]],ch={'bin':[0,.6,0,'shock'],'kid1':[-2.4,.2,.6,'shock'],'kid2':[2.4,.2,-.6,'shock']}),
 dict(s=10,set='nha',light='room',lamp={'st':'on'},props=['board'],cam=[[4,6,9],[-.5,3,-2],[3,5.6,7.6],[-.5,3,-2]],ch={'giao':[-2.2,-2.6,.3,'teach'],'phuc':[.4,0,3.14,'sit'],'kid2':[1.8,.2,3.14,'sit'],'kid1':[-.9,.4,3.14,'sit'],'bin':[3.4,2.6,3.14,'sit']}),
 dict(s=11,set='nha',light='room',lamp={'st':'on'},props=['frame'],cam=[[2,4.4,6.5],[0,2.6,-1.5],[1.6,4.1,5.4],[0,2.6,-1.5]],ch={'mom':[0,-1,0,'smile']}),
 dict(s=12,set='nha',light='room',lamp={'st':'dim'},props=['frame'],cam=[[-1,4.6,5],[2.6,4.4,-3],[-.6,4.4,4],[2.6,4.4,-3]],ch={'mom':[3.6,-2.6,3.14,'idle'],'bin':[-.8,0,.4,'sitthink']},sign={'t':'8 GIỜ TỐI','at':.1,'c':'#ffe7b3'}),
 sq(s=13,light='day',cam=[[0,7,30],[0,5,-8],[0,6,22],[0,5.5,-8]],ch={'ong':[0,-8,0,'idle',STAGE],'crowd':'idle'},sign={'t':'LỄ NHỚ','at':.3,'c':'#ffd60a'}),
 sq(s=14,light='day',cam=[[0,9,16],[0,3,4],[0,8,13],[0,3,4]],ch={'crowd':'nod','ong':[0,-8,0,'idle',STAGE]}),
 sq(s=15,light='day',cam=[[0,6.6,3],[0,5.6,-8],[0,6.3,.5],[0,5.8,-8]],ch={'ong':[0,-8,0,'thump',STAGE]}),
 sq(s=16,light='day',box=1,cam=[[0,7.5,13],[0,4.2,-5],[0,7,11],[0,4.2,-5]],ch={'ong':[0,-8,0,'point',STAGE],'man1':[-2,-2.6,0,'give'],'crowd':'idle'},sign={'t':'KHÔNG NHỚ = PHẠT 1 BAO GẠO','at':.3,'c':'#ff9f0a'}),
 sq(s=17,light='day',cam=[[0,6.8,2.6],[0,5.8,-8],[0,6.5,1],[0,5.9,-8]],ch={'ong':[0,-8,0,'sweat',STAGE]}),
 sq(s=18,light='day',cam=[[0,10,22],[0,4,-6],[0,10,21],[0,4,-6]],ch={'ong':[0,-8,0,'sweat',STAGE],'crowd':'freeze'},sign={'t':'SỢ NHẤT: KHÔNG HẮT HƠI','at':.4,'c':'#ffd60a'}),
 sq(s=19,light='night',cam=[[0,9,20],[0,4,-6],[0,8,17],[0,4,-6]],ch={'ong':[0,-8,0,'idle',STAGE],'crowd':'idle','bin':ST,'mom':[4.4,1.4,3.14,'idle']},sign={'t':'8 GIỜ TỐI','at':.2,'c':'#ffe7b3'}),
 sq(s=20,light='night',cam=[[6,5,8],[2.6,3,1],[5,4.6,6.5],[2.6,3,1]],ch={'ong':[0,-8,0,'cheer',STAGE],'bin':[3,1.2,3.14,'shock'],'mom':[4.4,1.4,3.14,'idle'],'crowd':'idle'}),
 sq(s=21,light='night',cam=[[-1,2.6,6],[-2.6,1,1.8],[-1.2,2.4,5],[-2.6,1,1.8]],ch={'tu':[-3.4,2.4,2.6,'laugh'],'duck':[-2.4,1.2,1.2,'quack']}),
 sq(s=22,light='red',cam=[[-1,6.6,-3.2],[0,5.8,-8],[-1.3,6.6,-4.4],[0,5.8,-8]],ch={'ong':[0,-8,.3,'shout',STAGE]},sign={'t':'PHẠT 3 BAO GẠO!','at':.6,'c':'#ffffff'},shake=1),
 sq(s=23,light='night',cam=[[3.6,4.4,-2],[3.8,3,1.4],[3.6,4.2,-1.2],[3.8,3,1.4]],ch={'bin':[3,1.2,3.14,'sad'],'mom':[4.4,1.4,3.14,'standup']}),
 dict(s=24,set='bien',light='sea',onboat=1,cam=[[10,7,16],[0,4,0],[7,5.6,11],[0,4,0]],ch={'bo':[1.4,4.6,3.14,'idle']},sign={'t':'NGOÀI BIỂN – 8 GIỜ TỐI','at':.1,'c':'#ffe7b3'}),
 dict(s=25,set='bien',light='sea',onboat=1,cam=[[3.4,6.2,-.4],[1.4,5.4,4.6],[3.2,6,.2],[1.4,5.4,4.6]],ch={'bo':[1.4,4.6,3.14,'smile']}),
 dict(s=26,set='nha',light='flash',flash=1,props=['frame'],cam=[[2,4.4,6],[0,2.4,-1],[1.6,4.2,5],[0,2.4,-1]],ch={'mom':[0,-1,0,'hug'],'binnho':[.5,-.4,3.14,'hug']},sign={'t':'BỐ KHÔNG BIẾT VIẾT THƯ','at':.3,'c':'#ffe7b3'}),
 dict(s=27,set='nha',light='room',lamp={'st':'on'},props=['board'],cam=[[0,5,7],[0,2.4,0],[0,4.6,6],[0,2.4,0]],ch={'bin':[0,.6,0,'shock'],'kid1':[-2.4,.4,.6,'sitlaugh'],'kid2':[2.4,.4,-.6,'sitlaugh'],'phuc':[-1.2,1.6,.3,'sitlaugh']}),
 dict(s=28,set='nha',light='room',lamp={'st':'dim'},props=['frame'],cam=[[1,4.6,5],[3.4,4.4,-3.6],[1.2,4.5,4],[3.4,4.4,-3.6]],ch={'mom':[3.2,-2.6,3.14,'idle'],'bin':[4.4,-2.4,3.14,'idle']},sign={'t':'BỐ NHỚ CON','at':.4,'c':'#ffe7b3'}),
 sq(s=29,light='night',cam=[[-1,4,4],[-3.4,2.6,1.6],[-1.4,3.8,3.2],[-3.4,2.6,1.6]],ch={'tu':[-3.4,1.6,.4,'give']}),
 sq(s=30,light='night',cam=[[-1,5,6],[-3.4,4,1.6],[-1.4,4.8,5],[-3.4,4,1.6]],ch={'tu':[-3.4,1.6,.4,'pointup'],'crowd':'stare'}),
 sq(s=31,light='night',cam=[[0,10,22],[0,4,-6],[0,10,21],[0,4,-6]],ch={'ong':[0,-8,0,'idle',STAGE],'crowd':'freeze'}),
 sq(s=32,light='night',cam=[[0,9,16],[0,3,4],[0,8.6,14],[0,3,4]],ch={'crowd':'idle','ong':[0,-8,0,'idle',STAGE]}),
 sq(s=33,light='night',cam=[[0,6.8,2.6],[0,5.8,-8],[0,6.5,1],[0,5.9,-8]],ch={'ong':[0,-8,0,'sweat',STAGE]},sign={'t':'KHÔNG HẮT HƠI!','at':.5,'c':'#ffd60a'}),
 sq(s=34,light='night',cam=[[4.6,3.6,-1],[4.6,2.6,2.6],[4.4,3.4,-.4],[4.6,2.6,2.6]],ch={'phuc':[5.4,2.8,3.6,'smile'],'bin':[3,1.2,2.6,'shock']}),
 sq(s=35,light='night',cam=[[-4,4.6,-2.4],[-5.6,2.8,2.6],[-4.2,4.4,-1.8],[-5.6,2.8,2.6]],ch={'huong':[-5,2.4,2.6,'smile'],'bay':[-6.4,2.6,2.6,'smile']}),
 sq(s=36,light='night',cam=[[-1.6,3.6,-1],[-3.4,2.4,2.4],[-1.8,3.4,-.2],[-3.4,2.4,2.4]],ch={'tu':[-3.4,2.4,2.6,'smile'],'duck':[-2.4,1.6,2.2,'bow']}),
 sq(s=37,light='night',cam=[[3,3.4,-1.6],[3,2.6,1.2],[3,3.3,-1],[3,2.6,1.2]],ch={'bin':[3,1.2,3.14,'shock'],'mom':[4.4,1.4,3.14,'laugh']}),
 sq(s=38,light='night',hatfly=.25,cam=[[0,6.4,2.6],[0,5.4,-8],[0,6,1.4],[0,5.2,-8]],ch={'ong':[0,-8,0,'shock',STAGE]}),
 sq(s=39,light='night',hatground=1,cam=[[2.6,2.4,-2.4],[1.2,.6,-5.2],[2.4,2.2,-2.8],[1.2,.6,-5.2]],ch={'ong':[0,-8,0,'sad',STAGE]}),
 sq(s=40,light='day',hatground=1,cam=[[0,9,20],[0,4,-6],[0,8,17],[0,4,-6]],ch={'crowd':'laugh'},sign={'t':'BỎ LỄ NHỚ','at':.2,'c':'#ffd60a'}),
 sq(s=41,light='day',cam=[[1,4.6,7],[1,2.8,2],[.8,4.4,6],[1,2.8,2]],ch={'mom':[0,2,0,'smile'],'bin':[1.4,2.2,0,'cheer'],'tu':[-1.6,2.4,.5,'laugh']},sign={'t':'+3 BAO GẠO +1 BAO','at':.3,'c':'#ffd60a'}),
 dict(s=42,set='nha',light='room',lamp={'st':'on'},props=['board'],cam=[[1.4,4.4,4],[3.4,2.8,-1.6],[1.6,4.2,3.2],[3.4,2.8,-1.6]],ch={'bin':[3.4,-1.6,-.4,'sitsmile']}),
 dict(s=43,set='nha',light='room',lamp={'st':'dim'},props=['frame'],cam=[[1,4.6,5],[3.4,4.4,-3.6],[1.2,4.5,4],[3.4,4.4,-3.6]],ch={'mom':[3.2,-2.6,3.14,'idle'],'bin':[4.4,-2.4,3.14,'idle']}),
 dict(s=44,set='nha',light='room',lamp={'st':'dim'},props=['frame'],cam=[[3.6,4,1.8],[3.8,3,-2.4],[3.6,3.9,1.2],[3.8,3,-2.4]],ch={'mom':[3.0,-2.4,.5,'smile'],'bin':[4.5,-2.2,-.5,'shock']}),
 dict(s=45,set='nha',light='room',lamp={'st':'dim'},props=['frame'],cam=[[3,4.6,.2],[3,4,-2.4],[3,4.5,-.4],[3,4,-2.4]],ch={'mom':[3.0,-2.4,.2,'laugh']}),
 dict(s=46,set='bien',light='sea',onboat=1,cam=[[2.6,5.8,1],[1.4,5.5,4.6],[5,7,-4],[1.4,5,4.6]],ch={'bo':[1.4,4.6,3.14,'laugh']}),
]
fx=[dict(t=SF(0,.85),who='man1',txt='HẮT XÌ!'),dict(t=SF(1,.5),who='man1',txt='HẮT XÌ!!'),dict(t=SF(2,.62),who='buy1',txt='HẮT XÌ!'),
    dict(t=SF(5,.2),who='bay',txt='HẮT XÌ!'),dict(t=SF(5,.5),who='bay',txt='HẮT XÌ!',soft=1),dict(t=SF(7,.62),who='phuc',txt='HẮT XÌ!'),
    dict(t=SF(9,.25),who='bin',txt='HẮT XÌ!!!'),dict(t=SF(15,.2),who='ong',txt='HẮT XÌ!'),dict(t=SF(20,.7),who='bin',txt='HẮT XÌ!!!'),
    dict(t=SF(25,.7),who='bo',txt='nhớ con...',soft=1,c='#ffe7b3'),dict(t=SF(27,.3),who='bin',txt='HẮT XÌ!',soft=1),dict(t=SF(28,.7),who='bin',txt='HẮT XÌ!',soft=1),
    dict(t=SF(34,.7),who='bin',txt='HẮT XÌ!',soft=1),dict(t=SF(35,.7),who='huong',txt='nhớ Bin',soft=1,c='#fff'),dict(t=SF(36,.7),who='tu',txt='nhớ Bin',soft=1,c='#fff'),
    dict(t=SF(37,.08),who='bin',txt='HẮT XÌ!!'),dict(t=SF(37,.45),who='bin',txt='HẮT XÌ!!!'),dict(t=SF(44,.3),who='bin',txt='HẮT XÌ!!!'),dict(t=SF(46,.75),who='bo',txt='HẮT XÌ!')]
sfx=[dict(t=SF(21,.35),txt='QUẠC!',x=640,y=640,c='#ffd60a',r=-.12,k='quac'),dict(t=SF(37,.95),txt='BOONG!',x=540,y=560,c='#ffd60a',r=-.08,k='bell')]
spec=dict(title='BIN ĐẾN RỒI',banner='LỄ NHỚ',keyw='hắt|nhớ|bin|mũi|bố|mẹ|biển|lễ|gạo|chóp',timeline=tl,shots=shots,fx=fx,sfx=sfx,
  music=dict(soft=[[47,62],[93,101]],sad=[[64,81]],mute=[[87,93],[104.0,104.4]]))
json.dump(spec,open('spec.json','w'),ensure_ascii=False); print(len(shots),'shots')
