import re
CS=['không','một','hai','ba','bốn','năm','sáu','bảy','tám','chín']
def ba(n, full=False):
    t,c,d=n//100,(n//10)%10,n%10
    out=[]
    if t or full: out+= [CS[t],'trăm']
    if c==0:
        if d and (t or full): out+=['linh',CS[d]]
        elif d: out+=[CS[d]]
    elif c==1:
        out+=['mười']+([{5:'lăm'}.get(d,CS[d])] if d else [])
    else:
        out+=[CS[c],'mươi']+([{1:'mốt',5:'lăm',4:'tư'}.get(d,CS[d])] if d else [])
    return out
def so(n):
    if n==0: return 'không'
    parts=[];units=['','nghìn','triệu','tỷ'];i=0;groups=[]
    while n: groups.append(n%1000); n//=1000
    words=[]
    for k in range(len(groups)-1,-1,-1):
        g=groups[k]
        if g==0: continue
        words+=ba(g, full=(k<len(groups)-1))+([units[k]] if units[k] else [])
    return ' '.join(words)
def doc(s):
    s=s.replace('USD/ounce','USD một ounce')
    s=re.sub(r'(\d{1,2})/(\d{1,2})/(\d{4})',lambda m: f"{so(int(m[1]))} tháng {so(int(m[2]))} năm {so(int(m[3]))}",s)
    s=re.sub(r'(\d+),(\d+)%',lambda m: f"{so(int(m[1]))} phẩy {' '.join(CS[int(c)] for c in m[2])} phần trăm",s)
    s=re.sub(r'(\d{1,2})/(\d{1,2})(?!\d)',lambda m: f"{so(int(m[1]))} tháng {so(int(m[2]))}",s)
    s=re.sub(r'(\d+)%',lambda m: f"{so(int(m[1]))} phần trăm",s)
    s=re.sub(r'(\d+),(\d+)(?!\d)',lambda m: f"{so(int(m[1]))} phẩy {' '.join(CS[int(c)] for c in m[2])}",s)
    num=r'\d{1,3}(?:\.\d{3})+|\d+'
    s=re.sub(rf'({num})\s*[–-]\s*({num})',lambda m: f"{m[1]} đến {m[2]}",s)
    s=re.sub(r'\bH1\b','H một',s)
    s=re.sub(num,lambda m: so(int(m[0].replace('.',''))),s)
    return s
if __name__=='__main__':
    for t in ['vùng 3.700–3.750 USD','tăng khoảng 3,7%','ngày 8/12','tháng 11','2–3 phiên','năm 2027','3.823 USD/ounce','khung H1','133 triệu','3.818–3.823 USD','10 năm','ngày 8/12/2026,','gần 27%.','119,6 triệu','17,4 triệu','30–40 triệu']:
        print(t,'->',doc(t))
